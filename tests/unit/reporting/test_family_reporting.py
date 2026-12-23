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
from antennadesk.domain.antennas.eggbeater import EggbeaterParameters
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
from antennadesk.domain.antennas.phased_beam import (
    PhasedBeamParameters,
    PhasedBeamPreset,
)
from antennadesk.domain.antennas.phased_vertical import PhasedVerticalParameters
from antennadesk.domain.antennas.quad_beam import QuadBeamParameters
from antennadesk.domain.antennas.quagi import QuagiParameters
from antennadesk.domain.antennas.ringo import RingoParameters
from antennadesk.domain.antennas.scv import ScvParameters
from antennadesk.domain.antennas.t2fd import T2FDParameters
from antennadesk.domain.antennas.terminated_loop import TerminatedLoopParameters
from antennadesk.domain.antennas.transmission_line_doublet import (
    TransmissionLineDoubletParameters,
)
from antennadesk.domain.antennas.trap_dipole import TrapDipoleParameters
from antennadesk.domain.antennas.trap_yagi import TrapYagiParameters
from antennadesk.domain.antennas.trapped_vertical import TrappedVerticalParameters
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
    PhasedBeamParameters,
    MoxonParameters,
    DisconeParameters,
    LogPeriodicParameters,
    PhasedVerticalParameters,
    TerminatedLoopParameters,
    EggbeaterParameters,
    TrappedVerticalParameters,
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


def test_phased_beam_reporting_distinguishes_zl_special_and_hb9cv() -> None:
    from antennadesk.domain.antennas.phased_beam import phased_beam_parameters

    zl = phased_beam_parameters()
    zl_reporting = family_reporting(zl)
    assert zl_reporting is not None
    assert zl_reporting.summary_rows is not None
    zl_rows = dict(zl_reporting.summary_rows(zl, identity_labeler, None))
    assert zl_rows["Type"] == "ZL Special"
    assert "35.0 Ω" in zl_rows["Phase line"]
    assert "not in solver model" in zl_rows["Reference matching section"]

    hb = phased_beam_parameters(PhasedBeamPreset.HB9CV_10M)
    hb_reporting = family_reporting(hb)
    assert hb_reporting is not None
    assert hb_reporting.construction_section is not None
    hb_rows = dict(hb_reporting.summary_rows(hb, identity_labeler, None))
    assert hb_rows["Type"] == "HB9CV"
    assert hb_rows["Feed limitation"] == "Gamma/Tee/capacitor match is not modeled"
    section = hb_reporting.construction_section(
        hb,
        feed_height_m=10.0,
        display_units=None,
        tr=identity_labeler,
    )
    assert "gamma/Tee" in section.construction_note
    assert "not modeled" in section.construction_note


def test_terminated_loop_reporting_distinguishes_k9ay_flag_and_pennant() -> None:
    from antennadesk.domain.antennas.terminated_loop import (
        TerminatedLoopPreset,
        terminated_loop_parameters,
    )

    k9ay = terminated_loop_parameters(TerminatedLoopPreset.K9AY_160M)
    reporting = family_reporting(k9ay)
    assert reporting is not None
    assert reporting.summary_rows is not None
    rows = dict(reporting.summary_rows(k9ay, identity_labeler, None))
    assert rows["Type"] == "K9AY"
    assert "390 Ω" in rows["Termination"]
    assert "9:1" in rows["Feed transformer"]
    assert "Ground lead" in rows

    for preset, template in (
        (TerminatedLoopPreset.FLAG_160M, "Flag"),
        (TerminatedLoopPreset.PENNANT_160M, "Pennant"),
    ):
        parameters = terminated_loop_parameters(preset)
        rows = dict(family_reporting(parameters).summary_rows(parameters, identity_labeler, None))
        assert rows["Type"] == template
        assert "900 Ω" in rows["Termination"]
        assert "16:1" in rows["Feed transformer"]
        assert "Ground lead" not in rows


def test_terminated_loop_reporting_handles_reactive_termination_and_sections() -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.terminated_loop import (
        TerminatedLoopPreset,
        terminated_loop_parameters,
    )

    k9ay = terminated_loop_parameters(TerminatedLoopPreset.K9AY_160M)
    inductive = replace(k9ay, termination_reactance_ohm=12.0)
    capacitive = replace(k9ay, termination_reactance_ohm=-12.0)
    inductive_rows = dict(
        family_reporting(inductive).summary_rows(inductive, identity_labeler, None)
    )
    capacitive_rows = dict(
        family_reporting(capacitive).summary_rows(capacitive, identity_labeler, None)
    )
    assert "+ j12 Ω (inductive)" in inductive_rows["Termination"]
    assert "- j12 Ω (capacitive)" in capacitive_rows["Termination"]

    for preset, expected_note in (
        (TerminatedLoopPreset.K9AY_160M, "K9AY quasi-delta loop"),
        (TerminatedLoopPreset.FLAG_160M, "Flag rectangular loop"),
        (TerminatedLoopPreset.PENNANT_160M, "Pennant triangular loop"),
    ):
        parameters = terminated_loop_parameters(preset)
        reporting = family_reporting(parameters)
        assert reporting is not None
        assert reporting.construction_section is not None
        section = reporting.construction_section(
            parameters,
            feed_height_m=parameters.feed_height_m,
            display_units=None,
            tr=identity_labeler,
        )
        assert expected_note in section.construction_note
        assert "Feed height above ground" in section.feed_rows
        assert "Termination" in section.feed_rows
        if parameters.is_k9ay:
            assert "Side support height" in section.feed_rows
            assert "Ground lead" in section.feed_rows
        else:
            assert "Side support height" not in section.feed_rows
            assert "Ground lead" not in section.feed_rows


def test_eggbeater_reporting_lists_variants_reflector_and_limitations() -> None:
    from antennadesk.domain.antennas.eggbeater import (
        EggbeaterPreset,
        eggbeater_parameters,
    )

    for preset, expected_type in (
        (EggbeaterPreset.EGGBEATER_70CM_M2, "Eggbeater"),
        (EggbeaterPreset.TURNSTILE_6M_CEBIK, "Turnstile"),
    ):
        parameters = eggbeater_parameters(preset)
        reporting = family_reporting(parameters)
        assert reporting is not None
        assert reporting.summary_rows is not None
        assert reporting.construction_section is not None
        rows = dict(reporting.summary_rows(parameters, identity_labeler, None))
        assert rows["Type"] == "Eggbeater / Turnstile"
        assert rows["Variant"] == expected_type
        assert "Frequency" in rows
        assert "Limitations" in rows
        section = reporting.construction_section(
            parameters,
            feed_height_m=parameters.height_m,
            display_units=None,
            tr=identity_labeler,
        )
        assert "Variant" in section.feed_rows
        assert "Feed" in section.feed_rows
        assert section.construction_note
        if parameters.is_eggbeater:
            assert "Reflector radials" in section.feed_rows
            assert "Loop wire length" in section.feed_rows
        else:
            assert "Phase line" in section.feed_rows
            assert "Dipole length" in section.feed_rows


def test_trapped_vertical_reporting_lists_traps_radials_and_limitations() -> None:
    from antennadesk.domain.antennas.trapped_vertical import (
        TrappedVerticalPreset,
        trapped_vertical_parameters,
    )

    for preset, height_text in (
        (TrappedVerticalPreset.TWO_BAND_40_20, "7.1000 m"),
        (TrappedVerticalPreset.FOUR_BAND_40_20_15_10, "8.3000 m"),
    ):
        parameters = trapped_vertical_parameters(preset)
        reporting = family_reporting(parameters)
        assert reporting is not None
        assert reporting.summary_rows is not None
        assert reporting.construction_section is not None
        rows = dict(reporting.summary_rows(parameters, identity_labeler, None))
        assert rows["Type"] == "Trapped vertical"
        assert rows["Radiator height"] == height_text
        assert "Trap 1" in rows
        assert "Radial group 1" in rows
        assert "direct 50 Ω base feed" in rows["Feed"]
        assert "ideal parallel LC traps" in rows["Limitations"]
        section = reporting.construction_section(
            parameters,
            feed_height_m=parameters.base_height_m,
            display_units=None,
            tr=identity_labeler,
        )
        assert "Trap 1" in section.feed_rows
        assert "Radial group 1" in section.feed_rows
        assert "ideal parallel LC" in section.construction_note
        assert "4B-W3DZZ" in section.construction_note
