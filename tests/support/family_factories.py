# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Minimal valid parameter factories for every antenna family.

The family-surface matrix and the exhaustive-dispatch tests use this module as
the single test inventory. If a new type is added to
``AntennaDesignParameters`` without a factory here, the inventory assertion must
fail before any surface test runs.
"""

from __future__ import annotations

from collections.abc import Callable

from antennadesk.domain.antennas.beverage import BeverageParameters
from antennadesk.domain.antennas.biquad import BiquadParameters
from antennadesk.domain.antennas.cobweb import G3TXQ_COBWEB_BANDS, CobwebParameters
from antennadesk.domain.antennas.custom import CustomAntennaParameters
from antennadesk.domain.antennas.design import AntennaDesignParameters
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.discone import DisconeParameters
from antennadesk.domain.antennas.dual_polarization_yagi import (
    DualPolarizationYagiParameters,
)
from antennadesk.domain.antennas.eggbeater import (
    EggbeaterParameters,
    EggbeaterPreset,
    eggbeater_parameters,
)
from antennadesk.domain.antennas.endfed import EndFedParameters
from antennadesk.domain.antennas.fan_dipole import FanDipoleParameters, FanElement
from antennadesk.domain.antennas.feed import FeedPoint
from antennadesk.domain.antennas.flower_pot import FlowerPotParameters
from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters
from antennadesk.domain.antennas.geometry import Point3D
from antennadesk.domain.antennas.hexbeam import HexbeamParameters, published_hexbeam_parameters
from antennadesk.domain.antennas.inverted_l import InvertedLParameters
from antennadesk.domain.antennas.inverted_v import InvertedVParameters
from antennadesk.domain.antennas.j_pole import JPoleParameters
from antennadesk.domain.antennas.loaded_dipole import LoadedDipoleParameters
from antennadesk.domain.antennas.log_periodic import LogPeriodicParameters
from antennadesk.domain.antennas.loop import LoopParameters
from antennadesk.domain.antennas.magnetic_loop import MagneticLoopParameters
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.moxon import MoxonParameters, moxon_20m_wire
from antennadesk.domain.antennas.ocfd import OCFDParameters
from antennadesk.domain.antennas.phased_beam import PhasedBeamParameters, phased_beam_parameters
from antennadesk.domain.antennas.phased_vertical import PhasedVerticalParameters
from antennadesk.domain.antennas.quad_beam import QuadBeamParameters
from antennadesk.domain.antennas.quagi import QuagiParameters, quagi_parameters
from antennadesk.domain.antennas.ringo import RingoParameters
from antennadesk.domain.antennas.scv import ScvKind, ScvParameters
from antennadesk.domain.antennas.stacked_yagi import StackedYagiParameters
from antennadesk.domain.antennas.t2fd import T2FDParameters
from antennadesk.domain.antennas.terminated_loop import (
    TerminatedLoopParameters,
    TerminatedLoopPreset,
    terminated_loop_parameters,
)
from antennadesk.domain.antennas.transmission_line_doublet import (
    DoubletPreset,
    TransmissionLineDoubletParameters,
)
from antennadesk.domain.antennas.trap_dipole import TrapDipoleParameters
from antennadesk.domain.antennas.trap_yagi import TrapYagiParameters
from antennadesk.domain.antennas.trapped_vertical import (
    TrappedVerticalParameters,
    TrappedVerticalPreset,
    trapped_vertical_parameters,
)
from antennadesk.domain.antennas.vertical import VerticalParameters
from antennadesk.domain.antennas.wire import Wire
from antennadesk.domain.antennas.yagi import YagiParameters, nbs_five_element
from antennadesk.domain.antennas.zepp import ZeppParameters

_HF_HZ = 7_100_000.0
_VHF_HZ = 144_000_000.0
_YAGI_HZ = 50_100_000.0


def _dipole() -> DipoleParameters:
    return DipoleParameters(
        frequency_hz=_HF_HZ,
        total_length_m=20.0,
        height_m=8.0,
    )


def _folded_dipole() -> FoldedDipoleParameters:
    return FoldedDipoleParameters(
        frequency_hz=_HF_HZ,
        total_length_m=20.0,
        height_m=8.0,
        spacing_m=0.1,
    )


def _cobweb() -> CobwebParameters:
    return CobwebParameters(bands=G3TXQ_COBWEB_BANDS)


def _log_periodic() -> LogPeriodicParameters:
    return LogPeriodicParameters(
        frequency_low_hz=14_000_000.0,
        frequency_high_hz=30_000_000.0,
        longest_element_length_m=10.0,
        tau=0.9,
        sigma=0.05,
    )


def _loop() -> LoopParameters:
    return LoopParameters(
        frequency_hz=_HF_HZ,
        circumference_m=40.0,
        height_m=8.0,
    )


def _magnetic_loop() -> MagneticLoopParameters:
    return MagneticLoopParameters(
        frequency_hz=_HF_HZ,
        diameter_m=1.0,
    )


def _ocfd() -> OCFDParameters:
    return OCFDParameters(
        frequency_hz=_HF_HZ,
        total_length_m=20.0,
    )


def _vertical() -> VerticalParameters:
    return VerticalParameters(
        frequency_hz=_HF_HZ,
        height_m=5.0,
    )


def _inverted_v() -> InvertedVParameters:
    return InvertedVParameters(
        frequency_hz=_HF_HZ,
        leg_length_m=10.0,
        apex_height_m=12.0,
    )


def _inverted_l() -> InvertedLParameters:
    return InvertedLParameters(
        frequency_hz=_HF_HZ,
        vertical_height_m=5.0,
        horizontal_length_m=10.0,
    )


def _yagi() -> AntennaDesignParameters:
    return nbs_five_element(frequency_hz=_YAGI_HZ, height_m=8.0)


def _stacked_yagi() -> StackedYagiParameters:
    return StackedYagiParameters(
        yagi=_yagi(),
        count=2,
        spacing_m=3.0,
    )


def _dual_polarization_yagi() -> DualPolarizationYagiParameters:
    return DualPolarizationYagiParameters(
        yagi=_yagi(),
        spacing_m=0.1,
    )


def _moxon() -> AntennaDesignParameters:
    return moxon_20m_wire()


def _fan_dipole() -> FanDipoleParameters:
    return FanDipoleParameters(
        frequency_hz=_HF_HZ,
        elements=(
            FanElement(10.0, included_angle_deg=120.0),
            FanElement(7.0, included_angle_deg=90.0),
        ),
        apex_height_m=12.0,
    )


def _endfed() -> EndFedParameters:
    return EndFedParameters(
        frequency_hz=_HF_HZ,
        length_m=20.0,
    )


def _discone() -> DisconeParameters:
    return DisconeParameters(
        frequency_hz=50_000_000.0,
        cone_height_m=1.0,
        cone_radius_m=1.0,
        disc_radius_m=1.2,
    )


def _hexbeam() -> AntennaDesignParameters:
    return published_hexbeam_parameters()


def _j_pole() -> JPoleParameters:
    return JPoleParameters(
        frequency_hz=_VHF_HZ,
        radiator_height_m=1.5,
        stub_length_m=0.5,
        spacing_m=0.05,
    )


def _ringo() -> RingoParameters:
    return RingoParameters(
        frequency_hz=_VHF_HZ,
        radiator_height_m=1.5,
        ring_diameter_m=0.2,
    )


def _flower_pot() -> FlowerPotParameters:
    return FlowerPotParameters(
        frequency_hz=_VHF_HZ,
        top_length_m=0.5,
        bottom_length_m=0.5,
    )


def _scv() -> ScvParameters:
    return ScvParameters(
        frequency_hz=_HF_HZ,
        kind=ScvKind.HALF_SQUARE,
        horizontal_length_m=5.0,
        vertical_height_m=5.0,
    )


def _biquad() -> BiquadParameters:
    return BiquadParameters(
        frequency_hz=_VHF_HZ,
        loop_side_m=0.5,
        reflector_spacing_m=0.1,
    )


def _beverage() -> BeverageParameters:
    return BeverageParameters(
        frequency_hz=_HF_HZ,
        length_m=100.0,
    )


def _loaded_dipole() -> LoadedDipoleParameters:
    return LoadedDipoleParameters(
        frequency_hz=_HF_HZ,
        total_length_m=20.0,
    )


def _phased_vertical() -> PhasedVerticalParameters:
    return PhasedVerticalParameters(
        frequency_hz=_HF_HZ,
        height_m=5.0,
        spacing_m=5.0,
        radial_length_m=5.0,
    )


def _quad_beam() -> QuadBeamParameters:
    return QuadBeamParameters(
        frequency_hz=_VHF_HZ,
        loop_side_m=0.5,
        reflector_spacing_m=0.1,
        height_m=5.0,
    )


def _phased_beam() -> PhasedBeamParameters:
    return phased_beam_parameters()


def _terminated_loop() -> TerminatedLoopParameters:
    return terminated_loop_parameters(TerminatedLoopPreset.K9AY_160M)


def _quagi() -> QuagiParameters:
    return quagi_parameters()


def _trapped_vertical() -> TrappedVerticalParameters:
    return trapped_vertical_parameters(TrappedVerticalPreset.TWO_BAND_40_20)


def _eggbeater() -> EggbeaterParameters:
    return eggbeater_parameters(EggbeaterPreset.EGGBEATER_70CM_M2)


def _t2fd() -> T2FDParameters:
    return T2FDParameters(
        frequency_hz=_HF_HZ,
        highest_frequency_hz=30_000_000.0,
        length_m=20.0,
        spacing_m=0.1,
    )


def _transmission_line_doublet() -> TransmissionLineDoubletParameters:
    return TransmissionLineDoubletParameters(
        frequency_hz=_HF_HZ,
        preset=DoubletPreset.G5RV,
        dipole_total_length_m=30.0,
    )


def _trap_dipole() -> TrapDipoleParameters:
    return TrapDipoleParameters(
        frequency_hz=_HF_HZ,
        high_band_frequency_hz=14_100_000.0,
        inner_length_m=10.0,
        outer_length_m=5.0,
        trap_frequency_hz=14_100_000.0,
        trap_inductance_h=10e-6,
    )


def _trap_yagi() -> TrapYagiParameters:
    return TrapYagiParameters(
        frequency_hz=_HF_HZ,
        high_band_frequency_hz=14_100_000.0,
        driven_length_m=10.0,
        reflector_spacing_m=2.0,
        trap_inset_m=2.0,
        trap_frequency_hz=14_100_000.0,
        trap_inductance_h=10e-6,
        director_spacing_m=1.0,
    )


def _zepp() -> ZeppParameters:
    return ZeppParameters(
        frequency_hz=_HF_HZ,
        radiator_length_m=10.0,
        matching_section_length_m=2.0,
    )


def _custom() -> CustomAntennaParameters:
    return CustomAntennaParameters(
        frequency_hz=_HF_HZ,
        wires=(
            Wire(
                id="wire-1",
                start=Point3D(0.0, 0.0, 8.0),
                end=Point3D(10.0, 0.0, 8.0),
                radius_m=0.001,
                material=COPPER,
            ),
        ),
        feed=FeedPoint("wire-1", 5.0),
    )


PARAMETER_FACTORIES: dict[
    type[AntennaDesignParameters],
    Callable[[], AntennaDesignParameters],
] = {
    DipoleParameters: _dipole,
    FoldedDipoleParameters: _folded_dipole,
    CobwebParameters: _cobweb,
    LogPeriodicParameters: _log_periodic,
    LoopParameters: _loop,
    MagneticLoopParameters: _magnetic_loop,
    OCFDParameters: _ocfd,
    VerticalParameters: _vertical,
    InvertedVParameters: _inverted_v,
    InvertedLParameters: _inverted_l,
    YagiParameters: _yagi,
    StackedYagiParameters: _stacked_yagi,
    DualPolarizationYagiParameters: _dual_polarization_yagi,
    MoxonParameters: _moxon,
    FanDipoleParameters: _fan_dipole,
    EndFedParameters: _endfed,
    DisconeParameters: _discone,
    HexbeamParameters: _hexbeam,
    JPoleParameters: _j_pole,
    RingoParameters: _ringo,
    FlowerPotParameters: _flower_pot,
    ScvParameters: _scv,
    BiquadParameters: _biquad,
    BeverageParameters: _beverage,
    LoadedDipoleParameters: _loaded_dipole,
    PhasedVerticalParameters: _phased_vertical,
    QuadBeamParameters: _quad_beam,
    QuagiParameters: _quagi,
    PhasedBeamParameters: _phased_beam,
    TerminatedLoopParameters: _terminated_loop,
    EggbeaterParameters: _eggbeater,
    TrappedVerticalParameters: _trapped_vertical,
    T2FDParameters: _t2fd,
    TransmissionLineDoubletParameters: _transmission_line_doublet,
    TrapDipoleParameters: _trap_dipole,
    TrapYagiParameters: _trap_yagi,
    ZeppParameters: _zepp,
    CustomAntennaParameters: _custom,
}


UNSUPPORTED_PRIMARY_DIMENSION_TYPES: frozenset[type[AntennaDesignParameters]] = frozenset(
    {
        InvertedLParameters,
        MagneticLoopParameters,
        CobwebParameters,
        YagiParameters,
        StackedYagiParameters,
        DualPolarizationYagiParameters,
        MoxonParameters,
        QuagiParameters,
        PhasedBeamParameters,
        TerminatedLoopParameters,
        EggbeaterParameters,
        TrappedVerticalParameters,
        FanDipoleParameters,
        JPoleParameters,
        RingoParameters,
        CustomAntennaParameters,
    }
)


def build_parameters(parameter_type: type[AntennaDesignParameters]) -> AntennaDesignParameters:
    """Return one minimal valid instance for ``parameter_type``."""

    return PARAMETER_FACTORIES[parameter_type]()
