# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Branch-line hybrid feed solver wrapper."""

from __future__ import annotations

import math
from dataclasses import replace

import pytest

from antennadesk.application.hybrid_feed import HybridFeedConfig, HybridFeedSolver
from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.dual_polarization_yagi import (
    DualPolarizationMode,
    dual_polarization_yagi_parameters,
)
from antennadesk.domain.antennas.feed_network import Matrix
from antennadesk.domain.antennas.matching_network import PiNetwork
from antennadesk.domain.common.reflection import calculate_swr
from antennadesk.domain.common.validation import Diagnostic, Severity
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import (
    FarFieldPoint,
    FrequencyResult,
    SimulationResult,
    SimulationStatus,
    SourceResult,
)
from antennadesk.domain.simulation.solver import SolverCapabilities, SolverMetadata
from antennadesk.domain.simulation.spec import (
    FeedNetworkKind,
    FeedNetworkSpec,
    SimulationSpec,
)

FREQUENCY_HZ = 145_000_000.0


class FakeTwoPortSolver:
    """A deterministic two-port solver with a prescribed admittance matrix."""

    def __init__(self, admittance: Matrix, *, fail_reconstruction: bool = False) -> None:
        self.admittance = admittance
        self.fail_reconstruction = fail_reconstruction
        self.models: list[AntennaModel] = []

    def capabilities(self) -> SolverCapabilities:
        return SolverCapabilities(
            name="fake",
            supports_frequency_sweep=True,
            supports_currents=True,
            supports_far_field=True,
            supports_perfect_ground=True,
            supports_finite_ground=True,
            supports_extended_thin_wire_kernel=True,
            max_parallel_runs=8,
        )

    def validate(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
    ) -> tuple[Diagnostic, ...]:
        del model, spec
        return ()

    def version(self) -> SolverMetadata:
        return SolverMetadata(name="fake", version="1.0")

    def run(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        *,
        progress_callback: object = None,
        cancel_token: object = None,
    ) -> SimulationResult:
        del progress_callback, cancel_token
        self.models.append(model)
        if self.fail_reconstruction and len(self.models) == 3:
            return SimulationResult(
                status=SimulationStatus.ERROR,
                spec=spec,
                model_fingerprint="f" * 64,
                solver=self.version(),
                frequencies=(),
                diagnostics=(
                    Diagnostic(
                        code="fake.reconstruction_failed",
                        severity=Severity.ERROR,
                        message="the fake reconstruction failed",
                    ),
                ),
            )
        sources = model.effective_sources
        assert 1 <= len(sources) <= 2
        voltages = [
            complex(
                source.amplitude * math.cos(math.radians(source.phase_deg)),
                source.amplitude * math.sin(math.radians(source.phase_deg)),
            )
            for source in sources
        ]
        currents = [
            sum(self.admittance[row][column] * voltages[column] for column in range(len(voltages)))
            for row in range(len(voltages))
        ]
        source_results = tuple(
            SourceResult(
                wire_id=source.wire_id,
                offset_m=source.offset_m,
                tag=index + 1,
                segment=index + 1,
                amplitude=abs(voltage),
                phase_deg=math.degrees(math.atan2(voltage.imag, voltage.real)),
                voltage_v=voltage,
                current_a=current,
                impedance_ohm=voltage / current,
                power_w=0.5 * (voltage * current.conjugate()).real,
            )
            for index, (source, voltage, current) in enumerate(
                zip(sources, voltages, currents, strict=True)
            )
        )
        far_field = _fake_far_field() if spec.far_field.enabled else ()
        frequencies = tuple(
            FrequencyResult(
                frequency_hz=frequency_hz,
                feed_tag=1,
                feed_segment=1,
                impedance_ohm=source_results[0].impedance_ohm,
                swr=calculate_swr(
                    source_results[0].impedance_ohm,
                    spec.reference_impedance_ohm,
                ),
                input_power_w=sum(source.power_w for source in source_results),
                far_field=far_field,
                source_results=source_results,
                directivity_db=7.0 if far_field else None,
                realized_gain_db=6.0 if far_field else None,
                mismatch_loss_db=1.0,
            )
            for frequency_hz in spec.frequency_plan.frequencies_hz
        )
        return SimulationResult(
            status=SimulationStatus.COMPLETED,
            spec=spec,
            model_fingerprint="f" * 64,
            solver=self.version(),
            frequencies=frequencies,
            raw_input=f"fake run {len(self.models)}",
            raw_output="fake output",
        )


def _fake_far_field() -> tuple[FarFieldPoint, ...]:
    return (
        FarFieldPoint(
            theta_deg=0.0,
            phi_deg=0.0,
            gain_vertical_db=0.0,
            gain_horizontal_db=0.0,
            gain_total_db=6.0,
            axial_ratio=1.0,
            tilt_deg=0.0,
            polarization="linear",
            e_theta_magnitude_v_per_m=None,
            e_theta_phase_deg=None,
            e_phi_magnitude_v_per_m=None,
            e_phi_phase_deg=None,
        ),
    )


def _diagonal_admittance(load_ohm: float) -> Matrix:
    return [
        [complex(1.0 / load_ohm, 0.0), 0.0j],
        [0.0j, complex(1.0 / load_ohm, 0.0)],
    ]


def _two_port_model() -> AntennaModel:
    return dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
    ).to_two_port_antenna()


def _single_port_model() -> AntennaModel:
    return dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.H,
    ).to_antenna()


def _spec() -> SimulationSpec:
    return SimulationSpec(frequency_plan=FrequencyPlan.single(FREQUENCY_HZ))


def _hybrid_feed_spec() -> FeedNetworkSpec:
    return FeedNetworkSpec(
        kind=FeedNetworkKind.BRANCH_LINE_HYBRID,
        design_frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(0.4, 0.6),
        feed_line_impedance_ohm=50.0,
        velocity_factor=0.8,
        line_loss_db_per_100m=1.5,
        level_matching_networks=(PiNetwork(series_inductance_h=1e-6), None),
        level_transformer_ratios=(1.0, 1.5),
        branch_loss_db_per_100m=0.2,
        branch_velocity_factor=0.95,
        isolated_load_ohm=75.0,
    )


def _phase_lead_deg(leading: float, trailing: float) -> float:
    return (leading - trailing + 180.0) % 360.0 - 180.0


def test_ideal_hybrid_into_matched_ports_reports_input_match_and_quadrature() -> None:
    solver = FakeTwoPortSolver(_diagonal_admittance(50.0))
    wrapper = HybridFeedSolver(solver)

    result = wrapper.run(
        _two_port_model(),
        _spec(),
        HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
    )

    assert result.status is SimulationStatus.COMPLETED
    assert len(solver.models) == 3
    point = result.frequencies[0]
    assert point.impedance_ohm == pytest.approx(complex(50.0, 0.0), abs=1e-4)
    assert point.swr == pytest.approx(1.0, abs=1e-4)
    assert point.network_loss_db == pytest.approx(0.0, abs=1e-4)
    assert point.isolation_db is not None
    assert point.isolation_db >= 100.0
    assert sum(source.power_w for source in point.source_results) == pytest.approx(
        point.input_power_w,
        rel=1e-6,
    )
    horizontal, vertical = point.source_results
    assert horizontal.wire_id == "H-element-2"
    assert vertical.wire_id == "V-element-2"
    assert horizontal.amplitude == pytest.approx(vertical.amplitude, rel=1e-6)
    assert _phase_lead_deg(vertical.phase_deg, horizontal.phase_deg) == pytest.approx(
        90.0,
        abs=1e-3,
    )
    assert point.realized_gain_db == pytest.approx(7.0, abs=1e-6)
    assert point.power_budget is None
    assert {diagnostic.code for diagnostic in result.diagnostics} >= {
        "hybrid.pattern_reconstruction",
        "hybrid.ideal_branch_line",
    }


def test_identical_mismatched_outputs_are_absorbed_by_the_isolated_termination() -> None:
    solver = FakeTwoPortSolver(_diagonal_admittance(25.0))
    wrapper = HybridFeedSolver(solver)

    result = wrapper.run(
        _two_port_model(),
        _spec(),
        HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
    )

    point = result.frequencies[0]
    assert point.impedance_ohm == pytest.approx(complex(50.0, 0.0), abs=1e-4)
    assert point.swr == pytest.approx(1.0, abs=1e-4)
    assert point.network_loss_db == pytest.approx(10.0 * math.log10(9.0 / 8.0), abs=1e-4)
    assert point.isolation_db == pytest.approx(10.0 * math.log10(9.0), abs=1e-4)
    assert sum(source.power_w for source in point.source_results) == pytest.approx(
        point.input_power_w * 8.0 / 9.0,
        rel=1e-6,
    )
    assert point.realized_gain_db == pytest.approx(
        6.0 + 1.0 - 10.0 * math.log10(9.0 / 8.0),
        abs=1e-6,
    )


def test_feed_line_and_branch_losses_are_reported_separately() -> None:
    solver = FakeTwoPortSolver(_diagonal_admittance(50.0))

    result = HybridFeedSolver(solver).run(
        _two_port_model(),
        _spec(),
        HybridFeedConfig(
            design_frequency_hz=FREQUENCY_HZ,
            branch_loss_db_per_100m=10.0,
            feed_line_lengths_m=(0.2, 0.2),
            feed_line_loss_db_per_100m=100.0,
        ),
    )

    point = result.frequencies[0]
    assert point.feed_line_loss_db is not None
    assert point.feed_line_loss_db > 0.0
    assert point.branch_loss_db is not None
    assert point.branch_loss_db > 0.0
    assert point.network_loss_db is not None
    assert point.network_loss_db >= 0.0
    assert point.isolation_db is not None
    assert point.isolation_db > 0.0
    assert sum(source.power_w for source in point.source_results) < point.input_power_w


def test_default_isolated_termination_tracks_the_system_impedance() -> None:
    solver = FakeTwoPortSolver(_diagonal_admittance(75.0))

    result = HybridFeedSolver(solver).run(
        _two_port_model(),
        _spec(),
        HybridFeedConfig(
            design_frequency_hz=FREQUENCY_HZ,
            system_impedance_ohm=75.0,
        ),
    )

    point = result.frequencies[0]
    assert point.impedance_ohm == pytest.approx(complex(75.0, 0.0), abs=1e-4)
    assert point.swr == pytest.approx(1.0, abs=1e-4)


def test_validate_dispatches_only_for_hybrid_specs() -> None:
    wrapper = HybridFeedSolver(FakeTwoPortSolver(_diagonal_admittance(50.0)))

    assert wrapper.validate(_two_port_model(), _spec()) == ()

    single_port = _single_port_model()
    assert wrapper.validate(single_port, _spec()) == ()

    wilkinson = FeedNetworkSpec(
        kind=FeedNetworkKind.WILKINSON,
        design_frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(1.0, 1.0),
        feed_line_impedance_ohm=50.0,
        velocity_factor=1.0,
    )
    codes = {
        diagnostic.code
        for diagnostic in wrapper.validate(
            single_port,
            replace(_spec(), feed_network=wilkinson),
        )
    }
    assert "hybrid.port_count_mismatch" not in codes

    hybrid = _hybrid_feed_spec()
    codes = {
        diagnostic.code
        for diagnostic in wrapper.validate(
            single_port,
            replace(_spec(), feed_network=hybrid),
        )
    }
    assert "hybrid.port_count_mismatch" in codes


def test_hybrid_spec_maps_to_the_solver_config() -> None:
    config = HybridFeedSolver.config_from_spec(_hybrid_feed_spec())

    assert config.design_frequency_hz == pytest.approx(FREQUENCY_HZ)
    assert config.system_impedance_ohm == pytest.approx(50.0)
    assert config.velocity_factor == pytest.approx(0.95)
    assert config.branch_loss_db_per_100m == pytest.approx(0.2)
    assert config.isolated_load_ohm == pytest.approx(75.0)
    assert config.feed_line_lengths_m == pytest.approx((0.4, 0.6))
    assert config.feed_line_velocity_factor == pytest.approx(0.8)
    assert config.feed_line_loss_db_per_100m == pytest.approx(1.5)
    assert config.level_matching_networks[0] is not None
    assert config.level_transformer_ratios == pytest.approx((1.0, 1.5))


def test_hybrid_spec_dispatches_without_an_explicit_config() -> None:
    solver = FakeTwoPortSolver(_diagonal_admittance(50.0))

    result = HybridFeedSolver(solver).run(
        _two_port_model(),
        replace(_spec(), feed_network=_hybrid_feed_spec()),
    )

    assert result.status is SimulationStatus.COMPLETED
    assert len(solver.models) == 3
    assert result.frequencies[0].isolation_db is not None


def test_non_hybrid_spec_delegates_a_one_port_model_to_the_base_solver() -> None:
    solver = FakeTwoPortSolver(_diagonal_admittance(50.0))

    result = HybridFeedSolver(solver).run(_single_port_model(), _spec())

    assert result.status is SimulationStatus.COMPLETED
    assert len(solver.models) == 1


def test_explicit_hybrid_config_rejects_a_one_port_model() -> None:
    solver = FakeTwoPortSolver(_diagonal_admittance(50.0))

    result = HybridFeedSolver(solver).run(
        _single_port_model(),
        _spec(),
        HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
    )

    assert result.status is SimulationStatus.ERROR
    assert result.frequencies == ()
    assert len(result.diagnostics) == 1
    assert result.diagnostics[0].code == "hybrid.port_count_mismatch"
    assert solver.models == []


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("design_frequency_hz", 0.0),
        ("design_frequency_hz", float("nan")),
        ("system_impedance_ohm", -50.0),
        ("velocity_factor", 0.0),
        ("velocity_factor", 1.5),
        ("branch_loss_db_per_100m", -1.0),
        ("isolated_load_ohm", 0.0),
        ("isolated_load_ohm", -50.0),
    ],
)
def test_hybrid_feed_config_rejects_invalid_values(field: str, value: float) -> None:
    values: dict[str, float] = {"design_frequency_hz": FREQUENCY_HZ}
    values[field] = value
    with pytest.raises(ValueError):
        HybridFeedConfig(**values)


def test_reconstruction_requests_patterns_only_at_planned_snapshots() -> None:
    plan = FrequencyPlan.sweep(FREQUENCY_HZ * 0.95, FREQUENCY_HZ * 1.05, 100)
    snapshots = plan.snapshot_frequencies(5, preferred_frequency_hz=FREQUENCY_HZ)
    solver = FakeTwoPortSolver(_diagonal_admittance(50.0))
    spec = SimulationSpec(frequency_plan=plan, pattern_frequencies_hz=snapshots)

    result = HybridFeedSolver(solver).run(
        _two_port_model(),
        spec,
        HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
    )

    assert result.status is SimulationStatus.COMPLETED
    assert len(result.frequencies) == 100
    pattern_points = tuple(point for point in result.frequencies if point.far_field)
    assert len(pattern_points) == 5
    assert tuple(point.frequency_hz for point in pattern_points) == pytest.approx(snapshots)
    for point in result.frequencies:
        if point.far_field:
            continue
        assert point.realized_gain_db is None
        assert point.directivity_db is None


def test_empty_snapshot_list_keeps_patterns_at_every_frequency() -> None:
    plan = FrequencyPlan.sweep(FREQUENCY_HZ * 0.98, FREQUENCY_HZ * 1.02, 3)
    solver = FakeTwoPortSolver(_diagonal_admittance(50.0))

    result = HybridFeedSolver(solver).run(
        _two_port_model(),
        SimulationSpec(frequency_plan=plan),
        HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
    )

    assert result.status is SimulationStatus.COMPLETED
    assert len(result.frequencies) == 3
    assert all(point.far_field for point in result.frequencies)


def test_disabled_far_field_skips_every_reconstruction_pattern() -> None:
    plan = FrequencyPlan.sweep(FREQUENCY_HZ * 0.98, FREQUENCY_HZ * 1.02, 3)
    solver = FakeTwoPortSolver(_diagonal_admittance(50.0))
    spec = SimulationSpec(
        frequency_plan=plan,
        far_field=FarFieldRequest(enabled=False),
        pattern_frequencies_hz=(FREQUENCY_HZ,),
    )

    result = HybridFeedSolver(solver).run(
        _two_port_model(),
        spec,
        HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
    )

    assert result.status is SimulationStatus.COMPLETED
    assert len(result.frequencies) == 3
    assert all(not point.far_field for point in result.frequencies)


def test_circuit_only_frequencies_match_the_reconstruction_result() -> None:
    plan = FrequencyPlan.sweep(FREQUENCY_HZ * 0.95, FREQUENCY_HZ * 1.05, 3)
    spec = SimulationSpec(frequency_plan=plan, pattern_frequencies_hz=(FREQUENCY_HZ,))
    solver = FakeTwoPortSolver(_diagonal_admittance(50.0))

    result = HybridFeedSolver(solver).run(
        _two_port_model(),
        spec,
        HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
    )

    assert result.status is SimulationStatus.COMPLETED
    assert len(solver.models) == 3  # two Y extraction runs + one snapshot reconstruction
    circuit_points = tuple(point for point in result.frequencies if not point.far_field)
    assert len(circuit_points) == 2
    for point in circuit_points:
        assert point.currents == ()
        assert point.realized_gain_db is None
        assert point.directivity_db is None
        reference = (
            HybridFeedSolver(FakeTwoPortSolver(_diagonal_admittance(50.0)))
            .run(
                _two_port_model(),
                SimulationSpec(
                    frequency_plan=FrequencyPlan.single(point.frequency_hz),
                    far_field=FarFieldRequest(enabled=True, theta_count=19, phi_count=37),
                ),
                HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
            )
            .frequencies[0]
        )
        assert point.impedance_ohm == pytest.approx(reference.impedance_ohm, rel=1e-9)
        assert point.swr == pytest.approx(reference.swr, rel=1e-9)
        assert point.input_power_w == pytest.approx(reference.input_power_w, rel=1e-5)
        assert point.network_loss_db == pytest.approx(reference.network_loss_db, rel=1e-9)
        assert point.feed_line_loss_db == pytest.approx(reference.feed_line_loss_db, rel=1e-9)
        assert point.branch_loss_db == pytest.approx(reference.branch_loss_db, rel=1e-9)
        assert point.isolation_db == pytest.approx(reference.isolation_db, rel=1e-9)
        by_wire = {source.wire_id: source for source in point.source_results}
        reference_by_wire = {source.wire_id: source for source in reference.source_results}
        assert set(by_wire) == set(reference_by_wire)
        for wire_id, source in by_wire.items():
            expected = reference_by_wire[wire_id]
            assert source.power_w == pytest.approx(expected.power_w, rel=1e-5)
            assert source.current_a == pytest.approx(expected.current_a, rel=1e-5)


def test_reconstruction_failure_is_reported_as_a_solver_error() -> None:
    solver = FakeTwoPortSolver(
        _diagonal_admittance(50.0),
        fail_reconstruction=True,
    )
    result = HybridFeedSolver(solver).run(
        _two_port_model(),
        _spec(),
        HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
    )

    assert result.status is SimulationStatus.ERROR
    assert result.frequencies == ()
    assert len(result.diagnostics) == 1
    assert result.diagnostics[0].code == "hybrid.solve_failed"
    assert "fake reconstruction failed" in result.diagnostics[0].message


class _CloseTrackingBase:
    def __init__(self) -> None:
        self.closed = False

    def close(self) -> None:
        self.closed = True


def test_hybrid_feed_close_delegates_to_the_base() -> None:
    base = _CloseTrackingBase()

    HybridFeedSolver(base).close()  # type: ignore[arg-type]

    assert base.closed is True


def test_hybrid_feed_close_tolerates_a_base_without_close() -> None:
    HybridFeedSolver(object()).close()  # type: ignore[arg-type]


def test_hybrid_feed_capabilities_and_version_delegate() -> None:
    base = FakeTwoPortSolver(_diagonal_admittance(50.0))
    wrapper = HybridFeedSolver(base)

    assert wrapper.capabilities() == base.capabilities()
    assert wrapper.version() == base.version()


def test_hybrid_feed_parallel_workers_delegate_to_the_base() -> None:
    class ConfigurableBase(FakeTwoPortSolver):
        def __init__(self) -> None:
            super().__init__(_diagonal_admittance(50.0))
            self.configured: list[int] = []

        def set_parallel_workers(self, count: int) -> int:
            self.configured.append(count)
            return count

    base = ConfigurableBase()
    wrapper = HybridFeedSolver(base)

    assert wrapper.set_parallel_workers(3) == 3
    assert base.configured == [3]
