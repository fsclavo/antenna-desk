# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error and cancellation paths for import/export workflows."""

from __future__ import annotations

from pathlib import Path

import pytest
from PySide6.QtWidgets import QMessageBox

from antennadesk.ui import main_window as main_window_module
from antennadesk.ui.exporters import ExportFailure
from antennadesk.ui.import_actions import ImportedProject, MeasurementImportResult
from antennadesk.ui.main_window import MainWindow

EXPORT_METHODS_REQUIRING_PROJECT = (
    "export_csv",
    "export_touchstone",
    "export_sources_csv",
    "export_pattern_csv",
    "export_pattern_png",
    "export_html_report",
    "export_pdf_report",
    "export_wire_schedule_csv",
    "export_bom_csv",
)


def test_import_vna_data_missing_project_and_cancel(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.import_vna_data()
    assert errors == ["No project is open."]

    selected: list[Path] = []
    monkeypatch.setattr(window, "import_vna_paths", selected.extend)
    monkeypatch.setattr(
        main_window_module,
        "choose_vna_paths",
        lambda *args, **kwargs: None,
    )
    window.import_vna_data()
    assert selected == []
    assert errors == ["No project is open."]


def test_import_vna_paths_missing_project_and_empty_result(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.import_vna_paths([Path("field.csv")])
    assert errors == ["No project is open."]

    monkeypatch.setattr(
        main_window_module,
        "import_vna_files",
        lambda **kwargs: None,
    )
    window.import_vna_paths([Path("field.csv")])
    assert errors == ["No project is open."]


def test_import_vna_paths_without_design_and_with_warnings(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    warnings: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    monkeypatch.setattr(
        QMessageBox,
        "warning",
        lambda *args, **kwargs: warnings.append(args[2]) or QMessageBox.StandardButton.Ok,
    )
    assert window._project is not None
    result = MeasurementImportResult(
        project=window._project,
        imported=1,
        warnings=("frequency columns swapped",),
    )
    monkeypatch.setattr(
        main_window_module,
        "import_vna_files",
        lambda **kwargs: result,
    )
    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", None)
        window.import_vna_paths([Path("field.csv")])

    assert errors == []
    assert window._last_status_key == "status.vna_imported"
    assert len(warnings) == 1
    assert "frequency columns swapped" in warnings[0]
    window._dirty = False


def test_import_nec_deck_cancel_failure_empty_and_warnings(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    warnings: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    monkeypatch.setattr(
        QMessageBox,
        "warning",
        lambda *args, **kwargs: warnings.append(args[2]) or QMessageBox.StandardButton.Ok,
    )
    calls: list[bool] = []
    monkeypatch.setattr(
        main_window_module,
        "choose_and_import_nec",
        lambda *args: calls.append(True) or None,
    )
    monkeypatch.setattr(window, "_maybe_save_changes", lambda: False)
    window.import_nec_deck()
    assert calls == []

    monkeypatch.setattr(window, "_maybe_save_changes", lambda: True)

    def fail_import(*args: object) -> object:
        del args
        raise RuntimeError("bad deck")

    monkeypatch.setattr(main_window_module, "choose_and_import_nec", fail_import)
    window.import_nec_deck()
    assert errors == ["Could not import NEC deck: bad deck"]

    monkeypatch.setattr(main_window_module, "choose_and_import_nec", lambda *args: None)
    window.import_nec_deck()
    assert errors == ["Could not import NEC deck: bad deck"]

    assert window._project is not None
    imported = ImportedProject(project=window._project, warnings=("unknown card",))
    monkeypatch.setattr(
        main_window_module,
        "choose_and_import_nec",
        lambda *args: imported,
    )
    window.import_nec_deck()
    assert len(warnings) == 1
    assert "unknown card" in warnings[0]
    window._dirty = False


def test_import_mmana_file_cancel_failure_empty_and_warnings(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    warnings: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    monkeypatch.setattr(
        QMessageBox,
        "warning",
        lambda *args, **kwargs: warnings.append(args[2]) or QMessageBox.StandardButton.Ok,
    )
    calls: list[bool] = []
    monkeypatch.setattr(
        main_window_module,
        "choose_and_import_mmana",
        lambda *args: calls.append(True) or None,
    )
    monkeypatch.setattr(window, "_maybe_save_changes", lambda: False)
    window.import_mmana_file()
    assert calls == []

    monkeypatch.setattr(window, "_maybe_save_changes", lambda: True)

    def fail_import(*args: object) -> object:
        del args
        raise RuntimeError("bad mmana")

    monkeypatch.setattr(main_window_module, "choose_and_import_mmana", fail_import)
    window.import_mmana_file()
    assert errors == ["Could not import MMANA file: bad mmana"]

    monkeypatch.setattr(main_window_module, "choose_and_import_mmana", lambda *args: None)
    window.import_mmana_file()
    assert errors == ["Could not import MMANA file: bad mmana"]

    assert window._project is not None
    no_warnings = ImportedProject(project=window._project, warnings=())
    monkeypatch.setattr(
        main_window_module,
        "choose_and_import_mmana",
        lambda *args: no_warnings,
    )
    window.import_mmana_file()
    assert warnings == []

    with_warnings = ImportedProject(project=window._project, warnings=("ignored line",))
    monkeypatch.setattr(
        main_window_module,
        "choose_and_import_mmana",
        lambda *args: with_warnings,
    )
    window.import_mmana_file()
    assert len(warnings) == 1
    assert "ignored line" in warnings[0]
    window._dirty = False


@pytest.mark.parametrize("method_name", EXPORT_METHODS_REQUIRING_PROJECT)
def test_exports_without_project_report_error(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    method_name: str,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        getattr(window, method_name)()

    assert errors == ["No project is open."]


def test_result_export_requires_a_simulation_result(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)

    window.export_csv()

    assert errors == ["Simulate the current design before exporting."]


def test_run_export_handles_none_export_failure_and_exception(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    window._last_status_key = "status.ready"

    window._run_export(lambda: None)
    assert window._last_status_key == "status.ready"

    def fail_export() -> Path | None:
        raise ExportFailure("error.export", detail="disk full")

    window._run_export(fail_export)
    assert errors == ["Could not export: disk full"]
    assert window._last_status_key == "status.ready"

    def fail_generic() -> Path | None:
        raise RuntimeError("unexpected")

    window._run_export(fail_generic)
    assert errors == [
        "Could not export: disk full",
        "Could not export: unexpected",
    ]
    assert window._last_status_key == "status.ready"

    target = Path("result.csv")
    window._run_export(lambda: target)
    assert window._last_status_key == "status.exported"


def test_nec_deck_reports_invalid_form_and_missing_exporter(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)

        def fail_apply() -> object:
            raise ValueError("invalid form")

        patch.setattr(window, "_apply_fields", fail_apply)
        assert window._current_nec_deck() is None
    assert errors == ["Invalid design: invalid form"]

    original_exporter = window._nec_deck_exporter
    try:
        window._nec_deck_exporter = None
        window.copy_nec_deck()
        assert errors[-1] == "Could not export: NEC deck export is not configured"
    finally:
        window._nec_deck_exporter = original_exporter


def test_nec_deck_handles_missing_solver_and_version_failure(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", None)
        data = window._current_nec_deck()
    assert data is not None
    assert "CM AntennaDesk NEC-2 export" in data[2]

    assert window._solver is not None

    def fail_version() -> object:
        raise RuntimeError("version unavailable")

    monkeypatch.setattr(window._solver, "version", fail_version)
    data = window._current_nec_deck()
    assert data is not None
    assert "CM AntennaDesk NEC-2 export" in data[2]
