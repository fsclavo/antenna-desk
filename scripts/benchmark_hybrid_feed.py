#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Measure the crossed-Yagi branch-line hybrid at several pattern resolutions.

This is a development benchmark, not a test. Each case runs in a separate
process, so ``ru_maxrss`` reflects that case. ``snapshot`` mode requests the
five planned pattern snapshots; ``every-frequency`` mode uses the empty
snapshot list, which keeps the legacy reconstruction pattern at every sweep
point and reproduces the pre-DP3P1 cost (the Y extraction still skips patterns
since DP3P2, so it is a lower bound of the original bug).

Example:

    uv run python scripts/benchmark_hybrid_feed.py --modes snapshot
    uv run python scripts/benchmark_hybrid_feed.py \\
        --modes snapshot every-frequency --points 100 --steps 5
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path
from typing import Final

try:
    import resource
except ImportError:  # pragma: no cover - Windows development host
    resource = None  # type: ignore[assignment]

from antennadesk.application.hybrid_feed import HybridFeedSolver
from antennadesk.application.simulation_specs import build_typed_family_simulation_spec
from antennadesk.application.use_cases.create_dipole_project import (
    CreateDipoleProject,
    CreateDipoleProjectCommand,
)
from antennadesk.application.use_cases.record_simulation_run import (
    RecordSimulationRun,
    RecordSimulationRunCommand,
)
from antennadesk.domain.antennas.dual_polarization_yagi import (
    DualPolarizationFeed,
    DualPolarizationFeedMode,
    DualPolarizationMode,
    dual_polarization_yagi_parameters,
)
from antennadesk.domain.common.ids import new_id
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationResult
from antennadesk.domain.simulation.run import SimulationRun
from antennadesk.persistence.constants import SCHEMA_VERSION
from antennadesk.persistence.container import RUN_FORMAT, ProjectContainerRepository, RunDocument
from antennadesk.persistence.errors import ProjectTooLargeError
from antennadesk.persistence.schema import (
    SimulationRunPayload,
    simulation_run_payload_from_run,
)
from antennadesk.simulation.nec2.solver import Nec2cSolver

FREQUENCY_HZ: Final = 145_000_000.0
DEFAULT_POINTS: Final = (21, 51, 100)
DEFAULT_STEPS: Final = (5.0, 2.0, 1.0)
DEFAULT_SNAPSHOTS: Final = 5
MODES: Final = ("snapshot", "every-frequency")


def _peak_rss_mb() -> float | None:
    if resource is None:
        return None
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    divisor = 1024.0 * 1024.0 if sys.platform == "darwin" else 1024.0
    return value / divisor


def _parameters():
    return dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
        feed=DualPolarizationFeed(
            mode=DualPolarizationFeedMode.BRANCH_LINE_HYBRID,
            feed_line_lengths_m=(0.2, 0.2),
        ),
    )


def _spec(
    parameters,
    *,
    step_deg: float,
    points: int,
    mode: str,
    snapshots: int,
):
    spec = build_typed_family_simulation_spec(parameters, pattern_step_deg=step_deg)
    plan = FrequencyPlan.sweep(FREQUENCY_HZ * 0.95, FREQUENCY_HZ * 1.05, points)
    pattern_frequencies = (
        plan.snapshot_frequencies(snapshots, preferred_frequency_hz=FREQUENCY_HZ)
        if mode == "snapshot"
        else ()
    )
    return replace(
        spec,
        frequency_plan=plan,
        pattern_frequencies_hz=pattern_frequencies,
    )


def _run_case(
    *,
    nec2c: Path,
    step_deg: float,
    points: int,
    mode: str,
    snapshots: int,
) -> dict[str, object]:
    parameters = _parameters()
    spec = _spec(
        parameters,
        step_deg=step_deg,
        points=points,
        mode=mode,
        snapshots=snapshots,
    )
    base = Nec2cSolver(nec2c)
    started = time.perf_counter()
    result = HybridFeedSolver(base).run(parameters.to_antenna(), spec)
    elapsed = time.perf_counter() - started
    if result.status.value != "completed":
        raise RuntimeError(
            "hybrid benchmark run failed: "
            + "; ".join(diagnostic.message for diagnostic in result.diagnostics)
        )
    return _measure(
        result,
        parameters=parameters,
        step_deg=step_deg,
        points=points,
        mode=mode,
        snapshots=snapshots,
        elapsed_s=elapsed,
    )


def _measure(
    result: SimulationResult,
    *,
    parameters,
    step_deg: float,
    points: int,
    mode: str,
    snapshots: int,
    elapsed_s: float,
) -> dict[str, object]:
    pattern_frequencies = tuple(point for point in result.frequencies if point.far_field)
    event_time = datetime(2026, 12, 2, tzinfo=UTC)
    project = CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="Hybrid feed benchmark",
            variant_name="LHCP",
            parameters=parameters,
            description="Synthetic project for the hybrid feed benchmark.",
        ),
        now=event_time,
    )
    design_id = project.designs[0].id
    run = SimulationRun(
        id=new_id(),
        design_id=design_id,
        created_at=event_time,
        result=result,
    )
    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=project,
            design_id=design_id,
            result=result,
            created_at=event_time,
        )
    )
    repository = ProjectContainerRepository()
    container_bytes: int | None = None
    expanded_bytes: int | None = None
    container_error: str | None = None
    try:
        prepared = repository.prepare_payload(project)
    except ProjectTooLargeError as exc:
        prepared = None
        container_error = str(exc)
    if prepared is not None:
        try:
            with tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "hybrid-benchmark.antennadesk"
                repository.write_payload(path, prepared)
                container_bytes = path.stat().st_size
            expanded_bytes = prepared.expanded_bytes
        finally:
            prepared.close()
    return {
        "mode": mode,
        "step_deg": step_deg,
        "points": points,
        "snapshots": snapshots,
        "pattern_count": len(pattern_frequencies),
        "pattern_points": sum(len(point.far_field) for point in pattern_frequencies),
        "frequency_count": len(result.frequencies),
        "elapsed_s": elapsed_s,
        "peak_rss_mb": _peak_rss_mb(),
        "run_json_bytes": _run_json_bytes(run),
        "container_bytes": container_bytes,
        "container_error": container_error,
        "expanded_bytes": expanded_bytes,
        "raw_text_bytes": len(result.raw_input) + len(result.raw_output),
        "status": result.status.value,
    }


def _run_json_bytes(run: SimulationRun) -> int:
    payload = simulation_run_payload_from_run(run)
    data = payload.model_dump(mode="json")
    result_data = data["result"]
    result_data.pop("raw_input", "")
    result_data.pop("raw_output", "")
    document = RunDocument(
        format=RUN_FORMAT,
        schema_version=SCHEMA_VERSION,
        run=SimulationRunPayload.model_validate(data),
    )
    text = json.dumps(
        document.model_dump(mode="json"),
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    )
    # The container writer appends one newline to every JSON entry.
    return len(text.encode("utf-8")) + 1


def _run_in_subprocess(*, nec2c: Path, **case: object) -> dict[str, object]:
    command = [
        sys.executable,
        str(Path(__file__).resolve()),
        "--case",
        "--nec2c",
        str(nec2c),
        "--step-deg",
        str(case["step_deg"]),
        "--points",
        str(case["points"]),
        "--mode",
        str(case["mode"]),
        "--snapshots",
        str(case["snapshots"]),
    ]
    completed = subprocess.run(  # noqa: S603 - fixed interpreter and script path
        command,
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(completed.stdout)


def _print_row(row: dict[str, object]) -> None:
    peak = row["peak_rss_mb"]
    peak_text = f"{peak:.0f}" if isinstance(peak, float) else "n/a"
    container = row["container_bytes"]
    container_text = (
        f"{container / (1024 * 1024):>10.2f}" if isinstance(container, int) else "over-limit"
    )
    note = "entry-over-limit" if row["container_error"] is not None else ""
    print(
        f"{row['mode']:<15} {row['step_deg']:>4g}° {row['points']:>4} "
        f"{row['snapshots']:>4} {row['elapsed_s']:>8.2f} {peak_text:>8} "
        f"{row['pattern_count']:>5} {row['pattern_points']:>9} "
        f"{row['run_json_bytes'] / (1024 * 1024):>10.1f} "
        f"{container_text:>10} "
        f"{row['raw_text_bytes'] / (1024 * 1024):>8.1f} {row['status']} {note}"
    )


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--nec2c",
        type=Path,
        default=Path(os.environ.get("NEC2C", "spikes/phase0/build/nec2c")),
    )
    parser.add_argument("--steps", nargs="+", type=float, default=list(DEFAULT_STEPS))
    parser.add_argument("--points", nargs="+", type=int, default=list(DEFAULT_POINTS))
    parser.add_argument("--modes", nargs="+", choices=MODES, default=["snapshot"])
    parser.add_argument("--snapshots", type=int, default=DEFAULT_SNAPSHOTS)
    parser.add_argument("--json-output", type=Path, default=None)
    parser.add_argument("--case", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--step-deg", type=float, default=5.0, help=argparse.SUPPRESS)
    parser.add_argument("--mode", choices=MODES, default="snapshot", help=argparse.SUPPRESS)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    if not args.nec2c.is_file():
        print(f"nec2c not found: {args.nec2c}", file=sys.stderr)
        return 2
    if args.case:
        row = _run_case(
            nec2c=args.nec2c,
            step_deg=args.step_deg,
            points=args.points[0],
            mode=args.mode,
            snapshots=args.snapshots,
        )
        print(json.dumps(row, sort_keys=True))
        return 0
    print(
        f"{'mode':<15} {'step':>5} {'pts':>4} {'snap':>4} {'seconds':>8} "
        f"{'RSS MiB':>8} {'pats':>5} {'points':>9} {'run MiB':>10} "
        f"{'cont MiB':>10} {'raw MiB':>8} status"
    )
    rows: list[dict[str, object]] = []
    for mode in args.modes:
        for step_deg in args.steps:
            for points in args.points:
                row = _run_in_subprocess(
                    nec2c=args.nec2c,
                    step_deg=step_deg,
                    points=points,
                    mode=mode,
                    snapshots=args.snapshots,
                )
                rows.append(row)
                _print_row(row)
    if args.json_output is not None:
        args.json_output.write_text(json.dumps(rows, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
