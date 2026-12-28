# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""VNA, NEC-2, and MMANA import workflows."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from pathlib import Path
from typing import TYPE_CHECKING

from PySide6.QtWidgets import QMessageBox

from .import_actions import ImportedProject, MeasurementImportResult

if TYPE_CHECKING:
    from .main_window import MainWindow


def import_vna_data(
    window: MainWindow,
    *,
    choose_paths: Callable[..., tuple[Path, ...] | None],
) -> None:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    paths = choose_paths(window, window._translator)
    if paths:
        window.import_vna_paths(paths)


def import_vna_paths(
    window: MainWindow,
    paths: Sequence[Path],
    *,
    import_service: Callable[..., MeasurementImportResult | None],
) -> None:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    result = import_service(
        parent=window,
        translator=window._translator,
        project=window._project,
        paths=paths,
        mappings=window._vna_column_mappings,
        show_error=window._show_error,
    )
    if result is None:
        return
    window._project = result.project
    if window._design_id is not None:
        window._workflow_measurement_compared.discard(window._design_id)
    window._mark_project_dirty()
    window._refresh_measurements()
    window._tabs_select_measurements()
    window._last_status_key = "status.vna_imported"
    window._update_title()
    window._update_actions()
    window._update_status_text()
    if result.warnings:
        QMessageBox.warning(
            window,
            window._translator.t("dialog.vna_title"),
            window._translator.t(
                "dialog.vna_warnings",
                count=len(result.warnings),
                details="\n".join(result.warnings[:12]),
            ),
        )


def import_nec_deck(
    window: MainWindow,
    *,
    import_service: Callable[..., ImportedProject | None],
) -> None:
    if not window._maybe_save_changes():
        return
    try:
        imported = import_service(window, window._translator)
    except Exception as exc:
        window._show_error(window._translator.t("error.import_nec", message=str(exc)))
        return
    if imported is None:
        return
    window._set_project(
        imported.project,
        imported.project.designs[0].id,
        path=None,
        dirty=True,
    )
    if imported.warnings:
        QMessageBox.warning(
            window,
            window._translator.t("dialog.nec_title"),
            window._translator.t(
                "dialog.nec_warnings",
                count=len(imported.warnings),
                details="\n".join(imported.warnings[:12]),
            ),
        )


def import_mmana_file(
    window: MainWindow,
    *,
    import_service: Callable[..., ImportedProject | None],
) -> None:
    if not window._maybe_save_changes():
        return
    try:
        imported = import_service(window, window._translator)
    except Exception as exc:
        window._show_error(window._translator.t("error.import_mmana", message=str(exc)))
        return
    if imported is None:
        return
    window._set_project(
        imported.project,
        imported.project.designs[0].id,
        path=None,
        dirty=True,
    )
    if imported.warnings:
        QMessageBox.warning(
            window,
            window._translator.t("dialog.mmana_title"),
            window._translator.t(
                "dialog.mmana_warnings",
                count=len(imported.warnings),
                details="\n".join(imported.warnings[:12]),
            ),
        )
