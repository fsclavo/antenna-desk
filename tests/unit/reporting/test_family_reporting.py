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
from antennadesk.domain.antennas.discone import DisconeParameters
from antennadesk.domain.antennas.fan_dipole import FanDipoleParameters
from antennadesk.domain.antennas.flower_pot import FlowerPotParameters
from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters
from antennadesk.domain.antennas.hexbeam import HexbeamParameters
from antennadesk.domain.antennas.inverted_l import InvertedLParameters
from antennadesk.domain.antennas.inverted_v import InvertedVParameters
from antennadesk.domain.antennas.j_pole import JPoleParameters
from antennadesk.domain.antennas.loaded_dipole import LoadedDipoleParameters
from antennadesk.domain.antennas.log_periodic import LogPeriodicParameters
from antennadesk.domain.antennas.loop import LoopParameters
from antennadesk.domain.antennas.magnetic_loop import MagneticLoopParameters
from antennadesk.domain.antennas.moxon import MoxonParameters
from antennadesk.domain.antennas.ocfd import OCFDParameters
from antennadesk.domain.antennas.phased_vertical import PhasedVerticalParameters
from antennadesk.domain.antennas.quad_beam import QuadBeamParameters
from antennadesk.domain.antennas.quagi import QuagiParameters
from antennadesk.domain.antennas.ringo import RingoParameters
from antennadesk.domain.antennas.scv import ScvParameters
from antennadesk.domain.antennas.t2fd import T2FDParameters
from antennadesk.domain.antennas.transmission_line_doublet import (
    TransmissionLineDoubletParameters,
)
from antennadesk.domain.antennas.trap_dipole import TrapDipoleParameters
from antennadesk.domain.antennas.trap_yagi import TrapYagiParameters
from antennadesk.domain.antennas.vertical import VerticalParameters
from antennadesk.domain.antennas.yagi import YagiParameters
from antennadesk.domain.antennas.zepp import ZeppParameters
from antennadesk.reporting.family_reporting import (
    REPORTING_BUILDERS,
    family_reporting,
)
from antennadesk.reporting.localization import identity_labeler
from support.family_factories import PARAMETER_FACTORIES

REGISTERED_TYPES = (
    DipoleParameters,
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
    VerticalParameters,
    InvertedLParameters,
    InvertedVParameters,
    FlowerPotParameters,
    TrapDipoleParameters,
    T2FDParameters,
    OCFDParameters,
    MagneticLoopParameters,
    LoopParameters,
    HexbeamParameters,
    TrapYagiParameters,
    QuadBeamParameters,
    QuagiParameters,
    MoxonParameters,
    DisconeParameters,
    LogPeriodicParameters,
    PhasedVerticalParameters,
)


def test_registered_reporting_types_are_parameter_types() -> None:
    assert set(REPORTING_BUILDERS) == set(REGISTERED_TYPES)
    assert set(REPORTING_BUILDERS) <= set(get_args(AntennaDesignParameters))


def test_shared_path_family_has_no_registered_builder() -> None:
    parameters = PARAMETER_FACTORIES[YagiParameters]()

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
