# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the renderer-neutral construction scene from an antenna model."""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

from ...domain.antennas.antenna import AntennaModel
from ...domain.antennas.beverage import (
    ANTENNA_TYPE_BEVERAGE,
    BEVERAGE_WIRE_ID,
    BeverageParameters,
)
from ...domain.antennas.biquad import (
    ANTENNA_TYPE_BIQUAD,
    ANTENNA_TYPE_DOUBLE_BIQUAD,
    BiquadParameters,
)
from ...domain.antennas.cobweb import (
    ANTENNA_TYPE_COBWEB,
    CobwebParameters,
)
from ...domain.antennas.custom import ANTENNA_TYPE_CUSTOM, CustomAntennaParameters
from ...domain.antennas.dipole import (
    ANTENNA_TYPE_WIRE_DIPOLE,
)
from ...domain.antennas.discone import ANTENNA_TYPE_DISCONE, DisconeParameters
from ...domain.antennas.dual_polarization_yagi import (
    ANTENNA_TYPE_DUAL_POLARIZATION_YAGI,
    DualPolarizationYagiParameters,
)
from ...domain.antennas.eggbeater import (
    ANTENNA_TYPE_EGGBEATER,
    EGGBEATER_REFLECTOR_ID_PREFIX,
    EggbeaterParameters,
)
from ...domain.antennas.endfed import (
    ANTENNA_TYPE_ENDFED,
    EndFedParameters,
    is_model_only_wire,
)
from ...domain.antennas.fan_dipole import (
    ANTENNA_TYPE_FAN_DIPOLE,
    FanDipoleParameters,
)
from ...domain.antennas.flower_pot import (
    ANTENNA_TYPE_FLOWER_POT,
    BOTTOM_RADIATOR_ID,
    TOP_RADIATOR_ID,
    FlowerPotParameters,
)
from ...domain.antennas.folded_dipole import (
    ANTENNA_TYPE_FOLDED_DIPOLE,
    FoldedDipoleParameters,
)
from ...domain.antennas.geometry import Point3D
from ...domain.antennas.hexbeam import ANTENNA_TYPE_HEXBEAM, HexbeamParameters
from ...domain.antennas.inverted_l import (
    ANTENNA_TYPE_INVERTED_L,
    HORIZONTAL_ID,
    VERTICAL_ID,
    InvertedLParameters,
)
from ...domain.antennas.inverted_v import ANTENNA_TYPE_INVERTED_V, InvertedVParameters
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
from ...domain.antennas.magnetic_loop import (
    ANTENNA_TYPE_MAGNETIC_LOOP,
    CAPACITOR_WIRE_ID,
    MagneticLoopParameters,
)
from ...domain.antennas.moxon import ANTENNA_TYPE_MOXON, MoxonParameters
from ...domain.antennas.ocfd import ANTENNA_TYPE_OCFD
from ...domain.antennas.phased_beam import (
    ANTENNA_TYPE_PHASED_BEAM,
    PHASED_BEAM_FORWARD_WIRE_ID,
    PHASED_BEAM_REAR_WIRE_ID,
    PhasedBeamParameters,
)
from ...domain.antennas.phased_vertical import (
    ANTENNA_TYPE_PHASED_VERTICAL,
    PhasedVerticalParameters,
)
from ...domain.antennas.polarization import Polarization
from ...domain.antennas.quad_beam import (
    ANTENNA_TYPE_QUAD_BEAM,
    DRIVEN_ELEMENT_INDEX,
    QuadBeamParameters,
)
from ...domain.antennas.quagi import (
    ANTENNA_TYPE_QUAGI,
    QUAGI_DIRECTOR_ID_PREFIX,
    QUAGI_DRIVEN_ID_PREFIX,
    QUAGI_REFLECTOR_ID_PREFIX,
    QuagiParameters,
)
from ...domain.antennas.ringo import ANTENNA_TYPE_RINGO
from ...domain.antennas.scv import (
    ANTENNA_TYPE_BOBTAIL_CURTAIN,
    ANTENNA_TYPE_HALF_SQUARE,
    ScvParameters,
)
from ...domain.antennas.stacked_yagi import (
    ANTENNA_TYPE_STACKED_YAGI,
    StackedYagiParameters,
)
from ...domain.antennas.t2fd import ANTENNA_TYPE_T2FD
from ...domain.antennas.terminated_loop import (
    ANTENNA_TYPE_TERMINATED_LOOP,
    FLAG_BOTTOM_WIRE_ID,
    FLAG_FEED_WIRE_ID,
    K9AY_FEED_LOWER_WIRE_ID,
    K9AY_FEED_UPPER_WIRE_ID,
    K9AY_TERMINATION_UPPER_WIRE_ID,
    PENNANT_FEED_WIRE_ID,
    PENNANT_UPPER_WIRE_ID,
    TerminatedLoopParameters,
)
from ...domain.antennas.transmission_line_doublet import (
    ANTENNA_TYPE_G5RV,
    ANTENNA_TYPE_ZS6BKW,
)
from ...domain.antennas.trap_dipole import (
    ANTENNA_TYPE_TRAP_DIPOLE,
)
from ...domain.antennas.trap_yagi import ANTENNA_TYPE_TRAP_YAGI, TrapYagiParameters
from ...domain.antennas.trapped_vertical import (
    ANTENNA_TYPE_TRAPPED_VERTICAL,
    TRAPPED_VERTICAL_RADIAL_PREFIX,
    TRAPPED_VERTICAL_RADIATOR_ID,
    TrappedVerticalParameters,
)
from ...domain.antennas.vertical import ANTENNA_TYPE_VERTICAL, VerticalParameters
from ...domain.antennas.wire import Wire
from ...domain.antennas.yagi import (
    ANTENNA_TYPE_YAGI,
    YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID,
    YAGI_GAMMA_ROD_WIRE_ID,
    YagiMatchType,
    YagiParameters,
)
from ...domain.antennas.zepp import (
    ZEPP_MATCHING_FEED_ID,
)
from ..i18n import Translator
from ..units import DisplayUnits, UnitSystem, length_from_m
from .scene import (
    AngularDimension,
    Dimension,
    GeometryScene,
    SceneInset,
    SceneMarker,
    ScenePoint,
    ScenePolyline,
)
from .views import (
    GeometryViewMode,
    Projection,
    construction_view,
    front_projection,
    is_planar,
    plan_projection,
)

ZEPP_PRESENTATION_TYPE = "zepp"

_TYPE_KEYS: dict[str, str] = {
    ANTENNA_TYPE_WIRE_DIPOLE: "antenna_type.wire_dipole",
    ANTENNA_TYPE_DISCONE: "catalog.discone",
    ANTENNA_TYPE_HEXBEAM: "catalog.hexbeam",
    ANTENNA_TYPE_TRAP_YAGI: "catalog.trap_yagi",
    ANTENNA_TYPE_FOLDED_DIPOLE: "antenna_type.folded_dipole",
    ANTENNA_TYPE_COBWEB: "catalog.cobweb",
    ANTENNA_TYPE_LOOP: "antenna_type.loop",
    ANTENNA_TYPE_OCFD: "catalog.ocfd",
    ANTENNA_TYPE_VERTICAL: "catalog.vertical",
    ANTENNA_TYPE_INVERTED_V: "catalog.inverted_v",
    ANTENNA_TYPE_INVERTED_L: "catalog.inverted_l",
    ANTENNA_TYPE_MAGNETIC_LOOP: "catalog.magnetic_loop",
    ANTENNA_TYPE_YAGI: "catalog.yagi",
    ANTENNA_TYPE_STACKED_YAGI: "catalog.stacked_yagi",
    ANTENNA_TYPE_DUAL_POLARIZATION_YAGI: "catalog.dual_polarization_yagi",
    ANTENNA_TYPE_MOXON: "catalog.moxon",
    ANTENNA_TYPE_LOG_PERIODIC: "catalog.log_periodic",
    ANTENNA_TYPE_FAN_DIPOLE: "catalog.fan_dipole",
    ANTENNA_TYPE_ENDFED: "catalog.endfed",
    ANTENNA_TYPE_J_POLE: "catalog.j_pole",
    ANTENNA_TYPE_RINGO: "catalog.ringo",
    ANTENNA_TYPE_FLOWER_POT: "catalog.flower_pot",
    ANTENNA_TYPE_HALF_SQUARE: "catalog.half_square",
    ANTENNA_TYPE_BOBTAIL_CURTAIN: "catalog.bobtail_curtain",
    ANTENNA_TYPE_BIQUAD: "catalog.biquad",
    ANTENNA_TYPE_DOUBLE_BIQUAD: "catalog.double_biquad",
    ANTENNA_TYPE_BEVERAGE: "catalog.beverage",
    ANTENNA_TYPE_LOADED_DIPOLE: "catalog.loaded_dipole",
    ANTENNA_TYPE_PHASED_VERTICAL: "catalog.phased_vertical",
    ANTENNA_TYPE_QUAD_BEAM: "catalog.quad_beam",
    ANTENNA_TYPE_QUAGI: "catalog.quagi",
    ANTENNA_TYPE_PHASED_BEAM: "catalog.zl_special",
    ANTENNA_TYPE_TERMINATED_LOOP: "catalog.k9ay",
    ANTENNA_TYPE_TRAPPED_VERTICAL: "catalog.trapped_vertical",
    ANTENNA_TYPE_EGGBEATER: "catalog.eggbeater",
    ANTENNA_TYPE_TRAP_DIPOLE: "catalog.trap_dipole",
    ANTENNA_TYPE_T2FD: "catalog.t2fd",
    ANTENNA_TYPE_G5RV: "catalog.g5rv",
    ANTENNA_TYPE_ZS6BKW: "catalog.zs6bkw",
    ZEPP_PRESENTATION_TYPE: "catalog.zepp",
}

SUPPORTED_PRESENTATION_TYPES = frozenset({*_TYPE_KEYS, ANTENNA_TYPE_CUSTOM})


def effective_antenna_type(
    antenna_type: str | None,
    parameters: object | None,
) -> str | None:
    """Return the presentation type, including legacy generator metadata."""

    if isinstance(parameters, CustomAntennaParameters):
        generator = parameters.generator_id
        if generator == "slim_jim":
            return ANTENNA_TYPE_J_POLE
        if generator == "zepp":
            return ZEPP_PRESENTATION_TYPE
        if generator in {"g5rv", "zs6bkw"}:
            return ANTENNA_TYPE_WIRE_DIPOLE
        if generator in {
            "j_pole",
            "ringo",
            "flower_pot",
            "half_square",
            "bobtail_curtain",
            "biquad",
            "double_biquad",
            "beverage",
            "loaded_dipole",
            "yagi",
            "moxon",
            "fan_dipole",
            "inverted_v",
            "inverted_l",
            "magnetic_loop",
            "vertical",
            "ocfd",
            "endfed",
            "t2fd",
        }:
            return generator
    return antenna_type


def is_folded_j_pole(parameters: object | None, model: AntennaModel) -> bool:
    if isinstance(parameters, JPoleParameters):
        return parameters.folded
    if isinstance(parameters, CustomAntennaParameters):
        return parameters.generator_id == "slim_jim"
    return any(wire.id == "top-connector" for wire in model.wires)


def _type_key(
    antenna_type: str | None,
    parameters: object | None,
    display_name: str | None,
) -> str:
    if antenna_type == ANTENNA_TYPE_J_POLE:
        folded = (isinstance(parameters, JPoleParameters) and parameters.folded) or (
            isinstance(parameters, CustomAntennaParameters)
            and parameters.generator_id == "slim_jim"
        )
        if display_name:
            return display_name
        return "catalog.slim_jim" if folded else "catalog.j_pole"
    if antenna_type == ANTENNA_TYPE_LOOP and isinstance(parameters, LoopParameters):
        if parameters.sides == 3:
            return "catalog.delta_loop"
        if parameters.sides == 4:
            return "catalog.quad_loop"
    if antenna_type == ANTENNA_TYPE_PHASED_BEAM and isinstance(parameters, PhasedBeamParameters):
        return "catalog.zl_special" if parameters.is_zl_special else "catalog.hb9cv"
    if antenna_type == ANTENNA_TYPE_TERMINATED_LOOP and isinstance(
        parameters, TerminatedLoopParameters
    ):
        return f"catalog.{parameters.variant.value}"
    return _TYPE_KEYS.get(antenna_type or "", "catalog.custom")


def type_label(
    translator: Translator,
    antenna_type: str | None,
    parameters: object | None,
    display_name: str | None = None,
) -> str:
    key = _type_key(antenna_type, parameters, display_name)
    if key == (display_name or ""):
        return key
    return translator.t(key)


@dataclass(frozen=True, slots=True)
class _LegacyLengthFormatter:
    """Preserve the pre-U2 fixed geometry strings for legacy callers."""

    unit_system: UnitSystem

    def format_length(self, value_m: float) -> str:
        display = length_from_m(value_m, self.unit_system)
        decimals = 3 if abs(display) < 0.1 else 2
        unit = "m" if self.unit_system is UnitSystem.METRIC else "ft"
        return f"{display:.{decimals}f} {unit}"


LengthFormatter = DisplayUnits | _LegacyLengthFormatter


def _format_length(
    value_m: float,
    _translator: Translator,
    display_units: LengthFormatter,
) -> str:
    return display_units.format_length(value_m)


def _precise_length_text(value_m: float, display_units: LengthFormatter) -> str:
    """Return a three-decimal label for small installation dimensions."""

    if isinstance(display_units, _LegacyLengthFormatter):
        display = length_from_m(value_m, display_units.unit_system)
        unit = "m" if display_units.unit_system is UnitSystem.METRIC else "ft"
        return f"{display:.3f} {unit}"
    return display_units.format_length(value_m)


def _wire_point(wire: Wire, ratio: float) -> Point3D:
    ratio = min(max(ratio, 0.0), 1.0)
    return Point3D(
        x_m=wire.start.x_m + (wire.end.x_m - wire.start.x_m) * ratio,
        y_m=wire.start.y_m + (wire.end.y_m - wire.start.y_m) * ratio,
        z_m=wire.start.z_m + (wire.end.z_m - wire.start.z_m) * ratio,
    )


@dataclass(slots=True)
class _Factory:
    projection: Projection
    exaggeration: float
    translator: Translator
    display_units: LengthFormatter

    def project(self, point: Point3D) -> ScenePoint:
        x_m, y_m = self.projection.project(point)
        if self.projection.vertical:
            y_m *= self.exaggeration
        return ScenePoint(x_m, y_m)

    def y_for_z(self, z_m: float) -> float:
        if not self.projection.vertical:
            return z_m
        return (z_m - self.projection.origin[2]) * self.exaggeration

    def dimension(
        self,
        first: Point3D,
        second: Point3D,
        value_m: float,
        *,
        side: str = "auto",
        priority: int = 50,
        label: str | None = None,
    ) -> Dimension:
        return Dimension(
            start=self.project(first),
            end=self.project(second),
            text=_format_length(value_m, self.translator, self.display_units),
            side=side,
            priority=priority,
            label=label,
        )

    def vertical_dimension(
        self,
        x_scene: float,
        z_start_m: float,
        z_end_m: float,
        value_m: float,
        *,
        side: str = "auto",
        priority: int = 50,
        label: str | None = None,
    ) -> Dimension:
        return Dimension(
            start=ScenePoint(x_scene, self.y_for_z(z_start_m)),
            end=ScenePoint(x_scene, self.y_for_z(z_end_m)),
            text=_format_length(value_m, self.translator, self.display_units),
            side=side,
            priority=priority,
            label=label,
        )

    def horizontal_dimension(
        self,
        y_scene: float,
        x_start_scene: float,
        x_end_scene: float,
        value_m: float,
        *,
        side: str = "auto",
        priority: int = 50,
        label: str | None = None,
    ) -> Dimension:
        return Dimension(
            start=ScenePoint(x_start_scene, y_scene),
            end=ScenePoint(x_end_scene, y_scene),
            text=_format_length(value_m, self.translator, self.display_units),
            side=side,
            priority=priority,
            label=label,
        )

    def between_scene(
        self,
        first: ScenePoint,
        second: ScenePoint,
        value_m: float,
        *,
        side: str = "auto",
        priority: int = 50,
        label: str | None = None,
    ) -> Dimension:
        return Dimension(
            start=first,
            end=second,
            text=_format_length(value_m, self.translator, self.display_units),
            side=side,
            priority=priority,
            label=label,
        )


def _scene_extents(points: tuple[ScenePoint, ...]) -> tuple[float, float, float, float] | None:
    if not points:
        return None
    return (
        min(point.x_m for point in points),
        max(point.x_m for point in points),
        min(point.y_m for point in points),
        max(point.y_m for point in points),
    )


def _model_z_extents(model: AntennaModel) -> tuple[float, float]:
    zs = [point.z_m for wire in model.wires for point in (wire.start, wire.end)]
    return min(zs), max(zs)


def _perpendicular_distance(first: Wire, second: Wire) -> float:
    """Return the perpendicular distance from ``second`` to ``first``'s line.

    Folded elements are parallel, so this is their center-to-center spacing.
    The calculation is three-dimensional: a vertical folded dipole separates
    its long conductors along Z while a horizontal folded dipole separates them
    in the XY plane.
    """

    dx = first.end.x_m - first.start.x_m
    dy = first.end.y_m - first.start.y_m
    dz = first.end.z_m - first.start.z_m
    length = math.sqrt(dx * dx + dy * dy + dz * dz)
    if length <= 1e-12:
        return math.dist(
            (first.start.x_m, first.start.y_m, first.start.z_m),
            (second.start.x_m, second.start.y_m, second.start.z_m),
        )
    vx = second.start.x_m - first.start.x_m
    vy = second.start.y_m - first.start.y_m
    vz = second.start.z_m - first.start.z_m
    cross_x = vy * dz - vz * dy
    cross_y = vz * dx - vx * dz
    cross_z = vx * dy - vy * dx
    return math.sqrt(cross_x * cross_x + cross_y * cross_y + cross_z * cross_z) / length


def _load_markers(model: AntennaModel, factory: _Factory) -> tuple[SceneMarker, ...]:
    markers: list[SceneMarker] = []
    for index, load in enumerate(model.loads, start=1):
        wire = model.wire_by_id(load.wire_id)
        ratio = min(max(load.offset_m / wire.length_m, 0.0), 1.0)
        markers.append(
            SceneMarker(
                point=factory.project(_wire_point(wire, ratio)),
                kind="load",
                label=f"L{index}",
                priority=60,
            )
        )
    return tuple(markers)


def _feed_marker(model: AntennaModel, factory: _Factory, translator: Translator) -> SceneMarker:
    feed_wire = model.feed_wire
    ratio = min(max(model.feed.offset_m / feed_wire.length_m, 0.0), 1.0)
    return SceneMarker(
        point=factory.project(_wire_point(feed_wire, ratio)),
        kind="feed",
        label=translator.t("geometry.feed"),
        priority=90,
    )


def _source_markers(model: AntennaModel, factory: _Factory) -> tuple[SceneMarker, ...]:
    markers: list[SceneMarker] = []
    for index, source in enumerate(model.sources, start=2):
        wire = model.wire_by_id(source.wire_id)
        ratio = min(max(source.offset_m / wire.length_m, 0.0), 1.0)
        markers.append(
            SceneMarker(
                point=factory.project(_wire_point(wire, ratio)),
                kind="source",
                label=f"S{index} {source.amplitude * 100.0:.0f}% {source.phase_deg:.0f}°",
                priority=80,
            )
        )
    return tuple(markers)


def _add_feed_and_load_dimensions(
    model: AntennaModel,
    wire: Wire,
    factory: _Factory,
    dimensions: list[Dimension],
    translator: Translator | None,
    side: str,
    *,
    load_datum: str = "start",
) -> None:
    feed_wire = model.feed_wire
    feed_point = _wire_point(feed_wire, 0.0)
    if feed_wire.length_m > 1e-9:
        feed_ratio = min(max(model.feed.offset_m / feed_wire.length_m, 0.0), 1.0)
        feed_point = _wire_point(feed_wire, feed_ratio)
        if 1e-6 < feed_ratio < 1.0 - 1e-6:
            dimensions.append(
                factory.dimension(
                    feed_wire.start,
                    feed_point,
                    feed_wire.length_m * feed_ratio,
                    side=side,
                    priority=80,
                    label=translator.t("geometry.feed_offset") if translator else None,
                )
            )
    datum = feed_point if load_datum == "feed" else wire.start
    for load_index, load in enumerate(model.loads, start=1):
        if load.wire_id != wire.id:
            continue
        load_point = _wire_point(wire, load.offset_m / wire.length_m)
        value_m = (
            abs(load.offset_m - model.feed.offset_m) if load_datum == "feed" else load.offset_m
        )
        dimensions.append(
            factory.dimension(
                datum,
                load_point,
                value_m,
                side=side,
                priority=70,
                label=f"L{load_index}",
            )
        )


def _add_single_wire_dimensions(
    model: AntennaModel,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str] | None = None,
    translator: Translator | None = None,
) -> None:
    wire = model.wires[0]
    min_z, max_z = _model_z_extents(model)
    feed_wire = model.feed_wire
    feed_ratio = model.feed.offset_m / feed_wire.length_m
    feed_z = feed_wire.start.z_m + (feed_wire.end.z_m - feed_wire.start.z_m) * feed_ratio
    start = factory.project(wire.start)
    end = factory.project(wire.end)
    projected_length = start.distance_to(end)
    if wire.length_m > 1e-9:
        value_m = wire.length_m
        if projected_length > 1e-9 and abs(projected_length - wire.length_m) > 1e-6:
            value_m = projected_length
            if notes is not None and translator is not None:
                notes.append(
                    translator.t(
                        "geometry.projected_length_note",
                        length=_format_length(wire.length_m, translator, factory.display_units),
                        projected=_format_length(
                            projected_length,
                            translator,
                            factory.display_units,
                        ),
                    )
                )
        dimensions.append(
            factory.dimension(wire.start, wire.end, value_m, side="auto", priority=85)
        )
    if factory.projection.vertical:
        dimensions.append(
            factory.vertical_dimension(
                max(start.x_m, end.x_m),
                0.0,
                max_z,
                max_z,
                side="right",
                priority=75,
            )
        )
        if min_z > 1e-6 and min_z < max_z - 1e-6:
            dimensions.append(
                factory.vertical_dimension(
                    min(start.x_m, end.x_m),
                    0.0,
                    min_z,
                    min_z,
                    side="left",
                    priority=65,
                )
            )
        if abs(feed_z - min_z) > 1e-6 and abs(feed_z - max_z) > 1e-6:
            dimensions.append(
                factory.vertical_dimension(
                    min(start.x_m, end.x_m),
                    0.0,
                    feed_z,
                    feed_z,
                    side="left",
                    priority=60,
                )
            )
        offset_side = "below" if abs(wire.end.z_m - wire.start.z_m) < 1e-9 else "left"
        _add_feed_and_load_dimensions(
            model,
            wire,
            factory,
            dimensions,
            translator,
            offset_side,
        )
    elif abs(wire.end.z_m - wire.start.z_m) < 1e-9:
        feed_point = factory.project(_wire_point(feed_wire, feed_ratio))
        if feed_ratio > 1e-6 and feed_ratio < 1.0 - 1e-6:
            feed_offset = feed_wire.length_m * feed_ratio
            dimensions.append(
                factory.dimension(
                    wire.start,
                    _wire_point(feed_wire, feed_ratio),
                    feed_offset,
                    side="below",
                    priority=65,
                )
            )
        if abs(feed_point.x_m - min(start.x_m, end.x_m)) > 1e-6:
            dimensions.append(
                factory.dimension(
                    _wire_point(feed_wire, feed_ratio),
                    wire.end,
                    feed_wire.length_m * (1.0 - feed_ratio),
                    side="below",
                    priority=55,
                )
            )


def _add_folded_spacing_inset(
    factory: _Factory,
    spacing: float,
    translator: Translator,
    insets: list[SceneInset],
    *,
    vertical: bool = False,
) -> None:
    if spacing <= 1e-9:
        return
    length = max(spacing * 3.0, 0.1)
    text = _format_length(spacing, translator, factory.display_units)
    if vertical:
        polylines = (
            ScenePolyline(
                (ScenePoint(0.0, 0.0), ScenePoint(length, 0.0)),
                role="wire",
            ),
            ScenePolyline(
                (ScenePoint(0.0, spacing), ScenePoint(length, spacing)),
                role="wire",
            ),
        )
        dimensions = (
            Dimension(
                start=ScenePoint(length / 2.0, 0.0),
                end=ScenePoint(length / 2.0, spacing),
                text=text,
                side="left",
                priority=90,
            ),
        )
    else:
        height = max(spacing * 3.0, 0.1)
        polylines = (
            ScenePolyline(
                (ScenePoint(-spacing / 2.0, 0.0), ScenePoint(-spacing / 2.0, height)),
                role="wire",
            ),
            ScenePolyline(
                (ScenePoint(spacing / 2.0, 0.0), ScenePoint(spacing / 2.0, height)),
                role="wire",
            ),
        )
        dimensions = (
            Dimension(
                start=ScenePoint(-spacing / 2.0, 0.0),
                end=ScenePoint(spacing / 2.0, 0.0),
                text=text,
                side="below",
                priority=90,
            ),
        )
    insets.append(
        SceneInset(
            label=translator.t("geometry.detail_spacing"),
            polylines=polylines,
            dimensions=dimensions,
        )
    )


def _add_folded_dimensions(
    model: AntennaModel,
    parameters: object | None,
    factory: _Factory,
    dimensions: list[Dimension],
    insets: list[SceneInset],
    translator: Translator,
) -> None:
    long_wires = sorted(model.wires, key=lambda wire: wire.length_m, reverse=True)[:2]
    if len(long_wires) < 2:
        return
    element, other = long_wires
    spacing = _perpendicular_distance(element, other)
    mid_element = _wire_point(element, 0.5)
    mid_other = _wire_point(other, 0.5)
    horizontal_gap = math.hypot(
        mid_element.x_m - mid_other.x_m,
        mid_element.y_m - mid_other.y_m,
    )
    vertical_spacing = abs(mid_element.z_m - mid_other.z_m) > horizontal_gap
    min_z, max_z = _model_z_extents(model)
    dimensions.append(
        factory.dimension(element.start, element.end, element.length_m, side="auto", priority=80)
    )
    if factory.projection.vertical:
        dimensions.append(
            factory.vertical_dimension(
                max(factory.project(element.start).x_m, factory.project(element.end).x_m),
                0.0,
                max_z,
                max_z,
                side="right",
                priority=70,
            )
        )
        if min_z > 1e-6 and min_z < max_z - 1e-6:
            dimensions.append(
                factory.vertical_dimension(
                    min(factory.project(other.start).x_m, factory.project(other.end).x_m),
                    0.0,
                    min_z,
                    min_z,
                    side="left",
                    priority=60,
                )
            )
        if isinstance(parameters, FoldedDipoleParameters):
            _add_folded_spacing_inset(
                factory,
                spacing,
                translator,
                insets,
                vertical=vertical_spacing,
            )
    elif vertical_spacing:
        _add_folded_spacing_inset(
            factory,
            spacing,
            translator,
            insets,
            vertical=True,
        )
    else:
        dimensions.append(
            factory.dimension(
                mid_element,
                mid_other,
                spacing,
                side="below",
                priority=75,
            )
        )
        if element.length_m > 1e-9 and spacing / element.length_m < 0.02:
            _add_folded_spacing_inset(factory, spacing, translator, insets)


def _add_cobweb_dimensions(
    model: AntennaModel,
    parameters: CobwebParameters,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
    translator: Translator,
) -> None:
    largest = max(
        parameters.bands,
        key=lambda band: band.side_m(parameters.minimum_tip_gap_m),
    )
    side = parameters.model_side_m(largest)
    height = parameters.height_m
    points = [point for wire in model.wires for point in (wire.start, wire.end)]
    if not points:
        return
    projected = [factory.project(point) for point in points]
    right_scene_x = max(point.x_m for point in projected)
    dimensions.append(
        factory.vertical_dimension(
            right_scene_x,
            height,
            height + side,
            side,
            side="right",
            priority=80,
        )
    )
    top_wire = model.wire_by_id(f"cobweb-{largest.name}-upper-2")
    if top_wire is not None:
        dimensions.append(
            factory.between_scene(
                factory.project(top_wire.start),
                factory.project(top_wire.end),
                side,
                side="above",
                priority=70,
            )
        )
    notes.append(
        translator.t(
            "geometry.cobweb_note",
            band=largest.name,
            side=f"{side:.4f}",
        )
    )


def _add_loop_dimensions(
    model: AntennaModel,
    parameters: LoopParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
) -> None:
    projected = tuple(
        factory.project(point) for wire in model.wires for point in (wire.start, wire.end)
    )
    extents = _scene_extents(projected)
    if extents is None:
        return
    min_x, max_x, min_y, max_y = extents
    min_z, max_z = _model_z_extents(model)
    horizontal_loop = (
        parameters is not None and parameters.orientation is LoopOrientation.HORIZONTAL
    )
    if factory.projection.vertical:
        dimensions.append(
            factory.horizontal_dimension(
                min_y,
                min_x,
                max_x,
                max_x - min_x,
                side="below",
                priority=65,
            )
        )
        if horizontal_loop:
            dimensions.append(
                factory.vertical_dimension(
                    max_x,
                    0.0,
                    min_z,
                    min_z,
                    side="right",
                    priority=75,
                )
            )
            notes.append(factory.translator.t("geometry.horizontal_plane_edge_on"))
        else:
            dimensions.append(
                factory.vertical_dimension(
                    max_x,
                    min_z,
                    max_z,
                    max_z - min_z,
                    side="right",
                    priority=60,
                )
            )
            dimensions.append(
                factory.vertical_dimension(
                    min_x,
                    0.0,
                    min_z,
                    min_z,
                    side="left",
                    priority=75,
                )
            )
            if len(model.wires) <= 12:
                first = model.wires[0]
                dimensions.append(
                    factory.dimension(
                        first.start,
                        first.end,
                        first.length_m,
                        side="auto",
                        priority=35,
                    )
                )
    else:
        dimensions.append(
            factory.horizontal_dimension(
                min_y,
                min_x,
                max_x,
                max_x - min_x,
                side="below",
                priority=70,
            )
        )
        dimensions.append(
            factory.between_scene(
                ScenePoint(min_x, min_y),
                ScenePoint(min_x, max_y),
                max_y - min_y,
                side="left",
                priority=60,
            )
        )
        if not horizontal_loop and max_y - min_y <= 1e-9:
            notes.append(factory.translator.t("geometry.edge_on"))
    if parameters is not None and parameters.sides > 8:
        notes.append(factory.translator.t("geometry.sides_note", sides=parameters.sides))


def _add_magnetic_loop_dimensions(
    model: AntennaModel,
    parameters: MagneticLoopParameters,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
) -> None:
    projected = tuple(
        factory.project(point) for wire in model.wires for point in (wire.start, wire.end)
    )
    extents = _scene_extents(projected)
    if extents is None:
        return
    min_x, max_x, min_y, max_y = extents
    min_z, max_z = _model_z_extents(model)
    if factory.projection.vertical:
        dimensions.append(
            factory.vertical_dimension(
                max_x,
                0.0,
                min_z,
                parameters.height_m,
                side="right",
                priority=75,
            )
        )
        dimensions.append(
            factory.vertical_dimension(
                min_x,
                0.0,
                max_z,
                parameters.top_height_m,
                side="left",
                priority=60,
            )
        )
        capacitor = next(
            (wire for wire in model.wires if wire.id == CAPACITOR_WIRE_ID),
            None,
        )
        if capacitor is not None:
            dimensions.append(
                factory.dimension(
                    capacitor.start,
                    capacitor.end,
                    parameters.gap_length_m,
                    side="above",
                    priority=85,
                    label=factory.translator.t("geometry.gap"),
                )
            )
    else:
        dimensions.append(
            factory.between_scene(
                ScenePoint(min_x, min_y),
                ScenePoint(min_x, max_y),
                max_y - min_y,
                side="left",
                priority=60,
            )
        )
        notes.append(factory.translator.t("geometry.vertical_plane_edge_on"))
    notes.append(
        factory.translator.t(
            "magnetic_loop.diameter_note",
            diameter=_format_length(
                parameters.diameter_m,
                factory.translator,
                factory.display_units,
            ),
        )
    )


def _add_j_pole_dimensions(
    model: AntennaModel,
    parameters: object | None,
    factory: _Factory,
    dimensions: list[Dimension],
    insets: list[SceneInset],
    translator: Translator,
) -> None:
    verticals = tuple(
        wire
        for wire in model.wires
        if math.hypot(
            wire.end.x_m - wire.start.x_m,
            wire.end.y_m - wire.start.y_m,
        )
        <= 1e-9
    )
    if len(verticals) < 2:
        return
    folded = is_folded_j_pole(parameters, model)
    if folded:
        radiator = next((wire for wire in verticals if wire.id == "right-upper"), None)
        stub = next((wire for wire in verticals if wire.id == "right-lower"), None)
    else:
        radiator = max(verticals, key=lambda wire: wire.length_m)
        stub = min(verticals, key=lambda wire: wire.length_m)
    if radiator is None or stub is None:
        return
    min_z, max_z = _model_z_extents(model)
    radiator_x = factory.project(radiator.start).x_m
    stub_x = factory.project(stub.start).x_m
    if not factory.projection.vertical:
        vertical_xs = [factory.project(wire.start).x_m for wire in verticals]
        left_x = min(vertical_xs)
        right_x = max(vertical_xs)
        base_y = factory.project(radiator.start).y_m
        dimensions.append(
            factory.between_scene(
                ScenePoint(left_x, base_y),
                ScenePoint(right_x, base_y),
                abs(right_x - left_x),
                side="below",
                priority=80,
            )
        )
        return
    dimensions.append(
        factory.vertical_dimension(
            radiator_x,
            min(radiator.start.z_m, radiator.end.z_m),
            max(radiator.start.z_m, radiator.end.z_m),
            radiator.length_m,
            side="right",
            priority=85,
            label=translator.t("geometry.upper_section" if folded else "geometry.radiator"),
        )
    )
    dimensions.append(
        factory.vertical_dimension(
            stub_x,
            min(stub.start.z_m, stub.end.z_m),
            max(stub.start.z_m, stub.end.z_m),
            stub.length_m,
            side="left",
            priority=80,
            label=translator.t("geometry.lower_section" if folded else "geometry.stub"),
        )
    )
    dimensions.append(
        factory.vertical_dimension(
            min(radiator_x, stub_x),
            0.0,
            min_z,
            min_z,
            side="left",
            priority=75,
            label=translator.t("field.base_height"),
        )
    )
    vertical_xs = [factory.project(wire.start).x_m for wire in verticals]
    left_x = min(vertical_xs)
    right_x = max(vertical_xs)
    spacing = abs(right_x - left_x)
    base_z = min_z
    dimensions.append(
        factory.horizontal_dimension(
            factory.y_for_z(base_z) - max(spacing * 0.35, 0.08),
            left_x,
            right_x,
            spacing,
            side="below",
            priority=70,
            label=translator.t("field.spacing"),
        )
    )
    if folded:
        gap_bottom = min(stub.start.z_m, stub.end.z_m)
        gap_top = max(stub.start.z_m, stub.end.z_m)
        for wire in model.wires:
            if wire.id == "right-upper":
                gap_top = min(wire.start.z_m, wire.end.z_m)
            if wire.id == "right-lower":
                gap_bottom = max(wire.start.z_m, wire.end.z_m)
        gap = max(gap_top - gap_bottom, 0.0)
        if gap > 0.0:
            dimensions.append(
                factory.vertical_dimension(
                    max(radiator_x, stub_x),
                    gap_bottom,
                    gap_top,
                    gap,
                    side="right",
                    priority=90,
                    label=translator.t("geometry.gap"),
                )
            )
            insets.append(
                _j_pole_gap_inset(
                    model,
                    parameters,
                    factory,
                    translator,
                    gap_bottom,
                    gap_top,
                    spacing,
                )
            )
    feed_wire = model.feed_wire
    feed_ratio = min(max(model.feed.offset_m / feed_wire.length_m, 0.0), 1.0)
    feed_point = _wire_point(feed_wire, feed_ratio)
    feed_base_z = min(feed_wire.start.z_m, feed_wire.end.z_m)
    feed_offset = abs(feed_point.z_m - feed_base_z)
    if feed_offset > 1e-6:
        dimensions.append(
            factory.vertical_dimension(
                max(radiator_x, stub_x),
                feed_base_z,
                feed_point.z_m,
                feed_offset,
                side="right",
                priority=90,
                label=translator.t("geometry.feed_offset"),
            )
        )
    if folded:
        dimensions.append(
            factory.vertical_dimension(
                min(radiator_x, stub_x),
                min_z,
                max_z,
                max_z - min_z,
                side="left",
                priority=55,
                label=translator.t("geometry.left_leg"),
            )
        )


def _j_pole_gap_inset(
    model: AntennaModel,
    parameters: object | None,
    factory: _Factory,
    translator: Translator,
    gap_bottom_z: float,
    gap_top_z: float,
    spacing: float,
) -> SceneInset:
    gap = max(gap_top_z - gap_bottom_z, 1e-6)
    x = max(
        (factory.project(wire.start).x_m for wire in model.wires),
        default=spacing,
    )
    low = gap_bottom_z - 3.0 * gap
    high = gap_top_z + 3.0 * gap
    polylines = (
        ScenePolyline(
            (ScenePoint(x, low), ScenePoint(x, gap_bottom_z)),
            role="wire",
        ),
        ScenePolyline(
            (ScenePoint(x, gap_top_z), ScenePoint(x, high)),
            role="wire",
        ),
        ScenePolyline(
            (
                ScenePoint(x - spacing * 0.35, gap_bottom_z),
                ScenePoint(x + spacing * 0.35, gap_bottom_z),
            ),
            role="construction",
            style="dashed",
            width=1.0,
        ),
        ScenePolyline(
            (ScenePoint(x - spacing * 0.35, gap_top_z), ScenePoint(x + spacing * 0.35, gap_top_z)),
            role="construction",
            style="dashed",
            width=1.0,
        ),
    )
    dimensions = (
        Dimension(
            start=ScenePoint(x, gap_bottom_z),
            end=ScenePoint(x, gap_top_z),
            text=_format_length(gap, translator, factory.display_units),
            side="right",
            priority=100,
        ),
    )
    return SceneInset(
        label=translator.t("geometry.detail_gap"),
        polylines=polylines,
        dimensions=dimensions,
    )


def _add_scv_dimensions(
    model: AntennaModel,
    parameters: ScvParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
    translator: Translator,
) -> None:
    min_z, max_z = _model_z_extents(model)
    verticals = tuple(
        wire
        for wire in model.wires
        if math.hypot(
            wire.end.x_m - wire.start.x_m,
            wire.end.y_m - wire.start.y_m,
        )
        <= 1e-9
    )
    if len(verticals) < 2:
        return
    top_points = [wire.start if wire.start.z_m >= wire.end.z_m else wire.end for wire in verticals]
    top_pairs = [
        (first, second)
        for index, first in enumerate(top_points)
        for second in top_points[index + 1 :]
    ]
    left_top, right_top = max(
        top_pairs,
        key=lambda pair: factory.project(pair[0]).distance_to(factory.project(pair[1])),
    )
    if isinstance(parameters, ScvParameters):
        horizontal_length = parameters.horizontal_length_m
        vertical_height = parameters.vertical_height_m
    else:
        horizontal_length = max(
            math.hypot(
                point.x_m - other.x_m,
                point.y_m - other.y_m,
            )
            for wire in verticals
            for point in (wire.start, wire.end)
            for other_wire in verticals
            for other in (other_wire.start, other_wire.end)
            if math.isclose(point.z_m, max_z, abs_tol=1e-6)
            and math.isclose(other.z_m, max_z, abs_tol=1e-6)
        )
        vertical_height = max_z - min_z
    if factory.projection.vertical:
        dimensions.append(
            factory.dimension(
                left_top,
                right_top,
                horizontal_length,
                side="below",
                priority=90,
                label=translator.t("geometry.span"),
            )
        )
        dimensions.append(
            factory.vertical_dimension(
                factory.project(right_top).x_m,
                min_z,
                max_z,
                vertical_height,
                side="right",
                priority=80,
            )
        )
        if min_z > 1e-6:
            dimensions.append(
                factory.vertical_dimension(
                    factory.project(left_top).x_m,
                    0.0,
                    min_z,
                    min_z,
                    side="left",
                    priority=60,
                )
            )
        feed_wire = model.feed_wire
        if feed_wire.length_m > 1e-9:
            feed_ratio = min(max(model.feed.offset_m / feed_wire.length_m, 0.0), 1.0)
            feed_point = _wire_point(feed_wire, feed_ratio)
            feed_offset = max_z - feed_point.z_m
            if feed_offset > 1e-6:
                dimensions.append(
                    factory.vertical_dimension(
                        factory.project(feed_wire.start).x_m,
                        feed_point.z_m,
                        max_z,
                        feed_offset,
                        side="right",
                        priority=70,
                        label=translator.t("scv.feed_offset"),
                    )
                )
    else:
        dimensions.append(
            factory.dimension(
                left_top,
                right_top,
                horizontal_length,
                side="above",
                priority=80,
            )
        )
        notes.append(translator.t("geometry.vertical_plane_edge_on"))


def _add_biquad_dimensions(
    model: AntennaModel,
    parameters: BiquadParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
    translator: Translator,
) -> None:
    min_z, max_z = _model_z_extents(model)
    rails = tuple(
        wire
        for wire in model.wires
        if math.isclose(wire.start.z_m, wire.end.z_m, abs_tol=1e-9)
        and math.hypot(
            wire.end.x_m - wire.start.x_m,
            wire.end.y_m - wire.start.y_m,
        )
        > 1e-9
    )
    if not rails:
        return
    top = max(
        (wire for wire in rails if math.isclose(wire.start.z_m, max_z, abs_tol=1e-9)),
        key=lambda wire: math.hypot(
            wire.end.x_m - wire.start.x_m,
            wire.end.y_m - wire.start.y_m,
        ),
    )
    left = top.start if top.start.x_m <= top.end.x_m else top.end
    right = top.end if top.start.x_m <= top.end.x_m else top.start
    width = math.hypot(
        top.end.x_m - top.start.x_m,
        top.end.y_m - top.start.y_m,
    )
    if factory.projection.vertical:
        dimensions.append(factory.dimension(left, right, width, side="above", priority=90))
        dimensions.append(
            factory.vertical_dimension(
                factory.project(right).x_m,
                min_z,
                max_z,
                max_z - min_z,
                side="right",
                priority=85,
            )
        )
        if min_z > 1e-6:
            dimensions.append(
                factory.vertical_dimension(
                    factory.project(left).x_m,
                    0.0,
                    min_z,
                    min_z,
                    side="left",
                    priority=60,
                )
            )
        if parameters is not None:
            right_side = next(
                (
                    wire
                    for wire in model.wires
                    if wire.id == f"biquad-right-{parameters.loop_count - 1}"
                ),
                None,
            )
            if right_side is not None:
                dimensions.append(
                    factory.dimension(
                        right_side.start,
                        right_side.end,
                        parameters.loop_side_m,
                        side="left",
                        priority=75,
                        label=translator.t("biquad.loop_side"),
                    )
                )
            notes.append(
                translator.t(
                    "biquad.reflector_spacing_note",
                    spacing=_format_length(
                        parameters.reflector_spacing_m,
                        translator,
                        factory.display_units,
                    ),
                )
            )
        return
    xs = [point.x_m for wire in model.wires for point in (wire.start, wire.end)]
    ys = [point.y_m for wire in model.wires for point in (wire.start, wire.end)]
    dimensions.append(
        Dimension(
            start=ScenePoint(min(xs), min(ys)),
            end=ScenePoint(max(xs), min(ys)),
            text=_format_length(max(xs) - min(xs), translator, factory.display_units),
            side="below",
            priority=85,
        )
    )
    if parameters is not None and parameters.reflector_enabled:
        dimensions.append(
            Dimension(
                start=ScenePoint(max(xs), min(ys)),
                end=ScenePoint(max(xs), max(ys)),
                text=_format_length(
                    parameters.reflector_spacing_m,
                    translator,
                    factory.display_units,
                ),
                side="right",
                priority=80,
            )
        )
    notes.append(translator.t("geometry.vertical_plane_edge_on"))


def _add_beverage_dimensions(
    model: AntennaModel,
    parameters: BeverageParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
    translator: Translator,
) -> None:
    horizontal = next(
        (wire for wire in model.wires if wire.id == BEVERAGE_WIRE_ID),
        None,
    )
    if horizontal is None:
        horizontal = max(model.wires, key=lambda item: item.length_m)
    feed_point = model.feed_wire.point_at(model.feed.offset_m)
    near = (
        horizontal.start
        if horizontal.start.distance_to(feed_point) <= horizontal.end.distance_to(feed_point)
        else horizontal.end
    )
    far = horizontal.end if near == horizontal.start else horizontal.start
    length = horizontal.length_m
    height = near.z_m
    dimensions.append(factory.dimension(near, far, length, side="above", priority=90))
    if factory.projection.vertical:
        x_scene = factory.project(far).x_m
        dimensions.append(
            factory.vertical_dimension(
                x_scene,
                0.0,
                height,
                height,
                side="right",
                priority=80,
            )
        )
    if parameters is not None:
        notes.append(
            translator.t(
                "beverage.transformer_note",
                ratio=f"{parameters.transformer_ratio:.1f}:1",
            )
        )
        if parameters.termination_enabled:
            notes.append(
                translator.t(
                    "beverage.termination_note",
                    resistance=f"{parameters.termination_resistance_ohm:.1f} Ω",
                )
            )


def _add_loaded_dipole_dimensions(
    model: AntennaModel,
    parameters: LoadedDipoleParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
    translator: Translator,
) -> None:
    wire = model.feed_wire
    horizontal = abs(wire.end.z_m - wire.start.z_m) < 1e-9
    if factory.projection.vertical:
        dimensions.append(
            factory.dimension(
                wire.start,
                wire.end,
                wire.length_m,
                side="below" if horizontal else "right",
                priority=90,
                label=translator.t("field.length"),
            )
        )
        if wire.start.z_m > 1e-6:
            dimensions.append(
                factory.vertical_dimension(
                    factory.project(wire.start).x_m,
                    0.0,
                    wire.start.z_m,
                    wire.start.z_m,
                    side="left",
                    priority=60,
                )
            )
    else:
        dimensions.append(
            factory.dimension(
                wire.start,
                wire.end,
                wire.length_m,
                side="above",
                priority=85,
                label=translator.t("field.length"),
            )
        )
        dimensions.append(
            factory.vertical_dimension(
                factory.project(wire.end).x_m,
                0.0,
                wire.start.z_m,
                wire.start.z_m,
                side="right",
                priority=60,
            )
        )
    offset_side = "below" if abs(wire.end.z_m - wire.start.z_m) < 1e-9 else "left"
    _add_feed_and_load_dimensions(
        model,
        wire,
        factory,
        dimensions,
        translator,
        offset_side,
        load_datum="feed",
    )
    if parameters is not None and parameters.coil_active:
        notes.append(
            translator.t(
                "loaded_dipole.coil_note",
                inductance=parameters.loading_coil_inductance_h * 1e6,
                offset=_format_length(
                    parameters.link_offset_m,
                    translator,
                    factory.display_units,
                ),
            )
        )


def _add_phased_vertical_dimensions(
    model: AntennaModel,
    parameters: PhasedVerticalParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
    translator: Translator,
) -> None:
    verticals = tuple(wire for wire in model.wires if wire.id.startswith("phased-vertical-"))
    if not verticals:
        verticals = tuple(wire for wire in model.wires if abs(wire.end.z_m - wire.start.z_m) > 1e-9)
    if not verticals:
        return
    primary = verticals[0]
    height = primary.length_m
    base_height = min(primary.start.z_m, primary.end.z_m)
    if factory.projection.vertical:
        x_scene = factory.project(primary.start).x_m
        dimensions.append(
            factory.vertical_dimension(
                x_scene,
                min(primary.start.z_m, primary.end.z_m),
                max(primary.start.z_m, primary.end.z_m),
                height,
                side="right",
                priority=90,
            )
        )
        if base_height > 1e-6:
            dimensions.append(
                factory.vertical_dimension(
                    x_scene,
                    0.0,
                    base_height,
                    base_height,
                    side="left",
                    priority=60,
                )
            )
        if parameters is not None and len(verticals) > 1:
            first_scene = factory.project(primary.start)
            second_scene = factory.project(verticals[1].start)
            dimensions.append(
                factory.between_scene(
                    first_scene,
                    second_scene,
                    parameters.spacing_m,
                    side="below",
                    priority=75,
                )
            )
    else:
        first_scene = factory.project(verticals[0].start)
        last_scene = factory.project(verticals[-1].start)
        if parameters is not None:
            dimensions.append(
                factory.between_scene(
                    first_scene,
                    last_scene,
                    parameters.spacing_m * max(len(verticals) - 1, 1),
                    side="below",
                    priority=90,
                )
            )
            if len(verticals) > 1:
                dimensions.append(
                    factory.between_scene(
                        first_scene,
                        factory.project(verticals[1].start),
                        parameters.spacing_m,
                        side="below",
                        priority=80,
                    )
                )
    if parameters is not None:
        notes.append(
            translator.t(
                "phased_vertical.phase_note",
                phase=f"{parameters.phase_step_deg:.1f}",
                taper=f"{parameters.amplitude_taper * 100.0:.0f}",
            )
        )


def _add_hexbeam_dimensions(
    model: AntennaModel,
    parameters: HexbeamParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    angular_dimensions: list[AngularDimension],
    insets: list[SceneInset],
    notes: list[str],
    translator: Translator,
    *,
    active_band: str | None = None,
) -> None:
    if parameters is None:
        return
    bands = parameters.resolved_bands
    band_index = _hexbeam_band_index(parameters, active_band)
    band = bands[band_index]
    prefix = "hexbeam-" if band_index == 0 else f"hexbeam-band{band_index + 1}-"
    radius_m = parameters.band_radius_m(band)
    band_height = parameters.height_m + band.vertical_offset_m
    driver_left_inner = next(
        (wire for wire in model.wires if wire.id == f"{prefix}driver-left-inner"),
        None,
    )
    driver_left = next(
        (wire for wire in model.wires if wire.id == f"{prefix}driver-left-tip"),
        None,
    )
    driver_right = next(
        (wire for wire in model.wires if wire.id == f"{prefix}driver-right-tip"),
        None,
    )
    reflector_left_inner = next(
        (wire for wire in model.wires if wire.id == f"{prefix}reflector-left-inner"),
        None,
    )
    reflector_left = next(
        (wire for wire in model.wires if wire.id == f"{prefix}reflector-left-tip"),
        None,
    )
    reflector_right = next(
        (wire for wire in model.wires if wire.id == f"{prefix}reflector-right-tip"),
        None,
    )
    reflector_right_inner = next(
        (wire for wire in model.wires if wire.id == f"{prefix}reflector-right-inner"),
        None,
    )
    span_left = (
        reflector_left_inner.start
        if reflector_left_inner is not None
        else (driver_left.end if driver_left is not None else None)
    )
    span_right = (
        reflector_right_inner.start
        if reflector_right_inner is not None
        else (driver_right.end if driver_right is not None else None)
    )
    if span_left is not None and span_right is not None:
        dimensions.append(
            factory.between_scene(
                factory.project(span_left),
                factory.project(span_right),
                2.0 * radius_m,
                side="left",
                priority=95,
                label=translator.t("geometry.span"),
            )
        )
    if driver_left is not None and reflector_left is not None and not factory.projection.vertical:
        clear_gap = driver_left.end.distance_to(reflector_left.start)
        gap_start = driver_left.end
        gap_end = reflector_left.start
        if driver_right is not None and reflector_right is not None:
            right_gap = driver_right.end.distance_to(reflector_right.start)
            if right_gap < clear_gap:
                clear_gap = right_gap
                gap_start = driver_right.end
                gap_end = reflector_right.start
        dimensions.append(
            factory.between_scene(
                factory.project(gap_start),
                factory.project(gap_end),
                clear_gap,
                side="right",
                priority=95,
                label=translator.t("geometry.gap"),
            )
        )
        notes.append(
            translator.t(
                "hexbeam.tip_gap_note",
                gap=_format_length(clear_gap, translator, factory.display_units),
            )
        )
    if not factory.projection.vertical:
        if reflector_left_inner is not None:
            azimuth = math.radians(parameters.azimuth_deg)
            lateral_vertex = Point3D(
                -radius_m * math.sin(azimuth),
                radius_m * math.cos(azimuth),
                band_height,
            )
            dimensions.append(
                factory.dimension(
                    Point3D(0.0, 0.0, band_height),
                    lateral_vertex,
                    radius_m,
                    side="left",
                    priority=85,
                    label=translator.t("hexbeam.turning_radius"),
                )
            )
        if driver_left_inner is not None and driver_left is not None:
            feed_wire = next(
                (wire for wire in model.wires if wire.id == f"{prefix}feed"),
                None,
            )
            if feed_wire is not None:
                center = _wire_point(feed_wire, 0.5)
                forward = (
                    feed_wire.end if feed_wire.end.x_m >= feed_wire.start.x_m else feed_wire.start
                )
                apex = driver_left_inner.end
                spreader_angle = _included_angle(center, forward, apex)
                bend_angle = _included_angle(apex, driver_left_inner.start, driver_left.end)
                angular_dimensions.append(
                    AngularDimension(
                        center=factory.project(center),
                        first=factory.project(forward),
                        second=factory.project(apex),
                        text=f"{spreader_angle:.1f}°",
                        priority=90,
                    )
                )
                notes.append(
                    translator.t(
                        "hexbeam.spreader_angle_note",
                        spreader=f"{spreader_angle:.1f}",
                        bend=f"{bend_angle:.1f}",
                    )
                )
            half_specs = (
                (driver_left_inner, "Di", "left"),
                (driver_left, "Do", "right"),
                (reflector_left_inner, "Ri", "left"),
                (reflector_left, "Ro", "right"),
            )
            half_wires = tuple(wire for wire, _label, _side in half_specs if wire is not None)
            half_dimensions: list[Dimension] = []
            for wire, label, side in half_specs:
                if wire is None:
                    continue
                half_dimensions.append(
                    factory.dimension(
                        wire.start,
                        wire.end,
                        wire.length_m,
                        side=side,
                        priority=90,
                        label=label,
                    )
                )
            if driver_left is not None and reflector_left is not None:
                inset_gap = driver_left.end.distance_to(reflector_left.start)
                half_dimensions.append(
                    factory.between_scene(
                        factory.project(driver_left.end),
                        factory.project(reflector_left.start),
                        inset_gap,
                        side="above",
                        priority=100,
                        label=translator.t("geometry.gap"),
                    )
                )
            if len(half_wires) >= 2:
                insets.append(
                    SceneInset(
                        label=translator.t("geometry.detail_half"),
                        polylines=tuple(
                            ScenePolyline(
                                (factory.project(wire.start), factory.project(wire.end)),
                                role="wire",
                            )
                            for wire in half_wires
                        ),
                        dimensions=tuple(half_dimensions),
                    )
                )
    if factory.projection.vertical:
        dimensions.append(
            factory.vertical_dimension(
                factory.project(driver_left.start).x_m if driver_left else 0.0,
                0.0,
                band_height,
                band_height,
                side="left",
                priority=60,
                label=translator.t("field.height"),
            )
        )
    notes.append(
        translator.t(
            "hexbeam.geometry_note",
            radius=_format_length(radius_m, translator, factory.display_units),
        )
    )
    if len(parameters.bands) > 1:
        notes.append(
            translator.t(
                "hexbeam.multiband_scene_note",
                bands=", ".join(item.label for item in parameters.bands),
                active=band.label,
            )
        )


def _add_trap_yagi_dimensions(
    model: AntennaModel,
    parameters: TrapYagiParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    insets: list[SceneInset],
    notes: list[str],
    translator: Translator,
) -> None:
    if parameters is None:
        return
    elements = tuple(wire for wire in model.wires if wire.id.startswith("trap-yagi-element-"))
    if len(elements) < 2:
        return
    driven = elements[1]
    roles = (
        translator.t("geometry.reflector_element"),
        translator.t("geometry.driven_element"),
        translator.t("geometry.director_element"),
    )
    for index, (element_wire, length_m) in enumerate(
        zip(elements, parameters.element_lengths_m, strict=True)
    ):
        if index == 0:
            side = "left"
        elif index == len(elements) - 1:
            side = "right"
        else:
            side = "above"
        dimensions.append(
            factory.dimension(
                element_wire.start,
                element_wire.end,
                length_m,
                side=side,
                priority=90,
                label=roles[index] if index < len(roles) else None,
            )
        )
    for index, spacing_m in enumerate(parameters.element_spacings_m):
        if index + 1 >= len(elements):
            break
        first_center = _wire_point(elements[index], 0.5)
        second_center = _wire_point(elements[index + 1], 0.5)
        label = (
            translator.t("geometry.reflector_spacing")
            if index == 0
            else translator.t("geometry.director_spacing")
        )
        dimensions.append(
            factory.dimension(
                first_center,
                second_center,
                spacing_m,
                side="below",
                priority=80,
                label=label,
            )
        )
    if factory.projection.vertical:
        dimensions.append(
            factory.vertical_dimension(
                factory.project(driven.start).x_m,
                0.0,
                parameters.height_m,
                parameters.height_m,
                side="left",
                priority=60,
                label=translator.t("field.height"),
            )
        )
    else:
        shapes = [factory.project(point) for wire in elements for point in (wire.start, wire.end)]
        boom_y = min(point.y_m for point in shapes) - 0.1
        dimensions.append(
            factory.horizontal_dimension(
                boom_y,
                factory.project(elements[0].start).x_m,
                factory.project(elements[-1].start).x_m,
                parameters.boom_length_m,
                side="below",
                priority=55,
                label=translator.t("geometry.boom_length"),
            )
        )
        trap_loads = tuple(load for load in model.loads if load.wire_id == driven.id)
        if trap_loads:
            center = _wire_point(driven, 0.5)
            markers: list[SceneMarker] = []
            trap_dimensions: list[Dimension] = []
            for load in trap_loads:
                ratio = min(max(load.offset_m / driven.length_m, 0.0), 1.0)
                point = _wire_point(driven, ratio)
                markers.append(
                    SceneMarker(
                        point=factory.project(point),
                        kind="load",
                        label="T",
                        priority=80,
                    )
                )
            nearest_load = min(
                trap_loads,
                key=lambda load: abs(load.offset_m - driven.length_m / 2.0),
            )
            ratio = min(max(nearest_load.offset_m / driven.length_m, 0.0), 1.0)
            trap_point = _wire_point(driven, ratio)
            trap_dimensions.append(
                factory.dimension(
                    center,
                    trap_point,
                    abs(nearest_load.offset_m - driven.length_m / 2.0),
                    side="below",
                    priority=90,
                    label=translator.t("geometry.trap_inset_label"),
                )
            )
            insets.append(
                SceneInset(
                    label=translator.t("geometry.detail_trap"),
                    polylines=(
                        ScenePolyline(
                            (factory.project(driven.start), factory.project(driven.end)),
                            role="wire",
                        ),
                    ),
                    markers=tuple(markers),
                    dimensions=tuple(trap_dimensions),
                )
            )
    notes.append(
        translator.t(
            "trap_yagi.geometry_note",
            inset=_format_length(parameters.trap_inset_m, translator, factory.display_units),
            trap=f"{parameters.trap_frequency_hz / 1_000_000.0:.3f}",
        )
    )


def _add_discone_dimensions(
    model: AntennaModel,
    parameters: DisconeParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    angular_dimensions: list[AngularDimension],
    notes: list[str],
    translator: Translator,
) -> None:
    if parameters is None:
        return
    cone_wires = tuple(wire for wire in model.wires if wire.id.startswith("discone-cone-"))
    cone = cone_wires[0] if cone_wires else None
    disc = next(
        (wire for wire in model.wires if wire.id.startswith("discone-disc-")),
        None,
    )
    if cone is not None:
        if factory.projection.vertical:
            cone_x = factory.project(cone.start).x_m
            dimensions.append(
                factory.vertical_dimension(
                    cone_x,
                    parameters.base_height_m,
                    parameters.apex_height_m,
                    parameters.cone_height_m,
                    side="right",
                    priority=90,
                )
            )
            dimensions.append(
                factory.vertical_dimension(
                    cone_x,
                    0.0,
                    parameters.base_height_m,
                    parameters.base_height_m,
                    side="left",
                    priority=60,
                )
            )
        else:
            dimensions.append(
                factory.dimension(
                    cone.start,
                    cone.end,
                    parameters.cone_radius_m,
                    side="below",
                    priority=85,
                )
            )
    if disc is not None and not factory.projection.vertical:
        dimensions.append(
            factory.dimension(
                disc.start,
                disc.end,
                parameters.disc_radius_m,
                side="above",
                priority=80,
            )
        )
    if factory.projection.vertical and len(cone_wires) >= 2 and parameters.wire_count % 2 == 0:
        apex = cone_wires[0].start
        first = cone_wires[0].end
        opposite = cone_wires[parameters.wire_count // 2]
        second = opposite.end
        angle = _included_angle(apex, first, second)
        angular_dimensions.append(
            AngularDimension(
                center=factory.project(apex),
                first=factory.project(first),
                second=factory.project(second),
                text=f"{angle:.1f}°",
                priority=90,
            )
        )
    half_angle = math.degrees(math.atan2(parameters.cone_radius_m, parameters.cone_height_m))
    step = 360.0 / parameters.wire_count
    notes.append(
        translator.t(
            "discone.angle_note",
            half=f"{half_angle:.1f}",
            count=parameters.wire_count,
            step=f"{step:.1f}",
        )
    )
    notes.append(translator.t("discone.geometry_note"))


def _add_quad_beam_dimensions(
    model: AntennaModel,
    parameters: QuadBeamParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    insets: list[SceneInset],
    notes: list[str],
    translator: Translator,
) -> None:
    if parameters is None:
        return
    driven_wire = next(
        (wire for wire in model.wires if wire.id == parameters.driven_wire_id),
        None,
    )
    if driven_wire is None:
        return
    driven_x = factory.project(driven_wire.start).x_m
    if factory.projection.vertical:
        dimensions.append(
            factory.vertical_dimension(
                driven_x,
                parameters.height_m,
                parameters.height_m + parameters.loop_side_m,
                parameters.loop_side_m,
                side="right",
                priority=90,
            )
        )
        if parameters.height_m > 1e-6:
            dimensions.append(
                factory.vertical_dimension(
                    driven_x,
                    0.0,
                    parameters.height_m,
                    parameters.height_m,
                    side="left",
                    priority=60,
                )
            )
    reflector_wire = next(
        (wire for wire in model.wires if wire.id.startswith("quad-beam-element-0-")),
        None,
    )
    if reflector_wire is not None:
        reflector_x = factory.project(reflector_wire.start).x_m
        dimensions.append(
            factory.horizontal_dimension(
                factory.y_for_z(0.0) + 0.1,
                reflector_x,
                driven_x,
                parameters.reflector_spacing_m,
                side="below",
                priority=85,
                label=translator.t("geometry.reflector_spacing"),
            )
        )
        dimensions.append(
            factory.horizontal_dimension(
                factory.y_for_z(0.0) + 0.2,
                reflector_x,
                driven_x + parameters.boom_length_m - parameters.reflector_spacing_m,
                parameters.boom_length_m,
                side="below",
                priority=55,
                label=translator.t("geometry.boom_length"),
            )
        )
        if parameters.element_count == 3:
            driven_center = _wire_point(
                model.wire_by_id(f"quad-beam-element-{DRIVEN_ELEMENT_INDEX}-side-0"),
                0.5,
            )
            director_center = _wire_point(
                model.wire_by_id(f"quad-beam-element-{DRIVEN_ELEMENT_INDEX + 1}-side-0"),
                0.5,
            )
            dimensions.append(
                factory.dimension(
                    driven_center,
                    director_center,
                    parameters.director_spacing_m,
                    side="below",
                    priority=80,
                    label=translator.t("geometry.director_spacing"),
                )
            )
    if not factory.projection.vertical:
        loop_labels = (
            translator.t("geometry.reflector_element"),
            translator.t("geometry.driven_element"),
            translator.t("geometry.director_element"),
        )
        for index, side_m in enumerate(parameters.element_sides_m):
            side_wire = model.wire_by_id(f"quad-beam-element-{index}-side-0")
            if index == 0 or index == len(parameters.element_sides_m) - 1:
                side = "right"
            else:
                side = "below"
            dimensions.append(
                factory.dimension(
                    side_wire.start,
                    side_wire.end,
                    side_m,
                    side=side,
                    priority=95 if index == DRIVEN_ELEMENT_INDEX else 90,
                    label=loop_labels[index] if index < len(loop_labels) else None,
                )
            )
        driven_sides = tuple(
            model.wire_by_id(f"quad-beam-element-{DRIVEN_ELEMENT_INDEX}-side-{side_index}")
            for side_index in range(4)
        )
        center_y = sum(point.y_m for wire in driven_sides for point in (wire.start, wire.end)) / 8.0
        center_z = sum(point.z_m for wire in driven_sides for point in (wire.start, wire.end)) / 8.0

        def inset_point(point: Point3D) -> ScenePoint:
            return ScenePoint(point.y_m - center_y, point.z_m - center_z)

        bottom = driven_sides[0]
        right_side = driven_sides[1]
        insets.append(
            SceneInset(
                label=translator.t(
                    "geometry.detail_loop",
                    side=_format_length(
                        parameters.loop_side_m,
                        translator,
                        factory.display_units,
                    ),
                ),
                polylines=tuple(
                    ScenePolyline(
                        (inset_point(wire.start), inset_point(wire.end)),
                        role="wire",
                    )
                    for wire in driven_sides
                ),
                dimensions=(
                    Dimension(
                        start=inset_point(bottom.start),
                        end=inset_point(bottom.end),
                        text=_format_length(
                            parameters.loop_side_m,
                            translator,
                            factory.display_units,
                        ),
                        side="below",
                        priority=95,
                        label=translator.t("geometry.driven_loop"),
                    ),
                    Dimension(
                        start=inset_point(right_side.start),
                        end=inset_point(right_side.end),
                        text=_format_length(
                            parameters.loop_side_m,
                            translator,
                            factory.display_units,
                        ),
                        side="right",
                        priority=95,
                        label=translator.t("biquad.loop_side"),
                    ),
                ),
            )
        )
    notes.append(translator.t("quad_beam.geometry_note"))


def _add_quagi_dimensions(
    model: AntennaModel,
    parameters: QuagiParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    insets: list[SceneInset],
    notes: list[str],
    translator: Translator,
) -> None:
    if parameters is None:
        return
    reflector_wire = model.wire_by_id(f"{QUAGI_REFLECTOR_ID_PREFIX}0")
    driven_wire = model.wire_by_id(f"{QUAGI_DRIVEN_ID_PREFIX}0")
    reflector_center = Point3D(0.0, 0.0, parameters.height_m)
    driven_center = Point3D(parameters.driven_position_m, 0.0, parameters.height_m)
    boom_end = Point3D(parameters.boom_length_m, 0.0, parameters.height_m)
    dimensions.append(
        factory.dimension(
            reflector_center,
            driven_center,
            parameters.driven_position_m,
            side="below",
            priority=85,
            label=translator.t("quagi.driven_position"),
        )
    )
    dimensions.append(
        factory.dimension(
            reflector_center,
            boom_end,
            parameters.boom_length_m,
            side="below",
            priority=55,
            label=translator.t("geometry.boom_length"),
        )
    )
    if factory.projection.vertical:
        reflector_x = factory.project(reflector_wire.start).x_m
        driven_x = factory.project(driven_wire.start).x_m
        dimensions.append(
            factory.vertical_dimension(
                driven_x,
                parameters.height_m - parameters.driven_side_m / 2.0,
                parameters.height_m + parameters.driven_side_m / 2.0,
                parameters.driven_side_m,
                side="right",
                priority=95,
                label=translator.t("quagi.driven_side"),
            )
        )
        dimensions.append(
            factory.vertical_dimension(
                reflector_x,
                parameters.height_m - parameters.reflector_side_m / 2.0,
                parameters.height_m + parameters.reflector_side_m / 2.0,
                parameters.reflector_side_m,
                side="left",
                priority=90,
                label=translator.t("quagi.reflector_side"),
            )
        )
        dimensions.append(
            factory.vertical_dimension(
                reflector_x,
                0.0,
                parameters.height_m,
                parameters.height_m,
                side="left",
                priority=50,
                label=translator.t("field.height"),
            )
        )
        for index, director in enumerate(parameters.directors, start=1):
            wire = model.wire_by_id(f"{QUAGI_DIRECTOR_ID_PREFIX}{index}")
            start = factory.project(wire.start)
            end = factory.project(wire.end)
            if math.hypot(end.x_m - start.x_m, end.y_m - start.y_m) <= 1e-6:
                continue
            dimensions.append(
                factory.between_scene(
                    start,
                    end,
                    director.length_m,
                    side="above",
                    priority=70,
                    label=translator.t("geometry.element_length"),
                )
            )
            break
    else:
        for wire, side_m, label_key, priority, side in (
            (
                reflector_wire,
                parameters.reflector_side_m,
                "quagi.reflector_side",
                90,
                "left",
            ),
            (
                driven_wire,
                parameters.driven_side_m,
                "quagi.driven_side",
                95,
                "right",
            ),
        ):
            start = factory.project(wire.start)
            end = factory.project(wire.end)
            if math.hypot(end.x_m - start.x_m, end.y_m - start.y_m) <= 1e-6:
                continue
            dimensions.append(
                factory.between_scene(
                    start,
                    end,
                    side_m,
                    side=side,
                    priority=priority,
                    label=translator.t(label_key),
                )
            )
        for index, director in enumerate(parameters.directors, start=1):
            wire = model.wire_by_id(f"{QUAGI_DIRECTOR_ID_PREFIX}{index}")
            start = factory.project(wire.start)
            end = factory.project(wire.end)
            if math.hypot(end.x_m - start.x_m, end.y_m - start.y_m) <= 1e-6:
                continue
            dimensions.append(
                factory.between_scene(
                    start,
                    end,
                    director.length_m,
                    side="above",
                    priority=70,
                    label=translator.t("geometry.element_length"),
                )
            )
            break
        driven_sides = tuple(
            model.wire_by_id(f"{QUAGI_DRIVEN_ID_PREFIX}{side_index}") for side_index in range(4)
        )
        center_y = sum(point.y_m for wire in driven_sides for point in (wire.start, wire.end)) / (
            2.0 * len(driven_sides)
        )
        center_z = sum(point.z_m for wire in driven_sides for point in (wire.start, wire.end)) / (
            2.0 * len(driven_sides)
        )

        def inset_point(point: Point3D) -> ScenePoint:
            return ScenePoint(point.y_m - center_y, point.z_m - center_z)

        bottom = driven_sides[0]
        right_side = driven_sides[1]
        insets.append(
            SceneInset(
                label=translator.t(
                    "geometry.detail_loop",
                    side=_format_length(
                        parameters.driven_side_m,
                        translator,
                        factory.display_units,
                    ),
                ),
                polylines=tuple(
                    ScenePolyline(
                        (inset_point(wire.start), inset_point(wire.end)),
                        role="wire",
                    )
                    for wire in driven_sides
                ),
                dimensions=(
                    Dimension(
                        start=inset_point(bottom.start),
                        end=inset_point(bottom.end),
                        text=_format_length(
                            parameters.driven_side_m,
                            translator,
                            factory.display_units,
                        ),
                        side="below",
                        priority=95,
                        label=translator.t("quagi.driven_side"),
                    ),
                    Dimension(
                        start=inset_point(right_side.start),
                        end=inset_point(right_side.end),
                        text=_format_length(
                            parameters.driven_side_m,
                            translator,
                            factory.display_units,
                        ),
                        side="right",
                        priority=95,
                        label=translator.t("quagi.driven_side"),
                    ),
                ),
            )
        )
    notes.append(translator.t("quagi.geometry_note"))


def _add_phased_beam_dimensions(
    model: AntennaModel,
    parameters: PhasedBeamParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
    translator: Translator,
) -> None:
    if parameters is None:
        return
    rear = model.wire_by_id(PHASED_BEAM_REAR_WIRE_ID)
    forward = model.wire_by_id(PHASED_BEAM_FORWARD_WIRE_ID)
    rear_center = _wire_point(rear, 0.5)
    forward_center = _wire_point(forward, 0.5)
    rear_start = factory.project(rear.start)
    rear_end = factory.project(rear.end)
    forward_start = factory.project(forward.start)
    forward_end = factory.project(forward.end)
    if math.hypot(rear_end.x_m - rear_start.x_m, rear_end.y_m - rear_start.y_m) > 1e-6:
        dimensions.append(
            factory.between_scene(
                rear_start,
                rear_end,
                parameters.rear_length_m,
                side="left",
                priority=90,
                label=translator.t("phased_beam.rear_length"),
            )
        )
    if math.hypot(forward_end.x_m - forward_start.x_m, forward_end.y_m - forward_start.y_m) > 1e-6:
        dimensions.append(
            factory.between_scene(
                forward_start,
                forward_end,
                parameters.forward_length_m,
                side="right",
                priority=95,
                label=translator.t("phased_beam.forward_length"),
            )
        )
    if factory.projection.vertical:
        rear_scene = factory.project(rear_center)
        forward_scene = factory.project(forward_center)
        dimensions.append(
            factory.between_scene(
                rear_scene,
                forward_scene,
                parameters.spacing_m,
                side="below",
                priority=85,
                label=translator.t("field.spacing"),
            )
        )
        dimensions.append(
            factory.vertical_dimension(
                forward_scene.x_m,
                0.0,
                parameters.height_m,
                parameters.height_m,
                side="right",
                priority=50,
                label=translator.t("field.height"),
            )
        )
    else:
        dimensions.append(
            factory.dimension(
                rear_center,
                forward_center,
                parameters.spacing_m,
                side="below",
                priority=85,
                label=translator.t("field.spacing"),
            )
        )
    notes.append(translator.t("phased_beam.geometry_note"))


def _add_terminated_loop_dimensions(
    model: AntennaModel,
    parameters: TerminatedLoopParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
    translator: Translator,
) -> None:
    if parameters is None:
        return
    notes.append(translator.t("terminated_loop.geometry_note"))
    if parameters.is_k9ay:
        feed_upper = model.wire_by_id(K9AY_FEED_UPPER_WIRE_ID)
        term_upper = model.wire_by_id(K9AY_TERMINATION_UPPER_WIRE_ID)
        feed_lower = model.wire_by_id(K9AY_FEED_LOWER_WIRE_ID)
        feed_corner = feed_upper.start
        term_corner = term_upper.end
        base = feed_lower.start
    elif parameters.is_flag:
        feed = model.wire_by_id(FLAG_FEED_WIRE_ID)
        feed_corner = feed.start
        base = feed.start
        # Obtain the opposite side from the bottom wire.
        bottom_wire = next(
            wire
            for wire in model.wires
            if abs(min(wire.start.z_m, wire.end.z_m) - parameters.bottom_height_m) < 1e-6
            and wire.id == FLAG_BOTTOM_WIRE_ID
        )
        term_corner = bottom_wire.start
    else:
        feed = model.wire_by_id(PENNANT_FEED_WIRE_ID)
        upper = model.wire_by_id(PENNANT_UPPER_WIRE_ID)
        feed_corner = feed.start
        base = feed.start
        term_corner = upper.end

    if factory.projection.vertical:
        width_start = factory.project(feed_corner)
        width_end = factory.project(term_corner)
        # Use the two horizontal extremes of the loop footprint for the width
        # dimension so the label is not lost on the sloping sides.
        width_points = [
            factory.project(point) for wire in model.wires for point in (wire.start, wire.end)
        ]
        min_x = min(point.x_m for point in width_points)
        max_x = max(point.x_m for point in width_points)
        if max_x - min_x > 1e-6:
            dimensions.append(
                factory.horizontal_dimension(
                    factory.project(base).y_m,
                    min_x,
                    max_x,
                    parameters.width_m,
                    side="below",
                    priority=90,
                    label=translator.t("terminated_loop.width"),
                )
            )
        elif math.hypot(width_start.x_m - width_end.x_m, width_start.y_m - width_end.y_m) > 1e-6:
            dimensions.append(
                factory.between_scene(
                    width_start,
                    width_end,
                    parameters.width_m,
                    side="below",
                    priority=90,
                    label=translator.t("terminated_loop.width"),
                )
            )
        base_scene = factory.project(base)
        dimensions.append(
            factory.vertical_dimension(
                max_x,
                0.0,
                parameters.height_m,
                parameters.height_m,
                side="right",
                priority=85,
                label=translator.t("terminated_loop.top_height"),
            )
        )
        if parameters.bottom_height_m > 1e-6:
            bottom_dimension = factory.vertical_dimension(
                min_x,
                0.0,
                parameters.bottom_height_m,
                parameters.bottom_height_m,
                side="left",
                priority=70,
                label=translator.t("terminated_loop.bottom_height"),
            )
            dimensions.append(
                replace(
                    bottom_dimension,
                    text=_precise_length_text(
                        parameters.bottom_height_m,
                        factory.display_units,
                    ),
                )
            )
        if parameters.is_k9ay and parameters.side_corner_height_m is not None:
            dimensions.append(
                factory.vertical_dimension(
                    min_x,
                    0.0,
                    parameters.side_corner_height_m,
                    parameters.side_corner_height_m,
                    side="left",
                    priority=60,
                    label=translator.t("terminated_loop.side_height"),
                )
            )
        dimensions.append(
            factory.vertical_dimension(
                base_scene.x_m,
                parameters.bottom_height_m,
                parameters.height_m,
                parameters.vertical_height_m,
                side="right",
                priority=55,
                label=translator.t("terminated_loop.vertical_height"),
            )
        )
    else:
        projected = [
            factory.project(point) for wire in model.wires for point in (wire.start, wire.end)
        ]
        min_x = min(point.x_m for point in projected)
        max_x = max(point.x_m for point in projected)
        if max_x - min_x > 1e-6:
            y = max(point.y_m for point in projected)
            dimensions.append(
                factory.horizontal_dimension(
                    y,
                    min_x,
                    max_x,
                    parameters.width_m,
                    side="above",
                    priority=85,
                    label=translator.t("terminated_loop.width"),
                )
            )
        notes.append(translator.t("geometry.vertical_plane_edge_on"))


def _add_eggbeater_dimensions(
    model: AntennaModel,
    parameters: EggbeaterParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    insets: list[SceneInset],
    notes: list[str],
    translator: Translator,
) -> None:
    if parameters is None:
        return
    notes.append(translator.t("eggbeater.geometry_note"))
    if factory.projection.vertical:
        notes.append(
            translator.t(
                "eggbeater.eggbeater_edge_on_note"
                if parameters.is_eggbeater
                else "eggbeater.turnstile_edge_on_note"
            )
        )
        x = factory.project(Point3D(0.0, 0.0, parameters.height_m)).x_m
        dimensions.append(
            factory.vertical_dimension(
                x,
                0.0,
                parameters.height_m,
                parameters.height_m,
                side="left",
                priority=85,
                label=translator.t("eggbeater.height"),
            )
        )
        if parameters.top_height_m > parameters.height_m + 1e-9:
            dimensions.append(
                factory.vertical_dimension(
                    x,
                    0.0,
                    parameters.top_height_m,
                    parameters.top_height_m,
                    side="right",
                    priority=70,
                    label=translator.t("geometry.top_height"),
                )
            )
        if parameters.is_eggbeater:
            center_z = parameters.height_m + parameters.loop_radius_m
            if factory.projection.vertical and parameters.loop_diameter_m > 0.0:
                # The dimension callout states the declared circle diameter
                # derived from the published loop wire length; the canonical
                # 16-segment polygon preserves that wire length while its
                # vertex-to-vertex projected span is slightly smaller.
                nominal_radius = parameters.loop_diameter_m / 2.0
                start = factory.project(Point3D(-nominal_radius, 0.0, center_z))
                end = factory.project(Point3D(nominal_radius, 0.0, center_z))
                dimensions.append(
                    Dimension(
                        start=start,
                        end=end,
                        text=_precise_length_text(
                            parameters.loop_diameter_m,
                            factory.display_units,
                        ),
                        side="above",
                        priority=75,
                        label=translator.t("eggbeater.loop_diameter"),
                    )
                )
            if parameters.reflector_enabled:
                reflector_plane = parameters.reflector_plane_height_m
                dimensions.append(
                    factory.vertical_dimension(
                        x,
                        reflector_plane,
                        parameters.height_m,
                        parameters.reflector_spacing_m,
                        side="left",
                        priority=65,
                        label=translator.t("eggbeater.reflector_spacing"),
                    )
                )
                # Reflector radials lie in a horizontal plane; their true
                # length is dimensioned in the top-view inset rather than a
                # foreshortened elevation projection.
        else:
            first = model.wire_by_id("eggbeater-dipole-1")
            second = model.wire_by_id("eggbeater-dipole-2")
            dimensions.append(
                factory.dimension(
                    first.start,
                    first.end,
                    parameters.dipole_length_m,
                    side="above",
                    priority=80,
                    label=translator.t("eggbeater.dipole_length"),
                )
            )
            lower = first.start if first.start.z_m <= second.start.z_m else second.start
            upper = second.start if second.start.z_m >= first.start.z_m else first.start
            if abs(upper.z_m - lower.z_m) > 1e-9:
                dimensions.append(
                    factory.vertical_dimension(
                        x,
                        lower.z_m,
                        upper.z_m,
                        parameters.crossing_separation_m,
                        side="left",
                        priority=60,
                        label=translator.t("eggbeater.crossing_separation"),
                    )
                )
    else:
        if parameters.is_eggbeater:
            notes.append(translator.t("geometry.vertical_plane_edge_on"))
        else:
            first = model.wire_by_id("eggbeater-dipole-1")
            dimensions.append(
                factory.dimension(
                    first.start,
                    first.end,
                    parameters.dipole_length_m,
                    side="above",
                    priority=80,
                    label=translator.t("eggbeater.dipole_length"),
                )
            )
    if parameters.is_eggbeater and parameters.reflector_enabled:
        radial_dimensions = tuple(
            Dimension(
                start=ScenePoint(wire.start.x_m, wire.start.y_m),
                end=ScenePoint(wire.end.x_m, wire.end.y_m),
                text=_format_length(
                    wire.length_m,
                    translator,
                    factory.display_units,
                ),
                side="below",
                priority=80,
                label=translator.t("eggbeater.reflector_radial_length"),
            )
            for wire in model.wires
            if wire.id.startswith(EGGBEATER_REFLECTOR_ID_PREFIX)
        )
        if radial_dimensions:
            insets.append(
                _plan_inset(
                    model,
                    translator,
                    factory.display_units,
                    radial_dimensions[:1],
                )
            )


def _add_trapped_vertical_dimensions(
    model: AntennaModel,
    parameters: TrappedVerticalParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    insets: list[SceneInset],
    notes: list[str],
    translator: Translator,
) -> None:
    if parameters is None:
        return
    notes.append(translator.t("trapped_vertical.geometry_note"))
    radiator = model.wire_by_id(TRAPPED_VERTICAL_RADIATOR_ID)
    base = radiator.start
    if factory.projection.vertical:
        base_scene = factory.project(base)
        x = base_scene.x_m
        dimensions.append(
            factory.vertical_dimension(
                x,
                parameters.base_height_m,
                parameters.top_height_m,
                parameters.radiator_height_m,
                side="left",
                priority=85,
                label=translator.t("trapped_vertical.radiator_height"),
            )
        )
        if parameters.base_height_m > 1e-6:
            dimensions.append(
                factory.vertical_dimension(
                    x,
                    0.0,
                    parameters.base_height_m,
                    parameters.base_height_m,
                    side="left",
                    priority=75,
                    label=translator.t("field.base_height"),
                )
            )
        dimensions.append(
            factory.vertical_dimension(
                x,
                0.0,
                parameters.top_height_m,
                parameters.top_height_m,
                side="right",
                priority=70,
                label=translator.t("geometry.top_height"),
            )
        )
        for index, trap in enumerate(parameters.traps, start=1):
            point = _wire_point(radiator, trap.position_m / radiator.length_m)
            dimensions.append(
                factory.dimension(
                    base,
                    point,
                    trap.position_m,
                    side="left" if index % 2 else "right",
                    priority=80 - index,
                    label=translator.t("trapped_vertical.trap_position"),
                )
            )
        if parameters.top_hat_enabled:
            top_hat = next(
                (
                    wire
                    for wire in model.wires
                    if wire.id.startswith("trapped-vertical-top-hat-")
                    and factory.project(wire.start).distance_to(factory.project(wire.end)) > 1e-9
                ),
                None,
            )
            if top_hat is not None:
                dimensions.append(
                    factory.dimension(
                        top_hat.start,
                        top_hat.end,
                        parameters.top_hat_radius_m,
                        side="above",
                        priority=72,
                        label=translator.t("vertical.top_hat_radius"),
                    )
                )
        if parameters.loading_coil_enabled and parameters.loading_coil_offset_m > 1e-6:
            coil_point = _wire_point(
                radiator,
                parameters.loading_coil_offset_m / radiator.length_m,
            )
            dimensions.append(
                factory.dimension(
                    base,
                    coil_point,
                    parameters.loading_coil_offset_m,
                    side="right",
                    priority=65,
                    label=translator.t("vertical.loading_coil_offset"),
                )
            )
    else:
        notes.append(translator.t("geometry.vertical_plane_edge_on"))
    if parameters.radial_groups:
        radial = next(
            (wire for wire in model.wires if wire.id.startswith(TRAPPED_VERTICAL_RADIAL_PREFIX)),
            None,
        )
        if radial is not None:
            horizontal_span = math.hypot(
                radial.end.x_m - radial.start.x_m,
                radial.end.y_m - radial.start.y_m,
            )
            if horizontal_span > 1e-9:
                group = parameters.radial_groups[0]
                text = (
                    translator.t(
                        "geometry.radial_span",
                        value=_format_length(
                            horizontal_span,
                            translator,
                            factory.display_units,
                        ),
                    )
                    if group.droop_deg > 0.0
                    else _format_length(horizontal_span, translator, factory.display_units)
                )
                radial_dimensions = (
                    Dimension(
                        start=ScenePoint(radial.start.x_m, radial.start.y_m),
                        end=ScenePoint(radial.end.x_m, radial.end.y_m),
                        text=text,
                        side="below",
                        priority=80,
                        label=translator.t("trapped_vertical.radial_length"),
                    ),
                )
                insets.append(
                    _plan_inset(
                        model,
                        translator,
                        factory.display_units,
                        radial_dimensions,
                    )
                )


def _add_log_periodic_dimensions(
    model: AntennaModel,
    parameters: LogPeriodicParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
    translator: Translator,
) -> None:
    if parameters is None:
        return
    wires = {wire.id: wire for wire in model.wires}
    rear = wires.get(parameters.element_wire_id(1))
    front = wires.get(parameters.element_wire_id(parameters.element_count))
    second = wires.get(parameters.element_wire_id(2))
    if rear is not None:
        dimensions.append(
            factory.dimension(
                rear.start,
                rear.end,
                parameters.longest_element_length_m,
                side="left",
                priority=95,
                label=translator.t("log_periodic.longest_element"),
            )
        )
    if front is not None:
        dimensions.append(
            factory.dimension(
                front.start,
                front.end,
                parameters.shortest_element_length_m,
                side="right",
                priority=95,
                label=translator.t("geometry.driven_element"),
            )
        )
    if rear is not None and front is not None:
        dimensions.append(
            factory.dimension(
                _wire_point(rear, 0.5),
                _wire_point(front, 0.5),
                parameters.boom_length_m,
                side="below",
                priority=90,
                label=translator.t("geometry.boom_length"),
            )
        )
    if rear is not None and second is not None and len(parameters.element_spacings_m) > 0:
        dimensions.append(
            factory.dimension(
                _wire_point(rear, 0.5),
                _wire_point(second, 0.5),
                parameters.first_spacing_m,
                side="above",
                priority=80,
                label=translator.t("log_periodic.spacing"),
            )
        )
    notes.append(translator.t("log_periodic.geometry_note"))


def _add_ringo_dimensions(
    model: AntennaModel,
    factory: _Factory,
    dimensions: list[Dimension],
    insets: list[SceneInset],
    translator: Translator,
) -> None:
    radiator = next((wire for wire in model.wires if wire.id == "radiator"), None)
    if radiator is None:
        radiator = max(
            model.wires,
            key=lambda wire: abs(wire.end.z_m - wire.start.z_m),
        )
    ring_wires = tuple(wire for wire in model.wires if wire.id.startswith("ring-"))
    ring_z = min((wire.start.z_m for wire in ring_wires), default=radiator.start.z_m)
    min_z, max_z = _model_z_extents(model)
    radiator_x = factory.project(radiator.start).x_m
    if not factory.projection.vertical:
        xs = [point.x_m for wire in model.wires for point in (wire.start, wire.end)]
        ys = [point.y_m for wire in model.wires for point in (wire.start, wire.end)]
        dimensions.append(
            Dimension(
                start=ScenePoint(min(xs), min(ys)),
                end=ScenePoint(max(xs), min(ys)),
                text=_format_length(max(xs) - min(xs), translator, factory.display_units),
                side="below",
                priority=85,
            )
        )
        return
    dimensions.append(
        factory.vertical_dimension(
            radiator_x,
            min(radiator.start.z_m, radiator.end.z_m),
            max(radiator.start.z_m, radiator.end.z_m),
            radiator.length_m,
            side="right",
            priority=85,
        )
    )
    dimensions.append(
        factory.vertical_dimension(
            radiator_x,
            0.0,
            ring_z,
            ring_z,
            side="left",
            priority=70,
        )
    )
    if abs(max_z - max(radiator.start.z_m, radiator.end.z_m)) > 1e-6:
        dimensions.append(
            factory.vertical_dimension(
                radiator_x,
                min_z,
                max_z,
                max_z - min_z,
                side="left",
                priority=55,
            )
        )

    plan_points = tuple(ScenePoint(wire.start.x_m, wire.start.y_m) for wire in model.wires) + tuple(
        ScenePoint(wire.end.x_m, wire.end.y_m) for wire in model.wires
    )
    extents = _scene_extents(plan_points)
    plan_polylines = tuple(
        ScenePolyline(
            (
                ScenePoint(wire.start.x_m, wire.start.y_m),
                ScenePoint(wire.end.x_m, wire.end.y_m),
            ),
            role="wire",
        )
        for wire in model.wires
    )
    plan_dimensions: list[Dimension] = []
    if extents is not None:
        min_x, max_x, min_y, max_y = extents
        diameter = max(max_x - min_x, max_y - min_y)
        plan_dimensions.append(
            Dimension(
                start=ScenePoint(min_x, min_y),
                end=ScenePoint(max_x, min_y),
                text=_format_length(diameter, translator, factory.display_units),
                side="above",
                priority=85,
            )
        )
    insets.append(
        SceneInset(
            label=translator.t("geometry.top_view"),
            polylines=plan_polylines,
            dimensions=tuple(plan_dimensions),
        )
    )


def _add_flower_pot_dimensions(
    model: AntennaModel,
    parameters: object | None,
    factory: _Factory,
    dimensions: list[Dimension],
    insets: list[SceneInset],
    notes: list[str],
    translator: Translator,
) -> None:
    top = next((wire for wire in model.wires if wire.id == TOP_RADIATOR_ID), None)
    bottom = next((wire for wire in model.wires if wire.id == BOTTOM_RADIATOR_ID), None)
    if top is None or bottom is None or not factory.projection.vertical:
        return
    junction_z = max(top.start.z_m, bottom.end.z_m)
    if isinstance(parameters, FlowerPotParameters):
        top_cut = parameters.top_length_m
        bottom_cut = parameters.bottom_length_m
        feed_z = parameters.physical_feed_height_m
        lower_cut_z = parameters.lower_cut_height_m
        choke_height = parameters.choke_height_m
        electrical_tip = parameters.electrical_lower_tip_m
    else:
        top_cut = abs(top.end.z_m - top.start.z_m)
        bottom_cut = abs(bottom.end.z_m - bottom.start.z_m)
        lower_cut_z = min(bottom.start.z_m, bottom.end.z_m)
        feed_z = lower_cut_z
        choke_height = 0.0
        electrical_tip = lower_cut_z
    x = factory.project(top.start).x_m
    dimensions.append(
        factory.vertical_dimension(
            x,
            junction_z,
            junction_z + top_cut,
            top_cut,
            side="right",
            priority=90,
            label=translator.t("geometry.top_cut"),
        )
    )
    dimensions.append(
        factory.vertical_dimension(
            x,
            lower_cut_z,
            junction_z,
            bottom_cut,
            side="left",
            priority=85,
            label=translator.t("geometry.bottom_cut"),
        )
    )
    dimensions.append(
        factory.vertical_dimension(
            x,
            0.0,
            feed_z,
            feed_z,
            side="left",
            priority=75,
            label=translator.t("geometry.feed_height"),
        )
    )
    if choke_height > 1e-9:
        dimensions.append(
            factory.vertical_dimension(
                x,
                feed_z,
                lower_cut_z,
                choke_height,
                side="left",
                priority=80,
                label=translator.t("geometry.choke_height"),
            )
        )
    if electrical_tip < lower_cut_z - 1e-9:
        dimensions.append(
            factory.vertical_dimension(
                x,
                electrical_tip,
                lower_cut_z,
                lower_cut_z - electrical_tip,
                side="right",
                priority=60,
                label=translator.t("geometry.electrical_tail"),
            )
        )
    notes.append(translator.t("flower_pot.scene_note"))
    coil = [ScenePoint(0.0, 0.0), ScenePoint(0.0, 0.02)]
    for index in range(5):
        coil.append(ScenePoint(0.02, 0.03 + index * 0.018))
        coil.append(ScenePoint(-0.02, 0.048 + index * 0.018))
    coil.extend([ScenePoint(0.0, 0.12), ScenePoint(0.0, 0.16)])
    insets.append(
        SceneInset(
            label=translator.t("flower_pot.choke_inset"),
            polylines=(
                ScenePolyline(
                    (
                        ScenePoint(0.0, 0.0),
                        ScenePoint(0.0, 0.16),
                    ),
                    role="overlay",
                ),
                ScenePolyline(tuple(coil), role="overlay"),
            ),
        )
    )


def _is_vertical_array(parameters: object | None) -> bool:
    return isinstance(parameters, (YagiParameters, MoxonParameters)) and (
        parameters.polarization is Polarization.VERTICAL
    )


def _array_wire(model: AntennaModel, wire_id: str, index: int) -> Wire | None:
    wire = next((item for item in model.wires if item.id == wire_id), None)
    if wire is None and index < len(model.wires):
        return model.wires[index]
    return wire


def _yagi_element_wire(
    model: AntennaModel,
    parameters: YagiParameters,
    index: int,
) -> Wire | None:
    wire_id = f"element-{index + 1}"
    if parameters.is_tapered:
        wire_id = f"{wire_id}-center"
    elif parameters.driven_folded and index == parameters.driven_index:
        wire_id = f"{wire_id}-a"
    return _array_wire(model, wire_id, index)


def _gamma_driven_wires(
    model: AntennaModel,
    parameters: YagiParameters,
) -> tuple[Wire | None, Wire | None, Wire | None, Wire | None]:
    prefix = f"element-{parameters.driven_index + 1}"
    left = next((wire for wire in model.wires if wire.id == f"{prefix}-left"), None)
    outer = next((wire for wire in model.wires if wire.id == f"{prefix}-gamma-outer"), None)
    rod = next((wire for wire in model.wires if wire.id == YAGI_GAMMA_ROD_WIRE_ID), None)
    connector = next(
        (wire for wire in model.wires if wire.id == YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID),
        None,
    )
    return left, outer, rod, connector


def _yagi_element_span(
    model: AntennaModel,
    parameters: YagiParameters,
    index: int,
) -> tuple[Point3D, Point3D] | None:
    if index == parameters.driven_index and parameters.match_type is YagiMatchType.GAMMA:
        left, outer, _rod, _connector = _gamma_driven_wires(model, parameters)
        if left is None or outer is None:
            return None
        return left.start, outer.end
    if index == parameters.driven_index and parameters.match_type is YagiMatchType.BETA_HAIRPIN:
        left = next(
            (wire for wire in model.wires if wire.id == f"element-{index + 1}-left"),
            None,
        )
        right = next(
            (wire for wire in model.wires if wire.id == f"element-{index + 1}-right"),
            None,
        )
        if left is None or right is None:
            return None
        return left.start, right.end
    if parameters.is_tapered:
        left = next(
            (wire for wire in model.wires if wire.id == f"element-{index + 1}-tip-left"),
            None,
        )
        right = next(
            (wire for wire in model.wires if wire.id == f"element-{index + 1}-tip-right"),
            None,
        )
        if left is None or right is None:
            return None
        return left.start, right.end
    wire = _yagi_element_wire(model, parameters, index)
    if wire is None:
        return None
    return wire.start, wire.end


def _yagi_element_center(
    model: AntennaModel,
    parameters: YagiParameters,
    index: int,
) -> Point3D | None:
    if index == parameters.driven_index and parameters.match_type is YagiMatchType.GAMMA:
        left, outer, _rod, _connector = _gamma_driven_wires(model, parameters)
        if left is None or outer is None:
            return None
        return Point3D(
            x_m=(left.start.x_m + outer.end.x_m) / 2.0,
            y_m=(left.start.y_m + outer.end.y_m) / 2.0,
            z_m=(left.start.z_m + outer.end.z_m) / 2.0,
        )
    if index == parameters.driven_index and parameters.match_type is YagiMatchType.BETA_HAIRPIN:
        left = next(
            (wire for wire in model.wires if wire.id == f"element-{index + 1}-left"),
            None,
        )
        right = next(
            (wire for wire in model.wires if wire.id == f"element-{index + 1}-right"),
            None,
        )
        if left is None or right is None:
            return None
        left_midpoint = _wire_point(left, 0.5)
        right_midpoint = _wire_point(right, 0.5)
        return Point3D(
            x_m=(left_midpoint.x_m + right_midpoint.x_m) / 2.0,
            y_m=(left_midpoint.y_m + right_midpoint.y_m) / 2.0,
            z_m=(left_midpoint.z_m + right_midpoint.z_m) / 2.0,
        )
    if index == parameters.driven_index and parameters.driven_folded:
        first = _yagi_element_wire(model, parameters, index)
        second = _array_wire(model, f"element-{index + 1}-b", index)
        if first is None or second is None:
            return None
        first_midpoint = _wire_point(first, 0.5)
        second_midpoint = _wire_point(second, 0.5)
        return Point3D(
            x_m=(first_midpoint.x_m + second_midpoint.x_m) / 2.0,
            y_m=(first_midpoint.y_m + second_midpoint.y_m) / 2.0,
            z_m=(first_midpoint.z_m + second_midpoint.z_m) / 2.0,
        )
    wire = _yagi_element_wire(model, parameters, index)
    return _wire_point(wire, 0.5) if wire is not None else None


def _add_gamma_dimensions(
    model: AntennaModel,
    parameters: YagiParameters,
    factory: _Factory,
    dimensions: list[Dimension],
) -> None:
    _left, _outer, rod, connector = _gamma_driven_wires(model, parameters)
    if rod is not None:
        dimensions.append(
            factory.dimension(
                rod.start,
                rod.end,
                parameters.match_length_m,
                side="above",
                priority=60,
            )
        )
    if connector is not None:
        dimensions.append(
            factory.dimension(
                connector.start,
                connector.end,
                parameters.match_spacing_m,
                side="above",
                priority=55,
            )
        )


def _add_hairpin_dimensions(
    model: AntennaModel,
    parameters: YagiParameters,
    factory: _Factory,
    dimensions: list[Dimension],
) -> None:
    prefix = f"element-{parameters.driven_index + 1}"
    feed = next((wire for wire in model.wires if wire.id == f"{prefix}-feed"), None)
    hairpin = next((wire for wire in model.wires if wire.id == f"{prefix}-hairpin-a"), None)
    if feed is not None:
        dimensions.append(
            factory.dimension(
                feed.start,
                feed.end,
                parameters.match_spacing_m,
                side="above",
                priority=55,
            )
        )
    if hairpin is not None:
        dimensions.append(
            factory.dimension(
                hairpin.start,
                hairpin.end,
                parameters.match_length_m,
                side="below",
                priority=50,
            )
        )


def _moxon_tip_inset(
    model: AntennaModel,
    parameters: MoxonParameters,
    factory: _Factory,
    translator: Translator,
) -> SceneInset | None:
    reflector_tip = next(
        (wire for wire in model.wires if wire.id == "reflector-tip-1"),
        None,
    )
    driven_tip = next(
        (wire for wire in model.wires if wire.id == "driven-tip-1"),
        None,
    )
    if reflector_tip is None or driven_tip is None:
        return None
    dimensions = [
        factory.dimension(
            reflector_tip.start,
            reflector_tip.end,
            parameters.reflector_tip_m,
            side="above",
            priority=100,
            label="R tip",
        ),
        factory.dimension(
            driven_tip.start,
            driven_tip.end,
            parameters.driven_tip_m,
            side="above",
            priority=95,
            label="D tip",
        ),
        factory.between_scene(
            factory.project(reflector_tip.end),
            factory.project(driven_tip.end),
            parameters.gap_m,
            side="below",
            priority=95,
            label=translator.t("geometry.gap"),
        ),
    ]
    polylines = tuple(
        ScenePolyline(
            (factory.project(wire.start), factory.project(wire.end)),
            role="wire",
        )
        for wire in (reflector_tip, driven_tip)
    )
    return SceneInset(
        label=translator.t("geometry.detail_tip"),
        polylines=polylines,
        dimensions=tuple(dimensions),
    )


def _add_stacked_yagi_dimensions(
    model: AntennaModel,
    parameters: StackedYagiParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
    translator: Translator,
) -> None:
    levels: dict[str, list[Wire]] = {}
    for wire in model.wires:
        if not wire.id.startswith("level-"):
            continue
        level = wire.id.split("-", 2)[1]
        levels.setdefault(level, []).append(wire)
    if not levels:
        return
    ordered = [levels[key] for key in sorted(levels, key=int)]
    if factory.projection.vertical:
        first = ordered[0][0]
        x_scene = factory.project(first.start).x_m
        if parameters is not None:
            level_height = parameters.yagi.height_m
            dimensions.append(
                factory.vertical_dimension(
                    x_scene,
                    level_height,
                    level_height + parameters.spacing_m,
                    parameters.spacing_m,
                    side="right",
                    priority=90,
                )
            )
            dimensions.append(
                factory.vertical_dimension(
                    x_scene,
                    0.0,
                    parameters.highest_tip_m,
                    parameters.highest_tip_m,
                    side="left",
                    priority=60,
                )
            )
            if len(parameters.yagi.elements) >= 2:
                positions = [element.position_m for element in parameters.yagi.elements]
                first_element = ordered[0][0]
                last_element = ordered[0][-1]
                dimensions.append(
                    factory.dimension(
                        _wire_point(first_element, 0.5),
                        _wire_point(last_element, 0.5),
                        max(positions) - min(positions),
                        side="below",
                        priority=70,
                    )
                )
            if parameters.feed.mode.value == "network":
                notes.append(translator.t("stacked_yagi.network_scene_note"))
            else:
                notes.append(
                    translator.t(
                        "stacked_yagi.scene_note",
                        count=parameters.count,
                        phase=f"{parameters.effective_phase_step_deg:.1f}",
                    )
                )
    else:
        notes.append(translator.t("geometry.stacked_yagi_plan_note"))


def _add_dual_polarization_yagi_dimensions(
    model: AntennaModel,
    parameters: DualPolarizationYagiParameters | None,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
    translator: Translator,
    display_units: LengthFormatter,
) -> None:
    if parameters is None:
        return
    spacing = _format_length(parameters.spacing_m, translator, display_units)
    envelope = _format_length(parameters.boom_envelope_m, translator, display_units)
    notes.append(
        translator.t(
            "dual_polarization_yagi.scene_note",
            spacing=spacing,
            envelope=envelope,
            mode=parameters.mode.value.upper(),
        )
    )
    horizontal = next(
        (wire for wire in model.wires if wire.id == "H-element-2"),
        None,
    )
    vertical = next(
        (wire for wire in model.wires if wire.id == "V-element-2"),
        None,
    )
    if horizontal is not None and vertical is not None and not factory.projection.vertical:
        dimensions.append(
            factory.dimension(
                _wire_point(horizontal, 0.5),
                _wire_point(vertical, 0.5),
                parameters.spacing_m,
                side="below",
                priority=95,
            )
        )
    if factory.projection.vertical:
        span = max(element.length_m for element in parameters.yagi.elements)
        dimensions.append(
            factory.vertical_dimension(
                factory.project(parameters.yagi.to_antenna().feed_wire.start).x_m,
                parameters.height_m - span / 2.0,
                parameters.height_m + span / 2.0,
                span,
                side="left",
                priority=65,
            )
        )
    elif not factory.projection.vertical:
        notes.append(translator.t("dual_polarization_yagi.plan_note"))


def _add_array_dimensions(
    model: AntennaModel,
    parameters: object | None,
    factory: _Factory,
    dimensions: list[Dimension],
    insets: list[SceneInset],
    notes: list[str],
    translator: Translator,
) -> None:
    min_z, max_z = _model_z_extents(model)
    vertical_array = _is_vertical_array(parameters)
    if not factory.projection.vertical:
        if vertical_array:
            notes.append(translator.t("geometry.vertical_plane_edge_on"))
            if isinstance(parameters, YagiParameters) and len(parameters.elements) >= 2:
                positions = [element.position_m for element in parameters.elements]
                first = _yagi_element_wire(model, parameters, 0)
                last = _yagi_element_wire(model, parameters, len(parameters.elements) - 1)
                if first is not None and last is not None:
                    dimensions.append(
                        factory.dimension(
                            _wire_point(first, 0.5),
                            _wire_point(last, 0.5),
                            max(positions) - min(positions),
                            side="below",
                            priority=60,
                        )
                    )
            elif isinstance(parameters, MoxonParameters):
                reflector = next(
                    (wire for wire in model.wires if wire.id == "reflector"),
                    None,
                )
                driven = next((wire for wire in model.wires if wire.id == "driven"), None)
                if reflector is not None and driven is not None:
                    dimensions.append(
                        factory.dimension(
                            _wire_point(reflector, 0.5),
                            _wire_point(driven, 0.5),
                            parameters.depth_m,
                            side="below",
                            priority=70,
                        )
                    )
                reflector_tip = next(
                    (wire for wire in model.wires if wire.id == "reflector-tip-1"),
                    None,
                )
                driven_tip = next(
                    (wire for wire in model.wires if wire.id == "driven-tip-1"),
                    None,
                )
                if reflector_tip is not None:
                    dimensions.append(
                        factory.dimension(
                            reflector_tip.start,
                            reflector_tip.end,
                            parameters.reflector_tip_m,
                            side="above",
                            priority=45,
                        )
                    )
                if reflector_tip is not None and driven_tip is not None:
                    dimensions.append(
                        factory.between_scene(
                            factory.project(reflector_tip.end),
                            factory.project(driven_tip.end),
                            parameters.gap_m,
                            side="above",
                            priority=55,
                        )
                    )
            return
        if isinstance(parameters, YagiParameters):
            for index, element in enumerate(parameters.elements):
                span = _yagi_element_span(model, parameters, index)
                if span is None:
                    continue
                if index == 0:
                    side = "left"
                elif index == len(parameters.elements) - 1:
                    side = "right"
                else:
                    side = "above" if index % 2 else "below"
                dimensions.append(
                    factory.dimension(
                        span[0],
                        span[1],
                        element.length_m,
                        side=side,
                        priority=90,
                        label=f"E{index + 1}",
                    )
                )
            if len(parameters.elements) >= 2:
                positions = [element.position_m for element in parameters.elements]
                for index in range(len(parameters.elements) - 1):
                    first_center = _yagi_element_center(model, parameters, index)
                    second_center = _yagi_element_center(model, parameters, index + 1)
                    if first_center is None or second_center is None:
                        continue
                    dimensions.append(
                        factory.dimension(
                            first_center,
                            second_center,
                            abs(positions[index + 1] - positions[index]),
                            side="below",
                            priority=80,
                            label=f"{index + 1}-{index + 2}",
                        )
                    )
                first_center = _yagi_element_center(model, parameters, 0)
                last_center = _yagi_element_center(
                    model,
                    parameters,
                    len(parameters.elements) - 1,
                )
                if first_center is not None and last_center is not None:
                    dimensions.append(
                        factory.dimension(
                            first_center,
                            last_center,
                            max(positions) - min(positions),
                            side="below",
                            priority=55,
                            label=translator.t("geometry.boom_length"),
                        )
                    )
            if parameters.is_tapered:
                notes.append(
                    translator.t(
                        "yagi.taper_note",
                        length=_format_length(
                            parameters.taper_tip_length_m,
                            translator,
                            factory.display_units,
                        ),
                        radius=_format_length(
                            parameters.taper_tip_radius_m,
                            translator,
                            factory.display_units,
                        ),
                    )
                )
            if parameters.driven_folded:
                driven_a = _yagi_element_wire(model, parameters, parameters.driven_index)
                driven_b = _array_wire(
                    model,
                    f"element-{parameters.driven_index + 1}-b",
                    parameters.driven_index,
                )
                if driven_a is not None and driven_b is not None:
                    dimensions.append(
                        factory.dimension(
                            _wire_point(driven_a, 0.5),
                            _wire_point(driven_b, 0.5),
                            parameters.driven_fold_spacing_m,
                            side="above",
                            priority=55,
                        )
                    )
            if parameters.match_type is YagiMatchType.BETA_HAIRPIN:
                _add_hairpin_dimensions(model, parameters, factory, dimensions)
            if parameters.match_type is YagiMatchType.GAMMA:
                _add_gamma_dimensions(model, parameters, factory, dimensions)
        elif isinstance(parameters, MoxonParameters):
            reflector = next(
                (wire for wire in model.wires if wire.id == "reflector"),
                None,
            )
            driven = next((wire for wire in model.wires if wire.id == "driven"), None)
            if reflector is not None:
                dimensions.append(
                    factory.dimension(
                        reflector.start,
                        reflector.end,
                        parameters.width_m,
                        side="left",
                        priority=90,
                        label=translator.t("geometry.width"),
                    )
                )
            if reflector is not None and driven is not None:
                dimensions.append(
                    factory.dimension(
                        _wire_point(reflector, 0.5),
                        _wire_point(driven, 0.5),
                        parameters.depth_m,
                        side="below",
                        priority=85,
                        label=translator.t("geometry.depth"),
                    )
                )
            inset = _moxon_tip_inset(model, parameters, factory, translator)
            if inset is not None:
                insets.append(inset)
        else:
            projected = tuple(
                factory.project(point) for wire in model.wires for point in (wire.start, wire.end)
            )
            extents = _scene_extents(projected)
            if extents is not None:
                min_x, max_x, min_y, max_y = extents
                dimensions.append(
                    factory.horizontal_dimension(
                        min_y,
                        min_x,
                        max_x,
                        max_x - min_x,
                        side="below",
                        priority=55,
                    )
                )
                dimensions.append(
                    factory.between_scene(
                        ScenePoint(min_x, min_y),
                        ScenePoint(min_x, max_y),
                        max_y - min_y,
                        side="left",
                        priority=50,
                    )
                )
        return

    if vertical_array and isinstance(parameters, YagiParameters):
        for index, yagi_element in enumerate(parameters.elements):
            span = _yagi_element_span(model, parameters, index)
            if span is None:
                continue
            dimensions.append(
                factory.dimension(
                    span[0],
                    span[1],
                    yagi_element.length_m,
                    side="right" if index % 2 == 0 else "left",
                    priority=70
                    if index in {0, parameters.driven_index, len(parameters.elements) - 1}
                    else 35,
                )
            )
        if len(parameters.elements) >= 2:
            positions = [element.position_m for element in parameters.elements]
            first_center = _yagi_element_center(model, parameters, 0)
            last_center = _yagi_element_center(
                model,
                parameters,
                len(parameters.elements) - 1,
            )
            if first_center is not None and last_center is not None:
                dimensions.append(
                    factory.dimension(
                        first_center,
                        last_center,
                        max(positions) - min(positions),
                        side="above",
                        priority=65,
                    )
                )
        if parameters.driven_folded:
            driven_a = _yagi_element_wire(model, parameters, parameters.driven_index)
            driven_b = _array_wire(
                model,
                f"element-{parameters.driven_index + 1}-b",
                parameters.driven_index,
            )
            if driven_a is not None and driven_b is not None:
                dimensions.append(
                    factory.dimension(
                        _wire_point(driven_a, 0.5),
                        _wire_point(driven_b, 0.5),
                        parameters.driven_fold_spacing_m,
                        side="above",
                        priority=55,
                    )
                )
        if parameters.match_type is YagiMatchType.BETA_HAIRPIN:
            _add_hairpin_dimensions(model, parameters, factory, dimensions)
        if parameters.match_type is YagiMatchType.GAMMA:
            _add_gamma_dimensions(model, parameters, factory, dimensions)
    elif vertical_array and isinstance(parameters, MoxonParameters):
        reflector = next((wire for wire in model.wires if wire.id == "reflector"), None)
        driven = next((wire for wire in model.wires if wire.id == "driven"), None)
        if reflector is not None:
            dimensions.append(
                factory.dimension(
                    reflector.start,
                    reflector.end,
                    parameters.width_m,
                    side="left",
                    priority=90,
                    label=translator.t("geometry.width"),
                )
            )
        if reflector is not None and driven is not None:
            dimensions.append(
                factory.dimension(
                    _wire_point(reflector, 0.5),
                    _wire_point(driven, 0.5),
                    parameters.depth_m,
                    side="below",
                    priority=80,
                    label=translator.t("geometry.depth"),
                )
            )
        inset = _moxon_tip_inset(model, parameters, factory, translator)
        if inset is not None:
            insets.append(inset)

    if vertical_array and isinstance(parameters, (YagiParameters, MoxonParameters)):
        height_m = parameters.height_m
    else:
        height_m = max_z
    dimensions.append(
        factory.vertical_dimension(
            min(factory.project(wire.start).x_m for wire in model.wires),
            0.0,
            height_m,
            height_m,
            side="right",
            priority=80 if vertical_array else 75,
        )
    )
    if isinstance(parameters, (YagiParameters, MoxonParameters)) and not vertical_array:
        notes.append(translator.t("geometry.front_overlap"))
    if min_z > 1e-6 and min_z < max_z - 1e-6:
        dimensions.append(
            factory.vertical_dimension(
                min(factory.project(wire.start).x_m for wire in model.wires),
                0.0,
                min_z,
                min_z,
                side="left",
                priority=60,
            )
        )


def _add_inverted_l_dimensions(
    model: AntennaModel,
    parameters: InvertedLParameters,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
    translator: Translator,
) -> None:
    vertical = next((wire for wire in model.wires if wire.id == VERTICAL_ID), model.wires[0])
    horizontal = next((wire for wire in model.wires if wire.id == HORIZONTAL_ID), model.wires[-1])
    if factory.projection.vertical:
        dimensions.append(
            factory.dimension(
                vertical.start,
                vertical.end,
                parameters.vertical_height_m,
                side="auto",
                priority=85,
            )
        )
        dimensions.append(
            factory.dimension(
                horizontal.start,
                horizontal.end,
                parameters.horizontal_length_m,
                side="above",
                priority=75,
            )
        )
        dimensions.append(
            factory.vertical_dimension(
                max(
                    factory.project(horizontal.start).x_m,
                    factory.project(horizontal.end).x_m,
                ),
                0.0,
                parameters.top_height_m,
                parameters.top_height_m,
                side="right",
                priority=70,
            )
        )
        if parameters.base_height_m > 0.0:
            dimensions.append(
                factory.vertical_dimension(
                    factory.project(vertical.start).x_m,
                    0.0,
                    parameters.base_height_m,
                    parameters.base_height_m,
                    side="left",
                    priority=55,
                )
            )
    else:
        dimensions.append(
            factory.dimension(
                horizontal.start,
                horizontal.end,
                parameters.horizontal_length_m,
                side="above",
                priority=75,
            )
        )
        notes.append(translator.t("geometry.vertical_plane_edge_on"))


def _add_endfed_bend_dimensions(
    model: AntennaModel,
    parameters: EndFedParameters,
    factory: _Factory,
    dimensions: list[Dimension],
    notes: list[str],
    translator: Translator,
) -> None:
    feed_wire = model.feed_wire
    feed_point = (
        feed_wire.start
        if feed_wire is not None
        else Point3D(x_m=0.0, y_m=0.0, z_m=parameters.feed_height_m)
    )
    bend_point = Point3D(
        x_m=feed_point.x_m,
        y_m=feed_point.y_m,
        z_m=feed_point.z_m + parameters.bend_vertical_length_m,
    )
    angle = math.radians(parameters.azimuth_deg)
    end_point = Point3D(
        x_m=bend_point.x_m + parameters.bend_horizontal_length_m * math.cos(angle),
        y_m=bend_point.y_m + parameters.bend_horizontal_length_m * math.sin(angle),
        z_m=bend_point.z_m,
    )
    if factory.projection.vertical:
        dimensions.append(
            factory.dimension(
                feed_point,
                bend_point,
                parameters.bend_vertical_length_m,
                side="auto",
                priority=85,
            )
        )
        dimensions.append(
            factory.dimension(
                bend_point,
                end_point,
                parameters.bend_horizontal_length_m,
                side="above",
                priority=80,
            )
        )
        dimensions.append(
            factory.vertical_dimension(
                max(
                    factory.project(bend_point).x_m,
                    factory.project(end_point).x_m,
                ),
                0.0,
                parameters.bend_top_height_m,
                parameters.bend_top_height_m,
                side="right",
                priority=70,
            )
        )
        if parameters.feed_height_m > 0.0:
            dimensions.append(
                factory.vertical_dimension(
                    factory.project(feed_point).x_m,
                    0.0,
                    parameters.feed_height_m,
                    parameters.feed_height_m,
                    side="left",
                    priority=55,
                )
            )
    else:
        dimensions.append(
            factory.dimension(
                bend_point,
                end_point,
                parameters.bend_horizontal_length_m,
                side="above",
                priority=75,
            )
        )
        notes.append(translator.t("geometry.vertical_plane_edge_on"))
    notes.append(translator.t("geometry.endfed_bend_note"))


def _add_sloping_array_dimensions(
    model: AntennaModel,
    parameters: object | None,
    factory: _Factory,
    dimensions: list[Dimension],
    translator: Translator,
) -> None:
    min_z, max_z = _model_z_extents(model)
    if factory.projection.vertical:
        if isinstance(parameters, FanDipoleParameters):
            for leg_index in range(0, len(model.wires) - 1, 2):
                leg = model.wires[leg_index]
                dimensions.append(
                    factory.dimension(
                        leg.start,
                        leg.end,
                        leg.length_m,
                        side="left" if leg_index % 4 == 0 else "right",
                        priority=85,
                        label=f"E{leg_index // 2 + 1} leg",
                    )
                )
        else:
            first = model.wires[0]
            dimensions.append(
                factory.dimension(first.start, first.end, first.length_m, side="auto", priority=75)
            )
        dimensions.append(
            factory.vertical_dimension(
                min(factory.project(wire.start).x_m for wire in model.wires),
                0.0,
                max_z,
                max_z,
                side="right",
                priority=80,
            )
        )
        if min_z > 1e-6 and min_z < max_z - 1e-6:
            dimensions.append(
                factory.vertical_dimension(
                    min(factory.project(wire.start).x_m for wire in model.wires),
                    0.0,
                    min_z,
                    min_z,
                    side="left",
                    priority=60,
                )
            )
        if isinstance(parameters, VerticalParameters):
            radiator = next(
                (wire for wire in model.wires if wire.id == "radiator"),
                model.wires[0],
            )
            if parameters.loading_coil_enabled:
                coil = next(
                    (load for load in model.loads if load.wire_id == radiator.id),
                    None,
                )
                if coil is not None and coil.offset_m > 1e-6:
                    coil_point = _wire_point(
                        radiator,
                        min(coil.offset_m / radiator.length_m, 1.0),
                    )
                    base_z = min(radiator.start.z_m, radiator.end.z_m)
                    dimensions.append(
                        factory.vertical_dimension(
                            factory.project(radiator.start).x_m,
                            base_z,
                            coil_point.z_m,
                            abs(coil_point.z_m - base_z),
                            side="left",
                            priority=85,
                            label=translator.t("vertical.loading_coil_offset"),
                        )
                    )
            if parameters.top_hat_enabled:
                top_hat = next(
                    (wire for wire in model.wires if wire.id.startswith("top-hat-")),
                    None,
                )
                if top_hat is not None:
                    dimensions.append(
                        factory.dimension(
                            top_hat.start,
                            top_hat.end,
                            parameters.top_hat_radius_m,
                            side="right",
                            priority=85,
                            label=translator.t("vertical.top_hat_radius"),
                        )
                    )
        if isinstance(parameters, (InvertedVParameters, FanDipoleParameters)):
            projected = tuple(
                factory.project(point) for wire in model.wires for point in (wire.start, wire.end)
            )
            extents = _scene_extents(projected)
            if extents is not None:
                min_x, max_x, min_y, _max_y = extents
                dimensions.append(
                    factory.horizontal_dimension(
                        min_y,
                        min_x,
                        max_x,
                        max_x - min_x,
                        side="below",
                        priority=55,
                    )
                )
    else:
        projected = tuple(
            factory.project(point) for wire in model.wires for point in (wire.start, wire.end)
        )
        extents = _scene_extents(projected)
        if extents is not None:
            min_x, max_x, min_y, max_y = extents
            dimensions.append(
                factory.horizontal_dimension(
                    min_y,
                    min_x,
                    max_x,
                    max_x - min_x,
                    side="below",
                    priority=55,
                )
            )
            dimensions.append(
                factory.between_scene(
                    ScenePoint(min_x, min_y),
                    ScenePoint(min_x, max_y),
                    max_y - min_y,
                    side="left",
                    priority=50,
                )
            )


def _shared_endpoint(first: Wire, second: Wire) -> Point3D | None:
    for point in (first.start, first.end):
        if point in (second.start, second.end):
            return point
    return None


def _included_angle(apex: Point3D, first: Point3D, second: Point3D) -> float:
    first_vector = (
        first.x_m - apex.x_m,
        first.y_m - apex.y_m,
        first.z_m - apex.z_m,
    )
    second_vector = (
        second.x_m - apex.x_m,
        second.y_m - apex.y_m,
        second.z_m - apex.z_m,
    )
    first_length = math.sqrt(sum(value * value for value in first_vector))
    second_length = math.sqrt(sum(value * value for value in second_vector))
    if first_length <= 1e-12 or second_length <= 1e-12:
        return 0.0
    cosine = sum(a * b for a, b in zip(first_vector, second_vector, strict=True)) / (
        first_length * second_length
    )
    return math.degrees(math.acos(min(max(cosine, -1.0), 1.0)))


def _angular_dimensions(
    model: AntennaModel,
    effective_type: str | None,
    factory: _Factory,
) -> tuple[AngularDimension, ...]:
    if not factory.projection.vertical:
        return ()
    if effective_type == ANTENNA_TYPE_INVERTED_V:
        if len(model.wires) != 2:
            return ()
        apex = _shared_endpoint(model.wires[0], model.wires[1])
        if apex is None:
            return ()
        first = model.wires[0].end if model.wires[0].start == apex else model.wires[0].start
        second = model.wires[1].end if model.wires[1].start == apex else model.wires[1].start
        angle = _included_angle(apex, first, second)
        return (
            AngularDimension(
                center=factory.project(apex),
                first=factory.project(first),
                second=factory.project(second),
                text=f"{angle:.1f}°",
                priority=85,
            ),
        )
    if effective_type == ANTENNA_TYPE_FAN_DIPOLE:
        dimensions: list[AngularDimension] = []
        for index in range(0, len(model.wires) - 1, 2):
            first_wire = model.wires[index]
            second_wire = model.wires[index + 1]
            apex = _shared_endpoint(first_wire, second_wire)
            if apex is None:
                continue
            first_end = first_wire.end if first_wire.start == apex else first_wire.start
            second_end = second_wire.end if second_wire.start == apex else second_wire.start
            angle = _included_angle(apex, first_end, second_end)
            dimensions.append(
                AngularDimension(
                    center=factory.project(apex),
                    first=factory.project(first_end),
                    second=factory.project(second_end),
                    text=f"{angle:.1f}°",
                    priority=70 - index,
                )
            )
        return tuple(dimensions)
    return ()


def _summary(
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
    """Render the view summary for one antenna family."""

    # Imported lazily: the section module uses the formatting and label helpers
    # defined in this module.
    from .summary_sections import render_summary

    return render_summary(
        translator,
        display_units,
        model,
        parameters,
        antenna_type,
        display_name,
        mode,
        notes,
        active_band=active_band,
    )


def _transmission_line_polylines(
    model: AntennaModel,
    factory: _Factory,
) -> tuple[ScenePolyline, ...]:
    polylines: list[ScenePolyline] = []
    for line in model.transmission_lines:
        start_wire = model.wire_by_id(line.start_wire_id)
        end_wire = model.wire_by_id(line.end_wire_id)
        start = start_wire.point_at(min(line.start_offset_m, start_wire.length_m))
        end = end_wire.point_at(min(line.end_offset_m, end_wire.length_m))
        polylines.append(
            ScenePolyline(
                (factory.project(start), factory.project(end)),
                role="transmission-line",
                style="dashed",
                width=1.5,
            )
        )
    return tuple(polylines)


def _plan_inset(
    model: AntennaModel,
    translator: Translator,
    display_units: LengthFormatter,
    dimensions: tuple[Dimension, ...] = (),
) -> SceneInset:
    polylines = tuple(
        ScenePolyline(
            (
                ScenePoint(wire.start.x_m, wire.start.y_m),
                ScenePoint(wire.end.x_m, wire.end.y_m),
            ),
            role="wire",
        )
        for wire in model.wires
    )
    return SceneInset(
        label=translator.t("geometry.top_view"),
        polylines=polylines,
        dimensions=dimensions,
    )


def _hexbeam_band_index(
    parameters: HexbeamParameters,
    active_band: str | None,
) -> int:
    labels = [band.label.casefold() for band in parameters.resolved_bands]
    if active_band is not None and active_band.casefold() in labels:
        return labels.index(active_band.casefold())
    return 0


def _hexbeam_wire_band_index(wire_id: str) -> int:
    if wire_id.startswith("hexbeam-band"):
        parts = wire_id.split("-")
        if len(parts) > 1 and parts[1].startswith("band"):
            try:
                return int(parts[1][4:]) - 1
            except ValueError:
                return 0
    return 0


def _hexbeam_wire_width(
    wire_id: str,
    parameters: object | None,
    active_band: str | None,
) -> float:
    if not isinstance(parameters, HexbeamParameters) or len(parameters.bands) <= 1:
        return 2.5
    active_index = _hexbeam_band_index(parameters, active_band)
    return 3.0 if _hexbeam_wire_band_index(wire_id) == active_index else 1.2


def _cobweb_wire_width(
    wire_id: str,
    parameters: object | None,
    active_band: str | None,
) -> float:
    if not isinstance(parameters, CobwebParameters) or active_band is None:
        return 2.5
    if len(parameters.bands) <= 1:
        return 2.5
    key = active_band.casefold()
    for band in parameters.bands:
        if band.name.casefold() == key:
            return (
                3.0
                if wire_id.startswith(
                    (
                        f"cobweb-{band.name}-",
                        f"cobweb-feed-{band.name}-",
                    )
                )
                else 1.2
            )
    return 2.5


def build_scene(
    model: AntennaModel,
    *,
    antenna_type: str | None,
    parameters: object | None,
    display_name: str | None,
    mode: GeometryViewMode,
    translator: Translator,
    unit_system: UnitSystem | None = None,
    display_units: DisplayUnits | None = None,
    height_exaggeration: float = 1.0,
    active_band: str | None = None,
) -> GeometryScene:
    """Project ``model`` and attach semantic dimensions for the selected view."""

    resolved_units: LengthFormatter
    if display_units is not None:
        resolved_units = display_units
    else:
        resolved_units = _LegacyLengthFormatter(unit_system or UnitSystem.METRIC)
    model = replace(
        model,
        wires=tuple(wire for wire in model.wires if not is_model_only_wire(wire.id)),
    )
    effective_type = effective_antenna_type(antenna_type, parameters)
    if isinstance(parameters, HexbeamParameters) and active_band is not None:
        scene_model = parameters.to_antenna(active_band=active_band)
        model = replace(
            model,
            feed=scene_model.feed,
            sources=scene_model.sources,
        )
    if mode is GeometryViewMode.CONSTRUCTION:
        mode = construction_view(model, antenna_type=effective_type)
    points = tuple(point for wire in model.wires for point in (wire.start, wire.end))
    projection = (
        plan_projection(points) if mode is GeometryViewMode.PLAN else front_projection(points)
    )
    factory = _Factory(
        projection=projection,
        exaggeration=height_exaggeration if projection.vertical else 1.0,
        translator=translator,
        display_units=resolved_units,
    )
    polylines = tuple(
        ScenePolyline(
            (factory.project(wire.start), factory.project(wire.end)),
            role="wire",
            width=(
                _cobweb_wire_width(wire.id, parameters, active_band)
                if isinstance(parameters, CobwebParameters)
                else _hexbeam_wire_width(wire.id, parameters, active_band)
            ),
        )
        for wire in model.wires
    ) + _transmission_line_polylines(model, factory)
    if effective_type == ANTENNA_TYPE_FLOWER_POT and isinstance(parameters, FlowerPotParameters):
        feed_wire = model.feed_wire
        feed_ratio = min(max(model.feed.offset_m / feed_wire.length_m, 0.0), 1.0)
        markers: list[SceneMarker] = [
            SceneMarker(
                point=factory.project(Point3D(0.0, 0.0, parameters.physical_feed_height_m)),
                kind="feed",
                label=translator.t("geometry.feed"),
                priority=95,
            ),
            SceneMarker(
                point=factory.project(_wire_point(feed_wire, feed_ratio)),
                kind="source",
                label=translator.t("flower_pot.nec_source"),
                priority=90,
            ),
        ]
    else:
        markers = [_feed_marker(model, factory, translator)]
    markers.extend(_source_markers(model, factory))
    markers.extend(_load_markers(model, factory))
    dimensions: list[Dimension] = []
    angular_dimensions: list[AngularDimension] = []
    insets: list[SceneInset] = []
    notes: list[str] = []
    if isinstance(parameters, YagiParameters) and parameters.match_type is YagiMatchType.GAMMA:
        notes.append(translator.t("yagi.gamma_scene_note"))
    if isinstance(parameters, EndFedParameters) and parameters.installation_return_active:
        notes.append(translator.t("geometry.endfed_return_proxy"))
    if isinstance(parameters, EndFedParameters) and parameters.coax_shield_active:
        notes.append(translator.t("geometry.endfed_coax_shield"))
    if effective_type == ZEPP_PRESENTATION_TYPE:
        note_key = (
            "geometry.zepp_note"
            if any(wire.id == ZEPP_MATCHING_FEED_ID for wire in model.wires)
            else "geometry.zepp_legacy_note"
        )
        notes.append(translator.t(note_key))
    if model.transmission_lines:
        notes.append(
            translator.t(
                "geometry.transmission_lines",
                count=len(model.transmission_lines),
            )
        )

    if effective_type == ANTENNA_TYPE_COBWEB and isinstance(parameters, CobwebParameters):
        _add_cobweb_dimensions(
            model,
            parameters,
            factory,
            dimensions,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_LOOP:
        _add_loop_dimensions(
            model,
            parameters if isinstance(parameters, LoopParameters) else None,
            factory,
            dimensions,
            notes,
        )
    elif effective_type == ANTENNA_TYPE_MAGNETIC_LOOP:
        if isinstance(parameters, MagneticLoopParameters):
            _add_magnetic_loop_dimensions(
                model,
                parameters,
                factory,
                dimensions,
                notes,
            )
        else:
            _add_loop_dimensions(model, None, factory, dimensions, notes)
    elif effective_type in {ANTENNA_TYPE_FOLDED_DIPOLE, ANTENNA_TYPE_T2FD}:
        _add_folded_dimensions(model, parameters, factory, dimensions, insets, translator)
    elif effective_type == ANTENNA_TYPE_J_POLE:
        _add_j_pole_dimensions(
            model,
            parameters,
            factory,
            dimensions,
            insets,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_RINGO:
        _add_ringo_dimensions(model, factory, dimensions, insets, translator)
    elif effective_type == ANTENNA_TYPE_FLOWER_POT:
        _add_flower_pot_dimensions(
            model,
            parameters,
            factory,
            dimensions,
            insets,
            notes,
            translator,
        )
    elif effective_type in {ANTENNA_TYPE_HALF_SQUARE, ANTENNA_TYPE_BOBTAIL_CURTAIN}:
        _add_scv_dimensions(
            model,
            parameters if isinstance(parameters, ScvParameters) else None,
            factory,
            dimensions,
            notes,
            translator,
        )
    elif effective_type in {ANTENNA_TYPE_BIQUAD, ANTENNA_TYPE_DOUBLE_BIQUAD}:
        _add_biquad_dimensions(
            model,
            parameters if isinstance(parameters, BiquadParameters) else None,
            factory,
            dimensions,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_BEVERAGE:
        _add_beverage_dimensions(
            model,
            parameters if isinstance(parameters, BeverageParameters) else None,
            factory,
            dimensions,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_LOADED_DIPOLE:
        _add_loaded_dipole_dimensions(
            model,
            parameters if isinstance(parameters, LoadedDipoleParameters) else None,
            factory,
            dimensions,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_PHASED_VERTICAL:
        _add_phased_vertical_dimensions(
            model,
            parameters if isinstance(parameters, PhasedVerticalParameters) else None,
            factory,
            dimensions,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_EGGBEATER:
        _add_eggbeater_dimensions(
            model,
            parameters if isinstance(parameters, EggbeaterParameters) else None,
            factory,
            dimensions,
            insets,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_TRAPPED_VERTICAL:
        _add_trapped_vertical_dimensions(
            model,
            parameters if isinstance(parameters, TrappedVerticalParameters) else None,
            factory,
            dimensions,
            insets,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_TERMINATED_LOOP:
        _add_terminated_loop_dimensions(
            model,
            parameters if isinstance(parameters, TerminatedLoopParameters) else None,
            factory,
            dimensions,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_PHASED_BEAM:
        _add_phased_beam_dimensions(
            model,
            parameters if isinstance(parameters, PhasedBeamParameters) else None,
            factory,
            dimensions,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_LOG_PERIODIC:
        _add_log_periodic_dimensions(
            model,
            parameters if isinstance(parameters, LogPeriodicParameters) else None,
            factory,
            dimensions,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_QUAD_BEAM:
        _add_quad_beam_dimensions(
            model,
            parameters if isinstance(parameters, QuadBeamParameters) else None,
            factory,
            dimensions,
            insets,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_QUAGI:
        _add_quagi_dimensions(
            model,
            parameters if isinstance(parameters, QuagiParameters) else None,
            factory,
            dimensions,
            insets,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_DISCONE:
        _add_discone_dimensions(
            model,
            parameters if isinstance(parameters, DisconeParameters) else None,
            factory,
            dimensions,
            angular_dimensions,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_TRAP_YAGI:
        _add_trap_yagi_dimensions(
            model,
            parameters if isinstance(parameters, TrapYagiParameters) else None,
            factory,
            dimensions,
            insets,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_HEXBEAM:
        _add_hexbeam_dimensions(
            model,
            parameters if isinstance(parameters, HexbeamParameters) else None,
            factory,
            dimensions,
            angular_dimensions,
            insets,
            notes,
            translator,
            active_band=active_band,
        )
    elif effective_type == ANTENNA_TYPE_STACKED_YAGI:
        _add_stacked_yagi_dimensions(
            model,
            parameters if isinstance(parameters, StackedYagiParameters) else None,
            factory,
            dimensions,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_DUAL_POLARIZATION_YAGI:
        _add_dual_polarization_yagi_dimensions(
            model,
            parameters if isinstance(parameters, DualPolarizationYagiParameters) else None,
            factory,
            dimensions,
            notes,
            translator,
            resolved_units,
        )
    elif effective_type in {ANTENNA_TYPE_YAGI, ANTENNA_TYPE_MOXON}:
        _add_array_dimensions(
            model,
            parameters,
            factory,
            dimensions,
            insets,
            notes,
            translator,
        )
    elif effective_type == ANTENNA_TYPE_INVERTED_L:
        if isinstance(parameters, InvertedLParameters):
            _add_inverted_l_dimensions(
                model,
                parameters,
                factory,
                dimensions,
                notes,
                translator,
            )
        else:
            _add_sloping_array_dimensions(model, parameters, factory, dimensions, translator)
    elif effective_type in {
        ANTENNA_TYPE_INVERTED_V,
        ANTENNA_TYPE_FAN_DIPOLE,
        ANTENNA_TYPE_VERTICAL,
    }:
        _add_sloping_array_dimensions(model, parameters, factory, dimensions, translator)
    elif isinstance(parameters, EndFedParameters) and parameters.bend_active:
        _add_endfed_bend_dimensions(
            model,
            parameters,
            factory,
            dimensions,
            notes,
            translator,
        )
    elif len(model.wires) == 1:
        _add_single_wire_dimensions(model, factory, dimensions, notes, translator)
    else:
        projected = tuple(
            factory.project(point) for wire in model.wires for point in (wire.start, wire.end)
        )
        extents = _scene_extents(projected)
        if extents is not None:
            min_x, max_x, min_y, max_y = extents
            dimensions.append(
                factory.horizontal_dimension(
                    min_y,
                    min_x,
                    max_x,
                    max_x - min_x,
                    side="below",
                    priority=50,
                )
            )
            dimensions.append(
                factory.vertical_dimension(
                    max_x,
                    min_y,
                    max_y,
                    max_y - min_y,
                    side="right",
                    priority=45,
                )
            )

    angular_dimensions.extend(_angular_dimensions(model, effective_type, factory))
    if (
        effective_type == ANTENNA_TYPE_VERTICAL
        and isinstance(parameters, VerticalParameters)
        and parameters.radial_count
    ):
        radial_dimensions: tuple[Dimension, ...] = ()
        if parameters.radial_length_m > 0.0:
            radial = next(
                (wire for wire in model.wires if wire.id.startswith("radial-")),
                None,
            )
            if radial is not None:
                radial_dimensions = (
                    Dimension(
                        start=ScenePoint(radial.start.x_m, radial.start.y_m),
                        end=ScenePoint(radial.end.x_m, radial.end.y_m),
                        text=(
                            translator.t(
                                "geometry.radial_span",
                                value=_format_length(
                                    parameters.radial_span_m,
                                    translator,
                                    resolved_units,
                                ),
                            )
                            if parameters.radial_droop_deg > 0.0
                            else _format_length(
                                parameters.radial_length_m,
                                translator,
                                resolved_units,
                            )
                        ),
                        side="below",
                        priority=80,
                    ),
                )
        insets.append(
            _plan_inset(
                model,
                translator,
                resolved_units,
                radial_dimensions,
            )
        )
    if mode is GeometryViewMode.ELEVATION and not insets and not is_planar(model):
        xs = [point.x_m for wire in model.wires for point in (wire.start, wire.end)]
        ys = [point.y_m for wire in model.wires for point in (wire.start, wire.end)]
        width = max(xs) - min(xs)
        depth = max(ys) - min(ys)
        if min(width, depth) > max(width, depth, 1.0) * 0.05:
            insets.append(_plan_inset(model, translator, resolved_units))
    if not notes and isinstance(parameters, CustomAntennaParameters):
        notes.append(translator.t("geometry.arbitrary_geometry"))
    notes = list(dict.fromkeys(notes))
    dimensions = [
        dimension for dimension in dimensions if dimension.start.distance_to(dimension.end) > 1e-9
    ]
    summary = _summary(
        translator,
        resolved_units,
        model,
        parameters,
        effective_type,
        display_name,
        mode,
        notes,
        active_band=active_band,
    )
    if not math.isclose(factory.exaggeration, 1.0):
        summary = (
            summary
            + " · "
            + translator.t(
                "geometry.vertical_exaggeration",
                factor=f"{factory.exaggeration:g}",
            )
        )
    return GeometryScene(
        polylines=polylines,
        markers=tuple(markers),
        dimensions=tuple(dimensions),
        angular_dimensions=tuple(angular_dimensions),
        summary=summary,
        notes=tuple(notes),
        show_ground=projection.vertical,
        ground_y_m=(factory.project(Point3D(0.0, 0.0, 0.0)).y_m if projection.vertical else None),
        is_plan=mode is GeometryViewMode.PLAN,
        azimuth_deg=_azimuth_degrees(parameters, model),
        insets=tuple(insets),
        height_exaggeration=factory.exaggeration,
        projection_name=projection.name,
        metadata={"antenna_type": effective_type or "custom"},
    )


def _azimuth_degrees(parameters: object | None, model: AntennaModel) -> float | None:
    value = getattr(parameters, "azimuth_deg", None)
    if isinstance(value, (int, float)):
        return float(value)
    for wire in model.wires:
        dx = wire.end.x_m - wire.start.x_m
        dy = wire.end.y_m - wire.start.y_m
        if math.hypot(dx, dy) > 1e-9:
            return math.degrees(math.atan2(dy, dx)) % 360.0
    return None
