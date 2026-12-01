# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Shared radial/color mapping for the pattern views.

The stored far-field gain is the data. This module only maps a gain to a
display fraction used by both the radius and the color of the 2D polar cuts
and the 3D lobe. It is deliberately Qt-free so the mapping can be unit-tested
without a widget.
"""

from __future__ import annotations

import math
from collections.abc import Iterable
from dataclasses import dataclass
from enum import Enum

DEFAULT_FIXED_FLOOR_DB = 30.0
FIXED_FLOOR_CHOICES_DB: tuple[float, ...] = (20.0, 30.0, 40.0, 60.0)


class PatternRadialScale(Enum):
    """User-selected radial scale for the pattern views."""

    AUTO = "auto"
    FIXED_DB = "fixed_db"


@dataclass(frozen=True, slots=True)
class PatternScale:
    """Map gains to the normalized display fraction used by radius and color.

    ``AUTO`` keeps the pattern's own minimum and maximum. ``FIXED_DB`` puts
    0 dB at the pattern peak and clamps values below the selected floor.
    Fixed dB is relative to the peak, never absolute dBi.
    """

    mode: PatternRadialScale
    minimum_db: float
    maximum_db: float
    floor_db: float | None = None
    uniform: bool = False

    def __post_init__(self) -> None:
        if self.mode is PatternRadialScale.FIXED_DB:
            if self.floor_db is None:
                raise ValueError("fixed-dB pattern scale requires a floor")
            if not math.isfinite(self.floor_db) or self.floor_db <= 0.0:
                raise ValueError("pattern scale floor must be finite and positive")
        if not math.isfinite(self.minimum_db) or not math.isfinite(self.maximum_db):
            raise ValueError("pattern scale bounds must be finite")
        if self.maximum_db < self.minimum_db:
            raise ValueError("pattern scale maximum must not be below the minimum")
        if self.mode is PatternRadialScale.FIXED_DB:
            floor_db = self.floor_db
            if floor_db is not None and not math.isclose(
                self.maximum_db - self.minimum_db,
                floor_db,
                rel_tol=0.0,
                abs_tol=1e-9,
            ):
                raise ValueError("fixed-dB pattern scale bounds must match the floor")

    @classmethod
    def auto(cls, minimum_db: float, maximum_db: float) -> PatternScale:
        """Use the pattern's own range; a flat pattern maps to the midpoint."""

        if math.isclose(maximum_db, minimum_db):
            # Keep a unit display span so orbit/extent code has a direction,
            # while ``fraction`` stays at the stable midpoint.
            maximum_db = minimum_db + 1.0
            return cls(
                mode=PatternRadialScale.AUTO,
                minimum_db=minimum_db,
                maximum_db=maximum_db,
                floor_db=None,
                uniform=True,
            )
        return cls(
            mode=PatternRadialScale.AUTO,
            minimum_db=minimum_db,
            maximum_db=maximum_db,
            floor_db=None,
            uniform=False,
        )

    @classmethod
    def fixed(cls, peak_db: float, floor_db: float = DEFAULT_FIXED_FLOOR_DB) -> PatternScale:
        """Use 0 dB at the peak and ``floor_db`` below it."""

        return cls(
            mode=PatternRadialScale.FIXED_DB,
            minimum_db=peak_db - floor_db,
            maximum_db=peak_db,
            floor_db=floor_db,
        )

    @classmethod
    def from_gains(
        cls,
        mode: PatternRadialScale,
        gains: Iterable[float],
        floor_db: float = DEFAULT_FIXED_FLOOR_DB,
    ) -> PatternScale:
        """Build a scale from finite gains; raise when no finite gain exists."""

        values = [gain for gain in gains if math.isfinite(gain)]
        if not values:
            raise ValueError("pattern scale requires at least one finite gain")
        peak = max(values)
        if mode is PatternRadialScale.FIXED_DB:
            return cls.fixed(peak, floor_db)
        return cls.auto(min(values), peak)

    @property
    def is_fixed(self) -> bool:
        return self.mode is PatternRadialScale.FIXED_DB

    @property
    def span_db(self) -> float:
        if self.uniform:
            return 0.0
        return self.maximum_db - self.minimum_db

    def fraction(self, gain_db: float) -> float:
        """Return the clamped 0..1 display fraction for one gain."""

        if not math.isfinite(gain_db):
            return 0.0
        if self.uniform:
            return 0.5
        span = self.maximum_db - self.minimum_db
        if span <= 0.0:
            return 0.5
        return min(max((gain_db - self.minimum_db) / span, 0.0), 1.0)

    def is_clipped(self, gain_db: float) -> bool:
        """Return whether a fixed-dB value is below the display floor."""

        if not self.is_fixed or not math.isfinite(gain_db):
            return False
        return gain_db < self.minimum_db

    def tick_values(self, step_db: float = 10.0) -> tuple[float, ...]:
        """Return fixed-dB ticks in relative dB, from peak down to the floor."""

        if not self.is_fixed or self.floor_db is None:
            return ()
        if not math.isfinite(step_db) or step_db <= 0.0:
            raise ValueError("tick step must be finite and positive")
        count = math.floor(self.floor_db / step_db + 1e-9)
        ticks = tuple(-index * step_db for index in range(count + 1))
        if -self.floor_db < ticks[-1] - 1e-9:
            ticks = (*ticks, -self.floor_db)
        return ticks
