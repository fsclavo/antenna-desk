# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Coverage and behavior for the bounded reporting builder registry."""

from __future__ import annotations

from typing import get_args

import pytest

from antennadesk.domain.antennas.beverage import BeverageParameters
from antennadesk.domain.antennas.biquad import BiquadParameters
from antennadesk.domain.antennas.cobweb import CobwebParameters
from antennadesk.domain.antennas.design import AntennaDesignParameters
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.fan_dipole import FanDipoleParameters
from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters
from antennadesk.domain.antennas.j_pole import JPoleParameters
from antennadesk.domain.antennas.loaded_dipole import LoadedDipoleParameters
from antennadesk.domain.antennas.ringo import RingoParameters
from antennadesk.domain.antennas.scv import ScvParameters
from antennadesk.domain.antennas.transmission_line_doublet import (
    TransmissionLineDoubletParameters,
)
from antennadesk.domain.antennas.zepp import ZeppParameters
from antennadesk.reporting.family_reporting import (
    REPORTING_BUILDERS,
    family_reporting,
)
from antennadesk.reporting.localization import identity_labeler
from support.family_factories import PARAMETER_FACTORIES

REGISTERED_TYPES = (
    FoldedDipoleParameters,
    CobwebParameters,
    ScvParameters,
    BeverageParameters,
    BiquadParameters,
    RingoParameters,
    JPoleParameters,
    LoadedDipoleParameters,
    FanDipoleParameters,
    TransmissionLineDoubletParameters,
    ZeppParameters,
)


def test_registered_reporting_types_are_parameter_types() -> None:
    assert set(REPORTING_BUILDERS) == set(REGISTERED_TYPES)
    assert set(REPORTING_BUILDERS) <= set(get_args(AntennaDesignParameters))


def test_shared_path_family_has_no_registered_builder() -> None:
    parameters = PARAMETER_FACTORIES[DipoleParameters]()

    assert family_reporting(parameters) is None


@pytest.mark.parametrize(
    "parameter_type",
    REGISTERED_TYPES,
    ids=lambda parameter_type: parameter_type.__name__,
)
def test_registered_family_produces_summary_and_construction_section(
    parameter_type: type[AntennaDesignParameters],
) -> None:
    parameters = PARAMETER_FACTORIES[parameter_type]()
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
