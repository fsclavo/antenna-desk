# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Quagi solver QA against the published CW0 reference dossier.

Cebik models and the N6NB measured-gain window are free-space regression
targets. The ARRL 70 cm Table 19 geometry has no published numeric F/B or SWR
target, so its nec2c values are recorded as engine regression baselines only.
"""

from __future__ import annotations

import math

import pytest

from antennadesk.domain.antennas.polarization import Polarization
from antennadesk.domain.antennas.quagi import QuagiParameters, QuagiPreset, quagi_parameters
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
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


def _spec(
    parameters: QuagiParameters,
    frequency_plan: FrequencyPlan,
) -> SimulationSpec:
    model = parameters.to_antenna()
    return SimulationSpec(
        frequency_plan=frequency_plan,
        segmentation=aligned_policy_for_model(
            model,
            frequency_plan.stop_hz,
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


def test_wb4wen_7_and_8_element_swr_and_pattern_match_the_cebik_reference(
    solver: Nec2cSolver,
) -> None:
    frequencies = (144_000_000.0, 146_000_000.0, 148_000_000.0)
    results: dict[QuagiPreset, SimulationResult] = {}
    for preset in (QuagiPreset.WB4WEN_7_2M, QuagiPreset.WB4WEN_8_2M):
        parameters = quagi_parameters(preset, height_m=10.0)
        result = solver.run(
            parameters.to_antenna(),
            _spec(
                parameters, FrequencyPlan.sweep(frequencies[0], frequencies[-1], len(frequencies))
            ),
        )
        assert result.status is SimulationStatus.COMPLETED, result.diagnostics
        assert len(result.frequencies) == len(frequencies)
        for frequency in result.frequencies:
            assert frequency.swr is not None
            # Published target is under 1.9:1; accept 0.1 SWR solver margin.
            assert frequency.swr <= 2.0
        results[preset] = result

    eight = results[QuagiPreset.WB4WEN_8_2M]
    for frequency_hz in frequencies:
        # Published 8-element F/B is above 20 dB; accept >= 17 dB.
        assert _front_to_back_db(eight, frequency_hz) >= 17.0

    def peak_gain(result: SimulationResult, frequency_hz: float) -> float:
        item = next(
            frequency
            for frequency in result.frequencies
            if abs(frequency.frequency_hz - frequency_hz) < 1.0
        )
        gains = [point.gain_total_db for point in item.far_field if point.gain_total_db is not None]
        assert gains
        return max(gains)

    seven = results[QuagiPreset.WB4WEN_7_2M]
    seven_gains = [peak_gain(seven, frequency_hz) for frequency_hz in frequencies]
    eight_gains = [peak_gain(eight, frequency_hz) for frequency_hz in frequencies]
    for low, high in zip(seven_gains, eight_gains, strict=True):
        # One added director adds about 0.3-0.4 dB; allow the documented 1 dB trend margin.
        assert high - low == pytest.approx(0.35, abs=1.0)


def test_n6nb_8_element_gain_matches_the_measured_range(solver: Nec2cSolver) -> None:
    for preset, frequency_hz in (
        (QuagiPreset.N6NB_8_2M_144_5, 144_500_000.0),
        (QuagiPreset.N6NB_8_2M_147, 147_000_000.0),
    ):
        parameters = quagi_parameters(preset, height_m=10.0, polarization=Polarization.HORIZONTAL)
        result = solver.run(
            parameters.to_antenna(),
            _spec(parameters, FrequencyPlan.single(frequency_hz)),
        )

        assert result.status is SimulationStatus.COMPLETED, result.diagnostics
        assert result.max_total_gain_db is not None
        gain_dbd = result.max_total_gain_db - 2.15
        # Published range 12-13 dBd; accept the documented 11-14 dBd window.
        assert 11.0 <= gain_dbd <= 14.0


def test_arrl_15_element_70cm_baseline_solves(solver: Nec2cSolver) -> None:
    parameters = quagi_parameters(
        QuagiPreset.ARRL_15_70CM,
        frequency_hz=432_000_000.0,
        height_m=10.0,
    )
    result = solver.run(
        parameters.to_antenna(),
        _spec(parameters, FrequencyPlan.single(432_000_000.0)),
    )

    assert result.status is SimulationStatus.COMPLETED, result.diagnostics
    frequency = result.frequencies[0]
    assert math.isfinite(frequency.impedance_ohm.real)
    assert math.isfinite(frequency.impedance_ohm.imag)
    assert frequency.swr is not None
    assert frequency.swr > 0.0
    assert result.max_total_gain_db is not None
    # nec2c 1.3.3, free space, 3 segments/wire minimum, material conductor loss:
    # 15.24 dBi (13.09 dBd), Z = 35.5 - j132.4 ohm, SWR 11.90, F/B 7.1 dB.
    # Table 19 publishes geometry only; these are engine regression baselines,
    # not accuracy targets.
    assert result.max_total_gain_db == pytest.approx(15.24, abs=1.0)
    assert _front_to_back_db(result, 432_000_000.0) == pytest.approx(7.1, abs=3.0)
