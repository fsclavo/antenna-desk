# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error, cancel, and unsupported paths for frequency design workflows."""

from __future__ import annotations

import pytest
from PySide6.QtWidgets import QDialog

from antennadesk.ui import frequency_design_workflow
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui.main_window import MainWindow


def test_design_from_frequency_errors_and_cancel(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.design_from_frequency()
    assert errors == ["No project is open."]

    def fail_apply() -> object:
        raise ValueError("invalid form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        window.design_from_frequency()
    assert errors[-1] == "Invalid design: invalid form"

    with monkeypatch.context() as patch:
        patch.setattr(
            frequency_design_workflow,
            "supports_estimation",
            lambda parameters: False,
        )
        window.design_from_frequency()
    assert errors[-1] == window._translator.t("design_from_frequency.unsupported")

    class RejectDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(
        main_window_module,
        "DesignFromFrequencyDialog",
        RejectDialog,
    )
    window.design_from_frequency()
    assert errors[-1] == window._translator.t("design_from_frequency.unsupported")
    assert window._dirty is False


def test_scale_geometry_errors_cancel_and_failure(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.scale_geometry_to_frequency()
    assert errors == ["No project is open."]

    def fail_apply() -> object:
        raise ValueError("invalid form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        window.scale_geometry_to_frequency()
    assert errors[-1] == "Invalid design: invalid form"

    with monkeypatch.context() as patch:
        patch.setattr(
            frequency_design_workflow,
            "supports_frequency_scaling",
            lambda parameters: False,
        )
        window.scale_geometry_to_frequency()
    assert errors[-1] == window._translator.t("scale_frequency.unsupported")

    class RejectDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(main_window_module, "ScaleFrequencyDialog", RejectDialog)
    window.scale_geometry_to_frequency()
    assert errors[-1] == window._translator.t("scale_frequency.unsupported")

    class AcceptDialog(RejectDialog):
        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def target_frequency_hz(self) -> float:
            return 14_100_000.0

    def fail_scale(parameters: object, frequency_hz: float) -> object:
        del parameters, frequency_hz
        raise ValueError("bad scale")

    monkeypatch.setattr(main_window_module, "ScaleFrequencyDialog", AcceptDialog)
    monkeypatch.setattr(
        frequency_design_workflow,
        "scaled_to_frequency",
        fail_scale,
    )
    window.scale_geometry_to_frequency()
    assert errors[-1] == "Invalid design: bad scale"
    assert window._dirty is False
