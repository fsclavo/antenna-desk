# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Shared solver-test gate helpers.

Solver tests are marked with ``pytest.mark.solver`` (the
``requires_solver`` alias is kept for per-test decorators). A genuinely
unset ``NEC2C`` skips them outside ``ANTENNADESK_REQUIRE_SOLVER=1``; a
defined-but-invalid path is a configuration failure, and the require flag
turns skipped or deselected solver tests into a failed gate.
"""

from __future__ import annotations

import os
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Final

import pytest

REQUIRE_SOLVER_ENV: Final = "ANTENNADESK_REQUIRE_SOLVER"
SOLVER_SKIP_REASON: Final = (
    "NEC2C is not set; point it at a real nec2c executable to run solver tests"
)

# Kept as an alias for per-test decorators; conftest owns the skip condition.
requires_solver = pytest.mark.solver


def _environ(environ: Mapping[str, str] | None) -> Mapping[str, str]:
    return os.environ if environ is None else environ


def solver_value(environ: Mapping[str, str] | None = None) -> str | None:
    value = _environ(environ).get("NEC2C", "").strip()
    return value or None


def require_solver_enabled(environ: Mapping[str, str] | None = None) -> bool:
    value = _environ(environ).get(REQUIRE_SOLVER_ENV, "").strip().lower()
    return value in {"1", "true", "yes", "on"}


def validate_solver_environment(
    environ: Mapping[str, str] | None = None,
    *,
    is_file: Callable[[Path], bool] = Path.is_file,
) -> str | None:
    """Return a configuration error, or ``None`` when the environment is usable."""

    value = solver_value(environ)
    if value is None:
        if require_solver_enabled(environ):
            return f"{REQUIRE_SOLVER_ENV}=1 requires NEC2C to point to a real nec2c executable"
        return None
    path = Path(value)
    if not is_file(path):
        return f"NEC2C points to a missing or non-file path: {path}"
    return None


def skip_reason(environ: Mapping[str, str] | None = None) -> str | None:
    """Return the skip reason only when NEC2C is unset and the gate is off."""

    if solver_value(environ) is None and not require_solver_enabled(environ):
        return SOLVER_SKIP_REASON
    return None


def solver_path(environ: Mapping[str, str] | None = None) -> Path | None:
    value = solver_value(environ)
    return Path(value) if value is not None else None
