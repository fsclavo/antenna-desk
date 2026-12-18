# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Supported antenna design parameter types."""

from __future__ import annotations

from dataclasses import replace

from .beverage import BeverageParameters
from .biquad import (
    BiquadParameters,
)
from .cobweb import CobwebParameters
from .custom import CustomAntennaParameters
from .dipole import DipoleParameters
from .discone import DisconeParameters
from .dual_polarization_yagi import (
    DualPolarizationYagiParameters,
)
from .eggbeater import EggbeaterParameters
from .endfed import EndFedParameters
from .family_manifest import antenna_type_for_parameters
from .fan_dipole import FanDipoleParameters
from .flower_pot import FlowerPotParameters
from .folded_dipole import FoldedDipoleParameters
from .hexbeam import HexbeamParameters
from .inverted_l import InvertedLParameters
from .inverted_v import InvertedVParameters
from .j_pole import JPoleParameters
from .loaded_dipole import LoadedDipoleParameters
from .log_periodic import LogPeriodicParameters
from .loop import LoopParameters
from .magnetic_loop import MagneticLoopParameters
from .moxon import MoxonParameters
from .ocfd import OCFDParameters
from .phased_beam import PhasedBeamParameters
from .phased_vertical import (
    PhasedVerticalParameters,
)
from .quad_beam import QuadBeamParameters
from .quagi import QuagiParameters
from .ringo import RingoParameters
from .scv import (
    ScvParameters,
)
from .stacked_yagi import (
    StackedYagiParameters,
)
from .t2fd import T2FDParameters
from .terminated_loop import TerminatedLoopParameters
from .transmission_line_doublet import (
    TransmissionLineDoubletParameters,
)
from .trap_dipole import TrapDipoleParameters
from .trap_yagi import TrapYagiParameters
from .trapped_vertical import TrappedVerticalParameters
from .vertical import VerticalParameters
from .yagi import YagiParameters
from .zepp import ZeppParameters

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
    | PhasedBeamParameters
    | PhasedVerticalParameters
    | QuadBeamParameters
    | QuagiParameters
    | T2FDParameters
    | TransmissionLineDoubletParameters
    | TrapDipoleParameters
    | TrapYagiParameters
    | TerminatedLoopParameters
    | EggbeaterParameters
    | TrappedVerticalParameters
    | ZeppParameters
    | CustomAntennaParameters
)


def template_load_ids(parameters: AntennaDesignParameters) -> frozenset[str]:
    """Return load identifiers managed by the parameter template."""

    if isinstance(parameters, YagiParameters):
        return parameters.managed_load_ids
    if isinstance(parameters, VerticalParameters):
        return parameters.managed_load_ids
    if isinstance(parameters, (T2FDParameters, TrapDipoleParameters)):
        return parameters.managed_load_ids
    if isinstance(parameters, TrapYagiParameters):
        return parameters.managed_load_ids
    if isinstance(
        parameters,
        (
            BeverageParameters,
            LoadedDipoleParameters,
            TerminatedLoopParameters,
            TrappedVerticalParameters,
        ),
    ):
        return parameters.managed_load_ids
    if isinstance(parameters, EndFedParameters):
        return parameters.managed_load_ids
    return frozenset()


def antenna_type_for(parameters: AntennaDesignParameters) -> str:
    return antenna_type_for_parameters(parameters)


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
    if isinstance(parameters, QuagiParameters):
        raise TypeError(f"antenna has no single primary dimension: {type(parameters)!r}")
    if isinstance(
        parameters,
        (
            PhasedBeamParameters,
            TerminatedLoopParameters,
            TrappedVerticalParameters,
            EggbeaterParameters,
        ),
    ):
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
