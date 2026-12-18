# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""GM1 Cebik 28 MHz gamma-match spike.

Builds the base two-element Cebik Yagi through the real
``YagiParameters.to_antenna()`` path, derives a spike-only gamma assembly
around those canonical base wires, and runs a convergence and sensitivity
matrix through the ``nec2c`` and MoMWire ``bs2`` solver adapters.

This is a development spike, not production code. It records the raw per-engine
values without averaging the methods, writes ``results.json`` and
``results.md`` next to this file, and records product-path checks for
simulation specs, the parser/normalizer, loads, feeds, reports, and optimizer
availability.

Set ``NEC2C`` and ``MOMWIRE`` (the ``momwire-nec2c-bs2`` executable) when the
defaults below do not apply.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import time
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from uuid import uuid4

from antennadesk.application.discretization import (
    build_segment_layout,
    resolve_model_quality,
    validate_segmentation,
)
from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.custom import CustomAntennaParameters
from antennadesk.domain.antennas.feed import FeedPoint
from antennadesk.domain.antennas.geometry import Point3D
from antennadesk.domain.antennas.load import SeriesLoad
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.wire import Wire
from antennadesk.domain.antennas.yagi import (
    YagiElement,
    YagiMatchType,
    YagiParameters,
)
from antennadesk.domain.environment.ground import FREE_SPACE
from antennadesk.domain.optimization.registry import optimizer_availability
from antennadesk.domain.projects.project import DesignVariant, Project
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationResult, SimulationStatus
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.reporting.construction_sheet import render_construction_sheet
from antennadesk.reporting.design_summary import design_summary_rows, load_summary_rows
from antennadesk.simulation.assumptions import validate_nec2_assumptions
from antennadesk.simulation.momwire.capabilities import MOMWIRE_CAPABILITIES
from antennadesk.simulation.momwire.solver import MoMWireSolver
from antennadesk.simulation.nec2.capabilities import NEC2C_CAPABILITIES
from antennadesk.simulation.nec2.input_writer import write_nec2_input
from antennadesk.simulation.nec2.solver import Nec2cSolver

INCH_M = 0.0254
FREQUENCY_HZ = 28_000_000.0
# L. B. Cebik, W4RNL, "Modeling Odd Structures: the Gamma Match, Part 1"
# (AMOD118): 28 MHz, 0.5 in elements, driver 190.7 in, reflector 211.9 in,
# spacing 50.58 in; 0.375 in gamma rod, 4 in spacing, 18.47 in long.
DRIVER_LENGTH_M = 190.7 * INCH_M
REFLECTOR_LENGTH_M = 211.9 * INCH_M
ELEMENT_SPACING_M = 50.58 * INCH_M
ELEMENT_RADIUS_M = 0.25 * INCH_M
GAMMA_ROD_LENGTH_M = 18.47 * INCH_M
GAMMA_ROD_SPACING_M = 4.0 * INCH_M
GAMMA_ROD_RADIUS_M = 0.5 * 0.375 * INCH_M
NEC4_CAPACITANCE_F = 37.15e-12
MININEC_CAPACITANCE_F = 38.32e-12

# Existing MW2 gamma tolerance: 5 ohm per impedance component, 0.3 dB gain,
# 0.05 AGT. The methods are never averaged.
GAMMA_IMPEDANCE_TOLERANCE_OHM = 5.0
GAMMA_GAIN_TOLERANCE_DB = 0.3
GAMMA_AGT_TOLERANCE = 0.05

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = Path(__file__).resolve().parent
NEC2C = Path(
    os.environ.get("NEC2C", str(REPO_ROOT / "spikes" / "phase0" / "build" / "nec2c"))
).resolve()
MOMWIRE = Path(
    os.environ.get("MOMWIRE", str(REPO_ROOT / ".venv" / "bin" / "momwire-nec2c-bs2"))
).resolve()

BASE_REFLECTOR_ID = "element-1"
BASE_DRIVEN_ID = "element-2"
GAMMA_LEFT_ID = "element-2-left"
GAMMA_INNER_ID = "element-2-gamma-inner"
GAMMA_OUTER_ID = "element-2-gamma-outer"
GAMMA_ROD_ID = "gamma-rod"
GAMMA_CENTER_ID = "gamma-connector-center"
GAMMA_FAR_ID = "gamma-connector-far"


@dataclass(frozen=True, slots=True)
class CaseConfig:
    name: str
    family: str
    driver_segments: int
    rod_segments: int
    reflector_segments: int
    connector_segments: int
    rod_length_in: float = 18.47
    capacitance_pf: float = 37.15

    def segmentation_overrides(self) -> tuple[tuple[str, int], ...]:
        rod_length_m = self.rod_length_in * INCH_M
        half_driver_m = DRIVER_LENGTH_M / 2.0
        half_segments = max(2, self.driver_segments // 2)
        inner = min(
            half_segments - 1,
            max(1, math.ceil((rod_length_m / half_driver_m) * half_segments)),
        )
        outer = half_segments - inner
        return (
            (BASE_REFLECTOR_ID, self.reflector_segments),
            (GAMMA_LEFT_ID, half_segments),
            (GAMMA_INNER_ID, inner),
            (GAMMA_OUTER_ID, outer),
            (GAMMA_ROD_ID, self.rod_segments),
            (GAMMA_CENTER_ID, self.connector_segments),
            (GAMMA_FAR_ID, self.connector_segments),
        )

    def spec(self) -> SimulationSpec:
        return SimulationSpec(
            frequency_plan=FrequencyPlan.single(FREQUENCY_HZ),
            segmentation=SegmentationPolicy(
                wire_segments=self.segmentation_overrides(),
            ),
            far_field=FarFieldRequest(
                enabled=True,
                theta_start_deg=0.0,
                theta_stop_deg=180.0,
                theta_count=181,
                phi_start_deg=0.0,
                phi_stop_deg=360.0,
                phi_count=73,
            ),
            include_conductor_losses=True,
        )


@dataclass(frozen=True, slots=True)
class Metrics:
    status: str
    impedance_real_ohm: float | None
    impedance_imag_ohm: float | None
    swr: float | None
    max_gain_dbi: float | None
    takeoff_deg: float | None
    peak_theta_deg: float | None
    peak_phi_deg: float | None
    front_to_back_db: float | None
    agt: float | None
    pattern_points: int
    pattern_digest: str
    runtime_s: float
    diagnostics: tuple[str, ...]
    source_wire_id: str | None
    source_offset_m: float | None
    power_budget_efficiency_percent: float | None


@dataclass(frozen=True, slots=True)
class CaseResult:
    case: CaseConfig
    nec2c: Metrics | None
    momwire: Metrics | None
    nec2c_error: str | None
    momwire_error: str | None
    deterministic: bool
    determinism_notes: tuple[str, ...]
    within_gamma_tolerance: bool
    deltas: dict[str, float | None]

    def summary_row(self) -> dict[str, Any]:
        return {
            "case": self.case.name,
            "family": self.case.family,
            "driver_segments": self.case.driver_segments,
            "rod_segments": self.case.rod_segments,
            "reflector_segments": self.case.reflector_segments,
            "connector_segments": self.case.connector_segments,
            "rod_length_in": self.case.rod_length_in,
            "capacitance_pf": self.case.capacitance_pf,
            "segmentation_overrides": [list(item) for item in self.case.segmentation_overrides()],
            "deterministic": self.deterministic,
            "determinism_notes": list(self.determinism_notes),
            "within_gamma_tolerance": self.within_gamma_tolerance,
            "deltas": self.deltas,
            "nec2c_error": self.nec2c_error,
            "momwire_error": self.momwire_error,
            "nec2c": None if self.nec2c is None else asdict(self.nec2c),
            "momwire": None if self.momwire is None else asdict(self.momwire),
        }


def cebik_base() -> tuple[YagiParameters, AntennaModel]:
    """Return the base two-element Cebik Yagi through the product builder."""

    parameters = YagiParameters(
        frequency_hz=FREQUENCY_HZ,
        elements=(
            YagiElement(
                position_m=0.0,
                length_m=REFLECTOR_LENGTH_M,
                radius_m=ELEMENT_RADIUS_M,
            ),
            YagiElement(
                position_m=ELEMENT_SPACING_M,
                length_m=DRIVER_LENGTH_M,
                radius_m=ELEMENT_RADIUS_M,
            ),
        ),
        height_m=0.0,
        driven_index=1,
        material=COPPER,
        ground=FREE_SPACE,
    )
    base_model = parameters.to_antenna(name="Cebik 28 MHz base Yagi", include_support=False)
    return parameters, base_model


def build_gamma_model(
    *,
    rod_length_in: float = 18.47,
    capacitance_pf: float = 37.15,
    rod_spacing_in: float = 4.0,
) -> tuple[AntennaModel, dict[str, object]]:
    """Derive the spike gamma assembly from ``YagiParameters.to_antenna()``.

    The base reflector and driver wire positions/radii come from the real
    product Yagi builder. The gamma assembly then splits the driven element at
    the feed and rod tap and adds the rod and two connectors. This mirrors the
    expected GM2 canonical topology without changing production code.
    """

    _parameters, base_model = cebik_base()
    reflector = base_model.wire_by_id(BASE_REFLECTOR_ID)
    driver = base_model.wire_by_id(BASE_DRIVEN_ID)
    driver_x = driver.start.x_m
    driver_half = driver.length_m / 2.0
    rod_length_m = rod_length_in * INCH_M
    rod_spacing_m = rod_spacing_in * INCH_M
    rod_radius_m = GAMMA_ROD_RADIUS_M

    wires = (
        reflector,
        Wire(
            id=GAMMA_LEFT_ID,
            start=Point3D(driver_x, -driver_half, 0.0),
            end=Point3D(driver_x, 0.0, 0.0),
            radius_m=ELEMENT_RADIUS_M,
            material=COPPER,
        ),
        Wire(
            id=GAMMA_INNER_ID,
            start=Point3D(driver_x, 0.0, 0.0),
            end=Point3D(driver_x, rod_length_m, 0.0),
            radius_m=ELEMENT_RADIUS_M,
            material=COPPER,
        ),
        Wire(
            id=GAMMA_OUTER_ID,
            start=Point3D(driver_x, rod_length_m, 0.0),
            end=Point3D(driver_x, driver_half, 0.0),
            radius_m=ELEMENT_RADIUS_M,
            material=COPPER,
        ),
        Wire(
            id=GAMMA_ROD_ID,
            start=Point3D(driver_x + rod_spacing_m, 0.0, 0.0),
            end=Point3D(driver_x + rod_spacing_m, rod_length_m, 0.0),
            radius_m=rod_radius_m,
            material=COPPER,
        ),
        Wire(
            id=GAMMA_CENTER_ID,
            start=Point3D(driver_x, 0.0, 0.0),
            end=Point3D(driver_x + rod_spacing_m, 0.0, 0.0),
            radius_m=ELEMENT_RADIUS_M,
            material=COPPER,
        ),
        Wire(
            id=GAMMA_FAR_ID,
            start=Point3D(driver_x, rod_length_m, 0.0),
            end=Point3D(driver_x + rod_spacing_m, rod_length_m, 0.0),
            radius_m=ELEMENT_RADIUS_M,
            material=COPPER,
        ),
    )
    feed = FeedPoint(GAMMA_CENTER_ID, rod_spacing_m / 2.0)
    load = SeriesLoad(
        id="gamma-capacitor",
        wire_id=GAMMA_CENTER_ID,
        offset_m=rod_spacing_m / 2.0,
        capacitance_f=capacitance_pf * 1e-12,
    )
    model = AntennaModel(
        name=f"Cebik 28 MHz gamma {rod_length_in:g} in {capacitance_pf:g} pF",
        design_frequency_hz=FREQUENCY_HZ,
        wires=wires,
        feed=feed,
        loads=(load,),
        environment=base_model.environment,
    )
    base_info: dict[str, object] = {
        "base_parameters_class": type(_parameters).__name__,
        "base_wire_ids": [wire.id for wire in base_model.wires],
        "base_feed_wire_id": base_model.feed.wire_id,
        "base_feed_offset_m": base_model.feed.offset_m,
        "base_wire_positions": {
            wire.id: {
                "start": [wire.start.x_m, wire.start.y_m, wire.start.z_m],
                "end": [wire.end.x_m, wire.end.y_m, wire.end.z_m],
                "radius_m": wire.radius_m,
            }
            for wire in base_model.wires
        },
        "gamma_assembly_source": (
            "reflector and driven element from YagiParameters.to_antenna(); "
            "driven element split plus gamma rod/connectors/load from spike builder"
        ),
    }
    return model, base_info


def _finite(value: float | None) -> bool:
    return value is not None and math.isfinite(value)


def _fmt_pattern_value(value: float | None) -> str:
    if value is None:
        return "nan"
    return f"{value:.12g}"


def _pattern_digest(result: SimulationResult) -> str:
    if not result.frequencies:
        return ""
    digest = hashlib.sha256()
    for point in result.frequencies[0].far_field:
        digest.update(
            (
                f"{point.theta_deg:.9g},{point.phi_deg:.9g},"
                f"{_fmt_pattern_value(point.gain_vertical_db)},"
                f"{_fmt_pattern_value(point.gain_horizontal_db)},"
                f"{_fmt_pattern_value(point.gain_total_db)},"
                f"{point.axial_ratio:.9g},{point.tilt_deg:.9g}\n"
            ).encode()
        )
    return digest.hexdigest()


def _pattern_summary(far_field: tuple[Any, ...]) -> dict[str, Any]:
    valid = [
        point
        for point in far_field
        if _finite(point.gain_total_db) and point.theta_deg <= 90.0 + 1e-9
    ]
    if not valid:
        return {
            "max_gain_dbi": None,
            "takeoff_deg": None,
            "peak_theta_deg": None,
            "peak_phi_deg": None,
            "front_to_back_db": None,
            "agt": None,
        }
    max_gain = max(point.gain_total_db for point in valid)
    peak = min(
        (point for point in valid if abs(point.gain_total_db - max_gain) <= 1e-6),
        key=lambda point: (
            abs(point.theta_deg - 90.0),
            point.phi_deg if point.phi_deg < 180.0 else 360.0 - point.phi_deg,
        ),
    )
    weighted = [
        (10.0 ** (point.gain_total_db / 10.0), math.sin(math.radians(point.theta_deg)))
        for point in far_field
        if _finite(point.gain_total_db)
    ]
    total_weight = sum(sine for _value, sine in weighted)
    agt = (
        sum(value * sine for value, sine in weighted) / total_weight if total_weight > 0.0 else None
    )
    rear_phi = (peak.phi_deg + 180.0) % 360.0
    rear = min(
        (point for point in far_field if _finite(point.gain_total_db)),
        key=lambda point: (
            abs(point.theta_deg - peak.theta_deg)
            + abs(((point.phi_deg - rear_phi + 180.0) % 360.0) - 180.0)
            if _finite(point.gain_total_db)
            else math.inf
        ),
    )
    front_to_back = (
        peak.gain_total_db - rear.gain_total_db
        if _finite(peak.gain_total_db) and _finite(rear.gain_total_db)
        else None
    )
    return {
        "max_gain_dbi": max_gain,
        "takeoff_deg": 90.0 - peak.theta_deg,
        "peak_theta_deg": peak.theta_deg,
        "peak_phi_deg": peak.phi_deg,
        "front_to_back_db": front_to_back,
        "agt": agt,
    }


def _metrics(
    result: SimulationResult,
    runtime_s: float,
) -> Metrics:
    diagnostics = tuple(f"{item.code}: {item.message}" for item in result.diagnostics)
    if result.status is not SimulationStatus.COMPLETED or not result.frequencies:
        return Metrics(
            status=result.status.value,
            impedance_real_ohm=None,
            impedance_imag_ohm=None,
            swr=None,
            max_gain_dbi=None,
            takeoff_deg=None,
            peak_theta_deg=None,
            peak_phi_deg=None,
            front_to_back_db=None,
            agt=None,
            pattern_points=0,
            pattern_digest="",
            runtime_s=runtime_s,
            diagnostics=diagnostics,
            source_wire_id=None,
            source_offset_m=None,
            power_budget_efficiency_percent=None,
        )
    frequency = result.frequencies[0]
    pattern = _pattern_summary(frequency.far_field)
    primary_source = frequency.source_results[0] if frequency.source_results else None
    return Metrics(
        status=result.status.value,
        impedance_real_ohm=frequency.impedance_ohm.real,
        impedance_imag_ohm=frequency.impedance_ohm.imag,
        swr=frequency.swr,
        max_gain_dbi=pattern["max_gain_dbi"],
        takeoff_deg=pattern["takeoff_deg"],
        peak_theta_deg=pattern["peak_theta_deg"],
        peak_phi_deg=pattern["peak_phi_deg"],
        front_to_back_db=pattern["front_to_back_db"],
        agt=pattern["agt"],
        pattern_points=len(frequency.far_field),
        pattern_digest=_pattern_digest(result),
        runtime_s=runtime_s,
        diagnostics=diagnostics,
        source_wire_id=None if primary_source is None else primary_source.wire_id,
        source_offset_m=None if primary_source is None else primary_source.offset_m,
        power_budget_efficiency_percent=(
            None if frequency.power_budget is None else frequency.power_budget.efficiency_percent
        ),
    )


def _run_solver(
    solver: Nec2cSolver | MoMWireSolver,
    model: AntennaModel,
    spec: SimulationSpec,
) -> tuple[Metrics | None, str | None]:
    started = time.perf_counter()
    try:
        result = solver.run(model, spec)
    except Exception as exc:
        return None, f"{type(exc).__name__}: {exc}"
    runtime = time.perf_counter() - started
    metrics = _metrics(result, runtime)
    if result.status is not SimulationStatus.COMPLETED:
        return metrics, f"{result.status.value}: {metrics.diagnostics}"
    return metrics, None


def _determinism_notes(first: Metrics | None, second: Metrics | None) -> list[str]:
    if first is None or second is None:
        return ["repeat run failed"]
    notes: list[str] = []
    if first.impedance_real_ohm is None or second.impedance_real_ohm is None:
        return ["missing impedance"]
    for label, left, right, tolerance in (
        ("R", first.impedance_real_ohm, second.impedance_real_ohm, 1e-6),
        ("X", first.impedance_imag_ohm, second.impedance_imag_ohm, 1e-6),
        ("gain", first.max_gain_dbi, second.max_gain_dbi, 1e-6),
        ("AGT", first.agt, second.agt, 1e-9),
        ("takeoff", first.takeoff_deg, second.takeoff_deg, 1e-9),
    ):
        if left is None or right is None:
            if left is not None or right is not None:
                notes.append(f"{label} presence differs")
            continue
        delta = abs(left - right)
        if delta > tolerance:
            notes.append(f"{label} delta {delta:.3g} > {tolerance:.0g}")
    if first.pattern_digest != second.pattern_digest:
        notes.append("pattern digest differs")
    return notes


def _compare(
    nec: Metrics | None,
    mom: Metrics | None,
) -> tuple[bool, dict[str, float | None]]:
    deltas: dict[str, float | None] = {
        "resistance_ohm": None,
        "reactance_ohm": None,
        "max_gain_db": None,
        "agt": None,
    }
    if nec is None or mom is None:
        return False, deltas
    if nec.impedance_real_ohm is None or mom.impedance_real_ohm is None:
        return False, deltas
    deltas = {
        "resistance_ohm": abs(nec.impedance_real_ohm - mom.impedance_real_ohm),
        "reactance_ohm": abs((nec.impedance_imag_ohm or 0.0) - (mom.impedance_imag_ohm or 0.0)),
        "max_gain_db": (
            None
            if nec.max_gain_dbi is None or mom.max_gain_dbi is None
            else abs(nec.max_gain_dbi - mom.max_gain_dbi)
        ),
        "agt": (None if nec.agt is None or mom.agt is None else abs(nec.agt - mom.agt)),
    }
    within = (
        (deltas["resistance_ohm"] or 0.0) <= GAMMA_IMPEDANCE_TOLERANCE_OHM
        and (deltas["reactance_ohm"] or 0.0) <= GAMMA_IMPEDANCE_TOLERANCE_OHM
        and (deltas["max_gain_db"] if deltas["max_gain_db"] is not None else 0.0)
        <= GAMMA_GAIN_TOLERANCE_DB
        and (deltas["agt"] if deltas["agt"] is not None else 0.0) <= GAMMA_AGT_TOLERANCE
    )
    return within, deltas


def _cases() -> list[CaseConfig]:
    baseline = CaseConfig(
        name="cebik-nec4-3seg-driver100-rod10",
        family="reference",
        driver_segments=100,
        rod_segments=10,
        reflector_segments=100,
        connector_segments=3,
    )
    cases = [
        CaseConfig(
            name="connector-1seg",
            family="connector-sweep",
            driver_segments=100,
            rod_segments=10,
            reflector_segments=100,
            connector_segments=1,
        ),
        baseline,
        CaseConfig(
            name="connector-5seg",
            family="connector-sweep",
            driver_segments=100,
            rod_segments=10,
            reflector_segments=100,
            connector_segments=5,
        ),
        CaseConfig(
            name="driver-10seg",
            family="driver-sweep",
            driver_segments=10,
            rod_segments=10,
            reflector_segments=100,
            connector_segments=3,
        ),
        CaseConfig(
            name="driver-20seg",
            family="driver-sweep",
            driver_segments=20,
            rod_segments=10,
            reflector_segments=100,
            connector_segments=3,
        ),
        CaseConfig(
            name="driver-40seg",
            family="driver-sweep",
            driver_segments=40,
            rod_segments=10,
            reflector_segments=100,
            connector_segments=3,
        ),
        CaseConfig(
            name="driver-200seg",
            family="driver-sweep",
            driver_segments=200,
            rod_segments=10,
            reflector_segments=100,
            connector_segments=3,
        ),
        CaseConfig(
            name="rod-20seg",
            family="rod-sweep",
            driver_segments=100,
            rod_segments=20,
            reflector_segments=100,
            connector_segments=3,
        ),
        CaseConfig(
            name="rod-40seg",
            family="rod-sweep",
            driver_segments=100,
            rod_segments=40,
            reflector_segments=100,
            connector_segments=3,
        ),
        CaseConfig(
            name="fine-5seg-driver200-rod40-refl200",
            family="combined-fine",
            driver_segments=200,
            rod_segments=40,
            reflector_segments=200,
            connector_segments=5,
        ),
    ]
    for rod_length_in in (17.47, 18.47, 19.47):
        for capacitance_pf in (35.0, 37.15, 38.32):
            cases.append(
                CaseConfig(
                    name=(f"geometry-rod-{rod_length_in:.2f}in-cap-{capacitance_pf:.2f}pF"),
                    family="geometry-sensitivity",
                    driver_segments=100,
                    rod_segments=10,
                    reflector_segments=100,
                    connector_segments=3,
                    rod_length_in=rod_length_in,
                    capacitance_pf=capacitance_pf,
                )
            )
    # Keep the baseline geometry/capacitance case only once (the reference case
    # is the 18.47 in / 37.15 pF member of the sensitivity grid).
    return [
        case
        for case in cases
        if not (
            case.family == "geometry-sensitivity"
            and case.rod_length_in == baseline.rod_length_in
            and case.capacitance_pf == baseline.capacitance_pf
        )
    ]


def _line_for(deck_text: str, prefix: str) -> str | None:
    for line in deck_text.splitlines():
        if line.startswith(prefix):
            return line
    return None


def _product_path_checks(
    *,
    baseline_model: AntennaModel,
    baseline_spec: SimulationSpec,
    base_info: dict[str, object],
    baseline_result: SimulationResult | None,
) -> dict[str, object]:
    deck = write_nec2_input(baseline_model, baseline_spec)
    layout = build_segment_layout(baseline_model, baseline_spec)
    feed = layout.feeds[0]
    connector = layout.wire_segmentation(GAMMA_CENTER_ID)
    load = baseline_model.loads[0]
    load_line = _line_for(deck.text, f"LD 0 {connector.tag} ")
    source_line = _line_for(deck.text, f"EX 0 {feed.tag} ")
    segment_diagnostics = [
        {"code": item.code, "severity": item.severity.value, "message": item.message}
        for item in (
            *validate_segmentation(baseline_model, baseline_spec),
            *validate_nec2_assumptions(baseline_model, baseline_spec),
        )
    ]
    quality_rows: list[dict[str, object]] = []
    for connector_segments in (1, 3, 5):
        spec = CaseConfig(
            name=f"quality-connector-{connector_segments}",
            family="quality",
            driver_segments=100,
            rod_segments=10,
            reflector_segments=100,
            connector_segments=connector_segments,
        ).spec()
        quality = resolve_model_quality(
            baseline_model,
            spec,
            supports_extended_kernel=True,
        )
        effective = dict(quality.spec.segmentation.wire_segments)
        quality_rows.append(
            {
                "requested_connector_segments": connector_segments,
                "effective_connector_segments": effective.get(GAMMA_CENTER_ID),
                "effective_far_connector_segments": effective.get(GAMMA_FAR_ID),
                "effective_all": [list(item) for item in quality.spec.segmentation.wire_segments],
                "adjusted_wire_ids": list(quality.adjusted_wire_ids),
                "blocking_codes": list(quality.blocking_codes),
                "extended_kernel_enabled": quality.extended_kernel_enabled,
            }
        )

    custom = CustomAntennaParameters(
        frequency_hz=FREQUENCY_HZ,
        wires=baseline_model.wires,
        feed=baseline_model.feed,
        ground=FREE_SPACE,
        loads=baseline_model.loads,
        generator_id="spike_gamma",
        generator_name="Cebik gamma spike",
    )
    custom_model = custom.to_antenna(name="Cebik gamma custom report check")
    design = DesignVariant(
        id=uuid4(),
        name="Cebik gamma custom report check",
        antenna_type="custom",
        parameters=custom,
        antenna=custom_model,
    )
    now = datetime.now(UTC)
    project = Project(
        id=uuid4(),
        name="GM1 gamma report check",
        description="",
        created_at=now,
        updated_at=now,
        designs=(design,),
    )
    sheet = render_construction_sheet(project, design, baseline_result)
    summary = dict(design_summary_rows(custom))
    load_rows = dict(load_summary_rows(custom.loads))
    base_params, _base_model = cebik_base()
    optimizer = optimizer_availability(base_params)
    source_result = (
        None
        if baseline_result is None
        or not baseline_result.frequencies
        or not baseline_result.frequencies[0].source_results
        else baseline_result.frequencies[0].source_results[0]
    )

    return {
        "base_builder": base_info,
        "canonical_model": {
            "wire_ids": [wire.id for wire in baseline_model.wires],
            "wire_count": len(baseline_model.wires),
            "feed_wire_id": baseline_model.feed.wire_id,
            "feed_offset_m": baseline_model.feed.offset_m,
            "loads": [
                {
                    "id": item.id,
                    "wire_id": item.wire_id,
                    "offset_m": item.offset_m,
                    "capacitance_f": item.capacitance_f,
                }
                for item in baseline_model.loads
            ],
            "match_type_values": [item.value for item in YagiMatchType],
        },
        "deck_layout": {
            "wires": [
                {
                    "wire_id": item.wire.id,
                    "tag": item.tag,
                    "segments": item.segments,
                    "first_global_segment": item.first_segment,
                    "last_global_segment": item.last_segment,
                    "segment_length_m": item.segment_length_m,
                }
                for item in layout.wires
            ],
            "segmentation_overrides": [
                list(item) for item in baseline_spec.segmentation.wire_segments
            ],
            "source_wire_id": feed.wire_id,
            "source_tag": feed.tag,
            "source_local_segment": feed.local_segment,
            "source_global_segment": feed.segment,
            "source_offset_m": feed.offset_m,
            "load_wire_id": load.wire_id,
            "load_wire_tag": connector.tag,
            "load_local_segment": int(load.offset_m / connector.segment_length_m) + 1,
            "load_global_segment": connector.first_segment
            + int(load.offset_m / connector.segment_length_m),
            "deck_ex_line": source_line,
            "deck_ld_line": load_line,
            "source_on_connector_wire": feed.wire_id == GAMMA_CENTER_ID,
            "load_on_connector_wire": load.wire_id == GAMMA_CENTER_ID,
            "source_and_load_same_segment": source_line is not None
            and load_line is not None
            and f" 0 {feed.tag} {feed.local_segment} " in source_line
            and f" 0 {connector.tag} {int(load.offset_m / connector.segment_length_m) + 1} "
            in load_line,
        },
        "validation_diagnostics": segment_diagnostics,
        "quality_resolution": quality_rows,
        "normalized_result": {
            "status": None if baseline_result is None else baseline_result.status.value,
            "source_wire_id": None if source_result is None else source_result.wire_id,
            "source_offset_m": None if source_result is None else source_result.offset_m,
            "source_tag": None if source_result is None else source_result.tag,
            "source_segment": None if source_result is None else source_result.segment,
            "source_impedance_ohm": (
                None
                if source_result is None
                else [source_result.impedance_ohm.real, source_result.impedance_ohm.imag]
            ),
            "power_budget_present": (
                False
                if baseline_result is None or not baseline_result.frequencies
                else baseline_result.frequencies[0].power_budget is not None
            ),
            "diagnostic_codes": (
                []
                if baseline_result is None
                else [item.code for item in baseline_result.diagnostics]
            ),
        },
        "reports": {
            "generic_custom_summary_rendered": bool(summary),
            "generic_custom_summary_type": summary.get("Type"),
            "generic_custom_summary_wire_count": summary.get("Wires"),
            "generic_load_rows": load_rows,
            "construction_sheet_rendered": bool(sheet),
            "construction_sheet_contains_feed_wire": GAMMA_CENTER_ID in sheet,
            "construction_sheet_contains_load_value": "37.15 pF" in sheet,
            "construction_sheet_contains_not_classified_feed": "Not classified" in sheet,
            "yagi_optimizer_available_on_base": optimizer.available,
            "yagi_optimizer_key": (
                None if optimizer.descriptor is None else optimizer.descriptor.key
            ),
            "gamma_optimizer": (
                "not representable: YagiMatchType has no GAMMA in this spike; "
                "GM5 must add bounded gamma variables or an explicit unavailable reason"
            ),
        },
        "capabilities": {
            "nec2c_supports_loads_flag": NEC2C_CAPABILITIES.supports_loads,
            "nec2c_supports_networks_flag": NEC2C_CAPABILITIES.supports_networks,
            "momwire_supports_loads_flag": MOMWIRE_CAPABILITIES.supports_loads,
            "momwire_supports_networks_flag": MOMWIRE_CAPABILITIES.supports_networks,
            "note": (
                "capability flags are not consulted for lumped loads in the "
                "current adapter; both engines accepted the series LD capacitor"
            ),
        },
    }


def _fmt(value: float | None, digits: int = 2) -> str:
    if value is None:
        return "—"
    return f"{value:.{digits}f}"


def _case_markdown(row: dict[str, Any]) -> str:
    nec = row["nec2c"]
    mom = row["momwire"]
    if nec is None:
        nec_z = "run failed"
    else:
        nec_z = f"{nec['impedance_real_ohm']:.2f}{nec['impedance_imag_ohm']:+.2f}j"
    if mom is None:
        mom_z = "run failed"
    else:
        mom_z = f"{mom['impedance_real_ohm']:.2f}{mom['impedance_imag_ohm']:+.2f}j"
    return (
        f"| {row['case']} | {row['family']} | "
        f"d{row['driver_segments']}/r{row['rod_segments']}/refl{row['reflector_segments']}/"
        f"c{row['connector_segments']} | {row['rod_length_in']:.2f} in / "
        f"{row['capacitance_pf']:.2f} pF | {nec_z} | {mom_z} | "
        f"{_fmt(None if nec is None else nec['max_gain_dbi'])} / "
        f"{_fmt(None if mom is None else mom['max_gain_dbi'])} | "
        f"{_fmt(None if nec is None else nec['agt'], 4)} / "
        f"{_fmt(None if mom is None else mom['agt'], 4)} | "
        f"{_fmt(row['deltas']['resistance_ohm'])} / "
        f"{_fmt(row['deltas']['reactance_ohm'])} | "
        f"{'yes' if row['within_gamma_tolerance'] else 'no'} | "
        f"{'yes' if row['deterministic'] else 'no'} |"
    )


def main() -> int:
    if not NEC2C.is_file():
        raise SystemExit(f"nec2c not found: {NEC2C}")
    if not MOMWIRE.is_file():
        raise SystemExit(f"MoMWire worker not found: {MOMWIRE}")

    nec_solver = Nec2cSolver(NEC2C)
    mom_solver = MoMWireSolver(MOMWIRE, max_parallel_workers=1)
    try:
        nec_metadata = nec_solver.version()
        mom_metadata = mom_solver.version()
        cases = _cases()
        baseline_case = next(case for case in cases if case.family == "reference")
        baseline_model, base_info = build_gamma_model(
            rod_length_in=baseline_case.rod_length_in,
            capacitance_pf=baseline_case.capacitance_pf,
        )
        baseline_spec = baseline_case.spec()
        # Warm up both engin paths so the recorded timings are steady-state.
        _run_solver(nec_solver, baseline_model, baseline_spec)
        _run_solver(mom_solver, baseline_model, baseline_spec)

        results: list[CaseResult] = []
        baseline_nec_result: SimulationResult | None = None
        print(
            "case, family, segments, rod/C, nec2c Z, MoMWire Z, gain dB "
            "(nec/MoM), AGT (nec/MoM), |dR|/|dX|, gamma tol, deterministic"
        )
        for case in cases:
            model, _ = build_gamma_model(
                rod_length_in=case.rod_length_in,
                capacitance_pf=case.capacitance_pf,
            )
            spec = case.spec()
            nec_first, nec_error = _run_solver(nec_solver, model, spec)
            mom_first, mom_error = _run_solver(mom_solver, model, spec)
            nec_second, _ = _run_solver(nec_solver, model, spec)
            mom_second, _ = _run_solver(mom_solver, model, spec)
            notes = tuple(
                [f"nec2c: {note}" for note in _determinism_notes(nec_first, nec_second)]
                + [f"MoMWire: {note}" for note in _determinism_notes(mom_first, mom_second)]
            )
            deterministic = not notes and nec_error is None and mom_error is None
            within, deltas = _compare(nec_first, mom_first)
            row = CaseResult(
                case=case,
                nec2c=nec_first,
                momwire=mom_first,
                nec2c_error=nec_error,
                momwire_error=mom_error,
                deterministic=deterministic,
                determinism_notes=notes,
                within_gamma_tolerance=within,
                deltas=deltas,
            )
            results.append(row)
            print(
                f"{case.name}, {case.family}, "
                f"{dict(case.segmentation_overrides())}, "
                f"{case.rod_length_in:g}/{case.capacitance_pf:g}, "
                f"{_fmt(None if nec_first is None else nec_first.impedance_real_ohm)}"
                f"{_fmt(None if nec_first is None else nec_first.impedance_imag_ohm)}j, "
                f"{_fmt(None if mom_first is None else mom_first.impedance_real_ohm)}"
                f"{_fmt(None if mom_first is None else mom_first.impedance_imag_ohm)}j, "
                f"{_fmt(None if nec_first is None else nec_first.max_gain_dbi)}/"
                f"{_fmt(None if mom_first is None else mom_first.max_gain_dbi)}, "
                f"{_fmt(None if nec_first is None else nec_first.agt, 4)}/"
                f"{_fmt(None if mom_first is None else mom_first.agt, 4)}, "
                f"{_fmt(deltas['resistance_ohm'])}/{_fmt(deltas['reactance_ohm'])}, "
                f"{'yes' if within else 'no'}, "
                f"{'yes' if deterministic else 'no'}"
            )
            if case is baseline_case:
                baseline_nec_result = nec_solver.run(model, spec)

        product_checks = _product_path_checks(
            baseline_model=baseline_model,
            baseline_spec=baseline_spec,
            base_info=base_info,
            baseline_result=baseline_nec_result,
        )
        payload = {
            "date": "2026-12-17",
            "solver_metadata": {
                "nec2c": {
                    "name": nec_metadata.name,
                    "version": nec_metadata.version,
                    "executable": str(NEC2C),
                },
                "momwire": {
                    "name": mom_metadata.name,
                    "version": mom_metadata.version,
                    "executable": str(MOMWIRE),
                    "basis": mom_metadata.basis,
                    "engine": mom_metadata.engine,
                    "experimental": mom_metadata.experimental,
                },
            },
            "tolerances": {
                "impedance_component_ohm": GAMMA_IMPEDANCE_TOLERANCE_OHM,
                "gain_db": GAMMA_GAIN_TOLERANCE_DB,
                "agt": GAMMA_AGT_TOLERANCE,
                "method": "per-case engine split; no method averaging",
            },
            "product_checks": product_checks,
            "cases": [row.summary_row() for row in results],
        }
        (OUT_DIR / "results.json").write_text(
            json.dumps(payload, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        header = (
            "| Case | Family | Segments (driver/rod/reflector/connector) | "
            "Rod / C | nec2c Z Ω | MoMWire Z Ω | Gain nec/MoM dBi | "
            "AGT nec/MoM | |ΔR| / |ΔX| Ω | Within gamma tol | Deterministic |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|\n"
        )
        rows = "\n".join(_case_markdown(row.summary_row()) for row in results)
        (OUT_DIR / "results.md").write_text(header + rows + "\n", encoding="utf-8")
        print(f"wrote {OUT_DIR / 'results.json'} and {OUT_DIR / 'results.md'}")
        return 0 if all(row.deterministic for row in results) else 1
    finally:
        nec_solver.close()
        mom_solver.close()


if __name__ == "__main__":
    raise SystemExit(main())
