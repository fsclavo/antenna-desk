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
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters
from antennadesk.domain.antennas.log_periodic import cebik_10m_log_periodic_parameters
from antennadesk.domain.antennas.loop import LoopParameters
from antennadesk.domain.antennas.moxon import moxon_20m_wire
from antennadesk.domain.antennas.stacked_yagi import (
    StackedYagiFeed,
    StackedYagiFeedMode,
    stacked_yagi_parameters,
)
from antennadesk.domain.antennas.trap_dipole import TrapDipoleParameters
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


@dataclass(frozen=True, slots=True)
class Case:
    name: str
    parameters: object
    published_gain_dbi: float | None = None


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
        Case(
            "dipole-20m",
            DipoleParameters(
                frequency_hz=14_100_000.0,
                total_length_m=10.1,
                height_m=10.0,
                ground=FREE_SPACE,
            ),
        ),
        Case(
            "folded-dipole-20m",
            FoldedDipoleParameters(
                frequency_hz=14_100_000.0,
                total_length_m=10.1,
                height_m=10.0,
                spacing_m=0.1,
                ground=FREE_SPACE,
            ),
        ),
        Case("yagi-nbs-50mhz", nbs_five_element(frequency_hz=50_100_000.0, height_m=10.0), 11.35),
        Case("moxon-20m", moxon_20m_wire(), 5.8),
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
            TrapDipoleParameters(
                frequency_hz=7_100_000.0,
                high_band_frequency_hz=14_100_000.0,
                inner_length_m=10.0,
                outer_length_m=5.0,
                trap_frequency_hz=14_100_000.0,
                trap_inductance_h=10e-6,
                ground=FREE_SPACE,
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
        Case("stacked-yagi-ideal", stacked),
        Case("stacked-yagi-network", network),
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


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", nargs="*", default=[])
    parser.add_argument("--json-output", type=Path)
    args = parser.parse_args(argv)
    if not MOMWIRE_PYTHON or not Path(MOMWIRE_PYTHON).is_file():
        print("MoMWire skipped: set MOMWIRE_PYTHON to the isolated environment python.")
        return 0
    if not NEC2C or not Path(NEC2C).is_file():
        print("nec2c is required: set NEC2C.", file=sys.stderr)
        return 2

    rows: list[dict[str, object]] = []
    print("case, engine, Z ohm, max gain dBi, takeoff deg, AGT, runtime s, result")
    for case in _cases():
        if args.cases and case.name not in args.cases:
            continue
        model = case.parameters.to_antenna()  # type: ignore[attr-defined]
        spec = _spec(case.parameters, model)
        deck = write_nec2_input(model, spec)
        nec = _run_nec2c(model, spec, deck.text)
        mom = _run_momwire(model, spec, deck.text)
        if nec is None or mom is None:
            print(f"{case.name}, failed: nec2c={nec is not None} MoMWire={mom is not None}")
            continue
        reference_ok = case.published_gain_dbi is None or all(
            abs(metrics.max_gain_dbi - case.published_gain_dbi) <= 0.8 for metrics in (nec, mom)
        )
        passed = _passes(nec, mom) and reference_ok
        reference = (
            f"published={case.published_gain_dbi:.1f}"
            if case.published_gain_dbi is not None
            else ""
        )
        for engine, metrics in (("nec2c", nec), ("MoMWire", mom)):
            agt = f"{metrics.agt:.4f}" if metrics.agt is not None else "n/a"
            print(
                f"{case.name}, {engine}, {metrics.impedance.real:.2f}"
                f"{metrics.impedance.imag:+.2f}j, {metrics.max_gain_dbi:.2f}, "
                f"{metrics.takeoff_deg:.0f}, {agt}, {metrics.runtime_s:.3f}, "
                f"{'pass' if passed else 'DIFF'}"
            )
        rows.append(
            {
                "case": case.name,
                "published_gain_dbi": case.published_gain_dbi,
                "passed": passed,
                "reference": reference,
                "nec2c": nec,
                "momwire": mom,
            }
        )
    if args.json_output is not None:
        output = []
        for row in rows:
            case_row = {
                "case": row["case"],
                "published_gain_dbi": row["published_gain_dbi"],
                "passed": row["passed"],
                "reference": row["reference"],
            }
            for engine in ("nec2c", "momwire"):
                metrics = row[engine]
                case_row[engine] = {
                    "impedance": [metrics.impedance.real, metrics.impedance.imag],
                    "max_gain_dbi": metrics.max_gain_dbi,
                    "takeoff_deg": metrics.takeoff_deg,
                    "agt": metrics.agt,
                    "runtime_s": metrics.runtime_s,
                }
            output.append(case_row)
        args.json_output.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
