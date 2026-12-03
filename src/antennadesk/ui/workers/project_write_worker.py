# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Write a prepared project and reopen it without blocking the GUI."""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import QObject, Signal, Slot

from ...application.ports.project_repository import ProjectRepository
from ...application.project_payload import PreparedProject
from ...application.use_cases.save_project import SaveProject
from ...application.use_cases.write_project import ProjectWriteResult


class ProjectWriteWorker(QObject):
    progress = Signal(str, int, int)
    finished = Signal(object)
    failed = Signal(object)

    def __init__(
        self,
        save_project: SaveProject,
        path: Path,
        prepared: PreparedProject,
        repository: ProjectRepository,
        parent: QObject | None = None,
    ) -> None:
        super().__init__(parent)
        self._save_project = save_project
        self._path = path
        self._prepared = prepared
        self._repository = repository

    @Slot()
    def run(self) -> None:
        try:
            self.progress.emit("status.writing", 0, 0)
            self._save_project.write(self._path, self._prepared)
            self.progress.emit("status.reopening", 0, 0)
            try:
                session = self._repository.open_session(self._path)
                reopen_error = None
            except Exception as exc:
                session = None
                reopen_error = exc
        except Exception as exc:
            self.failed.emit(exc)
            return
        self.finished.emit(
            ProjectWriteResult(
                path=self._path,
                session=session,
                reopen_error=reopen_error,
                compressed_bytes=self._prepared.compressed_bytes,
                expanded_bytes=self._prepared.expanded_bytes,
            )
        )
