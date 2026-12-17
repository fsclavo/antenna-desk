# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""UX82 collapsible geometry panel behavior and persistence."""

from __future__ import annotations

import pytest
from main_window_support import FakeSolver
from PySide6.QtCore import QPoint, Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication
from pytestqt.qtbot import QtBot

from antennadesk.domain.projects.project import Project
from antennadesk.persistence.container import ProjectContainerRepository
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.main_window import MainWindow
from antennadesk.ui.preferences import InMemoryPreferencesStore, UiPreferences
from antennadesk.ui.units import UnitSystem
from antennadesk.ui.widgets.geometry_view import GeometryViewMode


def _window(
    qtbot: QtBot,
    sample_project: Project,
    *,
    preferences: InMemoryPreferencesStore | None = None,
) -> MainWindow:
    window = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        preferences=preferences or InMemoryPreferencesStore(),
    )
    qtbot.addWidget(window)
    window._set_project(
        sample_project,
        sample_project.designs[0].id,
        path=None,
        dirty=False,
    )
    return window


def _show(window: MainWindow, qtbot: QtBot, *, width: int = 1000, height: int = 760) -> None:
    window.resize(width, height)
    window.show()
    qtbot.waitUntil(lambda: window.isVisible())
    qtbot.wait(30)
    app = QApplication.instance()
    if isinstance(app, QApplication):
        app.processEvents()


def test_geometry_panel_defaults_expanded_with_results_below(
    window: MainWindow,
    qtbot: QtBot,
) -> None:
    _show(window, qtbot)

    assert window._geometry_body.isHidden() is False
    assert window._geometry_collapsed_bar.isHidden() is True
    assert window._geometry.isVisible() is True
    assert window._results.isVisible() is True
    assert window._show_geometry_panel_action.isChecked() is True
    assert window._show_geometry_panel_action in window._view_menu.actions()
    assert window._show_geometry_panel_action.shortcut().toString() == "Ctrl+Shift+G"
    geometry_top = window._geometry_region.mapTo(window, QPoint(0, 0)).y()
    results_top = window._results.mapTo(window, QPoint(0, 0)).y()
    assert geometry_top < results_top
    assert window._geometry_region.height() >= 100


def test_action_collapses_reclaims_results_height_and_expands(
    window: MainWindow,
    qtbot: QtBot,
) -> None:
    _show(window, qtbot)
    geometry_height = window._geometry_region.height()
    results_height = window._results.height()

    window._show_geometry_panel_action.trigger()
    qtbot.wait(30)
    QApplication.processEvents()

    assert window._geometry_panel_visible is False
    assert window._show_geometry_panel_action.isChecked() is False
    assert window._geometry_body.isHidden() is True
    assert window._geometry_collapsed_bar.isHidden() is False
    assert window._geometry_region.height() <= 40
    assert window._geometry_collapsed_bar.height() <= 40
    assert window._results.height() > results_height + 80
    assert window._geometry_region.height() < geometry_height

    window._geometry_collapsed_bar.click()
    qtbot.wait(30)
    QApplication.processEvents()

    assert window._geometry_panel_visible is True
    assert window._show_geometry_panel_action.isChecked() is True
    assert window._geometry_body.isHidden() is False
    assert window._geometry_collapsed_bar.isHidden() is True
    assert window._geometry_collapsed_bar.isVisible() is False
    assert window._geometry_region.height() == pytest.approx(geometry_height, abs=40)


def test_collapse_chevron_bar_and_action_stay_in_sync(
    window: MainWindow,
    qtbot: QtBot,
) -> None:
    _show(window, qtbot)

    window._geometry_collapse_button.click()
    qtbot.wait(20)
    assert window._geometry_panel_visible is False
    assert window._show_geometry_panel_action.isChecked() is False
    assert window._geometry_body.isHidden() is True
    assert window._geometry_collapsed_bar.isHidden() is False

    window._geometry_collapsed_bar.click()
    qtbot.wait(20)
    assert window._geometry_panel_visible is True
    assert window._show_geometry_panel_action.isChecked() is True
    assert window._geometry_body.isHidden() is False
    assert window._geometry_collapsed_bar.isHidden() is True

    window._show_geometry_panel_action.trigger()
    qtbot.wait(20)
    assert window._geometry_panel_visible is False
    assert window._geometry_collapsed_bar.isHidden() is False


def test_geometry_panel_shortcut_toggles_the_same_state(
    window: MainWindow,
    qtbot: QtBot,
) -> None:
    _show(window, qtbot)
    window.activateWindow()
    window.setFocus()
    qtbot.wait(20)

    def press_shortcut() -> None:
        # PySide6 QTest.keyClick with modifiers leaves the global modifier
        # state stuck unless the modifier keys are pressed/released explicitly.
        QTest.keyPress(
            window,
            Qt.Key.Key_Control,
            Qt.KeyboardModifier.ControlModifier,
        )
        QTest.keyPress(
            window,
            Qt.Key.Key_Shift,
            Qt.KeyboardModifier.ShiftModifier,
        )
        try:
            QTest.keyClick(
                window,
                Qt.Key.Key_G,
                Qt.KeyboardModifier.ControlModifier | Qt.KeyboardModifier.ShiftModifier,
            )
        finally:
            QTest.keyRelease(
                window,
                Qt.Key.Key_Shift,
                Qt.KeyboardModifier.ControlModifier,
            )
            QTest.keyRelease(
                window,
                Qt.Key.Key_Control,
                Qt.KeyboardModifier.NoModifier,
            )

    press_shortcut()
    qtbot.wait(30)

    assert window._geometry_panel_visible is False
    assert window._show_geometry_panel_action.isChecked() is False
    assert window._geometry_body.isHidden() is True

    press_shortcut()
    qtbot.wait(30)
    assert QApplication.keyboardModifiers() is Qt.KeyboardModifier.NoModifier

    assert window._geometry_panel_visible is True
    assert window._show_geometry_panel_action.isChecked() is True
    assert window._geometry_body.isHidden() is False


def test_geometry_panel_retranslates_affordances_and_help(
    window: MainWindow,
    qtbot: QtBot,
) -> None:
    _show(window, qtbot)
    window._set_language(Language.SPANISH)
    spanish = Translator(Language.SPANISH)

    assert window._show_geometry_panel_action.text() == spanish.t("action.show_geometry_panel")
    assert window._show_geometry_panel_action.toolTip() == spanish.t(
        "help.action.show_geometry_panel"
    )
    assert window._show_geometry_panel_action.whatsThis() == spanish.t(
        "help.action.show_geometry_panel"
    )
    assert window._geometry_collapsed_bar.text() == spanish.t("panel.geometry")
    assert window._geometry_collapsed_bar.accessibleName() == spanish.t(
        "action.show_geometry_panel"
    )
    assert window._geometry_collapsed_bar.toolTip() == spanish.t("help.action.show_geometry_panel")
    assert window._geometry_collapsed_bar.whatsThis() == spanish.t(
        "help.action.show_geometry_panel"
    )
    assert window._geometry_collapsed_bar.accessibleDescription() == spanish.t(
        "help.action.show_geometry_panel"
    )
    assert window._geometry_collapse_button.accessibleName() == spanish.t("geometry.collapse_panel")
    assert window._geometry_collapse_button.toolTip() == spanish.t("help.geometry.collapse_panel")
    assert window._geometry_collapse_button.whatsThis() == spanish.t("help.geometry.collapse_panel")
    assert window._geometry_collapse_button.accessibleDescription() == spanish.t(
        "help.geometry.collapse_panel"
    )
    window._dirty = False


def test_collapsed_geometry_survives_updates_tabs_and_camera_link(
    window: MainWindow,
    qtbot: QtBot,
) -> None:
    _show(window, qtbot)
    geometry = window._geometry
    geometry.set_view_mode(GeometryViewMode.THREE_D)
    geometry.set_zoom(2.0)
    geometry.set_height_exaggeration(1.5)
    geometry.set_camera(61.0, 9.0)
    mode = geometry.mode
    zoom = geometry._zoom
    exaggeration = geometry._height_exaggeration
    camera = geometry.camera_angles()
    design = window._project.designs[0] if window._project is not None else None
    assert design is not None

    window._show_geometry_panel_action.trigger()
    qtbot.wait(20)

    geometry.set_model(
        design.antenna,
        antenna_type=design.antenna_type,
        parameters=design.parameters,
    )
    geometry.set_active_band(None)
    geometry.set_view_mode(GeometryViewMode.THREE_D)
    geometry.set_zoom(2.0)
    geometry.set_height_exaggeration(1.5)
    geometry.set_camera(*camera)

    results = window._results
    results._tabs.setCurrentWidget(results._pattern_tab)
    qtbot.wait(20)
    assert results._tabs.currentWidget() is results._pattern_tab
    results._tabs.setCurrentWidget(results._smith_tab)
    qtbot.wait(20)
    assert results._tabs.currentWidget() is results._smith_tab
    assert window._geometry_body.isHidden() is True

    geometry.set_model(
        design.antenna,
        antenna_type=design.antenna_type,
        parameters=design.parameters,
    )
    geometry.set_view_mode(mode)
    geometry.set_zoom(zoom)
    geometry.set_height_exaggeration(exaggeration)
    geometry.set_camera(*camera)
    window._link_3d_views.setChecked(True)
    qtbot.wait(20)
    window._link_3d_views.setChecked(False)
    qtbot.wait(20)
    results.set_pattern_camera(66.0, 15.0)
    qtbot.wait(20)
    assert geometry.camera_angles() == pytest.approx(camera)

    window._geometry_collapsed_bar.click()
    qtbot.wait(20)
    assert geometry.mode is mode
    assert geometry._zoom == pytest.approx(zoom)
    assert geometry._height_exaggeration == pytest.approx(exaggeration)
    assert geometry.camera_angles() == pytest.approx(camera)


def test_geometry_panel_height_and_visibility_persist(
    window: MainWindow,
    qtbot: QtBot,
) -> None:
    _show(window, qtbot)
    total = sum(window._right_splitter.sizes())
    target = min(420, max(220, total - 180))
    window._right_splitter.setSizes([target, total - target])
    qtbot.wait(20)
    actual = window._right_splitter.sizes()[0]
    window._on_right_splitter_moved(actual, 0)
    assert window._geometry_panel_height == pytest.approx(actual, abs=2)

    window._show_geometry_panel_action.trigger()
    qtbot.wait(20)
    saved = window._preferences.load()
    assert saved.geometry_panel_visible is False
    assert saved.geometry_panel_height == pytest.approx(actual, abs=2)
    assert window._current_preferences().geometry_panel_visible is False

    window._geometry_collapsed_bar.click()
    qtbot.wait(20)
    saved = window._preferences.load()
    assert saved.geometry_panel_visible is True
    assert window._geometry_region.height() == pytest.approx(actual, abs=40)


def test_geometry_panel_toggle_does_not_touch_project_or_undo(
    window: MainWindow,
    qtbot: QtBot,
) -> None:
    _show(window, qtbot)
    window._dirty = False
    project = window._project
    assert project is not None
    design_id = window._design_id
    updated_at = project.updated_at
    undo_count = window._undo_stack.count()

    window._show_geometry_panel_action.trigger()
    qtbot.wait(20)
    assert window._dirty is False
    assert window._undo_stack.count() == undo_count
    assert window._design_id == design_id
    assert window._project is project
    assert window._project.updated_at == updated_at

    window._geometry_collapsed_bar.click()
    qtbot.wait(20)
    assert window._dirty is False
    assert window._undo_stack.count() == undo_count
    assert window._design_id == design_id
    assert window._project is project
    assert window._project.updated_at == updated_at
    window._dirty = False


def test_saved_hidden_state_starts_collapsed_without_flash(
    qtbot: QtBot,
    sample_project: Project,
) -> None:
    preferences = InMemoryPreferencesStore(
        UiPreferences(geometry_panel_visible=False, geometry_panel_height=420)
    )
    hidden = _window(qtbot, sample_project, preferences=preferences)
    assert hidden._geometry_panel_visible is False
    assert hidden._geometry_body.isHidden() is True
    assert hidden._geometry_collapsed_bar.isHidden() is False
    assert hidden._show_geometry_panel_action.isChecked() is False

    _show(hidden, qtbot)
    assert hidden._geometry_body.isVisible() is False
    assert hidden._geometry_collapsed_bar.isVisible() is True
    assert hidden._results.isVisible() is True
    assert hidden._results.height() > 150
    assert hidden._geometry_region.height() <= 40
    assert hidden._show_geometry_panel_action.isChecked() is False
    assert preferences.load().geometry_panel_visible is False

    default_store = InMemoryPreferencesStore()
    expanded = _window(qtbot, sample_project, preferences=default_store)
    _show(expanded, qtbot)
    assert expanded._geometry_body.isVisible() is True
    assert expanded._geometry_collapsed_bar.isVisible() is False
    assert expanded._show_geometry_panel_action.isChecked() is True
    assert expanded._current_preferences().geometry_panel_height == pytest.approx(350)
    assert expanded._current_preferences().geometry_panel_visible is True


def test_saved_huge_height_is_capped_to_the_available_splitter(
    qtbot: QtBot,
    sample_project: Project,
) -> None:
    preferences = InMemoryPreferencesStore(
        UiPreferences(geometry_panel_visible=True, geometry_panel_height=2000)
    )
    window = _window(qtbot, sample_project, preferences=preferences)
    _show(window, qtbot)

    region_height = window._geometry_region.height()
    total_height = sum(window._right_splitter.sizes())
    assert region_height < 2000
    assert region_height <= total_height
    assert window._results.height() >= 120
    assert window._geometry_panel_height == 2000


def test_geometry_panel_close_persists_the_expanded_height(
    qtbot: QtBot,
    sample_project: Project,
) -> None:
    preferences = InMemoryPreferencesStore()
    window = _window(qtbot, sample_project, preferences=preferences)
    _show(window, qtbot)
    total = sum(window._right_splitter.sizes())
    target = min(260, max(220, total - 180))
    window._right_splitter.setSizes([target, total - target])
    qtbot.wait(20)
    actual = window._right_splitter.sizes()[0]

    window.close()

    saved = preferences.load()
    assert saved.geometry_panel_visible is True
    assert saved.geometry_panel_height == pytest.approx(actual, abs=2)


def test_saved_expanded_height_is_restored_on_first_show(
    qtbot: QtBot,
    sample_project: Project,
) -> None:
    preferences = InMemoryPreferencesStore(UiPreferences(geometry_panel_height=240))
    window = _window(qtbot, sample_project, preferences=preferences)
    _show(window, qtbot)

    total = sum(window._right_splitter.sizes())
    expected = min(240, max(1, total - 180))
    assert window._geometry_region.height() == pytest.approx(expected, abs=30)
    assert window._results.height() >= 120
    assert window._geometry_panel_height == 240
