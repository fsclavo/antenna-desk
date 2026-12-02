# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Far-field decisions for per-frequency feed-network reconstruction.

The hybrid and Wilkinson wrappers rebuild each sweep point with a
single-frequency base-solver run. Impedance, SWR, source powers, and losses are
needed at every point, but the far field is only needed at the pattern
snapshots planned by :mod:`antennadesk.application.pattern_planning`. An empty
snapshot list keeps the legacy "pattern at every frequency" behavior.
"""

from __future__ import annotations

from dataclasses import replace

from ..domain.simulation.far_field import FarFieldRequest
from ..domain.simulation.spec import SimulationSpec

PATTERN_SNAPSHOT_TOLERANCE_HZ = 1e-6


def reconstruction_far_field(spec: SimulationSpec, frequency_hz: float) -> FarFieldRequest:
    """Return the far-field request for one single-frequency reconstruction."""

    if not spec.far_field.enabled:
        return replace(spec.far_field, enabled=False)
    snapshots = spec.pattern_frequencies_hz
    if not snapshots:
        return replace(spec.far_field, enabled=True)
    enabled = any(
        abs(snapshot - frequency_hz) <= PATTERN_SNAPSHOT_TOLERANCE_HZ for snapshot in snapshots
    )
    return replace(spec.far_field, enabled=enabled)
