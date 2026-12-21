# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Main-window autosave, restore, discard, and save-as fallback."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

import pytest
from helpers import wait_for_condition
from main_window_support import FakeSolver
from PySide6.QtWidgets import QFileDialog, QMessageBox
from pytestqt.qtbot import QtBot

from antennadesk.domain.projects.project import Project
from antennadesk.persistence.container import ProjectContainerRepository
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.main_window import MainWindow
from antennadesk.ui.recovery import AutosaveRecovery
from antennadesk.ui.units import UnitSystem


def _window(
    qtbot: QtBot,
    recovery: AutosaveRecovery | None = None,
) -> MainWindow:
    window = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        recovery=recovery,
    )
    qtbot.addWidget(window)
    return window


def _wait_for_autosave(window: MainWindow, recovery: AutosaveRecovery) -> None:
    """Wait for the complete recovery snapshot and a joined writer thread.

    The project payload appears before the metadata file is written and before
    the background ``QThread`` exits. Constructing another ``MainWindow`` while
    that writer is still alive reproduced the Windows offscreen stall inside
    Qt widget construction; wait for both files and the runner state instead.
    """

    wait_for_condition(
        lambda: (
            recovery.project_path.is_file()
            and recovery.metadata_path.is_file()
            and not window._recovery_controller._write_runner.is_running
        ),
        timeout_ms=10_000,
    )


def test_autosave_writes_a_recovery_and_restores_the_project(
    window: MainWindow,
    qtbot: QtBot,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    recovery = AutosaveRecovery(tmp_path / "recovery", ProjectContainerRepository())
    window._recovery = recovery
    window._autosave_enabled = True
    window._dirty = True
    window._design_dirty = True
    window._autosave_pending = True

    assert window._autosave_now() is True
    _wait_for_autosave(window, recovery)

    restored = _window(qtbot, recovery)
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )
    restored._startup_recovery()

    assert restored._project == window._project
    assert restored._dirty is True
    assert restored._current_path is None
    restored._dirty = False
    restored.close()
    window._dirty = False


def test_simulation_result_does_not_trigger_autosave(
    window: MainWindow,
    qtbot: QtBot,
    tmp_path: Path,
) -> None:
    recovery = AutosaveRecovery(tmp_path / "recovery", ProjectContainerRepository())
    window._recovery = recovery
    window._autosave_enabled = True
    window._dirty = False
    window._design_dirty = False
    window._autosave_pending = False
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running,
        timeout_ms=15_000,
    )

    assert window._dirty is True
    assert window._design_dirty is False
    assert window._autosave_pending is False
    assert window._autosave_now() is False
    assert not recovery.project_path.exists()
    window._dirty = False


def test_design_edit_still_triggers_a_compact_autosave(
    window: MainWindow,
    tmp_path: Path,
) -> None:
    recovery = AutosaveRecovery(tmp_path / "recovery", ProjectContainerRepository())
    window._recovery = recovery
    window._autosave_enabled = True
    window._on_form_changed()

    assert window._design_dirty is True
    assert window._autosave_pending is True
    assert window._autosave_now() is True
    _wait_for_autosave(window, recovery)
    assert recovery.project_path.stat().st_size < 2 * 1024 * 1024
    window._dirty = False
    window._design_dirty = False
    window._autosave_pending = False


def test_autosave_is_cleared_by_a_normal_save(
    window: MainWindow,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    recovery = AutosaveRecovery(tmp_path / "recovery", ProjectContainerRepository())
    window._recovery = recovery
    window._autosave_enabled = True
    window._dirty = True
    window._design_dirty = True
    window._autosave_pending = True
    assert window._autosave_now() is True
    _wait_for_autosave(window, recovery)
    target = tmp_path / "saved.antennadesk"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(target), ""),
    )

    assert window.save_project_as() is True

    assert not recovery.project_path.exists()
    assert not recovery.metadata_path.exists()
    window._dirty = False


def test_missing_original_path_falls_back_to_save_as(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    recovery = AutosaveRecovery(tmp_path / "recovery", ProjectContainerRepository())
    recovery.save(
        sample_project,
        original_path=tmp_path / "moved-away.antennadesk",
        dirty=True,
    )
    window = _window(qtbot, recovery)
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )
    window._startup_recovery()

    assert window._project == sample_project
    assert window._current_path is None
    assert window._dirty is True

    target = tmp_path / "save-as.antennadesk"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(target), ""),
    )
    assert window.save_project() is True
    assert target.is_file()
    assert not recovery.project_path.exists()
    window._dirty = False
    window.close()


def test_discard_recovery_removes_the_copy(
    qtbot: QtBot,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    recovery = AutosaveRecovery(tmp_path / "recovery", ProjectContainerRepository())
    recovery.save(sample_project, original_path=None, dirty=True)
    window = _window(qtbot, recovery)
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.No,
    )

    window._startup_recovery()

    assert window._project is None
    assert recovery.load() is None
    window.close()


def test_corrupt_recovery_is_discarded(
    qtbot: QtBot,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    recovery = AutosaveRecovery(tmp_path / "recovery", ProjectContainerRepository())
    recovery.directory.mkdir(parents=True)
    recovery.project_path.write_bytes(b"not a project")
    window = _window(qtbot, recovery)
    warnings: list[str] = []
    monkeypatch.setattr(
        QMessageBox,
        "warning",
        lambda *args, **kwargs: warnings.append(str(args[2])),
    )

    window._startup_recovery()

    assert warnings
    assert recovery.load() is None
    assert window._project is None
    window.close()


def test_normal_close_clears_the_recovery(
    window: MainWindow,
    tmp_path: Path,
) -> None:
    recovery = AutosaveRecovery(tmp_path / "recovery", ProjectContainerRepository())
    window._recovery = recovery
    window._autosave_enabled = True
    window._dirty = True
    window._design_dirty = True
    window._autosave_pending = True
    assert window._autosave_now() is True
    _wait_for_autosave(window, recovery)

    window._dirty = False
    window.close()

    assert recovery.load() is None


def test_autosave_coalesces_to_the_newest_pending_snapshot(
    window: MainWindow,
    qtbot: QtBot,
) -> None:
    import time
    from dataclasses import replace

    from PySide6.QtWidgets import QWidget

    from antennadesk.ui.recovery_actions import RecoveryController

    class SlowRecovery:
        def __init__(self) -> None:
            self.saved: list[str] = []

        def save(self, project: Project, *, original_path: Path | None, dirty: bool) -> None:
            del original_path, dirty
            time.sleep(0.2)
            self.saved.append(project.name)

    parent = QWidget()
    qtbot.addWidget(parent)
    recovery = SlowRecovery()
    controller = RecoveryController(
        parent,
        Translator(Language.ENGLISH),
        lambda: recovery,  # type: ignore[arg-type]
        lambda: None,
    )
    assert window._project is not None

    assert controller.save_async(replace(window._project, name="first"), None) is True
    assert controller.save_async(replace(window._project, name="middle"), None) is True
    assert controller.save_async(replace(window._project, name="newest"), None) is True

    wait_for_condition(lambda: len(recovery.saved) == 2, timeout_ms=5_000)
    assert recovery.saved == ["first", "newest"]
    controller.close()


def test_clear_quiesces_slow_write_discards_pending_and_ignores_callbacks(
    window: MainWindow,
    qtbot: QtBot,
    tmp_path: Path,
) -> None:
    import time

    from PySide6.QtWidgets import QWidget

    from antennadesk.ui.recovery_actions import RecoveryController

    class SlowFileRecovery:
        def __init__(self, path: Path) -> None:
            self.path = path
            self.saved: list[str] = []

        def save(self, project: Project, *, original_path: Path | None, dirty: bool) -> None:
            del original_path, dirty
            time.sleep(0.2)
            self.path.write_text(project.name, encoding="utf-8")
            self.saved.append(project.name)

        def clear(self) -> None:
            self.path.unlink(missing_ok=True)

    parent = QWidget()
    qtbot.addWidget(parent)
    recovery = SlowFileRecovery(tmp_path / "slow-recovery.txt")
    callbacks: list[bool] = []
    controller = RecoveryController(
        parent,
        Translator(Language.ENGLISH),
        lambda: recovery,  # type: ignore[arg-type]
        lambda: None,
    )
    assert window._project is not None

    assert (
        controller.save_async(
            replace(window._project, name="first"),
            None,
            on_finished=callbacks.append,
        )
        is True
    )
    wait_for_condition(lambda: controller._write_runner.is_running, timeout_ms=5_000)
    assert controller.save_async(replace(window._project, name="second"), None) is True

    assert controller.clear() is True

    assert not recovery.path.exists()
    assert recovery.saved == ["first"]
    assert callbacks == []
    time.sleep(0.3)
    assert not recovery.path.exists()
    controller.close()


def test_explicit_save_waits_for_a_slow_autosave_and_cannot_resurrect_it(
    window: MainWindow,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import time

    recovery = AutosaveRecovery(tmp_path / "recovery", ProjectContainerRepository())
    original_save = recovery.save
    started = {"value": False}

    def slow_save(
        project: Project,
        *,
        original_path: Path | None,
        dirty: bool,
        expected_epoch: int | None = None,
    ) -> None:
        started["value"] = True
        time.sleep(0.2)
        original_save(
            project,
            original_path=original_path,
            dirty=dirty,
            expected_epoch=expected_epoch,
        )

    monkeypatch.setattr(recovery, "save", slow_save)
    window._recovery = recovery
    window._autosave_enabled = True
    window._dirty = True
    window._design_dirty = True
    window._autosave_pending = True
    assert window._autosave_now() is True
    wait_for_condition(lambda: started["value"], timeout_ms=5_000)

    target = tmp_path / "saved-during-autosave.antennadesk"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(target), ""),
    )

    assert window.save_project_as() is True
    assert target.is_file()
    assert not recovery.project_path.exists()
    assert not recovery.metadata_path.exists()
    time.sleep(0.3)
    assert not recovery.project_path.exists()
    assert not recovery.metadata_path.exists()
    window._dirty = False


def test_close_waits_for_a_slow_autosave_before_clearing_recovery(
    window: MainWindow,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import time

    recovery = AutosaveRecovery(tmp_path / "recovery", ProjectContainerRepository())
    original_save = recovery.save
    started = {"value": False}

    def slow_save(
        project: Project,
        *,
        original_path: Path | None,
        dirty: bool,
        expected_epoch: int | None = None,
    ) -> None:
        started["value"] = True
        time.sleep(0.2)
        original_save(
            project,
            original_path=original_path,
            dirty=dirty,
            expected_epoch=expected_epoch,
        )

    monkeypatch.setattr(recovery, "save", slow_save)
    window._recovery = recovery
    window._autosave_enabled = True
    window._dirty = True
    window._design_dirty = True
    window._autosave_pending = True
    assert window._autosave_now() is True
    wait_for_condition(lambda: started["value"], timeout_ms=5_000)

    window._dirty = False
    window._design_dirty = False
    window._autosave_pending = False
    window.close()

    assert not recovery.project_path.exists()
    assert not recovery.metadata_path.exists()
    time.sleep(0.3)
    assert not recovery.project_path.exists()
    assert not recovery.metadata_path.exists()


def test_autosave_skips_while_an_explicit_save_runs(window: MainWindow) -> None:
    window._autosave_pending = True
    window._design_dirty = True
    window._saving = True
    try:
        assert window._autosave_now() is False
    finally:
        window._saving = False
        window._autosave_pending = False
        window._design_dirty = False
