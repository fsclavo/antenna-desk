# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""CP-aware optimizer descriptor for the dual-polarization Yagi.

The descriptor searches the base-Yagi geometry, the H/V longitudinal spacing,
and the custom amplitude/phase when that mode is selected. The feed mode and the
hybrid network are topology; they stay fixed. The base Yagi descriptor supplies
the shared element-length, gap, height, and taper validation.
"""

from __future__ import annotations

import math
from collections.abc import Mapping
from dataclasses import replace

from ...antennas.dual_polarization_yagi import (
    ANTENNA_TYPE_DUAL_POLARIZATION_YAGI,
    DUAL_POLARIZATION_MAX_SPACING_FACTOR,
    DUAL_POLARIZATION_MIN_SPACING_FACTOR,
    DualPolarizationMode,
    DualPolarizationYagiParameters,
)
from ...antennas.yagi import YagiParameters
from ..constraints import ConstraintViolation
from ..descriptor import AntennaOptimizerDescriptor, FamilyOptimizationObjective
from ..variables import OptimizationVariable
from .common import (
    COMMON_OBJECTIVES,
    around,
    collect,
    positive_violation,
    relative_step,
    violation,
)
from .yagi import yagi_descriptor

_CP_OBJECTIVES = frozenset(
    {
        FamilyOptimizationObjective.MAX_CP_GAIN,
        FamilyOptimizationObjective.MIN_AXIAL_RATIO,
    }
)
_CONTEXT_NOTE = "optimize.context.dual_polarization_yagi"


def dual_polarization_yagi_descriptor(
    parameters: DualPolarizationYagiParameters,
) -> AntennaOptimizerDescriptor:
    base = yagi_descriptor(parameters.yagi)
    minimum_spacing = DUAL_POLARIZATION_MIN_SPACING_FACTOR * parameters.wavelength_m
    maximum_spacing = DUAL_POLARIZATION_MAX_SPACING_FACTOR * parameters.wavelength_m
    largest_radius = max(element.radius_m for element in parameters.yagi.elements)
    spacing_floor = max(minimum_spacing, 2.0 * largest_radius)
    spacing_low, spacing_high = around(
        parameters.spacing_m,
        0.3,
        minimum=spacing_floor,
        maximum=maximum_spacing,
    )
    variables: list[OptimizationVariable] = [
        *base.variables,
        OptimizationVariable(
            "spacing_m",
            "field.element_separation",
            "optimize.group.geometry",
            spacing_low,
            spacing_high,
            step=relative_step(spacing_low, spacing_high),
        ),
    ]
    initial = {**base.initial_values, "spacing_m": parameters.spacing_m}

    custom_mode = parameters.mode is DualPolarizationMode.CUSTOM
    if custom_mode:
        amplitude_low, amplitude_high = around(
            parameters.custom_amplitude,
            0.5,
            minimum=1e-3,
        )
        variables.append(
            OptimizationVariable(
                "custom_amplitude",
                "dual_polarization_yagi.custom_amplitude",
                "optimize.group.feed",
                amplitude_low,
                amplitude_high,
                unit="ratio",
                step=relative_step(amplitude_low, amplitude_high),
            )
        )
        initial["custom_amplitude"] = parameters.custom_amplitude
        phase_low = max(0.0, parameters.custom_phase_deg - 45.0)
        phase_high = min(360.0, parameters.custom_phase_deg + 45.0)
        if phase_high <= phase_low:
            phase_high = phase_low + 1.0
        variables.append(
            OptimizationVariable(
                "custom_phase_deg",
                "dual_polarization_yagi.custom_phase",
                "optimize.group.feed",
                phase_low,
                phase_high,
                unit="deg",
                step=1.0,
            )
        )
        initial["custom_phase_deg"] = parameters.custom_phase_deg

    def build(values: Mapping[str, float]) -> DualPolarizationYagiParameters:
        base_parameters = base.build_parameters(values)
        if not isinstance(base_parameters, YagiParameters):
            raise TypeError("the dual-polarization base must be a Yagi")
        updated = replace(
            parameters,
            yagi=base_parameters,
            spacing_m=values["spacing_m"],
        )
        if custom_mode:
            updated = replace(
                updated,
                custom_amplitude=values["custom_amplitude"],
                custom_phase_deg=values["custom_phase_deg"],
            )
        return updated

    def validate(values: Mapping[str, float]) -> tuple[ConstraintViolation, ...]:
        issues: list[ConstraintViolation | None] = list(base.validate(values))
        longest = max(values[f"length_{index}"] for index in range(len(parameters.yagi.elements)))
        if values["height_m"] <= longest / 2.0:
            issues.append(
                violation(
                    "height_m",
                    longest / 2.0 - values["height_m"],
                    "optimize.constraint.vertical_clearance",
                )
            )
        spacing = values["spacing_m"]
        if not math.isfinite(spacing) or spacing < spacing_floor:
            issues.append(
                violation(
                    "spacing_m",
                    spacing_floor - spacing,
                    "optimize.constraint.dual_polarization_spacing",
                )
            )
        elif spacing > maximum_spacing:
            issues.append(
                violation(
                    "spacing_m",
                    spacing - maximum_spacing,
                    "optimize.constraint.dual_polarization_spacing",
                )
            )
        if custom_mode:
            issues.append(positive_violation("custom_amplitude", values["custom_amplitude"]))
        return collect(*issues)

    cp_mode = parameters.mode in {
        DualPolarizationMode.RHCP,
        DualPolarizationMode.LHCP,
        DualPolarizationMode.CUSTOM,
    }
    objectives = COMMON_OBJECTIVES | _CP_OBJECTIVES if cp_mode else COMMON_OBJECTIVES
    default_objective = (
        FamilyOptimizationObjective.MIN_AXIAL_RATIO
        if cp_mode
        else FamilyOptimizationObjective.MAX_GAIN
    )
    return AntennaOptimizerDescriptor(
        key=ANTENNA_TYPE_DUAL_POLARIZATION_YAGI,
        variables=tuple(variables),
        initial_values=initial,
        build_parameters=build,
        validate=validate,
        objectives=objectives,
        default_objective=default_objective,
        supports_boom_constraint=True,
        context_note_key=_CONTEXT_NOTE,
    )
