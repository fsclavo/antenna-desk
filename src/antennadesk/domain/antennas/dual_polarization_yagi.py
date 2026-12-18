# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Dual-polarization Yagi as a composed family.

The base Yagi is copied twice on a shared boom axis: horizontal elements along
y and vertical elements along z. The two copies are separated by a symmetric
longitudinal offset, so their element centers do not coincide. DP2 uses ideal
sources or the split-open inactive-port model; DP3 adds a two-port builder with
both driven elements continuous. The hybrid feed, feed lines, terminated port,
conductive boom, and CP optimizer are later slices. See ADR-0060 and ADR-0061.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from enum import StrEnum

from ..common import units
from ..common.units import ensure_non_negative, ensure_positive, wavelength_m
from ..environment.ground import FREE_SPACE, GroundModel
from .antenna import AntennaModel
from .feed import FeedPoint, Source
from .geometry import Point3D
from .matching_network import LNetwork, MatchingNetwork, PiNetwork, TNetwork
from .materials import ALUMINUM, ConductorMaterial
from .polarization import Polarization
from .wire import Wire
from .yagi import YagiMatchType, YagiParameters, nbs_five_element

ANTENNA_TYPE_DUAL_POLARIZATION_YAGI = "dual_polarization_yagi"
DUAL_POLARIZATION_DRIVEN_GAP_M = 0.02
DUAL_POLARIZATION_DEFAULT_SPACING_FACTOR = 0.025
DUAL_POLARIZATION_MIN_SPACING_FACTOR = 0.01
DUAL_POLARIZATION_MAX_SPACING_FACTOR = 0.10


class DualPolarizationMode(StrEnum):
    """User-selected polarization/feed mode."""

    H = "h"
    V = "v"
    RHCP = "rhcp"
    LHCP = "lhcp"
    CUSTOM = "custom"


class DualPolarizationFeedMode(StrEnum):
    """How the selected polarization is excited."""

    IDEAL = "ideal"
    BRANCH_LINE_HYBRID = "branch_line_hybrid"


@dataclass(frozen=True, slots=True)
class DualPolarizationFeed:
    """Ideal two-port source or branch-line quadrature-hybrid excitation.

    The branch-line hybrid is valid only for the RHCP/LHCP modes. Its two
    internal feed lines run from the hybrid outputs to the H/V antenna ports.
    A zero feed-line length means a direct connection. Per-port matching
    networks and ideal transformer ratios are at the antenna end. The isolated
    hybrid node is terminated in ``isolated_load_ohm``; zero means the system
    characteristic impedance. The two tolerance percentages bound the
    deterministic branch-length and branch-impedance corners; they are not
    direct phase/amplitude sliders.
    """

    mode: DualPolarizationFeedMode = DualPolarizationFeedMode.IDEAL
    design_frequency_hz: float = 0.0
    characteristic_impedance_ohm: float = 50.0
    branch_loss_db_per_100m: float = 0.0
    branch_velocity_factor: float = 1.0
    branch_length_tolerance_pct: float = 0.0
    branch_impedance_tolerance_pct: float = 0.0
    feed_line_lengths_m: tuple[float, float] = (0.0, 0.0)
    feed_line_velocity_factor: float = 1.0
    feed_line_loss_db_per_100m: float = 0.0
    level_matching_networks: tuple[MatchingNetwork | None, ...] = ()
    level_transformer_ratios: tuple[float, ...] = ()
    isolated_load_ohm: float = 0.0

    def __post_init__(self) -> None:
        object.__setattr__(self, "mode", DualPolarizationFeedMode(self.mode))
        if not math.isfinite(self.design_frequency_hz) or self.design_frequency_hz < 0.0:
            raise ValueError("design_frequency_hz must be finite and non-negative")
        ensure_positive(
            self.characteristic_impedance_ohm,
            name="characteristic_impedance_ohm",
        )
        ensure_non_negative(self.branch_loss_db_per_100m, name="branch_loss_db_per_100m")
        ensure_positive(self.branch_velocity_factor, name="branch_velocity_factor")
        if self.branch_velocity_factor > 1.0:
            raise ValueError("branch_velocity_factor must not exceed 1")
        for name, value in (
            ("branch_length_tolerance_pct", self.branch_length_tolerance_pct),
            ("branch_impedance_tolerance_pct", self.branch_impedance_tolerance_pct),
        ):
            if not math.isfinite(value) or not 0.0 <= value < 100.0:
                raise ValueError(f"{name} must be finite and between 0 and 100")
        if len(self.feed_line_lengths_m) != 2:
            raise ValueError("feed_line_lengths_m must contain the H and V lengths")
        for length_m in self.feed_line_lengths_m:
            ensure_non_negative(length_m, name="feed_line_lengths_m")
        ensure_positive(
            self.feed_line_velocity_factor,
            name="feed_line_velocity_factor",
        )
        if self.feed_line_velocity_factor > 1.0:
            raise ValueError("feed_line_velocity_factor must not exceed 1")
        ensure_non_negative(
            self.feed_line_loss_db_per_100m,
            name="feed_line_loss_db_per_100m",
        )
        if self.level_matching_networks and len(self.level_matching_networks) != 2:
            raise ValueError("level_matching_networks must contain the H and V entries")
        for network in self.level_matching_networks:
            if network is not None and not isinstance(network, (LNetwork, PiNetwork, TNetwork)):
                raise ValueError("per-port matching supports L, Pi, or T networks only")
        if self.level_transformer_ratios and len(self.level_transformer_ratios) != 2:
            raise ValueError("level_transformer_ratios must contain the H and V ratios")
        for ratio in self.level_transformer_ratios:
            ensure_positive(ratio, name="level_transformer_ratios")
            if not math.isfinite(ratio):
                raise ValueError("level_transformer_ratios must be finite")
        if not math.isfinite(self.isolated_load_ohm) or self.isolated_load_ohm < 0.0:
            raise ValueError("isolated_load_ohm must be finite and non-negative")

    def design_frequency_for(self, default_frequency_hz: float) -> float:
        """Return the declared hybrid design frequency or the antenna default."""

        if self.design_frequency_hz > 0.0:
            return self.design_frequency_hz
        return default_frequency_hz

    def matching_network_for_port(self, port_index: int) -> MatchingNetwork | None:
        if 0 <= port_index < len(self.level_matching_networks):
            return self.level_matching_networks[port_index]
        return None

    def transformer_ratio_for_port(self, port_index: int) -> float:
        if 0 <= port_index < len(self.level_transformer_ratios):
            return self.level_transformer_ratios[port_index]
        return 1.0

    def isolated_load_for(self, characteristic_impedance_ohm: float) -> float:
        if self.isolated_load_ohm > 0.0:
            return self.isolated_load_ohm
        return characteristic_impedance_ohm


@dataclass(frozen=True, slots=True)
class DualPolarizationYagiParameters:
    """Two identical Yagi copies on one shared boom.

    The base Yagi must be horizontal, straight-driven, untapered, and have a
    1:1 feed transform. Its mast/guy fields are interpreted once for the whole
    antenna. ``spacing_m`` is the center-to-center longitudinal separation of
    the two copies; each copy is offset by ``spacing_m / 2`` around the base
    element positions.
    """

    yagi: YagiParameters
    spacing_m: float
    mode: DualPolarizationMode = DualPolarizationMode.H
    custom_amplitude: float = 1.0
    custom_phase_deg: float = 0.0
    feed: DualPolarizationFeed = field(default_factory=DualPolarizationFeed)

    def __post_init__(self) -> None:
        object.__setattr__(self, "mode", DualPolarizationMode(self.mode))
        if not isinstance(self.feed, DualPolarizationFeed):
            raise TypeError("feed must be a DualPolarizationFeed")
        if self.feed.mode is DualPolarizationFeedMode.BRANCH_LINE_HYBRID and self.mode not in {
            DualPolarizationMode.RHCP,
            DualPolarizationMode.LHCP,
        }:
            raise ValueError("the branch-line hybrid feed requires RHCP or LHCP mode")
        if self.yagi.polarization is not Polarization.HORIZONTAL:
            raise ValueError(
                "the dual-polarization Yagi base must be horizontal; "
                "the family builds both copies itself"
            )
        if self.yagi.driven_folded:
            raise ValueError("DP2 supports straight driven elements only")
        if self.yagi.match_type is not YagiMatchType.NONE:
            raise ValueError("DP2 does not support a beta/hairpin or gamma match")
        if self.yagi.taper_tip_length_m > 0.0:
            raise ValueError("DP2 does not support tapered elements")
        if not math.isclose(self.yagi.transformer_ratio, 1.0, rel_tol=0.0, abs_tol=1e-12):
            raise ValueError("DP2 does not support a base-Yagi feed transformer")
        ensure_positive(self.spacing_m, name="spacing_m")
        minimum = DUAL_POLARIZATION_MIN_SPACING_FACTOR * self.wavelength_m
        maximum = DUAL_POLARIZATION_MAX_SPACING_FACTOR * self.wavelength_m
        if self.spacing_m < minimum:
            raise ValueError(
                f"spacing_m must be at least {minimum:.4f} m "
                f"({DUAL_POLARIZATION_MIN_SPACING_FACTOR:g} wavelength)"
            )
        if self.spacing_m > maximum:
            raise ValueError(
                f"spacing_m must be at most {maximum:.4f} m "
                f"({DUAL_POLARIZATION_MAX_SPACING_FACTOR:g} wavelength)"
            )
        largest_radius = max(element.radius_m for element in self.yagi.elements)
        if self.spacing_m <= 2.0 * largest_radius:
            raise ValueError("spacing_m must exceed twice the largest element radius")
        ensure_positive(self.custom_amplitude, name="custom_amplitude")
        if not math.isfinite(self.custom_phase_deg):
            raise ValueError("custom_phase_deg must be finite")
        object.__setattr__(
            self,
            "custom_phase_deg",
            units.normalize_azimuth_degrees(self.custom_phase_deg),
        )
        if self.lowest_tip_m <= 0.0:
            raise ValueError(
                "vertical-polarization elements would extend below ground; "
                "increase the base Yagi height"
            )

    @property
    def template_name(self) -> str:
        return "Dual-polarization Yagi"

    @property
    def frequency_hz(self) -> float:
        return self.yagi.frequency_hz

    @property
    def height_m(self) -> float:
        return self.yagi.height_m

    @property
    def azimuth_deg(self) -> float:
        return self.yagi.azimuth_deg

    @property
    def material(self) -> ConductorMaterial:
        return self.yagi.material

    @property
    def ground(self) -> GroundModel:
        return self.yagi.ground

    @property
    def wavelength_m(self) -> float:
        return self.yagi.wavelength_m

    @property
    def element_span_m(self) -> float:
        return max(element.length_m for element in self.yagi.elements)

    @property
    def boom_length_m(self) -> float:
        return max(element.position_m for element in self.yagi.elements)

    @property
    def boom_envelope_m(self) -> float:
        """Boom length including the longitudinal polarization offset."""

        return self.boom_length_m + self.spacing_m

    @property
    def lowest_tip_m(self) -> float:
        return self.height_m - self.element_span_m / 2.0

    @property
    def highest_tip_m(self) -> float:
        return self.height_m + self.element_span_m / 2.0

    @property
    def is_circular(self) -> bool:
        return self.mode in {DualPolarizationMode.RHCP, DualPolarizationMode.LHCP}

    @property
    def uses_hybrid_feed(self) -> bool:
        return self.feed.mode is DualPolarizationFeedMode.BRANCH_LINE_HYBRID

    @property
    def hybrid_design_frequency_hz(self) -> float:
        return self.feed.design_frequency_for(self.frequency_hz)

    @property
    def hybrid_arm_length_m(self) -> float:
        return (
            299_792_458.0 / self.hybrid_design_frequency_hz / 4.0 * self.feed.branch_velocity_factor
        )

    @property
    def hybrid_series_impedance_ohm(self) -> float:
        return self.feed.characteristic_impedance_ohm / math.sqrt(2.0)

    @property
    def hybrid_shunt_impedance_ohm(self) -> float:
        return self.feed.characteristic_impedance_ohm

    @property
    def primary_polarization(self) -> Polarization:
        if self.mode is DualPolarizationMode.V:
            return Polarization.VERTICAL
        return Polarization.HORIZONTAL

    @property
    def inactive_polarization(self) -> Polarization | None:
        if self.mode is DualPolarizationMode.H:
            return Polarization.VERTICAL
        if self.mode is DualPolarizationMode.V:
            return Polarization.HORIZONTAL
        return None

    @property
    def vertical_amplitude(self) -> float:
        if self.mode is DualPolarizationMode.CUSTOM:
            return self.custom_amplitude
        return 1.0

    @property
    def vertical_phase_deg(self) -> float:
        if self.mode is DualPolarizationMode.LHCP:
            return 90.0
        if self.mode is DualPolarizationMode.RHCP:
            return -90.0
        if self.mode is DualPolarizationMode.CUSTOM:
            return self.custom_phase_deg
        return 0.0

    def to_two_port_antenna(self, *, name: str | None = None) -> AntennaModel:
        """Build the two-port antenna used by the hybrid Y-matrix solve.

        Both driven elements remain continuous and both ports are present,
        independent of the display/feed mode. The vertical source is a port
        marker; the Y-matrix extractor replaces both amplitudes with its own
        drive pattern.
        """

        base = self.yagi.to_antenna(include_support=False)
        horizontal = tuple(
            _shift(_rename(wire, "H"), dx_m=-self.spacing_m / 2.0) for wire in base.wires
        )
        vertical = tuple(
            _shift(
                _rename(
                    _rotate_about_boom(wire, axis_z_m=self.yagi.height_m),
                    "V",
                ),
                dx_m=self.spacing_m / 2.0,
            )
            for wire in base.wires
        )
        driven_id = base.feed.wire_id
        driven = next(wire for wire in base.wires if wire.id == driven_id)
        support = tuple(
            _shift(wire, dx_m=-self.spacing_m / 2.0) for wire in self.yagi.support_wires()
        )
        return AntennaModel(
            name=name or f"{self.template_name} (two-port)",
            design_frequency_hz=base.design_frequency_hz,
            wires=(*horizontal, *vertical, *support),
            feed=FeedPoint(
                wire_id=f"H-{driven_id}",
                offset_m=driven.length_m / 2.0,
            ),
            environment=base.environment,
            sources=(
                Source(
                    wire_id=f"V-{driven_id}",
                    offset_m=driven.length_m / 2.0,
                    amplitude=1.0,
                    phase_deg=0.0,
                ),
            ),
        )

    def to_antenna(self, *, name: str | None = None) -> AntennaModel:
        if self.uses_hybrid_feed:
            return self.to_two_port_antenna(name=name or self.template_name)
        base = self.yagi.to_antenna(include_support=False)
        horizontal = tuple(
            _shift(_rename(wire, "H"), dx_m=-self.spacing_m / 2.0) for wire in base.wires
        )
        vertical = tuple(
            _shift(
                _rename(
                    _rotate_about_boom(wire, axis_z_m=self.yagi.height_m),
                    "V",
                ),
                dx_m=self.spacing_m / 2.0,
            )
            for wire in base.wires
        )
        driven_id = base.feed.wire_id
        driven = next(wire for wire in base.wires if wire.id == driven_id)

        if self.mode is DualPolarizationMode.H:
            active = horizontal
            inactive = _split_open_driven(vertical, prefix="V", driven_id=driven_id)
            wires = (*active, *inactive)
            feed = FeedPoint(
                wire_id=f"H-{driven_id}",
                offset_m=driven.length_m / 2.0,
            )
            sources: tuple[Source, ...] = ()
        elif self.mode is DualPolarizationMode.V:
            active = vertical
            inactive = _split_open_driven(horizontal, prefix="H", driven_id=driven_id)
            wires = (*inactive, *active)
            feed = FeedPoint(
                wire_id=f"V-{driven_id}",
                offset_m=driven.length_m / 2.0,
            )
            sources = ()
        else:
            wires = (*horizontal, *vertical)
            feed = FeedPoint(
                wire_id=f"H-{driven_id}",
                offset_m=driven.length_m / 2.0,
            )
            sources = (
                Source(
                    wire_id=f"V-{driven_id}",
                    offset_m=driven.length_m / 2.0,
                    amplitude=self.vertical_amplitude,
                    phase_deg=self.vertical_phase_deg,
                ),
            )

        support = tuple(
            _shift(wire, dx_m=-self.spacing_m / 2.0) for wire in self.yagi.support_wires()
        )
        return AntennaModel(
            name=name or self.template_name,
            design_frequency_hz=base.design_frequency_hz,
            wires=(*wires, *support),
            feed=feed,
            environment=base.environment,
            sources=sources,
        )


def dual_polarization_yagi_parameters(
    *,
    frequency_hz: float = 145_000_000.0,
    height_m: float = 12.0,
    spacing_m: float | None = None,
    mode: DualPolarizationMode = DualPolarizationMode.H,
    azimuth_deg: float = 0.0,
    material: ConductorMaterial = ALUMINUM,
    ground: GroundModel = FREE_SPACE,
    radius_m: float | None = None,
    custom_amplitude: float = 1.0,
    custom_phase_deg: float = 0.0,
    feed: DualPolarizationFeed | None = None,
) -> DualPolarizationYagiParameters:
    """Return the NBS five-element crossed Yagi starting design.

    The default longitudinal offset is 0.025 wavelength (5.1 cm at 2 m), the
    DP1 spike's practical AR/clearance compromise. This is a starting geometry,
    not a validated CP design.
    """

    yagi = nbs_five_element(
        frequency_hz=frequency_hz,
        height_m=height_m,
        azimuth_deg=azimuth_deg,
        polarization=Polarization.HORIZONTAL,
        material=material,
        ground=ground,
        radius_m=radius_m,
    )
    spacing = (
        DUAL_POLARIZATION_DEFAULT_SPACING_FACTOR * wavelength_m(frequency_hz)
        if spacing_m is None
        else spacing_m
    )
    return DualPolarizationYagiParameters(
        yagi=yagi,
        spacing_m=spacing,
        mode=mode,
        custom_amplitude=custom_amplitude,
        custom_phase_deg=custom_phase_deg,
        feed=feed or DualPolarizationFeed(),
    )


def _rename(wire: Wire, prefix: str) -> Wire:
    return Wire(
        id=f"{prefix}-{wire.id}",
        start=wire.start,
        end=wire.end,
        radius_m=wire.radius_m,
        material=wire.material,
    )


def _shift(wire: Wire, *, dx_m: float) -> Wire:
    return Wire(
        id=wire.id,
        start=Point3D(
            x_m=wire.start.x_m + dx_m,
            y_m=wire.start.y_m,
            z_m=wire.start.z_m,
        ),
        end=Point3D(
            x_m=wire.end.x_m + dx_m,
            y_m=wire.end.y_m,
            z_m=wire.end.z_m,
        ),
        radius_m=wire.radius_m,
        material=wire.material,
    )


def _rotate_about_boom(wire: Wire, *, axis_z_m: float) -> Wire:
    """Rotate a horizontal element 90 degrees around the boom (x) axis."""

    return Wire(
        id=wire.id,
        start=Point3D(
            x_m=wire.start.x_m,
            y_m=-(wire.start.z_m - axis_z_m),
            z_m=axis_z_m + wire.start.y_m,
        ),
        end=Point3D(
            x_m=wire.end.x_m,
            y_m=-(wire.end.z_m - axis_z_m),
            z_m=axis_z_m + wire.end.y_m,
        ),
        radius_m=wire.radius_m,
        material=wire.material,
    )


def _split_open_driven(
    wires: tuple[Wire, ...],
    *,
    prefix: str,
    driven_id: str,
) -> tuple[Wire, ...]:
    """Replace the inactive driven element with two open half-elements."""

    target = f"{prefix}-{driven_id}"
    result: list[Wire] = []
    for wire in wires:
        if wire.id != target:
            result.append(wire)
            continue
        horizontal = abs(wire.end.y_m - wire.start.y_m) > abs(wire.end.z_m - wire.start.z_m)
        half = wire.length_m / 2.0
        gap = DUAL_POLARIZATION_DRIVEN_GAP_M / 2.0
        if horizontal:
            left_end = Point3D(
                x_m=wire.start.x_m,
                y_m=wire.start.y_m + half - gap,
                z_m=wire.start.z_m,
            )
            right_start = Point3D(
                x_m=wire.start.x_m,
                y_m=wire.start.y_m + half + gap,
                z_m=wire.start.z_m,
            )
        else:
            left_end = Point3D(
                x_m=wire.start.x_m,
                y_m=wire.start.y_m,
                z_m=wire.start.z_m + half - gap,
            )
            right_start = Point3D(
                x_m=wire.start.x_m,
                y_m=wire.start.y_m,
                z_m=wire.start.z_m + half + gap,
            )
        result.extend(
            (
                Wire(
                    id=f"{wire.id}-left",
                    start=wire.start,
                    end=left_end,
                    radius_m=wire.radius_m,
                    material=wire.material,
                ),
                Wire(
                    id=f"{wire.id}-right",
                    start=right_start,
                    end=wire.end,
                    radius_m=wire.radius_m,
                    material=wire.material,
                ),
            )
        )
    return tuple(result)
