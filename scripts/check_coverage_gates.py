#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Enforce the combined line+branch coverage floors with two-decimal precision.

Run after a branch-coverage test run (``--cov-branch``); the same thresholds
are used by CI and the local gate documented in ``docs/QUALITY_GATES.md``.
"""

from __future__ import annotations

import subprocess
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Final

ROOT: Final = Path(__file__).resolve().parents[1]
COVERAGE_REPORT_ARGS: Final = ("--format=total", "--precision=2")


@dataclass(frozen=True, slots=True)
class CoverageFloor:
    label: str
    include: str | None
    minimum: float


FLOORS: Final[tuple[CoverageFloor, ...]] = (
    CoverageFloor("total", None, 88.5),
    CoverageFloor("domain", "src/antennadesk/domain/*", 90.5),
    CoverageFloor("simulation", "src/antennadesk/simulation/*", 89.6),
    CoverageFloor("persistence", "src/antennadesk/persistence/*", 94.5),
    CoverageFloor("application", "src/antennadesk/application/*", 90.6),
    CoverageFloor("importers", "src/antennadesk/importers/*", 91.6),
    CoverageFloor("reporting", "src/antennadesk/reporting/*", 93.9),
    CoverageFloor("ui", "src/antennadesk/ui/*", 86.7),
    CoverageFloor("critical main_window.py", "src/antennadesk/ui/main_window.py", 76.2),
    CoverageFloor("critical container.py", "src/antennadesk/persistence/container.py", 90.8),
    CoverageFloor(
        "critical domain/design/comparison.py",
        "src/antennadesk/domain/design/comparison.py",
        96.2,
    ),
    CoverageFloor(
        "critical domain/antennas/dimensions.py",
        "src/antennadesk/domain/antennas/dimensions.py",
        99.0,
    ),
    CoverageFloor(
        "critical domain/antennas/feed_connection.py",
        "src/antennadesk/domain/antennas/feed_connection.py",
        99.0,
    ),
    CoverageFloor(
        "critical domain/design/evidence_claims.py",
        "src/antennadesk/domain/design/evidence_claims.py",
        99.0,
    ),
    CoverageFloor(
        "critical reporting/html_report.py",
        "src/antennadesk/reporting/html_report.py",
        99.0,
    ),
    CoverageFloor(
        "critical ui/geometry/dxf_export.py",
        "src/antennadesk/ui/geometry/dxf_export.py",
        99.0,
    ),
    CoverageFloor(
        "critical domain/antennas/inverted_l.py",
        "src/antennadesk/domain/antennas/inverted_l.py",
        91.0,
    ),
    CoverageFloor(
        "critical domain/antennas/two_port.py",
        "src/antennadesk/domain/antennas/two_port.py",
        92.1,
    ),
    CoverageFloor(
        "critical domain/optimization/constraints.py",
        "src/antennadesk/domain/optimization/constraints.py",
        99.0,
    ),
    CoverageFloor(
        "critical domain/simulation/run.py",
        "src/antennadesk/domain/simulation/run.py",
        99.0,
    ),
    CoverageFloor(
        "critical domain/design/yagi_reference.py",
        "src/antennadesk/domain/design/yagi_reference.py",
        99.0,
    ),
    CoverageFloor(
        "critical reporting/localization.py",
        "src/antennadesk/reporting/localization.py",
        99.0,
    ),
    CoverageFloor(
        "critical ui/dialogs/ocfd_dialog.py",
        "src/antennadesk/ui/dialogs/ocfd_dialog.py",
        99.0,
    ),
    CoverageFloor(
        "critical ui/recent_actions.py",
        "src/antennadesk/ui/recent_actions.py",
        99.0,
    ),
    CoverageFloor(
        "critical domain/optimization/descriptor.py",
        "src/antennadesk/domain/optimization/descriptor.py",
        99.0,
    ),
    CoverageFloor(
        "critical domain/optimization/multi_variable.py",
        "src/antennadesk/domain/optimization/multi_variable.py",
        97.8,
    ),
    CoverageFloor(
        "critical application/feed_network_y.py",
        "src/antennadesk/application/feed_network_y.py",
        94.3,
    ),
    CoverageFloor(
        "critical application/use_cases/optimize_dipole_length.py",
        "src/antennadesk/application/use_cases/optimize_dipole_length.py",
        99.0,
    ),
    CoverageFloor(
        "critical domain/optimization/length.py",
        "src/antennadesk/domain/optimization/length.py",
        96.9,
    ),
    CoverageFloor(
        "critical domain/antennas/feed.py",
        "src/antennadesk/domain/antennas/feed.py",
        99.0,
    ),
    CoverageFloor(
        "critical domain/antennas/feed_network.py",
        "src/antennadesk/domain/antennas/feed_network.py",
        98.8,
    ),
    CoverageFloor(
        "critical domain/design/sweep.py",
        "src/antennadesk/domain/design/sweep.py",
        97.7,
    ),
    CoverageFloor(
        "critical domain/design/tuner.py",
        "src/antennadesk/domain/design/tuner.py",
        99.0,
    ),
    CoverageFloor(
        "critical domain/simulation/band_result.py",
        "src/antennadesk/domain/simulation/band_result.py",
        99.0,
    ),
    CoverageFloor(
        "critical domain/simulation/budget.py",
        "src/antennadesk/domain/simulation/budget.py",
        99.0,
    ),
    CoverageFloor(
        "critical reporting/terminated_loop_reporting.py",
        "src/antennadesk/reporting/terminated_loop_reporting.py",
        99.0,
    ),
    CoverageFloor(
        "critical ui/construction_package.py",
        "src/antennadesk/ui/construction_package.py",
        99.0,
    ),
    CoverageFloor("critical ui/app.py", "src/antennadesk/ui/app.py", 99.0),
    CoverageFloor("critical ui/exporters.py", "src/antennadesk/ui/exporters.py", 99.0),
    CoverageFloor(
        "critical ui/dialogs/construction_dialog.py",
        "src/antennadesk/ui/dialogs/construction_dialog.py",
        99.0,
    ),
    CoverageFloor(
        "critical ui/dialogs/flower_pot_dialog.py",
        "src/antennadesk/ui/dialogs/flower_pot_dialog.py",
        99.0,
    ),
    CoverageFloor(
        "critical ui/dialogs/endfed_dialog.py",
        "src/antennadesk/ui/dialogs/endfed_dialog.py",
        99.0,
    ),
    CoverageFloor(
        "critical workers/comparison_worker.py",
        "src/antennadesk/ui/workers/comparison_worker.py",
        99.0,
    ),
    CoverageFloor(
        "critical workers/convergence_worker.py",
        "src/antennadesk/ui/workers/convergence_worker.py",
        99.0,
    ),
    CoverageFloor(
        "critical workers/element_optimization_worker.py",
        "src/antennadesk/ui/workers/element_optimization_worker.py",
        95.8,
    ),
    CoverageFloor(
        "critical workers/family_optimization_worker.py",
        "src/antennadesk/ui/workers/family_optimization_worker.py",
        95.8,
    ),
    CoverageFloor(
        "critical workers/optimization_worker.py",
        "src/antennadesk/ui/workers/optimization_worker.py",
        95.8,
    ),
    CoverageFloor(
        "critical workers/parameter_sweep_worker.py",
        "src/antennadesk/ui/workers/parameter_sweep_worker.py",
        95.8,
    ),
    CoverageFloor(
        "critical workers/pattern_load_worker.py",
        "src/antennadesk/ui/workers/pattern_load_worker.py",
        99.0,
    ),
    CoverageFloor(
        "critical workers/project_bundle_worker.py",
        "src/antennadesk/ui/workers/project_bundle_worker.py",
        99.0,
    ),
    CoverageFloor(
        "critical workers/project_read_worker.py",
        "src/antennadesk/ui/workers/project_read_worker.py",
        99.0,
    ),
    CoverageFloor(
        "critical workers/project_write_worker.py",
        "src/antennadesk/ui/workers/project_write_worker.py",
        99.0,
    ),
    CoverageFloor(
        "critical workers/recovery_write_worker.py",
        "src/antennadesk/ui/workers/recovery_write_worker.py",
        71.7,
    ),
    CoverageFloor(
        "critical workers/robustness_worker.py",
        "src/antennadesk/ui/workers/robustness_worker.py",
        95.8,
    ),
    CoverageFloor(
        "critical workers/save_project_worker.py",
        "src/antennadesk/ui/workers/save_project_worker.py",
        91.3,
    ),
    CoverageFloor(
        "critical workers/synthesis_worker.py",
        "src/antennadesk/ui/workers/synthesis_worker.py",
        95.8,
    ),
    CoverageFloor(
        "critical workers/task_runner.py",
        "src/antennadesk/ui/workers/task_runner.py",
        89.3,
    ),
    CoverageFloor(
        "critical workers/tuning_worker.py",
        "src/antennadesk/ui/workers/tuning_worker.py",
        95.8,
    ),
    CoverageFloor(
        "critical workers/band_analysis_worker.py",
        "src/antennadesk/ui/workers/band_analysis_worker.py",
        99.0,
    ),
    CoverageFloor(
        "critical workers/endfed_convergence_worker.py",
        "src/antennadesk/ui/workers/endfed_convergence_worker.py",
        99.0,
    ),
    CoverageFloor(
        "critical workers/open_project_worker.py",
        "src/antennadesk/ui/workers/open_project_worker.py",
        99.0,
    ),
    CoverageFloor(
        "critical workers/simulation_worker.py",
        "src/antennadesk/ui/workers/simulation_worker.py",
        99.0,
    ),
    CoverageFloor(
        "critical workers/__init__.py",
        "src/antennadesk/ui/workers/__init__.py",
        99.0,
    ),
)


def _has_branch_data() -> bool:
    try:
        import coverage
    except ImportError:  # pragma: no cover - dev environment always has coverage
        return False
    data = coverage.CoverageData()
    try:
        data.read()
    except Exception:
        return False
    return bool(data.has_arcs())


def _report_command(include: str | None, minimum: float) -> list[str]:
    command = [
        sys.executable,
        "-m",
        "coverage",
        "report",
        *COVERAGE_REPORT_ARGS,
    ]
    if include is not None:
        command.append(f"--include={include}")
    command.append(f"--fail-under={minimum:.2f}")
    return command


def main(argv: Sequence[str] | None = None) -> int:
    del argv
    if not _has_branch_data():
        print(
            "coverage data has no branch arcs; run pytest with --cov-branch first",
            file=sys.stderr,
        )
        return 2
    failures: list[str] = []
    for floor in FLOORS:
        completed = subprocess.run(  # noqa: S603 - fixed interpreter and coverage CLI
            _report_command(floor.include, floor.minimum),
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        value = completed.stdout.strip().splitlines()[0] if completed.stdout.strip() else "?"
        status = "ok" if completed.returncode == 0 else "FAIL"
        if completed.returncode != 0:
            failures.append(f"{floor.label}: {value} < {floor.minimum:.2f}")
        print(f"{status:4} {floor.label}: {value} (floor {floor.minimum:.2f})")
        if completed.returncode not in (0, 2):
            print(completed.stderr.strip(), file=sys.stderr)
    if failures:
        print("coverage gate failures:", file=sys.stderr)
        for failure in failures:
            print(f"  {failure}", file=sys.stderr)
        return 1
    print(f"all {len(FLOORS)} coverage floors passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
