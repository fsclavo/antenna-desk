# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Recent-project navigation and autosave/recovery startup workflow."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .main_window import MainWindow


def open_recent_project(window: MainWindow, path: str) -> None:
    if not window._maybe_save_changes():
        return
    window._recent_actions.open(Path(path))


def remove_recent_project(window: MainWindow, path: str) -> None:
    window._recent_actions.remove(Path(path))
    window._last_status_key = "status.recent_removed"
    window._update_status_text()


def _restore_last_project(window: MainWindow) -> None:
    status_key = window._recent_actions.restore_last(
        has_project=window._project is not None,
    )
    if status_key is not None:
        window._last_status_key = status_key
        window._update_status_text()


def _autosave_now(window: MainWindow) -> bool:
    if (
        not window._autosave_enabled
        or not window._recovery_controller.available
        or window._project is None
        or not window._design_dirty
        or not window._autosave_pending
        or window._simulating
        or window._saving
    ):
        return False
    if window._form_dirty:
        try:
            window._apply_fields()
        except Exception:
            return False
    if not window._recovery_controller.save_async(
        window._project,
        window._current_path,
        dirty=True,
        on_finished=window._on_autosave_finished,
    ):
        return False
    window._autosave_pending = False
    return True


def _on_autosave_finished(window: MainWindow, success: bool) -> None:
    if not success and window._design_dirty:
        window._autosave_pending = True


def _startup_recovery(window: MainWindow) -> None:
    if window._project is not None:
        return
    if window._recovery is not None and window._autosave_enabled:
        snapshot = window._recovery_controller.load()
        if snapshot is not None:
            decision = window._recovery_controller.offer(snapshot)
            if decision.restore:
                window._set_project(
                    snapshot.project,
                    snapshot.project.designs[0].id,
                    path=decision.path,
                    dirty=True,
                )
                window._last_status_key = "status.recovered"
                window._update_status_text()
    elif window._recovery is not None:
        window._recovery_controller.clear()
    if window._project is None and window._restore_last_project_preference:
        window._restore_last_project()
