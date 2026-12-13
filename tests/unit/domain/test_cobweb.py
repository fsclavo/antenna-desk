# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Cobweb domain geometry and validation."""

from __future__ import annotations

import math

import pytest

from antennadesk.domain.antennas.cobweb import (
    ANTENNA_TYPE_COBWEB,
    G3TXQ_COBWEB_BANDS,
    CobwebBand,
    CobwebParameters,
)


def _parameters(**overrides: object) -> CobwebParameters:
    values: dict[str, object] = {
        "bands": G3TXQ_COBWEB_BANDS,
        "height_m": 7.62,
        "azimuth_deg": 30.0,
        "wire_radius_m": 0.001,
    }
    values.update(overrides)
    return CobwebParameters(**values)  # type: ignore[arg-type]


def test_cobweb_has_the_five_published_bands() -> None:
    parameters = _parameters()

    assert parameters.bands == G3TXQ_COBWEB_BANDS
    assert [band.name for band in parameters.bands] == ["20m", "17m", "15m", "12m", "10m"]
    assert parameters.frequency_hz == pytest.approx(14_150_000.0)
    largest_side = G3TXQ_COBWEB_BANDS[0].side_m()
    assert parameters.top_height_m == pytest.approx(7.62 + largest_side / 2.0)
    assert parameters.bottom_height_m == pytest.approx(7.62 - largest_side / 2.0)


def test_cobweb_square_and_tip_gap_follow_the_published_lengths() -> None:
    twenty = G3TXQ_COBWEB_BANDS[0]
    ten = G3TXQ_COBWEB_BANDS[-1]

    assert twenty.side_m() == pytest.approx(72.25 * 0.0254 * math.sqrt(2.0))
    assert twenty.tip_gap_m() == pytest.approx(4.0 * twenty.side_m() - 2.0 * twenty.half_length_m)
    assert twenty.tip_gap_m() > 0.1
    assert ten.side_m() == pytest.approx((ten.half_length_m + 0.01) / 2.0)
    assert ten.tip_gap_m() == pytest.approx(0.02)


def test_cobweb_band_wires_preserve_the_published_half_length() -> None:
    antenna = _parameters().to_antenna()
    by_id = {wire.id: wire for wire in antenna.wires}

    for band in G3TXQ_COBWEB_BANDS:
        upper = sum(by_id[f"cobweb-{band.name}-upper-{index}"].length_m for index in range(1, 4))
        lower = sum(by_id[f"cobweb-{band.name}-lower-{index}"].length_m for index in range(1, 4))
        assert upper == pytest.approx(band.half_length_m * _parameters().electrical_length_scale)
        assert lower == pytest.approx(band.half_length_m * _parameters().electrical_length_scale)


def test_cobweb_has_one_common_feed_with_a_harnes_per_band() -> None:
    parameters = _parameters(azimuth_deg=0.0)
    antenna = parameters.to_antenna()
    by_id = {wire.id: wire for wire in antenna.wires}
    first_harness = [by_id[f"cobweb-feed-{band.name}-1"] for band in parameters.bands]

    assert len(antenna.wires) == 40
    assert antenna.feed.wire_id == "cobweb-feed-20m-1"
    assert antenna.feed.offset_m == pytest.approx(0.0)
    assert all(
        wire.start.x_m == pytest.approx(parameters.feed_offset_m)
        and wire.start.y_m == pytest.approx(0.0)
        and wire.start.z_m == pytest.approx(parameters.height_m)
        for wire in first_harness
    )
    assert parameters.feed_network_conductor_length_m > 0.0
    assert parameters.total_conductor_length_m == pytest.approx(
        parameters.element_conductor_length_m + parameters.feed_network_conductor_length_m
    )


def test_cobweb_azimuth_rotates_the_nested_squares() -> None:
    antenna = _parameters(azimuth_deg=90.0).to_antenna()
    by_id = {wire.id: wire for wire in antenna.wires}
    right = by_id["cobweb-20m-upper-1"]
    twenty = G3TXQ_COBWEB_BANDS[0]
    half = twenty.side_m() * _parameters().electrical_length_scale / 2.0

    assert right.start.x_m == pytest.approx(0.0)
    assert right.start.y_m == pytest.approx(half)
    assert right.start.z_m == pytest.approx(7.62)
    assert right.end.x_m == pytest.approx(0.0)
    assert right.end.y_m == pytest.approx(half)
    assert right.end.z_m == pytest.approx(7.62 + half)


def test_cobweb_rejects_duplicate_bands_and_bad_dimensions() -> None:
    with pytest.raises(ValueError, match="unique"):
        _parameters(bands=(G3TXQ_COBWEB_BANDS[0], G3TXQ_COBWEB_BANDS[0]))
    with pytest.raises(ValueError):
        _parameters(bands=())
    with pytest.raises(ValueError, match="tip segment"):
        _parameters(
            bands=(CobwebBand("20m", 14_150_000.0, 1.0, 5.0),),
        )
    with pytest.raises(ValueError):
        CobwebBand("20m", 0.0, 5.0, 1.8)
    with pytest.raises(ValueError):
        CobwebBand("", 14_150_000.0, 5.0, 1.8)
    with pytest.raises(ValueError):
        CobwebBand("20m", 14_150_000.0, -1.0, 1.8)


def test_cobweb_active_band_model_contains_only_that_band() -> None:
    parameters = _parameters()

    for band in parameters.bands:
        antenna = parameters.to_antenna(active_band=band.name)

        assert len(antenna.wires) == 6
        assert antenna.design_frequency_hz == pytest.approx(band.frequency_hz)
        assert antenna.feed.wire_id == f"cobweb-{band.name}-upper-1"
        assert all(wire.id.startswith(f"cobweb-{band.name}-") for wire in antenna.wires)
    with pytest.raises(ValueError, match="unknown Cobweb band"):
        parameters.to_antenna(active_band="6m")


def test_cobweb_reference_feed_and_electrical_scale() -> None:
    parameters = _parameters()
    largest = parameters.bands[0]

    assert parameters.transformer_ratio == pytest.approx(0.25)
    assert parameters.electrical_length_scale == pytest.approx(1.04)
    assert parameters.model_top_height_m == pytest.approx(
        parameters.height_m + parameters.model_side_m(largest) / 2.0
    )
    assert parameters.model_bottom_height_m == pytest.approx(
        parameters.height_m - parameters.model_side_m(largest) / 2.0
    )
    assert parameters.element_conductor_length_m == pytest.approx(
        parameters.physical_element_conductor_length_m * parameters.electrical_length_scale
    )


def test_cobweb_antenna_type_constant() -> None:
    assert ANTENNA_TYPE_COBWEB == "cobweb"
