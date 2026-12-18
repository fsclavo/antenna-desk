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
from antennadesk.reporting.wire_schedule import wire_schedule_rows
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


def test_gamma_yagi_variant_has_summary_sheet_and_wire_schedule_rows() -> None:
    from antennadesk.domain.antennas.yagi import (
        YagiElement,
        YagiMatchType,
        YagiParameters,
    )

    parameters = YagiParameters(
        frequency_hz=14_100_000.0,
        elements=(
            YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
            YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
        ),
        height_m=10.0,
        match_type=YagiMatchType.GAMMA,
        match_length_m=0.2,
        match_spacing_m=0.1,
        match_rod_diameter_m=0.01,
        match_capacitance_f=50e-12,
    )
    project = CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="Gamma Yagi project",
            variant_name="Gamma Yagi",
            parameters=parameters,
        )
    )
    design = project.designs[0]

    rows = dict(design_summary_rows(parameters))
    sheet = render_construction_sheet(project, design, None)
    wire_ids = {row.wire_id for row in wire_schedule_rows(design.antenna)}

    assert rows["Feed match"] == "gamma"
    assert rows["Gamma rod length"] == "0.2000 m"
    assert rows["Gamma spacing"] == "0.1000 m"
    assert rows["Gamma rod diameter"] == "0.0100 m"
    assert rows["Gamma capacitance"] == "50.000 pF"
    assert "MoMWire-only" in rows["Solver limitation"]
    assert rows["Reference status"] == "experimental / no measured reference"
    for text in (
        "Gamma rod length",
        "Gamma spacing",
        "Gamma rod diameter",
        "Gamma capacitance",
        "Feed topology",
        "Solver limitation",
        "experimental / no measured reference",
    ):
        assert text in sheet
    assert {
        "gamma-rod",
        "gamma-connector-center",
        "gamma-connector-far",
        "element-2-gamma-inner",
        "element-2-gamma-outer",
    } <= wire_ids
