# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guard and history paths for pattern-cache and undo/redo workflows."""

from __future__ import annotations

from datetime import UTC, datetime
from types import SimpleNamespace
from uuid import UUID, uuid4

import pytest
from helpers import make_completed_result
from PySide6.QtWidgets import QMessageBox

from antennadesk.application.project_session import PatternAvailability
from antennadesk.domain.simulation.run import SimulationRun
from antennadesk.ui.main_window import MainWindow


def _run(design_id: UUID, *, run_id: UUID | None = None) -> SimulationRun:
    return SimulationRun(
        id=run_id if run_id is not None else uuid4(),
        design_id=design_id,
        created_at=datetime(2026, 12, 11, tzinfo=UTC),
        result=make_completed_result(),
    )


def test_release_pattern_caches_closes_running_runner(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    closed: list[int] = []
    released: list[bool] = []
    runner = SimpleNamespace(
        is_running=True,
        close=lambda timeout: closed.append(timeout),
    )
    session = SimpleNamespace(release_cached_patterns=lambda: released.append(True))
    with monkeypatch.context() as patch:
        patch.setattr(window, "_pattern_runner", runner)
        patch.setattr(window, "_session", session)
        patch.setattr(window, "_pattern_pending_run_id", uuid4())
        patch.setattr(window, "_pattern_design_id", uuid4())
        patch.setattr(window, "_pattern_run_id", uuid4())
        window._release_pattern_caches()
        assert window._pattern_pending_run_id is None
        assert window._pattern_design_id is None
        assert window._pattern_run_id is None
    assert closed == [250]
    assert released == [True]


def test_pattern_target_for_current_design_guards(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._design_id is not None
    design_id = window._design_id
    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", None)
        assert window._pattern_target_for_current_design() is None

    session = SimpleNamespace(latest_run_id=lambda _design_id: None)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", session)
        patch.setattr(window, "_band_analysis_results", {design_id: object()})
        assert window._pattern_target_for_current_design() is None

    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", session)
        patch.setattr(window, "_band_analysis_results", {})
        assert window._pattern_target_for_current_design() is None


def test_ensure_patterns_for_current_result_guards_and_pending(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._design_id is not None
    design_id = window._design_id
    run_id = uuid4()
    with monkeypatch.context() as patch:
        patch.setattr(window, "_pattern_target_for_current_design", lambda: None)
        patch.setattr(window, "_session", None)
        window._ensure_patterns_for_current_result()

    for state in (PatternAvailability.NO_PATTERN, PatternAvailability.AVAILABLE):
        session = SimpleNamespace(pattern_state=lambda _run_id, state=state: state)
        with monkeypatch.context() as patch:
            patch.setattr(window, "_pattern_target_for_current_design", lambda: (design_id, run_id))
            patch.setattr(window, "_session", session)
            window._ensure_patterns_for_current_result()

    session = SimpleNamespace(pattern_state=lambda _run_id: PatternAvailability.NOT_LOADED)
    runner = SimpleNamespace(is_running=True)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_pattern_target_for_current_design", lambda: (design_id, run_id))
        patch.setattr(window, "_session", session)
        patch.setattr(window, "_pattern_runner", runner)
        patch.setattr(window, "_pattern_pending_run_id", None)
        patch.setattr(
            window,
            "_start_pattern_load",
            lambda *_args: pytest.fail("should defer while a load is running"),
        )
        window._ensure_patterns_for_current_result()
        assert window._pattern_pending_run_id == run_id


def test_start_pattern_load_guards_and_runner_rejection(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._design_id is not None
    design_id = window._design_id
    run_id = uuid4()
    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", None)
        window._start_pattern_load(design_id, run_id)

    statuses: list[str] = []
    runner = SimpleNamespace(start=lambda _worker: False, is_running=False)
    session = SimpleNamespace(run_store=object())
    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", session)
        patch.setattr(window, "_pattern_runner", runner)
        patch.setattr(
            window,
            "_update_status_text",
            lambda: statuses.append(window._last_status_key),
        )
        window._start_pattern_load(design_id, run_id)
    assert statuses == ["status.loading_patterns", "status.ready"]


def test_on_patterns_loaded_guards_and_other_design(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._design_id is not None
    current_design = window._design_id
    run = _run(current_design)
    adopted: list[SimulationRun] = []
    session = SimpleNamespace(adopt_loaded_run=adopted.append)

    window._on_patterns_loaded(object())
    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", None)
        window._on_patterns_loaded(run)

    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", session)
        patch.setattr(window, "_pattern_run_id", uuid4())
        patch.setattr(window, "_pattern_design_id", current_design)
        window._on_patterns_loaded(run)
        assert adopted == []

        patch.setattr(window, "_pattern_run_id", run.id)
        patch.setattr(window, "_pattern_design_id", None)
        window._on_patterns_loaded(run)
        assert adopted == []

    other_run = _run(uuid4())
    before_last_result = window._last_result
    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", session)
        patch.setattr(window, "_pattern_run_id", other_run.id)
        patch.setattr(window, "_pattern_design_id", other_run.design_id)
        patch.setattr(window, "_design_id", current_design)
        patch.setattr(window, "_simulation_results", {})
        window._on_patterns_loaded(other_run)
        assert window._simulation_results[other_run.design_id] is other_run.result
        assert adopted == [other_run]
    assert window._last_result is before_last_result


def test_pattern_failure_finished_and_export_guards(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._design_id is not None
    design_id = window._design_id
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    window._on_patterns_failed(RuntimeError("boom"))
    assert window._last_status_key == "status.ready"
    assert errors == [window._translator.t("error.open", message="boom")]

    run_id = uuid4()
    starts: list[tuple[object, object]] = []
    with monkeypatch.context() as patch:
        patch.setattr(window, "_pattern_pending_run_id", run_id)
        patch.setattr(window, "_pattern_design_id", design_id)
        patch.setattr(window, "_pattern_run_id", run_id)
        patch.setattr(
            window,
            "_pattern_target_for_current_design",
            lambda: (design_id, run_id),
        )
        patch.setattr(
            window,
            "_start_pattern_load",
            lambda *_args: starts.append(_args),
        )
        window._on_patterns_finished()
        assert window._pattern_pending_run_id is None
        assert window._pattern_design_id is None
        assert window._pattern_run_id is None
    assert starts == [(design_id, run_id)]

    with monkeypatch.context() as patch:
        patch.setattr(window, "_pattern_pending_run_id", run_id)
        patch.setattr(window, "_pattern_target_for_current_design", lambda: None)
        patch.setattr(
            window,
            "_start_pattern_load",
            lambda *_args: pytest.fail("stale pending run must not start a load"),
        )
        window._on_patterns_finished()
        assert window._pattern_pending_run_id is None

    with monkeypatch.context() as patch:
        patch.setattr(window, "_pattern_target_for_current_design", lambda: None)
        window._ensure_patterns_for_export()
    with monkeypatch.context() as patch:
        patch.setattr(
            window,
            "_pattern_target_for_current_design",
            lambda: (design_id, run_id),
        )
        patch.setattr(window, "_session", None)
        window._ensure_patterns_for_export()

    session = SimpleNamespace(
        pattern_state=lambda _run_id: PatternAvailability.AVAILABLE,
        load_run=lambda _run_id: pytest.fail("already available state must not load"),
    )
    with monkeypatch.context() as patch:
        patch.setattr(
            window,
            "_pattern_target_for_current_design",
            lambda: (design_id, run_id),
        )
        patch.setattr(window, "_session", session)
        window._ensure_patterns_for_export()

    other_id = uuid4()
    other_run = _run(other_id)
    adopted: list[SimulationRun] = []
    session = SimpleNamespace(
        pattern_state=lambda _run_id: PatternAvailability.NOT_LOADED,
        load_run=lambda _run_id: other_run,
        adopt_loaded_run=adopted.append,
    )
    before_last_result = window._last_result
    with monkeypatch.context() as patch:
        patch.setattr(
            window,
            "_pattern_target_for_current_design",
            lambda: (other_id, other_run.id),
        )
        patch.setattr(window, "_session", session)
        patch.setattr(window, "_simulation_results", {})
        window._ensure_patterns_for_export()
        assert window._simulation_results[other_id] is other_run.result
        assert adopted == [other_run]
    assert window._last_result is before_last_result


def test_undo_redo_history_guards_and_exception_paths(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    window._undo_stack.clear()
    window._undo_project()
    window._redo_project()

    assert window._project is not None
    window._form._length.setValue(21.0)
    window.apply_design()
    window._undo_stack.undo()
    assert window._undo_stack.canRedo() is True

    with monkeypatch.context() as patch:
        patch.setattr(window, "_simulating", True)
        window._undo_project()
        window._redo_project()

    index = window._undo_stack.index()
    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(
            QMessageBox,
            "question",
            lambda *_args, **_kwargs: QMessageBox.StandardButton.No,
        )
        window._redo_project()
        assert window._undo_stack.index() == index

        patch.setattr(
            QMessageBox,
            "question",
            lambda *_args, **_kwargs: QMessageBox.StandardButton.Yes,
        )
        window._redo_project()
        assert window._undo_stack.index() == index + 1

    class BrokenStack:
        def canRedo(self) -> bool:
            raise RuntimeError("deleted")

        def undoText(self) -> str:
            raise RuntimeError("deleted")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_undo_stack", BrokenStack())
        assert window._redo_stack_can_redo() is False
        window._refresh_history_actions()

    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        assert window._current_run_ids() == frozenset()

    snapshot = window._history_snapshot()
    for attr, value in (("_history_depth", 1), ("_history_restoring", True)):
        with monkeypatch.context() as patch:
            patch.setattr(window, attr, value)
            window._record_history("history.apply_design", snapshot, snapshot)
    window._dirty = False
