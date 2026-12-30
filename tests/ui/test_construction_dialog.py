# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from pathlib import Path
from zipfile import ZipFile

import pytest
from pdf_text_support import extract_pdf_text
from PySide6.QtGui import QColor, QImage, QPalette
from PySide6.QtWidgets import QFileDialog, QMessageBox
from pytestqt.qtbot import QtBot

from antennadesk.domain.projects.project import Project
from antennadesk.ui.dialogs import construction_dialog as construction_dialog_module
from antennadesk.ui.dialogs.construction_dialog import ConstructionDialog, _png_data_uri
from antennadesk.ui.i18n import Language, Translator


def test_construction_dialog_shows_dimensions(
    qtbot: QtBot,
    sample_project: Project,
) -> None:
    dialog = ConstructionDialog(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
    )
    qtbot.addWidget(dialog)
    dialog.show()

    text = dialog._browser.toPlainText()
    assert "Total wire length" in text
    assert "Construction notes" in text
    assert "No result yet." in text


def test_construction_dialog_uses_a_light_sheet_palette(
    qtbot: QtBot,
    sample_project: Project,
) -> None:
    dialog = ConstructionDialog(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
    )
    qtbot.addWidget(dialog)

    palette = dialog._browser.palette()
    assert palette.color(QPalette.ColorRole.Base).lightness() > 200
    assert palette.color(QPalette.ColorRole.Text).lightness() < 128


def test_construction_dialog_shows_the_preflight_report(
    qtbot: QtBot,
    sample_project: Project,
) -> None:
    from antennadesk.domain.common.validation import Severity
    from antennadesk.domain.design.preflight import (
        PreflightAction,
        PreflightCategory,
        PreflightFinding,
        PreflightReport,
    )

    report = PreflightReport(
        (
            PreflightFinding(
                code="supports.height_exceeded",
                category=PreflightCategory.SUPPORTS,
                severity=Severity.ERROR,
                message="the design is too tall",
                subject="Small yard",
                action=PreflightAction.EDIT_SUPPORTS,
            ),
        )
    )
    dialog = ConstructionDialog(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
        preflight=report,
    )
    qtbot.addWidget(dialog)

    text = dialog._browser.toPlainText()
    assert "Construction pre-flight" in text
    assert "Not ready to build" in text
    assert "the design is too tall" in text


def test_construction_dialog_follows_the_spanish_language(
    qtbot: QtBot,
    sample_project: Project,
) -> None:
    dialog = ConstructionDialog(
        Translator(Language.SPANISH),
        sample_project,
        sample_project.designs[0],
        None,
    )
    qtbot.addWidget(dialog)
    dialog.show()

    text = dialog._browser.toPlainText()
    assert "Dimensiones" in text
    assert "Lista de hilos" in text
    assert "Notas de construcción" in text
    assert "Wire schedule" not in text
    assert "Construction notes" not in text


def test_construction_dialog_embeds_a_construction_figure(
    qtbot: QtBot,
    sample_project: Project,
) -> None:
    image = QImage(200, 100, QImage.Format.Format_RGB32)
    image.fill(QColor("white"))
    dialog = ConstructionDialog(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
        figure_image=image,
    )
    qtbot.addWidget(dialog)

    assert dialog._figure_data_uri is not None
    assert dialog._figure_data_uri.startswith("data:image/png;base64,")
    assert "construction-figure" in dialog._browser.toHtml()


def test_construction_dialog_embeds_an_isometric_view(
    qtbot: QtBot,
    sample_project: Project,
) -> None:
    image = QImage(200, 150, QImage.Format.Format_RGB32)
    image.fill(QColor("white"))
    dialog = ConstructionDialog(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
        isometric_image=image,
    )
    qtbot.addWidget(dialog)

    assert dialog._isometric_data_uri is not None
    assert dialog._isometric_data_uri.startswith("data:image/png;base64,")
    assert "isometric-view" in dialog._browser.toHtml()


def test_construction_dialog_embeds_an_installation_view(
    qtbot: QtBot,
    sample_project: Project,
) -> None:
    figure = QImage(200, 100, QImage.Format.Format_RGB32)
    figure.fill(QColor("white"))
    auxiliary = QImage(200, 60, QImage.Format.Format_RGB32)
    auxiliary.fill(QColor("white"))
    dialog = ConstructionDialog(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
        figure_image=figure,
        auxiliary_image=auxiliary,
    )
    qtbot.addWidget(dialog)

    assert dialog._auxiliary_data_uri is not None
    assert dialog._auxiliary_data_uri.startswith("data:image/png;base64,")
    assert "installation-view" in dialog._browser.toHtml()


def test_png_data_uri_returns_none_for_a_null_image() -> None:
    assert _png_data_uri(QImage()) is None


def test_png_data_uri_returns_none_when_image_save_fails(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    image = QImage(20, 10, QImage.Format.Format_RGB32)
    image.fill(QColor("white"))
    monkeypatch.setattr(QImage, "save", lambda *args, **kwargs: False)

    assert _png_data_uri(image) is None


def test_construction_dialog_saves_html_pdf_and_package_with_content(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    image = QImage(120, 80, QImage.Format.Format_RGB32)
    image.fill(QColor("white"))
    dialog = ConstructionDialog(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
        figure_image=image,
    )
    qtbot.addWidget(dialog)
    selected = [""]
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (selected[0], ""),
    )
    info: list[tuple[object, ...]] = []
    critical: list[tuple[object, ...]] = []
    monkeypatch.setattr(QMessageBox, "information", lambda *args: info.append(args))
    monkeypatch.setattr(QMessageBox, "critical", lambda *args: critical.append(args))

    html_raw = tmp_path / "sheet-html"
    selected[0] = str(html_raw)
    dialog._save_html()
    html_path = html_raw.with_suffix(".html")
    assert html_path.is_file()
    html = html_path.read_text(encoding="utf-8")
    assert sample_project.name in html
    assert sample_project.designs[0].name in html
    assert "Wire schedule" in html
    assert "data:image/png;base64," in html

    pdf_raw = tmp_path / "sheet-pdf"
    selected[0] = str(pdf_raw)
    dialog._save_pdf_file()
    pdf_path = pdf_raw.with_suffix(".pdf")
    assert pdf_path.is_file()
    assert pdf_path.read_bytes().startswith(b"%PDF")
    pdf_text = " ".join(extract_pdf_text(pdf_path).split())
    assert "40 m dipole — Initial" in pdf_text
    assert "Hardware BOM" in pdf_text
    assert "Wire schedule" in pdf_text

    package_raw = tmp_path / "sheet-package"
    selected[0] = str(package_raw)
    dialog._save_package_file()
    package_path = package_raw.with_suffix(".zip")
    assert package_path.is_file()
    with ZipFile(package_path) as archive:
        names = set(archive.namelist())
        sheet = archive.read("construction-sheet.html").decode("utf-8")
        pdf = archive.read("construction-sheet.pdf")
    assert {"construction-sheet.html", "construction-sheet.pdf", "build-notes.txt"} <= names
    assert "Hardware BOM" in sheet
    assert pdf.startswith(b"%PDF")

    assert len(info) == 3
    assert critical == []


def test_construction_dialog_export_cancellation_does_not_write(
    qtbot: QtBot,
    sample_project: Project,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    dialog = ConstructionDialog(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
    )
    qtbot.addWidget(dialog)
    monkeypatch.setattr(QFileDialog, "getSaveFileName", lambda *args, **kwargs: ("", ""))
    messages: list[tuple[object, ...]] = []
    monkeypatch.setattr(QMessageBox, "information", lambda *args: messages.append(args))
    monkeypatch.setattr(QMessageBox, "critical", lambda *args: messages.append(args))

    dialog._save_html()
    dialog._save_pdf_file()
    dialog._save_package_file()

    assert messages == []


def test_construction_dialog_reports_export_errors(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    dialog = ConstructionDialog(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
    )
    qtbot.addWidget(dialog)
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(tmp_path / "failed-export"), ""),
    )
    critical: list[tuple[object, ...]] = []
    info: list[tuple[object, ...]] = []
    monkeypatch.setattr(QMessageBox, "critical", lambda *args: critical.append(args))
    monkeypatch.setattr(QMessageBox, "information", lambda *args: info.append(args))

    def fail_sheet(*args: object, **kwargs: object) -> None:
        raise RuntimeError("html boom")

    monkeypatch.setattr(
        construction_dialog_module,
        "write_construction_sheet",
        fail_sheet,
    )
    dialog._save_html()

    def fail_pdf(*args: object, **kwargs: object) -> None:
        raise RuntimeError("pdf boom")

    monkeypatch.setattr(
        construction_dialog_module,
        "write_construction_pdf",
        fail_pdf,
    )
    dialog._save_pdf_file()

    def fail_package(*args: object, **kwargs: object) -> None:
        raise RuntimeError("package boom")

    monkeypatch.setattr(
        construction_dialog_module,
        "write_construction_package",
        fail_package,
    )
    dialog._save_package_file()

    assert info == []
    assert len(critical) == 3
    assert "html boom" in str(critical[0][-1])
    assert "pdf boom" in str(critical[1][-1])
    assert "package boom" in str(critical[2][-1])


def test_construction_dialog_preserves_existing_export_suffixes(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    dialog = ConstructionDialog(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
    )
    qtbot.addWidget(dialog)
    selected = [""]
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (selected[0], ""),
    )
    monkeypatch.setattr(QMessageBox, "information", lambda *args: None)
    monkeypatch.setattr(QMessageBox, "critical", lambda *args: None)
    written: list[tuple[str, Path]] = []
    monkeypatch.setattr(
        construction_dialog_module,
        "write_construction_sheet",
        lambda project, design, result, path, **kwargs: written.append(("html", path)),
    )
    monkeypatch.setattr(
        construction_dialog_module,
        "write_construction_pdf",
        lambda translator, project, design, result, path, **kwargs: written.append(("pdf", path)),
    )
    monkeypatch.setattr(
        construction_dialog_module,
        "write_construction_package",
        lambda translator, project, design, result, path, **kwargs: written.append(
            ("package", path)
        ),
    )

    html_path = tmp_path / "sheet.HTML"
    pdf_path = tmp_path / "sheet.PDF"
    zip_path = tmp_path / "sheet.ZIP"
    selected[0] = str(html_path)
    dialog._save_html()
    selected[0] = str(pdf_path)
    dialog._save_pdf_file()
    selected[0] = str(zip_path)
    dialog._save_package_file()

    assert written == [("html", html_path), ("pdf", pdf_path), ("package", zip_path)]
