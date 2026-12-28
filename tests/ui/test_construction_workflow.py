# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error, cancel, and preflight-dispatch paths for construction workflows."""

from __future__ import annotations

from types import SimpleNamespace

import pytest
from PySide6.QtWidgets import QDialog

from antennadesk.domain.design.preflight import PreflightAction
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui.main_window import MainWindow


def test_loads_and_lines_validation_and_cancel(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.edit_loads()
        window.edit_transmission_lines()
    assert errors == ["No project is open.", "No project is open."]

    def fail_apply() -> object:
        raise ValueError("invalid form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        window.edit_loads()
        window.edit_transmission_lines()
    assert errors[-2:] == ["Invalid design: invalid form", "Invalid design: invalid form"]

    class RejectLoadsDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    class RejectLinesDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(main_window_module, "LoadsDialog", RejectLoadsDialog)
    monkeypatch.setattr(
        main_window_module,
        "TransmissionLinesDialog",
        RejectLinesDialog,
    )
    window.edit_loads()
    window.edit_transmission_lines()
    assert errors[-2:] == ["Invalid design: invalid form", "Invalid design: invalid form"]
    assert window._dirty is False


def test_preflight_report_missing_project_and_dialog_paths(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        assert window._preflight_report_for_current_design() is None
        window.show_preflight()
    assert errors == ["No project is open."]

    def fail_apply() -> object:
        raise ValueError("invalid form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        window.show_preflight()
    assert errors[-1] == "Invalid design: invalid form"

    with monkeypatch.context() as patch:
        patch.setattr(window, "_preflight_runner", None)
        window.show_preflight()
    assert errors[-1] == window._translator.t("error.no_project")
    assert window._dirty is False


def test_preflight_action_none_unknown_and_missing_current_widget(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    focused: list[str] = []
    monkeypatch.setattr(
        window._design_panel,
        "setFocus",
        lambda: focused.append("panel"),
    )
    monkeypatch.setattr(
        window,
        "_design_stack",
        SimpleNamespace(currentWidget=lambda: None),
    )
    window._handle_preflight_action(PreflightAction.NONE)
    assert focused == []

    window._handle_preflight_action(object())  # type: ignore[arg-type]
    assert focused == ["panel"]


def test_construction_record_and_bom_error_and_cancel(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.edit_construction_record()
        window.edit_bom_costs()
    assert errors == ["No project is open.", "No project is open."]

    def fail_apply() -> object:
        raise ValueError("invalid form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        window.edit_bom_costs()
    assert errors[-1] == "Invalid design: invalid form"

    class RejectDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(
        main_window_module,
        "ConstructionRecordDialog",
        RejectDialog,
    )
    monkeypatch.setattr(main_window_module, "BomCostsDialog", RejectDialog)
    window.edit_construction_record()
    window.edit_bom_costs()
    assert errors[-1] == "Invalid design: invalid form"
    assert window._dirty is False


def test_construction_sheet_errors_cancel_and_geometry_oserror(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.show_construction_sheet()
    assert errors == ["No project is open."]

    def fail_apply() -> object:
        raise ValueError("invalid form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        window.show_construction_sheet()
    assert errors[-1] == "Invalid design: invalid form"

    captured: dict[str, object] = {}

    class FakeConstructionDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args
            captured.update(kwargs)

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

    def fail_geometry() -> object:
        raise OSError("geometry unavailable")

    monkeypatch.setattr(
        main_window_module,
        "ConstructionDialog",
        FakeConstructionDialog,
    )
    monkeypatch.setattr(window._geometry, "construction_image", fail_geometry)
    monkeypatch.setattr(window._geometry, "construction_svg", fail_geometry)
    window.show_construction_sheet()

    assert captured["figure_image"] is None
    assert captured["auxiliary_image"] is None
    assert captured["isometric_image"] is None
    assert captured["auxiliary_kind"] is None
    assert captured["figure_svg"] is None
    assert captured["auxiliary_svg"] is None
    assert captured["isometric_svg"] is None
    assert window._project is not None
    assert window._design_id is not None
    assert window._design_id in window._workflow_construction_viewed
    assert window._dirty is False
