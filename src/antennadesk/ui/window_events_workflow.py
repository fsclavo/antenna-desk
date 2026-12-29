# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Window drag/drop, show, and close-event workflows."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from PySide6.QtGui import QCloseEvent, QDragEnterEvent, QDragMoveEvent, QDropEvent
from PySide6.QtWidgets import QMessageBox

if TYPE_CHECKING:
    from .main_window import MainWindow

VNA_SUFFIXES = frozenset({".csv", ".txt", ".s1p", ".s2p"})


def dragEnterEvent(window: MainWindow, event: QDragEnterEvent) -> None:
    if window._project is not None and any(
        Path(url.toLocalFile()).suffix.lower() in VNA_SUFFIXES
        for url in event.mimeData().urls()
        if url.isLocalFile()
    ):
        event.acceptProposedAction()
        return
    event.ignore()


def dragMoveEvent(window: MainWindow, event: QDragMoveEvent) -> None:
    if window._project is not None and any(
        Path(url.toLocalFile()).suffix.lower() in VNA_SUFFIXES
        for url in event.mimeData().urls()
        if url.isLocalFile()
    ):
        event.acceptProposedAction()
        return
    event.ignore()


def dropEvent(window: MainWindow, event: QDropEvent) -> None:
    paths = [
        Path(url.toLocalFile())
        for url in event.mimeData().urls()
        if url.isLocalFile() and Path(url.toLocalFile()).suffix.lower() in VNA_SUFFIXES
    ]
    if paths:
        event.acceptProposedAction()
        window.import_vna_paths(paths)
        return
    event.ignore()


def _on_window_shown(window: MainWindow) -> None:
    if not window._geometry_panel_layout_applied:
        window._geometry_panel_layout_applied = True
        window._apply_geometry_panel_visibility(
            window._geometry_panel_visible,
            persist=False,
            restore_height=True,
            capture_height=False,
        )


def closeEvent(window: MainWindow, event: QCloseEvent) -> None:
    if window._simulating:
        QMessageBox.information(
            window,
            window._translator.t("app.title"),
            window._translator.t("dialog.close_simulation"),
        )
        event.ignore()
        return
    window._runner.close(5_000)
    if window._maybe_save_changes():
        close = getattr(window._solver, "close", None)
        if callable(close):
            close()
        if window._geometry_panel_visible:
            window._capture_geometry_panel_height()
        window._save_preferences()
        window._release_pattern_caches()
        window._recovery_controller.close()
        window._recovery_controller.clear()
        window._undo_stack.clear()
        event.accept()
    else:
        event.ignore()
