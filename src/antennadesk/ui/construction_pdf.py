# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Native PDF construction sheet."""

from __future__ import annotations

import math
from pathlib import Path

from PySide6.QtCore import QByteArray, QMarginsF, QRectF, QSize, Qt
from PySide6.QtGui import QFont, QImage, QPageLayout, QPageSize, QPainter, QPdfWriter
from PySide6.QtSvg import QSvgRenderer

from ..domain.design.feed_connection import feed_connection_detail
from ..domain.design.preflight import PreflightReport, PreflightStatus
from ..domain.projects.project import DesignVariant, Project
from ..domain.simulation.resonance import find_resonances
from ..domain.simulation.result import SimulationResult
from ..presentation.units import DisplayUnits
from ..reporting.bom_costs import (
    bom_cost_entries,
    bom_cost_total,
    convert_unit_cost,
    format_cost,
    hardware_cost_key,
)
from ..reporting.construction_package import (
    as_built_rows,
    checklist_rows,
    coil_trap_rows,
    hardware_bom_display_items,
)
from ..reporting.design_summary import (
    design_evidence_rows,
    design_provenance_rows,
    design_summary_rows,
    feed_matching_rows,
    installation_profile_rows,
    load_summary_rows,
    optimization_summary_rows,
    transmission_line_summary_rows,
)
from ..reporting.feed_schematic import feed_schematic_svg
from ..reporting.localization import (
    PREFLIGHT_CATEGORY_LABELS,
    localize_preflight_message,
    localize_rows,
)
from ..reporting.wire_schedule import (
    bom_summary_rows,
    conductor_bom_rows,
    wire_schedule_lines,
)
from .i18n import Translator


def _wrap(painter: QPainter, text: str, width: float) -> float:
    rect = painter.boundingRect(
        QRectF(0.0, 0.0, width, 10_000.0),
        Qt.TextFlag.TextWordWrap,
        text,
    )
    return rect.height()


def _svg_renderer(svg: bytes | None) -> QSvgRenderer | None:
    if not svg:
        return None
    renderer = QSvgRenderer(QByteArray(svg))
    return renderer if renderer.isValid() else None


def _figure_size(image: QImage | None, svg: bytes | None) -> QSize | None:
    renderer = _svg_renderer(svg)
    if renderer is not None:
        size = renderer.defaultSize()
        if not size.isEmpty():
            return size
        box = renderer.viewBoxF()
        if not box.isEmpty():
            return QSize(round(box.width()), round(box.height()))
    if image is not None and not image.isNull():
        return image.size()
    return None


def _draw_figure(
    painter: QPainter,
    rect: QRectF,
    image: QImage | None,
    svg: bytes | None,
) -> None:
    renderer = _svg_renderer(svg)
    if renderer is not None:
        renderer.render(painter, rect)
        return
    if image is not None and not image.isNull():
        painter.drawImage(rect, image)


def write_construction_pdf(
    translator: Translator,
    project: Project,
    design: DesignVariant,
    result: SimulationResult | None,
    path: Path,
    *,
    figure_image: QImage | None = None,
    auxiliary_image: QImage | None = None,
    isometric_image: QImage | None = None,
    figure_svg: bytes | None = None,
    auxiliary_svg: bytes | None = None,
    isometric_svg: bytes | None = None,
    auxiliary_kind: str | None = None,
    preflight: PreflightReport | None = None,
    display_units: DisplayUnits | None = None,
) -> None:
    writer = QPdfWriter(str(path))
    writer.setPageSize(QPageSize(QPageSize.PageSizeId.A4))
    writer.setPageMargins(QMarginsF(12.0, 12.0, 12.0, 12.0), QPageLayout.Unit.Millimeter)
    writer.setResolution(96)
    painter = QPainter(writer)
    painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
    width = writer.width()
    left = 32.0
    right = width - 32.0
    y = 40.0
    title_font = QFont("Sans Serif", 16, QFont.Weight.Bold)
    section_font = QFont("Sans Serif", 11, QFont.Weight.Bold)
    body_font = QFont("Sans Serif", 9)
    small_font = QFont("Sans Serif", 8)
    painter.setPen(Qt.GlobalColor.black)

    def ensure_space(height: float) -> None:
        nonlocal y
        if y + height > writer.height() - 40.0:
            writer.newPage()
            y = 40.0

    def section(title: str) -> None:
        nonlocal y
        ensure_space(34.0)
        painter.setFont(section_font)
        painter.drawText(QRectF(left, y, right - left, 20.0), title)
        y += 24.0
        painter.setPen(Qt.GlobalColor.gray)
        painter.drawLine(int(left), int(y - 8.0), int(right), int(y - 8.0))
        painter.setPen(Qt.GlobalColor.black)

    def row(label: str, value: str) -> None:
        nonlocal y
        painter.setFont(body_font)
        label_width = 150.0
        height = max(
            _wrap(painter, label, label_width),
            _wrap(painter, value, right - left - label_width - 8.0),
        )
        ensure_space(height + 5.0)
        painter.drawText(QRectF(left, y, label_width, height), label)
        painter.drawText(
            QRectF(left + label_width + 8.0, y, right - left - label_width - 8.0, height),
            value,
        )
        y += height + 5.0

    painter.setFont(title_font)
    painter.drawText(
        QRectF(left, y, right - left, 30.0),
        f"{project.name} — {design.name}",
    )
    y += 30.0
    painter.setFont(small_font)
    painter.setPen(Qt.GlobalColor.darkGray)
    painter.drawText(QRectF(left, y, right - left, 18.0), translator.t("construction.pdf_subtitle"))
    painter.setPen(Qt.GlobalColor.black)
    y += 30.0

    antenna_label = getattr(
        design.parameters,
        "template_name",
        design.antenna_type.replace("_", " ").title(),
    )
    row(translator.t("construction.project"), project.name)
    row(translator.t("construction.design"), design.name)
    row(translator.t("construction.antenna"), str(antenna_label))
    row(
        translator.t("construction.frequency"),
        f"{design.parameters.frequency_hz / 1e6:.6f} MHz",
    )
    units_text = (
        "SI (m, MHz, Ω)"
        if display_units is None
        else (
            f"{display_units.system.value.title()} "
            f"{display_units.length_policy.value} "
            f"({'mm/cm/m' if display_units.system.value == 'metric' else 'in/ft'}, "
            "MHz, Ω)"
        )
    )
    row(translator.t("construction.units"), units_text)
    row(translator.t("construction.updated"), project.updated_at.strftime("%Y-%m-%d"))
    y += 8.0

    feed_detail = feed_connection_detail(
        design.parameters,
        design.antenna,
        current_balun=project.current_balun,
        feed_line=project.feed_line,
        balun_loss=project.balun_loss,
    )
    feed_svg = feed_schematic_svg(feed_detail, translator.report).encode("utf-8")

    def draw_figure(
        source_size: QSize,
        image: QImage | None,
        svg: bytes | None,
        max_fraction: float,
    ) -> None:
        nonlocal y
        available_width = right - left
        max_height = writer.height() * max_fraction
        scale = min(
            available_width / max(source_size.width(), 1),
            max_height / max(source_size.height(), 1),
        )
        draw_width = source_size.width() * scale
        draw_height = source_size.height() * scale
        ensure_space(draw_height + 12.0)
        _draw_figure(
            painter,
            QRectF(
                left + (available_width - draw_width) / 2.0,
                y,
                draw_width,
                draw_height,
            ),
            image,
            svg,
        )
        y += draw_height + 12.0

    def draw_figure_row(
        items: list[tuple[str, QSize, QImage | None, bytes | None]],
    ) -> None:
        nonlocal y
        if not items:
            return
        available_width = right - left
        gap = 12.0
        max_width = available_width if len(items) == 1 else (available_width - gap) / len(items)
        max_height = writer.height() * 0.35
        fitted: list[tuple[str, float, float, QImage | None, bytes | None]] = []
        for caption, source_size, image, svg in items:
            scale = min(
                max_width / max(source_size.width(), 1),
                max_height / max(source_size.height(), 1),
            )
            fitted.append(
                (
                    caption,
                    source_size.width() * scale,
                    source_size.height() * scale,
                    image,
                    svg,
                )
            )
        row_height = max(item[2] for item in fitted) + 22.0
        ensure_space(row_height + 12.0)
        x = left
        for caption, draw_width, draw_height, image, svg in fitted:
            _draw_figure(
                painter,
                QRectF(x, y, draw_width, draw_height),
                image,
                svg,
            )
            painter.setFont(small_font)
            painter.setPen(Qt.GlobalColor.darkGray)
            painter.drawText(
                QRectF(x, y + draw_height + 2.0, draw_width, 16.0),
                Qt.AlignmentFlag.AlignCenter,
                caption,
            )
            painter.setPen(Qt.GlobalColor.black)
            x += draw_width + gap
        y += row_height + 12.0

    figure_size = _figure_size(figure_image, figure_svg)
    if figure_size is not None:
        section(translator.t("construction.view"))
        draw_figure(figure_size, figure_image, figure_svg, 0.55)

    secondary_items: list[tuple[str, QSize, QImage | None, bytes | None]] = []
    auxiliary_size = _figure_size(auxiliary_image, auxiliary_svg)
    if auxiliary_size is not None:
        auxiliary_key = (
            "construction.top_layout"
            if auxiliary_kind == "top"
            else "construction.installation_view"
        )
        secondary_items.append(
            (
                translator.t(auxiliary_key),
                auxiliary_size,
                auxiliary_image,
                auxiliary_svg,
            )
        )
    isometric_size = _figure_size(isometric_image, isometric_svg)
    if isometric_size is not None:
        secondary_items.append(
            (
                translator.t("construction.isometric_view"),
                isometric_size,
                isometric_image,
                isometric_svg,
            )
        )
    if secondary_items:
        section(translator.t("construction.additional_views"))
        draw_figure_row(secondary_items)

    section(translator.t("construction.dimensions"))
    for label, value in localize_rows(
        (
            *design_summary_rows(
                design.parameters,
                labeler=translator.report,
                project_network=project.matching_network,
                display_units=display_units,
            ),
            *installation_profile_rows(
                project.active_installation_profile,
                labeler=translator.report,
                display_units=display_units,
            ),
            *feed_matching_rows(
                project.matching_network,
                project.feed_line,
                project.balun_loss,
                labeler=translator.report,
                position=project.matching_network_position,
                current_balun=project.current_balun,
                display_units=display_units,
            ),
            *optimization_summary_rows(design),
            *design_provenance_rows(design, display_units),
            *load_summary_rows(
                design.antenna.loads,
                labeler=translator.report,
                display_units=display_units,
            ),
            *transmission_line_summary_rows(
                design.antenna.transmission_lines,
                labeler=translator.report,
                display_units=display_units,
            ),
        ),
        translator.report,
    ):
        row(label, value)
    if design.antenna.feed_wire is not None:
        feed_wire = design.antenna.feed_wire
        feed_ratio = design.antenna.feed.offset_m / feed_wire.length_m
        feed_z = feed_wire.start.z_m + (feed_wire.end.z_m - feed_wire.start.z_m) * feed_ratio
        row(
            translator.t("construction.feed_height"),
            (
                f"{feed_z:.4f} m"
                if display_units is None
                else display_units.format_length(feed_z, trim=False)
            ),
        )
    y += 12.0

    section(translator.t("construction.feed_connection"))
    feed_size = _figure_size(None, feed_svg)
    if feed_size is not None:
        draw_figure(feed_size, None, feed_svg, 0.30)
    row(translator.t("construction.connection"), translator.report(feed_detail.summary))
    for connection in feed_detail.connections:
        row(
            f"{translator.report(connection.source)} → {translator.report(connection.target)}",
            translator.report(connection.note) if connection.note else "",
        )
    row(
        translator.t("construction.modeled"),
        "; ".join(translator.report(value) for value in feed_detail.modeled) or "—",
    )
    row(
        translator.t("construction.recorded"),
        "; ".join(translator.report(value) for value in feed_detail.recorded) or "—",
    )
    row(
        translator.t("construction.recommended"),
        "; ".join(translator.report(value) for value in feed_detail.recommended) or "—",
    )
    row(
        translator.t("construction.not_modeled"),
        "; ".join(translator.report(value) for value in feed_detail.not_modeled) or "—",
    )
    if feed_detail.match_hardware:
        row(
            translator.t("construction.matching_hardware"),
            translator.report(feed_detail.match_hardware),
        )
    row(
        translator.t("construction.assembly_steps"),
        "\n".join(
            f"{index}. {translator.report(step)}"
            for index, step in enumerate(feed_detail.steps, start=1)
        ),
    )
    row(
        translator.t("construction.limitations"),
        "; ".join(translator.report(item) for item in feed_detail.limitations) or "—",
    )
    y += 12.0

    if project.construction_record is not None:
        section(translator.t("construction.as_built"))
        if project.construction_record.as_built_notes.strip():
            row("", project.construction_record.as_built_notes)
        for label, design_value, actual_value, difference, notes in as_built_rows(
            project.construction_record,
            translator.report,
            display_units,
        ):
            row(label, f"{design_value} → {actual_value} ({difference}) · {notes}")
        y += 12.0

    section(translator.t("construction.bom"))
    cost_entries = {
        entry.key: entry for entry in bom_cost_entries(project, design, translator.report)
    }
    costs = project.bom_costs
    currency = costs.currency if costs is not None else ""
    conductor_rows = conductor_bom_rows(design.antenna)
    conductor_unit = (
        display_units.table_unit(row.total_length_m for row in conductor_rows)
        if display_units is not None
        else "m"
    )
    for row_item in conductor_rows:
        length_text = (
            f"{row_item.total_length_m:.4f} m"
            if display_units is None
            else display_units.format_length(
                row_item.total_length_m,
                unit=conductor_unit,
                trim=False,
            )
        )
        value = translator.t_plural(
            "construction.conductor_row",
            row_item.wire_count,
            length=length_text,
        )
        if costs is not None:
            entry = cost_entries.get(row_item.cost_key)
            unit_cost = convert_unit_cost(
                entry.unit_cost if entry else None,
                "m",
                conductor_unit,
            )
            value += (
                f" · {format_cost(unit_cost, currency)} / {conductor_unit}"
                f" · {format_cost(entry.line_total if entry else None, currency)}"
            )
        row(
            translator.report(
                "{material} Ø{diameter:.3f} mm",
                material=translator.report(row_item.material),
                diameter=row_item.diameter_mm,
            ),
            value,
        )
    for label, value in localize_rows(
        bom_summary_rows(design.antenna, display_units),
        translator.report,
    ):
        row(label, value)
    y += 12.0

    section(translator.t("construction.hardware_bom"))
    for key, label, quantity, unit, note in hardware_bom_display_items(
        project,
        design,
        translator.report,
        display_units,
    ):
        value = f"{quantity} {unit} · {translator.report(note)}"
        if costs is not None:
            entry = cost_entries.get(hardware_cost_key(key))
            unit_cost = convert_unit_cost(
                entry.unit_cost if entry else None,
                entry.unit if entry is not None else "pcs",
                unit,
            )
            value += (
                f" · {format_cost(unit_cost, currency)}"
                f" / {unit}"
                f" · {format_cost(entry.line_total if entry else None, currency)}"
            )
        row(translator.report(label), value)
    if costs is not None:
        row(
            translator.report("BOM total"),
            format_cost(bom_cost_total(tuple(cost_entries.values())), currency),
        )
    y += 12.0

    coil_rows = coil_trap_rows(design, translator.report, display_units)
    if coil_rows:
        section(translator.t("construction.coils_traps"))
        for kind, wire_id, position, inductance, capacitance, resistance, note in coil_rows:
            row(
                f"{kind} · {wire_id} @ {position}",
                f"{inductance} · {capacitance} · {resistance} · {note}",
            )
        y += 12.0

    section(translator.t("construction.checklist"))
    for label, checked in checklist_rows(
        project.construction_record,
        translator.report,
    ):
        row(f"{'[x]' if checked else '[ ]'} {label}", "")
    y += 12.0

    if preflight is not None:
        section(translator.report("Construction pre-flight"))
        if preflight.status is PreflightStatus.ERROR:
            status_text = translator.report("Not ready to build: fix the errors below.")
        elif preflight.status is PreflightStatus.WARNING:
            status_text = translator.report("Ready to build with warnings.")
        else:
            status_text = translator.report("Ready to build.")
        row(translator.report("Status"), status_text)
        if not preflight.findings:
            row(translator.report("No pre-flight issues found."), "")
        for finding in preflight.sorted_findings():
            severity = translator.report(finding.severity.value.title())
            category = translator.report(PREFLIGHT_CATEGORY_LABELS[finding.category])
            message = localize_preflight_message(finding, translator.report)
            where = finding.subject or finding.field or "—"
            row(f"{severity} · {category}", f"{message} ({where})")
        y += 12.0

    evidence_rows = localize_rows(
        design_evidence_rows(design, labeler=translator.report),
        translator.report,
    )
    if evidence_rows:
        section(translator.t("construction.evidence"))
        for label, value in evidence_rows:
            row(label, value)
        y += 12.0

    section(translator.t("construction.wire_schedule"))
    for line in wire_schedule_lines(
        design,
        labeler=translator.report,
        display_units=display_units,
    ):
        row("", line)
    y += 12.0

    section(translator.t("construction.simulation"))
    if result is None:
        row(translator.t("construction.simulation"), translator.t("construction.no_result"))
    else:
        row(translator.t("construction.solver"), result.solver.display_name)
        row(translator.t("construction.fingerprint"), result.model_fingerprint)
        target = design.parameters.frequency_hz
        frequency = min(
            result.frequencies, key=lambda item: abs(item.frequency_hz - target), default=None
        )
        if frequency is not None:
            row(
                translator.t("construction.simulated_frequency"),
                f"{frequency.frequency_hz / 1e6:.6f} MHz",
            )
            row(
                translator.t("construction.impedance"),
                f"{frequency.impedance_ohm.real:.3f} {frequency.impedance_ohm.imag:+.3f}j Ω",
            )
            row(
                translator.t("table.swr"),
                "∞" if math.isinf(frequency.swr) else f"{frequency.swr:.3f}",
            )
            gains = [
                point.gain_total_db
                for item in result.frequencies
                for point in item.far_field
                if point.gain_total_db is not None
            ]
            if gains:
                row(translator.t("construction.max_gain"), f"{max(gains):.2f} dBi")
            if frequency.power_budget is not None:
                row(
                    translator.t("construction.efficiency"),
                    f"{frequency.power_budget.efficiency_percent:.2f} %",
                )
        resonances = find_resonances(
            [item.frequency_hz for item in result.frequencies],
            [item.impedance_ohm for item in result.frequencies],
        )
        row(
            translator.t("construction.resonance"),
            " · ".join(
                f"{point.frequency_hz / 1e6:.3f} MHz (R={point.impedance_ohm.real:.1f} Ω)"
                for point in resonances
            )
            or translator.t("construction.no_resonance"),
        )
    y += 12.0

    section(translator.t("construction.notes"))
    painter.setFont(body_font)
    note = translator.t("construction.pdf_notes")
    height = _wrap(painter, note, right - left)
    ensure_space(height + 10.0)
    painter.drawText(QRectF(left, y, right - left, height), Qt.TextFlag.TextWordWrap, note)
    y += height + 16.0

    painter.setFont(small_font)
    painter.setPen(Qt.GlobalColor.darkGray)
    painter.drawText(
        QRectF(left, writer.height() - 28.0, right - left, 16.0),
        translator.t("construction.pdf_footer"),
    )
    painter.end()
