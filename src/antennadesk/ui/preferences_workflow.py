# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Solver location/switching and ui-preferences workflows."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from PySide6.QtWidgets import QDialog, QFileDialog

from ..application.ports.antenna_solver import AntennaSolver
from ..domain.simulation.solver import SolverMetadata
from .dialogs.preferences_dialog import PreferencesDialog
from .preferences import (
    SolverPreference,
    UiPreferences,
    clamp_geometry_panel_height,
    resolve_language,
)

if TYPE_CHECKING:
    from .main_window import MainWindow


def _invalidate_results_for_solver_change(window: MainWindow) -> None:
    window._simulation_results = {}
    window._band_analysis_results = {}
    window._selected_band_ids = {}
    window._last_result = None
    window._pending_pattern_diagnostic = None
    window._workflow_reviewed_swr.clear()
    window._comparison_basis = None
    window._comparison_height_mapping = {}
    if hasattr(window, "_results"):
        window._results.set_band_analysis(None)
        window._results.set_result(None)
    dialog = window._comparison_dialog
    if dialog is not None:
        set_results = getattr(dialog, "set_results", None)
        if callable(set_results):
            set_results({})
    window._last_status_key = "status.solver_changed_results_cleared"
    if hasattr(window, "_status_label"):
        window._update_status_text()


def _set_solver_preference(
    window: MainWindow,
    preference: SolverPreference,
) -> None:
    previous = window._solver
    previous_metadata = window._solver_metadata(previous)
    new_solver: AntennaSolver | None = None
    new_metadata: SolverMetadata | None = None
    if window._solver_provider is not None:
        try:
            new_solver = window._solver_provider(preference)
            if new_solver is not None:
                new_metadata = new_solver.version()
        except Exception as exc:
            window._show_error(window._translator.t("error.solver_start", message=str(exc)))
            new_solver = None
            new_metadata = None
    previous_identity = previous_metadata.identity if previous_metadata is not None else None
    new_identity = new_metadata.identity if new_metadata is not None else None
    solver_changed = previous is not new_solver or previous_identity != new_identity
    if previous is not None and previous is not new_solver:
        close = getattr(previous, "close", None)
        if callable(close):
            close()
    window._solver = new_solver
    window._solver_preference = preference
    if solver_changed:
        window._invalidate_results_for_solver_change()
    window._update_solver_status()
    window._update_actions()


def _update_solver_status(window: MainWindow) -> None:
    if window._solver is None:
        window._solver_label.setText(window._translator.t("status.no_solver"))
        window._solver_label.setToolTip(window._translator.t("status.solver_missing"))
        return
    try:
        metadata = window._solver.version()
    except Exception:
        window._solver_label.setText(window._translator.t("status.no_solver"))
        window._solver_label.setToolTip(window._translator.t("status.solver_missing"))
        return
    window._solver_label.setText(
        window._translator.t("status.solver", solver=metadata.display_name)
    )
    window._solver_label.setToolTip(metadata.executable or "")


def locate_solver(window: MainWindow) -> None:
    filename, _ = QFileDialog.getOpenFileName(
        window,
        window._translator.t("dialog.solver_title"),
        str(Path.home()),
        window._translator.t("dialog.all_files"),
    )
    if not filename:
        return
    if window._solver_factory is None:
        window._show_error(
            window._translator.t(
                "error.solver_start",
                message="solver factory is not configured",
            )
        )
        return
    try:
        solver = window._solver_factory(Path(filename))
        solver_metadata = solver.version()
    except Exception as exc:
        window._show_error(window._translator.t("error.solver_start", message=str(exc)))
        return
    previous = window._solver
    previous_metadata = window._solver_metadata(previous)
    previous_identity = previous_metadata.identity if previous_metadata is not None else None
    solver_changed = previous is not solver or previous_identity != solver_metadata.identity
    if previous is not None and previous is not solver:
        close = getattr(previous, "close", None)
        if callable(close):
            close()
    window._solver = solver
    window._solver_preference = SolverPreference.NEC2C
    if solver_changed:
        window._invalidate_results_for_solver_change()
    window._save_preferences()
    window._update_solver_status()
    window._update_actions()


def _current_preferences(window: MainWindow) -> UiPreferences:
    return UiPreferences(
        font_size=window._font_size_controller.size,
        language=window._language_preference,
        unit_system=window._unit_system,
        length_policy=window._length_policy,
        workflow_mode=window._workflow_mode,
        theme=window._theme_controller.preference,
        report_include_3d=window._report_include_3d,
        report_include_band_3d=window._report_include_band_3d,
        restore_last_project=window._restore_last_project_preference,
        autosave_enabled=window._autosave_enabled,
        solver=window._solver_preference,
        geometry_panel_visible=window._geometry_panel_visible,
        geometry_panel_height=clamp_geometry_panel_height(window._geometry_panel_height),
    )


def _save_preferences(window: MainWindow) -> None:
    window._preferences.save(window._current_preferences())


def show_preferences(
    window: MainWindow,
    *,
    dialog_service: type[PreferencesDialog],
) -> None:
    dialog = dialog_service(
        window._translator,
        window._current_preferences(),
        window,
        momwire_available=window._momwire_available,
    )
    if dialog.exec() == QDialog.DialogCode.Accepted:
        window._apply_preferences(dialog.preferences())


def _apply_preferences(
    window: MainWindow,
    preferences: UiPreferences,
) -> None:
    window._theme_controller.apply(preferences.theme)
    window._language_preference = preferences.language
    window._translator.set_language(resolve_language(preferences.language))
    window._font_size_controller.apply(preferences.font_size)
    window._unit_system = preferences.unit_system
    window._length_policy = preferences.length_policy
    window._workflow_mode = preferences.workflow_mode
    window._report_include_3d = preferences.report_include_3d
    window._report_include_band_3d = preferences.report_include_band_3d
    window._restore_last_project_preference = preferences.restore_last_project
    window._autosave_enabled = preferences.autosave_enabled
    geometry_height = clamp_geometry_panel_height(preferences.geometry_panel_height)
    geometry_height_changed = geometry_height != window._geometry_panel_height
    window._geometry_panel_height = geometry_height
    if preferences.geometry_panel_visible != window._geometry_panel_visible:
        window._apply_geometry_panel_visibility(
            preferences.geometry_panel_visible,
            persist=False,
            restore_height=True,
            capture_height=False,
        )
    elif preferences.geometry_panel_visible and geometry_height_changed:
        window._restore_geometry_panel_height()
    if preferences.solver is not window._solver_preference:
        window._set_solver_preference(preferences.solver)
    if window._autosave_enabled:
        if window._design_dirty:
            window._autosave_pending = True
        window._recovery_controller.set_enabled(True, pending=window._design_dirty)
    else:
        window._recovery_controller.stop()
        window._autosave_pending = False
        window._recovery_controller.clear()
    window._sync_workflow_controls()
    window._apply_workflow_mode()
    window._apply_unit_system_to_forms(preferences.unit_system)
    window.retranslate()
    window._update_form_panel_widths()
    window._save_preferences()
