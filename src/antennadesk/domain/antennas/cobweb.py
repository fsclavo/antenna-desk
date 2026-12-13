# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Cobweb: nested square dipoles with a common feed."""

from __future__ import annotations

import math
from dataclasses import dataclass

from ..common import units
from ..common.units import ensure_non_negative, ensure_positive
from ..environment.environment import Environment
from ..environment.ground import FREE_SPACE, GroundModel
from .antenna import AntennaModel
from .feed import FeedPoint
from .geometry import Point3D
from .materials import COPPER, ConductorMaterial
from .wire import Wire

ANTENNA_TYPE_COBWEB = "cobweb"
COBWEB_REFERENCE_TRANSFORMER_RATIO = 0.25
COBWEB_REFERENCE_ELECTRICAL_LENGTH_SCALE = 1.04
COBWEB_REFERENCE_HEIGHT_M = 25.0 * 0.3048
COBWEB_REFERENCE_FEED_OFFSET_M = 36.0 * 0.0254
COBWEB_DEFAULT_MIN_TIP_GAP_M = 0.02
COBWEB_DEFAULT_HARNESS_SPREAD_M = 0.04
COBWEB_HARNESS_KNEE_OFFSET_M = 0.15


def _inches(value: float) -> float:
    return value * 0.0254


@dataclass(frozen=True, slots=True)
class CobwebBand:
    """One published Cobweb band.

    ``half_length_m`` is the wire length on each side of the feedpoint, not the
    total dipole length. ``center_to_corner_m`` is the installation distance
    from the square centre to a wire corner.
    """

    name: str
    frequency_hz: float
    half_length_m: float
    center_to_corner_m: float

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("band name must not be empty")
        ensure_positive(self.frequency_hz, name="frequency_hz")
        ensure_positive(self.half_length_m, name="half_length_m")
        ensure_positive(self.center_to_corner_m, name="center_to_corner_m")

    def side_m(self, minimum_tip_gap_m: float = COBWEB_DEFAULT_MIN_TIP_GAP_M) -> float:
        """Return the square side, preserving the published wire length.

        The centre-to-corner dimension sets the square when it is large enough.
        The 10 m published wire is slightly longer than the strict square
        half-perimeter, so the square is enlarged until the requested minimum
        tip gap remains open.
        """

        ensure_positive(minimum_tip_gap_m, name="minimum_tip_gap_m")
        return max(
            self.center_to_corner_m * math.sqrt(2.0),
            (self.half_length_m + minimum_tip_gap_m / 2.0) / 2.0,
        )

    def tip_offset_m(self, minimum_tip_gap_m: float = COBWEB_DEFAULT_MIN_TIP_GAP_M) -> float:
        """Return how far the tip lies down the left side from the top-left corner."""

        return self.half_length_m - 1.5 * self.side_m(minimum_tip_gap_m)

    def tip_gap_m(self, minimum_tip_gap_m: float = COBWEB_DEFAULT_MIN_TIP_GAP_M) -> float:
        """Return the open gap between the two tips at the left side centre."""

        side = self.side_m(minimum_tip_gap_m)
        return max(minimum_tip_gap_m, 4.0 * side - 2.0 * self.half_length_m)

    @property
    def total_length_m(self) -> float:
        return 2.0 * self.half_length_m


# G3TXQ, "Cobweb Antenna", measured with PVC wire OD 2 mm / conductor 1 mm.
# Frequencies are band-centre starting points, editable per band.
G3TXQ_COBWEB_BANDS = (
    CobwebBand("20m", 14_150_000.0, _inches(201.0), _inches(72.25)),
    CobwebBand("17m", 18_118_000.0, _inches(157.5), _inches(56.75)),
    CobwebBand("15m", 21_225_000.0, _inches(135.0), _inches(48.25)),
    CobwebBand("12m", 24_940_000.0, _inches(114.0), _inches(40.25)),
    CobwebBand("10m", 28_500_000.0, _inches(100.5), _inches(34.75)),
)


@dataclass(frozen=True, slots=True)
class CobwebParameters:
    """Five nested square dipoles with one common 1:4 feed.

    The feed convention is the short physical harness from the design note:
    all band feedpoints connect through two-segment harness wires to one common
    feed node at ``feed_offset_m``. The harness is an installation
    approximation, not part of the G3TXQ element-length table.

    ``transformer_ratio`` is the antenna-to-line impedance ratio used by the
    solver. The G3TXQ 1:4 Guanella balun is stored as ``0.25`` so the solver
    steps the ~12 Ω element impedance up to about 48 Ω; the construction
    reports display it as ``1:4``.
    """

    bands: tuple[CobwebBand, ...] = G3TXQ_COBWEB_BANDS
    height_m: float = COBWEB_REFERENCE_HEIGHT_M
    azimuth_deg: float = 0.0
    wire_radius_m: float = 0.001
    material: ConductorMaterial = COPPER
    ground: GroundModel = FREE_SPACE
    transformer_ratio: float = COBWEB_REFERENCE_TRANSFORMER_RATIO
    electrical_length_scale: float = COBWEB_REFERENCE_ELECTRICAL_LENGTH_SCALE
    feed_offset_m: float = COBWEB_REFERENCE_FEED_OFFSET_M
    feed_harness_spread_m: float = COBWEB_DEFAULT_HARNESS_SPREAD_M
    minimum_tip_gap_m: float = COBWEB_DEFAULT_MIN_TIP_GAP_M

    def __post_init__(self) -> None:
        object.__setattr__(self, "bands", tuple(self.bands))
        if not self.bands:
            raise ValueError("a Cobweb needs at least one band")
        names = [band.name for band in self.bands]
        if len(names) != len(set(names)):
            raise ValueError("Cobweb band names must be unique")
        ensure_non_negative(self.height_m, name="height_m")
        ensure_positive(self.wire_radius_m, name="wire_radius_m")
        ensure_positive(self.transformer_ratio, name="transformer_ratio")
        if not 0.5 <= self.electrical_length_scale <= 1.5:
            raise ValueError("electrical_length_scale must be between 0.5 and 1.5")
        ensure_non_negative(self.feed_offset_m, name="feed_offset_m")
        ensure_non_negative(self.feed_harness_spread_m, name="feed_harness_spread_m")
        ensure_positive(self.minimum_tip_gap_m, name="minimum_tip_gap_m")
        for band in self.bands:
            if band.tip_offset_m(self.minimum_tip_gap_m) <= 0.0:
                raise ValueError(
                    f"Cobweb band {band.name!r} has no left-side tip segment; "
                    "reduce center_to_corner_m or increase half_length_m"
                )
        object.__setattr__(
            self,
            "azimuth_deg",
            units.normalize_azimuth_degrees(self.azimuth_deg),
        )

    @property
    def frequency_hz(self) -> float:
        """Return the lowest band frequency as the design frequency."""

        return min(band.frequency_hz for band in self.bands)

    def model_side_m(self, band: CobwebBand) -> float:
        """Return the solver square side after the electrical length scale."""

        return band.side_m(self.minimum_tip_gap_m) * self.electrical_length_scale

    def model_tip_offset_m(self, band: CobwebBand) -> float:
        """Return the solver tip offset after the electrical length scale."""

        return band.tip_offset_m(self.minimum_tip_gap_m) * self.electrical_length_scale

    @property
    def physical_element_conductor_length_m(self) -> float:
        return sum(band.total_length_m for band in self.bands)

    @property
    def element_conductor_length_m(self) -> float:
        """Return the modeled element conductor length."""

        return self.physical_element_conductor_length_m * self.electrical_length_scale

    @property
    def feed_network_conductor_length_m(self) -> float:
        return sum(length for _, length in self._harness_layout())

    @property
    def total_conductor_length_m(self) -> float:
        return self.element_conductor_length_m + self.feed_network_conductor_length_m

    @property
    def top_height_m(self) -> float:
        largest_side = max(band.side_m(self.minimum_tip_gap_m) for band in self.bands)
        return self.height_m + largest_side / 2.0

    @property
    def bottom_height_m(self) -> float:
        largest_side = max(band.side_m(self.minimum_tip_gap_m) for band in self.bands)
        return self.height_m - largest_side / 2.0

    @property
    def model_top_height_m(self) -> float:
        largest_side = max(self.model_side_m(band) for band in self.bands)
        return self.height_m + largest_side / 2.0

    @property
    def model_bottom_height_m(self) -> float:
        largest_side = max(self.model_side_m(band) for band in self.bands)
        return self.height_m - largest_side / 2.0

    def _tap_offsets(self) -> dict[str, float]:
        """Assign distinct harness taps, ordered from the largest square down."""

        ranked = sorted(
            self.bands, key=lambda band: band.side_m(self.minimum_tip_gap_m), reverse=True
        )
        if len(ranked) == 1:
            return {ranked[0].name: 0.0}
        step = 2.0 * self.feed_harness_spread_m / (len(ranked) - 1)
        return {
            band.name: self.feed_harness_spread_m - index * step
            for index, band in enumerate(ranked)
        }

    def _feed_node(self) -> Point3D:
        return self._point(self.feed_offset_m, 0.0)

    def _harness_layout(self) -> tuple[tuple[str, float], ...]:
        """Return (band name, harness conductor length) in input order."""

        taps = self._tap_offsets()
        knee_x = self.feed_offset_m + COBWEB_HARNESS_KNEE_OFFSET_M
        feed_node = self._feed_node()
        lengths: list[tuple[str, float]] = []
        for band in self.bands:
            side = self.model_side_m(band)
            band_feed = self._point(side / 2.0, 0.0)
            knee = self._point(knee_x, taps[band.name])
            lengths.append(
                (
                    band.name,
                    feed_node.distance_to(knee) + knee.distance_to(band_feed),
                )
            )
        return tuple(lengths)

    def _point(self, horizontal_m: float, vertical_m: float) -> Point3D:
        """Place a point in the vertical square plane.

        ``horizontal_m`` runs along the square plane and rotates with the
        azimuth. ``vertical_m`` is measured up from the feed height. The feed
        height is the square center, so the upper and lower halves are
        symmetric about it.
        """

        angle = units.degrees_to_radians(self.azimuth_deg)
        return Point3D(
            x_m=horizontal_m * math.cos(angle),
            y_m=horizontal_m * math.sin(angle),
            z_m=self.height_m + vertical_m,
        )

    def _wire(self, wire_id: str, start: Point3D, end: Point3D) -> Wire | None:
        if start.distance_to(end) <= 1e-12:
            return None
        return Wire(
            id=wire_id,
            start=start,
            end=end,
            radius_m=self.wire_radius_m,
            material=self.material,
        )

    def to_antenna(
        self,
        *,
        name: str = "Cobweb",
        active_band: str | None = None,
    ) -> AntennaModel:
        selected_bands = self.bands
        if active_band is not None:
            key = active_band.casefold()
            matching = tuple(band for band in self.bands if band.name.casefold() == key)
            if not matching:
                raise ValueError(f"unknown Cobweb band: {active_band!r}")
            selected_bands = matching
        wires: list[Wire] = []
        taps = self._tap_offsets()
        feed_node = self._feed_node()
        knee_x = self.feed_offset_m + COBWEB_HARNESS_KNEE_OFFSET_M
        harness_starts: list[str] = []

        for band in selected_bands:
            side = self.model_side_m(band)
            tip = self.model_tip_offset_m(band)
            half = side / 2.0
            right = self._point(half, 0.0)
            top_right = self._point(half, half)
            top_left = self._point(-half, half)
            bottom_right = self._point(half, -half)
            bottom_left = self._point(-half, -half)
            top_tip = self._point(-half, half - tip)
            bottom_tip = self._point(-half, -half + tip)

            upper = (
                self._wire(f"cobweb-{band.name}-upper-1", right, top_right),
                self._wire(f"cobweb-{band.name}-upper-2", top_right, top_left),
                self._wire(f"cobweb-{band.name}-upper-3", top_left, top_tip),
            )
            lower = (
                self._wire(f"cobweb-{band.name}-lower-1", right, bottom_right),
                self._wire(f"cobweb-{band.name}-lower-2", bottom_right, bottom_left),
                self._wire(f"cobweb-{band.name}-lower-3", bottom_left, bottom_tip),
            )
            wires.extend(wire for wire in (*upper, *lower) if wire is not None)

            if active_band is not None:
                continue
            knee = self._point(knee_x, taps[band.name])
            band_feed = self._point(half, 0.0)
            harness_one = self._wire(f"cobweb-feed-{band.name}-1", feed_node, knee)
            harness_two = self._wire(f"cobweb-feed-{band.name}-2", knee, band_feed)
            if harness_one is not None:
                harness_starts.append(harness_one.id)
                wires.append(harness_one)
            if harness_two is not None:
                wires.append(harness_two)

        if active_band is None and not harness_starts:
            raise ValueError("Cobweb harness produced no feed wire")
        feed_wire_id = (
            harness_starts[0] if active_band is None else f"cobweb-{selected_bands[0].name}-upper-1"
        )
        return AntennaModel(
            name=name,
            design_frequency_hz=selected_bands[0].frequency_hz,
            wires=tuple(wires),
            feed=FeedPoint(
                wire_id=feed_wire_id,
                offset_m=0.0,
            ),
            environment=Environment(ground=self.ground),
        )
