# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Action enablement, guided workflow mode, and next-step dispatch."""

from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from ..domain.antennas.custom import CustomAntennaParameters
from ..domain.antennas.design import AntennaDesignParameters
from ..domain.optimization.registry import OptimizerAvailability
from .workflow import NextStepKind, WorkflowContext, WorkflowMode, next_step

if TYPE_CHECKING:
    from .main_window import MainWindow


def _update_actions(
    window: MainWindow,
    *,
    supports_estimation: Callable[[AntennaDesignParameters], bool],
    supports_frequency_scaling: Callable[[AntennaDesignParameters], bool],
    optimizer_availability: Callable[..., OptimizerAvailability],
) -> None:
    idle = not window._simulating
    has_project = window._project is not None and window._design_id is not None
    has_designs = window._project is not None and len(window._project.designs) > 0
    has_multiple = window._project is not None and len(window._project.designs) > 1
    has_result = window._design_id is not None and window._design_id in window._simulation_results
    current_result = (
        window._simulation_results.get(window._design_id) if window._design_id is not None else None
    )
    has_sources = current_result is not None and any(
        len(frequency.source_results) > 1 for frequency in current_result.frequencies
    )
    window._new_action.setEnabled(idle)
    window._advisor_action.setEnabled(idle)
    window._reference_library_action.setEnabled(idle)
    window._apply_button.setEnabled(idle and has_project)
    window._open_action.setEnabled(idle)
    window._save_action.setEnabled(idle and has_project)
    window._save_as_action.setEnabled(idle and has_project)
    window._save_design_only_action.setEnabled(idle and has_project)
    window._export_bundle_action.setEnabled(idle and has_project)
    window._import_bundle_action.setEnabled(idle)
    window._locate_solver_action.setEnabled(idle)
    window._calculator_action.setEnabled(idle)
    window._materials_action.setEnabled(idle)
    window._site_ground_action.setEnabled(idle and has_project)
    window._tuner_match_action.setEnabled(idle and has_result)
    window._live_tuning_action.setEnabled(idle and has_project and window._solver is not None)
    window._measurement_sessions_action.setEnabled(idle and has_project)
    window._journal_action.setEnabled(idle and has_project)
    window._feed_line_action.setEnabled(idle)
    window._matching_network_action.setEnabled(idle)
    window._balun_loss_action.setEnabled(idle)
    window._feed_chain_action.setEnabled(idle and has_result)
    window._feed_connection_action.setEnabled(idle and has_project)
    window._exit_action.setEnabled(idle)
    window._new_variant_action.setEnabled(idle and has_designs)
    window._rename_variant_action.setEnabled(idle and has_designs)
    window._delete_variant_action.setEnabled(idle and has_multiple)
    window._compare_action.setEnabled(idle and has_multiple)
    design = None
    parameters = None
    if window._project is not None and window._design_id is not None:
        design = window._project.design_by_id(window._design_id)
        parameters = design.parameters
    window._update_provenance_label(design)
    is_custom = isinstance(parameters, CustomAntennaParameters)
    estimate_supported = parameters is not None and supports_estimation(parameters)
    window._change_template_action.setEnabled(idle and has_project)
    window._installation_profile_action.setEnabled(idle and has_project)
    window._installation_edit.setEnabled(idle and has_project)
    window._design_from_frequency_action.setEnabled(idle and has_project and estimate_supported)
    window._estimate_button.setEnabled(idle and has_project and estimate_supported)
    estimate_help = window._translator.t("help.action.design_from_frequency")
    if parameters is not None and not estimate_supported:
        estimate_help = f"{estimate_help} {window._estimate_unavailable_message(parameters)}"
    window._estimate_button.setToolTip(estimate_help)
    window._estimate_button.setWhatsThis(estimate_help)
    window._estimate_button.setAccessibleDescription(estimate_help)
    window._design_from_frequency_action.setToolTip(estimate_help)
    window._design_from_frequency_action.setWhatsThis(estimate_help)
    scale_supported = parameters is not None and supports_frequency_scaling(parameters)
    window._scale_frequency_action.setEnabled(idle and has_project and scale_supported)
    scale_hint = window._translator.t("help.action.scale_frequency")
    if parameters is not None and not scale_supported:
        scale_hint = window._translator.t("scale_frequency.unsupported")
    window._scale_frequency_action.setToolTip(scale_hint)
    window._scale_frequency_action.setWhatsThis(scale_hint)
    band_enabled = idle and has_project and window._solver is not None
    window._analyze_bands_action.setEnabled(band_enabled)
    window._analyze_bands_button.setEnabled(band_enabled)
    window._convergence_action.setEnabled(band_enabled)
    hexbeam_band = window._optimizer_hexbeam_band(parameters)
    optimizer = (
        optimizer_availability(parameters, hexbeam_band=hexbeam_band)
        if parameters is not None
        else None
    )
    optimize_available = optimizer is not None and optimizer.available
    optimize_enabled = idle and has_project and optimize_available and window._solver is not None
    optimize_hint = window._translator.t("help.action.optimize")
    if optimizer is not None and not optimizer.available and optimizer.reason_key:
        optimize_hint = window._translator.t(
            optimizer.reason_key,
            **optimizer.reason_values,
        )
    window._optimize_action.setEnabled(optimize_enabled)
    window._optimize_button.setEnabled(optimize_enabled)
    window._optimize_action.setToolTip(optimize_hint)
    window._optimize_button.setToolTip(optimize_hint)
    has_measurements = bool(window._project.measurements) if window._project is not None else False
    window._tuning_action.setEnabled(
        idle
        and has_project
        and has_measurements
        and window._tuning_supported(parameters)
        and window._solver is not None
    )
    window._sweep_action.setEnabled(
        idle and has_project and window._sweep_supported(parameters) and window._solver is not None
    )
    window._guided_experiments_action.setEnabled(
        idle and has_project and window._sweep_supported(parameters) and window._solver is not None
    )
    window._robustness_action.setEnabled(
        idle
        and has_project
        and window._robustness_supported(parameters)
        and window._solver is not None
    )
    window._preflight_action.setEnabled(idle and has_project)
    window._construction_action.setEnabled(idle and has_project)
    window._construction_record_action.setEnabled(idle and has_project)
    window._bom_costs_action.setEnabled(idle and has_project)
    window._loads_action.setEnabled(idle and has_project)
    window._transmission_lines_action.setEnabled(idle and has_project)
    window._edit_custom_action.setEnabled(idle and has_project and is_custom)
    window._convert_custom_action.setEnabled(idle and has_project and not is_custom)
    window._import_nec_action.setEnabled(idle)
    window._import_mmana_action.setEnabled(idle)
    window._import_vna_action.setEnabled(idle and has_project)
    window._export_csv_action.setEnabled(idle and has_result)
    window._export_touchstone_action.setEnabled(idle and has_result)
    window._export_nec_action.setEnabled(idle and has_project)
    window._copy_nec_action.setEnabled(idle and has_project)
    window._export_sources_csv_action.setEnabled(idle and has_sources)
    window._export_wire_schedule_csv_action.setEnabled(idle and has_project)
    window._export_bom_csv_action.setEnabled(idle and has_project)
    window._export_pattern_csv_action.setEnabled(idle and has_result)
    window._export_pattern_png_action.setEnabled(idle and has_result)
    window._export_geometry_png_action.setEnabled(idle and has_project)
    window._export_geometry_svg_action.setEnabled(idle and has_project)
    window._export_geometry_pdf_action.setEnabled(idle and has_project)
    window._export_geometry_dxf_action.setEnabled(idle and has_project)
    window._export_html_action.setEnabled(idle and has_result)
    window._export_pdf_action.setEnabled(idle and has_result)
    has_history = window._has_compactable_history()
    window._compact_history_action.setEnabled(idle and has_history)
    window._simulate_action.setEnabled(idle and has_project and window._solver is not None)
    window._cancel_action.setEnabled(window._simulating and window._cancel_token is not None)
    window._form.setEnabled(idle and has_project and not is_custom)
    window._design_stack.setEnabled(idle and has_project)
    window._custom_edit.setEnabled(idle and has_project and is_custom)
    window._project_name.setEnabled(idle and has_project)
    window._variant_combo.setEnabled(idle and has_designs)
    window._solver_group.setEnabled(idle and has_project)
    window._sweep_group.setEnabled(idle and has_project)
    window._toolbar.setVisible(has_project)
    window._update_workflow_ui()


def _workflow_context(window: MainWindow) -> WorkflowContext:
    if window._project is None or window._design_id is None:
        return WorkflowContext(
            has_project=False,
            has_solver=window._solver is not None,
            has_result=False,
        )
    design = window._project.design_by_id(window._design_id)
    result = window._simulation_results.get(window._design_id)
    design_swr: float | None = None
    if result is not None and result.frequencies:
        target_hz = design.parameters.frequency_hz
        closest = min(
            result.frequencies,
            key=lambda item: abs(item.frequency_hz - target_hz),
        )
        design_swr = closest.swr
    return WorkflowContext(
        has_project=True,
        has_solver=window._solver is not None,
        has_result=result is not None,
        result_status=result.status if result is not None else None,
        design_swr=design_swr,
        reviewed_swr=window._design_id in window._workflow_reviewed_swr,
        construction_viewed=window._design_id in window._workflow_construction_viewed,
        has_measurement=bool(window._project.measurements),
        measurement_compared=window._design_id in window._workflow_measurement_compared,
    )


def _update_workflow_ui(window: MainWindow) -> None:
    panel = getattr(window, "_workflow_panel", None)
    if panel is None:
        return
    panel.set_guided(window._workflow_mode is WorkflowMode.GUIDED)
    panel.set_step(next_step(window._workflow_context()))
    panel.setVisible(window._workflow_mode is not WorkflowMode.ADVANCED)


def _set_workflow_mode(
    window: MainWindow,
    mode: WorkflowMode,
    *,
    save: bool = True,
) -> None:
    changed = mode is not window._workflow_mode
    window._workflow_mode = mode
    window._sync_workflow_controls()
    window._apply_workflow_mode()
    if changed and save:
        window._save_preferences()


def _sync_workflow_controls(window: MainWindow) -> None:
    combo = getattr(window, "_workflow_combo", None)
    if combo is not None:
        combo.blockSignals(True)
        index = combo.findData(window._workflow_mode.value)
        if index >= 0:
            combo.setCurrentIndex(index)
        combo.blockSignals(False)
    for mode, action in window._workflow_actions.items():
        action.blockSignals(True)
        action.setChecked(mode is window._workflow_mode)
        action.blockSignals(False)


def _on_workflow_combo_changed(
    window: MainWindow,
    _index: int,
) -> None:
    value = window._workflow_combo.currentData()
    if not isinstance(value, str):
        return
    try:
        mode = WorkflowMode(value)
    except ValueError:
        return
    window._set_workflow_mode(mode)


def _apply_workflow_mode(window: MainWindow) -> None:
    guided = window._workflow_mode is WorkflowMode.GUIDED
    advanced = window._workflow_mode is WorkflowMode.ADVANCED
    window._sidebar_tabs.tabBar().setVisible(not guided)
    window._sidebar_tabs.setTabVisible(window._simulation_tab_index, not guided)
    if window._last_applied_workflow_mode is not window._workflow_mode:
        window._sidebar_tabs.setCurrentWidget(
            window._simulation_tab if advanced else window._design_tab
        )
        window._last_applied_workflow_mode = window._workflow_mode
    for action in (
        window._loads_action,
        window._transmission_lines_action,
        window._feed_line_action,
        window._matching_network_action,
        window._balun_loss_action,
        window._feed_chain_action,
        window._feed_connection_action,
        window._optimize_action,
        window._compact_history_action,
        window._calculator_action,
        window._materials_action,
        window._tuner_match_action,
        window._live_tuning_action,
        window._measurement_sessions_action,
        window._journal_action,
        window._tuning_action,
        window._sweep_action,
        window._guided_experiments_action,
        window._robustness_action,
        window._import_nec_action,
        window._import_mmana_action,
    ):
        action.setVisible(not guided)
    window._import_separator.setVisible(not guided)
    window._simulation_feed_separator.setVisible(not guided)
    window._custom_menu.menuAction().setVisible(not guided)
    window._optimize_button.setVisible(not guided)
    window._feed_matching_summary.setVisible(not guided)
    window._workflow_panel.set_guided(guided)
    window._workflow_panel.setVisible(not advanced)
    window._update_workflow_ui()


def _on_next_step_action(
    window: MainWindow,
    kind: object,
) -> None:
    if not isinstance(kind, NextStepKind):
        return
    if kind is NextStepKind.CREATE_PROJECT:
        window.new_antenna()
    elif kind is NextStepKind.CONFIGURE_SOLVER:
        window.locate_solver()
    elif kind is NextStepKind.SIMULATE:
        window.simulate()
    elif kind is NextStepKind.REVIEW_DIAGNOSTICS:
        window._results.show_diagnostics()
    elif kind is NextStepKind.REVIEW_SWR:
        if window._design_id is not None:
            window._workflow_reviewed_swr.add(window._design_id)
        window._results.show_impedance()
        window._update_workflow_ui()
    elif kind is NextStepKind.BUILD_SHEET:
        window.show_construction_sheet()
    elif kind is NextStepKind.MEASURE:
        window.import_vna_data()
    elif kind is NextStepKind.COMPARE_MEASUREMENT:
        if window._design_id is not None:
            window._workflow_measurement_compared.add(window._design_id)
        window._results.show_measurements()
        window._update_workflow_ui()
    else:
        window.export_pdf_report()


def _on_results_tab_changed(
    window: MainWindow,
    view: str,
) -> None:
    if window._design_id is None:
        return
    if view == "pattern":
        window._ensure_patterns_for_current_result()
    elif view == "impedance":
        window._workflow_reviewed_swr.add(window._design_id)
    elif view == "measurements":
        window._workflow_measurement_compared.add(window._design_id)
    window._update_workflow_ui()
