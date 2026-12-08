#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Report-only parallel optimization benchmark (PW5).

Runs the same seeded family optimization with one or more solver workers and
records wall time, evaluation count, and the effective worker count. This is a
development tool, not a numerical reference; it makes no accuracy claim.

Examples:
    uv run --extra solvers python scripts/benchmark_parallel_optimization.py \
        --engine momwire --workers 1,2,4
    NEC2C=spikes/phase0/build/nec2c uv run python \
        scripts/benchmark_parallel_optimization.py --engine nec2c --workers 1,4
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from pathlib import Path

from antennadesk.application.parallelism import MAX_PARALLEL_RUNS
from antennadesk.application.use_cases.optimize_antenna import (
    OptimizeAntenna,
    OptimizeAntennaCommand,
)
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.optimization.descriptor import FamilyOptimizationObjective
from antennadesk.domain.optimization.engine import BudgetProfile, budget_for
from antennadesk.domain.optimization.registry import optimizer_availability
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.momwire.solver import MoMWireSolver
from antennadesk.simulation.nec2.solver import Nec2cSolver
from antennadesk.ui.solver_locator import find_momwire, find_nec2c


@dataclass(frozen=True, slots=True)
class BenchmarkRow:
    engine: str
    workers: int
    seconds: float
    evaluations: int
    status: str
    best_score: float | None


def _workers(value: str) -> tuple[int, ...]:
    try:
        counts = tuple(int(item.strip()) for item in value.split(",") if item.strip())
    except ValueError as exc:
        raise argparse.ArgumentTypeError("workers must be comma-separated integers") from exc
    if not counts or any(not 1 <= count <= MAX_PARALLEL_RUNS for count in counts):
        raise argparse.ArgumentTypeError(f"workers must be between 1 and {MAX_PARALLEL_RUNS}")
    return counts


def _solver(engine: str, executable: Path):
    if engine == "momwire":
        return MoMWireSolver(
            executable,
            max_parallel_workers=MAX_PARALLEL_RUNS,
            initial_parallel_workers=1,
        )
    return Nec2cSolver(executable)


def _run(engine: str, executable: Path, workers: int, seed: int, budget: str) -> BenchmarkRow:
    solver = _solver(engine, executable)
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=18.0,
        height_m=8.0,
    )
    availability = optimizer_availability(parameters)
    if availability.descriptor is None:
        raise RuntimeError("the representative dipole optimizer is unavailable")
    descriptor = availability.descriptor
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.sweep(6.7e6, 7.5e6, 11),
        far_field=FarFieldRequest(enabled=False),
    )
    started = time.perf_counter()
    try:
        result = OptimizeAntenna(solver).execute(
            OptimizeAntennaCommand(
                descriptor=descriptor,
                base_spec=spec,
                objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
                budget=budget_for(BudgetProfile(budget), len(descriptor.variables)),
                seed=seed,
                parallel_workers=workers,
            )
        )
    finally:
        close = getattr(solver, "close", None)
        if callable(close):
            close()
    return BenchmarkRow(
        engine=engine,
        workers=workers,
        seconds=round(time.perf_counter() - started, 3),
        evaluations=len(result.evaluations),
        status=result.status.value,
        best_score=result.best_score,
    )


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", choices=("nec2c", "momwire"), default="momwire")
    parser.add_argument("--workers", type=_workers, default=(1, 2, 4))
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument(
        "--budget",
        choices=tuple(profile.value for profile in BudgetProfile),
        default=BudgetProfile.FAST.value,
    )
    parser.add_argument("--json", action="store_true", help="emit a JSON array")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    executable = find_momwire() if args.engine == "momwire" else find_nec2c()
    if executable is None:
        print(f"{args.engine} executable not found", file=sys.stderr)
        return 1
    rows = [
        _run(args.engine, executable, workers, args.seed, args.budget) for workers in args.workers
    ]
    if args.json:
        print(json.dumps([asdict(row) for row in rows], indent=2))
    else:
        for row in rows:
            print(
                f"{row.engine}: workers={row.workers} "
                f"seconds={row.seconds:.3f} evaluations={row.evaluations} "
                f"status={row.status} best_score={row.best_score}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
