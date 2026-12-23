# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Save, design-only save, and portable project-bundle workflows."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path
from typing import TYPE_CHECKING

from PySide6.QtWidgets import QFileDialog, QMessageBox

from ..application.errors import ProjectPayloadTooLargeError
from ..application.project_limits import (
    MAX_PROJECT_SIZE_BYTES,
    PROJECT_SIZE_WARNING_BYTES,
)
from ..application.project_payload import PreparedProject
from ..application.use_cases.project_bundle import (
    BUNDLE_EXTENSION,
    BundleExportResult,
    BundleImportResult,
    ExportProjectBundle,
    ImportProjectBundle,
)
from ..application.use_cases.write_project import ProjectWriteRequest, ProjectWriteResult
from ..domain.common.time import utc_now
from .workers.project_bundle_worker import (
    ProjectBundleExportWorker,
    ProjectBundleImportWorker,
)

if TYPE_CHECKING:
    from .main_window import MainWindow


def save_project(window: MainWindow) -> bool:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return False
    if window._current_path is None:
        return window.save_project_as()
    return window._save_to(window._current_path)


def save_project_as(window: MainWindow) -> bool:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return False
    path = window._project_io.choose_save_path(window._project.name)
    if path is None:
        return False
    return window._save_to(path)


def save_design_only(window: MainWindow) -> bool:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return False
    path = (
        window._current_path
        if window._current_path is not None
        else window._project_io.choose_save_path(window._project.name)
    )
    if path is None:
        return False
    answer = QMessageBox.question(
        window,
        window._translator.t("app.title"),
        window._translator.t("dialog.save_design_only_warning"),
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        QMessageBox.StandardButton.No,
    )
    if answer != QMessageBox.StandardButton.Yes:
        return False
    return window._save_to(path, design_only=True)


def _bundle_suggested_path(window: MainWindow) -> Path:
    name = window._project.name if window._project is not None else "project"
    safe_name = name.replace("/", "-").replace("\\", "-")
    parent = window._current_path.parent if window._current_path is not None else Path.home()
    return parent / f"{safe_name}{BUNDLE_EXTENSION}"


def export_project_bundle(
    window: MainWindow,
    *,
    export_service: type[ExportProjectBundle],
) -> None:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    if window._form_dirty:
        try:
            window._apply_fields()
        except Exception as exc:
            window._show_error(
                window._translator.t("error.invalid_design", message=window._validation_text(exc))
            )
            return
    filename, _ = QFileDialog.getSaveFileName(
        window,
        window._translator.t("dialog.export_bundle_title"),
        str(window._bundle_suggested_path()),
        window._translator.t("dialog.project_bundle_filter"),
    )
    if not filename:
        return
    path = Path(filename)
    if path.suffix.lower() != BUNDLE_EXTENSION:
        path = path.with_suffix(BUNDLE_EXTENSION)
    try:
        result = _run_export_bundle(window, path, export_service=export_service)
    except Exception as exc:
        window._show_error(window._translator.t("error.export_bundle", message=str(exc)))
        return
    window._last_status_key = "status.bundle_exported"
    window._update_status_text()
    if result.missing_assets:
        window._show_bundle_missing_assets(result.missing_assets)


def import_project_bundle(
    window: MainWindow,
    *,
    import_service: type[ImportProjectBundle],
) -> None:
    if not window._maybe_save_changes():
        return
    start = (
        str(window._current_path.parent) if window._current_path is not None else str(Path.home())
    )
    filename, _ = QFileDialog.getOpenFileName(
        window,
        window._translator.t("dialog.import_bundle_title"),
        start,
        window._translator.t("dialog.project_bundle_filter"),
    )
    if not filename:
        return
    destination = QFileDialog.getExistingDirectory(
        window,
        window._translator.t("dialog.import_bundle_destination"),
        start,
    )
    if not destination:
        return
    try:
        result = _run_import_bundle(
            window,
            Path(filename),
            Path(destination),
            import_service=import_service,
        )
    except Exception as exc:
        window._show_error(window._translator.t("error.import_bundle", message=str(exc)))
        return
    if not result.project.designs:
        window._show_error(
            window._translator.t(
                "error.import_bundle",
                message=window._translator.t("error.bundle_no_designs"),
            )
        )
        return
    window._set_project(
        result.project,
        result.project.designs[0].id,
        path=result.project_path,
        dirty=False,
    )
    window._last_status_key = "status.bundle_imported"
    window._update_status_text()
    if result.missing_assets:
        window._show_bundle_missing_assets(result.missing_assets)


def _run_export_bundle(
    window: MainWindow,
    path: Path,
    *,
    export_service: type[ExportProjectBundle],
) -> BundleExportResult:
    if window._project is None:
        raise RuntimeError("no project to export")
    worker = ProjectBundleExportWorker(
        export_service(window._repository),
        window._project,
        path,
        base_dir=window._current_path.parent if window._current_path is not None else None,
    )
    result = window._project_io.run_bundle_worker(worker, "status.exporting_bundle")
    if not isinstance(result, BundleExportResult):
        raise RuntimeError("bundle export worker produced no result")
    return result


def _run_import_bundle(
    window: MainWindow,
    bundle_path: Path,
    destination_parent: Path,
    *,
    import_service: type[ImportProjectBundle],
) -> BundleImportResult:
    worker = ProjectBundleImportWorker(
        import_service(window._repository),
        bundle_path,
        destination_parent,
    )
    result = window._project_io.run_bundle_worker(worker, "status.importing_bundle")
    if not isinstance(result, BundleImportResult):
        raise RuntimeError("bundle import worker produced no result")
    return result


def _show_bundle_missing_assets(window: MainWindow, assets: tuple[str, ...]) -> None:
    shown = "\n".join(assets[:10])
    if len(assets) > 10:
        shown += "\n…"
    QMessageBox.warning(
        window,
        window._translator.t("dialog.bundle_missing_title"),
        window._translator.t(
            "dialog.bundle_missing",
            count=len(assets),
            assets=shown,
        ),
    )


def _save_to(
    window: MainWindow,
    path: Path,
    *,
    design_only: bool = False,
    retained_only: bool | None = None,
) -> bool:
    window._saving = True
    try:
        return window._save_to_unchecked(
            path,
            design_only=design_only,
            retained_only=retained_only,
        )
    finally:
        window._saving = False


def _save_to_unchecked(
    window: MainWindow,
    path: Path,
    *,
    design_only: bool = False,
    retained_only: bool | None = None,
) -> bool:
    if retained_only is None:
        retained_only = window._retained_only_on_save
    before = window._history_snapshot()
    write_result: ProjectWriteResult | None = None
    reopen_failed = False
    try:
        if design_only:
            project = window._apply_fields()
            project = replace(
                project,
                simulation_runs=(),
                designs=tuple(
                    replace(design, optimization_summary=None) for design in project.designs
                ),
            )
        else:
            project = window._apply_fields()
        after = window._history_snapshot()
        window._record_history("history.save", before, after)
        write_result = window._project_io.write_project(
            ProjectWriteRequest(
                path=path,
                project=project,
                session=window._session,
                design_only=design_only,
                retained_only=retained_only,
            ),
            confirm=lambda prepared: window._confirm_save(
                prepared,
                design_only=design_only,
            ),
        )
        if write_result is None:
            return False
    except ProjectPayloadTooLargeError as exc:
        if design_only:
            window._show_error(window._translator.t("error.save", message=str(exc)))
            return False
        return window._handle_oversized_project(
            exc.size,
            exc.limit,
            path=path,
        )
    except Exception as exc:
        window._show_error(window._translator.t("error.save", message=str(exc)))
        return False
    window._current_path = path
    if design_only:
        window._project = project
        window._session = None
        window._simulation_results = {}
        window._band_analysis_results = {}
        window._results.set_band_analysis(None)
        window._results.set_result(None)
        window._last_result = None
    elif (
        write_result is not None
        and write_result.session is not None
        and window._session is not None
    ):
        session = write_result.session
        window._project = session.project
        window._session = session
    elif write_result is not None and write_result.reopen_error is not None:
        window._session = None
        reopen_failed = True
        window._show_error(
            window._translator.t("error.save", message=str(write_result.reopen_error))
        )
    window._retained_only_on_save = False
    if window._project is not None:
        window._recent_projects.add(path, window._project.name)
        window._refresh_start_page_recents()
    window._recovery_controller.clear()
    window._dirty = reopen_failed
    window._design_dirty = reopen_failed
    window._autosave_pending = reopen_failed
    window._form_dirty = False
    window._recovery_controller.stop_debounce()
    window._clean_signature = window._current_project_signature()
    window._clean_run_ids = window._current_run_ids()
    window._undo_stack.setClean()
    window._update_title()
    window._update_actions()
    window._last_status_key = "status.saved_design_only" if design_only else "status.saved"
    window._update_status_text()
    return True


def _confirm_save(
    window: MainWindow,
    prepared: PreparedProject,
    *,
    design_only: bool,
) -> bool:
    size = prepared.compressed_bytes
    if size > MAX_PROJECT_SIZE_BYTES:
        if not design_only:
            raise ProjectPayloadTooLargeError(
                "the prepared project exceeds the container limit",
                size=size,
                limit=MAX_PROJECT_SIZE_BYTES,
                expanded=False,
            )
        window._show_error(
            window._translator.t(
                "error.save",
                message="the design-only project still exceeds the container limit",
            )
        )
        return False
    if size > PROJECT_SIZE_WARNING_BYTES:
        answer = QMessageBox.warning(
            window,
            window._translator.t("app.title"),
            window._translator.t(
                "dialog.large_project",
                size=size / (1024 * 1024),
                expanded=prepared.expanded_bytes / (1024 * 1024),
            ),
            QMessageBox.StandardButton.Save | QMessageBox.StandardButton.Cancel,
            QMessageBox.StandardButton.Save,
        )
        return answer == QMessageBox.StandardButton.Save
    return True


def _ask_oversized_project(window: MainWindow, size: int, limit: int) -> str:
    box = QMessageBox(window)
    box.setIcon(QMessageBox.Icon.Warning)
    box.setWindowTitle(window._translator.t("app.title"))
    box.setText(
        window._translator.t(
            "dialog.project_too_large_choose",
            size=size / (1024 * 1024),
            limit=limit / (1024 * 1024),
        )
    )
    compact_button = None
    if window._project is not None and window._has_compactable_history():
        compact_button = box.addButton(
            window._translator.t("dialog.compact_and_save"),
            QMessageBox.ButtonRole.AcceptRole,
        )
    design_button = box.addButton(
        window._translator.t("dialog.save_design_only"),
        QMessageBox.ButtonRole.DestructiveRole,
    )
    box.addButton(QMessageBox.StandardButton.Cancel)
    box.exec()
    clicked = box.clickedButton()
    if compact_button is not None and clicked is compact_button:
        return "compact"
    if clicked is design_button:
        return "design"
    return "cancel"


def _handle_oversized_project(
    window: MainWindow,
    size: int,
    limit: int,
    *,
    path: Path,
) -> bool:
    """Offer compaction or a design-only save for an oversized project."""

    choice = window._ask_oversized_project(size, limit)
    if choice == "compact":
        if window._project is None:
            return False
        if window._session is not None:
            window._project = replace(window._project, updated_at=utc_now())
            window._retained_only_on_save = True
        else:
            window._project = window._project.with_latest_simulation_runs_only(updated_at=utc_now())
        window._mark_project_dirty(design=False)
        window._update_title()
        window._update_actions()
        window._last_status_key = "status.compacted"
        window._update_status_text()
        return window._save_to(path)
    if choice == "design":
        return window._save_to(path, design_only=True)
    return False


def _maybe_save_changes(window: MainWindow) -> bool:
    if not window._dirty:
        return True
    answer = QMessageBox.question(
        window,
        window._translator.t("app.title"),
        window._translator.t("dialog.save_changes"),
        QMessageBox.StandardButton.Save
        | QMessageBox.StandardButton.Discard
        | QMessageBox.StandardButton.Cancel,
        QMessageBox.StandardButton.Save,
    )
    if answer == QMessageBox.StandardButton.Save:
        return window.save_project()
    return answer == QMessageBox.StandardButton.Discard
