# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Simulation launch, band-analysis launch, and convergence-study workflows."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import replace
from typing import TYPE_CHECKING, Any, Literal

from PySide6.QtWidgets import QDialog, QMessageBox

from ..application.cancellation import EventCancelToken
from ..application.discretization import resolve_model_quality
from ..application.project_limits import (
    MAX_PROJECT_SIZE_BYTES,
    PROJECT_SIZE_WARNING_BYTES,
)
from ..application.solver_policy import solver_policy_errors
from ..application.use_cases.analyze_bands import BandSimulationRequest
from ..domain.antennas.cobweb import CobwebParameters
from ..domain.antennas.eggbeater import EggbeaterParameters
from ..domain.antennas.fan_dipole import FanDipoleParameters
from ..domain.antennas.hexbeam import HexbeamParameters
from ..domain.antennas.trapped_vertical import TrappedVerticalParameters
from ..domain.antennas.yagi import YagiParameters, yagi_element_length_mismatch
from ..domain.common.time import utc_now
from ..domain.design.band_plan import BandPlan, default_band_plan
from ..domain.projects.project import DesignVariant
from .dialogs.band_analysis_dialog import BandAnalysisDialog
from .dialogs.convergence_dialog import ConvergenceDialog
from .widgets.task_progress import TaskProgressState

if TYPE_CHECKING:
    from .main_window import MainWindow


def project_size_action(estimated_bytes: int) -> Literal["ok", "warn", "block"]:
    """Classify an estimated compressed project size before a long run."""

    if estimated_bytes > MAX_PROJECT_SIZE_BYTES:
        return "block"
    if estimated_bytes > PROJECT_SIZE_WARNING_BYTES:
        return "warn"
    return "ok"


def _on_simulation_phase(
    window: MainWindow,
    phase: str,
) -> None:
    if window._task_progress.state is not TaskProgressState.RUNNING:
        return
    if phase == "running":
        window._task_progress.set_text_key(
            "progress.running_solver",
            solver=window._active_solver_short_name(),
        )
    elif phase == "processing":
        window._task_progress.set_text_key("progress.processing")


def simulate(
    window: MainWindow,
    *,
    worker_service: Callable[..., Any],
) -> None:
    if window._simulating:
        return
    if window._solver is None:
        window._show_error(window._translator.t("error.solver"))
        return
    design_dirty_before = window._design_dirty
    autosave_pending_before = window._autosave_pending
    try:
        project = window._apply_fields()
        window._design_dirty = design_dirty_before
        window._autosave_pending = autosave_pending_before
        if not design_dirty_before:
            window._recovery_controller.stop_debounce()
        if window._design_id is None:
            raise ValueError(window._translator.t("error.no_project"))
        design = project.design_by_id(window._design_id)
        if isinstance(design.parameters, YagiParameters) and yagi_element_length_mismatch(
            design.parameters
        ):
            answer = QMessageBox.question(
                window,
                window._translator.t("dialog.yagi_mismatch_title"),
                window._translator.t("dialog.yagi_mismatch_message"),
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No,
            )
            if answer != QMessageBox.StandardButton.Yes:
                return
        if (
            isinstance(design.parameters, FanDipoleParameters)
            and window._sweep_mode.currentData() != "custom"
        ):
            fan_plan = default_band_plan(design.parameters).plan
            if len(fan_plan) > 1:
                window._start_band_analysis(design, fan_plan)
                return
        spec = window._apply_sweep_override(design, window._base_simulation_spec(design))
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return

    model = window._simulation_model(design)
    spec = window._with_project_chain(design.parameters, spec)
    policy_errors = solver_policy_errors(model, spec, window._solver)
    if policy_errors:
        window._pending_pattern_diagnostic = None
        window._show_solver_policy_errors(policy_errors)
        return
    spec = window._fit_spec_to_budget(model, spec)

    window._last_result = None
    window._results.set_result(None)
    window._simulation_design_id = window._design_id
    window._cancel_token = EventCancelToken()
    window._simulating = True
    window._last_status_key = "status.simulating"
    window._update_actions()
    window._update_status_text()
    window._start_indeterminate_progress("progress.preparing")

    worker = worker_service(
        window._solver,
        model,
        spec,
        window._cancel_token,
    )
    worker.phase.connect(window._on_simulation_phase)
    window._active_task = "simulation"
    window._runner.start(worker, cancel=window._cancel_token)


def run_convergence_study(
    window: MainWindow,
    *,
    dialog_service: type[ConvergenceDialog],
) -> None:
    if window._simulating:
        return
    if window._solver is None:
        window._show_error(window._translator.t("error.solver"))
        return
    if window._project is None or window._design_id is None:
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
    design = window._project.design_by_id(window._design_id)
    spec = window._with_project_chain(
        design.parameters,
        window._base_simulation_spec(design),
    )
    dialog = dialog_service(
        window._translator,
        window._solver,
        window._simulation_model(design),
        spec,
        window,
    )
    dialog.exec()


def analyze_bands(
    window: MainWindow,
    *,
    dialog_service: type[BandAnalysisDialog],
) -> None:
    if window._simulating:
        return
    if window._solver is None:
        window._show_error(window._translator.t("error.solver"))
        return
    try:
        project = window._apply_fields()
        if window._design_id is None:
            raise ValueError(window._translator.t("error.no_project"))
        design = project.design_by_id(window._design_id)
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return

    default = window._default_band_default(design)
    saved_plan = window._band_plans.get(design.id)
    dialog = dialog_service(
        window._translator,
        default,
        current_frequency_hz=design.parameters.frequency_hz,
        selected_plan=saved_plan,
        solver=window._solver,
        parent=window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    plan = dialog.plan()
    if not plan:
        return
    window._start_band_analysis(design, plan, dialog.workers())


def _start_band_analysis(
    window: MainWindow,
    design: DesignVariant,
    plan: BandPlan,
    parallel_workers: int = 1,
    *,
    worker_service: Callable[..., Any],
) -> None:
    if not plan or window._solver is None:
        return
    window._band_plans[design.id] = plan
    if window._project is not None:
        current = window._project.design_by_id(design.id)
        if current.band_plan != plan:
            window._project = window._project.with_design(
                current.with_band_plan(plan),
                updated_at=utc_now(),
            )
            window._mark_project_dirty()
            window._update_title()
    window._update_band_plan_label()

    requests: list[BandSimulationRequest] = []
    for selection in plan.selections:
        if isinstance(design.parameters, CobwebParameters):
            spec = replace(
                window._typed_simulation_spec(
                    design.parameters,
                    active_cobweb_band=selection.band.name,
                ),
                timeout_s=float(window._solver_timeout.value()),
            )
        elif isinstance(
            design.parameters,
            (TrappedVerticalParameters, EggbeaterParameters),
        ):
            spec = replace(
                window._typed_simulation_spec(design.parameters),
                frequency_plan=selection.frequency_plan,
                timeout_s=float(window._solver_timeout.value()),
            )
        else:
            spec = window._replanned_spec(
                design,
                window._base_simulation_spec(design),
                selection.frequency_plan,
            )
        target_hz = (
            design.parameters.frequency_hz
            if selection.band.start_hz <= design.parameters.frequency_hz <= selection.band.stop_hz
            else selection.center_hz
        )
        spec = replace(
            spec,
            pattern_frequencies_hz=window._custom_pattern_frequencies(
                spec.frequency_plan,
                target_hz,
            ),
        )
        spec = window._with_project_chain(design.parameters, spec)
        model = design.antenna
        if isinstance(design.parameters, (HexbeamParameters, CobwebParameters)):
            model = design.parameters.to_antenna(active_band=selection.band.name)
        spec = resolve_model_quality(
            model,
            spec,
            supports_extended_kernel=window._supports_extended_thin_wire_kernel(),
        ).spec
        requests.append(BandSimulationRequest(selection.band, spec, model=model))

    policy_errors = tuple(
        diagnostic
        for request in requests
        for diagnostic in solver_policy_errors(
            request.model or design.antenna,
            request.spec,
            window._solver,
        )
    )
    if policy_errors:
        window._show_solver_policy_errors(policy_errors)
        return

    fitted, budget = window._fit_band_specs_to_budget(
        design.antenna,
        tuple(request.spec for request in requests),
    )
    requests = [
        BandSimulationRequest(request.band, spec, model=request.model)
        for request, spec in zip(requests, fitted, strict=True)
    ]
    if budget is not None:
        size_mb = budget.estimated_project_bytes / (1024.0 * 1024.0)
        action = project_size_action(budget.estimated_project_bytes)
        if action == "block":
            window._show_error(
                window._translator.t(
                    "band.size_too_large",
                    size=size_mb,
                    limit=MAX_PROJECT_SIZE_BYTES / (1024.0 * 1024.0),
                )
            )
            return
        if action == "warn":
            answer = QMessageBox.warning(
                window,
                window._translator.t("app.title"),
                window._translator.t(
                    "band.size_warning",
                    size=size_mb,
                    limit=PROJECT_SIZE_WARNING_BYTES / (1024.0 * 1024.0),
                ),
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No,
            )
            if answer != QMessageBox.StandardButton.Yes:
                return

    window._last_result = None
    window._pending_pattern_diagnostic = None
    window._results.set_band_analysis(None)
    window._results.set_result(None)
    window._band_analysis_design_id = design.id
    window._cancel_token = EventCancelToken()
    window._simulating = True
    window._last_status_key = "status.analyzing_bands"
    window._update_actions()
    window._update_status_text()
    window._start_determinate_progress(len(requests), "progress.analyzing_bands")

    worker = worker_service(
        window._solver,
        design.id,
        design.antenna,
        tuple(requests),
        window._cancel_token,
        parallel_workers=parallel_workers,
    )
    worker.progress.connect(window._on_band_analysis_progress)
    window._active_task = "band_analysis"
    window._runner.start(worker, cancel=window._cancel_token)
