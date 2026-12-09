# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Load one run's far-field patterns off the GUI thread."""

from __future__ import annotations

from uuid import UUID

from PySide6.QtCore import QObject, Signal, Slot

from ...application.project_session import ProjectRunStore


class PatternLoadWorker(QObject):
    """Read a run with its patterns through the session's run store."""

    finished = Signal(object)
    failed = Signal(object)

    def __init__(
        self,
        store: ProjectRunStore,
        run_id: UUID,
        parent: QObject | None = None,
    ) -> None:
        super().__init__(parent)
        self._store = store
        self._run_id = run_id

    @Slot()
    def run(self) -> None:
        try:
            run = self._store.load_run(self._run_id)
        except Exception as exc:
            self.failed.emit(exc)
            return
        self.finished.emit(run)
