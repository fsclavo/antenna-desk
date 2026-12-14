# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Coverage and behavior for the bounded reporting builder registry."""

from __future__ import annotations

from typing import get_args

import pytest

from antennadesk.domain.antennas.cobweb import CobwebParameters
from antennadesk.domain.antennas.design import AntennaDesignParameters
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters
from antennadesk.reporting.family_reporting import (
    REPORTING_BUILDERS,
    family_reporting,
)
from antennadesk.reporting.localization import identity_labeler
from support.family_factories import PARAMETER_FACTORIES


def test_registered_reporting_types_are_parameter_types() -> None:
    assert set(REPORTING_BUILDERS) <= set(get_args(AntennaDesignParameters))


def test_shared_path_family_has_no_registered_builder() -> None:
    parameters = PARAMETER_FACTORIES[DipoleParameters]()

    assert family_reporting(parameters) is None


@pytest.mark.parametrize(
    "parameters",
    [
        FoldedDipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            height_m=8.0,
            spacing_m=0.2,
        ),
        CobwebParameters(),
    ],
    ids=("folded", "cobweb"),
)
def test_registered_family_produces_summary_and_construction_section(
    parameters: AntennaDesignParameters,
) -> None:
    reporting = family_reporting(parameters)
    assert reporting is not None
    assert reporting.summary_rows is not None
    assert reporting.construction_section is not None

    rows = reporting.summary_rows(parameters, identity_labeler, None)
    section = reporting.construction_section(
        parameters,
        feed_height_m=8.0,
        display_units=None,
        tr=identity_labeler,
    )

    assert rows
    assert any(label == "Type" for label, _value in rows)
    assert section.feed_rows
    assert section.construction_note
