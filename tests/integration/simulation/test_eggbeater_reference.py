# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Real NEC-2 QA for the eggbeater / turnstile circular/omni family."""

from __future__ import annotations

from dataclasses import replace

import pytest

from antennadesk.application.simulation_specs import build_typed_family_simulation_spec
from antennadesk.domain.antennas.eggbeater import (
    EggbeaterParameters,
    EggbeaterPreset,
    eggbeater_parameters,
)
from antennadesk.domain.environment.ground import GroundModel
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.metrics import axial_ratio_db
from antennadesk.domain.simulation.pattern import takeoff_angle_deg
from antennadesk.domain.simulation.result import SimulationResult, SimulationStatus
from antennadesk.simulation.nec2.solver import Nec2cSolver

pytestmark = [
    pytest.mark.solver,
    pytest.mark.science,
]

_AVERAGE_GROUND = GroundModel.finite(
    relative_permittivity=13.0,
    conductivity_s_per_m=0.005,
)


def _run_pattern(
    solver: Nec2cSolver,
    parameters: EggbeaterParameters,
    frequency_hz: float,
) -> SimulationResult:
    model = parameters.to_antenna()
    base = build_typed_family_simulation_spec(parameters)
    spec = replace(
        base,
        frequency_plan=FrequencyPlan.single(frequency_hz),
        far_field=FarFieldRequest(
            enabled=True,
            theta_start_deg=0.0,
            theta_stop_deg=90.0,
            theta_count=19,
            phi_start_deg=0.0,
            phi_stop_deg=360.0,
            phi_count=37,
        ),
    )
    result = solver.run(model, spec)
    assert result.status is SimulationStatus.COMPLETED, result.diagnostics
    assert result.frequencies
    warnings = [d for d in result.diagnostics if d.severity.value == "warning"]
    assert warnings == [], warnings[:3]
    return result


def _point(
    result: SimulationResult,
    *,
    theta_deg: float,
    phi_deg: float = 0.0,
):
    points = [
        point
        for point in result.frequencies[0].far_field
        if abs(point.theta_deg - theta_deg) < 1e-6 and abs(point.phi_deg - phi_deg) < 1e-6
    ]
    assert points
    return points[0]


def test_m2_70cm_eggbeater_reference_trend(solver: Nec2cSolver) -> None:
    # Canonical free-space equivalent condition for the anechoic Antenna Test
    # Lab measurement: M2 EB-432/RK70CM geometry with the RK-70CM 8-radial
    # reflector at the printed 3.5 in spacing and ideal 90-degree loop feed.
    parameters = eggbeater_parameters(
        EggbeaterPreset.EGGBEATER_70CM_M2,
        ground=GroundModel.free_space(),
    )
    model = parameters.to_antenna()
    assert len(model.loads) == 0
    assert model.sources[0].phase_deg == pytest.approx(270.0)

    result = _run_pattern(solver, parameters, 432_000_000.0)
    frequency = result.frequencies[0]
    assert frequency.impedance_ohm.real > 0.0
    skyward = _point(result, theta_deg=0.0)
    # ATL measured skyward +Z realized gain at 432 MHz is 1.46 dBi; canonical
    # ideal symmetric model is ~1.84 dBi (within the ±1 dB trend window).
    assert skyward.gain_total_db == pytest.approx(1.46, abs=1.0)
    assert skyward.polarization is not None
    assert "RIGHT" in skyward.polarization.upper()
    sky_ar = axial_ratio_db(skyward)
    assert sky_ar is not None
    # The ideal symmetric model is much more circular than the measured
    # commercial product (4.31 dB at 432 MHz); the difference is recorded as
    # a harness/hub/geometry limitation, not hidden as an accuracy claim.
    assert 0.0 <= sky_ar < 3.0
    horizon = _point(result, theta_deg=90.0, phi_deg=0.0)
    assert horizon.gain_total_db is not None
    assert -2.0 <= horizon.gain_total_db <= 4.0


def test_cebik_turnstile_reference_model(solver: Nec2cSolver) -> None:
    parameters = eggbeater_parameters(
        EggbeaterPreset.TURNSTILE_6M_CEBIK,
        ground=_AVERAGE_GROUND,
    )
    result = _run_pattern(solver, parameters, 50_500_000.0)
    frequency = result.frequencies[0]
    # Cebik published 35.07 - j0.03 ohm at 50.5 MHz, 1 lambda above good ground.
    assert frequency.impedance_ohm.real == pytest.approx(35.07, rel=0.05)
    assert frequency.impedance_ohm.imag == pytest.approx(-0.03, abs=2.0)

    # Cebik/AntenneX height table: at 1 lambda the lowest lobe is near 14
    # degrees elevation with about 4.7 dBi; theta is measured from zenith, so
    # elevation 14 degrees corresponds to theta ~= 76 degrees.
    low_lobe = _point(result, theta_deg=75.0, phi_deg=0.0)
    assert low_lobe.gain_total_db == pytest.approx(4.7, abs=0.5)
    assert takeoff_angle_deg(low_lobe.theta_deg) == pytest.approx(15.0, abs=2.0)
    peak = max(
        (point for point in frequency.far_field if point.gain_total_db is not None),
        key=lambda point: point.gain_total_db or float("-inf"),
    )
    assert peak.gain_total_db is not None
    assert 4.0 <= peak.gain_total_db <= 5.5

    # The phase line is modeled as a lossless 70 ohm quarter-wave line, not a
    # physical harness or matching section.
    assert len(parameters.to_antenna().transmission_lines) == 1
    assert parameters.to_antenna().sources == ()


def test_m2_2m_eggbeater_smoke_qa(solver: Nec2cSolver) -> None:
    parameters = eggbeater_parameters(
        EggbeaterPreset.EGGBEATER_2M_M2,
        ground=GroundModel.free_space(),
    )
    result = _run_pattern(solver, parameters, 145_000_000.0)
    frequency = result.frequencies[0]

    assert frequency.impedance_ohm.real > 0.0
    skyward = _point(result, theta_deg=0.0)
    # M2 EB-144/RK2M ideal symmetric model (derived 2 m loop circumference,
    # 8 x 20 in reflector, ideal 90-degree feed) is a smoke/regression check;
    # the manual publishes no independent 2 m measurement.
    assert skyward.gain_total_db == pytest.approx(2.94, abs=1.0)
    assert skyward.polarization is not None
    assert "RIGHT" in skyward.polarization.upper()
    sky_ar = axial_ratio_db(skyward)
    assert sky_ar is not None
    assert 0.0 <= sky_ar < 3.0
    horizon = _point(result, theta_deg=90.0, phi_deg=0.0)
    assert horizon.gain_total_db is not None
    assert -2.0 <= horizon.gain_total_db <= 4.0
