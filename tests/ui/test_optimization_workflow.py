# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error, cancel, and fallback paths for optimization workflows."""

from __future__ import annotations

import pytest
from main_window_support import use_parameters
from PySide6.QtWidgets import QDialog

from antennadesk.domain.antennas.custom import CustomAntennaParameters
from antennadesk.domain.antennas.fan_dipole import FanDipoleParameters
from antennadesk.domain.antennas.inverted_v import InvertedVParameters
from antennadesk.domain.antennas.loop import LoopParameters
from antennadesk.domain.antennas.moxon import MoxonParameters
from antennadesk.domain.antennas.ocfd import OCFDParameters
from antennadesk.domain.antennas.ringo import RingoParameters
from antennadesk.domain.antennas.vertical import VerticalParameters
from antennadesk.domain.antennas.yagi import YagiParameters
from antennadesk.domain.antennas.zs6bkw import zs6bkw_parameters
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui import optimization_actions as optimization_actions_module
from antennadesk.ui import optimization_workflow
from antennadesk.ui.main_window import MainWindow
from support.family_factories import PARAMETER_FACTORIES

ELEMENT_METHODS = (
    "optimize_yagi_elements",
    "optimize_fan_dipole_elements",
    "optimize_moxon_elements",
    "optimize_loop_elements",
    "optimize_vertical_elements",
    "optimize_inverted_v_elements",
    "optimize_ringo_elements",
    "optimize_zs6bkw_elements",
)


def test_prepare_optimization_validation_errors(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        assert window._prepare_optimization() is None
    assert errors == ["No project is open."]

    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", None)
        assert window._prepare_optimization() is None
    assert errors == [
        "No project is open.",
        window._translator.t("error.solver"),
    ]

    def fail_apply() -> object:
        raise ValueError("invalid form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        assert window._prepare_optimization() is None
    assert errors[-1] == "Invalid design: invalid form"


def test_optimize_current_design_validation_and_apply_failure(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.optimize_current_design()
    assert errors == ["No project is open."]

    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", None)
        window.optimize_current_design()
    assert errors[-1] == window._translator.t("error.solver")

    def fail_apply() -> object:
        raise ValueError("invalid form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        window.optimize_current_design()
    assert errors[-1] == "Invalid design: invalid form"

    with monkeypatch.context() as patch:
        patch.setattr(optimization_workflow, "adapter_for", lambda parameters: None)
        window.optimize_current_design()
    assert errors[-1] == window._translator.t("optimize.unavailable.unsupported")

    assert window._project is not None
    parameters = window._project.designs[0].parameters
    with monkeypatch.context() as patch:
        patch.setattr(
            main_window_module,
            "run_family_optimization_dialog",
            lambda *args, **kwargs: (parameters, None),
        )
        patch.setattr(window, "_apply_fields", fail_apply)
        window.optimize_current_design()
    assert errors[-1] == "Invalid design: invalid form"
    window._form_dirty = False
    window._dirty = False


def test_optimize_current_design_hexbeam_unknown_target_falls_back(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from antennadesk.domain.antennas.hexbeam import (
        published_hexbeam_multiband_parameters,
    )
    from antennadesk.domain.optimization.registry import (
        optimizer_availability as real_availability,
    )

    parameters = published_hexbeam_multiband_parameters(labels=("20m", "15m", "10m"))
    use_parameters(window, parameters)

    def fallback_availability(
        parameters: object,
        *,
        hexbeam_band: str | None = None,
    ) -> object:
        if hexbeam_band == "missing":
            hexbeam_band = "20m"
        return real_availability(parameters, hexbeam_band=hexbeam_band)  # type: ignore[arg-type]

    monkeypatch.setattr(
        optimization_workflow,
        "optimizer_availability",
        fallback_availability,
    )
    monkeypatch.setattr(window, "_optimizer_hexbeam_band", lambda parameters: "missing")
    monkeypatch.setattr(
        main_window_module,
        "run_family_optimization_dialog",
        lambda *args, **kwargs: None,
    )
    window.optimize_current_design()
    assert window._dirty is False


def test_optimize_length_prepare_cancel_adapter_fallback_and_error(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.optimize_length()
    assert errors == ["No project is open."]

    class RejectDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(
        optimization_actions_module,
        "OptimizationDialog",
        RejectDialog,
    )
    window.optimize_length()
    assert errors == ["No project is open."]

    class AcceptedDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def selected_dimension_m(self) -> float:
            return 19.8

    monkeypatch.setattr(
        optimization_actions_module,
        "OptimizationDialog",
        AcceptedDialog,
    )
    simulations: list[bool] = []
    monkeypatch.setattr(window, "simulate", lambda: simulations.append(True))
    with monkeypatch.context() as patch:
        patch.setattr(optimization_workflow, "adapter_for", lambda parameters: None)
        window.optimize_length()
    assert simulations == [True]
    assert errors == ["No project is open."]
    window._form_dirty = False
    window._dirty = False

    def fail_apply() -> object:
        raise ValueError("invalid form")

    monkeypatch.setattr(window, "_apply_fields", fail_apply)
    window.optimize_length()
    assert errors[-1] == "Invalid design: invalid form"
    window._form_dirty = False
    window._dirty = False


def test_synthesize_dimensions_prepare_family_cancel_adapter_and_error(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.synthesize_dimensions()
    assert errors == ["No project is open."]

    window.synthesize_dimensions()
    assert errors == ["No project is open."]

    use_parameters(window, PARAMETER_FACTORIES[OCFDParameters]())
    assert window._project is not None
    parameters = window._project.designs[0].parameters

    class RejectDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(
        optimization_actions_module,
        "SynthesisDialog",
        RejectDialog,
    )
    window.synthesize_dimensions()
    assert errors == ["No project is open."]

    class AcceptedDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def selected_parameters(self) -> object:
            return parameters

    monkeypatch.setattr(
        optimization_actions_module,
        "SynthesisDialog",
        AcceptedDialog,
    )
    with monkeypatch.context() as patch:
        patch.setattr(optimization_workflow, "adapter_for", lambda selected: None)
        window.synthesize_dimensions()
    assert errors == ["No project is open."]

    def fail_apply() -> object:
        raise ValueError("invalid form")

    monkeypatch.setattr(window, "_apply_fields", fail_apply)
    window.synthesize_dimensions()
    assert errors[-1] == "Invalid design: invalid form"
    window._form_dirty = False
    window._dirty = False


def test_element_optimizers_prepare_and_wrong_family_paths(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        for method_name in ELEMENT_METHODS:
            getattr(window, method_name)()
    assert errors == ["No project is open."] * len(ELEMENT_METHODS)

    for method_name in ELEMENT_METHODS:
        getattr(window, method_name)()
    assert errors == ["No project is open."] * len(ELEMENT_METHODS)


@pytest.mark.parametrize(
    ("method_name", "parameters_factory"),
    [
        ("optimize_yagi_elements", PARAMETER_FACTORIES[YagiParameters]),
        ("optimize_fan_dipole_elements", PARAMETER_FACTORIES[FanDipoleParameters]),
        ("optimize_moxon_elements", PARAMETER_FACTORIES[MoxonParameters]),
        ("optimize_loop_elements", PARAMETER_FACTORIES[LoopParameters]),
        ("optimize_vertical_elements", PARAMETER_FACTORIES[VerticalParameters]),
        ("optimize_inverted_v_elements", PARAMETER_FACTORIES[InvertedVParameters]),
        ("optimize_ringo_elements", PARAMETER_FACTORIES[RingoParameters]),
    ],
)
def test_element_optimizer_cancel_and_apply_failure_paths(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    method_name: str,
    parameters_factory: object,
) -> None:
    factory = parameters_factory
    assert callable(factory)
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    use_parameters(window, factory())

    monkeypatch.setattr(main_window_module, method_name, lambda *args, **kwargs: None)
    getattr(window, method_name)()
    assert errors == []

    if method_name not in {
        "optimize_yagi_elements",
        "optimize_fan_dipole_elements",
        "optimize_moxon_elements",
    }:
        return

    assert window._project is not None
    parameters = window._project.designs[0].parameters
    monkeypatch.setattr(
        main_window_module,
        method_name,
        lambda *args, _parameters=parameters, **kwargs: _parameters,
    )
    if method_name == "optimize_fan_dipole_elements":
        simulations: list[bool] = []
        monkeypatch.setattr(window, "simulate", lambda: simulations.append(True))
        getattr(window, method_name)()
        assert simulations == [True]
        window._form_dirty = False
        window._dirty = False

    def fail_apply() -> object:
        raise ValueError("invalid form")

    monkeypatch.setattr(window, "_apply_fields", fail_apply)
    getattr(window, method_name)()
    assert errors[-1] == "Invalid design: invalid form"
    window._form_dirty = False
    window._dirty = False


def test_zs6bkw_optimizer_non_generator_and_missing_project_after_selection(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    use_parameters(window, PARAMETER_FACTORIES[CustomAntennaParameters]())
    monkeypatch.setattr(
        main_window_module,
        "optimize_zs6bkw_elements",
        lambda *args, **kwargs: None,
    )
    window.optimize_zs6bkw_elements()
    assert window._dirty is False

    use_parameters(window, zs6bkw_parameters())
    assert window._project is not None
    original_project = window._project
    parameters = original_project.designs[0].parameters

    monkeypatch.setattr(
        main_window_module,
        "optimize_zs6bkw_elements",
        lambda *args, **kwargs: None,
    )
    window.optimize_zs6bkw_elements()
    assert window._dirty is False

    def clear_project(*args: object, **kwargs: object) -> object:
        del args, kwargs
        window._project = None
        return parameters

    monkeypatch.setattr(main_window_module, "optimize_zs6bkw_elements", clear_project)
    window.optimize_zs6bkw_elements()
    assert window._project is None
    window._project = original_project
    window._dirty = False
