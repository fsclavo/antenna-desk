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
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import (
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
        assert len(sources) == 2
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
        frequency_hz = spec.frequency_plan.start_hz
        return SimulationResult(
            status=SimulationStatus.COMPLETED,
            spec=spec,
            model_fingerprint="f" * 64,
            solver=self.version(),
            frequencies=(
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
                    source_results=source_results,
                    directivity_db=7.0,
                    realized_gain_db=6.0,
                    mismatch_loss_db=1.0,
                ),
            ),
            raw_input=f"fake run {len(self.models)}",
            raw_output="fake output",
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

    single_port = dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.H,
    ).to_antenna()
    codes = {diagnostic.code for diagnostic in wrapper.validate(single_port, _spec())}
    assert "hybrid.port_count_mismatch" in codes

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


def test_non_hybrid_spec_delegates_to_the_base_solver() -> None:
    solver = FakeTwoPortSolver(_diagonal_admittance(50.0))

    result = HybridFeedSolver(solver).run(_two_port_model(), _spec())

    assert result.status is SimulationStatus.COMPLETED
    assert len(solver.models) == 1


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
