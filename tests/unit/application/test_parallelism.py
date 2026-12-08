# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Solver-run budget resolution."""

from __future__ import annotations

import pytest

from antennadesk.application.parallelism import resolve_parallel_workers
from antennadesk.domain.simulation.solver import SolverCapabilities


def _capabilities(max_parallel_runs: int) -> SolverCapabilities:
    return SolverCapabilities(
        name="fake",
        supports_frequency_sweep=True,
        supports_currents=True,
        supports_far_field=True,
        supports_perfect_ground=True,
        supports_finite_ground=True,
        supports_extended_thin_wire_kernel=True,
        max_parallel_runs=max_parallel_runs,
    )


class _CapabilitySolver:
    def __init__(self, max_parallel_runs: int, *, configure: bool = False) -> None:
        self._max_parallel_runs = max_parallel_runs
        self._configure = configure
        self.configured: list[int] = []

    def capabilities(self) -> SolverCapabilities:
        return _capabilities(self._max_parallel_runs)

    def set_parallel_workers(self, count: int) -> int:
        self.configured.append(count)
        return min(count, self._max_parallel_runs)


class _NoCapabilitySolver:
    pass


def test_resolve_clamps_to_the_adapter_ceiling() -> None:
    solver = _CapabilitySolver(2)

    assert resolve_parallel_workers(solver, 4) == 2  # type: ignore[arg-type]


def test_resolve_configures_a_configurable_adapter() -> None:
    solver = _CapabilitySolver(4, configure=True)

    assert resolve_parallel_workers(solver, 3) == 3  # type: ignore[arg-type]
    assert solver.configured == [3]


def test_resolve_defaults_to_eight_without_a_capability_method() -> None:
    assert resolve_parallel_workers(_NoCapabilitySolver(), 4) == 4  # type: ignore[arg-type]


def test_resolve_rejects_invalid_requests() -> None:
    solver = _CapabilitySolver(2)

    with pytest.raises(ValueError, match="between 1 and 8"):
        resolve_parallel_workers(solver, 0)  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="between 1 and 8"):
        resolve_parallel_workers(solver, 9)  # type: ignore[arg-type]


def test_resolve_rejects_an_invalid_adapter_result() -> None:
    class _BadSolver(_CapabilitySolver):
        def set_parallel_workers(self, count: int) -> int:
            del count
            return 0

    with pytest.raises(ValueError, match="invalid parallel worker count"):
        resolve_parallel_workers(_BadSolver(2), 2)  # type: ignore[arg-type]


def test_capabilities_validate_parallel_runs() -> None:
    with pytest.raises(ValueError, match="max_parallel_runs"):
        _capabilities(0)
    with pytest.raises(ValueError, match="max_parallel_runs"):
        _capabilities(9)
