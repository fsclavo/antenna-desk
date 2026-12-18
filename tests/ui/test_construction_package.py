# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Printable construction package (ZIP)."""

from __future__ import annotations

from pathlib import Path
from zipfile import ZipFile

from pytestqt.qtbot import QtBot

from antennadesk.domain.common.validation import Severity
from antennadesk.domain.design.preflight import (
    PreflightAction,
    PreflightCategory,
    PreflightFinding,
    PreflightReport,
)
from antennadesk.domain.projects.project import Project
from antennadesk.presentation.units import DisplayUnits, LengthPolicy, UnitSystem
from antennadesk.ui.construction_package import write_construction_package
from antennadesk.ui.i18n import Language, Translator


def test_construction_package_contains_html_pdf_csv_and_notes(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "package.zip"

    write_construction_package(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
        path,
    )

    assert path.is_file()
    with ZipFile(path) as archive:
        names = set(archive.namelist())
        assert names == {
            "construction-sheet.html",
            "construction-sheet.pdf",
            "wire-schedule.csv",
            "bom.csv",
            "build-notes.txt",
        }
        html = archive.read("construction-sheet.html").decode("utf-8")
        pdf = archive.read("construction-sheet.pdf")
        notes = archive.read("build-notes.txt").decode("utf-8")
    assert "Hardware BOM" in html
    assert "Construction checklist" in html
    assert pdf.startswith(b"%PDF")
    assert "Hardware BOM" in notes
    assert "check_dimensions" not in notes
    assert "[x]" in notes or "[ ]" in notes


def test_construction_package_human_files_follow_imperial_units(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "package-imperial.zip"

    write_construction_package(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
        path,
        display_units=DisplayUnits(UnitSystem.IMPERIAL, LengthPolicy.AUTO),
    )

    with ZipFile(path) as archive:
        html = archive.read("construction-sheet.html").decode("utf-8")
        notes = archive.read("build-notes.txt").decode("utf-8")
        bom_csv = archive.read("bom.csv").decode("utf-8")
    assert "Hardware BOM" in html
    assert " ft" in html
    assert " ft</td>" in html
    assert " ft" in notes
    assert "total_length_m" in bom_csv
    assert "20.000000" in bom_csv


def test_construction_package_adds_a_preflight_file(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    report = PreflightReport(
        (
            PreflightFinding(
                code="supports.height_exceeded",
                category=PreflightCategory.SUPPORTS,
                severity=Severity.ERROR,
                message="the design is too tall",
                subject="Small yard",
                action=PreflightAction.EDIT_SUPPORTS,
                values=(("top", "8.000"), ("available", "5.000")),
            ),
        )
    )
    path = tmp_path / "package-preflight.zip"

    write_construction_package(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
        path,
        preflight=report,
    )

    with ZipFile(path) as archive:
        names = set(archive.namelist())
        preflight = archive.read("preflight.txt").decode("utf-8")
        html = archive.read("construction-sheet.html").decode("utf-8")
    assert "preflight.txt" in names
    assert "Not ready to build" in preflight
    assert "the design is too tall" in preflight
    assert "Construction pre-flight" in html
    assert "the design is too tall" in html


def test_construction_package_includes_the_gamma_match_and_csv_wires(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
) -> None:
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
    design = sample_project.designs[0].with_parameters(parameters)
    path = tmp_path / "package-gamma.zip"

    write_construction_package(
        Translator(Language.ENGLISH),
        sample_project,
        design,
        None,
        path,
    )

    with ZipFile(path) as archive:
        html = archive.read("construction-sheet.html").decode("utf-8")
        pdf = archive.read("construction-sheet.pdf")
        schedule = archive.read("wire-schedule.csv").decode("utf-8")
        bom = archive.read("bom.csv").decode("utf-8")
    assert "Gamma rod length" in html
    assert "0.2000 m" in html
    assert "Gamma capacitance" in html
    assert "50.000 pF" in html
    assert "Solver limitation" in html
    assert "nec2c rejects gamma" in html
    assert "experimental / no measured reference" in html
    assert 'id="gamma-match"' in html
    assert pdf.startswith(b"%PDF")
    assert "gamma-rod" in schedule
    assert "gamma-connector-center" in schedule
    assert "gamma-connector-far" in schedule
    assert "element-2-gamma-inner" in schedule
    assert "element-2-gamma-outer" in schedule
    assert "aluminum,10.000000,1,0.200000" in bom


def test_construction_package_includes_bom_costs(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.domain.projects.bom_costs import BomCostLine, BomCostRecord
    from antennadesk.reporting.bom_costs import hardware_cost_key
    from antennadesk.reporting.wire_schedule import conductor_bom_rows

    design = sample_project.designs[0]
    conductor = conductor_bom_rows(design.antenna)[0]
    record = BomCostRecord(
        currency="USD",
        lines=(
            BomCostLine(conductor.cost_key, 2.5),
            BomCostLine(hardware_cost_key("end_insulators"), 1.0),
        ),
    )
    project = sample_project.with_bom_costs(record, updated_at=sample_project.updated_at)
    path = tmp_path / "package-costs.zip"

    write_construction_package(
        Translator(Language.ENGLISH),
        project,
        design,
        None,
        path,
    )

    with ZipFile(path) as archive:
        bom = archive.read("bom.csv").decode("utf-8")
        notes = archive.read("build-notes.txt").decode("utf-8")
    assert "currency,unit_cost_per_m,line_total" in bom
    assert "USD" in bom
    assert "BOM total: 52.00 USD" in notes
