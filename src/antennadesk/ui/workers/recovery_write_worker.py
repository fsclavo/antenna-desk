# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Write one recovery snapshot without blocking the GUI."""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import QObject, Signal, Slot

from ...domain.projects.project import Project
from ..recovery import AutosaveRecovery


class RecoveryWriteWorker(QObject):
    finished = Signal(bool)
    failed = Signal(object)

    def __init__(
        self,
        recovery: AutosaveRecovery,
        project: Project,
        original_path: Path | None,
        dirty: bool,
        parent: QObject | None = None,
        *,
        expected_epoch: int | None = None,
    ) -> None:
        super().__init__(parent)
        self._recovery = recovery
        self._project = project
        self._original_path = original_path
        self._dirty = dirty
        self._expected_epoch = expected_epoch

    @Slot()
    def run(self) -> None:
        try:
            if self._expected_epoch is not None:
                self._recovery.save(
                    self._project,
                    original_path=self._original_path,
                    dirty=self._dirty,
                    expected_epoch=self._expected_epoch,
                )
            else:
                self._recovery.save(
                    self._project,
                    original_path=self._original_path,
                    dirty=self._dirty,
                )
        except Exception as exc:
            self.failed.emit(exc)
            return
        self.finished.emit(True)
