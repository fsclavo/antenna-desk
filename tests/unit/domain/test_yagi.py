# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import math
from dataclasses import replace

import pytest

from antennadesk.domain.antennas.polarization import Polarization
from antennadesk.domain.antennas.yagi import (
    YagiElement,
    YagiMatchType,
    YagiParameters,
    nbs_five_element,
    yagi_gross_frequency_mismatch,
)
from antennadesk.domain.environment.ground import GroundModel
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.spec import SimulationSpec


def test_yagi_frequency_mismatch_flags_a_twenty_metre_design_at_2_4_ghz() -> None:
    yagi = YagiParameters(
        frequency_hz=2_400_000_000.0,
        elements=(
            YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
            YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
        ),
        height_m=1.0,
    )

    mismatch = yagi_gross_frequency_mismatch(yagi)

    assert mismatch is not None
    index, ratio = mismatch
    assert index == 0
    assert ratio > 10.0


def test_yagi_frequency_mismatch_accepts_the_nbs_design_at_its_frequency() -> None:
    yagi = nbs_five_element(frequency_hz=50_100_000.0, height_m=1.0)

    assert yagi_gross_frequency_mismatch(yagi) is None


def test_nbs_preset_has_the_published_element_positions() -> None:
    yagi = nbs_five_element(frequency_hz=50_100_000.0, height_m=0.0)

    wavelength = 299_792_458.0 / 50_100_000.0
    assert len(yagi.elements) == 5
    assert yagi.driven_index == 1
    assert [element.position_m for element in yagi.elements] == pytest.approx(
        [0.0, 0.2 * wavelength, 0.4 * wavelength, 0.6 * wavelength, 0.8 * wavelength]
    )
    assert yagi.elements[1].length_m == pytest.approx(0.5 * wavelength)


def test_yagi_generates_parallel_wires_and_center_feed() -> None:
    yagi = nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0)
    parameters = yagi.to_custom_parameters()

    assert len(parameters.wires) == 5
    assert all(wire.start.z_m == 8.0 and wire.end.z_m == 8.0 for wire in parameters.wires)
    assert parameters.feed.wire_id == "element-2"
    assert parameters.feed.offset_m == pytest.approx(parameters.wires[1].length_m / 2.0)
    assert parameters.generator_id == "yagi"
    assert parameters.generator_name == "Yagi"
    assert parameters.wires[0].start.x_m == pytest.approx(0.0)
    assert parameters.wires[1].start.x_m > parameters.wires[0].start.x_m


def test_yagi_vertical_polarization_keeps_the_boom_horizontal() -> None:
    yagi = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        azimuth_deg=35.0,
        polarization=Polarization.VERTICAL,
    )
    parameters = yagi.to_custom_parameters()

    assert yagi.polarization is Polarization.VERTICAL
    assert len(parameters.wires) == 5
    for element, wire in zip(yagi.elements, parameters.wires, strict=True):
        assert wire.start.x_m == pytest.approx(wire.end.x_m)
        assert wire.start.y_m == pytest.approx(wire.end.y_m)
        assert wire.length_m == pytest.approx(element.length_m)
        midpoint_z = (wire.start.z_m + wire.end.z_m) / 2.0
        assert midpoint_z == pytest.approx(8.0)
    driven = parameters.wires[1]
    assert parameters.feed.offset_m == pytest.approx(driven.length_m / 2.0)


def test_yagi_tapered_elements_add_three_wires_each() -> None:
    parameters = replace(
        nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0),
        taper_tip_length_m=0.3,
        taper_tip_radius_m=0.002,
    )
    model = parameters.to_antenna()

    assert parameters.is_tapered is True
    assert len(model.wires) == 3 * len(parameters.elements)
    tips = [wire for wire in model.wires if wire.id.endswith("-tip-left")]
    centers = [wire for wire in model.wires if wire.id.endswith("-center")]
    assert len(tips) == len(parameters.elements)
    assert all(wire.radius_m == pytest.approx(0.002) for wire in tips)
    assert all(wire.radius_m == pytest.approx(parameters.elements[0].radius_m) for wire in centers)
    feed_wire = model.feed_wire
    assert feed_wire.id == f"element-{parameters.driven_index + 1}-center"
    assert model.feed.offset_m == pytest.approx(feed_wire.length_m / 2.0)


def test_yagi_taper_rejects_folded_or_matched_driven_elements() -> None:
    base = nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0)
    with pytest.raises(ValueError, match="tapered elements"):
        replace(
            base,
            driven_folded=True,
            taper_tip_length_m=0.3,
            taper_tip_radius_m=0.002,
        )
    with pytest.raises(ValueError, match="tapered elements"):
        replace(
            base,
            match_type=YagiMatchType.BETA_HAIRPIN,
            taper_tip_length_m=0.3,
            taper_tip_radius_m=0.002,
        )


def test_yagi_taper_rejects_an_overlong_tip_or_large_tip_radius() -> None:
    base = nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0)
    with pytest.raises(ValueError, match="center section"):
        replace(
            base,
            taper_tip_length_m=5.0,
            taper_tip_radius_m=0.002,
        )
    with pytest.raises(ValueError, match="smaller than every element radius"):
        replace(
            base,
            taper_tip_length_m=0.3,
            taper_tip_radius_m=0.02,
        )


def test_yagi_folded_driven_element_adds_two_conductors_and_connectors() -> None:
    yagi = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        folded_driven=True,
        folded_spacing_m=0.1,
    )
    parameters = yagi.to_custom_parameters()
    by_id = {wire.id: wire for wire in parameters.wires}

    assert len(parameters.wires) == 8
    assert parameters.feed.wire_id == "element-2-a"
    assert {"element-2-a", "element-2-b", "element-2-end-1", "element-2-end-2"} <= set(by_id)
    assert by_id["element-2-end-1"].length_m == pytest.approx(0.1)
    assert by_id["element-2-end-2"].length_m == pytest.approx(0.1)
    assert by_id["element-2-a"].start.z_m == pytest.approx(8.0)
    assert by_id["element-2-b"].start.z_m == pytest.approx(8.0)
    assert by_id["element-2-b"].start.x_m - by_id["element-2-a"].start.x_m == pytest.approx(0.1)
    assert yagi.elements[1].length_m == pytest.approx(by_id["element-2-a"].length_m)


def test_nbs_folded_preset_uses_a_4_to_1_transformer() -> None:
    straight = nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0)
    folded = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        folded_driven=True,
    )

    assert straight.transformer_ratio == pytest.approx(1.0)
    assert folded.transformer_ratio == pytest.approx(4.0)


def test_yagi_folded_transformer_round_trips_through_custom_parameters() -> None:
    original = replace(
        nbs_five_element(
            frequency_hz=50_100_000.0,
            height_m=8.0,
            folded_driven=True,
        ),
        transformer_ratio=6.0,
    )

    custom = original.to_custom_parameters()
    restored = YagiParameters.from_custom_parameters(custom)

    assert custom.feed_transformer_ratio == pytest.approx(6.0)
    assert restored.transformer_ratio == pytest.approx(6.0)


def test_yagi_rejects_an_invalid_transformer_ratio() -> None:
    with pytest.raises(ValueError, match="transformer_ratio"):
        replace(
            nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0),
            transformer_ratio=0.0,
        )


def test_yagi_folded_driven_element_round_trips() -> None:
    original = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        azimuth_deg=35.0,
        folded_driven=True,
        folded_spacing_m=0.1,
    )

    restored = YagiParameters.from_custom_parameters(original.to_custom_parameters())

    assert restored.driven_folded is True
    assert restored.driven_fold_spacing_m == pytest.approx(0.1)
    assert restored.driven_index == original.driven_index
    assert restored.azimuth_deg == pytest.approx(original.azimuth_deg)
    assert [element.position_m for element in restored.elements] == pytest.approx(
        [element.position_m for element in original.elements]
    )


def test_yagi_beta_hairpin_adds_a_split_driven_element_and_stub() -> None:
    yagi = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        match_type=YagiMatchType.BETA_HAIRPIN,
        match_length_m=0.2,
        match_spacing_m=0.1,
    )
    parameters = yagi.to_custom_parameters()
    by_id = {wire.id: wire for wire in parameters.wires}

    assert len(parameters.wires) == 10
    assert parameters.feed.wire_id == "element-2-feed"
    assert parameters.feed.offset_m == pytest.approx(0.05)
    assert {"element-2-left", "element-2-right", "element-2-feed"} <= set(by_id)
    assert {"element-2-hairpin-a", "element-2-hairpin-b", "element-2-hairpin-short"} <= set(by_id)
    assert by_id["element-2-feed"].length_m == pytest.approx(0.1)
    assert by_id["element-2-hairpin-a"].length_m == pytest.approx(0.2)
    assert by_id["element-2-left"].length_m + by_id["element-2-feed"].length_m + (
        by_id["element-2-right"].length_m
    ) == pytest.approx(yagi.elements[1].length_m)


def test_yagi_beta_hairpin_round_trips() -> None:
    original = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        azimuth_deg=35.0,
        match_type=YagiMatchType.BETA_HAIRPIN,
        match_length_m=0.2,
        match_spacing_m=0.1,
    )

    restored = YagiParameters.from_custom_parameters(original.to_custom_parameters())

    assert restored.match_type is YagiMatchType.BETA_HAIRPIN
    assert restored.match_length_m == pytest.approx(0.2)
    assert restored.match_spacing_m == pytest.approx(0.1)
    assert restored.driven_index == original.driven_index
    assert restored.azimuth_deg == pytest.approx(original.azimuth_deg)
    assert [element.length_m for element in restored.elements] == pytest.approx(
        [element.length_m for element in original.elements]
    )


def test_yagi_beta_hairpin_rejects_folded_driven_and_bad_spacing() -> None:
    with pytest.raises(ValueError, match="straight driven"):
        nbs_five_element(
            frequency_hz=50_100_000.0,
            height_m=8.0,
            folded_driven=True,
            match_type=YagiMatchType.BETA_HAIRPIN,
        )
    with pytest.raises(ValueError, match="match_spacing_m"):
        nbs_five_element(
            frequency_hz=50_100_000.0,
            height_m=8.0,
            match_type=YagiMatchType.BETA_HAIRPIN,
            match_spacing_m=100.0,
        )
    with pytest.raises(ValueError, match="twice the driven-element radius"):
        nbs_five_element(
            frequency_hz=50_100_000.0,
            height_m=8.0,
            radius_m=0.00635,
            match_type=YagiMatchType.BETA_HAIRPIN,
            match_spacing_m=0.01,
            match_length_m=0.2,
        )
    with pytest.raises(ValueError, match="twice the driven-element radius"):
        nbs_five_element(
            frequency_hz=50_100_000.0,
            height_m=8.0,
            radius_m=0.00635,
            match_type=YagiMatchType.BETA_HAIRPIN,
            match_spacing_m=0.1,
            match_length_m=0.01,
        )


def test_yagi_vertical_folded_driven_element_round_trips() -> None:
    original = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        azimuth_deg=35.0,
        polarization=Polarization.VERTICAL,
        folded_driven=True,
        folded_spacing_m=0.12,
    )
    parameters = original.to_custom_parameters()
    folded_ids = {
        "element-2-a",
        "element-2-b",
        "element-2-end-1",
        "element-2-end-2",
    }
    assert folded_ids <= {wire.id for wire in parameters.wires}

    restored = YagiParameters.from_custom_parameters(parameters)

    assert restored.polarization is Polarization.VERTICAL
    assert restored.driven_folded is True
    assert restored.driven_fold_spacing_m == pytest.approx(0.12)


def test_yagi_folded_spacing_must_be_positive() -> None:
    with pytest.raises(ValueError, match="driven_fold_spacing_m"):
        nbs_five_element(
            frequency_hz=50_100_000.0,
            height_m=8.0,
            folded_driven=True,
            folded_spacing_m=0.0,
        )


def test_yagi_vertical_round_trip_restores_polarization_and_azimuth() -> None:
    original = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        azimuth_deg=35.0,
        polarization=Polarization.VERTICAL,
    )

    restored = YagiParameters.from_custom_parameters(original.to_custom_parameters())

    assert restored.polarization is Polarization.VERTICAL
    assert restored.height_m == pytest.approx(original.height_m)
    assert restored.azimuth_deg == pytest.approx(original.azimuth_deg)
    assert restored.driven_index == original.driven_index
    assert [element.position_m for element in restored.elements] == pytest.approx(
        [element.position_m for element in original.elements]
    )
    assert [element.length_m for element in restored.elements] == pytest.approx(
        [element.length_m for element in original.elements]
    )


def test_yagi_vertical_rejects_elements_below_ground() -> None:
    with pytest.raises(ValueError, match="below ground"):
        nbs_five_element(
            frequency_hz=7_100_000.0,
            height_m=10.0,
            polarization=Polarization.VERTICAL,
        )


def test_yagi_azimuth_rotates_the_boom() -> None:
    yagi = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=0.0,
        azimuth_deg=90.0,
    )
    parameters = yagi.to_custom_parameters()
    driven = parameters.wires[1]

    assert driven.start.y_m == pytest.approx(driven.end.y_m)
    assert driven.start.y_m > 0.0
    assert driven.start.x_m == pytest.approx(-driven.end.x_m)
    assert driven.start.z_m == 0.0


def test_elements_are_sorted_and_must_be_distinct() -> None:
    yagi = YagiParameters(
        frequency_hz=50_100_000.0,
        elements=(
            YagiElement(1.0, 10.0, 0.001),
            YagiElement(0.0, 10.5, 0.001),
            YagiElement(2.0, 9.5, 0.001),
        ),
        height_m=0.0,
        driven_index=0,
    )

    assert [element.position_m for element in yagi.elements] == [0.0, 1.0, 2.0]
    with pytest.raises(ValueError, match="distinct"):
        YagiParameters(
            frequency_hz=50_100_000.0,
            elements=(
                YagiElement(0.0, 10.0, 0.001),
                YagiElement(0.0, 9.0, 0.001),
            ),
            height_m=0.0,
        )


def test_yagi_requires_two_elements_and_a_valid_driven_index() -> None:
    with pytest.raises(ValueError, match="at least"):
        YagiParameters(
            frequency_hz=50_100_000.0,
            elements=(YagiElement(0.0, 10.0, 0.001),),
            height_m=0.0,
        )
    with pytest.raises(ValueError, match="driven_index"):
        YagiParameters(
            frequency_hz=50_100_000.0,
            elements=(
                YagiElement(0.0, 10.0, 0.001),
                YagiElement(1.0, 9.0, 0.001),
            ),
            height_m=0.0,
            driven_index=2,
        )


def test_yagi_preset_is_finite_and_simulatable() -> None:
    yagi = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=0.0,
        ground=GroundModel.free_space(),
    )
    parameters = yagi.to_custom_parameters()
    model = parameters.to_antenna(name="Yagi")

    assert model.design_frequency_hz == pytest.approx(50_100_000.0)
    assert math.isfinite(model.wires[0].length_m)
    assert (
        SimulationSpec(frequency_plan=FrequencyPlan.single(50_100_000.0)).frequency_plan.count == 1
    )


def test_yagi_can_be_reconstructed_from_custom_geometry() -> None:
    original = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        azimuth_deg=35.0,
    )
    restored = YagiParameters.from_custom_parameters(original.to_custom_parameters())

    assert restored.frequency_hz == pytest.approx(original.frequency_hz)
    assert restored.height_m == pytest.approx(original.height_m)
    assert restored.driven_index == original.driven_index
    assert restored.azimuth_deg == pytest.approx(original.azimuth_deg)
    assert [element.position_m for element in restored.elements] == pytest.approx(
        [element.position_m for element in original.elements]
    )
    assert [element.length_m for element in restored.elements] == pytest.approx(
        [element.length_m for element in original.elements]
    )


def test_yagi_length_mismatch_flags_quarter_wave_elements() -> None:
    from antennadesk.domain.antennas.yagi import yagi_element_length_mismatch

    frequency_hz = 7_100_000.0
    wavelength = 299_792_458.0 / frequency_hz
    wrong = YagiParameters(
        frequency_hz=frequency_hz,
        elements=(
            YagiElement(0.0, 0.25 * wavelength, 0.001),
            YagiElement(0.2 * wavelength, 0.25 * wavelength, 0.001),
        ),
        height_m=10.0,
    )
    right = YagiParameters(
        frequency_hz=frequency_hz,
        elements=(
            YagiElement(0.0, 0.49 * wavelength, 0.001),
            YagiElement(0.2 * wavelength, 0.476 * wavelength, 0.001),
        ),
        height_m=10.0,
    )

    assert yagi_element_length_mismatch(wrong) is True
    assert yagi_element_length_mismatch(right) is False


def test_yagi_optional_mast_adds_a_grounded_conductor() -> None:
    base = nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0)
    with_mast = replace(
        base,
        mast_diameter_m=0.05,
        mast_offset_m=1.5,
    )

    without_mast = base.to_custom_parameters().wires
    wires = with_mast.to_custom_parameters().wires
    mast = next(wire for wire in wires if wire.id == "mast")

    assert len(wires) == len(without_mast) + 1
    assert mast.start.z_m == 0.0
    assert mast.end.z_m == 8.0
    assert mast.radius_m == pytest.approx(0.025)
    assert mast.start.x_m == pytest.approx(
        min(element.position_m for element in base.elements) - 1.5
    )
    assert mast.start.y_m == 0.0


def test_yagi_mast_requires_a_positive_offset() -> None:
    base = nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0)

    with pytest.raises(ValueError):
        replace(base, mast_diameter_m=0.05, mast_offset_m=0.0)


def test_yagi_guy_wires_share_the_mast_top_and_reach_ground() -> None:
    base = nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0)
    with_guys = replace(
        base,
        mast_diameter_m=0.05,
        mast_offset_m=1.5,
        guy_count=3,
        guy_anchor_radius_m=2.0,
        guy_diameter_m=0.003,
    )

    wires = with_guys.to_custom_parameters().wires
    guys = [wire for wire in wires if wire.id.startswith("guy-")]

    assert len(guys) == 3
    assert all(wire.start.z_m == 8.0 for wire in guys)
    assert all(wire.end.z_m == 0.0 for wire in guys)
    assert all(wire.radius_m == pytest.approx(0.0015) for wire in guys)


def test_yagi_guy_wires_require_a_mast() -> None:
    base = nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0)

    with pytest.raises(ValueError):
        replace(
            base,
            guy_count=3,
            guy_anchor_radius_m=2.0,
            guy_diameter_m=0.003,
        )


def _gamma_yagi(**overrides: object) -> YagiParameters:
    values: dict[str, object] = {
        "frequency_hz": 50_100_000.0,
        "height_m": 8.0,
        "match_type": YagiMatchType.GAMMA,
        "match_length_m": 0.2,
        "match_spacing_m": 0.1,
        "match_rod_diameter_m": 0.01,
        "match_capacitance_f": 37.15e-12,
    }
    values.update(overrides)
    return nbs_five_element(**values)  # type: ignore[arg-type]


def test_yagi_gamma_adds_split_driven_element_rod_connectors_and_capacitor() -> None:
    from antennadesk.domain.antennas.yagi import (
        YAGI_GAMMA_CAPACITOR_LOAD_ID,
        YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID,
        YAGI_GAMMA_CONNECTOR_FAR_WIRE_ID,
        YAGI_GAMMA_ROD_WIRE_ID,
    )

    yagi = _gamma_yagi()
    parameters = yagi.to_custom_parameters()
    by_id = {wire.id: wire for wire in parameters.wires}
    driven = yagi.elements[yagi.driven_index]
    half = driven.length_m / 2.0

    assert len(parameters.wires) == len(yagi.elements) + 5
    assert parameters.feed.wire_id == YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID
    assert parameters.feed.offset_m == pytest.approx(0.05)
    assert {
        "element-2-left",
        "element-2-gamma-inner",
        "element-2-gamma-outer",
        YAGI_GAMMA_ROD_WIRE_ID,
        YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID,
        YAGI_GAMMA_CONNECTOR_FAR_WIRE_ID,
    } <= set(by_id)
    assert by_id["element-2-left"].length_m == pytest.approx(half)
    assert by_id["element-2-gamma-inner"].length_m == pytest.approx(0.2)
    assert by_id["element-2-gamma-outer"].length_m == pytest.approx(half - 0.2)
    assert by_id[YAGI_GAMMA_ROD_WIRE_ID].length_m == pytest.approx(0.2)
    assert by_id[YAGI_GAMMA_ROD_WIRE_ID].radius_m == pytest.approx(0.005)
    assert by_id[YAGI_GAMMA_ROD_WIRE_ID].start.x_m == pytest.approx(driven.position_m + 0.1)
    assert by_id[YAGI_GAMMA_ROD_WIRE_ID].start.y_m == pytest.approx(0.0)
    assert by_id[YAGI_GAMMA_ROD_WIRE_ID].end.y_m == pytest.approx(0.2)
    assert by_id[YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID].length_m == pytest.approx(0.1)
    assert by_id[YAGI_GAMMA_CONNECTOR_FAR_WIRE_ID].length_m == pytest.approx(0.1)
    assert len(parameters.loads) == 1
    load = parameters.loads[0]
    assert load.id == YAGI_GAMMA_CAPACITOR_LOAD_ID
    assert load.wire_id == YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID
    assert load.offset_m == pytest.approx(0.05)
    assert load.capacitance_f == pytest.approx(37.15e-12)

    model = yagi.to_antenna()
    assert len(model.wires) == len(parameters.wires)
    assert model.feed == parameters.feed
    assert model.loads == parameters.loads


def test_yagi_gamma_vertical_polarization_rotates_the_assembly() -> None:
    from antennadesk.domain.antennas.polarization import Polarization
    from antennadesk.domain.antennas.yagi import (
        YAGI_GAMMA_ROD_WIRE_ID,
    )

    yagi = _gamma_yagi(polarization=Polarization.VERTICAL)
    parameters = yagi.to_custom_parameters()
    by_id = {wire.id: wire for wire in parameters.wires}
    rod = by_id[YAGI_GAMMA_ROD_WIRE_ID]
    inner = by_id["element-2-gamma-inner"]
    center = by_id["gamma-connector-center"]

    assert rod.start.x_m == pytest.approx(rod.end.x_m)
    assert rod.start.y_m == pytest.approx(rod.end.y_m)
    assert rod.start.z_m == pytest.approx(8.0)
    assert rod.end.z_m == pytest.approx(8.2)
    assert inner.start.z_m == pytest.approx(8.0)
    assert inner.end.z_m == pytest.approx(8.2)
    assert center.start.z_m == pytest.approx(8.0)
    assert center.end.z_m == pytest.approx(8.0)
    assert parameters.feed.wire_id == "gamma-connector-center"
    assert parameters.feed.offset_m == pytest.approx(0.05)
    assert parameters.loads


def test_yagi_gamma_rejects_invalid_geometry_and_fields() -> None:
    base = _gamma_yagi()
    driven = base.elements[base.driven_index]
    minimum_spacing = driven.radius_m + base.match_rod_diameter_m / 2.0

    with pytest.raises(ValueError, match="straight driven"):
        replace(base, driven_folded=True)
    with pytest.raises(ValueError, match="tapered elements"):
        replace(base, taper_tip_length_m=0.3, taper_tip_radius_m=0.002)
    with pytest.raises(ValueError, match="shorter than half"):
        replace(base, match_length_m=driven.length_m / 2.0)
    with pytest.raises(ValueError, match="radii sum"):
        replace(base, match_spacing_m=minimum_spacing)
    with pytest.raises(ValueError, match="match_rod_diameter_m"):
        replace(base, match_rod_diameter_m=0.0)
    with pytest.raises(ValueError, match="match_capacitance_f"):
        replace(base, match_capacitance_f=0.0)
    with pytest.raises(ValueError, match="match_length_m"):
        replace(base, match_length_m=0.0)
    with pytest.raises(ValueError, match="match_spacing_m"):
        replace(base, match_spacing_m=0.0)

    clear = replace(base, match_spacing_m=minimum_spacing + 1e-6)
    assert clear.match_spacing_m == pytest.approx(minimum_spacing + 1e-6)


def test_yagi_gamma_round_trips_and_manages_its_capacitor() -> None:
    from antennadesk.domain.antennas.design import template_load_ids
    from antennadesk.domain.antennas.polarization import Polarization
    from antennadesk.domain.antennas.yagi import YAGI_GAMMA_CAPACITOR_LOAD_ID

    original = _gamma_yagi(
        height_m=8.0,
        azimuth_deg=35.0,
        polarization=Polarization.HORIZONTAL,
    )
    restored = YagiParameters.from_custom_parameters(original.to_custom_parameters())

    assert original.managed_load_ids == frozenset({YAGI_GAMMA_CAPACITOR_LOAD_ID})
    assert template_load_ids(original) == original.managed_load_ids
    assert (
        nbs_five_element(
            frequency_hz=50_100_000.0,
            height_m=8.0,
        ).managed_load_ids
        == frozenset()
    )
    assert restored.match_type is YagiMatchType.GAMMA
    assert restored.match_length_m == pytest.approx(original.match_length_m)
    assert restored.match_spacing_m == pytest.approx(original.match_spacing_m)
    assert restored.match_rod_diameter_m == pytest.approx(original.match_rod_diameter_m)
    assert restored.match_capacitance_f == pytest.approx(original.match_capacitance_f)
    assert restored.driven_index == original.driven_index
    assert restored.azimuth_deg == pytest.approx(original.azimuth_deg)
    assert restored.polarization is original.polarization
    assert [element.position_m for element in restored.elements] == pytest.approx(
        [element.position_m for element in original.elements]
    )
    assert [element.length_m for element in restored.elements] == pytest.approx(
        [element.length_m for element in original.elements]
    )
    restored_load = restored.to_custom_parameters().loads[0]
    original_load = original.to_custom_parameters().loads[0]
    assert restored_load.id == original_load.id
    assert restored_load.wire_id == original_load.wire_id
    assert restored_load.offset_m == pytest.approx(original_load.offset_m)
    assert restored_load.capacitance_f == pytest.approx(original_load.capacitance_f)


def test_yagi_gamma_accepts_clear_mast_and_guys_without_collision() -> None:
    from antennadesk.domain.antennas.geometry_checks import wire_pair_issues

    parameters = replace(
        _gamma_yagi(),
        mast_diameter_m=0.05,
        mast_offset_m=1.5,
        guy_count=3,
        guy_anchor_radius_m=2.0,
        guy_diameter_m=0.003,
    )
    model = parameters.to_antenna()
    ids = {wire.id for wire in model.wires}

    assert "mast" in ids
    assert {"guy-1", "guy-2", "guy-3"} <= ids
    assert "gamma-rod" in ids
    assert wire_pair_issues(model.wires) == ()
