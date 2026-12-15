# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""K9AY, Flag, and Pennant solver QA against the accepted CW0 CW4 package."""

from __future__ import annotations

import math

import pytest

from antennadesk.domain.antennas.terminated_loop import (
    K9AY_GROUND_WIRE_ID,
    TerminatedLoopParameters,
    TerminatedLoopPreset,
    terminated_loop_parameters,
)
from antennadesk.domain.environment.ground import GroundModel
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.pattern import (
    rear_null_depth_db,
    receiving_directivity_db,
    takeoff_angle_deg,
)
from antennadesk.domain.simulation.result import SimulationResult, SimulationStatus
from antennadesk.domain.simulation.segmentation import (
    SegmentationPolicy,
    aligned_policy_for_model,
)
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.nec2.solver import Nec2cSolver

pytestmark = [
    pytest.mark.solver,
    pytest.mark.science,
]

# The QST/K4IQJ/PA3A/W8JI reference pages do not print exact ground constants.
# The regression is therefore documented against the same medium/average
# finite ground used elsewhere in the package: epsilon_r 13, sigma 0.005 S/m.
_AVERAGE_GROUND = GroundModel.finite(
    relative_permittivity=13.0,
    conductivity_s_per_m=0.005,
)


def _spec(parameters: TerminatedLoopParameters) -> SimulationSpec:
    model = parameters.to_antenna()
    stop_hz = parameters.frequency_hz * 1.05
    base = aligned_policy_for_model(
        model,
        stop_hz,
        SegmentationPolicy(min_segments_per_wire=3),
    )
    wire_segments = tuple(
        (
            wire.id,
            1 if wire.id == K9AY_GROUND_WIRE_ID else base.segments_for(wire, stop_hz),
        )
        for wire in model.wires
    )
    return SimulationSpec(
        frequency_plan=FrequencyPlan.single(parameters.frequency_hz),
        segmentation=SegmentationPolicy(
            min_segments_per_wire=1,
            wire_segments=wire_segments,
        ),
        include_conductor_losses=True,
        far_field=FarFieldRequest(
            enabled=True,
            theta_start_deg=0.0,
            theta_stop_deg=90.0,
            theta_count=19,
            phi_start_deg=0.0,
            phi_stop_deg=360.0,
            phi_count=37,
        ),
        feed_transformer_ratio=parameters.transformer_ratio,
    )


def _run(
    solver: Nec2cSolver,
    parameters: TerminatedLoopParameters,
) -> SimulationResult:
    result = solver.run(parameters.to_antenna(), _spec(parameters))
    assert result.status is SimulationStatus.COMPLETED, result.diagnostics
    return result


def test_k9ay_160_and_80_rdf_matches_reference_window(solver: Nec2cSolver) -> None:
    k9ay_160 = terminated_loop_parameters(
        TerminatedLoopPreset.K9AY_160M,
        ground=_AVERAGE_GROUND,
    )
    result_160 = _run(solver, k9ay_160)
    frequency_160 = result_160.frequencies[0]
    rdf_160 = receiving_directivity_db(frequency_160.far_field)
    null_160 = rear_null_depth_db(frequency_160.far_field)
    assert rdf_160 is not None
    assert null_160 is not None
    # QST/PA3A/K4IQJ: 7.5 dB single-loop RDF at 160 m, tolerance ±1 dB.
    assert rdf_160 == pytest.approx(7.5, abs=1.0)
    assert null_160 > 10.0
    peak = max(
        frequency_160.far_field,
        key=lambda point: point.gain_total_db if point.gain_total_db is not None else -1e9,
    )
    phi_error = abs(((peak.phi_deg + 180.0) % 360.0) - 180.0)
    assert phi_error <= 20.0
    assert 20.0 <= takeoff_angle_deg(peak.theta_deg) <= 70.0

    k9ay_80 = terminated_loop_parameters(
        TerminatedLoopPreset.K9AY_80M,
        ground=_AVERAGE_GROUND,
    )
    result_80 = _run(solver, k9ay_80)
    frequency_80 = result_80.frequencies[0]
    rdf_80 = receiving_directivity_db(frequency_80.far_field)
    assert rdf_80 is not None
    # PA3A modeled directivity: about 7.3 dB at 80 m, tolerance ±1 dB.
    assert rdf_80 == pytest.approx(7.3, abs=1.0)


def test_flag_and_pennant_rdf_matches_w8ji_comparison(solver: Nec2cSolver) -> None:
    # W8JI comparison table: 7.39 dB RDF, tolerance ±2 dB; exact frequency
    # and ground are not stated, so this is a secondary trend cross-check.
    for preset in (
        TerminatedLoopPreset.FLAG_160M,
        TerminatedLoopPreset.PENNANT_160M,
    ):
        parameters = terminated_loop_parameters(preset, ground=_AVERAGE_GROUND)
        result = _run(solver, parameters)
        frequency = result.frequencies[0]
        rdf = receiving_directivity_db(frequency.far_field)
        null = rear_null_depth_db(frequency.far_field)
        assert rdf is not None
        assert null is not None
        assert rdf == pytest.approx(7.39, abs=2.0)
        assert null > 15.0
        peak = max(
            frequency.far_field,
            key=lambda point: point.gain_total_db if point.gain_total_db is not None else -1e9,
        )
        phi_error = abs(((peak.phi_deg + 180.0) % 360.0) - 180.0)
        assert phi_error <= 20.0


def test_k9ay_termination_sweep_preserves_presets_and_null_sensitivity(
    solver: Nec2cSolver,
) -> None:
    # Exact 390/470/560 Ω presets and the local RDF trend are regression
    # checks; the GN 0 finite-ground approximation differs from EZNEC/QST
    # Sommerfeld, so no exact null elevation or global optimum is claimed.
    for preset, frequencies in (
        (TerminatedLoopPreset.K9AY_160M, (390.0, 470.0, 560.0)),
        (TerminatedLoopPreset.K9AY_80M, (390.0, 470.0, 560.0)),
    ):
        rdf_values: dict[float, float] = {}
        for resistance in frequencies:
            parameters = terminated_loop_parameters(
                preset,
                ground=_AVERAGE_GROUND,
                termination_resistance_ohm=resistance,
            )
            assert parameters.termination_resistance_ohm == pytest.approx(resistance)
            result = _run(solver, parameters)
            frequency = result.frequencies[0]
            assert math.isfinite(frequency.impedance_ohm.real)
            assert math.isfinite(frequency.impedance_ohm.imag)
            rdf = receiving_directivity_db(frequency.far_field)
            null = rear_null_depth_db(frequency.far_field)
            assert rdf is not None
            assert null is not None
            assert null > 10.0
            rdf_values[resistance] = rdf
        assert (
            min(rdf_values[390.0], rdf_values[560.0])
            <= rdf_values[470.0]
            <= max(rdf_values[390.0], rdf_values[560.0])
        )
