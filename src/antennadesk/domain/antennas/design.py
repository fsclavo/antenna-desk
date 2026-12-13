# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Supported antenna design parameter types."""

from __future__ import annotations

from dataclasses import replace
from typing import assert_never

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
from .phased_vertical import (
    ANTENNA_TYPE_PHASED_VERTICAL,
    PhasedVerticalParameters,
)
from .quad_beam import ANTENNA_TYPE_QUAD_BEAM, QuadBeamParameters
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
from .transmission_line_doublet import (
    ANTENNA_TYPE_G5RV,
    ANTENNA_TYPE_ZS6BKW,
    DoubletPreset,
    TransmissionLineDoubletParameters,
)
from .trap_dipole import ANTENNA_TYPE_TRAP_DIPOLE, TrapDipoleParameters
from .trap_yagi import ANTENNA_TYPE_TRAP_YAGI, TrapYagiParameters
from .vertical import ANTENNA_TYPE_VERTICAL, VerticalParameters
from .yagi import ANTENNA_TYPE_YAGI, YagiParameters
from .zepp import ANTENNA_TYPE_ZEPP, ZeppParameters

AntennaDesignParameters = (
    DipoleParameters
    | FoldedDipoleParameters
    | CobwebParameters
    | LogPeriodicParameters
    | LoopParameters
    | MagneticLoopParameters
    | OCFDParameters
    | VerticalParameters
    | InvertedVParameters
    | InvertedLParameters
    | YagiParameters
    | StackedYagiParameters
    | DualPolarizationYagiParameters
    | MoxonParameters
    | FanDipoleParameters
    | EndFedParameters
    | DisconeParameters
    | HexbeamParameters
    | JPoleParameters
    | RingoParameters
    | FlowerPotParameters
    | ScvParameters
    | BiquadParameters
    | BeverageParameters
    | LoadedDipoleParameters
    | PhasedVerticalParameters
    | QuadBeamParameters
    | T2FDParameters
    | TransmissionLineDoubletParameters
    | TrapDipoleParameters
    | TrapYagiParameters
    | ZeppParameters
    | CustomAntennaParameters
)


def template_load_ids(parameters: AntennaDesignParameters) -> frozenset[str]:
    """Return load identifiers managed by the parameter template."""

    if isinstance(parameters, VerticalParameters):
        return parameters.managed_load_ids
    if isinstance(parameters, (T2FDParameters, TrapDipoleParameters)):
        return parameters.managed_load_ids
    if isinstance(parameters, TrapYagiParameters):
        return parameters.managed_load_ids
    if isinstance(parameters, (BeverageParameters, LoadedDipoleParameters)):
        return parameters.managed_load_ids
    if isinstance(parameters, EndFedParameters):
        return parameters.managed_load_ids
    return frozenset()


def antenna_type_for(parameters: AntennaDesignParameters) -> str:
    if isinstance(parameters, DipoleParameters):
        return ANTENNA_TYPE_WIRE_DIPOLE
    if isinstance(parameters, DisconeParameters):
        return ANTENNA_TYPE_DISCONE
    if isinstance(parameters, HexbeamParameters):
        return ANTENNA_TYPE_HEXBEAM
    if isinstance(parameters, FoldedDipoleParameters):
        return ANTENNA_TYPE_FOLDED_DIPOLE
    if isinstance(parameters, CobwebParameters):
        return ANTENNA_TYPE_COBWEB
    if isinstance(parameters, LogPeriodicParameters):
        return ANTENNA_TYPE_LOG_PERIODIC
    if isinstance(parameters, LoopParameters):
        return ANTENNA_TYPE_LOOP
    if isinstance(parameters, MagneticLoopParameters):
        return ANTENNA_TYPE_MAGNETIC_LOOP
    if isinstance(parameters, OCFDParameters):
        return ANTENNA_TYPE_OCFD
    if isinstance(parameters, VerticalParameters):
        return ANTENNA_TYPE_VERTICAL
    if isinstance(parameters, InvertedVParameters):
        return ANTENNA_TYPE_INVERTED_V
    if isinstance(parameters, InvertedLParameters):
        return ANTENNA_TYPE_INVERTED_L
    if isinstance(parameters, YagiParameters):
        return ANTENNA_TYPE_YAGI
    if isinstance(parameters, StackedYagiParameters):
        return ANTENNA_TYPE_STACKED_YAGI
    if isinstance(parameters, DualPolarizationYagiParameters):
        return ANTENNA_TYPE_DUAL_POLARIZATION_YAGI
    if isinstance(parameters, MoxonParameters):
        return ANTENNA_TYPE_MOXON
    if isinstance(parameters, FanDipoleParameters):
        return ANTENNA_TYPE_FAN_DIPOLE
    if isinstance(parameters, EndFedParameters):
        return ANTENNA_TYPE_ENDFED
    if isinstance(parameters, JPoleParameters):
        return ANTENNA_TYPE_J_POLE
    if isinstance(parameters, RingoParameters):
        return ANTENNA_TYPE_RINGO
    if isinstance(parameters, FlowerPotParameters):
        return ANTENNA_TYPE_FLOWER_POT
    if isinstance(parameters, ScvParameters):
        return (
            ANTENNA_TYPE_HALF_SQUARE
            if parameters.kind is ScvKind.HALF_SQUARE
            else ANTENNA_TYPE_BOBTAIL_CURTAIN
        )
    if isinstance(parameters, BiquadParameters):
        return (
            ANTENNA_TYPE_BIQUAD
            if parameters.kind is BiquadKind.SINGLE
            else ANTENNA_TYPE_DOUBLE_BIQUAD
        )
    if isinstance(parameters, BeverageParameters):
        return ANTENNA_TYPE_BEVERAGE
    if isinstance(parameters, LoadedDipoleParameters):
        return ANTENNA_TYPE_LOADED_DIPOLE
    if isinstance(parameters, PhasedVerticalParameters):
        return ANTENNA_TYPE_PHASED_VERTICAL
    if isinstance(parameters, QuadBeamParameters):
        return ANTENNA_TYPE_QUAD_BEAM
    if isinstance(parameters, TrapDipoleParameters):
        return ANTENNA_TYPE_TRAP_DIPOLE
    if isinstance(parameters, TrapYagiParameters):
        return ANTENNA_TYPE_TRAP_YAGI
    if isinstance(parameters, T2FDParameters):
        return ANTENNA_TYPE_T2FD
    if isinstance(parameters, TransmissionLineDoubletParameters):
        return ANTENNA_TYPE_G5RV if parameters.preset is DoubletPreset.G5RV else ANTENNA_TYPE_ZS6BKW
    if isinstance(parameters, ZeppParameters):
        return ANTENNA_TYPE_ZEPP
    if isinstance(parameters, CustomAntennaParameters):
        return ANTENNA_TYPE_CUSTOM
    assert_never(parameters)


def primary_dimension_m(parameters: AntennaDesignParameters) -> float:
    """Return the family's primary editable dimension when it has one.

    Inverted L, magnetic loops, Yagi-style arrays (plain, stacked, and
    dual-polarization), Moxon, fan dipoles, Cobweb, J-pole, Ringo, and custom
    geometry have no single canonical dimension. Callers must use the
    family-specific editor and must not synthesize a replacement dimension.
    """
    if isinstance(parameters, DipoleParameters):
        return parameters.total_length_m
    if isinstance(parameters, DisconeParameters):
        return parameters.cone_height_m
    if isinstance(parameters, HexbeamParameters):
        return parameters.driver_half_length_m
    if isinstance(parameters, CobwebParameters):
        raise TypeError(f"antenna has no single primary dimension: {type(parameters)!r}")
    if isinstance(parameters, FoldedDipoleParameters):
        return parameters.total_length_m
    if isinstance(parameters, LogPeriodicParameters):
        return parameters.longest_element_length_m
    if isinstance(parameters, LoopParameters):
        return parameters.circumference_m
    if isinstance(parameters, OCFDParameters):
        return parameters.total_length_m
    if isinstance(parameters, VerticalParameters):
        return parameters.height_m
    if isinstance(parameters, InvertedVParameters):
        return parameters.leg_length_m
    if isinstance(parameters, ScvParameters):
        return parameters.horizontal_length_m
    if isinstance(parameters, BiquadParameters):
        return parameters.loop_side_m
    if isinstance(parameters, BeverageParameters):
        return parameters.length_m
    if isinstance(parameters, LoadedDipoleParameters):
        return parameters.active_length_m
    if isinstance(parameters, PhasedVerticalParameters):
        return parameters.height_m
    if isinstance(parameters, QuadBeamParameters):
        return parameters.loop_side_m
    if isinstance(parameters, EndFedParameters):
        return parameters.length_m
    if isinstance(parameters, TrapDipoleParameters):
        return parameters.total_length_m
    if isinstance(parameters, TrapYagiParameters):
        return parameters.driven_length_m
    if isinstance(parameters, T2FDParameters):
        return parameters.length_m
    if isinstance(parameters, FlowerPotParameters):
        return parameters.physical_total_length_m
    if isinstance(parameters, TransmissionLineDoubletParameters):
        return parameters.dipole_total_length_m
    if isinstance(parameters, ZeppParameters):
        return parameters.radiator_length_m
    raise TypeError(f"antenna has no single primary dimension: {type(parameters)!r}")


def with_primary_dimension(
    parameters: AntennaDesignParameters,
    dimension_m: float,
) -> AntennaDesignParameters:
    """Return a copy scaled from the primary dimension when one exists.

    Families without a single canonical dimension raise the same documented
    ``TypeError`` as :func:`primary_dimension_m`; callers must not guess a
    replacement dimension.
    """

    if isinstance(parameters, DipoleParameters):
        return parameters.with_length(dimension_m)
    if isinstance(parameters, DisconeParameters):
        ratio = dimension_m / parameters.cone_height_m
        return replace(
            parameters,
            cone_height_m=dimension_m,
            cone_radius_m=parameters.cone_radius_m * ratio,
            disc_radius_m=parameters.disc_radius_m * ratio,
        )
    if isinstance(parameters, HexbeamParameters):
        ratio = dimension_m / parameters.driver_half_length_m
        bands = tuple(
            replace(
                band,
                driver_half_length_m=band.driver_half_length_m * ratio,
                reflector_half_length_m=band.reflector_half_length_m * ratio,
                tip_gap_m=band.tip_gap_m * ratio,
                feed_gap_m=band.feed_gap_m * ratio,
                vertical_offset_m=band.vertical_offset_m * ratio,
            )
            for band in parameters.bands
        )
        return replace(
            parameters,
            driver_half_length_m=dimension_m,
            reflector_half_length_m=parameters.reflector_half_length_m * ratio,
            turning_radius_m=parameters.turning_radius_m * ratio,
            tip_gap_m=parameters.tip_gap_m * ratio,
            feed_gap_m=parameters.feed_gap_m * ratio,
            element_separation_m=parameters.element_separation_m * ratio,
            bands=bands,
        )
    if isinstance(parameters, FoldedDipoleParameters):
        return replace(parameters, total_length_m=dimension_m)
    if isinstance(parameters, LogPeriodicParameters):
        return replace(parameters, longest_element_length_m=dimension_m)
    if isinstance(parameters, LoopParameters):
        return replace(parameters, circumference_m=dimension_m)
    if isinstance(parameters, OCFDParameters):
        return parameters.with_length(dimension_m)
    if isinstance(parameters, VerticalParameters):
        return replace(parameters, height_m=dimension_m)
    if isinstance(parameters, InvertedVParameters):
        return replace(parameters, leg_length_m=dimension_m)
    if isinstance(parameters, ScvParameters):
        return replace(parameters, horizontal_length_m=dimension_m)
    if isinstance(parameters, BiquadParameters):
        ratio = dimension_m / parameters.loop_side_m
        return replace(
            parameters,
            loop_side_m=dimension_m,
            reflector_spacing_m=parameters.reflector_spacing_m * ratio,
        )
    if isinstance(parameters, BeverageParameters):
        return replace(parameters, length_m=dimension_m)
    if isinstance(parameters, PhasedVerticalParameters):
        return replace(parameters, height_m=dimension_m)
    if isinstance(parameters, QuadBeamParameters):
        ratio = dimension_m / parameters.loop_side_m
        return replace(
            parameters,
            loop_side_m=dimension_m,
            reflector_spacing_m=parameters.reflector_spacing_m * ratio,
            director_spacing_m=parameters.director_spacing_m * ratio,
        )
    if isinstance(parameters, LoadedDipoleParameters):
        if parameters.link_open:
            return replace(
                parameters,
                link_offset_m=dimension_m / 2.0,
                total_length_m=max(parameters.total_length_m, dimension_m),
            )
        return replace(parameters, total_length_m=dimension_m)
    if isinstance(parameters, EndFedParameters):
        return replace(parameters, length_m=dimension_m)
    if isinstance(parameters, TrapDipoleParameters):
        return parameters.with_total_length(dimension_m)
    if isinstance(parameters, TrapYagiParameters):
        ratio = dimension_m / parameters.driven_length_m
        return replace(
            parameters,
            driven_length_m=dimension_m,
            reflector_spacing_m=parameters.reflector_spacing_m * ratio,
            director_spacing_m=parameters.director_spacing_m * ratio,
            trap_inset_m=parameters.trap_inset_m * ratio,
            height_m=parameters.height_m * ratio,
        )
    if isinstance(parameters, T2FDParameters):
        return parameters.with_length(dimension_m)
    if isinstance(parameters, FlowerPotParameters):
        ratio = dimension_m / parameters.physical_total_length_m
        return replace(
            parameters,
            top_length_m=parameters.top_length_m * ratio,
            bottom_length_m=parameters.bottom_length_m * ratio,
        )
    if isinstance(parameters, TransmissionLineDoubletParameters):
        return replace(parameters, dipole_total_length_m=dimension_m)
    if isinstance(parameters, ZeppParameters):
        return replace(parameters, radiator_length_m=dimension_m)
    raise TypeError(f"antenna has no single primary dimension: {type(parameters)!r}")
