# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Tool-dialog screen-fit contract."""

from __future__ import annotations

from PySide6.QtCore import QRect
from PySide6.QtWidgets import QLabel, QPushButton, QWidget
from pytestqt.qtbot import QtBot

from antennadesk.ui.widgets.tool_dialog import ToolDialogFrame


def _frame(qtbot: QtBot, size: tuple[int, int] = (800, 600)) -> ToolDialogFrame:
    frame = ToolDialogFrame(title="Tool", initial_size=size)
    qtbot.addWidget(frame)
    frame.set_available_geometry_override(QRect(0, 0, size[0], size[1]))
    return frame


def test_footer_stays_outside_the_scrolling_body(qtbot: QtBot) -> None:
    frame = _frame(qtbot)
    tall = QLabel("body")
    tall.setMinimumHeight(2_000)
    frame.content_layout.addWidget(tall)
    button = QPushButton("Apply")
    frame.footer_layout.addWidget(button)
    frame.show()
    frame.content_changed()

    assert frame.footer.isVisible()
    assert button.isVisible()
    assert frame.footer.parent() is frame
    assert frame.footer not in frame.scroll_area.widget().findChildren(QWidget)
    assert frame.footer.geometry().bottom() <= frame.height()
    assert frame.scroll_area.verticalScrollBar().maximum() > 0


def test_content_changed_clamps_size_and_position(qtbot: QtBot) -> None:
    frame = _frame(qtbot, (800, 600))
    frame.set_available_geometry_override(QRect(100, 100, 900, 600))
    frame.move(1_500, 1_000)
    frame.resize(1_400, 1_000)
    frame.content_layout.addWidget(QLabel("body"))
    frame.footer_layout.addWidget(QPushButton("Close"))

    frame.content_changed()

    assert frame.width() <= 900
    assert frame.height() <= 600
    assert frame.x() >= 100
    assert frame.y() >= 100
    assert frame.footer.geometry().bottom() <= frame.height()


def test_content_growth_does_not_push_the_footer_out(qtbot: QtBot) -> None:
    frame = _frame(qtbot, (800, 500))
    frame.footer_layout.addWidget(QPushButton("Apply"))
    frame.show()
    label = QLabel("short")
    frame.content_layout.addWidget(label)
    frame.content_changed()
    initial_height = frame.height()

    label.setText("very long\n" * 200)
    label.setMinimumHeight(1_500)
    frame.content_changed()

    assert frame.height() <= 500
    assert frame.height() == initial_height
    assert frame.footer.geometry().bottom() <= frame.height()
