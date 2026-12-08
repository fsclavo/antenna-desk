#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Dev-only nec2c vs MoMWire cross-engine benchmark (MW2).

Generates identical NEC decks from the canonical models, runs both solvers,
and records impedance, upper-hemisphere maximum gain, takeoff angle, average
gain test, and runtime. It skips cleanly when MoMWire is not available and is
never imported by production code.

Example:
    MOMWIRE_PYTHON=/path/to/momwire-env/bin/python \
      NEC2C=spikes/phase0/build/nec2c \
      uv run python scripts/benchmark_solver_engines.py
"""

from __future__ import annotations

import argparse
import json
import math
import os
import subprocess
import sys
import tempfile
import time
from collections.abc import Sequence
from dataclasses import dataclass, replace
from datetime import UTC, datetime
from pathlib import Path

from antennadesk.application.simulation_specs import build_typed_family_simulation_spec
from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.feed import FeedPoint
from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters
from antennadesk.domain.antennas.geometry import Point3D
from antennadesk.domain.antennas.load import SeriesLoad
from antennadesk.domain.antennas.log_periodic import cebik_10m_log_periodic_parameters
from antennadesk.domain.antennas.loop import LoopParameters
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.moxon import moxon_20m_wire
from antennadesk.domain.antennas.stacked_yagi import (
    StackedYagiFeed,
    StackedYagiFeedMode,
    stacked_yagi_parameters,
)
from antennadesk.domain.antennas.trap_dipole import TrapDipoleParameters
from antennadesk.domain.antennas.wire import Wire
from antennadesk.domain.antennas.yagi import nbs_five_element
from antennadesk.domain.environment.ground import FREE_SPACE, GroundModel
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationResult
from antennadesk.domain.simulation.segmentation import (
    SegmentationPolicy,
    aligned_policy_for_model,
)
from antennadesk.domain.simulation.solver import SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.nec2.input_writer import write_nec2_input
from antennadesk.simulation.nec2.normalization import normalize_nec2_result
from antennadesk.simulation.nec2.parser import parse_nec2_output

MOMWIRE_PYTHON = os.environ.get("MOMWIRE_PYTHON")
NEC2C = os.environ.get("NEC2C")
FAILURE_STATUSES = frozenset({"REF-FAIL", "DIFF", "NONDET", "run-failed"})


@dataclass(frozen=True, slots=True)
class Reference:
    """A traceable published value for one or more engines."""

    label: str
    engines: tuple[str, ...] = ("nec2c", "MoMWire")
    impedance_ohm: complex | None = None
    max_gain_dbi: float | None = None
    agt: float | None = None
    impedance_tolerance_ohm: float = 1.0
    gain_tolerance_db: float = 0.8
    agt_tolerance: float = 0.05


@dataclass(frozen=True, slots=True)
class Case:
    name: str
    parameters: object | None = None
    model: AntennaModel | None = None
    spec: SimulationSpec | None = None
    references: tuple[Reference, ...] = ()
    known_difference: str = ""
    extended_kernel: bool = False


@dataclass(frozen=True, slots=True)
class Metrics:
    impedance: complex
    max_gain_dbi: float
    takeoff_deg: float
    agt: float | None
    runtime_s: float
    status: str


def _cases() -> tuple[Case, ...]:
    finite = GroundModel.finite(relative_permittivity=13.0, conductivity_s_per_m=0.005)
    stacked = stacked_yagi_parameters(
        frequency_hz=145_000_000.0,
        count=2,
        height_m=12.0,
        max_top_height_m=40.0,
    )
    network = replace(
        stacked,
        feed=StackedYagiFeed(
            mode=StackedYagiFeedMode.NETWORK,
            reference_length_m=0.3,
            line_increment_m=0.4,
            velocity_factor=0.8,
            characteristic_impedance_ohm=75.0,
        ),
    )
    return (
        _gamma_case(),
        Case(
            "dipole-20m",
            parameters=DipoleParameters(
                frequency_hz=14_100_000.0,
                total_length_m=10.1,
                height_m=10.0,
                ground=FREE_SPACE,
            ),
        ),
        Case(
            "dipole-50mhz-ek",
            parameters=DipoleParameters(
                frequency_hz=50_100_000.0,
                total_length_m=2.9,
                height_m=0.0,
                wire_radius_m=0.03,
                ground=FREE_SPACE,
            ),
            extended_kernel=True,
        ),
        Case(
            "folded-dipole-20m",
            parameters=FoldedDipoleParameters(
                frequency_hz=14_100_000.0,
                total_length_m=10.1,
                height_m=10.0,
                spacing_m=0.1,
                ground=FREE_SPACE,
            ),
        ),
        Case(
            "yagi-nbs-50mhz",
            parameters=nbs_five_element(frequency_hz=50_100_000.0, height_m=10.0),
            references=(Reference("NBS published gain", max_gain_dbi=11.35),),
        ),
        Case(
            "moxon-20m",
            parameters=moxon_20m_wire(),
            references=(Reference("Cebik published gain", max_gain_dbi=5.8),),
        ),
        Case(
            "loop-full-wave",
            LoopParameters(
                frequency_hz=14_100_000.0,
                circumference_m=21.3,
                height_m=10.0,
                sides=16,
                ground=FREE_SPACE,
            ),
        ),
        Case("log-periodic-10m", cebik_10m_log_periodic_parameters()),
        Case(
            "trap-dipole",
            parameters=TrapDipoleParameters(
                frequency_hz=7_100_000.0,
                high_band_frequency_hz=14_100_000.0,
                inner_length_m=10.0,
                outer_length_m=5.0,
                trap_frequency_hz=14_100_000.0,
                trap_inductance_h=10e-6,
                ground=FREE_SPACE,
            ),
            known_difference=(
                "high-Q trap: the MoMWire impedance differs beyond the 6 Ω "
                "cross-engine tolerance while gain, takeoff, and AGT agree"
            ),
        ),
        Case(
            "dipole-finite-ground",
            DipoleParameters(
                frequency_hz=14_100_000.0,
                total_length_m=10.1,
                height_m=10.0,
                ground=finite,
            ),
        ),
        Case("stacked-yagi-ideal", parameters=stacked),
        Case("stacked-yagi-network", parameters=network),
    )


def _gamma_case() -> Case:
    # Cebik, "Modeling Odd Structures: the Gamma Match, Part 1" (AMOD118).
    # 28 MHz, 0.5 in elements, driver 190.7 in, reflector 211.9 in, spacing
    # 50.58 in; 0.375 in gamma rod, 4 in spacing, 18.47 in long. The NEC-4
    # variant uses 3-segment connecting wires and 37.15 pF; the published
    # MININEC variant uses 2-segment wires and 38.32 pF.
    inch = 0.0254
    driver = 190.7 * inch
    reflector = 211.9 * inch
    spacing = 50.58 * inch
    element_radius = 0.25 * inch
    rod_length = 18.47 * inch
    rod_spacing = 4.0 * inch
    rod_radius = 0.5 * 0.375 * inch
    # The reflector is at -X and the gamma rod at +X, so the gamma assembly
    # extends forward of the driven element as in Cebik's model.
    model = AntennaModel(
        name="Cebik gamma",
        design_frequency_hz=28_000_000.0,
        wires=(
            Wire(
                "driver-left",
                Point3D(0.0, -driver / 2.0, 0.0),
                Point3D(0.0, 0.0, 0.0),
                element_radius,
                COPPER,
            ),
            Wire(
                "driver-gamma-inner",
                Point3D(0.0, 0.0, 0.0),
                Point3D(0.0, rod_length, 0.0),
                element_radius,
                COPPER,
            ),
            Wire(
                "driver-gamma-outer",
                Point3D(0.0, rod_length, 0.0),
                Point3D(0.0, driver / 2.0, 0.0),
                element_radius,
                COPPER,
            ),
            Wire(
                "reflector",
                Point3D(-spacing, -reflector / 2.0, 0.0),
                Point3D(-spacing, reflector / 2.0, 0.0),
                element_radius,
                COPPER,
            ),
            Wire(
                "gamma-rod",
                Point3D(rod_spacing, 0.0, 0.0),
                Point3D(rod_spacing, rod_length, 0.0),
                rod_radius,
                COPPER,
            ),
            Wire(
                "connector-center",
                Point3D(0.0, 0.0, 0.0),
                Point3D(rod_spacing, 0.0, 0.0),
                element_radius,
                COPPER,
            ),
            Wire(
                "connector-far",
                Point3D(0.0, rod_length, 0.0),
                Point3D(rod_spacing, rod_length, 0.0),
                element_radius,
                COPPER,
            ),
        ),
        feed=FeedPoint("connector-center", rod_spacing / 2.0),
        loads=(
            SeriesLoad(
                "gamma-cap",
                "connector-center",
                rod_spacing / 2.0,
                capacitance_f=37.15e-12,
            ),
        ),
    )
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(28_000_000.0),
        segmentation=SegmentationPolicy(
            wire_segments=(
                ("driver-left", 50),
                ("driver-gamma-inner", 10),
                ("driver-gamma-outer", 40),
                ("reflector", 100),
                ("gamma-rod", 10),
                ("connector-center", 3),
                ("connector-far", 3),
            ),
        ),
        far_field=FarFieldRequest(
            enabled=True,
            theta_stop_deg=180.0,
            theta_count=181,
            phi_stop_deg=360.0,
            phi_count=73,
        ),
    )
    return Case(
        "cebik-gamma-28mhz",
        model=model,
        spec=spec,
        references=(
            Reference(
                "Cebik NEC-4",
                engines=("nec2c",),
                impedance_ohm=complex(55.30, -0.06),
                max_gain_dbi=5.80,
                agt=0.902,
                impedance_tolerance_ohm=5.0,
            ),
            Reference(
                "Cebik MININEC/Antenna Model",
                engines=("MoMWire",),
                impedance_ohm=complex(50.04, 0.07),
                max_gain_dbi=6.25,
                agt=1.0005,
                impedance_tolerance_ohm=5.0,
            ),
        ),
        known_difference=(
            "gamma stress case: nec2c reproduces the published NEC-4 result "
            "and MoMWire falls near the published MININEC/Antenna Model "
            "result; the standard cross-engine tolerance is not widened"
        ),
    )


def _spec(parameters: object, model: object) -> object:
    try:
        spec = build_typed_family_simulation_spec(parameters)  # type: ignore[arg-type]
    except TypeError:
        spec = SimulationSpec(
            frequency_plan=FrequencyPlan.single(parameters.frequency_hz),  # type: ignore[attr-defined]
            segmentation=aligned_policy_for_model(
                model,  # type: ignore[arg-type]
                parameters.frequency_hz,  # type: ignore[attr-defined]
                SegmentationPolicy(min_segments_per_wire=3),
            ),
        )
    ground = model.environment.ground  # type: ignore[attr-defined]
    theta_stop = 180.0 if ground == FREE_SPACE else 90.0
    return replace(
        spec,
        frequency_plan=FrequencyPlan.single(parameters.frequency_hz),  # type: ignore[attr-defined]
        far_field=FarFieldRequest(
            enabled=True,
            theta_stop_deg=theta_stop,
            theta_count=91 if theta_stop == 90.0 else 181,
            phi_stop_deg=360.0,
            phi_count=73,
        ),
        pattern_frequencies_hz=(),
        include_conductor_losses=True,
    )


def _metrics(result: SimulationResult, runtime_s: float) -> Metrics | None:
    if not result.frequencies:
        return None
    point = result.frequencies[0]
    gains = [
        (item.theta_deg, item.gain_total_db)
        for item in point.far_field
        if item.gain_total_db is not None
        and math.isfinite(item.gain_total_db)
        and item.theta_deg <= 90.0 + 1e-9
    ]
    if not gains:
        return None
    takeoff, gain = max(gains, key=lambda item: item[1])
    agt = None
    if point.far_field and max(item.theta_deg for item in point.far_field) > 90.0:
        weighted = [
            (10.0 ** (item.gain_total_db / 10.0), math.sin(math.radians(item.theta_deg)))
            for item in point.far_field
            if item.gain_total_db is not None and math.isfinite(item.gain_total_db)
        ]
        weight = sum(item[1] for item in weighted)
        if weight > 0.0:
            agt = sum(value * sine for value, sine in weighted) / weight
    return Metrics(
        impedance=point.impedance_ohm,
        max_gain_dbi=gain,
        takeoff_deg=takeoff,
        agt=agt,
        runtime_s=runtime_s,
        status=result.status.value,
    )


def _run_nec2c(model: object, spec: object, deck_text: str) -> Metrics | None:
    with tempfile.TemporaryDirectory(prefix="mw2-nec2c-") as directory:
        root = Path(directory)
        input_path = root / "in.nec"
        output_path = root / "out.out"
        input_path.write_text(deck_text, encoding="utf-8", newline="\n")
        started = time.perf_counter()
        completed = subprocess.run(  # noqa: S603 - configured executable
            [str(Path(NEC2C).resolve()), "-i", input_path.name, "-o", output_path.name],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
        )
        runtime = time.perf_counter() - started
        output = (
            output_path.read_text(encoding="utf-8", errors="replace")
            if output_path.exists()
            else ""
        )
    if completed.returncode != 0:
        print(
            f"nec2c refused the deck: {completed.stderr.strip()[:400]}",
            file=sys.stderr,
        )
        return None
    deck = write_nec2_input(model, spec)  # type: ignore[arg-type]
    result = normalize_nec2_result(
        model=model,  # type: ignore[arg-type]
        spec=spec,  # type: ignore[arg-type]
        deck=deck,
        parsed=parse_nec2_output(output),
        solver=SolverMetadata(name="nec2c", version="1.3.3"),
        diagnostics=(),
        raw_input=deck_text,
        raw_output=output,
        stderr=completed.stderr or "",
        started_at=datetime.now(UTC),
        finished_at=datetime.now(UTC),
    )
    return _metrics(result, runtime)


def _run_momwire(model: object, spec: object, deck_text: str) -> Metrics | None:
    python = Path(MOMWIRE_PYTHON or "")
    runner = Path(__file__).with_name("momwire_runner.py")
    started = time.perf_counter()
    completed = subprocess.run(  # noqa: S603 - fixed interpreter and script path
        [str(python), str(runner), "--basis", "bs2"],
        input=deck_text,
        capture_output=True,
        text=True,
        check=False,
    )
    runtime = time.perf_counter() - started
    if completed.returncode != 0:
        detail = completed.stderr.strip() or completed.stdout.strip()
        print(
            f"MoMWire refused the deck: {detail[:400]}",
            file=sys.stderr,
        )
        return None
    deck = write_nec2_input(model, spec)  # type: ignore[arg-type]
    result = normalize_nec2_result(
        model=model,  # type: ignore[arg-type]
        spec=spec,  # type: ignore[arg-type]
        deck=deck,
        parsed=parse_nec2_output(completed.stdout),
        solver=SolverMetadata(name="MoMWire", version="0.100.0"),
        diagnostics=(),
        raw_input=deck_text,
        raw_output=completed.stdout,
        stderr=completed.stderr or "",
        started_at=datetime.now(UTC),
        finished_at=datetime.now(UTC),
    )
    return _metrics(result, runtime)


def _passes(left: Metrics, right: Metrics) -> bool:
    return (
        abs(left.impedance.real - right.impedance.real) <= 6.0
        and abs(left.impedance.imag - right.impedance.imag) <= 6.0
        and abs(left.max_gain_dbi - right.max_gain_dbi) <= 0.3
        and abs(left.takeoff_deg - right.takeoff_deg) <= 8.0
        and (left.agt is None or right.agt is None or abs(left.agt - right.agt) <= 0.05)
    )


def _determinism_failures(left: Metrics, right: Metrics) -> list[str]:
    checks = (
        ("R", abs(left.impedance.real - right.impedance.real), 1e-6),
        ("X", abs(left.impedance.imag - right.impedance.imag), 1e-6),
        ("gain", abs(left.max_gain_dbi - right.max_gain_dbi), 1e-6),
        ("takeoff", abs(left.takeoff_deg - right.takeoff_deg), 1e-9),
    )
    failures = [
        f"{label} delta {delta:.3g} > {tolerance:.0g}"
        for label, delta, tolerance in checks
        if delta > tolerance
    ]
    if left.agt is None or right.agt is None:
        if left.agt is not right.agt:
            failures.append("AGT presence differs")
    else:
        delta = abs(left.agt - right.agt)
        if delta > 1e-9:
            failures.append(f"AGT delta {delta:.3g} > 1e-9")
    return failures


def _reference_failures(case: Case, metrics_by_engine: dict[str, Metrics]) -> list[str]:
    failures: list[str] = []
    for reference in case.references:
        for engine in reference.engines:
            metrics = metrics_by_engine[engine]
            if reference.impedance_ohm is not None:
                delta = max(
                    abs(metrics.impedance.real - reference.impedance_ohm.real),
                    abs(metrics.impedance.imag - reference.impedance_ohm.imag),
                )
                if delta > reference.impedance_tolerance_ohm:
                    failures.append(
                        f"{engine} {reference.label}: impedance delta "
                        f"{delta:.2f} ohm > {reference.impedance_tolerance_ohm:.1f} ohm"
                    )
            if reference.max_gain_dbi is not None:
                delta = abs(metrics.max_gain_dbi - reference.max_gain_dbi)
                if delta > reference.gain_tolerance_db:
                    failures.append(
                        f"{engine} {reference.label}: gain delta "
                        f"{delta:.2f} dB > {reference.gain_tolerance_db:.1f} dB"
                    )
            if reference.agt is not None:
                if metrics.agt is None:
                    failures.append(f"{engine} {reference.label}: no AGT value")
                else:
                    delta = abs(metrics.agt - reference.agt)
                    if delta > reference.agt_tolerance:
                        failures.append(
                            f"{engine} {reference.label}: AGT delta "
                            f"{delta:.4f} > {reference.agt_tolerance:.2f}"
                        )
    return failures


def _reference_summary(references: Sequence[Reference]) -> str:
    parts: list[str] = []
    for reference in references:
        values: list[str] = []
        if reference.impedance_ohm is not None:
            values.append(
                f"Z={reference.impedance_ohm.real:.2f}{reference.impedance_ohm.imag:+.2f}j"
            )
        if reference.max_gain_dbi is not None:
            values.append(f"gain={reference.max_gain_dbi:.2f} dBi")
        if reference.agt is not None:
            values.append(f"AGT={reference.agt:.4f}")
        parts.append(f"{reference.label} ({', '.join(values)})")
    return "; ".join(parts)


def _momwire_available() -> bool:
    if not MOMWIRE_PYTHON or not Path(MOMWIRE_PYTHON).is_file():
        return False
    completed = subprocess.run(  # noqa: S603 - configured interpreter
        [MOMWIRE_PYTHON, "-c", "import momwire"],
        capture_output=True,
        text=True,
        check=False,
    )
    return completed.returncode == 0


def _has_failures(rows: Sequence[dict[str, object]]) -> bool:
    return any(str(row.get("status")) in FAILURE_STATUSES for row in rows)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", nargs="*", default=[], help="limit to these case names")
    parser.add_argument(
        "--fail-on-failures",
        action="store_true",
        help="return 1 on reference, determinism, run, or unexpected cross-engine failures",
    )
    parser.add_argument(
        "--check-determinism",
        action="store_true",
        help="run every deck twice and compare the parsed metrics",
    )
    parser.add_argument("--json-output", type=Path, help="write the results as JSON")
    args = parser.parse_args(argv)
    if not _momwire_available():
        print("MoMWire skipped: set MOMWIRE_PYTHON to an environment with MoMWire.")
        return 0
    if not NEC2C or not Path(NEC2C).is_file():
        print("nec2c is required: set NEC2C.", file=sys.stderr)
        return 2

    rows: list[dict[str, object]] = []
    print("case, engine, Z ohm, max gain dBi, takeoff deg, AGT, runtime s, result")
    for case in _cases():
        if args.cases and case.name not in args.cases:
            continue
        if case.model is not None and case.spec is not None:
            model = case.model
            spec = case.spec
        else:
            model = case.parameters.to_antenna()  # type: ignore[attr-defined]
            spec = _spec(case.parameters, model)
        if case.extended_kernel:
            spec = replace(spec, extended_thin_wire_kernel=True)
        deck = write_nec2_input(model, spec)
        nec = _run_nec2c(model, spec, deck.text)
        mom = _run_momwire(model, spec, deck.text)
        determinism_failures: list[str] = []
        if args.check_determinism and nec is not None and mom is not None:
            for engine, first, second in (
                ("nec2c", nec, _run_nec2c(model, spec, deck.text)),
                ("MoMWire", mom, _run_momwire(model, spec, deck.text)),
            ):
                if second is None:
                    determinism_failures.append(f"{engine}: repeat run failed")
                else:
                    determinism_failures.extend(
                        f"{engine}: {failure}" for failure in _determinism_failures(first, second)
                    )
        if nec is None or mom is None:
            print(f"{case.name}, failed: nec2c={nec is not None} MoMWire={mom is not None}")
            rows.append(
                {
                    "case": case.name,
                    "status": "run-failed",
                    "passed": False,
                    "cross_engine_match": False,
                    "known_difference": case.known_difference,
                    "references": [],
                    "reference_summary": "",
                    "reference_failures": ["solver did not return a result"],
                    "determinism_failures": [],
                    "nec2c": None,
                    "momwire": None,
                }
            )
            continue
        reference_failures = _reference_failures(case, {"nec2c": nec, "MoMWire": mom})
        cross_engine_match = _passes(nec, mom)
        if reference_failures:
            status = "REF-FAIL"
        elif determinism_failures:
            status = "NONDET"
        elif cross_engine_match:
            status = "pass"
        elif case.known_difference:
            status = "known"
        else:
            status = "DIFF"
        passed = status == "pass"
        for engine, metrics in (("nec2c", nec), ("MoMWire", mom)):
            agt = f"{metrics.agt:.4f}" if metrics.agt is not None else "n/a"
            print(
                f"{case.name}, {engine}, {metrics.impedance.real:.2f}"
                f"{metrics.impedance.imag:+.2f}j, {metrics.max_gain_dbi:.2f}, "
                f"{metrics.takeoff_deg:.0f}, {agt}, {metrics.runtime_s:.3f}, "
                f"{status}"
            )
        for failure in reference_failures:
            print(f"{case.name}, reference failure: {failure}")
        for failure in determinism_failures:
            print(f"{case.name}, determinism failure: {failure}")
        rows.append(
            {
                "case": case.name,
                "status": status,
                "passed": passed,
                "cross_engine_match": cross_engine_match,
                "known_difference": case.known_difference,
                "references": [
                    {
                        "label": reference.label,
                        "engines": list(reference.engines),
                        "impedance": (
                            [reference.impedance_ohm.real, reference.impedance_ohm.imag]
                            if reference.impedance_ohm is not None
                            else None
                        ),
                        "max_gain_dbi": reference.max_gain_dbi,
                        "agt": reference.agt,
                    }
                    for reference in case.references
                ],
                "reference_summary": _reference_summary(case.references),
                "reference_failures": reference_failures,
                "determinism_failures": determinism_failures,
                "nec2c": nec,
                "momwire": mom,
            }
        )
    if rows:
        counts: dict[str, int] = {}
        for row in rows:
            status = str(row["status"])
            counts[status] = counts.get(status, 0) + 1
        summary = ", ".join(f"{count} {status}" for status, count in sorted(counts.items()))
        print(f"\nSummary: {summary}")
    if args.json_output is not None:
        output = []
        for row in rows:
            case_row = {
                "case": row["case"],
                "status": row["status"],
                "passed": row["passed"],
                "cross_engine_match": row["cross_engine_match"],
                "known_difference": row["known_difference"],
                "references": row["references"],
                "reference_summary": row["reference_summary"],
                "reference_failures": row["reference_failures"],
                "determinism_failures": row["determinism_failures"],
            }
            for engine in ("nec2c", "momwire"):
                metrics = row[engine]
                if metrics is None:
                    case_row[engine] = None
                    continue
                case_row[engine] = {
                    "impedance": [metrics.impedance.real, metrics.impedance.imag],
                    "max_gain_dbi": metrics.max_gain_dbi,
                    "takeoff_deg": metrics.takeoff_deg,
                    "agt": metrics.agt,
                    "runtime_s": metrics.runtime_s,
                }
            output.append(case_row)
        args.json_output.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    if args.fail_on_failures and _has_failures(rows):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
