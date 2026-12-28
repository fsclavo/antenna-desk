# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error and state-transition paths for project open/save workflows."""

from __future__ import annotations

from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4

import pytest
from helpers import make_completed_result
from PySide6.QtWidgets import QFileDialog, QMessageBox

from antennadesk.application.errors import ProjectPayloadTooLargeError
from antennadesk.application.project_limits import MAX_PROJECT_SIZE_BYTES
from antennadesk.application.use_cases.project_bundle import BundleImportResult
from antennadesk.application.use_cases.read_project import (
    ProjectDesignReadResult,
    ProjectReadError,
    ProjectReadResult,
)
from antennadesk.domain.simulation.band_result import BandAnalysisResult, BandResult
from antennadesk.domain.simulation.bands import amateur_band_by_id
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui import project_open_workflow
from antennadesk.ui.main_window import MainWindow


def test_open_project_path_error_and_show_error_paths(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)

    def fail_read(*args: object, **kwargs: object) -> object:
        del args, kwargs
        raise ProjectReadError(ValueError("broken file"), session_loaded=False)

    monkeypatch.setattr(type(window._project_io), "read_project", fail_read)
    assert window._open_project_path(tmp_path / "missing.antennadesk") is False
    assert len(errors) == 1
    assert "broken file" in errors[0]
    assert window._open_project_path(tmp_path / "missing.antennadesk", show_error=False) is False
    assert len(errors) == 1

    def fail_generic(*args: object, **kwargs: object) -> object:
        del args, kwargs
        raise RuntimeError("disk failure")

    monkeypatch.setattr(type(window._project_io), "read_project", fail_generic)
    assert window._open_project_path(tmp_path / "missing.antennadesk") is False
    assert len(errors) == 2
    assert "disk failure" in errors[1]
    assert window._open_project_path(tmp_path / "missing.antennadesk", show_error=False) is False
    assert len(errors) == 2


def test_offer_design_only_open_cancel_and_read_error(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.No,
    )
    assert window._offer_design_only_open(tmp_path / "p.antennadesk", "message") is False

    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)

    def fail_read(*args: object, **kwargs: object) -> object:
        del args, kwargs
        raise RuntimeError("unreadable")

    monkeypatch.setattr(type(window._project_io), "read_project", fail_read)
    assert window._offer_design_only_open(tmp_path / "p.antennadesk", "message") is False
    assert errors == ["Could not open project: unreadable"]


def test_bind_project_read_rejects_missing_design(
    window: MainWindow,
    sample_project: object,
) -> None:
    result = ProjectReadResult(
        path=Path("x.antennadesk"),
        project=sample_project,  # type: ignore[arg-type]
        session=None,
        design_id=None,
    )
    with pytest.raises(ValueError, match="no designs"):
        window._bind_project_read(result)


class _FakeReadRunner:
    def __init__(self, *, running: bool) -> None:
        self.is_running = running
        self.cancelled = 0
        self.started: list[object] = []

    def cancel(self) -> bool:
        self.cancelled += 1
        return True

    def start(self, worker: object) -> bool:
        self.started.append(worker)
        return True


def test_start_design_read_paths(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    sample_project: object,
) -> None:
    design_id = sample_project.designs[0].id  # type: ignore[attr-defined]
    original_session = window._session
    original_project = window._project
    original_runner = window._design_read_runner
    try:
        monkeypatch.setattr(window, "_session", None)
        window._start_design_read(design_id)
        assert window._design_read_generation == 0

        monkeypatch.setattr(window, "_session", object())
        monkeypatch.setattr(window, "_project", None)
        window._start_design_read(design_id)
        assert window._design_read_generation == 0

        monkeypatch.setattr(window, "_project", sample_project)
        running = _FakeReadRunner(running=True)
        monkeypatch.setattr(window, "_design_read_runner", running)
        monkeypatch.setattr(window, "_design_read_generation", 4)
        window._start_design_read(design_id)
        assert window._design_read_generation == 5
        assert window._design_read_pending == design_id
        assert running.cancelled == 1
        assert running.started == []

        created: list[object] = []

        class FakeWorker:
            def __init__(self, *args: object) -> None:
                self.args = args
                created.append(self)

        monkeypatch.setattr(project_open_workflow, "ProjectDesignReadWorker", FakeWorker)
        idle = _FakeReadRunner(running=False)
        monkeypatch.setattr(window, "_design_read_runner", idle)
        window._start_design_read(design_id)
        assert window._design_read_generation == 6
        assert window._design_read_active_generation == 6
        assert idle.started == created
        assert created[0].args[1].design_id == design_id  # type: ignore[attr-defined]
    finally:
        window._session = original_session
        window._project = original_project
        window._design_read_runner = original_runner


def test_design_read_success_callbacks_apply_and_ignore_stale(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    sample_project: object,
) -> None:
    design_id = sample_project.designs[0].id  # type: ignore[attr-defined]
    monkeypatch.setattr(window, "_design_read_generation", 3)
    monkeypatch.setattr(window, "_design_read_active_generation", 2)
    window._on_design_read_succeeded(object())
    monkeypatch.setattr(window, "_design_read_active_generation", 3)
    window._on_design_read_succeeded(object())

    selected: list[object] = []
    status_updates: list[bool] = []
    monkeypatch.setattr(window, "_select_design", selected.append)
    monkeypatch.setattr(window, "_update_status_text", lambda: status_updates.append(True))
    band = amateur_band_by_id("40m")
    assert band is not None
    analysis = BandAnalysisResult(
        design_id=design_id,
        batch_id=uuid4(),
        created_at=datetime(2026, 12, 11, tzinfo=UTC),
        bands=(BandResult(band, make_completed_result()),),
    )
    monkeypatch.setattr(window, "_design_id", design_id)
    window._on_design_read_succeeded(
        ProjectDesignReadResult(
            project=sample_project,  # type: ignore[arg-type]
            session=object(),  # type: ignore[arg-type]
            design_id=design_id,
            band_analysis=analysis,
        )
    )
    assert window._band_analysis_results[design_id] is analysis
    assert design_id in window._band_plans
    assert selected == [design_id]
    assert window._skip_lazy_result_load == design_id
    assert window._last_status_key == "status.ready"
    assert status_updates == [True]

    other_id = uuid4()
    sentinel = object()
    window._on_design_read_succeeded(
        ProjectDesignReadResult(
            project=sample_project,  # type: ignore[arg-type]
            session=object(),  # type: ignore[arg-type]
            design_id=other_id,
            run=SimpleNamespace(result=sentinel),  # type: ignore[arg-type]
        )
    )
    assert window._simulation_results[other_id] is sentinel
    assert selected == [design_id]


def test_design_read_failure_and_finished_callbacks(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    monkeypatch.setattr(window, "_design_read_generation", 2)
    monkeypatch.setattr(window, "_design_read_active_generation", 1)
    window._on_design_read_failed("stale failure")
    assert errors == []
    monkeypatch.setattr(window, "_design_read_active_generation", 2)
    window._on_design_read_failed("read failure")
    assert errors == ["Could not open project: read failure"]

    monkeypatch.setattr(window, "_design_read_pending", None)
    window._on_design_read_finished()

    starts: list[object] = []
    monkeypatch.setattr(window, "_start_design_read", starts.append)
    pending = uuid4()
    monkeypatch.setattr(window, "_design_read_pending", pending)
    window._on_design_read_finished()
    assert starts == [pending]
    assert window._design_read_pending is None


def test_open_project_stops_when_save_prompt_is_cancelled(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    starts: list[Path] = []
    with monkeypatch.context() as patch:
        patch.setattr(window, "_maybe_save_changes", lambda: False)
        patch.setattr(
            type(window._project_io),
            "choose_open_path",
            lambda _self, start: starts.append(start) or None,
        )
        window.open_project()
    assert starts == []


def test_save_design_only_cancel_and_missing_path(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    original_project = window._project
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        assert window.save_design_only() is False
    assert len(errors) == 1
    window._project = original_project

    monkeypatch.setattr(window, "_current_path", None)
    monkeypatch.setattr(type(window._project_io), "choose_save_path", lambda _self, name: None)
    assert window.save_design_only() is False

    target = tmp_path / "design-only.antennadesk"
    monkeypatch.setattr(type(window._project_io), "choose_save_path", lambda _self, name: target)
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.No,
    )
    assert window.save_design_only() is False


def test_export_bundle_cancel_suffix_and_error_paths(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    original_project = window._project
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.export_project_bundle()
    assert len(errors) == 1
    window._project = original_project

    def invalid_form() -> object:
        raise ValueError("invalid form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", invalid_form)
        window.export_project_bundle()
    assert len(errors) == 2

    monkeypatch.setattr(QFileDialog, "getSaveFileName", lambda *args, **kwargs: ("", ""))
    window.export_project_bundle()
    assert len(errors) == 2

    class FailingExport:
        def __init__(self, repository: object) -> None:
            del repository

        def execute(self, *args: object, **kwargs: object) -> object:
            del args, kwargs
            raise RuntimeError("export failed")

    monkeypatch.setattr(main_window_module, "ExportProjectBundle", FailingExport)
    target = tmp_path / "already.antennadesk-bundle"
    monkeypatch.setattr(
        QFileDialog,
        "getSaveFileName",
        lambda *args, **kwargs: (str(target), ""),
    )
    window.export_project_bundle()
    assert len(errors) == 3
    assert "export failed" in errors[2]


def test_bundle_missing_assets_truncates_long_list(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    warnings: list[str] = []
    monkeypatch.setattr(
        QMessageBox,
        "warning",
        lambda *args, **kwargs: warnings.append(args[2]) or QMessageBox.StandardButton.Ok,
    )
    assets = tuple(f"file{index}.jpg" for index in range(12))
    window._show_bundle_missing_assets(assets)
    assert warnings
    assert "…" in warnings[0]
    assert "file10.jpg" not in warnings[0]


def test_bundle_worker_helpers_report_missing_project_or_result(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    original_project = window._project
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        with pytest.raises(RuntimeError, match="no project"):
            window._run_export_bundle(tmp_path / "x.antennadesk-bundle")
    window._project = original_project

    monkeypatch.setattr(
        type(window._project_io),
        "run_bundle_worker",
        lambda *args, **kwargs: object(),
    )
    with pytest.raises(RuntimeError, match="no result"):
        window._run_export_bundle(tmp_path / "x.antennadesk-bundle")
    with pytest.raises(RuntimeError, match="no result"):
        window._run_import_bundle(tmp_path / "bundle", tmp_path)


def test_import_bundle_early_returns_empty_project_and_missing_assets(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    sample_project: object,
) -> None:
    opens: list[bool] = []
    with monkeypatch.context() as patch:
        patch.setattr(window, "_maybe_save_changes", lambda: False)
        patch.setattr(
            QFileDialog,
            "getOpenFileName",
            lambda *args, **kwargs: opens.append(True) or ("", ""),
        )
        window.import_project_bundle()
    assert opens == []

    window._dirty = False
    monkeypatch.setattr(
        QFileDialog,
        "getOpenFileName",
        lambda *args, **kwargs: (str(tmp_path / "bundle"), ""),
    )
    monkeypatch.setattr(QFileDialog, "getExistingDirectory", lambda *args, **kwargs: "")
    window.import_project_bundle()

    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    empty = replace(sample_project, designs=())  # type: ignore[arg-type]
    empty_result = BundleImportResult(
        project=empty,
        project_path=tmp_path / "empty.antennadesk",
        destination=tmp_path,
        asset_count=0,
        missing_assets=(),
    )

    class EmptyImport:
        def __init__(self, repository: object) -> None:
            del repository

        def execute(self, *args: object, **kwargs: object) -> BundleImportResult:
            del args, kwargs
            return empty_result

    monkeypatch.setattr(main_window_module, "ImportProjectBundle", EmptyImport)
    monkeypatch.setattr(
        QFileDialog,
        "getExistingDirectory",
        lambda *args, **kwargs: str(tmp_path),
    )
    window.import_project_bundle()
    assert len(errors) == 1

    warnings: list[str] = []
    monkeypatch.setattr(
        QMessageBox,
        "warning",
        lambda *args, **kwargs: warnings.append(args[2]) or QMessageBox.StandardButton.Ok,
    )
    valid_result = replace(empty_result, project=sample_project, missing_assets=("missing.jpg",))

    class MissingAssetImport:
        def __init__(self, repository: object) -> None:
            del repository

        def execute(self, *args: object, **kwargs: object) -> BundleImportResult:
            del args, kwargs
            return valid_result

    monkeypatch.setattr(main_window_module, "ImportProjectBundle", MissingAssetImport)
    window.import_project_bundle()
    assert warnings
    assert "missing.jpg" in warnings[0]


def test_save_error_paths_and_design_only_confirmation(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)

    def too_large(*args: object, **kwargs: object) -> object:
        del args, kwargs
        raise ProjectPayloadTooLargeError(
            "too large",
            size=MAX_PROJECT_SIZE_BYTES + 1,
            limit=MAX_PROJECT_SIZE_BYTES,
            expanded=False,
        )

    monkeypatch.setattr(type(window._project_io), "write_project", too_large)
    assert window._save_to(tmp_path / "x.antennadesk", design_only=True) is False
    assert errors

    def generic_failure(*args: object, **kwargs: object) -> object:
        del args, kwargs
        raise RuntimeError("disk full")

    monkeypatch.setattr(type(window._project_io), "write_project", generic_failure)
    assert window._save_to(tmp_path / "y.antennadesk") is False
    assert any("disk full" in error for error in errors)

    prepared = SimpleNamespace(
        compressed_bytes=MAX_PROJECT_SIZE_BYTES + 1,
        expanded_bytes=0,
    )
    assert window._confirm_save(prepared, design_only=True) is False  # type: ignore[arg-type]
    assert len(errors) >= 3
    window._dirty = False


def test_ask_oversized_project_choices_and_compact_session(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    monkeypatch.setattr(QMessageBox, "exec", lambda self: None)
    compact_text = window._translator.t("dialog.compact_and_save")
    design_text = window._translator.t("dialog.save_design_only")
    choices = [compact_text, design_text, "cancel"]

    def choose_button(box: QMessageBox) -> object:
        wanted = choices.pop(0)
        for button in box.buttons():
            if wanted == "cancel":
                if box.standardButton(button) == QMessageBox.StandardButton.Cancel:
                    return button
            elif button.text() == wanted:
                return button
        raise AssertionError(wanted)

    monkeypatch.setattr(QMessageBox, "clickedButton", choose_button)
    monkeypatch.setattr(window, "_has_compactable_history", lambda: True)
    assert window._ask_oversized_project(300 * 1024 * 1024, 256 * 1024 * 1024) == "compact"
    assert window._ask_oversized_project(300 * 1024 * 1024, 256 * 1024 * 1024) == "design"
    assert window._ask_oversized_project(300 * 1024 * 1024, 256 * 1024 * 1024) == "cancel"

    monkeypatch.setattr(window, "_has_compactable_history", lambda: False)
    choices[:] = [design_text]
    assert window._ask_oversized_project(300 * 1024 * 1024, 256 * 1024 * 1024) == "design"

    original_project = window._project
    original_session = window._session
    saved: list[Path] = []
    with monkeypatch.context() as patch:
        patch.setattr(window, "_ask_oversized_project", lambda size, limit: "compact")
        patch.setattr(window, "_project", None)
        assert window._handle_oversized_project(1, 1, path=tmp_path / "x") is False
    window._project = original_project

    try:
        window._session = object()  # type: ignore[assignment]
        with monkeypatch.context() as patch:
            patch.setattr(
                window,
                "_ask_oversized_project",
                lambda size, limit: "compact",
            )
            patch.setattr(
                window,
                "_save_to",
                lambda path: saved.append(path) or True,
            )
            assert window._handle_oversized_project(1, 1, path=tmp_path / "x") is True
        assert saved == [tmp_path / "x"]
        assert window._retained_only_on_save is True
    finally:
        window._session = original_session
        window._dirty = False


def test_recent_project_cancel_and_restore_status_branches(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    opened: list[Path] = []
    monkeypatch.setattr(
        type(window._recent_actions),
        "open",
        lambda self, path: opened.append(path) or True,
    )
    with monkeypatch.context() as patch:
        patch.setattr(window, "_maybe_save_changes", lambda: False)
        window.open_recent_project("cancelled.antennadesk")
    assert opened == []

    monkeypatch.setattr(
        type(window._recent_actions),
        "restore_last",
        lambda self, **kwargs: "status.recent_missing",
    )
    window._restore_last_project()
    assert window._last_status_key == "status.recent_missing"


def test_autosave_failure_and_retry_paths(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    original_recovery = window._recovery
    try:
        window._recovery = SimpleNamespace(clear=lambda: None)  # type: ignore[assignment]
        window._autosave_enabled = True
        window._design_dirty = True
        window._autosave_pending = True
        window._form_dirty = True

        def fail_apply() -> object:
            raise ValueError("invalid form")

        monkeypatch.setattr(window, "_apply_fields", fail_apply)
        assert window._autosave_now() is False
        window._form_dirty = False

        monkeypatch.setattr(
            window._recovery_controller,
            "save_async",
            lambda *args, **kwargs: False,
        )
        assert window._autosave_now() is False

        window._autosave_pending = False
        window._on_autosave_finished(False)
        assert window._autosave_pending is True
        window._on_autosave_finished(True)
        assert window._autosave_pending is True
    finally:
        window._recovery = original_recovery
        window._autosave_enabled = False
        window._design_dirty = False
        window._autosave_pending = False
        window._form_dirty = False


def test_startup_recovery_clears_disabled_recovery_and_restores_recent(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    cleared: list[bool] = []
    original_project = window._project
    original_recovery = window._recovery
    original_preference = window._restore_last_project_preference
    try:
        window._project = None
        window._recovery = SimpleNamespace(clear=lambda: cleared.append(True))  # type: ignore[assignment]
        window._autosave_enabled = False
        window._restore_last_project_preference = False
        window._startup_recovery()
        assert cleared == [True]
        assert window._project is None

        restored: list[bool] = []
        window._recovery = None
        window._restore_last_project_preference = True
        monkeypatch.setattr(
            window,
            "_restore_last_project",
            lambda: restored.append(True),
        )
        window._startup_recovery()
        assert restored == [True]
    finally:
        window._project = original_project
        window._recovery = original_recovery
        window._restore_last_project_preference = original_preference
        window._dirty = False
