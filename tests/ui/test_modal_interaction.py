# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Real modal interaction smoke tests.

These tests do not replace the focused dialog tests; they exercise the actual
`QDialog.exec()` paths with a timer-driven click so a modal loop cannot silently
regress into a hang or a no-op.
"""

from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import Qt, QTimer
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QDialogButtonBox, QWidget
from pytestqt.qtbot import QtBot

from antennadesk.ui.dialogs.antenna_catalog_dialog import AntennaCatalogDialog
from antennadesk.ui.dialogs.balun_loss_dialog import BalunLossDialog
from antennadesk.ui.dialogs.construction_dialog import ConstructionDialog
from antennadesk.ui.dialogs.feed_line_dialog import FeedLineDialog
from antennadesk.ui.dialogs.loads_dialog import LoadsDialog
from antennadesk.ui.dialogs.preferences_dialog import PreferencesDialog
from antennadesk.ui.dialogs.site_ground_dialog import SiteGroundDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.main_window import MainWindow


def _click_button(dialog: QWidget, standard_button: QDialogButtonBox.StandardButton) -> None:
    button_box = dialog.findChild(QDialogButtonBox)
    assert isinstance(button_box, QDialogButtonBox)
    button = button_box.button(standard_button)
    assert button is not None
    QTest.mouseClick(button, Qt.MouseButton.LeftButton)


def _click_ok(dialog: QWidget) -> None:
    _click_button(dialog, QDialogButtonBox.StandardButton.Ok)


def _click_cancel(dialog: QWidget) -> None:
    _click_button(dialog, QDialogButtonBox.StandardButton.Cancel)


def _run_modal(
    window: MainWindow,
    dialog_type: type[QWidget],
    trigger: Callable[[], None],
    prepare: Callable[[QWidget], None] | None = None,
    *,
    click: Callable[[QWidget], None] = _click_ok,
) -> list[QWidget]:
    app = QApplication.instance()
    assert isinstance(app, QApplication)
    seen: list[QWidget] = []
    timer = QTimer(window)
    timer.setInterval(10)

    def close_modal() -> None:
        modal = app.activeModalWidget()
        if isinstance(modal, dialog_type):
            seen.append(modal)
            if prepare is not None:
                prepare(modal)
            click(modal)
            timer.stop()

    timer.timeout.connect(close_modal)
    timer.start()
    try:
        trigger()
    finally:
        timer.stop()
    return seen


def test_catalog_dialog_runs_a_real_modal_loop(qtbot: QtBot) -> None:
    dialog = AntennaCatalogDialog(Translator(Language.ENGLISH))
    qtbot.addWidget(dialog)
    assert dialog._list.currentItem() is not None

    QTimer.singleShot(0, lambda: _click_ok(dialog))
    result = dialog.exec()

    assert result == AntennaCatalogDialog.DialogCode.Accepted
    assert dialog.selected_key() is not None


def test_construction_sheet_modal_flow_closes_with_its_button(
    window: MainWindow,
) -> None:
    app = QApplication.instance()
    assert isinstance(app, QApplication)
    seen: list[ConstructionDialog] = []
    timer = QTimer(window)
    timer.setInterval(10)

    def close_modal() -> None:
        modal = app.activeModalWidget()
        if isinstance(modal, ConstructionDialog):
            seen.append(modal)
            QTest.mouseClick(modal._close, Qt.MouseButton.LeftButton)
            timer.stop()

    timer.timeout.connect(close_modal)
    timer.start()
    try:
        window.show_construction_sheet()
    finally:
        timer.stop()

    assert len(seen) == 1
    assert "Construction Sheet" in seen[0].windowTitle()
    assert window._design_id in window._workflow_construction_viewed


def test_preferences_dialog_runs_a_real_modal_loop(window: MainWindow) -> None:
    seen = _run_modal(window, PreferencesDialog, window.show_preferences)
    assert len(seen) == 1
    assert seen[0].result() == PreferencesDialog.DialogCode.Accepted


def test_feed_line_dialog_runs_a_real_modal_loop(window: MainWindow) -> None:
    def enable_feed_line(dialog: QWidget) -> None:
        assert isinstance(dialog, FeedLineDialog)
        dialog._enabled.setChecked(True)

    seen = _run_modal(
        window,
        FeedLineDialog,
        window.configure_feed_line,
        enable_feed_line,
    )
    assert len(seen) == 1
    assert window._project is not None
    assert window._project.feed_line is not None
    window._dirty = False


def test_site_ground_dialog_runs_a_real_modal_loop(window: MainWindow) -> None:
    seen = _run_modal(window, SiteGroundDialog, window.show_site_ground)
    assert len(seen) == 1
    assert seen[0].result() == SiteGroundDialog.DialogCode.Accepted
    assert window._project is not None
    assert window._project.site_ground is None


def test_preferences_dialog_cancel_returns_rejected(window: MainWindow) -> None:
    seen = _run_modal(
        window,
        PreferencesDialog,
        window.show_preferences,
        click=_click_cancel,
    )
    assert len(seen) == 1
    assert seen[0].result() == PreferencesDialog.DialogCode.Rejected


def test_loads_dialog_runs_a_real_modal_loop(window: MainWindow) -> None:
    seen = _run_modal(window, LoadsDialog, window.edit_loads)
    assert len(seen) == 1
    assert seen[0].result() == LoadsDialog.DialogCode.Accepted
    assert window._loads == ()
    window._dirty = False
    window._form_dirty = False


def test_balun_loss_dialog_runs_a_real_modal_loop(window: MainWindow) -> None:
    seen = _run_modal(window, BalunLossDialog, window.configure_balun_loss)
    assert len(seen) == 1
    assert seen[0].result() == BalunLossDialog.DialogCode.Accepted
    assert window._balun_loss is None
    assert window._project is not None
    assert window._project.balun_loss is None
    window._dirty = False
