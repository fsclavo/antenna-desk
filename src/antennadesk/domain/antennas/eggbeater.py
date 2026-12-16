# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Eggbeater (crossed full-wave loops) and turnstile (crossed dipoles).

The eggbeater presets follow the published M2 Antenna Systems
EB-432/RK70CM and EB-144/RK2M geometries: two orthogonal vertical full-wave
loops sharing the support/feed axis, with an optional eight-radial reflector
screen at 1/8 wavelength below the base. The turnstile preset follows Cebik's
50.5 MHz crossed horizontal dipole model with a 70 ohm quarter-wave phase
line. Proprietary commercial baluns/phasing harnesses are not modeled; the
canonical model uses an ideal quadrature feed.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from enum import StrEnum

from ..common import units
from ..common.units import ensure_non_negative, ensure_positive
from ..environment.environment import Environment
from ..environment.ground import FREE_SPACE, GroundModel
from .antenna import AntennaModel
from .feed import FeedPoint, Source
from .geometry import Point3D
from .materials import ALUMINUM, COPPER, ConductorMaterial
from .transmission_line import TransmissionLine
from .wire import Wire

ANTENNA_TYPE_EGGBEATER = "eggbeater"
EGGBEATER_LOOP_SEGMENTS = 16
EGGBEATER_LOOP_PREFIX = "eggbeater-loop-"
EGGBEATER_LOOP_FEED_PREFIX = "eggbeater-loop-feed-"
EGGBEATER_DIPOLE_ID_PREFIX = "eggbeater-dipole-"
EGGBEATER_REFLECTOR_ID_PREFIX = "eggbeater-reflector-"
EGGBEATER_PHASE_LINE_ID = "eggbeater-phase-line"
MIN_REFLECTOR_RADIALS = 1
MAX_REFLECTOR_RADIALS = 32
EGGBEATER_DEFAULT_WIRE_RADIUS_M = 0.00129413
EGGBEATER_DEFAULT_REFLECTOR_WIRE_RADIUS_M = 0.003175
EGGBEATER_DEFAULT_CROSSING_SEPARATION_M = 0.005

# M2 EB-432/RK70CM: #10 Copperweld loop elements 29-1/8 in; RK-70CM
# reflector 8 x 1/4 in x 9 in rods at the printed 1/8 wave (3.5 in) spacing.
M2_EB432_REFERENCE_FREQUENCY_HZ = 432_000_000.0
M2_EB432_BAND_LOW_HZ = 420_000_000.0
M2_EB432_BAND_HIGH_HZ = 450_000_000.0
M2_EB432_REFERENCE_LOOP_LENGTH_M = 29.125 * 0.0254
M2_EB432_REFERENCE_LOOP_DIAMETER_M = M2_EB432_REFERENCE_LOOP_LENGTH_M / math.pi
M2_EB432_REFERENCE_REFLECTOR_RADIAL_LENGTH_M = 9.0 * 0.0254
M2_EB432_REFERENCE_REFLECTOR_SPACING_M = 3.5 * 0.0254
M2_EB432_REFERENCE_WIRE_RADIUS_M = (0.1019 * 0.0254) / 2.0
M2_EB432_REFERENCE_REFLECTOR_COUNT = 8
M2_EB432_REFERENCE_HEIGHT_M = 2.0

# M2 EB-144/RK2M: manual gives 34 in H x 28 in W, #10 Copperweld loops and
# RK-2M reflector 8 x 1/4 in x 20 in rods at the printed 1/8 wave (~10 in)
# spacing; the loop wire cut length is omitted, so circumference is derived
# from the 28 in width and flagged as a derivation.
M2_EB144_REFERENCE_FREQUENCY_HZ = 145_000_000.0
M2_EB144_BAND_LOW_HZ = 144_000_000.0
M2_EB144_BAND_HIGH_HZ = 148_000_000.0
M2_EB144_REFERENCE_LOOP_DIAMETER_M = 28.0 * 0.0254
M2_EB144_REFERENCE_LOOP_LENGTH_M = math.pi * M2_EB144_REFERENCE_LOOP_DIAMETER_M
M2_EB144_REFERENCE_REFLECTOR_RADIAL_LENGTH_M = 20.0 * 0.0254
M2_EB144_REFERENCE_REFLECTOR_SPACING_M = 10.0 * 0.0254
M2_EB144_REFERENCE_WIRE_RADIUS_M = M2_EB432_REFERENCE_WIRE_RADIUS_M
M2_EB144_REFERENCE_REFLECTOR_COUNT = 8
M2_EB144_REFERENCE_HEIGHT_M = 2.0
M2_REFLECTOR_AZIMUTH_DEG = 22.5

# Cebik W4RNL 50.5 MHz dipole turnstile model: two 111.6 in horizontal
# dipoles, 0.44 in effective aluminum diameter, 0.005 lambda vertical
# crossing separation, 70 ohm 0.25 lambda phase line, 1 lambda above ground.
CEBIK_TURNSTILE_REFERENCE_FREQUENCY_HZ = 50_500_000.0
CEBIK_TURNSTILE_BAND_LOW_HZ = 49_500_000.0
CEBIK_TURNSTILE_BAND_HIGH_HZ = 51_500_000.0
CEBIK_TURNSTILE_REFERENCE_WAVELENGTH_M = units.wavelength_m(CEBIK_TURNSTILE_REFERENCE_FREQUENCY_HZ)
CEBIK_TURNSTILE_REFERENCE_DIPOLE_LENGTH_M = 111.6 * 0.0254
CEBIK_TURNSTILE_REFERENCE_WIRE_DIAMETER_M = 0.44 * 0.0254
CEBIK_TURNSTILE_REFERENCE_WIRE_RADIUS_M = CEBIK_TURNSTILE_REFERENCE_WIRE_DIAMETER_M / 2.0
CEBIK_TURNSTILE_REFERENCE_CROSSING_SEPARATION_M = 0.005 * CEBIK_TURNSTILE_REFERENCE_WAVELENGTH_M
CEBIK_TURNSTILE_REFERENCE_HEIGHT_M = CEBIK_TURNSTILE_REFERENCE_WAVELENGTH_M
CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_IMPEDANCE_OHM = 70.0
CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_VELOCITY_FACTOR = 1.0
CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_ELECTRICAL_DEG = 90.0


class EggbeaterVariant(StrEnum):
    """Variant geometry carried by the circular/omni family."""

    EGGBEATER = "eggbeater"
    TURNSTILE = "turnstile"

    @property
    def template_name(self) -> str:
        return "Eggbeater" if self is EggbeaterVariant.EGGBEATER else "Turnstile"

    @property
    def label_key(self) -> str:
        return f"eggbeater.variant.{self.value}"


class EggbeaterPreset(StrEnum):
    """Published reference geometries carried by the family."""

    EGGBEATER_70CM_M2 = "eggbeater_70cm_m2"
    EGGBEATER_2M_M2 = "eggbeater_2m_m2"
    TURNSTILE_6M_CEBIK = "turnstile_6m_cebik"

    @property
    def label_key(self) -> str:
        return f"eggbeater.preset.{self.value}"

    @property
    def variant(self) -> EggbeaterVariant:
        return _PRESET_GEOMETRY[self].variant

    @property
    def anchor_frequency_hz(self) -> float:
        return _PRESET_GEOMETRY[self].frequency_hz

    @property
    def default_wire_radius_m(self) -> float:
        return _PRESET_GEOMETRY[self].wire_radius_m

    @property
    def reference_band_hz(self) -> tuple[float, float]:
        return _PRESET_GEOMETRY[self].reference_band_hz


@dataclass(frozen=True, slots=True)
class _ReferenceGeometry:
    variant: EggbeaterVariant
    frequency_hz: float
    reference_band_hz: tuple[float, float]
    height_m: float
    loop_circumference_m: float
    reflector_enabled: bool
    reflector_radial_count: int
    reflector_radial_length_m: float
    reflector_spacing_m: float
    reflector_wire_radius_m: float
    dipole_length_m: float
    phase_line_impedance_ohm: float
    phase_line_velocity_factor: float
    phase_line_electrical_length_deg: float
    crossing_separation_m: float
    ideal_source_amplitude_ratio: float
    ideal_source_phase_deg: float
    wire_radius_m: float
    material: ConductorMaterial


_PRESET_GEOMETRY: dict[EggbeaterPreset, _ReferenceGeometry] = {
    EggbeaterPreset.EGGBEATER_70CM_M2: _ReferenceGeometry(
        variant=EggbeaterVariant.EGGBEATER,
        frequency_hz=M2_EB432_REFERENCE_FREQUENCY_HZ,
        reference_band_hz=(M2_EB432_BAND_LOW_HZ, M2_EB432_BAND_HIGH_HZ),
        height_m=M2_EB432_REFERENCE_HEIGHT_M,
        loop_circumference_m=M2_EB432_REFERENCE_LOOP_LENGTH_M,
        reflector_enabled=True,
        reflector_radial_count=M2_EB432_REFERENCE_REFLECTOR_COUNT,
        reflector_radial_length_m=M2_EB432_REFERENCE_REFLECTOR_RADIAL_LENGTH_M,
        reflector_spacing_m=M2_EB432_REFERENCE_REFLECTOR_SPACING_M,
        reflector_wire_radius_m=EGGBEATER_DEFAULT_REFLECTOR_WIRE_RADIUS_M,
        dipole_length_m=CEBIK_TURNSTILE_REFERENCE_DIPOLE_LENGTH_M,
        phase_line_impedance_ohm=CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_IMPEDANCE_OHM,
        phase_line_velocity_factor=CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_VELOCITY_FACTOR,
        phase_line_electrical_length_deg=CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_ELECTRICAL_DEG,
        crossing_separation_m=EGGBEATER_DEFAULT_CROSSING_SEPARATION_M,
        ideal_source_amplitude_ratio=1.0,
        ideal_source_phase_deg=-90.0,
        wire_radius_m=M2_EB432_REFERENCE_WIRE_RADIUS_M,
        material=COPPER,
    ),
    EggbeaterPreset.EGGBEATER_2M_M2: _ReferenceGeometry(
        variant=EggbeaterVariant.EGGBEATER,
        frequency_hz=M2_EB144_REFERENCE_FREQUENCY_HZ,
        reference_band_hz=(M2_EB144_BAND_LOW_HZ, M2_EB144_BAND_HIGH_HZ),
        height_m=M2_EB144_REFERENCE_HEIGHT_M,
        loop_circumference_m=M2_EB144_REFERENCE_LOOP_LENGTH_M,
        reflector_enabled=True,
        reflector_radial_count=M2_EB144_REFERENCE_REFLECTOR_COUNT,
        reflector_radial_length_m=M2_EB144_REFERENCE_REFLECTOR_RADIAL_LENGTH_M,
        reflector_spacing_m=M2_EB144_REFERENCE_REFLECTOR_SPACING_M,
        reflector_wire_radius_m=EGGBEATER_DEFAULT_REFLECTOR_WIRE_RADIUS_M,
        dipole_length_m=CEBIK_TURNSTILE_REFERENCE_DIPOLE_LENGTH_M,
        phase_line_impedance_ohm=CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_IMPEDANCE_OHM,
        phase_line_velocity_factor=CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_VELOCITY_FACTOR,
        phase_line_electrical_length_deg=CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_ELECTRICAL_DEG,
        crossing_separation_m=EGGBEATER_DEFAULT_CROSSING_SEPARATION_M,
        ideal_source_amplitude_ratio=1.0,
        ideal_source_phase_deg=-90.0,
        wire_radius_m=M2_EB144_REFERENCE_WIRE_RADIUS_M,
        material=COPPER,
    ),
    EggbeaterPreset.TURNSTILE_6M_CEBIK: _ReferenceGeometry(
        variant=EggbeaterVariant.TURNSTILE,
        frequency_hz=CEBIK_TURNSTILE_REFERENCE_FREQUENCY_HZ,
        reference_band_hz=(
            CEBIK_TURNSTILE_BAND_LOW_HZ,
            CEBIK_TURNSTILE_BAND_HIGH_HZ,
        ),
        height_m=CEBIK_TURNSTILE_REFERENCE_HEIGHT_M,
        loop_circumference_m=M2_EB432_REFERENCE_LOOP_LENGTH_M,
        reflector_enabled=False,
        reflector_radial_count=M2_EB432_REFERENCE_REFLECTOR_COUNT,
        reflector_radial_length_m=M2_EB432_REFERENCE_REFLECTOR_RADIAL_LENGTH_M,
        reflector_spacing_m=M2_EB432_REFERENCE_REFLECTOR_SPACING_M,
        reflector_wire_radius_m=EGGBEATER_DEFAULT_REFLECTOR_WIRE_RADIUS_M,
        dipole_length_m=CEBIK_TURNSTILE_REFERENCE_DIPOLE_LENGTH_M,
        phase_line_impedance_ohm=CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_IMPEDANCE_OHM,
        phase_line_velocity_factor=CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_VELOCITY_FACTOR,
        phase_line_electrical_length_deg=CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_ELECTRICAL_DEG,
        crossing_separation_m=CEBIK_TURNSTILE_REFERENCE_CROSSING_SEPARATION_M,
        ideal_source_amplitude_ratio=1.0,
        ideal_source_phase_deg=-90.0,
        wire_radius_m=CEBIK_TURNSTILE_REFERENCE_WIRE_RADIUS_M,
        material=ALUMINUM,
    ),
}

EGGBEATER_PRESET_ORDER = (
    EggbeaterPreset.EGGBEATER_70CM_M2,
    EggbeaterPreset.EGGBEATER_2M_M2,
    EggbeaterPreset.TURNSTILE_6M_CEBIK,
)


def eggbeater_loop_feed_wire_id(loop_index: int) -> str:
    return f"{EGGBEATER_LOOP_FEED_PREFIX}{loop_index}"


def eggbeater_loop_wire_id(loop_index: int, segment_index: int) -> str:
    return f"{EGGBEATER_LOOP_PREFIX}{loop_index}-{segment_index}"


def eggbeater_dipole_wire_id(dipole_index: int) -> str:
    return f"{EGGBEATER_DIPOLE_ID_PREFIX}{dipole_index}"


def eggbeater_reflector_wire_id(index: int) -> str:
    return f"{EGGBEATER_REFLECTOR_ID_PREFIX}{index}"


@dataclass(frozen=True, slots=True)
class EggbeaterParameters:
    """Crossed full-wave loops (eggbeater) or crossed horizontal dipoles.

    ``height_m`` is the loop base/feed height for an eggbeater and the mean
    crossing height for a turnstile. ``crossing_separation_m`` keeps the two
    orthogonal loops or dipoles from sharing a node in the canonical model; for
    the turnstile it is Cebik's 0.005 lambda modeling offset. The eggbeater
    model uses two ideal sources in quadrature (the proprietary commercial
    phasing harness is not modeled). The turnstile uses a lossless
    transmission line of the configured impedance and electrical length.
    """

    frequency_hz: float
    variant: EggbeaterVariant = EggbeaterVariant.EGGBEATER
    height_m: float = 2.0
    azimuth_deg: float = 0.0
    loop_circumference_m: float = M2_EB432_REFERENCE_LOOP_LENGTH_M
    reflector_enabled: bool = False
    reflector_radial_count: int = M2_EB432_REFERENCE_REFLECTOR_COUNT
    reflector_radial_length_m: float = M2_EB432_REFERENCE_REFLECTOR_RADIAL_LENGTH_M
    reflector_spacing_m: float = M2_EB432_REFERENCE_REFLECTOR_SPACING_M
    reflector_wire_radius_m: float = EGGBEATER_DEFAULT_REFLECTOR_WIRE_RADIUS_M
    reflector_azimuth_deg: float = M2_REFLECTOR_AZIMUTH_DEG
    dipole_length_m: float = CEBIK_TURNSTILE_REFERENCE_DIPOLE_LENGTH_M
    phase_line_impedance_ohm: float = CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_IMPEDANCE_OHM
    phase_line_velocity_factor: float = CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_VELOCITY_FACTOR
    phase_line_electrical_length_deg: float = CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_ELECTRICAL_DEG
    crossing_separation_m: float = EGGBEATER_DEFAULT_CROSSING_SEPARATION_M
    ideal_source_amplitude_ratio: float = 1.0
    ideal_source_phase_deg: float = -90.0
    wire_radius_m: float = EGGBEATER_DEFAULT_WIRE_RADIUS_M
    material: ConductorMaterial = COPPER
    ground: GroundModel = FREE_SPACE

    def __post_init__(self) -> None:
        ensure_positive(self.frequency_hz, name="frequency_hz")
        ensure_non_negative(self.height_m, name="height_m")
        ensure_positive(self.wire_radius_m, name="wire_radius_m")
        ensure_positive(self.crossing_separation_m, name="crossing_separation_m")
        if self.crossing_separation_m <= 2.0 * self.wire_radius_m:
            raise ValueError("crossing_separation_m must exceed the conductor diameter")
        ensure_positive(self.reflector_wire_radius_m, name="reflector_wire_radius_m")
        object.__setattr__(self, "variant", EggbeaterVariant(self.variant))
        object.__setattr__(
            self,
            "azimuth_deg",
            units.normalize_azimuth_degrees(self.azimuth_deg),
        )
        object.__setattr__(
            self,
            "reflector_azimuth_deg",
            units.normalize_azimuth_degrees(self.reflector_azimuth_deg),
        )
        if not math.isfinite(self.ideal_source_phase_deg):
            raise ValueError("ideal_source_phase_deg must be finite")
        ensure_positive(self.ideal_source_amplitude_ratio, name="ideal_source_amplitude_ratio")
        ensure_positive(
            self.phase_line_impedance_ohm,
            name="phase_line_impedance_ohm",
        )
        ensure_positive(
            self.phase_line_velocity_factor,
            name="phase_line_velocity_factor",
        )
        if self.phase_line_velocity_factor > 1.0:
            raise ValueError("phase_line_velocity_factor must not exceed 1")
        if not 0.0 < self.phase_line_electrical_length_deg < 360.0:
            raise ValueError("phase_line_electrical_length_deg must be between 0 and 360 degrees")
        if self.variant is EggbeaterVariant.EGGBEATER:
            ensure_positive(self.loop_circumference_m, name="loop_circumference_m")
            if self.loop_circumference_m <= 2.0 * math.pi * self.wire_radius_m:
                raise ValueError("loop_circumference_m must exceed the conductor circumference")
            if not MIN_REFLECTOR_RADIALS <= self.reflector_radial_count <= MAX_REFLECTOR_RADIALS:
                raise ValueError(
                    f"reflector_radial_count must be between {MIN_REFLECTOR_RADIALS} "
                    f"and {MAX_REFLECTOR_RADIALS}"
                )
            ensure_non_negative(
                self.reflector_radial_length_m,
                name="reflector_radial_length_m",
            )
            ensure_non_negative(self.reflector_spacing_m, name="reflector_spacing_m")
            if self.reflector_enabled:
                ensure_positive(
                    self.reflector_radial_length_m,
                    name="reflector_radial_length_m",
                )
                ensure_positive(self.reflector_spacing_m, name="reflector_spacing_m")
                if self.height_m <= self.reflector_spacing_m:
                    raise ValueError("reflector spacing must stay below the loop base height")
        else:
            if self.reflector_enabled:
                raise ValueError("turnstile does not support an eggbeater reflector")
            ensure_positive(self.dipole_length_m, name="dipole_length_m")
            if self.dipole_length_m <= 2.0 * self.wire_radius_m:
                raise ValueError("dipole_length_m must exceed the conductor diameter")
            if self.height_m <= self.crossing_separation_m / 2.0:
                raise ValueError("turnstile height must keep both dipoles above ground")

    @property
    def template_name(self) -> str:
        return "Eggbeater / Turnstile"

    @property
    def variant_name(self) -> str:
        return self.variant.template_name

    @property
    def is_eggbeater(self) -> bool:
        return self.variant is EggbeaterVariant.EGGBEATER

    @property
    def is_turnstile(self) -> bool:
        return self.variant is EggbeaterVariant.TURNSTILE

    @property
    def wavelength_m(self) -> float:
        return units.wavelength_m(self.frequency_hz)

    @property
    def loop_radius_m(self) -> float:
        """Circular-polygon radius that preserves the published wire length."""

        step = 2.0 * math.pi / EGGBEATER_LOOP_SEGMENTS
        return self.loop_circumference_m / (2.0 * EGGBEATER_LOOP_SEGMENTS * math.sin(step / 2.0))

    @property
    def loop_diameter_m(self) -> float:
        return self.loop_circumference_m / math.pi

    @property
    def phase_line_length_m(self) -> float:
        return (
            self.phase_line_electrical_length_deg
            / 360.0
            * self.wavelength_m
            * self.phase_line_velocity_factor
        )

    @property
    def reflector_plane_height_m(self) -> float:
        return self.height_m - self.reflector_spacing_m

    @property
    def radial_count(self) -> int:
        return self.reflector_radial_count if self.reflector_enabled else 0

    @property
    def total_reflector_wire_length_m(self) -> float:
        if not self.reflector_enabled:
            return 0.0
        return self.reflector_radial_count * self.reflector_radial_length_m

    @property
    def total_conductor_length_m(self) -> float:
        if self.is_turnstile:
            return 2.0 * self.dipole_length_m
        return 2.0 * self.loop_circumference_m + self.total_reflector_wire_length_m

    @property
    def loop_top_height_m(self) -> float:
        step = 2.0 * math.pi / EGGBEATER_LOOP_SEGMENTS
        radius = self.loop_radius_m
        top_above_base = radius * (1.0 + math.cos(step / 2.0))
        return self.height_m + self.crossing_separation_m + top_above_base

    @property
    def top_height_m(self) -> float:
        if self.is_turnstile:
            return self.height_m + self.crossing_separation_m / 2.0
        return self.loop_top_height_m

    @property
    def managed_load_ids(self) -> frozenset[str]:
        return frozenset()

    def loop_points(self, loop_index: int) -> tuple[Point3D, ...]:
        """Return the circular-polygon vertices for loop 1 or loop 2."""

        if not 1 <= loop_index <= 2:
            raise ValueError("eggbeater loop index must be 1 or 2")
        step = 2.0 * math.pi / EGGBEATER_LOOP_SEGMENTS
        radius = self.loop_radius_m
        center_z = self.height_m + (loop_index - 1) * self.crossing_separation_m + radius
        loop_azimuth = self.azimuth_deg + (loop_index - 1) * 90.0
        angle = units.degrees_to_radians(loop_azimuth)
        direction_x = math.cos(angle)
        direction_y = math.sin(angle)
        points: list[Point3D] = []
        for index in range(EGGBEATER_LOOP_SEGMENTS):
            theta = -math.pi / 2.0 + (index + 0.5) * step
            horizontal = radius * math.cos(theta)
            points.append(
                Point3D(
                    x_m=horizontal * direction_x,
                    y_m=horizontal * direction_y,
                    z_m=center_z + radius * math.sin(theta),
                )
            )
        return tuple(points)

    def to_antenna(self, *, name: str | None = None) -> AntennaModel:
        if self.is_turnstile:
            return self._turnstile_model(name=name)
        return self._eggbeater_model(name=name)

    def _eggbeater_model(self, *, name: str | None) -> AntennaModel:
        wires: list[Wire] = []
        for loop_index in (1, 2):
            points = self.loop_points(loop_index)
            count = len(points)
            for index in range(count - 1):
                wires.append(
                    Wire(
                        id=eggbeater_loop_wire_id(loop_index, index + 1),
                        start=points[index],
                        end=points[index + 1],
                        radius_m=self.wire_radius_m,
                        material=self.material,
                    )
                )
            wires.append(
                Wire(
                    id=eggbeater_loop_feed_wire_id(loop_index),
                    start=points[-1],
                    end=points[0],
                    radius_m=self.wire_radius_m,
                    material=self.material,
                )
            )
        if self.reflector_enabled:
            reflector_z = self.reflector_plane_height_m
            center = Point3D(x_m=0.0, y_m=0.0, z_m=reflector_z)
            for index in range(self.reflector_radial_count):
                angle = math.radians(
                    self.reflector_azimuth_deg + index * 360.0 / self.reflector_radial_count
                )
                wires.append(
                    Wire(
                        id=eggbeater_reflector_wire_id(index + 1),
                        start=center,
                        end=Point3D(
                            x_m=self.reflector_radial_length_m * math.cos(angle),
                            y_m=self.reflector_radial_length_m * math.sin(angle),
                            z_m=reflector_z,
                        ),
                        radius_m=self.reflector_wire_radius_m,
                        material=self.material,
                    )
                )
        primary_feed_wire = eggbeater_loop_feed_wire_id(1)
        primary_length = next(wire.length_m for wire in wires if wire.id == primary_feed_wire)
        secondary_feed_wire = eggbeater_loop_feed_wire_id(2)
        secondary_length = next(wire.length_m for wire in wires if wire.id == secondary_feed_wire)
        return AntennaModel(
            name=name or self.template_name,
            design_frequency_hz=self.frequency_hz,
            wires=tuple(wires),
            feed=FeedPoint(primary_feed_wire, primary_length / 2.0),
            environment=Environment(ground=self.ground),
            sources=(
                Source(
                    wire_id=secondary_feed_wire,
                    offset_m=secondary_length / 2.0,
                    amplitude=self.ideal_source_amplitude_ratio,
                    phase_deg=self.ideal_source_phase_deg,
                ),
            ),
        )

    def _turnstile_model(self, *, name: str | None) -> AntennaModel:
        angle = units.degrees_to_radians(self.azimuth_deg)
        half = self.dipole_length_m / 2.0
        first_z = self.height_m - self.crossing_separation_m / 2.0
        second_z = self.height_m + self.crossing_separation_m / 2.0

        def arm_point(azimuth_rad: float, local_x: float, z_m: float) -> Point3D:
            direction_x = math.cos(azimuth_rad)
            direction_y = math.sin(azimuth_rad)
            return Point3D(
                x_m=local_x * direction_x,
                y_m=local_x * direction_y,
                z_m=z_m,
            )

        first_wire_id = eggbeater_dipole_wire_id(1)
        second_wire_id = eggbeater_dipole_wire_id(2)
        first = Wire(
            id=first_wire_id,
            start=arm_point(angle, -half, first_z),
            end=arm_point(angle, half, first_z),
            radius_m=self.wire_radius_m,
            material=self.material,
        )
        second = Wire(
            id=second_wire_id,
            start=arm_point(angle + math.pi / 2.0, -half, second_z),
            end=arm_point(angle + math.pi / 2.0, half, second_z),
            radius_m=self.wire_radius_m,
            material=self.material,
        )
        return AntennaModel(
            name=name or self.template_name,
            design_frequency_hz=self.frequency_hz,
            wires=(first, second),
            feed=FeedPoint(first_wire_id, half),
            environment=Environment(ground=self.ground),
            transmission_lines=(
                TransmissionLine(
                    id=EGGBEATER_PHASE_LINE_ID,
                    start_wire_id=first_wire_id,
                    start_offset_m=half,
                    end_wire_id=second_wire_id,
                    end_offset_m=half,
                    characteristic_impedance_ohm=self.phase_line_impedance_ohm,
                    length_m=self.phase_line_length_m,
                    velocity_factor=self.phase_line_velocity_factor,
                ),
            ),
        )


def eggbeater_parameters(
    preset: EggbeaterPreset = EggbeaterPreset.EGGBEATER_70CM_M2,
    *,
    frequency_hz: float | None = None,
    height_m: float | None = None,
    azimuth_deg: float = 0.0,
    wire_radius_m: float | None = None,
    material: ConductorMaterial | None = None,
    ground: GroundModel = FREE_SPACE,
) -> EggbeaterParameters:
    """Return a published eggbeater or turnstile reference geometry.

    Geometry stays fixed within the published reference band and is scaled
    around the anchor frequency outside that band as a documented starting
    point. The 2 m eggbeater circumference is derived from the published
    28-inch overall loop width because the manual omits the cut length.
    """

    key = EggbeaterPreset(preset)
    reference = _PRESET_GEOMETRY[key]
    target = reference.frequency_hz if frequency_hz is None else frequency_hz
    ensure_positive(target, name="frequency_hz")
    low, high = reference.reference_band_hz
    scale = 1.0 if low <= target <= high else reference.frequency_hz / target
    return EggbeaterParameters(
        frequency_hz=target,
        variant=reference.variant,
        height_m=(reference.height_m * scale if height_m is None else height_m),
        azimuth_deg=azimuth_deg,
        loop_circumference_m=reference.loop_circumference_m * scale,
        reflector_enabled=reference.reflector_enabled,
        reflector_radial_count=reference.reflector_radial_count,
        reflector_radial_length_m=reference.reflector_radial_length_m * scale,
        reflector_spacing_m=reference.reflector_spacing_m * scale,
        reflector_wire_radius_m=reference.reflector_wire_radius_m,
        reflector_azimuth_deg=M2_REFLECTOR_AZIMUTH_DEG,
        dipole_length_m=reference.dipole_length_m * scale,
        phase_line_impedance_ohm=reference.phase_line_impedance_ohm,
        phase_line_velocity_factor=reference.phase_line_velocity_factor,
        phase_line_electrical_length_deg=reference.phase_line_electrical_length_deg,
        crossing_separation_m=reference.crossing_separation_m,
        ideal_source_amplitude_ratio=reference.ideal_source_amplitude_ratio,
        ideal_source_phase_deg=reference.ideal_source_phase_deg,
        wire_radius_m=(reference.wire_radius_m if wire_radius_m is None else wire_radius_m),
        material=material if material is not None else reference.material,
        ground=ground,
    )


def eggbeater_supported_presets_for_variant(
    variant: EggbeaterVariant,
) -> tuple[EggbeaterPreset, ...]:
    return tuple(preset for preset in EGGBEATER_PRESET_ORDER if preset.variant is variant)


def validate_eggbeater_separation(parameters: EggbeaterParameters) -> None:
    """Raise when a tuned separation would touch the conductors."""

    if parameters.crossing_separation_m <= 2.0 * parameters.wire_radius_m:
        raise ValueError("crossing_separation_m must exceed the conductor diameter")


__all__ = [
    "ANTENNA_TYPE_EGGBEATER",
    "CEBIK_TURNSTILE_REFERENCE_FREQUENCY_HZ",
    "EGGBEATER_DEFAULT_WIRE_RADIUS_M",
    "EGGBEATER_DIPOLE_ID_PREFIX",
    "EGGBEATER_LOOP_SEGMENTS",
    "EGGBEATER_PRESET_ORDER",
    "M2_EB144_REFERENCE_LOOP_LENGTH_M",
    "M2_EB432_REFERENCE_LOOP_LENGTH_M",
    "EggbeaterParameters",
    "EggbeaterPreset",
    "EggbeaterVariant",
    "eggbeater_dipole_wire_id",
    "eggbeater_loop_feed_wire_id",
    "eggbeater_loop_wire_id",
    "eggbeater_parameters",
    "eggbeater_reflector_wire_id",
    "eggbeater_supported_presets_for_variant",
]
