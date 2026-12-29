# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Simulation/band-analysis result callbacks, worker dispatch, and cancellation."""

from __future__ import annotations

from dataclasses import replace
from typing import TYPE_CHECKING

from ..application.use_cases.record_simulation_run import (
    RecordSimulationRun,
    RecordSimulationRunCommand,
)
from ..domain.simulation.band_result import BandAnalysisResult, BandResult
from ..domain.simulation.result import SimulationResult, SimulationStatus

if TYPE_CHECKING:
    from .main_window import MainWindow


def _on_band_analysis_progress(
    window: MainWindow,
    index: int,
    total: int,
    band: str,
) -> None:
    window._task_progress.set_progress(
        index,
        "status.bands_progress",
        index=index,
        total=total,
        band=band,
    )
    window._status_label.setText(
        window._translator.t(
            "status.bands_progress",
            index=index,
            total=total,
            band=band,
        )
    )


def _on_band_analysis_finished(
    window: MainWindow,
    analysis: BandAnalysisResult,
) -> None:
    window._simulating = False
    window._cancel_token = None
    window._finish_progress()
    window._pending_pattern_diagnostic = None
    design_id = window._band_analysis_design_id or analysis.design_id
    window._band_analysis_design_id = None
    window._band_analysis_results[design_id] = analysis
    window._remember_band_plan(analysis)
    if analysis.bands:
        selected = analysis.bands[0]
        window._selected_band_ids[design_id] = selected.band.name
        window._simulation_results[design_id] = selected.result
        window._last_result = selected.result
    window._simulation_design_id = None
    window._last_status_key = (
        "status.bands_done"
        if analysis.status is SimulationStatus.COMPLETED
        else window._result_status_key(analysis.status)
    )
    if window._project is not None:
        recorded = False
        for band_result in analysis.bands:
            if band_result.result.status not in {
                SimulationStatus.COMPLETED,
                SimulationStatus.PARTIAL,
            }:
                continue
            window._project = RecordSimulationRun().execute(
                RecordSimulationRunCommand(
                    project=window._project,
                    design_id=design_id,
                    result=band_result.result,
                    band_id=band_result.band.name,
                    batch_id=analysis.batch_id,
                )
            )
            recorded = True
        if recorded:
            window._mark_project_dirty(design=False)
            window._update_title()
    window._results.set_band_analysis(analysis)
    if analysis.bands:
        window._results.set_result(analysis.bands[0].result, band=analysis.bands[0])
    window._results.show_bands()
    window._update_actions()
    window._update_status_text()
    if analysis.status is SimulationStatus.ERROR:
        window._show_error(window._translator.t("status.error"))


def _on_band_selected(window: MainWindow, band_result: object) -> None:
    if not isinstance(band_result, BandResult):
        return
    if window._design_id is None:
        return
    window._selected_band_ids[window._design_id] = band_result.band.name
    window._simulation_results[window._design_id] = band_result.result
    window._last_result = band_result.result
    window._update_actions()


def _on_simulation_finished(
    window: MainWindow,
    result: SimulationResult,
) -> None:
    window._simulating = False
    window._cancel_token = None
    window._finish_progress()
    if window._pending_pattern_diagnostic is not None:
        result = replace(
            result,
            diagnostics=(
                *result.diagnostics,
                window._pending_pattern_diagnostic,
            ),
        )
        window._pending_pattern_diagnostic = None
    design_id = window._simulation_design_id
    if design_id is not None:
        window._band_analysis_results.pop(design_id, None)
        window._selected_band_ids.pop(design_id, None)
        window._workflow_reviewed_swr.discard(design_id)
        window._workflow_measurement_compared.discard(design_id)
        window._results.set_band_analysis(None)
        window._simulation_results[design_id] = result
        if window._project is not None and result.status in {
            SimulationStatus.COMPLETED,
            SimulationStatus.PARTIAL,
        }:
            window._project = RecordSimulationRun().execute(
                RecordSimulationRunCommand(
                    project=window._project,
                    design_id=design_id,
                    result=result,
                )
            )
            window._mark_project_dirty(design=False)
            window._update_title()
    window._simulation_design_id = None
    window._last_result = result
    window._last_status_key = window._result_status_key(result.status)
    window._results.set_result(result)
    window._update_actions()
    window._update_status_text()
    if result.status is SimulationStatus.ERROR:
        error = next(
            (
                diagnostic.message
                for diagnostic in result.diagnostics
                if diagnostic.severity.value == "error"
            ),
            window._translator.t("status.error"),
        )
        window._show_error(window._translator.t("error.simulation", message=error))


def _on_simulation_failed(window: MainWindow, message: str) -> None:
    window._simulating = False
    window._cancel_token = None
    window._finish_progress()
    window._simulation_design_id = None
    window._band_analysis_design_id = None
    window._pending_pattern_diagnostic = None
    window._last_status_key = "status.error"
    window._update_actions()
    window._status_label.setText(window._translator.t("status.error"))
    window._show_error(window._translator.t("error.simulation", message=message))


def _on_worker_succeeded(window: MainWindow, result: object) -> None:
    kind = window._active_task
    if kind == "simulation":
        window._on_simulation_finished(result)  # type: ignore[arg-type]
    elif kind == "band_analysis":
        window._on_band_analysis_finished(result)  # type: ignore[arg-type]
    elif kind == "comparison":
        window._on_comparison_finished(result)


def _on_worker_failed(window: MainWindow, message: object) -> None:
    if window._active_task == "comparison":
        window._on_comparison_failed(str(message))
    else:
        window._on_simulation_failed(str(message))


def _on_worker_thread_finished(window: MainWindow) -> None:
    window._active_task = None


def cancel_simulation(window: MainWindow) -> None:
    if not window._simulating or window._cancel_token is None:
        return
    window._cancel_token.cancel()
    window._last_status_key = "status.cancelling"
    window._status_label.setText(window._translator.t("status.cancelling"))
    window._task_progress.mark_cancelling("status.cancelling")
    window._progress_timer.stop()
    window._progress_started_at = None
    window._cancel_action.setEnabled(False)
