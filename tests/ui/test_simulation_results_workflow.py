# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Callback, error, and cancellation paths for simulation result workflows."""

from __future__ import annotations

from dataclasses import replace
from datetime import UTC, datetime
from uuid import uuid4

import pytest
from helpers import make_completed_result

from antennadesk.domain.common.validation import Diagnostic, Severity
from antennadesk.domain.simulation.band_result import BandAnalysisResult, BandResult
from antennadesk.domain.simulation.bands import amateur_band_by_id
from antennadesk.domain.simulation.result import SimulationStatus
from antennadesk.ui.main_window import MainWindow


def _empty_analysis(design_id: object) -> BandAnalysisResult:
    return BandAnalysisResult(
        design_id=design_id,  # type: ignore[arg-type]
        batch_id=uuid4(),
        created_at=datetime(2026, 12, 11, tzinfo=UTC),
        bands=(),
    )


def test_band_analysis_finished_empty_and_missing_project(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    assert window._design_id is not None
    empty = _empty_analysis(window._design_id)

    window._on_band_analysis_finished(empty)
    assert errors == [window._translator.t("status.error")]
    assert window._last_status_key == "status.error"

    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window._on_band_analysis_finished(empty)
    assert errors == [window._translator.t("status.error")] * 2
    window._dirty = False


def test_band_analysis_finished_skips_incomplete_band_and_records_completed(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._design_id is not None
    band_20m = amateur_band_by_id("20m")
    band_40m = amateur_band_by_id("40m")
    assert band_20m is not None
    assert band_40m is not None
    completed = make_completed_result()
    cancelled = replace(completed, status=SimulationStatus.CANCELLED)
    analysis = BandAnalysisResult(
        design_id=window._design_id,
        batch_id=uuid4(),
        created_at=datetime(2026, 12, 11, tzinfo=UTC),
        bands=(
            BandResult(band_20m, completed),
            BandResult(band_40m, cancelled),
        ),
    )

    window._on_band_analysis_finished(analysis)

    assert window._last_status_key == "status.partial"
    assert window._project is not None
    assert [run.band_id for run in window._project.simulation_runs] == ["20m"]
    assert window._simulation_results[window._design_id] is completed
    assert window._last_result is completed
    window._dirty = False


def test_simulation_finished_adds_pending_diagnostic_and_handles_missing_ids(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    diagnostic = Diagnostic("pattern.budget", Severity.INFO, "pattern reduced")
    monkeypatch.setattr(window, "_pending_pattern_diagnostic", diagnostic)
    monkeypatch.setattr(window, "_simulation_design_id", None)
    result = make_completed_result()

    window._on_simulation_finished(result)

    assert window._pending_pattern_diagnostic is None
    assert window._last_result is not None
    assert diagnostic in window._last_result.diagnostics
    assert window._simulation_design_id is None

    assert window._design_id is not None
    design_id = window._design_id
    second = make_completed_result()
    monkeypatch.setattr(window, "_simulation_design_id", design_id)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window._on_simulation_finished(second)
    assert window._simulation_results[design_id] is second
    window._dirty = False


def test_simulation_finished_reports_error_diagnostics_and_fallback(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    monkeypatch.setattr(window, "_simulation_design_id", None)
    diagnostic = Diagnostic("sim.error", Severity.ERROR, "forced failure")
    error_result = replace(
        make_completed_result(),
        status=SimulationStatus.ERROR,
        diagnostics=(diagnostic,),
    )

    window._on_simulation_finished(error_result)
    assert errors == [window._translator.t("error.simulation", message="forced failure")]

    no_diagnostic = replace(
        make_completed_result(),
        status=SimulationStatus.ERROR,
        diagnostics=(),
    )
    window._on_simulation_finished(no_diagnostic)
    assert errors[-1] == window._translator.t(
        "error.simulation",
        message=window._translator.t("status.error"),
    )
    window._dirty = False


def test_band_selected_ignores_non_band_results_and_missing_design(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    band = amateur_band_by_id("40m")
    assert band is not None
    result = BandResult(band, make_completed_result())
    window._on_band_selected(object())

    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", None)
        window._on_band_selected(result)
    assert window._dirty is False


def test_worker_dispatch_and_cancel_guard(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[tuple[str, object]] = []
    monkeypatch.setattr(
        window,
        "_on_simulation_finished",
        lambda result: calls.append(("simulation", result)),
    )
    monkeypatch.setattr(
        window,
        "_on_band_analysis_finished",
        lambda result: calls.append(("band", result)),
    )
    monkeypatch.setattr(
        window,
        "_on_comparison_finished",
        lambda result: calls.append(("comparison", result)),
    )
    cases = (
        ("simulation", "simulation"),
        ("band_analysis", "band"),
        ("comparison", "comparison"),
    )
    for task, expected in cases:
        calls.clear()
        monkeypatch.setattr(window, "_active_task", task)
        window._on_worker_succeeded("payload")
        assert calls == [(expected, "payload")]
    calls.clear()
    monkeypatch.setattr(window, "_active_task", "unknown")
    window._on_worker_succeeded("payload")
    assert calls == []

    monkeypatch.setattr(
        window,
        "_on_comparison_failed",
        lambda message: calls.append(("comparison_failed", message)),
    )
    monkeypatch.setattr(
        window,
        "_on_simulation_failed",
        lambda message: calls.append(("simulation_failed", message)),
    )
    calls.clear()
    monkeypatch.setattr(window, "_active_task", "comparison")
    window._on_worker_failed(ValueError("boom"))
    assert calls == [("comparison_failed", "boom")]
    calls.clear()
    monkeypatch.setattr(window, "_active_task", "simulation")
    window._on_worker_failed(ValueError("crash"))
    assert calls == [("simulation_failed", "crash")]

    monkeypatch.setattr(window, "_active_task", "simulation")
    window._on_worker_thread_finished()
    assert window._active_task is None

    monkeypatch.setattr(window, "_simulating", False)
    monkeypatch.setattr(window, "_cancel_token", None)
    window.cancel_simulation()
    monkeypatch.setattr(window, "_simulating", True)
    window.cancel_simulation()
    assert window._simulating is True
    monkeypatch.setattr(window, "_simulating", False)
