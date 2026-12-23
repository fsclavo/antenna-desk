# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Refresh all main-window visible text, help, menus, and actions."""

from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtWidgets import QToolButton

from ..domain.antennas.custom import CustomAntennaParameters
from .help import apply_action_help, apply_form_help, apply_help, apply_menu_help
from .workflow import WorkflowMode

if TYPE_CHECKING:
    from .main_window import MainWindow


def retranslate_window(window: MainWindow) -> None:
    """Refresh every visible label, menu, help text, and action in place."""

    window._update_title()
    window._new_action.setText(window._translator.t("action.new"))
    window._advisor_action.setText(window._translator.t("action.antenna_advisor"))
    window._reference_library_action.setText(window._translator.t("action.reference_library"))
    window._reference_library_action.setToolTip(
        window._translator.t("help.action.reference_library")
    )
    window._reference_library_action.setWhatsThis(
        window._translator.t("help.action.reference_library")
    )
    window._advisor_action.setToolTip(window._translator.t("help.action.antenna_advisor"))
    window._advisor_action.setWhatsThis(window._translator.t("help.action.antenna_advisor"))
    window._import_nec_action.setText(window._translator.t("action.import_nec"))
    window._import_mmana_action.setText(window._translator.t("action.import_mmana"))
    window._import_vna_action.setText(window._translator.t("action.import_vna"))
    window._import_vna_action.setToolTip(window._translator.t("help.action.import_vna"))
    window._import_vna_action.setWhatsThis(window._translator.t("help.action.import_vna"))
    window._open_action.setText(window._translator.t("action.open"))
    window._save_action.setText(window._translator.t("action.save"))
    window._save_as_action.setText(window._translator.t("action.save_as"))
    window._save_design_only_action.setText(window._translator.t("action.save_design_only"))
    window._save_design_only_action.setToolTip(window._translator.t("help.action.save_design_only"))
    window._save_design_only_action.setWhatsThis(
        window._translator.t("help.action.save_design_only")
    )
    window._export_bundle_action.setText(window._translator.t("action.export_project_bundle"))
    window._export_bundle_action.setToolTip(
        window._translator.t("help.action.export_project_bundle")
    )
    window._export_bundle_action.setWhatsThis(
        window._translator.t("help.action.export_project_bundle")
    )
    window._import_bundle_action.setText(window._translator.t("action.import_project_bundle"))
    window._import_bundle_action.setToolTip(
        window._translator.t("help.action.import_project_bundle")
    )
    window._import_bundle_action.setWhatsThis(
        window._translator.t("help.action.import_project_bundle")
    )
    window._locate_solver_action.setText(window._translator.t("action.locate_solver"))
    window._preferences_action.setText(window._translator.t("action.preferences"))
    window._feed_line_action.setText(window._translator.t("action.feed_line"))
    window._matching_network_action.setText(window._translator.t("action.matching_network"))
    window._balun_loss_action.setText(window._translator.t("action.balun_loss"))
    window._feed_chain_action.setText(window._translator.t("action.feed_chain"))
    window._feed_chain_action.setToolTip(window._translator.t("help.action.feed_chain"))
    window._feed_chain_action.setWhatsThis(window._translator.t("help.action.feed_chain"))
    window._feed_connection_action.setText(window._translator.t("action.feed_connection"))
    window._feed_connection_action.setToolTip(window._translator.t("help.action.feed_connection"))
    window._feed_connection_action.setWhatsThis(window._translator.t("help.action.feed_connection"))
    window._calculator_action.setText(window._translator.t("action.component_calculator"))
    window._calculator_action.setToolTip(window._translator.t("help.action.component_calculator"))
    window._calculator_action.setWhatsThis(window._translator.t("help.action.component_calculator"))
    window._materials_action.setText(window._translator.t("action.materials_reference"))
    window._materials_action.setToolTip(window._translator.t("help.action.materials_reference"))
    window._materials_action.setWhatsThis(window._translator.t("help.action.materials_reference"))
    window._tuner_match_action.setText(window._translator.t("action.tuner_match"))
    window._tuner_match_action.setToolTip(window._translator.t("help.action.tuner_match"))
    window._tuner_match_action.setWhatsThis(window._translator.t("help.action.tuner_match"))
    window._live_tuning_action.setText(window._translator.t("action.live_tuning"))
    window._live_tuning_action.setToolTip(window._translator.t("help.action.live_tuning"))
    window._live_tuning_action.setWhatsThis(window._translator.t("help.action.live_tuning"))
    window._journal_action.setText(window._translator.t("action.project_journal"))
    window._journal_action.setToolTip(window._translator.t("help.action.project_journal"))
    window._journal_action.setWhatsThis(window._translator.t("help.action.project_journal"))
    window._measurement_sessions_action.setText(window._translator.t("action.measurement_sessions"))
    window._measurement_sessions_action.setToolTip(
        window._translator.t("help.action.measurement_sessions")
    )
    window._measurement_sessions_action.setWhatsThis(
        window._translator.t("help.action.measurement_sessions")
    )
    window._tuning_action.setText(window._translator.t("action.tuning_assistant"))
    window._tuning_action.setToolTip(window._translator.t("help.action.tuning_assistant"))
    window._tuning_action.setWhatsThis(window._translator.t("help.action.tuning_assistant"))
    window._sweep_action.setText(window._translator.t("action.parameter_sweep"))
    window._sweep_action.setToolTip(window._translator.t("help.action.parameter_sweep"))
    window._sweep_action.setWhatsThis(window._translator.t("help.action.parameter_sweep"))
    window._guided_experiments_action.setText(window._translator.t("action.guided_experiments"))
    window._guided_experiments_action.setToolTip(
        window._translator.t("help.action.guided_experiments")
    )
    window._guided_experiments_action.setWhatsThis(
        window._translator.t("help.action.guided_experiments")
    )
    window._robustness_action.setText(window._translator.t("action.robustness"))
    window._robustness_action.setToolTip(window._translator.t("help.action.robustness"))
    window._robustness_action.setWhatsThis(window._translator.t("help.action.robustness"))
    window._exit_action.setText(window._translator.t("action.exit"))
    window._about_action.setText(window._translator.t("action.about"))
    window._whats_this_action.setText(window._translator.t("action.whats_this"))
    window._whats_this_action.setToolTip(window._translator.t("action.whats_this.tooltip"))
    window._view_menu.setTitle(window._translator.t("menu.view"))
    window._workflow_menu.setTitle(window._translator.t("menu.workflow_mode"))
    window._workflow_label.setText(window._translator.t("workflow.mode_label"))
    for index, mode in enumerate(WorkflowMode):
        window._workflow_combo.setItemText(
            index,
            window._translator.t(f"workflow.mode.{mode.value}"),
        )
        action = window._workflow_actions[mode]
        action.setText(window._translator.t(f"workflow.mode.{mode.value}"))
        action.setToolTip(window._translator.t(f"help.mode.{mode.value}"))
        action.setWhatsThis(window._translator.t(f"help.mode.{mode.value}"))
    apply_help(window._workflow_label, window._translator, "preferences.workflow_mode")
    apply_help(window._workflow_combo, window._translator, "preferences.workflow_mode")
    window._workflow_panel.retranslate()
    window._new_variant_action.setText(window._translator.t("action.new_variant"))
    window._rename_variant_action.setText(window._translator.t("action.rename_variant"))
    window._delete_variant_action.setText(window._translator.t("action.delete_variant"))
    window._compare_action.setText(window._translator.t("action.compare"))
    window._optimize_action.setText(window._translator.t("action.optimize"))
    window._change_template_action.setText(window._translator.t("action.change_template"))
    window._site_ground_action.setText(window._translator.t("action.site_ground"))
    window._site_ground_action.setToolTip(window._translator.t("help.action.site_ground"))
    window._site_ground_action.setWhatsThis(window._translator.t("help.action.site_ground"))
    window._installation_profile_action.setText(window._translator.t("action.installation_profile"))
    window._installation_profile_action.setToolTip(
        window._translator.t("help.action.installation_profile")
    )
    window._installation_profile_action.setWhatsThis(
        window._translator.t("help.action.installation_profile")
    )
    window._design_from_frequency_action.setText(
        window._translator.t("action.design_from_frequency")
    )
    window._scale_frequency_action.setText(window._translator.t("action.scale_frequency"))
    scale_help = window._translator.t("help.action.scale_frequency")
    window._scale_frequency_action.setToolTip(scale_help)
    window._scale_frequency_action.setWhatsThis(scale_help)
    window._apply_button.setText(window._translator.t("action.apply"))
    window._apply_button.setToolTip(window._translator.t("action.apply.tooltip"))
    window._optimize_button.setText(window._translator.t("action.optimize"))
    window._preflight_action.setText(window._translator.t("action.preflight"))
    window._preflight_action.setToolTip(window._translator.t("help.action.preflight"))
    window._preflight_action.setWhatsThis(window._translator.t("help.action.preflight"))
    window._construction_action.setText(window._translator.t("action.construction"))
    window._construction_record_action.setText(window._translator.t("action.construction_record"))
    window._construction_record_action.setToolTip(
        window._translator.t("help.action.construction_record")
    )
    window._construction_record_action.setWhatsThis(
        window._translator.t("help.action.construction_record")
    )
    window._bom_costs_action.setText(window._translator.t("action.bom_costs"))
    window._bom_costs_action.setToolTip(window._translator.t("help.action.bom_costs"))
    window._bom_costs_action.setWhatsThis(window._translator.t("help.action.bom_costs"))
    window._loads_action.setText(window._translator.t("action.loads"))
    window._transmission_lines_action.setText(window._translator.t("action.transmission_lines"))
    window._edit_custom_action.setText(window._translator.t("action.edit_custom"))
    window._convert_custom_action.setText(window._translator.t("action.convert_custom"))
    window._custom_title.setText(window._translator.t("custom.panel_title"))
    window._custom_edit.setText(window._translator.t("action.edit_custom"))
    apply_help(window._custom_edit, window._translator, "action.edit_custom")
    window._estimate_button.setText(window._translator.t("action.design_from_frequency"))
    window._custom_generator_edit.setText(window._translator.t("action.edit_generator"))
    apply_help(window._custom_generator_edit, window._translator, "action.edit_generator")
    window._custom_sweep_group.setTitle(window._translator.t("field.sweep"))
    window._custom_sweep.setText(window._translator.t("field.sweep_enabled"))
    window._solver_group.setTitle(window._translator.t("solver.group_title"))
    window._solver_timeout_label.setText(window._translator.t("solver.timeout"))
    window._solver_timeout_hint.setText(window._translator.t("solver.timeout_hint"))
    window._sweep_group.setTitle(window._translator.t("sweep.group_title"))
    window._sweep_mode_label.setText(window._translator.t("sweep.mode"))
    window._sweep_mode.setItemText(0, window._translator.t("sweep.auto"))
    window._sweep_mode.setItemText(1, window._translator.t("sweep.custom"))
    window._sweep_start_label.setText(window._translator.t("field.sweep_start"))
    window._sweep_stop_label.setText(window._translator.t("field.sweep_stop"))
    window._sweep_points_label.setText(window._translator.t("field.sweep_points"))
    window._sweep_hint.setText(window._translator.t("sweep.hint"))
    apply_form_help(window._sweep_layout, window._translator)
    window._pattern_group.setTitle(window._translator.t("pattern.settings_title"))
    window._band_group.setTitle(window._translator.t("band.group_title"))
    window._sidebar_tabs.setTabText(window._design_tab_index, window._translator.t("tab.design"))
    window._sidebar_tabs.setTabText(
        window._simulation_tab_index, window._translator.t("tab.simulation")
    )
    for index, key in (
        (window._design_tab_index, "help.tab.design"),
        (window._simulation_tab_index, "help.tab.simulation"),
    ):
        help_text = window._translator.t(key)
        window._sidebar_tabs.setTabToolTip(index, help_text)
        window._sidebar_tabs.setTabWhatsThis(index, help_text)
    apply_help(window._design_panel, window._translator, "section.design")
    apply_help(window._design_tab, window._translator, "tab.design")
    apply_help(window._simulation_tab, window._translator, "tab.simulation")
    apply_help(window._installation_label, window._translator, "section.installation")
    apply_help(window._installation_edit, window._translator, "action.installation_profile")
    apply_help(window._solver_group, window._translator, "section.solver")
    apply_help(window._sweep_group, window._translator, "section.sweep")
    apply_help(window._pattern_group, window._translator, "section.pattern")
    apply_help(window._band_group, window._translator, "section.band")
    apply_help(window._custom_sweep_group, window._translator, "section.sweep")
    apply_help(window._geometry, window._translator, "section.geometry")
    window._analyze_bands_button.setText(window._translator.t("band.analyze"))
    window._analyze_bands_action.setText(window._translator.t("band.analyze"))
    apply_help(window._analyze_bands_button, window._translator, "action.analyze_bands")
    window._analyze_bands_action.setToolTip(window._translator.t("help.action.analyze_bands"))
    window._analyze_bands_action.setWhatsThis(window._translator.t("help.action.analyze_bands"))
    window._convergence_action.setText(window._translator.t("action.convergence_study"))
    window._convergence_action.setToolTip(window._translator.t("help.action.convergence_study"))
    window._convergence_action.setWhatsThis(window._translator.t("help.action.convergence_study"))
    apply_help(window._apply_button, window._translator, "action.apply_design")
    apply_help(window._optimize_button, window._translator, "action.optimize")
    window._optimize_action.setToolTip(window._translator.t("help.action.optimize"))
    window._optimize_action.setWhatsThis(window._translator.t("help.action.optimize"))
    apply_help(window._status_label, window._translator, "status.message")
    apply_help(window._solver_label, window._translator, "status.solver")
    window._cancel_action.setToolTip(window._translator.t("help.action.cancel"))
    window._cancel_action.setWhatsThis(window._translator.t("help.action.cancel"))
    window._update_band_plan_label()
    window._update_workflow_ui()
    window._refresh_installation_summary()
    window._custom_pattern_label.setText(window._translator.t("custom.pattern_resolution"))
    window._custom_pattern_resolution.setItemText(
        0,
        window._translator.t("custom.pattern_auto"),
    )
    window._custom_pattern_frequency_label.setText(
        window._translator.t("custom.pattern_frequencies")
    )
    window._custom_pattern_frequency_mode.setItemText(
        0,
        window._translator.t("custom.pattern_frequencies_auto"),
    )
    for index, count in enumerate((5, 9, 13), start=1):
        window._custom_pattern_frequency_mode.setItemText(
            index,
            window._translator.t("custom.pattern_frequencies_option", count=count),
        )
    window._update_custom_pattern_status()
    apply_form_help(window._custom_pattern_layout, window._translator)
    window._export_csv_action.setText(window._translator.t("action.export_csv"))
    window._export_touchstone_action.setText(window._translator.t("action.export_touchstone"))
    window._export_nec_action.setText(window._translator.t("action.export_nec"))
    window._copy_nec_action.setText(window._translator.t("action.copy_nec"))
    window._export_sources_csv_action.setText(window._translator.t("action.export_sources_csv"))
    window._export_wire_schedule_csv_action.setText(
        window._translator.t("action.export_wire_schedule_csv")
    )
    window._export_bom_csv_action.setText(window._translator.t("action.export_bom_csv"))
    window._export_pattern_csv_action.setText(window._translator.t("action.export_pattern_csv"))
    window._export_pattern_png_action.setText(window._translator.t("action.export_pattern_png"))
    window._export_geometry_png_action.setText(window._translator.t("action.export_geometry_png"))
    window._export_geometry_svg_action.setText(window._translator.t("action.export_geometry_svg"))
    window._export_geometry_pdf_action.setText(window._translator.t("action.export_geometry_pdf"))
    window._export_geometry_dxf_action.setText(window._translator.t("action.export_geometry_dxf"))
    window._export_html_action.setText(window._translator.t("action.export_html"))
    window._export_pdf_action.setText(window._translator.t("action.export_pdf"))
    export_help = window._translator.t("help.action.export")
    for action in (
        window._export_csv_action,
        window._export_sources_csv_action,
        window._export_wire_schedule_csv_action,
        window._export_bom_csv_action,
        window._export_pattern_csv_action,
        window._export_pattern_png_action,
        window._export_geometry_png_action,
        window._export_geometry_svg_action,
        window._export_geometry_pdf_action,
        window._export_geometry_dxf_action,
        window._export_html_action,
        window._export_pdf_action,
    ):
        action.setToolTip(export_help)
        action.setWhatsThis(export_help)
    touchstone_help = window._translator.t("help.action.export_touchstone")
    window._export_touchstone_action.setToolTip(touchstone_help)
    window._export_touchstone_action.setWhatsThis(touchstone_help)
    nec_help = window._translator.t("help.action.export_nec")
    for action in (window._export_nec_action, window._copy_nec_action):
        action.setToolTip(nec_help)
        action.setWhatsThis(nec_help)
    window._compact_history_action.setText(window._translator.t("action.compact_history"))
    window._simulate_action.setText(window._translator.t("action.simulate"))
    window._simulate_action.setToolTip(window._translator.t("action.simulate.tooltip"))
    window._simulate_action.setWhatsThis(window._translator.t("action.simulate.tooltip"))
    window._cancel_action.setText(window._translator.t("action.cancel"))
    window._edit_menu.setTitle(window._translator.t("menu.edit"))
    window._refresh_history_actions()
    window._file_menu.setTitle(window._translator.t("menu.file"))
    window._import_menu.setTitle(window._translator.t("menu.import"))
    window._export_menu.setTitle(window._translator.t("menu.export"))
    window._design_menu.setTitle(window._translator.t("menu.design"))
    window._variants_menu.setTitle(window._translator.t("menu.variants"))
    window._custom_menu.setTitle(window._translator.t("menu.custom_wires"))
    window._simulation_menu.setTitle(window._translator.t("menu.simulation"))
    window._tools_menu.setTitle(window._translator.t("menu.tools"))
    window._help_menu.setTitle(window._translator.t("menu.help"))
    for menu, key in (
        (window._file_menu, "menu.file"),
        (window._import_menu, "menu.import"),
        (window._export_menu, "menu.export"),
        (window._edit_menu, "menu.edit"),
        (window._view_menu, "menu.view"),
        (window._workflow_menu, "menu.workflow_mode"),
        (window._design_menu, "menu.design"),
        (window._variants_menu, "menu.variants"),
        (window._custom_menu, "menu.custom_wires"),
        (window._simulation_menu, "menu.simulation"),
        (window._tools_menu, "menu.tools"),
        (window._help_menu, "menu.help"),
    ):
        apply_menu_help(menu, window._translator, key)
    for action, key in (
        (window._new_action, "action.new"),
        (window._open_action, "action.open"),
        (window._save_action, "action.save"),
        (window._save_as_action, "action.save_as"),
        (window._exit_action, "action.exit"),
        (window._import_nec_action, "action.import_nec"),
        (window._import_mmana_action, "action.import_mmana"),
        (window._undo_action, "action.undo"),
        (window._redo_action, "action.redo"),
        (window._preferences_action, "action.preferences"),
        (window._change_template_action, "action.change_template"),
        (window._construction_action, "action.construction"),
        (window._loads_action, "action.loads"),
        (window._transmission_lines_action, "action.transmission_lines"),
        (window._new_variant_action, "action.new_variant"),
        (window._rename_variant_action, "action.rename_variant"),
        (window._delete_variant_action, "action.delete_variant"),
        (window._compare_action, "action.compare"),
        (window._edit_custom_action, "action.edit_custom"),
        (window._convert_custom_action, "action.convert_custom"),
        (window._feed_line_action, "action.feed_line"),
        (window._matching_network_action, "action.matching_network"),
        (window._balun_loss_action, "action.balun_loss"),
        (window._locate_solver_action, "action.locate_solver"),
        (window._compact_history_action, "action.compact_history"),
        (window._whats_this_action, "action.whats_this"),
        (window._about_action, "action.about"),
    ):
        apply_action_help(action, window._translator, key)
    for action in (
        window._new_variant_action,
        window._undo_action,
        window._redo_action,
        window._simulate_action,
        window._cancel_action,
    ):
        button = window._toolbar.widgetForAction(action)
        if isinstance(button, QToolButton):
            button.setAccessibleName(action.text())
            button.setAccessibleDescription(action.toolTip())
    window._project_name_label.setText(window._translator.t("field.project_name"))
    window._variant_label.setText(window._translator.t("variant.label"))
    apply_help(window._project_name_label, window._translator, "field.project_name")
    apply_help(window._project_name, window._translator, "field.project_name")
    apply_help(window._variant_label, window._translator, "variant.label")
    apply_help(window._variant_combo, window._translator, "variant.label")
    window._show_geometry_panel_action.setText(window._translator.t("action.show_geometry_panel"))
    apply_action_help(
        window._show_geometry_panel_action,
        window._translator,
        "help.action.show_geometry_panel",
    )
    window._geometry_collapsed_bar.setText(window._translator.t("panel.geometry"))
    window._geometry_collapsed_bar.setAccessibleName(
        window._translator.t("action.show_geometry_panel")
    )
    apply_help(
        window._geometry_collapsed_bar,
        window._translator,
        "help.action.show_geometry_panel",
    )
    window._geometry_collapse_button.setAccessibleName(
        window._translator.t("geometry.collapse_panel")
    )
    apply_help(
        window._geometry_collapse_button,
        window._translator,
        "help.geometry.collapse_panel",
    )
    window._view_label.setText(window._translator.t("geometry.view"))
    window._view_combo.setItemText(0, window._translator.t("geometry.view_construction"))
    window._view_combo.setItemText(1, window._translator.t("geometry.view_3d"))
    apply_help(window._view_label, window._translator, "geometry.view")
    apply_help(window._view_combo, window._translator, "geometry.view")
    window._link_3d_views.setText(window._translator.t("geometry.link_3d_views"))
    apply_help(window._link_3d_views, window._translator, "geometry.link_3d_views")
    window._height_label.setText(window._translator.t("geometry.vertical_scale"))
    apply_help(window._height_label, window._translator, "geometry.vertical_scale")
    apply_help(window._height_combo, window._translator, "geometry.vertical_scale")
    window._zoom_label.setText(window._translator.t("geometry.zoom"))
    apply_help(window._zoom_label, window._translator, "geometry.zoom")
    apply_help(window._zoom_combo, window._translator, "geometry.zoom")
    window._start_page.retranslate()
    for panel in window._form_panels:
        panel.binding.form.retranslate()
    window._feed_matching_summary.retranslate()
    window._geometry.retranslate()
    window._update_hidden_label()
    window._results.retranslate()
    window._task_progress.retranslate()
    if window._project is not None and window._design_id is not None:
        design = window._project.design_by_id(window._design_id)
        if isinstance(design.parameters, CustomAntennaParameters):
            window._update_custom_panel(design)
    window._update_solver_status()
    window._update_status_text()
    window._update_actions()
