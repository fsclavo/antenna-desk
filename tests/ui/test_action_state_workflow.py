# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guard and dispatch paths for action-state and workflow UI helpers."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from antennadesk.ui import action_state_workflow
from antennadesk.ui.main_window import MainWindow
from antennadesk.ui.workflow import NextStepKind, WorkflowMode


class _FakeAction:
    def __init__(self) -> None:
        self.checked: list[bool] = []
        self.blocked: list[bool] = []

    def blockSignals(self, value: bool) -> None:
        self.blocked.append(value)

    def setChecked(self, value: bool) -> None:
        self.checked.append(value)


def test_update_workflow_ui_returns_without_panel() -> None:
    action_state_workflow._update_workflow_ui(SimpleNamespace(_workflow_panel=None))


def test_sync_workflow_controls_handles_missing_combo_and_missing_index() -> None:
    action = _FakeAction()
    fake = SimpleNamespace(
        _workflow_combo=None,
        _workflow_mode=WorkflowMode.GUIDED,
        _workflow_actions={WorkflowMode.GUIDED: action, WorkflowMode.ADVANCED: action},
    )
    action_state_workflow._sync_workflow_controls(fake)
    assert action.checked == [True, False]

    calls: list[tuple[str, object]] = []
    combo = SimpleNamespace(
        blockSignals=lambda value: calls.append(("block", value)),
        findData=lambda _value: -1,
        setCurrentIndex=lambda index: calls.append(("set", index)),
    )
    fake_missing = SimpleNamespace(
        _workflow_combo=combo,
        _workflow_mode=WorkflowMode.STANDARD,
        _workflow_actions={},
    )
    action_state_workflow._sync_workflow_controls(fake_missing)
    assert ("set", 0) not in calls


def test_workflow_combo_changed_guards_and_dispatch() -> None:
    modes: list[WorkflowMode] = []
    state: dict[str, object] = {"value": None}
    combo = SimpleNamespace(currentData=lambda: state["value"])
    fake = SimpleNamespace(
        _workflow_combo=combo,
        _set_workflow_mode=modes.append,
    )

    action_state_workflow._on_workflow_combo_changed(fake, 0)
    assert modes == []

    state["value"] = "not-a-mode"
    action_state_workflow._on_workflow_combo_changed(fake, 0)
    assert modes == []

    state["value"] = WorkflowMode.ADVANCED.value
    action_state_workflow._on_workflow_combo_changed(fake, 0)
    assert modes == [WorkflowMode.ADVANCED]


def test_next_step_review_paths_without_design_id(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[str] = []
    window._workflow_reviewed_swr.clear()
    window._workflow_measurement_compared.clear()
    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", None)
        patch.setattr(
            window._results,
            "show_impedance",
            lambda: calls.append("impedance"),
        )
        patch.setattr(
            window._results,
            "show_measurements",
            lambda: calls.append("measurements"),
        )
        patch.setattr(
            window,
            "_update_workflow_ui",
            lambda: calls.append("update"),
        )
        window._on_next_step_action(NextStepKind.REVIEW_SWR)
        window._on_next_step_action(NextStepKind.COMPARE_MEASUREMENT)
    assert calls == ["impedance", "update", "measurements", "update"]
    assert window._workflow_reviewed_swr == set()
    assert window._workflow_measurement_compared == set()
    window._dirty = False


def test_results_tab_changed_guards_and_marks(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._design_id is not None
    design_id = window._design_id
    updates: list[bool] = []
    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", None)
        patch.setattr(
            window,
            "_update_workflow_ui",
            lambda: updates.append(True),
        )
        window._on_results_tab_changed("pattern")
    assert updates == []

    calls: list[str] = []
    with monkeypatch.context() as patch:
        patch.setattr(
            window,
            "_ensure_patterns_for_current_result",
            lambda: calls.append("pattern"),
        )
        patch.setattr(
            window,
            "_update_workflow_ui",
            lambda: calls.append("update"),
        )
        window._workflow_reviewed_swr.discard(design_id)
        window._workflow_measurement_compared.discard(design_id)
        window._on_results_tab_changed("pattern")
        window._on_results_tab_changed("impedance")
        window._on_results_tab_changed("measurements")
        window._on_results_tab_changed("other")
    assert calls == ["pattern", "update", "update", "update", "update"]
    assert design_id in window._workflow_reviewed_swr
    assert design_id in window._workflow_measurement_compared
    window._dirty = False
