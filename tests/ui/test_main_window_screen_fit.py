# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Main-window fit on common 1366x768 laptop displays."""

from __future__ import annotations

import pytest
from PySide6.QtCore import QRect
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication
from pytestqt.qtbot import QtBot

from antennadesk.ui.main_window import MainWindow


class _AvailableScreen:
    def __init__(self, available: QRect) -> None:
        self._available = available

    def availableGeometry(self) -> QRect:
        return self._available


@pytest.mark.parametrize(
    ("scale", "available"),
    [
        (1.0, QRect(0, 0, 1366, 728)),
        (1.25, QRect(0, 0, 1093, 582)),
        (1.5, QRect(0, 0, 911, 485)),
    ],
)
def test_main_window_fits_1366x768_available_geometry(
    window: MainWindow,
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    scale: float,
    available: QRect,
) -> None:
    app = QApplication.instance()
    assert isinstance(app, QApplication)
    monkeypatch.setattr(
        app,
        "primaryScreen",
        lambda: _AvailableScreen(available),
    )
    screen = app.primaryScreen()
    assert screen is not None
    available = screen.availableGeometry()

    base_font = QFont(app.font())
    scaled_font = QFont(base_font)
    scaled_font.setPointSizeF(base_font.pointSizeF() * scale)
    app.setFont(scaled_font)

    window.show()
    window.resize(available.width(), available.height())
    qtbot.waitUntil(lambda: window.isVisible())
    app.processEvents()

    assert window.minimumWidth() <= available.width()
    assert window.minimumHeight() <= available.height()
    assert window.width() == available.width()
    assert window.height() == available.height()

    status = window.statusBar()
    assert status.isVisible()
    assert status.geometry().bottom() <= window.height()

    apply_button = window._apply_button
    assert apply_button.isVisible()
    apply_bottom_right = apply_button.mapTo(
        window,
        apply_button.rect().bottomRight(),
    )
    assert apply_bottom_right.x() <= window.width()
    assert apply_bottom_right.y() <= window.height()

    # The splitter content must remain usable, not collapse to zero, and the
    # geometry pane can be collapsed further from the View menu when needed.
    assert window._design_stack.height() > 0
    assert window._geometry.height() >= 100
    assert window._results.height() > 0
    app.setFont(base_font)
