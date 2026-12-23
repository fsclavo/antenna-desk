# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Printable construction sheet for a design."""

from __future__ import annotations

import html
import math
from dataclasses import dataclass

from ..domain.antennas.antenna import AntennaModel
from ..domain.antennas.branch_line_hybrid_tolerance import (
    analyze_branch_line_hybrid_tolerances,
)
from ..domain.antennas.custom import CustomAntennaParameters
from ..domain.antennas.design import AntennaDesignParameters
from ..domain.antennas.dual_polarization_yagi import (
    DualPolarizationYagiParameters,
)
from ..domain.antennas.endfed import EndFedParameters
from ..domain.antennas.feed_connection import FeedConnectionDetail
from ..domain.antennas.flower_pot import FlowerPotParameters
from ..domain.antennas.matching_network import (
    LNetwork,
    MatchingNetwork,
    PiNetwork,
    TNetwork,
)
from ..domain.antennas.stacked_yagi import (
    StackedYagiFeedMode,
    StackedYagiParameters,
)
from ..domain.antennas.wilkinson_tolerance import analyze_stacked_yagi_tolerances
from ..domain.antennas.yagi import YagiMatchType, YagiParameters
from ..domain.antennas.zepp import (
    ZEPP_MATCHING_FEED_ID,
    ZEPP_MATCHING_OPEN_ID,
    ZEPP_RADIATOR_ID,
    parallel_wire_impedance_ohm,
)
from ..domain.design.feed_balance import requires_current_balun
from ..domain.design.feed_connection import feed_connection_detail
from ..domain.design.matching_resolution import resolve_matching_network
from ..domain.design.preflight import PreflightReport, PreflightStatus
from ..domain.projects.project import DesignVariant, Project
from ..domain.simulation.metrics import measure_swr_bandwidth
from ..domain.simulation.resonance import find_resonances
from ..domain.simulation.result import FrequencyResult, SimulationResult
from ..presentation.units import DisplayUnits, LengthPolicy, LengthUnit, UnitSystem
from .bom_costs import (
    bom_cost_entries,
    bom_cost_total,
    convert_unit_cost,
    format_cost,
    hardware_cost_key,
)
from .construction_package import (
    as_built_rows,
    checklist_rows,
    coil_trap_rows,
    hardware_bom_display_items,
)
from .design_summary import (
    design_evidence_rows,
    design_provenance_rows,
    design_summary_rows,
    feed_matching_rows,
    installation_profile_rows,
    load_summary_rows,
    matching_network_description,
    optimization_summary_rows,
    transmission_line_summary_rows,
    yagi_gamma_rows,
)
from .family_reporting import family_reporting
from .feed_schematic import feed_schematic_svg
from .formatting import format_length as _length
from .formatting import render_note as _render_note
from .localization import (
    PREFLIGHT_CATEGORY_LABELS,
    Labeler,
    localize_html_labels,
    localize_preflight_message,
    localize_rows,
)
from .result_summary import gain_metric_rows
from .wire_schedule import (
    bom_summary_rows,
    conductor_bom_rows,
    feed_schedule_row,
    wire_schedule_html_rows,
    wire_schedule_table_unit,
)

CSS = """
body { font-family: system-ui, sans-serif; margin: 28px; color: #222; background: #fff; }
h1 { font-size: 22px; margin-bottom: 2px; }
h2 { font-size: 15px; margin-top: 24px; border-bottom: 1px solid #ddd; padding-bottom: 4px; }
p { line-height: 1.45; }
table { border-collapse: collapse; width: 100%; margin: 10px 0; font-size: 13px; }
th, td { border: 1px solid #ddd; padding: 6px 8px; text-align: left; }
th { background: #f3f3f3; width: 34%; }
table.schedule th { width: auto; }
table.title-block th { width: auto; background: #f7f7f7; }
td.num { text-align: right; font-variant-numeric: tabular-nums; }
.muted { color: #666; font-size: 12px; }
.notes { background: #f7f7f7; border-left: 4px solid #888; padding: 10px 14px; }
.feed-schematic { border: 1px solid #ddd; background: #fff; padding: 8px; margin: 10px 0; }
.feed-schematic svg { display: block; width: 100%; height: auto; }
.preflight { padding: 8px 12px; margin: 8px 0; border-left: 4px solid #888; }
.preflight-error { background: #fef3f2; border-left-color: #b42318; }
.preflight-warning { background: #fffaeb; border-left-color: #b54708; }
.preflight-ready { background: #ecfdf3; border-left-color: #067647; }
.construction-figure, .installation-figure, .isometric-figure { display: block; width: 100%; max-width: 100%; height: auto; border: 1px solid #ddd; background: #fff; margin: 12px 0 2px; }
figure { margin: 0 0 12px; }
figcaption { color: #555; font-size: 12px; margin-top: 4px; }
.views { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin: 12px 0; }
.views figure { margin: 0; }
.views .view-main, .views .view-wide { grid-column: 1 / -1; }
.views .construction-figure, .views .installation-figure, .views .isometric-figure { margin: 0; }
@media (max-width: 640px) {
  .views { grid-template-columns: 1fr; }
  .views .view-main, .views .view-wide { grid-column: auto; }
}
footer { margin-top: 28px; color: #777; font-size: 11px; }
"""


def _escape(value: object) -> str:
    return html.escape(str(value), quote=True)


def _nearest_frequency(
    result: SimulationResult,
    target_hz: float,
) -> FrequencyResult | None:
    if not result.frequencies:
        return None
    return min(result.frequencies, key=lambda item: abs(item.frequency_hz - target_hz))


def _swr_text(frequency: FrequencyResult | None) -> str:
    if frequency is None:
        return "—"
    return "∞" if math.isinf(frequency.swr) else f"{frequency.swr:.3f}"


def _design_topology_label(network: MatchingNetwork) -> str:
    if isinstance(network, PiNetwork):
        return "Pi network (primary side)"
    if isinstance(network, TNetwork):
        return "T network (primary side)"
    return "L network (primary side)"


def _design_component_rows(
    network: MatchingNetwork,
) -> tuple[tuple[str, float, float], ...]:
    if isinstance(network, PiNetwork):
        return (
            (
                "Input shunt",
                network.input_shunt_inductance_h,
                network.input_shunt_capacitance_f,
            ),
            ("Design series", network.series_inductance_h, network.series_capacitance_f),
            (
                "Output shunt",
                network.output_shunt_inductance_h,
                network.output_shunt_capacitance_f,
            ),
        )
    if isinstance(network, TNetwork):
        return (
            (
                "Input series",
                network.input_series_inductance_h,
                network.input_series_capacitance_f,
            ),
            ("Design shunt", network.shunt_inductance_h, network.shunt_capacitance_f),
            (
                "Output series",
                network.output_series_inductance_h,
                network.output_series_capacitance_f,
            ),
        )
    if not isinstance(network, LNetwork):
        raise TypeError(f"unsupported design matching network: {type(network)!r}")
    return (
        ("Design series", network.series_inductance_h, network.series_capacitance_f),
        ("Design shunt", network.shunt_inductance_h, network.shunt_capacitance_f),
    )


def _network_branch_text(inductance_h: float, capacitance_f: float) -> str:
    if inductance_h > 0.0:
        return f"{inductance_h * 1e6:g} µH"
    if capacitance_f > 0.0:
        return f"{capacitance_f * 1e12:g} pF"
    return "—"


def _resonance_text(result: SimulationResult | None, tr: Labeler) -> str:
    if result is None or len(result.frequencies) < 2:
        return "—"
    resonances = find_resonances(
        [frequency.frequency_hz for frequency in result.frequencies],
        [frequency.impedance_ohm for frequency in result.frequencies],
    )
    if not resonances:
        return tr("No resonance in the sweep.")
    return " · ".join(
        f"{point.frequency_hz / 1e6:.3f} MHz (R={point.impedance_ohm.real:.1f} Ω)"
        for point in resonances
    )


def _preflight_status_text(report: PreflightReport, tr: Labeler) -> str:
    if report.status is PreflightStatus.ERROR:
        return tr("Not ready to build: fix the errors below.")
    if report.status is PreflightStatus.WARNING:
        return tr("Ready to build with warnings.")
    return tr("Ready to build.")


def _preflight_section(report: PreflightReport | None, tr: Labeler) -> str:
    if report is None:
        return ""
    status_text = _preflight_status_text(report, tr)
    css_class = f"preflight-{report.status.value}"
    if not report.findings:
        return (
            "<h2>Construction pre-flight</h2>"
            f'<div class="preflight {css_class}">'
            f"<p>{_escape(status_text)}</p>"
            f"<p>{_escape(tr('No pre-flight issues found.'))}</p>"
            "</div>"
        )
    rows = "".join(
        "<tr>"
        f"<td>{_escape(tr(finding.severity.value.title()))}</td>"
        f"<td>{_escape(tr(PREFLIGHT_CATEGORY_LABELS[finding.category]))}</td>"
        f"<td>{_escape(localize_preflight_message(finding, tr))}</td>"
        f"<td>{_escape(finding.subject or finding.field or '—')}</td>"
        "</tr>"
        for finding in report.sorted_findings()
    )
    return f"""
<h2>Construction pre-flight</h2>
<div class="preflight {css_class}"><p>{_escape(status_text)}</p></div>
<table class="schedule">
<thead>
<tr><th>Severity</th><th>Category</th><th>Finding</th><th>Where</th></tr>
</thead>
<tbody>
{rows}
</tbody>
</table>
"""


def _units_title(display_units: DisplayUnits | None) -> str:
    if display_units is None:
        return "SI (m, MHz, Ω)"
    system = "Metric" if display_units.system is UnitSystem.METRIC else "Imperial"
    policy = "auto" if display_units.length_policy is LengthPolicy.AUTO else "fixed"
    units = "mm/cm/m" if display_units.system is UnitSystem.METRIC else "in/ft"
    return f"{system} {policy} ({units}, MHz, Ω)"


@dataclass(frozen=True, slots=True)
class ConstructionSheetContext:
    """Shared render inputs and precomputed feed/result context."""

    project: Project
    design: DesignVariant
    result: SimulationResult | None
    figure_png_data_uri: str | None
    auxiliary_png_data_uri: str | None
    isometric_png_data_uri: str | None
    auxiliary_kind: str | None
    language: str
    preflight: PreflightReport | None
    display_units: DisplayUnits | None
    tr: Labeler
    parameters: AntennaDesignParameters
    antenna: AntennaModel
    feed_detail: FeedConnectionDetail
    feed_height_m: float
    frequency: FrequencyResult | None
    efficiency: float | None

    def note(self, labeler: Labeler, template: str, **values: object) -> str:
        """Render one note using the sheet's display units."""

        return _render_note(
            labeler,
            template,
            display_units=self.display_units,
            **values,
        )


def build_construction_sheet_context(
    project: Project,
    design: DesignVariant,
    result: SimulationResult | None,
    *,
    tr: Labeler,
    figure_png_data_uri: str | None,
    auxiliary_png_data_uri: str | None,
    isometric_png_data_uri: str | None,
    auxiliary_kind: str | None,
    language: str,
    preflight: PreflightReport | None,
    display_units: DisplayUnits | None,
) -> ConstructionSheetContext:
    """Precompute feed, frequency, and efficiency inputs for one sheet."""

    parameters = design.parameters
    antenna = design.antenna
    feed_detail = feed_connection_detail(
        parameters,
        antenna,
        current_balun=project.current_balun,
        feed_line=project.feed_line,
        balun_loss=project.balun_loss,
    )
    feed_wire = antenna.feed_wire
    feed_offset_m = antenna.feed.offset_m
    feed_ratio = feed_offset_m / feed_wire.length_m if feed_wire.length_m > 0 else 0.0
    feed_height_m = feed_wire.start.z_m + (feed_wire.end.z_m - feed_wire.start.z_m) * feed_ratio
    frequency = _nearest_frequency(result, parameters.frequency_hz) if result else None
    efficiency = (
        frequency.power_budget.efficiency_percent
        if frequency is not None and frequency.power_budget is not None
        else None
    )
    return ConstructionSheetContext(
        project=project,
        design=design,
        result=result,
        figure_png_data_uri=figure_png_data_uri,
        auxiliary_png_data_uri=auxiliary_png_data_uri,
        isometric_png_data_uri=isometric_png_data_uri,
        auxiliary_kind=auxiliary_kind,
        language=language,
        preflight=preflight,
        display_units=display_units,
        tr=tr,
        parameters=parameters,
        antenna=antenna,
        feed_detail=feed_detail,
        feed_height_m=feed_height_m,
        frequency=frequency,
        efficiency=efficiency,
    )


def _dimension_rows(context: ConstructionSheetContext) -> str:
    project = context.project
    design = context.design
    parameters = context.parameters
    tr = context.tr
    display_units = context.display_units
    dimension_rows = "".join(
        f"<tr><th>{_escape(label)}</th><td>{_escape(value)}</td></tr>"
        for label, value in localize_rows(
            (
                *design_summary_rows(
                    parameters,
                    labeler=tr,
                    project_network=project.matching_network,
                    display_units=display_units,
                ),
                *installation_profile_rows(
                    project.active_installation_profile,
                    labeler=tr,
                    display_units=display_units,
                ),
                *feed_matching_rows(
                    project.matching_network,
                    project.feed_line,
                    project.balun_loss,
                    labeler=tr,
                    position=project.matching_network_position,
                    current_balun=project.current_balun,
                    display_units=display_units,
                ),
                *optimization_summary_rows(design),
                *design_provenance_rows(design, display_units),
                *load_summary_rows(
                    design.antenna.loads,
                    labeler=tr,
                    display_units=display_units,
                ),
                *transmission_line_summary_rows(
                    design.antenna.transmission_lines,
                    labeler=tr,
                    display_units=display_units,
                ),
            ),
            tr,
        )
    )
    return dimension_rows


def _title_block(context: ConstructionSheetContext) -> str:
    project = context.project
    design = context.design
    parameters = context.parameters
    display_units = context.display_units
    antenna_label = getattr(
        parameters,
        "template_name",
        design.antenna_type.replace("_", " ").title(),
    )
    title_block = f"""
<table class="title-block">
<tr><th>Project</th><td>{_escape(project.name)}</td><th>Design</th><td>{_escape(design.name)}</td></tr>
<tr><th>Antenna</th><td>{_escape(antenna_label)}</td><th>Frequency</th><td>{parameters.frequency_hz / 1e6:.6f} MHz</td></tr>
<tr><th>Units</th><td>{_escape(_units_title(display_units))}</td><th>Updated</th><td>{project.updated_at:%Y-%m-%d}</td></tr>
</table>
"""
    return title_block


def _bom_and_hardware_sections(
    context: ConstructionSheetContext,
) -> tuple[str, str, str]:
    project = context.project
    design = context.design
    antenna = context.antenna
    tr = context.tr
    display_units = context.display_units
    cost_entries = {entry.key: entry for entry in bom_cost_entries(project, design, tr)}
    costs = project.bom_costs
    currency = costs.currency if costs is not None else ""
    conductor_rows = conductor_bom_rows(antenna)
    conductor_unit: LengthUnit = (
        display_units.table_unit(row.total_length_m for row in conductor_rows)
        if display_units is not None
        else "m"
    )
    conductor_cost_headers = (
        f"<th>Unit cost / {conductor_unit}</th><th>Line total</th>" if costs is not None else ""
    )
    hardware_cost_headers = "<th>Unit cost</th><th>Line total</th>" if costs is not None else ""

    def _table_length(value_m: float, unit: LengthUnit) -> str:
        if display_units is None:
            return _length(value_m, None)
        return display_units.format_length(value_m, unit=unit, trim=False)

    def _cost_cells(entry_key: str, source_unit: str, display_unit: str) -> str:
        if costs is None:
            return ""
        entry = cost_entries.get(entry_key)
        if entry is None:
            return '<td class="num">—</td><td class="num">—</td>'
        unit_cost = convert_unit_cost(entry.unit_cost, source_unit, display_unit)
        return (
            f'<td class="num">{_escape(format_cost(unit_cost, currency))}</td>'
            f'<td class="num">{_escape(format_cost(entry.line_total, currency))}</td>'
        )

    bom_conductor_rows = "".join(
        "<tr>"
        f"<td>{_escape(tr(row.material))}</td>"
        f'<td class="num">Ø{row.diameter_mm:.3f} mm</td>'
        f'<td class="num">{row.wire_count}</td>'
        f'<td class="num">{_table_length(row.total_length_m, conductor_unit)}</td>'
        f"{_cost_cells(row.cost_key, 'm', conductor_unit)}"
        "</tr>"
        for row in conductor_rows
    )
    bom_summary = "".join(
        f"<tr><th>{_escape(label)}</th><td>{_escape(value)}</td></tr>"
        for label, value in localize_rows(bom_summary_rows(antenna, display_units), tr)
    )
    bom_section = f"""
<h2>Bill of materials</h2>
<table class="schedule">
<thead>
<tr><th>Material</th><th>Diameter</th><th>Wires</th><th>Total length</th>{conductor_cost_headers}</tr>
</thead>
<tbody>
{bom_conductor_rows}
</tbody>
</table>
<table>
{bom_summary}
</table>
"""
    hardware_parts: list[str] = []
    for key, label, quantity, unit, note in hardware_bom_display_items(
        project,
        design,
        tr,
        display_units,
    ):
        cost_key = hardware_cost_key(key)
        source_unit = cost_entries[cost_key].unit if cost_key in cost_entries else "pcs"
        hardware_parts.append(
            "<tr>"
            f"<td>{_escape(label)}</td>"
            f"<td>{_escape(quantity)}</td>"
            f"<td>{_escape(unit)}</td>"
            f"<td>{_escape(note)}</td>"
            f"{_cost_cells(cost_key, source_unit, unit)}"
            "</tr>"
        )
    hardware_values = "".join(hardware_parts)
    hardware_section = f"""
<h2>Hardware BOM</h2>
<table class="schedule">
<thead>
<tr><th>Item</th><th>Qty</th><th>Unit</th><th>Notes</th>{hardware_cost_headers}</tr>
</thead>
<tbody>
{hardware_values}
</tbody>
</table>
"""
    bom_total = bom_cost_total(tuple(cost_entries.values()))
    bom_total_section = (
        f"<p><strong>{_escape(tr('BOM total'))}:</strong> "
        f"{_escape(format_cost(bom_total, currency))}</p>"
        if costs is not None
        else ""
    )
    return bom_section, hardware_section, bom_total_section


def _as_built_section(context: ConstructionSheetContext) -> str:
    project = context.project
    tr = context.tr
    display_units = context.display_units
    record = project.construction_record
    as_built_section = ""
    if record is not None:
        as_built_values = "".join(
            "<tr>"
            f"<td>{_escape(label)}</td>"
            f"<td>{_escape(design_value)}</td>"
            f"<td>{_escape(actual_value)}</td>"
            f"<td>{_escape(difference)}</td>"
            f"<td>{_escape(notes)}</td>"
            "</tr>"
            for label, design_value, actual_value, difference, notes in as_built_rows(
                record,
                tr,
                display_units,
            )
        )
        notes = (
            f'<div class="notes"><p>{_escape(record.as_built_notes)}</p></div>'
            if record.as_built_notes.strip()
            else ""
        )
        if as_built_values or notes:
            as_built_section = f"""
<h2>As-built record</h2>
{notes}
<table class="schedule">
<thead>
<tr><th>Dimension</th><th>Design</th><th>Actual</th><th>Difference</th><th>Notes</th></tr>
</thead>
<tbody>
{as_built_values}
</tbody>
</table>
"""
    return as_built_section


def _coil_section(context: ConstructionSheetContext) -> str:
    design = context.design
    tr = context.tr
    display_units = context.display_units
    coil_values = "".join(
        "<tr>"
        f"<td>{_escape(kind)}</td>"
        f"<td>{_escape(wire_id)}</td>"
        f"<td>{_escape(position)}</td>"
        f"<td>{_escape(inductance)}</td>"
        f"<td>{_escape(capacitance)}</td>"
        f"<td>{_escape(resistance)}</td>"
        f"<td>{_escape(note)}</td>"
        "</tr>"
        for kind, wire_id, position, inductance, capacitance, resistance, note in coil_trap_rows(
            design,
            tr,
            display_units,
        )
    )
    coil_section = (
        f"""
<h2>Coils and traps</h2>
<table class="schedule">
<thead>
<tr><th>Type</th><th>Wire</th><th>Position</th><th>Inductance</th><th>Capacitance</th><th>Resistance</th><th>Notes</th></tr>
</thead>
<tbody>
{coil_values}
</tbody>
</table>
"""
        if coil_values
        else ""
    )
    return coil_section


def _checklist_section(context: ConstructionSheetContext) -> str:
    project = context.project
    tr = context.tr
    record = project.construction_record
    checklist_values = "".join(
        f"<tr><td>{'&#9745;' if checked else '&#9744;'}</td><td>{_escape(label)}</td></tr>"
        for label, checked in checklist_rows(record, tr)
    )
    checklist_section = f"""
<h2>Construction checklist</h2>
<table>
{checklist_values}
</table>
"""
    return checklist_section


def _evidence_section(context: ConstructionSheetContext) -> str:
    design = context.design
    tr = context.tr
    evidence_rows = "".join(
        f"<tr><th>{_escape(label)}</th><td>{_escape(value)}</td></tr>"
        for label, value in localize_rows(design_evidence_rows(design, labeler=tr), tr)
    )
    evidence_section = (
        f"""
<h2>Evidence and limitations</h2>
<table>
{evidence_rows}
</table>
"""
        if evidence_rows
        else ""
    )
    return evidence_section


def _figures_section(context: ConstructionSheetContext) -> str:
    tr = context.tr
    figure_png_data_uri = context.figure_png_data_uri
    auxiliary_png_data_uri = context.auxiliary_png_data_uri
    isometric_png_data_uri = context.isometric_png_data_uri
    auxiliary_kind = context.auxiliary_kind
    figures: list[tuple[str, str, str]] = []
    if figure_png_data_uri:
        figures.append(
            ("construction-figure view-main", tr("Construction view"), figure_png_data_uri)
        )
    if auxiliary_png_data_uri:
        auxiliary_caption = tr(
            "Top layout" if auxiliary_kind == "top" else "Installation view (front)"
        )
        figures.append(
            ("installation-figure view-secondary", auxiliary_caption, auxiliary_png_data_uri)
        )
    if isometric_png_data_uri:
        figures.append(
            ("isometric-figure view-secondary", tr("Isometric view"), isometric_png_data_uri)
        )
    if len(figures) == 2:
        class_name, caption, uri = figures[1]
        figures[1] = (class_name.replace("view-secondary", "view-wide"), caption, uri)
    figure_section = (
        '<div class="views">'
        + "".join(
            f'<figure><img class="{class_name}" alt="{_escape(caption)}" '
            f'src="{_escape(uri)}"><figcaption>{_escape(caption)}</figcaption></figure>'
            for class_name, caption, uri in figures
        )
        + "</div>"
        if figures
        else ""
    )
    return figure_section


def _schedule_section(context: ConstructionSheetContext) -> str:
    design = context.design
    parameters = context.parameters
    antenna = context.antenna
    tr = context.tr
    display_units = context.display_units
    schedule_rows = "".join(wire_schedule_html_rows(design, display_units))
    schedule_unit = wire_schedule_table_unit(design, display_units)
    feed = feed_schedule_row(antenna)
    source_term = "NEC source" if isinstance(parameters, FlowerPotParameters) else "Feed"
    schedule_section = f"""
<h2>Wire schedule</h2>
<table class="schedule">
<thead>
<tr><th>#</th><th>Wire</th><th>Start ({schedule_unit})</th><th>End ({schedule_unit})</th><th>Length ({schedule_unit})</th><th>Ø (mm)</th><th>Material</th></tr>
</thead>
<tbody>
{schedule_rows}
</tbody>
</table>
<table>
<tr><th>{source_term} wire</th><td><code>{_escape(feed.wire_id)}</code></td></tr>
<tr><th>{source_term} offset</th><td>{_escape(tr("{offset} from the wire start", offset=_length(feed.offset_m, display_units)))}</td></tr>
<tr><th>{source_term} coordinates</th><td>{feed.point.x_m:.4f}, {feed.point.y_m:.4f}, {_length(feed.point.z_m, display_units)}</td></tr>
<tr><th>{source_term} height above ground</th><td>{_length(feed.height_m, display_units)}</td></tr>
</table>
"""
    return schedule_section


def _family_feed_sections(context: ConstructionSheetContext) -> tuple[str, str]:
    parameters = context.parameters
    tr = context.tr
    display_units = context.display_units
    feed_height_m = context.feed_height_m
    _note = context.note
    family_section = family_reporting(parameters)
    if family_section is not None and family_section.construction_section is not None:
        section = family_section.construction_section(
            parameters,
            feed_height_m=feed_height_m,
            display_units=display_units,
            tr=tr,
        )
        feed_rows = section.feed_rows
        construction_note = section.construction_note
    elif isinstance(parameters, EndFedParameters):
        feed_rows, construction_note = _endfed_feed_section(context, parameters)
    elif isinstance(parameters, DualPolarizationYagiParameters):
        feed_rows, construction_note = _dual_polarization_yagi_feed_section(context, parameters)
    elif isinstance(parameters, StackedYagiParameters):
        feed_rows, construction_note = _stacked_yagi_feed_section(context, parameters)
    elif isinstance(parameters, YagiParameters):
        feed_rows, construction_note = _yagi_feed_section(context, parameters)
    elif isinstance(parameters, CustomAntennaParameters):
        feed_rows, construction_note = _custom_feed_section(context, parameters)
    else:
        raise TypeError(f"unsupported antenna parameters: {type(parameters)!r}")
    return feed_rows, construction_note


def _endfed_feed_section(
    context: ConstructionSheetContext,
    parameters: EndFedParameters,
) -> tuple[str, str]:
    project = context.project
    tr = context.tr
    display_units = context.display_units
    _note = context.note
    resolution = resolve_matching_network(parameters, project.matching_network)
    if resolution.project_active:
        matching_status = tr("retained; project network overrides")
    elif resolution.design_active:
        matching_status = tr("retained; design network overrides")
    else:
        matching_status = tr("active")
    design_status = (
        tr("retained; project network overrides") if resolution.project_active else tr("active")
    )
    counterpoise = (
        f"{_length(parameters.counterpoise_length_m, display_units)} at "
        f"{_length(parameters.effective_return_height_m, display_units)}"
        if parameters.counterpoise_active
        else tr("none")
    )
    return_path_label = {
        "auto": tr("automatic"),
        "installation_proxy": tr("installation proxy"),
        "counterpoise": tr("counterpoise"),
        "coax_shield": tr("coax shield"),
    }[parameters.return_path.value]
    transformer_loss_label = {
        "none": tr("none"),
        "squash_practice_49_1": tr("measured 49:1 (Squash Practice)"),
    }[parameters.transformer_loss_model.value]
    choke = tr("none")
    if parameters.common_mode_choke_active and parameters.common_mode_choke is not None:
        value = parameters.common_mode_choke
        sign = "+" if value.reactance_ohm >= 0.0 else "-"
        choke = (
            f"{value.resistance_ohm:g} {sign} j{abs(value.reactance_ohm):g} Ω "
            f"at {value.measurement_frequency_hz / 1e6:g} MHz"
        )
    return_path_row = f"<tr><th>Return path</th><td>{_escape(return_path_label)}</td></tr>\n"
    coax_shield_row = (
        f"<tr><th>Coax shield</th><td>{_length(parameters.effective_return_length_m, display_units)}</td></tr>\n"
        if parameters.coax_shield_active
        else ""
    )
    feed_section_row = (
        f"<tr><th>Feed section</th><td>{_length(parameters.feed_section_length_m, display_units)}</td></tr>\n"
        if parameters.feed_section_active
        else ""
    )
    installation_return_row = (
        f"<tr><th>Installation return (proxy)</th><td>{_length(parameters.installation_return_length_m, display_units)} (coax/mast proxy)</td></tr>\n"
        if parameters.installation_return_active
        else ""
    )
    matching_rows = (
        f"<tr><th>Matching capacitor</th><td>{parameters.matching_capacitance_f * 1e12:.1f} pF (primary shunt, {_escape(matching_status)})</td></tr>\n"
        f"<tr><th>Transformer leakage</th><td>{parameters.transformer_leakage_inductance_h * 1e6:.4f} µH ({_escape(matching_status)})</td></tr>\n"
        if parameters.matching_network_active
        else ""
    )
    design_matching_rows = ""
    if parameters.design_matching_network_active and parameters.design_matching_network is not None:
        network = parameters.design_matching_network
        design_matching_rows = (
            "<tr><th>Design matching network</th><td>"
            f"{_escape(tr(_design_topology_label(network)))}</td></tr>\n"
        )
        for label, inductance_h, capacitance_f in _design_component_rows(network):
            design_matching_rows += (
                f"<tr><th>{_escape(tr(label))}</th><td>"
                f"{_escape(_network_branch_text(inductance_h, capacitance_f))} "
                f"({_escape(design_status)})</td></tr>\n"
            )
    height_rows = (
        f"<tr><th>Vertical section</th><td>{_length(parameters.bend_vertical_length_m, display_units)}</td></tr>\n"
        f"<tr><th>Horizontal run</th><td>{_length(parameters.bend_horizontal_length_m, display_units)}</td></tr>\n"
        f"<tr><th>Top height</th><td>{_length(parameters.bend_top_height_m, display_units)}</td></tr>\n"
        if parameters.bend_active
        else f"<tr><th>End height</th><td>{_length(parameters.end_height_m, display_units)}</td></tr>\n"
    )
    feed_rows = f"""
<tr><th>Wire length</th><td>{_length(parameters.length_m, display_units)}</td></tr>
{feed_section_row}<tr><th>Feed height</th><td>{_length(parameters.feed_height_m, display_units)}</td></tr>
{height_rows}<tr><th>Transformer</th><td>{parameters.transformer_ratio:g}:1</td></tr>
<tr><th>Transformer loss</th><td>{_escape(transformer_loss_label)}</td></tr>
{matching_rows}{design_matching_rows}{return_path_row}<tr><th>Counterpoise</th><td>{counterpoise}</td></tr>
<tr><th>Common-mode choke</th><td>{_escape(choke)}</td></tr>
{coax_shield_row}{installation_return_row}"""
    if parameters.bend_active and parameters.coil_active:
        construction_note = _note(
            tr,
            "Cut one wire to {length} m. Run {vertical} m vertically from the "
            "feed, bend 90°, then run {horizontal} m horizontally at {top} m. Fit "
            "the {inductance} µH loading coil at {offset} m from the feed; the "
            "remaining {top_section} m is the top section. Use a {ratio}:1 "
            "transformer; the counterpoise is {counterpoise}.",
            length=f"{parameters.length_m:.4f}",
            vertical=f"{parameters.bend_vertical_length_m:.4f}",
            horizontal=f"{parameters.bend_horizontal_length_m:.4f}",
            top=f"{parameters.bend_top_height_m:.4f}",
            inductance=f"{parameters.loading_coil_inductance_h * 1e6:.4f}",
            offset=f"{parameters.loading_coil_offset_m:.4f}",
            top_section=f"{parameters.loading_coil_top_length_m:.4f}",
            ratio=f"{parameters.transformer_ratio:g}",
            counterpoise=counterpoise,
        )
    elif parameters.bend_active:
        construction_note = _note(
            tr,
            "Cut one wire to {length} m. Run {vertical} m vertically from the "
            "feed, bend 90°, then run {horizontal} m horizontally at {top} m. "
            "Use a {ratio}:1 transformer; the counterpoise is {counterpoise}.",
            length=f"{parameters.length_m:.4f}",
            vertical=f"{parameters.bend_vertical_length_m:.4f}",
            horizontal=f"{parameters.bend_horizontal_length_m:.4f}",
            top=f"{parameters.bend_top_height_m:.4f}",
            ratio=f"{parameters.transformer_ratio:g}",
            counterpoise=counterpoise,
        )
    elif parameters.coil_active:
        construction_note = _note(
            tr,
            "Cut one wire to {length} m. Fit the {inductance} µH loading coil "
            "at {offset} m from the feed; the remaining {top} m is the top "
            "section. Use a {ratio}:1 transformer and the matching unit "
            "described below; the counterpoise is {counterpoise}.",
            length=f"{parameters.length_m:.4f}",
            inductance=f"{parameters.loading_coil_inductance_h * 1e6:.4f}",
            offset=f"{parameters.loading_coil_offset_m:.4f}",
            top=f"{parameters.loading_coil_top_length_m:.4f}",
            ratio=f"{parameters.transformer_ratio:g}",
            counterpoise=counterpoise,
        )
    else:
        construction_note = _note(
            tr,
            "Cut one wire to {length} m and feed it at one end. The feed is at "
            "{feed_height} m and the far end at {end_height} m. Use a {ratio}:1 "
            "transformer; the counterpoise is {counterpoise}.",
            length=f"{parameters.length_m:.4f}",
            feed_height=f"{parameters.feed_height_m:.4f}",
            end_height=f"{parameters.end_height_m:.4f}",
            ratio=f"{parameters.transformer_ratio:g}",
            counterpoise=counterpoise,
        )
    if parameters.bend_active:
        construction_note += _note(
            tr,
            "The bend is a 90° corner at {vertical} m from the feed. Use one "
            "continuous conductor and keep the corner mechanically supported; "
            "the model uses a sharp corner.",
            vertical=f"{parameters.bend_vertical_length_m:.4f}",
        )
    if parameters.feed_section_active:
        construction_note += _note(
            tr,
            "The first {length} m is a fixed feed section of the same wire; "
            "do not cut a separate conductor.",
            length=f"{parameters.feed_section_length_m:.4f}",
        )
    if parameters.installation_return_active:
        construction_note += _note(
            tr,
            "The {length} m installation return is a model proxy for the "
            "coax/mast/earth path, not a physical radial.",
            length=f"{parameters.installation_return_length_m:.4f}",
        )
    if parameters.matching_network_active:
        if resolution.project_active:
            construction_note += (
                "<p>"
                + _escape(
                    tr(
                        "The project matching network replaces the internal EFHW "
                        "matching unit. The {capacitance} pF capacitor and {leakage} "
                        "µH leakage are retained in the design but are not installed "
                        "or applied; do not cascade both networks. The {ratio}:1 "
                        "transformer ratio still applies.",
                        capacitance=f"{parameters.matching_capacitance_f * 1e12:.1f}",
                        leakage=f"{parameters.transformer_leakage_inductance_h * 1e6:.4f}",
                        ratio=f"{parameters.transformer_ratio:g}",
                    )
                )
                + "</p>"
            )
        else:
            construction_note += (
                "<p>"
                + _escape(
                    tr(
                        "The {capacitance} pF capacitor is an ideal shunt across the "
                        "transformer primary. The {leakage} µH leakage is a starting "
                        "estimate; measure your transformer. Core loss, capacitor ESR, "
                        "and winding capacitance are not modeled.",
                        capacitance=f"{parameters.matching_capacitance_f * 1e12:.1f}",
                        leakage=f"{parameters.transformer_leakage_inductance_h * 1e6:.4f}",
                    )
                )
                + "</p>"
            )
    return feed_rows, construction_note


def _dual_polarization_yagi_feed_section(
    context: ConstructionSheetContext,
    parameters: DualPolarizationYagiParameters,
) -> tuple[str, str]:
    tr = context.tr
    display_units = context.display_units
    feed_height_m = context.feed_height_m
    _note = context.note
    yagi = parameters.yagi
    mode = parameters.mode.value.upper()
    if parameters.uses_hybrid_feed:
        port_note = (
            "The branch-line hybrid input is the SWR reference; both antenna ports "
            "are network ports. Hybrid isolation is input-to-isolated-termination, "
            "not H/V output coupling."
        )
    else:
        port_note = (
            "The active port is the SWR reference; the inactive port is open."
            if parameters.inactive_polarization is not None
            else (
                "The primary port is horizontal; use hybrid feed mode for a CP system SWR."
                if parameters.is_circular
                else "Both copies are driven by ideal sources; the feed network is not modeled."
            )
        )
    hybrid_rows = ""
    hybrid_note = ""
    if parameters.uses_hybrid_feed:
        hybrid_feed = parameters.feed
        isolated_load_ohm = hybrid_feed.isolated_load_for(hybrid_feed.characteristic_impedance_ohm)
        matching_h = hybrid_feed.matching_network_for_port(0)
        matching_v = hybrid_feed.matching_network_for_port(1)
        matching_h_text = (
            "—" if matching_h is None else _escape(matching_network_description(matching_h, tr))
        )
        matching_v_text = (
            "—" if matching_v is None else _escape(matching_network_description(matching_v, tr))
        )
        hybrid_tolerance = analyze_branch_line_hybrid_tolerances(parameters)
        tolerance_rows = ""
        if hybrid_tolerance is not None:
            tolerance_rows = f"""
<tr><th>Tolerance corners</th><td>{hybrid_tolerance.corner_count}</td></tr>
<tr><th>Worst input return loss</th><td>{hybrid_tolerance.worst_input_return_loss_db:.2f} dB</td></tr>
<tr><th>Worst isolation</th><td>{hybrid_tolerance.worst_isolation_db:.2f} dB</td></tr>
<tr><th>Worst amplitude imbalance</th><td>{hybrid_tolerance.worst_amplitude_imbalance_db:.2f} dB</td></tr>
<tr><th>Worst phase error</th><td>{hybrid_tolerance.worst_phase_error_deg:.2f}°</td></tr>
"""
        hybrid_rows = f"""
<tr><th>Feed mode</th><td>branch-line quadrature hybrid</td></tr>
<tr><th>Hybrid design frequency</th><td>{parameters.hybrid_design_frequency_hz / 1e6:.6f} MHz</td></tr>
<tr><th>Hybrid impedance</th><td>{hybrid_feed.characteristic_impedance_ohm:.1f} Ω</td></tr>
<tr><th>Series arm impedance</th><td>{parameters.hybrid_series_impedance_ohm:.2f} Ω</td></tr>
<tr><th>Shunt arm impedance</th><td>{parameters.hybrid_shunt_impedance_ohm:.2f} Ω</td></tr>
<tr><th>Quarter-wave arm length</th><td>{_length(parameters.hybrid_arm_length_m, display_units)}</td></tr>
<tr><th>Branch loss</th><td>{hybrid_feed.branch_loss_db_per_100m:.2f} dB/100 m</td></tr>
<tr><th>Branch length tolerance</th><td>{hybrid_feed.branch_length_tolerance_pct:.1f}%</td></tr>
<tr><th>Branch impedance tolerance</th><td>{hybrid_feed.branch_impedance_tolerance_pct:.1f}%</td></tr>
<tr><th>Isolated termination</th><td>{isolated_load_ohm:.1f} Ω</td></tr>
<tr><th>H port line</th><td>{_length(hybrid_feed.feed_line_lengths_m[0], display_units)}; {hybrid_feed.feed_line_velocity_factor:.3f} velocity factor; {hybrid_feed.feed_line_loss_db_per_100m:.2f} dB/100 m</td></tr>
<tr><th>V port line</th><td>{_length(hybrid_feed.feed_line_lengths_m[1], display_units)}; {hybrid_feed.feed_line_velocity_factor:.3f} velocity factor; {hybrid_feed.feed_line_loss_db_per_100m:.2f} dB/100 m</td></tr>
<tr><th>H port matching</th><td>{matching_h_text}</td></tr>
<tr><th>V port matching</th><td>{matching_v_text}</td></tr>
<tr><th>H port transformer</th><td>{hybrid_feed.transformer_ratio_for_port(0):.2f}:1</td></tr>
<tr><th>V port transformer</th><td>{hybrid_feed.transformer_ratio_for_port(1):.2f}:1</td></tr>
{tolerance_rows}"""
        hybrid_note = tr(
            "Build the four quarter-wave hybrid arms, the internal isolated "
            "termination, and the two port lines. The branch-line is narrowband and "
            "the hybrid is ideal; no measured hybrid data is used."
        )
        if hybrid_tolerance is not None:
            hybrid_note = (
                f"{hybrid_note} "
                f"{tr('The tolerance corners are a bounded design-frequency check of the four hybrid arms; port lines and matching networks are excluded.')}"
            )
    feed_rows = f"""
<tr><th>Type</th><td>{_escape(tr(parameters.template_name))}</td></tr>
<tr><th>Mode</th><td>{_escape(mode)}</td></tr>
<tr><th>Polarization spacing</th><td>{_length(parameters.spacing_m, display_units)}</td></tr>
<tr><th>Boom envelope</th><td>{_length(parameters.boom_envelope_m, display_units)}</td></tr>
<tr><th>Base boom length</th><td>{_length(parameters.boom_length_m, display_units)}</td></tr>
<tr><th>Base Yagi elements</th><td>{len(yagi.elements)}</td></tr>
<tr><th>Boom height</th><td>{_length(yagi.height_m, display_units)}</td></tr>
<tr><th>Highest tip</th><td>{_length(parameters.highest_tip_m, display_units)}</td></tr>
<tr><th>Vertical source amplitude</th><td>{parameters.vertical_amplitude:.3f}</td></tr>
<tr><th>Vertical source phase</th><td>{parameters.vertical_phase_deg:.1f}°</td></tr>
<tr><th>Feed</th><td>{_escape(port_note)}</td></tr>
{hybrid_rows}
<tr><th>Feed height above ground</th><td>{_length(feed_height_m, display_units)}</td></tr>
"""
    construction_note = _note(
        tr,
        "Build two identical {elements}-element copies on one boom, separated "
        "{spacing} along the boom. {hybrid_note} The boom, mounts, and CP metrics "
        "are evidence C.",
        elements=len(yagi.elements),
        spacing=f"{parameters.spacing_m:.4f}",
        hybrid_note=hybrid_note,
    )
    return feed_rows, construction_note


def _stacked_yagi_feed_section(
    context: ConstructionSheetContext,
    parameters: StackedYagiParameters,
) -> tuple[str, str]:
    tr = context.tr
    display_units = context.display_units
    feed_height_m = context.feed_height_m
    _note = context.note
    yagi = parameters.yagi
    mast_note = (
        " One shared mast runs from ground to the top boom and the guys attach to its top."
        if yagi.mast_diameter_m > 0.0
        else " The shared mast and guys are not modeled."
    )
    folded_row = ""
    folded_note = ""
    if yagi.driven_folded:
        folded_row = f"""
<tr><th>Folded driven element</th><td>{_escape(tr("yes"))}</td></tr>
<tr><th>Fold spacing</th><td>{_length(yagi.driven_fold_spacing_m, display_units)}</td></tr>
"""
        folded_note = tr(
            " Each level uses the folded driven element: join both conductors at "
            "both ends and feed one conductor at its center. No transformer is "
            "built into the geometry; in Wilkinson mode set the per-level "
            "transformer or matching network."
        )
    feed_rows = f"""
<tr><th>Type</th><td>{_escape(tr(parameters.template_name))}</td></tr>
<tr><th>Levels</th><td>{parameters.count}</td></tr>
<tr><th>Level spacing</th><td>{_length(parameters.spacing_m, display_units)}</td></tr>
<tr><th>Base Yagi elements</th><td>{len(yagi.elements)}</td></tr>
<tr><th>Base boom length</th><td>{_length(parameters.boom_length_m, display_units)}</td></tr>
<tr><th>Base boom height</th><td>{_length(yagi.height_m, display_units)}</td></tr>
<tr><th>Top level height</th><td>{_length(parameters.highest_tip_m, display_units)}</td></tr>
{folded_row}
<tr><th>Phase step</th><td>{"set by the feed network" if parameters.feed.mode is StackedYagiFeedMode.WILKINSON else f"{parameters.effective_phase_step_deg:.1f}°"}</td></tr>
<tr><th>Additional-level ratio</th><td>{"set by the feed network" if parameters.feed.mode is StackedYagiFeedMode.WILKINSON else f"{parameters.amplitude_ratio:.2f}"}</td></tr>
<tr><th>Feed height above ground</th><td>{_length(feed_height_m, display_units)}</td></tr>
"""
    match_row = ""
    if yagi.match_type.value == "beta_hairpin":
        match_row = f"""
<tr><th>Feed match</th><td>beta / hairpin</td></tr>
<tr><th>Hairpin length</th><td>{_length(yagi.match_length_m, display_units)}</td></tr>
<tr><th>Hairpin spacing</th><td>{_length(yagi.match_spacing_m, display_units)}</td></tr>
"""
    if parameters.feed.mode is not StackedYagiFeedMode.IDEAL:
        is_network = parameters.feed.mode is StackedYagiFeedMode.NETWORK
        is_wilkinson = parameters.feed.mode is StackedYagiFeedMode.WILKINSON
        has_line_loss = is_network or is_wilkinson
        line_rows = "".join(
            f"<tr><th>Level {index + 1} line</th><td>"
            f"{_length(parameters.feed.line_length_for_level(index), display_units)}"
            f"{f' ({parameters.feed.line_loss_for_level(index):.2f} dB matched)' if has_line_loss else ''}"
            f"</td></tr>"
            for index in range(parameters.count)
        )
        wilkinson_rows = ""
        if is_wilkinson:
            branch_impedance = parameters.branch_impedance_ohm
            level_matching_rows = "".join(
                f"<tr><th>{_escape(tr('Level {level} matching', level=level_index + 1))}</th>"
                f"<td>{_escape(matching_network_description(network, tr))}</td></tr>"
                for level_index, network in enumerate(parameters.feed.level_matching_networks)
                if network is not None
            )
            level_transformer_rows = "".join(
                f"<tr><th>{_escape(tr('Level {level} transformer', level=level_index + 1))}</th>"
                f"<td>{ratio:g}:1</td></tr>"
                for level_index, ratio in enumerate(parameters.feed.level_transformer_ratios)
                if not math.isclose(ratio, 1.0, rel_tol=0.0, abs_tol=1e-12)
            )
            tolerance = analyze_stacked_yagi_tolerances(parameters)
            tolerance_rows = ""
            if parameters.feed.branch_loss_db_per_100m > 0.0:
                tolerance_rows += (
                    f"<tr><th>Branch matched loss</th><td>"
                    f"{parameters.feed.branch_loss_db_per_100m:.2f} dB/100 m</td></tr>"
                )
            if parameters.feed.isolation_resistor_inductance_h > 0.0:
                tolerance_rows += (
                    f"<tr><th>Isolation resistor inductance</th><td>"
                    f"{parameters.feed.isolation_resistor_inductance_h * 1e9:.1f} nH"
                    f"</td></tr>"
                )
            if parameters.feed.isolation_resistor_capacitance_f > 0.0:
                tolerance_rows += (
                    f"<tr><th>Isolation resistor capacitance</th><td>"
                    f"{parameters.feed.isolation_resistor_capacitance_f * 1e12:.2f} pF"
                    f"</td></tr>"
                )
            if tolerance is not None:
                tolerance_rows += (
                    f"<tr><th>Branch impedance tolerance</th><td>"
                    f"{parameters.feed.branch_impedance_tolerance_pct:.1f}%</td></tr>"
                    f"<tr><th>Isolation resistor tolerance</th><td>"
                    f"{parameters.feed.isolation_resistor_tolerance_pct:.1f}%</td></tr>"
                    f"<tr><th>Tolerance corners</th><td>{tolerance.corner_count}</td></tr>"
                    f"<tr><th>Worst input return loss</th><td>"
                    f"{tolerance.worst_input_return_loss_db:.2f} dB</td></tr>"
                    f"<tr><th>Worst output isolation</th><td>"
                    f"{tolerance.worst_isolation_db:.2f} dB</td></tr>"
                    f"<tr><th>Worst output imbalance</th><td>"
                    f"{tolerance.worst_imbalance_db:.2f} dB</td></tr>"
                    "<tr><th>Tolerance model</th><td>divider S-parameters; "
                    "matching and transformers excluded</td></tr>"
                )
            wilkinson_rows = (
                f"<tr><th>Divider design frequency</th><td>"
                f"{parameters.splitter_design_frequency_hz / 1_000_000.0:.4f} MHz</td></tr>"
                f"<tr><th>Branch impedance</th><td>{branch_impedance:.1f} Ω</td></tr>"
                f"<tr><th>Isolation resistors</th><td>{parameters.count} x "
                f"{parameters.feed.characteristic_impedance_ohm:.1f} Ω star</td></tr>"
                "<tr><th>Divider model</th><td>ideal quarter-wave branches and "
                "star resistors</td></tr>"
                f"{level_matching_rows}"
                f"{level_transformer_rows}"
                f"{tolerance_rows}"
            )
        feed_rows += f"""
<tr><th>Feed network</th><td>{"Wilkinson N-port divider" if is_wilkinson else "splitter + phase lines (co-simulated lossless TL network)" if is_network else "splitter + phase lines"}</td></tr>
{line_rows}
<tr><th>Line velocity factor</th><td>{parameters.feed.velocity_factor:.3f}</td></tr>
<tr><th>Line Z0</th><td>{parameters.feed.characteristic_impedance_ohm:.1f} Ω</td></tr>
<tr><th>Splitter excess loss</th><td>{parameters.feed.splitter_loss_db:.2f} dB</td></tr>
{wilkinson_rows}
{f"<tr><th>Matched line loss</th><td>{parameters.feed.line_loss_db_per_100m:.2f} dB/100 m</td></tr>" if has_line_loss else ""}
"""
        if is_wilkinson:
            branch_impedance = parameters.branch_impedance_ohm
            construction_note = _note(
                tr,
                "Build {count} identical Yagis on one vertical stack with {spacing} m "
                "between level booms. The splitter is an equal {count}-way Wilkinson: "
                "{branch} Ω quarter-wave branches and a star of {count} "
                "{isolation} Ω isolation resistors, designed at {design} MHz. Feed "
                "line lengths are {lengths}, with {velocity} velocity factor and "
                "{z0} Ω characteristic impedance. Record {loss} dB of splitter excess "
                "loss and {line_loss} dB/100 m of matched line loss plus a per-port "
                "mismatch correction, applied to realized gain. The N-port solver "
                "combines the divider with the antenna port admittance; the pattern "
                "is reconstructed from the solved port voltages. Branches and "
                "resistors are ideal; component loss, tolerance, and broadband "
                "behavior are not modeled. Fit each level as a complete Yagi from "
                "the base element table. {folded_note} {mast_note} Verify the "
                "combined pattern and match.",
                count=parameters.count,
                spacing=f"{parameters.spacing_m:.4f}",
                branch=f"{branch_impedance:.1f}",
                isolation=f"{parameters.feed.characteristic_impedance_ohm:.1f}",
                design=f"{parameters.splitter_design_frequency_hz / 1_000_000.0:.4f}",
                lengths=", ".join(
                    f"L{index + 1} "
                    f"{_length(parameters.feed.line_length_for_level(index), display_units)}"
                    for index in range(parameters.count)
                ),
                velocity=f"{parameters.feed.velocity_factor:.3f}",
                z0=f"{parameters.feed.characteristic_impedance_ohm:.1f}",
                loss=f"{parameters.feed.splitter_loss_db:.2f}",
                line_loss=f"{parameters.feed.line_loss_db_per_100m:.2f}",
                folded_note=folded_note,
                mast_note=mast_note,
            )
        elif parameters.feed.mode is StackedYagiFeedMode.NETWORK:
            construction_note = _note(
                tr,
                "Build {count} identical Yagis on one vertical stack with {spacing} m "
                "between level booms. The splitter node is a 1 cm numerical feed "
                "point above the stack, not an antenna conductor. Feed "
                "every level through a {count}-way splitter and a lossless "
                "transmission-line network: level 1 is {reference} m, and each "
                "higher level adds {increment} m of {velocity} velocity-factor "
                "line. Record {loss} dB of splitter excess loss and {line_loss} "
                "dB/100 m of matched line loss plus a per-port mismatch correction, "
                "applied to realized gain. The solver "
                "co-simulates the network and reports every port; the primary SWR is "
                "the lossless network input and splitter internal mismatch is not "
                "modeled. Fit each level as a "
                "complete Yagi from the base element table. {folded_note} "
                "Per-level matching is not modeled in the co-simulated network "
                "mode. {mast_note} Verify the combined pattern and match.",
                count=parameters.count,
                spacing=f"{parameters.spacing_m:.4f}",
                reference=f"{parameters.feed.reference_length_m:.4f}",
                increment=f"{parameters.feed.line_increment_m:.4f}",
                velocity=f"{parameters.feed.velocity_factor:.3f}",
                loss=f"{parameters.feed.splitter_loss_db:.2f}",
                line_loss=f"{parameters.feed.line_loss_db_per_100m:.2f}",
                folded_note=folded_note,
                mast_note=mast_note,
            )
        else:
            construction_note = _note(
                tr,
                "Build {count} identical Yagis on one vertical stack with {spacing} m "
                "between level booms. Level 1 is the primary feed; drive levels 2 to "
                "{last} with a {ratio} relative amplitude. Feed the levels through a "
                "{count}-way splitter and phase lines: level 1 is {reference} m, and "
                "each higher level adds {increment} m of {velocity} velocity-factor "
                "line. Record {loss} dB of splitter excess loss. The line impedance "
                "transformation and line loss are not modeled; the solver uses ideal "
                "voltage sources. Fit each level as a complete Yagi from the base "
                "element table. {folded_note} Per-level matching is not modeled in "
                "phase-line mode. {mast_note} Verify the combined pattern and match.",
                count=parameters.count,
                spacing=f"{parameters.spacing_m:.4f}",
                last=parameters.count,
                ratio=f"{parameters.amplitude_ratio:.2f}",
                reference=f"{parameters.feed.reference_length_m:.4f}",
                increment=f"{parameters.feed.line_increment_m:.4f}",
                velocity=f"{parameters.feed.velocity_factor:.3f}",
                loss=f"{parameters.feed.splitter_loss_db:.2f}",
                folded_note=folded_note,
                mast_note=mast_note,
            )
    else:
        construction_note = _note(
            tr,
            "Build {count} identical Yagis on one vertical stack with {spacing} m "
            "between level booms. Level 1 is the primary feed; drive levels 2 to "
            "{last} as ideal sources with a {phase}° phase step and {ratio} relative "
            "amplitude. Fit each level as a complete Yagi from the base element "
            "table. {folded_note} The power splitter, phase lines, splitter loss, "
            "and per-level matching are not modeled. {mast_note} Verify the "
            "combined pattern and match.",
            count=parameters.count,
            spacing=f"{parameters.spacing_m:.4f}",
            last=parameters.count,
            phase=f"{parameters.effective_phase_step_deg:.1f}",
            ratio=f"{parameters.amplitude_ratio:.2f}",
            folded_note=folded_note,
            mast_note=mast_note,
        )
    feed_rows += match_row
    return feed_rows, construction_note


def _yagi_feed_section(
    context: ConstructionSheetContext,
    parameters: YagiParameters,
) -> tuple[str, str]:
    tr = context.tr
    display_units = context.display_units
    feed_height_m = context.feed_height_m
    _note = context.note
    positions = [element.position_m for element in parameters.elements]
    folded_row = ""
    folded_note = ""
    transformer_row = ""
    if parameters.driven_folded:
        folded_row = f"""
<tr><th>Folded driven element</th><td>{_escape(tr("yes"))}</td></tr>
<tr><th>Fold spacing</th><td>{_length(parameters.driven_fold_spacing_m, display_units)}</td></tr>
"""
        transformer_row = (
            f"<tr><th>Feed transformer</th><td>{parameters.transformer_ratio:g}:1</td></tr>"
        )
        folded_note = tr(
            " The driven element is folded with {spacing} spacing and "
            "two end connectors. Feed one conductor at its center; the second "
            "conductor remains passive.",
            spacing=_length(parameters.driven_fold_spacing_m, display_units),
        )
        if parameters.transformer_ratio != 1.0:
            folded_note += tr(
                " Feed the folded element through a {ratio}:1 transformer.",
                ratio=f"{parameters.transformer_ratio:g}",
            )
    match_row = ""
    match_note = ""
    if parameters.match_type is YagiMatchType.BETA_HAIRPIN:
        match_row = f"""
<tr><th>Feed match</th><td>{_escape(tr("beta / hairpin"))}</td></tr>
<tr><th>Hairpin length</th><td>{_length(parameters.match_length_m, display_units)}</td></tr>
<tr><th>Hairpin spacing</th><td>{_length(parameters.match_spacing_m, display_units)}</td></tr>
"""
        match_note = tr(
            " A beta/hairpin stub is connected across the {spacing} "
            "driven-element gap and shorted {length} along the boom.",
            spacing=_length(parameters.match_spacing_m, display_units),
            length=_length(parameters.match_length_m, display_units),
        )
    elif parameters.match_type is YagiMatchType.GAMMA:
        gamma_rows = "".join(
            f"<tr><th>{_escape(tr(label))}</th><td>{_escape(tr(value))}</td></tr>"
            for label, value in yagi_gamma_rows(parameters, display_units, tr)
        )
        match_row = (
            f"<tr><th>{_escape(tr('Feed match'))}</th>"
            f"<td>{_escape(tr('gamma'))}</td></tr>" + gamma_rows
        )
        match_note = tr(
            " Gamma match: coax center -> series capacitor -> gamma rod; "
            "coax shield -> driven-element center; far connector shorts rod "
            "to element. Experimental and MoMWire-only; no measured gamma "
            "reference; nec2c rejects gamma, so use the equivalent L/Pi/T network."
        )
    feed_rows = f"""
<tr><th>Elements</th><td>{len(parameters.elements)}</td></tr>
<tr><th>Boom length</th><td>{_length(max(positions) - min(positions), display_units)}</td></tr>
<tr><th>Driven element</th><td>{parameters.driven_index + 1}</td></tr>
{folded_row}
{transformer_row}
{match_row}
<tr><th>Height</th><td>{_length(parameters.height_m, display_units)}</td></tr>
<tr><th>Feed height above ground</th><td>{_length(feed_height_m, display_units)}</td></tr>
"""
    construction_note = _note(
        tr,
        "Build {count} parallel elements on a {boom} m boom. Feed the center "
        "of element {driven}.{folded_note}{match_note}",
        count=len(parameters.elements),
        boom=f"{max(positions) - min(positions):.4f}",
        driven=parameters.driven_index + 1,
        folded_note=folded_note,
        match_note=match_note,
    )
    return feed_rows, construction_note


def _custom_feed_section(
    context: ConstructionSheetContext,
    parameters: CustomAntennaParameters,
) -> tuple[str, str]:
    antenna = context.antenna
    tr = context.tr
    display_units = context.display_units
    feed_height_m = context.feed_height_m
    _note = context.note
    radiator = next(
        (wire for wire in antenna.wires if wire.id == ZEPP_RADIATOR_ID),
        None,
    )
    matching_feed = next(
        (wire for wire in antenna.wires if wire.id == ZEPP_MATCHING_FEED_ID),
        None,
    )
    matching_open = next(
        (wire for wire in antenna.wires if wire.id == ZEPP_MATCHING_OPEN_ID),
        None,
    )
    if (
        parameters.generator_id == "zepp"
        and radiator is not None
        and matching_feed is not None
        and matching_open is not None
    ):
        spacing_m = math.hypot(
            matching_open.start.x_m - matching_feed.start.x_m,
            matching_open.start.y_m - matching_feed.start.y_m,
        )
        impedance_ohm = parallel_wire_impedance_ohm(spacing_m, matching_feed.radius_m)
        feed_rows = f"""
<tr><th>Radiator length</th><td>{_length(radiator.length_m, display_units)}</td></tr>
<tr><th>Matching stub length</th><td>{_length(matching_feed.length_m, display_units)}</td></tr>
<tr><th>Conductor spacing</th><td>{_length(spacing_m, display_units)}</td></tr>
<tr><th>Estimated stub impedance</th><td>{impedance_ohm:.1f} Ω</td></tr>
<tr><th>Feed/base height</th><td>{_length(feed_height_m, display_units)}</td></tr>
<tr><th>Radiator height</th><td>{_length(radiator.start.z_m, display_units)}</td></tr>
"""
        construction_note = _note(
            tr,
            "Cut the radiator to {radiator} m and two matching-stub "
            "conductors to {stub} m. Join one stub conductor to the radiator, "
            "leave the second open at the antenna end, and join both at the "
            "base connector. Feed the middle of the base connector through a "
            "1:1 common-mode choke. The choke and coaxial feed are not modeled.",
            radiator=f"{radiator.length_m:.4f}",
            stub=f"{matching_feed.length_m:.4f}",
        )
    else:
        total_conductor_m = sum(wire.length_m for wire in antenna.wires)
        feed_rows = f"""
<tr><th>Wires</th><td>{len(antenna.wires)}</td></tr>
<tr><th>Total conductor</th><td>{_length(total_conductor_m, display_units)}</td></tr>
<tr><th>Feed wire</th><td>{_escape(antenna.feed.wire_id)}</td></tr>
<tr><th>Feed height above ground</th><td>{_length(feed_height_m, display_units)}</td></tr>
"""
        construction_note = _note(
            tr,
            "Custom geometry: use the wire table and feed point above. "
            "Verify every connection and the feed gap before construction.",
        )
    return feed_rows, construction_note


def _balance_note(context: ConstructionSheetContext) -> str:
    project = context.project
    parameters = context.parameters
    tr = context.tr
    _note = context.note
    balance_note = ""
    if requires_current_balun(parameters):
        balance_note = _note(
            tr,
            (
                "Balanced antenna: a current balun/choke is recorded in the "
                "project. Common-mode choking is not modeled."
                if project.current_balun
                else "Balanced antenna: install a current balun/choke at the "
                "feed. Common-mode choking is not modeled."
            ),
        )

    return balance_note


def _simulation_section(context: ConstructionSheetContext) -> str:
    parameters = context.parameters
    result = context.result
    frequency = context.frequency
    efficiency = context.efficiency
    tr = context.tr
    bandwidth_row = ""
    if result is not None and len(result.frequencies) >= 2:
        swr_points = [
            (item.frequency_hz, item.swr)
            for item in result.frequencies
            if item.swr is not None and math.isfinite(item.swr)
        ]
        if len(swr_points) >= 2:
            bandwidth = measure_swr_bandwidth(
                [point[0] for point in swr_points],
                [point[1] for point in swr_points],
                center_hz=parameters.frequency_hz,
                swr_limit=2.0,
            )
            if bandwidth.bandwidth_hz is not None:
                bandwidth_value = f"{bandwidth.bandwidth_hz / 1e3:.1f} kHz"
            elif bandwidth.lower_hz is not None and bandwidth.upper_hz is not None:
                bandwidth_value = tr("unbracketed (sweep edge)")
            else:
                bandwidth_value = ""
            if bandwidth_value:
                bandwidth_row = (
                    f"<tr><th>{_escape(tr('SWR ≤ 2 bandwidth'))}</th>"
                    f"<td>{_escape(bandwidth_value)}</td></tr>"
                )
    simulation_rows = ""
    if result is not None and frequency is not None:
        simulation_rows = f"""
<tr><th>{_escape(tr("Simulated frequency"))}</th><td>{frequency.frequency_hz / 1e6:.6f} MHz</td></tr>
<tr><th>{_escape(tr("Impedance"))}</th><td>{frequency.impedance_ohm.real:.3f} {frequency.impedance_ohm.imag:+.3f}j Ω</td></tr>
<tr><th>{_escape(tr("SWR ({impedance:g} Ω)", impedance=result.spec.reference_impedance_ohm))}</th><td>{_swr_text(frequency)}</td></tr>
<tr><th>{_escape(tr("Efficiency"))}</th><td>{f"{efficiency:.2f} %" if efficiency is not None else "—"}</td></tr>
{"".join(f"<tr><th>{_escape(label)}</th><td>{_escape(value)}</td></tr>" for label, value in localize_rows(gain_metric_rows(result), tr))}
{bandwidth_row}
<tr><th>{_escape(tr("Resonance"))}</th><td>{_escape(_resonance_text(result, tr))}</td></tr>
<tr><th>{_escape(tr("Solver"))}</th><td>{_escape(result.solver.display_name)}</td></tr>
<tr><th>{_escape(tr("Fingerprint"))}</th><td><code>{_escape(result.model_fingerprint)}</code></td></tr>
"""
    else:
        simulation_rows = (
            f"<tr><th>{_escape(tr('Simulation'))}</th><td>{_escape(tr('No result yet.'))}</td></tr>"
        )

    return simulation_rows


def _feed_connection_section(context: ConstructionSheetContext) -> str:
    feed_detail = context.feed_detail
    tr = context.tr
    feed_connection_svg = feed_schematic_svg(feed_detail, tr)
    connection_rows = "".join(
        "<tr>"
        f"<td>{_escape(tr(connection.source))}</td>"
        f"<td>{_escape(tr(connection.target))}</td>"
        f"<td>{_escape(tr(connection.note) if connection.note else '')}</td>"
        "</tr>"
        for connection in feed_detail.connections
    )
    state_blocks = []
    for title, values in (
        ("Modeled", feed_detail.modeled),
        ("Recorded", feed_detail.recorded),
        ("Recommended", feed_detail.recommended),
        ("Not modeled", feed_detail.not_modeled),
    ):
        items = "".join(f"<li>{_escape(tr(value))}</li>" for value in values) or "<li>—</li>"
        state_blocks.append(f"<h3>{_escape(tr(title))}</h3><ul>{items}</ul>")
    hardware_block = (
        f"<p><strong>{_escape(tr('Matching hardware'))}:</strong> "
        f"{_escape(tr(feed_detail.match_hardware))}</p>"
        if feed_detail.match_hardware
        else ""
    )
    feed_connection_section = f"""
<h2>{_escape(tr("Feed connection"))}</h2>
<div class="feed-schematic">{feed_connection_svg}</div>
<p>{_escape(tr(feed_detail.summary))}</p>
<h3>{_escape(tr("Connection table"))}</h3>
<table>
<thead><tr><th>{_escape(tr("From"))}</th><th>{_escape(tr("To"))}</th><th>{_escape(tr("Notes"))}</th></tr></thead>
<tbody>{connection_rows}</tbody>
</table>
{"".join(state_blocks)}
{hardware_block}
<h3>{_escape(tr("Assembly steps"))}</h3>
<ol>{"".join(f"<li>{_escape(tr(step))}</li>" for step in feed_detail.steps)}</ol>
<h3>{_escape(tr("Limitations"))}</h3>
<ul>{"".join(f"<li>{_escape(tr(item))}</li>" for item in feed_detail.limitations)}</ul>
"""

    return feed_connection_section


def render_construction_document(context: ConstructionSheetContext) -> str:
    project = context.project
    design = context.design
    tr = context.tr
    display_units = context.display_units
    language = context.language
    preflight = context.preflight
    dimension_rows = _dimension_rows(context)
    title_block = _title_block(context)
    as_built_section = _as_built_section(context)
    schedule_section = _schedule_section(context)
    bom_section, hardware_section, bom_total_section = _bom_and_hardware_sections(context)
    coil_section = _coil_section(context)
    checklist_section = _checklist_section(context)
    figure_section = _figures_section(context)
    evidence_section = _evidence_section(context)
    feed_rows, construction_note = _family_feed_sections(context)
    balance_note = _balance_note(context)
    simulation_rows = _simulation_section(context)
    feed_connection_section = _feed_connection_section(context)
    document = f"""<!DOCTYPE html>
<html lang="{_escape(language)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_escape(project.name)} — {_escape(design.name)} — {_escape(tr("construction sheet"))}</title>
<style>{CSS}</style>
</head>
<body>
<h1>{_escape(project.name)} — {_escape(design.name)}</h1>
{title_block}
<p class="muted">{_escape(tr("AntennaDesk construction sheet · SI units (m, MHz, Ω)") if display_units is None else "AntennaDesk construction sheet · " + _units_title(display_units))}</p>
{figure_section}
<h2>Dimensions</h2>
<table>
{dimension_rows}
{feed_rows}
</table>
{as_built_section}
{schedule_section}
{bom_section}
{hardware_section}
{bom_total_section}
{coil_section}
{checklist_section}
{_preflight_section(preflight, tr)}
{evidence_section}
<h2>Simulation</h2>
<table>
{simulation_rows}
</table>

{feed_connection_section}
<h2>Construction notes</h2>
<div class="notes">
{construction_note}
{balance_note}
<p>{_escape(tr("Trim and re-measure after installation. Real ground, supports, feed line, and nearby objects can shift the result. A low SWR does not prove high efficiency or a useful radiation pattern."))}</p>
</div>

<footer>{_escape(tr("AntennaDesk · GPL-3.0-or-later · Use the browser print dialog to save this sheet as PDF."))}</footer>
</body>
</html>
"""
    return localize_html_labels(document, tr)
