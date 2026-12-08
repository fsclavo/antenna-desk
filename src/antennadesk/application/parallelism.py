# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Resolve a requested solver-run budget against the active adapter.

A worker count is the number of independent solver runs that may overlap,
not a CPU or OpenMP-thread count. The adapter reports its ceiling through
``SolverCapabilities.max_parallel_runs``; a resident-pool adapter may also be
configured for the run through ``ConfigurableParallelism``.
"""

from __future__ import annotations

import contextlib

from .ports.antenna_solver import AntennaSolver, ConfigurableParallelism

MAX_PARALLEL_RUNS = 8


def resolve_parallel_workers(solver: AntennaSolver, requested: int) -> int:
    """Return the effective run count for ``requested``.

    Clamp to the adapter capability and, when the adapter exposes the optional
    control, size its pool. ``requested`` must already be in the public 1-8
    range; the caller's command validation owns that error.
    """

    if not 1 <= requested <= MAX_PARALLEL_RUNS:
        raise ValueError("requested parallel workers must be between 1 and 8")

    capability = getattr(solver, "capabilities", None)
    max_runs = MAX_PARALLEL_RUNS
    if callable(capability):
        max_runs = min(MAX_PARALLEL_RUNS, capability().max_parallel_runs)

    effective = min(requested, max_runs)
    configure = getattr(solver, "set_parallel_workers", None)
    if isinstance(solver, ConfigurableParallelism) and callable(configure):
        effective = configure(effective)
        if not 1 <= effective <= MAX_PARALLEL_RUNS:
            raise ValueError("adapter returned an invalid parallel worker count")
    return effective


def reset_parallel_workers(solver: AntennaSolver) -> None:
    """Return a configurable adapter to its single-run default."""

    configure = getattr(solver, "set_parallel_workers", None)
    if isinstance(solver, ConfigurableParallelism) and callable(configure):
        # A solver closed concurrently with teardown has nothing to reset.
        with contextlib.suppress(RuntimeError):
            configure(1)
