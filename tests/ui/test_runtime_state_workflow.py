# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guard, materialization, and status paths for runtime state helpers."""

from __future__ import annotations

from dataclasses import replace
from datetime import UTC, datetime
from types import SimpleNamespace
from uuid import uuid4

import pytest
from helpers import make_completed_result

from antennadesk.domain.projects.project import DesignProvenance
from antennadesk.domain.simulation.band_result import BandAnalysisResult
from antennadesk.domain.simulation.run import SimulationRun
from antennadesk.ui import runtime_state_workflow
from antennadesk.ui.main_window import MainWindow


def test_refresh_auto_sweep_display_guards() -> None:
    custom = SimpleNamespace(_sweep_mode=SimpleNamespace(currentData=lambda: "custom"))
    runtime_state_workflow._refresh_auto_sweep_display(custom)

    no_project = SimpleNamespace(
        _sweep_mode=SimpleNamespace(currentData=lambda: "auto"),
        _project=None,
        _design_id=None,
    )
    runtime_state_workflow._refresh_auto_sweep_display(no_project)


def test_update_provenance_label_with_provenance(window: MainWindow) -> None:
    assert window._project is not None
    provenance = DesignProvenance(
        method_id="estimate-v1",
        confidence="high",
        tolerance_m=0.05,
    )
    design = replace(window._project.designs[0], provenance=provenance)
    window._update_provenance_label(design)
    text = window._provenance_label.text()
    assert "estimate-v1" in text
    assert "0.050" in text
    assert not window._provenance_label.isHidden()


def test_latest_project_result_session_and_missing_project(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    project = window._project
    design_id = project.designs[0].id
    analysis = object()
    run = object()
    calls: list[tuple[object, object, object]] = []
    read = SimpleNamespace(
        band_analysis=analysis,
        run=run,
        warnings=("project.site_ground_incompatible",),
    )

    def read_design(
        session: object,
        requested_id: object,
        *,
        in_memory_runs: object,
    ) -> SimpleNamespace:
        calls.append((session, requested_id, in_memory_runs))
        return read

    session = object()
    fake = SimpleNamespace(
        _session=session,
        _project_io=SimpleNamespace(read_design=read_design),
    )
    result = runtime_state_workflow._latest_project_result_for(
        fake,  # type: ignore[arg-type]
        project,
        design_id,
    )
    assert result.design_id == design_id
    assert result.band_analysis is analysis
    assert result.run is run
    assert result.site_ground_incompatible is True
    assert calls == [(session, design_id, project.simulation_runs)]

    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        assert window._latest_run_for(design_id) is None


def test_materialize_session_guards_and_filters_invalid_designs(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    window._materialize_session()

    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", object())
        patch.setattr(window, "_project", None)
        window._materialize_session()

    assert window._project is not None
    design_id = window._project.designs[0].id
    created = datetime(2026, 12, 11, tzinfo=UTC)
    result = make_completed_result()
    valid_run = SimulationRun(
        id=uuid4(),
        design_id=design_id,
        created_at=created,
        result=result,
    )
    invalid_run = SimulationRun(
        id=uuid4(),
        design_id=uuid4(),
        created_at=created,
        result=result,
    )
    session = SimpleNamespace(load_all_runs=lambda: (valid_run, invalid_run))
    project = replace(window._project, simulation_runs=())
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", project)
        patch.setattr(window, "_session", session)
        window._materialize_session()
        assert window._session is None
        assert window._project is not None
        assert [run.id for run in window._project.simulation_runs] == [valid_run.id]
    window._dirty = False


def test_report_run_error_deduplicates(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._design_id is not None
    errors: list[str] = []
    window._reported_run_errors.clear()
    monkeypatch.setattr(window, "_show_error", errors.append)
    window._report_run_error(window._design_id, RuntimeError("boom"))
    window._report_run_error(window._design_id, RuntimeError("again"))
    assert errors == [window._translator.t("error.read_run", message="boom")]


def test_remember_empty_band_plan_and_label_fallback(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._design_id is not None
    window._band_plans.clear()
    empty = BandAnalysisResult(
        design_id=window._design_id,
        batch_id=uuid4(),
        created_at=datetime(2026, 12, 11, tzinfo=UTC),
        bands=(),
    )
    window._remember_band_plan(empty)
    assert window._band_plans == {}

    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", uuid4())
        window._update_band_plan_label()
    assert window._band_plan_label.text() == ""


def test_invalidate_design_result_guards(window: MainWindow) -> None:
    window._invalidate_design_result(None)

    other_id = uuid4()
    result = make_completed_result()
    window._simulation_results[other_id] = result
    window._band_analysis_results[other_id] = object()  # type: ignore[assignment]
    window._selected_band_ids[other_id] = "40m"
    window._workflow_reviewed_swr.add(other_id)
    window._workflow_construction_viewed.add(other_id)
    window._workflow_measurement_compared.add(other_id)
    window._invalidate_design_result(other_id)
    assert other_id not in window._simulation_results
    assert other_id not in window._band_analysis_results
    assert other_id not in window._selected_band_ids
    assert other_id not in window._workflow_reviewed_swr
    assert other_id not in window._workflow_construction_viewed
    assert other_id not in window._workflow_measurement_compared


def test_status_progress_and_solver_helper_guards(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with monkeypatch.context() as patch:
        patch.setattr(window, "_simulating", True)
        patch.setattr(window, "_last_status_key", "status.ready")
        window._update_status_text()
    assert window._status_label.text() == window._translator.t("status.simulating")

    window._progress_started_at = None
    window._update_progress_elapsed()

    expected = window._translator.t("progress.solver_unknown")
    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", None)
        assert window._active_solver_short_name() == expected

    class BrokenSolver:
        def version(self) -> object:
            raise RuntimeError("broken")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", BrokenSolver())
        assert window._active_solver_short_name() == expected

    assert window._solver_metadata(None) is None
    assert window._solver_metadata(BrokenSolver()) is None  # type: ignore[arg-type]
    window._dirty = False
