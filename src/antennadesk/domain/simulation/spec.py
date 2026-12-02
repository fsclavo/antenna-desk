# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Simulation specification."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from enum import StrEnum

from ..antennas.balun import BalunLoss
from ..antennas.feed_line import FeedLine
from ..antennas.matching_network import (
    LNetwork,
    MatchingNetwork,
    MatchingNetworkOrigin,
    MatchingNetworkPosition,
    PiNetwork,
    TNetwork,
)
from ..common.units import ensure_positive
from ..environment.site_ground import SiteGroundProfile
from .far_field import FarFieldRequest
from .frequency import FrequencyPlan
from .segmentation import SegmentationPolicy

DEFAULT_TIMEOUT_S = 180.0
MAX_TIMEOUT_S = 3_600.0


class FeedNetworkKind(StrEnum):
    """The bounded feed-network model attached to a simulation spec."""

    WILKINSON = "wilkinson"
    BRANCH_LINE_HYBRID = "branch_line_hybrid"


@dataclass(frozen=True, slots=True)
class FeedNetworkSpec:
    """A feed network solved by the N-port circuit solver."""

    kind: FeedNetworkKind
    design_frequency_hz: float
    port_count: int
    feed_line_lengths_m: tuple[float, ...]
    feed_line_impedance_ohm: float
    velocity_factor: float
    splitter_excess_loss_db: float = 0.0
    line_loss_db_per_100m: float = 0.0
    level_matching_networks: tuple[MatchingNetwork | None, ...] = ()
    level_transformer_ratios: tuple[float, ...] = ()
    branch_impedance_tolerance_pct: float = 0.0
    isolation_resistor_tolerance_pct: float = 0.0
    branch_loss_db_per_100m: float = 0.0
    isolation_resistor_inductance_h: float = 0.0
    isolation_resistor_capacitance_f: float = 0.0
    branch_velocity_factor: float = 1.0
    isolated_load_ohm: float = 0.0

    def __post_init__(self) -> None:
        object.__setattr__(self, "kind", FeedNetworkKind(self.kind))
        ensure_positive(self.design_frequency_hz, name="design_frequency_hz")
        if self.port_count < 2:
            raise ValueError("feed_network port_count must be at least 2")
        if self.kind is FeedNetworkKind.BRANCH_LINE_HYBRID and self.port_count != 2:
            raise ValueError("the branch-line hybrid needs exactly two antenna ports")
        if len(self.feed_line_lengths_m) != self.port_count:
            raise ValueError("feed_line_lengths_m must have one length per port")
        for length_m in self.feed_line_lengths_m:
            if self.kind is FeedNetworkKind.BRANCH_LINE_HYBRID:
                if not math.isfinite(length_m) or length_m < 0.0:
                    raise ValueError("feed_line_lengths_m must be finite and non-negative")
            else:
                ensure_positive(length_m, name="feed_line_lengths_m")
        ensure_positive(self.feed_line_impedance_ohm, name="feed_line_impedance_ohm")
        ensure_positive(self.velocity_factor, name="velocity_factor")
        if self.velocity_factor > 1.0:
            raise ValueError("velocity_factor must not exceed 1")
        ensure_positive(self.branch_velocity_factor, name="branch_velocity_factor")
        if self.branch_velocity_factor > 1.0:
            raise ValueError("branch_velocity_factor must not exceed 1")
        if not math.isfinite(self.isolated_load_ohm) or self.isolated_load_ohm < 0.0:
            raise ValueError("isolated_load_ohm must be finite and non-negative")
        for name, value in (
            ("splitter_excess_loss_db", self.splitter_excess_loss_db),
            ("line_loss_db_per_100m", self.line_loss_db_per_100m),
        ):
            if not math.isfinite(value) or value < 0.0:
                raise ValueError(f"{name} must be finite and non-negative")
        if self.level_matching_networks and len(self.level_matching_networks) != self.port_count:
            raise ValueError("level_matching_networks must have one entry per port")
        for network in self.level_matching_networks:
            if network is not None and not isinstance(network, (LNetwork, PiNetwork, TNetwork)):
                raise ValueError("per-level matching supports L, Pi, or T networks only")
        if self.level_transformer_ratios and len(self.level_transformer_ratios) != self.port_count:
            raise ValueError("level_transformer_ratios must have one entry per port")
        for ratio in self.level_transformer_ratios:
            if not math.isfinite(ratio) or ratio <= 0.0:
                raise ValueError("level_transformer_ratios must be positive and finite")
        for name, value in (
            ("branch_impedance_tolerance_pct", self.branch_impedance_tolerance_pct),
            ("isolation_resistor_tolerance_pct", self.isolation_resistor_tolerance_pct),
        ):
            if not math.isfinite(value) or not 0.0 <= value < 100.0:
                raise ValueError(f"{name} must be finite and between 0 and 100")
        if not math.isfinite(self.branch_loss_db_per_100m) or self.branch_loss_db_per_100m < 0.0:
            raise ValueError("branch_loss_db_per_100m must be finite and non-negative")

    def level_matching_network_for_level(self, level_index: int) -> MatchingNetwork | None:
        if 0 <= level_index < len(self.level_matching_networks):
            return self.level_matching_networks[level_index]
        return None

    def level_transformer_ratio_for_level(self, level_index: int) -> float:
        if 0 <= level_index < len(self.level_transformer_ratios):
            return self.level_transformer_ratios[level_index]
        return 1.0


@dataclass(frozen=True, slots=True)
class SimulationSpec:
    """Immutable simulation configuration for a model snapshot."""

    frequency_plan: FrequencyPlan
    segmentation: SegmentationPolicy = field(default_factory=SegmentationPolicy)
    reference_impedance_ohm: float = 50.0
    extended_thin_wire_kernel: bool = False
    include_conductor_losses: bool = True
    far_field: FarFieldRequest = field(default_factory=FarFieldRequest)
    pattern_frequencies_hz: tuple[float, ...] = ()
    feed_line: FeedLine | None = None
    matching_network: MatchingNetwork | None = None
    matching_network_position: MatchingNetworkPosition = MatchingNetworkPosition.FEEDPOINT
    matching_network_override: bool = False
    matching_network_origin: MatchingNetworkOrigin = field(
        default=MatchingNetworkOrigin.NONE,
        compare=False,
    )
    balun_loss: BalunLoss | None = None
    transformer_loss: BalunLoss | None = None
    feed_transformer_ratio: float = 1.0
    feed_network_loss_db: float = 0.0
    feed_network_line_loss_db_per_100m: float = 0.0
    co_simulate_feed_network: bool = False
    feed_network: FeedNetworkSpec | None = None
    site_ground: SiteGroundProfile | None = None
    timeout_s: float = DEFAULT_TIMEOUT_S

    def __post_init__(self) -> None:
        ensure_positive(self.reference_impedance_ohm, name="reference_impedance_ohm")
        ensure_positive(self.feed_transformer_ratio, name="feed_transformer_ratio")
        for name, value in (
            ("feed_network_loss_db", self.feed_network_loss_db),
            (
                "feed_network_line_loss_db_per_100m",
                self.feed_network_line_loss_db_per_100m,
            ),
        ):
            if not math.isfinite(value) or value < 0.0:
                raise ValueError(f"{name} must be finite and non-negative")
        ensure_positive(self.timeout_s, name="timeout_s")
        if self.feed_network is not None and self.co_simulate_feed_network:
            raise ValueError("feed_network and co_simulate_feed_network are mutually exclusive")
        object.__setattr__(
            self,
            "matching_network_position",
            MatchingNetworkPosition(self.matching_network_position),
        )
        object.__setattr__(
            self,
            "matching_network_origin",
            MatchingNetworkOrigin(self.matching_network_origin),
        )
        if self.timeout_s > MAX_TIMEOUT_S:
            raise ValueError(f"timeout_s must not exceed {MAX_TIMEOUT_S}")
        object.__setattr__(
            self,
            "pattern_frequencies_hz",
            self._snapped_pattern_frequencies(),
        )

    def _snapped_pattern_frequencies(self) -> tuple[float, ...]:
        requested = tuple(float(value) for value in self.pattern_frequencies_hz)
        if not requested:
            return ()
        plan = self.frequency_plan
        snapped: set[float] = set()
        for frequency_hz in requested:
            ensure_positive(frequency_hz, name="pattern frequency")
            if plan.count == 1:
                if abs(frequency_hz - plan.start_hz) > 1e-6:
                    raise ValueError("pattern frequency must match the single-frequency plan")
                snapped.add(plan.start_hz)
                continue
            index = round((frequency_hz - plan.start_hz) / plan.step_hz)
            if index < 0 or index >= plan.count:
                raise ValueError("pattern frequency is outside the frequency plan")
            snapped.add(plan.start_hz + index * plan.step_hz)
        return tuple(sorted(snapped))
