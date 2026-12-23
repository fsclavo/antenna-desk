# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Preserve template and matching fields across frequency-first estimates."""

from __future__ import annotations

from dataclasses import replace
from typing import Any, cast

from ..domain.antennas.design import AntennaDesignParameters, antenna_type_for
from ..domain.antennas.eggbeater import EggbeaterParameters
from ..domain.antennas.endfed import EndFedParameters
from ..domain.antennas.flower_pot import FlowerPotParameters
from ..domain.antennas.folded_dipole import FoldedDipoleParameters
from ..domain.antennas.j_pole import JPoleParameters
from ..domain.antennas.loop import LoopParameters
from ..domain.antennas.ocfd import OCFDParameters
from ..domain.antennas.phased_beam import PhasedBeamParameters
from ..domain.antennas.quad_beam import QuadBeamParameters
from ..domain.antennas.quagi import QuagiParameters
from ..domain.antennas.ringo import RingoParameters
from ..domain.antennas.t2fd import T2FDParameters
from ..domain.antennas.terminated_loop import TerminatedLoopParameters
from ..domain.antennas.trapped_vertical import TrappedVerticalParameters
from ..domain.antennas.vertical import VerticalParameters
from ..domain.antennas.yagi import YagiParameters
from .i18n import Translator


def preserve_estimate_context(
    previous: AntennaDesignParameters,
    estimated: AntennaDesignParameters,
    translator: Translator,
) -> AntennaDesignParameters:
    """Keep fields that identify the current template or its matching."""

    if antenna_type_for(previous) != antenna_type_for(estimated):
        raise ValueError(translator.t("error.estimate_changes_template"))
    updates: dict[str, object] = {}
    for name in (
        "azimuth_deg",
        "radial_angle_deg",
        "material",
        "ground",
        "wire_radius_m",
        "orientation",
    ):
        if hasattr(previous, name) and hasattr(estimated, name):
            updates[name] = getattr(previous, name)
    if isinstance(previous, VerticalParameters) and isinstance(estimated, VerticalParameters):
        updates["radial_droop_deg"] = min(
            previous.radial_droop_deg,
            estimated.max_radial_droop_deg,
        )
    elif isinstance(previous, T2FDParameters) and isinstance(estimated, T2FDParameters):
        updates.update(
            termination_resistance_ohm=previous.termination_resistance_ohm,
            transformer_ratio=previous.transformer_ratio,
        )
    elif isinstance(previous, EndFedParameters) and isinstance(estimated, EndFedParameters):
        updates.update(
            preset=previous.preset,
            transformer_ratio=previous.transformer_ratio,
            transformer_loss_model=previous.transformer_loss_model,
            return_path=previous.return_path,
            installation_return_length_m=previous.installation_return_length_m,
            counterpoise_length_m=previous.counterpoise_length_m,
            counterpoise_height_m=previous.counterpoise_height_m,
            counterpoise_azimuth_deg=previous.counterpoise_azimuth_deg,
        )
    elif isinstance(previous, OCFDParameters) and isinstance(estimated, OCFDParameters):
        updates.update(
            feed_ratio=previous.feed_ratio,
            transformer_ratio=previous.transformer_ratio,
        )
    elif (
        isinstance(previous, FoldedDipoleParameters)
        and isinstance(estimated, FoldedDipoleParameters)
    ) or (isinstance(previous, LoopParameters) and isinstance(estimated, LoopParameters)):
        updates["transformer_ratio"] = previous.transformer_ratio
        if isinstance(previous, FoldedDipoleParameters) and isinstance(
            estimated, FoldedDipoleParameters
        ):
            updates["orientation"] = previous.orientation
    elif isinstance(previous, JPoleParameters) and isinstance(estimated, JPoleParameters):
        updates.update(folded=previous.folded, gap_m=previous.gap_m)
    elif isinstance(previous, RingoParameters) and isinstance(estimated, RingoParameters):
        updates["ring_sides"] = previous.ring_sides
    elif isinstance(previous, FlowerPotParameters) and isinstance(estimated, FlowerPotParameters):
        updates.update(
            base_height_m=max(
                previous.base_height_m,
                estimated.base_height_m,
                max(
                    0.0,
                    estimated.lower_tip_extension_m - estimated.choke_height_m + 0.05,
                ),
            ),
            top_radius_m=previous.top_radius_m,
            bottom_radius_m=previous.bottom_radius_m,
            construction_shortening_factor=previous.construction_shortening_factor,
            electrical_length_scale=previous.electrical_length_scale,
        )
    elif isinstance(previous, QuadBeamParameters) and isinstance(estimated, QuadBeamParameters):
        updates.update(
            reflector_scale=previous.reflector_scale,
            director_scale=previous.director_scale,
            transformer_ratio=previous.transformer_ratio,
        )
    elif isinstance(previous, QuagiParameters) and isinstance(estimated, QuagiParameters):
        updates.update(
            polarization=previous.polarization,
            loop_radius_m=previous.loop_radius_m,
            director_radius_m=previous.director_radius_m,
        )
    elif isinstance(previous, PhasedBeamParameters) and isinstance(estimated, PhasedBeamParameters):
        if previous.variant is estimated.variant:
            updates.update(
                polarization=previous.polarization,
                wire_radius_m=previous.wire_radius_m,
            )
            if previous.is_hb9cv:
                updates.update(
                    ideal_source_amplitude_ratio=previous.ideal_source_amplitude_ratio,
                    ideal_source_phase_deg=previous.ideal_source_phase_deg,
                )
            else:
                updates.update(
                    phase_line_impedance_ohm=previous.phase_line_impedance_ohm,
                    phase_line_velocity_factor=previous.phase_line_velocity_factor,
                )
    elif isinstance(previous, TerminatedLoopParameters) and isinstance(
        estimated, TerminatedLoopParameters
    ):
        if previous.variant is estimated.variant:
            updates.update(
                termination_reactance_ohm=previous.termination_reactance_ohm,
                transformer_ratio=previous.transformer_ratio,
            )
    elif isinstance(previous, TrappedVerticalParameters) and isinstance(
        estimated, TrappedVerticalParameters
    ):
        updates["base_height_m"] = max(
            previous.base_height_m,
            estimated.base_height_m,
        )
    elif isinstance(previous, EggbeaterParameters) and isinstance(estimated, EggbeaterParameters):
        if previous.variant is estimated.variant:
            if previous.is_eggbeater:
                updates.update(
                    reflector_radial_count=previous.reflector_radial_count,
                    reflector_azimuth_deg=previous.reflector_azimuth_deg,
                    ideal_source_amplitude_ratio=previous.ideal_source_amplitude_ratio,
                    ideal_source_phase_deg=previous.ideal_source_phase_deg,
                )
            else:
                updates.update(
                    phase_line_impedance_ohm=previous.phase_line_impedance_ohm,
                    phase_line_velocity_factor=previous.phase_line_velocity_factor,
                )
    elif isinstance(previous, YagiParameters) and isinstance(estimated, YagiParameters):
        updates["driven_index"] = previous.driven_index
        updates["driven_folded"] = previous.driven_folded
        updates["driven_fold_spacing_m"] = previous.driven_fold_spacing_m
        updates["match_type"] = previous.match_type
        updates["match_length_m"] = previous.match_length_m
        updates["match_spacing_m"] = previous.match_spacing_m
        updates["match_rod_diameter_m"] = previous.match_rod_diameter_m
        updates["match_capacitance_f"] = previous.match_capacitance_f
        updates["transformer_ratio"] = previous.transformer_ratio
        if previous.elements and estimated.elements:
            radius_m = previous.elements[0].radius_m
            estimated = replace(
                estimated,
                elements=tuple(
                    replace(element, radius_m=radius_m) for element in estimated.elements
                ),
            )
    return replace(cast(Any, estimated), **updates)
