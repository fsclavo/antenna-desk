# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Human-readable reports follow the display-unit policy everywhere."""

from __future__ import annotations

import html
import re
from dataclasses import replace
from uuid import uuid4

import pytest

from antennadesk.application.use_cases.create_dipole_project import (
    CreateDipoleProject,
    CreateDipoleProjectCommand,
)
from antennadesk.domain.antennas.endfed import EndFedParameters, EndFedReturnPath
from antennadesk.domain.antennas.fan_dipole import FanDipoleParameters, FanElement
from antennadesk.domain.antennas.loaded_dipole import LoadedDipoleParameters
from antennadesk.domain.antennas.loop import LoopParameters
from antennadesk.domain.antennas.magnetic_loop import MagneticLoopParameters
from antennadesk.domain.antennas.ocfd import OCFDParameters
from antennadesk.domain.antennas.quad_beam import quad_beam_parameters
from antennadesk.domain.antennas.quagi import quagi_parameters
from antennadesk.domain.antennas.stacked_yagi import (
    StackedYagiFeed,
    StackedYagiFeedMode,
    StackedYagiParameters,
)
from antennadesk.domain.antennas.trap_dipole import TrapDipoleParameters
from antennadesk.domain.antennas.vertical import VerticalParameters
from antennadesk.domain.antennas.yagi import nbs_five_element
from antennadesk.domain.projects.bom_costs import BomCostLine, BomCostRecord
from antennadesk.domain.projects.construction import AsBuiltDimension, ConstructionRecord
from antennadesk.presentation.units import DisplayUnits, LengthPolicy, UnitSystem
from antennadesk.reporting.bom_costs import convert_unit_cost
from antennadesk.reporting.construction_package import (
    as_built_rows,
    coil_trap_rows,
    hardware_bom_rows,
)
from antennadesk.reporting.construction_sheet import render_construction_sheet
from antennadesk.reporting.design_summary import design_summary_rows
from antennadesk.reporting.wire_schedule import conductor_bom_rows
from antennadesk.ui.i18n import Language, Translator

IMPERIAL_AUTO = DisplayUnits(UnitSystem.IMPERIAL, LengthPolicy.AUTO)
IMPERIAL_FIXED = DisplayUnits(UnitSystem.IMPERIAL, LengthPolicy.FIXED)
METRIC_AUTO = DisplayUnits(UnitSystem.METRIC, LengthPolicy.AUTO)
METRIC_FIXED = DisplayUnits(UnitSystem.METRIC, LengthPolicy.FIXED)

_ALLOWED_METRES = re.compile(
    r"(MHz|S/m|dB/100 m|mm|cm|m²|/ m|"
    r"\b\d+(?:/\d+)? m (?:trap dipole|dipole|band|J-pole)|"
    r"\bon \d+ m)"
)
_UNEXPECTED_METRES = re.compile(r"(?<![A-Za-z]) m\b")


def _project(parameters):
    return CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="Units matrix",
            variant_name="Initial",
            parameters=parameters,
        )
    )


def _summary(parameters, units: DisplayUnits = IMPERIAL_AUTO) -> dict[str, str]:
    return dict(design_summary_rows(parameters, display_units=units))


def _sheet(parameters, units: DisplayUnits = IMPERIAL_AUTO, *, project=None, language="en"):
    project = project or _project(parameters)
    translator = Translator(Language.SPANISH if language == "es" else Language.ENGLISH)
    return render_construction_sheet(
        project,
        project.designs[0],
        None,
        labeler=translator.report,
        language=language,
        display_units=units,
    )


def _paragraphs(markup: str) -> tuple[str, ...]:
    return tuple(
        html.unescape(re.sub(r"<[^>]+>", "", match))
        for match in re.findall(r"<p>(.*?)</p>", markup, flags=re.DOTALL)
    )


def test_gamma_yagi_summary_and_sheet_follow_display_units() -> None:
    from antennadesk.domain.antennas.yagi import (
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

    summary = _summary(parameters, IMPERIAL_AUTO)
    sheet = _sheet(parameters, IMPERIAL_AUTO)

    assert summary["Gamma rod length"] == "7.87 in"
    assert summary["Gamma spacing"] == "3.94 in"
    assert summary["Gamma rod diameter"] == "0.39 in"
    assert summary["Gamma capacitance"] == "50.000 pF"
    assert "0.2000 m" not in sheet
    assert "7.87 in" in sheet
    assert "3.94 in" in sheet
    assert "0.39 in" in sheet
    assert "50.000 pF" in sheet


def test_affected_summary_rows_use_imperial_lengths() -> None:
    trap = _summary(
        TrapDipoleParameters(
            frequency_hz=7_100_000.0,
            high_band_frequency_hz=14_100_000.0,
            inner_length_m=10.0,
            outer_length_m=3.0,
            trap_frequency_hz=14_100_000.0,
            trap_inductance_h=5e-6,
        )
    )
    assert "ft" in trap["Outer section"]
    assert "ft" in trap["Trap positions"]
    assert " m" not in trap["Outer section"]

    ocfd = _summary(OCFDParameters(frequency_hz=7_100_000.0, total_length_m=20.0))
    assert "ft" in ocfd["Feed offset"]
    assert " m" not in ocfd["Feed offset"]

    loaded = _summary(
        LoadedDipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            loading_coil_enabled=True,
            loading_coil_inductance_h=10e-6,
            link_offset_m=2.0,
        )
    )
    assert "ft" in loaded["Link offset"]
    assert " m" not in loaded["Link offset"]

    yagi = _summary(
        replace(
            nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0),
            taper_tip_length_m=0.2,
            taper_tip_radius_m=0.0005,
        )
    )
    assert " in " in yagi["Tapered tips"] or " ft " in yagi["Tapered tips"]
    assert "mm radius" in yagi["Tapered tips"]
    assert " m " not in yagi["Tapered tips"]

    endfed = _summary(
        EndFedParameters(
            frequency_hz=7_100_000.0,
            length_m=20.0,
            feed_section_length_m=2.0,
            installation_return_length_m=5.0,
            return_path=EndFedReturnPath.INSTALLATION_PROXY,
            bend_enabled=True,
            bend_vertical_length_m=8.0,
            feed_height_m=2.0,
            end_height_m=10.0,
            transformer_ratio=49.0,
            loading_coil_enabled=True,
            loading_coil_offset_m=12.0,
            loading_coil_inductance_h=20e-6,
        )
    )
    assert "ft" in endfed["Installation return"]
    assert "ft" in endfed["Coil position"]
    assert " m" not in endfed["Installation return"]
    assert " m" not in endfed["Coil position"]

    counterpoise = _summary(
        EndFedParameters(
            frequency_hz=7_100_000.0,
            length_m=20.0,
            return_path=EndFedReturnPath.COUNTERPOISE,
            counterpoise_length_m=6.0,
        )
    )
    assert "ft" in counterpoise["Counterpoise"]
    assert " m" not in counterpoise["Counterpoise"]

    vertical = _summary(
        VerticalParameters(
            frequency_hz=7_100_000.0,
            height_m=5.0,
            base_height_m=1.0,
            radial_count=4,
            radial_length_m=5.0,
            radial_droop_deg=5.0,
            loading_coil_enabled=True,
            loading_coil_offset_m=2.0,
            loading_coil_inductance_h=10e-6,
            top_hat_enabled=True,
            top_hat_radius_m=1.5,
            top_hat_wire_count=3,
        )
    )
    assert "ft" in vertical["Loading coil"]
    assert "ft" in vertical["Top hat radius"]
    assert "ft" in vertical["Radial tip height"]
    assert " m" not in vertical["Loading coil"]

    loop = _summary(LoopParameters(frequency_hz=7_100_000.0, circumference_m=40.0, height_m=8.0))
    assert "ft" in loop["Circumference"]
    assert " m" not in loop["Circumference"]

    magnetic = _summary(MagneticLoopParameters(frequency_hz=7_100_000.0, diameter_m=1.0))
    assert "ft" in magnetic["Diameter"]
    assert " m" not in magnetic["Diameter"]

    fan = _summary(
        FanDipoleParameters(
            frequency_hz=7_100_000.0,
            elements=(
                FanElement(10.0, included_angle_deg=120.0),
                FanElement(7.0, included_angle_deg=90.0),
            ),
            apex_height_m=12.0,
        )
    )
    assert "ft" in fan["Element lengths"]
    assert " m" not in fan["Element lengths"]
    assert "ft" in fan["End heights"]


def test_construction_notes_are_fully_imperial() -> None:
    variants = (
        TrapDipoleParameters(
            frequency_hz=7_100_000.0,
            high_band_frequency_hz=14_100_000.0,
            inner_length_m=10.0,
            outer_length_m=3.0,
            trap_frequency_hz=14_100_000.0,
            trap_inductance_h=5e-6,
        ),
        EndFedParameters(
            frequency_hz=7_100_000.0,
            length_m=20.0,
            feed_section_length_m=2.0,
            installation_return_length_m=5.0,
            return_path=EndFedReturnPath.INSTALLATION_PROXY,
            bend_enabled=True,
            bend_vertical_length_m=8.0,
            feed_height_m=2.0,
            end_height_m=10.0,
            transformer_ratio=49.0,
            loading_coil_enabled=True,
            loading_coil_offset_m=12.0,
            loading_coil_inductance_h=20e-6,
        ),
        VerticalParameters(
            frequency_hz=7_100_000.0,
            height_m=5.0,
            base_height_m=1.0,
            radial_count=4,
            radial_length_m=5.0,
            radial_droop_deg=5.0,
            loading_coil_enabled=True,
            loading_coil_offset_m=2.0,
            loading_coil_inductance_h=10e-6,
            top_hat_enabled=True,
            top_hat_radius_m=1.5,
            top_hat_wire_count=3,
        ),
        OCFDParameters(frequency_hz=7_100_000.0, total_length_m=20.0),
        LoadedDipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            loading_coil_enabled=True,
            loading_coil_inductance_h=10e-6,
            link_offset_m=2.0,
        ),
        LoopParameters(frequency_hz=7_100_000.0, circumference_m=40.0, height_m=8.0),
        MagneticLoopParameters(
            frequency_hz=7_100_000.0,
            diameter_m=1.0,
            gap_length_m=0.05,
        ),
        FanDipoleParameters(
            frequency_hz=7_100_000.0,
            elements=(
                FanElement(10.0, included_angle_deg=120.0),
                FanElement(7.0, included_angle_deg=90.0),
            ),
            apex_height_m=12.0,
        ),
        StackedYagiParameters(
            yagi=nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0),
            count=2,
            spacing_m=3.0,
            feed=StackedYagiFeed(
                mode=StackedYagiFeedMode.NETWORK,
                reference_length_m=3.0,
                line_increment_m=3.0,
                line_loss_db_per_100m=1.0,
                splitter_loss_db=0.2,
            ),
        ),
        StackedYagiParameters(
            yagi=nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0),
            count=2,
            spacing_m=3.0,
            feed=StackedYagiFeed(
                mode=StackedYagiFeedMode.WILKINSON,
                reference_length_m=3.0,
                line_increment_m=3.0,
                splitter_design_frequency_hz=50_100_000.0,
                line_loss_db_per_100m=1.0,
                splitter_loss_db=0.2,
            ),
        ),
        quad_beam_parameters(
            frequency_hz=28_500_000.0,
            element_count=3,
            loop_side_m=5.0,
            reflector_spacing_m=3.0,
            height_m=10.0,
        ),
        quagi_parameters(frequency_hz=146_000_000.0, height_m=10.0),
    )

    for parameters in variants:
        sheet = _sheet(parameters)
        notes = _paragraphs(sheet)
        assert any("ft" in note or "in" in note for note in notes)
        for note in notes:
            unexpected = [
                match.group(0)
                for match in _UNEXPECTED_METRES.finditer(note)
                if not _ALLOWED_METRES.search(note[max(0, match.start() - 20) : match.end() + 30])
            ]
            assert not unexpected, (type(parameters).__name__, note)


def test_spanish_construction_notes_are_imperial_and_key_free() -> None:
    parameters = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=5.0,
        base_height_m=1.0,
        radial_count=4,
        radial_length_m=5.0,
        radial_droop_deg=5.0,
        top_hat_enabled=True,
        top_hat_radius_m=1.5,
        top_hat_wire_count=3,
    )
    sheet = _sheet(parameters, language="es")

    notes = _paragraphs(sheet)
    assert notes
    assert any("ft" in note for note in notes)
    for note in notes:
        assert "error." not in note
        assert "help." not in note
        assert not _UNEXPECTED_METRES.search(note), note


def test_fixed_policies_keep_one_length_unit() -> None:
    parameters = OCFDParameters(frequency_hz=7_100_000.0, total_length_m=20.0)

    imperial = _summary(parameters, IMPERIAL_FIXED)
    assert imperial["Total wire length"].endswith(" ft")
    assert imperial["Feed offset"].endswith(")")
    assert " ft (" in imperial["Feed offset"]

    metric = _summary(parameters, METRIC_FIXED)
    assert metric["Total wire length"].endswith(" m")
    assert " m (" in metric["Feed offset"]

    automatic = _summary(
        MagneticLoopParameters(
            frequency_hz=7_100_000.0,
            diameter_m=0.005,
            gap_length_m=0.0001,
            wire_radius_m=0.0001,
        ),
        METRIC_AUTO,
    )
    assert automatic["Diameter"].endswith(" mm")


def test_as_built_hardware_and_coil_rows_use_imperial_units() -> None:
    parameters = LoadedDipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        link_offset_m=2.0,
        loading_coil_enabled=True,
        loading_coil_inductance_h=10e-6,
    )
    project = _project(parameters)
    record = ConstructionRecord(
        as_built_notes="Built in the back yard",
        dimensions=(
            AsBuiltDimension(
                id=uuid4(),
                label="Radiator length",
                design_value_m=20.0,
                actual_value_m=19.9,
                notes="Short by 10 cm",
            ),
        ),
        checklist=(),
    )

    rows = as_built_rows(record, display_units=IMPERIAL_AUTO)
    assert rows[0][1].endswith("ft")
    assert rows[0][2].endswith("ft")
    assert rows[0][3].startswith("-")
    assert rows[0][3].endswith(("ft", "in"))

    hardware = {
        row[0]: row
        for row in hardware_bom_rows(project, project.designs[0], display_units=IMPERIAL_AUTO)
    }
    assert hardware["Antenna conductor"][2] == "ft"
    assert hardware["Antenna conductor"][0] != "20.00"

    coil_rows = coil_trap_rows(project.designs[0], display_units=IMPERIAL_AUTO)
    assert coil_rows[0][2].endswith("ft")


def test_cost_basis_follows_the_report_length_unit() -> None:
    parameters = OCFDParameters(frequency_hz=7_100_000.0, total_length_m=20.0)
    project = _project(parameters)
    design = project.designs[0]
    conductor = conductor_bom_rows(design.antenna)[0]
    costs = BomCostRecord(
        currency="EUR",
        lines=(BomCostLine(key=conductor.cost_key, unit_cost=100.0),),
    )
    project = replace(project, bom_costs=costs)

    sheet = render_construction_sheet(
        project,
        design,
        None,
        display_units=IMPERIAL_AUTO,
    )

    assert "Unit cost / ft" in sheet
    assert "30.48 EUR" in sheet
    assert convert_unit_cost(100.0, "m", "ft") == pytest.approx(30.48)
    assert convert_unit_cost(100.0, "pcs", "ft") == 100.0
