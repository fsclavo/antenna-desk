# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Action binding and workflow combo wrapper checks."""

from __future__ import annotations

from dataclasses import fields

from antennadesk.ui.main_window import MainWindow
from antennadesk.ui.main_window_actions import bind_main_window_actions


def test_bind_main_window_actions_attaches_every_field(window: MainWindow) -> None:
    actions = bind_main_window_actions(window)
    for action_field in fields(actions):
        assert getattr(window, f"_{action_field.name}") is getattr(
            actions,
            action_field.name,
        )


def test_workflow_combo_changed_wrapper_delegates(window: MainWindow) -> None:
    mode = window._workflow_mode
    window._on_workflow_combo_changed(window._workflow_combo.currentIndex())
    assert window._workflow_mode is mode
