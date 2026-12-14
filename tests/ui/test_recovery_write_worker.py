# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Recovery worker success, epoch, and failure signal paths."""

from __future__ import annotations

from pathlib import Path

from pytestqt.qtbot import QtBot

from antennadesk.domain.projects.project import Project
from antennadesk.ui.workers.recovery_write_worker import RecoveryWriteWorker


class _FakeRecovery:
    def __init__(self, error: BaseException | None = None) -> None:
        self.calls: list[tuple[Project, Path | None, bool, int | None]] = []
        self._error = error

    def save(
        self,
        project: Project,
        *,
        original_path: Path | None,
        dirty: bool,
        expected_epoch: int | None = None,
    ) -> None:
        self.calls.append((project, original_path, dirty, expected_epoch))
        if self._error is not None:
            raise self._error


def test_worker_saves_without_an_expected_epoch(sample_project: Project) -> None:
    recovery = _FakeRecovery()
    worker = RecoveryWriteWorker(
        recovery,  # type: ignore[arg-type]
        sample_project,
        None,
        True,
    )
    finished: list[bool] = []
    failed: list[object] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert finished == [True]
    assert failed == []
    assert recovery.calls == [(sample_project, None, True, None)]


def test_worker_forwards_the_expected_epoch(sample_project: Project) -> None:
    recovery = _FakeRecovery()
    worker = RecoveryWriteWorker(
        recovery,  # type: ignore[arg-type]
        sample_project,
        Path("project.antennadesk"),
        False,
        expected_epoch=7,
    )
    finished: list[bool] = []
    worker.finished.connect(finished.append)

    worker.run()

    assert finished == [True]
    assert recovery.calls == [(sample_project, Path("project.antennadesk"), False, 7)]


def test_worker_reports_a_save_failure(sample_project: Project, qtbot: QtBot) -> None:
    error = OSError("disk full")
    recovery = _FakeRecovery(error)
    worker = RecoveryWriteWorker(
        recovery,  # type: ignore[arg-type]
        sample_project,
        None,
        True,
    )
    finished: list[bool] = []
    failed: list[object] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert finished == []
    assert failed
    assert isinstance(failed[0], OSError)
    assert str(failed[0]) == "disk full"
