# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Quagi domain geometry, presets, and validation."""

from __future__ import annotations

import math

import pytest

from antennadesk.domain.antennas.design import (
    antenna_type_for,
    primary_dimension_m,
    with_primary_dimension,
)
from antennadesk.domain.antennas.family import (
    AntennaFamily,
    antenna_family,
    antenna_template_id,
)
from antennadesk.domain.antennas.materials import ALUMINUM, COPPER
from antennadesk.domain.antennas.polarization import Polarization
from antennadesk.domain.antennas.quagi import (
    ANTENNA_TYPE_QUAGI,
    QUAGI_DIRECTOR_ID_PREFIX,
    QUAGI_DRIVEN_ID_PREFIX,
    QUAGI_REFLECTOR_ID_PREFIX,
    QuagiDirector,
    QuagiParameters,
    QuagiPreset,
    quagi_minimum_height_m,
    quagi_parameters,
)
from antennadesk.domain.environment.ground import GroundModel


def test_quagi_cebik_wb4wen_presets_match_the_dossier() -> None:
    seven = quagi_parameters(QuagiPreset.WB4WEN_7_2M)
    eight = quagi_parameters(QuagiPreset.WB4WEN_8_2M)

    assert seven.frequency_hz == pytest.approx(146_000_000.0)
    assert seven.element_count == 7
    assert seven.director_count == 5
    assert seven.reflector_side_m == pytest.approx(22.398 * 0.0254)
    assert seven.driven_side_m == pytest.approx(21.400 * 0.0254)
    assert seven.driven_position_m == pytest.approx(21.000 * 0.0254)
    assert seven.boom_length_m == pytest.approx(132.109 * 0.0254)
    assert seven.loop_radius_m == pytest.approx(0.125 * 0.0254)
    assert seven.director_radius_m == pytest.approx(0.125 * 0.0254)
    assert QuagiPreset.WB4WEN_7_2M.default_director_radius_m == pytest.approx(
        seven.director_radius_m
    )
    assert seven.wavelength_m == pytest.approx(299_792_458.0 / 146_000_000.0)
    assert [director.length_m for director in seven.directors] == pytest.approx(
        [35.126 * 0.0254, 34.076 * 0.0254, 34.076 * 0.0254, 34.076 * 0.0254, 34.076 * 0.0254]
    )

    assert eight.element_count == 8
    assert eight.driven_side_m == pytest.approx(21.300 * 0.0254)
    assert eight.boom_length_m == pytest.approx(163.000 * 0.0254)
    assert eight.directors[-1].length_m == pytest.approx(31.000 * 0.0254)


def test_quagi_arrl_handbook_n6nb_and_432_presets_match_the_dossier() -> None:
    handbook = quagi_parameters(QuagiPreset.ARRL_7_2M)
    n6nb_144 = quagi_parameters(QuagiPreset.N6NB_8_2M_144_5)
    n6nb_147 = quagi_parameters(QuagiPreset.N6NB_8_2M_147)
    arrl_432 = quagi_parameters(QuagiPreset.ARRL_15_70CM)

    assert handbook.reflector_side_m == pytest.approx(21.54 * 0.0254)
    assert handbook.driven_side_m == pytest.approx(21.20 * 0.0254)
    assert handbook.boom_length_m == pytest.approx(138.98 * 0.0254)
    assert handbook.loop_radius_m == pytest.approx(0.0641 * 0.0254 / 2.0)

    assert n6nb_144.frequency_hz == pytest.approx(144_500_000.0)
    assert n6nb_144.reflector_side_m == pytest.approx(0.550)
    assert n6nb_144.driven_side_m == pytest.approx(0.52075)
    assert n6nb_144.boom_length_m == pytest.approx(4.205)
    assert n6nb_144.directors[0].length_m == pytest.approx(0.913)
    assert n6nb_144.directors[-1].length_m == pytest.approx(0.889)
    assert n6nb_147.frequency_hz == pytest.approx(147_000_000.0)
    assert n6nb_147.reflector_side_m == pytest.approx(0.53975)
    assert n6nb_147.driven_side_m == pytest.approx(0.508)
    assert n6nb_147.boom_length_m == pytest.approx(4.126)

    assert arrl_432.frequency_hz == pytest.approx(432_000_000.0)
    assert arrl_432.element_count == 15
    assert arrl_432.director_count == 13
    assert arrl_432.reflector_side_m == pytest.approx(0.1778)
    assert arrl_432.driven_side_m == pytest.approx(0.16906875)
    assert arrl_432.driven_position_m == pytest.approx(0.1778)
    assert arrl_432.boom_length_m == pytest.approx(137.4375 * 0.0254)
    assert arrl_432.directors[0].length_m == pytest.approx(11.75 * 0.0254)
    assert arrl_432.directors[-1].length_m == pytest.approx(11.0625 * 0.0254)


def test_quagi_frequency_scaling_preserves_height_and_radii() -> None:
    original = quagi_parameters(QuagiPreset.WB4WEN_7_2M, height_m=8.0)
    scaled = quagi_parameters(
        QuagiPreset.WB4WEN_7_2M,
        frequency_hz=292_000_000.0,
        height_m=8.0,
    )

    ratio = 146.0 / 292.0
    assert scaled.frequency_hz == pytest.approx(292_000_000.0)
    assert scaled.reflector_side_m == pytest.approx(original.reflector_side_m * ratio)
    assert scaled.driven_position_m == pytest.approx(original.driven_position_m * ratio)
    assert scaled.boom_length_m == pytest.approx(original.boom_length_m * ratio)
    assert scaled.directors[0].length_m == pytest.approx(original.directors[0].length_m * ratio)
    assert scaled.height_m == pytest.approx(8.0)
    assert scaled.loop_radius_m == pytest.approx(original.loop_radius_m)
    assert scaled.director_radius_m == pytest.approx(original.director_radius_m)


def test_quagi_horizontal_geometry_feed_and_directors() -> None:
    parameters = quagi_parameters(QuagiPreset.WB4WEN_7_2M, height_m=10.0, azimuth_deg=0.0)
    model = parameters.to_antenna()
    by_id = {wire.id: wire for wire in model.wires}

    assert len(model.wires) == 4 + 4 + parameters.director_count
    assert model.feed.wire_id == f"{QUAGI_DRIVEN_ID_PREFIX}0"
    assert model.feed.offset_m == pytest.approx(parameters.driven_side_m / 2.0)
    feed_point = model.feed_wire.point_at(model.feed.offset_m)
    assert feed_point.x_m == pytest.approx(parameters.driven_position_m)
    assert feed_point.y_m == pytest.approx(0.0)
    assert feed_point.z_m == pytest.approx(parameters.height_m - parameters.driven_side_m / 2.0)
    assert parameters.feed_height_m == pytest.approx(feed_point.z_m)

    reflector = by_id[f"{QUAGI_REFLECTOR_ID_PREFIX}0"]
    assert reflector.start.y_m == pytest.approx(-parameters.reflector_side_m / 2.0)
    assert reflector.start.z_m == pytest.approx(
        parameters.height_m - parameters.reflector_side_m / 2.0
    )
    assert reflector.length_m == pytest.approx(parameters.reflector_side_m)

    director = by_id[f"{QUAGI_DIRECTOR_ID_PREFIX}5"]
    assert director.start.x_m == pytest.approx(parameters.boom_length_m)
    assert director.start.z_m == pytest.approx(parameters.height_m)
    assert director.end.z_m == pytest.approx(parameters.height_m)
    assert director.length_m == pytest.approx(parameters.directors[-1].length_m)
    assert director.radius_m == pytest.approx(parameters.director_radius_m)

    assert parameters.total_conductor_length_m == pytest.approx(
        4.0 * parameters.reflector_side_m
        + 4.0 * parameters.driven_side_m
        + sum(item.length_m for item in parameters.directors)
    )
    assert parameters.top_height_m == pytest.approx(
        parameters.height_m + parameters.reflector_side_m / 2.0
    )
    assert parameters.lowest_point_m == pytest.approx(
        parameters.height_m - parameters.reflector_side_m / 2.0
    )


def test_quagi_vertical_polarization_rotates_directors_and_feed_side() -> None:
    parameters = quagi_parameters(
        QuagiPreset.WB4WEN_7_2M,
        height_m=10.0,
        azimuth_deg=90.0,
        polarization=Polarization.VERTICAL,
        material=COPPER,
    )
    model = parameters.to_antenna()
    by_id = {wire.id: wire for wire in model.wires}

    assert model.feed.wire_id == f"{QUAGI_DRIVEN_ID_PREFIX}1"
    assert parameters.feed_height_m == pytest.approx(10.0)
    feed_point = model.feed_wire.point_at(model.feed.offset_m)
    assert feed_point.z_m == pytest.approx(10.0)
    # The boom runs along +Y after a 90 degree azimuth rotation.
    assert feed_point.y_m == pytest.approx(parameters.driven_position_m)
    # The right vertical side sits at local y=+side/2, which maps to x=-side/2.
    assert feed_point.x_m == pytest.approx(-parameters.driven_side_m / 2.0)

    director = by_id[f"{QUAGI_DIRECTOR_ID_PREFIX}1"]
    assert director.start.y_m == pytest.approx(director.end.y_m)
    assert director.start.x_m == pytest.approx(director.end.x_m)
    assert director.start.z_m == pytest.approx(10.0 - director.length_m / 2.0)
    assert director.end.z_m == pytest.approx(10.0 + director.length_m / 2.0)
    assert director.radius_m == pytest.approx(parameters.director_radius_m)
    assert director.material == COPPER


def test_quagi_minimum_height_uses_the_vertical_extent_for_polarization() -> None:
    horizontal = quagi_minimum_height_m(QuagiPreset.WB4WEN_7_2M)
    vertical = quagi_minimum_height_m(
        QuagiPreset.WB4WEN_7_2M,
        polarization=Polarization.VERTICAL,
    )
    reference = quagi_parameters(QuagiPreset.WB4WEN_7_2M)

    assert horizontal == pytest.approx(reference.reflector_side_m / 2.0)
    assert vertical == pytest.approx(
        max(
            reference.reflector_side_m / 2.0,
            max(director.length_m for director in reference.directors) / 2.0,
        )
    )
    assert vertical >= horizontal


def test_quagi_identity_has_no_single_primary_dimension() -> None:
    parameters = quagi_parameters()

    assert ANTENNA_TYPE_QUAGI == "quagi"
    assert antenna_type_for(parameters) == "quagi"
    assert antenna_family(parameters) is AntennaFamily.YAGI
    assert antenna_template_id(parameters) == "quagi"
    assert parameters.template_name == "Quagi"
    with pytest.raises(TypeError, match="no single primary dimension"):
        primary_dimension_m(parameters)
    with pytest.raises(TypeError, match="no single primary dimension"):
        with_primary_dimension(parameters, 1.0)


def test_quagi_validation_rejects_invalid_geometry() -> None:
    base = quagi_parameters()
    with pytest.raises(ValueError, match="at least one director"):
        QuagiParameters(
            frequency_hz=base.frequency_hz,
            reflector_side_m=base.reflector_side_m,
            driven_side_m=base.driven_side_m,
            driven_position_m=base.driven_position_m,
            directors=(),
            height_m=base.height_m,
            loop_radius_m=base.loop_radius_m,
            director_radius_m=base.director_radius_m,
        )
    with pytest.raises(ValueError, match="ahead of the driven"):
        QuagiParameters(
            frequency_hz=base.frequency_hz,
            reflector_side_m=base.reflector_side_m,
            driven_side_m=base.driven_side_m,
            driven_position_m=base.driven_position_m,
            directors=(QuagiDirector(base.driven_position_m / 2.0, 0.4),),
            height_m=base.height_m,
            loop_radius_m=base.loop_radius_m,
            director_radius_m=base.director_radius_m,
        )
    with pytest.raises(ValueError, match="driven_side_m must exceed"):
        QuagiParameters(
            frequency_hz=base.frequency_hz,
            reflector_side_m=base.reflector_side_m,
            driven_side_m=base.loop_radius_m,
            driven_position_m=base.driven_position_m,
            directors=base.directors,
            height_m=base.height_m,
            loop_radius_m=base.loop_radius_m,
            director_radius_m=base.director_radius_m,
        )
    with pytest.raises(ValueError, match="spacing"):
        QuagiParameters(
            frequency_hz=base.frequency_hz,
            reflector_side_m=base.reflector_side_m,
            driven_side_m=base.driven_side_m,
            driven_position_m=0.0001,
            directors=base.directors,
            height_m=base.height_m,
            loop_radius_m=base.loop_radius_m,
            director_radius_m=base.director_radius_m,
        )
    with pytest.raises(ValueError, match="below ground"):
        quagi_parameters(height_m=0.1)
    with pytest.raises(ValueError):
        QuagiDirector(0.0, 0.5)
    with pytest.raises(ValueError):
        QuagiDirector(1.0, -0.5)
    with pytest.raises(ValueError):
        quagi_parameters(frequency_hz=0.0)


def test_quagi_presets_cover_all_published_variants_and_defaults() -> None:
    assert set(QuagiPreset) == {
        QuagiPreset.WB4WEN_7_2M,
        QuagiPreset.WB4WEN_8_2M,
        QuagiPreset.ARRL_7_2M,
        QuagiPreset.N6NB_8_2M_144_5,
        QuagiPreset.N6NB_8_2M_147,
        QuagiPreset.ARRL_15_70CM,
    }
    parameters = quagi_parameters()
    assert parameters.material is ALUMINUM
    assert parameters.ground == GroundModel.free_space()
    assert parameters.polarization is Polarization.HORIZONTAL
    assert parameters.azimuth_deg == pytest.approx(0.0)
    assert parameters.height_m == pytest.approx(10.0)


def test_quagi_azimuth_rotates_boom_and_loops() -> None:
    parameters = quagi_parameters(azimuth_deg=90.0)
    model = parameters.to_antenna()
    by_id = {wire.id: wire for wire in model.wires}
    director = by_id[f"{QUAGI_DIRECTOR_ID_PREFIX}1"]
    reflector_bottom = by_id[f"{QUAGI_REFLECTOR_ID_PREFIX}0"]

    director_center_x = (director.start.x_m + director.end.x_m) / 2.0
    assert director.start.y_m == pytest.approx(parameters.directors[0].position_m)
    assert director.end.y_m == pytest.approx(parameters.directors[0].position_m)
    assert director_center_x == pytest.approx(0.0)
    assert reflector_bottom.start.x_m == pytest.approx(parameters.reflector_side_m / 2.0)
    assert reflector_bottom.end.x_m == pytest.approx(-parameters.reflector_side_m / 2.0)
    assert math.isclose(reflector_bottom.start.y_m, reflector_bottom.end.y_m, abs_tol=1e-12)
