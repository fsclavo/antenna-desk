# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Development scripts must import with the current package layout."""

from __future__ import annotations

import importlib.util
import runpy
import sys
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = sorted((ROOT / "scripts").glob("*.py"))


def test_development_scripts_import_without_stale_module_paths() -> None:
    assert SCRIPTS

    for path in SCRIPTS:
        # Use a non-main run name so the CLI entry point is not executed.
        runpy.run_path(str(path), run_name=f"antennadesk_script_{path.stem}")


def _load_benchmark_module() -> ModuleType:
    path = ROOT / "scripts" / "benchmark_solver_engines.py"
    spec = importlib.util.spec_from_file_location("benchmark_solver_engines_probe", path)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_cross_engine_cases_keep_the_published_references() -> None:
    module = _load_benchmark_module()
    cases = {case.name: case for case in module._cases()}  # type: ignore[attr-defined]

    assert cases["yagi-nbs-50mhz"].references
    assert cases["moxon-20m"].references
    assert cases["cebik-gamma-28mhz"].references


def test_cross_engine_reference_check_flags_a_gain_miss() -> None:
    module = _load_benchmark_module()
    reference = module.Reference(  # type: ignore[attr-defined]
        "test reference",
        engines=("nec2c",),
        max_gain_dbi=10.0,
    )
    case = module.Case("test", references=(reference,))  # type: ignore[attr-defined]
    metrics = module.Metrics(  # type: ignore[attr-defined]
        impedance=50.0 + 0.0j,
        max_gain_dbi=11.0,
        takeoff_deg=0.0,
        agt=1.0,
        runtime_s=0.0,
        status="ok",
    )

    failures = module._reference_failures(  # type: ignore[attr-defined]
        case,
        {"nec2c": metrics},
    )

    assert failures
    assert "gain delta" in failures[0]


def test_cross_engine_failure_filter_allows_known_differences() -> None:
    module = _load_benchmark_module()

    assert not module._has_failures(  # type: ignore[attr-defined]
        [{"status": "pass"}, {"status": "known"}]
    )
    assert module._has_failures([{"status": "REF-FAIL"}])  # type: ignore[attr-defined]
    assert module._has_failures([{"status": "DIFF"}])  # type: ignore[attr-defined]
