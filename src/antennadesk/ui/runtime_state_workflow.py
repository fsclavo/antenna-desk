# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Runtime results, band-plan, status, provenance, and progress helpers."""

from __future__ import annotations

import time
from dataclasses import replace
from typing import TYPE_CHECKING
from uuid import UUID

from ..application.ports.antenna_solver import AntennaSolver
from ..application.project_session import LatestProjectResult, latest_project_result
from ..domain.design.band_plan import (
    BandDefault,
    BandPlan,
    BandSelection,
    default_band_plan,
)
from ..domain.projects.project import DesignVariant, Project
from ..domain.simulation.band_result import BandAnalysisResult
from ..domain.simulation.result import SimulationStatus
from ..domain.simulation.run import SimulationRun
from ..domain.simulation.solver import SolverMetadata
from .units import length_from_m, length_unit_key

if TYPE_CHECKING:
    from .main_window import MainWindow


def _refresh_auto_sweep_display(
    window: MainWindow,
    *,
    force: bool = False,
) -> None:
    if not force and window._sweep_mode.currentData() == "custom":
        return
    if window._project is None or window._design_id is None:
        return
    try:
        design = window._project.design_by_id(window._design_id)
        spec = window._base_simulation_spec(design)
    except Exception:
        return
    plan = spec.frequency_plan
    window._sweep_start.setValue(plan.start_hz / 1_000_000.0)
    window._sweep_stop.setValue(plan.stop_hz / 1_000_000.0)
    window._sweep_points.setValue(plan.count)


def _update_title(window: MainWindow) -> None:
    if window._project is None:
        window.setWindowTitle(window._translator.t("app.title"))
        return
    marker = " *" if window._dirty else ""
    window.setWindowTitle(f"{window._project.name}{marker} — AntennaDesk")


def _update_provenance_label(
    window: MainWindow,
    design: DesignVariant | None,
) -> None:
    provenance = design.provenance if design is not None else None
    if provenance is None:
        window._provenance_label.clear()
        window._provenance_label.setVisible(False)
        return
    tolerance = length_from_m(provenance.tolerance_m, window._unit_system)
    unit = window._translator.t(length_unit_key(window._unit_system))
    window._provenance_label.setText(
        window._translator.t(
            "design.provenance",
            method=provenance.method_id,
            confidence=provenance.confidence,
            tolerance=f"{tolerance:.3f} {unit}",
        )
    )
    window._provenance_label.setVisible(True)


def _latest_project_result_for(
    window: MainWindow,
    project: Project,
    design_id: UUID,
) -> LatestProjectResult:
    if window._session is not None:
        read = window._project_io.read_design(
            window._session,
            design_id,
            in_memory_runs=project.simulation_runs,
        )
        return LatestProjectResult(
            design_id,
            band_analysis=read.band_analysis,
            run=read.run,
            site_ground_incompatible=("project.site_ground_incompatible" in read.warnings),
        )
    return latest_project_result(
        project.simulation_runs,
        design_id=design_id,
        site_ground=project.site_ground,
    )


def _latest_run_for(
    window: MainWindow,
    design_id: UUID,
) -> SimulationRun | None:
    if window._project is None:
        return None
    return window._latest_project_result_for(window._project, design_id).run


def _latest_band_analysis_for(
    window: MainWindow,
    project: Project,
    design_id: UUID,
) -> BandAnalysisResult | None:
    return window._latest_project_result_for(project, design_id).band_analysis


def _materialize_session(window: MainWindow) -> None:
    if window._session is None or window._project is None:
        return
    runs = {run.id: run for run in window._session.load_all_runs()}
    runs.update({run.id: run for run in window._project.simulation_runs})
    valid_designs = {design.id for design in window._project.designs}
    window._project = replace(
        window._project,
        simulation_runs=tuple(run for run in runs.values() if run.design_id in valid_designs),
    )
    window._session = None


def _has_compactable_history(window: MainWindow) -> bool:
    if window._project is None or window._retained_only_on_save:
        return False
    if window._project.has_compactable_simulation_history():
        return True
    return window._session is not None and window._session.has_compactable_history()


def _report_run_error(
    window: MainWindow,
    design_id: UUID,
    error: Exception,
) -> None:
    if design_id in window._reported_run_errors:
        return
    window._reported_run_errors.add(design_id)
    window._show_error(window._translator.t("error.read_run", message=str(error)))


def _remember_band_plan(
    window: MainWindow,
    analysis: BandAnalysisResult,
) -> None:
    selections = tuple(
        BandSelection(
            band.band,
            max(2, band.result.spec.frequency_plan.count),
        )
        for band in analysis.bands
    )
    if selections:
        window._band_plans[analysis.design_id] = BandPlan(selections)


def _default_band_default(
    window: MainWindow,
    design: DesignVariant,
) -> BandDefault:
    return default_band_plan(
        design.parameters,
        high_impedance_feed_line=(
            window._feed_line is not None
            and window._feed_line.characteristic_impedance_ohm >= 300.0
        ),
    )


def _default_band_for(
    window: MainWindow,
    design: DesignVariant,
) -> BandPlan:
    return window._default_band_default(design).plan


def _current_band_plan(
    window: MainWindow,
    design: DesignVariant,
) -> BandPlan:
    plan = window._band_plans.get(design.id)
    if plan is not None:
        return plan
    return window._default_band_for(design)


def _update_band_plan_label(window: MainWindow) -> None:
    if window._project is None or window._design_id is None:
        window._band_plan_label.setText("")
        return
    try:
        design = window._project.design_by_id(window._design_id)
    except KeyError:
        window._band_plan_label.setText("")
        return
    plan = window._current_band_plan(design)
    if plan:
        bands = ", ".join(selection.band.name for selection in plan.selections)
        window._band_plan_label.setText(window._translator.t("band.selected", bands=bands))
    else:
        window._band_plan_label.setText(window._translator.t("band.no_selection"))


def _invalidate_design_result(
    window: MainWindow,
    design_id: UUID | None,
) -> None:
    if design_id is None:
        return
    window._simulation_results.pop(design_id, None)
    window._band_analysis_results.pop(design_id, None)
    window._selected_band_ids.pop(design_id, None)
    window._workflow_reviewed_swr.discard(design_id)
    window._workflow_construction_viewed.discard(design_id)
    window._workflow_measurement_compared.discard(design_id)
    if design_id == window._design_id and hasattr(window, "_results"):
        window._results.set_band_analysis(None)


def _update_status_text(window: MainWindow) -> None:
    running_keys = {"status.simulating", "status.analyzing_bands", "status.cancelling"}
    key = window._last_status_key
    if window._simulating and key not in running_keys:
        key = "status.simulating"
    window._status_label.setText(window._translator.t(key))


def _start_indeterminate_progress(
    window: MainWindow,
    text_key: str,
) -> None:
    window._progress_started_at = time.monotonic()
    window._task_progress.begin_indeterminate(text_key)
    window._progress_timer.start()


def _start_determinate_progress(
    window: MainWindow,
    maximum: int,
    text_key: str,
) -> None:
    window._progress_started_at = time.monotonic()
    window._task_progress.begin_determinate(maximum, text_key)
    window._progress_timer.start()


def _update_progress_elapsed(window: MainWindow) -> None:
    if window._progress_started_at is None:
        return
    window._task_progress.set_elapsed(int(time.monotonic() - window._progress_started_at))


def _finish_progress(window: MainWindow) -> None:
    window._progress_timer.stop()
    window._progress_started_at = None
    window._task_progress.reset()


def _active_solver_short_name(window: MainWindow) -> str:
    if window._solver is None:
        return window._translator.t("progress.solver_unknown")
    try:
        return window._solver.version().short_name
    except Exception:
        return window._translator.t("progress.solver_unknown")


def _result_status_key(
    window: MainWindow,
    status: SimulationStatus,
) -> str:
    return {
        SimulationStatus.COMPLETED: "status.completed",
        SimulationStatus.CANCELLED: "status.cancelled",
        SimulationStatus.PARTIAL: "status.partial",
        SimulationStatus.ERROR: "status.error",
    }[status]


def _solver_metadata(
    solver: AntennaSolver | None,
) -> SolverMetadata | None:
    if solver is None:
        return None
    try:
        return solver.version()
    except Exception:
        return None
