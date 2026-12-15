# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Generic 2-4 band trapped vertical with ideal parallel LC traps.

The two published constructive anchors are the I3RKE 40/20 m vertical
(lower 5.1 m, upper 2.0 m, 10.3 uH / 12 pF trap, 2 x 5.1 m plus 2 x 10.4 m
elevated radials) and the Antentop #006 4B-W3DZZ 40/20/15/10 m vertical
(A 5.1 m, B 3.2 m, 5.1 uH / 25 pF trap, four 10.5 m counterpoises labelled at
45 degrees to ground). The family is generic and does not model commercial base
matching networks or brand geometry.
"""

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
from .load import ParallelLoad, SeriesLoad
from .materials import ALUMINUM, ConductorMaterial
from .vertical import MAX_RADIALS, MAX_TOP_HAT_WIRES
from .wire import Wire

ANTENNA_TYPE_TRAPPED_VERTICAL = "trapped_vertical"
TRAPPED_VERTICAL_RADIATOR_ID = "trapped-vertical-radiator"
TRAPPED_VERTICAL_TRAP_PREFIX = "trapped-vertical-trap-"
TRAPPED_VERTICAL_LOADING_COIL_ID = "trapped-vertical-loading-coil"
TRAPPED_VERTICAL_RADIAL_PREFIX = "trapped-vertical-radial-"
TRAPPED_VERTICAL_TOP_HAT_PREFIX = "trapped-vertical-top-hat-"
MIN_BANDS = 2
MAX_BANDS = 4
MIN_TRAPS = 1
MAX_TRAPS = 3
TRAPPED_VERTICAL_DEFAULT_WIRE_RADIUS_M = 0.001

# I3RKE 40/20 m published constructed/tuned vertical.
I3RKE_REFERENCE_LOWER_SECTION_M = 5.1
I3RKE_REFERENCE_UPPER_SECTION_M = 2.0
I3RKE_REFERENCE_TRAP_POSITION_M = I3RKE_REFERENCE_LOWER_SECTION_M
I3RKE_REFERENCE_TRAP_INDUCTANCE_H = 10.3e-6
I3RKE_REFERENCE_TRAP_CAPACITANCE_F = 12e-12
I3RKE_REFERENCE_TRAP_FREQUENCY_HZ = 14_200_000.0
I3RKE_REFERENCE_BASE_HEIGHT_M = 2.0
I3RKE_REFERENCE_BANDS_HZ = (7_100_000.0, 14_200_000.0)
I3RKE_REFERENCE_BAND_IDS = ("40m", "20m")
I3RKE_REFERENCE_RADIALS = ((2, 5.1, 0.0, 14_200_000.0), (2, 10.4, 90.0, 7_100_000.0))

# Antentop #006 Figure 5 / K2GU 4B-W3DZZ 40/20/15/10 m one-trap vertical.
K2GU_REFERENCE_SECTION_A_M = 5.1
K2GU_REFERENCE_SECTION_B_M = 3.2
K2GU_REFERENCE_TRAP_POSITION_M = K2GU_REFERENCE_SECTION_A_M
K2GU_REFERENCE_TRAP_INDUCTANCE_H = 5.1e-6
K2GU_REFERENCE_TRAP_CAPACITANCE_F = 25e-12
K2GU_REFERENCE_TRAP_FREQUENCY_HZ = 14_200_000.0
K2GU_REFERENCE_RADIAL_LENGTH_M = 10.5
K2GU_REFERENCE_RADIAL_DROOP_DEG = 45.0
# The Figure 5 caption says the four 10.5 m counterpoises are placed at 45
# degrees to ground, but does not print a base height. This derived height
# places the radial tips at z = 0 for the canonical preset.
K2GU_REFERENCE_BASE_HEIGHT_M = K2GU_REFERENCE_RADIAL_LENGTH_M * math.sin(
    math.radians(K2GU_REFERENCE_RADIAL_DROOP_DEG)
)
K2GU_REFERENCE_BANDS_HZ = (7_100_000.0, 14_200_000.0, 21_200_000.0, 28_500_000.0)
K2GU_REFERENCE_BAND_IDS = ("40m", "20m", "15m", "10m")


class TrappedVerticalPreset(StrEnum):
    """Published generic reference geometries carried by the family."""

    TWO_BAND_40_20 = "two_band_40_20"
    FOUR_BAND_40_20_15_10 = "four_band_40_20_15_10"

    @property
    def label_key(self) -> str:
        return f"trapped_vertical.preset.{self.value}"

    @property
    def band_frequencies_hz(self) -> tuple[float, ...]:
        return _PRESET_DATA[self].band_frequencies_hz

    @property
    def band_ids(self) -> tuple[str, ...]:
        return _PRESET_DATA[self].band_ids

    @property
    def default_wire_radius_m(self) -> float:
        return _PRESET_DATA[self].wire_radius_m


@dataclass(frozen=True, slots=True)
class TrappedVerticalTrap:
    """Ideal parallel RLC trap at a position above the vertical base node."""

    position_m: float
    inductance_h: float
    capacitance_f: float
    resistance_ohm: float = 0.0

    def __post_init__(self) -> None:
        ensure_positive(self.position_m, name="position_m")
        ensure_positive(self.inductance_h, name="inductance_h")
        ensure_positive(self.capacitance_f, name="capacitance_f")
        ensure_non_negative(self.resistance_ohm, name="resistance_ohm")
        if not math.isfinite(self.resistance_ohm):
            raise ValueError("resistance_ohm must be finite")

    @property
    def resonant_frequency_hz(self) -> float:
        return 1.0 / (2.0 * math.pi * math.sqrt(self.inductance_h * self.capacitance_f))


@dataclass(frozen=True, slots=True)
class TrappedVerticalRadialGroup:
    """One group of radial wires sharing a length and droop."""

    count: int
    length_m: float
    angle_deg: float = 0.0
    droop_deg: float = 0.0
    band_frequency_hz: float | None = None

    def __post_init__(self) -> None:
        if not 1 <= self.count <= MAX_RADIALS:
            raise ValueError(f"radial group count must be between 1 and {MAX_RADIALS}")
        ensure_positive(self.length_m, name="length_m")
        object.__setattr__(
            self,
            "angle_deg",
            units.normalize_azimuth_degrees(self.angle_deg),
        )
        if not 0.0 <= self.droop_deg < 90.0:
            raise ValueError("radial group droop_deg must be between 0 and 90 degrees")
        if self.band_frequency_hz is not None:
            ensure_positive(self.band_frequency_hz, name="band_frequency_hz")


@dataclass(frozen=True, slots=True)
class _ReferenceGeometry:
    band_frequencies_hz: tuple[float, ...]
    band_ids: tuple[str, ...]
    radiator_height_m: float
    base_height_m: float
    traps: tuple[TrappedVerticalTrap, ...]
    radial_groups: tuple[TrappedVerticalRadialGroup, ...]
    wire_radius_m: float


_PRESET_DATA: dict[TrappedVerticalPreset, _ReferenceGeometry] = {
    TrappedVerticalPreset.TWO_BAND_40_20: _ReferenceGeometry(
        band_frequencies_hz=I3RKE_REFERENCE_BANDS_HZ,
        band_ids=I3RKE_REFERENCE_BAND_IDS,
        radiator_height_m=(I3RKE_REFERENCE_LOWER_SECTION_M + I3RKE_REFERENCE_UPPER_SECTION_M),
        base_height_m=I3RKE_REFERENCE_BASE_HEIGHT_M,
        traps=(
            TrappedVerticalTrap(
                position_m=I3RKE_REFERENCE_TRAP_POSITION_M,
                inductance_h=I3RKE_REFERENCE_TRAP_INDUCTANCE_H,
                capacitance_f=I3RKE_REFERENCE_TRAP_CAPACITANCE_F,
            ),
        ),
        radial_groups=tuple(
            TrappedVerticalRadialGroup(
                count=count,
                length_m=length_m,
                angle_deg=angle_deg,
                band_frequency_hz=band_frequency_hz,
            )
            for count, length_m, angle_deg, band_frequency_hz in I3RKE_REFERENCE_RADIALS
        ),
        wire_radius_m=TRAPPED_VERTICAL_DEFAULT_WIRE_RADIUS_M,
    ),
    TrappedVerticalPreset.FOUR_BAND_40_20_15_10: _ReferenceGeometry(
        band_frequencies_hz=K2GU_REFERENCE_BANDS_HZ,
        band_ids=K2GU_REFERENCE_BAND_IDS,
        radiator_height_m=(K2GU_REFERENCE_SECTION_A_M + K2GU_REFERENCE_SECTION_B_M),
        base_height_m=K2GU_REFERENCE_BASE_HEIGHT_M,
        traps=(
            TrappedVerticalTrap(
                position_m=K2GU_REFERENCE_TRAP_POSITION_M,
                inductance_h=K2GU_REFERENCE_TRAP_INDUCTANCE_H,
                capacitance_f=K2GU_REFERENCE_TRAP_CAPACITANCE_F,
            ),
        ),
        radial_groups=(
            TrappedVerticalRadialGroup(
                count=4,
                length_m=K2GU_REFERENCE_RADIAL_LENGTH_M,
                angle_deg=0.0,
                droop_deg=K2GU_REFERENCE_RADIAL_DROOP_DEG,
            ),
        ),
        wire_radius_m=TRAPPED_VERTICAL_DEFAULT_WIRE_RADIUS_M,
    ),
}

TRAPPED_VERTICAL_PRESET_ORDER = (
    TrappedVerticalPreset.TWO_BAND_40_20,
    TrappedVerticalPreset.FOUR_BAND_40_20_15_10,
)


@dataclass(frozen=True, slots=True)
class TrappedVerticalParameters:
    """A generic 2-4 band vertical with ideal parallel LC traps."""

    band_frequencies_hz: tuple[float, ...]
    radiator_height_m: float
    base_height_m: float = 0.0
    traps: tuple[TrappedVerticalTrap, ...] = ()
    radial_groups: tuple[TrappedVerticalRadialGroup, ...] = ()
    wire_radius_m: float = TRAPPED_VERTICAL_DEFAULT_WIRE_RADIUS_M
    material: ConductorMaterial = ALUMINUM
    ground: GroundModel = FREE_SPACE
    top_hat_enabled: bool = False
    top_hat_radius_m: float = 0.0
    top_hat_wire_count: int = 0
    loading_coil_enabled: bool = False
    loading_coil_offset_m: float = 0.0
    loading_coil_inductance_h: float = 0.0
    loading_coil_resistance_ohm: float = 0.0

    def __post_init__(self) -> None:
        bands = tuple(float(value) for value in self.band_frequencies_hz)
        if not MIN_BANDS <= len(bands) <= MAX_BANDS:
            raise ValueError(f"band_frequencies_hz must contain {MIN_BANDS} to {MAX_BANDS} bands")
        for band in bands:
            ensure_positive(band, name="band_frequencies_hz")
        ordered = tuple(sorted(bands))
        if any(
            math.isclose(first, second, rel_tol=0.0, abs_tol=1e-6)
            for first, second in pairwise(ordered)
        ):
            raise ValueError("band_frequencies_hz must contain distinct frequencies")
        object.__setattr__(self, "band_frequencies_hz", ordered)
        ensure_positive(self.radiator_height_m, name="radiator_height_m")
        ensure_non_negative(self.base_height_m, name="base_height_m")
        ensure_positive(self.wire_radius_m, name="wire_radius_m")
        traps = tuple(self.traps)
        if not MIN_TRAPS <= len(traps) <= MAX_TRAPS:
            raise ValueError(f"traps must contain {MIN_TRAPS} to {MAX_TRAPS} traps")
        previous = 0.0
        for trap in traps:
            if trap.position_m <= previous:
                raise ValueError("trap positions must be strictly increasing")
            if trap.position_m >= self.radiator_height_m:
                raise ValueError("trap position must be below the radiator top")
            previous = trap.position_m
        object.__setattr__(self, "traps", traps)
        radial_groups = tuple(self.radial_groups)
        for group in radial_groups:
            if self.radial_tip_height_m(group) < -1e-9:
                raise ValueError("radial tips must stay at or above the ground plane")
        object.__setattr__(self, "radial_groups", radial_groups)
        ensure_non_negative(self.loading_coil_offset_m, name="loading_coil_offset_m")
        ensure_non_negative(
            self.loading_coil_inductance_h,
            name="loading_coil_inductance_h",
        )
        ensure_non_negative(
            self.loading_coil_resistance_ohm,
            name="loading_coil_resistance_ohm",
        )
        if self.loading_coil_enabled:
            ensure_positive(
                self.loading_coil_inductance_h,
                name="loading_coil_inductance_h",
            )
            if self.loading_coil_offset_m > self.radiator_height_m:
                raise ValueError("loading_coil_offset_m must not exceed radiator_height_m")
        ensure_non_negative(self.top_hat_radius_m, name="top_hat_radius_m")
        if not 0 <= self.top_hat_wire_count <= MAX_TOP_HAT_WIRES:
            raise ValueError(f"top_hat_wire_count must be between 0 and {MAX_TOP_HAT_WIRES}")
        if self.top_hat_enabled:
            ensure_positive(self.top_hat_radius_m, name="top_hat_radius_m")
            if self.top_hat_wire_count < 1:
                raise ValueError("top_hat_wire_count must be positive")

    @property
    def template_name(self) -> str:
        return "Trapped vertical"

    @property
    def frequency_hz(self) -> float:
        """Return the lowest declared band frequency for shared UI plumbing."""

        return self.band_frequencies_hz[0]

    @property
    def top_height_m(self) -> float:
        return self.base_height_m + self.radiator_height_m

    @property
    def radial_count(self) -> int:
        return sum(group.count for group in self.radial_groups)

    @property
    def trap_resonant_frequencies_hz(self) -> tuple[float, ...]:
        return tuple(trap.resonant_frequency_hz for trap in self.traps)

    @property
    def trap_load_ids(self) -> tuple[str, ...]:
        return tuple(
            f"{TRAPPED_VERTICAL_TRAP_PREFIX}{index}" for index in range(1, len(self.traps) + 1)
        )

    @property
    def managed_load_ids(self) -> frozenset[str]:
        return frozenset(
            {
                *self.trap_load_ids,
                TRAPPED_VERTICAL_LOADING_COIL_ID,
            }
        )

    @property
    def total_radial_wire_length_m(self) -> float:
        return sum(group.count * group.length_m for group in self.radial_groups)

    @property
    def total_conductor_length_m(self) -> float:
        top_hat = self.top_hat_wire_count * self.top_hat_radius_m if self.top_hat_enabled else 0.0
        return self.radiator_height_m + self.total_radial_wire_length_m + top_hat

    def radial_tip_height_m(self, group: TrappedVerticalRadialGroup) -> float:
        return self.base_height_m - group.length_m * math.sin(math.radians(group.droop_deg))

    def max_radial_droop_deg(self, length_m: float) -> float:
        """Largest droop keeping a radial of ``length_m`` above the ground."""

        if length_m <= 0.0 or self.base_height_m <= 0.0:
            return 0.0
        ratio = min(self.base_height_m / length_m, 1.0) * (1.0 - 1e-6)
        return max(0.0, min(math.degrees(math.asin(ratio)), 89.999))

    def to_antenna(self, *, name: str = "Trapped vertical") -> AntennaModel:
        base = Point3D(x_m=0.0, y_m=0.0, z_m=self.base_height_m)
        top = Point3D(x_m=0.0, y_m=0.0, z_m=self.top_height_m)
        wires: list[Wire] = [
            Wire(
                id=TRAPPED_VERTICAL_RADIATOR_ID,
                start=base,
                end=top,
                radius_m=self.wire_radius_m,
                material=self.material,
            )
        ]
        loads: list[ParallelLoad | SeriesLoad] = []
        for index, (trap, load_id) in enumerate(
            zip(self.traps, self.trap_load_ids, strict=True),
            start=1,
        ):
            del index
            loads.append(
                ParallelLoad(
                    id=load_id,
                    wire_id=TRAPPED_VERTICAL_RADIATOR_ID,
                    offset_m=trap.position_m,
                    resistance_ohm=trap.resistance_ohm,
                    inductance_h=trap.inductance_h,
                    capacitance_f=trap.capacitance_f,
                )
            )
        if self.loading_coil_enabled:
            loads.append(
                SeriesLoad(
                    id=TRAPPED_VERTICAL_LOADING_COIL_ID,
                    wire_id=TRAPPED_VERTICAL_RADIATOR_ID,
                    offset_m=self.loading_coil_offset_m,
                    resistance_ohm=self.loading_coil_resistance_ohm,
                    inductance_h=self.loading_coil_inductance_h,
                )
            )
        for group_index, group in enumerate(self.radial_groups, start=1):
            below = group.length_m * math.sin(math.radians(group.droop_deg))
            horizontal = group.length_m * math.cos(math.radians(group.droop_deg))
            for radial_index in range(group.count):
                angle = math.radians(group.angle_deg + radial_index * 360.0 / group.count)
                wires.append(
                    Wire(
                        id=(f"{TRAPPED_VERTICAL_RADIAL_PREFIX}{group_index}-{radial_index + 1}"),
                        start=base,
                        end=Point3D(
                            x_m=horizontal * math.cos(angle),
                            y_m=horizontal * math.sin(angle),
                            z_m=self.base_height_m - below,
                        ),
                        radius_m=self.wire_radius_m,
                        material=self.material,
                    )
                )
        if self.top_hat_enabled:
            step = 360.0 / self.top_hat_wire_count
            for index in range(self.top_hat_wire_count):
                angle = math.radians(index * step)
                wires.append(
                    Wire(
                        id=f"{TRAPPED_VERTICAL_TOP_HAT_PREFIX}{index + 1}",
                        start=top,
                        end=Point3D(
                            x_m=self.top_hat_radius_m * math.cos(angle),
                            y_m=self.top_hat_radius_m * math.sin(angle),
                            z_m=self.top_height_m,
                        ),
                        radius_m=self.wire_radius_m,
                        material=self.material,
                    )
                )
        return AntennaModel(
            name=name,
            design_frequency_hz=self.band_frequencies_hz[0],
            wires=tuple(wires),
            feed=FeedPoint(TRAPPED_VERTICAL_RADIATOR_ID, 0.0),
            environment=Environment(ground=self.ground),
            loads=tuple(loads),
        )


def trapped_vertical_parameters(
    preset: TrappedVerticalPreset = TrappedVerticalPreset.TWO_BAND_40_20,
    *,
    base_height_m: float | None = None,
    wire_radius_m: float | None = None,
    material: ConductorMaterial = ALUMINUM,
    ground: GroundModel = FREE_SPACE,
) -> TrappedVerticalParameters:
    """Return a published generic trapped-vertical preset geometry."""

    key = TrappedVerticalPreset(preset)
    reference = _PRESET_DATA[key]
    return TrappedVerticalParameters(
        band_frequencies_hz=reference.band_frequencies_hz,
        radiator_height_m=reference.radiator_height_m,
        base_height_m=(reference.base_height_m if base_height_m is None else base_height_m),
        traps=reference.traps,
        radial_groups=reference.radial_groups,
        wire_radius_m=(reference.wire_radius_m if wire_radius_m is None else wire_radius_m),
        material=material,
        ground=ground,
    )
