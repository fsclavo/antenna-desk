# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Presentation-only antenna orientation helpers for the 3D pattern view."""

from __future__ import annotations

from ..domain.antennas.design import AntennaDesignParameters
from ..domain.antennas.dual_polarization_yagi import DualPolarizationYagiParameters
from ..domain.antennas.folded_dipole import FoldedDipoleParameters
from ..domain.antennas.hexbeam import HexbeamParameters
from ..domain.antennas.log_periodic import LogPeriodicParameters
from ..domain.antennas.moxon import MoxonParameters
from ..domain.antennas.phased_beam import PhasedBeamParameters
from ..domain.antennas.quad_beam import QuadBeamParameters
from ..domain.antennas.quagi import QuagiParameters
from ..domain.antennas.stacked_yagi import StackedYagiParameters
from ..domain.antennas.terminated_loop import TerminatedLoopParameters
from ..domain.antennas.trap_yagi import TrapYagiParameters
from ..domain.antennas.yagi import YagiParameters

_FORWARD_AXIS_TYPES = (
    YagiParameters,
    MoxonParameters,
    QuadBeamParameters,
    QuagiParameters,
    PhasedBeamParameters,
    TerminatedLoopParameters,
    HexbeamParameters,
    LogPeriodicParameters,
    StackedYagiParameters,
    TrapYagiParameters,
    DualPolarizationYagiParameters,
)


def antenna_orientation(
    parameters: AntennaDesignParameters | None,
) -> tuple[float | None, bool]:
    """Return the antenna azimuth and whether it is a vertical orientation."""

    if parameters is None:
        return None, False
    azimuth = getattr(parameters, "azimuth_deg", None)
    orientation = getattr(parameters, "orientation", None)
    vertical = getattr(orientation, "value", orientation) == "vertical"
    if vertical and isinstance(parameters, FoldedDipoleParameters):
        # The vertical folded dipole keeps its long conductors horizontal.
        # Its azimuth still identifies the wire axis, so the marker is not a
        # vertical dot even though the loop plane is vertical.
        vertical = False
    return (float(azimuth) if isinstance(azimuth, (int, float)) else None, vertical)


def forward_axis_azimuth(parameters: AntennaDesignParameters | None) -> float | None:
    """Return a forward azimuth only for families with an explicit boom axis."""

    if not isinstance(parameters, _FORWARD_AXIS_TYPES):
        return None
    azimuth = getattr(parameters, "azimuth_deg", None)
    return float(azimuth) if isinstance(azimuth, (int, float)) else None
