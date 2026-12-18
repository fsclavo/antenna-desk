# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Solver metadata and capabilities."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class SolverRequirement(StrEnum):
    """A capability a canonical model specifically requires from its solver."""

    FULL_WAVE_GAMMA_MATCH = "full_wave_gamma_match"


@dataclass(frozen=True, slots=True)
class SolverMetadata:
    name: str
    version: str
    executable: str | None = None
    basis: str | None = None
    engine: str | None = None
    experimental: bool = False

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("solver name must not be empty")
        if not self.version.strip():
            raise ValueError("solver version must not be empty")

    @property
    def short_name(self) -> str:
        """Compact solver identity for progress labels."""

        return f"{self.name} (experimental)" if self.experimental else self.name

    @property
    def display_name(self) -> str:
        """Human-readable solver identity for status bars and reports."""

        label = (
            f"{self.name} (experimental) {self.version}"
            if self.experimental
            else f"{self.name} {self.version}"
        )
        details = [value for value in (self.basis, self.engine) if value]
        if details:
            label = f"{label} · {' · '.join(details)}"
        return label

    @property
    def export_name(self) -> str:
        """ASCII-oriented solver identity for NEC deck comments."""

        label = f"{self.name} (experimental)" if self.experimental else self.name
        if self.basis:
            label = f"{label} [{self.basis}]"
        return label

    @property
    def identity(self) -> tuple[str, str, str | None, str | None, str | None, bool]:
        """Full solver identity used to invalidate cross-solver state."""

        return (
            self.name,
            self.version,
            self.executable,
            self.basis,
            self.engine,
            self.experimental,
        )


@dataclass(frozen=True, slots=True)
class SolverCapabilities:
    name: str
    supports_frequency_sweep: bool
    supports_currents: bool
    supports_far_field: bool
    supports_perfect_ground: bool
    supports_finite_ground: bool
    supports_extended_thin_wire_kernel: bool
    supports_loads: bool = False
    supports_networks: bool = False
    # Maximum number of independent runs the adapter can execute at once.
    # This is a run budget, not a CPU or OpenMP-thread count. Adapters with
    # shared mutable state report 1 until they are made concurrent-safe.
    max_parallel_runs: int = 1
    supports_full_wave_gamma_match: bool = False

    def __post_init__(self) -> None:
        if not 1 <= self.max_parallel_runs <= 8:
            raise ValueError("max_parallel_runs must be between 1 and 8")

    def supports(self, requirement: SolverRequirement) -> bool:
        return (
            requirement is SolverRequirement.FULL_WAVE_GAMMA_MATCH
            and self.supports_full_wave_gamma_match
        )
