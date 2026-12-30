# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the main-window QAction set and connect its signals."""

from __future__ import annotations

from dataclasses import dataclass, fields
from typing import TYPE_CHECKING

from PySide6.QtGui import QAction, QActionGroup, QKeySequence
from PySide6.QtWidgets import QStyle, QWhatsThis

from .workflow import WorkflowMode

if TYPE_CHECKING:
    from .main_window import MainWindow


@dataclass(slots=True)
class MainWindowActions:
    undo_action: QAction
    redo_action: QAction
    new_action: QAction
    advisor_action: QAction
    reference_library_action: QAction
    import_nec_action: QAction
    import_mmana_action: QAction
    import_vna_action: QAction
    open_action: QAction
    save_action: QAction
    save_as_action: QAction
    save_design_only_action: QAction
    export_bundle_action: QAction
    import_bundle_action: QAction
    locate_solver_action: QAction
    preferences_action: QAction
    feed_line_action: QAction
    matching_network_action: QAction
    balun_loss_action: QAction
    feed_chain_action: QAction
    feed_connection_action: QAction
    show_geometry_panel_action: QAction
    exit_action: QAction
    about_action: QAction
    whats_this_action: QAction
    workflow_guided_action: QAction
    workflow_standard_action: QAction
    workflow_advanced_action: QAction
    workflow_actions: dict[WorkflowMode, QAction]
    workflow_action_group: QActionGroup
    new_variant_action: QAction
    rename_variant_action: QAction
    delete_variant_action: QAction
    compare_action: QAction
    optimize_action: QAction
    change_template_action: QAction
    site_ground_action: QAction
    installation_profile_action: QAction
    design_from_frequency_action: QAction
    scale_frequency_action: QAction
    preflight_action: QAction
    construction_action: QAction
    construction_record_action: QAction
    bom_costs_action: QAction
    loads_action: QAction
    transmission_lines_action: QAction
    edit_custom_action: QAction
    convert_custom_action: QAction
    export_csv_action: QAction
    export_touchstone_action: QAction
    export_nec_action: QAction
    copy_nec_action: QAction
    export_sources_csv_action: QAction
    export_wire_schedule_csv_action: QAction
    export_bom_csv_action: QAction
    export_pattern_csv_action: QAction
    export_pattern_png_action: QAction
    export_geometry_png_action: QAction
    export_geometry_svg_action: QAction
    export_geometry_pdf_action: QAction
    export_geometry_dxf_action: QAction
    export_html_action: QAction
    export_pdf_action: QAction
    compact_history_action: QAction
    calculator_action: QAction
    materials_action: QAction
    tuner_match_action: QAction
    live_tuning_action: QAction
    measurement_sessions_action: QAction
    journal_action: QAction
    tuning_action: QAction
    sweep_action: QAction
    guided_experiments_action: QAction
    robustness_action: QAction
    simulate_action: QAction
    analyze_bands_action: QAction
    convergence_action: QAction
    cancel_action: QAction


class MainWindowActionHost:
    """Typed mixin for MainWindow action attributes bound after construction."""

    _undo_action: QAction
    _redo_action: QAction
    _new_action: QAction
    _advisor_action: QAction
    _reference_library_action: QAction
    _import_nec_action: QAction
    _import_mmana_action: QAction
    _import_vna_action: QAction
    _open_action: QAction
    _save_action: QAction
    _save_as_action: QAction
    _save_design_only_action: QAction
    _export_bundle_action: QAction
    _import_bundle_action: QAction
    _locate_solver_action: QAction
    _preferences_action: QAction
    _feed_line_action: QAction
    _matching_network_action: QAction
    _balun_loss_action: QAction
    _feed_chain_action: QAction
    _feed_connection_action: QAction
    _show_geometry_panel_action: QAction
    _exit_action: QAction
    _about_action: QAction
    _whats_this_action: QAction
    _workflow_guided_action: QAction
    _workflow_standard_action: QAction
    _workflow_advanced_action: QAction
    _workflow_actions: dict[WorkflowMode, QAction]
    _workflow_action_group: QActionGroup
    _new_variant_action: QAction
    _rename_variant_action: QAction
    _delete_variant_action: QAction
    _compare_action: QAction
    _optimize_action: QAction
    _change_template_action: QAction
    _site_ground_action: QAction
    _installation_profile_action: QAction
    _design_from_frequency_action: QAction
    _scale_frequency_action: QAction
    _preflight_action: QAction
    _construction_action: QAction
    _construction_record_action: QAction
    _bom_costs_action: QAction
    _loads_action: QAction
    _transmission_lines_action: QAction
    _edit_custom_action: QAction
    _convert_custom_action: QAction
    _export_csv_action: QAction
    _export_touchstone_action: QAction
    _export_nec_action: QAction
    _copy_nec_action: QAction
    _export_sources_csv_action: QAction
    _export_wire_schedule_csv_action: QAction
    _export_bom_csv_action: QAction
    _export_pattern_csv_action: QAction
    _export_pattern_png_action: QAction
    _export_geometry_png_action: QAction
    _export_geometry_svg_action: QAction
    _export_geometry_pdf_action: QAction
    _export_geometry_dxf_action: QAction
    _export_html_action: QAction
    _export_pdf_action: QAction
    _compact_history_action: QAction
    _calculator_action: QAction
    _materials_action: QAction
    _tuner_match_action: QAction
    _live_tuning_action: QAction
    _measurement_sessions_action: QAction
    _journal_action: QAction
    _tuning_action: QAction
    _sweep_action: QAction
    _guided_experiments_action: QAction
    _robustness_action: QAction
    _simulate_action: QAction
    _analyze_bands_action: QAction
    _convergence_action: QAction
    _cancel_action: QAction


def build_main_window_actions(window: MainWindow) -> MainWindowActions:
    """Create all window actions, shortcuts, signals, and icons."""

    undo_action = QAction(window)
    undo_action.setShortcut(QKeySequence.StandardKey.Undo)
    undo_action.triggered.connect(window._undo_project)
    redo_action = QAction(window)
    redo_action.setShortcut(QKeySequence.StandardKey.Redo)
    redo_action.triggered.connect(window._redo_project)
    window._undo_stack.indexChanged.connect(lambda _index: window._refresh_history_actions())

    new_action = QAction(window)
    new_action.setShortcut(QKeySequence.StandardKey.New)
    new_action.triggered.connect(lambda: window.new_antenna())
    advisor_action = QAction(window)
    advisor_action.triggered.connect(lambda: window.show_antenna_advisor())
    reference_library_action = QAction(window)
    reference_library_action.triggered.connect(lambda: window.show_reference_library())
    import_nec_action = QAction(window)
    import_nec_action.triggered.connect(lambda: window.import_nec_deck())
    import_mmana_action = QAction(window)
    import_mmana_action.triggered.connect(lambda: window.import_mmana_file())
    import_vna_action = QAction(window)
    import_vna_action.triggered.connect(lambda: window.import_vna_data())

    open_action = QAction(window)
    open_action.setShortcut(QKeySequence.StandardKey.Open)
    open_action.triggered.connect(lambda: window.open_project())

    save_action = QAction(window)
    save_action.setShortcut(QKeySequence.StandardKey.Save)
    save_action.triggered.connect(lambda: window.save_project())

    save_as_action = QAction(window)
    save_as_action.setShortcut(QKeySequence.StandardKey.SaveAs)
    save_as_action.triggered.connect(lambda: window.save_project_as())

    save_design_only_action = QAction(window)
    save_design_only_action.triggered.connect(lambda: window.save_design_only())

    export_bundle_action = QAction(window)
    export_bundle_action.triggered.connect(lambda: window.export_project_bundle())
    import_bundle_action = QAction(window)
    import_bundle_action.triggered.connect(lambda: window.import_project_bundle())

    locate_solver_action = QAction(window)
    locate_solver_action.triggered.connect(lambda: window.locate_solver())

    preferences_action = QAction(window)
    preferences_action.setShortcut(QKeySequence("Ctrl+,"))
    preferences_action.triggered.connect(lambda: window.show_preferences())

    feed_line_action = QAction(window)
    feed_line_action.triggered.connect(lambda: window.configure_feed_line())
    matching_network_action = QAction(window)
    matching_network_action.triggered.connect(lambda: window.configure_matching_network())
    balun_loss_action = QAction(window)
    balun_loss_action.triggered.connect(lambda: window.configure_balun_loss())
    feed_chain_action = QAction(window)
    feed_chain_action.triggered.connect(lambda: window.show_feed_chain_budget())
    feed_connection_action = QAction(window)
    feed_connection_action.triggered.connect(lambda: window.show_feed_connection())

    show_geometry_panel_action = QAction(window)
    show_geometry_panel_action.setCheckable(True)
    show_geometry_panel_action.setChecked(window._geometry_panel_visible)
    show_geometry_panel_action.setShortcut(QKeySequence("Ctrl+Shift+G"))
    show_geometry_panel_action.triggered.connect(window._on_show_geometry_panel_triggered)

    exit_action = QAction(window)
    exit_action.setShortcut(QKeySequence.StandardKey.Quit)
    exit_action.triggered.connect(window.close)

    about_action = QAction(window)
    about_action.triggered.connect(lambda: window.show_about())
    whats_this_action = QAction(window)
    whats_this_action.setShortcut(QKeySequence("Shift+F1"))
    whats_this_action.triggered.connect(lambda: QWhatsThis.enterWhatsThisMode())

    workflow_guided_action = QAction(window)
    workflow_standard_action = QAction(window)
    workflow_advanced_action = QAction(window)
    workflow_actions = {
        WorkflowMode.GUIDED: workflow_guided_action,
        WorkflowMode.STANDARD: workflow_standard_action,
        WorkflowMode.ADVANCED: workflow_advanced_action,
    }
    workflow_action_group = QActionGroup(window)
    workflow_action_group.setExclusive(True)
    for mode, action in workflow_actions.items():
        action.setCheckable(True)
        action.setData(mode.value)
        action.triggered.connect(lambda checked=False, mode=mode: window._set_workflow_mode(mode))
        workflow_action_group.addAction(action)

    new_variant_action = QAction(window)
    new_variant_action.setShortcut(QKeySequence("Ctrl+Shift+N"))
    new_variant_action.triggered.connect(lambda: window.new_variant())
    rename_variant_action = QAction(window)
    rename_variant_action.triggered.connect(lambda: window.rename_variant())
    delete_variant_action = QAction(window)
    delete_variant_action.triggered.connect(lambda: window.delete_variant())
    compare_action = QAction(window)
    compare_action.triggered.connect(lambda: window.compare_variants())
    optimize_action = QAction(window)
    optimize_action.triggered.connect(lambda: window.optimize_current_design())
    change_template_action = QAction(window)
    change_template_action.setShortcut(QKeySequence("Ctrl+Shift+T"))
    change_template_action.triggered.connect(lambda: window.change_template())
    site_ground_action = QAction(window)
    site_ground_action.triggered.connect(lambda: window.show_site_ground())

    installation_profile_action = QAction(window)
    installation_profile_action.triggered.connect(lambda: window.edit_installation_profile())
    design_from_frequency_action = QAction(window)
    design_from_frequency_action.setShortcut(QKeySequence("Ctrl+Shift+E"))
    design_from_frequency_action.triggered.connect(lambda: window.design_from_frequency())
    scale_frequency_action = QAction(window)
    scale_frequency_action.triggered.connect(lambda: window.scale_geometry_to_frequency())
    preflight_action = QAction(window)
    preflight_action.triggered.connect(lambda: window.show_preflight())
    construction_action = QAction(window)
    construction_action.triggered.connect(lambda: window.show_construction_sheet())
    construction_record_action = QAction(window)
    construction_record_action.triggered.connect(lambda: window.edit_construction_record())
    bom_costs_action = QAction(window)
    bom_costs_action.triggered.connect(lambda: window.edit_bom_costs())
    loads_action = QAction(window)
    loads_action.triggered.connect(lambda: window.edit_loads())
    transmission_lines_action = QAction(window)
    transmission_lines_action.triggered.connect(lambda: window.edit_transmission_lines())
    edit_custom_action = QAction(window)
    edit_custom_action.triggered.connect(lambda: window.edit_custom_wires())
    convert_custom_action = QAction(window)
    convert_custom_action.triggered.connect(lambda: window.convert_to_custom_wires())
    export_csv_action = QAction(window)
    export_csv_action.triggered.connect(lambda: window.export_csv())
    export_touchstone_action = QAction(window)
    export_touchstone_action.triggered.connect(lambda: window.export_touchstone())
    export_nec_action = QAction(window)
    export_nec_action.triggered.connect(lambda: window.export_nec_deck())
    copy_nec_action = QAction(window)
    copy_nec_action.triggered.connect(lambda: window.copy_nec_deck())
    export_sources_csv_action = QAction(window)
    export_sources_csv_action.triggered.connect(lambda: window.export_sources_csv())
    export_wire_schedule_csv_action = QAction(window)
    export_wire_schedule_csv_action.triggered.connect(lambda: window.export_wire_schedule_csv())
    export_bom_csv_action = QAction(window)
    export_bom_csv_action.triggered.connect(lambda: window.export_bom_csv())
    export_pattern_csv_action = QAction(window)
    export_pattern_csv_action.triggered.connect(lambda: window.export_pattern_csv())
    export_pattern_png_action = QAction(window)
    export_pattern_png_action.triggered.connect(lambda: window.export_pattern_png())
    export_geometry_png_action = QAction(window)
    export_geometry_png_action.triggered.connect(lambda: window.export_geometry_png())
    export_geometry_svg_action = QAction(window)
    export_geometry_svg_action.triggered.connect(lambda: window.export_geometry_svg())
    export_geometry_pdf_action = QAction(window)
    export_geometry_pdf_action.triggered.connect(lambda: window.export_geometry_pdf())
    export_geometry_dxf_action = QAction(window)
    export_geometry_dxf_action.triggered.connect(lambda: window.export_geometry_dxf())
    export_html_action = QAction(window)
    export_html_action.triggered.connect(lambda: window.export_html_report())
    export_pdf_action = QAction(window)
    export_pdf_action.triggered.connect(lambda: window.export_pdf_report())
    compact_history_action = QAction(window)
    compact_history_action.triggered.connect(lambda: window.compact_simulation_history())
    calculator_action = QAction(window)
    calculator_action.triggered.connect(lambda: window.show_component_calculators())
    materials_action = QAction(window)
    materials_action.triggered.connect(lambda: window.show_materials_reference())
    tuner_match_action = QAction(window)
    tuner_match_action.triggered.connect(lambda: window.show_tuner_matchability())
    live_tuning_action = QAction(window)
    live_tuning_action.triggered.connect(lambda: window.show_live_tuning())
    measurement_sessions_action = QAction(window)
    measurement_sessions_action.triggered.connect(lambda: window.edit_measurement_sessions())
    journal_action = QAction(window)
    journal_action.triggered.connect(lambda: window.edit_project_journal())
    tuning_action = QAction(window)
    tuning_action.triggered.connect(lambda: window.tune_measurement())
    sweep_action = QAction(window)
    sweep_action.triggered.connect(lambda: window.parameter_sweep())
    guided_experiments_action = QAction(window)
    guided_experiments_action.triggered.connect(lambda: window.guided_experiments())
    robustness_action = QAction(window)
    robustness_action.triggered.connect(lambda: window.tolerance_robustness())

    simulate_action = QAction(window)
    simulate_action.setShortcut(QKeySequence("F5"))
    simulate_action.triggered.connect(lambda: window.simulate())

    analyze_bands_action = QAction(window)
    analyze_bands_action.setShortcut(QKeySequence("Ctrl+Shift+B"))
    analyze_bands_action.triggered.connect(lambda: window.analyze_bands())

    convergence_action = QAction(window)
    convergence_action.triggered.connect(lambda: window.run_convergence_study())

    cancel_action = QAction(window)
    cancel_action.setShortcut(QKeySequence("Ctrl+."))
    cancel_action.triggered.connect(lambda: window.cancel_simulation())

    style = window.style()
    new_action.setIcon(style.standardIcon(QStyle.StandardPixmap.SP_FileIcon))
    open_action.setIcon(style.standardIcon(QStyle.StandardPixmap.SP_DialogOpenButton))
    save_action.setIcon(style.standardIcon(QStyle.StandardPixmap.SP_DialogSaveButton))
    simulate_action.setIcon(style.standardIcon(QStyle.StandardPixmap.SP_MediaPlay))
    cancel_action.setIcon(style.standardIcon(QStyle.StandardPixmap.SP_BrowserStop))
    locate_solver_action.setIcon(style.standardIcon(QStyle.StandardPixmap.SP_DirOpenIcon))
    return MainWindowActions(
        undo_action=undo_action,
        redo_action=redo_action,
        new_action=new_action,
        advisor_action=advisor_action,
        reference_library_action=reference_library_action,
        import_nec_action=import_nec_action,
        import_mmana_action=import_mmana_action,
        import_vna_action=import_vna_action,
        open_action=open_action,
        save_action=save_action,
        save_as_action=save_as_action,
        save_design_only_action=save_design_only_action,
        export_bundle_action=export_bundle_action,
        import_bundle_action=import_bundle_action,
        locate_solver_action=locate_solver_action,
        preferences_action=preferences_action,
        feed_line_action=feed_line_action,
        matching_network_action=matching_network_action,
        balun_loss_action=balun_loss_action,
        feed_chain_action=feed_chain_action,
        feed_connection_action=feed_connection_action,
        show_geometry_panel_action=show_geometry_panel_action,
        exit_action=exit_action,
        about_action=about_action,
        whats_this_action=whats_this_action,
        workflow_guided_action=workflow_guided_action,
        workflow_standard_action=workflow_standard_action,
        workflow_advanced_action=workflow_advanced_action,
        workflow_actions=workflow_actions,
        workflow_action_group=workflow_action_group,
        new_variant_action=new_variant_action,
        rename_variant_action=rename_variant_action,
        delete_variant_action=delete_variant_action,
        compare_action=compare_action,
        optimize_action=optimize_action,
        change_template_action=change_template_action,
        site_ground_action=site_ground_action,
        installation_profile_action=installation_profile_action,
        design_from_frequency_action=design_from_frequency_action,
        scale_frequency_action=scale_frequency_action,
        preflight_action=preflight_action,
        construction_action=construction_action,
        construction_record_action=construction_record_action,
        bom_costs_action=bom_costs_action,
        loads_action=loads_action,
        transmission_lines_action=transmission_lines_action,
        edit_custom_action=edit_custom_action,
        convert_custom_action=convert_custom_action,
        export_csv_action=export_csv_action,
        export_touchstone_action=export_touchstone_action,
        export_nec_action=export_nec_action,
        copy_nec_action=copy_nec_action,
        export_sources_csv_action=export_sources_csv_action,
        export_wire_schedule_csv_action=export_wire_schedule_csv_action,
        export_bom_csv_action=export_bom_csv_action,
        export_pattern_csv_action=export_pattern_csv_action,
        export_pattern_png_action=export_pattern_png_action,
        export_geometry_png_action=export_geometry_png_action,
        export_geometry_svg_action=export_geometry_svg_action,
        export_geometry_pdf_action=export_geometry_pdf_action,
        export_geometry_dxf_action=export_geometry_dxf_action,
        export_html_action=export_html_action,
        export_pdf_action=export_pdf_action,
        compact_history_action=compact_history_action,
        calculator_action=calculator_action,
        materials_action=materials_action,
        tuner_match_action=tuner_match_action,
        live_tuning_action=live_tuning_action,
        measurement_sessions_action=measurement_sessions_action,
        journal_action=journal_action,
        tuning_action=tuning_action,
        sweep_action=sweep_action,
        guided_experiments_action=guided_experiments_action,
        robustness_action=robustness_action,
        simulate_action=simulate_action,
        analyze_bands_action=analyze_bands_action,
        convergence_action=convergence_action,
        cancel_action=cancel_action,
    )


def bind_main_window_actions(window: MainWindow) -> MainWindowActions:
    """Build all actions and attach each to its private window attribute."""

    actions = build_main_window_actions(window)
    for action_field in fields(actions):
        setattr(window, f"_{action_field.name}", getattr(actions, action_field.name))
    return actions
