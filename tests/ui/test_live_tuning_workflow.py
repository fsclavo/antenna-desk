# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error, cancel, and callback paths for live tuning and About workflows."""

from __future__ import annotations

from dataclasses import replace

import pytest
from helpers import make_completed_result
from PySide6.QtWidgets import QMessageBox

from antennadesk import __version__
from antennadesk.ui import live_tuning_workflow
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui.main_window import MainWindow


def test_show_live_tuning_validation_unsupported_and_success(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.show_live_tuning()
    assert errors == ["No project is open."]

    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", None)
        window.show_live_tuning()
    assert errors[-1] == window._translator.t("error.solver")

    def fail_apply() -> object:
        raise ValueError("invalid form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        window.show_live_tuning()
    assert errors[-1] == "Invalid design: invalid form"

    with monkeypatch.context() as patch:
        patch.setattr(
            live_tuning_workflow,
            "managed_dimensions",
            lambda parameters: (),
        )
        window.show_live_tuning()
    assert errors[-1] == window._translator.t("live.unsupported")

    captured: list[object] = []

    class FakeDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            captured.append((args, kwargs))

        def exec(self) -> int:
            return 1

    monkeypatch.setattr(main_window_module, "LiveTuningDialog", FakeDialog)
    simulations: list[bool] = []
    monkeypatch.setattr(window, "simulate", lambda: simulations.append(True))
    window.show_live_tuning()

    assert len(captured) == 1
    args, kwargs = captured[0]
    assert isinstance(args, tuple)
    assert isinstance(kwargs, dict)
    callback = args[4]
    assert callable(callback)
    assert window._project is not None
    design = window._project.designs[0]
    callback(replace(design.parameters, total_length_m=19.5))
    assert simulations == [True]
    assert window._dirty is True
    window._dirty = False


def test_apply_live_tuning_guards_and_success(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    design = window._project.designs[0]
    parameters = design.parameters
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        with pytest.raises(ValueError, match=r"No project is open\."):
            window._apply_live_tuning(design, parameters)

    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", None)
        with pytest.raises(ValueError, match=r"No project is open\."):
            window._apply_live_tuning(design, parameters)

    with monkeypatch.context() as patch:
        patch.setattr(window, "_simulating", True)
        with pytest.raises(ValueError, match="Wait"):
            window._apply_live_tuning(design, parameters)

    simulations: list[bool] = []
    monkeypatch.setattr(window, "simulate", lambda: simulations.append(True))
    updated = replace(parameters, total_length_m=19.25)
    window._apply_live_tuning(design, updated)
    assert simulations == [True]
    assert window._project.designs[0].parameters == updated
    assert window._last_status_key == "status.design_changed"
    assert window._dirty is True
    window._dirty = False


def test_show_tuner_matchability_missing_result_and_dialog(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    monkeypatch.setattr(window, "_last_result", None)
    window.show_tuner_matchability()
    assert errors == [window._translator.t("error.no_result")]

    result = make_completed_result()
    captured: list[tuple[object, ...]] = []

    class FakeDialog:
        def __init__(self, *args: object) -> None:
            captured.append(args)

        def exec(self) -> int:
            return 1

    monkeypatch.setattr(main_window_module, "TunerMatchDialog", FakeDialog)
    monkeypatch.setattr(window, "_last_result", result)
    window.show_tuner_matchability()
    assert len(captured) == 1
    assert captured[0][0] == window._translator
    assert captured[0][1] is result
    assert captured[0][2] == window


def test_show_about_uses_version_and_translator(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    about_calls: list[tuple[object, ...]] = []
    monkeypatch.setattr(
        QMessageBox,
        "about",
        lambda *args, **kwargs: about_calls.append(args),
    )
    window.show_about()
    assert about_calls == [
        (
            window,
            window._translator.t("app.title"),
            window._translator.t("app.about", version=__version__),
        )
    ]
