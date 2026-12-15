# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""K9AY, Flag, and Pennant terminated receiving loops.

The family models one vertical-plane terminated wire loop fed through an
ideal transformer and loaded by a resistor (with optional series reactance).
K9AY is the grounded quasi-delta primary; Flag is a ground-independent
rectangle and Pennant a ground-independent triangle. The geometry follows the
accepted CW0 CW4 package: QST 1997 for K9AY and K6SE/WA1ION for Flag/Pennant.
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
from .feed import FeedPoint
from .geometry import Point3D
from .load import SeriesLoad
from .materials import COPPER, ConductorMaterial
from .wire import Wire

ANTENNA_TYPE_TERMINATED_LOOP = "terminated_loop"

# Wire identifiers are family-owned and stable for persistence, scene, and
# reporting contracts.
K9AY_FEED_LOWER_WIRE_ID = "terminated-loop-feed-lower"
K9AY_FEED_UPPER_WIRE_ID = "terminated-loop-feed-upper"
K9AY_TERMINATION_UPPER_WIRE_ID = "terminated-loop-termination-upper"
K9AY_TERMINATION_LOWER_WIRE_ID = "terminated-loop-termination-lower"
K9AY_GROUND_WIRE_ID = "terminated-loop-ground"

FLAG_FEED_WIRE_ID = "terminated-loop-feed-side"
FLAG_TOP_WIRE_ID = "terminated-loop-top"
FLAG_TERMINATION_WIRE_ID = "terminated-loop-termination-side"
FLAG_BOTTOM_WIRE_ID = "terminated-loop-bottom"

PENNANT_FEED_WIRE_ID = "terminated-loop-feed-side"
PENNANT_UPPER_WIRE_ID = "terminated-loop-upper-side"
PENNANT_LOWER_WIRE_ID = "terminated-loop-lower-side"

TERMINATED_LOOP_TERMINATION_LOAD_ID = "terminated-loop-termination-load"

# QST 1997 K9AY dimensions. The article's construction text leaves about a
# foot of ground rod above earth for the loop/relay attachment; the model
# places the base node there and adds a short vertical ground lead to the
# ground plane.
K9AY_REFERENCE_FREQUENCY_160M_HZ = 1_825_000.0
K9AY_REFERENCE_FREQUENCY_80M_HZ = 3_505_000.0
K9AY_REFERENCE_BAND_LOW_HZ = 1_800_000.0
K9AY_REFERENCE_BAND_HIGH_HZ = 4_000_000.0
K9AY_REFERENCE_WIDTH_M = 30.0 * 0.3048
K9AY_REFERENCE_TOP_HEIGHT_M = 25.0 * 0.3048
K9AY_REFERENCE_SIDE_CORNER_HEIGHT_M = 5.0 * 0.3048
K9AY_REFERENCE_BOTTOM_HEIGHT_M = 1.0 * 0.3048
K9AY_REFERENCE_WIRE_RADIUS_M = (1.628 / 1000.0) / 2.0  # #14 AWG copper
K9AY_REFERENCE_TRANSFORMER_RATIO = 9.0
K9AY_TERMINATION_160M_OHM = 390.0
K9AY_TERMINATION_80M_OHM = 560.0
K9AY_TERMINATION_COMPROMISE_OHM = 470.0

# K6SE QST July 2000 / WA1ION Flag and Pennant dimensions.
FLAG_REFERENCE_FREQUENCY_HZ = 1_825_000.0
FLAG_REFERENCE_BAND_LOW_HZ = 1_800_000.0
FLAG_REFERENCE_BAND_HIGH_HZ = 4_000_000.0
FLAG_REFERENCE_WIDTH_M = 29.0 * 0.3048
FLAG_REFERENCE_VERTICAL_HEIGHT_M = 14.0 * 0.3048
FLAG_REFERENCE_BOTTOM_HEIGHT_M = 2.0
FLAG_REFERENCE_WIRE_RADIUS_M = 0.001
FLAG_REFERENCE_TERMINATION_OHM = 900.0
FLAG_REFERENCE_TRANSFORMER_RATIO = 16.0

PENNANT_REFERENCE_WIDTH_M = FLAG_REFERENCE_WIDTH_M
PENNANT_REFERENCE_VERTICAL_HEIGHT_M = FLAG_REFERENCE_VERTICAL_HEIGHT_M
PENNANT_REFERENCE_BOTTOM_HEIGHT_M = FLAG_REFERENCE_BOTTOM_HEIGHT_M
PENNANT_REFERENCE_WIRE_RADIUS_M = FLAG_REFERENCE_WIRE_RADIUS_M
PENNANT_REFERENCE_TERMINATION_OHM = FLAG_REFERENCE_TERMINATION_OHM
PENNANT_REFERENCE_TRANSFORMER_RATIO = FLAG_REFERENCE_TRANSFORMER_RATIO

# The QST/K9AY FAQ upper-size limit used by the estimator/optimizer. The
# published 85 ft wire is 0.303 lambda at 3.505 MHz.
TERMINATED_LOOP_MAX_WIRE_LENGTH_LAMBDA = 0.31


class TerminatedLoopVariant(StrEnum):
    """The three catalog variants of the receiving-loop family."""

    K9AY = "k9ay"
    FLAG = "flag"
    PENNANT = "pennant"

    @property
    def template_name(self) -> str:
        if self is TerminatedLoopVariant.K9AY:
            return "K9AY"
        if self is TerminatedLoopVariant.FLAG:
            return "Flag"
        return "Pennant"

    @property
    def antenna_type(self) -> str:
        return ANTENNA_TYPE_TERMINATED_LOOP


class TerminatedLoopPreset(StrEnum):
    """Published reference geometries carried by the family."""

    K9AY_160M = "k9ay_160m"
    K9AY_80M = "k9ay_80m"
    FLAG_160M = "flag_160m"
    PENNANT_160M = "pennant_160m"

    @property
    def label_key(self) -> str:
        return f"terminated_loop.preset.{self.value}"

    @property
    def variant(self) -> TerminatedLoopVariant:
        return _PRESET_GEOMETRY[self].variant

    @property
    def anchor_frequency_hz(self) -> float:
        return _PRESET_GEOMETRY[self].frequency_hz

    @property
    def default_wire_radius_m(self) -> float:
        return _PRESET_GEOMETRY[self].wire_radius_m


@dataclass(frozen=True, slots=True)
class _ReferenceGeometry:
    variant: TerminatedLoopVariant
    frequency_hz: float
    width_m: float
    height_m: float
    bottom_height_m: float
    side_corner_height_m: float | None
    wire_radius_m: float
    termination_resistance_ohm: float
    transformer_ratio: float


_PRESET_GEOMETRY: dict[TerminatedLoopPreset, _ReferenceGeometry] = {
    TerminatedLoopPreset.K9AY_160M: _ReferenceGeometry(
        variant=TerminatedLoopVariant.K9AY,
        frequency_hz=K9AY_REFERENCE_FREQUENCY_160M_HZ,
        width_m=K9AY_REFERENCE_WIDTH_M,
        height_m=K9AY_REFERENCE_TOP_HEIGHT_M,
        bottom_height_m=K9AY_REFERENCE_BOTTOM_HEIGHT_M,
        side_corner_height_m=K9AY_REFERENCE_SIDE_CORNER_HEIGHT_M,
        wire_radius_m=K9AY_REFERENCE_WIRE_RADIUS_M,
        termination_resistance_ohm=K9AY_TERMINATION_160M_OHM,
        transformer_ratio=K9AY_REFERENCE_TRANSFORMER_RATIO,
    ),
    TerminatedLoopPreset.K9AY_80M: _ReferenceGeometry(
        variant=TerminatedLoopVariant.K9AY,
        frequency_hz=K9AY_REFERENCE_FREQUENCY_80M_HZ,
        width_m=K9AY_REFERENCE_WIDTH_M,
        height_m=K9AY_REFERENCE_TOP_HEIGHT_M,
        bottom_height_m=K9AY_REFERENCE_BOTTOM_HEIGHT_M,
        side_corner_height_m=K9AY_REFERENCE_SIDE_CORNER_HEIGHT_M,
        wire_radius_m=K9AY_REFERENCE_WIRE_RADIUS_M,
        termination_resistance_ohm=K9AY_TERMINATION_80M_OHM,
        transformer_ratio=K9AY_REFERENCE_TRANSFORMER_RATIO,
    ),
    TerminatedLoopPreset.FLAG_160M: _ReferenceGeometry(
        variant=TerminatedLoopVariant.FLAG,
        frequency_hz=FLAG_REFERENCE_FREQUENCY_HZ,
        width_m=FLAG_REFERENCE_WIDTH_M,
        height_m=FLAG_REFERENCE_BOTTOM_HEIGHT_M + FLAG_REFERENCE_VERTICAL_HEIGHT_M,
        bottom_height_m=FLAG_REFERENCE_BOTTOM_HEIGHT_M,
        side_corner_height_m=None,
        wire_radius_m=FLAG_REFERENCE_WIRE_RADIUS_M,
        termination_resistance_ohm=FLAG_REFERENCE_TERMINATION_OHM,
        transformer_ratio=FLAG_REFERENCE_TRANSFORMER_RATIO,
    ),
    TerminatedLoopPreset.PENNANT_160M: _ReferenceGeometry(
        variant=TerminatedLoopVariant.PENNANT,
        frequency_hz=FLAG_REFERENCE_FREQUENCY_HZ,
        width_m=PENNANT_REFERENCE_WIDTH_M,
        height_m=PENNANT_REFERENCE_BOTTOM_HEIGHT_M + PENNANT_REFERENCE_VERTICAL_HEIGHT_M,
        bottom_height_m=PENNANT_REFERENCE_BOTTOM_HEIGHT_M,
        side_corner_height_m=None,
        wire_radius_m=PENNANT_REFERENCE_WIRE_RADIUS_M,
        termination_resistance_ohm=PENNANT_REFERENCE_TERMINATION_OHM,
        transformer_ratio=PENNANT_REFERENCE_TRANSFORMER_RATIO,
    ),
}

TERMINATED_LOOP_PRESET_ORDER = (
    TerminatedLoopPreset.K9AY_160M,
    TerminatedLoopPreset.K9AY_80M,
    TerminatedLoopPreset.FLAG_160M,
    TerminatedLoopPreset.PENNANT_160M,
)


def _reference_band(variant: TerminatedLoopVariant) -> tuple[float, float]:
    if variant is TerminatedLoopVariant.K9AY:
        return K9AY_REFERENCE_BAND_LOW_HZ, K9AY_REFERENCE_BAND_HIGH_HZ
    return FLAG_REFERENCE_BAND_LOW_HZ, FLAG_REFERENCE_BAND_HIGH_HZ


def terminated_loop_parameters(
    preset: TerminatedLoopPreset = TerminatedLoopPreset.K9AY_160M,
    *,
    frequency_hz: float | None = None,
    bottom_height_m: float | None = None,
    azimuth_deg: float = 0.0,
    termination_resistance_ohm: float | None = None,
    termination_reactance_ohm: float = 0.0,
    transformer_ratio: float | None = None,
    wire_radius_m: float | None = None,
    material: ConductorMaterial = COPPER,
    ground: GroundModel = FREE_SPACE,
) -> TerminatedLoopParameters:
    """Return a published K9AY, Flag, or Pennant geometry.

    The published receiving loops cover 160 m and 80 m with fixed dimensions;
    they are not rescaled between those bands. Outside the 1.8-4.0 MHz
    reference range the loop dimensions are scaled around the preset anchor
    frequency as a heuristic starting point.
    """

    key = TerminatedLoopPreset(preset)
    reference = _PRESET_GEOMETRY[key]
    target = reference.frequency_hz if frequency_hz is None else frequency_hz
    ensure_positive(target, name="frequency_hz")
    low, high = _reference_band(reference.variant)
    scale = 1.0 if low <= target <= high else reference.frequency_hz / target
    width_m = reference.width_m * scale
    if reference.variant is TerminatedLoopVariant.K9AY:
        base = reference.bottom_height_m if bottom_height_m is None else bottom_height_m
        vertical = (reference.height_m - reference.bottom_height_m) * scale
        height_m = base + vertical
        side_corner_height_m: float | None = None
        if reference.side_corner_height_m is not None:
            side_fraction = (reference.side_corner_height_m - reference.bottom_height_m) / (
                reference.height_m - reference.bottom_height_m
            )
            side_corner_height_m = base + vertical * side_fraction
    else:
        vertical_height = (reference.height_m - reference.bottom_height_m) * scale
        base = reference.bottom_height_m if bottom_height_m is None else bottom_height_m
        height_m = base + vertical_height
        side_corner_height_m = None
    return TerminatedLoopParameters(
        variant=reference.variant,
        frequency_hz=target,
        width_m=width_m,
        height_m=height_m,
        bottom_height_m=base,
        side_corner_height_m=side_corner_height_m,
        azimuth_deg=azimuth_deg,
        termination_resistance_ohm=(
            reference.termination_resistance_ohm
            if termination_resistance_ohm is None
            else termination_resistance_ohm
        ),
        termination_reactance_ohm=termination_reactance_ohm,
        transformer_ratio=(
            reference.transformer_ratio if transformer_ratio is None else transformer_ratio
        ),
        wire_radius_m=(reference.wire_radius_m if wire_radius_m is None else wire_radius_m),
        material=material,
        ground=ground,
    )


@dataclass(frozen=True, slots=True)
class TerminatedLoopParameters:
    """One vertical-plane terminated receiving loop.

    ``height_m`` is the highest loop point above ground (the K9AY apex or the
    Flag/Pennant top wire). ``bottom_height_m`` is the lowest loop/base point
    above ground. ``width_m`` is the K9AY side-to-side span, the Flag width, or
    the Pennant apex distance from the vertical side. K9AY also stores the
    side-support corner height above ground in ``side_corner_height_m`` and is
    grounded at its base node; Flag and Pennant are ground-independent loops.
    ``transformer_ratio`` is the antenna-to-line impedance ratio (9 for K9AY,
    16 for Flag/Pennant). ``termination_reactance_ohm`` is realized as an
    ideal series inductor (positive) or capacitor (negative) at ``frequency_hz``.
    """

    variant: TerminatedLoopVariant
    frequency_hz: float
    width_m: float
    height_m: float
    bottom_height_m: float
    side_corner_height_m: float | None = None
    azimuth_deg: float = 0.0
    termination_resistance_ohm: float = K9AY_TERMINATION_COMPROMISE_OHM
    termination_reactance_ohm: float = 0.0
    transformer_ratio: float = K9AY_REFERENCE_TRANSFORMER_RATIO
    wire_radius_m: float = 0.001
    material: ConductorMaterial = COPPER
    ground: GroundModel = FREE_SPACE

    def __post_init__(self) -> None:
        object.__setattr__(self, "variant", TerminatedLoopVariant(self.variant))
        ensure_positive(self.frequency_hz, name="frequency_hz")
        ensure_positive(self.width_m, name="width_m")
        ensure_positive(self.height_m, name="height_m")
        ensure_non_negative(self.bottom_height_m, name="bottom_height_m")
        ensure_positive(
            self.termination_resistance_ohm,
            name="termination_resistance_ohm",
        )
        if not math.isfinite(self.termination_reactance_ohm):
            raise ValueError("termination_reactance_ohm must be finite")
        ensure_positive(self.transformer_ratio, name="transformer_ratio")
        ensure_positive(self.wire_radius_m, name="wire_radius_m")
        if self.height_m <= self.bottom_height_m:
            raise ValueError("height_m must exceed bottom_height_m")
        if self.width_m <= 2.0 * self.wire_radius_m:
            raise ValueError("width_m must exceed the conductor diameter")
        if self.variant is TerminatedLoopVariant.K9AY:
            if self.side_corner_height_m is None:
                raise ValueError("K9AY requires side_corner_height_m")
            ensure_positive(self.side_corner_height_m, name="side_corner_height_m")
            if not self.bottom_height_m < self.side_corner_height_m < self.height_m:
                raise ValueError(
                    "K9AY side_corner_height_m must lie between bottom_height_m and height_m"
                )
            lower = math.hypot(
                self.width_m / 2.0,
                self.side_corner_height_m - self.bottom_height_m,
            )
            upper = math.hypot(
                self.width_m / 2.0,
                self.height_m - self.side_corner_height_m,
            )
            if min(lower, upper) <= 2.0 * self.wire_radius_m:
                raise ValueError("K9AY loop segments must exceed the conductor diameter")
        else:
            if self.side_corner_height_m is not None:
                raise ValueError("side_corner_height_m is only used by the K9AY variant")
            if self.height_m - self.bottom_height_m <= 2.0 * self.wire_radius_m:
                raise ValueError("vertical loop height must exceed the conductor diameter")
        object.__setattr__(
            self,
            "azimuth_deg",
            units.normalize_azimuth_degrees(self.azimuth_deg),
        )

    @property
    def template_name(self) -> str:
        return self.variant.template_name

    @property
    def is_k9ay(self) -> bool:
        return self.variant is TerminatedLoopVariant.K9AY

    @property
    def is_flag(self) -> bool:
        return self.variant is TerminatedLoopVariant.FLAG

    @property
    def is_pennant(self) -> bool:
        return self.variant is TerminatedLoopVariant.PENNANT

    @property
    def wavelength_m(self) -> float:
        return units.wavelength_m(self.frequency_hz)

    @property
    def vertical_height_m(self) -> float:
        return self.height_m - self.bottom_height_m

    @property
    def side_corner_m(self) -> float:
        if self.side_corner_height_m is None:
            return self.height_m
        return self.side_corner_height_m

    @property
    def feed_height_m(self) -> float:
        if self.is_k9ay:
            return self.bottom_height_m
        return self.bottom_height_m + self.vertical_height_m / 2.0

    @property
    def termination_height_m(self) -> float:
        if self.is_k9ay:
            return self.bottom_height_m
        return self.bottom_height_m + self.vertical_height_m / 2.0

    @property
    def feed_wire_id(self) -> str:
        if self.is_k9ay:
            return K9AY_FEED_LOWER_WIRE_ID
        if self.is_flag:
            return FLAG_FEED_WIRE_ID
        return PENNANT_FEED_WIRE_ID

    @property
    def termination_wire_id(self) -> str:
        if self.is_k9ay:
            return K9AY_TERMINATION_LOWER_WIRE_ID
        if self.is_flag:
            return FLAG_TERMINATION_WIRE_ID
        return PENNANT_LOWER_WIRE_ID

    @property
    def ground_lead_length_m(self) -> float:
        return self.bottom_height_m if self.is_k9ay else 0.0

    @property
    def loop_wire_length_m(self) -> float:
        if self.is_k9ay:
            lower = math.hypot(
                self.width_m / 2.0,
                self.side_corner_m - self.bottom_height_m,
            )
            upper = math.hypot(
                self.width_m / 2.0,
                self.height_m - self.side_corner_m,
            )
            return 2.0 * (lower + upper)
        if self.is_flag:
            return 2.0 * (self.width_m + self.vertical_height_m)
        sloping = math.hypot(self.width_m, self.vertical_height_m / 2.0)
        return self.vertical_height_m + 2.0 * sloping

    @property
    def total_conductor_length_m(self) -> float:
        return self.loop_wire_length_m + self.ground_lead_length_m

    @property
    def max_wire_length_m(self) -> float:
        """Return the longest horizontal or vertical loop span."""

        return max(self.width_m, self.vertical_height_m)

    @property
    def termination_inductance_h(self) -> float:
        if self.termination_reactance_ohm <= 0.0:
            return 0.0
        return self.termination_reactance_ohm / (2.0 * math.pi * self.frequency_hz)

    @property
    def termination_capacitance_f(self) -> float:
        if self.termination_reactance_ohm >= 0.0:
            return 0.0
        return -1.0 / (2.0 * math.pi * self.frequency_hz * self.termination_reactance_ohm)

    @property
    def managed_load_ids(self) -> frozenset[str]:
        return frozenset({TERMINATED_LOOP_TERMINATION_LOAD_ID})

    def to_antenna(self, *, name: str | None = None) -> AntennaModel:
        angle = units.degrees_to_radians(self.azimuth_deg)
        cos_angle = math.cos(angle)
        sin_angle = math.sin(angle)

        def point(local_x_m: float, z_m: float) -> Point3D:
            return Point3D(
                x_m=local_x_m * cos_angle,
                y_m=local_x_m * sin_angle,
                z_m=z_m,
            )

        def wire(
            wire_id: str,
            start: Point3D,
            end: Point3D,
        ) -> Wire:
            return Wire(
                id=wire_id,
                start=start,
                end=end,
                radius_m=self.wire_radius_m,
                material=self.material,
            )

        wires: list[Wire] = []
        if self.is_k9ay:
            base = point(0.0, self.bottom_height_m)
            feed_corner = point(self.width_m / 2.0, self.side_corner_m)
            apex = point(0.0, self.height_m)
            termination_corner = point(-self.width_m / 2.0, self.side_corner_m)
            wires.extend(
                (
                    wire(K9AY_FEED_LOWER_WIRE_ID, base, feed_corner),
                    wire(K9AY_FEED_UPPER_WIRE_ID, feed_corner, apex),
                    wire(K9AY_TERMINATION_UPPER_WIRE_ID, apex, termination_corner),
                    wire(K9AY_TERMINATION_LOWER_WIRE_ID, termination_corner, base),
                )
            )
            if self.bottom_height_m > 1e-9:
                wires.append(wire(K9AY_GROUND_WIRE_ID, base, point(0.0, 0.0)))
            feed = FeedPoint(K9AY_FEED_LOWER_WIRE_ID, 0.0)
            load_wire_id = K9AY_TERMINATION_LOWER_WIRE_ID
            load_offset_m = 0.0
        elif self.is_flag:
            x_feed = self.width_m / 2.0
            x_term = -self.width_m / 2.0
            feed_bottom = point(x_feed, self.bottom_height_m)
            feed_top = point(x_feed, self.height_m)
            term_top = point(x_term, self.height_m)
            term_bottom = point(x_term, self.bottom_height_m)
            wires.extend(
                (
                    wire(FLAG_FEED_WIRE_ID, feed_bottom, feed_top),
                    wire(FLAG_TOP_WIRE_ID, feed_top, term_top),
                    wire(FLAG_TERMINATION_WIRE_ID, term_top, term_bottom),
                    wire(FLAG_BOTTOM_WIRE_ID, term_bottom, feed_bottom),
                )
            )
            feed = FeedPoint(FLAG_FEED_WIRE_ID, self.vertical_height_m / 2.0)
            load_wire_id = FLAG_TERMINATION_WIRE_ID
            load_offset_m = self.vertical_height_m / 2.0
        else:
            x_feed = self.width_m / 2.0
            apex_x = -self.width_m / 2.0
            feed_bottom = point(x_feed, self.bottom_height_m)
            feed_top = point(x_feed, self.height_m)
            apex = point(apex_x, self.bottom_height_m + self.vertical_height_m / 2.0)
            wires.extend(
                (
                    wire(PENNANT_FEED_WIRE_ID, feed_bottom, feed_top),
                    wire(PENNANT_UPPER_WIRE_ID, feed_top, apex),
                    wire(PENNANT_LOWER_WIRE_ID, apex, feed_bottom),
                )
            )
            feed = FeedPoint(PENNANT_FEED_WIRE_ID, self.vertical_height_m / 2.0)
            load_wire_id = PENNANT_LOWER_WIRE_ID
            load_offset_m = 0.0

        load = SeriesLoad(
            id=TERMINATED_LOOP_TERMINATION_LOAD_ID,
            wire_id=load_wire_id,
            offset_m=load_offset_m,
            resistance_ohm=self.termination_resistance_ohm,
            inductance_h=self.termination_inductance_h,
            capacitance_f=self.termination_capacitance_f,
        )
        return AntennaModel(
            name=name or self.template_name,
            design_frequency_hz=self.frequency_hz,
            wires=tuple(wires),
            feed=feed,
            environment=Environment(ground=self.ground),
            loads=(load,),
        )
