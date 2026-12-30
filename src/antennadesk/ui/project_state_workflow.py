# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Project loading, design selection, variants, and empty-state workflows."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path
from typing import TYPE_CHECKING
from uuid import UUID

from ..application.project_session import ProjectSession
from ..application.simulation_specs import DEFAULT_GENERATED_SWEEP_POINTS
from ..application.use_cases.read_project import ProjectReadResult
from ..domain.antennas.custom import CustomAntennaParameters
from ..domain.antennas.family import antenna_family
from ..domain.antennas.matching_network import MatchingNetworkPosition
from ..domain.common.time import utc_now
from ..domain.projects.project import DesignVariant, Project
from ..domain.simulation.band_result import BandResult
from .units import DisplayUnits

if TYPE_CHECKING:
    from .history import ProjectSnapshot
    from .main_window import MainWindow


def _restore_project_snapshot(
    window: MainWindow,
    snapshot: ProjectSnapshot,
) -> None:
    if snapshot.project is None or window._history_restoring:
        return
    window._history_restoring = True
    try:
        current_runs = window._project.simulation_runs if window._project is not None else ()
        valid_design_ids = {design.id for design in snapshot.project.designs}
        merged_runs = tuple(run for run in current_runs if run.design_id in valid_design_ids)
        project = replace(
            snapshot.project,
            simulation_runs=merged_runs,
            updated_at=utc_now(),
        )
        window._project = project
        selected_id: UUID | None
        if snapshot.design_id is not None:
            try:
                project.design_by_id(snapshot.design_id)
                selected_id = snapshot.design_id
            except ValueError:
                selected_id = project.designs[0].id if project.designs else None
        else:
            selected_id = project.designs[0].id if project.designs else None
        window._design_id = selected_id
        window._feed_line = project.feed_line
        window._matching_network = project.matching_network
        window._matching_network_position = project.matching_network_position
        window._matching_network_design = project.matching_network_design
        window._balun_loss = project.balun_loss
        window._current_balun = project.current_balun
        window._form_dirty = False
        window._simulation_results = {}
        window._band_analysis_results = {}
        window._selected_band_ids = {}
        window._band_plans = {}
        for project_design in project.designs:
            if project_design.band_plan is not None:
                window._band_plans[project_design.id] = project_design.band_plan
        window._results.set_band_analysis(None)
        window._refresh_measurements()
        window._project_name_updating = True
        window._project_name.setText(project.name)
        window._project_name_updating = False
        window._populate_variants(selected_id)
        if selected_id is not None:
            window._select_design(selected_id)
        else:
            window._results.set_result(None)
        window._update_dirty_from_signature()
        window._refresh_installation_summary()
        window._update_title()
        window._update_actions()
        window._update_status_text()
    finally:
        window._history_restoring = False


def _populate_variants(window: MainWindow, target_id: UUID | None = None) -> None:
    if window._project is None:
        return
    target = target_id if target_id is not None else window._design_id
    window._updating_variants = True
    window._variant_combo.blockSignals(True)
    window._variant_combo.clear()
    for design in window._project.designs:
        window._variant_combo.addItem(design.name, str(design.id))
    window._variant_combo.blockSignals(False)
    window._updating_variants = False
    if target is not None:
        window._set_variant_combo(target)


def _set_variant_combo(window: MainWindow, design_id: UUID) -> None:
    index = window._variant_combo.findData(str(design_id))
    if index < 0:
        return
    previous = window._updating_variants
    window._updating_variants = True
    window._variant_combo.blockSignals(True)
    window._variant_combo.setCurrentIndex(index)
    window._variant_combo.blockSignals(False)
    window._updating_variants = previous


def _update_custom_panel(window: MainWindow, design: DesignVariant) -> None:
    parameters = design.parameters
    if not isinstance(parameters, CustomAntennaParameters):
        return
    family = antenna_family(parameters)
    template = parameters.generator_name or window._translator.t("catalog.custom")
    window._custom_family.setText(
        window._translator.t("custom.family", value=window._translator.t(f"family.{family.value}"))
    )
    window._custom_generator.setText(window._translator.t("custom.template", value=template))
    display_units = DisplayUnits(window._unit_system, window._length_policy)
    total_length = sum(wire.length_m for wire in design.antenna.wires)
    window._custom_summary.setText(
        window._translator.t_plural(
            "custom.summary",
            len(design.antenna.wires),
            length=display_units.format_length(total_length, trim=False),
        )
    )
    window._custom_generator_edit.setVisible(
        parameters.generator_id
        in {
            "inverted_l",
            "inverted_v",
            "magnetic_loop",
            "ocfd",
            "yagi",
            "vertical",
            "half_square",
            "bobtail_curtain",
        }
    )
    index = (
        0
        if window._custom_run_pattern_step_deg is None
        else window._custom_pattern_resolution.findData(window._custom_run_pattern_step_deg)
    )
    if index >= 0:
        window._custom_pattern_resolution.blockSignals(True)
        window._custom_pattern_resolution.setCurrentIndex(index)
        window._custom_pattern_resolution.blockSignals(False)
    if window._custom_sweep_center_hz != design.parameters.frequency_hz:
        window._custom_sweep_center_hz = design.parameters.frequency_hz
        if parameters.generator_id == "g5rv":
            window._custom_sweep_start.setValue(3.5)
            window._custom_sweep_stop.setValue(30.0)
            window._custom_sweep_points.setValue(DEFAULT_GENERATED_SWEEP_POINTS)
        elif parameters.generator_id in {"zs6bkw", "zepp"}:
            window._custom_sweep_start.setValue(7.0)
            window._custom_sweep_stop.setValue(29.7)
            window._custom_sweep_points.setValue(DEFAULT_GENERATED_SWEEP_POINTS)
        else:
            center_mhz = design.parameters.frequency_hz / 1_000_000.0
            window._custom_sweep_start.setValue(center_mhz * 0.95)
            window._custom_sweep_stop.setValue(center_mhz * 1.05)
            window._custom_sweep_points.setValue(100)
        window._custom_sweep.setChecked(True)
    window._update_custom_pattern_status()


def _select_design(window: MainWindow, design_id: UUID) -> None:
    if window._project is None:
        return
    if window._design_id is not None and window._design_id != design_id:
        window._release_pattern_caches()
    design = window._project.design_by_id(design_id)
    window._design_id = design_id
    window._form_dirty = False
    window._sweep_custom_initialized = False
    if design.band_plan is not None:
        window._band_plans[design_id] = design.band_plan
    window._update_provenance_label(design)
    window._loads = design.antenna.loads
    window._transmission_lines = design.antenna.transmission_lines
    if isinstance(design.parameters, CustomAntennaParameters):
        window._design_stack.setCurrentWidget(window._custom_panel)
        window._update_custom_panel(design)
    else:
        binding = window._form_bindings.get(type(design.parameters))
        if binding is None:
            raise TypeError(f"no form binding for {type(design.parameters).__name__}")
        window._design_stack.setCurrentWidget(binding.scroll)
        binding.set_parameters(design.parameters)
    window._results.set_design(design)
    window._set_geometry_model(design)
    window._auto_select_view(design)
    window._set_variant_combo(design_id)
    skip_lazy_result = window._skip_lazy_result_load == design_id
    window._skip_lazy_result_load = None
    analysis = window._band_analysis_results.get(design_id)
    cached_result = window._simulation_results.get(design_id)
    if (
        analysis is None
        and cached_result is None
        and window._session is not None
        and window._project is not None
        and not skip_lazy_result
    ):
        window._results.set_band_analysis(None)
        window._results.set_result(None)
        window._last_result = None
        window._last_status_key = "status.loading_design"
        window._update_status_text()
        window._start_design_read(design_id)
        return
    if analysis is None and window._project is not None and not skip_lazy_result:
        try:
            analysis = window._latest_band_analysis_for(window._project, design_id)
        except Exception as exc:
            window._report_run_error(design_id, exc)
            analysis = None
        if analysis is not None:
            window._band_analysis_results[design_id] = analysis
            window._remember_band_plan(analysis)
    result = window._simulation_results.get(design_id)
    active_band: BandResult | None = None
    if analysis is not None and analysis.bands:
        selected_id = window._selected_band_ids.get(design_id, analysis.bands[0].band.name)
        selected = analysis.result_for_band(selected_id) or analysis.bands[0]
        window._selected_band_ids[design_id] = selected.band.name
        result = selected.result
        active_band = selected
        window._simulation_results[design_id] = result
        window._results.set_band_analysis(analysis)
    else:
        window._results.set_band_analysis(None)
        if result is None and window._project is not None and not skip_lazy_result:
            try:
                latest_run = window._latest_run_for(design_id)
            except Exception as exc:
                window._report_run_error(design_id, exc)
                latest_run = None
            if latest_run is not None:
                result = latest_run.result
                window._simulation_results[design_id] = result
    window._last_result = result
    window._update_band_plan_label()
    window._results.set_result(result, band=active_band)
    window._last_status_key = (
        window._result_status_key(result.status) if result is not None else "status.ready"
    )
    window._update_status_text()
    window._update_actions()
    window._update_height_control()
    window._update_custom_pattern_status()
    window._refresh_auto_sweep_display()
    window._refresh_feed_matching_summary()


def _on_variant_changed(window: MainWindow, *_args: object) -> None:
    if window._updating_variants or window._project is None:
        return
    value = window._variant_combo.currentData()
    if not isinstance(value, str):
        return
    try:
        design_id = UUID(value)
    except ValueError:
        return
    if design_id == window._design_id:
        return
    previous_id = window._design_id
    if window._form_dirty:
        try:
            window._apply_fields()
        except Exception as exc:
            window._show_error(
                window._translator.t("error.invalid_design", message=window._validation_text(exc))
            )
            if previous_id is not None:
                window._set_variant_combo(previous_id)
            return
    window._select_design(design_id)


def _show_empty_state(window: MainWindow) -> None:
    window._project = None
    window._design_id = None
    window._feed_line = None
    window._matching_network = None
    window._matching_network_position = MatchingNetworkPosition.FEEDPOINT
    window._matching_network_design = None
    window._balun_loss = None
    window._current_balun = False
    window._current_path = None
    window._dirty = False
    window._design_dirty = False
    window._autosave_pending = False
    window._form_dirty = False
    window._last_result = None
    window._simulation_results = {}
    window._band_analysis_results = {}
    window._band_plans = {}
    window._selected_band_ids = {}
    window._simulation_design_id = None
    window._band_analysis_design_id = None
    window._workflow_reviewed_swr.clear()
    window._workflow_construction_viewed.clear()
    window._workflow_measurement_compared.clear()
    window._loads = ()
    window._transmission_lines = ()
    window._undo_stack.clear()
    window._clean_signature = None
    window._clean_run_ids = frozenset()
    window._project_name_updating = True
    window._project_name.clear()
    window._project_name_updating = False
    window._variant_combo.clear()
    window._results.set_band_analysis(None)
    window._results.set_result(None)
    window._results.set_design(None)
    window._results.set_measurements(())
    window._geometry.clear_model()
    window._main_stack.setCurrentWidget(window._start_page)
    window._last_status_key = "status.ready"
    window._refresh_feed_matching_summary()
    window._refresh_installation_summary()
    window._update_title()
    window._update_status_text()
    window._update_actions()


def _set_project(
    window: MainWindow,
    project: Project,
    design_id: UUID,
    *,
    path: Path | None,
    dirty: bool,
    session: ProjectSession | None = None,
    read_result: ProjectReadResult | None = None,
) -> None:
    window._recovery_controller.clear()
    if window._session is not None:
        window._release_pattern_caches()
    window._project = project
    window._session = session
    window._reported_run_errors.clear()
    window._design_id = design_id
    window._feed_line = project.feed_line
    window._matching_network = project.matching_network
    window._matching_network_position = project.matching_network_position
    window._matching_network_design = project.matching_network_design
    window._balun_loss = project.balun_loss
    window._current_balun = project.current_balun
    window._current_path = path
    if path is not None:
        window._recent_projects.add(path, project.name)
        window._refresh_start_page_recents()
    window._dirty = dirty
    window._design_dirty = dirty
    window._autosave_pending = dirty
    window._form_dirty = False
    window._last_result = None
    window._simulation_results = {}
    window._band_analysis_results = {}
    window._band_plans = {}
    window._selected_band_ids = {}
    window._skip_lazy_result_load = None
    if read_result is not None and read_result.design_id is not None:
        selected = read_result.design_id
        if read_result.band_analysis is not None and read_result.band_analysis.bands:
            window._band_analysis_results[selected] = read_result.band_analysis
            window._remember_band_plan(read_result.band_analysis)
            window._simulation_results[selected] = read_result.band_analysis.bands[0].result
        elif read_result.run is not None:
            window._simulation_results[selected] = read_result.run.result
        window._skip_lazy_result_load = selected
    for project_design in project.designs:
        if project_design.band_plan is not None:
            window._band_plans[project_design.id] = project_design.band_plan
        if session is not None:
            continue
        latest = window._latest_project_result_for(project, project_design.id)
        if latest.band_analysis is not None and latest.band_analysis.bands:
            window._band_analysis_results[project_design.id] = latest.band_analysis
            window._remember_band_plan(latest.band_analysis)
            window._simulation_results[project_design.id] = latest.band_analysis.bands[0].result
            continue
        if latest.run is not None:
            window._simulation_results[project_design.id] = latest.run.result
    window._simulation_design_id = None
    window._band_analysis_design_id = None
    window._workflow_reviewed_swr.clear()
    window._workflow_construction_viewed.clear()
    window._workflow_measurement_compared.clear()
    window._results.set_band_analysis(None)
    window._results.set_result(None)
    window._refresh_measurements()
    window._project_name_updating = True
    window._project_name.setText(project.name)
    window._project_name_updating = False
    window._main_stack.setCurrentWidget(window._editor_panel)
    window._populate_variants(design_id)
    window._select_design(design_id)
    window._undo_stack.clear()
    window._history_depth = 0
    window._history_restoring = False
    if not dirty:
        window._clean_signature = window._current_project_signature()
        window._clean_run_ids = window._current_run_ids()
    window._dirty = dirty
    window._design_dirty = dirty
    window._autosave_pending = dirty
    if dirty and window._autosave_enabled and window._recovery is not None:
        window._recovery_controller.schedule()
    window._refresh_installation_summary()
    window._update_title()
    window._update_actions()
    window._refresh_history_actions()
