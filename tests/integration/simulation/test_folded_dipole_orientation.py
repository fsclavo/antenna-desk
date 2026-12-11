# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Folded-dipole orientation solver QA: rotation invariance and ground sanity."""

from __future__ import annotations

import math
import os
from pathlib import Path

import pytest

from antennadesk.domain.antennas.dipole import DipoleOrientation
from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters
from antennadesk.domain.environment.ground import GroundModel
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationStatus
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.nec2.solver import Nec2cSolver

NEC2C = os.environ.get("NEC2C")
pytestmark = [
    pytest.mark.solver,
    pytest.mark.science,
    pytest.mark.skipif(
        not NEC2C or not Path(NEC2C).is_file(),
        reason="NEC2C must point to a nec2c executable",
    ),
]


def _parameters(
    orientation: DipoleOrientation,
    *,
    height_m: float,
    ground: GroundModel,
) -> FoldedDipoleParameters:
    return FoldedDipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=height_m,
        spacing_m=0.2,
        wire_radius_m=0.001,
        ground=ground,
        orientation=orientation,
    )


def _pattern_spec(*, segments_per_wire: int) -> SimulationSpec:
    return SimulationSpec(
        frequency_plan=FrequencyPlan.single(7_100_000.0),
        segmentation=SegmentationPolicy(segments_per_wire=segments_per_wire),
        include_conductor_losses=False,
        far_field=FarFieldRequest(
            enabled=True,
            theta_start_deg=0.0,
            theta_stop_deg=180.0,
            theta_count=19,
            phi_start_deg=0.0,
            phi_stop_deg=360.0,
            phi_count=37,
        ),
    )


def test_folded_vertical_is_rotationally_invariant_in_free_space() -> None:
    # The vertical model is the horizontal folded dipole rotated 90 degrees
    # about its long axis, so the long conductors stay horizontal and the loop
    # plane becomes vertical. The tolerance is tied to the 11 -> 21
    # segments/wire mesh delta; the rotation itself is exact here. This is a
    # rotational check, not an absolute accuracy claim.
    assert NEC2C is not None
    solver = Nec2cSolver(Path(NEC2C))
    horizontal = _parameters(
        DipoleOrientation.HORIZONTAL,
        height_m=10.0,
        ground=GroundModel.free_space(),
    )
    vertical = _parameters(
        DipoleOrientation.VERTICAL,
        height_m=0.0,
        ground=GroundModel.free_space(),
    )
    coarse = _pattern_spec(segments_per_wire=11)
    fine = _pattern_spec(segments_per_wire=21)

    horizontal_coarse = solver.run(horizontal.to_antenna(), coarse)
    vertical_coarse = solver.run(vertical.to_antenna(), coarse)
    horizontal_fine = solver.run(horizontal.to_antenna(), fine)
    vertical_fine = solver.run(vertical.to_antenna(), fine)

    for result in (horizontal_coarse, vertical_coarse, horizontal_fine, vertical_fine):
        assert result.status is SimulationStatus.COMPLETED
        assert not any(item.severity.value == "error" for item in result.diagnostics)

    hc = horizontal_coarse.frequencies[0]
    vc = vertical_coarse.frequencies[0]
    hf = horizontal_fine.frequencies[0]
    vf = vertical_fine.frequencies[0]

    gain_mesh_delta = abs(horizontal_coarse.max_total_gain_db - horizontal_fine.max_total_gain_db)
    resistance_mesh_delta = abs(hc.impedance_ohm.real - hf.impedance_ohm.real)
    reactance_mesh_delta = abs(hc.impedance_ohm.imag - hf.impedance_ohm.imag)

    assert abs(horizontal_coarse.max_total_gain_db - vertical_coarse.max_total_gain_db) <= (
        gain_mesh_delta + 0.01
    )
    assert abs(horizontal_fine.max_total_gain_db - vertical_fine.max_total_gain_db) <= (
        gain_mesh_delta + 0.01
    )
    assert abs(hc.impedance_ohm.real - vc.impedance_ohm.real) <= resistance_mesh_delta + 0.1
    assert abs(hf.impedance_ohm.real - vf.impedance_ohm.real) <= resistance_mesh_delta + 0.1
    assert abs(hc.impedance_ohm.imag - vc.impedance_ohm.imag) <= reactance_mesh_delta + 0.1
    assert abs(hf.impedance_ohm.imag - vf.impedance_ohm.imag) <= reactance_mesh_delta + 0.1


def test_folded_vertical_finite_ground_solves_at_the_default_height() -> None:
    assert NEC2C is not None
    solver = Nec2cSolver(Path(NEC2C))
    # The catalog default base height is 8 m. The finite-ground model is
    # numerically unreliable for this flat loop below about 1 m; the next test
    # keeps a low-height perfect-ground check. See the low-height note in the
    # user guide.
    parameters = _parameters(
        DipoleOrientation.VERTICAL,
        height_m=8.0,
        ground=GroundModel.finite(
            relative_permittivity=13.0,
            conductivity_s_per_m=0.005,
        ),
    )

    result = solver.run(parameters.to_antenna(), _pattern_spec(segments_per_wire=11))
    frequency = result.frequencies[0]

    assert result.status is SimulationStatus.COMPLETED
    assert not any(item.severity.value == "error" for item in result.diagnostics)
    assert math.isfinite(result.max_total_gain_db)
    points = [point for point in frequency.far_field if point.gain_total_db is not None]
    maximum = max(points, key=lambda point: point.gain_total_db or -math.inf)
    # The long conductors are horizontal, so the surviving lobe is in the upper
    # hemisphere. This is a sanity check, not a gain claim.
    assert maximum.theta_deg <= 90.0


def test_folded_vertical_low_base_height_solves_over_perfect_ground() -> None:
    assert NEC2C is not None
    solver = Nec2cSolver(Path(NEC2C))
    parameters = _parameters(
        DipoleOrientation.VERTICAL,
        height_m=0.25,
        ground=GroundModel.perfect(),
    )

    result = solver.run(parameters.to_antenna(), _pattern_spec(segments_per_wire=11))
    frequency = result.frequencies[0]

    assert result.status is SimulationStatus.COMPLETED
    assert not any(item.severity.value == "error" for item in result.diagnostics)
    assert math.isfinite(result.max_total_gain_db)
    assert frequency.impedance_ohm.real > 0.0
    points = [point for point in frequency.far_field if point.gain_total_db is not None]
    maximum = max(points, key=lambda point: point.gain_total_db or -math.inf)
    assert maximum.theta_deg <= 90.0
