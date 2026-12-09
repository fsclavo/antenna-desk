# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Property-based checks for the segmentation policy and feed alignment."""

from __future__ import annotations

from hypothesis import given, settings
from hypothesis import strategies as st

from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.geometry import Point3D
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.wire import Wire
from antennadesk.domain.simulation.segmentation import (
    SegmentationPolicy,
    aligned_policy_for_model,
    aligned_policy_for_wire_centers,
)

LENGTH_M = st.floats(
    min_value=0.1,
    max_value=100.0,
    allow_nan=False,
    allow_infinity=False,
)
FREQUENCY_HZ = st.floats(
    min_value=1_800_000.0,
    max_value=450_000_000.0,
    allow_nan=False,
    allow_infinity=False,
)
TARGET_WAVELENGTHS = st.floats(
    min_value=0.01,
    max_value=0.2,
    allow_nan=False,
    allow_infinity=False,
)
MIN_SEGMENTS = st.integers(min_value=1, max_value=5)
MAX_SEGMENTS = st.integers(min_value=5, max_value=50)


def _wire(length_m: float) -> Wire:
    return Wire(
        "radiator",
        Point3D(0.0, 0.0, 0.0),
        Point3D(length_m, 0.0, 0.0),
        0.001,
        COPPER,
    )


@settings(max_examples=200, deadline=None)
@given(
    length_m=LENGTH_M,
    frequency_hz=FREQUENCY_HZ,
    target_wavelengths=TARGET_WAVELENGTHS,
    minimum=MIN_SEGMENTS,
    maximum=MAX_SEGMENTS,
)
def test_segment_count_stays_inside_the_policy_bounds(
    length_m: float,
    frequency_hz: float,
    target_wavelengths: float,
    minimum: int,
    maximum: int,
) -> None:
    policy = SegmentationPolicy(
        target_segment_length_wavelengths=target_wavelengths,
        min_segments_per_wire=minimum,
        max_segments_per_wire=maximum,
    )

    count = policy.segments_for(_wire(length_m), frequency_hz)

    assert minimum <= count <= maximum


@settings(max_examples=50, deadline=None)
@given(frequency_hz=FREQUENCY_HZ)
def test_aligned_feed_policy_keeps_the_feed_wire_near_its_target(
    frequency_hz: float,
) -> None:
    model = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    ).to_antenna()
    base = SegmentationPolicy(
        target_segment_length_wavelengths=0.05,
        min_segments_per_wire=1,
        max_segments_per_wire=100,
    )
    target = base.segments_for(
        model.wire_by_id(model.feed.wire_id),
        frequency_hz,
    )

    aligned = aligned_policy_for_model(model, frequency_hz, base)
    overrides = dict(aligned.wire_segments)

    assert set(overrides) == {wire.id for wire in model.wires}
    assert abs(overrides[model.feed.wire_id] - target) <= 2
    for count in overrides.values():
        assert base.min_segments_per_wire <= count <= base.max_segments_per_wire


@settings(max_examples=50, deadline=None)
@given(frequency_hz=FREQUENCY_HZ)
def test_center_aligned_policy_uses_odd_segment_counts(frequency_hz: float) -> None:
    model = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    ).to_antenna()

    aligned = aligned_policy_for_wire_centers(model, frequency_hz)

    assert len(aligned.wire_segments) == len(model.wires)
    assert all(count % 2 == 1 for _wire_id, count in aligned.wire_segments)
