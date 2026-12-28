# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Result, geometry, and NEC-deck export workflows."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import replace
from pathlib import Path
from typing import TYPE_CHECKING

from PySide6.QtWidgets import QApplication

from ..domain.antennas.cobweb import CobwebParameters
from ..domain.projects.project import DesignVariant, Project
from ..domain.simulation.result import SimulationResult
from . import exporters
from .exporters import ExportContext, ExportFailure
from .units import DisplayUnits

if TYPE_CHECKING:
    from .main_window import MainWindow


def _current_export_data(
    window: MainWindow,
) -> tuple[Project, DesignVariant, SimulationResult] | None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return None
    window._ensure_patterns_for_export()
    result = window._simulation_results.get(window._design_id)
    if result is None:
        window._show_error(window._translator.t("error.no_result"))
        return None
    return window._project, window._project.design_by_id(window._design_id), result


def _design_export_context(window: MainWindow) -> ExportContext | None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return None
    return ExportContext(
        parent=window,
        translator=window._translator,
        project=window._project,
        design=window._project.design_by_id(window._design_id),
        display_units=DisplayUnits(window._unit_system, window._length_policy),
        include_3d=window._report_include_3d,
        include_band_3d=window._report_include_band_3d,
    )


def _result_export_context(window: MainWindow) -> ExportContext | None:
    data = window._current_export_data()
    if data is None:
        return None
    project, design, result = data
    return ExportContext(
        parent=window,
        translator=window._translator,
        project=project,
        design=design,
        display_units=DisplayUnits(window._unit_system, window._length_policy),
        result=result,
        band_analysis=(
            window._band_analysis_results.get(window._design_id)
            if window._design_id is not None
            else None
        ),
        include_3d=window._report_include_3d,
        include_band_3d=window._report_include_band_3d,
    )


def _run_export(
    window: MainWindow,
    action: Callable[..., Path | None],
    *args: object,
) -> None:
    try:
        if action(*args) is None:
            return
    except ExportFailure as exc:
        window._show_error(
            window._translator.t(exc.message_key, message=exc.detail),
        )
        return
    except Exception as exc:
        window._show_error(window._translator.t("error.export", message=str(exc)))
        return
    window._last_status_key = "status.exported"
    window._update_status_text()


def export_csv(window: MainWindow) -> None:
    context = window._result_export_context()
    if context is not None:
        window._run_export(exporters.export_frequency_csv, context)


def export_touchstone(window: MainWindow) -> None:
    context = window._result_export_context()
    if context is not None:
        window._run_export(exporters.export_touchstone, context)


def export_sources_csv(window: MainWindow) -> None:
    context = window._result_export_context()
    if context is not None:
        window._run_export(exporters.export_sources_csv, context)


def export_pattern_csv(window: MainWindow) -> None:
    context = window._result_export_context()
    if context is not None:
        window._run_export(exporters.export_pattern_csv, context)


def export_pattern_png(window: MainWindow) -> None:
    context = window._result_export_context()
    if context is not None:
        window._run_export(exporters.export_pattern_png, context, window._results)


def export_html_report(window: MainWindow) -> None:
    context = window._result_export_context()
    if context is not None:
        window._run_export(exporters.export_html_report, context)


def export_pdf_report(window: MainWindow) -> None:
    context = window._result_export_context()
    if context is not None:
        window._run_export(exporters.export_pdf_report, context)


def export_wire_schedule_csv(window: MainWindow) -> None:
    context = window._design_export_context()
    if context is not None:
        window._run_export(exporters.export_wire_schedule_csv, context)


def export_bom_csv(window: MainWindow) -> None:
    context = window._design_export_context()
    if context is not None:
        window._run_export(exporters.export_bom_csv, context)


def export_geometry_png(window: MainWindow) -> None:
    context = window._design_export_context()
    if context is not None:
        window._run_export(exporters.export_geometry_png, context, window._geometry)


def export_geometry_svg(window: MainWindow) -> None:
    context = window._design_export_context()
    if context is not None:
        window._run_export(exporters.export_geometry_svg, context, window._geometry)


def export_geometry_pdf(window: MainWindow) -> None:
    context = window._design_export_context()
    if context is not None:
        window._run_export(exporters.export_geometry_pdf, context, window._geometry)


def export_geometry_dxf(window: MainWindow) -> None:
    context = window._design_export_context()
    if context is not None:
        window._run_export(exporters.export_geometry_dxf, context, window._geometry)


def export_nec_deck(window: MainWindow) -> None:
    data = window._current_nec_deck()
    if data is None:
        return
    project, design, text = data
    context = ExportContext(
        parent=window,
        translator=window._translator,
        project=project,
        design=design,
        display_units=DisplayUnits(window._unit_system, window._length_policy),
    )
    window._run_export(exporters.save_nec_deck, context, text)


def _current_nec_deck(
    window: MainWindow,
) -> tuple[Project, DesignVariant, str] | None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return None
    try:
        project = window._apply_fields() if window._form_dirty else window._project
        design = project.design_by_id(window._design_id)
        spec = window._apply_sweep_override(design, window._base_simulation_spec(design))
        spec = window._with_project_chain(design.parameters, spec)
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return None
    solver_metadata = None
    if window._solver is not None:
        try:
            solver_metadata = window._solver.version()
        except Exception:
            solver_metadata = None
    if window._nec_deck_exporter is None:
        window._show_error(
            window._translator.t(
                "error.export",
                message="NEC deck export is not configured",
            )
        )
        return None
    return (
        project,
        design,
        window._nec_deck_exporter(
            project,
            replace(design, antenna=window._simulation_model(design))
            if isinstance(design.parameters, CobwebParameters)
            else design,
            spec,
            solver_metadata,
        ),
    )


def copy_nec_deck(window: MainWindow) -> None:
    data = window._current_nec_deck()
    if data is None:
        return
    _project, _design, text = data
    QApplication.clipboard().setText(text)
    window._last_status_key = "status.copied"
    window._update_status_text()
