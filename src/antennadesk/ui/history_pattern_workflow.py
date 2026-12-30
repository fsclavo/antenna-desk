# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Pattern-cache loading and undo/redo history workflows."""

from __future__ import annotations

from typing import TYPE_CHECKING
from uuid import UUID

from PySide6.QtWidgets import QMessageBox

from ..application.project_session import PatternAvailability
from ..domain.simulation.run import SimulationRun
from .history import ProjectSnapshot, SnapshotCommand
from .workers.pattern_load_worker import PatternLoadWorker

if TYPE_CHECKING:
    from .main_window import MainWindow


def _release_pattern_caches(window: MainWindow) -> None:
    """Drop pattern arrays when leaving a design or closing the window."""

    window._pattern_pending_run_id = None
    window._pattern_design_id = None
    window._pattern_run_id = None
    if window._pattern_runner.is_running:
        window._pattern_runner.close(250)
    if window._session is not None:
        window._session.release_cached_patterns()


def _pattern_target_for_current_design(
    window: MainWindow,
) -> tuple[UUID, UUID] | None:
    if window._session is None or window._design_id is None:
        return None
    if window._design_id in window._band_analysis_results:
        return None
    run_id = window._session.latest_run_id(window._design_id)
    if run_id is None:
        return None
    return window._design_id, run_id


def _ensure_patterns_for_current_result(window: MainWindow) -> None:
    target = window._pattern_target_for_current_design()
    if target is None or window._session is None:
        return
    design_id, run_id = target
    state = window._session.pattern_state(run_id)
    if state is PatternAvailability.NO_PATTERN or state is PatternAvailability.AVAILABLE:
        return
    if window._pattern_runner.is_running:
        window._pattern_pending_run_id = run_id
        return
    window._start_pattern_load(design_id, run_id)


def _start_pattern_load(
    window: MainWindow,
    design_id: UUID,
    run_id: UUID,
    *,
    worker_service: type[PatternLoadWorker],
) -> None:
    if window._session is None:
        return
    window._pattern_design_id = design_id
    window._pattern_run_id = run_id
    window._last_status_key = "status.loading_patterns"
    window._update_status_text()
    worker = worker_service(window._session.run_store, run_id)
    if not window._pattern_runner.start(worker):
        window._last_status_key = "status.ready"
        window._update_status_text()


def _on_patterns_loaded(
    window: MainWindow,
    result: object,
) -> None:
    if not isinstance(result, SimulationRun) or window._session is None:
        return
    if result.id != window._pattern_run_id or window._pattern_design_id is None:
        return
    window._session.adopt_loaded_run(result)
    design_id = window._pattern_design_id
    window._simulation_results[design_id] = result.result
    if window._design_id == design_id:
        window._last_result = result.result
        window._results.set_result(result.result)
        window._last_status_key = window._result_status_key(result.result.status)
        window._update_status_text()
        window._update_actions()


def _on_patterns_failed(
    window: MainWindow,
    error: object,
) -> None:
    window._last_status_key = "status.ready"
    window._update_status_text()
    window._show_error(window._translator.t("error.open", message=str(error)))


def _on_patterns_finished(window: MainWindow) -> None:
    window._pattern_design_id = None
    window._pattern_run_id = None
    pending = window._pattern_pending_run_id
    window._pattern_pending_run_id = None
    if pending is not None:
        target = window._pattern_target_for_current_design()
        if target is not None and target[1] == pending:
            window._start_pattern_load(*target)


def _ensure_patterns_for_export(window: MainWindow) -> None:
    target = window._pattern_target_for_current_design()
    if target is None or window._session is None:
        return
    design_id, run_id = target
    if window._session.pattern_state(run_id) is not PatternAvailability.NOT_LOADED:
        return
    run = window._session.load_run(run_id)
    window._session.adopt_loaded_run(run)
    window._simulation_results[design_id] = run.result
    if window._design_id == design_id:
        window._last_result = run.result


def _discard_form_changes_for_history(
    window: MainWindow,
    *,
    redo: bool,
) -> bool:
    if not window._form_dirty:
        return True
    key = "dialog.redo_dirty_message" if redo else "dialog.undo_dirty_message"
    answer = QMessageBox.question(
        window,
        window._translator.t("dialog.undo_dirty_title"),
        window._translator.t(key),
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        QMessageBox.StandardButton.No,
    )
    return answer == QMessageBox.StandardButton.Yes


def _undo_project(window: MainWindow) -> None:
    if window._simulating or not window._undo_stack.canUndo():
        return
    if not window._discard_form_changes_for_history(redo=False):
        return
    window._undo_stack.undo()


def _redo_project(window: MainWindow) -> None:
    if window._simulating or not window._redo_stack_can_redo():
        return
    if not window._discard_form_changes_for_history(redo=True):
        return
    window._undo_stack.redo()


def _redo_stack_can_redo(window: MainWindow) -> bool:
    try:
        return window._undo_stack.canRedo()
    except RuntimeError:
        return False


def _refresh_history_actions(window: MainWindow) -> None:
    try:
        undo_text = window._undo_stack.undoText()
        redo_text = window._undo_stack.redoText()
        can_undo = window._undo_stack.canUndo()
        can_redo = window._undo_stack.canRedo()
    except RuntimeError:
        return
    window._undo_action.setEnabled(can_undo and not window._simulating)
    window._redo_action.setEnabled(can_redo and not window._simulating)
    window._undo_action.setText(
        window._translator.t("action.undo") + (f" {undo_text}" if undo_text else "")
    )
    window._redo_action.setText(
        window._translator.t("action.redo") + (f" {redo_text}" if redo_text else "")
    )


def _history_snapshot(window: MainWindow) -> ProjectSnapshot:
    return ProjectSnapshot(window._project, window._design_id)


def _current_project_signature(
    window: MainWindow,
) -> tuple[object, ...] | None:
    return window._history_snapshot().signature()


def _current_run_ids(window: MainWindow) -> frozenset[UUID]:
    if window._project is None:
        return frozenset()
    ids = {run.id for run in window._project.simulation_runs}
    if window._session is not None:
        ids.update(window._session.run_ids())
    return frozenset(ids)


def _update_dirty_from_signature(window: MainWindow) -> None:
    window._dirty = (
        window._current_project_signature() != window._clean_signature
        or window._current_run_ids() != window._clean_run_ids
        or window._form_dirty
    )


def _record_history(
    window: MainWindow,
    label_key: str,
    before: ProjectSnapshot,
    after: ProjectSnapshot,
) -> None:
    if window._history_depth or window._history_restoring:
        return
    if before.signature() == after.signature():
        return
    window._undo_stack.push(
        SnapshotCommand(
            window._restore_project_snapshot,
            before,
            after,
            window._translator.t(label_key),
        )
    )
    window._update_dirty_from_signature()
    window._update_title()
    window._refresh_history_actions()
