# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Autosave timers, recovery storage, and the startup recovery prompt."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QMessageBox, QWidget

from ..domain.projects.project import Project
from .i18n import Translator
from .recovery import AutosaveRecovery, RecoverySnapshot, RecoveryTooLargeError
from .workers.recovery_write_worker import RecoveryWriteWorker
from .workers.task_runner import TaskRunner


@dataclass(frozen=True, slots=True)
class _PendingRecovery:
    project: Project
    original_path: Path | None
    dirty: bool
    on_finished: Callable[[bool], None] | None
    generation: int


@dataclass(frozen=True, slots=True)
class RecoveryDecision:
    restore: bool
    path: Path | None


class RecoveryController:
    """Own the autosave cadence and the recovery-file prompts."""

    def __init__(
        self,
        parent: QWidget,
        translator: Translator,
        recovery: Callable[[], AutosaveRecovery | None],
        on_autosave: Callable[[], object],
    ) -> None:
        self._parent = parent
        self._translator = translator
        self._recovery_provider = recovery
        self._enabled = False
        self._timer = QTimer(parent)
        self._timer.setInterval(30_000)
        self._timer.timeout.connect(on_autosave)
        self._debounce = QTimer(parent)
        self._debounce.setSingleShot(True)
        self._debounce.setInterval(2_000)
        self._debounce.timeout.connect(on_autosave)
        self._write_runner = TaskRunner(parent)
        self._write_runner.succeeded.connect(self._on_write_succeeded)
        self._write_runner.failed.connect(self._on_write_failed)
        self._write_runner.finished.connect(self._on_write_finished)
        self._active_write: _PendingRecovery | None = None
        self._pending_write: _PendingRecovery | None = None
        self._last_write_success = False
        self._generation = 0

    def _recovery(self) -> AutosaveRecovery | None:
        return self._recovery_provider()

    @property
    def available(self) -> bool:
        return self._recovery() is not None

    def set_enabled(self, enabled: bool, *, pending: bool = False) -> None:
        self._enabled = enabled and self._recovery() is not None
        if self._enabled:
            self._timer.start()
            if pending:
                self._debounce.start()
        else:
            self.stop()

    def schedule(self) -> None:
        if self._enabled:
            self._debounce.start()

    def stop_debounce(self) -> None:
        self._debounce.stop()

    def stop(self) -> None:
        self._timer.stop()
        self._debounce.stop()

    def clear(self, timeout_ms: int = 5_000) -> bool:
        """Invalidate pending work, quiesce the active write, then clear files."""

        recovery = self._recovery()
        self.stop_debounce()
        self._pending_write = None
        self._generation += 1
        if self._write_runner.is_running:
            self._write_runner.close(timeout_ms)
        self._active_write = None
        self._last_write_success = False
        if recovery is None:
            return False
        try:
            recovery.clear()
        except OSError:
            return False
        return True

    def load(self) -> RecoverySnapshot | None:
        recovery = self._recovery()
        if recovery is None:
            return None
        try:
            return recovery.load()
        except Exception:
            self.clear()
            QMessageBox.warning(
                self._parent,
                self._translator.t("dialog.recovery_title"),
                self._translator.t("dialog.recovery_corrupt"),
            )
            return None

    def save_async(
        self,
        project: Project,
        path: Path | None,
        *,
        dirty: bool = True,
        on_finished: Callable[[bool], None] | None = None,
    ) -> bool:
        """Queue a recovery write, coalescing to the newest pending snapshot."""

        recovery = self._recovery()
        if recovery is None:
            return False
        request = _PendingRecovery(project, path, dirty, on_finished, self._generation)
        if self._write_runner.is_running:
            self._pending_write = request
            return True
        self._start_write(recovery, request)
        return True

    def _start_write(self, recovery: AutosaveRecovery, request: _PendingRecovery) -> None:
        self._active_write = request
        self._last_write_success = False
        expected_epoch = recovery.epoch if isinstance(recovery, AutosaveRecovery) else None
        worker = RecoveryWriteWorker(
            recovery,
            request.project,
            request.original_path,
            request.dirty,
            expected_epoch=expected_epoch,
        )
        self._write_runner.start(worker)

    def _on_write_succeeded(self, value: object) -> None:
        self._last_write_success = bool(value)

    def _on_write_failed(self, error: object) -> None:
        del error
        self._last_write_success = False

    def _on_write_finished(self) -> None:
        active = self._active_write
        self._active_write = None
        if (
            active is not None
            and active.generation == self._generation
            and active.on_finished is not None
        ):
            active.on_finished(self._last_write_success)
        pending = self._pending_write
        self._pending_write = None
        recovery = self._recovery()
        if pending is not None and pending.generation == self._generation and recovery is not None:
            self._start_write(recovery, pending)

    def close(self, timeout_ms: int = 5_000) -> None:
        """Stop timers, invalidate callbacks, and bound the active write."""

        self.stop()
        self._pending_write = None
        self._generation += 1
        self._write_runner.cancel()
        self._write_runner.close(timeout_ms)
        self._active_write = None

    def save(self, project: Project, path: Path | None) -> bool:
        recovery = self._recovery()
        if recovery is None:
            return False
        try:
            recovery.save(project, original_path=path, dirty=True)
        except RecoveryTooLargeError:
            return False
        except Exception:
            return False
        return True

    def offer(self, snapshot: RecoverySnapshot) -> RecoveryDecision:
        if not snapshot.project.designs:
            self.clear()
            return RecoveryDecision(restore=False, path=None)
        path = snapshot.original_path
        if path is not None and not path.is_file():
            path = None
        name = path.name if path is not None else self._translator.t("recovery.untitled")
        answer = QMessageBox.question(
            self._parent,
            self._translator.t("dialog.recovery_title"),
            self._translator.t("dialog.recovery_message", name=name),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.Yes,
        )
        self.clear()
        return RecoveryDecision(
            restore=answer == QMessageBox.StandardButton.Yes,
            path=path,
        )
