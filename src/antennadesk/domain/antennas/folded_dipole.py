# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Parametric horizontal folded dipole."""

from __future__ import annotations

import math
from dataclasses import dataclass

from ..common import units
from ..common.units import ensure_non_negative, ensure_positive
from ..environment.environment import Environment
from ..environment.ground import FREE_SPACE, GroundModel
from .antenna import AntennaModel
from .dipole import DipoleOrientation
from .feed import FeedPoint
from .geometry import Point3D
from .materials import COPPER, ConductorMaterial
from .wire import Wire

ANTENNA_TYPE_FOLDED_DIPOLE = "folded_dipole"
DRIVEN_WIRE_ID = "folded-1"
FOLDED_DIPOLE_REFERENCE_TRANSFORMER_RATIO = 4.0


@dataclass(frozen=True, slots=True)
class FoldedDipoleParameters:
    """Parameters for a two-wire folded dipole in a horizontal or vertical plane.

    ``total_length_m`` is the length of each parallel conductor,
    ``spacing_m`` is the center-to-center spacing between them, and
    ``height_m`` is the wire height above ground for a horizontal dipole or the
    lower-conductor height for a vertical folded loop. The feed is at the
    center of the driven conductor.

    A vertical folded dipole is the horizontal folded dipole turned 90 degrees
    about its long axis, not a vertically polarized loop. The two long
    conductors stay horizontal, one above the other, and the end connectors are
    vertical. The loop lies in a vertical plane; its vertical extent is
    ``spacing_m`` and its top is ``height_m + spacing_m``.

    ``transformer_ratio`` is the ideal feed transformer ratio applied by the
    simulation link budget. It is not part of the NEC geometry. The default
    of 4:1 is the common balun for an equal-conductor folded dipole and remains
    editable for a 6:1 or other matching choice.
    """

    frequency_hz: float
    total_length_m: float
    height_m: float
    spacing_m: float = 0.1
    azimuth_deg: float = 0.0
    wire_radius_m: float = 0.001
    material: ConductorMaterial = COPPER
    ground: GroundModel = FREE_SPACE
    transformer_ratio: float = FOLDED_DIPOLE_REFERENCE_TRANSFORMER_RATIO
    orientation: DipoleOrientation = DipoleOrientation.HORIZONTAL

    def __post_init__(self) -> None:
        ensure_positive(self.frequency_hz, name="frequency_hz")
        ensure_positive(self.total_length_m, name="total_length_m")
        ensure_non_negative(self.height_m, name="height_m")
        ensure_positive(self.spacing_m, name="spacing_m")
        ensure_positive(self.wire_radius_m, name="wire_radius_m")
        ensure_positive(self.transformer_ratio, name="transformer_ratio")
        object.__setattr__(
            self,
            "azimuth_deg",
            units.normalize_azimuth_degrees(self.azimuth_deg),
        )
        object.__setattr__(
            self,
            "orientation",
            DipoleOrientation(self.orientation),
        )

    @property
    def total_conductor_length_m(self) -> float:
        return 2.0 * self.total_length_m + 2.0 * self.spacing_m

    @property
    def top_height_m(self) -> float:
        """Return the highest conductor height above ground."""
        if self.orientation is DipoleOrientation.VERTICAL:
            return self.height_m + self.spacing_m
        return self.height_m

    def to_antenna(self, *, name: str = "Folded dipole") -> AntennaModel:
        half_length = self.total_length_m / 2.0
        half_spacing = self.spacing_m / 2.0
        angle = units.degrees_to_radians(self.azimuth_deg)
        direction_x = math.cos(angle)
        direction_y = math.sin(angle)
        perpendicular_x = -direction_y
        perpendicular_y = direction_x

        def point(u: float, v: float) -> Point3D:
            if self.orientation is DipoleOrientation.VERTICAL:
                # Keep the long conductors horizontal and stack them along Z.
                # v is the across-the-plane offset; the driven wire is lower.
                return Point3D(
                    x_m=u * direction_x,
                    y_m=u * direction_y,
                    z_m=self.height_m + half_spacing - v,
                )
            return Point3D(
                x_m=u * direction_x + v * perpendicular_x,
                y_m=u * direction_y + v * perpendicular_y,
                z_m=self.height_m,
            )

        start_driven = point(-half_length, half_spacing)
        end_driven = point(half_length, half_spacing)
        start_other = point(-half_length, -half_spacing)
        end_other = point(half_length, -half_spacing)

        wires = (
            Wire(
                id=DRIVEN_WIRE_ID,
                start=start_driven,
                end=end_driven,
                radius_m=self.wire_radius_m,
                material=self.material,
            ),
            Wire(
                id="folded-2",
                start=start_other,
                end=end_other,
                radius_m=self.wire_radius_m,
                material=self.material,
            ),
            Wire(
                id="end-start",
                start=start_driven,
                end=start_other,
                radius_m=self.wire_radius_m,
                material=self.material,
            ),
            Wire(
                id="end-end",
                start=end_driven,
                end=end_other,
                radius_m=self.wire_radius_m,
                material=self.material,
            ),
        )
        return AntennaModel(
            name=name,
            design_frequency_hz=self.frequency_hz,
            wires=wires,
            feed=FeedPoint(wire_id=DRIVEN_WIRE_ID, offset_m=half_length),
            environment=Environment(ground=self.ground),
        )
