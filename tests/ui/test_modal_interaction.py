# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Real modal interaction smoke tests.

These tests do not replace the focused dialog tests; they exercise the actual
`QDialog.exec()` paths with a timer-driven click so a modal loop cannot silently
regress into a hang or a no-op.
"""

from __future__ import annotations

from PySide6.QtCore import Qt, QTimer
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QDialogButtonBox, QWidget
from pytestqt.qtbot import QtBot

from antennadesk.ui.dialogs.antenna_catalog_dialog import AntennaCatalogDialog
from antennadesk.ui.dialogs.construction_dialog import ConstructionDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.main_window import MainWindow


def _click_ok(dialog: QWidget) -> None:
    button_box = dialog.findChild(QDialogButtonBox)
    assert isinstance(button_box, QDialogButtonBox)
    button = button_box.button(QDialogButtonBox.StandardButton.Ok)
    assert button is not None
    QTest.mouseClick(button, Qt.MouseButton.LeftButton)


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
