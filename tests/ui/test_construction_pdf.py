# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from pathlib import Path

from pdf_text_support import extract_pdf_text
from PySide6.QtGui import QColor, QImage
from pytestqt.qtbot import QtBot

from antennadesk.domain.common.validation import Severity
from antennadesk.domain.design.preflight import (
    PreflightAction,
    PreflightCategory,
    PreflightFinding,
    PreflightReport,
)
from antennadesk.domain.projects.project import Project
from antennadesk.ui.construction_pdf import write_construction_pdf
from antennadesk.ui.i18n import Language, Translator


def _pdf_text(path: Path) -> str:
    return " ".join(extract_pdf_text(path).split())


_SVG = (
    b'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="200">'
    b'<rect width="400" height="200" fill="#ffffff"/>'
    b'<line x1="10" y1="10" x2="390" y2="190" stroke="#000000" stroke-width="2"/>'
    b"</svg>"
)


def test_construction_sheet_pdf_is_written(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "sheet.pdf"

    translator = Translator(Language.ENGLISH)
    write_construction_pdf(
        translator,
        sample_project,
        sample_project.designs[0],
        None,
        path,
    )

    data = path.read_bytes()
    assert data.startswith(b"%PDF")
    assert len(data) > 1_000
    text = _pdf_text(path)
    assert "40 m dipole — Initial" in text
    assert translator.t("construction.pdf_subtitle") in text
    for key in (
        "construction.dimensions",
        "construction.feed_connection",
        "construction.bom",
        "construction.hardware_bom",
        "construction.checklist",
        "construction.wire_schedule",
        "construction.simulation",
        "construction.notes",
    ):
        assert translator.t(key) in text
    assert translator.t("construction.no_result") in text
    assert translator.t("construction.pdf_footer") in text


def test_construction_sheet_pdf_includes_the_construction_record(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from dataclasses import replace
    from uuid import uuid4

    from antennadesk.domain.projects.construction import (
        AsBuiltDimension,
        ConstructionChecklistItem,
        ConstructionRecord,
    )

    record = ConstructionRecord(
        as_built_notes="Built in the back yard",
        dimensions=(
            AsBuiltDimension(
                id=uuid4(),
                label="Radiator length",
                design_value_m=20.0,
                actual_value_m=19.9,
            ),
        ),
        checklist=(ConstructionChecklistItem("measure_swr", checked=True),),
    )
    path = tmp_path / "sheet-record.pdf"

    translator = Translator(Language.ENGLISH)
    write_construction_pdf(
        translator,
        replace(sample_project, construction_record=record),
        sample_project.designs[0],
        None,
        path,
    )

    assert path.read_bytes().startswith(b"%PDF")
    text = _pdf_text(path)
    assert translator.t("construction.as_built") in text
    assert "Built in the back yard" in text
    assert "Radiator length" in text
    assert translator.t("construction_record.checklist.measure_swr") in text
    assert "[x]" in text


def test_construction_sheet_pdf_includes_the_preflight(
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
    path = tmp_path / "sheet-preflight.pdf"

    write_construction_pdf(
        Translator(Language.SPANISH),
        sample_project,
        sample_project.designs[0],
        None,
        path,
        preflight=report,
    )

    data = path.read_bytes()
    assert data.startswith(b"%PDF")
    assert len(data) > 1_000
    spanish = Translator(Language.SPANISH)
    text = _pdf_text(path)
    assert (
        spanish.t(
            "diagnostic.supports.height_exceeded",
            top="8.000",
            available="5.000",
        )
        in text
    )
    assert "Small yard" in text


def test_construction_sheet_pdf_is_written_in_spanish(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "hoja.pdf"

    write_construction_pdf(
        Translator(Language.SPANISH),
        sample_project,
        sample_project.designs[0],
        None,
        path,
    )

    data = path.read_bytes()
    assert data.startswith(b"%PDF")
    assert len(data) > 1_000
    spanish = Translator(Language.SPANISH)
    text = _pdf_text(path)
    assert spanish.t("construction.pdf_subtitle") in text
    assert spanish.t("construction.dimensions") in text
    assert spanish.t("construction.feed_connection") in text
    assert spanish.t("construction.wire_schedule") in text


def test_construction_sheet_pdf_uses_vector_figures(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "sheet-vector.pdf"

    write_construction_pdf(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
        path,
        figure_svg=_SVG,
        auxiliary_svg=_SVG,
        isometric_svg=_SVG,
        auxiliary_kind="top",
    )

    data = path.read_bytes()
    assert data.startswith(b"%PDF")
    assert len(data) > 1_000
    assert b"/Subtype /Image" not in data


def test_construction_sheet_pdf_draws_additional_views_with_captions(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "sheet-multi-view.pdf"

    spanish = Translator(Language.SPANISH)
    write_construction_pdf(
        spanish,
        sample_project,
        sample_project.designs[0],
        None,
        path,
        figure_svg=_SVG,
        auxiliary_svg=_SVG,
        isometric_svg=_SVG,
        auxiliary_kind="top",
    )

    assert path.read_bytes().startswith(b"%PDF")
    text = _pdf_text(path)
    assert spanish.t("construction.additional_views") in text
    assert spanish.t("construction.top_layout") in text
    assert spanish.t("construction.isometric_view") in text


def test_construction_sheet_pdf_embeds_the_figure(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    image = QImage(400, 200, QImage.Format.Format_RGB32)
    image.fill(QColor("white"))
    auxiliary = QImage(400, 120, QImage.Format.Format_RGB32)
    auxiliary.fill(QColor("white"))
    path = tmp_path / "sheet-figure.pdf"

    write_construction_pdf(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
        path,
        figure_image=image,
        auxiliary_image=auxiliary,
    )

    data = path.read_bytes()
    assert data.startswith(b"%PDF")
    assert len(data) > 1_000
    assert b"/Subtype /Image" in data


def test_construction_pdf_accepts_bom_costs(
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
    path = tmp_path / "sheet-costs.pdf"

    write_construction_pdf(
        Translator(Language.ENGLISH),
        project,
        design,
        None,
        path,
    )

    assert path.read_bytes().startswith(b"%PDF")
    text = _pdf_text(path)
    assert "BOM total" in text
    assert "USD" in text
