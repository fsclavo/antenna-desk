# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error, guard, and launch paths for simulation workflows."""

from __future__ import annotations

from types import SimpleNamespace

import pytest
from helpers import wait_for_condition
from main_window_support import use_parameters
from PySide6.QtWidgets import QDialog, QMessageBox

from antennadesk.domain.antennas.cobweb import CobwebParameters
from antennadesk.domain.antennas.eggbeater import EggbeaterParameters
from antennadesk.domain.antennas.fan_dipole import FanDipoleParameters, FanElement
from antennadesk.domain.antennas.trapped_vertical import TrappedVerticalParameters
from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters
from antennadesk.domain.design.band_plan import BandPlan, BandSelection, default_band_plan
from antennadesk.domain.simulation.bands import amateur_band_by_id
from antennadesk.persistence.constants import PROJECT_SIZE_WARNING_BYTES
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui import simulation_workflow
from antennadesk.ui.main_window import MainWindow
from support.family_factories import PARAMETER_FACTORIES


def _plan() -> BandPlan:
    band = amateur_band_by_id("40m")
    assert band is not None
    return BandPlan((BandSelection(band, 5),))


class _FakeProgress:
    def __init__(self) -> None:
        self.slots: list[object] = []

    def connect(self, slot: object) -> None:
        self.slots.append(slot)


class _FakeWorker:
    def __init__(self, *args: object, **kwargs: object) -> None:
        self.args = args
        self.kwargs = kwargs
        self.progress = _FakeProgress()


class _FakeRunner:
    is_running = False

    def __init__(self) -> None:
        self.started: list[tuple[object, object]] = []

    def start(self, worker: object, *, cancel: object = None) -> None:
        self.started.append((worker, cancel))

    def close(self, timeout_ms: int = 0) -> None:
        del timeout_ms


def _cleanup_band_analysis(window: MainWindow) -> None:
    window._simulating = False
    window._cancel_token = None
    window._active_task = None
    window._band_analysis_design_id = None
    window._finish_progress()
    window._dirty = False


def test_simulation_phase_updates_and_ignores_inactive_progress(
    window: MainWindow,
) -> None:
    window._task_progress.begin_indeterminate("progress.preparing")
    window._on_simulation_phase("running")
    window._on_simulation_phase("processing")
    window._on_simulation_phase("other")
    window._task_progress.reset()
    window._on_simulation_phase("running")


def test_simulate_guards_missing_solver_and_invalid_form(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_simulating", True)
        window.simulate()
    assert errors == []

    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", None)
        window.simulate()
    assert errors == [window._translator.t("error.solver")]

    assert window._project is not None
    project = window._project
    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", None)
        patch.setattr(window, "_apply_fields", lambda: project)
        window.simulate()
    assert errors[-1] == "Invalid design: No project is open."
    assert window._dirty is False


def test_simulate_yagi_mismatch_declined_and_fan_single_band(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    project = window._project
    design = project.designs[0]
    mismatch = YagiParameters(
        frequency_hz=14_100_000.0,
        elements=(
            YagiElement(position_m=0.0, length_m=0.001, radius_m=0.001),
            YagiElement(position_m=0.05, length_m=0.001, radius_m=0.001),
        ),
        height_m=10.0,
    )
    mismatched_project = project.with_design(
        design.with_parameters(mismatch),
        updated_at=project.updated_at,
    )
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_apply_fields", lambda: mismatched_project)
        patch.setattr(
            QMessageBox,
            "question",
            lambda *args, **kwargs: QMessageBox.StandardButton.No,
        )
        window.simulate()
    assert window._simulating is False

    with monkeypatch.context() as patch:
        patch.setattr(window, "_apply_fields", lambda: mismatched_project)
        patch.setattr(
            QMessageBox,
            "question",
            lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
        )
        window.simulate()
    if window._simulating:
        wait_for_condition(
            lambda: not window._simulating and not window._runner.is_running,
            timeout_ms=5_000,
        )
    window._dirty = False

    parameters = FanDipoleParameters(
        frequency_hz=7_100_000.0,
        elements=(FanElement(length_m=20.0, included_angle_deg=120.0),),
        apex_height_m=10.0,
    )
    use_parameters(window, parameters)
    window.simulate()
    wait_for_condition(
        lambda: not window._simulating and not window._runner.is_running,
        timeout_ms=5_000,
    )
    assert window._last_result is not None
    window._dirty = False


def test_convergence_and_analyze_bands_guard_paths(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_simulating", True)
        window.run_convergence_study()
        window.analyze_bands()
    assert errors == []

    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", None)
        window.run_convergence_study()
        window.analyze_bands()
    assert errors == [window._translator.t("error.solver")] * 2

    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.run_convergence_study()
    assert errors[-1] == window._translator.t("error.no_project")

    def fail_apply() -> object:
        raise ValueError("invalid form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        window.run_convergence_study()
    assert errors[-1] == "Invalid design: invalid form"

    assert window._project is not None
    project = window._project
    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", None)
        patch.setattr(window, "_apply_fields", lambda: project)
        window.analyze_bands()
    assert errors[-1] == "Invalid design: No project is open."

    class RejectDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(main_window_module, "BandAnalysisDialog", RejectDialog)
    window.analyze_bands()
    assert errors[-1] == "Invalid design: No project is open."

    class EmptyPlanDialog(RejectDialog):
        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def plan(self) -> BandPlan:
            return BandPlan(())

        def workers(self) -> int:
            return 1

    monkeypatch.setattr(main_window_module, "BandAnalysisDialog", EmptyPlanDialog)
    window.analyze_bands()
    assert window._simulating is False
    window._dirty = False


def test_start_band_analysis_guards_project_none_and_same_plan(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    design = window._project.designs[0]
    plan = _plan()
    window._start_band_analysis(design, BandPlan(()))
    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", None)
        window._start_band_analysis(design, plan)

    shown: list[object] = []
    monkeypatch.setattr(window, "_show_solver_policy_errors", shown.append)
    monkeypatch.setattr(
        simulation_workflow,
        "solver_policy_errors",
        lambda *args: (object(),),
    )
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window._start_band_analysis(design, plan)
    assert len(shown) == 1

    current = window._project.designs[0]
    updated = window._project.with_design(
        current.with_band_plan(plan),
        updated_at=window._project.updated_at,
    )
    monkeypatch.setattr(window, "_project", updated)
    shown.clear()
    window._start_band_analysis(design, plan)
    assert len(shown) == 1
    window._dirty = False


@pytest.mark.parametrize(
    "factory",
    [
        PARAMETER_FACTORIES[CobwebParameters],
        PARAMETER_FACTORIES[TrappedVerticalParameters],
        PARAMETER_FACTORIES[EggbeaterParameters],
    ],
)
def test_start_band_analysis_typed_family_specs(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    factory: object,
) -> None:
    assert callable(factory)
    parameters = factory()
    use_parameters(window, parameters)
    assert window._project is not None
    design = window._project.designs[0]
    default_plan = default_band_plan(parameters).plan
    assert default_plan.selections
    plan = BandPlan((default_plan.selections[0],))
    shown: list[object] = []
    monkeypatch.setattr(window, "_show_solver_policy_errors", shown.append)
    monkeypatch.setattr(
        simulation_workflow,
        "solver_policy_errors",
        lambda *args: (object(),),
    )

    window._start_band_analysis(design, plan)
    assert len(shown) == 1
    window._dirty = False


def test_start_band_analysis_without_budget_starts_worker(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    design = window._project.designs[0]
    runner = _FakeRunner()
    monkeypatch.setattr(window, "_runner", runner)
    monkeypatch.setattr(main_window_module, "BandAnalysisWorker", _FakeWorker)
    monkeypatch.setattr(
        window,
        "_fit_band_specs_to_budget",
        lambda model, specs: (specs, None),
    )
    window._start_band_analysis(design, _plan())
    try:
        assert len(runner.started) == 1
        assert window._simulating is True
        assert window._last_status_key == "status.analyzing_bands"
    finally:
        _cleanup_band_analysis(window)


def test_start_band_analysis_warning_accepted_starts_worker(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    design = window._project.designs[0]
    runner = _FakeRunner()
    monkeypatch.setattr(window, "_runner", runner)
    monkeypatch.setattr(main_window_module, "BandAnalysisWorker", _FakeWorker)
    budget = SimpleNamespace(
        estimated_project_bytes=PROJECT_SIZE_WARNING_BYTES + 1,
    )
    monkeypatch.setattr(
        window,
        "_fit_band_specs_to_budget",
        lambda model, specs: (specs, budget),
    )
    warnings: list[bool] = []
    monkeypatch.setattr(
        QMessageBox,
        "warning",
        lambda *args, **kwargs: warnings.append(True) or QMessageBox.StandardButton.Yes,
    )
    window._start_band_analysis(design, _plan())
    try:
        assert warnings == [True]
        assert len(runner.started) == 1
    finally:
        _cleanup_band_analysis(window)
