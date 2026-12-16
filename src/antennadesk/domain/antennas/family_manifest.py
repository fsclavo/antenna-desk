# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""One bounded metadata registration per antenna parameter type.

This module is the domain half of the AQ10 per-layer registry decision. It
keeps the antenna type, family, and template identity in one table instead of
three parallel ``isinstance`` chains. It deliberately does not import Qt,
Pydantic, solver adapters, or presentation code.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from enum import StrEnum
from typing import cast

from .beverage import ANTENNA_TYPE_BEVERAGE, BeverageParameters
from .biquad import (
    ANTENNA_TYPE_BIQUAD,
    ANTENNA_TYPE_DOUBLE_BIQUAD,
    BiquadKind,
    BiquadParameters,
)
from .cobweb import ANTENNA_TYPE_COBWEB, CobwebParameters
from .custom import ANTENNA_TYPE_CUSTOM, CustomAntennaParameters
from .dipole import ANTENNA_TYPE_WIRE_DIPOLE, DipoleParameters
from .discone import ANTENNA_TYPE_DISCONE, DisconeParameters
from .dual_polarization_yagi import (
    ANTENNA_TYPE_DUAL_POLARIZATION_YAGI,
    DualPolarizationYagiParameters,
)
from .eggbeater import ANTENNA_TYPE_EGGBEATER, EggbeaterParameters
from .endfed import ANTENNA_TYPE_ENDFED, EndFedParameters
from .fan_dipole import ANTENNA_TYPE_FAN_DIPOLE, FanDipoleParameters
from .flower_pot import ANTENNA_TYPE_FLOWER_POT, FlowerPotParameters
from .folded_dipole import ANTENNA_TYPE_FOLDED_DIPOLE, FoldedDipoleParameters
from .hexbeam import ANTENNA_TYPE_HEXBEAM, HexbeamParameters
from .inverted_l import ANTENNA_TYPE_INVERTED_L, InvertedLParameters
from .inverted_v import ANTENNA_TYPE_INVERTED_V, InvertedVParameters
from .j_pole import ANTENNA_TYPE_J_POLE, JPoleParameters
from .loaded_dipole import ANTENNA_TYPE_LOADED_DIPOLE, LoadedDipoleParameters
from .log_periodic import ANTENNA_TYPE_LOG_PERIODIC, LogPeriodicParameters
from .loop import ANTENNA_TYPE_LOOP, LoopParameters
from .magnetic_loop import ANTENNA_TYPE_MAGNETIC_LOOP, MagneticLoopParameters
from .moxon import ANTENNA_TYPE_MOXON, MoxonParameters
from .ocfd import ANTENNA_TYPE_OCFD, OCFDParameters
from .phased_beam import (
    ANTENNA_TYPE_PHASED_BEAM,
    PhasedBeamParameters,
    PhasedBeamVariant,
)
from .phased_vertical import (
    ANTENNA_TYPE_PHASED_VERTICAL,
    PhasedVerticalParameters,
)
from .quad_beam import ANTENNA_TYPE_QUAD_BEAM, QuadBeamParameters
from .quagi import ANTENNA_TYPE_QUAGI, QuagiParameters
from .ringo import ANTENNA_TYPE_RINGO, RingoParameters
from .scv import (
    ANTENNA_TYPE_BOBTAIL_CURTAIN,
    ANTENNA_TYPE_HALF_SQUARE,
    ScvKind,
    ScvParameters,
)
from .stacked_yagi import (
    ANTENNA_TYPE_STACKED_YAGI,
    StackedYagiParameters,
)
from .t2fd import ANTENNA_TYPE_T2FD, T2FDParameters
from .terminated_loop import (
    ANTENNA_TYPE_TERMINATED_LOOP,
    TerminatedLoopParameters,
    TerminatedLoopVariant,
)
from .transmission_line_doublet import (
    TransmissionLineDoubletParameters,
)
from .trap_dipole import ANTENNA_TYPE_TRAP_DIPOLE, TrapDipoleParameters
from .trap_yagi import ANTENNA_TYPE_TRAP_YAGI, TrapYagiParameters
from .trapped_vertical import ANTENNA_TYPE_TRAPPED_VERTICAL, TrappedVerticalParameters
from .vertical import ANTENNA_TYPE_VERTICAL, VerticalParameters
from .yagi import ANTENNA_TYPE_YAGI, YagiParameters
from .zepp import ANTENNA_TYPE_ZEPP, ZeppParameters


class AntennaFamily(StrEnum):
    DIPOLE = "dipole"
    YAGI = "yagi"
    LOG_PERIODIC = "log_periodic"
    LOOP = "loop"
    VERTICAL = "vertical"
    WIRE = "wire"
    CUSTOM = "custom"


_CUSTOM_GENERATOR_FAMILIES: dict[str, AntennaFamily] = {
    "inverted_v": AntennaFamily.DIPOLE,
    "inverted_l": AntennaFamily.VERTICAL,
    "fan_dipole": AntennaFamily.DIPOLE,
    "endfed": AntennaFamily.DIPOLE,
    "ocfd": AntennaFamily.DIPOLE,
    "yagi": AntennaFamily.YAGI,
    "moxon": AntennaFamily.YAGI,
    "vertical": AntennaFamily.VERTICAL,
    "magnetic_loop": AntennaFamily.LOOP,
    "j_pole": AntennaFamily.VERTICAL,
    "slim_jim": AntennaFamily.VERTICAL,
    "ringo": AntennaFamily.VERTICAL,
    "flower_pot": AntennaFamily.VERTICAL,
    "half_square": AntennaFamily.VERTICAL,
    "bobtail_curtain": AntennaFamily.VERTICAL,
    "biquad": AntennaFamily.LOOP,
    "double_biquad": AntennaFamily.LOOP,
    "beverage": AntennaFamily.WIRE,
    "loaded_dipole": AntennaFamily.DIPOLE,
    "discone": AntennaFamily.VERTICAL,
    "phased_vertical": AntennaFamily.VERTICAL,
    "quad_beam": AntennaFamily.LOOP,
    "hexbeam": AntennaFamily.YAGI,
    "trap_yagi": AntennaFamily.YAGI,
    "trap_dipole": AntennaFamily.DIPOLE,
    "t2fd": AntennaFamily.DIPOLE,
    "g5rv": AntennaFamily.DIPOLE,
    "zs6bkw": AntennaFamily.DIPOLE,
    "zepp": AntennaFamily.DIPOLE,
}


@dataclass(frozen=True, slots=True)
class FamilyMetadata:
    """The non-geometric identity of one parameter type.

    ``antenna_type``, ``family``, and ``template_id`` may be constants or
    functions for variant families. Functions receive the concrete parameter
    instance and return a string or family value.
    """

    antenna_type: str | Callable[[object], str]
    family: AntennaFamily | Callable[[object], AntennaFamily]
    template_id: str | Callable[[object], str]


def _scv_antenna_type(parameters: object) -> str:
    if not isinstance(parameters, ScvParameters):
        raise TypeError("ScvParameters expected")
    return (
        ANTENNA_TYPE_HALF_SQUARE
        if parameters.kind is ScvKind.HALF_SQUARE
        else ANTENNA_TYPE_BOBTAIL_CURTAIN
    )


def _biquad_antenna_type(parameters: object) -> str:
    if not isinstance(parameters, BiquadParameters):
        raise TypeError("BiquadParameters expected")
    return (
        ANTENNA_TYPE_BIQUAD if parameters.kind is BiquadKind.SINGLE else ANTENNA_TYPE_DOUBLE_BIQUAD
    )


def _doublet_antenna_type(parameters: object) -> str:
    if not isinstance(parameters, TransmissionLineDoubletParameters):
        raise TypeError("TransmissionLineDoubletParameters expected")
    return parameters.preset.antenna_type


def _endfed_template_id(parameters: object) -> str:
    if not isinstance(parameters, EndFedParameters):
        raise TypeError("EndFedParameters expected")
    return parameters.preset.value


def _scv_template_id(parameters: object) -> str:
    if not isinstance(parameters, ScvParameters):
        raise TypeError("ScvParameters expected")
    return parameters.kind.value


def _biquad_template_id(parameters: object) -> str:
    if not isinstance(parameters, BiquadParameters):
        raise TypeError("BiquadParameters expected")
    return parameters.kind.antenna_type


def _phased_beam_template_id(parameters: object) -> str:
    if not isinstance(parameters, PhasedBeamParameters):
        raise TypeError("PhasedBeamParameters expected")
    return PhasedBeamVariant(parameters.variant).value


def _terminated_loop_template_id(parameters: object) -> str:
    if not isinstance(parameters, TerminatedLoopParameters):
        raise TypeError("TerminatedLoopParameters expected")
    return TerminatedLoopVariant(parameters.variant).value


def _custom_family(parameters: object) -> AntennaFamily:
    if not isinstance(parameters, CustomAntennaParameters):
        raise TypeError("CustomAntennaParameters expected")
    return _CUSTOM_GENERATOR_FAMILIES.get(
        parameters.generator_id or "",
        AntennaFamily.CUSTOM,
    )


def _custom_template_id(parameters: object) -> str:
    if not isinstance(parameters, CustomAntennaParameters):
        raise TypeError("CustomAntennaParameters expected")
    return parameters.generator_id or "custom"


FAMILY_METADATA: dict[type[object], FamilyMetadata] = {
    DipoleParameters: FamilyMetadata(
        ANTENNA_TYPE_WIRE_DIPOLE,
        AntennaFamily.DIPOLE,
        ANTENNA_TYPE_WIRE_DIPOLE,
    ),
    FoldedDipoleParameters: FamilyMetadata(
        ANTENNA_TYPE_FOLDED_DIPOLE,
        AntennaFamily.DIPOLE,
        ANTENNA_TYPE_FOLDED_DIPOLE,
    ),
    CobwebParameters: FamilyMetadata(
        ANTENNA_TYPE_COBWEB,
        AntennaFamily.DIPOLE,
        ANTENNA_TYPE_COBWEB,
    ),
    LogPeriodicParameters: FamilyMetadata(
        ANTENNA_TYPE_LOG_PERIODIC,
        AntennaFamily.LOG_PERIODIC,
        "log_periodic",
    ),
    LoopParameters: FamilyMetadata(
        ANTENNA_TYPE_LOOP,
        AntennaFamily.LOOP,
        ANTENNA_TYPE_LOOP,
    ),
    MagneticLoopParameters: FamilyMetadata(
        ANTENNA_TYPE_MAGNETIC_LOOP,
        AntennaFamily.LOOP,
        "magnetic_loop",
    ),
    OCFDParameters: FamilyMetadata(
        ANTENNA_TYPE_OCFD,
        AntennaFamily.DIPOLE,
        "ocfd",
    ),
    VerticalParameters: FamilyMetadata(
        ANTENNA_TYPE_VERTICAL,
        AntennaFamily.VERTICAL,
        "vertical",
    ),
    InvertedVParameters: FamilyMetadata(
        ANTENNA_TYPE_INVERTED_V,
        AntennaFamily.DIPOLE,
        "inverted_v",
    ),
    InvertedLParameters: FamilyMetadata(
        ANTENNA_TYPE_INVERTED_L,
        AntennaFamily.VERTICAL,
        "inverted_l",
    ),
    YagiParameters: FamilyMetadata(
        ANTENNA_TYPE_YAGI,
        AntennaFamily.YAGI,
        "yagi",
    ),
    StackedYagiParameters: FamilyMetadata(
        ANTENNA_TYPE_STACKED_YAGI,
        AntennaFamily.YAGI,
        "stacked_yagi",
    ),
    DualPolarizationYagiParameters: FamilyMetadata(
        ANTENNA_TYPE_DUAL_POLARIZATION_YAGI,
        AntennaFamily.YAGI,
        "dual_polarization_yagi",
    ),
    MoxonParameters: FamilyMetadata(
        ANTENNA_TYPE_MOXON,
        AntennaFamily.YAGI,
        "moxon",
    ),
    FanDipoleParameters: FamilyMetadata(
        ANTENNA_TYPE_FAN_DIPOLE,
        AntennaFamily.DIPOLE,
        "fan_dipole",
    ),
    EndFedParameters: FamilyMetadata(
        ANTENNA_TYPE_ENDFED,
        AntennaFamily.DIPOLE,
        _endfed_template_id,
    ),
    DisconeParameters: FamilyMetadata(
        ANTENNA_TYPE_DISCONE,
        AntennaFamily.VERTICAL,
        "discone",
    ),
    HexbeamParameters: FamilyMetadata(
        ANTENNA_TYPE_HEXBEAM,
        AntennaFamily.YAGI,
        "hexbeam",
    ),
    JPoleParameters: FamilyMetadata(
        ANTENNA_TYPE_J_POLE,
        AntennaFamily.VERTICAL,
        "j_pole",
    ),
    RingoParameters: FamilyMetadata(
        ANTENNA_TYPE_RINGO,
        AntennaFamily.VERTICAL,
        "ringo",
    ),
    FlowerPotParameters: FamilyMetadata(
        ANTENNA_TYPE_FLOWER_POT,
        AntennaFamily.VERTICAL,
        "flower_pot",
    ),
    ScvParameters: FamilyMetadata(
        _scv_antenna_type,
        AntennaFamily.VERTICAL,
        _scv_template_id,
    ),
    BiquadParameters: FamilyMetadata(
        _biquad_antenna_type,
        AntennaFamily.LOOP,
        _biquad_template_id,
    ),
    BeverageParameters: FamilyMetadata(
        ANTENNA_TYPE_BEVERAGE,
        AntennaFamily.WIRE,
        "beverage",
    ),
    LoadedDipoleParameters: FamilyMetadata(
        ANTENNA_TYPE_LOADED_DIPOLE,
        AntennaFamily.DIPOLE,
        "loaded_dipole",
    ),
    PhasedBeamParameters: FamilyMetadata(
        ANTENNA_TYPE_PHASED_BEAM,
        AntennaFamily.YAGI,
        _phased_beam_template_id,
    ),
    PhasedVerticalParameters: FamilyMetadata(
        ANTENNA_TYPE_PHASED_VERTICAL,
        AntennaFamily.VERTICAL,
        "phased_vertical",
    ),
    QuadBeamParameters: FamilyMetadata(
        ANTENNA_TYPE_QUAD_BEAM,
        AntennaFamily.LOOP,
        "quad_beam",
    ),
    QuagiParameters: FamilyMetadata(
        ANTENNA_TYPE_QUAGI,
        AntennaFamily.YAGI,
        "quagi",
    ),
    T2FDParameters: FamilyMetadata(
        ANTENNA_TYPE_T2FD,
        AntennaFamily.DIPOLE,
        ANTENNA_TYPE_T2FD,
    ),
    TransmissionLineDoubletParameters: FamilyMetadata(
        _doublet_antenna_type,
        AntennaFamily.DIPOLE,
        _doublet_antenna_type,
    ),
    TrapDipoleParameters: FamilyMetadata(
        ANTENNA_TYPE_TRAP_DIPOLE,
        AntennaFamily.DIPOLE,
        ANTENNA_TYPE_TRAP_DIPOLE,
    ),
    TrapYagiParameters: FamilyMetadata(
        ANTENNA_TYPE_TRAP_YAGI,
        AntennaFamily.YAGI,
        "trap_yagi",
    ),
    ZeppParameters: FamilyMetadata(
        ANTENNA_TYPE_ZEPP,
        AntennaFamily.DIPOLE,
        "zepp",
    ),
    TerminatedLoopParameters: FamilyMetadata(
        ANTENNA_TYPE_TERMINATED_LOOP,
        AntennaFamily.LOOP,
        _terminated_loop_template_id,
    ),
    TrappedVerticalParameters: FamilyMetadata(
        ANTENNA_TYPE_TRAPPED_VERTICAL,
        AntennaFamily.VERTICAL,
        "trapped_vertical",
    ),
    EggbeaterParameters: FamilyMetadata(
        ANTENNA_TYPE_EGGBEATER,
        AntennaFamily.VERTICAL,
        "eggbeater",
    ),
    CustomAntennaParameters: FamilyMetadata(
        ANTENNA_TYPE_CUSTOM,
        _custom_family,
        _custom_template_id,
    ),
}


def family_metadata(parameters: object) -> FamilyMetadata:
    """Return the registration for one concrete parameter type."""

    metadata = FAMILY_METADATA.get(type(parameters))
    if metadata is None:
        raise TypeError(f"no family metadata for parameter type {type(parameters).__name__}")
    return metadata


def _resolve(value: object, parameters: object) -> object:
    if callable(value):
        return cast(Callable[[object], object], value)(parameters)
    return value


def antenna_type_for_parameters(parameters: object) -> str:
    return str(_resolve(family_metadata(parameters).antenna_type, parameters))


def family_for_parameters(parameters: object) -> AntennaFamily:
    return AntennaFamily(cast(str, _resolve(family_metadata(parameters).family, parameters)))


def template_id_for_parameters(parameters: object) -> str:
    return str(_resolve(family_metadata(parameters).template_id, parameters))
