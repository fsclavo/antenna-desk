# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Tool-dialog frame with a scrollable body and a pinned action footer."""

from __future__ import annotations

from PySide6.QtCore import QRect, Qt
from PySide6.QtGui import QGuiApplication, QShowEvent
from PySide6.QtWidgets import (
    QDialog,
    QFrame,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from ..fonts import scaled_dialog_size

SCREEN_MARGIN_PX = 16


class ToolDialogFrame(QDialog):
    """A presentation-only frame for optimizer and analysis tools.

    The body owns the scroll; the footer never leaves the dialog and stays
    outside the body scroll. ``content_changed()`` is called after results or
    labels grow so the frame can clamp itself to the available screen again.
    """

    def __init__(
        self,
        *,
        title: str,
        initial_size: tuple[int, int] = (1_100, 820),
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.setWindowTitle(title)
        self._available_geometry_override: QRect | None = None

        self._content = QWidget(self)
        self._content.setMinimumSize(0, 0)
        self._content_layout = QVBoxLayout(self._content)
        self._content_layout.setContentsMargins(12, 12, 12, 12)

        self._scroll = QScrollArea(self)
        self._scroll.setWidgetResizable(True)
        self._scroll.setFrameShape(QFrame.Shape.NoFrame)
        self._scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self._scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self._scroll.setWidget(self._content)

        self._footer = QWidget(self)
        self._footer_layout = QVBoxLayout(self._footer)
        self._footer_layout.setContentsMargins(12, 8, 12, 12)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self._scroll, 1)
        layout.addWidget(self._footer, 0)

        self.resize(*scaled_dialog_size(*initial_size))

    @property
    def content(self) -> QWidget:
        return self._content

    @property
    def content_layout(self) -> QVBoxLayout:
        return self._content_layout

    @property
    def scroll_area(self) -> QScrollArea:
        return self._scroll

    @property
    def footer(self) -> QWidget:
        return self._footer

    @property
    def footer_layout(self) -> QVBoxLayout:
        return self._footer_layout

    def set_available_geometry_override(self, geometry: QRect | None) -> None:
        """Test seam for deterministic screen-fit checks."""

        self._available_geometry_override = QRect(geometry) if geometry is not None else None

    def available_geometry(self) -> QRect:
        if self._available_geometry_override is not None:
            return QRect(self._available_geometry_override)
        screen = self.screen() or QGuiApplication.primaryScreen()
        return screen.availableGeometry()

    def content_changed(self) -> None:
        """Recompute layout after results/labels grow, then keep the footer on screen."""

        self._content.adjustSize()
        self._content.updateGeometry()
        self.ensure_on_screen()

    def ensure_on_screen(self) -> None:
        """Clamp size and position to the available screen without hiding the footer."""

        available = self.available_geometry()
        margin = SCREEN_MARGIN_PX
        max_width = max(480, available.width() - 2 * margin)
        max_height = max(360, available.height() - 2 * margin)
        minimum = self.minimumSizeHint()
        width = min(max(self.width(), minimum.width()), max_width)
        height = min(max(self.height(), minimum.height()), max_height)
        self.resize(width, height)

        x = min(
            max(self.x(), available.left() + margin),
            max(available.left() + margin, available.right() - margin - width),
        )
        y = min(
            max(self.y(), available.top() + margin),
            max(available.top() + margin, available.bottom() - margin - height),
        )
        self.move(x, y)

    def showEvent(self, event: QShowEvent) -> None:
        super().showEvent(event)
        self.ensure_on_screen()
