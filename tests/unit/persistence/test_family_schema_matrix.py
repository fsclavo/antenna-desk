# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Union-derived schema round-trip matrix for every antenna parameter type.

See ADR-0068 for the family-surface completeness policy.
"""

from __future__ import annotations

from typing import get_args

import pytest

from antennadesk.application.use_cases.create_dipole_project import (
    CreateDipoleProject,
    CreateDipoleProjectCommand,
)
from antennadesk.domain.antennas.design import AntennaDesignParameters, antenna_type_for
from antennadesk.persistence.schema import document_from_project, project_from_document
from support.family_factories import PARAMETER_FACTORIES

PARAMETER_TYPES = get_args(AntennaDesignParameters)


@pytest.mark.parametrize(
    "parameter_type",
    PARAMETER_TYPES,
    ids=lambda parameter_type: parameter_type.__name__,
)
def test_every_parameter_type_round_trips_through_the_schema(
    parameter_type: type[AntennaDesignParameters],
) -> None:
    label = parameter_type.__name__
    parameters = PARAMETER_FACTORIES[parameter_type]()
    project = CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name=f"{label} project",
            variant_name=label,
            parameters=parameters,
        )
    )

    document = document_from_project(project)
    restored = project_from_document(document)

    payload = document.project.designs[0]
    restored_design = restored.designs[0]

    assert payload.antenna_type == antenna_type_for(parameters), (
        f"{label}: payload antenna_type changed"
    )
    assert type(restored_design.parameters) is parameter_type, (
        f"{label}: schema changed the parameter class"
    )
    assert restored_design.parameters == parameters, f"{label}: schema round-trip changed values"
    assert restored_design.antenna_type == antenna_type_for(parameters), (
        f"{label}: restored antenna_type changed"
    )
    assert restored_design.antenna == project.designs[0].antenna, (
        f"{label}: schema round-trip changed the canonical geometry"
    )
