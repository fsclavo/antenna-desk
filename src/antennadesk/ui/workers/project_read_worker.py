# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Read a project and hydrate its initial result off the GUI thread."""

from __future__ import annotations

from PySide6.QtCore import QObject, Signal, Slot

from ...application.use_cases.read_project import (
    ProjectReadRequest,
    ReadProject,
)


class ProjectReadWorker(QObject):
    """Run the project read use case in a worker thread."""

    progress = Signal(str, int, int)
    finished = Signal(object)
    failed = Signal(object)

    def __init__(
        self,
        read_project: ReadProject,
        request: ProjectReadRequest,
        parent: QObject | None = None,
    ) -> None:
        super().__init__(parent)
        self._read_project = read_project
        self._request = request

    @Slot()
    def run(self) -> None:
        try:
            result = self._read_project.execute(
                self._request,
                progress=lambda phase: self.progress.emit(phase, 0, 0),
            )
        except Exception as exc:
            self.failed.emit(exc)
            return
        self.finished.emit(result)
