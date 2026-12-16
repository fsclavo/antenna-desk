# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Map canonical design parameters to catalog and label identifiers."""

from __future__ import annotations

from ..domain.antennas.beverage import BeverageParameters
from ..domain.antennas.biquad import BiquadKind, BiquadParameters
from ..domain.antennas.cobweb import CobwebParameters
from ..domain.antennas.custom import CustomAntennaParameters
from ..domain.antennas.design import AntennaDesignParameters
from ..domain.antennas.dipole import DipoleOrientation, DipoleParameters
from ..domain.antennas.discone import DisconeParameters
from ..domain.antennas.dual_polarization_yagi import DualPolarizationYagiParameters
from ..domain.antennas.eggbeater import EggbeaterParameters
from ..domain.antennas.endfed import EndFedParameters, EndFedPreset
from ..domain.antennas.fan_dipole import FanDipoleParameters
from ..domain.antennas.flower_pot import FlowerPotParameters
from ..domain.antennas.folded_dipole import FoldedDipoleParameters
from ..domain.antennas.hexbeam import HexbeamParameters
from ..domain.antennas.inverted_l import InvertedLParameters
from ..domain.antennas.inverted_v import InvertedVParameters
from ..domain.antennas.j_pole import JPoleParameters
from ..domain.antennas.loaded_dipole import LoadedDipoleParameters
from ..domain.antennas.log_periodic import LogPeriodicParameters
from ..domain.antennas.loop import LoopParameters
from ..domain.antennas.magnetic_loop import MagneticLoopParameters
from ..domain.antennas.moxon import MoxonParameters
from ..domain.antennas.ocfd import OCFDParameters
from ..domain.antennas.phased_beam import PhasedBeamParameters
from ..domain.antennas.phased_vertical import PhasedVerticalParameters
from ..domain.antennas.quad_beam import QuadBeamParameters
from ..domain.antennas.quagi import QuagiParameters
from ..domain.antennas.ringo import RingoParameters
from ..domain.antennas.scv import ScvKind, ScvParameters
from ..domain.antennas.stacked_yagi import StackedYagiParameters
from ..domain.antennas.t2fd import T2FDParameters
from ..domain.antennas.terminated_loop import TerminatedLoopParameters
from ..domain.antennas.transmission_line_doublet import (
    TransmissionLineDoubletParameters,
)
from ..domain.antennas.trap_dipole import TrapDipoleParameters
from ..domain.antennas.trap_yagi import TrapYagiParameters
from ..domain.antennas.trapped_vertical import TrappedVerticalParameters
from ..domain.antennas.vertical import VerticalParameters
from ..domain.antennas.yagi import YagiParameters
from ..domain.antennas.zepp import ZeppParameters
from .dialogs.antenna_catalog_dialog import (
    CATALOG_TYPE_BEVERAGE,
    CATALOG_TYPE_BIQUAD,
    CATALOG_TYPE_BOBTAIL_CURTAIN,
    CATALOG_TYPE_COBWEB,
    CATALOG_TYPE_CUSTOM,
    CATALOG_TYPE_DELTA_LOOP,
    CATALOG_TYPE_DISCONE,
    CATALOG_TYPE_DOUBLE_BIQUAD,
    CATALOG_TYPE_DOUBLET,
    CATALOG_TYPE_DUAL_POLARIZATION_YAGI,
    CATALOG_TYPE_EGGBEATER,
    CATALOG_TYPE_ENDFED,
    CATALOG_TYPE_FAN_DIPOLE,
    CATALOG_TYPE_FLOWER_POT,
    CATALOG_TYPE_FOLDED_DIPOLE,
    CATALOG_TYPE_FOLDED_DIPOLE_VERTICAL,
    CATALOG_TYPE_G5RV,
    CATALOG_TYPE_HALF_SQUARE,
    CATALOG_TYPE_HB9CV,
    CATALOG_TYPE_HEXBEAM,
    CATALOG_TYPE_INVERTED_L,
    CATALOG_TYPE_INVERTED_V,
    CATALOG_TYPE_J_POLE,
    CATALOG_TYPE_LOADED_DIPOLE,
    CATALOG_TYPE_LOADED_VERTICAL,
    CATALOG_TYPE_LOG_PERIODIC,
    CATALOG_TYPE_LOOP,
    CATALOG_TYPE_MAGNETIC_LOOP,
    CATALOG_TYPE_MOXON,
    CATALOG_TYPE_OCFD,
    CATALOG_TYPE_PHASED_VERTICAL,
    CATALOG_TYPE_QUAD_BEAM,
    CATALOG_TYPE_QUAD_LOOP,
    CATALOG_TYPE_QUAGI,
    CATALOG_TYPE_RANDOM_WIRE,
    CATALOG_TYPE_RINGO,
    CATALOG_TYPE_SHORTENED_ENDFED_40_10,
    CATALOG_TYPE_SHORTENED_ENDFED_80_10,
    CATALOG_TYPE_SLIM_JIM,
    CATALOG_TYPE_SLOPER,
    CATALOG_TYPE_STACKED_YAGI,
    CATALOG_TYPE_T2FD,
    CATALOG_TYPE_TRAP_DIPOLE,
    CATALOG_TYPE_TRAP_YAGI,
    CATALOG_TYPE_TRAPPED_VERTICAL,
    CATALOG_TYPE_VERTICAL,
    CATALOG_TYPE_WIRE_DIPOLE,
    CATALOG_TYPE_YAGI,
    CATALOG_TYPE_ZEPP,
    CATALOG_TYPE_ZL_SPECIAL,
    CATALOG_TYPE_ZS6BKW,
)

_KNOWN_CUSTOM_GENERATORS = frozenset(
    {
        CATALOG_TYPE_DOUBLET,
        CATALOG_TYPE_ENDFED,
        CATALOG_TYPE_FAN_DIPOLE,
        CATALOG_TYPE_FLOWER_POT,
        CATALOG_TYPE_G5RV,
        CATALOG_TYPE_INVERTED_V,
        CATALOG_TYPE_J_POLE,
        CATALOG_TYPE_MAGNETIC_LOOP,
        CATALOG_TYPE_MOXON,
        CATALOG_TYPE_OCFD,
        CATALOG_TYPE_RINGO,
        CATALOG_TYPE_FLOWER_POT,
        CATALOG_TYPE_HALF_SQUARE,
        CATALOG_TYPE_HEXBEAM,
        CATALOG_TYPE_BOBTAIL_CURTAIN,
        CATALOG_TYPE_BIQUAD,
        CATALOG_TYPE_DOUBLE_BIQUAD,
        CATALOG_TYPE_DISCONE,
        CATALOG_TYPE_BEVERAGE,
        CATALOG_TYPE_LOADED_DIPOLE,
        CATALOG_TYPE_PHASED_VERTICAL,
        CATALOG_TYPE_QUAD_BEAM,
        CATALOG_TYPE_SLIM_JIM,
        CATALOG_TYPE_T2FD,
        CATALOG_TYPE_TRAP_DIPOLE,
        CATALOG_TYPE_TRAP_YAGI,
        CATALOG_TYPE_VERTICAL,
        CATALOG_TYPE_YAGI,
        CATALOG_TYPE_ZEPP,
        CATALOG_TYPE_ZS6BKW,
    }
)

_LABEL_KEYS = {
    CATALOG_TYPE_WIRE_DIPOLE: "antenna_type.wire_dipole",
    CATALOG_TYPE_FOLDED_DIPOLE: "antenna_type.folded_dipole",
    CATALOG_TYPE_FOLDED_DIPOLE_VERTICAL: "catalog.folded_dipole_vertical",
    CATALOG_TYPE_COBWEB: "catalog.cobweb",
    CATALOG_TYPE_LOOP: "antenna_type.loop",
}


def catalog_key_for(parameters: AntennaDesignParameters) -> str:
    """Return the catalog entry that best matches the current template."""

    if isinstance(parameters, DipoleParameters):
        return CATALOG_TYPE_WIRE_DIPOLE
    if isinstance(parameters, FoldedDipoleParameters):
        return (
            CATALOG_TYPE_FOLDED_DIPOLE_VERTICAL
            if parameters.orientation is DipoleOrientation.VERTICAL
            else CATALOG_TYPE_FOLDED_DIPOLE
        )
    if isinstance(parameters, CobwebParameters):
        return CATALOG_TYPE_COBWEB
    if isinstance(parameters, LoopParameters):
        return {
            3: CATALOG_TYPE_DELTA_LOOP,
            4: CATALOG_TYPE_QUAD_LOOP,
        }.get(parameters.sides, CATALOG_TYPE_LOOP)
    if isinstance(parameters, MagneticLoopParameters):
        return CATALOG_TYPE_MAGNETIC_LOOP
    if isinstance(parameters, OCFDParameters):
        return CATALOG_TYPE_OCFD
    if isinstance(parameters, VerticalParameters):
        return (
            CATALOG_TYPE_LOADED_VERTICAL
            if parameters.loading_coil_enabled
            else CATALOG_TYPE_VERTICAL
        )
    if isinstance(parameters, InvertedVParameters):
        return CATALOG_TYPE_INVERTED_V
    if isinstance(parameters, InvertedLParameters):
        return CATALOG_TYPE_INVERTED_L
    if isinstance(parameters, YagiParameters):
        return CATALOG_TYPE_YAGI
    if isinstance(parameters, StackedYagiParameters):
        return CATALOG_TYPE_STACKED_YAGI
    if isinstance(parameters, DualPolarizationYagiParameters):
        return CATALOG_TYPE_DUAL_POLARIZATION_YAGI
    if isinstance(parameters, MoxonParameters):
        return CATALOG_TYPE_MOXON
    if isinstance(parameters, LogPeriodicParameters):
        return CATALOG_TYPE_LOG_PERIODIC
    if isinstance(parameters, FanDipoleParameters):
        return CATALOG_TYPE_FAN_DIPOLE
    if isinstance(parameters, TrapDipoleParameters):
        return CATALOG_TYPE_TRAP_DIPOLE
    if isinstance(parameters, TrapYagiParameters):
        return CATALOG_TYPE_TRAP_YAGI
    if isinstance(parameters, T2FDParameters):
        return CATALOG_TYPE_T2FD
    if isinstance(parameters, EndFedParameters):
        return {
            EndFedPreset.STANDARD: CATALOG_TYPE_ENDFED,
            EndFedPreset.SLOPER: CATALOG_TYPE_SLOPER,
            EndFedPreset.RANDOM_WIRE: CATALOG_TYPE_RANDOM_WIRE,
            EndFedPreset.SHORTENED_80_10: CATALOG_TYPE_SHORTENED_ENDFED_80_10,
            EndFedPreset.SHORTENED_40_10: CATALOG_TYPE_SHORTENED_ENDFED_40_10,
        }[parameters.preset]
    if isinstance(parameters, JPoleParameters):
        return CATALOG_TYPE_SLIM_JIM if parameters.folded else CATALOG_TYPE_J_POLE
    if isinstance(parameters, RingoParameters):
        return CATALOG_TYPE_RINGO
    if isinstance(parameters, FlowerPotParameters):
        return CATALOG_TYPE_FLOWER_POT
    if isinstance(parameters, ScvParameters):
        return (
            CATALOG_TYPE_HALF_SQUARE
            if parameters.kind is ScvKind.HALF_SQUARE
            else CATALOG_TYPE_BOBTAIL_CURTAIN
        )
    if isinstance(parameters, BiquadParameters):
        return (
            CATALOG_TYPE_BIQUAD
            if parameters.kind is BiquadKind.SINGLE
            else CATALOG_TYPE_DOUBLE_BIQUAD
        )
    if isinstance(parameters, BeverageParameters):
        return CATALOG_TYPE_BEVERAGE
    if isinstance(parameters, LoadedDipoleParameters):
        return CATALOG_TYPE_LOADED_DIPOLE
    if isinstance(parameters, DisconeParameters):
        return CATALOG_TYPE_DISCONE
    if isinstance(parameters, PhasedVerticalParameters):
        return CATALOG_TYPE_PHASED_VERTICAL
    if isinstance(parameters, QuadBeamParameters):
        return CATALOG_TYPE_QUAD_BEAM
    if isinstance(parameters, QuagiParameters):
        return CATALOG_TYPE_QUAGI
    if isinstance(parameters, PhasedBeamParameters):
        if parameters.is_hb9cv:
            return CATALOG_TYPE_HB9CV
        return CATALOG_TYPE_ZL_SPECIAL
    if isinstance(parameters, TerminatedLoopParameters):
        return parameters.variant.value
    if isinstance(parameters, TrappedVerticalParameters):
        return CATALOG_TYPE_TRAPPED_VERTICAL
    if isinstance(parameters, EggbeaterParameters):
        return CATALOG_TYPE_EGGBEATER
    if isinstance(parameters, HexbeamParameters):
        return CATALOG_TYPE_HEXBEAM
    if isinstance(parameters, TransmissionLineDoubletParameters):
        return (
            CATALOG_TYPE_G5RV
            if parameters.preset.value == CATALOG_TYPE_G5RV
            else CATALOG_TYPE_ZS6BKW
        )
    if isinstance(parameters, ZeppParameters):
        return CATALOG_TYPE_ZEPP
    if isinstance(parameters, CustomAntennaParameters):
        generator_id = parameters.generator_id
        if generator_id in _KNOWN_CUSTOM_GENERATORS:
            return generator_id
    return CATALOG_TYPE_CUSTOM


def label_key_for(parameters: AntennaDesignParameters) -> str:
    """Return the short translated label for the current template."""

    key = catalog_key_for(parameters)
    return _LABEL_KEYS.get(key, f"catalog.{key}")
