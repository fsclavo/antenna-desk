# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Union-derived reporting matrix for every antenna parameter type."""

from __future__ import annotations

from typing import get_args

from antennadesk.application.use_cases.create_dipole_project import (
    CreateDipoleProject,
    CreateDipoleProjectCommand,
)
from antennadesk.domain.antennas.design import AntennaDesignParameters, primary_dimension_m
from antennadesk.reporting.construction_sheet import render_construction_sheet
from antennadesk.reporting.design_summary import design_summary_rows
from support.family_factories import (
    PARAMETER_FACTORIES,
    UNSUPPORTED_PRIMARY_DIMENSION_TYPES,
)

PARAMETER_TYPES = get_args(AntennaDesignParameters)


def _primary_dimension_candidates(dimension_m: float) -> tuple[str, ...]:
    return tuple(f"{dimension_m:.{decimals}f}" for decimals in (4, 3, 2, 1))


def test_every_parameter_type_produces_summary_and_construction_rows() -> None:
    for parameter_type in PARAMETER_TYPES:
        parameters = PARAMETER_FACTORIES[parameter_type]()
        label = parameter_type.__name__
        project = CreateDipoleProject().execute(
            CreateDipoleProjectCommand(
                project_name=f"{label} project",
                variant_name=label,
                parameters=parameters,
            )
        )
        design = project.designs[0]

        rows = dict(design_summary_rows(parameters))
        sheet = render_construction_sheet(project, design, None)

        assert rows, f"{label}: empty design summary"
        assert rows.get("Frequency"), f"{label}: missing frequency row"
        assert rows.get("Type"), f"{label}: missing type row"
        assert sheet, f"{label}: empty construction sheet"
        assert "Type" in sheet, f"{label}: construction sheet has no type row"

        if parameter_type in UNSUPPORTED_PRIMARY_DIMENSION_TYPES:
            continue
        dimension_m = primary_dimension_m(parameters)
        candidates = _primary_dimension_candidates(dimension_m)
        assert any(
            any(candidate in value for candidate in candidates) for value in rows.values()
        ), f"{label}: primary dimension {dimension_m:g} is absent from the summary"
