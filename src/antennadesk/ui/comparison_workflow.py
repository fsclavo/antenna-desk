# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Common-basis multi-variant comparison workflows."""

from __future__ import annotations

from dataclasses import replace
from typing import TYPE_CHECKING
from uuid import UUID

from ..application.cancellation import EventCancelToken
from ..application.solver_policy import solver_policy_errors
from ..application.use_cases.compare_designs import (
    CompareDesignsCommand,
    ComparisonOutcome,
    ComparisonRun,
)
from ..domain.common.validation import DomainValidationError
from ..domain.design.comparison import (
    ComparisonBasis,
    apply_comparison_basis,
    native_height_m,
)
from .dialogs.comparison_dialog import ComparisonDialog
from .workers.comparison_worker import ComparisonWorker

if TYPE_CHECKING:
    from .main_window import MainWindow


def compare_variants(
    window: MainWindow,
    *,
    dialog_service: type[ComparisonDialog],
) -> None:
    if window._project is None or len(window._project.designs) < 2:
        return
    current = window._design_id or window._project.designs[0].id
    initial_ids = [current]
    for design in window._project.designs:
        if design.id != current and len(initial_ids) < 4:
            initial_ids.append(design.id)
    dialog = dialog_service(
        window._translator,
        window._project,
        window._simulation_results,
        window,
        band_analyses=window._band_analysis_results,
        unit_system=window._unit_system,
        initial_basis=window._default_comparison_basis(),
        initial_design_ids=initial_ids,
        height_mapping=window._comparison_height_mapping,
    )
    dialog.recompute_requested.connect(
        lambda basis, design_ids: window._start_comparison(
            dialog,
            basis,
            design_ids,
        )
    )
    dialog.rejected.connect(window._cancel_comparison_if_running)
    window._comparison_dialog = dialog
    try:
        dialog.exec()
    finally:
        window._comparison_dialog = None
        window._comparison_basis = None
        window._comparison_height_mapping = {}


def _default_comparison_basis(window: MainWindow) -> ComparisonBasis:
    if window._project is None:
        raise ValueError(window._translator.t("error.no_project"))
    design = (
        window._project.design_by_id(window._design_id)
        if window._design_id is not None
        else window._project.designs[0]
    )
    spec = window._apply_sweep_override(design, window._base_simulation_spec(design))
    plan = spec.frequency_plan
    reference_hz = design.parameters.frequency_hz
    if not plan.start_hz <= reference_hz <= plan.stop_hz:
        reference_hz = plan.start_hz + (plan.stop_hz - plan.start_hz) / 2.0
    height = native_height_m(design.parameters)
    return ComparisonBasis(
        frequency_plan=plan,
        ground=design.parameters.ground,
        reference_height_m=height,
        reference_frequency_hz=reference_hz,
    )


def _build_comparison_runs(
    window: MainWindow,
    basis: ComparisonBasis,
    design_ids: object,
) -> tuple[tuple[ComparisonRun, ...], dict[UUID, tuple[bool, tuple[str, ...]]]]:
    if window._project is None:
        raise ValueError(window._translator.t("error.no_project"))
    runs: list[ComparisonRun] = []
    height_mapping: dict[UUID, tuple[bool, tuple[str, ...]]] = {}
    if not isinstance(design_ids, (tuple, list)):
        return (), {}
    for value in design_ids:
        if not isinstance(value, UUID):
            continue
        design = window._project.design_by_id(value)
        application = apply_comparison_basis(design, basis)
        height_mapping[value] = (
            application.height_mapped,
            application.warnings,
        )
        spec = replace(
            window._base_simulation_spec(application.design),
            frequency_plan=basis.frequency_plan,
            pattern_frequencies_hz=(basis.reference_frequency_hz,),
        )
        model = window._simulation_model(application.design)
        spec = window._fit_spec_to_budget(model, spec)
        spec = window._with_project_chain(application.design.parameters, spec)
        runs.append(
            ComparisonRun(
                design_id=value,
                name=design.name,
                model=model,
                spec=spec,
            )
        )
    return tuple(runs), height_mapping


def _start_comparison(
    window: MainWindow,
    dialog: ComparisonDialog,
    basis: ComparisonBasis,
    design_ids: object,
) -> None:
    if window._simulating or window._solver is None or window._project is None:
        if window._solver is None:
            dialog.set_error(window._translator.t("error.solver"))
        return
    if not isinstance(design_ids, (tuple, list)) or len(design_ids) < 2:
        return
    try:
        runs, height_mapping = window._build_comparison_runs(basis, design_ids)
    except Exception as exc:
        dialog.set_error(str(exc))
        return
    if len(runs) < 2:
        return
    policy_errors = tuple(
        diagnostic
        for run in runs
        for diagnostic in solver_policy_errors(run.model, run.spec, window._solver)
    )
    if policy_errors:
        dialog.set_error(window._validation_text(DomainValidationError(policy_errors)))
        return
    window._comparison_dialog = dialog
    window._comparison_basis = basis
    window._comparison_height_mapping = height_mapping
    dialog.set_recomputing(True)
    window._cancel_token = EventCancelToken()
    window._simulating = True
    window._last_status_key = "status.comparing"
    window._update_actions()
    window._update_status_text()
    window._start_determinate_progress(len(runs), "status.comparing")
    worker = ComparisonWorker(
        window._solver,
        CompareDesignsCommand(
            runs=tuple(runs),
            cancel_token=window._cancel_token,
        ),
    )
    worker.progress.connect(window._on_comparison_progress)
    window._active_task = "comparison"
    window._runner.start(worker, cancel=window._cancel_token)


def _on_comparison_progress(
    window: MainWindow,
    index: int,
    total: int,
    name: str,
) -> None:
    window._task_progress.set_progress(
        index,
        "status.comparing_progress",
        index=index,
        total=total,
        name=name,
    )
    window._status_label.setText(
        window._translator.t(
            "status.comparing_progress",
            index=index,
            total=total,
            name=name,
        )
    )


def _on_comparison_finished(window: MainWindow, outcome: object) -> None:
    window._simulating = False
    window._cancel_token = None
    window._finish_progress()
    if not isinstance(outcome, ComparisonOutcome):
        return
    dialog = window._comparison_dialog
    results = {item.design_id: item.result for item in outcome.results if item.result is not None}
    if dialog is not None:
        dialog.set_results(
            results,
            basis=window._comparison_basis,
            band_analyses={},
            height_mapping=window._comparison_height_mapping,
        )
    window._last_status_key = (
        "status.comparison_cancelled" if outcome.cancelled else "status.comparison_done"
    )
    window._update_actions()
    window._update_status_text()


def _on_comparison_failed(window: MainWindow, message: str) -> None:
    window._simulating = False
    window._cancel_token = None
    window._finish_progress()
    dialog = window._comparison_dialog
    if dialog is not None:
        dialog.set_error(message)
    window._last_status_key = "status.error"
    window._update_actions()
    window._status_label.setText(window._translator.t("status.error"))
    window._show_error(window._translator.t("error.simulation", message=message))


def _cancel_comparison_if_running(window: MainWindow) -> None:
    if window._simulating and window._active_task == "comparison":
        window.cancel_simulation()
