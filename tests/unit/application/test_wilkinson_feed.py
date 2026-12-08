# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Wilkinson feed solver wrapper and its pattern-snapshot reconstruction."""

from __future__ import annotations

import math
from dataclasses import replace

import pytest

from antennadesk.application.wilkinson_feed import WilkinsonFeedSolver
from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.dual_polarization_yagi import (
    DualPolarizationMode,
    dual_polarization_yagi_parameters,
)
from antennadesk.domain.antennas.feed_network import Matrix
from antennadesk.domain.common.reflection import calculate_swr
from antennadesk.domain.common.validation import Diagnostic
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


class FakeSweepSolver:
    """A deterministic multi-port solver that honors the far-field request."""

    def __init__(self, admittance: Matrix) -> None:
        self.admittance = admittance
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
        sources = model.effective_sources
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


def _wilkinson_feed_spec() -> FeedNetworkSpec:
    return FeedNetworkSpec(
        kind=FeedNetworkKind.WILKINSON,
        design_frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(1.0, 1.0),
        feed_line_impedance_ohm=50.0,
        velocity_factor=1.0,
    )


def test_wilkinson_reconstruction_requests_patterns_only_at_planned_snapshots() -> None:
    plan = FrequencyPlan.sweep(FREQUENCY_HZ * 0.98, FREQUENCY_HZ * 1.02, 3)
    snapshots = (plan.frequencies_hz[1],)
    spec = SimulationSpec(
        frequency_plan=plan,
        far_field=FarFieldRequest(enabled=True, theta_count=9, phi_count=17),
        pattern_frequencies_hz=snapshots,
        feed_network=_wilkinson_feed_spec(),
    )

    result = WilkinsonFeedSolver(FakeSweepSolver(_diagonal_admittance(50.0))).run(
        _two_port_model(),
        spec,
    )

    assert result.status is SimulationStatus.COMPLETED
    assert len(result.frequencies) == 3
    pattern_points = tuple(point for point in result.frequencies if point.far_field)
    assert len(pattern_points) == 1
    assert pattern_points[0].frequency_hz == pytest.approx(snapshots[0])
    assert pattern_points[0].realized_gain_db is not None
    assert all(
        point.realized_gain_db is None for point in result.frequencies if not point.far_field
    )


def test_wilkinson_circuit_only_frequencies_match_the_reconstruction_result() -> None:
    plan = FrequencyPlan.sweep(FREQUENCY_HZ * 0.98, FREQUENCY_HZ * 1.02, 3)
    spec = SimulationSpec(
        frequency_plan=plan,
        far_field=FarFieldRequest(enabled=True, theta_count=9, phi_count=17),
        pattern_frequencies_hz=(FREQUENCY_HZ,),
        feed_network=_wilkinson_feed_spec(),
    )
    solver = FakeSweepSolver(_diagonal_admittance(50.0))

    result = WilkinsonFeedSolver(solver).run(_two_port_model(), spec)

    assert result.status is SimulationStatus.COMPLETED
    assert len(solver.models) == 3  # two Y extraction runs + one snapshot reconstruction
    circuit_points = tuple(point for point in result.frequencies if not point.far_field)
    assert len(circuit_points) == 2
    for point in circuit_points:
        assert point.currents == ()
        assert point.realized_gain_db is None
        reference = (
            WilkinsonFeedSolver(FakeSweepSolver(_diagonal_admittance(50.0)))
            .run(
                _two_port_model(),
                SimulationSpec(
                    frequency_plan=FrequencyPlan.single(point.frequency_hz),
                    far_field=FarFieldRequest(enabled=True, theta_count=9, phi_count=17),
                    feed_network=_wilkinson_feed_spec(),
                ),
            )
            .frequencies[0]
        )
        assert point.impedance_ohm == pytest.approx(reference.impedance_ohm, rel=1e-9)
        assert point.swr == pytest.approx(reference.swr, rel=1e-9)
        assert point.input_power_w == pytest.approx(reference.input_power_w, rel=1e-5)
        assert point.network_loss_db == pytest.approx(reference.network_loss_db, rel=1e-9)
        assert point.feed_line_loss_db == pytest.approx(reference.feed_line_loss_db, rel=1e-9)
        by_wire = {source.wire_id: source for source in point.source_results}
        reference_by_wire = {source.wire_id: source for source in reference.source_results}
        assert set(by_wire) == set(reference_by_wire)
        for wire_id, source in by_wire.items():
            expected = reference_by_wire[wire_id]
            assert source.power_w == pytest.approx(expected.power_w, rel=1e-5)
            assert source.current_a == pytest.approx(expected.current_a, rel=1e-5)


def test_wilkinson_empty_snapshot_list_keeps_patterns_at_every_frequency() -> None:
    plan = FrequencyPlan.sweep(FREQUENCY_HZ * 0.99, FREQUENCY_HZ * 1.01, 3)
    spec = SimulationSpec(
        frequency_plan=plan,
        far_field=FarFieldRequest(enabled=True, theta_count=9, phi_count=17),
        feed_network=_wilkinson_feed_spec(),
    )

    result = WilkinsonFeedSolver(FakeSweepSolver(_diagonal_admittance(50.0))).run(
        _two_port_model(),
        spec,
    )

    assert result.status is SimulationStatus.COMPLETED
    assert len(result.frequencies) == 3
    assert all(point.far_field for point in result.frequencies)


class _CloseTrackingBase:
    def __init__(self) -> None:
        self.closed = False

    def close(self) -> None:
        self.closed = True


def test_wilkinson_feed_close_delegates_to_the_base() -> None:
    base = _CloseTrackingBase()

    WilkinsonFeedSolver(base).close()  # type: ignore[arg-type]

    assert base.closed is True


def test_wilkinson_feed_close_tolerates_a_base_without_close() -> None:
    WilkinsonFeedSolver(object()).close()  # type: ignore[arg-type]


def test_wilkinson_feed_capabilities_and_version_delegate() -> None:
    base = FakeSweepSolver(_diagonal_admittance(50.0))
    wrapper = WilkinsonFeedSolver(base)

    assert wrapper.capabilities() == base.capabilities()
    assert wrapper.version() == base.version()


def test_wilkinson_feed_validate_accepts_matching_ports() -> None:
    wrapper = WilkinsonFeedSolver(FakeSweepSolver(_diagonal_admittance(50.0)))
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(FREQUENCY_HZ),
        feed_network=_wilkinson_feed_spec(),
    )

    assert wrapper.validate(_two_port_model(), spec) == ()


def test_wilkinson_feed_validate_reports_a_port_count_mismatch() -> None:
    wrapper = WilkinsonFeedSolver(FakeSweepSolver(_diagonal_admittance(50.0)))
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(FREQUENCY_HZ),
        feed_network=replace(
            _wilkinson_feed_spec(),
            port_count=3,
            feed_line_lengths_m=(1.0, 1.0, 1.0),
        ),
    )

    diagnostics = wrapper.validate(_two_port_model(), spec)

    assert [diagnostic.code for diagnostic in diagnostics] == ["wilkinson.port_count_mismatch"]


def test_wilkinson_feed_parallel_workers_delegate_to_the_base() -> None:
    class ConfigurableBase(FakeSweepSolver):
        def __init__(self) -> None:
            super().__init__(_diagonal_admittance(50.0))
            self.configured: list[int] = []

        def set_parallel_workers(self, count: int) -> int:
            self.configured.append(count)
            return count

    base = ConfigurableBase()
    wrapper = WilkinsonFeedSolver(base)

    assert wrapper.set_parallel_workers(3) == 3
    assert base.configured == [3]
