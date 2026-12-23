# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Rebuild simulation segmentation for a replacement frequency plan."""

from __future__ import annotations

from dataclasses import replace

from ..application.discretization import apply_model_segmentation_contract
from ..domain.antennas.custom import CustomAntennaParameters
from ..domain.antennas.eggbeater import EggbeaterParameters
from ..domain.antennas.g5rv import G5RV_DIPOLE_ID
from ..domain.antennas.log_periodic import LogPeriodicParameters
from ..domain.antennas.t2fd import (
    T2FD_DRIVEN_WIRE_ID,
    T2FD_TERMINATED_WIRE_ID,
    T2FDParameters,
)
from ..domain.antennas.trapped_vertical import TrappedVerticalParameters
from ..domain.antennas.zs6bkw import ZS6BKW_DIPOLE_ID
from ..domain.projects.project import DesignVariant
from ..domain.simulation.frequency import FrequencyPlan
from ..domain.simulation.segmentation import (
    SegmentationPolicy,
    aligned_policy_for_model,
    aligned_policy_for_wire_centers,
)
from ..domain.simulation.spec import SimulationSpec


def replanned_spec(
    design: DesignVariant,
    spec: SimulationSpec,
    frequency_plan: FrequencyPlan,
) -> SimulationSpec:
    """Rebuild segmentation for a different band plan."""

    model = design.antenna
    if isinstance(design.parameters, TrappedVerticalParameters):
        return replace(
            spec,
            frequency_plan=frequency_plan,
            pattern_frequencies_hz=(),
        )
    if isinstance(design.parameters, EggbeaterParameters):
        return replace(
            spec,
            frequency_plan=frequency_plan,
            pattern_frequencies_hz=(),
        )
    segmentation = SegmentationPolicy(min_segments_per_wire=3)
    if isinstance(design.parameters, CustomAntennaParameters) and (
        design.parameters.generator_id in {"g5rv", "zs6bkw"}
    ):
        dipole_id = G5RV_DIPOLE_ID if design.parameters.generator_id == "g5rv" else ZS6BKW_DIPOLE_ID
        dipole = model.wire_by_id(dipole_id)
        count = segmentation.segments_for(dipole, frequency_plan.stop_hz)
        if count % 2 == 0:
            count += 1
        segmentation = SegmentationPolicy(
            min_segments_per_wire=3,
            wire_segments=((dipole_id, count),),
        )
    elif isinstance(design.parameters, T2FDParameters):
        base = aligned_policy_for_model(
            model,
            frequency_plan.stop_hz,
            SegmentationPolicy(min_segments_per_wire=3),
        )
        driven_count = base.segments_for(
            model.wire_by_id(T2FD_DRIVEN_WIRE_ID),
            frequency_plan.stop_hz,
        )
        if driven_count % 2 == 0:
            driven_count += 1
        segmentation = SegmentationPolicy(
            min_segments_per_wire=3,
            wire_segments=tuple(
                (
                    wire.id,
                    driven_count
                    if wire.id in {T2FD_DRIVEN_WIRE_ID, T2FD_TERMINATED_WIRE_ID}
                    else base.segments_for(wire, frequency_plan.stop_hz),
                )
                for wire in model.wires
            ),
        )
    if isinstance(design.parameters, LogPeriodicParameters):
        segmentation = aligned_policy_for_wire_centers(
            model,
            frequency_plan.stop_hz,
            segmentation,
        )
    else:
        segmentation = aligned_policy_for_model(
            model,
            frequency_plan.stop_hz,
            segmentation,
        )
    segmentation = apply_model_segmentation_contract(model, segmentation)
    return replace(
        spec,
        frequency_plan=frequency_plan,
        segmentation=segmentation,
        pattern_frequencies_hz=(),
    )
