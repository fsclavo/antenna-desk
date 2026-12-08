# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Branch-line quadrature-hybrid feed solver for the crossed Yagi.

The base NEC solver extracts the two-port antenna admittance matrix, the
bounded N-port solver connects it to the branch-line hybrid, and the base solver
reconstructs the pattern with ideal sources at the solved H/V port voltages.
The wrapper reads a persisted branch-line feed specification, or accepts an
explicit configuration for direct phase-2 use. Feed lines, per-port matching,
branch/line loss separation, and input-to-isolated-termination isolation are
solved and reported.
"""

from __future__ import annotations

import math
import threading
import time
from dataclasses import dataclass, replace
from datetime import UTC, datetime

from ..domain.antennas.antenna import AntennaModel
from ..domain.antennas.feed import FeedPoint, Source
from ..domain.antennas.feed_network import (
    BRANCH_LINE_HYBRID_ISOLATED_INTERNAL_INDEX,
    FeedNetworkSolution,
    NPortNetwork,
    branch_line_hybrid,
    solve_feed_network,
)
from ..domain.antennas.matching_network import LNetwork, MatchingNetwork, PiNetwork, TNetwork
from ..domain.common.reflection import calculate_reflection_coefficient, calculate_swr
from ..domain.common.validation import Diagnostic, Severity
from ..domain.simulation.frequency import FrequencyPlan
from ..domain.simulation.result import (
    FrequencyResult,
    SimulationResult,
    SimulationStatus,
    SourceResult,
)
from ..domain.simulation.solver import SolverCapabilities, SolverMetadata
from ..domain.simulation.spec import FeedNetworkKind, FeedNetworkSpec, SimulationSpec
from .feed_network_y import AntennaYMatrix, extract_antenna_y_matrices, metadata_source_results
from .fingerprint import model_fingerprint
from .pattern_snapshots import reconstruction_far_field
from .ports.antenna_solver import AntennaSolver, ProgressCallback
from .ports.cancellation import CancelToken


@dataclass(frozen=True, slots=True)
class HybridFeedConfig:
    """Bounded branch-line hybrid model for one dual-polarization antenna."""

    design_frequency_hz: float
    system_impedance_ohm: float = 50.0
    velocity_factor: float = 1.0
    branch_loss_db_per_100m: float = 0.0
    isolated_load_ohm: float | None = None
    feed_line_lengths_m: tuple[float, float] = (0.0, 0.0)
    feed_line_velocity_factor: float = 1.0
    feed_line_loss_db_per_100m: float = 0.0
    level_matching_networks: tuple[MatchingNetwork | None, ...] = ()
    level_transformer_ratios: tuple[float, ...] = ()

    def __post_init__(self) -> None:
        if not math.isfinite(self.design_frequency_hz) or self.design_frequency_hz <= 0.0:
            raise ValueError("design_frequency_hz must be finite and positive")
        if not math.isfinite(self.system_impedance_ohm) or self.system_impedance_ohm <= 0.0:
            raise ValueError("system_impedance_ohm must be finite and positive")
        if not math.isfinite(self.velocity_factor) or not 0.0 < self.velocity_factor <= 1.0:
            raise ValueError("velocity_factor must be finite and between 0 and 1")
        if not math.isfinite(self.branch_loss_db_per_100m) or self.branch_loss_db_per_100m < 0.0:
            raise ValueError("branch_loss_db_per_100m must be finite and non-negative")
        if self.isolated_load_ohm is not None and (
            not math.isfinite(self.isolated_load_ohm) or self.isolated_load_ohm <= 0.0
        ):
            raise ValueError("isolated_load_ohm must be finite and positive")
        if len(self.feed_line_lengths_m) != 2:
            raise ValueError("feed_line_lengths_m must contain the H and V lengths")
        for length_m in self.feed_line_lengths_m:
            if not math.isfinite(length_m) or length_m < 0.0:
                raise ValueError("feed_line_lengths_m must be finite and non-negative")
        if (
            not math.isfinite(self.feed_line_velocity_factor)
            or not 0.0 < self.feed_line_velocity_factor <= 1.0
        ):
            raise ValueError("feed_line_velocity_factor must be finite and between 0 and 1")
        if (
            not math.isfinite(self.feed_line_loss_db_per_100m)
            or self.feed_line_loss_db_per_100m < 0.0
        ):
            raise ValueError("feed_line_loss_db_per_100m must be finite and non-negative")
        if self.level_matching_networks and len(self.level_matching_networks) != 2:
            raise ValueError("level_matching_networks must contain the H and V entries")
        for network in self.level_matching_networks:
            if network is not None and not isinstance(network, (LNetwork, PiNetwork, TNetwork)):
                raise ValueError("per-port matching supports L, Pi, or T networks only")
        if self.level_transformer_ratios and len(self.level_transformer_ratios) != 2:
            raise ValueError("level_transformer_ratios must contain the H and V ratios")
        for ratio in self.level_transformer_ratios:
            if not math.isfinite(ratio) or ratio <= 0.0:
                raise ValueError("level_transformer_ratios must be positive and finite")


class HybridFeedSolver:
    """Wrap a base solver and solve the DP3 branch-line hybrid.

    ``run`` dispatches a ``BRANCH_LINE_HYBRID`` feed specification from the
    simulation spec, or accepts an explicit ``HybridFeedConfig``. Other specs
    are delegated to the wrapped solver. Branch loss, feed-line loss, network
    loss, and the internal isolated-termination power are separated in the
    result; the isolation value is input-to-isolated-termination, not H/V
    output coupling.
    """

    def __init__(self, base: AntennaSolver) -> None:
        self._base = base
        self._raw_inputs: list[str] = []
        self._raw_outputs: list[str] = []
        self._reconstruction_diagnostics: list[Diagnostic] = []
        # Feed-network runs share the reconstruction buffers; delegated runs
        # do not touch them. Serialize only the feed-network branch.
        self._feed_lock = threading.Lock()

    def capabilities(self) -> SolverCapabilities:
        return self._base.capabilities()

    def set_parallel_workers(self, count: int) -> int:
        configure = getattr(self._base, "set_parallel_workers", None)
        if callable(configure):
            return int(configure(count))
        return min(count, self.capabilities().max_parallel_runs)

    def version(self) -> SolverMetadata:
        return self._base.version()

    def close(self) -> None:
        close = getattr(self._base, "close", None)
        if callable(close):
            close()

    @staticmethod
    def _port_count_diagnostic(model: AntennaModel) -> Diagnostic | None:
        if len(model.effective_sources) == 2:
            return None
        return Diagnostic(
            code="hybrid.port_count_mismatch",
            severity=Severity.ERROR,
            message="the hybrid requires exactly two antenna ports",
            field="model.sources",
        )

    def validate(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
    ) -> tuple[Diagnostic, ...]:
        diagnostics = list(self._base.validate(model, spec))
        feed_network = spec.feed_network
        if feed_network is not None and feed_network.kind is FeedNetworkKind.BRANCH_LINE_HYBRID:
            diagnostic = self._port_count_diagnostic(model)
            if diagnostic is not None:
                diagnostics.append(diagnostic)
        return tuple(diagnostics)

    @staticmethod
    def config_from_spec(feed_network: FeedNetworkSpec) -> HybridFeedConfig:
        """Map a persisted hybrid feed specification to the solver config."""

        if feed_network.kind is not FeedNetworkKind.BRANCH_LINE_HYBRID:
            raise ValueError("the feed specification is not a branch-line hybrid")
        return HybridFeedConfig(
            design_frequency_hz=feed_network.design_frequency_hz,
            system_impedance_ohm=feed_network.feed_line_impedance_ohm,
            velocity_factor=feed_network.branch_velocity_factor,
            branch_loss_db_per_100m=feed_network.branch_loss_db_per_100m,
            isolated_load_ohm=feed_network.isolated_load_ohm or None,
            feed_line_lengths_m=(
                feed_network.feed_line_lengths_m[0],
                feed_network.feed_line_lengths_m[1],
            ),
            feed_line_velocity_factor=feed_network.velocity_factor,
            feed_line_loss_db_per_100m=feed_network.line_loss_db_per_100m,
            level_matching_networks=feed_network.level_matching_networks,
            level_transformer_ratios=feed_network.level_transformer_ratios,
        )

    def run(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        config: HybridFeedConfig | None = None,
        *,
        progress_callback: ProgressCallback | None = None,
        cancel_token: CancelToken | None = None,
    ) -> SimulationResult:
        feed_network = spec.feed_network
        if config is None:
            if feed_network is None or feed_network.kind is not FeedNetworkKind.BRANCH_LINE_HYBRID:
                return self._base.run(
                    model,
                    spec,
                    progress_callback=progress_callback,
                    cancel_token=cancel_token,
                )
            config = self.config_from_spec(feed_network)
        with self._feed_lock:
            return self._run_feed_network(
                model,
                spec,
                config,
                progress_callback=progress_callback,
                cancel_token=cancel_token,
            )

    def _run_feed_network(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        config: HybridFeedConfig,
        *,
        progress_callback: ProgressCallback | None,
        cancel_token: CancelToken | None,
    ) -> SimulationResult:
        started_at = datetime.now(UTC)
        started = time.perf_counter()
        self._raw_inputs.clear()
        self._raw_outputs.clear()
        self._reconstruction_diagnostics.clear()
        diagnostics = list(self.validate(model, spec))
        if not any(item.code == "hybrid.port_count_mismatch" for item in diagnostics):
            port_diagnostic = self._port_count_diagnostic(model)
            if port_diagnostic is not None:
                diagnostics.append(port_diagnostic)
        if any(item.severity is Severity.ERROR for item in diagnostics):
            return SimulationResult(
                status=SimulationStatus.ERROR,
                spec=spec,
                model_fingerprint=model_fingerprint(model, spec),
                solver=self._base.version(),
                frequencies=(),
                diagnostics=tuple(diagnostics),
                duration_s=time.perf_counter() - started,
                started_at=started_at,
                finished_at=datetime.now(UTC),
            )

        network = branch_line_hybrid(
            frequency_hz=config.design_frequency_hz,
            system_impedance_ohm=config.system_impedance_ohm,
            velocity_factor=config.velocity_factor,
            branch_loss_db_per_100m=config.branch_loss_db_per_100m,
            isolated_load_ohm=config.isolated_load_ohm,
            feed_line_lengths_m=config.feed_line_lengths_m,
            feed_line_velocity_factor=config.feed_line_velocity_factor,
            feed_line_loss_db_per_100m=config.feed_line_loss_db_per_100m,
            level_matching_networks=config.level_matching_networks or None,
        )
        ports = tuple((source.wire_id, source.offset_m) for source in model.effective_sources)
        try:
            y_matrices = extract_antenna_y_matrices(
                self._base,
                model,
                spec,
                port_locations=ports,
                progress_callback=progress_callback,
                cancel_token=cancel_token,
            )
            frequencies = tuple(
                self._solve_frequency(
                    model,
                    spec,
                    network,
                    y_matrix,
                    config,
                    progress_callback=progress_callback,
                    cancel_token=cancel_token,
                )
                for y_matrix in y_matrices
            )
        except Exception as exc:
            status = (
                SimulationStatus.CANCELLED
                if cancel_token is not None and cancel_token.is_cancelled()
                else SimulationStatus.ERROR
            )
            return SimulationResult(
                status=status,
                spec=spec,
                model_fingerprint=model_fingerprint(model, spec),
                solver=self._base.version(),
                frequencies=(),
                diagnostics=(
                    Diagnostic(
                        code="hybrid.solve_failed",
                        severity=Severity.ERROR,
                        message=str(exc),
                    ),
                ),
                duration_s=time.perf_counter() - started,
                started_at=started_at,
                finished_at=datetime.now(UTC),
            )

        output_diagnostics = (
            *tuple(_unique_diagnostics(self._reconstruction_diagnostics)),
            Diagnostic(
                code="hybrid.pattern_reconstruction",
                severity=Severity.INFO,
                message=(
                    "pattern reconstructed from the branch-line hybrid port voltages; "
                    "the hybrid input is the CP system SWR reference"
                ),
            ),
            Diagnostic(
                code="hybrid.ideal_branch_line",
                severity=Severity.WARNING,
                message=(
                    "the branch-line hybrid, isolated termination, and feed are ideal "
                    "quarter-wave lines; measured hybrid data, broadband behavior, and "
                    "component parasitics are not modeled"
                ),
            ),
            Diagnostic(
                code="hybrid.isolation_semantics",
                severity=Severity.INFO,
                message=(
                    "the isolated termination is internal and its dissipation is included "
                    "in network loss; explicit hybrid isolation and H/V port coupling are "
                    "separate results in the feed/report slice"
                ),
            ),
            Diagnostic(
                code="hybrid.power_budget_unavailable",
                severity=Severity.INFO,
                message=(
                    "the reconstructed multi-source power budget is not used; "
                    "realized gain is adjusted from the N-port hybrid solution"
                ),
            ),
        )
        return SimulationResult(
            status=SimulationStatus.COMPLETED,
            spec=spec,
            model_fingerprint=model_fingerprint(model, spec),
            solver=self._base.version(),
            frequencies=frequencies,
            diagnostics=output_diagnostics,
            raw_input="\n\n".join(self._raw_inputs),
            raw_output="\n\n".join(self._raw_outputs),
            duration_s=time.perf_counter() - started,
            started_at=started_at,
            finished_at=datetime.now(UTC),
        )

    def _solve_frequency(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        network: NPortNetwork,
        y_matrix: AntennaYMatrix,
        config: HybridFeedConfig,
        *,
        progress_callback: ProgressCallback | None,
        cancel_token: CancelToken | None,
    ) -> FrequencyResult:
        solution = solve_feed_network(
            network,
            y_matrix.matrix,
            frequency_hz=y_matrix.frequency_hz,
            source_current_a=1.0,
            level_transformer_ratios=config.level_transformer_ratios or None,
        )
        internal_voltages = network.internal_node_voltages(
            y_matrix.frequency_hz,
            solution.port_voltages_v,
        )
        isolated_voltage = internal_voltages[BRANCH_LINE_HYBRID_ISOLATED_INTERNAL_INDEX]
        isolated_load_ohm = config.isolated_load_ohm or config.system_impedance_ohm
        isolated_power_w = 0.5 * abs(isolated_voltage) ** 2 / isolated_load_ohm
        isolation_db = (
            min(
                120.0,
                -10.0 * math.log10(max(isolated_power_w / solution.input_power_w, 1e-12)),
            )
            if solution.input_power_w > 0.0
            else None
        )
        node_voltages = (*solution.port_voltages_v, *internal_voltages)
        feed_line_loss_w = network.loss_group_power_w(
            "feed_lines",
            y_matrix.frequency_hz,
            node_voltages,
        )
        branch_loss_w = network.loss_group_power_w(
            "hybrid",
            y_matrix.frequency_hz,
            node_voltages,
        )
        port_voltages = solution.antenna_port_voltages_v
        if not port_voltages or max(abs(value) for value in port_voltages) <= 1e-15:
            raise ValueError("the hybrid solution has no driven antenna port")
        reference_index = max(
            range(len(port_voltages)),
            key=lambda index: abs(port_voltages[index]),
        )
        reference_voltage = port_voltages[reference_index]
        ports = y_matrix.ports
        sources = tuple(
            Source(
                wire_id=wire_id,
                offset_m=offset_m,
                amplitude=abs(port_voltages[index] / reference_voltage),
                phase_deg=math.degrees(
                    math.atan2(
                        (port_voltages[index] / reference_voltage).imag,
                        (port_voltages[index] / reference_voltage).real,
                    )
                ),
            )
            for index, (wire_id, offset_m) in enumerate(ports)
            if index != reference_index and abs(port_voltages[index] / reference_voltage) > 1e-12
        )
        port_tags = y_matrix.port_tags or (0,) * len(ports)
        port_segments = y_matrix.port_segments or (0,) * len(ports)
        far_field_request = reconstruction_far_field(spec, y_matrix.frequency_hz)
        if not far_field_request.enabled:
            return _circuit_result(
                y_matrix.frequency_hz,
                feed_tag=port_tags[reference_index],
                feed_segment=port_segments[reference_index],
                solution=solution,
                ports=ports,
                port_tags=port_tags,
                port_segments=port_segments,
                reference_voltage=reference_voltage,
                config=config,
                isolation_db=isolation_db,
                feed_line_loss_w=feed_line_loss_w,
                branch_loss_w=branch_loss_w,
            )
        reconstruction_model = replace(
            model,
            feed=FeedPoint(
                wire_id=ports[reference_index][0],
                offset_m=ports[reference_index][1],
            ),
            sources=sources,
            transmission_lines=(),
        )
        reconstruction_spec = replace(
            spec,
            frequency_plan=FrequencyPlan.single(y_matrix.frequency_hz),
            far_field=far_field_request,
            pattern_frequencies_hz=(),
            feed_network=None,
            co_simulate_feed_network=False,
            feed_network_loss_db=0.0,
            feed_network_line_loss_db_per_100m=0.0,
            feed_line=None,
            matching_network=None,
        )
        reconstruction = self._base.run(
            reconstruction_model,
            reconstruction_spec,
            progress_callback=progress_callback,
            cancel_token=cancel_token,
        )
        self._raw_inputs.append(reconstruction.raw_input)
        self._raw_outputs.append(reconstruction.raw_output)
        self._reconstruction_diagnostics.extend(reconstruction.diagnostics)
        if (
            reconstruction.status is not SimulationStatus.COMPLETED
            or not reconstruction.frequencies
        ):
            detail = "; ".join(item.message for item in reconstruction.diagnostics)
            raise ValueError(
                f"hybrid pattern reconstruction failed: {detail or reconstruction.status}"
            )
        point = reconstruction.frequencies[0]
        return _adjusted_result(
            point,
            solution,
            y_matrix.ports,
            config,
            isolation_db,
            feed_line_loss_w,
            branch_loss_w,
        )


def _circuit_result(
    frequency_hz: float,
    *,
    feed_tag: int,
    feed_segment: int,
    solution: FeedNetworkSolution,
    ports: tuple[tuple[str, float], ...],
    port_tags: tuple[int, ...],
    port_segments: tuple[int, ...],
    reference_voltage: complex,
    config: HybridFeedConfig,
    isolation_db: float | None,
    feed_line_loss_w: float,
    branch_loss_w: float,
) -> FrequencyResult:
    """Build one frequency result from the N-port solution only."""

    point = FrequencyResult(
        frequency_hz=frequency_hz,
        feed_tag=feed_tag,
        feed_segment=feed_segment,
        impedance_ohm=solution.input_impedance_ohm,
        swr=calculate_swr(solution.input_impedance_ohm, config.system_impedance_ohm),
        input_power_w=solution.input_power_w,
        source_results=metadata_source_results(ports, port_tags, port_segments),
    )
    return _adjusted_result(
        point,
        solution,
        ports,
        config,
        isolation_db,
        feed_line_loss_w,
        branch_loss_w,
        scale=1.0 / abs(reference_voltage) ** 2,
    )


def _loss_db(power_loss_w: float, input_power_w: float) -> float:
    if input_power_w <= 0.0:
        return 0.0
    return -10.0 * math.log10(max(1.0 - power_loss_w / input_power_w, 1e-12))


def _adjusted_result(
    point: FrequencyResult,
    solution: FeedNetworkSolution,
    ports: tuple[tuple[str, float], ...],
    config: HybridFeedConfig,
    isolation_db: float | None,
    feed_line_loss_w: float,
    branch_loss_w: float,
    *,
    scale: float | None = None,
) -> FrequencyResult:
    antenna_powers = solution.antenna_port_powers_w
    antenna_currents = solution.antenna_port_currents_a
    antenna_voltages = solution.antenna_port_voltages_v
    antenna_impedances = solution.antenna_port_impedances_ohm
    input_power = solution.input_power_w
    delivered_power = sum(antenna_powers)
    if scale is None:
        reconstruction_power = sum(source.power_w for source in point.source_results)
        if (
            delivered_power > 1e-15
            and math.isfinite(reconstruction_power)
            and reconstruction_power > 0.0
        ):
            scale = reconstruction_power / delivered_power
        else:
            scale = 1.0
    input_power_actual = input_power * scale
    total_loss_w = max(0.0, solution.network_loss_w)
    feed_line_loss_w = min(max(feed_line_loss_w, 0.0), total_loss_w)
    branch_loss_w = min(max(branch_loss_w, 0.0), total_loss_w - feed_line_loss_w)
    network_loss_w = total_loss_w - feed_line_loss_w - branch_loss_w
    network_loss_db = _loss_db(network_loss_w, input_power)
    branch_loss_db = _loss_db(branch_loss_w, input_power)
    feed_line_loss_db = _loss_db(feed_line_loss_w, input_power)
    try:
        gamma = calculate_reflection_coefficient(
            solution.input_impedance_ohm,
            config.system_impedance_ohm,
        )
        mismatch_loss_db = -10.0 * math.log10(1.0 - abs(gamma) ** 2) if abs(gamma) < 1.0 else None
    except ValueError:
        mismatch_loss_db = None
    realized_gain_db = point.realized_gain_db
    if realized_gain_db is not None:
        realized_gain_db = (
            realized_gain_db
            + (point.mismatch_loss_db or 0.0)
            - network_loss_db
            - branch_loss_db
            - feed_line_loss_db
            - (mismatch_loss_db or 0.0)
        )
    source_results = _solver_source_results(
        point.source_results,
        ports,
        antenna_voltages,
        antenna_currents,
        antenna_impedances,
        antenna_powers,
        scale,
    )
    return replace(
        point,
        impedance_ohm=solution.input_impedance_ohm,
        swr=calculate_swr(
            solution.input_impedance_ohm,
            config.system_impedance_ohm,
        ),
        input_power_w=input_power_actual,
        source_results=source_results,
        power_budget=None,
        realized_gain_db=realized_gain_db,
        mismatch_loss_db=mismatch_loss_db,
        feed_line_loss_db=feed_line_loss_db,
        network_loss_db=network_loss_db,
        branch_loss_db=branch_loss_db,
        isolation_db=isolation_db,
    )


def _solver_source_results(
    reconstruction_results: tuple[SourceResult, ...],
    ports: tuple[tuple[str, float], ...],
    voltages: tuple[complex, ...],
    currents: tuple[complex, ...],
    impedances: tuple[complex, ...],
    powers: tuple[float, ...],
    scale: float,
) -> tuple[SourceResult, ...]:
    by_port = {
        (source.wire_id, round(source.offset_m, 9)): source for source in reconstruction_results
    }
    voltage_scale = math.sqrt(max(scale, 0.0))
    results: list[SourceResult] = []
    for index, (wire_id, offset_m) in enumerate(ports):
        original = by_port.get((wire_id, round(offset_m, 9)))
        voltage = voltages[index] * voltage_scale
        results.append(
            SourceResult(
                wire_id=wire_id,
                offset_m=offset_m,
                tag=original.tag if original is not None else 0,
                segment=original.segment if original is not None else 0,
                amplitude=max(abs(voltage), 1e-30),
                phase_deg=math.degrees(math.atan2(voltage.imag, voltage.real)) % 360.0,
                voltage_v=voltage,
                current_a=currents[index] * voltage_scale,
                impedance_ohm=impedances[index],
                power_w=powers[index] * scale,
            )
        )
    return tuple(results)


def _unique_diagnostics(diagnostics: list[Diagnostic]) -> tuple[Diagnostic, ...]:
    seen: set[tuple[str, str]] = set()
    unique: list[Diagnostic] = []
    for diagnostic in diagnostics:
        key = (diagnostic.code, diagnostic.message)
        if key in seen:
            continue
        seen.add(key)
        unique.append(diagnostic)
    return tuple(unique)
