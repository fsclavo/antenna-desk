# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Phased two-element beam solver QA against the accepted CW0 package."""

from __future__ import annotations

import cmath
import math
from dataclasses import replace

import pytest

from antennadesk.domain.antennas.feed import Source
from antennadesk.domain.antennas.phased_beam import (
    PHASED_BEAM_FORWARD_WIRE_ID,
    PHASED_BEAM_REAR_WIRE_ID,
    PhasedBeamParameters,
    PhasedBeamPreset,
    phased_beam_parameters,
)
from antennadesk.domain.antennas.wire import Wire
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationResult, SimulationStatus
from antennadesk.domain.simulation.segmentation import (
    SegmentationPolicy,
    aligned_policy_for_wire_centers,
)
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.nec2.solver import Nec2cSolver

pytestmark = [
    pytest.mark.solver,
    pytest.mark.science,
]


def _spec(
    parameters: PhasedBeamParameters,
    frequency_plan: FrequencyPlan,
    *,
    far_field: bool = True,
) -> SimulationSpec:
    model = parameters.to_antenna()
    return SimulationSpec(
        frequency_plan=frequency_plan,
        segmentation=aligned_policy_for_wire_centers(
            model,
            frequency_plan.stop_hz,
            SegmentationPolicy(min_segments_per_wire=3),
        ),
        include_conductor_losses=True,
        far_field=(
            FarFieldRequest(
                enabled=True,
                theta_start_deg=0.0,
                theta_stop_deg=180.0,
                theta_count=37,
                phi_start_deg=0.0,
                phi_stop_deg=360.0,
                phi_count=19,
            )
            if far_field
            else FarFieldRequest(enabled=False)
        ),
    )


def _front_to_back_db(result: SimulationResult, frequency_hz: float) -> float:
    frequency = next(
        item for item in result.frequencies if abs(item.frequency_hz - frequency_hz) < 1.0
    )
    forward = next(
        point
        for point in frequency.far_field
        if abs(point.theta_deg - 90.0) < 0.6 and abs(point.phi_deg - 0.0) < 0.6
    )
    rear = next(
        point
        for point in frequency.far_field
        if abs(point.theta_deg - 90.0) < 0.6 and abs(point.phi_deg - 180.0) < 0.6
    )
    assert forward.gain_total_db is not None
    assert rear.gain_total_db is not None
    return forward.gain_total_db - rear.gain_total_db


def _rear_sector_worst_db(result: SimulationResult, frequency_hz: float) -> float:
    frequency = next(
        item for item in result.frequencies if abs(item.frequency_hz - frequency_hz) < 1.0
    )
    points = [
        point
        for point in frequency.far_field
        if abs(point.theta_deg - 90.0) < 0.6
        and point.gain_total_db is not None
        and (point.phi_deg <= 60.0 or point.phi_deg >= 300.0)
    ]
    assert points
    forward = max(point.gain_total_db for point in points)
    assert forward is not None
    return forward


def _rear_hemisphere_worst_db(result: SimulationResult, frequency_hz: float) -> float:
    frequency = next(
        item for item in result.frequencies if abs(item.frequency_hz - frequency_hz) < 1.0
    )
    forward_points = [
        point
        for point in frequency.far_field
        if abs(point.theta_deg - 90.0) < 0.6
        and point.gain_total_db is not None
        and (point.phi_deg <= 60.0 or point.phi_deg >= 300.0)
    ]
    rear_points = [
        point
        for point in frequency.far_field
        if abs(point.theta_deg - 90.0) < 0.6
        and point.gain_total_db is not None
        and 120.0 <= point.phi_deg <= 240.0
    ]
    assert forward_points
    assert rear_points
    forward = max(point.gain_total_db for point in forward_points)
    rear = max(point.gain_total_db for point in rear_points)
    assert forward is not None
    assert rear is not None
    return forward - rear


def _two_source_base(parameters: PhasedBeamParameters):
    model = parameters.to_antenna()
    rear = next(wire for wire in model.wires if wire.id == PHASED_BEAM_REAR_WIRE_ID)
    forward = next(wire for wire in model.wires if wire.id == PHASED_BEAM_FORWARD_WIRE_ID)
    if rear.start.y_m < rear.end.y_m:
        rear = Wire(
            id=rear.id,
            start=rear.end,
            end=rear.start,
            radius_m=rear.radius_m,
            material=rear.material,
        )
    return replace(model, wires=(rear, forward), transmission_lines=(), sources=())


def _ideal_source_voltage_ratio(
    solver: Nec2cSolver,
    parameters: PhasedBeamParameters,
    target_ratio: complex,
) -> complex:
    """Return Vr/Vf that enforces the target rear/forward current ratio.

    NEC-2 voltage sources do not directly fix the current ratio; two linear
    calibration runs recover the 2x2 admittance columns so the published
    Cebik current ratio can be imposed exactly. The rear element is reversed
    to follow Cebik's two-source convention.
    """
    base = _two_source_base(parameters)

    def run_voltages(rear_ratio: complex) -> tuple[complex, complex]:
        amplitude = max(abs(rear_ratio), 1e-9)
        phase = math.degrees(cmath.phase(rear_ratio))
        driven = replace(
            base,
            sources=(
                Source(
                    wire_id=PHASED_BEAM_REAR_WIRE_ID,
                    offset_m=parameters.rear_length_m / 2.0,
                    amplitude=amplitude,
                    phase_deg=phase,
                ),
            ),
        )
        spec = SimulationSpec(
            frequency_plan=FrequencyPlan.single(parameters.frequency_hz),
            segmentation=aligned_policy_for_wire_centers(
                driven,
                parameters.frequency_hz,
                SegmentationPolicy(min_segments_per_wire=3),
            ),
            include_conductor_losses=True,
            far_field=FarFieldRequest(enabled=False),
        )
        result = solver.run(driven, spec)
        assert result.status is SimulationStatus.COMPLETED, result.diagnostics
        frequency = result.frequencies[0]
        forward_source = next(
            item for item in frequency.source_results if item.wire_id == PHASED_BEAM_FORWARD_WIRE_ID
        )
        rear_source = next(
            item for item in frequency.source_results if item.wire_id == PHASED_BEAM_REAR_WIRE_ID
        )
        assert forward_source.current_a is not None
        assert rear_source.current_a is not None
        return forward_source.current_a, rear_source.current_a

    first = run_voltages(complex(1e-9, 0.0))
    with_j = run_voltages(complex(0.0, 1.0))
    col1 = first
    col2 = ((with_j[0] - first[0]) / 1j, (with_j[1] - first[1]) / 1j)
    a, b = col1[0], col2[0]
    c, d = col1[1], col2[1]
    determinant = a * d - b * c
    voltage_forward = (d / determinant) + (-b / determinant) * target_ratio
    voltage_rear = (-c / determinant) + (a / determinant) * target_ratio
    return voltage_rear / voltage_forward


def _run_ideal_source(
    solver: Nec2cSolver,
    parameters: PhasedBeamParameters,
    target_ratio: complex,
) -> SimulationResult:
    ratio = _ideal_source_voltage_ratio(solver, parameters, target_ratio)
    amplitude = abs(ratio)
    phase = math.degrees(cmath.phase(ratio))
    model = replace(
        _two_source_base(parameters),
        sources=(
            Source(
                wire_id=PHASED_BEAM_REAR_WIRE_ID,
                offset_m=parameters.rear_length_m / 2.0,
                amplitude=amplitude,
                phase_deg=phase,
            ),
        ),
    )
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(parameters.frequency_hz),
        segmentation=aligned_policy_for_wire_centers(
            model,
            parameters.frequency_hz,
            SegmentationPolicy(min_segments_per_wire=3),
        ),
        include_conductor_losses=True,
        far_field=FarFieldRequest(
            enabled=True,
            theta_start_deg=0.0,
            theta_stop_deg=180.0,
            theta_count=37,
            phi_start_deg=0.0,
            phi_stop_deg=360.0,
            phi_count=19,
        ),
    )
    result = solver.run(model, spec)
    assert result.status is SimulationStatus.COMPLETED, result.diagnostics
    frequency = result.frequencies[0]
    forward_source = next(
        item for item in frequency.source_results if item.wire_id == PHASED_BEAM_FORWARD_WIRE_ID
    )
    rear_source = next(
        item for item in frequency.source_results if item.wire_id == PHASED_BEAM_REAR_WIRE_ID
    )
    assert forward_source.current_a is not None
    assert rear_source.current_a is not None
    actual = rear_source.current_a / forward_source.current_a
    assert actual.real == pytest.approx(target_ratio.real, abs=0.01)
    assert actual.imag == pytest.approx(target_ratio.imag, abs=0.01)
    return result


def test_zl_special_two_source_and_transmission_line_match_cebik(
    solver: Nec2cSolver,
) -> None:
    parameters = phased_beam_parameters(PhasedBeamPreset.ZL_SPECIAL_10M)
    model = parameters.to_antenna()

    # Transmission-line model (Cebik step 3): single feed at the forward center.
    result = solver.run(
        model,
        _spec(parameters, FrequencyPlan.single(28_500_000.0)),
    )
    assert result.status is SimulationStatus.COMPLETED, result.diagnostics
    frequency = result.frequencies[0]
    impedance = frequency.impedance_ohm
    # Cebik step 3: 20.76 + j5.70 ohm; tolerance R ±2, X ±3.
    assert impedance.real == pytest.approx(20.76, abs=2.0)
    assert impedance.imag == pytest.approx(5.70, abs=3.0)
    assert result.max_total_gain_db == pytest.approx(6.34, abs=1.0)
    assert _front_to_back_db(result, 28_500_000.0) == pytest.approx(30.15, abs=3.0)

    # Two-source model (Cebik step 1): enforce forward 1.0 / rear 0.8935
    # at -44.18 degrees on the reversed rear element.
    target = 0.8935 * cmath.exp(1j * math.radians(-44.18))
    two_source = _run_ideal_source(solver, parameters, target)
    two_frequency = two_source.frequencies[0]
    forward_source = next(
        item for item in two_frequency.source_results if item.wire_id == PHASED_BEAM_FORWARD_WIRE_ID
    )
    rear_source = next(
        item for item in two_frequency.source_results if item.wire_id == PHASED_BEAM_REAR_WIRE_ID
    )
    # Cebik step 1: forward 28.46 + j17.76, rear 27.49 + j10.34 ohm.
    assert forward_source.impedance_ohm.real == pytest.approx(28.46, abs=2.0)
    assert forward_source.impedance_ohm.imag == pytest.approx(17.76, abs=3.0)
    assert rear_source.impedance_ohm.real == pytest.approx(27.49, abs=2.0)
    assert rear_source.impedance_ohm.imag == pytest.approx(10.34, abs=3.0)
    assert two_source.max_total_gain_db == pytest.approx(6.34, abs=1.0)
    assert _front_to_back_db(two_source, 28_500_000.0) == pytest.approx(30.15, abs=3.0)


def test_hb9cv_ideal_source_pattern_limits_match_cebik(solver: Nec2cSolver) -> None:
    parameters = phased_beam_parameters(PhasedBeamPreset.HB9CV_10M)

    max_gain = _run_ideal_source(
        solver,
        parameters,
        0.90 * cmath.exp(1j * math.radians(-18.0)),
    )
    assert max_gain.max_total_gain_db == pytest.approx(7.32, abs=1.0)
    assert _front_to_back_db(max_gain, 28_500_000.0) == pytest.approx(7.2, abs=3.0)

    max_fb = _run_ideal_source(
        solver,
        parameters,
        0.92 * cmath.exp(1j * math.radians(-44.0)),
    )
    assert max_fb.max_total_gain_db == pytest.approx(6.37, abs=1.0)
    assert _front_to_back_db(max_fb, 28_500_000.0) >= 47.0
    assert _rear_hemisphere_worst_db(max_fb, 28_500_000.0) >= 17.0
