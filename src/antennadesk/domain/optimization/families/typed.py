# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Optimizer descriptors for the remaining first-class typed families."""

from __future__ import annotations

import math
from collections.abc import Mapping
from dataclasses import replace

from ...antennas.antenna import AntennaModel
from ...antennas.beverage import BeverageParameters
from ...antennas.biquad import BiquadParameters
from ...antennas.design import AntennaDesignParameters
from ...antennas.discone import DisconeParameters
from ...antennas.eggbeater import EggbeaterParameters
from ...antennas.endfed import (
    ENDFED_LOADING_COIL_SECTION_LENGTH_M,
    EndFedParameters,
    EndFedPreset,
    endfed_segmentation_overrides,
)
from ...antennas.fan_dipole import FanDipoleParameters, FanElement
from ...antennas.flower_pot import FlowerPotParameters
from ...antennas.folded_dipole import FoldedDipoleParameters
from ...antennas.hexbeam import (
    HexbeamBand,
    HexbeamGeometryError,
    HexbeamParameters,
    hexbeam_frame_geometry,
)
from ...antennas.inverted_l import InvertedLParameters
from ...antennas.inverted_v import InvertedVParameters
from ...antennas.j_pole import JPoleParameters
from ...antennas.loaded_dipole import LoadedDipoleParameters
from ...antennas.loop import LoopParameters
from ...antennas.matching_network import LNetwork, MatchingNetwork, PiNetwork, TNetwork
from ...antennas.moxon import (
    MOXON_GAP_MAX_DEPTH_RATIO,
    MOXON_GAP_MAX_WAVELENGTH_RATIO,
    MOXON_GAP_MAX_WIDTH_RATIO,
    MOXON_GAP_MIN_DEPTH_RATIO,
    MOXON_GAP_MIN_WAVELENGTH_RATIO,
    MOXON_GAP_MIN_WIDTH_RATIO,
    MoxonGeometryIssueKind,
    MoxonParameters,
    validate_moxon_geometry,
)
from ...antennas.ocfd import OCFDParameters
from ...antennas.phased_beam import PhasedBeamParameters
from ...antennas.phased_vertical import PhasedVerticalParameters
from ...antennas.quad_beam import QuadBeamParameters
from ...antennas.quagi import QuagiDirector, QuagiParameters
from ...antennas.ringo import RingoParameters
from ...antennas.t2fd import T2FDParameters
from ...antennas.terminated_loop import (
    TERMINATED_LOOP_MAX_WIRE_LENGTH_LAMBDA,
    TerminatedLoopParameters,
)
from ...antennas.transmission_line_doublet import TransmissionLineDoubletParameters
from ...antennas.trap_dipole import TrapDipoleParameters
from ...antennas.trap_yagi import TrapYagiParameters
from ...antennas.trapped_vertical import (
    TrappedVerticalParameters,
    TrappedVerticalRadialGroup,
    TrappedVerticalTrap,
)
from ...antennas.vertical import MAX_RADIALS, MAX_TOP_HAT_WIRES
from ...antennas.zepp import ZeppParameters
from ...common import units
from ..constraints import ConstraintViolation
from ..descriptor import (
    AntennaOptimizerDescriptor,
    FamilyOptimizationObjective,
    ParameterBuilder,
    ParameterValidator,
    StructuralSegmentation,
)
from ..variables import OptimizationVariable, VariableKind
from .common import (
    COMMON_OBJECTIVES,
    around,
    collect,
    conductor_floor_m,
    non_negative_violation,
    positive_violation,
    radius_around,
    relative_step,
    violation,
)


def _length(
    name: str,
    label_key: str,
    group: str,
    value: float,
    fraction: float = 0.2,
    minimum: float = 1e-6,
    maximum: float | None = None,
) -> OptimizationVariable:
    low, high = around(value, fraction, minimum=minimum, maximum=maximum)
    return OptimizationVariable(
        name,
        label_key,
        group,
        low,
        high,
        step=relative_step(low, high),
    )


def _radius(value: float) -> OptimizationVariable:
    low, high = radius_around(value)
    return OptimizationVariable(
        "wire_radius_m",
        "field.wire_radius",
        "optimize.group.conductor",
        low,
        high,
        unit="radius",
        step=0.0001,
    )


def _choice_ratio(name: str, label_key: str, value: float) -> OptimizationVariable:
    choices = tuple(sorted({value, 1.0, 4.0, 6.0, 9.0, 16.0, 49.0}))
    return OptimizationVariable(
        name,
        label_key,
        "optimize.group.loads",
        choices[0],
        choices[-1],
        kind=VariableKind.CHOICE,
        unit="ratio",
        choices=choices,
    )


_DESIGN_NETWORK_COMPONENT_META: dict[str, tuple[str, str, float, float]] = {
    "series_inductance_h": (
        "endfed.design_matching_series_l",
        "H",
        1e-9,
        1e-12,
    ),
    "series_capacitance_f": (
        "endfed.design_matching_series_c",
        "F",
        1e-12,
        1e-15,
    ),
    "shunt_inductance_h": (
        "endfed.design_matching_shunt_l",
        "H",
        1e-9,
        1e-12,
    ),
    "shunt_capacitance_f": (
        "endfed.design_matching_shunt_c",
        "F",
        1e-12,
        1e-15,
    ),
    "input_shunt_inductance_h": (
        "endfed.design_matching_input_shunt_l",
        "H",
        1e-9,
        1e-12,
    ),
    "input_shunt_capacitance_f": (
        "endfed.design_matching_input_shunt_c",
        "F",
        1e-12,
        1e-15,
    ),
    "output_shunt_inductance_h": (
        "endfed.design_matching_output_shunt_l",
        "H",
        1e-9,
        1e-12,
    ),
    "output_shunt_capacitance_f": (
        "endfed.design_matching_output_shunt_c",
        "F",
        1e-12,
        1e-15,
    ),
    "input_series_inductance_h": (
        "endfed.design_matching_input_series_l",
        "H",
        1e-9,
        1e-12,
    ),
    "input_series_capacitance_f": (
        "endfed.design_matching_input_series_c",
        "F",
        1e-12,
        1e-15,
    ),
    "output_series_inductance_h": (
        "endfed.design_matching_output_series_l",
        "H",
        1e-9,
        1e-12,
    ),
    "output_series_capacitance_f": (
        "endfed.design_matching_output_series_c",
        "F",
        1e-12,
        1e-15,
    ),
}


def _design_network_fields(network: MatchingNetwork) -> tuple[str, ...]:
    if isinstance(network, LNetwork):
        return (
            "series_inductance_h",
            "series_capacitance_f",
            "shunt_inductance_h",
            "shunt_capacitance_f",
        )
    if isinstance(network, PiNetwork):
        return (
            "input_shunt_inductance_h",
            "input_shunt_capacitance_f",
            "series_inductance_h",
            "series_capacitance_f",
            "output_shunt_inductance_h",
            "output_shunt_capacitance_f",
        )
    if isinstance(network, TNetwork):
        return (
            "input_series_inductance_h",
            "input_series_capacitance_f",
            "shunt_inductance_h",
            "shunt_capacitance_f",
            "output_series_inductance_h",
            "output_series_capacitance_f",
        )
    return ()


def _descriptor(
    key: str,
    variables: tuple[OptimizationVariable, ...],
    initial: Mapping[str, float],
    build_parameters: ParameterBuilder,
    validate: ParameterValidator,
    default_objective: FamilyOptimizationObjective = FamilyOptimizationObjective.TARGET_IMPEDANCE,
    *,
    supports_boom_constraint: bool = False,
    context_note_key: str | None = None,
    structural_segmentation: StructuralSegmentation | None = None,
    recommends_bound_hits: bool = True,
    objectives: frozenset[FamilyOptimizationObjective] = COMMON_OBJECTIVES,
) -> AntennaOptimizerDescriptor:
    return AntennaOptimizerDescriptor(
        key=key,
        variables=variables,
        initial_values=initial,
        build_parameters=build_parameters,
        validate=validate,
        objectives=objectives,
        default_objective=default_objective,
        supports_boom_constraint=supports_boom_constraint,
        context_note_key=context_note_key,
        structural_segmentation=structural_segmentation,
        recommends_bound_hits=recommends_bound_hits,
    )


def folded_dipole_descriptor(parameters: FoldedDipoleParameters) -> AntennaOptimizerDescriptor:
    variables = (
        _length(
            "total_length_m",
            "field.length",
            "optimize.group.geometry",
            parameters.total_length_m,
            0.15,
        ),
        _length(
            "height_m",
            "field.base_height" if parameters.orientation.value == "vertical" else "field.height",
            "optimize.group.geometry",
            parameters.height_m,
            0.25,
            0.0,
        ),
        _length(
            "spacing_m",
            "field.spacing",
            "optimize.group.geometry",
            parameters.spacing_m,
            0.5,
            conductor_floor_m(parameters.wire_radius_m),
        ),
        _radius(parameters.wire_radius_m),
        _choice_ratio(
            "transformer_ratio",
            "field.transformer_ratio",
            parameters.transformer_ratio,
        ),
    )
    initial = {
        "total_length_m": parameters.total_length_m,
        "height_m": parameters.height_m,
        "spacing_m": parameters.spacing_m,
        "wire_radius_m": parameters.wire_radius_m,
        "transformer_ratio": parameters.transformer_ratio,
    }

    def build(values: Mapping[str, float]) -> FoldedDipoleParameters:
        return replace(
            parameters,
            total_length_m=values["total_length_m"],
            height_m=values["height_m"],
            spacing_m=values["spacing_m"],
            wire_radius_m=values["wire_radius_m"],
            transformer_ratio=values["transformer_ratio"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        return collect(
            positive_violation("total_length_m", values["total_length_m"]),
            non_negative_violation("height_m", values["height_m"]),
            positive_violation("spacing_m", values["spacing_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
            positive_violation("transformer_ratio", values["transformer_ratio"]),
        )

    return _descriptor(
        "folded_dipole",
        variables,
        initial,
        build,
        validate,
        context_note_key=(
            "optimize.feed_transformer.transformer_context"
            if parameters.transformer_ratio != 1.0
            else None
        ),
    )


def loop_descriptor(parameters: LoopParameters) -> AntennaOptimizerDescriptor:
    variables = (
        _length(
            "circumference_m",
            "field.circumference",
            "optimize.group.geometry",
            parameters.circumference_m,
            0.15,
        ),
        _length(
            "height_m", "field.height", "optimize.group.geometry", parameters.height_m, 0.25, 0.0
        ),
        _radius(parameters.wire_radius_m),
        _choice_ratio(
            "transformer_ratio",
            "field.transformer_ratio",
            parameters.transformer_ratio,
        ),
    )
    initial = {
        "circumference_m": parameters.circumference_m,
        "height_m": parameters.height_m,
        "wire_radius_m": parameters.wire_radius_m,
        "transformer_ratio": parameters.transformer_ratio,
    }

    def build(values: Mapping[str, float]) -> LoopParameters:
        return replace(
            parameters,
            circumference_m=values["circumference_m"],
            height_m=values["height_m"],
            wire_radius_m=values["wire_radius_m"],
            transformer_ratio=values["transformer_ratio"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        return collect(
            positive_violation("circumference_m", values["circumference_m"]),
            non_negative_violation("height_m", values["height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
            positive_violation("transformer_ratio", values["transformer_ratio"]),
        )

    return _descriptor(
        "loop",
        variables,
        initial,
        build,
        validate,
        context_note_key=(
            "optimize.feed_transformer.transformer_context"
            if parameters.transformer_ratio != 1.0
            else None
        ),
    )


def inverted_v_descriptor(parameters: InvertedVParameters) -> AntennaOptimizerDescriptor:
    angle_low = max(30.0, parameters.included_angle_deg - 20.0)
    angle_high = min(175.0, parameters.included_angle_deg + 20.0)
    variables = (
        _length(
            "leg_length_m",
            "inverted_v.leg_length",
            "optimize.group.geometry",
            parameters.leg_length_m,
            0.15,
        ),
        _length(
            "apex_height_m",
            "inverted_v.apex_height",
            "optimize.group.geometry",
            parameters.apex_height_m,
            0.25,
            0.0,
        ),
        OptimizationVariable(
            "included_angle_deg",
            "inverted_v.included_angle",
            "optimize.group.geometry",
            angle_low,
            angle_high,
            unit="deg",
            step=1.0,
        ),
        _radius(parameters.wire_radius_m),
    )
    initial = {
        "leg_length_m": parameters.leg_length_m,
        "apex_height_m": parameters.apex_height_m,
        "included_angle_deg": parameters.included_angle_deg,
        "wire_radius_m": parameters.wire_radius_m,
    }

    def build(values: Mapping[str, float]) -> InvertedVParameters:
        return replace(
            parameters,
            leg_length_m=values["leg_length_m"],
            apex_height_m=values["apex_height_m"],
            included_angle_deg=values["included_angle_deg"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        angle = values["included_angle_deg"]
        end_height = values["apex_height_m"] - values["leg_length_m"] * math.cos(
            math.radians(angle) / 2.0
        )
        return collect(
            positive_violation("leg_length_m", values["leg_length_m"]),
            non_negative_violation("apex_height_m", values["apex_height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
            None
            if 0.0 < angle < 180.0
            else violation("included_angle_deg", 1.0, "optimize.constraint.positive"),
            None
            if end_height >= 0.0
            else violation("apex_height_m", -end_height, "optimize.constraint.positive"),
        )

    return _descriptor("inverted_v", variables, initial, build, validate)


def inverted_l_descriptor(parameters: InvertedLParameters) -> AntennaOptimizerDescriptor:
    variables = (
        _length(
            "vertical_height_m",
            "inverted_l.vertical_height",
            "optimize.group.geometry",
            parameters.vertical_height_m,
        ),
        _length(
            "horizontal_length_m",
            "inverted_l.horizontal_length",
            "optimize.group.geometry",
            parameters.horizontal_length_m,
        ),
        _length(
            "base_height_m",
            "field.base_height",
            "optimize.group.geometry",
            parameters.base_height_m,
            0.5,
            0.0,
        ),
        _radius(parameters.wire_radius_m),
    )
    initial = {
        "vertical_height_m": parameters.vertical_height_m,
        "horizontal_length_m": parameters.horizontal_length_m,
        "base_height_m": parameters.base_height_m,
        "wire_radius_m": parameters.wire_radius_m,
    }

    def build(values: Mapping[str, float]) -> InvertedLParameters:
        return replace(
            parameters,
            vertical_height_m=values["vertical_height_m"],
            horizontal_length_m=values["horizontal_length_m"],
            base_height_m=values["base_height_m"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        return collect(
            positive_violation("vertical_height_m", values["vertical_height_m"]),
            positive_violation("horizontal_length_m", values["horizontal_length_m"]),
            non_negative_violation("base_height_m", values["base_height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        )

    return _descriptor("inverted_l", variables, initial, build, validate)


def j_pole_descriptor(parameters: JPoleParameters) -> AntennaOptimizerDescriptor:
    variables = [
        _length(
            "radiator_height_m",
            "j_pole.radiator_height",
            "optimize.group.geometry",
            parameters.radiator_height_m,
            0.15,
        ),
        _length(
            "stub_length_m",
            "j_pole.stub_length",
            "optimize.group.geometry",
            parameters.stub_length_m,
            0.15,
        ),
        _length(
            "spacing_m",
            "j_pole.spacing",
            "optimize.group.geometry",
            parameters.spacing_m,
            0.5,
            conductor_floor_m(parameters.wire_radius_m),
        ),
        _length(
            "feed_offset_m",
            "j_pole.feed_offset",
            "optimize.group.feed",
            parameters.feed_offset_m,
            0.5,
            0.0,
        ),
        _length(
            "base_height_m",
            "j_pole.base_height",
            "optimize.group.geometry",
            parameters.base_height_m,
            0.5,
            0.0,
        ),
        _radius(parameters.wire_radius_m),
    ]
    if parameters.folded:
        variables.append(
            _length(
                "gap_m",
                "j_pole.gap",
                "optimize.group.geometry",
                parameters.gap_m,
                0.5,
                conductor_floor_m(parameters.wire_radius_m),
            )
        )
    initial = {
        "radiator_height_m": parameters.radiator_height_m,
        "stub_length_m": parameters.stub_length_m,
        "spacing_m": parameters.spacing_m,
        "feed_offset_m": parameters.feed_offset_m,
        "base_height_m": parameters.base_height_m,
        "wire_radius_m": parameters.wire_radius_m,
    }
    if parameters.folded:
        initial["gap_m"] = parameters.gap_m

    def build(values: Mapping[str, float]) -> JPoleParameters:
        return replace(
            parameters,
            radiator_height_m=values["radiator_height_m"],
            stub_length_m=values["stub_length_m"],
            spacing_m=values["spacing_m"],
            feed_offset_m=values["feed_offset_m"],
            base_height_m=values["base_height_m"],
            gap_m=values.get("gap_m", parameters.gap_m),
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("radiator_height_m", values["radiator_height_m"]),
            positive_violation("stub_length_m", values["stub_length_m"]),
            positive_violation("spacing_m", values["spacing_m"]),
            non_negative_violation("feed_offset_m", values["feed_offset_m"]),
            positive_violation("base_height_m", values["base_height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        ]
        if values["feed_offset_m"] >= values["stub_length_m"]:
            issues.append(
                violation(
                    "feed_offset_m",
                    values["feed_offset_m"] - values["stub_length_m"] + 1e-9,
                    "optimize.constraint.feed_offset",
                )
            )
        if not parameters.folded and values["radiator_height_m"] < values["stub_length_m"]:
            issues.append(
                violation(
                    "radiator_height_m",
                    values["stub_length_m"] - values["radiator_height_m"],
                    "optimize.constraint.positive",
                )
            )
        if "gap_m" in values:
            issues.append(positive_violation("gap_m", values["gap_m"]))
        return collect(*issues)

    return _descriptor("j_pole", tuple(variables), initial, build, validate)


def flower_pot_descriptor(parameters: FlowerPotParameters) -> AntennaOptimizerDescriptor:
    variables = (
        _length(
            "top_length_m",
            "flower_pot.top_length",
            "optimize.group.geometry",
            parameters.top_length_m,
            0.15,
        ),
        _length(
            "bottom_length_m",
            "flower_pot.bottom_length",
            "optimize.group.geometry",
            parameters.bottom_length_m,
            0.15,
        ),
    )
    initial = {
        "top_length_m": parameters.top_length_m,
        "bottom_length_m": parameters.bottom_length_m,
    }

    def build(values: Mapping[str, float]) -> FlowerPotParameters:
        return replace(
            parameters,
            top_length_m=values["top_length_m"],
            bottom_length_m=values["bottom_length_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        top = values["top_length_m"]
        bottom = values["bottom_length_m"]
        lower_tip = parameters.base_height_m - (parameters.electrical_length_scale - 1.0) * bottom
        return collect(
            positive_violation("top_length_m", top),
            positive_violation("bottom_length_m", bottom),
            violation("bottom_length_m", -lower_tip, "optimize.constraint.lower_tip")
            if lower_tip <= 0.0
            else None,
        )

    return _descriptor("flower_pot", variables, initial, build, validate)


def ringo_descriptor(parameters: RingoParameters) -> AntennaOptimizerDescriptor:
    variables = (
        _length(
            "radiator_height_m",
            "ringo.radiator_height",
            "optimize.group.geometry",
            parameters.radiator_height_m,
            0.15,
        ),
        _length(
            "ring_diameter_m",
            "ringo.ring_diameter",
            "optimize.group.geometry",
            parameters.ring_diameter_m,
            0.5,
        ),
        _length(
            "ring_height_m",
            "ringo.ring_height",
            "optimize.group.geometry",
            parameters.ring_height_m,
            0.5,
        ),
        _radius(parameters.wire_radius_m),
    )
    initial = {
        "radiator_height_m": parameters.radiator_height_m,
        "ring_diameter_m": parameters.ring_diameter_m,
        "ring_height_m": parameters.ring_height_m,
        "wire_radius_m": parameters.wire_radius_m,
    }

    def build(values: Mapping[str, float]) -> RingoParameters:
        return replace(
            parameters,
            radiator_height_m=values["radiator_height_m"],
            ring_diameter_m=values["ring_diameter_m"],
            ring_height_m=values["ring_height_m"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        return collect(
            positive_violation("radiator_height_m", values["radiator_height_m"]),
            positive_violation("ring_diameter_m", values["ring_diameter_m"]),
            positive_violation("ring_height_m", values["ring_height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        )

    return _descriptor("ringo", variables, initial, build, validate)


def ocfd_descriptor(parameters: OCFDParameters) -> AntennaOptimizerDescriptor:
    variables = (
        _length(
            "total_length_m",
            "field.length",
            "optimize.group.geometry",
            parameters.total_length_m,
            0.15,
        ),
        OptimizationVariable(
            "feed_ratio",
            "ocfd.feed_offset",
            "optimize.group.feed",
            0.05,
            0.95,
            unit="fraction",
            step=0.01,
        ),
        _length(
            "height_m", "field.height", "optimize.group.geometry", parameters.height_m, 0.25, 0.0
        ),
        _radius(parameters.wire_radius_m),
        _choice_ratio("transformer_ratio", "ocfd.transformer_ratio", parameters.transformer_ratio),
    )
    initial = {
        "total_length_m": parameters.total_length_m,
        "feed_ratio": parameters.feed_ratio,
        "height_m": parameters.height_m,
        "wire_radius_m": parameters.wire_radius_m,
        "transformer_ratio": parameters.transformer_ratio,
    }

    def build(values: Mapping[str, float]) -> OCFDParameters:
        return replace(
            parameters,
            total_length_m=values["total_length_m"],
            feed_ratio=values["feed_ratio"],
            height_m=values["height_m"],
            wire_radius_m=values["wire_radius_m"],
            transformer_ratio=values["transformer_ratio"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        return collect(
            positive_violation("total_length_m", values["total_length_m"]),
            None
            if 0.0 < values["feed_ratio"] < 1.0
            else violation("feed_ratio", 1.0, "optimize.constraint.positive"),
            non_negative_violation("height_m", values["height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
            positive_violation("transformer_ratio", values["transformer_ratio"]),
        )

    return _descriptor("ocfd", variables, initial, build, validate)


def endfed_descriptor(parameters: EndFedParameters) -> AntennaOptimizerDescriptor:
    variables: list[OptimizationVariable] = [
        _length("length_m", "field.length", "optimize.group.geometry", parameters.length_m, 0.12),
        _length(
            "feed_height_m",
            "endfed.feed_height",
            "optimize.group.feed",
            parameters.feed_height_m,
            0.25,
            0.0,
        ),
    ]
    if parameters.bend_active:
        variables.append(
            _length(
                "bend_vertical_length_m",
                "endfed.bend_vertical",
                "optimize.group.geometry",
                parameters.bend_vertical_length_m,
                0.15,
                minimum=parameters.feed_section_length_m + 0.01,
            )
        )
    else:
        variables.append(
            _length(
                "end_height_m",
                "endfed.end_height",
                "optimize.group.feed",
                parameters.end_height_m,
                0.25,
                0.0,
            )
        )
    variables.extend(
        [
            _radius(parameters.wire_radius_m),
            _choice_ratio(
                "transformer_ratio",
                "endfed.transformer_ratio",
                parameters.transformer_ratio,
            ),
        ]
    )
    initial = {
        "length_m": parameters.length_m,
        "feed_height_m": parameters.feed_height_m,
        "wire_radius_m": parameters.wire_radius_m,
        "transformer_ratio": parameters.transformer_ratio,
    }
    if parameters.bend_active:
        initial["bend_vertical_length_m"] = parameters.bend_vertical_length_m
    else:
        initial["end_height_m"] = parameters.end_height_m
    if parameters.coil_active:
        low, high = around(
            parameters.loading_coil_offset_m,
            0.15,
            minimum=0.0,
        )
        variables.append(
            OptimizationVariable(
                "loading_coil_offset_m",
                "endfed.loading_coil_offset",
                "optimize.group.loads",
                low,
                high,
                step=relative_step(low, high),
            )
        )
        initial["loading_coil_offset_m"] = parameters.loading_coil_offset_m
        low, high = around(
            parameters.loading_coil_inductance_h,
            0.5,
            minimum=1e-9,
        )
        variables.append(
            OptimizationVariable(
                "loading_coil_inductance_h",
                "endfed.loading_coil_inductance",
                "optimize.group.loads",
                low,
                high,
                unit="H",
                step=1e-7,
            )
        )
        initial["loading_coil_inductance_h"] = parameters.loading_coil_inductance_h
        if parameters.loading_coil_resistance_ohm > 0.0:
            low_r, high_r = around(
                parameters.loading_coil_resistance_ohm,
                0.9,
                minimum=0.0,
            )
            variables.append(
                OptimizationVariable(
                    "loading_coil_resistance_ohm",
                    "endfed.loading_coil_resistance",
                    "optimize.group.loads",
                    low_r,
                    high_r,
                    unit="ohm",
                    step=0.01,
                )
            )
            initial["loading_coil_resistance_ohm"] = parameters.loading_coil_resistance_ohm
    design_network = parameters.design_matching_network
    if design_network is not None:
        for field in _design_network_fields(design_network):
            value = float(getattr(design_network, field))
            if value <= 0.0:
                continue
            label_key, unit, step, minimum = _DESIGN_NETWORK_COMPONENT_META[field]
            name = f"design_{field}"
            low, high = around(value, 0.5, minimum=minimum)
            variables.append(
                OptimizationVariable(
                    name,
                    label_key,
                    "optimize.group.loads",
                    low,
                    high,
                    unit=unit,
                    step=step,
                )
            )
            initial[name] = value
    if parameters.counterpoise_active or parameters.coax_shield_active:
        low, high = around(parameters.counterpoise_length_m, 0.3, minimum=1e-6)
        variables.append(
            OptimizationVariable(
                "counterpoise_length_m",
                (
                    "endfed.return_path_length"
                    if parameters.coax_shield_active
                    else "endfed.counterpoise_length"
                ),
                "optimize.group.loads",
                low,
                high,
                step=relative_step(low, high),
            )
        )
        initial["counterpoise_length_m"] = parameters.counterpoise_length_m
        if parameters.counterpoise_active:
            low, high = around(parameters.counterpoise_height_m, 0.5, minimum=0.0)
            variables.append(
                OptimizationVariable(
                    "counterpoise_height_m",
                    "endfed.counterpoise_height",
                    "optimize.group.loads",
                    low,
                    high,
                    step=relative_step(low, high),
                )
            )
            initial["counterpoise_height_m"] = parameters.counterpoise_height_m
        if parameters.counterpoise_azimuth_deg is not None:
            variables.append(
                OptimizationVariable(
                    "counterpoise_azimuth_deg",
                    "endfed.counterpoise_azimuth",
                    "optimize.group.loads",
                    0.0,
                    360.0,
                    unit="deg",
                    step=1.0,
                )
            )
            initial["counterpoise_azimuth_deg"] = parameters.counterpoise_azimuth_deg

    def build(values: Mapping[str, float]) -> EndFedParameters:
        design_network = parameters.design_matching_network
        if design_network is not None:
            if isinstance(design_network, PiNetwork):
                design_network = PiNetwork(
                    input_shunt_inductance_h=values.get(
                        "design_input_shunt_inductance_h",
                        design_network.input_shunt_inductance_h,
                    ),
                    input_shunt_capacitance_f=values.get(
                        "design_input_shunt_capacitance_f",
                        design_network.input_shunt_capacitance_f,
                    ),
                    series_inductance_h=values.get(
                        "design_series_inductance_h",
                        design_network.series_inductance_h,
                    ),
                    series_capacitance_f=values.get(
                        "design_series_capacitance_f",
                        design_network.series_capacitance_f,
                    ),
                    output_shunt_inductance_h=values.get(
                        "design_output_shunt_inductance_h",
                        design_network.output_shunt_inductance_h,
                    ),
                    output_shunt_capacitance_f=values.get(
                        "design_output_shunt_capacitance_f",
                        design_network.output_shunt_capacitance_f,
                    ),
                    q_factor=design_network.q_factor,
                )
            elif isinstance(design_network, TNetwork):
                design_network = TNetwork(
                    input_series_inductance_h=values.get(
                        "design_input_series_inductance_h",
                        design_network.input_series_inductance_h,
                    ),
                    input_series_capacitance_f=values.get(
                        "design_input_series_capacitance_f",
                        design_network.input_series_capacitance_f,
                    ),
                    shunt_inductance_h=values.get(
                        "design_shunt_inductance_h",
                        design_network.shunt_inductance_h,
                    ),
                    shunt_capacitance_f=values.get(
                        "design_shunt_capacitance_f",
                        design_network.shunt_capacitance_f,
                    ),
                    output_series_inductance_h=values.get(
                        "design_output_series_inductance_h",
                        design_network.output_series_inductance_h,
                    ),
                    output_series_capacitance_f=values.get(
                        "design_output_series_capacitance_f",
                        design_network.output_series_capacitance_f,
                    ),
                    q_factor=design_network.q_factor,
                )
            elif isinstance(design_network, LNetwork):
                design_network = LNetwork(
                    series_inductance_h=values.get(
                        "design_series_inductance_h",
                        design_network.series_inductance_h,
                    ),
                    series_capacitance_f=values.get(
                        "design_series_capacitance_f",
                        design_network.series_capacitance_f,
                    ),
                    shunt_inductance_h=values.get(
                        "design_shunt_inductance_h",
                        design_network.shunt_inductance_h,
                    ),
                    shunt_capacitance_f=values.get(
                        "design_shunt_capacitance_f",
                        design_network.shunt_capacitance_f,
                    ),
                    shunt_at_input=design_network.shunt_at_input,
                    q_factor=design_network.q_factor,
                )
        return replace(
            parameters,
            length_m=values["length_m"],
            feed_height_m=values["feed_height_m"],
            end_height_m=values.get("end_height_m", parameters.end_height_m),
            bend_vertical_length_m=values.get(
                "bend_vertical_length_m", parameters.bend_vertical_length_m
            ),
            wire_radius_m=values["wire_radius_m"],
            transformer_ratio=values["transformer_ratio"],
            design_matching_network=design_network,
            counterpoise_length_m=values.get(
                "counterpoise_length_m", parameters.counterpoise_length_m
            ),
            counterpoise_height_m=values.get(
                "counterpoise_height_m", parameters.counterpoise_height_m
            ),
            counterpoise_azimuth_deg=values.get(
                "counterpoise_azimuth_deg", parameters.counterpoise_azimuth_deg
            ),
            loading_coil_offset_m=values.get(
                "loading_coil_offset_m", parameters.loading_coil_offset_m
            ),
            loading_coil_inductance_h=values.get(
                "loading_coil_inductance_h", parameters.loading_coil_inductance_h
            ),
            loading_coil_resistance_ohm=values.get(
                "loading_coil_resistance_ohm", parameters.loading_coil_resistance_ohm
            ),
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("length_m", values["length_m"]),
            non_negative_violation("feed_height_m", values["feed_height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
            positive_violation("transformer_ratio", values["transformer_ratio"]),
        ]
        if "end_height_m" in values:
            issues.append(non_negative_violation("end_height_m", values["end_height_m"]))
            if abs(values["end_height_m"] - values["feed_height_m"]) > values["length_m"] + 1e-9:
                issues.append(
                    violation(
                        "end_height_m",
                        abs(values["end_height_m"] - values["feed_height_m"]) - values["length_m"],
                        "optimize.constraint.endfed_height",
                    )
                )
        if "bend_vertical_length_m" in values:
            bend_length = values["bend_vertical_length_m"]
            issues.append(positive_violation("bend_vertical_length_m", bend_length))
            if bend_length >= values["length_m"]:
                issues.append(
                    violation(
                        "bend_vertical_length_m",
                        bend_length - values["length_m"],
                        "optimize.constraint.endfed_bend_length",
                    )
                )
            if bend_length < parameters.feed_section_length_m:
                issues.append(
                    violation(
                        "bend_vertical_length_m",
                        parameters.feed_section_length_m - bend_length,
                        "optimize.constraint.endfed_bend_feed_section",
                    )
                )
            if parameters.coil_active:
                half_section_m = ENDFED_LOADING_COIL_SECTION_LENGTH_M / 2.0
                section_start_m = parameters.loading_coil_offset_m - half_section_m
                section_end_m = parameters.loading_coil_offset_m + half_section_m
                if section_start_m <= bend_length <= section_end_m:
                    issues.append(
                        violation(
                            "bend_vertical_length_m",
                            half_section_m,
                            "optimize.constraint.endfed_bend_coil",
                        )
                    )
        design_network = parameters.design_matching_network
        if design_network is not None:
            for field in _design_network_fields(design_network):
                name = f"design_{field}"
                if name in values:
                    issues.append(positive_violation(name, values[name]))
        if "counterpoise_length_m" in values:
            issues.append(
                non_negative_violation("counterpoise_length_m", values["counterpoise_length_m"])
            )
            if "counterpoise_height_m" in values:
                issues.append(
                    non_negative_violation(
                        "counterpoise_height_m",
                        values["counterpoise_height_m"],
                    )
                )
        if "loading_coil_offset_m" in values:
            issues.append(
                positive_violation(
                    "loading_coil_offset_m",
                    values["loading_coil_offset_m"],
                )
            )
            if values["loading_coil_offset_m"] >= values["length_m"]:
                issues.append(
                    violation(
                        "loading_coil_offset_m",
                        values["loading_coil_offset_m"] - values["length_m"],
                        "optimize.constraint.endfed_coil_offset",
                    )
                )
            issues.append(
                positive_violation(
                    "loading_coil_inductance_h",
                    values["loading_coil_inductance_h"],
                )
            )
            if "loading_coil_resistance_ohm" in values:
                issues.append(
                    non_negative_violation(
                        "loading_coil_resistance_ohm",
                        values["loading_coil_resistance_ohm"],
                    )
                )
        return collect(*issues)

    shortened = parameters.preset in {
        EndFedPreset.SHORTENED_80_10,
        EndFedPreset.SHORTENED_40_10,
    }

    def structural_segmentation(
        candidate: AntennaDesignParameters,
    ) -> tuple[tuple[str, int], ...]:
        if not isinstance(candidate, EndFedParameters) or not shortened:
            return ()
        return endfed_segmentation_overrides(candidate)

    return _descriptor(
        "endfed",
        tuple(variables),
        initial,
        build,
        validate,
        default_objective=(
            FamilyOptimizationObjective.MIN_SWR
            if shortened
            else FamilyOptimizationObjective.TARGET_IMPEDANCE
        ),
        context_note_key="optimize.endfed.matching_context" if shortened else None,
        structural_segmentation=structural_segmentation if shortened else None,
    )


def fan_dipole_descriptor(parameters: FanDipoleParameters) -> AntennaOptimizerDescriptor:
    variables: list[OptimizationVariable] = []
    initial: dict[str, float] = {}
    for index, element in enumerate(parameters.elements):
        length_low, length_high = around(element.length_m, 0.15, minimum=1e-6)
        variables.append(
            OptimizationVariable(
                f"length_{index}",
                "field.element_length",
                "optimize.group.geometry",
                length_low,
                length_high,
                step=relative_step(length_low, length_high),
            )
        )
        initial[f"length_{index}"] = element.length_m
        angle_low = max(10.0, element.included_angle_deg - 15.0)
        angle_high = min(175.0, element.included_angle_deg + 15.0)
        variables.append(
            OptimizationVariable(
                f"angle_{index}",
                "inverted_v.included_angle",
                "optimize.group.geometry",
                angle_low,
                angle_high,
                unit="deg",
                step=1.0,
            )
        )
        initial[f"angle_{index}"] = element.included_angle_deg
    apex_low, apex_high = around(parameters.apex_height_m, 0.25, minimum=0.0)
    variables.append(
        OptimizationVariable(
            "apex_height_m",
            "field.height",
            "optimize.group.geometry",
            apex_low,
            apex_high,
            step=relative_step(apex_low, apex_high),
        )
    )
    initial["apex_height_m"] = parameters.apex_height_m
    variables.append(_radius(parameters.wire_radius_m))
    initial["wire_radius_m"] = parameters.wire_radius_m

    def build(values: Mapping[str, float]) -> FanDipoleParameters:
        elements = tuple(
            FanElement(
                length_m=values[f"length_{index}"],
                included_angle_deg=values[f"angle_{index}"],
            )
            for index in range(len(parameters.elements))
        )
        return replace(
            parameters,
            elements=elements,
            apex_height_m=values["apex_height_m"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("apex_height_m", values["apex_height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        ]
        angles: list[float] = []
        for index, _element in enumerate(parameters.elements):
            length = values[f"length_{index}"]
            angle = values[f"angle_{index}"]
            angles.append(angle)
            issues.append(positive_violation(f"length_{index}", length))
            if not 0.0 < angle <= 180.0:
                issues.append(violation(f"angle_{index}", 1.0, "optimize.constraint.positive"))
            end_height = values["apex_height_m"] - (length / 2.0) * math.cos(
                math.radians(angle) / 2.0
            )
            if end_height < 0.0:
                issues.append(
                    violation(
                        f"length_{index}",
                        -end_height,
                        "optimize.constraint.positive",
                    )
                )
        for index, first in enumerate(angles):
            for second in angles[index + 1 :]:
                if math.isclose(first, second, abs_tol=0.5):
                    issues.append(
                        violation(
                            "included_angle_deg",
                            0.5 - abs(first - second),
                            "optimize.constraint.fan_angles",
                        )
                    )
        return collect(*issues)

    return _descriptor("fan_dipole", tuple(variables), initial, build, validate)


def trap_dipole_descriptor(parameters: TrapDipoleParameters) -> AntennaOptimizerDescriptor:
    variables = (
        _length(
            "inner_length_m",
            "trap_dipole.inner_length",
            "optimize.group.geometry",
            parameters.inner_length_m,
            0.15,
        ),
        _length(
            "outer_length_m",
            "trap_dipole.outer_length",
            "optimize.group.geometry",
            parameters.outer_length_m,
            0.2,
        ),
        _length(
            "height_m", "field.height", "optimize.group.geometry", parameters.height_m, 0.25, 0.0
        ),
        OptimizationVariable(
            "trap_frequency_hz",
            "trap_dipole.trap_frequency",
            "optimize.group.loads",
            max(parameters.frequency_hz * 1.05, parameters.trap_frequency_hz * 0.85),
            max(
                parameters.trap_frequency_hz * 1.15,
                max(parameters.frequency_hz * 1.05, parameters.trap_frequency_hz * 0.85) + 1000.0,
            ),
            unit="Hz",
            step=1000.0,
        ),
        OptimizationVariable(
            "trap_inductance_h",
            "trap_dipole.trap_inductance",
            "optimize.group.loads",
            max(1e-9, parameters.trap_inductance_h * 0.5),
            parameters.trap_inductance_h * 1.5,
            unit="H",
            step=1e-7,
        ),
        _radius(parameters.wire_radius_m),
    )
    initial = {
        "inner_length_m": parameters.inner_length_m,
        "outer_length_m": parameters.outer_length_m,
        "height_m": parameters.height_m,
        "trap_frequency_hz": parameters.trap_frequency_hz,
        "trap_inductance_h": parameters.trap_inductance_h,
        "wire_radius_m": parameters.wire_radius_m,
    }

    def build(values: Mapping[str, float]) -> TrapDipoleParameters:
        return replace(
            parameters,
            inner_length_m=values["inner_length_m"],
            outer_length_m=values["outer_length_m"],
            height_m=values["height_m"],
            trap_frequency_hz=values["trap_frequency_hz"],
            trap_inductance_h=values["trap_inductance_h"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        return collect(
            positive_violation("inner_length_m", values["inner_length_m"]),
            positive_violation("outer_length_m", values["outer_length_m"]),
            non_negative_violation("height_m", values["height_m"]),
            positive_violation("trap_frequency_hz", values["trap_frequency_hz"]),
            positive_violation("trap_inductance_h", values["trap_inductance_h"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
            None
            if values["trap_frequency_hz"] > parameters.frequency_hz
            else violation("trap_frequency_hz", 1.0, "optimize.constraint.trap_frequency"),
        )

    return _descriptor("trap_dipole", variables, initial, build, validate)


def t2fd_descriptor(parameters: T2FDParameters) -> AntennaOptimizerDescriptor:
    variables = (
        _length("length_m", "t2fd.length", "optimize.group.geometry", parameters.length_m, 0.15),
        _length(
            "spacing_m",
            "t2fd.spacing",
            "optimize.group.geometry",
            parameters.spacing_m,
            0.3,
            conductor_floor_m(parameters.wire_radius_m),
        ),
        _length(
            "height_m", "field.height", "optimize.group.geometry", parameters.height_m, 0.25, 0.0
        ),
        OptimizationVariable(
            "termination_resistance_ohm",
            "t2fd.termination",
            "optimize.group.loads",
            *around(
                parameters.termination_resistance_ohm,
                0.5,
                minimum=10.0,
            ),
            unit="ohm",
            step=1.0,
        ),
        _choice_ratio(
            "transformer_ratio",
            "t2fd.transformer",
            parameters.transformer_ratio,
        ),
        _radius(parameters.wire_radius_m),
    )
    initial = {
        "length_m": parameters.length_m,
        "spacing_m": parameters.spacing_m,
        "height_m": parameters.height_m,
        "termination_resistance_ohm": parameters.termination_resistance_ohm,
        "transformer_ratio": parameters.transformer_ratio,
        "wire_radius_m": parameters.wire_radius_m,
    }

    def build(values: Mapping[str, float]) -> T2FDParameters:
        return replace(
            parameters,
            length_m=values["length_m"],
            spacing_m=values["spacing_m"],
            height_m=values["height_m"],
            termination_resistance_ohm=values["termination_resistance_ohm"],
            transformer_ratio=values["transformer_ratio"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        return collect(
            positive_violation("length_m", values["length_m"]),
            positive_violation("spacing_m", values["spacing_m"]),
            non_negative_violation("height_m", values["height_m"]),
            positive_violation("termination_resistance_ohm", values["termination_resistance_ohm"]),
            positive_violation("transformer_ratio", values["transformer_ratio"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        )

    return _descriptor("t2fd", variables, initial, build, validate)


def transmission_line_doublet_descriptor(
    parameters: TransmissionLineDoubletParameters,
) -> AntennaOptimizerDescriptor:
    line_choices = tuple(
        sorted(
            {
                parameters.line_impedance_ohm,
                300.0,
                400.0,
                450.0,
                600.0,
            }
        )
    )
    velocity_low = max(0.5, parameters.line_velocity_factor - 0.1)
    velocity_high = min(1.0, parameters.line_velocity_factor + 0.05)
    if velocity_high <= velocity_low:
        velocity_high = velocity_low + 0.01
    variables = (
        _length(
            "dipole_total_length_m",
            "field.length",
            "optimize.group.geometry",
            parameters.dipole_total_length_m,
            0.15,
        ),
        _length(
            "height_m",
            "field.height",
            "optimize.group.geometry",
            parameters.height_m,
            0.25,
            0.0,
        ),
        _length(
            "feed_height_m",
            "endfed.feed_height",
            "optimize.group.feed",
            parameters.feed_height_m,
            0.5,
            0.0,
        ),
        OptimizationVariable(
            "line_impedance_ohm",
            "g5rv.line_impedance",
            "optimize.group.loads",
            line_choices[0],
            line_choices[-1],
            kind=VariableKind.CHOICE,
            unit="ohm",
            choices=line_choices,
            step=1.0,
        ),
        _length(
            "line_length_m",
            "g5rv.line_length",
            "optimize.group.loads",
            parameters.line_length_m,
            0.25,
        ),
        OptimizationVariable(
            "line_velocity_factor",
            "g5rv.velocity_factor",
            "optimize.group.loads",
            velocity_low,
            velocity_high,
            step=0.001,
        ),
        _radius(parameters.wire_radius_m),
    )
    initial = {
        "dipole_total_length_m": parameters.dipole_total_length_m,
        "height_m": parameters.height_m,
        "feed_height_m": parameters.feed_height_m,
        "line_impedance_ohm": parameters.line_impedance_ohm,
        "line_length_m": parameters.line_length_m,
        "line_velocity_factor": parameters.line_velocity_factor,
        "wire_radius_m": parameters.wire_radius_m,
    }

    def build(values: Mapping[str, float]) -> TransmissionLineDoubletParameters:
        return replace(
            parameters,
            dipole_total_length_m=values["dipole_total_length_m"],
            height_m=values["height_m"],
            feed_height_m=values["feed_height_m"],
            line_impedance_ohm=values["line_impedance_ohm"],
            line_length_m=values["line_length_m"],
            line_velocity_factor=values["line_velocity_factor"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        return collect(
            positive_violation("dipole_total_length_m", values["dipole_total_length_m"]),
            non_negative_violation("height_m", values["height_m"]),
            non_negative_violation("feed_height_m", values["feed_height_m"]),
            positive_violation("line_impedance_ohm", values["line_impedance_ohm"]),
            positive_violation("line_length_m", values["line_length_m"]),
            None
            if 0.0 < values["line_velocity_factor"] <= 1.0
            else violation("line_velocity_factor", 1.0, "optimize.constraint.positive"),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        )

    return _descriptor(
        parameters.preset.antenna_type,
        variables,
        initial,
        build,
        validate,
    )


def zepp_descriptor(parameters: ZeppParameters) -> AntennaOptimizerDescriptor:
    variables = (
        _length(
            "radiator_length_m",
            "zepp.radiator_length",
            "optimize.group.geometry",
            parameters.radiator_length_m,
            0.15,
        ),
        _length(
            "matching_section_length_m",
            "zepp.matching_length",
            "optimize.group.geometry",
            parameters.matching_section_length_m,
            0.15,
        ),
        _length(
            "spacing_m",
            "zepp.spacing",
            "optimize.group.geometry",
            parameters.spacing_m,
            0.5,
            conductor_floor_m(parameters.wire_radius_m),
        ),
        _length(
            "base_height_m",
            "field.base_height",
            "optimize.group.geometry",
            parameters.base_height_m,
            0.5,
            0.0,
        ),
        _radius(parameters.wire_radius_m),
    )
    initial = {
        "radiator_length_m": parameters.radiator_length_m,
        "matching_section_length_m": parameters.matching_section_length_m,
        "spacing_m": parameters.spacing_m,
        "base_height_m": parameters.base_height_m,
        "wire_radius_m": parameters.wire_radius_m,
    }

    def build(values: Mapping[str, float]) -> ZeppParameters:
        return replace(
            parameters,
            radiator_length_m=values["radiator_length_m"],
            matching_section_length_m=values["matching_section_length_m"],
            spacing_m=values["spacing_m"],
            base_height_m=values["base_height_m"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        return collect(
            positive_violation("radiator_length_m", values["radiator_length_m"]),
            positive_violation("matching_section_length_m", values["matching_section_length_m"]),
            positive_violation("spacing_m", values["spacing_m"]),
            None
            if values["spacing_m"] > 2.0 * values["wire_radius_m"]
            else violation(
                "spacing_m",
                2.0 * values["wire_radius_m"] - values["spacing_m"] + 1e-9,
                "optimize.constraint.conductor_spacing",
            ),
            non_negative_violation("base_height_m", values["base_height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        )

    return _descriptor("zepp", variables, initial, build, validate)


def biquad_descriptor(parameters: BiquadParameters) -> AntennaOptimizerDescriptor:
    variables: list[OptimizationVariable] = [
        _length(
            "loop_side_m",
            "biquad.loop_side",
            "optimize.group.geometry",
            parameters.loop_side_m,
            0.15,
            0.01,
        ),
        _length(
            "base_height_m",
            "field.base_height",
            "optimize.group.geometry",
            parameters.base_height_m,
            0.5,
            0.0,
        ),
    ]
    if parameters.reflector_enabled:
        variables.append(
            _length(
                "reflector_spacing_m",
                "biquad.reflector_spacing",
                "optimize.group.geometry",
                parameters.reflector_spacing_m,
                0.3,
                0.001,
            )
        )
    variables.append(_radius(parameters.wire_radius_m))
    variables.append(
        _choice_ratio(
            "transformer_ratio",
            "biquad.transformer_ratio",
            parameters.transformer_ratio,
        )
    )
    initial = {
        "loop_side_m": parameters.loop_side_m,
        "base_height_m": parameters.base_height_m,
        "wire_radius_m": parameters.wire_radius_m,
        "transformer_ratio": parameters.transformer_ratio,
    }
    if parameters.reflector_enabled:
        initial["reflector_spacing_m"] = parameters.reflector_spacing_m

    def build(values: Mapping[str, float]) -> BiquadParameters:
        return replace(
            parameters,
            loop_side_m=values["loop_side_m"],
            base_height_m=values["base_height_m"],
            reflector_spacing_m=values.get(
                "reflector_spacing_m",
                parameters.reflector_spacing_m,
            ),
            wire_radius_m=values["wire_radius_m"],
            transformer_ratio=values["transformer_ratio"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        spacing = values.get(
            "reflector_spacing_m",
            parameters.reflector_spacing_m,
        )
        issues: list[ConstraintViolation | None] = [
            positive_violation("loop_side_m", values["loop_side_m"]),
            non_negative_violation("base_height_m", values["base_height_m"]),
            positive_violation("reflector_spacing_m", spacing),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
            positive_violation("transformer_ratio", values["transformer_ratio"]),
        ]
        if values["wire_radius_m"] > 0.0 and spacing <= 2.0 * values["wire_radius_m"]:
            issues.append(
                violation(
                    "reflector_spacing_m",
                    2.0 * values["wire_radius_m"] - spacing,
                    "optimize.constraint.reflector_spacing",
                )
            )
        return collect(*issues)

    return _descriptor(
        parameters.kind.antenna_type,
        tuple(variables),
        initial,
        build,
        validate,
        context_note_key=(
            "optimize.feed_transformer.transformer_context"
            if parameters.transformer_ratio != 1.0
            else None
        ),
    )


def beverage_descriptor(parameters: BeverageParameters) -> AntennaOptimizerDescriptor:
    variables: list[OptimizationVariable] = [
        _length(
            "length_m",
            "field.length",
            "optimize.group.geometry",
            parameters.length_m,
            0.2,
        ),
        _length(
            "height_m",
            "field.height",
            "optimize.group.geometry",
            parameters.height_m,
            0.5,
        ),
    ]
    if parameters.termination_enabled:
        low, high = around(
            parameters.termination_resistance_ohm,
            0.5,
            minimum=1.0,
        )
        variables.append(
            OptimizationVariable(
                "termination_resistance_ohm",
                "beverage.termination_resistance",
                "optimize.group.loads",
                low,
                high,
                unit="ohm",
                step=1.0,
            )
        )
    ratio_choices = tuple(
        sorted({parameters.transformer_ratio, 1.0, 4.0, 9.0, 16.0}),
    )
    variables.append(
        OptimizationVariable(
            "transformer_ratio",
            "field.transformer_ratio",
            "optimize.group.feed",
            ratio_choices[0],
            ratio_choices[-1],
            kind=VariableKind.CHOICE,
            unit="ratio",
            choices=ratio_choices,
        )
    )
    variables.append(_radius(parameters.wire_radius_m))
    initial = {
        "length_m": parameters.length_m,
        "height_m": parameters.height_m,
        "transformer_ratio": parameters.transformer_ratio,
        "wire_radius_m": parameters.wire_radius_m,
    }
    if parameters.termination_enabled:
        initial["termination_resistance_ohm"] = parameters.termination_resistance_ohm

    def build(values: Mapping[str, float]) -> BeverageParameters:
        return replace(
            parameters,
            length_m=values["length_m"],
            height_m=values["height_m"],
            termination_resistance_ohm=values.get(
                "termination_resistance_ohm",
                parameters.termination_resistance_ohm,
            ),
            transformer_ratio=values["transformer_ratio"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        resistance = values.get(
            "termination_resistance_ohm",
            parameters.termination_resistance_ohm,
        )
        return collect(
            positive_violation("length_m", values["length_m"]),
            positive_violation("height_m", values["height_m"]),
            positive_violation("termination_resistance_ohm", resistance),
            positive_violation("transformer_ratio", values["transformer_ratio"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        )

    return _descriptor(
        "beverage",
        tuple(variables),
        initial,
        build,
        validate,
        context_note_key="optimize.feed_transformer.transformer_context",
    )


def loaded_dipole_descriptor(
    parameters: LoadedDipoleParameters,
) -> AntennaOptimizerDescriptor:
    variables: list[OptimizationVariable] = []
    if not parameters.link_open:
        variables.append(
            _length(
                "total_length_m",
                "field.length",
                "optimize.group.geometry",
                parameters.total_length_m,
                0.15,
            )
        )
    variables.extend(
        [
            _length(
                "link_offset_m",
                "loaded_dipole.link_offset",
                "optimize.group.geometry",
                parameters.link_offset_m,
                0.5,
                0.0,
            ),
            _length(
                "height_m",
                "field.height",
                "optimize.group.geometry",
                parameters.height_m,
                0.5,
                0.0,
            ),
        ]
    )
    if parameters.loading_coil_enabled and not parameters.link_open:
        low, high = around(
            parameters.loading_coil_inductance_h,
            0.75,
            minimum=1e-9,
        )
        variables.append(
            OptimizationVariable(
                "loading_coil_inductance_h",
                "loaded_dipole.coil_inductance",
                "optimize.group.loads",
                low,
                high,
                unit="H",
                step=1e-7,
            )
        )
        low_r, high_r = around(
            parameters.loading_coil_resistance_ohm,
            0.9,
            minimum=0.0,
        )
        variables.append(
            OptimizationVariable(
                "loading_coil_resistance_ohm",
                "loaded_dipole.coil_resistance",
                "optimize.group.loads",
                low_r,
                high_r,
                unit="ohm",
                step=0.01,
            )
        )
    variables.append(_radius(parameters.wire_radius_m))
    initial = {
        "link_offset_m": parameters.link_offset_m,
        "height_m": parameters.height_m,
        "wire_radius_m": parameters.wire_radius_m,
    }
    if not parameters.link_open:
        initial["total_length_m"] = parameters.total_length_m
    if parameters.loading_coil_enabled and not parameters.link_open:
        initial["loading_coil_inductance_h"] = parameters.loading_coil_inductance_h
        initial["loading_coil_resistance_ohm"] = parameters.loading_coil_resistance_ohm

    def build(values: Mapping[str, float]) -> LoadedDipoleParameters:
        return replace(
            parameters,
            total_length_m=values.get(
                "total_length_m",
                parameters.total_length_m,
            ),
            link_offset_m=values["link_offset_m"],
            height_m=values["height_m"],
            loading_coil_inductance_h=values.get(
                "loading_coil_inductance_h",
                parameters.loading_coil_inductance_h,
            ),
            loading_coil_resistance_ohm=values.get(
                "loading_coil_resistance_ohm",
                parameters.loading_coil_resistance_ohm,
            ),
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        total_length = values.get("total_length_m", parameters.total_length_m)
        offset = values["link_offset_m"]
        issues: list[ConstraintViolation | None] = [
            positive_violation("total_length_m", total_length),
            positive_violation("link_offset_m", offset),
            non_negative_violation("height_m", values["height_m"]),
            non_negative_violation(
                "loading_coil_inductance_h",
                values.get(
                    "loading_coil_inductance_h",
                    parameters.loading_coil_inductance_h,
                ),
            ),
            non_negative_violation(
                "loading_coil_resistance_ohm",
                values.get(
                    "loading_coil_resistance_ohm",
                    parameters.loading_coil_resistance_ohm,
                ),
            ),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        ]
        if offset > 0.0 and 2.0 * offset > total_length:
            issues.append(
                violation(
                    "link_offset_m",
                    2.0 * offset - total_length,
                    "loaded_dipole.constraint.offset",
                )
            )
        return collect(*issues)

    return _descriptor(
        "loaded_dipole",
        tuple(variables),
        initial,
        build,
        validate,
    )


def phased_vertical_descriptor(
    parameters: PhasedVerticalParameters,
) -> AntennaOptimizerDescriptor:
    variables: list[OptimizationVariable] = [
        _length(
            "height_m",
            "field.height",
            "optimize.group.geometry",
            parameters.height_m,
            0.25,
        ),
        _length(
            "spacing_m",
            "phased_vertical.spacing",
            "optimize.group.geometry",
            parameters.spacing_m,
            0.5,
            conductor_floor_m(parameters.wire_radius_m),
        ),
        _length(
            "base_height_m",
            "field.base_height",
            "optimize.group.geometry",
            parameters.base_height_m,
            0.5,
            0.0,
        ),
        OptimizationVariable(
            "phase_step_deg",
            "phased_vertical.phase_step",
            "optimize.group.feed",
            -180.0,
            180.0,
            unit="deg",
            step=0.5,
        ),
        OptimizationVariable(
            "amplitude_taper",
            "phased_vertical.amplitude_taper",
            "optimize.group.feed",
            0.0,
            0.9,
            unit="fraction",
            step=0.01,
        ),
    ]
    if parameters.radial_count > 0:
        variables.append(
            _length(
                "radial_length_m",
                "vertical.radial_length",
                "optimize.group.geometry",
                parameters.radial_length_m,
                0.5,
            )
        )
    variables.append(_radius(parameters.wire_radius_m))
    initial = {
        "height_m": parameters.height_m,
        "spacing_m": parameters.spacing_m,
        "base_height_m": parameters.base_height_m,
        "phase_step_deg": parameters.phase_step_deg,
        "amplitude_taper": parameters.amplitude_taper,
        "wire_radius_m": parameters.wire_radius_m,
    }
    if parameters.radial_count > 0:
        initial["radial_length_m"] = parameters.radial_length_m

    def build(values: Mapping[str, float]) -> PhasedVerticalParameters:
        return replace(
            parameters,
            height_m=values["height_m"],
            spacing_m=values["spacing_m"],
            base_height_m=values["base_height_m"],
            phase_step_deg=values["phase_step_deg"],
            amplitude_taper=values["amplitude_taper"],
            radial_length_m=values.get(
                "radial_length_m",
                parameters.radial_length_m,
            ),
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("height_m", values["height_m"]),
            positive_violation("spacing_m", values["spacing_m"]),
            non_negative_violation("base_height_m", values["base_height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
            positive_violation(
                "radial_length_m",
                values.get("radial_length_m", parameters.radial_length_m),
            )
            if parameters.radial_count > 0
            else None,
        ]
        if values["spacing_m"] <= 2.0 * values["wire_radius_m"]:
            issues.append(
                violation(
                    "spacing_m",
                    2.0 * values["wire_radius_m"] - values["spacing_m"],
                    "optimize.constraint.conductor_spacing",
                )
            )
        if abs(values["phase_step_deg"]) > 360.0:
            issues.append(
                violation(
                    "phase_step_deg",
                    abs(values["phase_step_deg"]) - 360.0,
                    "phased_vertical.constraint.phase",
                )
            )
        if not 0.0 <= values["amplitude_taper"] <= 0.9:
            issues.append(
                violation(
                    "amplitude_taper",
                    max(values["amplitude_taper"] - 0.9, -values["amplitude_taper"]),
                    "phased_vertical.constraint.amplitude_taper",
                )
            )
        return collect(*issues)

    return _descriptor(
        "phased_vertical",
        tuple(variables),
        initial,
        build,
        validate,
        default_objective=FamilyOptimizationObjective.MAX_GAIN,
    )


def discone_descriptor(parameters: DisconeParameters) -> AntennaOptimizerDescriptor:
    variables: list[OptimizationVariable] = [
        _length(
            "cone_height_m",
            "discone.cone_height",
            "optimize.group.geometry",
            parameters.cone_height_m,
            0.3,
            conductor_floor_m(parameters.wire_radius_m),
        ),
        _length(
            "cone_radius_m",
            "discone.cone_radius",
            "optimize.group.geometry",
            parameters.cone_radius_m,
            0.3,
            conductor_floor_m(parameters.wire_radius_m),
        ),
        _length(
            "disc_radius_m",
            "discone.disc_radius",
            "optimize.group.geometry",
            parameters.disc_radius_m,
            0.3,
            conductor_floor_m(parameters.wire_radius_m),
        ),
        _length(
            "base_height_m",
            "field.base_height",
            "optimize.group.geometry",
            parameters.base_height_m,
            0.5,
            0.0,
        ),
        _radius(parameters.wire_radius_m),
    ]
    initial = {
        "cone_height_m": parameters.cone_height_m,
        "cone_radius_m": parameters.cone_radius_m,
        "disc_radius_m": parameters.disc_radius_m,
        "base_height_m": parameters.base_height_m,
        "wire_radius_m": parameters.wire_radius_m,
    }

    def build(values: Mapping[str, float]) -> DisconeParameters:
        return replace(
            parameters,
            cone_height_m=values["cone_height_m"],
            cone_radius_m=values["cone_radius_m"],
            disc_radius_m=values["disc_radius_m"],
            base_height_m=values["base_height_m"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("cone_height_m", values["cone_height_m"]),
            positive_violation("cone_radius_m", values["cone_radius_m"]),
            positive_violation("disc_radius_m", values["disc_radius_m"]),
            non_negative_violation("base_height_m", values["base_height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        ]
        for name in ("cone_height_m", "cone_radius_m", "disc_radius_m"):
            amount = values[name]
            if amount <= 2.0 * values["wire_radius_m"]:
                issues.append(
                    violation(
                        name,
                        2.0 * values["wire_radius_m"] - amount,
                        "optimize.constraint.conductor_spacing",
                    )
                )
        if values["disc_radius_m"] < values["cone_radius_m"]:
            issues.append(
                violation(
                    "disc_radius_m",
                    values["cone_radius_m"] - values["disc_radius_m"],
                    "discone.constraint.disc_radius",
                )
            )
        return collect(*issues)

    return _descriptor(
        "discone",
        tuple(variables),
        initial,
        build,
        validate,
        default_objective=FamilyOptimizationObjective.MAX_GAIN,
    )


def hexbeam_descriptor(parameters: HexbeamParameters) -> AntennaOptimizerDescriptor:
    variables: list[OptimizationVariable] = [
        _length(
            "driver_half_length_m",
            "hexbeam.driver_half",
            "optimize.group.geometry",
            parameters.driver_half_length_m,
            0.12,
        ),
        _length(
            "reflector_half_length_m",
            "hexbeam.reflector_half",
            "optimize.group.geometry",
            parameters.reflector_half_length_m,
            0.12,
        ),
        _length(
            "turning_radius_m",
            "hexbeam.turning_radius",
            "optimize.group.geometry",
            parameters.turning_radius_m,
            0.2,
        ),
        _length(
            "tip_gap_m",
            "hexbeam.tip_gap",
            "optimize.group.geometry",
            parameters.tip_gap_m,
            0.3,
            conductor_floor_m(parameters.wire_radius_m),
        ),
        _length(
            "height_m",
            "field.height",
            "optimize.group.geometry",
            parameters.height_m,
            0.5,
            0.0,
        ),
        _radius(parameters.wire_radius_m),
    ]
    initial = {
        "driver_half_length_m": parameters.driver_half_length_m,
        "reflector_half_length_m": parameters.reflector_half_length_m,
        "turning_radius_m": parameters.turning_radius_m,
        "tip_gap_m": parameters.tip_gap_m,
        "height_m": parameters.height_m,
        "wire_radius_m": parameters.wire_radius_m,
    }

    def build(values: Mapping[str, float]) -> HexbeamParameters:
        return replace(
            parameters,
            driver_half_length_m=values["driver_half_length_m"],
            reflector_half_length_m=values["reflector_half_length_m"],
            turning_radius_m=values["turning_radius_m"],
            tip_gap_m=values["tip_gap_m"],
            height_m=values["height_m"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("driver_half_length_m", values["driver_half_length_m"]),
            positive_violation("reflector_half_length_m", values["reflector_half_length_m"]),
            positive_violation("turning_radius_m", values["turning_radius_m"]),
            positive_violation("tip_gap_m", values["tip_gap_m"]),
            non_negative_violation("height_m", values["height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        ]
        try:
            hexbeam_frame_geometry(
                turning_radius_m=values["turning_radius_m"],
                driver_half_length_m=values["driver_half_length_m"],
                reflector_half_length_m=values["reflector_half_length_m"],
                tip_gap_m=values["tip_gap_m"],
            )
        except HexbeamGeometryError as exc:
            message_keys = {
                "driver_half_length_m": "hexbeam.constraint.driver_length",
                "reflector_half_length_m": "hexbeam.constraint.reflector_length",
                "tip_gap_m": "hexbeam.constraint.tip_gap",
            }
            issues.append(
                violation(
                    exc.field,
                    1.0,
                    message_keys.get(exc.field, "hexbeam.constraint.driver_length"),
                )
            )
        if values["tip_gap_m"] <= 2.0 * values["wire_radius_m"]:
            issues.append(
                violation(
                    "tip_gap_m",
                    2.0 * values["wire_radius_m"] - values["tip_gap_m"],
                    "optimize.constraint.conductor_spacing",
                )
            )
        return collect(*issues)

    return _descriptor(
        "hexbeam",
        tuple(variables),
        initial,
        build,
        validate,
        default_objective=FamilyOptimizationObjective.MAX_GAIN,
    )


def _hexbeam_band_for_label(
    parameters: HexbeamParameters,
    band_label: str,
) -> HexbeamBand:
    key = band_label.casefold()
    for band in parameters.resolved_bands:
        if band.label.casefold() == key:
            return band
    raise ValueError(f"unknown hexbeam band label: {band_label}")


def _hexbeam_band_collision_violation(
    parameters: HexbeamParameters,
    band: HexbeamBand,
) -> ConstraintViolation | None:
    """Reject a band set whose nested paths would touch in plan view.

    Every band keeps its reflector vertices on its own nested hexagon, so the
    band radius is the maximum plan extent. Adjacent bands must be separated by
    at least one conductor diameter; otherwise the optimized band could share a
    spreader point with another band.
    """

    radius = parameters.band_radius_m(band)
    clearance = 2.0 * parameters.wire_radius_m
    for other in parameters.resolved_bands:
        if other.label.casefold() == band.label.casefold():
            continue
        other_radius = parameters.band_radius_m(other)
        if other.frequency_hz < band.frequency_hz:
            overlap = radius + clearance - other_radius
            if overlap > 0.0:
                return violation("band_radius", overlap, "hexbeam.constraint.band_collision")
        else:
            overlap = other_radius + clearance - radius
            if overlap > 0.0:
                return violation("band_radius", overlap, "hexbeam.constraint.band_collision")
    return None


def hexbeam_band_descriptor(
    parameters: HexbeamParameters,
    band: HexbeamBand,
    band_index: int,
) -> AntennaOptimizerDescriptor:
    """Optimize one band of a multi-band HexBeam and leave the stack fixed."""

    bands = parameters.resolved_bands
    if not 0 <= band_index < len(bands):
        raise ValueError("hexbeam band index is out of range")
    band_radius_m = parameters.band_radius_m(band)
    variables: list[OptimizationVariable] = [
        _length(
            "driver_half_length_m",
            "hexbeam.driver_half",
            "optimize.group.geometry",
            band.driver_half_length_m,
            0.12,
        ),
        _length(
            "reflector_half_length_m",
            "hexbeam.reflector_half",
            "optimize.group.geometry",
            band.reflector_half_length_m,
            0.12,
        ),
        _length(
            "tip_gap_m",
            "hexbeam.tip_gap",
            "optimize.group.geometry",
            band.tip_gap_m,
            0.3,
            conductor_floor_m(parameters.wire_radius_m),
        ),
        _length(
            "height_m",
            "field.height",
            "optimize.group.geometry",
            parameters.height_m,
            0.5,
            0.0,
        ),
    ]
    initial = {
        "driver_half_length_m": band.driver_half_length_m,
        "reflector_half_length_m": band.reflector_half_length_m,
        "tip_gap_m": band.tip_gap_m,
        "height_m": parameters.height_m,
    }

    def build(values: Mapping[str, float]) -> HexbeamParameters:
        candidate_band = replace(
            band,
            driver_half_length_m=values["driver_half_length_m"],
            reflector_half_length_m=values["reflector_half_length_m"],
            tip_gap_m=values["tip_gap_m"],
        )
        candidate_bands = (
            *bands[:band_index],
            candidate_band,
            *bands[band_index + 1 :],
        )
        if band_index == 0:
            return replace(
                parameters,
                bands=candidate_bands,
                height_m=values["height_m"],
                frequency_hz=candidate_band.frequency_hz,
                driver_half_length_m=candidate_band.driver_half_length_m,
                reflector_half_length_m=candidate_band.reflector_half_length_m,
                tip_gap_m=candidate_band.tip_gap_m,
                feed_gap_m=candidate_band.feed_gap_m,
            )
        return replace(
            parameters,
            bands=candidate_bands,
            height_m=values["height_m"],
        )

    def build_model(candidate: AntennaDesignParameters) -> AntennaModel:
        if not isinstance(candidate, HexbeamParameters):
            raise TypeError("hexbeam band optimizer requires hexbeam parameters")
        return candidate.to_antenna(name="Optimization", active_band=band.label)

    def evaluation_frequency(candidate: AntennaDesignParameters) -> float:
        if not isinstance(candidate, HexbeamParameters):
            raise TypeError("hexbeam band optimizer requires hexbeam parameters")
        return _hexbeam_band_for_label(candidate, band.label).frequency_hz

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("driver_half_length_m", values["driver_half_length_m"]),
            positive_violation("reflector_half_length_m", values["reflector_half_length_m"]),
            positive_violation("tip_gap_m", values["tip_gap_m"]),
            non_negative_violation("height_m", values["height_m"]),
            _hexbeam_band_collision_violation(parameters, band),
        ]
        try:
            hexbeam_frame_geometry(
                turning_radius_m=band_radius_m,
                driver_half_length_m=values["driver_half_length_m"],
                reflector_half_length_m=values["reflector_half_length_m"],
                tip_gap_m=values["tip_gap_m"],
            )
        except HexbeamGeometryError as exc:
            message_keys = {
                "driver_half_length_m": "hexbeam.constraint.driver_length",
                "reflector_half_length_m": "hexbeam.constraint.reflector_length",
                "tip_gap_m": "hexbeam.constraint.tip_gap",
            }
            issues.append(
                violation(
                    exc.field,
                    1.0,
                    message_keys.get(exc.field, "hexbeam.constraint.driver_length"),
                )
            )
        if values["tip_gap_m"] <= 2.0 * parameters.wire_radius_m:
            issues.append(
                violation(
                    "tip_gap_m",
                    2.0 * parameters.wire_radius_m - values["tip_gap_m"],
                    "optimize.constraint.conductor_spacing",
                )
            )
        return collect(*issues)

    return AntennaOptimizerDescriptor(
        key="hexbeam_band",
        variables=tuple(variables),
        initial_values=initial,
        build_parameters=build,
        validate=validate,
        objectives=COMMON_OBJECTIVES,
        default_objective=FamilyOptimizationObjective.MAX_GAIN,
        context_note_key="optimize.context.hexbeam_band",
        model_builder=build_model,
        evaluation_frequency_hz=evaluation_frequency,
    )


def trap_yagi_descriptor(parameters: TrapYagiParameters) -> AntennaOptimizerDescriptor:
    variables: list[OptimizationVariable] = [
        _length(
            "driven_length_m",
            "field.length",
            "optimize.group.geometry",
            parameters.driven_length_m,
            0.15,
        ),
        OptimizationVariable(
            "reflector_scale",
            "trap_yagi.reflector_scale",
            "optimize.group.geometry",
            1.0,
            1.2,
            unit="fraction",
            step=0.005,
        ),
        _length(
            "reflector_spacing_m",
            "trap_yagi.reflector_spacing",
            "optimize.group.geometry",
            parameters.reflector_spacing_m,
            0.3,
            conductor_floor_m(parameters.wire_radius_m),
        ),
        _length(
            "trap_inset_m",
            "trap_yagi.trap_inset",
            "optimize.group.loads",
            parameters.trap_inset_m,
            0.2,
        ),
        OptimizationVariable(
            "trap_inductance_h",
            "trap_yagi.trap_inductance",
            "optimize.group.loads",
            parameters.trap_inductance_h * 0.5,
            parameters.trap_inductance_h * 2.0,
            unit="H",
            step=1e-8,
        ),
        _length(
            "height_m",
            "field.height",
            "optimize.group.geometry",
            parameters.height_m,
            0.5,
            0.0,
        ),
        _radius(parameters.wire_radius_m),
    ]
    if parameters.element_count == 3:
        variables.insert(
            3,
            OptimizationVariable(
                "director_scale",
                "trap_yagi.director_scale",
                "optimize.group.geometry",
                0.8,
                1.0,
                unit="fraction",
                step=0.005,
            ),
        )
        variables.insert(
            4,
            _length(
                "director_spacing_m",
                "trap_yagi.director_spacing",
                "optimize.group.geometry",
                parameters.director_spacing_m,
                0.3,
                conductor_floor_m(parameters.wire_radius_m),
            ),
        )
    initial = {
        "driven_length_m": parameters.driven_length_m,
        "reflector_scale": parameters.reflector_scale,
        "reflector_spacing_m": parameters.reflector_spacing_m,
        "trap_inset_m": parameters.trap_inset_m,
        "trap_inductance_h": parameters.trap_inductance_h,
        "height_m": parameters.height_m,
        "wire_radius_m": parameters.wire_radius_m,
    }
    if parameters.element_count == 3:
        initial["director_scale"] = parameters.director_scale
        initial["director_spacing_m"] = parameters.director_spacing_m

    def build(values: Mapping[str, float]) -> TrapYagiParameters:
        return replace(
            parameters,
            driven_length_m=values["driven_length_m"],
            reflector_scale=values["reflector_scale"],
            reflector_spacing_m=values["reflector_spacing_m"],
            trap_inset_m=values["trap_inset_m"],
            trap_inductance_h=values["trap_inductance_h"],
            height_m=values["height_m"],
            wire_radius_m=values["wire_radius_m"],
            director_scale=values.get("director_scale", parameters.director_scale),
            director_spacing_m=values.get("director_spacing_m", parameters.director_spacing_m),
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("driven_length_m", values["driven_length_m"]),
            positive_violation("reflector_spacing_m", values["reflector_spacing_m"]),
            positive_violation("trap_inset_m", values["trap_inset_m"]),
            positive_violation("trap_inductance_h", values["trap_inductance_h"]),
            non_negative_violation("height_m", values["height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
            positive_violation(
                "director_spacing_m",
                values.get("director_spacing_m", parameters.director_spacing_m),
            )
            if parameters.element_count == 3
            else None,
        ]
        shortest_half = (
            values["driven_length_m"]
            * min(1.0, values["reflector_scale"], values.get("director_scale", 1.0))
            / 2.0
        )
        if values["trap_inset_m"] >= shortest_half:
            issues.append(
                violation(
                    "trap_inset_m",
                    values["trap_inset_m"] - shortest_half,
                    "trap_yagi.constraint.trap_inset",
                )
            )
        if values["trap_inset_m"] <= 2.0 * values["wire_radius_m"]:
            issues.append(
                violation(
                    "trap_inset_m",
                    2.0 * values["wire_radius_m"] - values["trap_inset_m"],
                    "optimize.constraint.conductor_spacing",
                )
            )
        if values["reflector_spacing_m"] <= 2.0 * values["wire_radius_m"]:
            issues.append(
                violation(
                    "reflector_spacing_m",
                    2.0 * values["wire_radius_m"] - values["reflector_spacing_m"],
                    "optimize.constraint.conductor_spacing",
                )
            )
        if (
            parameters.element_count == 3
            and values.get("director_spacing_m", parameters.director_spacing_m)
            <= 2.0 * values["wire_radius_m"]
        ):
            issues.append(
                violation(
                    "director_spacing_m",
                    2.0 * values["wire_radius_m"]
                    - values.get("director_spacing_m", parameters.director_spacing_m),
                    "optimize.constraint.conductor_spacing",
                )
            )
        if not 1.0 <= values["reflector_scale"] <= 1.2:
            issues.append(
                violation(
                    "reflector_scale",
                    max(
                        values["reflector_scale"] - 1.2,
                        1.0 - values["reflector_scale"],
                    ),
                    "trap_yagi.constraint.reflector_scale",
                )
            )
        if parameters.element_count == 3:
            director_scale = values.get("director_scale", parameters.director_scale)
            if not 0.8 <= director_scale <= 1.0:
                issues.append(
                    violation(
                        "director_scale",
                        max(director_scale - 1.0, 0.8 - director_scale),
                        "trap_yagi.constraint.director_scale",
                    )
                )
        return collect(*issues)

    return _descriptor(
        "trap_yagi",
        tuple(variables),
        initial,
        build,
        validate,
        default_objective=FamilyOptimizationObjective.MAX_GAIN,
    )


def quad_beam_descriptor(parameters: QuadBeamParameters) -> AntennaOptimizerDescriptor:
    variables: list[OptimizationVariable] = [
        _length(
            "loop_side_m",
            "quad_beam.loop_side",
            "optimize.group.geometry",
            parameters.loop_side_m,
            0.15,
        ),
        _length(
            "reflector_spacing_m",
            "quad_beam.reflector_spacing",
            "optimize.group.geometry",
            parameters.reflector_spacing_m,
            0.3,
            conductor_floor_m(parameters.wire_radius_m),
        ),
        _length(
            "height_m",
            "field.height",
            "optimize.group.geometry",
            parameters.height_m,
            0.5,
            0.0,
        ),
        OptimizationVariable(
            "reflector_scale",
            "quad_beam.reflector_scale",
            "optimize.group.geometry",
            1.0,
            1.2,
            unit="fraction",
            step=0.005,
        ),
        _radius(parameters.wire_radius_m),
        _choice_ratio(
            "transformer_ratio",
            "quad_beam.transformer_ratio",
            parameters.transformer_ratio,
        ),
    ]
    if parameters.element_count == 3:
        variables.insert(
            2,
            _length(
                "director_spacing_m",
                "quad_beam.director_spacing",
                "optimize.group.geometry",
                parameters.director_spacing_m,
                0.3,
                conductor_floor_m(parameters.wire_radius_m),
            ),
        )
        variables.insert(
            3,
            OptimizationVariable(
                "director_scale",
                "quad_beam.director_scale",
                "optimize.group.geometry",
                0.8,
                1.0,
                unit="fraction",
                step=0.005,
            ),
        )
    initial = {
        "loop_side_m": parameters.loop_side_m,
        "reflector_spacing_m": parameters.reflector_spacing_m,
        "height_m": parameters.height_m,
        "reflector_scale": parameters.reflector_scale,
        "wire_radius_m": parameters.wire_radius_m,
        "transformer_ratio": parameters.transformer_ratio,
    }
    if parameters.element_count == 3:
        initial["director_spacing_m"] = parameters.director_spacing_m
        initial["director_scale"] = parameters.director_scale

    def build(values: Mapping[str, float]) -> QuadBeamParameters:
        return replace(
            parameters,
            loop_side_m=values["loop_side_m"],
            reflector_spacing_m=values["reflector_spacing_m"],
            height_m=values["height_m"],
            reflector_scale=values["reflector_scale"],
            director_spacing_m=values.get("director_spacing_m", parameters.director_spacing_m),
            director_scale=values.get("director_scale", parameters.director_scale),
            wire_radius_m=values["wire_radius_m"],
            transformer_ratio=values["transformer_ratio"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("loop_side_m", values["loop_side_m"]),
            positive_violation("reflector_spacing_m", values["reflector_spacing_m"]),
            non_negative_violation("height_m", values["height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
            positive_violation("transformer_ratio", values["transformer_ratio"]),
            positive_violation(
                "director_spacing_m",
                values.get("director_spacing_m", parameters.director_spacing_m),
            )
            if parameters.element_count == 3
            else None,
        ]
        if values["loop_side_m"] <= 2.0 * values["wire_radius_m"]:
            issues.append(
                violation(
                    "loop_side_m",
                    2.0 * values["wire_radius_m"] - values["loop_side_m"],
                    "optimize.constraint.conductor_spacing",
                )
            )
        if values["reflector_spacing_m"] <= 2.0 * values["wire_radius_m"]:
            issues.append(
                violation(
                    "reflector_spacing_m",
                    2.0 * values["wire_radius_m"] - values["reflector_spacing_m"],
                    "optimize.constraint.conductor_spacing",
                )
            )
        if (
            parameters.element_count == 3
            and values.get("director_spacing_m", parameters.director_spacing_m)
            <= 2.0 * values["wire_radius_m"]
        ):
            issues.append(
                violation(
                    "director_spacing_m",
                    2.0 * values["wire_radius_m"]
                    - values.get("director_spacing_m", parameters.director_spacing_m),
                    "optimize.constraint.conductor_spacing",
                )
            )
        if not 1.0 <= values["reflector_scale"] <= 1.2:
            issues.append(
                violation(
                    "reflector_scale",
                    max(
                        values["reflector_scale"] - 1.2,
                        1.0 - values["reflector_scale"],
                    ),
                    "quad_beam.constraint.reflector_scale",
                )
            )
        if parameters.element_count == 3:
            director_scale = values.get("director_scale", parameters.director_scale)
            if not 0.8 <= director_scale <= 1.0:
                issues.append(
                    violation(
                        "director_scale",
                        max(director_scale - 1.0, 0.8 - director_scale),
                        "quad_beam.constraint.director_scale",
                    )
                )
        return collect(*issues)

    return _descriptor(
        "quad_beam",
        tuple(variables),
        initial,
        build,
        validate,
        default_objective=FamilyOptimizationObjective.MAX_GAIN,
        context_note_key=(
            "optimize.feed_transformer.transformer_context"
            if parameters.transformer_ratio != 1.0
            else None
        ),
    )


def phased_beam_descriptor(
    parameters: PhasedBeamParameters,
) -> AntennaOptimizerDescriptor:
    if not parameters.is_zl_special:
        raise ValueError("HB9CV gamma/Tee matching is not modeled; optimizer unavailable")
    phase_impedance = parameters.phase_line_impedance_ohm
    phase_velocity = parameters.phase_line_velocity_factor
    phase_length = parameters.phase_line_length_m
    if phase_impedance is None or phase_velocity is None or phase_length is None:
        raise ValueError("ZL Special requires the phase-line fields")
    variables: list[OptimizationVariable] = [
        _length(
            "forward_length_m",
            "phased_beam.forward_length",
            "optimize.group.geometry",
            parameters.forward_length_m,
            0.15,
            conductor_floor_m(parameters.wire_radius_m, factor=4.0),
        ),
        _length(
            "rear_length_m",
            "phased_beam.rear_length",
            "optimize.group.geometry",
            parameters.rear_length_m,
            0.15,
            conductor_floor_m(parameters.wire_radius_m, factor=4.0),
        ),
        _length(
            "spacing_m",
            "field.spacing",
            "optimize.group.geometry",
            parameters.spacing_m,
            0.25,
            conductor_floor_m(parameters.wire_radius_m, factor=2.0),
        ),
        OptimizationVariable(
            "phase_line_impedance_ohm",
            "phased_beam.phase_line_impedance",
            "optimize.group.feed",
            max(1.0, phase_impedance * 0.5),
            phase_impedance * 1.5,
            unit="ohm",
            step=0.5,
        ),
        OptimizationVariable(
            "phase_line_velocity_factor",
            "phased_beam.phase_line_velocity_factor",
            "optimize.group.feed",
            max(0.1, phase_velocity * 0.8),
            min(1.0, phase_velocity * 1.2),
            unit="fraction",
            step=0.01,
        ),
        _length(
            "phase_line_length_m",
            "phased_beam.phase_line_length",
            "optimize.group.feed",
            phase_length,
            0.2,
            conductor_floor_m(parameters.wire_radius_m, factor=2.0),
        ),
        _length(
            "height_m",
            "field.height",
            "optimize.group.geometry",
            parameters.height_m,
            0.25,
            0.0,
        ),
        _radius(parameters.wire_radius_m),
    ]
    initial: dict[str, float] = {
        "forward_length_m": parameters.forward_length_m,
        "rear_length_m": parameters.rear_length_m,
        "spacing_m": parameters.spacing_m,
        "phase_line_impedance_ohm": phase_impedance,
        "phase_line_velocity_factor": phase_velocity,
        "phase_line_length_m": phase_length,
        "height_m": parameters.height_m,
        "wire_radius_m": parameters.wire_radius_m,
    }

    def build(values: Mapping[str, float]) -> PhasedBeamParameters:
        return replace(
            parameters,
            forward_length_m=values["forward_length_m"],
            rear_length_m=values["rear_length_m"],
            spacing_m=values["spacing_m"],
            phase_line_impedance_ohm=values["phase_line_impedance_ohm"],
            phase_line_velocity_factor=values["phase_line_velocity_factor"],
            phase_line_length_m=values["phase_line_length_m"],
            height_m=values["height_m"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("forward_length_m", values["forward_length_m"]),
            positive_violation("rear_length_m", values["rear_length_m"]),
            positive_violation("spacing_m", values["spacing_m"]),
            positive_violation("phase_line_impedance_ohm", values["phase_line_impedance_ohm"]),
            positive_violation(
                "phase_line_velocity_factor",
                values["phase_line_velocity_factor"],
            ),
            positive_violation("phase_line_length_m", values["phase_line_length_m"]),
            non_negative_violation("height_m", values["height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        ]
        if values["phase_line_velocity_factor"] > 1.0:
            issues.append(
                violation(
                    "phase_line_velocity_factor",
                    values["phase_line_velocity_factor"] - 1.0,
                    "optimize.constraint.phased_beam_velocity_factor",
                )
            )
        clearance = 2.0 * values["wire_radius_m"]
        if values["spacing_m"] <= clearance:
            issues.append(
                violation(
                    "spacing_m",
                    clearance - values["spacing_m"],
                    "optimize.constraint.conductor_spacing",
                )
            )
        if values["phase_line_length_m"] < values["spacing_m"]:
            issues.append(
                violation(
                    "phase_line_length_m",
                    values["spacing_m"] - values["phase_line_length_m"],
                    "optimize.constraint.phased_beam_phase_line",
                )
            )
        longest_half = max(values["forward_length_m"], values["rear_length_m"]) / 2.0
        if parameters.polarization.value == "vertical" and values["height_m"] <= longest_half:
            issues.append(
                violation(
                    "height_m",
                    longest_half - values["height_m"],
                    "optimize.constraint.phased_beam_ground_clearance",
                )
            )
        return collect(*issues)

    return _descriptor(
        "phased_beam",
        tuple(variables),
        initial,
        build,
        validate,
        default_objective=FamilyOptimizationObjective.MAX_GAIN,
        supports_boom_constraint=True,
        context_note_key="optimize.context.phased_beam_matching",
    )


def quagi_descriptor(parameters: QuagiParameters) -> AntennaOptimizerDescriptor:
    directors = parameters.directors
    max_radius = max(parameters.loop_radius_m, parameters.director_radius_m)
    clearance = conductor_floor_m(max_radius, factor=2.0)
    variables: list[OptimizationVariable] = [
        _length(
            "reflector_side_m",
            "quagi.reflector_side",
            "optimize.group.geometry",
            parameters.reflector_side_m,
            0.15,
            conductor_floor_m(parameters.loop_radius_m, factor=4.0),
        ),
        _length(
            "driven_side_m",
            "quagi.driven_side",
            "optimize.group.geometry",
            parameters.driven_side_m,
            0.15,
            conductor_floor_m(parameters.loop_radius_m, factor=4.0),
        ),
        _length(
            "driven_position_m",
            "quagi.driven_position",
            "optimize.group.geometry",
            parameters.driven_position_m,
            0.3,
            clearance,
        ),
    ]
    initial: dict[str, float] = {
        "reflector_side_m": parameters.reflector_side_m,
        "driven_side_m": parameters.driven_side_m,
        "driven_position_m": parameters.driven_position_m,
        "height_m": parameters.height_m,
        "loop_radius_m": parameters.loop_radius_m,
        "director_radius_m": parameters.director_radius_m,
    }
    previous_position = parameters.driven_position_m
    for index, director in enumerate(directors):
        length_name = f"director_length_{index}"
        gap_name = f"director_gap_{index}"
        variables.append(
            _length(
                length_name,
                "geometry.element_length",
                "optimize.group.geometry",
                director.length_m,
                0.15,
                conductor_floor_m(parameters.director_radius_m, factor=4.0),
            )
        )
        gap = director.position_m - previous_position
        variables.append(
            _length(
                gap_name,
                "quagi.director_spacing",
                "optimize.group.geometry",
                gap,
                0.3,
                clearance,
            )
        )
        initial[length_name] = director.length_m
        initial[gap_name] = gap
        previous_position = director.position_m
    height_low, height_high = around(parameters.height_m, 0.3, minimum=0.0)
    variables.append(
        OptimizationVariable(
            "height_m",
            "field.height",
            "optimize.group.geometry",
            height_low,
            height_high,
            step=relative_step(height_low, height_high),
        )
    )
    for name, label_key, value in (
        ("loop_radius_m", "quagi.loop_radius", parameters.loop_radius_m),
        ("director_radius_m", "quagi.director_radius", parameters.director_radius_m),
    ):
        low, high = radius_around(value)
        variables.append(
            OptimizationVariable(
                name,
                label_key,
                "optimize.group.conductor",
                low,
                high,
                unit="radius",
                step=0.0001,
            )
        )

    def build(values: Mapping[str, float]) -> QuagiParameters:
        updated_directors: list[QuagiDirector] = []
        position = values["driven_position_m"]
        for index, _director in enumerate(directors):
            position += values[f"director_gap_{index}"]
            updated_directors.append(
                QuagiDirector(
                    position_m=position,
                    length_m=values[f"director_length_{index}"],
                )
            )
        return replace(
            parameters,
            reflector_side_m=values["reflector_side_m"],
            driven_side_m=values["driven_side_m"],
            driven_position_m=values["driven_position_m"],
            directors=tuple(updated_directors),
            height_m=values["height_m"],
            loop_radius_m=values["loop_radius_m"],
            director_radius_m=values["director_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("reflector_side_m", values["reflector_side_m"]),
            positive_violation("driven_side_m", values["driven_side_m"]),
            positive_violation("driven_position_m", values["driven_position_m"]),
            non_negative_violation("height_m", values["height_m"]),
            positive_violation("loop_radius_m", values["loop_radius_m"]),
            positive_violation("director_radius_m", values["director_radius_m"]),
        ]
        current_radius = max(values["loop_radius_m"], values["director_radius_m"])
        current_clearance = conductor_floor_m(current_radius, factor=2.0)
        if values["reflector_side_m"] <= 2.0 * values["loop_radius_m"]:
            issues.append(
                violation(
                    "reflector_side_m",
                    2.0 * values["loop_radius_m"] - values["reflector_side_m"],
                    "optimize.constraint.conductor_spacing",
                )
            )
        if values["driven_side_m"] <= 2.0 * values["loop_radius_m"]:
            issues.append(
                violation(
                    "driven_side_m",
                    2.0 * values["loop_radius_m"] - values["driven_side_m"],
                    "optimize.constraint.conductor_spacing",
                )
            )
        if values["driven_position_m"] < current_clearance:
            issues.append(
                violation(
                    "driven_position_m",
                    current_clearance - values["driven_position_m"],
                    "optimize.constraint.conductor_spacing",
                )
            )
        max_length = 0.0
        for index, _director in enumerate(directors):
            length_name = f"director_length_{index}"
            gap_name = f"director_gap_{index}"
            issues.append(positive_violation(length_name, values[length_name]))
            gap = values[gap_name]
            if gap < current_clearance:
                issues.append(
                    violation(
                        gap_name,
                        current_clearance - gap,
                        "optimize.constraint.conductor_spacing",
                    )
                )
            max_length = max(max_length, values[length_name])
        loop_half = max(values["reflector_side_m"], values["driven_side_m"]) / 2.0
        if parameters.polarization.value == "vertical":
            vertical_extent = max(loop_half, max_length / 2.0)
        else:
            vertical_extent = loop_half
        if values["height_m"] <= vertical_extent:
            issues.append(
                violation(
                    "height_m",
                    vertical_extent - values["height_m"],
                    "optimize.constraint.quagi_ground_clearance",
                )
            )
        return collect(*issues)

    return _descriptor(
        "quagi",
        tuple(variables),
        initial,
        build,
        validate,
        default_objective=FamilyOptimizationObjective.MAX_GAIN,
        supports_boom_constraint=True,
    )


def moxon_descriptor(parameters: MoxonParameters) -> AntennaOptimizerDescriptor:
    wavelength = units.SPEED_OF_LIGHT_M_PER_S / parameters.frequency_hz
    gap_low = max(
        conductor_floor_m(parameters.wire_radius_m),
        MOXON_GAP_MIN_WAVELENGTH_RATIO * wavelength,
        MOXON_GAP_MIN_DEPTH_RATIO * parameters.depth_m,
        MOXON_GAP_MIN_WIDTH_RATIO * parameters.width_m,
    )
    gap_high = min(
        MOXON_GAP_MAX_WAVELENGTH_RATIO * wavelength,
        MOXON_GAP_MAX_DEPTH_RATIO * parameters.depth_m,
        MOXON_GAP_MAX_WIDTH_RATIO * parameters.width_m,
    )
    variables = (
        _length("width_m", "moxon.width", "optimize.group.geometry", parameters.width_m, 0.15),
        _length("depth_m", "moxon.depth", "optimize.group.geometry", parameters.depth_m, 0.25),
        _length(
            "gap_m",
            "moxon.gap",
            "optimize.group.geometry",
            parameters.gap_m,
            0.35,
            gap_low,
            gap_high,
        ),
        _length(
            "reflector_tip_m",
            "moxon.reflector_tip",
            "optimize.group.geometry",
            parameters.reflector_tip_m,
            0.5,
            conductor_floor_m(parameters.wire_radius_m),
        ),
        _length(
            "height_m", "field.height", "optimize.group.geometry", parameters.height_m, 0.25, 0.0
        ),
        _radius(parameters.wire_radius_m),
    )
    initial = {
        "width_m": parameters.width_m,
        "depth_m": parameters.depth_m,
        "gap_m": parameters.gap_m,
        "reflector_tip_m": parameters.reflector_tip_m,
        "height_m": parameters.height_m,
        "wire_radius_m": parameters.wire_radius_m,
    }

    def driven_tip(values: Mapping[str, float]) -> float:
        return values["depth_m"] - values["gap_m"] - values["reflector_tip_m"]

    def build(values: Mapping[str, float]) -> MoxonParameters:
        return replace(
            parameters,
            width_m=values["width_m"],
            depth_m=values["depth_m"],
            reflector_tip_m=values["reflector_tip_m"],
            driven_tip_m=driven_tip(values),
            height_m=values["height_m"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("width_m", values["width_m"]),
            positive_violation("depth_m", values["depth_m"]),
            positive_violation("gap_m", values["gap_m"]),
            positive_violation("reflector_tip_m", values["reflector_tip_m"]),
            positive_violation("height_m", values["height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        ]
        candidate_driven_tip = driven_tip(values)
        if candidate_driven_tip <= 0.0:
            issues.append(
                violation(
                    "gap_m",
                    -candidate_driven_tip,
                    "optimize.constraint.moxon_gap",
                )
            )
        if candidate_driven_tip > 0.0:
            for issue in validate_moxon_geometry(
                frequency_hz=parameters.frequency_hz,
                width_m=values["width_m"],
                depth_m=values["depth_m"],
                reflector_tip_m=values["reflector_tip_m"],
                driven_tip_m=candidate_driven_tip,
                wire_radius_m=values["wire_radius_m"],
            ):
                issues.append(
                    violation(
                        issue.field,
                        1.0,
                        (
                            "optimize.constraint.conductor_spacing"
                            if issue.kind is MoxonGeometryIssueKind.GAP_CLEARANCE
                            else "optimize.constraint.moxon_geometry"
                        ),
                    )
                )
        return collect(*issues)

    return _descriptor(
        "moxon",
        variables,
        initial,
        build,
        validate,
        default_objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
        supports_boom_constraint=True,
    )


_TRAPPED_VERTICAL_OBJECTIVES = frozenset(
    {
        FamilyOptimizationObjective.MIN_SWR,
        FamilyOptimizationObjective.MIN_SWR_OPERATING,
        FamilyOptimizationObjective.MAX_EFFICIENCY,
    }
)


def trapped_vertical_descriptor(
    parameters: TrappedVerticalParameters,
) -> AntennaOptimizerDescriptor:
    variables: list[OptimizationVariable] = []
    initial: dict[str, float] = {}
    height_low, height_high = around(parameters.radiator_height_m, 0.2, minimum=1e-6)
    variables.append(
        OptimizationVariable(
            "radiator_height_m",
            "trapped_vertical.radiator_height",
            "optimize.group.geometry",
            height_low,
            height_high,
            step=relative_step(height_low, height_high),
        )
    )
    initial["radiator_height_m"] = parameters.radiator_height_m
    base_low, base_high = around(parameters.base_height_m, 0.5, minimum=0.0)
    if base_high <= base_low:
        base_high = base_low + max(abs(parameters.base_height_m) * 0.1, 0.1)
    variables.append(
        OptimizationVariable(
            "base_height_m",
            "field.base_height",
            "optimize.group.geometry",
            base_low,
            base_high,
            step=relative_step(base_low, base_high),
        )
    )
    initial["base_height_m"] = parameters.base_height_m

    for index, trap in enumerate(parameters.traps, start=1):
        position_low, position_high = around(trap.position_m, 0.25, minimum=1e-4)
        variables.append(
            OptimizationVariable(
                f"trap_{index}_position_m",
                "trapped_vertical.trap_position",
                "optimize.group.loads",
                position_low,
                position_high,
                step=relative_step(position_low, position_high),
            )
        )
        initial[f"trap_{index}_position_m"] = trap.position_m
        inductance_low = max(1e-9, trap.inductance_h * 0.5)
        inductance_high = trap.inductance_h * 1.5
        variables.append(
            OptimizationVariable(
                f"trap_{index}_inductance_h",
                "trapped_vertical.trap_inductance",
                "optimize.group.loads",
                inductance_low,
                inductance_high,
                unit="H",
                step=max((inductance_high - inductance_low) / 100.0, 1e-9),
            )
        )
        initial[f"trap_{index}_inductance_h"] = trap.inductance_h
        capacitance_low = max(1e-15, trap.capacitance_f * 0.5)
        capacitance_high = trap.capacitance_f * 1.5
        variables.append(
            OptimizationVariable(
                f"trap_{index}_capacitance_f",
                "trapped_vertical.trap_capacitance",
                "optimize.group.loads",
                capacitance_low,
                capacitance_high,
                unit="F",
                step=max((capacitance_high - capacitance_low) / 100.0, 1e-15),
            )
        )
        initial[f"trap_{index}_capacitance_f"] = trap.capacitance_f
        if trap.resistance_ohm > 0.0:
            resistance_low, resistance_high = around(
                trap.resistance_ohm,
                0.5,
                minimum=1e-6,
            )
            variables.append(
                OptimizationVariable(
                    f"trap_{index}_resistance_ohm",
                    "trapped_vertical.trap_resistance",
                    "optimize.group.loads",
                    resistance_low,
                    resistance_high,
                    unit="ohm",
                    step=relative_step(resistance_low, resistance_high),
                )
            )
            initial[f"trap_{index}_resistance_ohm"] = trap.resistance_ohm

    for index, group in enumerate(parameters.radial_groups, start=1):
        count_low = max(1, round(group.count * 0.5))
        count_high = min(MAX_RADIALS, max(group.count + 4, group.count * 2))
        if count_high <= count_low:
            count_high = min(MAX_RADIALS, count_low + 1)
        variables.append(
            OptimizationVariable(
                f"radial_{index}_count",
                "trapped_vertical.radial_count",
                "optimize.group.loads",
                float(count_low),
                float(count_high),
                kind=VariableKind.INTEGER,
                unit="count",
                step=1.0,
            )
        )
        initial[f"radial_{index}_count"] = float(group.count)
        length_low, length_high = around(group.length_m, 0.3, minimum=1e-6)
        variables.append(
            OptimizationVariable(
                f"radial_{index}_length_m",
                "trapped_vertical.radial_length",
                "optimize.group.loads",
                length_low,
                length_high,
                step=relative_step(length_low, length_high),
            )
        )
        initial[f"radial_{index}_length_m"] = group.length_m

    if parameters.top_hat_enabled:
        hat_low, hat_high = around(parameters.top_hat_radius_m, 0.5, minimum=1e-6)
        variables.append(
            OptimizationVariable(
                "top_hat_radius_m",
                "vertical.top_hat_radius",
                "optimize.group.loads",
                hat_low,
                hat_high,
                step=relative_step(hat_low, hat_high),
            )
        )
        initial["top_hat_radius_m"] = parameters.top_hat_radius_m
        top_hat_low = max(1, parameters.top_hat_wire_count - 2)
        top_hat_high = min(
            MAX_TOP_HAT_WIRES,
            max(parameters.top_hat_wire_count + 4, parameters.top_hat_wire_count * 2),
        )
        if top_hat_high <= top_hat_low:
            top_hat_high = min(MAX_TOP_HAT_WIRES, top_hat_low + 1)
        variables.append(
            OptimizationVariable(
                "top_hat_wire_count",
                "vertical.top_hat_wires",
                "optimize.group.loads",
                float(top_hat_low),
                float(top_hat_high),
                kind=VariableKind.INTEGER,
                unit="count",
                step=1.0,
            )
        )
        initial["top_hat_wire_count"] = float(parameters.top_hat_wire_count)

    if parameters.loading_coil_enabled:
        coil_low = max(1e-9, parameters.loading_coil_inductance_h * 0.5)
        coil_high = parameters.loading_coil_inductance_h * 1.5
        variables.append(
            OptimizationVariable(
                "loading_coil_inductance_h",
                "vertical.loading_coil_inductance",
                "optimize.group.loads",
                coil_low,
                coil_high,
                unit="H",
                step=max((coil_high - coil_low) / 100.0, 1e-9),
            )
        )
        initial["loading_coil_inductance_h"] = parameters.loading_coil_inductance_h
        if parameters.loading_coil_offset_m > 0.0:
            offset_low, offset_high = around(
                parameters.loading_coil_offset_m,
                0.5,
                minimum=0.0,
                maximum=height_high,
            )
        else:
            offset_low = 0.0
            offset_high = max(height_high, 0.1)
        if offset_high <= offset_low:
            offset_high = offset_low + max(abs(parameters.loading_coil_offset_m) * 0.1, 0.1)
        variables.append(
            OptimizationVariable(
                "loading_coil_offset_m",
                "vertical.loading_coil_offset",
                "optimize.group.loads",
                offset_low,
                offset_high,
                step=relative_step(offset_low, offset_high),
            )
        )
        initial["loading_coil_offset_m"] = parameters.loading_coil_offset_m
        if parameters.loading_coil_resistance_ohm > 0.0:
            coil_r_low, coil_r_high = around(
                parameters.loading_coil_resistance_ohm,
                0.5,
                minimum=1e-6,
            )
            variables.append(
                OptimizationVariable(
                    "loading_coil_resistance_ohm",
                    "vertical.loading_coil_resistance",
                    "optimize.group.loads",
                    coil_r_low,
                    coil_r_high,
                    unit="ohm",
                    step=relative_step(coil_r_low, coil_r_high),
                )
            )
            initial["loading_coil_resistance_ohm"] = parameters.loading_coil_resistance_ohm

    radius_low, radius_high = radius_around(parameters.wire_radius_m)
    variables.append(
        OptimizationVariable(
            "wire_radius_m",
            "field.wire_radius",
            "optimize.group.conductor",
            radius_low,
            radius_high,
            unit="radius",
            step=0.0001,
        )
    )
    initial["wire_radius_m"] = parameters.wire_radius_m

    def build(values: Mapping[str, float]) -> TrappedVerticalParameters:
        traps = tuple(
            TrappedVerticalTrap(
                position_m=values.get(f"trap_{index}_position_m", trap.position_m),
                inductance_h=values.get(f"trap_{index}_inductance_h", trap.inductance_h),
                capacitance_f=values.get(f"trap_{index}_capacitance_f", trap.capacitance_f),
                resistance_ohm=values.get(
                    f"trap_{index}_resistance_ohm",
                    trap.resistance_ohm,
                ),
            )
            for index, trap in enumerate(parameters.traps, start=1)
        )
        radial_groups = tuple(
            TrappedVerticalRadialGroup(
                count=round(values.get(f"radial_{index}_count", float(group.count))),
                length_m=values.get(f"radial_{index}_length_m", group.length_m),
                angle_deg=group.angle_deg,
                droop_deg=group.droop_deg,
                band_frequency_hz=group.band_frequency_hz,
            )
            for index, group in enumerate(parameters.radial_groups, start=1)
        )
        return replace(
            parameters,
            radiator_height_m=values["radiator_height_m"],
            base_height_m=values["base_height_m"],
            traps=traps,
            radial_groups=radial_groups,
            wire_radius_m=values["wire_radius_m"],
            top_hat_radius_m=values.get("top_hat_radius_m", parameters.top_hat_radius_m),
            top_hat_wire_count=round(
                values.get("top_hat_wire_count", float(parameters.top_hat_wire_count))
            ),
            loading_coil_offset_m=values.get(
                "loading_coil_offset_m",
                parameters.loading_coil_offset_m,
            ),
            loading_coil_inductance_h=values.get(
                "loading_coil_inductance_h",
                parameters.loading_coil_inductance_h,
            ),
            loading_coil_resistance_ohm=values.get(
                "loading_coil_resistance_ohm",
                parameters.loading_coil_resistance_ohm,
            ),
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("radiator_height_m", values["radiator_height_m"]),
            non_negative_violation("base_height_m", values["base_height_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        ]
        positions: list[float] = []
        for index, trap in enumerate(parameters.traps, start=1):
            position = values.get(f"trap_{index}_position_m", trap.position_m)
            inductance = values.get(f"trap_{index}_inductance_h", trap.inductance_h)
            capacitance = values.get(f"trap_{index}_capacitance_f", trap.capacitance_f)
            resistance = values.get(
                f"trap_{index}_resistance_ohm",
                trap.resistance_ohm,
            )
            issues.extend(
                [
                    positive_violation(f"trap_{index}_position_m", position),
                    positive_violation(f"trap_{index}_inductance_h", inductance),
                    positive_violation(f"trap_{index}_capacitance_f", capacitance),
                    non_negative_violation(f"trap_{index}_resistance_ohm", resistance),
                ]
            )
            if position >= values["radiator_height_m"]:
                issues.append(
                    violation(
                        f"trap_{index}_position_m",
                        position - values["radiator_height_m"],
                        "optimize.constraint.trapped_vertical_trap_height",
                    )
                )
            if positions and position <= positions[-1]:
                issues.append(
                    violation(
                        f"trap_{index}_position_m",
                        positions[-1] - position + 1e-9,
                        "optimize.constraint.trapped_vertical_trap_order",
                    )
                )
            positions.append(position)
        for index, group in enumerate(parameters.radial_groups, start=1):
            count = values.get(f"radial_{index}_count", float(group.count))
            length = values.get(f"radial_{index}_length_m", group.length_m)
            issues.extend(
                [
                    None
                    if 1.0 <= count <= MAX_RADIALS
                    else violation(
                        f"radial_{index}_count",
                        1.0 if count < 1.0 else count - MAX_RADIALS,
                        "optimize.constraint.radial_count",
                    ),
                    positive_violation(f"radial_{index}_length_m", length),
                ]
            )
            tip_height = values["base_height_m"] - length * math.sin(math.radians(group.droop_deg))
            if tip_height < -1e-9:
                issues.append(
                    violation(
                        f"radial_{index}_length_m",
                        -tip_height,
                        "optimize.constraint.radial_tip_height",
                    )
                )
        if parameters.top_hat_enabled:
            issues.extend(
                [
                    positive_violation(
                        "top_hat_radius_m",
                        values["top_hat_radius_m"],
                    ),
                    None
                    if values["top_hat_wire_count"] >= 1.0
                    else violation(
                        "top_hat_wire_count",
                        1.0,
                        "optimize.constraint.top_hat_wires",
                    ),
                ]
            )
        if parameters.loading_coil_enabled:
            issues.extend(
                [
                    positive_violation(
                        "loading_coil_inductance_h",
                        values["loading_coil_inductance_h"],
                    ),
                    non_negative_violation(
                        "loading_coil_offset_m",
                        values["loading_coil_offset_m"],
                    ),
                ]
            )
            if values["loading_coil_offset_m"] > values["radiator_height_m"]:
                issues.append(
                    violation(
                        "loading_coil_offset_m",
                        values["loading_coil_offset_m"] - values["radiator_height_m"],
                        "optimize.constraint.coil_offset",
                    )
                )
        return collect(*issues)

    return _descriptor(
        "trapped_vertical",
        tuple(variables),
        initial,
        build,
        validate,
        default_objective=FamilyOptimizationObjective.MIN_SWR,
        context_note_key="optimize.context.trapped_vertical",
        objectives=_TRAPPED_VERTICAL_OBJECTIVES,
        recommends_bound_hits=True,
    )


_EGGBEATER_OBJECTIVES = COMMON_OBJECTIVES | frozenset(
    {
        FamilyOptimizationObjective.MAX_CP_GAIN,
        FamilyOptimizationObjective.MIN_AXIAL_RATIO,
    }
)


def eggbeater_descriptor(parameters: EggbeaterParameters) -> AntennaOptimizerDescriptor:
    variables: list[OptimizationVariable] = []
    initial: dict[str, float] = {}
    separation_floor = 2.0 * parameters.wire_radius_m + 1e-6
    if parameters.is_eggbeater:
        circumference_low, circumference_high = around(
            parameters.loop_circumference_m,
            0.10,
            minimum=2.0 * math.pi * parameters.wire_radius_m + 1e-6,
        )
        variables.append(
            OptimizationVariable(
                "loop_circumference_m",
                "eggbeater.loop_circumference",
                "optimize.group.geometry",
                circumference_low,
                circumference_high,
                step=relative_step(circumference_low, circumference_high),
            )
        )
        height_minimum = (
            parameters.reflector_spacing_m + 1e-6 if parameters.reflector_enabled else 0.0
        )
        height_low, height_high = around(
            parameters.height_m,
            0.25,
            minimum=height_minimum,
        )
        variables.append(
            OptimizationVariable(
                "height_m",
                "eggbeater.height",
                "optimize.group.geometry",
                height_low,
                height_high,
                step=relative_step(height_low, height_high),
            )
        )
        separation_low, separation_high = around(
            parameters.crossing_separation_m,
            0.50,
            minimum=separation_floor,
        )
        variables.append(
            OptimizationVariable(
                "crossing_separation_m",
                "eggbeater.crossing_separation",
                "optimize.group.geometry",
                separation_low,
                separation_high,
                step=relative_step(separation_low, separation_high),
            )
        )
        if parameters.reflector_enabled:
            radial_low, radial_high = around(
                parameters.reflector_radial_length_m,
                0.20,
                minimum=1e-6,
            )
            variables.append(
                OptimizationVariable(
                    "reflector_radial_length_m",
                    "eggbeater.reflector_radial_length",
                    "optimize.group.geometry",
                    radial_low,
                    radial_high,
                    step=relative_step(radial_low, radial_high),
                )
            )
            spacing_low, spacing_high = around(
                parameters.reflector_spacing_m,
                0.30,
                minimum=1e-6,
            )
            variables.append(
                OptimizationVariable(
                    "reflector_spacing_m",
                    "eggbeater.reflector_spacing",
                    "optimize.group.geometry",
                    spacing_low,
                    spacing_high,
                    step=relative_step(spacing_low, spacing_high),
                )
            )
        amplitude_low, amplitude_high = around(
            parameters.ideal_source_amplitude_ratio,
            0.50,
            minimum=0.05,
        )
        variables.append(
            OptimizationVariable(
                "ideal_source_amplitude_ratio",
                "eggbeater.ideal_source_amplitude_ratio",
                "optimize.group.feed",
                amplitude_low,
                amplitude_high,
                unit="ratio",
                step=relative_step(amplitude_low, amplitude_high),
            )
        )
        phase_low = max(-360.0, parameters.ideal_source_phase_deg - 45.0)
        phase_high = min(360.0, parameters.ideal_source_phase_deg + 45.0)
        variables.append(
            OptimizationVariable(
                "ideal_source_phase_deg",
                "eggbeater.ideal_source_phase",
                "optimize.group.feed",
                phase_low,
                phase_high,
                unit="deg",
                step=1.0,
            )
        )
        initial.update(
            {
                "loop_circumference_m": parameters.loop_circumference_m,
                "height_m": parameters.height_m,
                "crossing_separation_m": parameters.crossing_separation_m,
                "ideal_source_amplitude_ratio": parameters.ideal_source_amplitude_ratio,
                "ideal_source_phase_deg": parameters.ideal_source_phase_deg,
            }
        )
        if parameters.reflector_enabled:
            initial["reflector_radial_length_m"] = parameters.reflector_radial_length_m
            initial["reflector_spacing_m"] = parameters.reflector_spacing_m
    else:
        dipole_low, dipole_high = around(
            parameters.dipole_length_m,
            0.10,
            minimum=separation_floor,
        )
        variables.append(
            OptimizationVariable(
                "dipole_length_m",
                "eggbeater.dipole_length",
                "optimize.group.geometry",
                dipole_low,
                dipole_high,
                step=relative_step(dipole_low, dipole_high),
            )
        )
        height_low, height_high = around(
            parameters.height_m,
            0.20,
            minimum=parameters.crossing_separation_m / 2.0 + 1e-6,
        )
        variables.append(
            OptimizationVariable(
                "height_m",
                "eggbeater.height",
                "optimize.group.geometry",
                height_low,
                height_high,
                step=relative_step(height_low, height_high),
            )
        )
        separation_low, separation_high = around(
            parameters.crossing_separation_m,
            0.50,
            minimum=separation_floor,
        )
        variables.append(
            OptimizationVariable(
                "crossing_separation_m",
                "eggbeater.crossing_separation",
                "optimize.group.geometry",
                separation_low,
                separation_high,
                step=relative_step(separation_low, separation_high),
            )
        )
        impedance_low, impedance_high = around(
            parameters.phase_line_impedance_ohm,
            0.50,
            minimum=1.0,
        )
        variables.append(
            OptimizationVariable(
                "phase_line_impedance_ohm",
                "eggbeater.phase_line_impedance",
                "optimize.group.feed",
                impedance_low,
                impedance_high,
                unit="ohm",
                step=relative_step(impedance_low, impedance_high),
            )
        )
        electrical_low, electrical_high = around(
            parameters.phase_line_electrical_length_deg,
            0.25,
            minimum=1.0,
            maximum=179.0,
        )
        variables.append(
            OptimizationVariable(
                "phase_line_electrical_length_deg",
                "eggbeater.phase_line_electrical_length",
                "optimize.group.feed",
                electrical_low,
                electrical_high,
                unit="deg",
                step=1.0,
            )
        )
        initial.update(
            {
                "dipole_length_m": parameters.dipole_length_m,
                "height_m": parameters.height_m,
                "crossing_separation_m": parameters.crossing_separation_m,
                "phase_line_impedance_ohm": parameters.phase_line_impedance_ohm,
                "phase_line_electrical_length_deg": (parameters.phase_line_electrical_length_deg),
            }
        )
    variables.append(_radius(parameters.wire_radius_m))
    initial["wire_radius_m"] = parameters.wire_radius_m

    def build(values: Mapping[str, float]) -> EggbeaterParameters:
        updated = replace(
            parameters,
            height_m=values["height_m"],
            crossing_separation_m=values["crossing_separation_m"],
            wire_radius_m=values["wire_radius_m"],
        )
        if parameters.is_eggbeater:
            return replace(
                updated,
                loop_circumference_m=values["loop_circumference_m"],
                reflector_radial_length_m=values.get(
                    "reflector_radial_length_m",
                    parameters.reflector_radial_length_m,
                ),
                reflector_spacing_m=values.get(
                    "reflector_spacing_m",
                    parameters.reflector_spacing_m,
                ),
                ideal_source_amplitude_ratio=values["ideal_source_amplitude_ratio"],
                ideal_source_phase_deg=values["ideal_source_phase_deg"],
            )
        return replace(
            updated,
            dipole_length_m=values["dipole_length_m"],
            phase_line_impedance_ohm=values["phase_line_impedance_ohm"],
            phase_line_electrical_length_deg=values["phase_line_electrical_length_deg"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("height_m", values["height_m"]),
            positive_violation("crossing_separation_m", values["crossing_separation_m"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        ]
        separation = values["crossing_separation_m"]
        wire_radius = values["wire_radius_m"]
        if separation <= 2.0 * wire_radius:
            issues.append(
                violation(
                    "crossing_separation_m",
                    2.0 * wire_radius - separation,
                    "optimize.constraint.conductor_spacing",
                )
            )
        if parameters.is_eggbeater:
            issues.append(
                positive_violation(
                    "loop_circumference_m",
                    values["loop_circumference_m"],
                )
            )
            if values["loop_circumference_m"] <= 2.0 * math.pi * wire_radius:
                issues.append(
                    violation(
                        "loop_circumference_m",
                        2.0 * math.pi * wire_radius - values["loop_circumference_m"],
                        "optimize.constraint.positive",
                    )
                )
            issues.extend(
                [
                    positive_violation(
                        "ideal_source_amplitude_ratio",
                        values["ideal_source_amplitude_ratio"],
                    ),
                    None
                    if math.isfinite(values["ideal_source_phase_deg"])
                    else violation(
                        "ideal_source_phase_deg",
                        1.0,
                        "optimize.constraint.positive",
                    ),
                ]
            )
            if parameters.reflector_enabled:
                issues.extend(
                    [
                        positive_violation(
                            "reflector_radial_length_m",
                            values["reflector_radial_length_m"],
                        ),
                        positive_violation(
                            "reflector_spacing_m",
                            values["reflector_spacing_m"],
                        ),
                    ]
                )
                if values["reflector_spacing_m"] >= values["height_m"]:
                    issues.append(
                        violation(
                            "reflector_spacing_m",
                            values["reflector_spacing_m"] - values["height_m"] + 1e-9,
                            "optimize.constraint.eggbeater_reflector_height",
                        )
                    )
        else:
            issues.extend(
                [
                    positive_violation("dipole_length_m", values["dipole_length_m"]),
                    positive_violation(
                        "phase_line_impedance_ohm",
                        values["phase_line_impedance_ohm"],
                    ),
                    None
                    if 0.0 < values["phase_line_electrical_length_deg"] < 360.0
                    else violation(
                        "phase_line_electrical_length_deg",
                        values["phase_line_electrical_length_deg"],
                        "optimize.constraint.eggbeater_phase_line",
                    ),
                ]
            )
            if values["dipole_length_m"] <= 2.0 * wire_radius:
                issues.append(
                    violation(
                        "dipole_length_m",
                        2.0 * wire_radius - values["dipole_length_m"],
                        "optimize.constraint.conductor_spacing",
                    )
                )
            if values["height_m"] <= separation / 2.0:
                issues.append(
                    violation(
                        "height_m",
                        separation / 2.0 - values["height_m"],
                        "optimize.constraint.positive",
                    )
                )
        return collect(*issues)

    return _descriptor(
        "eggbeater",
        tuple(variables),
        initial,
        build,
        validate,
        default_objective=FamilyOptimizationObjective.MAX_CP_GAIN,
        context_note_key="optimize.context.eggbeater",
        objectives=_EGGBEATER_OBJECTIVES,
        recommends_bound_hits=True,
    )


_RX_OBJECTIVES = COMMON_OBJECTIVES | frozenset(
    {
        FamilyOptimizationObjective.MAX_RDF,
        FamilyOptimizationObjective.MAX_NULL_DEPTH,
    }
)


def terminated_loop_descriptor(
    parameters: TerminatedLoopParameters,
) -> AntennaOptimizerDescriptor:
    variables: list[OptimizationVariable] = [
        _length(
            "width_m",
            "terminated_loop.width",
            "optimize.group.geometry",
            parameters.width_m,
            0.2,
            2.0 * parameters.wire_radius_m + 1e-6,
        ),
        _length(
            "height_m",
            "terminated_loop.top_height",
            "optimize.group.geometry",
            parameters.height_m,
            0.2,
            2.0 * parameters.wire_radius_m + 1e-6,
        ),
        _length(
            "bottom_height_m",
            "terminated_loop.bottom_height",
            "optimize.group.geometry",
            parameters.bottom_height_m,
            0.5,
            0.0,
            (
                parameters.side_corner_height_m
                if parameters.is_k9ay and parameters.side_corner_height_m is not None
                else parameters.height_m
            ),
        ),
    ]
    if parameters.is_k9ay and parameters.side_corner_height_m is not None:
        variables.append(
            _length(
                "side_corner_height_m",
                "terminated_loop.side_height",
                "optimize.group.geometry",
                parameters.side_corner_height_m,
                0.2,
                0.0,
                parameters.height_m,
            )
        )
    low_r, high_r = around(
        parameters.termination_resistance_ohm,
        0.5,
        minimum=1.0,
    )
    variables.extend(
        [
            OptimizationVariable(
                "termination_resistance_ohm",
                "terminated_loop.termination_resistance",
                "optimize.group.loads",
                low_r,
                high_r,
                unit="ohm",
                step=1.0,
            ),
        ]
    )
    if parameters.termination_reactance_ohm == 0.0:
        reactance_low, reactance_high = -500.0, 500.0
    else:
        reactance_low, reactance_high = around(
            parameters.termination_reactance_ohm,
            0.5,
        )
        reactance_low = max(reactance_low, -500.0)
        reactance_high = min(reactance_high, 500.0)
    variables.append(
        OptimizationVariable(
            "termination_reactance_ohm",
            "terminated_loop.termination_reactance",
            "optimize.group.loads",
            reactance_low,
            reactance_high,
            unit="ohm",
            step=5.0,
        )
    )
    ratio_choices = tuple(
        sorted({parameters.transformer_ratio, 1.0, 4.0, 9.0, 16.0}),
    )
    variables.append(
        OptimizationVariable(
            "transformer_ratio",
            "field.transformer_ratio",
            "optimize.group.feed",
            ratio_choices[0],
            ratio_choices[-1],
            kind=VariableKind.CHOICE,
            unit="ratio",
            choices=ratio_choices,
        )
    )
    variables.append(_radius(parameters.wire_radius_m))
    initial: dict[str, float] = {
        "width_m": parameters.width_m,
        "height_m": parameters.height_m,
        "bottom_height_m": parameters.bottom_height_m,
        "termination_resistance_ohm": parameters.termination_resistance_ohm,
        "termination_reactance_ohm": parameters.termination_reactance_ohm,
        "transformer_ratio": parameters.transformer_ratio,
        "wire_radius_m": parameters.wire_radius_m,
    }
    if parameters.is_k9ay and parameters.side_corner_height_m is not None:
        initial["side_corner_height_m"] = parameters.side_corner_height_m

    def build(values: Mapping[str, float]) -> TerminatedLoopParameters:
        return replace(
            parameters,
            width_m=values["width_m"],
            height_m=values["height_m"],
            bottom_height_m=values["bottom_height_m"],
            side_corner_height_m=(values["side_corner_height_m"] if parameters.is_k9ay else None),
            termination_resistance_ohm=values["termination_resistance_ohm"],
            termination_reactance_ohm=values["termination_reactance_ohm"],
            transformer_ratio=values["transformer_ratio"],
            wire_radius_m=values["wire_radius_m"],
        )

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = [
            positive_violation("width_m", values["width_m"]),
            positive_violation("height_m", values["height_m"]),
            non_negative_violation("bottom_height_m", values["bottom_height_m"]),
            positive_violation(
                "termination_resistance_ohm",
                values["termination_resistance_ohm"],
            ),
            positive_violation("transformer_ratio", values["transformer_ratio"]),
            positive_violation("wire_radius_m", values["wire_radius_m"]),
        ]
        if values["height_m"] <= values["bottom_height_m"]:
            issues.append(
                violation(
                    "height_m",
                    values["bottom_height_m"] - values["height_m"],
                    "optimize.constraint.terminated_loop_height",
                )
            )
        if values["width_m"] <= 2.0 * values["wire_radius_m"]:
            issues.append(
                violation(
                    "width_m",
                    2.0 * values["wire_radius_m"] - values["width_m"],
                    "optimize.constraint.conductor_spacing",
                )
            )
        if parameters.is_k9ay:
            side = values.get(
                "side_corner_height_m",
                parameters.side_corner_height_m or 0.0,
            )
            if not values["bottom_height_m"] < side < values["height_m"]:
                issues.append(
                    violation(
                        "side_corner_height_m",
                        max(
                            values["bottom_height_m"] - side,
                            side - values["height_m"],
                        ),
                        "optimize.constraint.terminated_loop_side_height",
                    )
                )
        vertical = values["height_m"] - values["bottom_height_m"]
        if vertical > 0.0:
            if parameters.is_flag:
                wire_length = 2.0 * (values["width_m"] + vertical)
            elif parameters.is_pennant:
                wire_length = vertical + 2.0 * math.hypot(
                    values["width_m"],
                    vertical / 2.0,
                )
            else:
                side = values.get(
                    "side_corner_height_m",
                    parameters.side_corner_height_m or values["bottom_height_m"],
                )
                wire_length = 2.0 * (
                    math.hypot(
                        values["width_m"] / 2.0,
                        side - values["bottom_height_m"],
                    )
                    + math.hypot(
                        values["width_m"] / 2.0,
                        values["height_m"] - side,
                    )
                )
            limit = TERMINATED_LOOP_MAX_WIRE_LENGTH_LAMBDA * units.wavelength_m(
                parameters.frequency_hz
            )
            if wire_length > limit:
                issues.append(
                    violation(
                        "width_m",
                        wire_length - limit,
                        "optimize.constraint.terminated_loop_size",
                    )
                )
        return collect(*issues)

    return _descriptor(
        "terminated_loop",
        tuple(variables),
        initial,
        build,
        validate,
        default_objective=FamilyOptimizationObjective.MAX_RDF,
        context_note_key="optimize.context.terminated_loop",
        objectives=_RX_OBJECTIVES,
        recommends_bound_hits=True,
    )
