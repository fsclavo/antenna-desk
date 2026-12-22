# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Antenna Y-matrix extraction: driven runs need currents, not patterns."""

from __future__ import annotations

import math
from types import SimpleNamespace

import pytest

from antennadesk.application.feed_network_y import (
    extract_antenna_y_matrices,
    extract_antenna_y_matrix,
)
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
from antennadesk.domain.simulation.spec import SimulationSpec

FREQUENCY_HZ = 145_000_000.0
NEAR_SHORT_VOLTAGE = 1e-6
ADMITTANCE: Matrix = [
    [complex(0.02, -0.01), complex(0.005, 0.002)],
    [complex(0.005, 0.002), complex(0.018, 0.004)],
]


class RecordingSolver:
    """A multi-port solver that records the spec of every driven run."""

    def __init__(
        self,
        admittance: Matrix,
        ports: tuple[tuple[str, float], ...],
    ) -> None:
        self.admittance = admittance
        self.ports = ports
        self.port_index = {
            (wire_id, round(offset_m, 9)): index for index, (wire_id, offset_m) in enumerate(ports)
        }
        self.specs: list[SimulationSpec] = []
        self.results: list[SimulationResult] = []

    def capabilities(self) -> SolverCapabilities:
        return SolverCapabilities(
            name="recording",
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
        return SolverMetadata(name="recording", version="1.0")

    def run(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        *,
        progress_callback: object = None,
        cancel_token: object = None,
    ) -> SimulationResult:
        del progress_callback, cancel_token
        self.specs.append(spec)
        sources = model.effective_sources
        voltages_by_port = [0j] * len(self.ports)
        for source in sources:
            key = (source.wire_id, round(source.offset_m, 9))
            voltages_by_port[self.port_index[key]] = complex(
                source.amplitude * math.cos(math.radians(source.phase_deg)),
                source.amplitude * math.sin(math.radians(source.phase_deg)),
            )
        currents_by_port = [
            sum(
                self.admittance[row][column] * voltages_by_port[column]
                for column in range(len(self.ports))
            )
            for row in range(len(self.ports))
        ]
        source_results_list: list[SourceResult] = []
        for index, source in enumerate(sources):
            port = self.port_index[(source.wire_id, round(source.offset_m, 9))]
            voltage = voltages_by_port[port]
            current = currents_by_port[port]
            source_results_list.append(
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
            )
        source_results = tuple(source_results_list)
        far_field = _fake_far_field() if spec.far_field.enabled else ()
        result = SimulationResult(
            status=SimulationStatus.COMPLETED,
            spec=spec,
            model_fingerprint="f" * 64,
            solver=self.version(),
            frequencies=tuple(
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
                )
                for frequency_hz in spec.frequency_plan.frequencies_hz
            ),
        )
        self.results.append(result)
        return result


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


def _two_port_model() -> AntennaModel:
    return dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
    ).to_two_port_antenna()


def _spec() -> SimulationSpec:
    return SimulationSpec(
        frequency_plan=FrequencyPlan.sweep(FREQUENCY_HZ * 0.99, FREQUENCY_HZ * 1.01, 3),
        far_field=FarFieldRequest(enabled=True, theta_count=19, phi_count=37),
        pattern_frequencies_hz=(FREQUENCY_HZ,),
    )


def _recording_solver() -> RecordingSolver:
    model = _two_port_model()
    ports = tuple((source.wire_id, source.offset_m) for source in model.effective_sources)
    return RecordingSolver(ADMITTANCE, ports)


def test_extraction_disables_far_field_and_clears_snapshots() -> None:
    solver = _recording_solver()

    extract_antenna_y_matrices(solver, _two_port_model(), _spec())

    assert len(solver.specs) == 2
    assert all(not spec.far_field.enabled for spec in solver.specs)
    assert all(spec.pattern_frequencies_hz == () for spec in solver.specs)
    assert all(not point.far_field for result in solver.results for point in result.frequencies)


def test_extraction_keeps_the_y_matrix_and_frequency_plan() -> None:
    solver = _recording_solver()
    spec = _spec()

    matrices = extract_antenna_y_matrices(solver, _two_port_model(), spec)

    assert tuple(matrix.frequency_hz for matrix in matrices) == pytest.approx(
        spec.frequency_plan.frequencies_hz
    )
    for matrix in matrices:
        for row in range(2):
            for driven in range(2):
                other = 1 - driven
                expected = ADMITTANCE[row][driven] + ADMITTANCE[row][other] * NEAR_SHORT_VOLTAGE
                assert matrix.matrix[row][driven] == pytest.approx(expected, rel=1e-9, abs=1e-15)


def test_single_frequency_extraction_uses_the_same_driven_spec() -> None:
    solver = _recording_solver()

    matrix = extract_antenna_y_matrix(
        solver,
        _two_port_model(),
        SimulationSpec(
            frequency_plan=FrequencyPlan.single(FREQUENCY_HZ),
            pattern_frequencies_hz=(FREQUENCY_HZ,),
        ),
    )

    assert matrix.frequency_hz == pytest.approx(FREQUENCY_HZ)
    assert len(solver.specs) == 2
    assert all(not spec.far_field.enabled for spec in solver.specs)
    assert all(spec.pattern_frequencies_hz == () for spec in solver.specs)


def test_extraction_validates_ports_and_frequency_index() -> None:
    solver = _recording_solver()
    model = _two_port_model()
    spec = _spec()

    with pytest.raises(ValueError, match="must be unique"):
        extract_antenna_y_matrices(
            solver,
            model,
            spec,
            port_locations=(("same", 0.0), ("same", 0.0)),
        )

    with pytest.raises(ValueError, match="must not be negative"):
        extract_antenna_y_matrix(solver, model, spec, frequency_index=-1)

    with pytest.raises(ValueError, match="outside the solver result"):
        extract_antenna_y_matrix(
            solver,
            _two_port_model(),
            SimulationSpec(frequency_plan=FrequencyPlan.single(FREQUENCY_HZ)),
            frequency_index=5,
        )


def test_extraction_reports_failed_runs_and_missing_ports() -> None:
    class FailingSolver:
        def run(self, *args: object, **kwargs: object) -> object:
            return SimpleNamespace(
                status=SimulationStatus.ERROR,
                frequencies=(),
                diagnostics=(SimpleNamespace(message="boom"),),
            )

    with pytest.raises(ValueError, match="antenna Y-matrix run failed: boom"):
        extract_antenna_y_matrices(  # type: ignore[arg-type]
            FailingSolver(),
            _two_port_model(),
            _spec(),
        )

    class MissingPortSolver:
        def run(self, *args: object, **kwargs: object) -> object:
            return SimpleNamespace(
                status=SimulationStatus.COMPLETED,
                diagnostics=(),
                frequencies=(
                    SimpleNamespace(
                        frequency_hz=FREQUENCY_HZ,
                        source_results=(),
                    ),
                ),
            )

    with pytest.raises(ValueError, match="did not report port"):
        extract_antenna_y_matrices(  # type: ignore[arg-type]
            MissingPortSolver(),
            _two_port_model(),
            _spec(),
        )
