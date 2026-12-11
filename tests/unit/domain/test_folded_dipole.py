# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import math

import pytest

from antennadesk.domain.antennas.dipole import DipoleOrientation
from antennadesk.domain.antennas.folded_dipole import (
    DRIVEN_WIRE_ID,
    FOLDED_DIPOLE_REFERENCE_TRANSFORMER_RATIO,
    FoldedDipoleParameters,
)
from antennadesk.domain.environment.ground import GroundModel


def _parameters(**overrides: object) -> FoldedDipoleParameters:
    values: dict[str, object] = {
        "frequency_hz": 7_100_000.0,
        "total_length_m": 20.0,
        "height_m": 8.0,
        "spacing_m": 0.2,
        "azimuth_deg": 0.0,
        "wire_radius_m": 0.001,
    }
    values.update(overrides)
    return FoldedDipoleParameters(**values)  # type: ignore[arg-type]


def test_folded_dipole_generates_two_elements_and_end_connectors() -> None:
    antenna = _parameters().to_antenna()

    assert [wire.id for wire in antenna.wires] == [
        "folded-1",
        "folded-2",
        "end-start",
        "end-end",
    ]
    assert len(antenna.wires) == 4
    assert antenna.feed.wire_id == DRIVEN_WIRE_ID
    assert antenna.feed.offset_m == pytest.approx(10.0)
    assert antenna.design_frequency_hz == pytest.approx(7_100_000.0)


def test_folded_dipole_has_parallel_elements_and_short_connectors() -> None:
    antenna = _parameters().to_antenna()
    driven, other, start_connector, end_connector = antenna.wires

    assert driven.length_m == pytest.approx(20.0)
    assert other.length_m == pytest.approx(20.0)
    assert start_connector.length_m == pytest.approx(0.2)
    assert end_connector.length_m == pytest.approx(0.2)
    assert driven.start.z_m == pytest.approx(8.0)
    assert driven.end.z_m == pytest.approx(8.0)
    assert driven.start.y_m == pytest.approx(0.1)
    assert other.start.y_m == pytest.approx(-0.1)


def test_folded_dipole_total_conductor_length() -> None:
    parameters = _parameters()

    assert parameters.total_conductor_length_m == pytest.approx(40.4)


def test_folded_dipole_defaults_to_the_4_to_1_reference_transformer() -> None:
    parameters = _parameters()

    assert parameters.transformer_ratio == pytest.approx(FOLDED_DIPOLE_REFERENCE_TRANSFORMER_RATIO)
    assert parameters.transformer_ratio == pytest.approx(4.0)


def test_folded_dipole_accepts_a_6_to_1_transformer() -> None:
    parameters = _parameters(transformer_ratio=6.0)

    assert parameters.transformer_ratio == pytest.approx(6.0)


def test_folded_dipole_azimuth_rotates_the_elements() -> None:
    wire = _parameters(azimuth_deg=90.0).to_antenna().wires[0]

    assert wire.start.x_m == pytest.approx(-0.1)
    assert wire.start.y_m == pytest.approx(-10.0)
    assert wire.end.x_m == pytest.approx(-0.1)
    assert wire.end.y_m == pytest.approx(10.0)


def test_folded_dipole_preserves_ground() -> None:
    ground = GroundModel.finite(
        relative_permittivity=13.0,
        conductivity_s_per_m=0.005,
    )
    antenna = _parameters(ground=ground).to_antenna()

    assert antenna.environment.ground == ground


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("frequency_hz", 0.0),
        ("total_length_m", 0.0),
        ("height_m", -1.0),
        ("spacing_m", 0.0),
        ("wire_radius_m", 0.0),
        ("transformer_ratio", 0.0),
        ("frequency_hz", math.nan),
    ],
)
def test_folded_dipole_rejects_invalid_parameters(field: str, value: float) -> None:
    with pytest.raises(ValueError):
        _parameters(**{field: value})


def test_folded_dipole_defaults_to_horizontal_orientation() -> None:
    parameters = _parameters()

    assert parameters.orientation is DipoleOrientation.HORIZONTAL
    assert parameters.to_antenna().wires[0].start.z_m == pytest.approx(8.0)


def test_folded_dipole_vertical_geometry_keeps_the_long_conductors_horizontal() -> None:
    parameters = _parameters(orientation=DipoleOrientation.VERTICAL)
    driven, other, start_connector, end_connector = parameters.to_antenna().wires

    for wire in (driven, other):
        assert wire.start.z_m == pytest.approx(wire.end.z_m)
        assert wire.start.x_m == pytest.approx(-10.0)
        assert wire.end.x_m == pytest.approx(10.0)
        assert wire.start.y_m == pytest.approx(0.0)
        assert wire.end.y_m == pytest.approx(0.0)
        assert wire.length_m == pytest.approx(20.0)

    assert driven.start.z_m == pytest.approx(8.0)
    assert other.start.z_m == pytest.approx(8.2)
    for connector in (start_connector, end_connector):
        assert connector.start.z_m == pytest.approx(connector.end.z_m - 0.2)
        assert connector.start.x_m == pytest.approx(connector.end.x_m)
        assert connector.start.y_m == pytest.approx(connector.end.y_m)
        assert connector.length_m == pytest.approx(0.2)
    assert driven.length_m == pytest.approx(20.0)
    assert other.length_m == pytest.approx(20.0)
    assert parameters.total_conductor_length_m == pytest.approx(40.4)


def test_folded_dipole_vertical_top_height_is_base_plus_spacing() -> None:
    parameters = _parameters(orientation=DipoleOrientation.VERTICAL)

    assert parameters.top_height_m == pytest.approx(8.2)


def test_folded_dipole_vertical_feed_is_on_the_lower_conductor() -> None:
    parameters = _parameters(orientation=DipoleOrientation.VERTICAL)
    antenna = parameters.to_antenna()

    assert antenna.feed.wire_id == DRIVEN_WIRE_ID
    assert antenna.feed_wire.start.z_m == pytest.approx(8.0)
    assert antenna.feed_wire.end.z_m == pytest.approx(8.0)
    assert antenna.feed.offset_m == pytest.approx(10.0)


def test_folded_dipole_vertical_azimuth_rotates_the_plane() -> None:
    parameters = _parameters(
        orientation=DipoleOrientation.VERTICAL,
        azimuth_deg=90.0,
    )
    driven, other, start_connector, end_connector = parameters.to_antenna().wires

    assert driven.start.x_m == pytest.approx(0.0)
    assert driven.start.y_m == pytest.approx(-10.0)
    assert driven.end.x_m == pytest.approx(0.0)
    assert driven.end.y_m == pytest.approx(10.0)
    assert driven.start.z_m == pytest.approx(8.0)
    assert other.start.z_m == pytest.approx(8.2)
    assert start_connector.start.x_m == pytest.approx(0.0)
    assert start_connector.start.y_m == pytest.approx(-10.0)
    assert start_connector.end.x_m == pytest.approx(0.0)
    assert end_connector.end.y_m == pytest.approx(10.0)


def test_folded_dipole_vertical_geometry_is_finite_and_non_degenerate() -> None:
    wires = _parameters(orientation=DipoleOrientation.VERTICAL).to_antenna().wires

    for wire in wires:
        for point in (wire.start, wire.end):
            assert math.isfinite(point.x_m)
            assert math.isfinite(point.y_m)
            assert math.isfinite(point.z_m)
    for wire in wires[:2]:
        assert wire.length_m > 0.0


def test_folded_dipole_rejects_invalid_orientation() -> None:
    with pytest.raises(ValueError):
        _parameters(orientation="diagonal")
