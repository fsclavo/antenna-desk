# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Focused family helpers for the geometry scene summary."""

from __future__ import annotations

import math
from dataclasses import dataclass

from ...domain.antennas.antenna import AntennaModel
from ...domain.antennas.beverage import (
    ANTENNA_TYPE_BEVERAGE,
    BeverageParameters,
)
from ...domain.antennas.biquad import (
    ANTENNA_TYPE_BIQUAD,
    ANTENNA_TYPE_DOUBLE_BIQUAD,
    BiquadParameters,
)
from ...domain.antennas.cobweb import CobwebParameters
from ...domain.antennas.custom import CustomAntennaParameters
from ...domain.antennas.dipole import (
    SAG_SEGMENTS,
    DipoleOrientation,
    DipoleParameters,
)
from ...domain.antennas.discone import ANTENNA_TYPE_DISCONE, DisconeParameters
from ...domain.antennas.dual_polarization_yagi import (
    ANTENNA_TYPE_DUAL_POLARIZATION_YAGI,
    DualPolarizationYagiParameters,
)
from ...domain.antennas.eggbeater import ANTENNA_TYPE_EGGBEATER, EggbeaterParameters
from ...domain.antennas.endfed import ANTENNA_TYPE_ENDFED, EndFedParameters
from ...domain.antennas.fan_dipole import (
    FanDipoleParameters,
)
from ...domain.antennas.flower_pot import (
    ANTENNA_TYPE_FLOWER_POT,
    BOTTOM_RADIATOR_ID,
    TOP_RADIATOR_ID,
    FlowerPotParameters,
)
from ...domain.antennas.folded_dipole import FoldedDipoleParameters
from ...domain.antennas.hexbeam import ANTENNA_TYPE_HEXBEAM, HexbeamParameters
from ...domain.antennas.inverted_l import (
    InvertedLParameters,
)
from ...domain.antennas.inverted_v import (
    InvertedVParameters,
)
from ...domain.antennas.j_pole import ANTENNA_TYPE_J_POLE, JPoleParameters
from ...domain.antennas.loaded_dipole import (
    ANTENNA_TYPE_LOADED_DIPOLE,
    LoadedDipoleParameters,
)
from ...domain.antennas.log_periodic import (
    ANTENNA_TYPE_LOG_PERIODIC,
    LogPeriodicParameters,
)
from ...domain.antennas.loop import (
    ANTENNA_TYPE_LOOP,
    LoopOrientation,
    LoopParameters,
)
from ...domain.antennas.magnetic_loop import MagneticLoopParameters
from ...domain.antennas.moxon import MoxonParameters
from ...domain.antennas.ocfd import ANTENNA_TYPE_OCFD, OCFDParameters
from ...domain.antennas.phased_beam import (
    ANTENNA_TYPE_PHASED_BEAM,
    PhasedBeamParameters,
)
from ...domain.antennas.phased_vertical import (
    ANTENNA_TYPE_PHASED_VERTICAL,
    PhasedVerticalParameters,
)
from ...domain.antennas.polarization import Polarization
from ...domain.antennas.quad_beam import (
    ANTENNA_TYPE_QUAD_BEAM,
    QuadBeamParameters,
)
from ...domain.antennas.quagi import ANTENNA_TYPE_QUAGI, QuagiParameters
from ...domain.antennas.ringo import ANTENNA_TYPE_RINGO, RingoParameters
from ...domain.antennas.scv import (
    ANTENNA_TYPE_BOBTAIL_CURTAIN,
    ANTENNA_TYPE_HALF_SQUARE,
    ScvParameters,
)
from ...domain.antennas.stacked_yagi import (
    ANTENNA_TYPE_STACKED_YAGI,
    StackedYagiParameters,
)
from ...domain.antennas.t2fd import T2FDParameters
from ...domain.antennas.terminated_loop import (
    ANTENNA_TYPE_TERMINATED_LOOP,
    TerminatedLoopParameters,
)
from ...domain.antennas.transformer import format_impedance_ratio
from ...domain.antennas.transmission_line_doublet import (
    ANTENNA_TYPE_G5RV,
    ANTENNA_TYPE_ZS6BKW,
    TransmissionLineDoubletParameters,
)
from ...domain.antennas.trap_dipole import TrapDipoleParameters
from ...domain.antennas.trap_yagi import ANTENNA_TYPE_TRAP_YAGI, TrapYagiParameters
from ...domain.antennas.trapped_vertical import (
    ANTENNA_TYPE_TRAPPED_VERTICAL,
    TRAPPED_VERTICAL_RADIAL_PREFIX,
    TrappedVerticalParameters,
)
from ...domain.antennas.vertical import ANTENNA_TYPE_VERTICAL, VerticalParameters
from ...domain.antennas.yagi import (
    ANTENNA_TYPE_YAGI,
    YagiMatchType,
    YagiParameters,
)
from ...domain.antennas.zepp import (
    ZEPP_MATCHING_FEED_ID,
    ZEPP_MATCHING_OPEN_ID,
    ZEPP_RADIATOR_ID,
    parallel_wire_impedance_ohm,
)
from ..i18n import Translator
from .builder import (
    ZEPP_PRESENTATION_TYPE,
    LengthFormatter,
    _format_length,
    _hexbeam_band_index,
    _model_z_extents,
    _wire_point,
    is_folded_j_pole,
    type_label,
)
from .views import GeometryViewMode


@dataclass(slots=True)
class SummaryContext:
    translator: Translator
    display_units: LengthFormatter
    model: AntennaModel
    parameters: object | None
    antenna_type: str | None
    mode: GeometryViewMode
    notes: list[str]
    active_band: str | None
    display_name: str | None
    label: str
    plan_label: str
    min_z: float
    max_z: float
    parts: list[str]


def render_summary(
    translator: Translator,
    display_units: LengthFormatter,
    model: AntennaModel,
    parameters: object | None,
    antenna_type: str | None,
    display_name: str | None,
    mode: GeometryViewMode,
    notes: list[str],
    active_band: str | None = None,
) -> str:
    label = type_label(translator, antenna_type, parameters, display_name)
    plan_label = f"{label} {translator.t('geometry.top_view')}"
    parts: list[str] = []
    min_z, max_z = _model_z_extents(model)
    context = SummaryContext(
        translator=translator,
        display_units=display_units,
        model=model,
        parameters=parameters,
        antenna_type=antenna_type,
        mode=mode,
        notes=notes,
        active_band=active_band,
        display_name=display_name,
        label=label,
        plan_label=plan_label,
        min_z=min_z,
        max_z=max_z,
        parts=parts,
    )
    if isinstance(parameters, CobwebParameters):
        _cobweb_summary(context, parameters)
    elif isinstance(parameters, LoopParameters) or antenna_type == ANTENNA_TYPE_LOOP:
        _loop_summary(context)
    elif isinstance(parameters, MagneticLoopParameters):
        _magnetic_loop_summary(context, parameters)
    elif isinstance(parameters, FoldedDipoleParameters):
        _folded_dipole_summary(context, parameters)
    elif isinstance(parameters, JPoleParameters) or antenna_type == ANTENNA_TYPE_J_POLE:
        return _j_pole_summary(context)
    elif antenna_type == ZEPP_PRESENTATION_TYPE:
        early = _zepp_summary(context)
        if early is not None:
            return early
    elif isinstance(parameters, RingoParameters) or antenna_type == ANTENNA_TYPE_RINGO:
        _ringo_summary(context)
    elif isinstance(parameters, FlowerPotParameters) or antenna_type == ANTENNA_TYPE_FLOWER_POT:
        _flower_pot_summary(context)
    elif isinstance(parameters, ScvParameters) or antenna_type in {
        ANTENNA_TYPE_HALF_SQUARE,
        ANTENNA_TYPE_BOBTAIL_CURTAIN,
    }:
        _scv_summary(context)
    elif isinstance(parameters, BiquadParameters) or antenna_type in {
        ANTENNA_TYPE_BIQUAD,
        ANTENNA_TYPE_DOUBLE_BIQUAD,
    }:
        _biquad_summary(context)
    elif isinstance(parameters, BeverageParameters) or antenna_type == ANTENNA_TYPE_BEVERAGE:
        _beverage_summary(context)
    elif (
        isinstance(parameters, LoadedDipoleParameters) or antenna_type == ANTENNA_TYPE_LOADED_DIPOLE
    ):
        _loaded_dipole_summary(context)
    elif (
        isinstance(parameters, PhasedVerticalParameters)
        or antenna_type == ANTENNA_TYPE_PHASED_VERTICAL
    ):
        _phased_vertical_summary(context)
    elif isinstance(parameters, HexbeamParameters) or antenna_type == ANTENNA_TYPE_HEXBEAM:
        _hexbeam_summary(context)
    elif isinstance(parameters, TrapYagiParameters) or antenna_type == ANTENNA_TYPE_TRAP_YAGI:
        _trap_yagi_summary(context)
    elif isinstance(parameters, DisconeParameters) or antenna_type == ANTENNA_TYPE_DISCONE:
        _discone_summary(context)
    elif (
        isinstance(parameters, TerminatedLoopParameters)
        or antenna_type == ANTENNA_TYPE_TERMINATED_LOOP
    ):
        _terminated_loop_summary(context)
    elif isinstance(parameters, PhasedBeamParameters) or antenna_type == ANTENNA_TYPE_PHASED_BEAM:
        _phased_beam_summary(context)
    elif isinstance(parameters, QuagiParameters) or antenna_type == ANTENNA_TYPE_QUAGI:
        _quagi_summary(context)
    elif isinstance(parameters, QuadBeamParameters) or antenna_type == ANTENNA_TYPE_QUAD_BEAM:
        _quad_beam_summary(context)
    elif isinstance(parameters, LogPeriodicParameters) or antenna_type == ANTENNA_TYPE_LOG_PERIODIC:
        _log_periodic_summary(context)
    elif (
        isinstance(parameters, DualPolarizationYagiParameters)
        or antenna_type == ANTENNA_TYPE_DUAL_POLARIZATION_YAGI
    ):
        _dual_polarization_yagi_summary(context)
    elif isinstance(parameters, StackedYagiParameters) or antenna_type == ANTENNA_TYPE_STACKED_YAGI:
        _stacked_yagi_summary(context)
    elif isinstance(parameters, YagiParameters) or antenna_type == ANTENNA_TYPE_YAGI:
        _yagi_summary(context)
    elif isinstance(parameters, MoxonParameters):
        _moxon_summary(context, parameters)
    elif isinstance(parameters, InvertedLParameters):
        _inverted_l_summary(context, parameters)
    elif isinstance(parameters, InvertedVParameters):
        _inverted_v_summary(context, parameters)
    elif isinstance(parameters, FanDipoleParameters):
        _fan_dipole_summary(context, parameters)
    elif isinstance(parameters, TransmissionLineDoubletParameters):
        _transmission_line_doublet_summary(context, parameters)
    elif antenna_type in {ANTENNA_TYPE_G5RV, ANTENNA_TYPE_ZS6BKW}:
        _g5rv_summary(context)
    elif isinstance(parameters, EndFedParameters) or antenna_type == ANTENNA_TYPE_ENDFED:
        _endfed_summary(context)
    elif isinstance(parameters, OCFDParameters) or antenna_type == ANTENNA_TYPE_OCFD:
        _ocfd_summary(context)
    elif isinstance(parameters, EggbeaterParameters) or antenna_type == ANTENNA_TYPE_EGGBEATER:
        _eggbeater_summary(context)
    elif (
        isinstance(parameters, TrappedVerticalParameters)
        or antenna_type == ANTENNA_TYPE_TRAPPED_VERTICAL
    ):
        _trapped_vertical_summary(context)
    elif isinstance(parameters, VerticalParameters) or antenna_type == ANTENNA_TYPE_VERTICAL:
        _vertical_summary(context)
    elif isinstance(parameters, T2FDParameters):
        _t2fd_summary(context, parameters)
    elif isinstance(parameters, TrapDipoleParameters):
        _trap_dipole_summary(context, parameters)
    elif isinstance(parameters, DipoleParameters):
        _dipole_summary(context, parameters)
    else:
        _generic_summary(context)
    return _finish_summary(context)


def _cobweb_summary(context: SummaryContext, parameters: CobwebParameters) -> None:
    translator = context.translator
    display_units = context.display_units
    parts = context.parts
    band_list = ", ".join(
        f"{band.name} {_format_length(band.half_length_m, translator, display_units)}"
        for band in parameters.bands
    )
    parts.extend(
        [
            f"{len(parameters.bands)} {translator.t('cobweb.bands').lower()}",
            f"{translator.t('cobweb.per_side_lengths').lower()} {band_list}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(parameters.height_m, translator, display_units)}",
            f"{translator.t('field.transformer_ratio').lower()} "
            f"{format_impedance_ratio(parameters.transformer_ratio)}",
        ]
    )


def _loop_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    parts = context.parts
    if isinstance(parameters, LoopParameters):
        circumference_m = parameters.circumference_m
        diameter_m = parameters.diameter_m
        sides = parameters.sides
    else:
        circumference_m = sum(wire.length_m for wire in model.wires)
        sides = len(model.wires)
        side_length = circumference_m / sides if sides else 0.0
        diameter_m = side_length / math.sin(math.pi / sides) if sides > 1 else 0.0
    parts.extend(
        [
            f"{translator.t('field.circumference').lower()} "
            f"{_format_length(circumference_m, translator, display_units)}",
            f"{translator.t('geometry.equivalent_diameter').lower()} "
            f"{_format_length(diameter_m, translator, display_units)}",
            f"{translator.t('field.sides').lower()} {sides}",
        ]
    )
    if isinstance(parameters, LoopParameters):
        horizontal = parameters.orientation is LoopOrientation.HORIZONTAL
        orientation = translator.t(
            "orientation.horizontal" if horizontal else "orientation.vertical"
        ).lower()
        parts.append(f"{translator.t('field.orientation').lower()} {orientation}")
        if horizontal:
            parts.append(
                f"{translator.t('field.height').lower()} "
                f"{_format_length(parameters.height_m, translator, display_units)}"
            )
        else:
            parts.extend(
                [
                    f"{translator.t('field.base_height').lower()} "
                    f"{_format_length(parameters.height_m, translator, display_units)}",
                    f"{translator.t('geometry.top_height').lower()} "
                    f"{_format_length(parameters.top_height_m, translator, display_units)}",
                ]
            )


def _magnetic_loop_summary(context: SummaryContext, parameters: MagneticLoopParameters) -> None:
    translator = context.translator
    display_units = context.display_units
    parts = context.parts
    parts.extend(
        [
            f"{translator.t('magnetic_loop.diameter').lower()} "
            f"{_format_length(parameters.diameter_m, translator, display_units)}",
            f"{translator.t('field.circumference').lower()} "
            f"{_format_length(parameters.circumference_m, translator, display_units)}",
            f"{translator.t('field.sides').lower()} {parameters.sides}",
            f"{translator.t('magnetic_loop.gap').lower()} "
            f"{_format_length(parameters.gap_length_m, translator, display_units)}",
            f"{translator.t('magnetic_loop.capacitance').lower()} "
            f"{parameters.tuning_capacitance_f * 1e12:.3f} pF",
            f"{translator.t('magnetic_loop.esr').lower()} {parameters.capacitor_esr_ohm:.3f} Ω",
        ]
    )


def _folded_dipole_summary(context: SummaryContext, parameters: FoldedDipoleParameters) -> None:
    translator = context.translator
    display_units = context.display_units
    parts = context.parts
    parts.extend(
        [
            f"{translator.t('field.element_length').lower()} "
            f"{_format_length(parameters.total_length_m, translator, display_units)}",
            f"{translator.t('field.spacing').lower()} "
            f"{_format_length(parameters.spacing_m, translator, display_units)}",
            f"{translator.t('geometry.total_conductor').lower()} "
            f"{_format_length(parameters.total_conductor_length_m, translator, display_units)}",
        ]
    )
    if parameters.orientation is DipoleOrientation.VERTICAL:
        parts.extend(
            [
                f"{translator.t('field.orientation').lower()} "
                f"{translator.t('orientation.vertical').lower()}",
                f"{translator.t('field.base_height').lower()} "
                f"{_format_length(parameters.height_m, translator, display_units)}",
                f"{translator.t('geometry.top_height').lower()} "
                f"{_format_length(parameters.top_height_m, translator, display_units)}",
                f"{translator.t('geometry.azimuth').lower()} {parameters.azimuth_deg:.1f}°",
            ]
        )


def _j_pole_summary(context: SummaryContext) -> str:
    display_name = context.display_name
    mode = context.mode
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    folded = is_folded_j_pole(parameters, model)
    template = display_name or translator.t("catalog.slim_jim" if folded else "catalog.j_pole")
    verticals = tuple(
        wire
        for wire in model.wires
        if math.hypot(
            wire.end.x_m - wire.start.x_m,
            wire.end.y_m - wire.start.y_m,
        )
        <= 1e-9
    )
    if isinstance(parameters, JPoleParameters):
        radiator_length = parameters.radiator_height_m
        stub_length = parameters.stub_length_m
        spacing_m = parameters.spacing_m
        folded_gap = parameters.gap_m if folded else 0.0
        base_height_m = parameters.base_height_m
        feed_offset_m = parameters.feed_offset_m
    else:
        radiator_wire = (
            next((wire for wire in verticals if wire.id == "right-upper"), None)
            if folded
            else max(verticals, key=lambda wire: wire.length_m, default=None)
        )
        stub_wire = (
            next((wire for wire in verticals if wire.id == "right-lower"), None)
            if folded
            else min(verticals, key=lambda wire: wire.length_m, default=None)
        )
        radiator_length = radiator_wire.length_m if radiator_wire else 0.0
        stub_length = stub_wire.length_m if stub_wire else 0.0
        xs = [wire.start.x_m for wire in verticals]
        spacing_m = max(xs) - min(xs) if len(xs) >= 2 else 0.0
        folded_gap = 0.0
        if folded:
            upper = next((wire for wire in verticals if wire.id == "right-upper"), None)
            lower = next((wire for wire in verticals if wire.id == "right-lower"), None)
            if upper and lower:
                folded_gap = max(
                    min(upper.start.z_m, upper.end.z_m) - max(lower.start.z_m, lower.end.z_m),
                    0.0,
                )
        base_height_m = min_z
        feed_wire = model.feed_wire
        feed_ratio = min(max(model.feed.offset_m / feed_wire.length_m, 0.0), 1.0)
        feed_point = _wire_point(feed_wire, feed_ratio)
        feed_offset_m = abs(feed_point.z_m - min(feed_wire.start.z_m, feed_wire.end.z_m))
    if mode is GeometryViewMode.PLAN:
        return translator.t(
            "geometry.j_pole_plan",
            template=template,
            spacing=_format_length(spacing_m, translator, display_units),
        )
    key = "geometry.slim_jim_elevation" if folded else "geometry.j_pole_elevation"
    return translator.t(
        key,
        template=template,
        radiator=_format_length(radiator_length, translator, display_units),
        stub=_format_length(stub_length, translator, display_units),
        gap=_format_length(folded_gap, translator, display_units),
        spacing=_format_length(spacing_m, translator, display_units),
        feed=_format_length(feed_offset_m, translator, display_units),
        base=_format_length(base_height_m, translator, display_units),
    )


def _zepp_summary(context: SummaryContext) -> str | None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    max_z = context.max_z
    label = context.label
    parts = context.parts
    radiator = next((wire for wire in model.wires if wire.id == ZEPP_RADIATOR_ID), None)
    stub = next((wire for wire in model.wires if wire.id == ZEPP_MATCHING_FEED_ID), None)
    open_stub = next((wire for wire in model.wires if wire.id == ZEPP_MATCHING_OPEN_ID), None)
    if radiator is not None and stub is not None and open_stub is not None:
        spacing_m = math.hypot(
            open_stub.start.x_m - stub.start.x_m,
            open_stub.start.y_m - stub.start.y_m,
        )
        impedance_ohm = parallel_wire_impedance_ohm(spacing_m, stub.radius_m)
        return translator.t(
            "geometry.zepp_summary",
            template=label,
            radiator=_format_length(radiator.length_m, translator, display_units),
            stub=_format_length(stub.length_m, translator, display_units),
            spacing=_format_length(spacing_m, translator, display_units),
            impedance=f"{impedance_ohm:.0f}",
        )
    parts.extend(
        [
            f"{len(model.wires)} {translator.t_plural('geometry.wires', len(model.wires))}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(max_z, translator, display_units)}",
        ]
    )
    return None


def _ringo_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    parts = context.parts
    if isinstance(parameters, RingoParameters):
        radiator_length = parameters.radiator_height_m
        ring_diameter = parameters.ring_diameter_m
        ring_height = parameters.ring_height_m
    else:
        radiator_wire = next(
            (wire for wire in model.wires if wire.id == "radiator"),
            max(
                model.wires,
                key=lambda wire: abs(wire.end.z_m - wire.start.z_m),
                default=None,
            ),
        )
        radiator_length = radiator_wire.length_m if radiator_wire else 0.0
        xs = [point.x_m for wire in model.wires for point in (wire.start, wire.end)]
        ys = [point.y_m for wire in model.wires for point in (wire.start, wire.end)]
        ring_diameter = max(max(xs) - min(xs), max(ys) - min(ys))
        ring_wires = [wire for wire in model.wires if wire.id.startswith("ring-")]
        ring_height = min(wire.start.z_m for wire in ring_wires) if ring_wires else 0.0
    parts.extend(
        [
            f"{translator.t('geometry.radiator').lower()} "
            f"{_format_length(radiator_length, translator, display_units)}",
            f"{translator.t('geometry.diameter').lower()} "
            f"{_format_length(ring_diameter, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(ring_height, translator, display_units)}",
        ]
    )


def _flower_pot_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    parts = context.parts
    if isinstance(parameters, FlowerPotParameters):
        top_length = parameters.top_length_m
        bottom_length = parameters.bottom_length_m
        physical_total = parameters.physical_total_length_m
        electrical_total = parameters.electrical_total_length_m
        feed_height = parameters.physical_feed_height_m
        choke_height = parameters.choke_height_m
        lower_cut_height = parameters.lower_cut_height_m
        junction_height = parameters.physical_junction_height_m
        lower_tip = parameters.electrical_lower_tip_m
    else:
        top_wire = next(
            (wire for wire in model.wires if wire.id == TOP_RADIATOR_ID),
            max(model.wires, key=lambda wire: abs(wire.end.z_m - wire.start.z_m)),
        )
        bottom_wire = next(
            (wire for wire in model.wires if wire.id == BOTTOM_RADIATOR_ID),
            min(model.wires, key=lambda wire: abs(wire.end.z_m - wire.start.z_m)),
        )
        top_length = top_wire.length_m
        bottom_length = bottom_wire.length_m
        physical_total = top_length + bottom_length
        electrical_total = physical_total
        lower_cut_height = min(bottom_wire.start.z_m, bottom_wire.end.z_m)
        feed_height = lower_cut_height
        choke_height = 0.0
        junction_height = max(top_wire.start.z_m, bottom_wire.end.z_m)
        lower_tip = lower_cut_height
    parts.extend(
        [
            f"{translator.t('flower_pot.top_length').lower()} "
            f"{_format_length(top_length, translator, display_units)}",
            f"{translator.t('flower_pot.bottom_length').lower()} "
            f"{_format_length(bottom_length, translator, display_units)}",
            f"{translator.t('field.length').lower()} "
            f"{_format_length(physical_total, translator, display_units)}",
            f"{translator.t('flower_pot.electrical_total').lower()} "
            f"{_format_length(electrical_total, translator, display_units)}",
            f"{translator.t('geometry.feed_height').lower()} "
            f"{_format_length(feed_height, translator, display_units)}",
            f"{translator.t('geometry.choke_height').lower()} "
            f"{_format_length(choke_height, translator, display_units)}",
            f"{translator.t('flower_pot.lower_cut_height').lower()} "
            f"{_format_length(lower_cut_height, translator, display_units)}",
            f"{translator.t('flower_pot.junction_height').lower()} "
            f"{_format_length(junction_height, translator, display_units)}",
            f"{translator.t('flower_pot.electrical_lower_tip').lower()} "
            f"{_format_length(lower_tip, translator, display_units)}",
            translator.t("flower_pot.choke_note"),
        ]
    )


def _scv_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    max_z = context.max_z
    parts = context.parts
    if isinstance(parameters, ScvParameters):
        horizontal_length = parameters.horizontal_length_m
        vertical_height = parameters.vertical_height_m
        vertical_count = parameters.vertical_count
    else:
        verticals = tuple(
            wire
            for wire in model.wires
            if math.hypot(
                wire.end.x_m - wire.start.x_m,
                wire.end.y_m - wire.start.y_m,
            )
            <= 1e-9
        )
        vertical_count = len(verticals)
        bases = [
            (point.x_m, point.y_m)
            for wire in verticals
            for point in (wire.start, wire.end)
            if math.isclose(point.z_m, min_z, abs_tol=1e-6)
        ]
        horizontal_length = max(
            (
                math.hypot(first[0] - second[0], first[1] - second[1])
                for first in bases
                for second in bases
            ),
            default=0.0,
        )
        vertical_height = max_z - min_z
    parts.extend(
        [
            f"{translator.t('scv.horizontal_length').lower()} "
            f"{_format_length(horizontal_length, translator, display_units)}",
            f"{translator.t('scv.vertical_height').lower()} "
            f"{_format_length(vertical_height, translator, display_units)}",
            f"{translator.t('scv.vertical_elements').lower()} {vertical_count}",
            translator.t("scv.feed_top"),
        ]
    )


def _biquad_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    max_z = context.max_z
    parts = context.parts
    if isinstance(parameters, BiquadParameters):
        loop_count = parameters.loop_count
        side = parameters.loop_side_m
        total_height = parameters.total_height_m
        base_height = parameters.base_height_m
        reflector_spacing = parameters.reflector_spacing_m
        reflector_enabled = parameters.reflector_enabled
    else:
        horizontal_heights = {
            round(wire.start.z_m, 6)
            for wire in model.wires
            if math.isclose(wire.start.z_m, wire.end.z_m, abs_tol=1e-9)
            and math.hypot(
                wire.end.x_m - wire.start.x_m,
                wire.end.y_m - wire.start.y_m,
            )
            > 1e-9
        }
        loop_count = max(0, len(horizontal_heights) - 1)
        side = max(
            math.hypot(
                wire.end.x_m - wire.start.x_m,
                wire.end.y_m - wire.start.y_m,
            )
            for wire in model.wires
        )
        total_height = max_z - min_z
        base_height = min_z
        reflector_spacing = 0.0
        reflector_enabled = False
    parts.extend(
        [
            f"{translator.t('biquad.loops').lower()} {loop_count}",
            f"{translator.t('biquad.loop_side').lower()} "
            f"{_format_length(side, translator, display_units)}",
            f"{translator.t('biquad.height').lower()} "
            f"{_format_length(total_height, translator, display_units)}",
            f"{translator.t('field.base_height').lower()} "
            f"{_format_length(base_height, translator, display_units)}",
            f"{translator.t('biquad.reflector').lower()} "
            + (
                _format_length(reflector_spacing, translator, display_units)
                if reflector_enabled
                else translator.t("biquad.reflector_off")
            ),
        ]
    )


def _beverage_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    max_z = context.max_z
    parts = context.parts
    transformer: str | None = None
    if isinstance(parameters, BeverageParameters):
        length = parameters.length_m
        height = parameters.height_m
        termination = (
            f"{parameters.termination_resistance_ohm:.1f} Ω"
            if parameters.termination_enabled
            else translator.t("beverage.termination_off")
        )
        transformer = f"{parameters.transformer_ratio:.1f}:1"
    else:
        length = max(
            math.hypot(
                wire.end.x_m - wire.start.x_m,
                wire.end.y_m - wire.start.y_m,
            )
            for wire in model.wires
        )
        height = max_z
        termination = translator.t("beverage.termination_off")
    parts.extend(
        [
            f"{translator.t('field.length').lower()} "
            f"{_format_length(length, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(height, translator, display_units)}",
            f"{translator.t('beverage.termination').lower()} {termination}",
        ]
    )
    if transformer is not None:
        parts.append(f"{translator.t('beverage.transformer').lower()} {transformer}")


def _loaded_dipole_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    parts = context.parts
    if isinstance(parameters, LoadedDipoleParameters):
        active_length = parameters.active_length_m
        total_length = parameters.total_length_m
        offset = parameters.link_offset_m
        if parameters.link_open:
            state = translator.t("loaded_dipole.state_linked")
        elif parameters.coil_active:
            q_value = parameters.coil_q
            state = translator.t(
                "loaded_dipole.state_loaded",
                inductance=parameters.loading_coil_inductance_h * 1e6,
                q="—" if q_value is None else f"{q_value:.1f}",
            )
        else:
            state = translator.t("loaded_dipole.state_plain")
    else:
        active_length = max(
            math.hypot(
                wire.end.x_m - wire.start.x_m,
                wire.end.y_m - wire.start.y_m,
                wire.end.z_m - wire.start.z_m,
            )
            for wire in model.wires
        )
        total_length = active_length
        offset = 0.0
        state = translator.t("loaded_dipole.state_plain")
    parts.extend(
        [
            f"{translator.t('loaded_dipole.active_length').lower()} "
            f"{_format_length(active_length, translator, display_units)}",
            f"{translator.t('loaded_dipole.full_length').lower()} "
            f"{_format_length(total_length, translator, display_units)}",
            f"{translator.t('loaded_dipole.link_offset').lower()} "
            f"{_format_length(offset, translator, display_units)}",
            f"{translator.t('loaded_dipole.state').lower()} {state}",
        ]
    )


def _phased_vertical_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    max_z = context.max_z
    parts = context.parts
    verticals = tuple(wire for wire in model.wires if wire.id.startswith("phased-vertical-"))
    if isinstance(parameters, PhasedVerticalParameters):
        element_count = parameters.element_count
        spacing = parameters.spacing_m
        height = parameters.height_m
        base_height = parameters.base_height_m
        phase = f"{parameters.phase_step_deg:.1f}°"
        taper = f"{parameters.amplitude_taper * 100.0:.0f}%"
        radial_count = parameters.radial_count
    else:
        element_count = len(verticals)
        spacing = 0.0
        height = max_z - min_z
        base_height = min_z
        phase = "—"
        taper = "—"
        radial_count = 0
    parts.extend(
        [
            f"{translator.t('phased_vertical.element_count').lower()} {element_count}",
            f"{translator.t('phased_vertical.spacing').lower()} "
            f"{_format_length(spacing, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(height, translator, display_units)}",
            f"{translator.t('field.base_height').lower()} "
            f"{_format_length(base_height, translator, display_units)}",
            f"{translator.t('phased_vertical.phase_step').lower()} {phase}",
            f"{translator.t('phased_vertical.amplitude_taper').lower()} {taper}",
            f"{translator.t('vertical.radial_count').lower()} {radial_count}",
        ]
    )


def _hexbeam_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    active_band = context.active_band
    parts = context.parts
    if isinstance(parameters, HexbeamParameters):
        bands = parameters.resolved_bands
        band_index = _hexbeam_band_index(parameters, active_band)
        band = bands[band_index]
        driver_half = band.driver_half_length_m
        reflector_half = band.reflector_half_length_m
        radius = parameters.band_radius_m(band)
        span = 2.0 * radius
        gap = band.tip_gap_m
        height = parameters.height_m + band.vertical_offset_m
    else:
        driver_half = max(wire.length_m for wire in model.wires)
        reflector_half = driver_half
        span = 0.0
        radius = 0.0
        gap = 0.0
        height = min_z
    if isinstance(parameters, HexbeamParameters) and len(parameters.bands) > 1:
        parts.append(f"{translator.t('hexbeam.bands').lower()} {len(parameters.bands)}")
        parts.append(f"{translator.t('hexbeam.active_band').lower()} {band.label}")
    parts.extend(
        [
            f"{translator.t('hexbeam.driver_half').lower()} "
            f"{_format_length(driver_half, translator, display_units)}",
            f"{translator.t('hexbeam.reflector_half').lower()} "
            f"{_format_length(reflector_half, translator, display_units)}",
            f"{translator.t('hexbeam.turning_radius').lower()} "
            f"{_format_length(radius, translator, display_units)}",
            f"{translator.t('hexbeam.tip_gap').lower()} "
            f"{_format_length(gap, translator, display_units)}",
            f"{translator.t('geometry.span').lower()} "
            f"{_format_length(span, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(height, translator, display_units)}",
        ]
    )


def _trap_yagi_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    parts = context.parts
    if isinstance(parameters, TrapYagiParameters):
        count = parameters.element_count
        driven = parameters.driven_length_m
        boom = parameters.boom_length_m
        inset = parameters.trap_inset_m
        trap = f"{parameters.trap_frequency_hz / 1_000_000.0:.3f} MHz"
        height = parameters.height_m
    else:
        count = len(model.wires)
        driven = max(wire.length_m for wire in model.wires)
        xs = [point.x_m for wire in model.wires for point in (wire.start, wire.end)]
        boom = max(xs) - min(xs)
        inset = 0.0
        trap = "—"
        height = min_z
    parts.extend(
        [
            f"{translator.t('geometry.elements').lower()} {count}",
            f"{translator.t('trap_yagi.driven_length').lower()} "
            f"{_format_length(driven, translator, display_units)}",
            f"{translator.t('geometry.boom_length').lower()} "
            f"{_format_length(boom, translator, display_units)}",
            f"{translator.t('trap_yagi.trap_inset').lower()} "
            f"{_format_length(inset, translator, display_units)}",
            f"{translator.t('trap_yagi.trap_frequency').lower()} {trap}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(height, translator, display_units)}",
        ]
    )


def _discone_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    max_z = context.max_z
    parts = context.parts
    if isinstance(parameters, DisconeParameters):
        count = parameters.wire_count
        cone_height = parameters.cone_height_m
        cone_radius = parameters.cone_radius_m
        disc_radius = parameters.disc_radius_m
        base_height = parameters.base_height_m
        top_height = parameters.top_height_m
    else:
        count = 0
        cone_height = max_z - min_z
        cone_radius = max(math.hypot(wire.end.x_m, wire.end.y_m) for wire in model.wires)
        disc_radius = cone_radius
        base_height = min_z
        top_height = max_z
    parts.extend(
        [
            f"{translator.t('discone.wire_count').lower()} {count}",
            f"{translator.t('discone.cone_height').lower()} "
            f"{_format_length(cone_height, translator, display_units)}",
            f"{translator.t('discone.cone_radius').lower()} "
            f"{_format_length(cone_radius, translator, display_units)}",
            f"{translator.t('discone.disc_radius').lower()} "
            f"{_format_length(disc_radius, translator, display_units)}",
            f"{translator.t('field.base_height').lower()} "
            f"{_format_length(base_height, translator, display_units)}",
            f"{translator.t('geometry.top_height').lower()} "
            f"{_format_length(top_height, translator, display_units)}",
        ]
    )


def _terminated_loop_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    max_z = context.max_z
    parts = context.parts
    if isinstance(parameters, TerminatedLoopParameters):
        variant_name = parameters.variant.value
        width = parameters.width_m
        bottom = parameters.bottom_height_m
        top = parameters.height_m
        termination = f"{parameters.termination_resistance_ohm:g} Ω"
        if parameters.termination_reactance_ohm:
            termination += f" {parameters.termination_reactance_ohm:+g} jΩ"
        transformer = format_impedance_ratio(parameters.transformer_ratio)
    else:
        variant_name = "terminated_loop"
        xs = [point.x_m for wire in model.wires for point in (wire.start, wire.end)]
        width = max(xs) - min(xs)
        bottom = min_z
        top = max_z
        termination = "—"
        transformer = "—"
    parts.extend(
        [
            f"{translator.t('terminated_loop.variant').lower()} {variant_name}",
            f"{translator.t('terminated_loop.width').lower()} "
            f"{_format_length(width, translator, display_units)}",
            f"{translator.t('terminated_loop.bottom_height').lower()} "
            f"{_format_length(bottom, translator, display_units)}",
            f"{translator.t('terminated_loop.top_height').lower()} "
            f"{_format_length(top, translator, display_units)}",
            f"{translator.t('terminated_loop.termination').lower()} {termination}",
            f"{translator.t('field.transformer_ratio').lower()} {transformer}",
        ]
    )


def _phased_beam_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    parts = context.parts
    if isinstance(parameters, PhasedBeamParameters):
        variant_name = parameters.variant.value
        forward = parameters.forward_length_m
        rear_length = parameters.rear_length_m
        spacing = parameters.spacing_m
        height = parameters.height_m
        polarization = parameters.polarization.value
        phase_z0 = parameters.phase_line_impedance_ohm
        phase_length = parameters.phase_line_length_m
    else:
        variant_name = "phased_beam"
        lengths = sorted(wire.length_m for wire in model.wires)
        forward = lengths[-1] if lengths else 0.0
        rear_length = lengths[0] if lengths else 0.0
        spacing = 0.0
        height = min_z
        polarization = "—"
        phase_z0 = None
        phase_length = None
    parts.extend(
        [
            f"{translator.t('phased_beam.variant').lower()} {variant_name}",
            f"{translator.t('phased_beam.forward_length').lower()} "
            f"{_format_length(forward, translator, display_units)}",
            f"{translator.t('phased_beam.rear_length').lower()} "
            f"{_format_length(rear_length, translator, display_units)}",
            f"{translator.t('field.spacing').lower()} "
            f"{_format_length(spacing, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(height, translator, display_units)}",
            f"{translator.t('field.polarization').lower()} {polarization}",
        ]
    )
    if phase_z0 is not None and phase_length is not None:
        parts.append(
            f"{translator.t('phased_beam.phase_line_impedance').lower()} "
            f"{phase_z0:.1f} Ω · {translator.t('phased_beam.phase_line_length').lower()} "
            f"{_format_length(phase_length, translator, display_units)}"
        )


def _quagi_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    parts = context.parts
    if isinstance(parameters, QuagiParameters):
        element_count = parameters.element_count
        director_count = parameters.director_count
        reflector_side = parameters.reflector_side_m
        driven_side = parameters.driven_side_m
        spacing = parameters.driven_position_m
        height = parameters.height_m
        boom = parameters.boom_length_m
        polarization = parameters.polarization.value
    else:
        element_count = len(model.wires)
        director_count = max(element_count - 2, 0)
        reflector_side = max(
            (
                math.hypot(wire.end.y_m - wire.start.y_m, wire.end.z_m - wire.start.z_m)
                for wire in model.wires
            ),
            default=0.0,
        )
        driven_side = reflector_side
        spacing = 0.0
        height = min_z
        boom = 0.0
        polarization = "—"
    parts.extend(
        [
            f"{translator.t('geometry.elements').lower()} {element_count}",
            f"{translator.t('quagi.directors').lower()} {director_count}",
            f"{translator.t('quagi.reflector_side').lower()} "
            f"{_format_length(reflector_side, translator, display_units)}",
            f"{translator.t('quagi.driven_side').lower()} "
            f"{_format_length(driven_side, translator, display_units)}",
            f"{translator.t('quagi.driven_position').lower()} "
            f"{_format_length(spacing, translator, display_units)}",
            f"{translator.t('geometry.boom_length').lower()} "
            f"{_format_length(boom, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(height, translator, display_units)}",
            f"{translator.t('field.polarization').lower()} {polarization}",
        ]
    )


def _quad_beam_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    parts = context.parts
    if isinstance(parameters, QuadBeamParameters):
        element_count = parameters.element_count
        driven_side = parameters.loop_side_m
        reflector_side = parameters.reflector_side_m
        director_side = parameters.director_side_m
        spacing = parameters.reflector_spacing_m
        director_spacing = parameters.director_spacing_m
        height = parameters.height_m
        boom = parameters.boom_length_m
    else:
        element_count = 2
        driven_side = max(
            math.hypot(
                wire.end.x_m - wire.start.x_m,
                wire.end.y_m - wire.start.y_m,
            )
            for wire in model.wires
        )
        reflector_side = driven_side
        director_side = driven_side
        spacing = 0.0
        director_spacing = 0.0
        height = min_z
        boom = 0.0
    parts.extend(
        [
            f"{translator.t('quad_beam.element_count').lower()} {element_count}",
            f"{translator.t('quad_beam.loop_side').lower()} "
            f"{_format_length(driven_side, translator, display_units)}",
            f"{translator.t('quad_beam.reflector_spacing').lower()} "
            f"{_format_length(spacing, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(height, translator, display_units)}",
            f"{translator.t('geometry.boom_length').lower()} "
            f"{_format_length(boom, translator, display_units)}",
        ]
    )
    if element_count == 3:
        parts.append(
            f"{translator.t('quad_beam.director_spacing').lower()} "
            f"{_format_length(director_spacing, translator, display_units)}"
        )
        parts.append(
            f"{translator.t('quad_beam.director_scale').lower()} {director_side / driven_side:.3f}"
        )
    parts.append(
        f"{translator.t('quad_beam.reflector_scale').lower()} {reflector_side / driven_side:.3f}"
    )


def _log_periodic_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    parts = context.parts
    if isinstance(parameters, LogPeriodicParameters):
        element_count = parameters.element_count
        boom_m = parameters.boom_length_m
        longest_m = parameters.longest_element_length_m
        shortest_m = parameters.shortest_element_length_m
        phase_line_z0 = parameters.phase_line_impedance_ohm
    else:
        element_count = len(model.wires)
        centers = [_wire_point(wire, 0.5) for wire in model.wires]
        boom_m = (
            max(center.x_m for center in centers) - min(center.x_m for center in centers)
            if centers
            else 0.0
        )
        longest_m = max((wire.length_m for wire in model.wires), default=0.0)
        shortest_m = min((wire.length_m for wire in model.wires), default=0.0)
        phase_line_z0 = 0.0
    parts.extend(
        [
            f"{translator.t('geometry.elements').lower()} {element_count}",
            f"{translator.t('geometry.boom_length').lower()} "
            f"{_format_length(boom_m, translator, display_units)}",
            f"{translator.t('log_periodic.length').lower()} "
            f"{_format_length(longest_m, translator, display_units)}"
            f"/{_format_length(shortest_m, translator, display_units)}",
            f"{translator.t('log_periodic.phase_line_impedance').lower()} {phase_line_z0:.1f} Ω",
        ]
    )


def _dual_polarization_yagi_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    max_z = context.max_z
    parts = context.parts
    if isinstance(parameters, DualPolarizationYagiParameters):
        element_count = len(parameters.yagi.elements)
        spacing_m = parameters.spacing_m
        boom_m = parameters.boom_envelope_m
        height_m = parameters.yagi.height_m
        polarization_mode = parameters.mode.value.upper()
    else:
        element_count = len(
            {wire.id.split("-", 2)[-1] for wire in model.wires if wire.id.startswith(("H-", "V-"))}
        )
        spacing_m = 0.0
        boom_m = 0.0
        height_m = max_z
        polarization_mode = "—"
    parts.extend(
        [
            f"{translator.t('dual_polarization_yagi.mode').lower()} {polarization_mode}",
            f"{translator.t('dual_polarization_yagi.spacing').lower()} "
            f"{_format_length(spacing_m, translator, display_units)}",
            f"{translator.t('geometry.elements').lower()} {element_count}",
            f"{translator.t('geometry.boom_length').lower()} "
            f"{_format_length(boom_m, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(height_m, translator, display_units)}",
        ]
    )


def _stacked_yagi_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    max_z = context.max_z
    parts = context.parts
    if isinstance(parameters, StackedYagiParameters):
        level_count = parameters.count
        spacing_m = parameters.spacing_m
        top_height_m = parameters.top_height_m
        element_count = len(parameters.yagi.elements)
        boom_m = parameters.boom_length_m
        phase = f"{parameters.phase_step_deg:.1f}°"
        amplitude = f"{parameters.amplitude_ratio:.2f}"
    else:
        level_count = len(
            {wire.id.split("-", 2)[1] for wire in model.wires if wire.id.startswith("level-")}
        )
        spacing_m = 0.0
        top_height_m = max_z
        element_count = len(
            {wire.id.split("-", 3)[-1] for wire in model.wires if wire.id.startswith("level-")}
        )
        boom_m = 0.0
        phase = "—"
        amplitude = "—"
    parts.extend(
        [
            f"{translator.t('stacked_yagi.level_count').lower()} {level_count}",
            f"{translator.t('stacked_yagi.spacing').lower()} "
            f"{_format_length(spacing_m, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(top_height_m, translator, display_units)}",
            f"{translator.t('geometry.elements').lower()} {element_count}",
            f"{translator.t('geometry.boom_length').lower()} "
            f"{_format_length(boom_m, translator, display_units)}",
            f"{translator.t('stacked_yagi.phase_step').lower()} {phase}",
            f"{translator.t('stacked_yagi.amplitude_ratio').lower()} {amplitude}",
        ]
    )


def _yagi_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    max_z = context.max_z
    parts = context.parts
    if isinstance(parameters, YagiParameters):
        positions = [element.position_m for element in parameters.elements]
        element_count = len(parameters.elements)
        boom_m = max(positions) - min(positions)
        height_m = parameters.height_m
    else:
        element_count = len(model.wires)
        boom_m = (
            _wire_point(model.wires[0], 0.5).distance_to(_wire_point(model.wires[-1], 0.5))
            if len(model.wires) >= 2
            else 0.0
        )
        height_m = max_z
    parts.extend(
        [
            f"{translator.t('geometry.elements').lower()} {element_count}",
            f"{translator.t('geometry.boom_length').lower()} "
            f"{_format_length(boom_m, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(height_m, translator, display_units)}",
        ]
    )
    if isinstance(parameters, YagiParameters) and parameters.is_tapered:
        parts.append(
            f"{translator.t('yagi.taper_summary').lower()} "
            f"{_format_length(parameters.taper_tip_length_m, translator, display_units)}"
        )
    if isinstance(parameters, YagiParameters):
        if parameters.polarization is Polarization.VERTICAL:
            parts.append(
                f"{translator.t('field.polarization').lower()} "
                f"{translator.t('orientation.vertical').lower()}"
            )
        if parameters.driven_folded:
            parts.append(
                f"{translator.t('yagi.folded_driven').lower()} "
                f"{_format_length(parameters.driven_fold_spacing_m, translator, display_units)}"
            )
        if parameters.match_type is YagiMatchType.BETA_HAIRPIN:
            parts.append(
                f"{translator.t('yagi.match_beta_hairpin').lower()} "
                f"{_format_length(parameters.match_length_m, translator, display_units)} "
                f"· {_format_length(parameters.match_spacing_m, translator, display_units)}"
            )
        if parameters.match_type is YagiMatchType.GAMMA:
            parts.append(
                translator.t(
                    "yagi.gamma_scene_summary",
                    rod=_format_length(
                        parameters.match_length_m,
                        translator,
                        display_units,
                    ),
                    spacing=_format_length(
                        parameters.match_spacing_m,
                        translator,
                        display_units,
                    ),
                    diameter=_format_length(
                        parameters.match_rod_diameter_m,
                        translator,
                        display_units,
                    ),
                    capacitance=f"{parameters.match_capacitance_f * 1e12:.3f}",
                )
            )


def _moxon_summary(context: SummaryContext, parameters: MoxonParameters) -> None:
    translator = context.translator
    display_units = context.display_units
    parts = context.parts
    parts.extend(
        [
            f"{translator.t('geometry.width').lower()} "
            f"{_format_length(parameters.width_m, translator, display_units)}",
            f"{translator.t('geometry.depth').lower()} "
            f"{_format_length(parameters.depth_m, translator, display_units)}",
            f"{translator.t('geometry.gap').lower()} "
            f"{_format_length(parameters.gap_m, translator, display_units)}",
        ]
    )
    if parameters.polarization is Polarization.VERTICAL:
        parts.extend(
            [
                f"{translator.t('field.height').lower()} "
                f"{_format_length(parameters.height_m, translator, display_units)}",
                f"{translator.t('field.polarization').lower()} "
                f"{translator.t('orientation.vertical').lower()}",
            ]
        )


def _inverted_l_summary(context: SummaryContext, parameters: InvertedLParameters) -> None:
    translator = context.translator
    display_units = context.display_units
    parts = context.parts
    parts.extend(
        [
            f"{translator.t('inverted_l.vertical_height').lower()} "
            f"{_format_length(parameters.vertical_height_m, translator, display_units)}",
            f"{translator.t('inverted_l.horizontal_length').lower()} "
            f"{_format_length(parameters.horizontal_length_m, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(parameters.top_height_m, translator, display_units)}",
        ]
    )


def _inverted_v_summary(context: SummaryContext, parameters: InvertedVParameters) -> None:
    translator = context.translator
    display_units = context.display_units
    parts = context.parts
    parts.extend(
        [
            f"{translator.t('geometry.leg_length').lower()} "
            f"{_format_length(parameters.leg_length_m, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(parameters.apex_height_m, translator, display_units)}",
            f"{translator.t('geometry.end_height').lower()} "
            f"{_format_length(parameters.end_height_m, translator, display_units)}",
            f"{translator.t('inverted_v.included_angle').lower()} "
            f"{parameters.included_angle_deg:.1f}°",
        ]
    )


def _fan_dipole_summary(context: SummaryContext, parameters: FanDipoleParameters) -> None:
    translator = context.translator
    display_units = context.display_units
    parts = context.parts
    angles = ", ".join(f"{element.included_angle_deg:.1f}°" for element in parameters.elements)
    parts.extend(
        [
            f"{translator.t('geometry.elements').lower()} {len(parameters.elements)}",
            f"{translator.t('inverted_v.included_angle').lower()} {angles}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(parameters.apex_height_m, translator, display_units)}",
        ]
    )


def _transmission_line_doublet_summary(
    context: SummaryContext, parameters: TransmissionLineDoubletParameters
) -> None:
    translator = context.translator
    display_units = context.display_units
    parts = context.parts
    parts.extend(
        [
            f"{translator.t('field.length').lower()} "
            f"{_format_length(parameters.dipole_total_length_m, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(parameters.height_m, translator, display_units)}",
            f"{translator.t('g5rv.line_impedance').lower()} {parameters.line_impedance_ohm:g} Ω",
            f"{translator.t('g5rv.line_length').lower()} "
            f"{_format_length(parameters.line_length_m, translator, display_units)}",
        ]
    )


def _g5rv_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    max_z = context.max_z
    parts = context.parts
    longest = max(model.wires, key=lambda wire: wire.length_m, default=None)
    line = model.transmission_lines[0] if model.transmission_lines else None
    parts.extend(
        [
            f"{translator.t('field.length').lower()} "
            f"{_format_length(longest.length_m, translator, display_units)}"
            if longest is not None
            else (f"{len(model.wires)} {translator.t_plural('geometry.wires', len(model.wires))}"),
            f"{translator.t('field.height').lower()} "
            f"{_format_length(max_z, translator, display_units)}",
            f"{translator.t('g5rv.line_impedance').lower()} {line.characteristic_impedance_ohm:g} Ω"
            if line is not None
            else (f"{translator.t_plural('geometry.wires', len(model.wires))} {len(model.wires)}"),
        ]
    )


def _endfed_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    parts = context.parts
    if isinstance(parameters, EndFedParameters):
        feed_height = parameters.feed_height_m
        end_height = parameters.effective_end_height_m
    else:
        feed_wire = model.feed_wire
        feed_ratio = model.feed.offset_m / feed_wire.length_m
        feed_height = feed_wire.start.z_m + (feed_wire.end.z_m - feed_wire.start.z_m) * feed_ratio
        end_height = max(
            feed_wire.start.z_m,
            feed_wire.end.z_m,
        )
    wire_length_m = (
        parameters.length_m if isinstance(parameters, EndFedParameters) else model.wires[0].length_m
    )
    parts.extend(
        [
            f"{translator.t('geometry.wire_length').lower()} "
            f"{_format_length(wire_length_m, translator, display_units)}",
            f"{translator.t('geometry.feed_height').lower()} "
            f"{_format_length(feed_height, translator, display_units)}",
        ]
    )
    if isinstance(parameters, EndFedParameters) and parameters.bend_active:
        vertical_text = _format_length(
            parameters.bend_vertical_length_m,
            translator,
            display_units,
        )
        horizontal_text = _format_length(
            parameters.bend_horizontal_length_m,
            translator,
            display_units,
        )
        top_text = _format_length(
            parameters.bend_top_height_m,
            translator,
            display_units,
        )
        parts.extend(
            [
                f"{translator.t('endfed.bend_vertical').lower()} {vertical_text}",
                f"{translator.t('endfed.bend_horizontal').lower()} {horizontal_text}",
                f"{translator.t('geometry.top_height').lower()} {top_text}",
            ]
        )
    else:
        parts.append(
            f"{translator.t('geometry.end_height').lower()} "
            f"{_format_length(end_height, translator, display_units)}"
        )
    if isinstance(parameters, EndFedParameters) and parameters.feed_section_active:
        parts.append(
            f"{translator.t('endfed.feed_section').lower()} "
            f"{_format_length(parameters.feed_section_length_m, translator, display_units)}"
        )
    if isinstance(parameters, EndFedParameters) and parameters.installation_return_active:
        installation_return_length_m = parameters.installation_return_length_m
        parts.append(
            f"{translator.t('endfed.installation_return').lower()} "
            f"{_format_length(installation_return_length_m, translator, display_units)}"
        )
    if isinstance(parameters, EndFedParameters) and parameters.coil_active:
        parts.append(
            f"{translator.t('endfed.loading_coil').lower()} "
            f"{parameters.loading_coil_inductance_h * 1e6:.1f} µH @ "
            f"{_format_length(parameters.loading_coil_offset_m, translator, display_units)}"
        )


def _ocfd_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    max_z = context.max_z
    parts = context.parts
    if isinstance(parameters, OCFDParameters):
        length_m = parameters.total_length_m
        feed_offset = parameters.feed_offset_m
        height_m = parameters.height_m
    else:
        wire = model.wires[0]
        length_m = wire.length_m
        feed_offset = (
            wire.length_m * model.feed.offset_m / wire.length_m if wire.length_m > 0.0 else 0.0
        )
        height_m = max_z
    parts.extend(
        [
            f"{translator.t('field.length').lower()} "
            f"{_format_length(length_m, translator, display_units)}",
            f"{translator.t('geometry.feed_offset').lower()} "
            f"{_format_length(feed_offset, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(height_m, translator, display_units)}",
        ]
    )


def _eggbeater_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    max_z = context.max_z
    parts = context.parts
    if isinstance(parameters, EggbeaterParameters):
        variant_name = parameters.variant_name
        frequency_text = f"{parameters.frequency_hz / 1e6:.3f} MHz"
        height_m = parameters.height_m
        top_height = parameters.top_height_m
        crossing = parameters.crossing_separation_m
        if parameters.is_eggbeater:
            geometry_parts = [
                f"{translator.t('eggbeater.loop_circumference').lower()} "
                f"{_format_length(parameters.loop_circumference_m, translator, display_units)}",
                f"{translator.t('eggbeater.loop_diameter').lower()} "
                f"{_format_length(parameters.loop_diameter_m, translator, display_units)}",
            ]
            if parameters.reflector_enabled:
                radial_length_text = _format_length(
                    parameters.reflector_radial_length_m,
                    translator,
                    display_units,
                )
                geometry_parts.append(
                    f"{translator.t('geometry.radials').lower()} "
                    f"{parameters.reflector_radial_count} x {radial_length_text}"
                )
            else:
                geometry_parts.append(
                    f"{translator.t('eggbeater.reflector_enabled').lower()} "
                    f"{translator.t('eggbeater.none')}"
                )
        else:
            geometry_parts = [
                f"{translator.t('eggbeater.dipole_length').lower()} "
                f"{_format_length(parameters.dipole_length_m, translator, display_units)}",
                f"{translator.t('eggbeater.phase_line_electrical_length').lower()} "
                f"{parameters.phase_line_electrical_length_deg:g}° / "
                f"{parameters.phase_line_impedance_ohm:g} Ω",
            ]
    else:
        variant_name = "Eggbeater"
        frequency_text = f"{model.design_frequency_hz / 1e6:.3f} MHz"
        height_m = min_z
        top_height = max_z
        crossing = 0.0
        geometry_parts = [
            f"{len(model.wires)} {translator.t_plural('geometry.wires', len(model.wires))}"
        ]
    parts.extend(
        [
            f"{translator.t('eggbeater.variant').lower()} {variant_name}",
            f"{translator.t('field.frequency').lower()} {frequency_text}",
            f"{translator.t('eggbeater.height').lower()} "
            f"{_format_length(height_m, translator, display_units)}",
            f"{translator.t('geometry.top_height').lower()} "
            f"{_format_length(top_height, translator, display_units)}",
            f"{translator.t('eggbeater.crossing_separation').lower()} "
            f"{_format_length(crossing, translator, display_units)}",
            *geometry_parts,
        ]
    )


def _trapped_vertical_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    max_z = context.max_z
    parts = context.parts
    if isinstance(parameters, TrappedVerticalParameters):
        bands_text = ", ".join(
            f"{frequency / 1e6:.3f} MHz" for frequency in parameters.band_frequencies_hz
        )
        radiator_height = parameters.radiator_height_m
        base_height = parameters.base_height_m
        trap_count = len(parameters.traps)
        radial_count = parameters.radial_count
    else:
        bands_text = f"{model.design_frequency_hz / 1e6:.3f} MHz"
        radiator_height = max_z - min_z
        base_height = min_z
        trap_count = len(model.loads)
        radial_count = sum(
            1 for wire in model.wires if wire.id.startswith(TRAPPED_VERTICAL_RADIAL_PREFIX)
        )
    parts.extend(
        [
            f"{translator.t('trapped_vertical.bands_short').lower()} {bands_text}",
            f"{translator.t('trapped_vertical.radiator_height').lower()} "
            f"{_format_length(radiator_height, translator, display_units)}",
            f"{translator.t('field.base_height').lower()} "
            f"{_format_length(base_height, translator, display_units)}",
            f"{translator.t('geometry.traps').lower()} {trap_count}",
            f"{translator.t('geometry.radials').lower()} {radial_count}",
        ]
    )
    if isinstance(parameters, TrappedVerticalParameters):
        if parameters.loading_coil_enabled:
            parts.append(
                f"{translator.t('vertical.loading_coil').lower()} "
                f"{parameters.loading_coil_inductance_h * 1e6:.3f} µH @ "
                f"{_format_length(parameters.loading_coil_offset_m, translator, display_units)}"
            )
        if parameters.top_hat_enabled:
            parts.append(
                f"{translator.t('vertical.top_hat').lower()} "
                f"{parameters.top_hat_wire_count} x "
                f"{_format_length(parameters.top_hat_radius_m, translator, display_units)}"
            )


def _vertical_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    min_z = context.min_z
    max_z = context.max_z
    parts = context.parts
    if isinstance(parameters, VerticalParameters):
        height_m = parameters.height_m
        base_height = parameters.base_height_m
        radial_count = parameters.radial_count
        radial_length = parameters.radial_length_m
    else:
        height_m = max_z - min_z
        base_height = min_z
        radial_wires = [wire for wire in model.wires if wire.id.startswith("radial-")]
        radial_count = len(radial_wires)
        radial_length = max((wire.length_m for wire in radial_wires), default=0.0)
    parts.extend(
        [
            f"{translator.t('field.height').lower()} "
            f"{_format_length(height_m, translator, display_units)}",
            f"{translator.t('field.base_height').lower()} "
            f"{_format_length(base_height, translator, display_units)}",
        ]
    )
    if radial_count:
        parts.append(
            f"{translator.t('geometry.radials').lower()} {radial_count} x "
            f"{_format_length(radial_length, translator, display_units)}"
        )
    if (
        isinstance(parameters, VerticalParameters)
        and parameters.radial_count
        and parameters.radial_droop_deg > 0.0
    ):
        tip_height = _format_length(
            parameters.radial_tip_height_m,
            translator,
            display_units,
        )
        parts.extend(
            [
                f"{translator.t('vertical.radial_droop').lower()} "
                f"{parameters.radial_droop_deg:.1f}°",
                f"{translator.t('vertical.radial_tip_height').lower()} {tip_height}",
            ]
        )
    if isinstance(parameters, VerticalParameters) and parameters.loading_coil_enabled:
        parts.append(
            f"{translator.t('vertical.loading_coil').lower()} "
            f"{parameters.loading_coil_inductance_h * 1e6:.3f} µH @ "
            f"{_format_length(parameters.loading_coil_offset_m, translator, display_units)}"
        )
    if isinstance(parameters, VerticalParameters) and parameters.top_hat_enabled:
        parts.append(
            f"{translator.t('vertical.top_hat').lower()} "
            f"{parameters.top_hat_wire_count} x "
            f"{_format_length(parameters.top_hat_radius_m, translator, display_units)}"
        )


def _t2fd_summary(context: SummaryContext, parameters: T2FDParameters) -> None:
    translator = context.translator
    display_units = context.display_units
    parts = context.parts
    height_label = (
        translator.t("field.base_height")
        if parameters.orientation.value == "vertical"
        else translator.t("field.height")
    )
    parts.extend(
        [
            f"{translator.t('t2fd.length').lower()} "
            f"{_format_length(parameters.length_m, translator, display_units)}",
            f"{translator.t('t2fd.spacing').lower()} "
            f"{_format_length(parameters.spacing_m, translator, display_units)}",
            f"{translator.t('t2fd.termination').lower()} "
            f"{parameters.termination_resistance_ohm:g} Ω",
            f"{height_label.lower()} "
            f"{_format_length(parameters.height_m, translator, display_units)}",
        ]
    )


def _trap_dipole_summary(context: SummaryContext, parameters: TrapDipoleParameters) -> None:
    translator = context.translator
    display_units = context.display_units
    parts = context.parts
    height_label = (
        translator.t("field.base_height")
        if parameters.orientation.value == "vertical"
        else translator.t("field.height")
    )
    parts.extend(
        [
            f"{translator.t('geometry.total_length').lower()} "
            f"{_format_length(parameters.total_length_m, translator, display_units)}",
            f"{translator.t('geometry.center').lower()} "
            f"{_format_length(parameters.inner_length_m, translator, display_units)}",
            f"{translator.t('geometry.traps').lower()} 2",
            f"{height_label.lower()} "
            f"{_format_length(parameters.height_m, translator, display_units)}",
        ]
    )


def _dipole_summary(context: SummaryContext, parameters: DipoleParameters) -> None:
    translator = context.translator
    display_units = context.display_units
    max_z = context.max_z
    parts = context.parts
    notes = context.notes
    height_value = parameters.height_m if parameters.orientation.value == "horizontal" else max_z
    parts.extend(
        [
            f"{translator.t('field.length').lower()} "
            f"{_format_length(parameters.total_length_m, translator, display_units)}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(height_value, translator, display_units)}",
        ]
    )
    if parameters.sag_m > 0.0:
        parts.append(
            f"{translator.t('field.sag').lower()} "
            f"{_format_length(parameters.sag_m, translator, display_units)}"
        )
        notes.append(
            translator.t(
                "geometry.sag_note",
                segments=SAG_SEGMENTS,
            )
        )


def _generic_summary(context: SummaryContext) -> None:
    translator = context.translator
    display_units = context.display_units
    model = context.model
    parameters = context.parameters
    max_z = context.max_z
    parts = context.parts
    notes = context.notes
    parts.extend(
        [
            f"{len(model.wires)} {translator.t_plural('geometry.wires', len(model.wires))}",
            f"{translator.t('field.height').lower()} "
            f"{_format_length(max_z, translator, display_units)}",
        ]
    )
    if isinstance(parameters, CustomAntennaParameters):
        notes.append(translator.t("geometry.arbitrary_geometry"))


def _finish_summary(context: SummaryContext) -> str:
    mode = context.mode
    translator = context.translator
    model = context.model
    min_z = context.min_z
    max_z = context.max_z
    notes = context.notes
    label = context.label
    plan_label = context.plan_label
    parts = context.parts
    if (
        mode is GeometryViewMode.ELEVATION
        and abs(max_z - min_z) < 1e-9
        and len(model.wires) > 1
        and translator.t("geometry.front_overlap") not in notes
    ):
        notes.append(translator.t("geometry.front_overlap"))
    if mode is GeometryViewMode.PLAN:
        label = plan_label
    if notes:
        return f"{label} · " + " · ".join([*parts, *notes])
    return f"{label} · " + " · ".join(parts)
