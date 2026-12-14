# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Solver test gate: unset skips, invalid paths fail, require flag is strict."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from support.solver_gate import (
    REQUIRE_SOLVER_ENV,
    SOLVER_SKIP_REASON,
    require_solver_enabled,
    skip_reason,
    validate_solver_environment,
)

ROOT = Path(__file__).resolve().parents[2]
DISABLE_LOCAL_SOLVER_ENV = "ANTENNADESK_TEST_DISABLE_LOCAL_SOLVER"


def _run_pytest(
    args: list[str],
    overrides: dict[str, str],
    *,
    drop: tuple[str, ...] = (),
) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    for key in (
        "NEC2C",
        REQUIRE_SOLVER_ENV,
        DISABLE_LOCAL_SOLVER_ENV,
        *drop,
    ):
        env.pop(key, None)
    env.update(overrides)
    return subprocess.run(  # noqa: S603 - fixed test interpreter, no shell
        [sys.executable, "-m", "pytest", *args],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )


def _dummy_solver(tmp_path: Path) -> Path:
    path = tmp_path / "nec2c"
    path.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    return path


def test_unset_nec2c_skips_only_outside_require_gate() -> None:
    env = {}
    assert validate_solver_environment(env, is_file=lambda path: False) is None
    assert require_solver_enabled(env) is False
    assert skip_reason(env) == SOLVER_SKIP_REASON
    required = {REQUIRE_SOLVER_ENV: "1"}
    assert require_solver_enabled(required) is True
    assert skip_reason(required) is None
    assert "requires NEC2C" in (validate_solver_environment(required) or "")


def test_defined_but_invalid_nec2c_is_an_error_not_a_skip(tmp_path: Path) -> None:
    missing = tmp_path / "missing-nec2c"
    env = {"NEC2C": str(missing)}
    error = validate_solver_environment(env)
    assert error is not None
    assert "missing or non-file" in error
    assert str(missing) in error
    assert skip_reason(env) is None

    valid = _dummy_solver(tmp_path)
    assert validate_solver_environment({"NEC2C": str(valid)}) is None
    assert skip_reason({"NEC2C": str(valid)}) is None


def test_invalid_nec2c_fails_the_pytest_session(tmp_path: Path) -> None:
    result = _run_pytest(
        ["--collect-only", "-q", "tests/unit/domain/design/test_formulas.py"],
        {"NEC2C": str(tmp_path / "missing-nec2c")},
    )
    output = result.stdout + result.stderr
    assert result.returncode != 0
    assert "solver gate" in output
    assert "missing or non-file" in output


def test_require_solver_fails_when_nec2c_is_unset() -> None:
    result = _run_pytest(
        ["--collect-only", "-q", "tests/unit/domain/design/test_formulas.py"],
        {REQUIRE_SOLVER_ENV: "1", DISABLE_LOCAL_SOLVER_ENV: "1"},
    )
    output = result.stdout + result.stderr
    assert result.returncode != 0
    assert REQUIRE_SOLVER_ENV in output
    assert "requires NEC2C" in output


def test_unset_nec2c_skips_solver_test_with_visible_reason() -> None:
    result = _run_pytest(
        ["tests/integration/simulation/test_nec2c_reference.py::test_perfect_ground", "-q"],
        {DISABLE_LOCAL_SOLVER_ENV: "1"},
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "1 skipped" in result.stdout
    assert SOLVER_SKIP_REASON in result.stdout


def test_require_solver_fails_when_solver_tests_are_deselected(tmp_path: Path) -> None:
    result = _run_pytest(
        ["--collect-only", "-q", "-m", "not solver", "tests/integration/simulation"],
        {
            "NEC2C": str(_dummy_solver(tmp_path)),
            REQUIRE_SOLVER_ENV: "1",
        },
    )
    output = result.stdout + result.stderr
    assert result.returncode != 0
    assert "solver-marked test(s) were deselected" in output


def test_require_solver_fails_when_a_solver_test_is_skipped(tmp_path: Path) -> None:
    probe = ROOT / "tests" / "unit" / f"test_zz_solver_skip_probe_{os.getpid()}.py"
    probe.write_text(
        "\n".join(
            [
                "import pytest",
                "",
                "pytestmark = pytest.mark.solver",
                "",
                "def test_skipped_solver_probe() -> None:",
                '    pytest.skip("synthetic solver skip")',
                "",
            ]
        ),
        encoding="utf-8",
    )
    try:
        result = _run_pytest(
            [str(probe), "-q"],
            {
                "NEC2C": str(_dummy_solver(tmp_path)),
                REQUIRE_SOLVER_ENV: "1",
            },
        )
    finally:
        probe.unlink(missing_ok=True)
    output = result.stdout + result.stderr
    assert result.returncode != 0
    assert "forbids skipping solver-marked test" in output
