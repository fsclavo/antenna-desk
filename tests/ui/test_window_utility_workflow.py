# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guard and edge paths for window utility workflows."""

from __future__ import annotations

from types import SimpleNamespace

import pytest
from PySide6.QtWidgets import QMessageBox

from antennadesk.ui import window_utility_workflow
from antennadesk.ui.main_window import MainWindow


def test_compact_history_no_project_not_compactable_and_cancel(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.compact_simulation_history()
    assert errors == ["No project is open."]

    monkeypatch.setattr(window, "_has_compactable_history", lambda: False)
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: pytest.fail("question should not be shown"),
    )
    window.compact_simulation_history()
    assert errors == ["No project is open."]

    monkeypatch.setattr(window, "_has_compactable_history", lambda: True)
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.No,
    )
    window.compact_simulation_history()
    assert window._dirty is False


def test_update_form_panel_widths_expands_splitter() -> None:
    splitter_sizes: list[list[int]] = []
    minimum_widths: list[int] = []
    fake = SimpleNamespace(
        _form_panels=(),
        _design_panel=SimpleNamespace(setMinimumWidth=minimum_widths.append),
        _preferred_form_panel_width=lambda: 500,
        _main_splitter=SimpleNamespace(
            sizes=lambda: [300, 800],
            setSizes=splitter_sizes.append,
        ),
    )
    window_utility_workflow._update_form_panel_widths(fake)
    assert minimum_widths == [500]
    assert splitter_sizes == [[500, 600]]


def test_form_changed_ignores_missing_project() -> None:
    fake = SimpleNamespace(_project=None, _simulating=False)
    window_utility_workflow._on_form_changed(fake)


def test_project_name_changed_guards_and_flow(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(window, "_dirty", False)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project_name_updating", True)
        window._project_name_changed("ignored")
    assert window._dirty is False

    window._project_name_changed("New project name")
    assert window._dirty is True
    window._dirty = False
