# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Main-window export actions and file naming."""

from __future__ import annotations

from pathlib import Path

import pytest
from helpers import wait_for_condition
from main_window_support import FakeSolver
from PySide6.QtWidgets import QApplication, QDialog, QFileDialog
from pytestqt.qtbot import QtBot

from antennadesk.domain.projects.project import Project
from antennadesk.importers.touchstone import parse_touchstone_s1p
from antennadesk.persistence.container import ProjectContainerRepository
from antennadesk.ui import exporters as exporters_module
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.main_window import MainWindow
from antennadesk.ui.preferences import InMemoryPreferencesStore, UiPreferences
from antennadesk.ui.units import UnitSystem

DATA_EXPORTS = (
    ("export_csv", ".csv"),
    ("export_touchstone", ".s1p"),
    ("export_nec_deck", ".nec"),
    ("export_sources_csv", ".csv"),
    ("export_wire_schedule_csv", ".csv"),
    ("export_bom_csv", ".csv"),
    ("export_pattern_csv", ".csv"),
    ("export_html_report", ".html"),
    ("export_pdf_report", ".pdf"),
    ("export_pattern_png", ".png"),
)

GEOMETRY_EXPORTS = (
    ("export_geometry_png", ".png"),
    ("export_geometry_svg", ".svg"),
    ("export_geometry_pdf", ".pdf"),
    ("export_geometry_dxf", ".dxf"),
)


def _simulate(window: MainWindow, qtbot: QtBot) -> None:
    del qtbot
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running,
        timeout_ms=15_000,
    )


@pytest.mark.parametrize(("method_name", "suffix"), DATA_EXPORTS)
def test_data_exports_write_the_requested_file(
    window: MainWindow,
    qtbot: QtBot,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    method_name: str,
    suffix: str,
) -> None:
    _simulate(window, qtbot)
    target = tmp_path / f"export{suffix}"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(target), ""),
    )

    getattr(window, method_name)()

    assert target.is_file()
    assert target.stat().st_size > 0
    window._dirty = False


def test_html_export_passes_the_3d_figure_preference(
    window: MainWindow,
    qtbot: QtBot,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _simulate(window, qtbot)
    target = tmp_path / "report.html"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(target), ""),
    )
    captured: dict[str, object] = {}

    def fake_write(*args: object, **kwargs: object) -> None:
        captured.update(kwargs)
        target.write_text("ok", encoding="utf-8")

    monkeypatch.setattr(exporters_module, "write_html_report", fake_write)
    window._report_include_3d = False
    window._report_include_band_3d = True

    window.export_html_report()

    assert captured["include_pattern_lobe"] is False
    assert captured["include_band_pattern_lobes"] is True
    window._dirty = False


def test_export_touchstone_writes_a_parseable_one_port_file(
    window: MainWindow,
    qtbot: QtBot,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _simulate(window, qtbot)
    target = tmp_path / "antenna.s1p"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(target), ""),
    )

    window.export_touchstone()

    assert target.is_file()
    parsed = parse_touchstone_s1p(target.read_text(encoding="utf-8"))
    result = window._simulation_results[window._design_id]
    assert parsed.reference_impedance_ohm == pytest.approx(result.spec.reference_impedance_ohm)
    assert len(parsed.points) == len(result.frequencies)
    assert parsed.points[0].frequency_hz == pytest.approx(result.frequencies[0].frequency_hz)
    window._dirty = False


def test_export_nec_deck_writes_a_deterministic_provenance_deck(
    window: MainWindow,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    target = tmp_path / "antenna.nec"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(target), ""),
    )

    window.export_nec_deck()

    text = target.read_text(encoding="utf-8")
    assert text.startswith("CM AntennaDesk NEC-2 export\n")
    assert "CM Project:" in text
    assert "CM Design:" in text
    assert "CM Frequency plan:" in text
    assert "CM Ground:" in text
    assert "CM Segmentation:" in text
    assert "GW " in text
    assert text.rstrip().endswith("EN")
    window._dirty = False


def test_copy_nec_deck_puts_the_same_deck_on_the_clipboard(window: MainWindow) -> None:
    window.copy_nec_deck()

    text = QApplication.clipboard().text()
    assert text.startswith("CM AntennaDesk NEC-2 export\n")
    assert "GW " in text
    assert text.rstrip().endswith("EN")
    window._dirty = False


@pytest.mark.parametrize(("method_name", "suffix"), GEOMETRY_EXPORTS)
def test_geometry_exports_write_the_requested_file(
    window: MainWindow,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    method_name: str,
    suffix: str,
) -> None:
    window.resize(1000, 760)
    target = tmp_path / f"geometry{suffix}"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(target), ""),
    )

    getattr(window, method_name)()

    assert target.is_file()
    assert target.stat().st_size > 0


@pytest.mark.parametrize("method_name", ["export_nec_deck", "copy_nec_deck"])
def test_nec_deck_actions_require_a_project(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    method_name: str,
) -> None:
    from main_window_support import FakeSolver

    from antennadesk.persistence.container import ProjectContainerRepository
    from antennadesk.ui.i18n import Language, Translator
    from antennadesk.ui.units import UnitSystem

    window = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
    )
    qtbot.addWidget(window)
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)

    getattr(window, method_name)()

    assert errors == [Translator(Language.ENGLISH).t("error.no_project")]
    window.close()


@pytest.mark.parametrize("method_name", [case[0] for case in GEOMETRY_EXPORTS])
def test_geometry_exports_require_a_project(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    method_name: str,
) -> None:
    from main_window_support import FakeSolver

    from antennadesk.persistence.container import ProjectContainerRepository
    from antennadesk.ui.i18n import Language, Translator
    from antennadesk.ui.units import UnitSystem

    window = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
    )
    qtbot.addWidget(window)
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)

    getattr(window, method_name)()

    assert errors == [Translator(Language.ENGLISH).t("error.no_project")]
    window.close()


def _assert_geometry_export(path: Path, suffix: str) -> None:
    assert path.is_file()
    data = path.read_bytes()
    assert len(data) > 0
    if suffix == ".png":
        assert data.startswith(b"\x89PNG\r\n\x1a\n")
        width = int.from_bytes(data[16:20], "big")
        height = int.from_bytes(data[20:24], "big")
        assert width > 0
        assert height > 0
    elif suffix == ".svg":
        text = data.decode("utf-8")
        assert "<svg" in text
        assert "viewBox" in text
        assert 'width="0"' not in text
        assert 'height="0"' not in text
    elif suffix == ".pdf":
        assert data.startswith(b"%PDF")
        assert b"/MediaBox" in data
    else:
        import ezdxf

        document = ezdxf.readfile(path)
        assert len(document.modelspace()) > 0
        assert any(entity.dxftype() == "LWPOLYLINE" for entity in document.modelspace())


def _hidden_panel_window(
    qtbot: QtBot,
    sample_project: Project,
) -> MainWindow:
    window = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        preferences=InMemoryPreferencesStore(UiPreferences(geometry_panel_visible=False)),
    )
    qtbot.addWidget(window)
    window._set_project(
        sample_project,
        sample_project.designs[0].id,
        path=None,
        dirty=False,
    )
    window.resize(1000, 760)
    window.show()
    qtbot.wait(40)
    return window


def _assert_hidden_construction_sheet(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    captured: dict[str, object] = {}

    class FakeConstructionDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            captured.update(kwargs)

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

    monkeypatch.setattr(main_window_module, "ConstructionDialog", FakeConstructionDialog)
    window.show_construction_sheet()

    figure_image = captured["figure_image"]
    assert figure_image is not None
    assert figure_image.width() > 0
    assert figure_image.height() > 0
    figure_svg = captured["figure_svg"]
    assert isinstance(figure_svg, bytes)
    assert b"<svg" in figure_svg


@pytest.mark.parametrize(("method_name", "suffix"), GEOMETRY_EXPORTS)
def test_geometry_exports_work_while_panel_is_collapsed(
    window: MainWindow,
    qtbot: QtBot,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    method_name: str,
    suffix: str,
) -> None:
    window.resize(1000, 760)
    window.show()
    qtbot.wait(40)
    window._show_geometry_panel_action.trigger()
    qtbot.wait(20)
    assert window._geometry_body.isHidden() is True
    target = tmp_path / f"collapsed{suffix}"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(target), ""),
    )

    getattr(window, method_name)()

    _assert_geometry_export(target, suffix)
    window._dirty = False


def test_hidden_before_show_geometry_exports_and_construction_sheet(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    window = _hidden_panel_window(qtbot, sample_project)
    assert window._geometry_body.isHidden() is True
    for method_name, suffix in GEOMETRY_EXPORTS:
        target = tmp_path / f"hidden{suffix}"
        monkeypatch.setattr(
            QFileDialog,
            "getSaveFileName",
            lambda *args, target=target, **kwargs: (str(target), ""),
        )
        getattr(window, method_name)()
        _assert_geometry_export(target, suffix)
    _simulate(window, qtbot)
    for method_name, suffix, magic in (
        ("export_html_report", ".html", b"<!DOCTYPE"),
        ("export_pdf_report", ".pdf", b"%PDF"),
    ):
        target = tmp_path / f"hidden-report{suffix}"
        monkeypatch.setattr(
            QFileDialog,
            "getSaveFileName",
            lambda *args, target=target, **kwargs: (str(target), ""),
        )
        getattr(window, method_name)()
        assert target.is_file()
        assert target.stat().st_size > 1_000
        assert target.read_bytes().lstrip().startswith(magic)
    _assert_hidden_construction_sheet(window, monkeypatch)
    window._dirty = False


def test_collapsed_geometry_exports_construction_sheet(
    window: MainWindow,
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    window.resize(1000, 760)
    window.show()
    qtbot.wait(40)
    window._show_geometry_panel_action.trigger()
    qtbot.wait(20)
    _assert_hidden_construction_sheet(window, monkeypatch)
    window._dirty = False


@pytest.mark.parametrize(
    ("method_name", "suffix", "magic"),
    [
        ("export_html_report", ".html", b"<!DOCTYPE"),
        ("export_pdf_report", ".pdf", b"%PDF"),
    ],
)
def test_report_exports_work_while_geometry_panel_is_collapsed(
    window: MainWindow,
    qtbot: QtBot,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    method_name: str,
    suffix: str,
    magic: bytes,
) -> None:
    window.resize(1000, 760)
    window.show()
    qtbot.wait(40)
    _simulate(window, qtbot)
    window._show_geometry_panel_action.trigger()
    qtbot.wait(20)
    target = tmp_path / f"collapsed-report{suffix}"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(target), ""),
    )

    getattr(window, method_name)()

    assert target.is_file()
    assert target.stat().st_size > 1_000
    assert target.read_bytes().lstrip().startswith(magic)
    window._dirty = False
