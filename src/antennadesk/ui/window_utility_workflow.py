# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Language, font, units, panel-width, dirty-form, and history-compaction utilities."""

from __future__ import annotations

from dataclasses import replace
from typing import TYPE_CHECKING

from PySide6.QtWidgets import QMessageBox

from ..domain.common.time import utc_now
from .i18n import Language
from .preferences import FontSize, LanguagePreference
from .units import DisplayUnits, UnitSystem

if TYPE_CHECKING:
    from .main_window import MainWindow


def compact_simulation_history(window: MainWindow) -> None:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    if not window._has_compactable_history():
        return
    if window._session is not None:
        count = window._session.run_count()
        keep = window._session.retained_run_count()
    else:
        count = len(window._project.simulation_runs)
        keep = window._project.retained_simulation_run_count()
    answer = QMessageBox.question(
        window,
        window._translator.t("app.title"),
        window._translator.t(
            "dialog.compact_history",
            count=count,
            keep=keep,
        ),
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        QMessageBox.StandardButton.No,
    )
    if answer != QMessageBox.StandardButton.Yes:
        return
    if window._session is not None:
        window._project = replace(window._project, updated_at=utc_now())
        window._retained_only_on_save = True
    else:
        window._project = window._project.with_latest_simulation_runs_only(updated_at=utc_now())
    window._mark_project_dirty(design=False)
    window._last_status_key = "status.compacted"
    window._update_title()
    window._update_actions()
    window._update_status_text()


def _preferred_form_panel_width(window: MainWindow) -> int:
    widest = max(panel.form.minimumSizeHint().width() for panel in window._form_panels)
    # Font metrics differ across platforms. Let the panel grow to the
    # widest form instead of clipping large-font layouts; each form still
    # lives in a QScrollArea for narrow windows.
    return max(380, widest + 24)


def _update_form_panel_widths(window: MainWindow) -> None:
    for panel in window._form_panels:
        needed = panel.form.minimumSizeHint().width() + 24
        panel.scroll.setMinimumWidth(340)
        panel.scroll.setMaximumWidth(max(panel.base_max_width, needed))
    design_panel = getattr(window, "_design_panel", None)
    if design_panel is not None:
        required = window._preferred_form_panel_width()
        design_panel.setMinimumWidth(required)
        splitter = getattr(window, "_main_splitter", None)
        if splitter is not None:
            sizes = splitter.sizes()
            total = sum(sizes)
            if len(sizes) == 2 and total > required and sizes[0] < required:
                splitter.setSizes([required, total - required])


def _set_language(
    window: MainWindow,
    language: Language,
) -> None:
    window._language_preference = LanguagePreference(language.value)
    window._translator.set_language(language)
    window.retranslate()
    window._update_form_panel_widths()
    window._save_preferences()


def _set_font_size(
    window: MainWindow,
    size: FontSize,
) -> None:
    window._font_size_controller.apply(size)
    window._update_form_panel_widths()
    window._save_preferences()


def _apply_unit_system_to_forms(
    window: MainWindow,
    unit_system: UnitSystem,
) -> None:
    for panel in window._form_panels:
        panel.binding.form.set_unit_system(unit_system)
    window._geometry.set_unit_system(unit_system)
    window._geometry.set_display_units(DisplayUnits(unit_system, window._length_policy))
    window._results.set_display_units(DisplayUnits(unit_system, window._length_policy))
    window._refresh_installation_summary()


def _set_unit_system(
    window: MainWindow,
    unit_system: UnitSystem,
) -> None:
    window._unit_system = unit_system
    window._apply_unit_system_to_forms(unit_system)
    window._update_form_panel_widths()
    window._save_preferences()


def _on_form_changed(window: MainWindow) -> None:
    if window._project is None or window._simulating:
        return
    window._form_dirty = True
    window._mark_project_dirty()
    window._update_title()
    window._update_actions()
    window._refresh_auto_sweep_display()


def _project_name_changed(
    window: MainWindow,
    _text: str,
) -> None:
    if window._project_name_updating or window._project is None:
        return
    window._mark_project_dirty()
    window._update_title()
    window._update_actions()
