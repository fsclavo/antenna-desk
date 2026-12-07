# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Project open/save workers, progress dialogs, and file pickers."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from uuid import UUID

from PySide6.QtCore import QObject, Qt
from PySide6.QtWidgets import (
    QFileDialog,
    QProgressDialog,
    QWidget,
)

from ..application.ports.project_repository import ProjectRepository
from ..application.project_payload import PreparedProject
from ..application.project_session import ProjectSession
from ..application.use_cases.read_project import (
    ProjectDesignReadRequest,
    ProjectDesignReadResult,
    ProjectReadRequest,
    ProjectReadResult,
    ReadProject,
    ReadProjectDesign,
)
from ..application.use_cases.save_project import SaveProject
from ..application.use_cases.write_project import ProjectWriteRequest, ProjectWriteResult
from ..domain.projects.project import Project
from ..domain.simulation.run import SimulationRun
from .fonts import scaled_dialog_size
from .i18n import Translator
from .workers.project_read_worker import ProjectDesignReadWorker, ProjectReadWorker
from .workers.project_write_worker import ProjectWriteWorker
from .workers.save_project_worker import SaveProjectWorker
from .workers.task_runner import run_worker_blocking


@dataclass(frozen=True, slots=True)
class ProjectIO:
    """Run project file work off the GUI thread with a modal progress dialog."""

    parent: QWidget
    translator: Translator
    repository: ProjectRepository

    def choose_open_path(self, start: Path) -> Path | None:
        filename, _ = QFileDialog.getOpenFileName(
            self.parent,
            self.translator.t("dialog.open_title"),
            str(start),
            self.translator.t("dialog.project_filter"),
        )
        return Path(filename) if filename else None

    def choose_save_path(self, project_name: str) -> Path | None:
        safe_name = project_name.replace("/", "-").replace("\\", "-")
        filename, _ = QFileDialog.getSaveFileName(
            self.parent,
            self.translator.t("dialog.save_title"),
            str(Path.home() / f"{safe_name}.antennadesk"),
            self.translator.t("dialog.project_filter"),
        )
        if not filename:
            return None
        path = Path(filename)
        if path.suffix.lower() != ".antennadesk":
            path = path.with_suffix(".antennadesk")
        return path

    def read_project(
        self,
        path: Path,
        *,
        design_id: UUID | None = None,
        design_only: bool = False,
        on_loaded: Callable[[ProjectReadResult], None] | None = None,
    ) -> ProjectReadResult:
        """Open a project and hydrate only its initial result.

        The progress dialog stays open through ``on_loaded`` so the caller can
        bind the DTO before the dialog closes. Errors propagate as
        :class:`ProjectReadError` for the caller's design-only decision.
        """

        progress = self._progress_dialog(
            "status.preparing_recovery" if design_only else "status.opening",
            "dialog.open_title",
        )
        worker = ProjectReadWorker(
            ReadProject(self.repository),
            ProjectReadRequest(
                path=path,
                design_id=design_id,
                design_only=design_only,
            ),
        )
        worker.progress.connect(
            lambda phase, completed, total: progress.setLabelText(self.translator.t(phase))
        )
        try:
            value = self._run_worker(worker, "finished")
            if not isinstance(value, ProjectReadResult):
                raise RuntimeError("read worker produced no project result")
            if on_loaded is not None:
                on_loaded(value)
            return value
        finally:
            progress.close()

    def read_design(
        self,
        session: ProjectSession,
        design_id: UUID,
        *,
        in_memory_runs: tuple[SimulationRun, ...] = (),
    ) -> ProjectDesignReadResult:
        """Load one design's winning result without reopening the container."""

        worker = ProjectDesignReadWorker(
            ReadProjectDesign(),
            ProjectDesignReadRequest(
                session=session,
                design_id=design_id,
                in_memory_runs=in_memory_runs,
            ),
        )
        value = self._run_worker(worker, "finished")
        if not isinstance(value, ProjectDesignReadResult):
            raise RuntimeError("design read worker produced no result")
        return value

    def prepare_payload(self, project: Project) -> PreparedProject:
        return self._prepare_worker(SaveProjectWorker(SaveProject(self.repository), project))

    def prepare_session_payload(
        self,
        session: ProjectSession,
        project: Project,
        *,
        retained_only: bool = False,
    ) -> PreparedProject:
        return self._prepare_worker(
            SaveProjectWorker(
                SaveProject(self.repository),
                project,
                session,
                retained_only=retained_only,
            )
        )

    def _prepare_worker(self, worker: SaveProjectWorker) -> PreparedProject:
        progress = self._progress_dialog("status.preparing_save", "dialog.save_title")
        try:
            value = self._run_worker(worker, "prepared")
        finally:
            progress.close()
        if not isinstance(value, PreparedProject):
            raise RuntimeError("save worker produced no payload")
        return value

    def write_project(
        self,
        request: ProjectWriteRequest,
        *,
        confirm: Callable[[PreparedProject], bool] | None = None,
    ) -> ProjectWriteResult | None:
        """Prepare, confirm, write, and reopen one project.

        This coordinator owns the prepared payload and closes it exactly once.
        ``None`` means the confirmation declined the write; nothing was written.
        """

        if request.design_only or request.session is None:
            prepared = self.prepare_payload(request.project)
        else:
            prepared = self.prepare_session_payload(
                request.session,
                request.project,
                retained_only=request.retained_only,
            )
        try:
            if confirm is not None and not confirm(prepared):
                return None
            return self._write_reopen(request.path, prepared)
        finally:
            prepared.close()

    def _write_reopen(self, path: Path, prepared: PreparedProject) -> ProjectWriteResult:
        progress = self._progress_dialog("status.writing", "dialog.save_title")
        worker = ProjectWriteWorker(
            SaveProject(self.repository),
            path,
            prepared,
            self.repository,
        )
        worker.progress.connect(
            lambda phase, completed, total: progress.setLabelText(self.translator.t(phase))
        )
        try:
            value = self._run_worker(worker, "finished")
        finally:
            progress.close()
        if not isinstance(value, ProjectWriteResult):
            raise RuntimeError("write worker produced no result")
        return value

    def run_bundle_worker(self, worker: QObject, text_key: str) -> object:
        progress = self._progress_dialog(text_key, "app.title")
        try:
            return self._run_worker(worker, "finished")
        finally:
            progress.close()

    def _progress_dialog(self, text_key: str, title_key: str) -> QProgressDialog:
        dialog = QProgressDialog(
            self.translator.t(text_key),
            "",
            0,
            0,
            self.parent,
        )
        dialog.setWindowTitle(self.translator.t(title_key))
        dialog.setWindowModality(Qt.WindowModality.WindowModal)
        dialog.setCancelButton(None)
        dialog.setMinimumDuration(250)
        dialog.setMinimumWidth(scaled_dialog_size(460, 240)[0])
        dialog.setAutoClose(False)
        dialog.setAutoReset(False)
        dialog.setValue(0)
        return dialog

    def _run_worker(self, worker: QObject, success_signal: str) -> object:
        return run_worker_blocking(self.parent, worker, success_signal=success_signal)
