# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import math

import pytest

from antennadesk.domain.antennas.hexbeam import published_hexbeam_parameters
from antennadesk.domain.projects.project import Project
from antennadesk.reporting.wire_schedule import (
    BOM_HEADER,
    WIRE_SCHEDULE_HEADER,
    bom_summary_rows,
    bom_to_csv,
    conductor_bom_rows,
    feed_schedule_row,
    wire_schedule_html_rows,
    wire_schedule_lines,
    wire_schedule_rows,
    wire_schedule_to_csv,
)


def test_wire_schedule_lists_every_canonical_wire(sample_project: Project) -> None:
    design = sample_project.designs[0]
    rows = wire_schedule_rows(design.antenna)

    assert len(rows) == len(design.antenna.wires)
    assert rows[0].wire_id == design.antenna.wires[0].id
    assert rows[0].length_m == design.antenna.wires[0].length_m
    assert rows[0].diameter_mm == 2.0
    assert rows[0].material == "copper"
    assert all(math.isfinite(row.length_m) for row in rows)


def test_wire_schedule_and_bom_include_the_canonical_gamma_assembly(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.yagi import (
        YAGI_GAMMA_CAPACITOR_LOAD_ID,
        YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID,
        YAGI_GAMMA_ROD_WIRE_ID,
        YagiElement,
        YagiMatchType,
        YagiParameters,
    )

    parameters = YagiParameters(
        frequency_hz=14_100_000.0,
        elements=(
            YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
            YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
        ),
        height_m=10.0,
        match_type=YagiMatchType.GAMMA,
        match_length_m=0.2,
        match_spacing_m=0.1,
        match_rod_diameter_m=0.01,
        match_capacitance_f=50e-12,
    )
    design = sample_project.designs[0].with_parameters(parameters)
    rows = wire_schedule_rows(design.antenna)
    feed = feed_schedule_row(design.antenna)
    summary = dict(bom_summary_rows(design.antenna))
    bom = conductor_bom_rows(design.antenna)
    csv_lines = wire_schedule_to_csv(design).splitlines()
    parsed = {line.split(",")[1]: line.split(",") for line in csv_lines[1:]}

    assert len(rows) == 7
    assert {row.wire_id for row in rows} == {
        "element-1",
        "element-2-left",
        "element-2-gamma-inner",
        "element-2-gamma-outer",
        YAGI_GAMMA_ROD_WIRE_ID,
        YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID,
        "gamma-connector-far",
    }
    assert feed.wire_id == YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID
    assert feed.offset_m == pytest.approx(0.05)
    assert design.antenna.loads[0].id == YAGI_GAMMA_CAPACITOR_LOAD_ID
    assert summary["Wires"] == "7"
    assert summary["Loads"] == "1"
    assert {(row.diameter_mm, row.wire_count) for row in bom} == {
        (2.0, 6),
        (10.0, 1),
    }
    assert parsed[YAGI_GAMMA_ROD_WIRE_ID][9] == "10.000000"
    assert parsed[YAGI_GAMMA_ROD_WIRE_ID][10] == "aluminum"
    assert parsed[YAGI_GAMMA_ROD_WIRE_ID][8] == "0.200000"
    assert parsed[YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID][9] == "2.000000"
    assert "aluminum,10.000000,1,0.200000" in bom_to_csv(design)


def test_wire_schedule_covers_a_bent_multi_wire_family() -> None:
    model = published_hexbeam_parameters().to_antenna()
    rows = wire_schedule_rows(model)
    feed = feed_schedule_row(model)

    assert len(rows) == 10
    assert {row.wire_id for row in rows} == {wire.id for wire in model.wires}
    assert feed.wire_id == "hexbeam-feed"
    assert feed.height_m == 10.0
    assert all(row.length_m > 0.0 for row in rows)


def test_wire_schedule_excludes_the_endfed_installation_return_proxy() -> None:
    from antennadesk.domain.antennas.endfed import (
        INSTALLATION_RETURN_ID,
        shortened_efhw_80_10_parameters,
    )

    model = shortened_efhw_80_10_parameters().to_antenna()
    rows = wire_schedule_rows(model)
    summary = dict(bom_summary_rows(model))
    feed = feed_schedule_row(model)

    assert INSTALLATION_RETURN_ID in {wire.id for wire in model.wires}
    assert len(rows) == 1
    assert rows[0].wire_id == "radiator"
    assert rows[0].length_m == pytest.approx(22.74)
    assert feed.wire_id == "radiator"
    assert feed.offset_m == pytest.approx(0.0)
    assert summary["Wires"] == "1"
    assert summary["Total conductor"] == "22.7400 m"


def test_wire_schedule_splits_a_bent_endfed_conductor_into_two_sections() -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.endfed import shortened_efhw_80_10_parameters

    model = replace(
        shortened_efhw_80_10_parameters(feed_height_m=0.0),
        bend_enabled=True,
        bend_vertical_length_m=8.0,
    ).to_antenna()
    rows = wire_schedule_rows(model)
    summary = dict(bom_summary_rows(model))

    assert len(rows) == 2
    assert [row.wire_id for row in rows] == ["radiator", "endfed-radiator-bend"]
    assert rows[0].length_m == pytest.approx(8.0)
    assert rows[1].length_m == pytest.approx(14.74)
    assert summary["Wires"] == "2"
    assert summary["Total conductor"] == "22.7400 m"


def test_conductor_bom_groups_by_material_and_diameter(
    sample_project: Project,
) -> None:
    design = sample_project.designs[0]
    rows = conductor_bom_rows(design.antenna)

    assert len(rows) == 1
    assert rows[0].material == "copper"
    assert rows[0].diameter_mm == pytest.approx(2.0)
    assert rows[0].wire_count == 1
    assert rows[0].total_length_m == pytest.approx(20.0)

    summary = dict(bom_summary_rows(design.antenna))
    assert summary["Wires"] == "1"
    assert summary["Total conductor"] == "20.0000 m"
    assert summary["Loads"] == "0"
    assert summary["Driven sources"] == "1"


def test_conductor_bom_covers_a_multi_wire_family() -> None:
    model = published_hexbeam_parameters().to_antenna()
    rows = conductor_bom_rows(model)

    assert len(rows) == 1
    assert rows[0].wire_count == 10
    assert rows[0].total_length_m == pytest.approx(sum(wire.length_m for wire in model.wires))


def test_conductor_bom_uses_the_stainless_steel_304_key_and_label() -> None:
    from antennadesk.domain.antennas.dipole import DipoleParameters
    from antennadesk.domain.antennas.materials import STAINLESS_STEEL_304
    from antennadesk.ui.i18n import Language, Translator

    model = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        material=STAINLESS_STEEL_304,
    ).to_antenna()
    rows = conductor_bom_rows(model)

    assert rows[0].material == "stainless_steel_304"
    assert rows[0].cost_key.startswith("conductor:stainless_steel_304:")
    spanish = Translator(Language.SPANISH)
    assert spanish.report("stainless_steel_304") == "acero inoxidable 304"
    assert spanish.report("Stainless steel 304") == "Acero inoxidable 304"


def test_conductor_bom_separates_materials() -> None:
    from antennadesk.domain.antennas.custom import CustomAntennaParameters
    from antennadesk.domain.antennas.feed import FeedPoint
    from antennadesk.domain.antennas.geometry import Point3D
    from antennadesk.domain.antennas.materials import ALUMINUM, COPPER
    from antennadesk.domain.antennas.wire import Wire

    parameters = CustomAntennaParameters(
        frequency_hz=7_100_000.0,
        wires=(
            Wire(
                "copper-wire",
                Point3D(0.0, 0.0, 5.0),
                Point3D(10.0, 0.0, 5.0),
                0.001,
                COPPER,
            ),
            Wire(
                "aluminum-wire",
                Point3D(0.0, 1.0, 5.0),
                Point3D(10.0, 1.0, 5.0),
                0.002,
                ALUMINUM,
            ),
        ),
        feed=FeedPoint("copper-wire", 0.0),
    )
    rows = conductor_bom_rows(parameters.to_antenna())

    assert {(row.material, row.diameter_mm) for row in rows} == {
        ("copper", 2.0),
        ("aluminum", 4.0),
    }


def test_bom_csv_has_a_header_and_the_grouped_totals(sample_project: Project) -> None:
    lines = bom_to_csv(sample_project.designs[0]).splitlines()

    assert lines[0] == ",".join(BOM_HEADER)
    assert len(lines) == 2
    assert lines[1].startswith("copper,2.000000,1,20.000000")


def test_wire_schedule_csv_has_a_header_and_one_row_per_wire(
    sample_project: Project,
) -> None:
    design = sample_project.designs[0]
    lines = wire_schedule_to_csv(design).splitlines()

    assert lines[0] == ",".join(WIRE_SCHEDULE_HEADER)
    assert len(lines) == len(design.antenna.wires) + 1
    assert design.antenna.wires[0].id in lines[1]


def test_wire_schedule_html_and_pdf_lines_include_the_feed(
    sample_project: Project,
) -> None:
    design = sample_project.designs[0]
    html_rows = wire_schedule_html_rows(design)
    lines = wire_schedule_lines(design)

    assert len(html_rows) == len(design.antenna.wires)
    assert design.antenna.wires[0].id in html_rows[0]
    assert any("Feed:" in line for line in lines)
    assert any(design.antenna.feed.wire_id in line for line in lines)


def test_wire_schedule_lists_one_shared_stack_mast() -> None:
    from antennadesk.domain.antennas.stacked_yagi import StackedYagiParameters
    from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters

    stack = StackedYagiParameters(
        yagi=YagiParameters(
            frequency_hz=14_100_000.0,
            elements=(
                YagiElement(position_m=0.0, length_m=10.2, radius_m=0.001),
                YagiElement(position_m=2.1, length_m=9.8, radius_m=0.001),
            ),
            height_m=10.0,
            mast_diameter_m=0.05,
            mast_offset_m=1.5,
            guy_count=3,
            guy_anchor_radius_m=4.0,
            guy_diameter_m=0.004,
        ),
        count=2,
        spacing_m=10.6,
    )
    model = stack.to_antenna()
    rows = wire_schedule_rows(model)
    ids = {row.wire_id for row in rows}

    assert "mast" in ids
    assert {f"guy-{index}" for index in range(1, 4)} <= ids
    assert not any(
        wire_id.startswith("level-") and ("mast" in wire_id or "guy" in wire_id) for wire_id in ids
    )
    assert sum(row.wire_count for row in conductor_bom_rows(model)) == len(model.wires)


def test_wire_schedule_covers_eggbeater_and_turnstile() -> None:
    from antennadesk.domain.antennas.eggbeater import (
        EggbeaterPreset,
        eggbeater_parameters,
    )

    for preset, expected_wires in (
        (EggbeaterPreset.EGGBEATER_70CM_M2, 40),
        (EggbeaterPreset.TURNSTILE_6M_CEBIK, 2),
    ):
        parameters = eggbeater_parameters(preset)
        model = parameters.to_antenna()
        rows = wire_schedule_rows(model)
        assert len(rows) == len(model.wires) == expected_wires
        assert {row.wire_id for row in rows} == {wire.id for wire in model.wires}
        assert all(row.length_m > 0.0 for row in rows)
        feed = feed_schedule_row(model)
        assert feed.wire_id == model.feed.wire_id
        assert feed.offset_m == pytest.approx(model.feed.offset_m)
        assert sum(row.wire_count for row in conductor_bom_rows(model)) == len(model.wires)
