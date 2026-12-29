# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error, cancel, and unchanged paths for preference and solver workflows."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace

import pytest
from main_window_support import FakeSolver
from PySide6.QtWidgets import QDialog, QFileDialog

from antennadesk.ui import main_window as main_window_module
from antennadesk.ui import preferences_workflow
from antennadesk.ui.main_window import MainWindow
from antennadesk.ui.preferences import SolverPreference


def test_invalidate_results_without_optional_ui_attributes() -> None:
    reviewed = {"design-id"}
    state = SimpleNamespace(
        _simulation_results={"design-id": object()},
        _band_analysis_results={"design-id": object()},
        _selected_band_ids={"design-id": "40m"},
        _last_result=object(),
        _pending_pattern_diagnostic=object(),
        _workflow_reviewed_swr=reviewed,
        _comparison_basis=object(),
        _comparison_height_mapping={"design-id": (True, ())},
        _comparison_dialog=object(),
        _last_status_key="status.ready",
    )

    preferences_workflow._invalidate_results_for_solver_change(state)  # type: ignore[arg-type]

    assert state._simulation_results == {}
    assert state._band_analysis_results == {}
    assert state._selected_band_ids == {}
    assert state._last_result is None
    assert state._pending_pattern_diagnostic is None
    assert state._workflow_reviewed_swr == set()
    assert state._comparison_basis is None
    assert state._comparison_height_mapping == {}
    assert state._last_status_key == "status.solver_changed_results_cleared"


def test_set_solver_preference_provider_none_error_close_and_unchanged(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    closed: list[bool] = []
    monkeypatch.setattr(window, "_show_error", errors.append)

    class ClosableSolver(FakeSolver):
        def close(self) -> None:
            closed.append(True)

    old = ClosableSolver()
    monkeypatch.setattr(window, "_solver", old)
    monkeypatch.setattr(window, "_solver_provider", None)
    window._set_solver_preference(SolverPreference.NEC2C)
    assert window._solver is None
    assert closed == [True]
    assert errors == []

    def fail_provider(preference: SolverPreference) -> object:
        del preference
        raise RuntimeError("provider failed")

    monkeypatch.setattr(window, "_solver_provider", fail_provider)
    window._set_solver_preference(SolverPreference.MOMWIRE)
    assert errors == [
        window._translator.t("error.solver_start", message="provider failed"),
    ]

    same = FakeSolver()
    sentinel = object()
    monkeypatch.setattr(window, "_solver", same)
    monkeypatch.setattr(window, "_solver_provider", lambda preference: same)
    monkeypatch.setattr(window, "_last_result", sentinel)
    window._set_solver_preference(SolverPreference.NEC2C)
    assert window._solver is same
    assert window._last_result is sentinel
    assert window._solver_preference is SolverPreference.NEC2C


def test_update_solver_status_handles_version_error(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class BrokenSolver(FakeSolver):
        def version(self) -> object:
            raise RuntimeError("version unavailable")

    monkeypatch.setattr(window, "_solver", BrokenSolver())
    window._update_solver_status()

    assert window._solver_label.text() == window._translator.t("status.no_solver")
    assert window._solver_label.toolTip() == window._translator.t("status.solver_missing")


def test_locate_solver_cancel_missing_factory_close_and_unchanged(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    monkeypatch.setattr(
        QFileDialog,
        "getOpenFileName",
        lambda *args, **kwargs: ("", ""),
    )
    window.locate_solver()
    assert errors == []

    fake_path = tmp_path / "fake-nec2c"
    monkeypatch.setattr(
        QFileDialog,
        "getOpenFileName",
        lambda *args, **kwargs: (str(fake_path), ""),
    )
    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver_factory", None)
        window.locate_solver()
    assert "solver factory is not configured" in errors[-1]

    closed: list[bool] = []

    class ClosableSolver(FakeSolver):
        def close(self) -> None:
            closed.append(True)

    replacement = FakeSolver()
    monkeypatch.setattr(window, "_solver", ClosableSolver())
    monkeypatch.setattr(window, "_solver_factory", lambda path: replacement)
    window.locate_solver()
    assert window._solver is replacement
    assert closed == [True]

    same = FakeSolver()
    sentinel = object()
    monkeypatch.setattr(window, "_solver", same)
    monkeypatch.setattr(window, "_solver_factory", lambda path: same)
    monkeypatch.setattr(window, "_simulation_results", {"design": sentinel})
    window.locate_solver()
    assert window._solver is same
    assert window._simulation_results == {"design": sentinel}

    monkeypatch.setattr(window, "_solver", None)
    monkeypatch.setattr(window, "_solver_factory", lambda path: replacement)
    window.locate_solver()
    assert window._solver is replacement
    window._dirty = False


def test_show_preferences_rejected_does_not_apply(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    applied: list[object] = []

    class RejectDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(main_window_module, "PreferencesDialog", RejectDialog)
    monkeypatch.setattr(window, "_apply_preferences", applied.append)
    window.show_preferences()
    assert applied == []


def test_apply_preferences_geometry_visibility_and_height_branches(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    current = window._current_preferences()
    visibility_calls: list[dict[str, object]] = []
    restore_calls: list[bool] = []

    def record_visibility(visible: bool, **kwargs: object) -> None:
        visibility_calls.append({"visible": visible, **kwargs})

    monkeypatch.setattr(window, "_apply_geometry_panel_visibility", record_visibility)
    monkeypatch.setattr(
        window,
        "_restore_geometry_panel_height",
        lambda: restore_calls.append(True),
    )

    desired_visibility = replace(
        current,
        geometry_panel_visible=not current.geometry_panel_visible,
    )
    window._apply_preferences(desired_visibility)
    assert visibility_calls
    assert visibility_calls[0]["visible"] is (desired_visibility.geometry_panel_visible)
    assert restore_calls == []

    with monkeypatch.context() as patch:
        patch.setattr(window, "_geometry_panel_height", 300)
        patch.setattr(window, "_geometry_panel_visible", True)
        desired_height = replace(
            window._current_preferences(),
            geometry_panel_visible=True,
            geometry_panel_height=350,
        )
        window._apply_preferences(desired_height)
    assert restore_calls == [True]
    window._dirty = False


def test_apply_preferences_autosave_enabled_and_disabled(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    current = window._current_preferences()
    enabled_calls: list[tuple[tuple[object, ...], dict[str, object]]] = []
    stopped: list[bool] = []
    cleared: list[bool] = []
    controller = SimpleNamespace(
        set_enabled=lambda *args, **kwargs: enabled_calls.append((args, kwargs)),
        stop=lambda: stopped.append(True),
        clear=lambda: cleared.append(True),
        close=lambda: None,
    )
    monkeypatch.setattr(window, "_recovery_controller", controller)
    monkeypatch.setattr(window, "_design_dirty", True)
    monkeypatch.setattr(window, "_autosave_pending", False)
    window._apply_preferences(replace(current, autosave_enabled=True))
    assert window._autosave_pending is True
    assert enabled_calls == [((True,), {"pending": True})]

    stopped.clear()
    cleared.clear()
    monkeypatch.setattr(window, "_autosave_pending", True)
    window._apply_preferences(replace(current, autosave_enabled=False))
    assert stopped == [True]
    assert cleared == [True]
    assert window._autosave_pending is False
    assert window._dirty is False
