# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Direct exporter behavior: cancellation, suffixes, bands, and content."""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

import pytest
from helpers import make_completed_result
from pdf_text_support import extract_pdf_text
from PySide6.QtWidgets import QFileDialog
from pytestqt.qtbot import QtBot

from antennadesk.domain.projects.project import Project
from antennadesk.presentation.units import DisplayUnits
from antennadesk.ui import exporters
from antennadesk.ui.exporters import ExportContext, ExportFailure
from antennadesk.ui.i18n import Language, Translator


def _context(
    sample_project: Project,
    *,
    has_result: bool = True,
    band_analysis: object | None = None,
    result: object | None = None,
) -> ExportContext:
    return ExportContext(
        parent=None,  # type: ignore[arg-type]
        translator=Translator(Language.ENGLISH),
        project=sample_project,
        design=sample_project.designs[0],
        display_units=DisplayUnits(),
        result=result if result is not None else (object() if has_result else None),
        band_analysis=band_analysis,  # type: ignore[arg-type]
    )


def test_export_failure_carries_key_and_detail() -> None:
    failure = ExportFailure("error.no_result", detail="missing result")
    assert failure.message_key == "error.no_result"
    assert failure.detail == "missing result"
    assert str(failure) == "missing result"

    default = ExportFailure("error.export")
    assert default.message_key == "error.export"
    assert default.detail == ""
    assert str(default) == "error.export"


def test_export_requires_a_result_before_opening_a_dialog(
    sample_project: Project,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: pytest.fail("dialog opened without a result"),
    )
    context = _context(sample_project, has_result=False)

    with pytest.raises(ExportFailure) as exc_info:
        exporters.export_frequency_csv(context)

    assert exc_info.value.message_key == "error.no_result"

    with pytest.raises(ExportFailure) as pattern_error:
        exporters.export_pattern_png(context, object())  # type: ignore[arg-type]

    assert pattern_error.value.message_key == "error.no_result"


@pytest.mark.parametrize(
    "export_call",
    [
        pytest.param(
            lambda context, geometry, results: exporters.export_frequency_csv(context),
            id="frequency_csv",
        ),
        pytest.param(
            lambda context, geometry, results: exporters.export_sources_csv(context),
            id="sources_csv",
        ),
        pytest.param(
            lambda context, geometry, results: exporters.export_pattern_csv(context),
            id="pattern_csv",
        ),
        pytest.param(
            lambda context, geometry, results: exporters.export_touchstone(context),
            id="touchstone",
        ),
        pytest.param(
            lambda context, geometry, results: exporters.export_wire_schedule_csv(context),
            id="wire_schedule_csv",
        ),
        pytest.param(
            lambda context, geometry, results: exporters.export_bom_csv(context),
            id="bom_csv",
        ),
        pytest.param(
            lambda context, geometry, results: exporters.export_geometry_png(context, geometry),
            id="geometry_png",
        ),
        pytest.param(
            lambda context, geometry, results: exporters.export_geometry_svg(context, geometry),
            id="geometry_svg",
        ),
        pytest.param(
            lambda context, geometry, results: exporters.export_geometry_pdf(context, geometry),
            id="geometry_pdf",
        ),
        pytest.param(
            lambda context, geometry, results: exporters.export_geometry_dxf(context, geometry),
            id="geometry_dxf",
        ),
        pytest.param(
            lambda context, geometry, results: exporters.export_pattern_png(context, results),
            id="pattern_png",
        ),
        pytest.param(
            lambda context, geometry, results: exporters.export_html_report(context),
            id="html_report",
        ),
        pytest.param(
            lambda context, geometry, results: exporters.export_pdf_report(context),
            id="pdf_report",
        ),
        pytest.param(
            lambda context, geometry, results: exporters.save_nec_deck(context, "CM test"),
            id="nec_deck",
        ),
    ],
)
def test_exporters_return_none_when_save_dialog_is_cancelled(
    sample_project: Project,
    monkeypatch: pytest.MonkeyPatch,
    export_call: object,
) -> None:
    monkeypatch.setattr(QFileDialog, "getSaveFileName", lambda *args, **kwargs: ("", ""))
    context = _context(sample_project)

    assert export_call(context, object(), object()) is None  # type: ignore[operator]


def test_frequency_csv_adds_the_requested_suffix(
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    raw_path = tmp_path / "report"
    written: list[tuple[object, Path]] = []

    def fake_write(result: object, path: Path) -> None:
        written.append((result, path))
        path.write_text("frequency,swr\n", encoding="utf-8")

    monkeypatch.setattr(exporters, "write_csv", fake_write)
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(raw_path), ""),
    )
    context = _context(sample_project)

    path = exporters.export_frequency_csv(context)

    assert path == raw_path.with_suffix(".csv")
    assert path is not None
    assert path.is_file()
    assert len(written) == 1
    assert written[0][0] is context.result
    assert written[0][1] == path


def test_band_exports_use_the_band_analysis_writers(
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    analysis = object()
    calls: list[tuple[str, object, Path]] = []

    def recorder(name: str):
        def write(value: object, path: Path) -> None:
            calls.append((name, value, path))
            path.write_text(name, encoding="utf-8")

        return write

    monkeypatch.setattr(exporters, "write_band_analysis_csv", recorder("frequency"))
    monkeypatch.setattr(exporters, "write_band_analysis_sources_csv", recorder("sources"))
    monkeypatch.setattr(exporters, "write_band_analysis_pattern_csv", recorder("pattern"))
    target = tmp_path / "bands.csv"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(target), ""),
    )
    context = _context(sample_project, band_analysis=analysis)

    assert exporters.export_frequency_csv(context) == target
    assert exporters.export_sources_csv(context) == target
    assert exporters.export_pattern_csv(context) == target

    assert calls == [
        ("frequency", analysis, target),
        ("sources", analysis, target),
        ("pattern", analysis, target),
    ]


def test_band_pattern_png_uses_one_safe_path_per_band(
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    directory = tmp_path / "patterns"
    directory.mkdir()
    analysis = SimpleNamespace(
        bands=(
            SimpleNamespace(band=SimpleNamespace(name="40m")),
            SimpleNamespace(band=SimpleNamespace(name="20/15")),
        )
    )
    captured: list[tuple[Path, ...]] = []

    class Results:
        def save_band_pattern_images(self, paths: tuple[Path, ...]) -> bool:
            captured.append(paths)
            return True

    monkeypatch.setattr(
        QFileDialog,
        "getExistingDirectory",
        lambda *args, **kwargs: str(directory),
    )
    context = _context(sample_project, band_analysis=analysis)

    result = exporters.export_pattern_png(context, Results())

    assert result == directory
    assert len(captured) == 1
    names = [path.name for path in captured[0]]
    assert names[0].endswith("-40m-pattern.png")
    assert names[1].endswith("-20-15-pattern.png")
    assert all(path.parent == directory for path in captured[0])

    class FailingResults:
        def save_band_pattern_images(self, paths: tuple[Path, ...]) -> bool:
            del paths
            return False

    with pytest.raises(ExportFailure) as exc_info:
        exporters.export_pattern_png(context, FailingResults())

    assert exc_info.value.message_key == "error.no_result"

    monkeypatch.setattr(QFileDialog, "getExistingDirectory", lambda *args, **kwargs: "")
    assert exporters.export_pattern_png(context, Results()) is None


def test_report_geometry_svg_success_and_error_fallback(
    qtbot: QtBot,
    sample_project: Project,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    del qtbot
    context = _context(sample_project)
    svg = exporters._report_geometry_svg(context)
    assert svg is not None
    assert "<svg" in svg

    def fail(*args: object, **kwargs: object) -> bytes:
        raise RuntimeError("svg failed")

    monkeypatch.setattr(exporters.GeometryView, "construction_svg", fail)

    assert exporters._report_geometry_svg(context) is None


def test_html_report_export_writes_real_content(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    del qtbot
    raw_path = tmp_path / "report"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(raw_path), ""),
    )
    context = _context(sample_project, result=make_completed_result())

    path = exporters.export_html_report(context)

    assert path == raw_path.with_suffix(".html")
    assert path is not None
    text = path.read_text(encoding="utf-8")
    assert text.startswith("<!DOCTYPE html>")
    assert sample_project.designs[0].name in text
    assert "Geometry" in text
    assert "7.100000" in text
    assert "<svg" in text
    for expected in (
        "Reproducibility.",
        "Design",
        "Simulation configuration",
        "Gain and efficiency",
        "Diagnostics",
        "AntennaDesk · GPL-3.0-or-later",
    ):
        assert expected in text


def test_pdf_report_export_writes_a_pdf_document(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    del qtbot
    raw_path = tmp_path / "report"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(raw_path), ""),
    )
    context = _context(sample_project, result=make_completed_result())

    path = exporters.export_pdf_report(context)

    assert path == raw_path.with_suffix(".pdf")
    assert path is not None
    data = path.read_bytes()
    assert data.startswith(b"%PDF")
    assert len(data) > 1_000
    text = " ".join(extract_pdf_text(path).split())
    assert "40 m dipole — Initial" in text
    assert "Reproducibility" in text
    assert "7.100000" in text
    assert "Diagnostics" in text
    assert "AntennaDesk · GPL-3.0-or-later" in text
