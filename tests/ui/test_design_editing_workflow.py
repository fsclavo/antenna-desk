# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error, cancel, and validation paths for design-editing workflows."""

from __future__ import annotations

import pytest
from main_window_support import use_parameters
from PySide6.QtWidgets import QDialog

from antennadesk.domain.antennas.custom import CustomAntennaParameters
from antennadesk.domain.design.reference_library import REFERENCE_DESIGNS
from antennadesk.ui import design_editing_workflow
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui.main_window import MainWindow
from support.family_factories import PARAMETER_FACTORIES

_DIPOLE_REFERENCE = next(design for design in REFERENCE_DESIGNS if design.key == "arrl_dipole_40m")


def test_convert_to_custom_wires_missing_project_custom_and_failure(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.convert_to_custom_wires()
    assert errors == ["No project is open."]

    class FailingCustomParameters:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs
            raise ValueError("bad custom parameters")

    with monkeypatch.context() as patch:
        patch.setattr(
            design_editing_workflow,
            "CustomAntennaParameters",
            FailingCustomParameters,
        )
        window.convert_to_custom_wires()
    assert errors[-1] == "Invalid design: bad custom parameters"

    custom = PARAMETER_FACTORIES[CustomAntennaParameters]()
    use_parameters(window, custom)
    window.convert_to_custom_wires()
    assert errors[-1] == "Invalid design: bad custom parameters"
    assert window._dirty is False


def test_edit_custom_wires_missing_project_non_custom_cancel_error_and_success(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.edit_custom_wires()
    assert errors == ["No project is open."]

    window.edit_custom_wires()
    assert errors[-1] == window._translator.t("error.not_custom")

    custom = PARAMETER_FACTORIES[CustomAntennaParameters]()
    use_parameters(window, custom)

    class RejectDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(main_window_module, "CustomAntennaDialog", RejectDialog)
    window.edit_custom_wires()
    assert errors[-1] == window._translator.t("error.not_custom")
    assert window._dirty is False

    class AcceptedDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def result_parameters(self) -> object:
            return custom

    monkeypatch.setattr(main_window_module, "CustomAntennaDialog", AcceptedDialog)
    window.edit_custom_wires()
    assert window._dirty is True
    window._dirty = False

    class ErrorDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def result_parameters(self) -> object:
            raise ValueError("bad custom edit")

    monkeypatch.setattr(main_window_module, "CustomAntennaDialog", ErrorDialog)
    window.edit_custom_wires()
    assert errors[-1] == "Invalid design: bad custom edit"
    window._dirty = False


def test_reference_library_cancel_no_selection_band_plan_error_and_create_failure(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)

    class FakeLibraryDialog:
        constructed = False
        selected: object | None = None

        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs
            type(self).constructed = True

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def selected_reference(self) -> object | None:
            return type(self).selected

        def simulate_after_open(self) -> bool:
            return False

    monkeypatch.setattr(
        main_window_module,
        "ReferenceLibraryDialog",
        FakeLibraryDialog,
    )
    with monkeypatch.context() as patch:
        patch.setattr(window, "_maybe_save_changes", lambda: False)
        window.show_reference_library()
    assert FakeLibraryDialog.constructed is False
    assert errors == []

    FakeLibraryDialog.selected = None
    window.show_reference_library()
    assert errors == []

    FakeLibraryDialog.selected = _DIPOLE_REFERENCE

    def fail_band_plan(parameters: object) -> object:
        del parameters
        raise ValueError("bad band plan")

    with monkeypatch.context() as patch:
        patch.setattr(
            design_editing_workflow,
            "default_band_plan",
            fail_band_plan,
        )
        window.show_reference_library()
    assert errors[-1] == "Invalid design: bad band plan"

    with monkeypatch.context() as patch:
        patch.setattr(
            window,
            "_create_project_from_parameters",
            lambda *args, **kwargs: False,
        )
        window.show_reference_library()
    assert errors[-1] == "Invalid design: bad band plan"


def test_antenna_advisor_cancel_rejected_and_no_selection(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    selected: list[str] = []
    monkeypatch.setattr(window, "new_antenna_from_key", selected.append)

    class FakeAdvisorDialog:
        constructed = False
        decision = QDialog.DialogCode.Accepted
        key: str | None = None

        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs
            type(self).constructed = True

        def exec(self) -> QDialog.DialogCode:
            return type(self).decision

        def selected_catalog_key(self) -> str | None:
            return type(self).key

    monkeypatch.setattr(
        main_window_module,
        "AntennaAdvisorDialog",
        FakeAdvisorDialog,
    )
    with monkeypatch.context() as patch:
        patch.setattr(window, "_maybe_save_changes", lambda: False)
        window.show_antenna_advisor()
    assert FakeAdvisorDialog.constructed is False

    FakeAdvisorDialog.decision = QDialog.DialogCode.Rejected
    window.show_antenna_advisor()
    assert FakeAdvisorDialog.constructed is True
    assert selected == []

    FakeAdvisorDialog.decision = QDialog.DialogCode.Accepted
    FakeAdvisorDialog.key = None
    window.show_antenna_advisor()
    assert selected == []
    assert window._dirty is False
