# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Printable construction sheet for a design."""

from __future__ import annotations

from pathlib import Path

from ..domain.design.preflight import PreflightReport
from ..domain.projects.project import DesignVariant, Project
from ..domain.simulation.result import SimulationResult
from ..presentation.units import DisplayUnits
from .construction_sheet_sections import (
    build_construction_sheet_context,
    render_construction_document,
)
from .localization import Labeler, identity_labeler


def render_construction_sheet(
    project: Project,
    design: DesignVariant,
    result: SimulationResult | None,
    *,
    figure_png_data_uri: str | None = None,
    auxiliary_png_data_uri: str | None = None,
    isometric_png_data_uri: str | None = None,
    auxiliary_kind: str | None = None,
    labeler: Labeler | None = None,
    language: str = "en",
    preflight: PreflightReport | None = None,
    display_units: DisplayUnits | None = None,
) -> str:
    """Render one construction sheet and localize its structural labels."""

    context = build_construction_sheet_context(
        project,
        design,
        result,
        tr=labeler or identity_labeler,
        figure_png_data_uri=figure_png_data_uri,
        auxiliary_png_data_uri=auxiliary_png_data_uri,
        isometric_png_data_uri=isometric_png_data_uri,
        auxiliary_kind=auxiliary_kind,
        language=language,
        preflight=preflight,
        display_units=display_units,
    )
    return render_construction_document(context)


def write_construction_sheet(
    project: Project,
    design: DesignVariant,
    result: SimulationResult | None,
    path: Path,
    *,
    figure_png_data_uri: str | None = None,
    auxiliary_png_data_uri: str | None = None,
    isometric_png_data_uri: str | None = None,
    auxiliary_kind: str | None = None,
    labeler: Labeler | None = None,
    language: str = "en",
    preflight: PreflightReport | None = None,
    display_units: DisplayUnits | None = None,
) -> None:
    path.write_text(
        render_construction_sheet(
            project,
            design,
            result,
            figure_png_data_uri=figure_png_data_uri,
            auxiliary_png_data_uri=auxiliary_png_data_uri,
            isometric_png_data_uri=isometric_png_data_uri,
            auxiliary_kind=auxiliary_kind,
            labeler=labeler,
            language=language,
            preflight=preflight,
            display_units=display_units,
        ),
        encoding="utf-8",
        newline="\n",
    )
