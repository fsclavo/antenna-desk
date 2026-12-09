# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import math

import pytest

from antennadesk.domain.antennas.dipole import DipoleOrientation, DipoleParameters
from antennadesk.domain.antennas.materials import ALUMINUM
from antennadesk.domain.environment.ground import GroundModel


def test_dipole_generates_centered_wire(dipole_parameters: DipoleParameters) -> None:
    antenna = dipole_parameters.to_antenna()

    assert antenna.name == "Dipole"
    assert antenna.design_frequency_hz == pytest.approx(7_100_000.0)
    assert len(antenna.wires) == 1

    wire = antenna.wires[0]
    assert wire.id == "radiator"
    assert wire.length_m == pytest.approx(20.0)
    assert wire.start.x_m == pytest.approx(-10.0)
    assert wire.end.x_m == pytest.approx(10.0)
    assert wire.start.z_m == pytest.approx(8.0)
    assert wire.end.z_m == pytest.approx(8.0)
    assert antenna.feed.wire_id == "radiator"
    assert antenna.feed.offset_m == pytest.approx(10.0)


def test_sagged_dipole_samples_a_parabolic_path() -> None:
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        sag_m=1.5,
    )
    antenna = parameters.to_antenna()

    assert len(antenna.wires) == 9
    assert antenna.wires[0].start.z_m == pytest.approx(8.0)
    assert antenna.wires[-1].end.z_m == pytest.approx(8.0)
    assert min(
        point.z_m for wire in antenna.wires for point in (wire.start, wire.end)
    ) == pytest.approx(6.5185, abs=1e-3)
    assert antenna.feed.wire_id == "dipole-sag-4"
    assert antenna.feed.offset_m == pytest.approx(antenna.wires[4].length_m / 2.0)
    feed_wire = antenna.feed_wire
    assert feed_wire is not None
    assert feed_wire.start.z_m == pytest.approx(6.5185, abs=1e-3)
    assert parameters.conductor_length_m > parameters.total_length_m


def test_sag_is_rejected_for_a_vertical_dipole() -> None:
    with pytest.raises(ValueError, match="horizontal"):
        DipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            height_m=2.0,
            orientation=DipoleOrientation.VERTICAL,
            sag_m=0.5,
        )


def test_sag_must_be_smaller_than_the_wire_height() -> None:
    with pytest.raises(ValueError, match="smaller than"):
        DipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            height_m=1.0,
            sag_m=1.0,
        )


@pytest.mark.parametrize(
    "orientation",
    [DipoleOrientation.HORIZONTAL, DipoleOrientation.VERTICAL],
)
def test_dipole_to_antenna_preserves_the_conductor_material(
    orientation: DipoleOrientation,
) -> None:
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        orientation=orientation,
        material=ALUMINUM,
    )

    antenna = parameters.to_antenna()

    assert all(wire.material is ALUMINUM for wire in antenna.wires)


def test_azimuth_rotates_the_wire() -> None:
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        azimuth_deg=90.0,
    )
    wire = parameters.to_antenna().wires[0]

    assert wire.start.x_m == pytest.approx(0.0, abs=1e-12)
    assert wire.start.y_m == pytest.approx(-10.0)
    assert wire.end.x_m == pytest.approx(0.0, abs=1e-12)
    assert wire.end.y_m == pytest.approx(10.0)


def test_azimuth_is_normalized() -> None:
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        azimuth_deg=370.0,
    )
    assert parameters.azimuth_deg == pytest.approx(10.0)


def test_with_length_returns_a_new_value(dipole_parameters: DipoleParameters) -> None:
    edited = dipole_parameters.with_length(19.5)

    assert edited is not dipole_parameters
    assert edited.total_length_m == pytest.approx(19.5)
    assert dipole_parameters.total_length_m == pytest.approx(20.0)
    assert edited.to_antenna().wires[0].length_m == pytest.approx(19.5)


def test_wavelength_and_half_length(dipole_parameters: DipoleParameters) -> None:
    assert dipole_parameters.wavelength_m == pytest.approx(299_792_458.0 / 7_100_000.0)
    assert dipole_parameters.half_length_m == pytest.approx(10.0)


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("frequency_hz", 0.0),
        ("frequency_hz", -1.0),
        ("total_length_m", 0.0),
        ("height_m", -1.0),
        ("wire_radius_m", 0.0),
        ("frequency_hz", math.nan),
    ],
)
def test_invalid_parameters_are_rejected(field: str, value: float) -> None:
    values = {
        "frequency_hz": 7_100_000.0,
        "total_length_m": 20.0,
        "height_m": 8.0,
        "wire_radius_m": 0.001,
    }
    values[field] = value

    with pytest.raises(ValueError):
        DipoleParameters(**values)


def test_finite_ground_is_preserved(dipole_parameters: DipoleParameters) -> None:
    ground = GroundModel.finite(
        relative_permittivity=13.0,
        conductivity_s_per_m=0.005,
    )
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        ground=ground,
    )
    assert parameters.to_antenna().environment.ground == ground


def test_vertical_dipole_generates_a_base_height_wire() -> None:
    from antennadesk.domain.antennas.dipole import DipoleOrientation

    parameters = DipoleParameters(
        frequency_hz=30_000_000.0,
        total_length_m=5.0,
        height_m=2.0,
        orientation=DipoleOrientation.VERTICAL,
        wire_radius_m=0.3,
    )
    antenna = parameters.to_antenna()
    wire = antenna.wires[0]

    assert wire.start.x_m == pytest.approx(0.0)
    assert wire.start.y_m == pytest.approx(0.0)
    assert wire.start.z_m == pytest.approx(2.0)
    assert wire.end.z_m == pytest.approx(7.0)
    assert wire.length_m == pytest.approx(5.0)
    assert antenna.feed.offset_m == pytest.approx(2.5)


def test_sagged_dipole_uses_the_sag_path_for_a_shallow_sag() -> None:
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        sag_m=0.5,
    )

    antenna = parameters.to_antenna()

    assert len(antenna.wires) == 9
    lowest = min(point.z_m for wire in antenna.wires for point in (wire.start, wire.end))
    assert 7.5 < lowest < 8.0


def test_sagged_dipole_accepts_a_low_height_with_a_shallow_sag() -> None:
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=0.5,
        sag_m=0.1,
    )

    antenna = parameters.to_antenna()

    assert len(antenna.wires) == 9
    lowest = min(point.z_m for wire in antenna.wires for point in (wire.start, wire.end))
    assert 0.4 < lowest < 0.5


def test_sagged_dipole_preserves_environment_material_and_azimuth() -> None:
    ground = GroundModel.finite(
        relative_permittivity=13.0,
        conductivity_s_per_m=0.005,
    )
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        azimuth_deg=90.0,
        wire_radius_m=0.001,
        material=ALUMINUM,
        ground=ground,
        sag_m=0.5,
    )

    antenna = parameters.to_antenna()

    assert antenna.environment.ground == ground
    assert all(wire.material is ALUMINUM for wire in antenna.wires)
    assert all(wire.start.x_m == pytest.approx(0.0, abs=1e-9) for wire in antenna.wires)
    assert all(wire.end.x_m == pytest.approx(0.0, abs=1e-9) for wire in antenna.wires)
    assert antenna.wires[0].start.y_m == pytest.approx(-10.0)
    assert antenna.wires[-1].end.y_m == pytest.approx(10.0)
