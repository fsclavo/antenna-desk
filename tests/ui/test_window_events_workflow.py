# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Drag/drop, show, and close-event guard paths."""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

import pytest
from PySide6.QtWidgets import QMessageBox

from antennadesk.ui import window_events_workflow
from antennadesk.ui.main_window import MainWindow


class _FakeUrl:
    def __init__(self, path: str, *, local: bool = True) -> None:
        self.path = path
        self.local = local

    def isLocalFile(self) -> bool:
        return self.local

    def toLocalFile(self) -> str:
        return self.path


class _FakeEvent:
    def __init__(self, urls: tuple[_FakeUrl, ...]) -> None:
        self.urls = urls
        self.accepted = False
        self.ignored = False

    def mimeData(self) -> object:
        return SimpleNamespace(urls=lambda: self.urls)

    def acceptProposedAction(self) -> None:
        self.accepted = True

    def ignore(self) -> None:
        self.ignored = True

    def accept(self) -> None:
        self.accepted = True


def test_drag_enter_and_move_accept_only_local_vna_paths(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    valid = _FakeEvent((_FakeUrl(str(tmp_path / "measurement.csv")),))
    window.dragEnterEvent(valid)
    assert valid.accepted is True
    assert valid.ignored is False

    valid_move = _FakeEvent((_FakeUrl(str(tmp_path / "measurement.txt")),))
    window.dragMoveEvent(valid_move)
    assert valid_move.accepted is True

    invalid = _FakeEvent((_FakeUrl(str(tmp_path / "image.png")),))
    window.dragEnterEvent(invalid)
    assert invalid.accepted is False
    assert invalid.ignored is True

    remote = _FakeEvent((_FakeUrl(str(tmp_path / "measurement.csv"), local=False),))
    window.dragMoveEvent(remote)
    assert remote.ignored is True

    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        no_project = _FakeEvent((_FakeUrl(str(tmp_path / "measurement.csv")),))
        window.dragEnterEvent(no_project)
    assert no_project.ignored is True


def test_drop_event_imports_only_local_vna_paths(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    first = tmp_path / "one.csv"
    second = tmp_path / "three.s1p"
    imported: list[list[Path]] = []
    monkeypatch.setattr(window, "import_vna_paths", imported.append)
    event = _FakeEvent(
        (
            _FakeUrl(str(first)),
            _FakeUrl(str(tmp_path / "two.jpg")),
            _FakeUrl(str(second)),
            _FakeUrl(str(tmp_path / "remote.csv"), local=False),
        )
    )
    window.dropEvent(event)
    assert event.accepted is True
    assert imported == [[first, second]]

    ignored = _FakeEvent((_FakeUrl(str(tmp_path / "image.png")),))
    window.dropEvent(ignored)
    assert ignored.accepted is False
    assert ignored.ignored is True
    assert len(imported) == 1


def test_window_shown_applies_layout_once() -> None:
    calls: list[tuple[tuple[object, ...], dict[str, object]]] = []
    fake = SimpleNamespace(
        _geometry_panel_layout_applied=False,
        _geometry_panel_visible=True,
        _apply_geometry_panel_visibility=lambda *args, **kwargs: calls.append((args, kwargs)),
    )
    window_events_workflow._on_window_shown(fake)
    assert fake._geometry_panel_layout_applied is True
    assert calls == [((True,), {"persist": False, "restore_height": True, "capture_height": False})]

    fake._geometry_panel_layout_applied = True
    window_events_workflow._on_window_shown(fake)
    assert len(calls) == 1


def test_close_event_simulating_and_solver_close_paths(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    information: list[tuple[object, ...]] = []
    monkeypatch.setattr(
        QMessageBox,
        "information",
        lambda *args, **kwargs: information.append(args),
    )
    event = _FakeEvent(())
    with monkeypatch.context() as patch:
        patch.setattr(window, "_simulating", True)
        window.closeEvent(event)
    assert event.ignored is True
    assert event.accepted is False
    assert information

    accepted_event = _FakeEvent(())
    calls: list[object] = []
    solver = SimpleNamespace(close=lambda: calls.append("solver_close"))
    runner = SimpleNamespace(close=lambda timeout: calls.append(("runner_close", timeout)))
    controller = SimpleNamespace(
        close=lambda: calls.append("recovery_close"),
        clear=lambda: calls.append("recovery_clear"),
    )
    monkeypatch.setattr(window, "_solver", solver)
    monkeypatch.setattr(window, "_runner", runner)
    monkeypatch.setattr(window, "_maybe_save_changes", lambda: True)
    monkeypatch.setattr(window, "_geometry_panel_visible", True)
    monkeypatch.setattr(
        window,
        "_capture_geometry_panel_height",
        lambda: calls.append("capture"),
    )
    monkeypatch.setattr(window, "_save_preferences", lambda: calls.append("save_prefs"))
    monkeypatch.setattr(
        window,
        "_release_pattern_caches",
        lambda: calls.append("release_caches"),
    )
    monkeypatch.setattr(window, "_recovery_controller", controller)
    monkeypatch.setattr(
        window,
        "_undo_stack",
        SimpleNamespace(clear=lambda: calls.append("undo_clear")),
    )

    window.closeEvent(accepted_event)

    assert accepted_event.accepted is True
    assert accepted_event.ignored is False
    assert calls == [
        ("runner_close", 5_000),
        "solver_close",
        "capture",
        "save_prefs",
        "release_caches",
        "recovery_close",
        "recovery_clear",
        "undo_clear",
    ]
    assert window._solver is solver

    hidden_event = _FakeEvent(())
    calls.clear()
    monkeypatch.setattr(window, "_geometry_panel_visible", False)
    window.closeEvent(hidden_event)
    assert "capture" not in calls

    ignored_event = _FakeEvent(())
    calls.clear()
    monkeypatch.setattr(window, "_maybe_save_changes", lambda: False)
    window.closeEvent(ignored_event)
    assert ignored_event.ignored is True
    assert ignored_event.accepted is False
    assert calls == [("runner_close", 5_000)]
