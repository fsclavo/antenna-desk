# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Consistency checks for the English/Spanish translation tables.

The UI is maintained in two languages by hand, so these tests guard the
invariants that a missing or malformed entry breaks: every key has both
languages, no entry is blank, placeholders match, and the literal has no
duplicate keys that would silently overwrite a translation.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path
from string import Formatter

from antennadesk.ui import i18n
from antennadesk.ui.evidence_i18n import EVIDENCE_SPANISH
from antennadesk.ui.i18n import _TRANSLATIONS, Language, Translator
from antennadesk.ui.report_i18n import REPORT_SPANISH


def _fields(formatter: Formatter, text: str) -> set[str]:
    return {name for _, name, _, _ in formatter.parse(text) if name}


def _translation_dict_nodes() -> list[ast.Dict]:
    table_root = Path(i18n.__file__).with_name("i18n_tables")
    nodes: list[ast.Dict] = []
    for path in sorted(table_root.glob("*.py")):
        if path.name == "__init__.py":
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        found = False
        for node in tree.body:
            if not isinstance(node, ast.AnnAssign):
                continue
            target = node.target
            if isinstance(target, ast.Name) and target.id == "TRANSLATIONS":
                assert isinstance(node.value, ast.Dict)
                nodes.append(node.value)
                found = True
        assert found, f"TRANSLATIONS assignment not found in {path.name}"
    assert nodes, "no translation table modules found"
    return nodes


def test_every_key_has_every_language() -> None:
    expected = set(Language)
    for key, translations in _TRANSLATIONS.items():
        assert set(translations) == expected, key


def test_no_translation_is_blank() -> None:
    for key, translations in _TRANSLATIONS.items():
        for language, text in translations.items():
            assert text.strip(), f"{key} is blank in {language.value}"


def test_placeholders_match_across_languages() -> None:
    formatter = Formatter()
    for key, translations in _TRANSLATIONS.items():
        reference = _fields(formatter, translations[Language.ENGLISH])
        for language, text in translations.items():
            assert _fields(formatter, text) == reference, f"{key} in {language.value}"


def test_translation_literal_has_no_duplicate_keys() -> None:
    keys: list[str] = []
    for node in _translation_dict_nodes():
        for key in node.keys:
            assert isinstance(key, ast.Constant)
            assert isinstance(key.value, str)
            keys.append(key.value)
    assert len(keys) == len(_TRANSLATIONS)
    duplicates = {key for key in keys if keys.count(key) > 1}
    assert not duplicates, f"duplicate translation keys: {sorted(duplicates)}"


def test_unknown_key_falls_back_to_the_key() -> None:
    assert Translator(Language.SPANISH).t("missing.key") == "missing.key"


def test_optional_returns_none_instead_of_a_raw_key() -> None:
    translator = Translator(Language.SPANISH)

    assert translator.optional("missing.key") is None
    assert translator.optional("help.field.frequency") is not None


def test_every_shared_field_has_english_and_spanish_help() -> None:
    field_keys = {
        "field.antenna_type",
        "field.azimuth",
        "field.base_height",
        "field.circumference",
        "field.conductivity",
        "field.design_frequency",
        "field.diameter",
        "field.element_length",
        "field.family",
        "field.frequency",
        "field.fundamental_frequency",
        "field.ground",
        "field.height",
        "field.length",
        "field.material",
        "field.orientation",
        "field.permittivity",
        "field.polarization",
        "field.primary_dimension",
        "field.project_name",
        "field.reference_impedance",
        "field.sag",
        "field.secondary_dimension",
        "field.sides",
        "field.soil_preset",
        "field.spacing",
        "field.transformer_ratio",
        "field.sweep",
        "field.sweep_enabled",
        "field.sweep_points",
        "field.sweep_start",
        "field.sweep_stop",
        "field.template",
        "field.wire_radius",
    }
    expected = set(Language)

    for key in field_keys:
        translations = _TRANSLATIONS.get(f"help.{key}", {})
        assert set(translations) == expected, key
        assert all(text.strip() for text in translations.values()), key


HELP_MANIFEST = frozenset(
    {
        "help.section.design",
        "help.optimize.results_table",
        "help.optimize.pareto_filter",
        "help.optimize.detail_panel",
        "help.action.optimize_apply_best",
        "help.action.optimize_apply_best_swr",
        "help.optimize.tab.configuration",
        "help.optimize.tab.results",
        "help.optimize.tab.diagnostics",
        "help.optimize.advanced",
        "help.section.workflow",
        "help.section.installation",
        "help.section.advisor",
        "help.section.solver",
        "help.section.sweep",
        "help.sweep.mode",
        "help.field.sweep_start",
        "help.field.sweep_stop",
        "help.field.sweep_points",
        "help.section.pattern",
        "help.section.band",
        "help.section.geometry",
        "help.geometry.link_3d_views",
        "help.geometry.collapse_panel",
        "help.action.show_geometry_panel",
        "help.geometry.view",
        "help.geometry.vertical_scale",
        "help.geometry.zoom",
        "help.section.feed_matching",
        "help.section.feed_connection",
        "help.action.feed_connection",
        "help.feed_matching.connection",
        "help.feed_connection.summary",
        "help.feed_connection.schematic",
        "help.feed_connection.table",
        "help.feed_connection.steps",
        "help.feed_connection.limitations",
        "help.tab.design",
        "help.tab.simulation",
        "help.matching_network.position",
        "help.matching_network.source_impedance",
        "help.pattern.3d_view",
        "help.pattern.overlay_show",
        "help.pattern.overlay_mode",
        "help.pattern.azimuth_cut",
        "help.pattern.elevation_cut",
        "help.pattern.metric_summary",
        "help.pattern.scale",
        "help.pattern.metric.power",
        "help.pattern.metric.directivity",
        "help.pattern.metric.realized",
        "help.pattern.cp_overlay",
        "help.chart.axial_ratio",
        "help.action.design_from_frequency",
        "help.custom.pattern_resolution",
        "help.custom.pattern_frequencies",
        "help.field.project_name",
        "help.variant.label",
        "help.matching_network.use_current_point",
        "help.feed_matching.current_balun",
        "help.feed_matching.balance",
        "help.mode.guided",
        "help.mode.standard",
        "help.mode.advanced",
        "help.preferences.workflow_mode",
        "help.preferences.units",
        "help.preferences.theme",
        "help.dipole.field.transformer_ratio",
        "help.beverage.transformer_ratio",
        "help.biquad.transformer_ratio",
        "help.quad_beam.transformer_ratio",
        "help.quad_beam.load_starting",
        "help.quagi.preset",
        "help.quagi.reflector_side",
        "help.quagi.driven_side",
        "help.quagi.driven_position",
        "help.quagi.loop_radius",
        "help.quagi.director_radius",
        "help.quagi.directors",
        "help.quagi.add_director",
        "help.quagi.remove_director",
        "help.quagi.load_reference",
        "help.quagi.field.height",
        "help.quagi.field.polarization",
        "help.phased_beam.variant",
        "help.phased_beam.preset",
        "help.phased_beam.load_reference",
        "help.phased_beam.forward_length",
        "help.phased_beam.rear_length",
        "help.phased_beam.phase_line_impedance",
        "help.phased_beam.phase_line_velocity_factor",
        "help.phased_beam.phase_line_length",
        "help.phased_beam.ideal_source_amplitude",
        "help.phased_beam.ideal_source_phase",
        "help.hexbeam.load_starting",
        "help.hexbeam.band_table",
        "help.hexbeam.add_band",
        "help.hexbeam.remove_band",
        "help.discone.load_starting",
        "help.trap_yagi.load_starting",
        "help.phased_vertical.load_starting",
        "help.stacked_yagi.level_count",
        "help.stacked_yagi.max_top_height",
        "help.stacked_yagi.feed_mode",
        "help.stacked_yagi.reference_line",
        "help.stacked_yagi.line_increment",
        "help.stacked_yagi.velocity_factor",
        "help.stacked_yagi.line_z0",
        "help.stacked_yagi.splitter_loss",
        "help.stacked_yagi.line_loss",
        "help.stacked_yagi.splitter_design_frequency",
        "help.stacked_yagi.branch_loss",
        "help.stacked_yagi.branch_tolerance",
        "help.stacked_yagi.isolation_tolerance",
        "help.stacked_yagi.isolation_inductance",
        "help.stacked_yagi.isolation_capacitance",
        "help.stacked_yagi.level_matching",
        "help.stacked_yagi.level_transformer",
        "help.stacked_yagi.spacing",
        "help.stacked_yagi.phase_step",
        "help.stacked_yagi.amplitude_ratio",
        "help.stacked_yagi.load_starting",
        "help.dual_polarization_yagi.feed_mode",
        "help.dual_polarization_yagi.hybrid_group",
        "help.dual_polarization_yagi.hybrid_design_frequency",
        "help.dual_polarization_yagi.hybrid_z0",
        "help.dual_polarization_yagi.branch_loss",
        "help.dual_polarization_yagi.branch_length_tolerance",
        "help.dual_polarization_yagi.branch_impedance_tolerance",
        "help.dual_polarization_yagi.feed_line_h",
        "help.dual_polarization_yagi.feed_line_v",
        "help.dual_polarization_yagi.feed_line_velocity",
        "help.dual_polarization_yagi.feed_line_loss",
        "help.dual_polarization_yagi.port_matching",
        "help.dual_polarization_yagi.port_transformer",
        "help.yagi.field.transformer_ratio",
        "help.endfed.bend_enabled",
        "help.endfed.bend_vertical",
        "help.endfed.return_path",
        "help.endfed.transformer_loss_model",
        "help.endfed.design_matching_network",
        "help.endfed.design_matching_auto",
        "help.endfed.design_matching_topology",
        "help.endfed.design_matching_input_shunt_l",
        "help.endfed.design_matching_input_shunt_c",
        "help.endfed.design_matching_output_shunt_l",
        "help.endfed.design_matching_output_shunt_c",
        "help.endfed.design_matching_input_series_l",
        "help.endfed.design_matching_input_series_c",
        "help.endfed.design_matching_output_series_l",
        "help.endfed.design_matching_output_series_c",
        "help.endfed.design_matching_series_l",
        "help.endfed.design_matching_series_c",
        "help.endfed.design_matching_shunt_l",
        "help.endfed.design_matching_shunt_c",
        "help.endfed.design_matching_shunt_at_input",
        "help.endfed.common_mode_choke",
        "help.endfed.common_mode_choke_resistance",
        "help.endfed.common_mode_choke_reactance",
        "help.endfed.common_mode_choke_frequency",
        "help.endfed.common_mode_choke_source",
        "help.results.decision_metrics",
        "help.results.metric.bandwidth",
        "help.results.metric.hpbw_azimuth",
        "help.results.metric.hpbw_elevation",
        "help.results.metric.front_to_back",
        "help.results.metric.sidelobe",
        "help.results.metric.takeoff",
        "help.results.metric.efficiency",
        "help.results.metric.directivity",
        "help.results.metric.realized",
        "help.results.metric.axial_ratio",
        "help.results.metric.polarization",
        "help.results.metric.cp_gain",
        "help.results.metric.xpd",
        "help.results.metric.resolution",
        "help.results.create_matching_network",
        "help.action.simulate",
        "help.action.next_step",
        "help.action.show_advanced",
        "help.action.installation_profile",
        "help.action.antenna_advisor",
        "help.action.reference_library",
        "help.reference.library.search",
        "help.reference.library.list",
        "help.reference.library.details",
        "help.reference.library.open",
        "help.reference.library.simulate",
        "help.action.feed_chain",
        "help.action.component_calculator",
        "help.action.materials_reference",
        "help.action.tuner_match",
        "help.action.live_tuning",
        "help.live.dimension",
        "help.materials.reference_only",
        "help.materials.wire",
        "help.materials.coax",
        "help.materials.ferrite",
        "help.materials.insulator",
        "help.materials.table",
        "help.materials.apply",
        "help.materials.apply_hint",
        "help.materials.details",
        "help.component_calculator.coil",
        "help.component_calculator.trap",
        "help.component_calculator.balun",
        "help.component_calculator.conductor",
        "help.component_calculator.choke",
        "help.component_calculator.inductance",
        "help.component_calculator.diameter",
        "help.component_calculator.winding_length",
        "help.component_calculator.turns",
        "help.component_calculator.frequency",
        "help.component_calculator.capacitance",
        "help.component_calculator.turns_ratio",
        "help.component_calculator.impedance_ratio",
        "help.component_calculator.material",
        "help.component_calculator.use",
        "help.component_calculator.calculate",
        "help.loads.calculator",
        "help.action.preflight",
        "help.action.measurement_sessions",
        "help.action.tuning_assistant",
        "help.action.parameter_sweep",
        "help.action.guided_experiments",
        "help.guided.list",
        "help.guided.details",
        "help.guided.start",
        "help.guided.guide",
        "help.action.robustness",
        "help.action.project_journal",
        "help.robustness.variables",
        "help.robustness.tolerance",
        "help.robustness.corners",
        "help.robustness.samples",
        "help.robustness.seed",
        "help.robustness.swr_limit",
        "help.robustness.target",
        "help.robustness.run",
        "help.robustness.cancel",
        "help.robustness.plot",
        "help.robustness.table",
        "help.sweep.axes",
        "help.sweep.variable",
        "help.sweep.metric",
        "help.sweep.target",
        "help.sweep.run",
        "help.sweep.cancel",
        "help.sweep.apply_selected",
        "help.sweep.apply_best",
        "help.sweep.plot",
        "help.sweep.table",
        "help.tuning.measurement",
        "help.tuning.target",
        "help.tuning.current_dimension",
        "help.tuning.max_adjustment",
        "help.tuning.analyze",
        "help.tuning.cancel",
        "help.tuning.apply",
        "help.tuning.table",
        "help.tuning.assumptions",
        "help.measurement.session",
        "help.measurement.uncertainty.title",
        "help.measurement.uncertainty.level",
        "help.measurement.uncertainty.factors",
        "help.measurement.uncertainty.warnings",
        "help.measurement.sessions",
        "help.measurement.select",
        "help.measurement.metric",
        "help.measurement.edit",
        "help.measurement.delete",
        "help.measurement.compare",
        "help.measurement.tune",
        "help.measurement.session.name",
        "help.measurement.session.date",
        "help.measurement.session.design",
        "help.measurement.session.location",
        "help.measurement.session.conditions",
        "help.measurement.session.notes",
        "help.measurement.sessions.timeline",
        "help.measurement.sessions.details",
        "help.measurement.sessions.table",
        "help.measurement.sessions.new",
        "help.measurement.sessions.edit",
        "help.measurement.sessions.delete",
        "help.measurement.sessions.edit_measurement",
        "help.measurement.sessions.compare",
        "help.measurement.comparison.reference",
        "help.measurement.comparison.before",
        "help.measurement.comparison.after",
        "help.measurement.comparison.summary",
        "help.measurement.comparison.table",
        "help.measurement.comparison.plot",
        "help.preflight.table",
        "help.preflight.status",
        "help.preflight.go_to",
        "help.action.construction_record",
        "help.action.bom_costs",
        "help.bom_costs.currency",
        "help.bom_costs.table",
        "help.bom_costs.unit_cost",
        "help.bom_costs.total",
        "help.bom_costs.hint",
        "help.construction_record.notes",
        "help.construction_record.dimensions",
        "help.construction_record.checklist",
        "help.construction_record.add",
        "help.construction_record.remove",
        "help.feed_chain.path",
        "help.feed_chain.power",
        "help.feed_chain.hint",
        "help.table.feed_chain",
        "help.action.new",
        "help.action.open",
        "help.action.save",
        "help.action.save_as",
        "help.action.exit",
        "help.action.import_nec",
        "help.action.import_mmana",
        "help.action.undo",
        "help.action.redo",
        "help.action.preferences",
        "help.action.change_template",
        "help.action.construction",
        "help.action.loads",
        "help.action.transmission_lines",
        "help.action.new_variant",
        "help.action.rename_variant",
        "help.action.delete_variant",
        "help.action.compare",
        "help.action.edit_custom",
        "help.action.convert_custom",
        "help.action.feed_line",
        "help.action.matching_network",
        "help.action.balun_loss",
        "help.action.locate_solver",
        "help.action.compact_history",
        "help.action.whats_this",
        "help.action.about",
        "help.action.edit_generator",
        "help.preferences.restore_defaults",
        "help.loads.add",
        "help.loads.add_trap",
        "help.loads.remove",
        "help.transmission_lines.use_distance",
        "help.transmission_lines.add",
        "help.transmission_lines.remove",
        "help.component_calculator.from_turns",
        "help.component_calculator.for_inductance",
        "help.component_calculator.solve_c",
        "help.component_calculator.solve_l",
        "help.component_calculator.solve_f",
        "help.component_calculator.impedance_from_turns",
        "help.component_calculator.turns_from_impedance",
        "help.convergence.export_csv",
        "help.live.apply",
        "help.tuner.recompute",
        "help.endfed.efhw_preset",
        "help.endfed.shortened_preset",
        "help.moxon.reference_preset",
        "help.menu.file",
        "help.menu.edit",
        "help.menu.view",
        "help.menu.workflow_mode",
        "help.menu.import",
        "help.menu.export",
        "help.menu.design",
        "help.menu.variants",
        "help.menu.custom_wires",
        "help.menu.simulation",
        "help.menu.tools",
        "help.menu.help",
        "help.start.no_recent",
        "help.start.example.dipole",
        "help.start.example.yagi",
        "help.start.example.vertical",
        "help.pattern.polar_view",
        "help.action.export_project_bundle",
        "help.action.import_project_bundle",
        "help.advisor.bands",
        "help.advisor.height",
        "help.advisor.width",
        "help.advisor.installation",
        "help.advisor.intent",
        "help.advisor.complexity",
        "help.advisor.directionality",
        "help.advisor.tuner",
        "help.advisor.multiband",
        "help.advisor.find",
        "help.advisor.open",
        "help.table.advisor",
        "help.compare.designs",
        "help.compare.start",
        "help.compare.stop",
        "help.compare.points",
        "help.compare.ground",
        "help.compare.reference_height",
        "help.compare.reference_frequency",
        "help.compare.recompute",
        "help.table.comparison",
        "help.confidence.title",
        "help.confidence.topic",
        "help.installation.profiles",
        "help.installation.name",
        "help.installation.available_height",
        "help.installation.available_width",
        "help.installation.orientation",
        "help.installation.support",
        "help.installation.ground",
        "help.installation.notes",
        "help.installation.image_reference",
        "help.installation.add",
        "help.installation.duplicate",
        "help.installation.remove",
        "help.action.analyze_bands",
        "help.action.convergence_study",
        "help.action.apply_design",
        "help.action.optimize",
        "help.action.scale_frequency",
        "help.scale_frequency.target",
        "help.scale_frequency.warning",
        "help.action.cancel",
        "help.action.export",
        "help.action.export_touchstone",
        "help.action.export_nec",
        "help.action.import_vna",
        "help.vna.mapping_frequency",
        "help.vna.mapping_mode",
        "help.vna.mapping_first",
        "help.vna.mapping_second",
        "help.vna.mapping_reference",
        "action.whats_this.tooltip",
        "help.tab.impedance",
        "help.tab.smith",
        "help.tab.sources",
        "help.tab.pattern",
        "help.tab.currents",
        "help.tab.measurements",
        "help.tab.diagnostics",
        "help.tab.raw",
        "help.tab.bands",
        "help.chart.impedance",
        "help.chart.swr",
        "help.chart.smith",
        "help.chart.pattern",
        "help.chart.currents",
        "help.chart.measurement",
        "help.table.impedance",
        "help.table.sources",
        "help.table.bands",
        "help.table.measurement",
        "help.table.diagnostics",
        "help.status.progress",
        "help.status.solver",
        "help.status.message",
        "help.band.selector",
        "help.smith.plane",
        "help.smith.frequency",
        "help.smith.measurement",
        "help.smith.export_png",
        "help.smith.export_svg",
        "help.smith.export_csv",
        "help.smith.reset_view",
        "help.smith.feed_group",
        "help.smith.feed_length",
        "help.smith.feed_z0",
        "help.smith.feed_vf",
        "help.smith.match_group",
        "help.smith.match_topology",
        "help.smith.match_q",
        "help.tuner.topology",
        "help.tuner.rows",
        "help.tuner.series",
        "help.tuner.q",
        "help.tuner.power",
        "help.tuner.c_min",
        "help.tuner.c_max",
        "help.tuner.l_min",
        "help.tuner.l_max",
        "help.pattern.frequency",
        "help.pattern.mode",
        "help.pattern.cut",
        "help.pattern.metric",
        "help.currents.frequency",
        "help.feed_line.catalog",
        "help.feed_line.catalog_hint",
        "help.feed_line.characteristic_impedance",
        "help.balun_loss.reference_frequency",
        "help.loads.offset",
        "help.matching_network.topology",
        "help.transmission_lines.z0",
        "help.optimize.objective",
        "help.synthesis.target_frequency",
        "help.custom.feed_offset",
        "help.measurement.notes",
        "help.yagi.match_type",
        "help.yagi.gamma_rod_length",
        "help.yagi.gamma_spacing",
        "help.yagi.match_rod_diameter",
        "help.yagi.match_capacitance",
        "help.trap_yagi.trap_frequency",
        "help.vertical.radial_system",
        "help.vertical.radial_droop",
        "help.journal.timeline",
        "help.journal.table",
        "help.journal.details",
        "help.journal.new",
        "help.journal.edit",
        "help.journal.delete",
        "help.journal.compare",
        "help.journal.title",
        "help.journal.date",
        "help.journal.kind",
        "help.journal.design",
        "help.journal.body",
        "help.journal.snapshot",
        "help.journal.images",
        "help.journal.image_add",
        "help.journal.image_remove",
        "help.journal.image_open",
        "help.journal.preview",
        "help.journal.comparison.left",
        "help.journal.comparison.right",
        "help.journal.comparison.table",
        "help.optimize.mode",
        "help.optimize.band_edges",
        "help.optimize.robust_tolerance",
        "help.optimize.scope",
        "help.preferences.solver",
        "help.preferences.report_3d",
        "help.preferences.report_band_3d",
        "help.preferences.restore_last_project",
        "help.preferences.autosave",
        "help.start.recent",
        "help.start.remove_recent",
        "help.start.examples",
        "help.start.reference_library",
        "help.action.load_starting_dimensions",
        "help.antenna_catalog.detail",
        "help.antenna_catalog.list",
        "help.antenna_catalog.search",
        "help.balun_loss.enabled",
        "help.band_analysis.points",
        "help.band_analysis.preset",
        "help.band_analysis.table",
        "help.beverage.termination_enabled",
        "help.biquad.loop_side",
        "help.biquad.reflector_enabled",
        "help.construction.save_html",
        "help.construction.save_package",
        "help.construction.save_pdf",
        "help.convergence.column.density",
        "help.convergence.column.gain",
        "help.convergence.column.magnitude",
        "help.convergence.column.reactance",
        "help.convergence.column.resistance",
        "help.convergence.column.segments",
        "help.convergence.column.status",
        "help.convergence.column.swr",
        "help.convergence.column.takeoff",
        "help.convergence.table",
        "help.custom.add_radials",
        "help.custom.add_wire",
        "help.custom.remove_wire",
        "help.custom.wire_table",
        "help.design_from_frequency.apply",
        "help.design_from_frequency.estimate",
        "help.design_from_frequency.fan_bands",
        "help.design_from_frequency.j_pole_variant",
        "help.design_from_frequency.loop_shape",
        "help.design_from_frequency.refine_after_apply",
        "help.design_from_frequency.vertical_form",
        "help.discone.cone_height",
        "help.discone.disc_radius",
        "help.element_optimize.band",
        "help.element_optimize.weight_efficiency",
        "help.element_optimize.weight_fb",
        "help.element_optimize.weight_gain",
        "help.element_optimize.weight_swr",
        "help.endfed.bend_horizontal",
        "help.endfed.counterpoise_enabled",
        "help.endfed.end_height",
        "help.endfed.feed_height",
        "help.endfed.feed_section",
        "help.endfed.installation_return",
        "help.endfed.matching_capacitance",
        "help.endfed.transformer_leakage",
        "help.endfed.wire_radius",
        "help.fan.add_element",
        "help.fan.apex_height",
        "help.fan.remove_element",
        "help.fan.wire_radius",
        "help.feed_line.enabled",
        "help.g5rv.feed_height",
        "help.g5rv.line_option",
        "help.g5rv.wire_radius",
        "help.geometry.elements",
        "help.geometry.end_height",
        "help.hexbeam.driver_half",
        "help.hexbeam.feed_gap",
        "help.hexbeam.reflector_half",
        "help.inverted_l.horizontal_length",
        "help.inverted_l.wire_radius",
        "help.inverted_v.apex_height",
        "help.inverted_v.leg_length",
        "help.inverted_v.wire_radius",
        "help.j_pole.base_height",
        "help.j_pole.folded",
        "help.j_pole.stub_length",
        "help.j_pole.wire_radius",
        "help.loaded_dipole.coil_enabled",
        "help.loaded_dipole.link_open",
        "help.loads.table",
        "help.magnetic_loop.diameter",
        "help.magnetic_loop.height",
        "help.magnetic_loop.sides",
        "help.matching_network.enabled",
        "help.moxon.width",
        "help.moxon.wire_radius",
        "help.ocfd.wire_radius",
        "help.phased_vertical.element_count",
        "help.preferences.font_size",
        "help.preferences.language",
        "help.quad_beam.element_count",
        "help.quad_beam.loop_side",
        "help.ringo.ring_sides",
        "help.ringo.wire_radius",
        "help.scv.horizontal_length",
        "help.scv.wire_radius",
        "help.t2fd.highest_frequency",
        "help.t2fd.length",
        "help.t2fd.lowest_frequency",
        "help.t2fd.spacing",
        "help.t2fd.starting_dimensions",
        "help.t2fd.wire_radius",
        "help.transmission_lines.table",
        "help.trap_dipole.high_band",
        "help.trap_dipole.inner_length",
        "help.trap_dipole.low_band",
        "help.trap_dipole.outer_length",
        "help.trap_dipole.starting_dimensions",
        "help.trap_dipole.wire_radius",
        "help.trap_yagi.director_scale",
        "help.trap_yagi.director_spacing",
        "help.trap_yagi.driven_length",
        "help.trap_yagi.element_count",
        "help.trap_yagi.reflector_scale",
        "help.trap_yagi.reflector_spacing",
        "help.vertical.base_height",
        "help.vertical.loading_coil_enabled",
        "help.vertical.loading_coil_q",
        "help.vertical.top_hat_enabled",
        "help.vertical.wire_radius",
        "help.yagi.add_element",
        "help.yagi.driven",
        "help.yagi.nbs_preset",
        "help.yagi_optimize.bound",
        "help.yagi_optimize.passes",
        "help.yagi_optimize.samples",
        "help.yagi.radius",
        "help.yagi.remove_element",
        "help.zepp.base_height",
        "help.zepp.radiator_length",
        "help.zs6bkw.variant",
        "help.trapped_vertical.bands",
        "help.trapped_vertical.preset",
        "help.trapped_vertical.radiator_height",
        "help.trapped_vertical.traps",
        "help.trapped_vertical.radial_groups",
        "help.trapped_vertical.wire_radius",
        "help.trapped_vertical.load_reference",
        "help.trapped_vertical.add_trap",
        "help.trapped_vertical.remove_trap",
        "help.trapped_vertical.add_radial",
        "help.trapped_vertical.remove_radial",
        "help.trapped_vertical.top_hat_enabled",
        "help.trapped_vertical.loading_coil_enabled",
    }
)


def test_help_coverage_manifest_is_bilingual_and_short() -> None:
    expected = set(Language)

    for key in HELP_MANIFEST:
        translations = _TRANSLATIONS.get(key, {})
        assert set(translations) == expected, key
        for text in translations.values():
            assert text.strip(), key
            assert len(text) <= 240, key


def test_every_help_entry_is_bilingual_and_short() -> None:
    expected = set(Language)

    for key, translations in _TRANSLATIONS.items():
        if not key.startswith("help."):
            continue
        assert set(translations) == expected, key
        for text in translations.values():
            assert text.strip(), key
            assert len(text) <= 240, key
            assert text != key, key


def test_spanish_ui_and_reports_use_roe_not_swr() -> None:
    offenders: list[str] = []
    for key, translations in _TRANSLATIONS.items():
        if re.search(r"\bSWR\b", translations.get(Language.SPANISH, "")):
            offenders.append(key)
    for key, text in REPORT_SPANISH.items():
        if re.search(r"\bSWR\b", text):
            offenders.append(f"report:{key}")
    for key, fields in EVIDENCE_SPANISH.items():
        for field, text in fields.items():
            if re.search(r"\bSWR\b", text):
                offenders.append(f"evidence:{key}.{field}")

    assert not offenders, offenders


def test_spanish_roe_explanation_expands_the_acronym() -> None:
    text = Translator(Language.SPANISH).t("confidence.explain.swr")

    assert "ROE (relación de ondas estacionarias)" in text


def test_translator_formats_placeholders() -> None:
    text = Translator(Language.ENGLISH).t("app.about", version="1.2.3")
    assert "AntennaDesk 1.2.3" in text


def test_polar_scale_footer_names_the_metric_and_scale() -> None:
    english = Translator(Language.ENGLISH).t(
        "pattern.polar_scale",
        metric="Directivity",
        scale="Auto · -5.0 to 5.0 dBi",
    )
    spanish = Translator(Language.SPANISH).t(
        "pattern.polar_scale",
        metric="Directividad",
        scale="Auto · -5,0 a 5,0 dBi",
    )

    assert english == "Directivity · Auto · -5.0 to 5.0 dBi"
    assert spanish == "Directividad · Auto · -5,0 a 5,0 dBi"


def test_materials_reference_rows_have_bilingual_names_and_notes() -> None:
    from antennadesk.domain.design.materials_reference import MATERIALS_REFERENCE

    for tab, entries in MATERIALS_REFERENCE.items():
        for entry in entries:
            for suffix in ("name", "note"):
                key = f"materials.{tab}.{entry.key}.{suffix}"
                translations = _TRANSLATIONS.get(key)
                assert translations is not None, key
                assert set(translations) == set(Language), key


def test_moxon_and_yagi_default_help_names_the_catalog_frequencies() -> None:
    english = Translator(Language.ENGLISH)
    spanish = Translator(Language.SPANISH)

    assert "28.500 MHz" in english.t("moxon.hint")
    assert "14.17 MHz" in english.t("moxon.evidence")
    assert "145.000 MHz" in english.t("yagi.hint")
    assert "50.1 MHz" in english.t("yagi.evidence")
    assert "Cebik" in english.t("yagi.evidence")
    assert "B" in english.t("yagi.evidence")
    assert "C" in english.t("yagi.evidence")
    assert "no measured gamma reference" in english.t("yagi.evidence")
    assert "28,500 MHz" in spanish.t("moxon.hint")
    assert "14,17 MHz" in spanish.t("moxon.evidence")
    assert "145,000 MHz" in spanish.t("yagi.hint")
    assert "50,1 MHz" in spanish.t("yagi.evidence")
    assert "Cebik" in spanish.t("yagi.evidence")
    assert "no hay referencia gamma medida" in spanish.t("yagi.evidence")


def test_pattern_budget_exceeded_diagnostic_has_both_languages() -> None:
    english = Translator(Language.ENGLISH).t("diagnostic.solver.pattern_budget_exceeded")
    spanish = Translator(Language.SPANISH).t("diagnostic.solver.pattern_budget_exceeded")

    assert english != "diagnostic.solver.pattern_budget_exceeded"
    assert spanish != "diagnostic.solver.pattern_budget_exceeded"
    assert "far-field patterns" in english
    assert "campo lejano" in spanish


def test_currents_none_explains_the_circuit_only_mode() -> None:
    english = Translator(Language.ENGLISH).t("currents.none")
    spanish = Translator(Language.SPANISH).t("currents.none")

    assert "circuit solution" in english
    assert "solución de circuito" in spanish
