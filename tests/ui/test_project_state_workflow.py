# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guard, fallback, and selection paths for project state workflows."""

from __future__ import annotations

from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4

import pytest
from helpers import make_completed_result
from main_window_support import use_parameters

from antennadesk.domain.antennas.custom import CustomAntennaParameters
from antennadesk.domain.design.band_plan import BandPlan, BandSelection
from antennadesk.domain.projects.project import Project
from antennadesk.domain.simulation.band_result import BandAnalysisResult, BandResult
from antennadesk.domain.simulation.bands import amateur_band_by_id
from antennadesk.ui.history import ProjectSnapshot
from antennadesk.ui.main_window import MainWindow
from support.family_factories import PARAMETER_FACTORIES


def _analysis(design_id: object) -> BandAnalysisResult:
    band = amateur_band_by_id("40m")
    assert band is not None
    return BandAnalysisResult(
        design_id=design_id,  # type: ignore[arg-type]
        batch_id=uuid4(),
        created_at=datetime(2026, 12, 11, tzinfo=UTC),
        bands=(BandResult(band, make_completed_result()),),
    )


def _empty_project(window: MainWindow) -> object:
    assert window._project is not None
    return replace(
        window._project,
        designs=(),
        simulation_runs=(),
        measurements=(),
        measurement_sessions=(),
        journal_entries=(),
        installation_profiles=(),
        active_installation_profile_id=None,
    )


def test_restore_project_snapshot_guards_and_design_fallbacks(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    original = window._project

    window._restore_project_snapshot(ProjectSnapshot(None, None))
    assert window._project is original

    with monkeypatch.context() as patch:
        patch.setattr(window, "_history_restoring", True)
        window._restore_project_snapshot(ProjectSnapshot(original, window._design_id))
    assert window._project is original

    band = amateur_band_by_id("40m")
    assert band is not None
    plan = BandPlan((BandSelection(band, 5),))
    design = original.designs[0].with_band_plan(plan)
    project_with_plan = original.with_design(design, updated_at=original.updated_at)
    window._restore_project_snapshot(ProjectSnapshot(project_with_plan, design.id))
    assert window._design_id == design.id
    assert window._band_plans[design.id] == plan

    original_design_by_id = Project.design_by_id

    def raise_value_error(project: Project, design_id: object) -> object:
        try:
            return original_design_by_id(project, design_id)  # type: ignore[arg-type]
        except KeyError as exc:
            raise ValueError(str(exc)) from exc

    with monkeypatch.context() as patch:
        patch.setattr(Project, "design_by_id", raise_value_error)
        window._restore_project_snapshot(ProjectSnapshot(original, uuid4()))
    assert window._design_id == original.designs[0].id

    window._restore_project_snapshot(ProjectSnapshot(original, None))
    assert window._design_id == original.designs[0].id

    empty = _empty_project(window)
    with monkeypatch.context() as patch:
        patch.setattr(Project, "design_by_id", raise_value_error)
        window._restore_project_snapshot(ProjectSnapshot(empty, uuid4()))  # type: ignore[arg-type]
    assert window._design_id is None
    assert window._project is not None
    assert window._project.designs == ()

    window._restore_project_snapshot(ProjectSnapshot(empty, None))  # type: ignore[arg-type]
    assert window._design_id is None
    window._dirty = False


def test_populate_variants_and_set_variant_combo_guards(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    window._populate_variants()
    current_index = window._variant_combo.currentIndex()
    window._set_variant_combo(uuid4())
    assert window._variant_combo.currentIndex() == current_index

    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window._populate_variants()

    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", None)
        window._variant_combo.clear()
        window._populate_variants()
    assert window._variant_combo.count() == len(window._project.designs)


def test_update_custom_panel_guards_and_branch_paths(
    window: MainWindow,
) -> None:
    assert window._project is not None
    window._update_custom_panel(window._project.designs[0])

    custom = PARAMETER_FACTORIES[CustomAntennaParameters]()
    use_parameters(window, custom)
    assert window._project is not None
    assert window._design_id is not None
    design = window._project.design_by_id(window._design_id)
    window._custom_run_pattern_step_deg = 123456.0
    window._custom_sweep_center_hz = 0.0
    window._update_custom_panel(design)
    window._update_custom_panel(design)

    for generator_id in ("g5rv", "zs6bkw"):
        use_parameters(window, replace(custom, generator_id=generator_id))
        assert window._project is not None
        assert window._design_id is not None
        design = window._project.design_by_id(window._design_id)
        window._custom_sweep_center_hz = 0.0
        window._update_custom_panel(design)
    window._dirty = False


def test_select_design_guards_and_missing_binding(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._design_id is not None
    design_id = window._design_id
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window._select_design(design_id)

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_bindings", {})
        with pytest.raises(TypeError, match="no form binding for"):
            window._select_design(design_id)

    assert window._project is not None
    band = amateur_band_by_id("40m")
    assert band is not None
    plan = BandPlan((BandSelection(band, 5),))
    first = window._project.designs[0]
    second = replace(first, id=uuid4(), name="Second variant").with_band_plan(plan)
    window._project = window._project.with_design(
        second,
        updated_at=window._project.updated_at,
    )
    released: list[bool] = []
    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", first.id)
        patch.setattr(window, "_session", None)
        patch.setattr(window, "_release_pattern_caches", lambda: released.append(True))
        patch.setattr(window, "_latest_band_analysis_for", lambda *_args: None)
        patch.setattr(window, "_latest_run_for", lambda *_args: None)
        window._select_design(second.id)
    assert released == [True]
    assert window._band_plans[second.id] == plan
    window._dirty = False


def test_select_design_lazy_read_and_result_lookup_errors(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    assert window._design_id is not None
    design_id = window._design_id
    starts: list[object] = []
    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", object())
        patch.setattr(window, "_band_analysis_results", {})
        patch.setattr(window, "_simulation_results", {})
        patch.setattr(window, "_start_design_read", starts.append)
        window._select_design(design_id)
    assert starts == [design_id]
    assert window._last_result is None
    assert window._last_status_key == "status.loading_design"

    errors: list[tuple[object, str]] = []
    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", None)
        patch.setattr(window, "_band_analysis_results", {})
        patch.setattr(window, "_simulation_results", {})
        patch.setattr(window, "_skip_lazy_result_load", None)

        def fail_analysis(*_args: object) -> None:
            raise RuntimeError("bad analysis")

        patch.setattr(window, "_latest_band_analysis_for", fail_analysis)
        patch.setattr(window, "_latest_run_for", lambda _design_id: None)
        patch.setattr(
            window,
            "_report_run_error",
            lambda design_id, exc: errors.append((design_id, str(exc))),
        )
        window._select_design(design_id)
    assert errors == [(design_id, "bad analysis")]

    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", None)
        patch.setattr(window, "_band_analysis_results", {})
        patch.setattr(window, "_simulation_results", {})
        patch.setattr(window, "_skip_lazy_result_load", None)
        patch.setattr(window, "_latest_band_analysis_for", lambda *_args: None)

        def fail_run(_design_id: object) -> None:
            raise RuntimeError("bad run")

        patch.setattr(window, "_latest_run_for", fail_run)
        patch.setattr(
            window,
            "_report_run_error",
            lambda design_id, exc: errors.append((design_id, str(exc))),
        )
        window._select_design(design_id)
    assert errors[-1] == (design_id, "bad run")
    window._dirty = False


def test_select_design_uses_cached_band_analysis_and_fallback(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    assert window._design_id is not None
    design_id = window._design_id
    analysis = _analysis(design_id)
    result = analysis.bands[0].result

    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", None)
        window._band_analysis_results.clear()
        window._simulation_results.clear()
        window._selected_band_ids.clear()
        patch.setattr(window, "_latest_band_analysis_for", lambda *_args: analysis)
        window._select_design(design_id)
        assert window._band_analysis_results[design_id] is analysis
        assert window._simulation_results[design_id] is result
        assert window._selected_band_ids[design_id] == "40m"

    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", None)
        window._band_analysis_results.clear()
        window._simulation_results.clear()
        window._selected_band_ids.clear()
        window._selected_band_ids[design_id] = "missing"
        patch.setattr(window, "_latest_band_analysis_for", lambda *_args: analysis)
        window._select_design(design_id)
        assert window._selected_band_ids[design_id] == "40m"
    window._dirty = False


def test_select_design_cached_result_and_latest_run(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    assert window._design_id is not None
    design_id = window._design_id
    cached = make_completed_result()
    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", None)
        window._band_analysis_results.clear()
        window._simulation_results.clear()
        window._simulation_results[design_id] = cached
        patch.setattr(window, "_latest_band_analysis_for", lambda *_args: None)
        window._select_design(design_id)
        assert window._last_result is cached

    latest = SimpleNamespace(result=make_completed_result())
    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", None)
        window._band_analysis_results.clear()
        window._simulation_results.clear()
        patch.setattr(window, "_latest_band_analysis_for", lambda *_args: None)
        patch.setattr(window, "_latest_run_for", lambda *_args: latest)
        window._select_design(design_id)
        assert window._simulation_results[design_id] is latest.result
        assert window._last_result is latest.result
    window._dirty = False


def test_on_variant_changed_guards_and_dirty_switch(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    first = window._project.designs[0]
    second = replace(first, id=uuid4(), name="Second variant")
    window._project = window._project.with_design(second, updated_at=window._project.updated_at)
    window._populate_variants(first.id)
    second_index = window._variant_combo.findData(str(second.id))
    assert second_index >= 0

    window._variant_combo.blockSignals(True)
    window._variant_combo.setCurrentIndex(second_index)
    window._variant_combo.blockSignals(False)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_updating_variants", True)
        window._on_variant_changed()

    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window._on_variant_changed()

    window._variant_combo.clear()
    window._on_variant_changed()

    window._variant_combo.addItem("Bad", "not-a-uuid")
    window._variant_combo.blockSignals(True)
    window._variant_combo.setCurrentIndex(0)
    window._variant_combo.blockSignals(False)
    window._on_variant_changed()

    window._populate_variants(first.id)
    window._on_variant_changed()

    window._populate_variants(first.id)
    window._variant_combo.blockSignals(True)
    window._variant_combo.setCurrentIndex(second_index)
    window._variant_combo.blockSignals(False)
    calls: list[object] = []
    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", lambda: calls.append("apply"))
        patch.setattr(
            window,
            "_select_design",
            lambda design_id: calls.append(("select", design_id)),
        )
        window._on_variant_changed()
    assert calls == ["apply", ("select", second.id)]

    selected: list[object] = []
    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", False)
        patch.setattr(window, "_select_design", selected.append)
        window._on_variant_changed()
    assert selected == [second.id]

    errors: list[str] = []
    restored: list[object] = []
    selected = []

    def fail_apply() -> object:
        raise ValueError("bad variant form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", first.id)
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        patch.setattr(window, "_show_error", errors.append)
        patch.setattr(window, "_set_variant_combo", restored.append)
        patch.setattr(window, "_select_design", selected.append)
        window._on_variant_changed()
    assert errors == ["Invalid design: bad variant form"]
    assert restored == [first.id]
    assert selected == []

    errors.clear()
    restored.clear()
    selected.clear()
    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", None)
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        patch.setattr(window, "_show_error", errors.append)
        patch.setattr(window, "_set_variant_combo", restored.append)
        patch.setattr(window, "_select_design", selected.append)
        window._on_variant_changed()
    assert errors == ["Invalid design: bad variant form"]
    assert restored == []
    assert selected == []
    window._dirty = False


def test_set_project_releases_session_and_preloads_read_result(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    project = window._project
    design_id = project.designs[0].id
    released: list[bool] = []
    with monkeypatch.context() as patch:
        patch.setattr(window, "_session", object())
        patch.setattr(window, "_release_pattern_caches", lambda: released.append(True))
        window._set_project(project, design_id, path=None, dirty=False)
    assert released == [True]
    assert window._session is None

    analysis = _analysis(design_id)
    latest_result = analysis.bands[0].result
    read_result = SimpleNamespace(design_id=design_id, band_analysis=analysis, run=None)
    monkeypatch.setattr(
        window,
        "_latest_project_result_for",
        lambda *_args: SimpleNamespace(band_analysis=None, run=None),
    )
    window._set_project(
        project,
        design_id,
        path=None,
        dirty=False,
        read_result=read_result,  # type: ignore[arg-type]
    )
    assert window._band_analysis_results[design_id] is analysis
    assert window._simulation_results[design_id] is latest_result

    run_result = make_completed_result()
    read_result_run = SimpleNamespace(
        design_id=design_id,
        band_analysis=None,
        run=SimpleNamespace(result=run_result),
    )
    window._set_project(
        project,
        design_id,
        path=None,
        dirty=False,
        read_result=read_result_run,  # type: ignore[arg-type]
    )
    assert window._simulation_results[design_id] is run_result

    empty_read_result = SimpleNamespace(design_id=design_id, band_analysis=None, run=None)
    window._set_project(
        project,
        design_id,
        path=None,
        dirty=False,
        read_result=empty_read_result,  # type: ignore[arg-type]
    )
    assert window._last_result is None
    window._dirty = False


def test_set_project_records_path_and_schedules_autosave(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    assert window._project is not None
    project = window._project
    design_id = project.designs[0].id
    calls: list[str] = []
    controller = SimpleNamespace(
        clear=lambda: calls.append("clear"),
        schedule=lambda: calls.append("schedule"),
    )
    with monkeypatch.context() as patch:
        patch.setattr(window, "_recovery_controller", controller)
        patch.setattr(window, "_recovery", object())
        patch.setattr(window, "_autosave_enabled", True)
        window._set_project(
            project,
            design_id,
            path=tmp_path / "project.antennadesk",
            dirty=True,
        )
    assert "clear" in calls
    assert "schedule" in calls
    window._dirty = False
    window._design_dirty = False
    window._autosave_pending = False


def test_set_project_with_session_skips_latest_lookup(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    project = window._project
    band = amateur_band_by_id("40m")
    assert band is not None
    plan = BandPlan((BandSelection(band, 5),))
    design = project.designs[0].with_band_plan(plan)
    project = project.with_design(design, updated_at=project.updated_at)
    starts: list[object] = []
    latest_calls: list[object] = []

    def latest(_project: object, design_id: object) -> SimpleNamespace:
        latest_calls.append(design_id)
        return SimpleNamespace(band_analysis=None, run=None)

    session = SimpleNamespace(
        release_cached_patterns=lambda: None,
        has_compactable_history=lambda: False,
        run_ids=lambda: frozenset(),
    )
    monkeypatch.setattr(window, "_latest_project_result_for", latest)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_start_design_read", starts.append)
        window._set_project(
            project,
            design.id,
            path=None,
            dirty=False,
            session=session,  # type: ignore[arg-type]
        )
    assert latest_calls == []
    assert starts == [design.id]
    assert window._band_plans[design.id] == plan
    window._session = None
    window._dirty = False


def test_set_project_preloads_latest_project_results(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    project = window._project
    first = project.designs[0]
    second = replace(first, id=uuid4(), name="Second variant")
    project = project.with_design(second, updated_at=project.updated_at)
    analysis = _analysis(first.id)
    first_result = analysis.bands[0].result
    second_result = make_completed_result()

    def latest(_project: object, design_id: object) -> SimpleNamespace:
        if design_id == first.id:
            return SimpleNamespace(band_analysis=analysis, run=None)
        return SimpleNamespace(band_analysis=None, run=SimpleNamespace(result=second_result))

    monkeypatch.setattr(window, "_latest_project_result_for", latest)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_latest_band_analysis_for", lambda *_args: None)
        window._set_project(project, first.id, path=None, dirty=False)
    assert window._band_analysis_results[first.id] is analysis
    assert window._simulation_results[first.id] is first_result
    assert window._simulation_results[second.id] is second_result
    window._dirty = False
