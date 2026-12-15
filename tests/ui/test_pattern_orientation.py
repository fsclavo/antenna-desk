# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Presentation-only forward-axis and azimuth rules."""

from __future__ import annotations

from antennadesk.domain.antennas.dipole import DipoleOrientation, DipoleParameters
from antennadesk.domain.antennas.phased_beam import (
    PhasedBeamPreset,
    phased_beam_parameters,
)
from antennadesk.domain.antennas.polarization import Polarization
from antennadesk.domain.antennas.stacked_yagi import stacked_yagi_parameters
from antennadesk.domain.antennas.terminated_loop import (
    TerminatedLoopPreset,
    terminated_loop_parameters,
)
from antennadesk.domain.antennas.trap_yagi import trap_yagi_parameters
from antennadesk.domain.antennas.yagi import nbs_five_element
from antennadesk.ui.pattern_orientation import (
    antenna_orientation,
    forward_axis_azimuth,
)


def test_explicit_forward_axis_is_limited_to_beam_families() -> None:
    yagi = nbs_five_element(
        frequency_hz=14_100_000.0,
        height_m=10.0,
        azimuth_deg=90.0,
    )
    stacked = stacked_yagi_parameters(
        frequency_hz=14_100_000.0,
        count=2,
        height_m=10.0,
        spacing_m=10.6,
        azimuth_deg=45.0,
    )
    trap = trap_yagi_parameters(azimuth_deg=180.0)
    dipole = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        azimuth_deg=30.0,
    )

    assert forward_axis_azimuth(yagi) == 90.0
    assert forward_axis_azimuth(stacked) == 45.0
    assert forward_axis_azimuth(trap) == 180.0
    assert forward_axis_azimuth(dipole) is None


def test_antenna_orientation_distinguishes_vertical_and_horizontal() -> None:
    from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters

    horizontal = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        azimuth_deg=30.0,
    )
    vertical = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=1.0,
        orientation=DipoleOrientation.VERTICAL,
    )
    folded_vertical = FoldedDipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=0.25,
        spacing_m=0.2,
        azimuth_deg=75.0,
        orientation=DipoleOrientation.VERTICAL,
    )

    assert antenna_orientation(horizontal) == (30.0, False)
    assert antenna_orientation(vertical) == (0.0, True)
    # The folded vertical keeps its long conductors horizontal; the azimuth
    # still identifies the wire axis and the pattern marker must not be a dot.
    assert antenna_orientation(folded_vertical) == (75.0, False)
    assert antenna_orientation(None) == (None, False)


def test_phased_beam_has_a_forward_axis_and_vertical_orientation() -> None:
    zl = phased_beam_parameters(
        PhasedBeamPreset.ZL_SPECIAL_10M,
        azimuth_deg=120.0,
    )
    hb = phased_beam_parameters(
        PhasedBeamPreset.HB9CV_10M,
        height_m=15.0,
        azimuth_deg=45.0,
        polarization=Polarization.VERTICAL,
    )
    assert forward_axis_azimuth(zl) == 120.0
    assert antenna_orientation(zl) == (120.0, False)
    assert forward_axis_azimuth(hb) == 45.0
    assert antenna_orientation(hb) == (45.0, False)


def test_terminated_loop_has_explicit_forward_axis_azimuth() -> None:
    k9ay = terminated_loop_parameters(
        TerminatedLoopPreset.K9AY_160M,
        azimuth_deg=135.0,
    )
    flag = terminated_loop_parameters(
        TerminatedLoopPreset.FLAG_160M,
        azimuth_deg=45.0,
    )
    assert forward_axis_azimuth(k9ay) == 135.0
    assert antenna_orientation(k9ay) == (135.0, False)
    assert forward_axis_azimuth(flag) == 45.0
    assert antenna_orientation(flag) == (45.0, False)
