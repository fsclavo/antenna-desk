# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Antenna solver port."""

from __future__ import annotations

from collections.abc import Callable
from typing import Protocol, runtime_checkable

from ...domain.antennas.antenna import AntennaModel
from ...domain.common.validation import Diagnostic
from ...domain.simulation.result import SimulationResult
from ...domain.simulation.solver import SolverCapabilities, SolverMetadata
from ...domain.simulation.spec import SimulationSpec
from .cancellation import CancelToken

ProgressCallback = Callable[[float], None]


class AntennaSolver(Protocol):
    """A normalized electromagnetic solver adapter.

    ``run`` returns a normalized result, including the raw input and output
    text.  Expected solver failures (timeout, cancellation, non-zero exit
    code, parser failure) are represented in the result status and
    diagnostics rather than raised into the UI.
    """

    def capabilities(self) -> SolverCapabilities:
        """Return the solver capabilities."""

    def validate(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
    ) -> tuple[Diagnostic, ...]:
        """Return validation diagnostics for a model/spec pair."""

    def run(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        *,
        progress_callback: ProgressCallback | None = None,
        cancel_token: CancelToken | None = None,
    ) -> SimulationResult:
        """Run a simulation and return a normalized result."""

    def version(self) -> SolverMetadata:
        """Return the solver name, version, and executable."""


@runtime_checkable
class ConfigurableParallelism(Protocol):
    """Optional adapter control for the number of concurrent solver runs.

    The scheduler calls this before a parallel optimization or band batch.
    ``AntennaSolver.run`` stays unchanged; adapters that own a resident worker
    pool use this seam to size it. The return value is the effective count.
    """

    def set_parallel_workers(self, count: int) -> int:
        """Set the run budget and return the effective count."""
