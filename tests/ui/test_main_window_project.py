# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Project lifecycle, shell, variants, units, and menus."""

from __future__ import annotations

import sys
import time
from datetime import timedelta
from pathlib import Path

import pytest
from helpers import make_completed_result, wait_for_condition
from main_window_support import FakeSolver
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QDialog, QFileDialog, QInputDialog, QMessageBox
from pytestqt.qtbot import QtBot

from antennadesk.application.errors import ProjectPayloadTooLargeError
from antennadesk.application.project_payload import PreparedProject, ProjectLimits
from antennadesk.application.project_session import ProjectSession
from antennadesk.application.use_cases.record_simulation_run import (
    RecordSimulationRun,
    RecordSimulationRunCommand,
)
from antennadesk.domain.environment.site_ground import EdgeShape, SiteGroundProfile
from antennadesk.domain.projects.project import Project
from antennadesk.domain.simulation.solver import SolverMetadata
from antennadesk.persistence.container import ProjectContainerRepository
from antennadesk.ui import catalog as catalog_module
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.main_window import MainWindow
from antennadesk.ui.units import UnitSystem


def test_main_window_starts_without_a_project(qtbot: QtBot) -> None:
    window = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
    )
    qtbot.addWidget(window)

    assert window._project is None
    assert window._design_id is None
    assert window._main_stack.currentWidget() is window._start_page
    assert window._new_action.isEnabled() is True
    assert window._open_action.isEnabled() is True
    assert window._save_action.isEnabled() is False
    assert window._simulate_action.isEnabled() is False
    assert window._estimate_button.isEnabled() is False
    assert window._variant_combo.count() == 0
    assert window._toolbar.isHidden() is True
    assert window.windowTitle() == "AntennaDesk — Antenna Designer"

    window.close()


def test_new_antenna_from_the_empty_state_creates_a_project(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from antennadesk.domain.antennas.dipole import DipoleParameters

    window = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
    )
    qtbot.addWidget(window)

    class FakeCatalog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            pass

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def selected_key(self) -> str:
            return "wire_dipole"

    class FakeBasicDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            pass

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def result_parameters(self) -> DipoleParameters:
            return DipoleParameters(
                frequency_hz=7_100_000.0,
                total_length_m=20.0,
                height_m=8.0,
            )

    def fake_get_text(*args: object, **kwargs: object) -> tuple[str, bool]:
        return "First antenna", True

    monkeypatch.setattr(main_window_module, "AntennaCatalogDialog", FakeCatalog)
    monkeypatch.setattr(catalog_module, "BasicAntennaDialog", FakeBasicDialog)
    monkeypatch.setattr(QInputDialog, "getText", fake_get_text)

    window.new_antenna()

    assert window._project is not None
    assert window._project.name == "First antenna"
    assert window._main_stack.currentIndex() == 1
    assert window._form.parameters().total_length_m == pytest.approx(20.0)
    window._dirty = False
    window.close()


def test_basic_form_template_is_read_only(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[bool] = []
    monkeypatch.setattr(window, "change_template", lambda: calls.append(True))

    assert window._form._template_value.text() == "Wire dipole"
    assert window._form._change_template.text() == "Change..."
    assert not hasattr(window._form, "_type")

    window._form._change_template.click()

    assert calls == [True]


def test_new_template_asks_for_the_project_name_after_the_template(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from antennadesk.domain.antennas.ringo import RingoParameters

    parameters = RingoParameters(
        frequency_hz=7_100_000.0,
        radiator_height_m=5.0,
        ring_diameter_m=1.0,
    )
    events: list[str] = []
    suggested: list[str] = []

    class FakeRingoDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            pass

        def exec(self) -> QDialog.DialogCode:
            events.append("template")
            return QDialog.DialogCode.Accepted

        def result_parameters(self) -> RingoParameters:
            return parameters

    def fake_get_text(*args: object, **kwargs: object) -> tuple[str, bool]:
        events.append("name")
        suggested.append(str(kwargs["text"]))
        return "My Ringo", True

    monkeypatch.setattr(catalog_module, "RingoDialog", FakeRingoDialog)
    monkeypatch.setattr(QInputDialog, "getText", fake_get_text)

    window.new_antenna_from_key("ringo")

    assert events == ["template", "name"]
    assert suggested[0].endswith("Ringo")
    assert window._project is not None
    assert window._project.name == "My Ringo"
    window._dirty = False


def test_project_is_ready(window: MainWindow) -> None:
    assert window._project is not None
    assert window._project.name == "40 m dipole"
    assert window._main_stack.currentIndex() == 1
    parameters = window._form.parameters()
    assert parameters.frequency_hz == pytest.approx(7_100_000.0)
    assert parameters.total_length_m == pytest.approx(20.0)
    assert parameters.height_m == pytest.approx(8.0)
    assert window._geometry._model is not None
    assert window._results._table.rowCount() == 0


def test_save_project_writes_a_native_file(
    window: MainWindow,
    tmp_path: Path,
) -> None:
    path = tmp_path / "saved.antennadesk"

    assert window._save_to(path) is True

    assert path.is_file()
    assert window._dirty is False


def test_save_serializes_the_project_once(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    path = tmp_path / "once.antennadesk"
    original = window._repository.prepare_payload
    calls: list[int] = []

    def counted(project: Project) -> PreparedProject:
        calls.append(1)
        return original(project)

    monkeypatch.setattr(window._repository, "prepare_payload", counted)

    assert window._save_to(path) is True
    assert len(calls) == 1
    assert path.is_file()


def test_save_processes_events_while_preparing_the_payload(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    path = tmp_path / "responsive.antennadesk"
    original = window._repository.prepare_payload
    events: list[str] = []

    def slow(project: Project) -> PreparedProject:
        time.sleep(0.2)
        return original(project)

    monkeypatch.setattr(window._repository, "prepare_payload", slow)
    QTimer.singleShot(20, lambda: events.append("event"))

    assert window._save_to(path) is True
    assert events == ["event"]
    assert path.is_file()


def test_save_project_uses_the_current_path(
    window: MainWindow,
    tmp_path: Path,
) -> None:
    path = tmp_path / "current.antennadesk"
    assert window._save_to(path) is True
    window._form._length.setValue(window._form._length.value() + 1.0)

    assert window.save_project() is True
    assert path.is_file()
    window._dirty = False


def test_save_project_as_appends_the_native_suffix(
    window: MainWindow,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    target = tmp_path / "named"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(target), ""),
    )

    assert window.save_project_as() is True
    assert (tmp_path / "named.antennadesk").is_file()
    window._dirty = False


def test_save_project_as_cancel_returns_false(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(QFileDialog, "getSaveFileName", lambda *args, **kwargs: ("", ""))

    assert window.save_project_as() is False


def test_save_without_a_project_reports_an_error(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    window = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
    )
    qtbot.addWidget(window)
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)

    assert window.save_project() is False
    assert window.save_project_as() is False
    assert errors == [Translator(Language.ENGLISH).t("error.no_project")] * 2
    window.close()


def test_open_project_loads_a_saved_file(
    window: MainWindow,
    qtbot: QtBot,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    source = tmp_path / "source.antennadesk"
    assert window._save_to(source) is True
    loaded = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
    )
    qtbot.addWidget(loaded)
    monkeypatch.setattr(
        QFileDialog,
        "getOpenFileName",
        lambda *args, **kwargs: (str(source), ""),
    )

    loaded.open_project()

    assert loaded._project is not None
    assert loaded._project.name == window._project.name
    assert loaded._current_path == source
    loaded.close()


def test_open_project_cancel_keeps_the_current_project(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    before = window._project
    monkeypatch.setattr(QFileDialog, "getOpenFileName", lambda *args, **kwargs: ("", ""))

    window.open_project()

    assert window._project is before


def test_open_project_processes_events_while_loading(
    window: MainWindow,
    qtbot: QtBot,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    source = tmp_path / "responsive-open.antennadesk"
    assert window._save_to(source) is True
    loaded = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
    )
    qtbot.addWidget(loaded)
    original = loaded._repository.open_session
    events: list[str] = []

    def slow(path: Path) -> ProjectSession:
        time.sleep(0.2)
        return original(path)

    monkeypatch.setattr(loaded._repository, "open_session", slow)
    monkeypatch.setattr(
        QFileDialog,
        "getOpenFileName",
        lambda *args, **kwargs: (str(source), ""),
    )
    QTimer.singleShot(20, lambda: events.append("event"))

    loaded.open_project()

    assert events == ["event"]
    assert loaded._project is not None
    assert loaded._current_path == source
    loaded.close()


def test_open_project_reports_an_error(
    window: MainWindow,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    before = window._project
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    monkeypatch.setattr(
        QFileDialog,
        "getOpenFileName",
        lambda *args, **kwargs: (str(tmp_path / "missing.antennadesk"), ""),
    )

    window.open_project()

    assert window._project is before
    assert len(errors) == 1
    assert "missing.antennadesk" in errors[0]


@pytest.mark.parametrize(
    ("answer", "expected", "save_calls"),
    [
        (QMessageBox.StandardButton.Save, True, 1),
        (QMessageBox.StandardButton.Discard, True, 0),
        (QMessageBox.StandardButton.Cancel, False, 0),
    ],
)
def test_maybe_save_changes_handles_the_three_answers(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    answer: QMessageBox.StandardButton,
    expected: bool,
    save_calls: int,
) -> None:
    assert window._maybe_save_changes() is True
    window._dirty = True
    monkeypatch.setattr(QMessageBox, "question", lambda *args, **kwargs: answer)
    calls: list[bool] = []
    monkeypatch.setattr(window, "save_project", lambda: calls.append(True) or True)

    assert window._maybe_save_changes() is expected
    assert len(calls) == save_calls


def test_locate_solver_uses_the_selected_executable(
    window: MainWindow,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    executable = tmp_path / "nec2c"
    executable.write_text("", encoding="utf-8")

    class FakeNec2cSolver:
        def __init__(self, path: Path) -> None:
            self.path = path

        def version(self) -> SolverMetadata:
            return SolverMetadata(name="fake", version="1.0", executable=str(self.path))

    monkeypatch.setattr(window, "_solver_factory", FakeNec2cSolver)
    monkeypatch.setattr(
        QFileDialog,
        "getOpenFileName",
        lambda *args, **kwargs: (str(executable), ""),
    )

    window.locate_solver()

    assert isinstance(window._solver, FakeNec2cSolver)
    assert window._solver.path == executable
    assert "fake" in window._solver_label.text()


def test_locate_solver_reports_an_invalid_executable(
    window: MainWindow,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    executable = tmp_path / "broken-nec2c"
    executable.write_text("", encoding="utf-8")
    original = window._solver

    class FailingNec2cSolver:
        def __init__(self, path: Path) -> None:
            self.path = path

        def version(self) -> SolverMetadata:
            raise RuntimeError("not executable")

    errors: list[str] = []
    monkeypatch.setattr(window, "_solver_factory", FailingNec2cSolver)
    monkeypatch.setattr(window, "_show_error", errors.append)
    monkeypatch.setattr(
        QFileDialog,
        "getOpenFileName",
        lambda *args, **kwargs: (str(executable), ""),
    )

    window.locate_solver()

    assert window._solver is original
    assert len(errors) == 1
    assert "not executable" in errors[0]


def test_editing_form_marks_project_dirty(window: MainWindow) -> None:
    window._dirty = False
    window._form._length.setValue(window._form._length.value() + 1.0)

    assert window._dirty is True
    window._dirty = False


def test_language_switch_updates_actions(window: MainWindow) -> None:
    window._set_language(Language.SPANISH)
    assert window._simulate_action.text() == "Simular"
    assert window._estimate_button.text() == "Estimar dimensiones..."
    assert window._new_variant_action.text() == "Nuevo diseño en el proyecto..."
    assert window._variant_label.text() == "Diseño"

    window._set_language(Language.ENGLISH)
    assert window._simulate_action.text() == "Simulate"
    assert window._estimate_button.text() == "Estimate Dimensions..."
    assert window._new_variant_action.text() == "New Design in Project..."
    assert window._variant_label.text() == "Design"


def test_unit_switch_preserves_physical_length(window: MainWindow) -> None:
    window._set_unit_system(UnitSystem.IMPERIAL)
    assert window._form.parameters().total_length_m == pytest.approx(20.0, abs=0.01)

    window._set_unit_system(UnitSystem.METRIC)
    assert window._form.parameters().total_length_m == pytest.approx(20.0, abs=0.001)


def test_unit_switch_does_not_mark_project_dirty(window: MainWindow) -> None:
    window._dirty = False
    window._set_unit_system(UnitSystem.IMPERIAL)

    assert window._dirty is False


def test_new_variant_switches_to_the_copy(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(QInputDialog, "getText", lambda *args, **kwargs: ("Second", True))

    window.new_variant()

    assert window._project is not None
    assert len(window._project.designs) == 2
    assert window._variant_combo.count() == 2
    assert window._design_id == window._project.designs[-1].id
    window._dirty = False


def test_rename_variant_updates_the_selector(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(QInputDialog, "getText", lambda *args, **kwargs: ("Renamed", True))

    window.rename_variant()

    assert window._project is not None
    assert window._project.designs[0].name == "Renamed"
    assert window._variant_combo.itemText(0) == "Renamed"
    window._dirty = False


def test_delete_variant_keeps_one_design(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(QInputDialog, "getText", lambda *args, **kwargs: ("Second", True))
    window.new_variant()
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )

    window.delete_variant()

    assert window._project is not None
    assert len(window._project.designs) == 1
    assert window._variant_combo.count() == 1
    window._dirty = False


def test_variant_switch_restores_the_cached_result(
    window: MainWindow,
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running,
        timeout_ms=15_000,
    )
    assert window._results._table.rowCount() == 1
    assert window._export_csv_action.isEnabled() is True
    assert window._export_nec_action.isEnabled() is True
    assert window._copy_nec_action.isEnabled() is True

    monkeypatch.setattr(QInputDialog, "getText", lambda *args, **kwargs: ("Second", True))
    window.new_variant()

    assert window._results._table.rowCount() == 0
    assert window._export_csv_action.isEnabled() is False

    window._variant_combo.setCurrentIndex(0)

    assert window._results._table.rowCount() == 1
    assert window._export_csv_action.isEnabled() is True
    window._dirty = False


def test_geometry_view_mode_controls(window: MainWindow) -> None:
    assert window._view_combo.currentData() == "construction"
    assert window._geometry._mode.value == "construction"
    assert window._height_combo.isEnabled() is True

    window._view_combo.setCurrentIndex(1)
    assert window._geometry._mode.value == "3d"
    assert window._height_combo.isEnabled() is False

    window._view_combo.setCurrentIndex(0)
    assert window._geometry._mode.value == "construction"
    assert window._height_combo.isEnabled() is True


def test_height_exaggeration_control(window: MainWindow) -> None:
    window._height_combo.setCurrentIndex(2)

    assert window._geometry._height_exaggeration == pytest.approx(2.0)


def test_zoom_control_scales_the_geometry_view(window: MainWindow) -> None:
    assert window._geometry._zoom == pytest.approx(1.0)
    index = window._zoom_combo.findData(2.0)
    window._zoom_combo.setCurrentIndex(index)

    assert window._geometry._zoom == pytest.approx(2.0)

    index = window._zoom_combo.findData(1.0)
    window._zoom_combo.setCurrentIndex(index)
    assert window._geometry._zoom == pytest.approx(1.0)


def test_hidden_dimension_label_lists_values_and_hides_when_empty(
    window: MainWindow,
) -> None:
    window._on_hidden_dimensions_changed(("E2 9.50 m", "boom length 4.00 m"))

    assert "E2 9.50 m" in window._geometry_hidden_label.text()
    assert window._geometry_hidden_label.isHidden() is False

    window._on_hidden_dimensions_changed(())

    assert window._geometry_hidden_label.text() == ""
    assert window._geometry_hidden_label.isHidden() is True


def test_geometry_view_has_a_3d_option(window: MainWindow) -> None:
    assert window._view_combo.count() == 2
    assert window._view_combo.itemData(0) == "construction"
    assert window._view_combo.itemData(1) == "3d"


def test_main_menu_is_grouped_by_task(window: MainWindow) -> None:
    edit_menu_titles = [action.text() for action in window._edit_menu.actions()]
    import_menu_titles = [action.text() for action in window._import_menu.actions()]
    export_menu_titles = [action.text() for action in window._export_menu.actions()]
    design_titles = [action.text() for action in window._design_menu.actions()]
    simulation_titles = [action.text() for action in window._simulation_menu.actions()]

    assert edit_menu_titles[0].startswith("Undo")
    assert edit_menu_titles[1].startswith("Redo")
    assert "Preferences..." in edit_menu_titles
    assert "Import NEC Deck..." in import_menu_titles
    assert "Import MMANA File..." in import_menu_titles
    assert "Export CSV..." in export_menu_titles
    assert "Export Geometry SVG..." in export_menu_titles
    assert "Export Geometry PDF..." in export_menu_titles
    assert "Export Geometry DXF..." in export_menu_titles
    assert "Export PDF Report..." in export_menu_titles
    assert "Optimize..." in design_titles
    assert "Estimate Dimensions..." in design_titles
    assert "Change Template..." in design_titles
    assert "Optimize Dimension..." not in design_titles
    assert "Design from Frequency..." not in design_titles
    assert "Synthesize Dimensions..." not in design_titles
    assert "Optimize Yagi Elements..." not in design_titles
    assert "Optimize Fan Elements..." not in design_titles
    assert "Optimize Moxon Dimensions..." not in design_titles
    assert "Edit Series Loads..." in design_titles
    assert "Simulate" in simulation_titles
    assert "Analyze Bands..." in simulation_titles
    assert "Feed Line..." in simulation_titles
    assert "Matching Network..." in simulation_titles


def test_menu_order_follows_the_standard_desktop_layout(window: MainWindow) -> None:
    menu_titles = [action.text() for action in window.menuBar().actions() if action.text()]

    assert menu_titles == ["File", "Edit", "View", "Design", "Simulation", "Tools", "Help"]
    edit_titles = [action.text() for action in window._edit_menu.actions()]
    tools_titles = [action.text() for action in window._tools_menu.actions()]
    assert "Preferences..." in edit_titles
    assert "Preferences..." not in tools_titles
    assert "Language" not in tools_titles
    assert "Units" not in tools_titles
    assert "Font Size" not in tools_titles
    assert window._preferences_action.shortcut().toString() == "Ctrl+,"
    assert window._change_template_action.shortcut().toString() == "Ctrl+Shift+T"
    assert window._design_from_frequency_action.shortcut().toString() == "Ctrl+Shift+E"


def test_save_warns_and_can_cancel_a_large_project(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    path = tmp_path / "large.antennadesk"
    monkeypatch.setattr(
        window._repository,
        "prepare_payload",
        lambda project: PreparedProject(
            b"x" * (33 * 1024 * 1024),
            entry_count=1,
            expanded_bytes=33 * 1024 * 1024,
        ),
    )
    monkeypatch.setattr(
        QMessageBox,
        "warning",
        lambda *args, **kwargs: QMessageBox.StandardButton.Cancel,
    )

    assert window._save_to(path) is False
    assert path.exists() is False
    window._dirty = False


def test_save_blocks_a_project_above_the_hard_limit(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    path = tmp_path / "too-large.antennadesk"
    monkeypatch.setattr(
        window._repository,
        "prepare_payload",
        lambda project: PreparedProject(
            b"x" * (65 * 1024 * 1024),
            entry_count=1,
            expanded_bytes=65 * 1024 * 1024,
            limits=ProjectLimits(container_bytes=128 * 1024 * 1024),
        ),
    )
    monkeypatch.setattr(window, "_ask_oversized_project", lambda *args: "cancel")

    assert window._save_to(path) is False
    assert path.exists() is False
    window._dirty = False


def test_save_can_choose_design_only_for_an_oversized_project(
    window: MainWindow,
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running, timeout_ms=15_000
    )
    assert window._project is not None
    assert len(window._project.simulation_runs) == 1
    path = tmp_path / "design-only.antennadesk"
    original = window._repository.prepare_payload

    def fail_with_runs(project: Project) -> PreparedProject:
        if project.simulation_runs:
            raise ProjectPayloadTooLargeError(
                "project is too large when expanded",
                size=300 * 1024 * 1024,
                limit=256 * 1024 * 1024,
                expanded=True,
            )
        return original(project)

    monkeypatch.setattr(window._repository, "prepare_payload", fail_with_runs)
    monkeypatch.setattr(window, "_ask_oversized_project", lambda *args: "design")

    assert window._save_to(path) is True
    assert path.is_file()
    assert window._project is not None
    assert window._project.simulation_runs == ()
    assert window._status_label.text() == "Project saved without simulation history."
    loaded = ProjectContainerRepository().load(path)
    assert loaded.simulation_runs == ()
    assert all(design.optimization_summary is None for design in loaded.designs)
    window._dirty = False


def test_save_offers_compaction_for_an_oversized_expanded_project(
    window: MainWindow,
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running, timeout_ms=15_000
    )
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running, timeout_ms=15_000
    )
    assert window._project is not None
    assert len(window._project.simulation_runs) == 2

    path = tmp_path / "compact-and-save.antennadesk"
    original = window._repository.prepare_payload
    calls: list[int] = []

    def fail_once(project: Project) -> PreparedProject:
        calls.append(1)
        if len(calls) == 1:
            raise ProjectPayloadTooLargeError(
                "project is too large when expanded",
                size=300 * 1024 * 1024,
                limit=256 * 1024 * 1024,
                expanded=True,
            )
        return original(project)

    monkeypatch.setattr(window._repository, "prepare_payload", fail_once)
    monkeypatch.setattr(window, "_ask_oversized_project", lambda *args: "compact")

    assert window._save_to(path) is True
    assert path.is_file()
    assert len(window._project.simulation_runs) == 1
    assert window._status_label.text() == "Project saved."
    window._dirty = False


def test_compacting_simulation_history_keeps_the_latest_run(
    window: MainWindow,
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running, timeout_ms=15_000
    )
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running, timeout_ms=15_000
    )
    assert window._project is not None
    assert len(window._project.simulation_runs) == 2
    assert window._compact_history_action.isEnabled() is True

    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )
    window.compact_simulation_history()

    assert len(window._project.simulation_runs) == 1
    assert window._dirty is True
    assert window._status_label.text() == "Simulation history compacted."
    window._dirty = False


def test_open_project_keeps_runs_lazy(
    window: MainWindow,
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running, timeout_ms=15_000
    )
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running, timeout_ms=15_000
    )
    assert window._project is not None
    assert len(window._project.simulation_runs) == 2
    source = tmp_path / "lazy-open.antennadesk"
    assert window._save_to(source) is True

    loaded = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
    )
    qtbot.addWidget(loaded)
    assert loaded._open_project_path(source) is True

    assert loaded._session is not None
    assert loaded._session.run_count() == 2
    assert loaded._project is not None
    assert loaded._project.simulation_runs == ()
    assert loaded._last_result is not None

    def fail_materialize(session: ProjectSession) -> object:
        del session
        raise AssertionError("lazy save must not materialize runs")

    monkeypatch.setattr(ProjectSession, "materialize", fail_materialize)
    saved_again = tmp_path / "lazy-resaved.antennadesk"
    assert loaded._save_to(saved_again) is True
    assert loaded._session is not None
    assert loaded._session.run_count() == 2
    assert loaded._project is not None
    assert loaded._project.simulation_runs == ()
    assert ProjectContainerRepository().open_session(saved_again).run_count() == 2
    loaded._dirty = False
    loaded.close()


def test_open_offers_design_only_recovery(
    window: MainWindow,
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    source = tmp_path / "design-only.antennadesk"
    assert window._save_to(source) is True
    loaded = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
    )
    qtbot.addWidget(loaded)

    def fail_result(session: ProjectSession, design_id: object, **kwargs: object) -> object:
        del session, design_id, kwargs
        raise ProjectPayloadTooLargeError(
            "project run is too large",
            size=300 * 1024 * 1024,
            limit=256 * 1024 * 1024,
            expanded=True,
        )

    monkeypatch.setattr(ProjectSession, "latest_result", fail_result)
    monkeypatch.setattr(
        loaded._repository,
        "open_design_only",
        lambda path: window._project,
    )
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )

    assert loaded._open_project_path(source) is True

    assert loaded._session is None
    assert loaded._project is not None
    assert loaded._status_label.text() == "Project opened without simulation history."
    loaded._dirty = False
    loaded.close()


def test_save_design_only_action_drops_runs_and_optimizations(
    window: MainWindow,
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running, timeout_ms=15_000
    )
    assert window._project is not None
    assert len(window._project.simulation_runs) == 1
    path = tmp_path / "explicit-design-only.antennadesk"
    window._current_path = path
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )

    assert window.save_design_only() is True

    loaded = ProjectContainerRepository().load(path)
    assert loaded.simulation_runs == ()
    assert all(design.optimization_summary is None for design in loaded.designs)
    assert window._project is not None
    assert window._project.simulation_runs == ()
    assert window._status_label.text() == "Project saved without simulation history."
    window._dirty = False


@pytest.mark.skipif(
    sys.platform == "win32",
    reason=(
        "Windows offscreen nested project-I/O loops hang in this scenario; "
        "tracked in https://github.com/fsclavo/antenna-desk/issues/11"
    ),
)
def test_compaction_with_a_lazy_session_does_not_materialize(
    window: MainWindow,
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running, timeout_ms=15_000
    )
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running, timeout_ms=15_000
    )
    source = tmp_path / "compact-lazy.antennadesk"
    assert window._save_to(source) is True

    loaded = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
    )
    qtbot.addWidget(loaded)
    assert loaded._open_project_path(source) is True
    assert loaded._session is not None
    assert loaded._session.run_count() == 2

    def fail_materialize(session: ProjectSession) -> object:
        del session
        raise AssertionError("lazy compaction must not materialize runs")

    monkeypatch.setattr(ProjectSession, "materialize", fail_materialize)
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )

    loaded.compact_simulation_history()
    assert loaded._retained_only_on_save is True
    saved = tmp_path / "compacted-lazy.antennadesk"
    assert loaded._save_to(saved) is True
    assert loaded._session is not None
    assert loaded._session.run_count() == 1
    assert ProjectContainerRepository().open_session(saved).run_count() == 1
    loaded._dirty = False
    loaded.close()


def test_lazy_compaction_parity_without_project_io_workers(
    window: MainWindow,
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    """Non-hanging Windows parity for the quarantined lazy-compaction test."""

    del qtbot
    project = sample_project
    design_id = project.designs[0].id
    for index in range(2):
        project = RecordSimulationRun().execute(
            RecordSimulationRunCommand(
                project=project,
                design_id=design_id,
                result=make_completed_result(),
                created_at=sample_project.updated_at + timedelta(minutes=index + 1),
            )
        )
    source = tmp_path / "parity-lazy.antennadesk"
    repository = ProjectContainerRepository()
    repository.save(project, source)
    session = repository.open_session(source)
    assert session.run_count() == 2

    window._project = session.project
    window._session = session
    window._design_id = design_id
    window._retained_only_on_save = False
    window._dirty = False
    monkeypatch.setattr(
        ProjectSession,
        "materialize",
        lambda self: (_ for _ in ()).throw(AssertionError("must not materialize runs")),
    )
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )

    window.compact_simulation_history()

    assert window._retained_only_on_save is True
    assert window._dirty is True
    assert window._session is not None
    assert window._session.run_count() == 2
    assert window._project is not None
    assert window._project.simulation_runs == ()

    prepared = repository.prepare_session_payload(
        session,
        session.project,
        retained_only=True,
    )
    try:
        compacted = tmp_path / "parity-compacted.antennadesk"
        repository.write_payload(compacted, prepared)
    finally:
        prepared.close()
    assert repository.open_session(compacted).run_count() == 1
    window._dirty = False


def test_site_ground_action_updates_the_project_and_undoes(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    profile = SiteGroundProfile(
        second_medium_relative_permittivity=81.0,
        second_medium_conductivity_s_per_m=5.0,
        edge_distance_m=20.0,
        edge_shape=EdgeShape.CIRCULAR,
    )

    class FakeDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def profile(self) -> SiteGroundProfile:
            return profile

    monkeypatch.setattr(main_window_module, "SiteGroundDialog", FakeDialog)

    window.show_site_ground()

    assert window._project is not None
    assert window._project.site_ground == profile
    assert window._undo_stack.canUndo()

    window._undo_stack.undo()

    assert window._project.site_ground is None
    window._dirty = False


def test_simulation_spec_carries_the_project_site_ground(
    window: MainWindow,
    qtbot: QtBot,
    tmp_path: Path,
) -> None:
    del qtbot, tmp_path
    assert window._project is not None
    profile = SiteGroundProfile(
        second_medium_relative_permittivity=81.0,
        second_medium_conductivity_s_per_m=5.0,
        edge_distance_m=15.0,
        edge_shape=EdgeShape.LINEAR,
    )
    window._project = window._project.with_site_ground(
        profile,
        updated_at=window._project.updated_at,
    )

    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running, timeout_ms=15_000
    )

    assert window._last_result is not None
    assert window._last_result.spec.site_ground == profile
    window._dirty = False


def test_open_hydrates_the_result_off_the_gui_thread(
    window: MainWindow,
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    import threading
    import time

    from antennadesk.application.project_session import LatestProjectResult

    source = tmp_path / "thread-read.antennadesk"
    assert window._save_to(source) is True
    loaded = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
    )
    qtbot.addWidget(loaded)
    seen_threads: list[int] = []

    def slow_latest(self: ProjectSession, design_id: object, **kwargs: object) -> object:
        del self, kwargs
        seen_threads.append(threading.get_ident())
        time.sleep(0.3)
        return LatestProjectResult(design_id)  # type: ignore[arg-type]

    monkeypatch.setattr(ProjectSession, "latest_result", slow_latest)

    assert loaded._open_project_path(source) is True

    assert seen_threads
    assert seen_threads[0] != threading.get_ident()
    loaded._dirty = False
    loaded.close()


def test_save_reports_written_but_reopen_failed(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    path = tmp_path / "reopen-failed.antennadesk"
    errors: list[str] = []

    def fail_reopen(target: Path) -> object:
        del target
        raise OSError("reopen failed")

    monkeypatch.setattr(window._repository, "open_session", fail_reopen)
    monkeypatch.setattr(window, "_show_error", lambda message: errors.append(message))

    assert window._save_to(path) is True

    assert path.is_file()
    assert errors
    assert window._session is None
    assert window._dirty is True
    window._dirty = False


def test_project_progress_dialog_is_wide_enough_for_its_title(window: MainWindow) -> None:
    dialog = window._project_io._progress_dialog("status.opening", "dialog.open_title")
    try:
        assert dialog.minimumWidth() >= 320
        assert dialog.minimumDuration() == 250
    finally:
        dialog.close()
