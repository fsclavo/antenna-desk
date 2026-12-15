# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Quagi: square-loop reflector/driver with linear directors on a boom."""

from __future__ import annotations

import math
from dataclasses import dataclass
from enum import StrEnum
from itertools import pairwise

from ..common import units
from ..common.units import ensure_non_negative, ensure_positive
from ..environment.environment import Environment
from ..environment.ground import FREE_SPACE, GroundModel
from .antenna import AntennaModel
from .feed import FeedPoint
from .geometry import Point3D
from .materials import ALUMINUM, ConductorMaterial
from .polarization import Polarization
from .wire import Wire

ANTENNA_TYPE_QUAGI = "quagi"
QUAGI_REFLECTOR_ID_PREFIX = "quagi-reflector-side-"
QUAGI_DRIVEN_ID_PREFIX = "quagi-driven-side-"
QUAGI_DIRECTOR_ID_PREFIX = "quagi-director-"
QUAGI_DEFAULT_FREQUENCY_HZ = 146_000_000.0
QUAGI_DEFAULT_HEIGHT_M = 10.0
QUAGI_HORIZONTAL_FEED_SIDE = 0
QUAGI_VERTICAL_FEED_SIDE = 1


def _inches(value: float) -> float:
    return value * 0.0254


def _mm(value: float) -> float:
    return value * 0.001


class QuagiPreset(StrEnum):
    """Published reference geometries carried by the family."""

    WB4WEN_7_2M = "wb4wen_7_2m"
    WB4WEN_8_2M = "wb4wen_8_2m"
    ARRL_7_2M = "arrl_7_2m"
    N6NB_8_2M_144_5 = "n6nb_8_2m_144_5"
    N6NB_8_2M_147 = "n6nb_8_2m_147"
    ARRL_15_70CM = "arrl_15_70cm"

    @property
    def label_key(self) -> str:
        return f"quagi.preset.{self.value}"

    @property
    def anchor_frequency_hz(self) -> float:
        return _PRESET_GEOMETRY[self].frequency_hz

    @property
    def default_loop_radius_m(self) -> float:
        return _PRESET_GEOMETRY[self].loop_radius_m

    @property
    def default_director_radius_m(self) -> float:
        return _PRESET_GEOMETRY[self].director_radius_m


@dataclass(frozen=True, slots=True)
class QuagiDirector:
    """One linear director ahead of the driven loop."""

    position_m: float
    length_m: float

    def __post_init__(self) -> None:
        ensure_positive(self.position_m, name="position_m")
        ensure_positive(self.length_m, name="length_m")


@dataclass(frozen=True, slots=True)
class _ReferenceGeometry:
    frequency_hz: float
    reflector_side_m: float
    driven_side_m: float
    driven_position_m: float
    directors: tuple[QuagiDirector, ...]
    loop_radius_m: float
    director_radius_m: float


def _wb4wen_directors(element_count: int) -> tuple[QuagiDirector, ...]:
    rows: tuple[tuple[float, float], ...] = (
        (_inches(36.369), _inches(35.126)),
        (_inches(67.200), _inches(34.076)),
        (_inches(83.492), _inches(34.076)),
        (_inches(107.769), _inches(34.076)),
        (_inches(132.109), _inches(34.076)),
    )
    if element_count == 8:
        rows = (*rows, (_inches(163.000), _inches(31.000)))
    return tuple(QuagiDirector(position_m=position, length_m=length) for position, length in rows)


def _n6nb_directors(
    positions_mm: tuple[float, ...],
    lengths_mm: tuple[float, ...],
) -> tuple[QuagiDirector, ...]:
    return tuple(
        QuagiDirector(position_m=_mm(position), length_m=_mm(length))
        for position, length in zip(positions_mm, lengths_mm, strict=True)
    )


_ARRL_432_DIRECTORS_INCHES = (
    (12.25, 11.75),
    (23.25, 11.6875),
    (29.125, 11.625),
    (37.875, 11.5625),
    (46.625, 11.5),
    (55.375, 11.4375),
    (67.375, 11.375),
    (79.375, 11.3125),
    (90.625, 11.3125),
    (102.125, 11.25),
    (111.3125, 11.1875),
    (123.6875, 11.125),
    (137.4375, 11.0625),
)

_PRESET_GEOMETRY: dict[QuagiPreset, _ReferenceGeometry] = {
    QuagiPreset.WB4WEN_7_2M: _ReferenceGeometry(
        frequency_hz=146_000_000.0,
        reflector_side_m=_inches(22.398),
        driven_side_m=_inches(21.400),
        driven_position_m=_inches(21.000),
        directors=_wb4wen_directors(7),
        loop_radius_m=_inches(0.125),
        director_radius_m=_inches(0.125),
    ),
    QuagiPreset.WB4WEN_8_2M: _ReferenceGeometry(
        frequency_hz=146_000_000.0,
        reflector_side_m=_inches(22.398),
        driven_side_m=_inches(21.300),
        driven_position_m=_inches(21.000),
        directors=_wb4wen_directors(8),
        loop_radius_m=_inches(0.125),
        director_radius_m=_inches(0.125),
    ),
    QuagiPreset.ARRL_7_2M: _ReferenceGeometry(
        frequency_hz=146_000_000.0,
        reflector_side_m=_inches(21.54),
        driven_side_m=_inches(21.20),
        driven_position_m=_inches(20.90),
        directors=tuple(
            QuagiDirector(position_m=_inches(position), length_m=_inches(length))
            for position, length in (
                (36.57, 35.86),
                (69.55, 35.50),
                (86.98, 35.12),
                (112.98, 34.74),
                (138.98, 34.36),
            )
        ),
        # Cebik's NEC-4 re-model used #14 AWG wire (0.0641 in diameter).
        loop_radius_m=_inches(0.0641 / 2.0),
        director_radius_m=_inches(0.0641 / 2.0),
    ),
    QuagiPreset.N6NB_8_2M_144_5: _ReferenceGeometry(
        frequency_hz=144_500_000.0,
        reflector_side_m=_mm(2200.0) / 4.0,
        driven_side_m=_mm(2083.0) / 4.0,
        driven_position_m=_mm(533.0),
        directors=_n6nb_directors(
            (933.0, 1771.0, 2216.0, 2879.0, 3542.0, 4205.0),
            (913.0, 908.2, 903.4, 898.6, 893.8, 889.0),
        ),
        # #12 solid copper conductor (2.052 mm diameter) and 1/8 in rod.
        loop_radius_m=0.002052 / 2.0,
        director_radius_m=_inches(0.0625),
    ),
    QuagiPreset.N6NB_8_2M_147: _ReferenceGeometry(
        frequency_hz=147_000_000.0,
        reflector_side_m=_mm(2159.0) / 4.0,
        driven_side_m=_mm(2032.0) / 4.0,
        driven_position_m=_mm(521.0),
        directors=_n6nb_directors(
            (912.0, 1738.0, 2173.0, 2824.0, 3475.0, 4126.0),
            (897.0, 892.2, 887.4, 882.6, 877.8, 873.0),
        ),
        loop_radius_m=0.002052 / 2.0,
        director_radius_m=_inches(0.0625),
    ),
    QuagiPreset.ARRL_15_70CM: _ReferenceGeometry(
        frequency_hz=432_000_000.0,
        reflector_side_m=_inches(28.0) / 4.0,
        driven_side_m=_inches(26.625) / 4.0,
        driven_position_m=_inches(7.0),
        directors=tuple(
            QuagiDirector(position_m=_inches(position), length_m=_inches(length))
            for position, length in _ARRL_432_DIRECTORS_INCHES
        ),
        loop_radius_m=0.002052 / 2.0,
        director_radius_m=_inches(0.0625),
    ),
}

QUAGI_PRESET_ORDER = (
    QuagiPreset.WB4WEN_7_2M,
    QuagiPreset.WB4WEN_8_2M,
    QuagiPreset.ARRL_7_2M,
    QuagiPreset.N6NB_8_2M_144_5,
    QuagiPreset.N6NB_8_2M_147,
    QuagiPreset.ARRL_15_70CM,
)


def quagi_minimum_height_m(
    preset: QuagiPreset = QuagiPreset.WB4WEN_7_2M,
    *,
    frequency_hz: float | None = None,
    polarization: Polarization = Polarization.HORIZONTAL,
) -> float:
    """Return the boom-center height where every element just clears ground."""

    key = QuagiPreset(preset)
    reference = _PRESET_GEOMETRY[key]
    target = reference.frequency_hz if frequency_hz is None else frequency_hz
    ensure_positive(target, name="frequency_hz")
    ratio = reference.frequency_hz / target
    half = max(reference.reflector_side_m, reference.driven_side_m) * ratio / 2.0
    if Polarization(polarization) is Polarization.VERTICAL:
        longest_director = max(director.length_m for director in reference.directors)
        half = max(half, longest_director * ratio / 2.0)
    return half


def quagi_parameters(
    preset: QuagiPreset = QuagiPreset.WB4WEN_7_2M,
    *,
    frequency_hz: float | None = None,
    height_m: float = QUAGI_DEFAULT_HEIGHT_M,
    azimuth_deg: float = 0.0,
    polarization: Polarization = Polarization.HORIZONTAL,
    loop_radius_m: float | None = None,
    director_radius_m: float | None = None,
    material: ConductorMaterial = ALUMINUM,
    ground: GroundModel = FREE_SPACE,
) -> QuagiParameters:
    """Return a published Quagi geometry, optionally scaled to a new frequency.

    Longitudinal dimensions scale as ``anchor / target``; the installation
    height is preserved and the conductor radii stay at their published
    construction values.  The reference table itself is the authority.
    """

    key = QuagiPreset(preset)
    reference = _PRESET_GEOMETRY[key]
    target = reference.frequency_hz if frequency_hz is None else frequency_hz
    ensure_positive(target, name="frequency_hz")
    ratio = reference.frequency_hz / target
    return QuagiParameters(
        frequency_hz=target,
        reflector_side_m=reference.reflector_side_m * ratio,
        driven_side_m=reference.driven_side_m * ratio,
        driven_position_m=reference.driven_position_m * ratio,
        directors=tuple(
            QuagiDirector(
                position_m=director.position_m * ratio,
                length_m=director.length_m * ratio,
            )
            for director in reference.directors
        ),
        height_m=height_m,
        azimuth_deg=azimuth_deg,
        polarization=polarization,
        loop_radius_m=(reference.loop_radius_m if loop_radius_m is None else loop_radius_m),
        director_radius_m=(
            reference.director_radius_m if director_radius_m is None else director_radius_m
        ),
        material=material,
        ground=ground,
    )


@dataclass(frozen=True, slots=True)
class QuagiParameters:
    """Square-loop reflector and driven element followed by linear directors.

    All element planes sit across a nonconductive boom. ``height_m`` is the
    boom/loop-center height above ground; the driven loop is fed directly at
    the midpoint of its bottom side for horizontal polarization or at the
    midpoint of its right side for vertical polarization. The feed is modeled
    as a delta-gap source on the closed loop. No separate matching network,
    balun, or metal-boom correction is included in the geometry.
    """

    frequency_hz: float
    reflector_side_m: float
    driven_side_m: float
    driven_position_m: float
    directors: tuple[QuagiDirector, ...]
    height_m: float = QUAGI_DEFAULT_HEIGHT_M
    azimuth_deg: float = 0.0
    polarization: Polarization = Polarization.HORIZONTAL
    loop_radius_m: float = 0.001
    director_radius_m: float = 0.001
    material: ConductorMaterial = ALUMINUM
    ground: GroundModel = FREE_SPACE

    def __post_init__(self) -> None:
        ensure_positive(self.frequency_hz, name="frequency_hz")
        ensure_positive(self.reflector_side_m, name="reflector_side_m")
        ensure_positive(self.driven_side_m, name="driven_side_m")
        ensure_positive(self.driven_position_m, name="driven_position_m")
        ensure_non_negative(self.height_m, name="height_m")
        ensure_positive(self.loop_radius_m, name="loop_radius_m")
        ensure_positive(self.director_radius_m, name="director_radius_m")
        directors = tuple(sorted(self.directors, key=lambda director: director.position_m))
        object.__setattr__(self, "directors", directors)
        if not directors:
            raise ValueError("a Quagi requires at least one director")
        if self.reflector_side_m <= 2.0 * self.loop_radius_m:
            raise ValueError("reflector_side_m must exceed the loop conductor diameter")
        if self.driven_side_m <= 2.0 * self.loop_radius_m:
            raise ValueError("driven_side_m must exceed the loop conductor diameter")
        if any(director.position_m <= self.driven_position_m for director in directors):
            raise ValueError("Quagi directors must sit ahead of the driven loop")
        clearance = 2.0 * max(self.loop_radius_m, self.director_radius_m)
        positions = (0.0, self.driven_position_m, *(director.position_m for director in directors))
        for previous, current in pairwise(positions):
            if current - previous <= clearance:
                raise ValueError("Quagi element spacing must exceed the conductor diameter")
        object.__setattr__(
            self,
            "azimuth_deg",
            units.normalize_azimuth_degrees(self.azimuth_deg),
        )
        object.__setattr__(self, "polarization", Polarization(self.polarization))
        if self.lowest_point_m <= 0.0:
            raise ValueError(
                "Quagi elements would extend below ground; increase height_m or "
                "reduce the loop/director size"
            )

    @property
    def template_name(self) -> str:
        return "Quagi"

    @property
    def wavelength_m(self) -> float:
        return units.wavelength_m(self.frequency_hz)

    @property
    def director_count(self) -> int:
        return len(self.directors)

    @property
    def element_count(self) -> int:
        return len(self.directors) + 2

    @property
    def boom_length_m(self) -> float:
        return self.directors[-1].position_m

    @property
    def feed_side_index(self) -> int:
        return (
            QUAGI_VERTICAL_FEED_SIDE
            if self.polarization is Polarization.VERTICAL
            else QUAGI_HORIZONTAL_FEED_SIDE
        )

    @property
    def feed_wire_id(self) -> str:
        return f"{QUAGI_DRIVEN_ID_PREFIX}{self.feed_side_index}"

    @property
    def feed_height_m(self) -> float:
        if self.polarization is Polarization.VERTICAL:
            return self.height_m
        return self.height_m - self.driven_side_m / 2.0

    @property
    def _vertical_half_extent_m(self) -> float:
        loop_half = max(self.reflector_side_m, self.driven_side_m) / 2.0
        if self.polarization is Polarization.VERTICAL:
            return max(loop_half, max(director.length_m for director in self.directors) / 2.0)
        return loop_half

    @property
    def lowest_point_m(self) -> float:
        return self.height_m - self._vertical_half_extent_m

    @property
    def top_height_m(self) -> float:
        return self.height_m + self._vertical_half_extent_m

    @property
    def total_conductor_length_m(self) -> float:
        loops = 4.0 * (self.reflector_side_m + self.driven_side_m)
        return loops + sum(director.length_m for director in self.directors)

    def to_antenna(self, *, name: str | None = None) -> AntennaModel:
        angle = units.degrees_to_radians(self.azimuth_deg)
        cos_angle = math.cos(angle)
        sin_angle = math.sin(angle)

        def point(local_x_m: float, local_y_m: float, z_m: float) -> Point3D:
            return Point3D(
                x_m=local_x_m * cos_angle - local_y_m * sin_angle,
                y_m=local_x_m * sin_angle + local_y_m * cos_angle,
                z_m=z_m,
            )

        wires: list[Wire] = []
        for position, side, prefix in (
            (0.0, self.reflector_side_m, QUAGI_REFLECTOR_ID_PREFIX),
            (self.driven_position_m, self.driven_side_m, QUAGI_DRIVEN_ID_PREFIX),
        ):
            half = side / 2.0
            bottom = self.height_m - half
            top = self.height_m + half
            corners = (
                (position, -half, bottom),
                (position, half, bottom),
                (position, half, top),
                (position, -half, top),
            )
            for side_index in range(4):
                start = corners[side_index]
                end = corners[(side_index + 1) % 4]
                wires.append(
                    Wire(
                        id=f"{prefix}{side_index}",
                        start=point(*start),
                        end=point(*end),
                        radius_m=self.loop_radius_m,
                        material=self.material,
                    )
                )
        for index, director in enumerate(self.directors, start=1):
            if self.polarization is Polarization.VERTICAL:
                start = (director.position_m, 0.0, self.height_m - director.length_m / 2.0)
                end = (director.position_m, 0.0, self.height_m + director.length_m / 2.0)
            else:
                start = (
                    director.position_m,
                    -director.length_m / 2.0,
                    self.height_m,
                )
                end = (
                    director.position_m,
                    director.length_m / 2.0,
                    self.height_m,
                )
            wires.append(
                Wire(
                    id=f"{QUAGI_DIRECTOR_ID_PREFIX}{index}",
                    start=point(*start),
                    end=point(*end),
                    radius_m=self.director_radius_m,
                    material=self.material,
                )
            )
        return AntennaModel(
            name=name or self.template_name,
            design_frequency_hz=self.frequency_hz,
            wires=tuple(wires),
            feed=FeedPoint(
                wire_id=self.feed_wire_id,
                offset_m=(self.driven_side_m / 2.0),
            ),
            environment=Environment(ground=self.ground),
        )
