# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Pure tests for the shared pattern radial scale."""

from __future__ import annotations

import math

import pytest

from antennadesk.ui.pattern_scale import (
    DEFAULT_FIXED_FLOOR_DB,
    FIXED_FLOOR_CHOICES_DB,
    PatternRadialScale,
    PatternScale,
)


def test_auto_scale_matches_the_pattern_minimum_and_maximum() -> None:
    scale = PatternScale.auto(-12.0, 8.0)

    assert scale.mode is PatternRadialScale.AUTO
    assert scale.fraction(-12.0) == pytest.approx(0.0)
    assert scale.fraction(8.0) == pytest.approx(1.0)
    assert scale.fraction(-2.0) == pytest.approx(0.5)
    assert scale.fraction(-40.0) == pytest.approx(0.0)
    assert scale.fraction(20.0) == pytest.approx(1.0)
    assert scale.is_clipped(-40.0) is False


def test_auto_scale_keeps_a_flat_pattern_at_the_midpoint() -> None:
    scale = PatternScale.auto(3.0, 3.0)

    assert scale.uniform is True
    assert scale.span_db == 0.0
    assert scale.fraction(3.0) == pytest.approx(0.5)
    assert scale.fraction(-100.0) == pytest.approx(0.5)


def test_fixed_scale_puts_zero_db_at_the_peak_and_clips_below_the_floor() -> None:
    scale = PatternScale.fixed(10.0, 30.0)

    assert scale.minimum_db == pytest.approx(-20.0)
    assert scale.maximum_db == pytest.approx(10.0)
    assert scale.fraction(10.0) == pytest.approx(1.0)
    assert scale.fraction(-10.8) == pytest.approx(9.2 / 30.0)
    assert scale.fraction(-20.0) == pytest.approx(0.0)
    assert scale.fraction(-30.0) == pytest.approx(0.0)
    assert scale.is_clipped(-20.1) is True
    assert scale.is_clipped(-20.0) is False
    assert scale.is_clipped(10.0) is False


def test_fixed_scale_tick_values_cover_the_floor_at_ten_db_steps() -> None:
    assert PatternScale.fixed(5.0, 30.0).tick_values() == (0.0, -10.0, -20.0, -30.0)
    assert PatternScale.fixed(5.0, 20.0).tick_values() == (0.0, -10.0, -20.0)
    assert PatternScale.fixed(5.0, 60.0).tick_values() == (
        0.0,
        -10.0,
        -20.0,
        -30.0,
        -40.0,
        -50.0,
        -60.0,
    )
    assert PatternScale.auto(0.0, 10.0).tick_values() == ()


def test_fixed_scale_is_invariant_to_a_metric_offset() -> None:
    base = PatternScale.from_gains(
        PatternRadialScale.FIXED_DB,
        (-30.0, -10.0, 0.0),
        30.0,
    )
    offset = PatternScale.from_gains(
        PatternRadialScale.FIXED_DB,
        (-30.0 + 1_000.0, -10.0 + 1_000.0, 1_000.0),
        30.0,
    )

    for gain in (-30.0, -20.0, -10.0, -3.0, 0.0):
        assert base.fraction(gain) == pytest.approx(offset.fraction(gain + 1_000.0))


def test_scale_factory_ignores_non_finite_gains() -> None:
    scale = PatternScale.from_gains(
        PatternRadialScale.AUTO,
        (float("nan"), float("inf"), float("-inf"), -5.0, 7.0),
    )

    assert scale.minimum_db == pytest.approx(-5.0)
    assert scale.maximum_db == pytest.approx(7.0)
    with pytest.raises(ValueError, match="finite gain"):
        PatternScale.from_gains(PatternRadialScale.AUTO, (float("nan"), float("inf")))


def test_scale_rejects_invalid_bounds_and_floors() -> None:
    with pytest.raises(ValueError, match="finite"):
        PatternScale.auto(float("nan"), 1.0)
    with pytest.raises(ValueError, match="finite"):
        PatternScale.auto(0.0, float("inf"))
    with pytest.raises(ValueError, match="below the minimum"):
        PatternScale.auto(1.0, 0.0)
    with pytest.raises(ValueError, match="floor"):
        PatternScale.fixed(0.0, 0.0)
    with pytest.raises(ValueError, match="floor"):
        PatternScale.fixed(0.0, -5.0)
    with pytest.raises(ValueError, match="floor"):
        PatternScale.fixed(0.0, float("nan"))
    with pytest.raises(ValueError, match="tick step"):
        PatternScale.fixed(0.0, 30.0).tick_values(0.0)


def test_scale_non_finite_gain_maps_to_the_center() -> None:
    scale = PatternScale.fixed(0.0, 30.0)

    assert scale.fraction(float("nan")) == pytest.approx(0.0)
    assert scale.fraction(float("inf")) == pytest.approx(0.0)
    assert scale.is_clipped(float("nan")) is False


def test_default_and_choice_floors_are_stable() -> None:
    assert DEFAULT_FIXED_FLOOR_DB == 30.0
    assert FIXED_FLOOR_CHOICES_DB == (20.0, 30.0, 40.0, 60.0)
    assert all(math.isfinite(value) and value > 0.0 for value in FIXED_FLOOR_CHOICES_DB)
