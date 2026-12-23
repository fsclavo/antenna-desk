# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Project opening, read callbacks, and lazy design-load workflow."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING
from uuid import UUID

from PySide6.QtWidgets import QMessageBox

from ..application.use_cases.read_project import (
    ProjectDesignReadRequest,
    ProjectDesignReadResult,
    ProjectReadError,
    ProjectReadResult,
    ReadProjectDesign,
)
from .workers.project_read_worker import ProjectDesignReadWorker

if TYPE_CHECKING:
    from .main_window import MainWindow


def _open_project_path(
    window: MainWindow,
    path: Path,
    *,
    show_error: bool = True,
) -> bool:
    try:
        window._project_io.read_project(
            path,
            on_loaded=window._bind_project_read,
        )
    except ProjectReadError as exc:
        if (
            show_error
            and exc.session_loaded
            and window._offer_design_only_open(
                path,
                str(exc.cause),
            )
        ):
            return True
        if show_error:
            window._show_error(window._translator.t("error.open", message=str(exc.cause)))
        return False
    except Exception as exc:
        if show_error:
            window._show_error(window._translator.t("error.open", message=str(exc)))
        return False
    window._last_status_key = "status.opened"
    window._update_status_text()
    return True


def _bind_project_read(window: MainWindow, result: ProjectReadResult) -> None:
    if result.design_id is None:
        raise ValueError("project has no designs")
    window._set_project(
        result.project,
        result.design_id,
        path=result.path,
        dirty=False,
        session=result.session,
        read_result=result,
    )


def _start_design_read(window: MainWindow, design_id: UUID) -> None:
    if window._session is None or window._project is None:
        return
    window._design_read_generation += 1
    window._design_read_design_id = design_id
    if window._design_read_runner.is_running:
        window._design_read_pending = design_id
        window._design_read_runner.cancel()
        return
    worker = ProjectDesignReadWorker(
        ReadProjectDesign(),
        ProjectDesignReadRequest(
            session=window._session,
            design_id=design_id,
            in_memory_runs=window._project.simulation_runs,
        ),
    )
    window._design_read_active_generation = window._design_read_generation
    window._design_read_runner.start(worker)


def _on_design_read_succeeded(window: MainWindow, result: object) -> None:
    if window._design_read_active_generation != window._design_read_generation:
        return
    if not isinstance(result, ProjectDesignReadResult):
        return
    design_id = result.design_id
    if result.band_analysis is not None and result.band_analysis.bands:
        window._band_analysis_results[design_id] = result.band_analysis
        window._remember_band_plan(result.band_analysis)
    elif result.run is not None:
        window._simulation_results[design_id] = result.run.result
    if window._design_id != design_id:
        return
    window._skip_lazy_result_load = design_id
    window._select_design(design_id)
    window._last_status_key = "status.ready"
    window._update_status_text()


def _on_design_read_failed(window: MainWindow, error: object) -> None:
    if window._design_read_active_generation != window._design_read_generation:
        return
    window._show_error(window._translator.t("error.open", message=str(error)))


def _on_design_read_finished(window: MainWindow) -> None:
    if window._design_read_pending is None:
        return
    pending = window._design_read_pending
    window._design_read_pending = None
    window._start_design_read(pending)


def _offer_design_only_open(window: MainWindow, path: Path, message: str) -> bool:
    answer = QMessageBox.question(
        window,
        window._translator.t("app.title"),
        window._translator.t("dialog.open_design_only", message=message),
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        QMessageBox.StandardButton.No,
    )
    if answer != QMessageBox.StandardButton.Yes:
        return False
    try:
        window._project_io.read_project(
            path,
            design_only=True,
            on_loaded=window._bind_project_read,
        )
    except Exception as exc:
        window._show_error(window._translator.t("error.open", message=str(exc)))
        return False
    window._last_status_key = "status.opened_design_only"
    window._update_status_text()
    return True


def open_project(window: MainWindow) -> None:
    if not window._maybe_save_changes():
        return
    start = window._current_path.parent if window._current_path is not None else Path.home()
    path = window._project_io.choose_open_path(start)
    if path is not None:
        window._open_project_path(path)
