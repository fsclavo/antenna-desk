# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Branch-line quadrature-hybrid feed solver for the crossed Yagi.

This is the DP3 phase-2 application wrapper. The base NEC solver extracts the
two-port antenna admittance matrix, the bounded N-port solver connects it to
the branch-line hybrid, and the base solver reconstructs the pattern with ideal
sources at the solved H/V port voltages. Feed lines, per-port matching,
isolation reporting, schema, and UI integration are later phases. ``run``
takes the hybrid configuration explicitly until the feed specification and
schema carry it.
"""

from __future__ import annotations

import math
import time
from dataclasses import dataclass, replace
from datetime import UTC, datetime

from ..domain.antennas.antenna import AntennaModel
from ..domain.antennas.feed import FeedPoint, Source
from ..domain.antennas.feed_network import (
    FeedNetworkSolution,
    NPortNetwork,
    branch_line_hybrid,
    solve_feed_network,
)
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
from ..domain.simulation.spec import SimulationSpec
from .feed_network_y import AntennaYMatrix, extract_antenna_y_matrices
from .fingerprint import model_fingerprint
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


class HybridFeedSolver:
    """Wrap a base solver and solve the DP3 branch-line hybrid.

    Phase 2 takes the hybrid configuration as an explicit ``run`` argument.
    Phase 3 will dispatch it from the persisted feed specification. The
    reported ``network_loss_db`` includes power absorbed by the isolated
    termination and the matched branch loss; a separate isolation result is
    added with the feed/report slice.
    """

    def __init__(self, base: AntennaSolver) -> None:
        self._base = base
        self._raw_inputs: list[str] = []
        self._raw_outputs: list[str] = []
        self._reconstruction_diagnostics: list[Diagnostic] = []

    def capabilities(self) -> SolverCapabilities:
        return self._base.capabilities()

    def version(self) -> SolverMetadata:
        return self._base.version()

    def validate(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
    ) -> tuple[Diagnostic, ...]:
        diagnostics = list(self._base.validate(model, spec))
        if len(model.effective_sources) != 2:
            diagnostics.append(
                Diagnostic(
                    code="hybrid.port_count_mismatch",
                    severity=Severity.ERROR,
                    message="the hybrid requires exactly two antenna ports",
                    field="model.sources",
                )
            )
        if spec.feed_network is not None:
            diagnostics.append(
                Diagnostic(
                    code="hybrid.feed_network_conflict",
                    severity=Severity.ERROR,
                    message=(
                        "the hybrid wrapper takes its network from HybridFeedConfig; "
                        "the simulation spec must not also carry a feed network"
                    ),
                    field="feed_network",
                )
            )
        return tuple(diagnostics)

    def run(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        config: HybridFeedConfig,
        *,
        progress_callback: ProgressCallback | None = None,
        cancel_token: CancelToken | None = None,
    ) -> SimulationResult:
        started_at = datetime.now(UTC)
        started = time.perf_counter()
        self._raw_inputs.clear()
        self._raw_outputs.clear()
        self._reconstruction_diagnostics.clear()
        diagnostics = self.validate(model, spec)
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
        )


def _adjusted_result(
    point: FrequencyResult,
    solution: FeedNetworkSolution,
    ports: tuple[tuple[str, float], ...],
    config: HybridFeedConfig,
) -> FrequencyResult:
    antenna_powers = solution.antenna_port_powers_w
    antenna_currents = solution.antenna_port_currents_a
    antenna_voltages = solution.antenna_port_voltages_v
    antenna_impedances = solution.antenna_port_impedances_ohm
    input_power = solution.input_power_w
    delivered_power = sum(antenna_powers)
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
    efficiency = min(1.0, max(0.0, delivered_power / input_power)) if input_power > 0.0 else 0.0
    network_loss_db = -10.0 * math.log10(max(efficiency, 1e-12))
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
        feed_line_loss_db=0.0,
        network_loss_db=network_loss_db,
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
