# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Pydantic schema and domain mapping for native project files."""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from typing import Literal, Self, TypeVar, cast
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, model_validator

from ..domain.antennas.antenna import AntennaModel
from ..domain.antennas.balun import BalunLoss, LossPoint
from ..domain.antennas.beverage import ANTENNA_TYPE_BEVERAGE, BeverageParameters
from ..domain.antennas.biquad import (
    ANTENNA_TYPE_BIQUAD,
    ANTENNA_TYPE_DOUBLE_BIQUAD,
    BiquadKind,
    BiquadParameters,
)
from ..domain.antennas.cobweb import (
    ANTENNA_TYPE_COBWEB,
    COBWEB_DEFAULT_HARNESS_SPREAD_M,
    COBWEB_DEFAULT_MIN_TIP_GAP_M,
    COBWEB_REFERENCE_ELECTRICAL_LENGTH_SCALE,
    COBWEB_REFERENCE_FEED_OFFSET_M,
    COBWEB_REFERENCE_HEIGHT_M,
    COBWEB_REFERENCE_TRANSFORMER_RATIO,
    CobwebBand,
    CobwebParameters,
)
from ..domain.antennas.common_mode import CommonModeChoke
from ..domain.antennas.custom import ANTENNA_TYPE_CUSTOM, CustomAntennaParameters
from ..domain.antennas.design import AntennaDesignParameters
from ..domain.antennas.dipole import (
    ANTENNA_TYPE_WIRE_DIPOLE,
    DipoleOrientation,
    DipoleParameters,
)
from ..domain.antennas.discone import ANTENNA_TYPE_DISCONE, DisconeParameters
from ..domain.antennas.dual_polarization_yagi import (
    ANTENNA_TYPE_DUAL_POLARIZATION_YAGI,
    DualPolarizationFeed,
    DualPolarizationFeedMode,
    DualPolarizationMode,
    DualPolarizationYagiParameters,
)
from ..domain.antennas.eggbeater import (
    ANTENNA_TYPE_EGGBEATER,
    EGGBEATER_DEFAULT_CROSSING_SEPARATION_M,
    EGGBEATER_DEFAULT_REFLECTOR_WIRE_RADIUS_M,
    EGGBEATER_DEFAULT_WIRE_RADIUS_M,
    EggbeaterParameters,
    EggbeaterVariant,
)
from ..domain.antennas.endfed import (
    ANTENNA_TYPE_ENDFED,
    EndFedParameters,
    EndFedPreset,
    EndFedReturnPath,
    EndFedTransformerLossModel,
    EndFedTransformerModel,
)
from ..domain.antennas.fan_dipole import (
    ANTENNA_TYPE_FAN_DIPOLE,
    FanDipoleParameters,
    FanElement,
)
from ..domain.antennas.feed import FeedPoint, Source
from ..domain.antennas.feed_line import FeedLine
from ..domain.antennas.flower_pot import (
    ANTENNA_TYPE_FLOWER_POT,
    FlowerPotParameters,
)
from ..domain.antennas.folded_dipole import (
    ANTENNA_TYPE_FOLDED_DIPOLE,
    FOLDED_DIPOLE_REFERENCE_TRANSFORMER_RATIO,
    FoldedDipoleParameters,
)
from ..domain.antennas.geometry import Point3D
from ..domain.antennas.hexbeam import (
    ANTENNA_TYPE_HEXBEAM,
    HexbeamBand,
    HexbeamParameters,
)
from ..domain.antennas.inverted_l import ANTENNA_TYPE_INVERTED_L, InvertedLParameters
from ..domain.antennas.inverted_v import ANTENNA_TYPE_INVERTED_V, InvertedVParameters
from ..domain.antennas.j_pole import ANTENNA_TYPE_J_POLE, JPoleParameters
from ..domain.antennas.load import LoadKind, LumpedLoad, ParallelLoad, SeriesLoad
from ..domain.antennas.loaded_dipole import (
    ANTENNA_TYPE_LOADED_DIPOLE,
    LoadedDipoleParameters,
)
from ..domain.antennas.log_periodic import (
    ANTENNA_TYPE_LOG_PERIODIC,
    LogPeriodicParameters,
)
from ..domain.antennas.loop import (
    ANTENNA_TYPE_LOOP,
    LOOP_REFERENCE_TRANSFORMER_RATIO,
    MAX_SIDES,
    MIN_SIDES,
    LoopOrientation,
    LoopParameters,
)
from ..domain.antennas.magnetic_loop import (
    ANTENNA_TYPE_MAGNETIC_LOOP,
    MagneticLoopParameters,
)
from ..domain.antennas.matching_network import (
    LNetwork,
    MatchingNetwork,
    MatchingNetworkPosition,
    PiNetwork,
    TNetwork,
    TransformerNetwork,
)
from ..domain.antennas.materials import ConductorMaterial
from ..domain.antennas.moxon import ANTENNA_TYPE_MOXON, MoxonParameters
from ..domain.antennas.ocfd import ANTENNA_TYPE_OCFD, OCFDParameters
from ..domain.antennas.phased_beam import (
    ANTENNA_TYPE_PHASED_BEAM,
    PhasedBeamParameters,
    PhasedBeamVariant,
)
from ..domain.antennas.phased_vertical import (
    ANTENNA_TYPE_PHASED_VERTICAL,
    PhasedVerticalParameters,
)
from ..domain.antennas.polarization import Polarization
from ..domain.antennas.quad_beam import ANTENNA_TYPE_QUAD_BEAM, QuadBeamParameters
from ..domain.antennas.quagi import (
    ANTENNA_TYPE_QUAGI,
    QuagiDirector,
    QuagiParameters,
)
from ..domain.antennas.ringo import ANTENNA_TYPE_RINGO, RingoParameters
from ..domain.antennas.scv import (
    ANTENNA_TYPE_BOBTAIL_CURTAIN,
    ANTENNA_TYPE_HALF_SQUARE,
    ScvKind,
    ScvParameters,
)
from ..domain.antennas.stacked_yagi import (
    ANTENNA_TYPE_STACKED_YAGI,
    StackedYagiFeed,
    StackedYagiFeedMode,
    StackedYagiParameters,
)
from ..domain.antennas.t2fd import ANTENNA_TYPE_T2FD, T2FDParameters
from ..domain.antennas.terminated_loop import (
    ANTENNA_TYPE_TERMINATED_LOOP,
    TerminatedLoopParameters,
    TerminatedLoopVariant,
)
from ..domain.antennas.transmission_line import TransmissionLine
from ..domain.antennas.transmission_line_doublet import (
    ANTENNA_TYPE_G5RV,
    ANTENNA_TYPE_ZS6BKW,
    DoubletPreset,
    TransmissionLineDoubletParameters,
)
from ..domain.antennas.trap_dipole import (
    ANTENNA_TYPE_TRAP_DIPOLE,
    TrapDipoleParameters,
)
from ..domain.antennas.trap_yagi import (
    ANTENNA_TYPE_TRAP_YAGI,
    TrapYagiParameters,
)
from ..domain.antennas.trapped_vertical import (
    ANTENNA_TYPE_TRAPPED_VERTICAL,
    TrappedVerticalParameters,
    TrappedVerticalRadialGroup,
    TrappedVerticalTrap,
)
from ..domain.antennas.vertical import ANTENNA_TYPE_VERTICAL, VerticalParameters
from ..domain.antennas.wire import Wire
from ..domain.antennas.yagi import (
    ANTENNA_TYPE_YAGI,
    YAGI_DEFAULT_MATCH_CAPACITANCE_F,
    YAGI_DEFAULT_MATCH_ROD_DIAMETER_M,
    YagiElement,
    YagiMatchType,
    YagiParameters,
)
from ..domain.antennas.zepp import ANTENNA_TYPE_ZEPP, ZeppParameters
from ..domain.common.validation import Diagnostic, Severity
from ..domain.design.band_plan import BandPlan, BandSelection
from ..domain.design.matching_design import MatchingNetworkDesign
from ..domain.environment.environment import Environment
from ..domain.environment.ground import GroundKind, GroundModel
from ..domain.environment.site_ground import (
    MAX_SITE_LABEL_LENGTH,
    MAX_SITE_NOTES_LENGTH,
    EdgeShape,
    SiteGroundProfile,
)
from ..domain.measurement import Measurement, MeasurementPoint, MeasurementSession
from ..domain.optimization.summary import (
    OptimizationMode,
    OptimizationRecommendation,
    OptimizationSummary,
    RecommendationSeverity,
)
from ..domain.projects.bom_costs import (
    MAX_BOM_CURRENCY_LENGTH,
    BomCostLine,
    BomCostRecord,
)
from ..domain.projects.construction import (
    MAX_CONSTRUCTION_LABEL_LENGTH,
    MAX_CONSTRUCTION_NOTES_LENGTH,
    MAX_DIMENSION_NOTES_LENGTH,
    AsBuiltDimension,
    ConstructionChecklistItem,
    ConstructionRecord,
)
from ..domain.projects.installation import (
    MAX_PROFILE_IMAGE_REFERENCE_LENGTH,
    MAX_PROFILE_NAME_LENGTH,
    MAX_PROFILE_NOTES_LENGTH,
    InstallationProfile,
    InstallationSupport,
)
from ..domain.projects.journal import (
    JournalDesignSnapshot,
    JournalEntry,
    JournalEntryKind,
)
from ..domain.projects.project import DesignProvenance, DesignVariant, Project
from ..domain.simulation.bands import amateur_band_by_id
from ..domain.simulation.far_field import FarFieldRequest
from ..domain.simulation.frequency import FrequencyPlan
from ..domain.simulation.result import (
    CurrentSample,
    FarFieldPoint,
    FrequencyResult,
    PowerBudget,
    SimulationResult,
    SimulationStatus,
    SourceResult,
)
from ..domain.simulation.run import SimulationRun
from ..domain.simulation.segmentation import SegmentationPolicy
from ..domain.simulation.solver import SolverMetadata
from ..domain.simulation.spec import (
    FeedNetworkKind,
    FeedNetworkSpec,
    SimulationSpec,
)
from .constants import PROJECT_FORMAT, SCHEMA_VERSION


class StrictModel(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        frozen=True,
        allow_inf_nan=False,
    )


class PointPayload(StrictModel):
    x_m: float
    y_m: float
    z_m: float


class MaterialPayload(StrictModel):
    name: str = Field(min_length=1)
    conductivity_s_per_m: float = Field(gt=0.0)
    relative_permeability: float = Field(default=1.0, gt=0.0)


class WirePayload(StrictModel):
    id: str = Field(min_length=1)
    start: PointPayload
    end: PointPayload
    radius_m: float = Field(gt=0.0)
    material: MaterialPayload


class FeedPayload(StrictModel):
    wire_id: str = Field(min_length=1)
    offset_m: float = Field(ge=0.0)


class SourcePayload(StrictModel):
    wire_id: str = Field(min_length=1)
    offset_m: float = Field(ge=0.0)
    amplitude: float = Field(default=1.0, gt=0.0)
    phase_deg: float = Field(default=0.0)


class GroundPayload(StrictModel):
    kind: GroundKind
    relative_permittivity: float | None = Field(default=None, ge=1.0)
    conductivity_s_per_m: float | None = Field(default=None, gt=0.0)

    @model_validator(mode="after")
    def _validate_parameters(self) -> Self:
        if self.kind is GroundKind.FINITE:
            if self.relative_permittivity is None or self.conductivity_s_per_m is None:
                raise ValueError(
                    "finite ground requires relative_permittivity and conductivity_s_per_m"
                )
        elif self.relative_permittivity is not None or self.conductivity_s_per_m is not None:
            raise ValueError(f"{self.kind.value} ground does not accept electrical parameters")
        return self


class EnvironmentPayload(StrictModel):
    ground: GroundPayload


class InstallationProfilePayload(StrictModel):
    id: UUID
    name: str = Field(min_length=1, max_length=MAX_PROFILE_NAME_LENGTH)
    available_height_m: float | None = Field(default=None, gt=0.0)
    available_width_m: float | None = Field(default=None, gt=0.0)
    orientation_deg: float = 0.0
    ground: GroundPayload | None = None
    support: InstallationSupport = InstallationSupport.MAST
    notes: str = Field(default="", max_length=MAX_PROFILE_NOTES_LENGTH)
    image_reference: str = Field(default="", max_length=MAX_PROFILE_IMAGE_REFERENCE_LENGTH)


class AsBuiltDimensionPayload(StrictModel):
    id: UUID
    label: str = Field(min_length=1, max_length=MAX_CONSTRUCTION_LABEL_LENGTH)
    design_value_m: float | None = Field(default=None, ge=0.0)
    actual_value_m: float | None = Field(default=None, ge=0.0)
    notes: str = Field(default="", max_length=MAX_DIMENSION_NOTES_LENGTH)


class ConstructionChecklistItemPayload(StrictModel):
    key: str = Field(min_length=1)
    checked: bool = False


class ConstructionRecordPayload(StrictModel):
    as_built_notes: str = Field(default="", max_length=MAX_CONSTRUCTION_NOTES_LENGTH)
    dimensions: list[AsBuiltDimensionPayload] = Field(default_factory=list)
    checklist: list[ConstructionChecklistItemPayload] = Field(default_factory=list)


class BomCostLinePayload(StrictModel):
    key: str = Field(min_length=1)
    unit_cost: float = Field(ge=0.0)


class BomCostPayload(StrictModel):
    currency: str = Field(default="", max_length=MAX_BOM_CURRENCY_LENGTH)
    lines: list[BomCostLinePayload] = Field(default_factory=list)

    @model_validator(mode="after")
    def _validate_keys(self) -> Self:
        keys = [line.key for line in self.lines]
        if len(keys) != len(set(keys)):
            raise ValueError("duplicate BOM cost key")
        return self


class LoadPayload(StrictModel):
    id: str = Field(min_length=1)
    wire_id: str = Field(min_length=1)
    offset_m: float = Field(ge=0.0)
    kind: LoadKind = LoadKind.SERIES
    resistance_ohm: float = Field(default=0.0, ge=0.0)
    inductance_h: float = Field(default=0.0, ge=0.0)
    capacitance_f: float = Field(default=0.0, ge=0.0)


class TransmissionLinePayload(StrictModel):
    id: str = Field(min_length=1)
    start_wire_id: str = Field(min_length=1)
    start_offset_m: float = Field(ge=0.0)
    end_wire_id: str = Field(min_length=1)
    end_offset_m: float = Field(ge=0.0)
    characteristic_impedance_ohm: float = Field(gt=0.0)
    length_m: float = Field(gt=0.0)
    velocity_factor: float = Field(default=1.0, gt=0.0, le=1.0)
    phase_reversal: bool = False


class AntennaPayload(StrictModel):
    name: str = Field(min_length=1)
    design_frequency_hz: float = Field(gt=0.0)
    wires: list[WirePayload] = Field(min_length=1)
    feed: FeedPayload
    environment: EnvironmentPayload
    loads: list[LoadPayload] = Field(default_factory=list)
    transmission_lines: list[TransmissionLinePayload] = Field(default_factory=list)
    sources: list[SourcePayload] = Field(default_factory=list)


class DipoleParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    total_length_m: float = Field(gt=0.0)
    height_m: float = Field(ge=0.0)
    orientation: DipoleOrientation = DipoleOrientation.HORIZONTAL
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    sag_m: float = Field(default=0.0, ge=0.0)
    material: MaterialPayload
    ground: GroundPayload


class FoldedDipoleParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    total_length_m: float = Field(gt=0.0)
    height_m: float = Field(ge=0.0)
    spacing_m: float = Field(gt=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload
    transformer_ratio: float = Field(
        default=FOLDED_DIPOLE_REFERENCE_TRANSFORMER_RATIO,
        gt=0.0,
    )
    orientation: DipoleOrientation = DipoleOrientation.HORIZONTAL


class CobwebBandPayload(StrictModel):
    name: str = Field(min_length=1)
    frequency_hz: float = Field(gt=0.0)
    half_length_m: float = Field(gt=0.0)
    center_to_corner_m: float = Field(gt=0.0)


class CobwebParametersPayload(StrictModel):
    bands: list[CobwebBandPayload] = Field(min_length=1)
    height_m: float = Field(default=COBWEB_REFERENCE_HEIGHT_M, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload
    transformer_ratio: float = Field(
        default=COBWEB_REFERENCE_TRANSFORMER_RATIO,
        gt=0.0,
    )
    electrical_length_scale: float = Field(
        default=COBWEB_REFERENCE_ELECTRICAL_LENGTH_SCALE,
        ge=0.5,
        le=1.5,
    )
    feed_offset_m: float = Field(default=COBWEB_REFERENCE_FEED_OFFSET_M, ge=0.0)
    feed_harness_spread_m: float = Field(
        default=COBWEB_DEFAULT_HARNESS_SPREAD_M,
        ge=0.0,
    )
    minimum_tip_gap_m: float = Field(default=COBWEB_DEFAULT_MIN_TIP_GAP_M, gt=0.0)


class LoopParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    circumference_m: float = Field(gt=0.0)
    height_m: float = Field(ge=0.0)
    sides: int = Field(default=16, ge=MIN_SIDES, le=MAX_SIDES)
    orientation: LoopOrientation = LoopOrientation.VERTICAL
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload
    transformer_ratio: float = Field(
        default=LOOP_REFERENCE_TRANSFORMER_RATIO,
        gt=0.0,
    )


class MagneticLoopParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    diameter_m: float = Field(gt=0.0)
    tuning_capacitance_f: float = Field(default=200e-12, gt=0.0)
    height_m: float = Field(default=1.0, ge=0.0)
    sides: int = Field(default=36, ge=8, le=128, multiple_of=2)
    gap_length_m: float = Field(default=0.05, gt=0.0)
    capacitor_esr_ohm: float = Field(default=0.0, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.005, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class OCFDParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    total_length_m: float = Field(gt=0.0)
    feed_ratio: float = Field(default=1.0 / 3.0, gt=0.0, lt=1.0)
    height_m: float = Field(default=10.0, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload
    transformer_ratio: float = Field(default=1.0, gt=0.0)


class RingoParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    radiator_height_m: float = Field(gt=0.0)
    ring_diameter_m: float = Field(gt=0.0)
    ring_height_m: float = Field(default=0.0, ge=0.0)
    ring_sides: int = Field(default=16, ge=3, le=128)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class FlowerPotParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    top_length_m: float = Field(gt=0.0)
    bottom_length_m: float = Field(gt=0.0)
    top_radius_m: float = Field(default=0.0005, gt=0.0)
    bottom_radius_m: float = Field(default=0.0015, gt=0.0)
    base_height_m: float = Field(default=1.0, gt=0.0)
    choke_height_m: float = Field(default=0.0, ge=0.0)
    construction_shortening_factor: float = Field(default=0.88, ge=0.5, le=1.0)
    electrical_length_scale: float = Field(default=1.087, ge=0.5, le=1.5)
    material: MaterialPayload
    ground: GroundPayload


class BiquadParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    loop_side_m: float = Field(gt=0.0)
    reflector_spacing_m: float = Field(gt=0.0)
    kind: BiquadKind = BiquadKind.SINGLE
    base_height_m: float = Field(default=1.0, ge=0.0)
    reflector_enabled: bool = True
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload
    transformer_ratio: float = Field(default=1.0, gt=0.0)


class BeverageParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    length_m: float = Field(gt=0.0)
    height_m: float = Field(default=3.0, gt=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    termination_enabled: bool = True
    termination_resistance_ohm: float = Field(default=500.0, gt=0.0)
    transformer_ratio: float = Field(default=9.0, gt=0.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class ScvParametersPayload(StrictModel):
    kind: ScvKind
    frequency_hz: float = Field(gt=0.0)
    horizontal_length_m: float = Field(gt=0.0)
    vertical_height_m: float = Field(gt=0.0)
    base_height_m: float = Field(default=2.5, ge=0.0)
    feed_offset_m: float = Field(default=0.0, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class TrapDipoleParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    high_band_frequency_hz: float = Field(gt=0.0)
    inner_length_m: float = Field(gt=0.0)
    outer_length_m: float = Field(gt=0.0)
    trap_frequency_hz: float = Field(gt=0.0)
    trap_inductance_h: float = Field(gt=0.0)
    height_m: float = Field(default=10.0, ge=0.0)
    orientation: DipoleOrientation = DipoleOrientation.HORIZONTAL
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class TrapYagiParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    high_band_frequency_hz: float = Field(gt=0.0)
    driven_length_m: float = Field(gt=0.0)
    reflector_spacing_m: float = Field(gt=0.0)
    trap_inset_m: float = Field(gt=0.0)
    trap_frequency_hz: float = Field(gt=0.0)
    trap_inductance_h: float = Field(gt=0.0)
    element_count: int = Field(default=3, ge=2, le=3)
    director_spacing_m: float = Field(default=0.0, ge=0.0)
    reflector_scale: float = Field(default=1.05, ge=1.0, le=1.2)
    director_scale: float = Field(default=0.95, ge=0.8, le=1.0)
    height_m: float = Field(default=10.0, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class T2FDParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    highest_frequency_hz: float = Field(gt=0.0)
    length_m: float = Field(gt=0.0)
    spacing_m: float = Field(gt=0.0)
    height_m: float = Field(default=10.0, ge=0.0)
    orientation: DipoleOrientation = DipoleOrientation.HORIZONTAL
    termination_resistance_ohm: float = Field(default=800.0, gt=0.0)
    transformer_ratio: float = Field(default=16.0, gt=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class TransmissionLineDoubletParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    preset: DoubletPreset
    dipole_total_length_m: float = Field(gt=0.0)
    height_m: float = Field(default=10.0, ge=0.0)
    feed_height_m: float = Field(default=1.0, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    line_impedance_ohm: float = Field(default=450.0, gt=0.0)
    line_length_m: float = Field(default=10.36, gt=0.0)
    line_velocity_factor: float = Field(default=1.0, gt=0.0, le=1.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class ZeppParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    radiator_length_m: float = Field(gt=0.0)
    matching_section_length_m: float = Field(gt=0.0)
    spacing_m: float = Field(default=0.05, gt=0.0)
    base_height_m: float = Field(default=1.0, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class HexbeamBandPayload(StrictModel):
    label: str = Field(min_length=1)
    frequency_hz: float = Field(gt=0.0)
    driver_half_length_m: float = Field(gt=0.0)
    reflector_half_length_m: float = Field(gt=0.0)
    tip_gap_m: float = Field(gt=0.0)
    feed_gap_m: float = Field(default=0.03175, gt=0.0)
    vertical_offset_m: float = Field(default=0.0, ge=0.0)


class HexbeamParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    driver_half_length_m: float = Field(gt=0.0)
    reflector_half_length_m: float = Field(gt=0.0)
    turning_radius_m: float = Field(gt=0.0)
    tip_gap_m: float = Field(gt=0.0)
    height_m: float = Field(default=10.0, ge=0.0)
    feed_gap_m: float = Field(default=0.03175, gt=0.0)
    element_separation_m: float = Field(default=0.0, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload
    bands: list[HexbeamBandPayload] = Field(default_factory=list)


class DisconeParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    cone_height_m: float = Field(gt=0.0)
    cone_radius_m: float = Field(gt=0.0)
    disc_radius_m: float = Field(gt=0.0)
    base_height_m: float = Field(default=0.5, ge=0.0)
    disc_gap_m: float = Field(default=0.01, gt=0.0)
    wire_count: int = Field(default=12, ge=4, le=32)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class PhasedVerticalParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    height_m: float = Field(gt=0.0)
    spacing_m: float = Field(gt=0.0)
    element_count: int = Field(default=2, ge=2, le=4)
    base_height_m: float = Field(default=0.25, ge=0.0)
    phase_step_deg: float = Field(default=0.0, ge=-360.0, le=360.0)
    amplitude_taper: float = Field(default=0.0, ge=0.0, le=0.9)
    radial_count: int = Field(default=4, ge=0, le=36)
    radial_length_m: float = Field(default=0.0, ge=0.0)
    radial_angle_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class QuadBeamParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    loop_side_m: float = Field(gt=0.0)
    reflector_spacing_m: float = Field(gt=0.0)
    height_m: float = Field(ge=0.0)
    element_count: int = Field(default=2, ge=2, le=3)
    director_spacing_m: float = Field(default=0.0, ge=0.0)
    reflector_scale: float = Field(default=1.05, ge=1.0, le=1.2)
    director_scale: float = Field(default=0.95, ge=0.8, le=1.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload
    transformer_ratio: float = Field(default=1.0, gt=0.0)


class QuagiDirectorPayload(StrictModel):
    position_m: float = Field(gt=0.0)
    length_m: float = Field(gt=0.0)


class QuagiParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    reflector_side_m: float = Field(gt=0.0)
    driven_side_m: float = Field(gt=0.0)
    driven_position_m: float = Field(gt=0.0)
    directors: list[QuagiDirectorPayload] = Field(min_length=1)
    height_m: float = Field(ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    polarization: Polarization = Polarization.HORIZONTAL
    loop_radius_m: float = Field(default=0.001, gt=0.0)
    director_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class PhasedBeamParametersPayload(StrictModel):
    variant: PhasedBeamVariant
    frequency_hz: float = Field(gt=0.0)
    forward_length_m: float = Field(gt=0.0)
    rear_length_m: float = Field(gt=0.0)
    spacing_m: float = Field(gt=0.0)
    wire_radius_m: float = Field(gt=0.0)
    height_m: float = Field(default=10.0, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    polarization: Polarization = Polarization.HORIZONTAL
    phase_line_impedance_ohm: float | None = Field(default=None, gt=0.0)
    phase_line_velocity_factor: float | None = Field(default=None, gt=0.0, le=1.0)
    phase_line_length_m: float | None = Field(default=None, gt=0.0)
    ideal_source_amplitude_ratio: float = Field(default=0.92, gt=0.0)
    ideal_source_phase_deg: float = -44.0
    material: MaterialPayload
    ground: GroundPayload


class TerminatedLoopParametersPayload(StrictModel):
    variant: TerminatedLoopVariant
    frequency_hz: float = Field(gt=0.0)
    width_m: float = Field(gt=0.0)
    height_m: float = Field(gt=0.0)
    bottom_height_m: float = Field(default=0.3048, ge=0.0)
    side_corner_height_m: float | None = Field(default=None, gt=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    termination_resistance_ohm: float = Field(default=470.0, gt=0.0)
    termination_reactance_ohm: float = 0.0
    transformer_ratio: float = Field(default=9.0, gt=0.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class EggbeaterParametersPayload(StrictModel):
    variant: EggbeaterVariant
    frequency_hz: float = Field(gt=0.0)
    height_m: float = Field(default=2.0, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    loop_circumference_m: float = Field(default=0.739775, gt=0.0)
    reflector_enabled: bool = False
    reflector_radial_count: int = Field(default=8, ge=1, le=32)
    reflector_radial_length_m: float = Field(default=0.2286, ge=0.0)
    reflector_spacing_m: float = Field(default=0.0889, ge=0.0)
    reflector_wire_radius_m: float = Field(
        default=EGGBEATER_DEFAULT_REFLECTOR_WIRE_RADIUS_M,
        gt=0.0,
    )
    reflector_azimuth_deg: float = Field(default=22.5, ge=0.0, lt=360.0)
    dipole_length_m: float = Field(default=2.83464, gt=0.0)
    phase_line_impedance_ohm: float = Field(default=70.0, gt=0.0)
    phase_line_velocity_factor: float = Field(default=1.0, gt=0.0, le=1.0)
    phase_line_electrical_length_deg: float = Field(default=90.0, gt=0.0, lt=360.0)
    crossing_separation_m: float = Field(
        default=EGGBEATER_DEFAULT_CROSSING_SEPARATION_M,
        gt=0.0,
    )
    ideal_source_amplitude_ratio: float = Field(default=1.0, gt=0.0)
    ideal_source_phase_deg: float = -90.0
    wire_radius_m: float = Field(default=EGGBEATER_DEFAULT_WIRE_RADIUS_M, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class TrappedVerticalTrapPayload(StrictModel):
    position_m: float = Field(gt=0.0)
    inductance_h: float = Field(gt=0.0)
    capacitance_f: float = Field(gt=0.0)
    resistance_ohm: float = Field(default=0.0, ge=0.0)


class TrappedVerticalRadialGroupPayload(StrictModel):
    count: int = Field(ge=1, le=128)
    length_m: float = Field(gt=0.0)
    angle_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    droop_deg: float = Field(default=0.0, ge=0.0, lt=90.0)
    band_frequency_hz: float | None = Field(default=None, gt=0.0)


class TrappedVerticalParametersPayload(StrictModel):
    band_frequencies_hz: list[float] = Field(min_length=2, max_length=4)
    radiator_height_m: float = Field(gt=0.0)
    base_height_m: float = Field(default=0.0, ge=0.0)
    traps: list[TrappedVerticalTrapPayload] = Field(min_length=1, max_length=3)
    radial_groups: list[TrappedVerticalRadialGroupPayload] = Field(default_factory=list)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload
    top_hat_enabled: bool = False
    top_hat_radius_m: float = Field(default=0.0, ge=0.0)
    top_hat_wire_count: int = Field(default=0, ge=0, le=32)
    loading_coil_enabled: bool = False
    loading_coil_offset_m: float = Field(default=0.0, ge=0.0)
    loading_coil_inductance_h: float = Field(default=0.0, ge=0.0)
    loading_coil_resistance_ohm: float = Field(default=0.0, ge=0.0)


class LogPeriodicParametersPayload(StrictModel):
    frequency_low_hz: float = Field(gt=0.0)
    frequency_high_hz: float = Field(gt=0.0)
    longest_element_length_m: float = Field(gt=0.0)
    tau: float = Field(gt=0.0, lt=1.0)
    sigma: float = Field(gt=0.0)
    element_count: int = Field(default=4, ge=3, le=12)
    wire_radius_m: float = Field(default=0.0127, gt=0.0)
    phase_line_impedance_ohm: float = Field(default=75.0, gt=0.0)
    phase_line_velocity_factor: float = Field(default=1.0, gt=0.0, le=1.0)
    feed_transformer_ratio: float = Field(default=1.0, gt=0.0)
    height_m: float = Field(default=10.0, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    material: MaterialPayload
    ground: GroundPayload


class LoadedDipoleParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    total_length_m: float = Field(gt=0.0)
    height_m: float = Field(default=10.0, ge=0.0)
    link_offset_m: float = Field(default=2.0, gt=0.0)
    link_open: bool = False
    loading_coil_enabled: bool = True
    loading_coil_inductance_h: float = Field(default=10e-6, ge=0.0)
    loading_coil_resistance_ohm: float = Field(default=0.5, ge=0.0)
    orientation: DipoleOrientation = DipoleOrientation.HORIZONTAL
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class JPoleParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    radiator_height_m: float = Field(gt=0.0)
    stub_length_m: float = Field(gt=0.0)
    spacing_m: float = Field(gt=0.0)
    feed_offset_m: float = Field(default=0.1, ge=0.0)
    gap_m: float = Field(default=0.01, ge=0.0)
    base_height_m: float = Field(default=0.25, ge=0.0)
    folded: bool = False
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class InvertedVParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    leg_length_m: float = Field(gt=0.0)
    apex_height_m: float = Field(ge=0.0)
    included_angle_deg: float = Field(default=120.0, gt=0.0, lt=180.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class InvertedLParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    vertical_height_m: float = Field(gt=0.0)
    horizontal_length_m: float = Field(gt=0.0)
    base_height_m: float = Field(default=0.0, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class VerticalParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    height_m: float = Field(gt=0.0)
    base_height_m: float = Field(default=0.0, ge=0.0)
    radial_count: int = Field(default=0, ge=0, le=128)
    radial_length_m: float = Field(default=0.0, ge=0.0)
    radial_angle_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    radial_droop_deg: float = Field(default=0.0, ge=0.0, lt=90.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload
    loading_coil_enabled: bool = False
    loading_coil_offset_m: float = Field(default=0.0, ge=0.0)
    loading_coil_inductance_h: float = Field(default=0.0, ge=0.0)
    loading_coil_resistance_ohm: float = Field(default=0.0, ge=0.0)
    top_hat_enabled: bool = False
    top_hat_radius_m: float = Field(default=0.0, ge=0.0)
    top_hat_wire_count: int = Field(default=0, ge=0, le=32)


class CommonModeChokePayload(StrictModel):
    enabled: bool = False
    measurement_frequency_hz: float = Field(default=7_100_000.0, gt=0.0)
    resistance_ohm: float = Field(default=0.0, ge=0.0)
    reactance_ohm: float = 0.0
    source: str = ""


class EndFedParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    length_m: float = Field(gt=0.0)
    feed_section_length_m: float = Field(default=0.0, ge=0.0)
    installation_return_length_m: float = Field(default=0.0, ge=0.0)
    return_path: EndFedReturnPath = EndFedReturnPath.AUTO
    common_mode_choke: CommonModeChokePayload | None = None
    bend_enabled: bool = False
    bend_vertical_length_m: float = Field(default=0.0, ge=0.0)
    feed_height_m: float = Field(default=10.0, ge=0.0)
    end_height_m: float = Field(default=10.0, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload
    transformer_ratio: float = Field(default=1.0, gt=0.0)
    transformer_model: EndFedTransformerModel = EndFedTransformerModel.IDEAL
    transformer_loss_model: EndFedTransformerLossModel = EndFedTransformerLossModel.NONE
    design_matching_network: LNetworkPayload | None = None
    matching_capacitance_f: float = Field(default=0.0, ge=0.0)
    transformer_leakage_inductance_h: float = Field(default=0.0, ge=0.0)
    counterpoise_length_m: float = Field(default=0.0, ge=0.0)
    counterpoise_height_m: float = Field(default=0.1, ge=0.0)
    counterpoise_azimuth_deg: float | None = Field(default=None, ge=0.0, lt=360.0)
    loading_coil_enabled: bool = False
    loading_coil_offset_m: float = Field(default=0.0, ge=0.0)
    loading_coil_inductance_h: float = Field(default=0.0, ge=0.0)
    loading_coil_resistance_ohm: float = Field(default=0.0, ge=0.0)
    preset: EndFedPreset = EndFedPreset.STANDARD


class FanElementPayload(StrictModel):
    length_m: float = Field(gt=0.0)
    included_angle_deg: float = Field(default=120.0, gt=0.0, le=180.0)


class FanDipoleParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    elements: list[FanElementPayload] = Field(min_length=1)
    apex_height_m: float = Field(ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class MoxonParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    width_m: float = Field(gt=0.0)
    depth_m: float = Field(gt=0.0)
    reflector_tip_m: float = Field(gt=0.0)
    driven_tip_m: float = Field(gt=0.0)
    height_m: float = Field(default=10.0, ge=0.0)
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    polarization: Polarization = Polarization.HORIZONTAL
    wire_radius_m: float = Field(default=0.001, gt=0.0)
    material: MaterialPayload
    ground: GroundPayload


class YagiElementPayload(StrictModel):
    position_m: float = Field(ge=0.0)
    length_m: float = Field(gt=0.0)
    radius_m: float = Field(gt=0.0)


class YagiParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    elements: list[YagiElementPayload] = Field(min_length=2)
    height_m: float = Field(ge=0.0)
    taper_tip_length_m: float = Field(default=0.0, ge=0.0)
    taper_tip_radius_m: float = Field(default=0.0, ge=0.0)
    driven_index: int = Field(default=1, ge=0)
    driven_folded: bool = False
    driven_fold_spacing_m: float = Field(default=0.1, ge=0.0)
    match_type: YagiMatchType = YagiMatchType.NONE
    match_length_m: float = Field(default=0.2, gt=0.0)
    match_spacing_m: float = Field(default=0.1, gt=0.0)
    match_rod_diameter_m: float = Field(
        default=YAGI_DEFAULT_MATCH_ROD_DIAMETER_M,
        gt=0.0,
    )
    match_capacitance_f: float = Field(
        default=YAGI_DEFAULT_MATCH_CAPACITANCE_F,
        gt=0.0,
    )
    azimuth_deg: float = Field(default=0.0, ge=0.0, lt=360.0)
    polarization: Polarization = Polarization.HORIZONTAL
    material: MaterialPayload
    ground: GroundPayload
    transformer_ratio: float = Field(default=1.0, gt=0.0)
    mast_diameter_m: float = Field(default=0.0, ge=0.0)
    mast_offset_m: float = Field(default=0.0, ge=0.0)
    guy_count: int = Field(default=0, ge=0, le=4)
    guy_anchor_radius_m: float = Field(default=0.0, ge=0.0)
    guy_diameter_m: float = Field(default=0.0, ge=0.0)


class StackedYagiFeedPayload(StrictModel):
    mode: StackedYagiFeedMode = StackedYagiFeedMode.IDEAL
    reference_length_m: float = Field(default=0.0, ge=0.0)
    line_increment_m: float = Field(default=0.0, ge=0.0)
    velocity_factor: float = Field(default=1.0, gt=0.0, le=1.0)
    characteristic_impedance_ohm: float = Field(default=50.0, gt=0.0)
    splitter_loss_db: float = Field(default=0.0, ge=0.0)
    line_loss_db_per_100m: float = Field(default=0.0, ge=0.0)
    splitter_design_frequency_hz: float = Field(default=0.0, ge=0.0)
    level_matching_networks: list[LNetworkPayload | None] = Field(default_factory=list)
    level_transformer_ratios: list[float] = Field(default_factory=list)
    branch_impedance_tolerance_pct: float = Field(default=0.0, ge=0.0, lt=100.0)
    isolation_resistor_tolerance_pct: float = Field(default=0.0, ge=0.0, lt=100.0)
    branch_loss_db_per_100m: float = Field(default=0.0, ge=0.0)
    isolation_resistor_inductance_h: float = Field(default=0.0, ge=0.0)
    isolation_resistor_capacitance_f: float = Field(default=0.0, ge=0.0)

    @model_validator(mode="after")
    def _validate_level_transformers(self) -> Self:
        if any(not math.isfinite(ratio) or ratio <= 0.0 for ratio in self.level_transformer_ratios):
            raise ValueError("level_transformer_ratios must be positive and finite")
        return self


class StackedYagiParametersPayload(StrictModel):
    yagi: YagiParametersPayload
    count: int = Field(default=2, ge=2, le=4)
    spacing_m: float = Field(gt=0.0)
    phase_step_deg: float = Field(default=0.0, ge=-360.0, le=360.0)
    amplitude_ratio: float = Field(default=1.0, gt=0.0)
    max_top_height_m: float = Field(default=0.0, ge=0.0)
    feed: StackedYagiFeedPayload = Field(default_factory=StackedYagiFeedPayload)

    @model_validator(mode="after")
    def _validate_stack(self) -> Self:
        if self.yagi.match_type is YagiMatchType.GAMMA:
            raise ValueError("a stacked Yagi does not support a gamma match")
        if not math.isclose(self.yagi.transformer_ratio, 1.0, rel_tol=0.0, abs_tol=1e-12):
            raise ValueError(
                "a stacked Yagi takes per-level transformers in its feed specification; "
                "set the base Yagi transformer_ratio to 1.0"
            )
        if (
            self.feed.level_matching_networks
            and len(self.feed.level_matching_networks) != self.count
        ):
            raise ValueError("level_matching_networks must have one entry per level")
        span = max(element.length_m for element in self.yagi.elements)
        if self.yagi.polarization is Polarization.VERTICAL and self.spacing_m <= span:
            raise ValueError("vertical-polarized stack levels would overlap; increase spacing_m")
        if self.max_top_height_m > 0.0:
            highest = self.yagi.height_m + (self.count - 1) * self.spacing_m
            if self.yagi.polarization is Polarization.VERTICAL:
                highest += span / 2.0
            if self.max_top_height_m < highest:
                raise ValueError(
                    "max_top_height_m must be at least the current highest conductor point"
                )
        return self


class DualPolarizationFeedPayload(StrictModel):
    mode: DualPolarizationFeedMode = DualPolarizationFeedMode.IDEAL
    design_frequency_hz: float = Field(default=0.0, ge=0.0)
    characteristic_impedance_ohm: float = Field(default=50.0, gt=0.0)
    branch_loss_db_per_100m: float = Field(default=0.0, ge=0.0)
    branch_velocity_factor: float = Field(default=1.0, gt=0.0, le=1.0)
    branch_length_tolerance_pct: float = Field(default=0.0, ge=0.0, lt=100.0)
    branch_impedance_tolerance_pct: float = Field(default=0.0, ge=0.0, lt=100.0)
    feed_line_lengths_m: list[float] = Field(default_factory=lambda: [0.0, 0.0])
    feed_line_velocity_factor: float = Field(default=1.0, gt=0.0, le=1.0)
    feed_line_loss_db_per_100m: float = Field(default=0.0, ge=0.0)
    level_matching_networks: list[LNetworkPayload | None] = Field(default_factory=list)
    level_transformer_ratios: list[float] = Field(default_factory=list)
    isolated_load_ohm: float = Field(default=0.0, ge=0.0)

    @model_validator(mode="after")
    def _validate_feed(self) -> Self:
        if len(self.feed_line_lengths_m) != 2:
            raise ValueError("feed_line_lengths_m must contain the H and V lengths")
        if any(not math.isfinite(length) or length < 0.0 for length in self.feed_line_lengths_m):
            raise ValueError("feed_line_lengths_m must be finite and non-negative")
        if self.level_matching_networks and len(self.level_matching_networks) != 2:
            raise ValueError("level_matching_networks must contain the H and V entries")
        if self.level_transformer_ratios and len(self.level_transformer_ratios) != 2:
            raise ValueError("level_transformer_ratios must contain the H and V ratios")
        if any(not math.isfinite(ratio) or ratio <= 0.0 for ratio in self.level_transformer_ratios):
            raise ValueError("level_transformer_ratios must be positive and finite")
        return self


class DualPolarizationYagiParametersPayload(StrictModel):
    yagi: YagiParametersPayload
    spacing_m: float = Field(gt=0.0)
    mode: DualPolarizationMode = DualPolarizationMode.H
    custom_amplitude: float = Field(default=1.0, gt=0.0)
    custom_phase_deg: float = Field(default=0.0, ge=-360.0, le=360.0)
    feed: DualPolarizationFeedPayload = Field(default_factory=DualPolarizationFeedPayload)

    @model_validator(mode="after")
    def _validate_crossed_yagi(self) -> Self:
        if self.feed.mode is DualPolarizationFeedMode.BRANCH_LINE_HYBRID and self.mode not in {
            DualPolarizationMode.RHCP,
            DualPolarizationMode.LHCP,
        }:
            raise ValueError("the branch-line hybrid feed requires RHCP or LHCP mode")
        if self.yagi.polarization is not Polarization.HORIZONTAL:
            raise ValueError("the dual-polarization Yagi base must be horizontal")
        if self.yagi.driven_folded:
            raise ValueError("DP2 supports straight driven elements only")
        if self.yagi.match_type is not YagiMatchType.NONE:
            raise ValueError("DP2 does not support a beta/hairpin or gamma match")
        if self.yagi.taper_tip_length_m > 0.0:
            raise ValueError("DP2 does not support tapered elements")
        if not math.isclose(self.yagi.transformer_ratio, 1.0, rel_tol=0.0, abs_tol=1e-12):
            raise ValueError("DP2 does not support a base-Yagi feed transformer")
        span = max(element.length_m for element in self.yagi.elements)
        if self.yagi.height_m - span / 2.0 <= 0.0:
            raise ValueError(
                "vertical-polarization elements would extend below ground; "
                "increase the base Yagi height"
            )
        return self


class CustomParametersPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    wires: list[WirePayload] = Field(min_length=1)
    feed: FeedPayload
    ground: GroundPayload
    loads: list[LoadPayload] = Field(default_factory=list)
    transmission_lines: list[TransmissionLinePayload] = Field(default_factory=list)
    generator_id: str | None = Field(default=None, min_length=1)
    generator_name: str | None = Field(default=None, min_length=1)
    feed_transformer_ratio: float = Field(default=1.0, gt=0.0)


class FrequencyPlanPayload(StrictModel):
    start_hz: float = Field(gt=0.0)
    stop_hz: float = Field(gt=0.0)
    count: int = Field(ge=1, le=10_000)


class WireSegmentsPayload(StrictModel):
    wire_id: str = Field(min_length=1)
    segments: int = Field(ge=1)


class SegmentationPolicyPayload(StrictModel):
    segments_per_wire: int | None = Field(default=None, ge=1)
    target_segment_length_wavelengths: float = Field(default=0.02, gt=0.0)
    min_segments_per_wire: int = Field(default=1, ge=1)
    max_segments_per_wire: int = Field(default=1_000, ge=1)
    wire_segments: list[WireSegmentsPayload] = Field(default_factory=list)


class LossPointPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    loss_db: float = Field(ge=0.0)


class FeedLinePayload(StrictModel):
    characteristic_impedance_ohm: float = Field(default=50.0, gt=0.0)
    length_m: float = Field(default=0.0, ge=0.0)
    velocity_factor: float = Field(default=1.0, gt=0.0, le=1.0)
    matched_loss_db_per_100m: float = Field(default=0.0, ge=0.0)
    attenuation_points: list[LossPointPayload] = Field(default_factory=list)
    attenuation_source: str = ""


class BalunLossPayload(StrictModel):
    enabled: bool = True
    reference_frequency_hz: float = Field(default=7_000_000.0, gt=0.0)
    reference_loss_db: float = Field(default=0.5, ge=0.0)
    exponent: float = Field(default=0.5, ge=0.0)
    points: list[LossPointPayload] = Field(default_factory=list)
    source: str = ""


class LNetworkPayload(StrictModel):
    topology: Literal["l", "pi", "t"] = "l"
    series_inductance_h: float = Field(default=0.0, ge=0.0)
    series_capacitance_f: float = Field(default=0.0, ge=0.0)
    shunt_inductance_h: float = Field(default=0.0, ge=0.0)
    shunt_capacitance_f: float = Field(default=0.0, ge=0.0)
    shunt_at_input: bool = False
    input_shunt_inductance_h: float = Field(default=0.0, ge=0.0)
    input_shunt_capacitance_f: float = Field(default=0.0, ge=0.0)
    output_shunt_inductance_h: float = Field(default=0.0, ge=0.0)
    output_shunt_capacitance_f: float = Field(default=0.0, ge=0.0)
    input_series_inductance_h: float = Field(default=0.0, ge=0.0)
    input_series_capacitance_f: float = Field(default=0.0, ge=0.0)
    output_series_inductance_h: float = Field(default=0.0, ge=0.0)
    output_series_capacitance_f: float = Field(default=0.0, ge=0.0)
    q_factor: float | None = Field(default=None, gt=0.0)


class MatchingNetworkDesignPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    load_resistance_ohm: float = Field(gt=0.0)
    load_reactance_ohm: float
    source_impedance_ohm: float = Field(default=50.0, gt=0.0)
    origin: str | None = Field(default=None, max_length=64)


class FarFieldRequestPayload(StrictModel):
    enabled: bool = True
    theta_start_deg: float = 0.0
    theta_stop_deg: float = 180.0
    theta_count: int = Field(default=19, ge=1, le=1_000)
    phi_start_deg: float = 0.0
    phi_stop_deg: float = 0.0
    phi_count: int = Field(default=1, ge=1, le=1_000)


class FeedNetworkSpecPayload(StrictModel):
    kind: FeedNetworkKind
    design_frequency_hz: float = Field(gt=0.0)
    port_count: int = Field(ge=2, le=4)
    feed_line_lengths_m: list[float] = Field(min_length=2, max_length=4)
    feed_line_impedance_ohm: float = Field(gt=0.0)
    velocity_factor: float = Field(gt=0.0, le=1.0)
    splitter_excess_loss_db: float = Field(default=0.0, ge=0.0)
    line_loss_db_per_100m: float = Field(default=0.0, ge=0.0)
    level_matching_networks: list[LNetworkPayload | None] = Field(default_factory=list)
    level_transformer_ratios: list[float] = Field(default_factory=list)
    branch_impedance_tolerance_pct: float = Field(default=0.0, ge=0.0, lt=100.0)
    isolation_resistor_tolerance_pct: float = Field(default=0.0, ge=0.0, lt=100.0)
    branch_loss_db_per_100m: float = Field(default=0.0, ge=0.0)
    isolation_resistor_inductance_h: float = Field(default=0.0, ge=0.0)
    isolation_resistor_capacitance_f: float = Field(default=0.0, ge=0.0)
    branch_velocity_factor: float = Field(default=1.0, gt=0.0, le=1.0)
    isolated_load_ohm: float = Field(default=0.0, ge=0.0)

    @model_validator(mode="after")
    def _validate_feed_network(self) -> Self:
        if len(self.feed_line_lengths_m) != self.port_count:
            raise ValueError("feed_line_lengths_m must have one length per port")
        if self.kind is FeedNetworkKind.BRANCH_LINE_HYBRID:
            if self.port_count != 2:
                raise ValueError("the branch-line hybrid needs exactly two antenna ports")
            if any(
                not math.isfinite(length) or length < 0.0 for length in self.feed_line_lengths_m
            ):
                raise ValueError("feed_line_lengths_m must be finite and non-negative")
        elif any(length <= 0.0 for length in self.feed_line_lengths_m):
            raise ValueError("feed_line_lengths_m must be positive")
        if self.level_matching_networks and len(self.level_matching_networks) != self.port_count:
            raise ValueError("level_matching_networks must have one entry per port")
        if self.level_transformer_ratios and len(self.level_transformer_ratios) != self.port_count:
            raise ValueError("level_transformer_ratios must have one entry per port")
        if any(not math.isfinite(ratio) or ratio <= 0.0 for ratio in self.level_transformer_ratios):
            raise ValueError("level_transformer_ratios must be positive and finite")
        return self


class SimulationSpecPayload(StrictModel):
    frequency_plan: FrequencyPlanPayload
    segmentation: SegmentationPolicyPayload = Field(default_factory=SegmentationPolicyPayload)
    reference_impedance_ohm: float = Field(default=50.0, gt=0.0)
    extended_thin_wire_kernel: bool = False
    include_conductor_losses: bool = True
    far_field: FarFieldRequestPayload = Field(default_factory=FarFieldRequestPayload)
    pattern_frequencies_hz: list[float] = Field(default_factory=list)
    feed_line: FeedLinePayload | None = None
    matching_network: LNetworkPayload | None = None
    matching_network_position: MatchingNetworkPosition = MatchingNetworkPosition.FEEDPOINT
    balun_loss: BalunLossPayload | None = None
    transformer_loss: BalunLossPayload | None = None
    feed_transformer_ratio: float = Field(default=1.0, gt=0.0)
    feed_network_loss_db: float = Field(default=0.0, ge=0.0)
    feed_network_line_loss_db_per_100m: float = Field(default=0.0, ge=0.0)
    co_simulate_feed_network: bool = False
    feed_network: FeedNetworkSpecPayload | None = None
    site_ground: SiteGroundPayload | None = None
    timeout_s: float = Field(default=60.0, gt=0.0)


class SolverMetadataPayload(StrictModel):
    name: str = Field(min_length=1)
    version: str = Field(min_length=1)
    executable: str | None = None
    basis: str | None = None
    engine: str | None = None
    experimental: bool = False


class DiagnosticPayload(StrictModel):
    code: str = Field(min_length=1)
    severity: Severity
    message: str = Field(min_length=1)
    field: str | None = None


class PowerBudgetPayload(StrictModel):
    input_w: float
    radiated_w: float
    structure_loss_w: float
    network_loss_w: float
    efficiency_percent: float


class CurrentSamplePayload(StrictModel):
    segment: int
    tag: int
    x_m: float
    y_m: float
    z_m: float
    length_m: float
    current_real_a: float
    current_imag_a: float
    magnitude_a: float
    phase_deg: float


class FarFieldPointPayload(StrictModel):
    theta_deg: float
    phi_deg: float
    gain_vertical_db: float | None = None
    gain_horizontal_db: float | None = None
    gain_total_db: float | None = None
    axial_ratio: float
    tilt_deg: float
    polarization: str | None = None
    e_theta_magnitude_v_per_m: float | None = None
    e_theta_phase_deg: float | None = None
    e_phi_magnitude_v_per_m: float | None = None
    e_phi_phase_deg: float | None = None


class SourceResultPayload(StrictModel):
    wire_id: str = Field(min_length=1)
    offset_m: float = Field(ge=0.0)
    tag: int = Field(ge=1)
    segment: int = Field(ge=1)
    amplitude: float = Field(gt=0.0)
    phase_deg: float
    voltage_real_v: float
    voltage_imag_v: float
    current_real_a: float
    current_imag_a: float
    impedance_real_ohm: float
    impedance_imag_ohm: float
    power_w: float


class FrequencyResultPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    feed_tag: int
    feed_segment: int
    impedance_real_ohm: float
    impedance_imag_ohm: float
    swr: float | None = None
    input_power_w: float
    currents: list[CurrentSamplePayload] = Field(default_factory=list)
    far_field: list[FarFieldPointPayload] = Field(default_factory=list)
    source_results: list[SourceResultPayload] = Field(default_factory=list)
    power_budget: PowerBudgetPayload | None = None
    directivity_db: float | None = None
    realized_gain_db: float | None = None
    mismatch_loss_db: float | None = None
    feed_line_loss_db: float | None = None
    network_loss_db: float | None = None
    branch_loss_db: float | None = None
    isolation_db: float | None = None
    balun_loss_db: float | None = None
    transformer_loss_db: float | None = None


class SimulationResultPayload(StrictModel):
    status: SimulationStatus
    spec: SimulationSpecPayload
    model_fingerprint: str = Field(min_length=1)
    solver: SolverMetadataPayload
    frequencies: list[FrequencyResultPayload] = Field(default_factory=list)
    diagnostics: list[DiagnosticPayload] = Field(default_factory=list)
    raw_input: str = ""
    raw_output: str = ""
    stderr: str = ""
    duration_s: float = 0.0
    started_at: datetime | None = None
    finished_at: datetime | None = None


class MeasurementPointPayload(StrictModel):
    frequency_hz: float = Field(gt=0.0)
    impedance_real_ohm: float
    impedance_imag_ohm: float


class MeasurementPayload(StrictModel):
    id: UUID
    name: str = Field(min_length=1)
    created_at: datetime
    reference_impedance_ohm: float = Field(gt=0.0)
    points: list[MeasurementPointPayload] = Field(min_length=1)
    source: str = ""
    calibration: str = ""
    reference_plane: str = ""
    feed_line: str = ""
    notes: str = ""
    session_id: UUID | None = None


class MeasurementSessionPayload(StrictModel):
    id: UUID
    name: str = Field(min_length=1)
    created_at: datetime
    design_id: UUID | None = None
    location: str = ""
    conditions: str = ""
    notes: str = ""


class JournalDesignSnapshotPayload(StrictModel):
    design_id: UUID | None = None
    design_name: str = Field(min_length=1)
    antenna_type: str = Field(min_length=1)
    frequency_hz: float = Field(gt=0.0)
    rows: list[tuple[str, str]] = Field(default_factory=list)


class JournalEntryPayload(StrictModel):
    id: UUID
    created_at: datetime
    title: str = Field(min_length=1)
    kind: JournalEntryKind = JournalEntryKind.NOTE
    body: str = ""
    design_id: UUID | None = None
    snapshot: JournalDesignSnapshotPayload | None = None
    image_references: list[str] = Field(default_factory=list)


class SimulationRunPayload(StrictModel):
    id: UUID
    design_id: UUID
    created_at: datetime
    result: SimulationResultPayload
    band_id: str | None = None
    batch_id: UUID | None = None


ParameterPayload = (
    DipoleParametersPayload
    | FoldedDipoleParametersPayload
    | CobwebParametersPayload
    | LoopParametersPayload
    | MagneticLoopParametersPayload
    | OCFDParametersPayload
    | VerticalParametersPayload
    | InvertedVParametersPayload
    | InvertedLParametersPayload
    | YagiParametersPayload
    | StackedYagiParametersPayload
    | DualPolarizationYagiParametersPayload
    | MoxonParametersPayload
    | FanDipoleParametersPayload
    | DisconeParametersPayload
    | HexbeamParametersPayload
    | EndFedParametersPayload
    | LoadedDipoleParametersPayload
    | LogPeriodicParametersPayload
    | PhasedVerticalParametersPayload
    | QuadBeamParametersPayload
    | QuagiParametersPayload
    | PhasedBeamParametersPayload
    | TerminatedLoopParametersPayload
    | EggbeaterParametersPayload
    | TrappedVerticalParametersPayload
    | JPoleParametersPayload
    | RingoParametersPayload
    | FlowerPotParametersPayload
    | ScvParametersPayload
    | BiquadParametersPayload
    | BeverageParametersPayload
    | T2FDParametersPayload
    | TransmissionLineDoubletParametersPayload
    | TrapDipoleParametersPayload
    | TrapYagiParametersPayload
    | ZeppParametersPayload
    | CustomParametersPayload
)


@dataclass(frozen=True, slots=True)
class _ParameterPayloadRegistration:
    """One bounded parameter/payload mapping for the schema layer."""

    parameter_type: type[object]
    payload_type: type[object]
    label: str
    antenna_types: tuple[str, ...]
    to_payload: Callable[[object], object]
    from_payload: Callable[[object, str], object]
    payload_antenna_type: Callable[[object], str]


def _payload_antenna_type(value: ParameterPayload) -> str:
    registration = _PAYLOAD_REGISTRATION_BY_PAYLOAD_TYPE.get(type(value))
    if registration is None:
        raise TypeError(f"no parameter payload registration for {type(value).__name__}")
    return registration.payload_antenna_type(value)


def _parameters_payload_class(antenna_type: str) -> type[ParameterPayload] | None:
    registration = _DESIGN_REGISTRATION_BY_ANTENNA_TYPE.get(antenna_type)
    if registration is None:
        return None
    return cast(type[ParameterPayload], registration.payload_type)


class DesignProvenancePayload(StrictModel):
    method_id: str = Field(min_length=1)
    confidence: str = Field(min_length=1)
    assumptions: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    tolerance_m: float = Field(ge=0.0)
    source_ids: list[str] = Field(default_factory=list)


class BandSelectionPayload(StrictModel):
    band_id: str = Field(min_length=1)
    points: int = Field(default=15, ge=2, le=1_000)


class BandPlanPayload(StrictModel):
    selections: list[BandSelectionPayload] = Field(default_factory=list)


class OptimizationRecommendationPayload(StrictModel):
    key: str = Field(min_length=1)
    severity: str = Field(default="info", pattern="^(info|warning)$")
    variables: list[str] = Field(default_factory=list)


class OptimizationSummaryPayload(StrictModel):
    method: str = Field(min_length=1)
    version: int = Field(default=1, ge=1)
    mode: str = Field(pattern="^(single|band_aware|robust)$")
    objective: str = Field(min_length=1)
    status: str = Field(min_length=1)
    budget_profile: str = Field(min_length=1)
    evaluations: int = Field(ge=0)
    seed: int = Field(ge=0)
    best_values: dict[str, float] = Field(default_factory=dict)
    best_metrics: dict[str, float] = Field(default_factory=dict)
    band_edges_hz: list[float] = Field(default_factory=list)
    tolerance: float = Field(default=0.0, ge=0.0, lt=1.0)
    weights: dict[str, float] = Field(default_factory=dict)
    constraints: list[str] = Field(default_factory=list)
    recommendations: list[OptimizationRecommendationPayload] = Field(default_factory=list)
    completed_at: datetime

    @model_validator(mode="after")
    def _validate_completed_at(self) -> Self:
        if self.completed_at.tzinfo is None or self.completed_at.utcoffset() is None:
            raise ValueError("completed_at must be timezone-aware")
        return self


class DesignPayload(StrictModel):
    id: UUID
    name: str = Field(min_length=1)
    antenna_type: str = Field(min_length=1)
    parameters: ParameterPayload
    antenna: AntennaPayload
    provenance: DesignProvenancePayload | None = None
    band_plan: BandPlanPayload | None = None
    optimization_summary: OptimizationSummaryPayload | None = None

    @model_validator(mode="before")
    @classmethod
    def _coerce_parameters(cls, data: object) -> object:
        if not isinstance(data, dict):
            return data
        antenna_type = data.get("antenna_type")
        if not isinstance(antenna_type, str):
            return data
        payload_class = _parameters_payload_class(antenna_type)
        if payload_class is None:
            raise ValueError(f"unsupported antenna type: {antenna_type}")
        parameters = data.get("parameters")
        if not isinstance(parameters, dict):
            return data
        coerced = dict(data)
        coerced["parameters"] = payload_class.model_validate(parameters)
        return coerced

    @model_validator(mode="after")
    def _validate_antenna_type(self) -> Self:
        payload_type = _payload_antenna_type(self.parameters)
        if payload_type != self.antenna_type:
            raise ValueError(
                f"antenna_type {self.antenna_type!r} does not match "
                f"the parameter type {payload_type!r}"
            )
        return self


class SiteGroundPayload(StrictModel):
    second_medium_relative_permittivity: float = Field(ge=1.0)
    second_medium_conductivity_s_per_m: float = Field(gt=0.0)
    edge_distance_m: float = Field(ge=0.0)
    edge_shape: EdgeShape = EdgeShape.LINEAR
    edge_height_m: float = Field(default=0.0, ge=0.0)
    label: str = Field(default="", max_length=MAX_SITE_LABEL_LENGTH)
    notes: str = Field(default="", max_length=MAX_SITE_NOTES_LENGTH)


class ProjectMetadataPayload(StrictModel):
    """Project fields shared by the metadata entry and the full document."""

    id: UUID
    name: str = Field(min_length=1)
    description: str = ""
    created_at: datetime
    updated_at: datetime
    measurements: list[MeasurementPayload] = Field(default_factory=list)
    measurement_sessions: list[MeasurementSessionPayload] = Field(default_factory=list)
    journal_entries: list[JournalEntryPayload] = Field(default_factory=list)
    feed_line: FeedLinePayload | None = None
    matching_network: LNetworkPayload | None = None
    matching_network_position: MatchingNetworkPosition = MatchingNetworkPosition.FEEDPOINT
    matching_network_design: MatchingNetworkDesignPayload | None = None
    balun_loss: BalunLossPayload | None = None
    current_balun: bool = False
    installation_profiles: list[InstallationProfilePayload] = Field(default_factory=list)
    active_installation_profile_id: UUID | None = None
    site_ground: SiteGroundPayload | None = None
    construction_record: ConstructionRecordPayload | None = None
    bom_costs: BomCostPayload | None = None

    @model_validator(mode="after")
    def _validate_installation_profiles(self) -> Self:
        ids = [profile.id for profile in self.installation_profiles]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate installation profile id")
        names = [profile.name for profile in self.installation_profiles]
        if len(names) != len(set(names)):
            raise ValueError("duplicate installation profile name")
        if (
            self.active_installation_profile_id is not None
            and self.active_installation_profile_id not in set(ids)
        ):
            raise ValueError("active installation profile id is not in the profile list")
        return self

    @model_validator(mode="after")
    def _validate_timestamps(self) -> Self:
        for name, value in (
            ("created_at", self.created_at),
            ("updated_at", self.updated_at),
        ):
            if value.tzinfo is None or value.utcoffset() is None:
                raise ValueError(f"{name} must be timezone-aware")
        if self.updated_at < self.created_at:
            raise ValueError("updated_at must not be earlier than created_at")
        return self


class ProjectPayload(ProjectMetadataPayload):
    """Full project payload used when every entry is materialized."""

    designs: list[DesignPayload] = Field(default_factory=list)
    simulation_runs: list[SimulationRunPayload] = Field(default_factory=list)

    @model_validator(mode="after")
    def _validate_measurements(self) -> Self:
        design_ids = {design.id for design in self.designs}
        session_ids = [session.id for session in self.measurement_sessions]
        if len(session_ids) != len(set(session_ids)):
            raise ValueError("duplicate measurement session id")
        for session in self.measurement_sessions:
            if session.design_id is not None and session.design_id not in design_ids:
                raise ValueError("measurement session references an unknown design")
        measurement_ids = [measurement.id for measurement in self.measurements]
        if len(measurement_ids) != len(set(measurement_ids)):
            raise ValueError("duplicate measurement id")
        known_sessions = set(session_ids)
        for measurement in self.measurements:
            if measurement.session_id is not None and measurement.session_id not in known_sessions:
                raise ValueError("measurement references an unknown session")
        journal_ids = [entry.id for entry in self.journal_entries]
        if len(journal_ids) != len(set(journal_ids)):
            raise ValueError("duplicate journal entry id")
        for entry in self.journal_entries:
            if entry.design_id is not None and entry.design_id not in design_ids:
                raise ValueError("journal entry references an unknown design")
        return self


class ProjectDocument(StrictModel):
    format: str = Field(min_length=1)
    schema_version: int = Field(ge=1)
    project: ProjectPayload

    @model_validator(mode="after")
    def _validate_format(self) -> Self:
        if self.format != PROJECT_FORMAT:
            raise ValueError(f"unsupported project format: {self.format!r}")
        if self.schema_version != SCHEMA_VERSION:
            raise ValueError(f"unsupported project schema version: {self.schema_version}")
        return self


class ProjectMetadataDocument(StrictModel):
    """The small metadata entry of a project container."""

    format: str = Field(min_length=1)
    schema_version: int = Field(ge=1)
    project: ProjectMetadataPayload

    @model_validator(mode="after")
    def _validate_format(self) -> Self:
        if self.format != PROJECT_FORMAT:
            raise ValueError(f"unsupported project format: {self.format!r}")
        if self.schema_version != SCHEMA_VERSION:
            raise ValueError(f"unsupported project schema version: {self.schema_version}")
        return self


# Domain -> payload ---------------------------------------------------------


def _material_from_domain(value: ConductorMaterial) -> MaterialPayload:
    return MaterialPayload(
        name=value.name,
        conductivity_s_per_m=value.conductivity_s_per_m,
        relative_permeability=value.relative_permeability,
    )


def _point_from_domain(value: Point3D) -> PointPayload:
    return PointPayload(x_m=value.x_m, y_m=value.y_m, z_m=value.z_m)


def _wire_from_domain(value: Wire) -> WirePayload:
    return WirePayload(
        id=value.id,
        start=_point_from_domain(value.start),
        end=_point_from_domain(value.end),
        radius_m=value.radius_m,
        material=_material_from_domain(value.material),
    )


def _feed_from_domain(value: FeedPoint) -> FeedPayload:
    return FeedPayload(wire_id=value.wire_id, offset_m=value.offset_m)


def _ground_from_domain(value: GroundModel) -> GroundPayload:
    return GroundPayload(
        kind=value.kind,
        relative_permittivity=value.relative_permittivity,
        conductivity_s_per_m=value.conductivity_s_per_m,
    )


def _environment_from_domain(value: Environment) -> EnvironmentPayload:
    return EnvironmentPayload(ground=_ground_from_domain(value.ground))


def _installation_profile_from_domain(
    value: InstallationProfile,
) -> InstallationProfilePayload:
    return InstallationProfilePayload(
        id=value.id,
        name=value.name,
        available_height_m=value.available_height_m,
        available_width_m=value.available_width_m,
        orientation_deg=value.orientation_deg,
        ground=_ground_from_domain(value.ground) if value.ground is not None else None,
        support=value.support,
        notes=value.notes,
        image_reference=value.image_reference,
    )


def _load_from_domain(value: LumpedLoad) -> LoadPayload:
    return LoadPayload(
        id=value.id,
        wire_id=value.wire_id,
        offset_m=value.offset_m,
        kind=(LoadKind.PARALLEL if isinstance(value, ParallelLoad) else LoadKind.SERIES),
        resistance_ohm=value.resistance_ohm,
        inductance_h=value.inductance_h,
        capacitance_f=value.capacitance_f,
    )


def _transmission_line_from_domain(
    value: TransmissionLine,
) -> TransmissionLinePayload:
    return TransmissionLinePayload(
        id=value.id,
        start_wire_id=value.start_wire_id,
        start_offset_m=value.start_offset_m,
        end_wire_id=value.end_wire_id,
        end_offset_m=value.end_offset_m,
        characteristic_impedance_ohm=value.characteristic_impedance_ohm,
        length_m=value.length_m,
        velocity_factor=value.velocity_factor,
        phase_reversal=value.phase_reversal,
    )


def _transmission_line_to_domain(value: TransmissionLinePayload) -> TransmissionLine:
    return TransmissionLine(
        id=value.id,
        start_wire_id=value.start_wire_id,
        start_offset_m=value.start_offset_m,
        end_wire_id=value.end_wire_id,
        end_offset_m=value.end_offset_m,
        characteristic_impedance_ohm=value.characteristic_impedance_ohm,
        length_m=value.length_m,
        velocity_factor=value.velocity_factor,
        phase_reversal=value.phase_reversal,
    )


def _antenna_from_domain(value: AntennaModel) -> AntennaPayload:
    return AntennaPayload(
        name=value.name,
        design_frequency_hz=value.design_frequency_hz,
        wires=[_wire_from_domain(wire) for wire in value.wires],
        feed=_feed_from_domain(value.feed),
        environment=_environment_from_domain(value.environment),
        loads=[_load_from_domain(load) for load in value.loads],
        transmission_lines=[
            _transmission_line_from_domain(line) for line in value.transmission_lines
        ],
        sources=[
            SourcePayload(
                wire_id=source.wire_id,
                offset_m=source.offset_m,
                amplitude=source.amplitude,
                phase_deg=source.phase_deg,
            )
            for source in value.sources
        ],
    )


def _dipole_parameters_from_domain(value: DipoleParameters) -> DipoleParametersPayload:
    return DipoleParametersPayload(
        frequency_hz=value.frequency_hz,
        total_length_m=value.total_length_m,
        height_m=value.height_m,
        orientation=value.orientation,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        sag_m=value.sag_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _folded_parameters_from_domain(
    value: FoldedDipoleParameters,
) -> FoldedDipoleParametersPayload:
    return FoldedDipoleParametersPayload(
        frequency_hz=value.frequency_hz,
        total_length_m=value.total_length_m,
        height_m=value.height_m,
        spacing_m=value.spacing_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
        orientation=value.orientation,
    )


def _cobweb_parameters_from_domain(
    value: CobwebParameters,
) -> CobwebParametersPayload:
    return CobwebParametersPayload(
        bands=[
            CobwebBandPayload(
                name=band.name,
                frequency_hz=band.frequency_hz,
                half_length_m=band.half_length_m,
                center_to_corner_m=band.center_to_corner_m,
            )
            for band in value.bands
        ],
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
        electrical_length_scale=value.electrical_length_scale,
        feed_offset_m=value.feed_offset_m,
        feed_harness_spread_m=value.feed_harness_spread_m,
        minimum_tip_gap_m=value.minimum_tip_gap_m,
    )


def _log_periodic_parameters_from_domain(
    value: LogPeriodicParameters,
) -> LogPeriodicParametersPayload:
    return LogPeriodicParametersPayload(
        frequency_low_hz=value.frequency_low_hz,
        frequency_high_hz=value.frequency_high_hz,
        longest_element_length_m=value.longest_element_length_m,
        tau=value.tau,
        sigma=value.sigma,
        element_count=value.element_count,
        wire_radius_m=value.wire_radius_m,
        phase_line_impedance_ohm=value.phase_line_impedance_ohm,
        phase_line_velocity_factor=value.phase_line_velocity_factor,
        feed_transformer_ratio=value.feed_transformer_ratio,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _loop_parameters_from_domain(value: LoopParameters) -> LoopParametersPayload:
    return LoopParametersPayload(
        frequency_hz=value.frequency_hz,
        circumference_m=value.circumference_m,
        height_m=value.height_m,
        sides=value.sides,
        orientation=value.orientation,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
    )


def _magnetic_loop_parameters_from_domain(
    value: MagneticLoopParameters,
) -> MagneticLoopParametersPayload:
    return MagneticLoopParametersPayload(
        frequency_hz=value.frequency_hz,
        diameter_m=value.diameter_m,
        tuning_capacitance_f=value.tuning_capacitance_f,
        height_m=value.height_m,
        sides=value.sides,
        gap_length_m=value.gap_length_m,
        capacitor_esr_ohm=value.capacitor_esr_ohm,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _parameters_from_domain(value: AntennaDesignParameters) -> ParameterPayload:
    registration = _PAYLOAD_REGISTRATION_BY_TYPE.get(type(value))
    if registration is None:
        raise TypeError(f"no parameter payload registration for {type(value).__name__}")
    return cast(ParameterPayload, registration.to_payload(value))


def _ocfd_parameters_from_domain(value: OCFDParameters) -> OCFDParametersPayload:
    return OCFDParametersPayload(
        frequency_hz=value.frequency_hz,
        total_length_m=value.total_length_m,
        feed_ratio=value.feed_ratio,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
    )


def _inverted_v_parameters_from_domain(
    value: InvertedVParameters,
) -> InvertedVParametersPayload:
    return InvertedVParametersPayload(
        frequency_hz=value.frequency_hz,
        leg_length_m=value.leg_length_m,
        apex_height_m=value.apex_height_m,
        included_angle_deg=value.included_angle_deg,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _inverted_l_parameters_from_domain(
    value: InvertedLParameters,
) -> InvertedLParametersPayload:
    return InvertedLParametersPayload(
        frequency_hz=value.frequency_hz,
        vertical_height_m=value.vertical_height_m,
        horizontal_length_m=value.horizontal_length_m,
        base_height_m=value.base_height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _vertical_parameters_from_domain(
    value: VerticalParameters,
) -> VerticalParametersPayload:
    return VerticalParametersPayload(
        frequency_hz=value.frequency_hz,
        height_m=value.height_m,
        base_height_m=value.base_height_m,
        radial_count=value.radial_count,
        radial_length_m=value.radial_length_m,
        radial_angle_deg=value.radial_angle_deg,
        radial_droop_deg=value.radial_droop_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
        loading_coil_enabled=value.loading_coil_enabled,
        loading_coil_offset_m=value.loading_coil_offset_m,
        loading_coil_inductance_h=value.loading_coil_inductance_h,
        loading_coil_resistance_ohm=value.loading_coil_resistance_ohm,
        top_hat_enabled=value.top_hat_enabled,
        top_hat_radius_m=value.top_hat_radius_m,
        top_hat_wire_count=value.top_hat_wire_count,
    )


def _ringo_parameters_from_domain(value: RingoParameters) -> RingoParametersPayload:
    return RingoParametersPayload(
        frequency_hz=value.frequency_hz,
        radiator_height_m=value.radiator_height_m,
        ring_diameter_m=value.ring_diameter_m,
        ring_height_m=value.ring_height_m,
        ring_sides=value.ring_sides,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _flower_pot_parameters_from_domain(value: FlowerPotParameters) -> FlowerPotParametersPayload:
    return FlowerPotParametersPayload(
        frequency_hz=value.frequency_hz,
        top_length_m=value.top_length_m,
        bottom_length_m=value.bottom_length_m,
        top_radius_m=value.top_radius_m,
        bottom_radius_m=value.bottom_radius_m,
        base_height_m=value.base_height_m,
        choke_height_m=value.choke_height_m,
        construction_shortening_factor=value.construction_shortening_factor,
        electrical_length_scale=value.electrical_length_scale,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _scv_parameters_from_domain(value: ScvParameters) -> ScvParametersPayload:
    return ScvParametersPayload(
        kind=value.kind,
        frequency_hz=value.frequency_hz,
        horizontal_length_m=value.horizontal_length_m,
        vertical_height_m=value.vertical_height_m,
        base_height_m=value.base_height_m,
        feed_offset_m=value.feed_offset_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _biquad_parameters_from_domain(
    value: BiquadParameters,
) -> BiquadParametersPayload:
    return BiquadParametersPayload(
        frequency_hz=value.frequency_hz,
        loop_side_m=value.loop_side_m,
        reflector_spacing_m=value.reflector_spacing_m,
        kind=value.kind,
        base_height_m=value.base_height_m,
        reflector_enabled=value.reflector_enabled,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
    )


def _beverage_parameters_from_domain(
    value: BeverageParameters,
) -> BeverageParametersPayload:
    return BeverageParametersPayload(
        frequency_hz=value.frequency_hz,
        length_m=value.length_m,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        termination_enabled=value.termination_enabled,
        termination_resistance_ohm=value.termination_resistance_ohm,
        transformer_ratio=value.transformer_ratio,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _trap_yagi_parameters_from_domain(
    value: TrapYagiParameters,
) -> TrapYagiParametersPayload:
    return TrapYagiParametersPayload(
        frequency_hz=value.frequency_hz,
        high_band_frequency_hz=value.high_band_frequency_hz,
        driven_length_m=value.driven_length_m,
        reflector_spacing_m=value.reflector_spacing_m,
        trap_inset_m=value.trap_inset_m,
        trap_frequency_hz=value.trap_frequency_hz,
        trap_inductance_h=value.trap_inductance_h,
        element_count=value.element_count,
        director_spacing_m=value.director_spacing_m,
        reflector_scale=value.reflector_scale,
        director_scale=value.director_scale,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _trap_dipole_parameters_from_domain(
    value: TrapDipoleParameters,
) -> TrapDipoleParametersPayload:
    return TrapDipoleParametersPayload(
        frequency_hz=value.frequency_hz,
        high_band_frequency_hz=value.high_band_frequency_hz,
        inner_length_m=value.inner_length_m,
        outer_length_m=value.outer_length_m,
        trap_frequency_hz=value.trap_frequency_hz,
        trap_inductance_h=value.trap_inductance_h,
        height_m=value.height_m,
        orientation=value.orientation,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _t2fd_parameters_from_domain(value: T2FDParameters) -> T2FDParametersPayload:
    return T2FDParametersPayload(
        frequency_hz=value.frequency_hz,
        highest_frequency_hz=value.highest_frequency_hz,
        length_m=value.length_m,
        spacing_m=value.spacing_m,
        height_m=value.height_m,
        orientation=value.orientation,
        termination_resistance_ohm=value.termination_resistance_ohm,
        transformer_ratio=value.transformer_ratio,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _transmission_line_doublet_parameters_from_domain(
    value: TransmissionLineDoubletParameters,
) -> TransmissionLineDoubletParametersPayload:
    return TransmissionLineDoubletParametersPayload(
        frequency_hz=value.frequency_hz,
        preset=value.preset,
        dipole_total_length_m=value.dipole_total_length_m,
        height_m=value.height_m,
        feed_height_m=value.feed_height_m,
        azimuth_deg=value.azimuth_deg,
        line_impedance_ohm=value.line_impedance_ohm,
        line_length_m=value.line_length_m,
        line_velocity_factor=value.line_velocity_factor,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _zepp_parameters_from_domain(value: ZeppParameters) -> ZeppParametersPayload:
    return ZeppParametersPayload(
        frequency_hz=value.frequency_hz,
        radiator_length_m=value.radiator_length_m,
        matching_section_length_m=value.matching_section_length_m,
        spacing_m=value.spacing_m,
        base_height_m=value.base_height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _loaded_dipole_parameters_from_domain(
    value: LoadedDipoleParameters,
) -> LoadedDipoleParametersPayload:
    return LoadedDipoleParametersPayload(
        frequency_hz=value.frequency_hz,
        total_length_m=value.total_length_m,
        height_m=value.height_m,
        link_offset_m=value.link_offset_m,
        link_open=value.link_open,
        loading_coil_enabled=value.loading_coil_enabled,
        loading_coil_inductance_h=value.loading_coil_inductance_h,
        loading_coil_resistance_ohm=value.loading_coil_resistance_ohm,
        orientation=value.orientation,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _quad_beam_parameters_from_domain(
    value: QuadBeamParameters,
) -> QuadBeamParametersPayload:
    return QuadBeamParametersPayload(
        frequency_hz=value.frequency_hz,
        loop_side_m=value.loop_side_m,
        reflector_spacing_m=value.reflector_spacing_m,
        height_m=value.height_m,
        element_count=value.element_count,
        director_spacing_m=value.director_spacing_m,
        reflector_scale=value.reflector_scale,
        director_scale=value.director_scale,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
    )


def _quagi_parameters_from_domain(
    value: QuagiParameters,
) -> QuagiParametersPayload:
    return QuagiParametersPayload(
        frequency_hz=value.frequency_hz,
        reflector_side_m=value.reflector_side_m,
        driven_side_m=value.driven_side_m,
        driven_position_m=value.driven_position_m,
        directors=[
            QuagiDirectorPayload(position_m=director.position_m, length_m=director.length_m)
            for director in value.directors
        ],
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        polarization=value.polarization,
        loop_radius_m=value.loop_radius_m,
        director_radius_m=value.director_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _phased_beam_parameters_from_domain(
    value: PhasedBeamParameters,
) -> PhasedBeamParametersPayload:
    return PhasedBeamParametersPayload(
        variant=value.variant,
        frequency_hz=value.frequency_hz,
        forward_length_m=value.forward_length_m,
        rear_length_m=value.rear_length_m,
        spacing_m=value.spacing_m,
        wire_radius_m=value.wire_radius_m,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        polarization=value.polarization,
        phase_line_impedance_ohm=value.phase_line_impedance_ohm,
        phase_line_velocity_factor=value.phase_line_velocity_factor,
        phase_line_length_m=value.phase_line_length_m,
        ideal_source_amplitude_ratio=value.ideal_source_amplitude_ratio,
        ideal_source_phase_deg=value.ideal_source_phase_deg,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _terminated_loop_parameters_from_domain(
    value: TerminatedLoopParameters,
) -> TerminatedLoopParametersPayload:
    return TerminatedLoopParametersPayload(
        variant=value.variant,
        frequency_hz=value.frequency_hz,
        width_m=value.width_m,
        height_m=value.height_m,
        bottom_height_m=value.bottom_height_m,
        side_corner_height_m=value.side_corner_height_m,
        azimuth_deg=value.azimuth_deg,
        termination_resistance_ohm=value.termination_resistance_ohm,
        termination_reactance_ohm=value.termination_reactance_ohm,
        transformer_ratio=value.transformer_ratio,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _eggbeater_parameters_from_domain(
    value: EggbeaterParameters,
) -> EggbeaterParametersPayload:
    return EggbeaterParametersPayload(
        variant=value.variant,
        frequency_hz=value.frequency_hz,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        loop_circumference_m=value.loop_circumference_m,
        reflector_enabled=value.reflector_enabled,
        reflector_radial_count=value.reflector_radial_count,
        reflector_radial_length_m=value.reflector_radial_length_m,
        reflector_spacing_m=value.reflector_spacing_m,
        reflector_wire_radius_m=value.reflector_wire_radius_m,
        reflector_azimuth_deg=value.reflector_azimuth_deg,
        dipole_length_m=value.dipole_length_m,
        phase_line_impedance_ohm=value.phase_line_impedance_ohm,
        phase_line_velocity_factor=value.phase_line_velocity_factor,
        phase_line_electrical_length_deg=value.phase_line_electrical_length_deg,
        crossing_separation_m=value.crossing_separation_m,
        ideal_source_amplitude_ratio=value.ideal_source_amplitude_ratio,
        ideal_source_phase_deg=value.ideal_source_phase_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _trapped_vertical_parameters_from_domain(
    value: TrappedVerticalParameters,
) -> TrappedVerticalParametersPayload:
    return TrappedVerticalParametersPayload(
        band_frequencies_hz=list(value.band_frequencies_hz),
        radiator_height_m=value.radiator_height_m,
        base_height_m=value.base_height_m,
        traps=[
            TrappedVerticalTrapPayload(
                position_m=trap.position_m,
                inductance_h=trap.inductance_h,
                capacitance_f=trap.capacitance_f,
                resistance_ohm=trap.resistance_ohm,
            )
            for trap in value.traps
        ],
        radial_groups=[
            TrappedVerticalRadialGroupPayload(
                count=group.count,
                length_m=group.length_m,
                angle_deg=group.angle_deg,
                droop_deg=group.droop_deg,
                band_frequency_hz=group.band_frequency_hz,
            )
            for group in value.radial_groups
        ],
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
        top_hat_enabled=value.top_hat_enabled,
        top_hat_radius_m=value.top_hat_radius_m,
        top_hat_wire_count=value.top_hat_wire_count,
        loading_coil_enabled=value.loading_coil_enabled,
        loading_coil_offset_m=value.loading_coil_offset_m,
        loading_coil_inductance_h=value.loading_coil_inductance_h,
        loading_coil_resistance_ohm=value.loading_coil_resistance_ohm,
    )


def _hexbeam_parameters_from_domain(
    value: HexbeamParameters,
) -> HexbeamParametersPayload:
    return HexbeamParametersPayload(
        frequency_hz=value.frequency_hz,
        driver_half_length_m=value.driver_half_length_m,
        reflector_half_length_m=value.reflector_half_length_m,
        turning_radius_m=value.turning_radius_m,
        tip_gap_m=value.tip_gap_m,
        height_m=value.height_m,
        feed_gap_m=value.feed_gap_m,
        element_separation_m=value.element_separation_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
        bands=[
            HexbeamBandPayload(
                label=band.label,
                frequency_hz=band.frequency_hz,
                driver_half_length_m=band.driver_half_length_m,
                reflector_half_length_m=band.reflector_half_length_m,
                tip_gap_m=band.tip_gap_m,
                feed_gap_m=band.feed_gap_m,
                vertical_offset_m=band.vertical_offset_m,
            )
            for band in value.bands
        ],
    )


def _discone_parameters_from_domain(
    value: DisconeParameters,
) -> DisconeParametersPayload:
    return DisconeParametersPayload(
        frequency_hz=value.frequency_hz,
        cone_height_m=value.cone_height_m,
        cone_radius_m=value.cone_radius_m,
        disc_radius_m=value.disc_radius_m,
        base_height_m=value.base_height_m,
        disc_gap_m=value.disc_gap_m,
        wire_count=value.wire_count,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _phased_vertical_parameters_from_domain(
    value: PhasedVerticalParameters,
) -> PhasedVerticalParametersPayload:
    return PhasedVerticalParametersPayload(
        frequency_hz=value.frequency_hz,
        height_m=value.height_m,
        spacing_m=value.spacing_m,
        element_count=value.element_count,
        base_height_m=value.base_height_m,
        phase_step_deg=value.phase_step_deg,
        amplitude_taper=value.amplitude_taper,
        radial_count=value.radial_count,
        radial_length_m=value.radial_length_m,
        radial_angle_deg=value.radial_angle_deg,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _j_pole_parameters_from_domain(value: JPoleParameters) -> JPoleParametersPayload:
    return JPoleParametersPayload(
        frequency_hz=value.frequency_hz,
        radiator_height_m=value.radiator_height_m,
        stub_length_m=value.stub_length_m,
        spacing_m=value.spacing_m,
        feed_offset_m=value.feed_offset_m,
        gap_m=value.gap_m,
        base_height_m=value.base_height_m,
        folded=value.folded,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _endfed_parameters_from_domain(value: EndFedParameters) -> EndFedParametersPayload:
    return EndFedParametersPayload(
        frequency_hz=value.frequency_hz,
        length_m=value.length_m,
        feed_section_length_m=value.feed_section_length_m,
        installation_return_length_m=value.installation_return_length_m,
        return_path=value.return_path,
        common_mode_choke=(
            CommonModeChokePayload(
                enabled=value.common_mode_choke.enabled,
                measurement_frequency_hz=(value.common_mode_choke.measurement_frequency_hz),
                resistance_ohm=value.common_mode_choke.resistance_ohm,
                reactance_ohm=value.common_mode_choke.reactance_ohm,
                source=value.common_mode_choke.source,
            )
            if value.common_mode_choke is not None
            else None
        ),
        bend_enabled=value.bend_enabled,
        bend_vertical_length_m=value.bend_vertical_length_m,
        feed_height_m=value.feed_height_m,
        end_height_m=value.end_height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
        transformer_model=value.transformer_model,
        transformer_loss_model=value.transformer_loss_model,
        design_matching_network=(
            _matching_network_from_domain(value.design_matching_network)
            if value.design_matching_network is not None
            else None
        ),
        matching_capacitance_f=value.matching_capacitance_f,
        transformer_leakage_inductance_h=value.transformer_leakage_inductance_h,
        counterpoise_length_m=value.counterpoise_length_m,
        counterpoise_height_m=value.counterpoise_height_m,
        counterpoise_azimuth_deg=value.counterpoise_azimuth_deg,
        loading_coil_enabled=value.loading_coil_enabled,
        loading_coil_offset_m=value.loading_coil_offset_m,
        loading_coil_inductance_h=value.loading_coil_inductance_h,
        loading_coil_resistance_ohm=value.loading_coil_resistance_ohm,
        preset=value.preset,
    )


def _fan_dipole_parameters_from_domain(
    value: FanDipoleParameters,
) -> FanDipoleParametersPayload:
    return FanDipoleParametersPayload(
        frequency_hz=value.frequency_hz,
        elements=[
            FanElementPayload(
                length_m=element.length_m,
                included_angle_deg=element.included_angle_deg,
            )
            for element in value.elements
        ],
        apex_height_m=value.apex_height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _moxon_parameters_from_domain(value: MoxonParameters) -> MoxonParametersPayload:
    return MoxonParametersPayload(
        frequency_hz=value.frequency_hz,
        width_m=value.width_m,
        depth_m=value.depth_m,
        reflector_tip_m=value.reflector_tip_m,
        driven_tip_m=value.driven_tip_m,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        polarization=value.polarization,
        wire_radius_m=value.wire_radius_m,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
    )


def _yagi_parameters_from_domain(value: YagiParameters) -> YagiParametersPayload:
    return YagiParametersPayload(
        frequency_hz=value.frequency_hz,
        elements=[
            YagiElementPayload(
                position_m=element.position_m,
                length_m=element.length_m,
                radius_m=element.radius_m,
            )
            for element in value.elements
        ],
        height_m=value.height_m,
        taper_tip_length_m=value.taper_tip_length_m,
        taper_tip_radius_m=value.taper_tip_radius_m,
        driven_index=value.driven_index,
        driven_folded=value.driven_folded,
        driven_fold_spacing_m=value.driven_fold_spacing_m,
        match_type=value.match_type,
        match_length_m=value.match_length_m,
        match_spacing_m=value.match_spacing_m,
        match_rod_diameter_m=value.match_rod_diameter_m,
        match_capacitance_f=value.match_capacitance_f,
        azimuth_deg=value.azimuth_deg,
        polarization=value.polarization,
        material=_material_from_domain(value.material),
        ground=_ground_from_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
        mast_diameter_m=value.mast_diameter_m,
        mast_offset_m=value.mast_offset_m,
        guy_count=value.guy_count,
        guy_anchor_radius_m=value.guy_anchor_radius_m,
        guy_diameter_m=value.guy_diameter_m,
    )


def _stacked_yagi_parameters_from_domain(
    value: StackedYagiParameters,
) -> StackedYagiParametersPayload:
    return StackedYagiParametersPayload(
        yagi=_yagi_parameters_from_domain(value.yagi),
        count=value.count,
        spacing_m=value.spacing_m,
        phase_step_deg=value.phase_step_deg,
        amplitude_ratio=value.amplitude_ratio,
        max_top_height_m=value.max_top_height_m,
        feed=StackedYagiFeedPayload(
            mode=value.feed.mode,
            reference_length_m=value.feed.reference_length_m,
            line_increment_m=value.feed.line_increment_m,
            velocity_factor=value.feed.velocity_factor,
            characteristic_impedance_ohm=value.feed.characteristic_impedance_ohm,
            splitter_loss_db=value.feed.splitter_loss_db,
            line_loss_db_per_100m=value.feed.line_loss_db_per_100m,
            splitter_design_frequency_hz=value.feed.splitter_design_frequency_hz,
            level_matching_networks=[
                _matching_network_from_domain(network) if network is not None else None
                for network in value.feed.level_matching_networks
            ],
            level_transformer_ratios=list(value.feed.level_transformer_ratios),
            branch_impedance_tolerance_pct=value.feed.branch_impedance_tolerance_pct,
            isolation_resistor_tolerance_pct=value.feed.isolation_resistor_tolerance_pct,
            branch_loss_db_per_100m=value.feed.branch_loss_db_per_100m,
            isolation_resistor_inductance_h=value.feed.isolation_resistor_inductance_h,
            isolation_resistor_capacitance_f=value.feed.isolation_resistor_capacitance_f,
        ),
    )


def _dual_polarization_feed_from_domain(
    value: DualPolarizationFeed,
) -> DualPolarizationFeedPayload:
    return DualPolarizationFeedPayload(
        mode=value.mode,
        design_frequency_hz=value.design_frequency_hz,
        characteristic_impedance_ohm=value.characteristic_impedance_ohm,
        branch_loss_db_per_100m=value.branch_loss_db_per_100m,
        branch_velocity_factor=value.branch_velocity_factor,
        branch_length_tolerance_pct=value.branch_length_tolerance_pct,
        branch_impedance_tolerance_pct=value.branch_impedance_tolerance_pct,
        feed_line_lengths_m=list(value.feed_line_lengths_m),
        feed_line_velocity_factor=value.feed_line_velocity_factor,
        feed_line_loss_db_per_100m=value.feed_line_loss_db_per_100m,
        level_matching_networks=[
            _matching_network_from_domain(network) if network is not None else None
            for network in value.level_matching_networks
        ],
        level_transformer_ratios=list(value.level_transformer_ratios),
        isolated_load_ohm=value.isolated_load_ohm,
    )


def _dual_polarization_yagi_parameters_from_domain(
    value: DualPolarizationYagiParameters,
) -> DualPolarizationYagiParametersPayload:
    return DualPolarizationYagiParametersPayload(
        yagi=_yagi_parameters_from_domain(value.yagi),
        spacing_m=value.spacing_m,
        mode=value.mode,
        custom_amplitude=value.custom_amplitude,
        custom_phase_deg=value.custom_phase_deg,
        feed=_dual_polarization_feed_from_domain(value.feed),
    )


def _custom_parameters_from_domain(
    value: CustomAntennaParameters,
) -> CustomParametersPayload:
    return CustomParametersPayload(
        frequency_hz=value.frequency_hz,
        wires=[_wire_from_domain(wire) for wire in value.wires],
        feed=_feed_from_domain(value.feed),
        ground=_ground_from_domain(value.ground),
        loads=[_load_from_domain(load) for load in value.loads],
        transmission_lines=[
            _transmission_line_from_domain(line) for line in value.transmission_lines
        ],
        generator_id=value.generator_id,
        generator_name=value.generator_name,
        feed_transformer_ratio=value.feed_transformer_ratio,
    )


def _frequency_plan_from_domain(value: FrequencyPlan) -> FrequencyPlanPayload:
    return FrequencyPlanPayload(
        start_hz=value.start_hz,
        stop_hz=value.stop_hz,
        count=value.count,
    )


def _segmentation_from_domain(
    value: SegmentationPolicy,
) -> SegmentationPolicyPayload:
    return SegmentationPolicyPayload(
        segments_per_wire=value.segments_per_wire,
        target_segment_length_wavelengths=value.target_segment_length_wavelengths,
        min_segments_per_wire=value.min_segments_per_wire,
        max_segments_per_wire=value.max_segments_per_wire,
        wire_segments=[
            WireSegmentsPayload(wire_id=wire_id, segments=segments)
            for wire_id, segments in value.wire_segments
        ],
    )


def _feed_line_from_domain(value: FeedLine) -> FeedLinePayload:
    return FeedLinePayload(
        characteristic_impedance_ohm=value.characteristic_impedance_ohm,
        length_m=value.length_m,
        velocity_factor=value.velocity_factor,
        matched_loss_db_per_100m=value.matched_loss_db_per_100m,
        attenuation_points=[
            LossPointPayload(frequency_hz=point.frequency_hz, loss_db=point.loss_db)
            for point in value.attenuation_points
        ],
        attenuation_source=value.attenuation_source,
    )


def _balun_loss_from_domain(value: BalunLoss) -> BalunLossPayload:
    return BalunLossPayload(
        enabled=value.enabled,
        reference_frequency_hz=value.reference_frequency_hz,
        reference_loss_db=value.reference_loss_db,
        exponent=value.exponent,
        points=[
            LossPointPayload(frequency_hz=point.frequency_hz, loss_db=point.loss_db)
            for point in value.points
        ],
        source=value.source,
    )


def _matching_network_design_from_domain(
    value: MatchingNetworkDesign,
) -> MatchingNetworkDesignPayload:
    return MatchingNetworkDesignPayload(
        frequency_hz=value.frequency_hz,
        load_resistance_ohm=value.load_resistance_ohm,
        load_reactance_ohm=value.load_reactance_ohm,
        source_impedance_ohm=value.source_impedance_ohm,
        origin=value.origin,
    )


def _matching_network_design_to_domain(
    value: MatchingNetworkDesignPayload,
) -> MatchingNetworkDesign:
    return MatchingNetworkDesign(
        frequency_hz=value.frequency_hz,
        load_resistance_ohm=value.load_resistance_ohm,
        load_reactance_ohm=value.load_reactance_ohm,
        source_impedance_ohm=value.source_impedance_ohm,
        origin=value.origin,
    )


def _matching_network_from_domain(value: MatchingNetwork) -> LNetworkPayload:
    if isinstance(value, PiNetwork):
        return LNetworkPayload(
            topology="pi",
            input_shunt_inductance_h=value.input_shunt_inductance_h,
            input_shunt_capacitance_f=value.input_shunt_capacitance_f,
            series_inductance_h=value.series_inductance_h,
            series_capacitance_f=value.series_capacitance_f,
            output_shunt_inductance_h=value.output_shunt_inductance_h,
            output_shunt_capacitance_f=value.output_shunt_capacitance_f,
            q_factor=value.q_factor,
        )
    if isinstance(value, TNetwork):
        return LNetworkPayload(
            topology="t",
            input_series_inductance_h=value.input_series_inductance_h,
            input_series_capacitance_f=value.input_series_capacitance_f,
            shunt_inductance_h=value.shunt_inductance_h,
            shunt_capacitance_f=value.shunt_capacitance_f,
            output_series_inductance_h=value.output_series_inductance_h,
            output_series_capacitance_f=value.output_series_capacitance_f,
            q_factor=value.q_factor,
        )
    if isinstance(value, TransformerNetwork):
        raise TypeError("the measured transformer network is design-level, not a project network")
    return LNetworkPayload(
        topology="l",
        series_inductance_h=value.series_inductance_h,
        series_capacitance_f=value.series_capacitance_f,
        shunt_inductance_h=value.shunt_inductance_h,
        shunt_capacitance_f=value.shunt_capacitance_f,
        shunt_at_input=value.shunt_at_input,
        q_factor=value.q_factor,
    )


def _far_field_from_domain(value: FarFieldRequest) -> FarFieldRequestPayload:
    return FarFieldRequestPayload(
        enabled=value.enabled,
        theta_start_deg=value.theta_start_deg,
        theta_stop_deg=value.theta_stop_deg,
        theta_count=value.theta_count,
        phi_start_deg=value.phi_start_deg,
        phi_stop_deg=value.phi_stop_deg,
        phi_count=value.phi_count,
    )


def _simulation_spec_from_domain(value: SimulationSpec) -> SimulationSpecPayload:
    return SimulationSpecPayload(
        frequency_plan=_frequency_plan_from_domain(value.frequency_plan),
        segmentation=_segmentation_from_domain(value.segmentation),
        reference_impedance_ohm=value.reference_impedance_ohm,
        extended_thin_wire_kernel=value.extended_thin_wire_kernel,
        include_conductor_losses=value.include_conductor_losses,
        far_field=_far_field_from_domain(value.far_field),
        pattern_frequencies_hz=list(value.pattern_frequencies_hz),
        feed_line=(_feed_line_from_domain(value.feed_line) if value.feed_line else None),
        matching_network=(
            _matching_network_from_domain(value.matching_network)
            if value.matching_network
            else None
        ),
        matching_network_position=value.matching_network_position,
        balun_loss=_balun_loss_from_domain(value.balun_loss) if value.balun_loss else None,
        transformer_loss=(
            _balun_loss_from_domain(value.transformer_loss) if value.transformer_loss else None
        ),
        feed_transformer_ratio=value.feed_transformer_ratio,
        feed_network_loss_db=value.feed_network_loss_db,
        feed_network_line_loss_db_per_100m=value.feed_network_line_loss_db_per_100m,
        co_simulate_feed_network=value.co_simulate_feed_network,
        feed_network=(
            FeedNetworkSpecPayload(
                kind=value.feed_network.kind,
                design_frequency_hz=value.feed_network.design_frequency_hz,
                port_count=value.feed_network.port_count,
                feed_line_lengths_m=list(value.feed_network.feed_line_lengths_m),
                feed_line_impedance_ohm=value.feed_network.feed_line_impedance_ohm,
                velocity_factor=value.feed_network.velocity_factor,
                splitter_excess_loss_db=value.feed_network.splitter_excess_loss_db,
                line_loss_db_per_100m=value.feed_network.line_loss_db_per_100m,
                level_matching_networks=[
                    _matching_network_from_domain(network) if network is not None else None
                    for network in value.feed_network.level_matching_networks
                ],
                level_transformer_ratios=list(value.feed_network.level_transformer_ratios),
                branch_impedance_tolerance_pct=(value.feed_network.branch_impedance_tolerance_pct),
                isolation_resistor_tolerance_pct=(
                    value.feed_network.isolation_resistor_tolerance_pct
                ),
                branch_loss_db_per_100m=value.feed_network.branch_loss_db_per_100m,
                isolation_resistor_inductance_h=(
                    value.feed_network.isolation_resistor_inductance_h
                ),
                isolation_resistor_capacitance_f=(
                    value.feed_network.isolation_resistor_capacitance_f
                ),
                branch_velocity_factor=value.feed_network.branch_velocity_factor,
                isolated_load_ohm=value.feed_network.isolated_load_ohm,
            )
            if value.feed_network is not None
            else None
        ),
        site_ground=(_site_ground_from_domain(value.site_ground) if value.site_ground else None),
        timeout_s=value.timeout_s,
    )


def _solver_from_domain(value: SolverMetadata) -> SolverMetadataPayload:
    return SolverMetadataPayload(
        name=value.name,
        version=value.version,
        executable=value.executable,
        basis=value.basis,
        engine=value.engine,
        experimental=value.experimental,
    )


def _diagnostic_from_domain(value: Diagnostic) -> DiagnosticPayload:
    return DiagnosticPayload(
        code=value.code,
        severity=value.severity,
        message=value.message,
        field=value.field,
    )


def _power_budget_from_domain(value: PowerBudget) -> PowerBudgetPayload:
    return PowerBudgetPayload(
        input_w=value.input_w,
        radiated_w=value.radiated_w,
        structure_loss_w=value.structure_loss_w,
        network_loss_w=value.network_loss_w,
        efficiency_percent=value.efficiency_percent,
    )


def _current_from_domain(value: CurrentSample) -> CurrentSamplePayload:
    return CurrentSamplePayload(
        segment=value.segment,
        tag=value.tag,
        x_m=value.x_m,
        y_m=value.y_m,
        z_m=value.z_m,
        length_m=value.length_m,
        current_real_a=value.current_a.real,
        current_imag_a=value.current_a.imag,
        magnitude_a=value.magnitude_a,
        phase_deg=value.phase_deg,
    )


def _far_field_point_from_domain(value: FarFieldPoint) -> FarFieldPointPayload:
    return FarFieldPointPayload(
        theta_deg=value.theta_deg,
        phi_deg=value.phi_deg,
        gain_vertical_db=value.gain_vertical_db,
        gain_horizontal_db=value.gain_horizontal_db,
        gain_total_db=value.gain_total_db,
        axial_ratio=value.axial_ratio,
        tilt_deg=value.tilt_deg,
        polarization=value.polarization,
        e_theta_magnitude_v_per_m=value.e_theta_magnitude_v_per_m,
        e_theta_phase_deg=value.e_theta_phase_deg,
        e_phi_magnitude_v_per_m=value.e_phi_magnitude_v_per_m,
        e_phi_phase_deg=value.e_phi_phase_deg,
    )


def _source_result_from_domain(value: SourceResult) -> SourceResultPayload:
    return SourceResultPayload(
        wire_id=value.wire_id,
        offset_m=value.offset_m,
        tag=value.tag,
        segment=value.segment,
        amplitude=value.amplitude,
        phase_deg=value.phase_deg,
        voltage_real_v=value.voltage_v.real,
        voltage_imag_v=value.voltage_v.imag,
        current_real_a=value.current_a.real,
        current_imag_a=value.current_a.imag,
        impedance_real_ohm=value.impedance_ohm.real,
        impedance_imag_ohm=value.impedance_ohm.imag,
        power_w=value.power_w,
    )


def _source_result_to_domain(value: SourceResultPayload) -> SourceResult:
    return SourceResult(
        wire_id=value.wire_id,
        offset_m=value.offset_m,
        tag=value.tag,
        segment=value.segment,
        amplitude=value.amplitude,
        phase_deg=value.phase_deg,
        voltage_v=complex(value.voltage_real_v, value.voltage_imag_v),
        current_a=complex(value.current_real_a, value.current_imag_a),
        impedance_ohm=complex(value.impedance_real_ohm, value.impedance_imag_ohm),
        power_w=value.power_w,
    )


def _frequency_result_from_domain(value: FrequencyResult) -> FrequencyResultPayload:
    return FrequencyResultPayload(
        frequency_hz=value.frequency_hz,
        feed_tag=value.feed_tag,
        feed_segment=value.feed_segment,
        impedance_real_ohm=value.impedance_ohm.real,
        impedance_imag_ohm=value.impedance_ohm.imag,
        swr=None if math.isinf(value.swr) else value.swr,
        input_power_w=value.input_power_w,
        currents=[_current_from_domain(current) for current in value.currents],
        far_field=[_far_field_point_from_domain(point) for point in value.far_field],
        source_results=[_source_result_from_domain(source) for source in value.source_results],
        power_budget=(
            _power_budget_from_domain(value.power_budget)
            if value.power_budget is not None
            else None
        ),
        directivity_db=value.directivity_db,
        realized_gain_db=value.realized_gain_db,
        mismatch_loss_db=value.mismatch_loss_db,
        feed_line_loss_db=value.feed_line_loss_db,
        network_loss_db=value.network_loss_db,
        branch_loss_db=value.branch_loss_db,
        isolation_db=value.isolation_db,
        balun_loss_db=value.balun_loss_db,
        transformer_loss_db=value.transformer_loss_db,
    )


def _simulation_result_from_domain(value: SimulationResult) -> SimulationResultPayload:
    return SimulationResultPayload(
        status=value.status,
        spec=_simulation_spec_from_domain(value.spec),
        model_fingerprint=value.model_fingerprint,
        solver=_solver_from_domain(value.solver),
        frequencies=[_frequency_result_from_domain(f) for f in value.frequencies],
        diagnostics=[_diagnostic_from_domain(diagnostic) for diagnostic in value.diagnostics],
        raw_input=value.raw_input,
        raw_output=value.raw_output,
        stderr=value.stderr,
        duration_s=value.duration_s,
        started_at=value.started_at,
        finished_at=value.finished_at,
    )


def _measurement_from_domain(value: Measurement) -> MeasurementPayload:
    return MeasurementPayload(
        id=value.id,
        name=value.name,
        created_at=value.created_at,
        reference_impedance_ohm=value.reference_impedance_ohm,
        points=[
            MeasurementPointPayload(
                frequency_hz=point.frequency_hz,
                impedance_real_ohm=point.impedance_ohm.real,
                impedance_imag_ohm=point.impedance_ohm.imag,
            )
            for point in value.points
        ],
        source=value.source,
        calibration=value.calibration,
        reference_plane=value.reference_plane,
        feed_line=value.feed_line,
        notes=value.notes,
        session_id=value.session_id,
    )


def _measurement_session_from_domain(value: MeasurementSession) -> MeasurementSessionPayload:
    return MeasurementSessionPayload(
        id=value.id,
        name=value.name,
        created_at=value.created_at,
        design_id=value.design_id,
        location=value.location,
        conditions=value.conditions,
        notes=value.notes,
    )


def _journal_snapshot_from_domain(
    value: JournalDesignSnapshot,
) -> JournalDesignSnapshotPayload:
    return JournalDesignSnapshotPayload(
        design_id=value.design_id,
        design_name=value.design_name,
        antenna_type=value.antenna_type,
        frequency_hz=value.frequency_hz,
        rows=[(label, row_value) for label, row_value in value.rows],
    )


def _journal_entry_from_domain(value: JournalEntry) -> JournalEntryPayload:
    return JournalEntryPayload(
        id=value.id,
        created_at=value.created_at,
        title=value.title,
        kind=value.kind,
        body=value.body,
        design_id=value.design_id,
        snapshot=(
            _journal_snapshot_from_domain(value.snapshot) if value.snapshot is not None else None
        ),
        image_references=list(value.image_references),
    )


def _simulation_run_from_domain(value: SimulationRun) -> SimulationRunPayload:
    return SimulationRunPayload(
        id=value.id,
        design_id=value.design_id,
        created_at=value.created_at,
        result=_simulation_result_from_domain(value.result),
        band_id=value.band_id,
        batch_id=value.batch_id,
    )


def _provenance_from_domain(value: DesignProvenance) -> DesignProvenancePayload:
    return DesignProvenancePayload(
        method_id=value.method_id,
        confidence=value.confidence,
        assumptions=list(value.assumptions),
        warnings=list(value.warnings),
        tolerance_m=value.tolerance_m,
        source_ids=list(value.source_ids),
    )


def _provenance_to_domain(value: DesignProvenancePayload) -> DesignProvenance:
    return DesignProvenance(
        method_id=value.method_id,
        confidence=value.confidence,
        assumptions=tuple(value.assumptions),
        warnings=tuple(value.warnings),
        tolerance_m=value.tolerance_m,
        source_ids=tuple(value.source_ids),
    )


def _optimization_summary_from_domain(
    value: OptimizationSummary,
) -> OptimizationSummaryPayload:
    return OptimizationSummaryPayload(
        method=value.method,
        version=value.version,
        mode=value.mode.value,
        objective=value.objective,
        status=value.status,
        budget_profile=value.budget_profile,
        evaluations=value.evaluations,
        seed=value.seed,
        best_values=dict(value.best_values),
        best_metrics=dict(value.best_metrics),
        band_edges_hz=list(value.band_edges_hz),
        tolerance=value.tolerance,
        weights=dict(value.weights),
        constraints=list(value.constraints),
        recommendations=[
            OptimizationRecommendationPayload(
                key=recommendation.key,
                severity=recommendation.severity.value,
                variables=list(recommendation.variables),
            )
            for recommendation in value.recommendations
        ],
        completed_at=value.completed_at,
    )


def _optimization_summary_to_domain(
    value: OptimizationSummaryPayload,
) -> OptimizationSummary:
    return OptimizationSummary(
        mode=OptimizationMode(value.mode),
        objective=value.objective,
        status=value.status,
        budget_profile=value.budget_profile,
        evaluations=value.evaluations,
        seed=value.seed,
        best_values=dict(value.best_values),
        best_metrics=dict(value.best_metrics),
        completed_at=value.completed_at,
        method=value.method,
        version=value.version,
        band_edges_hz=tuple(value.band_edges_hz),
        tolerance=value.tolerance,
        weights=dict(value.weights),
        constraints=tuple(value.constraints),
        recommendations=tuple(
            OptimizationRecommendation(
                key=recommendation.key,
                severity=RecommendationSeverity(recommendation.severity),
                variables=tuple(recommendation.variables),
            )
            for recommendation in value.recommendations
        ),
    )


def _band_plan_from_domain(value: BandPlan) -> BandPlanPayload:
    return BandPlanPayload(
        selections=[
            BandSelectionPayload(band_id=selection.band.name, points=selection.points)
            for selection in value.selections
        ]
    )


def _design_from_domain(value: DesignVariant) -> DesignPayload:
    return DesignPayload(
        id=value.id,
        name=value.name,
        antenna_type=value.antenna_type,
        parameters=_parameters_from_domain(value.parameters),
        antenna=_antenna_from_domain(value.antenna),
        provenance=(
            _provenance_from_domain(value.provenance) if value.provenance is not None else None
        ),
        band_plan=(
            _band_plan_from_domain(value.band_plan) if value.band_plan is not None else None
        ),
        optimization_summary=(
            _optimization_summary_from_domain(value.optimization_summary)
            if value.optimization_summary is not None
            else None
        ),
    )


def _construction_record_from_domain(
    value: ConstructionRecord,
) -> ConstructionRecordPayload:
    return ConstructionRecordPayload(
        as_built_notes=value.as_built_notes,
        dimensions=[
            AsBuiltDimensionPayload(
                id=dimension.id,
                label=dimension.label,
                design_value_m=dimension.design_value_m,
                actual_value_m=dimension.actual_value_m,
                notes=dimension.notes,
            )
            for dimension in value.dimensions
        ],
        checklist=[
            ConstructionChecklistItemPayload(key=item.key, checked=item.checked)
            for item in value.checklist
        ],
    )


def _bom_costs_from_domain(value: BomCostRecord) -> BomCostPayload:
    return BomCostPayload(
        currency=value.currency,
        lines=[BomCostLinePayload(key=line.key, unit_cost=line.unit_cost) for line in value.lines],
    )


def _project_from_domain(
    value: Project,
    *,
    include_runs: bool = True,
) -> ProjectPayload:
    return ProjectPayload(
        id=value.id,
        name=value.name,
        description=value.description,
        created_at=value.created_at,
        updated_at=value.updated_at,
        designs=[_design_from_domain(design) for design in value.designs],
        simulation_runs=(
            [_simulation_run_from_domain(run) for run in value.simulation_runs]
            if include_runs
            else []
        ),
        measurements=[_measurement_from_domain(measurement) for measurement in value.measurements],
        measurement_sessions=[
            _measurement_session_from_domain(session) for session in value.measurement_sessions
        ],
        journal_entries=[_journal_entry_from_domain(entry) for entry in value.journal_entries],
        feed_line=(_feed_line_from_domain(value.feed_line) if value.feed_line else None),
        matching_network=(
            _matching_network_from_domain(value.matching_network)
            if value.matching_network
            else None
        ),
        matching_network_position=value.matching_network_position,
        matching_network_design=(
            _matching_network_design_from_domain(value.matching_network_design)
            if value.matching_network_design
            else None
        ),
        balun_loss=_balun_loss_from_domain(value.balun_loss) if value.balun_loss else None,
        current_balun=value.current_balun,
        installation_profiles=[
            _installation_profile_from_domain(profile) for profile in value.installation_profiles
        ],
        active_installation_profile_id=value.active_installation_profile_id,
        site_ground=(_site_ground_from_domain(value.site_ground) if value.site_ground else None),
        construction_record=(
            _construction_record_from_domain(value.construction_record)
            if value.construction_record is not None
            else None
        ),
        bom_costs=(_bom_costs_from_domain(value.bom_costs) if value.bom_costs else None),
    )


def project_payload_from_project(
    project: Project,
    *,
    include_runs: bool = True,
) -> ProjectPayload:
    """Convert a domain project to its payload without forcing every run at once."""

    return _project_from_domain(project, include_runs=include_runs)


def simulation_run_payload_from_run(run: SimulationRun) -> SimulationRunPayload:
    """Convert one domain run to its container payload."""

    return _simulation_run_from_domain(run)


def document_from_project(project: Project) -> ProjectDocument:
    return ProjectDocument(
        format=PROJECT_FORMAT,
        schema_version=SCHEMA_VERSION,
        project=_project_from_domain(project),
    )


# Payload -> domain ---------------------------------------------------------


def _material_to_domain(value: MaterialPayload) -> ConductorMaterial:
    return ConductorMaterial(
        name=value.name,
        conductivity_s_per_m=value.conductivity_s_per_m,
        relative_permeability=value.relative_permeability,
    )


def _point_to_domain(value: PointPayload) -> Point3D:
    return Point3D(x_m=value.x_m, y_m=value.y_m, z_m=value.z_m)


def _wire_to_domain(value: WirePayload) -> Wire:
    return Wire(
        id=value.id,
        start=_point_to_domain(value.start),
        end=_point_to_domain(value.end),
        radius_m=value.radius_m,
        material=_material_to_domain(value.material),
    )


def _feed_to_domain(value: FeedPayload) -> FeedPoint:
    return FeedPoint(wire_id=value.wire_id, offset_m=value.offset_m)


def _ground_to_domain(value: GroundPayload) -> GroundModel:
    return GroundModel(
        kind=value.kind,
        relative_permittivity=value.relative_permittivity,
        conductivity_s_per_m=value.conductivity_s_per_m,
    )


def _environment_to_domain(value: EnvironmentPayload) -> Environment:
    return Environment(ground=_ground_to_domain(value.ground))


def _installation_profile_to_domain(
    value: InstallationProfilePayload,
) -> InstallationProfile:
    return InstallationProfile(
        id=value.id,
        name=value.name,
        available_height_m=value.available_height_m,
        available_width_m=value.available_width_m,
        orientation_deg=value.orientation_deg,
        ground=_ground_to_domain(value.ground) if value.ground is not None else None,
        support=value.support,
        notes=value.notes,
        image_reference=value.image_reference,
    )


def _load_to_domain(value: LoadPayload) -> SeriesLoad | ParallelLoad:
    load_class = ParallelLoad if value.kind is LoadKind.PARALLEL else SeriesLoad
    return load_class(
        id=value.id,
        wire_id=value.wire_id,
        offset_m=value.offset_m,
        resistance_ohm=value.resistance_ohm,
        inductance_h=value.inductance_h,
        capacitance_f=value.capacitance_f,
    )


def _antenna_to_domain(value: AntennaPayload) -> AntennaModel:
    return AntennaModel(
        name=value.name,
        design_frequency_hz=value.design_frequency_hz,
        wires=tuple(_wire_to_domain(wire) for wire in value.wires),
        feed=_feed_to_domain(value.feed),
        environment=_environment_to_domain(value.environment),
        loads=tuple(_load_to_domain(load) for load in value.loads),
        transmission_lines=tuple(
            _transmission_line_to_domain(line) for line in value.transmission_lines
        ),
        sources=tuple(
            Source(
                wire_id=source.wire_id,
                offset_m=source.offset_m,
                amplitude=source.amplitude,
                phase_deg=source.phase_deg,
            )
            for source in value.sources
        ),
    )


def _dipole_parameters_to_domain(value: DipoleParametersPayload) -> DipoleParameters:
    return DipoleParameters(
        frequency_hz=value.frequency_hz,
        total_length_m=value.total_length_m,
        height_m=value.height_m,
        orientation=value.orientation,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        sag_m=value.sag_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _folded_parameters_to_domain(
    value: FoldedDipoleParametersPayload,
) -> FoldedDipoleParameters:
    return FoldedDipoleParameters(
        frequency_hz=value.frequency_hz,
        total_length_m=value.total_length_m,
        height_m=value.height_m,
        spacing_m=value.spacing_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
        orientation=value.orientation,
    )


def _cobweb_parameters_to_domain(
    value: CobwebParametersPayload,
) -> CobwebParameters:
    return CobwebParameters(
        bands=tuple(
            CobwebBand(
                name=band.name,
                frequency_hz=band.frequency_hz,
                half_length_m=band.half_length_m,
                center_to_corner_m=band.center_to_corner_m,
            )
            for band in value.bands
        ),
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
        electrical_length_scale=value.electrical_length_scale,
        feed_offset_m=value.feed_offset_m,
        feed_harness_spread_m=value.feed_harness_spread_m,
        minimum_tip_gap_m=value.minimum_tip_gap_m,
    )


def _log_periodic_parameters_to_domain(
    value: LogPeriodicParametersPayload,
) -> LogPeriodicParameters:
    return LogPeriodicParameters(
        frequency_low_hz=value.frequency_low_hz,
        frequency_high_hz=value.frequency_high_hz,
        longest_element_length_m=value.longest_element_length_m,
        tau=value.tau,
        sigma=value.sigma,
        element_count=value.element_count,
        wire_radius_m=value.wire_radius_m,
        phase_line_impedance_ohm=value.phase_line_impedance_ohm,
        phase_line_velocity_factor=value.phase_line_velocity_factor,
        feed_transformer_ratio=value.feed_transformer_ratio,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _loop_parameters_to_domain(value: LoopParametersPayload) -> LoopParameters:
    return LoopParameters(
        frequency_hz=value.frequency_hz,
        circumference_m=value.circumference_m,
        height_m=value.height_m,
        sides=value.sides,
        orientation=value.orientation,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
    )


def _parameters_to_domain(value: DesignPayload) -> AntennaDesignParameters:
    registration = _DESIGN_REGISTRATION_BY_ANTENNA_TYPE.get(value.antenna_type)
    if registration is None:
        raise ValueError(f"unsupported antenna type: {value.antenna_type}")
    if not isinstance(value.parameters, registration.payload_type):
        raise ValueError(f"{registration.label} parameters have the wrong shape")
    return cast(
        AntennaDesignParameters,
        registration.from_payload(value.parameters, value.antenna_type),
    )


def _ocfd_parameters_to_domain(value: OCFDParametersPayload) -> OCFDParameters:
    return OCFDParameters(
        frequency_hz=value.frequency_hz,
        total_length_m=value.total_length_m,
        feed_ratio=value.feed_ratio,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
    )


def _inverted_v_parameters_to_domain(
    value: InvertedVParametersPayload,
) -> InvertedVParameters:
    return InvertedVParameters(
        frequency_hz=value.frequency_hz,
        leg_length_m=value.leg_length_m,
        apex_height_m=value.apex_height_m,
        included_angle_deg=value.included_angle_deg,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _inverted_l_parameters_to_domain(
    value: InvertedLParametersPayload,
) -> InvertedLParameters:
    return InvertedLParameters(
        frequency_hz=value.frequency_hz,
        vertical_height_m=value.vertical_height_m,
        horizontal_length_m=value.horizontal_length_m,
        base_height_m=value.base_height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _magnetic_loop_parameters_to_domain(
    value: MagneticLoopParametersPayload,
) -> MagneticLoopParameters:
    return MagneticLoopParameters(
        frequency_hz=value.frequency_hz,
        diameter_m=value.diameter_m,
        tuning_capacitance_f=value.tuning_capacitance_f,
        height_m=value.height_m,
        sides=value.sides,
        gap_length_m=value.gap_length_m,
        capacitor_esr_ohm=value.capacitor_esr_ohm,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _vertical_parameters_to_domain(value: VerticalParametersPayload) -> VerticalParameters:
    return VerticalParameters(
        frequency_hz=value.frequency_hz,
        height_m=value.height_m,
        base_height_m=value.base_height_m,
        radial_count=value.radial_count,
        radial_length_m=value.radial_length_m,
        radial_angle_deg=value.radial_angle_deg,
        radial_droop_deg=value.radial_droop_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
        loading_coil_enabled=value.loading_coil_enabled,
        loading_coil_offset_m=value.loading_coil_offset_m,
        loading_coil_inductance_h=value.loading_coil_inductance_h,
        loading_coil_resistance_ohm=value.loading_coil_resistance_ohm,
        top_hat_enabled=value.top_hat_enabled,
        top_hat_radius_m=value.top_hat_radius_m,
        top_hat_wire_count=value.top_hat_wire_count,
    )


def _ringo_parameters_to_domain(value: RingoParametersPayload) -> RingoParameters:
    return RingoParameters(
        frequency_hz=value.frequency_hz,
        radiator_height_m=value.radiator_height_m,
        ring_diameter_m=value.ring_diameter_m,
        ring_height_m=value.ring_height_m,
        ring_sides=value.ring_sides,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _flower_pot_parameters_to_domain(value: FlowerPotParametersPayload) -> FlowerPotParameters:
    return FlowerPotParameters(
        frequency_hz=value.frequency_hz,
        top_length_m=value.top_length_m,
        bottom_length_m=value.bottom_length_m,
        top_radius_m=value.top_radius_m,
        bottom_radius_m=value.bottom_radius_m,
        base_height_m=value.base_height_m,
        choke_height_m=value.choke_height_m,
        construction_shortening_factor=value.construction_shortening_factor,
        electrical_length_scale=value.electrical_length_scale,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _scv_parameters_to_domain(value: ScvParametersPayload) -> ScvParameters:
    return ScvParameters(
        frequency_hz=value.frequency_hz,
        kind=value.kind,
        horizontal_length_m=value.horizontal_length_m,
        vertical_height_m=value.vertical_height_m,
        base_height_m=value.base_height_m,
        feed_offset_m=value.feed_offset_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _biquad_parameters_to_domain(
    value: BiquadParametersPayload,
) -> BiquadParameters:
    return BiquadParameters(
        frequency_hz=value.frequency_hz,
        loop_side_m=value.loop_side_m,
        reflector_spacing_m=value.reflector_spacing_m,
        kind=value.kind,
        base_height_m=value.base_height_m,
        reflector_enabled=value.reflector_enabled,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
    )


def _beverage_parameters_to_domain(
    value: BeverageParametersPayload,
) -> BeverageParameters:
    return BeverageParameters(
        frequency_hz=value.frequency_hz,
        length_m=value.length_m,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        termination_enabled=value.termination_enabled,
        termination_resistance_ohm=value.termination_resistance_ohm,
        transformer_ratio=value.transformer_ratio,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _trap_yagi_parameters_to_domain(
    value: TrapYagiParametersPayload,
) -> TrapYagiParameters:
    return TrapYagiParameters(
        frequency_hz=value.frequency_hz,
        high_band_frequency_hz=value.high_band_frequency_hz,
        driven_length_m=value.driven_length_m,
        reflector_spacing_m=value.reflector_spacing_m,
        trap_inset_m=value.trap_inset_m,
        trap_frequency_hz=value.trap_frequency_hz,
        trap_inductance_h=value.trap_inductance_h,
        element_count=value.element_count,
        director_spacing_m=value.director_spacing_m,
        reflector_scale=value.reflector_scale,
        director_scale=value.director_scale,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _trap_dipole_parameters_to_domain(
    value: TrapDipoleParametersPayload,
) -> TrapDipoleParameters:
    return TrapDipoleParameters(
        frequency_hz=value.frequency_hz,
        high_band_frequency_hz=value.high_band_frequency_hz,
        inner_length_m=value.inner_length_m,
        outer_length_m=value.outer_length_m,
        trap_frequency_hz=value.trap_frequency_hz,
        trap_inductance_h=value.trap_inductance_h,
        height_m=value.height_m,
        orientation=value.orientation,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _t2fd_parameters_to_domain(value: T2FDParametersPayload) -> T2FDParameters:
    return T2FDParameters(
        frequency_hz=value.frequency_hz,
        highest_frequency_hz=value.highest_frequency_hz,
        length_m=value.length_m,
        spacing_m=value.spacing_m,
        height_m=value.height_m,
        orientation=value.orientation,
        termination_resistance_ohm=value.termination_resistance_ohm,
        transformer_ratio=value.transformer_ratio,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _transmission_line_doublet_parameters_to_domain(
    value: TransmissionLineDoubletParametersPayload,
) -> TransmissionLineDoubletParameters:
    return TransmissionLineDoubletParameters(
        frequency_hz=value.frequency_hz,
        preset=value.preset,
        dipole_total_length_m=value.dipole_total_length_m,
        height_m=value.height_m,
        feed_height_m=value.feed_height_m,
        azimuth_deg=value.azimuth_deg,
        line_impedance_ohm=value.line_impedance_ohm,
        line_length_m=value.line_length_m,
        line_velocity_factor=value.line_velocity_factor,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _zepp_parameters_to_domain(value: ZeppParametersPayload) -> ZeppParameters:
    return ZeppParameters(
        frequency_hz=value.frequency_hz,
        radiator_length_m=value.radiator_length_m,
        matching_section_length_m=value.matching_section_length_m,
        spacing_m=value.spacing_m,
        base_height_m=value.base_height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _loaded_dipole_parameters_to_domain(
    value: LoadedDipoleParametersPayload,
) -> LoadedDipoleParameters:
    return LoadedDipoleParameters(
        frequency_hz=value.frequency_hz,
        total_length_m=value.total_length_m,
        height_m=value.height_m,
        link_offset_m=value.link_offset_m,
        link_open=value.link_open,
        loading_coil_enabled=value.loading_coil_enabled,
        loading_coil_inductance_h=value.loading_coil_inductance_h,
        loading_coil_resistance_ohm=value.loading_coil_resistance_ohm,
        orientation=value.orientation,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _quad_beam_parameters_to_domain(
    value: QuadBeamParametersPayload,
) -> QuadBeamParameters:
    return QuadBeamParameters(
        frequency_hz=value.frequency_hz,
        loop_side_m=value.loop_side_m,
        reflector_spacing_m=value.reflector_spacing_m,
        height_m=value.height_m,
        element_count=value.element_count,
        director_spacing_m=value.director_spacing_m,
        reflector_scale=value.reflector_scale,
        director_scale=value.director_scale,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
    )


def _quagi_parameters_to_domain(
    value: QuagiParametersPayload,
) -> QuagiParameters:
    return QuagiParameters(
        frequency_hz=value.frequency_hz,
        reflector_side_m=value.reflector_side_m,
        driven_side_m=value.driven_side_m,
        driven_position_m=value.driven_position_m,
        directors=tuple(
            QuagiDirector(position_m=director.position_m, length_m=director.length_m)
            for director in value.directors
        ),
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        polarization=value.polarization,
        loop_radius_m=value.loop_radius_m,
        director_radius_m=value.director_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _phased_beam_parameters_to_domain(
    value: PhasedBeamParametersPayload,
) -> PhasedBeamParameters:
    return PhasedBeamParameters(
        variant=value.variant,
        frequency_hz=value.frequency_hz,
        forward_length_m=value.forward_length_m,
        rear_length_m=value.rear_length_m,
        spacing_m=value.spacing_m,
        wire_radius_m=value.wire_radius_m,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        polarization=value.polarization,
        phase_line_impedance_ohm=value.phase_line_impedance_ohm,
        phase_line_velocity_factor=value.phase_line_velocity_factor,
        phase_line_length_m=value.phase_line_length_m,
        ideal_source_amplitude_ratio=value.ideal_source_amplitude_ratio,
        ideal_source_phase_deg=value.ideal_source_phase_deg,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _terminated_loop_parameters_to_domain(
    value: TerminatedLoopParametersPayload,
) -> TerminatedLoopParameters:
    return TerminatedLoopParameters(
        variant=value.variant,
        frequency_hz=value.frequency_hz,
        width_m=value.width_m,
        height_m=value.height_m,
        bottom_height_m=value.bottom_height_m,
        side_corner_height_m=value.side_corner_height_m,
        azimuth_deg=value.azimuth_deg,
        termination_resistance_ohm=value.termination_resistance_ohm,
        termination_reactance_ohm=value.termination_reactance_ohm,
        transformer_ratio=value.transformer_ratio,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _eggbeater_parameters_to_domain(
    value: EggbeaterParametersPayload,
) -> EggbeaterParameters:
    return EggbeaterParameters(
        variant=value.variant,
        frequency_hz=value.frequency_hz,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        loop_circumference_m=value.loop_circumference_m,
        reflector_enabled=value.reflector_enabled,
        reflector_radial_count=value.reflector_radial_count,
        reflector_radial_length_m=value.reflector_radial_length_m,
        reflector_spacing_m=value.reflector_spacing_m,
        reflector_wire_radius_m=value.reflector_wire_radius_m,
        reflector_azimuth_deg=value.reflector_azimuth_deg,
        dipole_length_m=value.dipole_length_m,
        phase_line_impedance_ohm=value.phase_line_impedance_ohm,
        phase_line_velocity_factor=value.phase_line_velocity_factor,
        phase_line_electrical_length_deg=value.phase_line_electrical_length_deg,
        crossing_separation_m=value.crossing_separation_m,
        ideal_source_amplitude_ratio=value.ideal_source_amplitude_ratio,
        ideal_source_phase_deg=value.ideal_source_phase_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _trapped_vertical_parameters_to_domain(
    value: TrappedVerticalParametersPayload,
) -> TrappedVerticalParameters:
    return TrappedVerticalParameters(
        band_frequencies_hz=tuple(value.band_frequencies_hz),
        radiator_height_m=value.radiator_height_m,
        base_height_m=value.base_height_m,
        traps=tuple(
            TrappedVerticalTrap(
                position_m=trap.position_m,
                inductance_h=trap.inductance_h,
                capacitance_f=trap.capacitance_f,
                resistance_ohm=trap.resistance_ohm,
            )
            for trap in value.traps
        ),
        radial_groups=tuple(
            TrappedVerticalRadialGroup(
                count=group.count,
                length_m=group.length_m,
                angle_deg=group.angle_deg,
                droop_deg=group.droop_deg,
                band_frequency_hz=group.band_frequency_hz,
            )
            for group in value.radial_groups
        ),
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
        top_hat_enabled=value.top_hat_enabled,
        top_hat_radius_m=value.top_hat_radius_m,
        top_hat_wire_count=value.top_hat_wire_count,
        loading_coil_enabled=value.loading_coil_enabled,
        loading_coil_offset_m=value.loading_coil_offset_m,
        loading_coil_inductance_h=value.loading_coil_inductance_h,
        loading_coil_resistance_ohm=value.loading_coil_resistance_ohm,
    )


def _hexbeam_parameters_to_domain(
    value: HexbeamParametersPayload,
) -> HexbeamParameters:
    return HexbeamParameters(
        frequency_hz=value.frequency_hz,
        driver_half_length_m=value.driver_half_length_m,
        reflector_half_length_m=value.reflector_half_length_m,
        turning_radius_m=value.turning_radius_m,
        tip_gap_m=value.tip_gap_m,
        height_m=value.height_m,
        feed_gap_m=value.feed_gap_m,
        element_separation_m=value.element_separation_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
        bands=tuple(
            HexbeamBand(
                label=band.label,
                frequency_hz=band.frequency_hz,
                driver_half_length_m=band.driver_half_length_m,
                reflector_half_length_m=band.reflector_half_length_m,
                tip_gap_m=band.tip_gap_m,
                feed_gap_m=band.feed_gap_m,
                vertical_offset_m=band.vertical_offset_m,
            )
            for band in value.bands
        ),
    )


def _discone_parameters_to_domain(
    value: DisconeParametersPayload,
) -> DisconeParameters:
    return DisconeParameters(
        frequency_hz=value.frequency_hz,
        cone_height_m=value.cone_height_m,
        cone_radius_m=value.cone_radius_m,
        disc_radius_m=value.disc_radius_m,
        base_height_m=value.base_height_m,
        disc_gap_m=value.disc_gap_m,
        wire_count=value.wire_count,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _phased_vertical_parameters_to_domain(
    value: PhasedVerticalParametersPayload,
) -> PhasedVerticalParameters:
    return PhasedVerticalParameters(
        frequency_hz=value.frequency_hz,
        height_m=value.height_m,
        spacing_m=value.spacing_m,
        element_count=value.element_count,
        base_height_m=value.base_height_m,
        phase_step_deg=value.phase_step_deg,
        amplitude_taper=value.amplitude_taper,
        radial_count=value.radial_count,
        radial_length_m=value.radial_length_m,
        radial_angle_deg=value.radial_angle_deg,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _j_pole_parameters_to_domain(value: JPoleParametersPayload) -> JPoleParameters:
    return JPoleParameters(
        frequency_hz=value.frequency_hz,
        radiator_height_m=value.radiator_height_m,
        stub_length_m=value.stub_length_m,
        spacing_m=value.spacing_m,
        feed_offset_m=value.feed_offset_m,
        gap_m=value.gap_m,
        base_height_m=value.base_height_m,
        folded=value.folded,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _endfed_parameters_to_domain(value: EndFedParametersPayload) -> EndFedParameters:
    return EndFedParameters(
        frequency_hz=value.frequency_hz,
        length_m=value.length_m,
        feed_section_length_m=value.feed_section_length_m,
        installation_return_length_m=value.installation_return_length_m,
        return_path=value.return_path,
        common_mode_choke=(
            CommonModeChoke(
                enabled=value.common_mode_choke.enabled,
                measurement_frequency_hz=(value.common_mode_choke.measurement_frequency_hz),
                resistance_ohm=value.common_mode_choke.resistance_ohm,
                reactance_ohm=value.common_mode_choke.reactance_ohm,
                source=value.common_mode_choke.source,
            )
            if value.common_mode_choke is not None
            else None
        ),
        bend_enabled=value.bend_enabled,
        bend_vertical_length_m=value.bend_vertical_length_m,
        feed_height_m=value.feed_height_m,
        end_height_m=value.end_height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
        transformer_model=value.transformer_model,
        transformer_loss_model=value.transformer_loss_model,
        design_matching_network=(
            _matching_network_to_domain(value.design_matching_network)
            if value.design_matching_network is not None
            else None
        ),
        matching_capacitance_f=value.matching_capacitance_f,
        transformer_leakage_inductance_h=value.transformer_leakage_inductance_h,
        counterpoise_length_m=value.counterpoise_length_m,
        counterpoise_height_m=value.counterpoise_height_m,
        counterpoise_azimuth_deg=value.counterpoise_azimuth_deg,
        loading_coil_enabled=value.loading_coil_enabled,
        loading_coil_offset_m=value.loading_coil_offset_m,
        loading_coil_inductance_h=value.loading_coil_inductance_h,
        loading_coil_resistance_ohm=value.loading_coil_resistance_ohm,
        preset=value.preset,
    )


def _fan_dipole_parameters_to_domain(
    value: FanDipoleParametersPayload,
) -> FanDipoleParameters:
    return FanDipoleParameters(
        frequency_hz=value.frequency_hz,
        elements=tuple(
            FanElement(
                length_m=element.length_m,
                included_angle_deg=element.included_angle_deg,
            )
            for element in value.elements
        ),
        apex_height_m=value.apex_height_m,
        azimuth_deg=value.azimuth_deg,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _moxon_parameters_to_domain(value: MoxonParametersPayload) -> MoxonParameters:
    return MoxonParameters(
        frequency_hz=value.frequency_hz,
        width_m=value.width_m,
        depth_m=value.depth_m,
        reflector_tip_m=value.reflector_tip_m,
        driven_tip_m=value.driven_tip_m,
        height_m=value.height_m,
        azimuth_deg=value.azimuth_deg,
        polarization=value.polarization,
        wire_radius_m=value.wire_radius_m,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
    )


def _yagi_parameters_to_domain(value: YagiParametersPayload) -> YagiParameters:
    return YagiParameters(
        frequency_hz=value.frequency_hz,
        elements=tuple(
            YagiElement(
                position_m=element.position_m,
                length_m=element.length_m,
                radius_m=element.radius_m,
            )
            for element in value.elements
        ),
        height_m=value.height_m,
        taper_tip_length_m=value.taper_tip_length_m,
        taper_tip_radius_m=value.taper_tip_radius_m,
        driven_index=value.driven_index,
        driven_folded=value.driven_folded,
        driven_fold_spacing_m=value.driven_fold_spacing_m,
        match_type=value.match_type,
        match_length_m=value.match_length_m,
        match_spacing_m=value.match_spacing_m,
        match_rod_diameter_m=value.match_rod_diameter_m,
        match_capacitance_f=value.match_capacitance_f,
        azimuth_deg=value.azimuth_deg,
        polarization=value.polarization,
        material=_material_to_domain(value.material),
        ground=_ground_to_domain(value.ground),
        transformer_ratio=value.transformer_ratio,
        mast_diameter_m=value.mast_diameter_m,
        mast_offset_m=value.mast_offset_m,
        guy_count=value.guy_count,
        guy_anchor_radius_m=value.guy_anchor_radius_m,
        guy_diameter_m=value.guy_diameter_m,
    )


def _stacked_yagi_parameters_to_domain(
    value: StackedYagiParametersPayload,
) -> StackedYagiParameters:
    return StackedYagiParameters(
        yagi=_yagi_parameters_to_domain(value.yagi),
        count=value.count,
        spacing_m=value.spacing_m,
        phase_step_deg=value.phase_step_deg,
        amplitude_ratio=value.amplitude_ratio,
        max_top_height_m=value.max_top_height_m,
        feed=StackedYagiFeed(
            mode=value.feed.mode,
            reference_length_m=value.feed.reference_length_m,
            line_increment_m=value.feed.line_increment_m,
            velocity_factor=value.feed.velocity_factor,
            characteristic_impedance_ohm=value.feed.characteristic_impedance_ohm,
            splitter_loss_db=value.feed.splitter_loss_db,
            line_loss_db_per_100m=value.feed.line_loss_db_per_100m,
            splitter_design_frequency_hz=value.feed.splitter_design_frequency_hz,
            level_matching_networks=tuple(
                _matching_network_to_domain(network) if network is not None else None
                for network in value.feed.level_matching_networks
            ),
            level_transformer_ratios=tuple(value.feed.level_transformer_ratios),
            branch_impedance_tolerance_pct=value.feed.branch_impedance_tolerance_pct,
            isolation_resistor_tolerance_pct=value.feed.isolation_resistor_tolerance_pct,
            branch_loss_db_per_100m=value.feed.branch_loss_db_per_100m,
            isolation_resistor_inductance_h=value.feed.isolation_resistor_inductance_h,
            isolation_resistor_capacitance_f=value.feed.isolation_resistor_capacitance_f,
        ),
    )


def _dual_polarization_feed_to_domain(
    value: DualPolarizationFeedPayload,
) -> DualPolarizationFeed:
    return DualPolarizationFeed(
        mode=value.mode,
        design_frequency_hz=value.design_frequency_hz,
        characteristic_impedance_ohm=value.characteristic_impedance_ohm,
        branch_loss_db_per_100m=value.branch_loss_db_per_100m,
        branch_velocity_factor=value.branch_velocity_factor,
        branch_length_tolerance_pct=value.branch_length_tolerance_pct,
        branch_impedance_tolerance_pct=value.branch_impedance_tolerance_pct,
        feed_line_lengths_m=(value.feed_line_lengths_m[0], value.feed_line_lengths_m[1]),
        feed_line_velocity_factor=value.feed_line_velocity_factor,
        feed_line_loss_db_per_100m=value.feed_line_loss_db_per_100m,
        level_matching_networks=tuple(
            _matching_network_to_domain(network) if network is not None else None
            for network in value.level_matching_networks
        ),
        level_transformer_ratios=tuple(value.level_transformer_ratios),
        isolated_load_ohm=value.isolated_load_ohm,
    )


def _dual_polarization_yagi_parameters_to_domain(
    value: DualPolarizationYagiParametersPayload,
) -> DualPolarizationYagiParameters:
    return DualPolarizationYagiParameters(
        yagi=_yagi_parameters_to_domain(value.yagi),
        spacing_m=value.spacing_m,
        mode=value.mode,
        custom_amplitude=value.custom_amplitude,
        custom_phase_deg=value.custom_phase_deg,
        feed=_dual_polarization_feed_to_domain(value.feed),
    )


def _custom_parameters_to_domain(value: CustomParametersPayload) -> CustomAntennaParameters:
    return CustomAntennaParameters(
        frequency_hz=value.frequency_hz,
        wires=tuple(_wire_to_domain(wire) for wire in value.wires),
        feed=_feed_to_domain(value.feed),
        ground=_ground_to_domain(value.ground),
        loads=tuple(_load_to_domain(load) for load in value.loads),
        transmission_lines=tuple(
            _transmission_line_to_domain(line) for line in value.transmission_lines
        ),
        generator_id=value.generator_id,
        generator_name=value.generator_name,
        feed_transformer_ratio=value.feed_transformer_ratio,
    )


_PayloadT = TypeVar("_PayloadT")
_ParameterT = TypeVar("_ParameterT")


def _constant_antenna_type(antenna_type: str) -> Callable[[object], str]:
    def resolve(_payload: object) -> str:
        return antenna_type

    return resolve


def _variant_registration(
    parameter_type: type[_ParameterT],
    payload_type: type[_PayloadT],
    label: str,
    antenna_types: tuple[str, ...],
    to_payload: Callable[[_ParameterT], object],
    from_payload: Callable[[_PayloadT, str], _ParameterT],
    payload_antenna_type: Callable[[_PayloadT], str],
) -> _ParameterPayloadRegistration:
    return _ParameterPayloadRegistration(
        parameter_type=cast(type[object], parameter_type),
        payload_type=cast(type[object], payload_type),
        label=label,
        antenna_types=antenna_types,
        to_payload=cast(Callable[[object], object], to_payload),
        from_payload=lambda payload, antenna_type: from_payload(
            cast(_PayloadT, payload),
            antenna_type,
        ),
        payload_antenna_type=lambda payload: payload_antenna_type(cast(_PayloadT, payload)),
    )


def _scv_from_payload(
    payload: ScvParametersPayload,
    antenna_type: str,
) -> ScvParameters:
    expected_kind = (
        ScvKind.HALF_SQUARE if antenna_type == ANTENNA_TYPE_HALF_SQUARE else ScvKind.BOBTAIL_CURTAIN
    )
    if payload.kind is not expected_kind:
        raise ValueError("antenna_type does not match the array variant")
    return _scv_parameters_to_domain(payload)


def _scv_payload_antenna_type(payload: ScvParametersPayload) -> str:
    return (
        ANTENNA_TYPE_HALF_SQUARE
        if payload.kind is ScvKind.HALF_SQUARE
        else ANTENNA_TYPE_BOBTAIL_CURTAIN
    )


def _biquad_from_payload(
    payload: BiquadParametersPayload,
    antenna_type: str,
) -> BiquadParameters:
    expected_kind = BiquadKind.SINGLE if antenna_type == ANTENNA_TYPE_BIQUAD else BiquadKind.DOUBLE
    if payload.kind is not expected_kind:
        raise ValueError("antenna_type does not match the biquad variant")
    return _biquad_parameters_to_domain(payload)


def _biquad_payload_antenna_type(payload: BiquadParametersPayload) -> str:
    return ANTENNA_TYPE_BIQUAD if payload.kind is BiquadKind.SINGLE else ANTENNA_TYPE_DOUBLE_BIQUAD


def _doublet_from_payload(
    payload: TransmissionLineDoubletParametersPayload,
    antenna_type: str,
) -> TransmissionLineDoubletParameters:
    expected_preset = (
        DoubletPreset.G5RV if antenna_type == ANTENNA_TYPE_G5RV else DoubletPreset.ZS6BKW
    )
    if payload.preset is not expected_preset:
        raise ValueError("antenna_type does not match the doublet preset")
    return _transmission_line_doublet_parameters_to_domain(payload)


def _doublet_payload_antenna_type(
    payload: TransmissionLineDoubletParametersPayload,
) -> str:
    return ANTENNA_TYPE_G5RV if payload.preset is DoubletPreset.G5RV else ANTENNA_TYPE_ZS6BKW


_PARAMETER_PAYLOAD_REGISTRATIONS: tuple[_ParameterPayloadRegistration, ...] = (
    _variant_registration(
        DipoleParameters,
        DipoleParametersPayload,
        "wire dipole",
        (ANTENNA_TYPE_WIRE_DIPOLE,),
        _dipole_parameters_from_domain,
        lambda payload, _antenna_type: _dipole_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_WIRE_DIPOLE),
    ),
    _variant_registration(
        FoldedDipoleParameters,
        FoldedDipoleParametersPayload,
        "folded dipole",
        (ANTENNA_TYPE_FOLDED_DIPOLE,),
        _folded_parameters_from_domain,
        lambda payload, _antenna_type: _folded_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_FOLDED_DIPOLE),
    ),
    _variant_registration(
        CobwebParameters,
        CobwebParametersPayload,
        "Cobweb",
        (ANTENNA_TYPE_COBWEB,),
        _cobweb_parameters_from_domain,
        lambda payload, _antenna_type: _cobweb_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_COBWEB),
    ),
    _variant_registration(
        LogPeriodicParameters,
        LogPeriodicParametersPayload,
        "log-periodic",
        (ANTENNA_TYPE_LOG_PERIODIC,),
        _log_periodic_parameters_from_domain,
        lambda payload, _antenna_type: _log_periodic_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_LOG_PERIODIC),
    ),
    _variant_registration(
        LoopParameters,
        LoopParametersPayload,
        "loop",
        (ANTENNA_TYPE_LOOP,),
        _loop_parameters_from_domain,
        lambda payload, _antenna_type: _loop_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_LOOP),
    ),
    _variant_registration(
        MagneticLoopParameters,
        MagneticLoopParametersPayload,
        "magnetic loop",
        (ANTENNA_TYPE_MAGNETIC_LOOP,),
        _magnetic_loop_parameters_from_domain,
        lambda payload, _antenna_type: _magnetic_loop_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_MAGNETIC_LOOP),
    ),
    _variant_registration(
        OCFDParameters,
        OCFDParametersPayload,
        "OCFD",
        (ANTENNA_TYPE_OCFD,),
        _ocfd_parameters_from_domain,
        lambda payload, _antenna_type: _ocfd_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_OCFD),
    ),
    _variant_registration(
        VerticalParameters,
        VerticalParametersPayload,
        "vertical",
        (ANTENNA_TYPE_VERTICAL,),
        _vertical_parameters_from_domain,
        lambda payload, _antenna_type: _vertical_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_VERTICAL),
    ),
    _variant_registration(
        InvertedVParameters,
        InvertedVParametersPayload,
        "inverted V",
        (ANTENNA_TYPE_INVERTED_V,),
        _inverted_v_parameters_from_domain,
        lambda payload, _antenna_type: _inverted_v_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_INVERTED_V),
    ),
    _variant_registration(
        InvertedLParameters,
        InvertedLParametersPayload,
        "inverted L",
        (ANTENNA_TYPE_INVERTED_L,),
        _inverted_l_parameters_from_domain,
        lambda payload, _antenna_type: _inverted_l_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_INVERTED_L),
    ),
    _variant_registration(
        YagiParameters,
        YagiParametersPayload,
        "Yagi",
        (ANTENNA_TYPE_YAGI,),
        _yagi_parameters_from_domain,
        lambda payload, _antenna_type: _yagi_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_YAGI),
    ),
    _variant_registration(
        StackedYagiParameters,
        StackedYagiParametersPayload,
        "stacked Yagi",
        (ANTENNA_TYPE_STACKED_YAGI,),
        _stacked_yagi_parameters_from_domain,
        lambda payload, _antenna_type: _stacked_yagi_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_STACKED_YAGI),
    ),
    _variant_registration(
        DualPolarizationYagiParameters,
        DualPolarizationYagiParametersPayload,
        "dual-polarization Yagi",
        (ANTENNA_TYPE_DUAL_POLARIZATION_YAGI,),
        _dual_polarization_yagi_parameters_from_domain,
        lambda payload, _antenna_type: _dual_polarization_yagi_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_DUAL_POLARIZATION_YAGI),
    ),
    _variant_registration(
        MoxonParameters,
        MoxonParametersPayload,
        "Moxon",
        (ANTENNA_TYPE_MOXON,),
        _moxon_parameters_from_domain,
        lambda payload, _antenna_type: _moxon_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_MOXON),
    ),
    _variant_registration(
        FanDipoleParameters,
        FanDipoleParametersPayload,
        "fan dipole",
        (ANTENNA_TYPE_FAN_DIPOLE,),
        _fan_dipole_parameters_from_domain,
        lambda payload, _antenna_type: _fan_dipole_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_FAN_DIPOLE),
    ),
    _variant_registration(
        DisconeParameters,
        DisconeParametersPayload,
        "discone",
        (ANTENNA_TYPE_DISCONE,),
        _discone_parameters_from_domain,
        lambda payload, _antenna_type: _discone_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_DISCONE),
    ),
    _variant_registration(
        HexbeamParameters,
        HexbeamParametersPayload,
        "Hexbeam",
        (ANTENNA_TYPE_HEXBEAM,),
        _hexbeam_parameters_from_domain,
        lambda payload, _antenna_type: _hexbeam_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_HEXBEAM),
    ),
    _variant_registration(
        EndFedParameters,
        EndFedParametersPayload,
        "end-fed",
        (ANTENNA_TYPE_ENDFED,),
        _endfed_parameters_from_domain,
        lambda payload, _antenna_type: _endfed_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_ENDFED),
    ),
    _variant_registration(
        LoadedDipoleParameters,
        LoadedDipoleParametersPayload,
        "loaded dipole",
        (ANTENNA_TYPE_LOADED_DIPOLE,),
        _loaded_dipole_parameters_from_domain,
        lambda payload, _antenna_type: _loaded_dipole_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_LOADED_DIPOLE),
    ),
    _variant_registration(
        PhasedVerticalParameters,
        PhasedVerticalParametersPayload,
        "phased vertical",
        (ANTENNA_TYPE_PHASED_VERTICAL,),
        _phased_vertical_parameters_from_domain,
        lambda payload, _antenna_type: _phased_vertical_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_PHASED_VERTICAL),
    ),
    _variant_registration(
        QuadBeamParameters,
        QuadBeamParametersPayload,
        "quad beam",
        (ANTENNA_TYPE_QUAD_BEAM,),
        _quad_beam_parameters_from_domain,
        lambda payload, _antenna_type: _quad_beam_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_QUAD_BEAM),
    ),
    _variant_registration(
        QuagiParameters,
        QuagiParametersPayload,
        "Quagi",
        (ANTENNA_TYPE_QUAGI,),
        _quagi_parameters_from_domain,
        lambda payload, _antenna_type: _quagi_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_QUAGI),
    ),
    _variant_registration(
        PhasedBeamParameters,
        PhasedBeamParametersPayload,
        "phased beam",
        (ANTENNA_TYPE_PHASED_BEAM,),
        _phased_beam_parameters_from_domain,
        lambda payload, _antenna_type: _phased_beam_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_PHASED_BEAM),
    ),
    _variant_registration(
        TerminatedLoopParameters,
        TerminatedLoopParametersPayload,
        "terminated loop",
        (ANTENNA_TYPE_TERMINATED_LOOP,),
        _terminated_loop_parameters_from_domain,
        lambda payload, _antenna_type: _terminated_loop_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_TERMINATED_LOOP),
    ),
    _variant_registration(
        EggbeaterParameters,
        EggbeaterParametersPayload,
        "eggbeater",
        (ANTENNA_TYPE_EGGBEATER,),
        _eggbeater_parameters_from_domain,
        lambda payload, _antenna_type: _eggbeater_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_EGGBEATER),
    ),
    _variant_registration(
        TrappedVerticalParameters,
        TrappedVerticalParametersPayload,
        "trapped vertical",
        (ANTENNA_TYPE_TRAPPED_VERTICAL,),
        _trapped_vertical_parameters_from_domain,
        lambda payload, _antenna_type: _trapped_vertical_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_TRAPPED_VERTICAL),
    ),
    _variant_registration(
        JPoleParameters,
        JPoleParametersPayload,
        "J-pole",
        (ANTENNA_TYPE_J_POLE,),
        _j_pole_parameters_from_domain,
        lambda payload, _antenna_type: _j_pole_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_J_POLE),
    ),
    _variant_registration(
        RingoParameters,
        RingoParametersPayload,
        "Ringo",
        (ANTENNA_TYPE_RINGO,),
        _ringo_parameters_from_domain,
        lambda payload, _antenna_type: _ringo_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_RINGO),
    ),
    _variant_registration(
        FlowerPotParameters,
        FlowerPotParametersPayload,
        "Flower Pot",
        (ANTENNA_TYPE_FLOWER_POT,),
        _flower_pot_parameters_from_domain,
        lambda payload, _antenna_type: _flower_pot_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_FLOWER_POT),
    ),
    _variant_registration(
        ScvParameters,
        ScvParametersPayload,
        "self-contained vertical array",
        (ANTENNA_TYPE_HALF_SQUARE, ANTENNA_TYPE_BOBTAIL_CURTAIN),
        _scv_parameters_from_domain,
        _scv_from_payload,
        _scv_payload_antenna_type,
    ),
    _variant_registration(
        BiquadParameters,
        BiquadParametersPayload,
        "biquad",
        (ANTENNA_TYPE_BIQUAD, ANTENNA_TYPE_DOUBLE_BIQUAD),
        _biquad_parameters_from_domain,
        _biquad_from_payload,
        _biquad_payload_antenna_type,
    ),
    _variant_registration(
        BeverageParameters,
        BeverageParametersPayload,
        "Beverage",
        (ANTENNA_TYPE_BEVERAGE,),
        _beverage_parameters_from_domain,
        lambda payload, _antenna_type: _beverage_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_BEVERAGE),
    ),
    _variant_registration(
        TrapDipoleParameters,
        TrapDipoleParametersPayload,
        "trap dipole",
        (ANTENNA_TYPE_TRAP_DIPOLE,),
        _trap_dipole_parameters_from_domain,
        lambda payload, _antenna_type: _trap_dipole_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_TRAP_DIPOLE),
    ),
    _variant_registration(
        TrapYagiParameters,
        TrapYagiParametersPayload,
        "trap Yagi",
        (ANTENNA_TYPE_TRAP_YAGI,),
        _trap_yagi_parameters_from_domain,
        lambda payload, _antenna_type: _trap_yagi_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_TRAP_YAGI),
    ),
    _variant_registration(
        T2FDParameters,
        T2FDParametersPayload,
        "T2FD",
        (ANTENNA_TYPE_T2FD,),
        _t2fd_parameters_from_domain,
        lambda payload, _antenna_type: _t2fd_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_T2FD),
    ),
    _variant_registration(
        TransmissionLineDoubletParameters,
        TransmissionLineDoubletParametersPayload,
        "transmission-line doublet",
        (ANTENNA_TYPE_G5RV, ANTENNA_TYPE_ZS6BKW),
        _transmission_line_doublet_parameters_from_domain,
        _doublet_from_payload,
        _doublet_payload_antenna_type,
    ),
    _variant_registration(
        ZeppParameters,
        ZeppParametersPayload,
        "Zepp",
        (ANTENNA_TYPE_ZEPP,),
        _zepp_parameters_from_domain,
        lambda payload, _antenna_type: _zepp_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_ZEPP),
    ),
    _variant_registration(
        CustomAntennaParameters,
        CustomParametersPayload,
        "custom",
        (ANTENNA_TYPE_CUSTOM,),
        _custom_parameters_from_domain,
        lambda payload, _antenna_type: _custom_parameters_to_domain(payload),
        _constant_antenna_type(ANTENNA_TYPE_CUSTOM),
    ),
)


_PAYLOAD_REGISTRATION_BY_TYPE: dict[type[object], _ParameterPayloadRegistration] = {
    registration.parameter_type: registration for registration in _PARAMETER_PAYLOAD_REGISTRATIONS
}
_PAYLOAD_REGISTRATION_BY_PAYLOAD_TYPE: dict[type[object], _ParameterPayloadRegistration] = {
    registration.payload_type: registration for registration in _PARAMETER_PAYLOAD_REGISTRATIONS
}
_DESIGN_REGISTRATION_BY_ANTENNA_TYPE: dict[str, _ParameterPayloadRegistration] = {
    antenna_type: registration
    for registration in _PARAMETER_PAYLOAD_REGISTRATIONS
    for antenna_type in registration.antenna_types
}


def _frequency_plan_to_domain(value: FrequencyPlanPayload) -> FrequencyPlan:
    return FrequencyPlan(
        start_hz=value.start_hz,
        stop_hz=value.stop_hz,
        count=value.count,
    )


def _segmentation_to_domain(
    value: SegmentationPolicyPayload,
) -> SegmentationPolicy:
    return SegmentationPolicy(
        segments_per_wire=value.segments_per_wire,
        target_segment_length_wavelengths=value.target_segment_length_wavelengths,
        min_segments_per_wire=value.min_segments_per_wire,
        max_segments_per_wire=value.max_segments_per_wire,
        wire_segments=tuple((wire.wire_id, wire.segments) for wire in value.wire_segments),
    )


def _feed_line_to_domain(value: FeedLinePayload) -> FeedLine:
    return FeedLine(
        characteristic_impedance_ohm=value.characteristic_impedance_ohm,
        length_m=value.length_m,
        velocity_factor=value.velocity_factor,
        matched_loss_db_per_100m=value.matched_loss_db_per_100m,
        attenuation_points=tuple(
            LossPoint(frequency_hz=point.frequency_hz, loss_db=point.loss_db)
            for point in value.attenuation_points
        ),
        attenuation_source=value.attenuation_source,
    )


def _balun_loss_to_domain(value: BalunLossPayload) -> BalunLoss:
    return BalunLoss(
        enabled=value.enabled,
        reference_frequency_hz=value.reference_frequency_hz,
        reference_loss_db=value.reference_loss_db,
        exponent=value.exponent,
        points=tuple(
            LossPoint(frequency_hz=point.frequency_hz, loss_db=point.loss_db)
            for point in value.points
        ),
        source=value.source,
    )


def _matching_network_to_domain(value: LNetworkPayload) -> MatchingNetwork:
    if value.topology == "pi":
        return PiNetwork(
            input_shunt_inductance_h=value.input_shunt_inductance_h,
            input_shunt_capacitance_f=value.input_shunt_capacitance_f,
            series_inductance_h=value.series_inductance_h,
            series_capacitance_f=value.series_capacitance_f,
            output_shunt_inductance_h=value.output_shunt_inductance_h,
            output_shunt_capacitance_f=value.output_shunt_capacitance_f,
            q_factor=value.q_factor,
        )
    if value.topology == "t":
        return TNetwork(
            input_series_inductance_h=value.input_series_inductance_h,
            input_series_capacitance_f=value.input_series_capacitance_f,
            shunt_inductance_h=value.shunt_inductance_h,
            shunt_capacitance_f=value.shunt_capacitance_f,
            output_series_inductance_h=value.output_series_inductance_h,
            output_series_capacitance_f=value.output_series_capacitance_f,
            q_factor=value.q_factor,
        )
    return LNetwork(
        series_inductance_h=value.series_inductance_h,
        series_capacitance_f=value.series_capacitance_f,
        shunt_inductance_h=value.shunt_inductance_h,
        shunt_capacitance_f=value.shunt_capacitance_f,
        shunt_at_input=value.shunt_at_input,
        q_factor=value.q_factor,
    )


def _far_field_to_domain(value: FarFieldRequestPayload) -> FarFieldRequest:
    return FarFieldRequest(
        enabled=value.enabled,
        theta_start_deg=value.theta_start_deg,
        theta_stop_deg=value.theta_stop_deg,
        theta_count=value.theta_count,
        phi_start_deg=value.phi_start_deg,
        phi_stop_deg=value.phi_stop_deg,
        phi_count=value.phi_count,
    )


def _simulation_spec_to_domain(value: SimulationSpecPayload) -> SimulationSpec:
    return SimulationSpec(
        frequency_plan=_frequency_plan_to_domain(value.frequency_plan),
        segmentation=_segmentation_to_domain(value.segmentation),
        reference_impedance_ohm=value.reference_impedance_ohm,
        extended_thin_wire_kernel=value.extended_thin_wire_kernel,
        include_conductor_losses=value.include_conductor_losses,
        far_field=_far_field_to_domain(value.far_field),
        pattern_frequencies_hz=tuple(value.pattern_frequencies_hz),
        feed_line=(_feed_line_to_domain(value.feed_line) if value.feed_line else None),
        matching_network=(
            _matching_network_to_domain(value.matching_network) if value.matching_network else None
        ),
        matching_network_position=value.matching_network_position,
        balun_loss=_balun_loss_to_domain(value.balun_loss) if value.balun_loss else None,
        transformer_loss=(
            _balun_loss_to_domain(value.transformer_loss) if value.transformer_loss else None
        ),
        feed_transformer_ratio=value.feed_transformer_ratio,
        feed_network_loss_db=value.feed_network_loss_db,
        feed_network_line_loss_db_per_100m=value.feed_network_line_loss_db_per_100m,
        co_simulate_feed_network=value.co_simulate_feed_network,
        feed_network=(
            FeedNetworkSpec(
                kind=value.feed_network.kind,
                design_frequency_hz=value.feed_network.design_frequency_hz,
                port_count=value.feed_network.port_count,
                feed_line_lengths_m=tuple(value.feed_network.feed_line_lengths_m),
                feed_line_impedance_ohm=value.feed_network.feed_line_impedance_ohm,
                velocity_factor=value.feed_network.velocity_factor,
                splitter_excess_loss_db=value.feed_network.splitter_excess_loss_db,
                line_loss_db_per_100m=value.feed_network.line_loss_db_per_100m,
                level_matching_networks=tuple(
                    _matching_network_to_domain(network) if network is not None else None
                    for network in value.feed_network.level_matching_networks
                ),
                level_transformer_ratios=tuple(value.feed_network.level_transformer_ratios),
                branch_impedance_tolerance_pct=(value.feed_network.branch_impedance_tolerance_pct),
                isolation_resistor_tolerance_pct=(
                    value.feed_network.isolation_resistor_tolerance_pct
                ),
                branch_loss_db_per_100m=value.feed_network.branch_loss_db_per_100m,
                isolation_resistor_inductance_h=(
                    value.feed_network.isolation_resistor_inductance_h
                ),
                isolation_resistor_capacitance_f=(
                    value.feed_network.isolation_resistor_capacitance_f
                ),
                branch_velocity_factor=value.feed_network.branch_velocity_factor,
                isolated_load_ohm=value.feed_network.isolated_load_ohm,
            )
            if value.feed_network is not None
            else None
        ),
        site_ground=(_site_ground_to_domain(value.site_ground) if value.site_ground else None),
        timeout_s=value.timeout_s,
    )


def _solver_to_domain(value: SolverMetadataPayload) -> SolverMetadata:
    return SolverMetadata(
        name=value.name,
        version=value.version,
        executable=value.executable,
        basis=value.basis,
        engine=value.engine,
        experimental=value.experimental,
    )


def _diagnostic_to_domain(value: DiagnosticPayload) -> Diagnostic:
    return Diagnostic(
        code=value.code,
        severity=value.severity,
        message=value.message,
        field=value.field,
    )


def _power_budget_to_domain(value: PowerBudgetPayload) -> PowerBudget:
    return PowerBudget(
        input_w=value.input_w,
        radiated_w=value.radiated_w,
        structure_loss_w=value.structure_loss_w,
        network_loss_w=value.network_loss_w,
        efficiency_percent=value.efficiency_percent,
    )


def _current_to_domain(value: CurrentSamplePayload) -> CurrentSample:
    return CurrentSample(
        segment=value.segment,
        tag=value.tag,
        x_m=value.x_m,
        y_m=value.y_m,
        z_m=value.z_m,
        length_m=value.length_m,
        current_a=complex(value.current_real_a, value.current_imag_a),
        magnitude_a=value.magnitude_a,
        phase_deg=value.phase_deg,
    )


def _far_field_point_to_domain(value: FarFieldPointPayload) -> FarFieldPoint:
    return FarFieldPoint(
        theta_deg=value.theta_deg,
        phi_deg=value.phi_deg,
        gain_vertical_db=value.gain_vertical_db,
        gain_horizontal_db=value.gain_horizontal_db,
        gain_total_db=value.gain_total_db,
        axial_ratio=value.axial_ratio,
        tilt_deg=value.tilt_deg,
        polarization=value.polarization,
        e_theta_magnitude_v_per_m=value.e_theta_magnitude_v_per_m,
        e_theta_phase_deg=value.e_theta_phase_deg,
        e_phi_magnitude_v_per_m=value.e_phi_magnitude_v_per_m,
        e_phi_phase_deg=value.e_phi_phase_deg,
    )


def _frequency_result_to_domain(value: FrequencyResultPayload) -> FrequencyResult:
    return FrequencyResult(
        frequency_hz=value.frequency_hz,
        feed_tag=value.feed_tag,
        feed_segment=value.feed_segment,
        impedance_ohm=complex(value.impedance_real_ohm, value.impedance_imag_ohm),
        swr=math.inf if value.swr is None else value.swr,
        input_power_w=value.input_power_w,
        currents=tuple(_current_to_domain(current) for current in value.currents),
        far_field=tuple(_far_field_point_to_domain(point) for point in value.far_field),
        source_results=tuple(_source_result_to_domain(source) for source in value.source_results),
        power_budget=(
            _power_budget_to_domain(value.power_budget) if value.power_budget is not None else None
        ),
        directivity_db=value.directivity_db,
        realized_gain_db=value.realized_gain_db,
        mismatch_loss_db=value.mismatch_loss_db,
        feed_line_loss_db=value.feed_line_loss_db,
        network_loss_db=value.network_loss_db,
        branch_loss_db=value.branch_loss_db,
        isolation_db=value.isolation_db,
        balun_loss_db=value.balun_loss_db,
        transformer_loss_db=value.transformer_loss_db,
    )


def _simulation_result_to_domain(value: SimulationResultPayload) -> SimulationResult:
    return SimulationResult(
        status=value.status,
        spec=_simulation_spec_to_domain(value.spec),
        model_fingerprint=value.model_fingerprint,
        solver=_solver_to_domain(value.solver),
        frequencies=tuple(_frequency_result_to_domain(f) for f in value.frequencies),
        diagnostics=tuple(_diagnostic_to_domain(diagnostic) for diagnostic in value.diagnostics),
        raw_input=value.raw_input,
        raw_output=value.raw_output,
        stderr=value.stderr,
        duration_s=value.duration_s,
        started_at=value.started_at,
        finished_at=value.finished_at,
    )


def _measurement_to_domain(value: MeasurementPayload) -> Measurement:
    return Measurement(
        id=value.id,
        name=value.name,
        created_at=value.created_at,
        reference_impedance_ohm=value.reference_impedance_ohm,
        points=tuple(
            MeasurementPoint(
                frequency_hz=point.frequency_hz,
                impedance_ohm=complex(point.impedance_real_ohm, point.impedance_imag_ohm),
            )
            for point in value.points
        ),
        source=value.source,
        calibration=value.calibration,
        reference_plane=value.reference_plane,
        feed_line=value.feed_line,
        notes=value.notes,
        session_id=value.session_id,
    )


def _measurement_session_to_domain(value: MeasurementSessionPayload) -> MeasurementSession:
    return MeasurementSession(
        id=value.id,
        name=value.name,
        created_at=value.created_at,
        design_id=value.design_id,
        location=value.location,
        conditions=value.conditions,
        notes=value.notes,
    )


def _journal_snapshot_to_domain(
    value: JournalDesignSnapshotPayload,
) -> JournalDesignSnapshot:
    return JournalDesignSnapshot(
        design_id=value.design_id,
        design_name=value.design_name,
        antenna_type=value.antenna_type,
        frequency_hz=value.frequency_hz,
        rows=tuple((label, row_value) for label, row_value in value.rows),
    )


def _journal_entry_to_domain(value: JournalEntryPayload) -> JournalEntry:
    return JournalEntry(
        id=value.id,
        created_at=value.created_at,
        title=value.title,
        kind=value.kind,
        body=value.body,
        design_id=value.design_id,
        snapshot=(
            _journal_snapshot_to_domain(value.snapshot) if value.snapshot is not None else None
        ),
        image_references=tuple(value.image_references),
    )


def _simulation_run_to_domain(value: SimulationRunPayload) -> SimulationRun:
    return SimulationRun(
        id=value.id,
        design_id=value.design_id,
        created_at=value.created_at,
        result=_simulation_result_to_domain(value.result),
        band_id=value.band_id,
        batch_id=value.batch_id,
    )


def simulation_run_from_payload(value: SimulationRunPayload) -> SimulationRun:
    """Convert one validated run payload into the immutable domain object."""

    return _simulation_run_to_domain(value)


def _band_plan_to_domain(value: BandPlanPayload) -> BandPlan:
    selections = []
    for selection in value.selections:
        band = amateur_band_by_id(selection.band_id)
        if band is None:
            raise ValueError(f"unknown amateur band: {selection.band_id}")
        selections.append(BandSelection(band, points=selection.points))
    return BandPlan(tuple(selections))


def _design_to_domain(value: DesignPayload) -> DesignVariant:
    parameters = _parameters_to_domain(value)
    saved_antenna = _antenna_to_domain(value.antenna)
    antenna = saved_antenna
    if isinstance(parameters, (YagiParameters, StackedYagiParameters)):
        # A Yagi or stack geometry is always derived from its element table.
        # Regenerate it so migrations that repair saved parameters cannot
        # leave stale wires behind, while preserving user loads and lines.
        generated = parameters.to_antenna(name=saved_antenna.name)
        managed_ids = {load.id for load in generated.loads}
        if isinstance(parameters, YagiParameters):
            managed_ids |= parameters.managed_load_ids
        preserved = tuple(load for load in saved_antenna.loads if load.id not in managed_ids)
        antenna = generated.with_loads(generated.loads + preserved)
        antenna = antenna.with_transmission_lines(saved_antenna.transmission_lines)
    return DesignVariant(
        id=value.id,
        name=value.name,
        antenna_type=value.antenna_type,
        parameters=parameters,
        antenna=antenna,
        provenance=(
            _provenance_to_domain(value.provenance) if value.provenance is not None else None
        ),
        band_plan=_band_plan_to_domain(value.band_plan) if value.band_plan is not None else None,
        optimization_summary=(
            _optimization_summary_to_domain(value.optimization_summary)
            if value.optimization_summary is not None
            else None
        ),
    )


def _construction_record_to_domain(
    value: ConstructionRecordPayload,
) -> ConstructionRecord:
    return ConstructionRecord(
        as_built_notes=value.as_built_notes,
        dimensions=tuple(
            AsBuiltDimension(
                id=dimension.id,
                label=dimension.label,
                design_value_m=dimension.design_value_m,
                actual_value_m=dimension.actual_value_m,
                notes=dimension.notes,
            )
            for dimension in value.dimensions
        ),
        checklist=tuple(
            ConstructionChecklistItem(key=item.key, checked=item.checked)
            for item in value.checklist
        ),
    )


def _bom_costs_to_domain(value: BomCostPayload) -> BomCostRecord:
    return BomCostRecord(
        currency=value.currency,
        lines=tuple(BomCostLine(key=line.key, unit_cost=line.unit_cost) for line in value.lines),
    )


def _site_ground_from_domain(value: SiteGroundProfile) -> SiteGroundPayload:
    return SiteGroundPayload(
        second_medium_relative_permittivity=value.second_medium_relative_permittivity,
        second_medium_conductivity_s_per_m=value.second_medium_conductivity_s_per_m,
        edge_distance_m=value.edge_distance_m,
        edge_shape=value.edge_shape,
        edge_height_m=value.edge_height_m,
        label=value.label,
        notes=value.notes,
    )


def _site_ground_to_domain(value: SiteGroundPayload) -> SiteGroundProfile:
    return SiteGroundProfile(
        second_medium_relative_permittivity=value.second_medium_relative_permittivity,
        second_medium_conductivity_s_per_m=value.second_medium_conductivity_s_per_m,
        edge_distance_m=value.edge_distance_m,
        edge_shape=value.edge_shape,
        edge_height_m=value.edge_height_m,
        label=value.label,
        notes=value.notes,
    )


def project_from_document(document: ProjectDocument) -> Project:
    return Project(
        id=document.project.id,
        name=document.project.name,
        description=document.project.description,
        created_at=document.project.created_at,
        updated_at=document.project.updated_at,
        designs=tuple(_design_to_domain(design) for design in document.project.designs),
        simulation_runs=tuple(
            _simulation_run_to_domain(run) for run in document.project.simulation_runs
        ),
        measurements=tuple(
            _measurement_to_domain(measurement) for measurement in document.project.measurements
        ),
        measurement_sessions=tuple(
            _measurement_session_to_domain(session)
            for session in document.project.measurement_sessions
        ),
        journal_entries=tuple(
            _journal_entry_to_domain(entry) for entry in document.project.journal_entries
        ),
        feed_line=(
            _feed_line_to_domain(document.project.feed_line) if document.project.feed_line else None
        ),
        matching_network=(
            _matching_network_to_domain(document.project.matching_network)
            if document.project.matching_network
            else None
        ),
        matching_network_position=document.project.matching_network_position,
        matching_network_design=(
            _matching_network_design_to_domain(document.project.matching_network_design)
            if document.project.matching_network_design
            else None
        ),
        balun_loss=(
            _balun_loss_to_domain(document.project.balun_loss)
            if document.project.balun_loss
            else None
        ),
        current_balun=document.project.current_balun,
        installation_profiles=tuple(
            _installation_profile_to_domain(profile)
            for profile in document.project.installation_profiles
        ),
        active_installation_profile_id=document.project.active_installation_profile_id,
        site_ground=(
            _site_ground_to_domain(document.project.site_ground)
            if document.project.site_ground
            else None
        ),
        construction_record=(
            _construction_record_to_domain(document.project.construction_record)
            if document.project.construction_record is not None
            else None
        ),
        bom_costs=(
            _bom_costs_to_domain(document.project.bom_costs)
            if document.project.bom_costs is not None
            else None
        ),
    )
