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
from dataclasses import dataclass
from enum import StrEnum

from ..common import units
from ..common.units import ensure_positive, wavelength_m
from ..environment.ground import FREE_SPACE, GroundModel
from .antenna import AntennaModel
from .feed import FeedPoint, Source
from .geometry import Point3D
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

    def __post_init__(self) -> None:
        object.__setattr__(self, "mode", DualPolarizationMode(self.mode))
        if self.yagi.polarization is not Polarization.HORIZONTAL:
            raise ValueError(
                "the dual-polarization Yagi base must be horizontal; "
                "the family builds both copies itself"
            )
        if self.yagi.driven_folded:
            raise ValueError("DP2 supports straight driven elements only")
        if self.yagi.match_type is not YagiMatchType.NONE:
            raise ValueError("DP2 does not support a beta/hairpin match")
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
