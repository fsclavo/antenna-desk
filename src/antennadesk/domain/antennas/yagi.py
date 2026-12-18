# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Parametric Yagi-Uda geometry generated as an editable custom-wire design."""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from enum import StrEnum

from ..common import units
from ..common.units import ensure_non_negative, ensure_positive
from ..common.validation import Diagnostic, Severity
from ..environment.ground import FREE_SPACE, GroundModel
from ..simulation.solver import SolverRequirement
from ..simulation.spec import SimulationSpec
from .antenna import AntennaModel
from .custom import CustomAntennaParameters
from .feed import FeedPoint
from .geometry import Point3D
from .geometry_checks import wire_pair_issues
from .load import SeriesLoad
from .materials import ALUMINUM, COPPER, ConductorMaterial
from .polarization import Polarization
from .wire import Wire

YAGI_ELEMENT_ID_PREFIX = "element"
ANTENNA_TYPE_YAGI = "yagi"
YAGI_ELEMENT_LENGTH_MIN_FACTOR = 0.35
YAGI_ELEMENT_LENGTH_MAX_FACTOR = 0.65
# A design outside this much wider envelope is treated as a different antenna
# accidentally paired with the current frequency, not as a deliberate design.
YAGI_GROSS_LENGTH_MIN_FACTOR = 0.20
YAGI_GROSS_LENGTH_MAX_FACTOR = 0.80
YAGI_FOLDED_REFERENCE_TRANSFORMER_RATIO = 4.0
# Gamma-match wire/load identifiers are family-owned and stable for the
# canonical model, persistence, reports, and future scene/report slices.
YAGI_GAMMA_ROD_WIRE_ID = "gamma-rod"
YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID = "gamma-connector-center"
YAGI_GAMMA_CONNECTOR_FAR_WIRE_ID = "gamma-connector-far"
YAGI_GAMMA_CAPACITOR_LOAD_ID = "gamma-capacitor"
# Starting gamma fields are heuristic construction values, not a published
# reference. The Cebik comparator lives in the GM1 spike and ADR-0069.
YAGI_DEFAULT_MATCH_ROD_DIAMETER_M = 0.01
YAGI_DEFAULT_MATCH_CAPACITANCE_F = 50e-12
# Fixed junction-aligned gamma segmentation baseline from ADR-0069. These are
# solver-layout choices, not electromagnetic references.
YAGI_GAMMA_DRIVEN_HALF_SEGMENTS = 50
YAGI_GAMMA_ROD_SEGMENTS = 10
YAGI_GAMMA_CONNECTOR_SEGMENTS = 3
YAGI_GAMMA_REFLECTOR_SEGMENTS = 100


def _yagi_rotation(azimuth_deg: float) -> tuple[float, float]:
    angle = units.degrees_to_radians(azimuth_deg)
    return math.cos(angle), math.sin(angle)


def _rotate_yagi_point(local: Point3D, cos_angle: float, sin_angle: float) -> Point3D:
    return Point3D(
        x_m=local.x_m * cos_angle - local.y_m * sin_angle,
        y_m=local.x_m * sin_angle + local.y_m * cos_angle,
        z_m=local.z_m,
    )


class YagiMatchType(StrEnum):
    NONE = "none"
    BETA_HAIRPIN = "beta_hairpin"
    GAMMA = "gamma"


@dataclass(frozen=True, slots=True)
class YagiElement:
    """One straight element placed along the boom.

    ``position_m`` is measured from the reflector toward the directors.
    ``length_m`` is the full tip-to-tip element length.
    """

    position_m: float
    length_m: float
    radius_m: float

    def __post_init__(self) -> None:
        ensure_non_negative(self.position_m, name="position_m")
        ensure_positive(self.length_m, name="length_m")
        ensure_positive(self.radius_m, name="radius_m")


def _gamma_wire_specs(
    *,
    driven_number: int,
    element: YagiElement,
    height_m: float,
    polarization: Polarization,
    match_length_m: float,
    match_spacing_m: float,
    element_radius_m: float,
    rod_radius_m: float,
) -> tuple[tuple[str, Point3D, Point3D, float], ...]:
    """Return local gamma wire ids/endpoints/radii for one driven element."""

    prefix = f"{YAGI_ELEMENT_ID_PREFIX}-{driven_number}"
    half_length = element.length_m / 2.0

    def element_point(along_m: float) -> Point3D:
        if polarization is Polarization.HORIZONTAL:
            return Point3D(element.position_m, along_m, height_m)
        return Point3D(element.position_m, 0.0, height_m + along_m)

    def rod_point(along_m: float) -> Point3D:
        x_m = element.position_m + match_spacing_m
        if polarization is Polarization.HORIZONTAL:
            return Point3D(x_m, along_m, height_m)
        return Point3D(x_m, 0.0, height_m + along_m)

    return (
        (
            f"{prefix}-left",
            element_point(-half_length),
            element_point(0.0),
            element_radius_m,
        ),
        (
            f"{prefix}-gamma-inner",
            element_point(0.0),
            element_point(match_length_m),
            element_radius_m,
        ),
        (
            f"{prefix}-gamma-outer",
            element_point(match_length_m),
            element_point(half_length),
            element_radius_m,
        ),
        (
            YAGI_GAMMA_ROD_WIRE_ID,
            rod_point(0.0),
            rod_point(match_length_m),
            rod_radius_m,
        ),
        (
            YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID,
            element_point(0.0),
            rod_point(0.0),
            element_radius_m,
        ),
        (
            YAGI_GAMMA_CONNECTOR_FAR_WIRE_ID,
            element_point(match_length_m),
            rod_point(match_length_m),
            element_radius_m,
        ),
    )


def _gamma_driven_number(model: AntennaModel) -> int | None:
    suffix = "-gamma-inner"
    prefix = f"{YAGI_ELEMENT_ID_PREFIX}-"
    for wire in model.wires:
        if wire.id.startswith(prefix) and wire.id.endswith(suffix):
            number = wire.id[len(prefix) : -len(suffix)]
            if number.isdigit():
                return int(number)
    return None


def _gamma_wire_ids(driven_number: int) -> tuple[str, str, str, str, str, str]:
    prefix = f"{YAGI_ELEMENT_ID_PREFIX}-{driven_number}"
    return (
        f"{prefix}-left",
        f"{prefix}-gamma-inner",
        f"{prefix}-gamma-outer",
        YAGI_GAMMA_ROD_WIRE_ID,
        YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID,
        YAGI_GAMMA_CONNECTOR_FAR_WIRE_ID,
    )


def yagi_gamma_segmentation_overrides(
    model: AntennaModel,
) -> tuple[tuple[str, int], ...]:
    """Return fixed junction-aligned gamma segment counts for ``model``.

    The driven element is split into 50 segments on the centre side and 50 on
    the gamma-tap side, with the inner/outer split following the rod position.
    The rod uses 10 segments, both connectors use 3 (odd, middle feed segment),
    and a modeled reflector uses 100. The result is ordered like the model's
    wire list so downstream specs stay deterministic.
    """

    driven_number = _gamma_driven_number(model)
    if driven_number is None:
        return ()
    left_id, inner_id, outer_id, rod_id, center_id, far_id = _gamma_wire_ids(driven_number)
    wires_by_id = {wire.id: wire for wire in model.wires}
    try:
        left = wires_by_id[left_id]
        inner = wires_by_id[inner_id]
        if outer_id not in wires_by_id:
            return ()
    except KeyError:
        return ()
    if left.length_m <= 0.0:
        return ()
    half_segments = YAGI_GAMMA_DRIVEN_HALF_SEGMENTS
    ratio = inner.length_m / left.length_m
    inner_segments = max(1, min(half_segments - 1, math.ceil(half_segments * ratio - 1e-12)))
    counts: dict[str, int] = {
        left_id: half_segments,
        inner_id: inner_segments,
        outer_id: half_segments - inner_segments,
        rod_id: YAGI_GAMMA_ROD_SEGMENTS,
        center_id: YAGI_GAMMA_CONNECTOR_SEGMENTS,
        far_id: YAGI_GAMMA_CONNECTOR_SEGMENTS,
    }
    reflector_id = f"{YAGI_ELEMENT_ID_PREFIX}-1"
    if driven_number != 1 and reflector_id in wires_by_id:
        counts[reflector_id] = YAGI_GAMMA_REFLECTOR_SEGMENTS
    return tuple((wire.id, counts[wire.id]) for wire in model.wires if wire.id in counts)


def validate_yagi_gamma_segmentation(
    model: AntennaModel,
    spec: SimulationSpec,
) -> tuple[Diagnostic, ...]:
    """Return errors when a gamma model lacks its explicit segmentation contract."""

    diagnostics: list[Diagnostic] = []
    driven_number = _gamma_driven_number(model)
    if driven_number is None:
        return (
            Diagnostic(
                code="segmentation.gamma_override_missing",
                severity=Severity.ERROR,
                message=(
                    "the gamma match driven-element wires are incomplete; "
                    "explicit junction-aligned segmentation is required"
                ),
                field="segmentation.wire_segments",
            ),
        )
    left_id, inner_id, outer_id, rod_id, center_id, far_id = _gamma_wire_ids(driven_number)
    wires_by_id = {wire.id: wire for wire in model.wires}
    required_ids = (left_id, inner_id, outer_id, rod_id, center_id, far_id)
    if any(wire_id not in wires_by_id for wire_id in required_ids):
        return (
            Diagnostic(
                code="segmentation.gamma_override_missing",
                severity=Severity.ERROR,
                message=(
                    "the gamma match assembly wires are incomplete; "
                    "explicit junction-aligned segmentation is required"
                ),
                field="segmentation.wire_segments",
            ),
        )
    overrides = dict(spec.segmentation.wire_segments)
    for wire_id in required_ids:
        if wire_id not in overrides:
            diagnostics.append(
                Diagnostic(
                    code="segmentation.gamma_override_missing",
                    severity=Severity.ERROR,
                    message=(
                        f"wire {wire_id} needs an explicit wire_segments override for "
                        "the gamma match; generic Yagi segmentation is not allowed"
                    ),
                    field="segmentation.wire_segments",
                )
            )
    center_count = overrides.get(center_id)
    far_count = overrides.get(far_id)
    if center_count is not None and far_count is not None:
        if center_count % 2 == 0 or far_count % 2 == 0:
            diagnostics.append(
                Diagnostic(
                    code="segmentation.gamma_connector_invalid",
                    severity=Severity.ERROR,
                    message=(
                        "gamma connector segment counts must be odd so the source "
                        "and capacitor land on the middle segment"
                    ),
                    field="segmentation.wire_segments",
                )
            )
        elif center_count != far_count:
            diagnostics.append(
                Diagnostic(
                    code="segmentation.gamma_connector_invalid",
                    severity=Severity.ERROR,
                    message=(
                        "gamma center and far connectors must use the same segment "
                        "count to stay aligned at their taps"
                    ),
                    field="segmentation.wire_segments",
                )
            )
    if center_count is not None and center_count > 0:
        connector = wires_by_id[center_id]
        segment_length = connector.length_m / center_count
        middle_segment = (center_count + 1) // 2
        middle_center = (middle_segment - 0.5) * segment_length

        def local_segment(offset_m: float) -> int:
            index = min(max(int(offset_m / segment_length), 0), center_count - 1)
            return index + 1

        feed = model.feed
        if feed.wire_id != center_id:
            diagnostics.append(
                Diagnostic(
                    code="segmentation.gamma_feed_alignment",
                    severity=Severity.ERROR,
                    message="the gamma primary feed must be on gamma-connector-center",
                    field="feed.wire_id",
                )
            )
        elif (
            local_segment(feed.offset_m) != middle_segment
            or abs(feed.offset_m - middle_center) > 0.05 * segment_length
        ):
            diagnostics.append(
                Diagnostic(
                    code="segmentation.gamma_feed_alignment",
                    severity=Severity.ERROR,
                    message=(
                        "the gamma primary feed must land on the middle segment of "
                        "gamma-connector-center"
                    ),
                    field="feed.offset_m",
                )
            )
        capacitor = next(
            (load for load in model.loads if load.id == YAGI_GAMMA_CAPACITOR_LOAD_ID),
            None,
        )
        if capacitor is None or capacitor.wire_id != center_id:
            diagnostics.append(
                Diagnostic(
                    code="segmentation.gamma_feed_alignment",
                    severity=Severity.ERROR,
                    message=(
                        "the gamma series capacitor must be on gamma-connector-center "
                        "at the feed offset"
                    ),
                    field="loads",
                )
            )
        elif (
            local_segment(capacitor.offset_m) != middle_segment
            or abs(capacitor.offset_m - feed.offset_m) > 1e-9
        ):
            diagnostics.append(
                Diagnostic(
                    code="segmentation.gamma_feed_alignment",
                    severity=Severity.ERROR,
                    message=(
                        "the gamma series capacitor must share the middle-segment "
                        "offset of the primary feed"
                    ),
                    field="loads",
                )
            )
    return tuple(diagnostics)


@dataclass(frozen=True, slots=True)
class YagiParameters:
    """A Yagi-Uda geometry with arbitrary element lengths and spacings.

    ``transformer_ratio`` is the ideal feed transformer applied by the
    simulation link budget when ``driven_folded`` is enabled.  It is not part of
    the NEC geometry.  A 4:1 transformer is the common choice for a folded
    driven element; 1.0 means no transformation.

    ``match_type`` selects no match, a beta/hairpin stub, or a gamma match.
    For a beta/hairpin, ``match_length_m`` is the stub length and
    ``match_spacing_m`` is the driven-element gap. For a gamma match,
    ``match_length_m`` is the gamma rod length and ``match_spacing_m`` is the
    driven-element centre-to-centre spacing to the rod; ``match_rod_diameter_m``
    and ``match_capacitance_f`` are the rod diameter and series capacitor. All
    fields remain positive and are ignored by the other match types.
    """

    frequency_hz: float
    elements: tuple[YagiElement, ...]
    height_m: float
    taper_tip_length_m: float = 0.0
    taper_tip_radius_m: float = 0.0
    driven_index: int = 1
    driven_folded: bool = False
    driven_fold_spacing_m: float = 0.1
    match_type: YagiMatchType = YagiMatchType.NONE
    match_length_m: float = 0.2
    match_spacing_m: float = 0.1
    azimuth_deg: float = 0.0
    polarization: Polarization = Polarization.HORIZONTAL
    material: ConductorMaterial = ALUMINUM
    ground: GroundModel = FREE_SPACE
    transformer_ratio: float = 1.0
    mast_diameter_m: float = 0.0
    mast_offset_m: float = 0.0
    guy_count: int = 0
    guy_anchor_radius_m: float = 0.0
    guy_diameter_m: float = 0.0
    match_rod_diameter_m: float = YAGI_DEFAULT_MATCH_ROD_DIAMETER_M
    match_capacitance_f: float = YAGI_DEFAULT_MATCH_CAPACITANCE_F

    def __post_init__(self) -> None:
        ensure_positive(self.frequency_hz, name="frequency_hz")
        ensure_non_negative(self.height_m, name="height_m")
        ensure_positive(self.transformer_ratio, name="transformer_ratio")
        ensure_non_negative(self.mast_diameter_m, name="mast_diameter_m")
        ensure_non_negative(self.mast_offset_m, name="mast_offset_m")
        if self.mast_diameter_m > 0.0:
            ensure_positive(self.mast_offset_m, name="mast_offset_m")
            if self.height_m <= 0.0:
                raise ValueError("a modeled mast requires a positive boom height")
        if self.guy_count not in {0, 2, 3, 4}:
            raise ValueError("guy_count must be 0, 2, 3, or 4")
        ensure_non_negative(self.guy_anchor_radius_m, name="guy_anchor_radius_m")
        ensure_non_negative(self.guy_diameter_m, name="guy_diameter_m")
        if self.guy_count > 0:
            if self.mast_diameter_m <= 0.0:
                raise ValueError("guy wires require a modeled mast")
            ensure_positive(self.guy_anchor_radius_m, name="guy_anchor_radius_m")
            ensure_positive(self.guy_diameter_m, name="guy_diameter_m")
        elif self.guy_anchor_radius_m > 0.0 or self.guy_diameter_m > 0.0:
            raise ValueError("guy dimensions require guy_count > 0")
        ensure_non_negative(self.taper_tip_length_m, name="taper_tip_length_m")
        ensure_non_negative(self.taper_tip_radius_m, name="taper_tip_radius_m")
        if (self.taper_tip_length_m > 0.0) != (self.taper_tip_radius_m > 0.0):
            raise ValueError(
                "taper_tip_length_m and taper_tip_radius_m must both be zero or positive"
            )
        elements = tuple(sorted(self.elements, key=lambda element: element.position_m))
        object.__setattr__(self, "elements", elements)
        if len(elements) < 2:
            raise ValueError("a Yagi requires at least a reflector and a driven element")
        if self.taper_tip_length_m > 0.0:
            if self.taper_tip_radius_m >= min(element.radius_m for element in elements):
                raise ValueError("taper_tip_radius_m must be smaller than every element radius")
            if any(2.0 * self.taper_tip_length_m >= element.length_m for element in elements):
                raise ValueError("taper_tip_length_m must leave a positive center section")
        for index, element in enumerate(elements):
            if index > 0 and math.isclose(
                element.position_m,
                elements[index - 1].position_m,
                rel_tol=0.0,
                abs_tol=1e-9,
            ):
                raise ValueError("Yagi element positions must be distinct")
        if not 0 <= self.driven_index < len(elements):
            raise ValueError("driven_index is outside the element list")
        ensure_non_negative(self.driven_fold_spacing_m, name="driven_fold_spacing_m")
        if self.driven_folded:
            ensure_positive(self.driven_fold_spacing_m, name="driven_fold_spacing_m")
        object.__setattr__(self, "match_type", YagiMatchType(self.match_type))
        ensure_positive(self.match_rod_diameter_m, name="match_rod_diameter_m")
        ensure_positive(self.match_capacitance_f, name="match_capacitance_f")
        driven_radius = elements[self.driven_index].radius_m
        if self.driven_folded and self.driven_fold_spacing_m <= 2.0 * driven_radius:
            raise ValueError("driven_fold_spacing_m must exceed twice the driven-element radius")
        if self.taper_tip_length_m > 0.0 and (
            self.driven_folded or self.match_type is not YagiMatchType.NONE
        ):
            raise ValueError(
                "tapered elements are not supported with a folded or matched driven element"
            )
        if self.match_type is not YagiMatchType.NONE:
            ensure_positive(self.match_length_m, name="match_length_m")
            ensure_positive(self.match_spacing_m, name="match_spacing_m")
            if self.driven_folded:
                raise ValueError("a matching harness needs a straight driven element")
            if self.match_type is YagiMatchType.BETA_HAIRPIN:
                if self.match_spacing_m >= elements[self.driven_index].length_m:
                    raise ValueError("match_spacing_m must be shorter than the driven element")
                if self.match_spacing_m <= 2.0 * driven_radius:
                    raise ValueError("match_spacing_m must exceed twice the driven-element radius")
                if self.match_length_m <= 2.0 * driven_radius:
                    raise ValueError("match_length_m must exceed twice the driven-element radius")
            else:
                driven = elements[self.driven_index]
                if self.match_length_m >= driven.length_m / 2.0:
                    raise ValueError("match_length_m must be shorter than half the driven element")
                minimum_spacing = driven_radius + self.match_rod_diameter_m / 2.0
                if self.match_spacing_m <= minimum_spacing:
                    raise ValueError(
                        "match_spacing_m must exceed the driven-element and gamma-rod radii sum"
                    )
        object.__setattr__(
            self,
            "azimuth_deg",
            units.normalize_azimuth_degrees(self.azimuth_deg),
        )
        object.__setattr__(self, "polarization", Polarization(self.polarization))
        if self.match_type is YagiMatchType.GAMMA and self.mast_diameter_m > 0.0:
            gamma_specs = _gamma_wire_specs(
                driven_number=self.driven_index + 1,
                element=elements[self.driven_index],
                height_m=self.height_m,
                polarization=self.polarization,
                match_length_m=self.match_length_m,
                match_spacing_m=self.match_spacing_m,
                element_radius_m=driven_radius,
                rod_radius_m=self.match_rod_diameter_m / 2.0,
            )
            cos_angle, sin_angle = _yagi_rotation(self.azimuth_deg)
            gamma_wires = tuple(
                Wire(
                    id=wire_id,
                    start=_rotate_yagi_point(start, cos_angle, sin_angle),
                    end=_rotate_yagi_point(end, cos_angle, sin_angle),
                    radius_m=radius_m,
                    material=self.material,
                )
                for wire_id, start, end, radius_m in gamma_specs
            )
            if wire_pair_issues((*gamma_wires, *self.support_wires())):
                raise ValueError("the gamma match collides with a mast or guy wire")
        if self.polarization is Polarization.VERTICAL and self.lowest_tip_m <= 0.0:
            raise ValueError(
                "vertical Yagi elements would extend below ground; "
                "increase height_m or reduce the longest element"
            )

    @property
    def lowest_tip_m(self) -> float:
        """Return the height of the lowest point of the longest element."""

        if self.polarization is Polarization.HORIZONTAL:
            return self.height_m
        return self.height_m - max(element.length_m for element in self.elements) / 2.0

    @property
    def wavelength_m(self) -> float:
        return units.wavelength_m(self.frequency_hz)

    @property
    def is_tapered(self) -> bool:
        return self.taper_tip_length_m > 0.0

    @property
    def managed_load_ids(self) -> frozenset[str]:
        """Load identifiers managed by the Yagi match template."""

        if self.match_type is YagiMatchType.GAMMA:
            return frozenset({YAGI_GAMMA_CAPACITOR_LOAD_ID})
        return frozenset()

    @property
    def solver_requirements(self) -> frozenset[SolverRequirement]:
        """Solver capabilities required by the selected driven-element match."""

        if self.match_type is YagiMatchType.GAMMA:
            return frozenset({SolverRequirement.FULL_WAVE_GAMMA_MATCH})
        return frozenset()

    @classmethod
    def from_custom_parameters(
        cls,
        parameters: CustomAntennaParameters,
    ) -> YagiParameters:
        if any(
            wire.id.startswith(f"{YAGI_ELEMENT_ID_PREFIX}-") and wire.id.endswith("-center")
            for wire in parameters.wires
        ):
            raise ValueError(
                "tapered Yagi geometry is stored as typed parameters; "
                "it cannot be reconstructed from arbitrary custom wires"
            )
        if any(wire.id.endswith("-hairpin-a") for wire in parameters.wires):
            return cls._from_custom_hairpin(parameters)
        if any(_folded_wire_number(wire.id) is not None for wire in parameters.wires):
            return cls._from_custom_folded(parameters)
        if any(wire.id == YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID for wire in parameters.wires):
            return cls._from_custom_gamma(parameters)
        if len(parameters.wires) < 2:
            raise ValueError("a Yagi requires at least two wires")
        wires = parameters.wires
        z_values = [point.z_m for wire in wires for point in (wire.start, wire.end)]
        horizontal = max(z_values) - min(z_values) <= 1e-6
        vertical = all(
            math.isclose(wire.start.x_m, wire.end.x_m, abs_tol=1e-6)
            and math.isclose(wire.start.y_m, wire.end.y_m, abs_tol=1e-6)
            for wire in wires
        )
        if not horizontal and not vertical:
            raise ValueError("Yagi elements must be all horizontal or all vertical")
        if vertical:
            centers_z = [(wire.start.z_m + wire.end.z_m) / 2.0 for wire in wires]
            if max(centers_z) - min(centers_z) > 1e-6:
                raise ValueError("vertical Yagi elements must share a boom height")
            polarization = Polarization.VERTICAL
            height_m = centers_z[0]
        else:
            polarization = Polarization.HORIZONTAL
            height_m = wires[0].start.z_m

        first = wires[0]
        first_dx = first.end.x_m - first.start.x_m
        first_dy = first.end.y_m - first.start.y_m
        first_length = math.hypot(first_dx, first_dy)
        if not horizontal:
            first_length = abs(first.end.z_m - first.start.z_m)
        if first_length <= 1e-9:
            raise ValueError("Yagi elements must have a positive length")

        midpoints: list[tuple[float, float]] = []
        if horizontal:
            direction_x = first_dx / first_length
            direction_y = first_dy / first_length
            for wire in wires:
                dx = wire.end.x_m - wire.start.x_m
                dy = wire.end.y_m - wire.start.y_m
                length = math.hypot(dx, dy)
                if length <= 1e-9:
                    raise ValueError("Yagi elements must be horizontal")
                if abs(direction_x * dy - direction_y * dx) > 1e-6 * length:
                    raise ValueError("Yagi elements must be parallel")
                midpoints.append(
                    (
                        (wire.start.x_m + wire.end.x_m) / 2.0,
                        (wire.start.y_m + wire.end.y_m) / 2.0,
                    )
                )
        else:
            for wire in wires:
                midpoints.append((wire.start.x_m, wire.start.y_m))

        boom_x = midpoints[1][0] - midpoints[0][0]
        boom_y = midpoints[1][1] - midpoints[0][1]
        boom_length = math.hypot(boom_x, boom_y)
        if boom_length <= 1e-9:
            raise ValueError("Yagi elements must have distinct boom positions")
        boom_x /= boom_length
        boom_y /= boom_length
        raw_positions = [
            (midpoint[0] - midpoints[0][0]) * boom_x + (midpoint[1] - midpoints[0][1]) * boom_y
            for midpoint in midpoints
        ]
        offset = min(raw_positions)
        elements_with_index = [
            (
                index,
                YagiElement(
                    position_m=position - offset,
                    length_m=wire.length_m,
                    radius_m=wire.radius_m,
                ),
            )
            for index, (position, wire) in enumerate(zip(raw_positions, wires, strict=True))
        ]
        elements_with_index.sort(key=lambda item: item[1].position_m)
        driven_index = next(
            index
            for index, (wire_index, _element) in enumerate(elements_with_index)
            if wires[wire_index].id == parameters.feed.wire_id
        )
        return cls(
            frequency_hz=parameters.frequency_hz,
            elements=tuple(element for _index, element in elements_with_index),
            height_m=height_m,
            driven_index=driven_index,
            azimuth_deg=math.degrees(math.atan2(boom_y, boom_x)),
            polarization=polarization,
            material=first.material,
            ground=parameters.ground,
            transformer_ratio=parameters.feed_transformer_ratio,
        )

    @classmethod
    def _from_custom_hairpin(
        cls,
        parameters: CustomAntennaParameters,
    ) -> YagiParameters:
        feed_wire = next((wire for wire in parameters.wires if wire.id.endswith("-feed")), None)
        if feed_wire is None:
            raise ValueError("the beta/hairpin feed wire is missing")
        feed_parts = feed_wire.id.split("-")
        try:
            driven_number = int(feed_parts[1])
        except (IndexError, ValueError) as exc:
            raise ValueError("the beta/hairpin feed wire id is invalid") from exc
        left = next(
            (wire for wire in parameters.wires if wire.id == f"element-{driven_number}-left"),
            None,
        )
        right = next(
            (wire for wire in parameters.wires if wire.id == f"element-{driven_number}-right"),
            None,
        )
        hairpin_a = next(
            (wire for wire in parameters.wires if wire.id == f"element-{driven_number}-hairpin-a"),
            None,
        )
        if left is None or right is None or hairpin_a is None:
            raise ValueError("the beta/hairpin driven element is incomplete")
        element_data: dict[int, tuple[float, float, Point3D, Wire]] = {}
        for wire in parameters.wires:
            parts = wire.id.split("-")
            if len(parts) != 2 or parts[0] != YAGI_ELEMENT_ID_PREFIX:
                continue
            try:
                number = int(parts[1])
            except ValueError:
                continue
            element_data[number] = (
                wire.length_m,
                wire.radius_m,
                _midpoint(wire),
                wire,
            )
        element_data[driven_number] = (
            left.length_m + feed_wire.length_m + right.length_m,
            left.radius_m,
            Point3D(
                x_m=(left.start.x_m + right.end.x_m) / 2.0,
                y_m=(left.start.y_m + right.end.y_m) / 2.0,
                z_m=(left.start.z_m + right.end.z_m) / 2.0,
            ),
            left,
        )
        if len(element_data) < 2:
            raise ValueError("a beta/hairpin Yagi requires at least two main elements")
        main_indices = sorted(element_data)
        orientation_wires = [element_data[index][3] for index in main_indices]
        horizontal = all(
            math.isclose(wire.start.z_m, wire.end.z_m, abs_tol=1e-6) for wire in orientation_wires
        )
        vertical = all(
            math.isclose(wire.start.x_m, wire.end.x_m, abs_tol=1e-6)
            and math.isclose(wire.start.y_m, wire.end.y_m, abs_tol=1e-6)
            for wire in orientation_wires
        )
        if not horizontal and not vertical:
            raise ValueError("beta/hairpin Yagi elements must be all horizontal or vertical")
        if horizontal:
            height_m = orientation_wires[0].start.z_m
        else:
            centers = [(wire.start.z_m + wire.end.z_m) / 2.0 for wire in orientation_wires]
            if max(centers) - min(centers) > 1e-6:
                raise ValueError("vertical Yagi elements must share a boom height")
            height_m = centers[0]
        midpoints = [element_data[index][2] for index in main_indices]
        boom_x = midpoints[1].x_m - midpoints[0].x_m
        boom_y = midpoints[1].y_m - midpoints[0].y_m
        boom_length = math.hypot(boom_x, boom_y)
        if boom_length <= 1e-9:
            raise ValueError("Yagi elements must have distinct boom positions")
        boom_x /= boom_length
        boom_y /= boom_length
        raw_positions = [
            (midpoint.x_m - midpoints[0].x_m) * boom_x + (midpoint.y_m - midpoints[0].y_m) * boom_y
            for midpoint in midpoints
        ]
        offset = min(raw_positions)
        elements_with_number = sorted(
            (
                (
                    number,
                    YagiElement(
                        position_m=position - offset,
                        length_m=element_data[number][0],
                        radius_m=element_data[number][1],
                    ),
                )
                for number, position in zip(main_indices, raw_positions, strict=True)
            ),
            key=lambda item: item[1].position_m,
        )
        driven_index = next(
            index
            for index, (number, _element) in enumerate(elements_with_number)
            if number == driven_number
        )
        return cls(
            frequency_hz=parameters.frequency_hz,
            elements=tuple(element for _number, element in elements_with_number),
            height_m=height_m,
            driven_index=driven_index,
            match_type=YagiMatchType.BETA_HAIRPIN,
            match_length_m=hairpin_a.length_m,
            match_spacing_m=feed_wire.length_m,
            azimuth_deg=math.degrees(math.atan2(boom_y, boom_x)),
            polarization=Polarization.VERTICAL if vertical else Polarization.HORIZONTAL,
            material=left.material,
            ground=parameters.ground,
            transformer_ratio=parameters.feed_transformer_ratio,
        )

    @classmethod
    def _from_custom_gamma(
        cls,
        parameters: CustomAntennaParameters,
    ) -> YagiParameters:
        wires_by_id = {wire.id: wire for wire in parameters.wires}
        rod = wires_by_id.get(YAGI_GAMMA_ROD_WIRE_ID)
        center_connector = wires_by_id.get(YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID)
        far_connector = wires_by_id.get(YAGI_GAMMA_CONNECTOR_FAR_WIRE_ID)
        if rod is None or center_connector is None or far_connector is None:
            raise ValueError("the gamma match connectors or rod are missing")
        inner_wires = [
            wire
            for wire in parameters.wires
            if wire.id.startswith(f"{YAGI_ELEMENT_ID_PREFIX}-") and wire.id.endswith("-gamma-inner")
        ]
        if len(inner_wires) != 1:
            raise ValueError("the gamma match driven element is incomplete")
        inner = inner_wires[0]
        prefix_parts = inner.id.removesuffix("-gamma-inner").split("-")
        if len(prefix_parts) != 2 or prefix_parts[0] != YAGI_ELEMENT_ID_PREFIX:
            raise ValueError("the gamma match driven wire id is invalid")
        try:
            driven_number = int(prefix_parts[1])
        except ValueError as exc:
            raise ValueError("the gamma match driven wire id is invalid") from exc
        left = wires_by_id.get(f"{YAGI_ELEMENT_ID_PREFIX}-{driven_number}-left")
        outer = wires_by_id.get(f"{YAGI_ELEMENT_ID_PREFIX}-{driven_number}-gamma-outer")
        if left is None or outer is None:
            raise ValueError("the gamma match driven element is incomplete")
        load = next(
            (
                item
                for item in parameters.loads
                if isinstance(item, SeriesLoad)
                and item.wire_id == center_connector.id
                and item.capacitance_f > 0.0
            ),
            None,
        )
        if load is None:
            raise ValueError("the gamma match capacitor is missing")
        element_data: dict[int, tuple[float, float, Point3D, Wire]] = {}
        for wire in parameters.wires:
            wire_parts = wire.id.split("-")
            if len(wire_parts) != 2 or wire_parts[0] != YAGI_ELEMENT_ID_PREFIX:
                continue
            try:
                number = int(wire_parts[1])
            except ValueError:
                continue
            element_data[number] = (wire.length_m, wire.radius_m, _midpoint(wire), wire)
        element_data[driven_number] = (
            left.length_m + inner.length_m + outer.length_m,
            left.radius_m,
            Point3D(
                x_m=(left.start.x_m + outer.end.x_m) / 2.0,
                y_m=(left.start.y_m + outer.end.y_m) / 2.0,
                z_m=(left.start.z_m + outer.end.z_m) / 2.0,
            ),
            left,
        )
        if len(element_data) < 2:
            raise ValueError("a gamma Yagi requires at least two main elements")
        main_indices = sorted(element_data)
        orientation_wires = [element_data[index][3] for index in main_indices]
        horizontal = all(
            math.isclose(wire.start.z_m, wire.end.z_m, abs_tol=1e-6) for wire in orientation_wires
        )
        vertical = all(
            math.isclose(wire.start.x_m, wire.end.x_m, abs_tol=1e-6)
            and math.isclose(wire.start.y_m, wire.end.y_m, abs_tol=1e-6)
            for wire in orientation_wires
        )
        if not horizontal and not vertical:
            raise ValueError("gamma Yagi elements must be all horizontal or vertical")
        if horizontal:
            height_m = orientation_wires[0].start.z_m
        else:
            centers = [element_data[index][2].z_m for index in main_indices]
            if max(centers) - min(centers) > 1e-6:
                raise ValueError("vertical Yagi elements must share a boom height")
            height_m = centers[0]
        midpoints = [element_data[index][2] for index in main_indices]
        boom_x = midpoints[1].x_m - midpoints[0].x_m
        boom_y = midpoints[1].y_m - midpoints[0].y_m
        boom_length = math.hypot(boom_x, boom_y)
        if boom_length <= 1e-9:
            raise ValueError("Yagi elements must have distinct boom positions")
        boom_x /= boom_length
        boom_y /= boom_length
        raw_positions = [
            (midpoint.x_m - midpoints[0].x_m) * boom_x + (midpoint.y_m - midpoints[0].y_m) * boom_y
            for midpoint in midpoints
        ]
        offset = min(raw_positions)
        elements_with_number = sorted(
            (
                (
                    number,
                    YagiElement(
                        position_m=position - offset,
                        length_m=element_data[number][0],
                        radius_m=element_data[number][1],
                    ),
                )
                for number, position in zip(main_indices, raw_positions, strict=True)
            ),
            key=lambda item: item[1].position_m,
        )
        driven_index = next(
            index
            for index, (number, _element) in enumerate(elements_with_number)
            if number == driven_number
        )
        return cls(
            frequency_hz=parameters.frequency_hz,
            elements=tuple(element for _number, element in elements_with_number),
            height_m=height_m,
            driven_index=driven_index,
            match_type=YagiMatchType.GAMMA,
            match_length_m=rod.length_m,
            match_spacing_m=center_connector.length_m,
            match_rod_diameter_m=rod.radius_m * 2.0,
            match_capacitance_f=load.capacitance_f,
            azimuth_deg=math.degrees(math.atan2(boom_y, boom_x)),
            polarization=Polarization.VERTICAL if vertical else Polarization.HORIZONTAL,
            material=left.material,
            ground=parameters.ground,
            transformer_ratio=parameters.feed_transformer_ratio,
        )

    @classmethod
    def _from_custom_folded(
        cls,
        parameters: CustomAntennaParameters,
    ) -> YagiParameters:
        main_wires: dict[int, Wire] = {}
        for wire in parameters.wires:
            if not wire.id.startswith(f"{YAGI_ELEMENT_ID_PREFIX}-"):
                continue
            parts = wire.id.split("-")
            if len(parts) == 2 or (len(parts) == 3 and parts[2] == "a"):
                try:
                    main_wires[int(parts[1])] = wire
                except ValueError:
                    continue
        if len(main_wires) < 2:
            raise ValueError("a folded Yagi requires at least two main elements")
        main_indices = sorted(main_wires)
        main = [main_wires[index] for index in main_indices]
        horizontal = all(math.isclose(wire.start.z_m, wire.end.z_m, abs_tol=1e-6) for wire in main)
        vertical = all(
            math.isclose(wire.start.x_m, wire.end.x_m, abs_tol=1e-6)
            and math.isclose(wire.start.y_m, wire.end.y_m, abs_tol=1e-6)
            for wire in main
        )
        if not horizontal and not vertical:
            raise ValueError("folded Yagi main elements must be all horizontal or vertical")
        driven_number = _folded_wire_number(parameters.feed.wire_id)
        if driven_number is None or driven_number not in main_wires:
            raise ValueError("the folded Yagi feed must be on element-N-a")
        driven_wire = main_wires[driven_number]
        folded_partner = next(
            (
                wire
                for wire in parameters.wires
                if wire.id == f"{YAGI_ELEMENT_ID_PREFIX}-{driven_number}-b"
            ),
            None,
        )
        if folded_partner is None:
            raise ValueError("the folded driven element is missing its second conductor")
        spacing_m = _midpoint(driven_wire).distance_to(_midpoint(folded_partner))
        midpoints: list[Point3D] = []
        for index, wire in zip(main_indices, main, strict=True):
            if index == driven_number:
                first_midpoint = _midpoint(driven_wire)
                second_midpoint = _midpoint(folded_partner)
                midpoints.append(
                    Point3D(
                        x_m=(first_midpoint.x_m + second_midpoint.x_m) / 2.0,
                        y_m=(first_midpoint.y_m + second_midpoint.y_m) / 2.0,
                        z_m=(first_midpoint.z_m + second_midpoint.z_m) / 2.0,
                    )
                )
            else:
                midpoints.append(_midpoint(wire))
        if horizontal:
            height_m = main[0].start.z_m
        else:
            centers = [(wire.start.z_m + wire.end.z_m) / 2.0 for wire in main]
            if max(centers) - min(centers) > 1e-6:
                raise ValueError("vertical Yagi elements must share a boom height")
            height_m = centers[0]
        boom_x = midpoints[1].x_m - midpoints[0].x_m
        boom_y = midpoints[1].y_m - midpoints[0].y_m
        boom_length = math.hypot(boom_x, boom_y)
        if boom_length <= 1e-9:
            raise ValueError("Yagi elements must have distinct boom positions")
        boom_x /= boom_length
        boom_y /= boom_length
        raw_positions = [
            (midpoint.x_m - midpoints[0].x_m) * boom_x + (midpoint.y_m - midpoints[0].y_m) * boom_y
            for midpoint in midpoints
        ]
        offset = min(raw_positions)
        elements_with_number = sorted(
            (
                (
                    index,
                    YagiElement(
                        position_m=position - offset,
                        length_m=wire.length_m,
                        radius_m=wire.radius_m,
                    ),
                )
                for index, position, wire in zip(
                    main_indices,
                    raw_positions,
                    main,
                    strict=True,
                )
            ),
            key=lambda item: item[1].position_m,
        )
        driven_index = next(
            index
            for index, (number, _element) in enumerate(elements_with_number)
            if number == driven_number
        )
        return cls(
            frequency_hz=parameters.frequency_hz,
            elements=tuple(element for _number, element in elements_with_number),
            height_m=height_m,
            driven_index=driven_index,
            driven_folded=True,
            driven_fold_spacing_m=spacing_m,
            azimuth_deg=math.degrees(math.atan2(boom_y, boom_x)),
            polarization=Polarization.VERTICAL if vertical else Polarization.HORIZONTAL,
            material=main[0].material,
            ground=parameters.ground,
            transformer_ratio=parameters.feed_transformer_ratio,
        )

    def to_antenna(
        self,
        *,
        name: str = "Yagi",
        include_support: bool = True,
    ) -> AntennaModel:
        model = self.to_custom_parameters(include_support=include_support).to_antenna(name=name)
        if self.solver_requirements:
            return replace(model, solver_requirements=self.solver_requirements)
        return model

    def support_wires(self, *, top_height_m: float | None = None) -> tuple[Wire, ...]:
        """Return the optional mast and guy wires up to ``top_height_m``.

        A single Yagi uses its boom height. A stack calls this once with the
        top boom height so every level shares one mast instead of copying one
        per level.
        """

        if self.mast_diameter_m <= 0.0:
            return ()
        top = self.height_m if top_height_m is None else top_height_m
        ensure_positive(top, name="top_height_m")
        cos_angle, sin_angle = _yagi_rotation(self.azimuth_deg)

        def wire(wire_id: str, local_start: Point3D, local_end: Point3D, radius: float) -> Wire:
            return Wire(
                id=wire_id,
                start=_rotate_yagi_point(local_start, cos_angle, sin_angle),
                end=_rotate_yagi_point(local_end, cos_angle, sin_angle),
                radius_m=radius,
                material=self.material,
            )

        mast_x = min(element.position_m for element in self.elements) - self.mast_offset_m
        wires = [
            wire(
                "mast",
                Point3D(mast_x, 0.0, 0.0),
                Point3D(mast_x, 0.0, top),
                self.mast_diameter_m / 2.0,
            )
        ]
        if self.guy_count > 0:
            mast_top = Point3D(mast_x, 0.0, top)
            for index in range(self.guy_count):
                guy_angle = math.tau * index / self.guy_count
                anchor = Point3D(
                    mast_x + self.guy_anchor_radius_m * math.cos(guy_angle),
                    self.guy_anchor_radius_m * math.sin(guy_angle),
                    0.0,
                )
                wires.append(
                    wire(
                        f"guy-{index + 1}",
                        mast_top,
                        anchor,
                        self.guy_diameter_m / 2.0,
                    )
                )
        return tuple(wires)

    def to_custom_parameters(self, *, include_support: bool = True) -> CustomAntennaParameters:
        cos_angle, sin_angle = _yagi_rotation(self.azimuth_deg)

        def rotate(local: Point3D) -> Point3D:
            return _rotate_yagi_point(local, cos_angle, sin_angle)

        def wire(wire_id: str, local_start: Point3D, local_end: Point3D, radius: float) -> Wire:
            return Wire(
                id=wire_id,
                start=rotate(local_start),
                end=rotate(local_end),
                radius_m=radius,
                material=self.material,
            )

        wires: list[Wire] = []
        loads: list[SeriesLoad] = []
        driven_wire_id = ""
        half_spacing = self.driven_fold_spacing_m / 2.0
        for index, element in enumerate(self.elements):
            half_length = element.length_m / 2.0
            if self.is_tapered:
                center_half = half_length - self.taper_tip_length_m
                prefix = f"{YAGI_ELEMENT_ID_PREFIX}-{index + 1}"
                if self.polarization is Polarization.HORIZONTAL:
                    left_tip_start = Point3D(
                        element.position_m,
                        -half_length,
                        self.height_m,
                    )
                    left_tip_end = Point3D(
                        element.position_m,
                        -center_half,
                        self.height_m,
                    )
                    center_start = left_tip_end
                    center_end = Point3D(
                        element.position_m,
                        center_half,
                        self.height_m,
                    )
                    right_tip_start = center_end
                    right_tip_end = Point3D(
                        element.position_m,
                        half_length,
                        self.height_m,
                    )
                else:
                    left_tip_start = Point3D(
                        element.position_m,
                        0.0,
                        self.height_m - half_length,
                    )
                    left_tip_end = Point3D(
                        element.position_m,
                        0.0,
                        self.height_m - center_half,
                    )
                    center_start = left_tip_end
                    center_end = Point3D(
                        element.position_m,
                        0.0,
                        self.height_m + center_half,
                    )
                    right_tip_start = center_end
                    right_tip_end = Point3D(
                        element.position_m,
                        0.0,
                        self.height_m + half_length,
                    )
                wires.extend(
                    [
                        wire(
                            f"{prefix}-tip-left",
                            left_tip_start,
                            left_tip_end,
                            self.taper_tip_radius_m,
                        ),
                        wire(
                            f"{prefix}-center",
                            center_start,
                            center_end,
                            element.radius_m,
                        ),
                        wire(
                            f"{prefix}-tip-right",
                            right_tip_start,
                            right_tip_end,
                            self.taper_tip_radius_m,
                        ),
                    ]
                )
                if index == self.driven_index:
                    driven_wire_id = f"{prefix}-center"
                continue
            if index == self.driven_index and self.match_type is YagiMatchType.BETA_HAIRPIN:
                half_gap = self.match_spacing_m / 2.0
                prefix = f"{YAGI_ELEMENT_ID_PREFIX}-{index + 1}"
                if self.polarization is Polarization.HORIZONTAL:
                    left_start = Point3D(element.position_m, -half_length, self.height_m)
                    left_end = Point3D(element.position_m, -half_gap, self.height_m)
                    right_start = Point3D(element.position_m, half_gap, self.height_m)
                    right_end = Point3D(element.position_m, half_length, self.height_m)
                    hairpin_a_end = Point3D(
                        element.position_m + self.match_length_m,
                        -half_gap,
                        self.height_m,
                    )
                    hairpin_b_end = Point3D(
                        element.position_m + self.match_length_m,
                        half_gap,
                        self.height_m,
                    )
                else:
                    left_start = Point3D(element.position_m, 0.0, self.height_m - half_length)
                    left_end = Point3D(element.position_m, 0.0, self.height_m - half_gap)
                    right_start = Point3D(element.position_m, 0.0, self.height_m + half_gap)
                    right_end = Point3D(element.position_m, 0.0, self.height_m + half_length)
                    hairpin_a_end = Point3D(
                        element.position_m + self.match_length_m,
                        0.0,
                        self.height_m - half_gap,
                    )
                    hairpin_b_end = Point3D(
                        element.position_m + self.match_length_m,
                        0.0,
                        self.height_m + half_gap,
                    )
                wires.extend(
                    [
                        wire(f"{prefix}-left", left_start, left_end, element.radius_m),
                        wire(f"{prefix}-right", right_start, right_end, element.radius_m),
                        wire(f"{prefix}-feed", left_end, right_start, element.radius_m),
                        wire(f"{prefix}-hairpin-a", left_end, hairpin_a_end, element.radius_m),
                        wire(f"{prefix}-hairpin-b", right_start, hairpin_b_end, element.radius_m),
                        wire(
                            f"{prefix}-hairpin-short",
                            hairpin_a_end,
                            hairpin_b_end,
                            element.radius_m,
                        ),
                    ]
                )
                driven_wire_id = f"{prefix}-feed"
                continue
            if index == self.driven_index and self.match_type is YagiMatchType.GAMMA:
                for wire_id, start, end, radius_m in _gamma_wire_specs(
                    driven_number=index + 1,
                    element=element,
                    height_m=self.height_m,
                    polarization=self.polarization,
                    match_length_m=self.match_length_m,
                    match_spacing_m=self.match_spacing_m,
                    element_radius_m=element.radius_m,
                    rod_radius_m=self.match_rod_diameter_m / 2.0,
                ):
                    wires.append(wire(wire_id, start, end, radius_m))
                driven_wire_id = YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID
                loads.append(
                    SeriesLoad(
                        id=YAGI_GAMMA_CAPACITOR_LOAD_ID,
                        wire_id=YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID,
                        offset_m=self.match_spacing_m / 2.0,
                        capacitance_f=self.match_capacitance_f,
                    )
                )
                continue
            if index == self.driven_index and self.driven_folded:
                if self.polarization is Polarization.HORIZONTAL:
                    a_start = Point3D(
                        element.position_m - half_spacing,
                        -half_length,
                        self.height_m,
                    )
                    a_end = Point3D(
                        element.position_m - half_spacing,
                        half_length,
                        self.height_m,
                    )
                    b_start = Point3D(
                        element.position_m + half_spacing,
                        -half_length,
                        self.height_m,
                    )
                    b_end = Point3D(
                        element.position_m + half_spacing,
                        half_length,
                        self.height_m,
                    )
                else:
                    a_start = Point3D(
                        element.position_m - half_spacing,
                        0.0,
                        self.height_m - half_length,
                    )
                    a_end = Point3D(
                        element.position_m - half_spacing,
                        0.0,
                        self.height_m + half_length,
                    )
                    b_start = Point3D(
                        element.position_m + half_spacing,
                        0.0,
                        self.height_m - half_length,
                    )
                    b_end = Point3D(
                        element.position_m + half_spacing,
                        0.0,
                        self.height_m + half_length,
                    )
                prefix = f"{YAGI_ELEMENT_ID_PREFIX}-{index + 1}"
                wires.extend(
                    [
                        wire(f"{prefix}-a", a_start, a_end, element.radius_m),
                        wire(f"{prefix}-b", b_start, b_end, element.radius_m),
                        wire(f"{prefix}-end-1", a_start, b_start, element.radius_m),
                        wire(f"{prefix}-end-2", a_end, b_end, element.radius_m),
                    ]
                )
                driven_wire_id = f"{prefix}-a"
                continue
            if self.polarization is Polarization.HORIZONTAL:
                local_start = Point3D(element.position_m, -half_length, self.height_m)
                local_end = Point3D(element.position_m, half_length, self.height_m)
            else:
                local_start = Point3D(element.position_m, 0.0, self.height_m - half_length)
                local_end = Point3D(element.position_m, 0.0, self.height_m + half_length)
            wire_id = f"{YAGI_ELEMENT_ID_PREFIX}-{index + 1}"
            wires.append(wire(wire_id, local_start, local_end, element.radius_m))
            if index == self.driven_index:
                driven_wire_id = wire_id

        if include_support:
            wires.extend(self.support_wires())
        driven = next(wire for wire in wires if wire.id == driven_wire_id)
        return CustomAntennaParameters(
            frequency_hz=self.frequency_hz,
            wires=tuple(wires),
            feed=FeedPoint(wire_id=driven.id, offset_m=driven.length_m / 2.0),
            ground=self.ground,
            loads=tuple(loads),
            generator_id="yagi",
            generator_name="Yagi",
            feed_transformer_ratio=self.transformer_ratio,
        )


def _midpoint(wire: Wire) -> Point3D:
    return Point3D(
        x_m=(wire.start.x_m + wire.end.x_m) / 2.0,
        y_m=(wire.start.y_m + wire.end.y_m) / 2.0,
        z_m=(wire.start.z_m + wire.end.z_m) / 2.0,
    )


def _folded_wire_number(wire_id: str) -> int | None:
    parts = wire_id.split("-")
    if len(parts) != 3 or parts[0] != YAGI_ELEMENT_ID_PREFIX or parts[2] not in {"a", "b"}:
        return None
    try:
        return int(parts[1])
    except ValueError:
        return None


def yagi_element_length_mismatch(parameters: YagiParameters) -> bool:
    """Return True when element lengths do not look like a Yagi at the design frequency."""

    wavelength = units.wavelength_m(parameters.frequency_hz)
    minimum = wavelength * YAGI_ELEMENT_LENGTH_MIN_FACTOR
    maximum = wavelength * YAGI_ELEMENT_LENGTH_MAX_FACTOR
    return any(not minimum <= element.length_m <= maximum for element in parameters.elements)


def yagi_gross_frequency_mismatch(
    parameters: YagiParameters,
) -> tuple[int, float] | None:
    """Return the first element whose length is grossly inconsistent with lambda.

    The result is ``(element_index, length_over_wavelength)`` or ``None``. The
    gross envelope is deliberately wider than the editor warning: an unusual
    but deliberate element length may still be optimized, while a 20 m Yagi
    left at 2.4 GHz is rejected before the solver starts.
    """

    wavelength = units.wavelength_m(parameters.frequency_hz)
    for index, element in enumerate(parameters.elements):
        ratio = element.length_m / wavelength
        if not YAGI_GROSS_LENGTH_MIN_FACTOR <= ratio <= YAGI_GROSS_LENGTH_MAX_FACTOR:
            return index, ratio
    return None


def nbs_five_element(
    *,
    frequency_hz: float,
    height_m: float,
    azimuth_deg: float = 0.0,
    polarization: Polarization = Polarization.HORIZONTAL,
    material: ConductorMaterial = COPPER,
    ground: GroundModel = FREE_SPACE,
    radius_m: float | None = None,
    folded_driven: bool = False,
    folded_spacing_m: float = 0.1,
    match_type: YagiMatchType = YagiMatchType.NONE,
    match_length_m: float = 0.2,
    match_spacing_m: float = 0.1,
    match_rod_diameter_m: float = YAGI_DEFAULT_MATCH_ROD_DIAMETER_M,
    match_capacitance_f: float = YAGI_DEFAULT_MATCH_CAPACITANCE_F,
) -> YagiParameters:
    """Return the NBS TN-688 5-element, 0.8 wavelength starting design.

    The dimensions are scaled from the published 50.1 MHz example.  The
    reference measured gain is 9.2 dBd over a half-wave dipole.  The published
    design uses a folded driven element; the default here keeps a straight
    driven element for backward compatibility.  Set ``folded_driven=True`` to
    model the folded version with a 4:1 ideal feed transformer.  Gain and
    pattern remain the relevant comparison; the feed impedance is not the
    reference impedance in either case.
    """

    wavelength = units.wavelength_m(frequency_hz)
    radius = radius_m if radius_m is not None else 0.0021 * wavelength
    return YagiParameters(
        frequency_hz=frequency_hz,
        elements=(
            YagiElement(position_m=0.0, length_m=0.490 * wavelength, radius_m=radius),
            YagiElement(position_m=0.2 * wavelength, length_m=0.500 * wavelength, radius_m=radius),
            YagiElement(position_m=0.4 * wavelength, length_m=0.447 * wavelength, radius_m=radius),
            YagiElement(position_m=0.6 * wavelength, length_m=0.443 * wavelength, radius_m=radius),
            YagiElement(position_m=0.8 * wavelength, length_m=0.447 * wavelength, radius_m=radius),
        ),
        height_m=height_m,
        driven_index=1,
        driven_folded=folded_driven,
        driven_fold_spacing_m=folded_spacing_m,
        match_type=match_type,
        match_length_m=match_length_m,
        match_spacing_m=match_spacing_m,
        match_rod_diameter_m=match_rod_diameter_m,
        match_capacitance_f=match_capacitance_f,
        azimuth_deg=azimuth_deg,
        polarization=polarization,
        material=material,
        ground=ground,
        transformer_ratio=(YAGI_FOLDED_REFERENCE_TRANSFORMER_RATIO if folded_driven else 1.0),
    )
