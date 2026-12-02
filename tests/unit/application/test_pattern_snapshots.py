# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Far-field decisions for single-frequency feed-network reconstruction."""

from __future__ import annotations

import pytest

from antennadesk.application.pattern_snapshots import reconstruction_far_field
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.spec import SimulationSpec

START_HZ = 144_000_000.0
STOP_HZ = 146_000_000.0


def _spec(*, enabled: bool = True, snapshots: tuple[float, ...] = ()) -> SimulationSpec:
    return SimulationSpec(
        frequency_plan=FrequencyPlan.sweep(START_HZ, STOP_HZ, 5),
        far_field=FarFieldRequest(enabled=enabled, theta_count=9, phi_count=17),
        pattern_frequencies_hz=snapshots,
    )


def test_far_field_is_requested_only_at_planned_snapshots() -> None:
    spec = _spec(snapshots=(144_500_000.0, STOP_HZ))

    assert reconstruction_far_field(spec, 144_500_000.0).enabled
    assert reconstruction_far_field(spec, STOP_HZ).enabled
    assert not reconstruction_far_field(spec, 145_000_000.0).enabled
    assert not reconstruction_far_field(spec, START_HZ).enabled


def test_a_frequency_rounded_by_the_solver_still_matches_its_snapshot() -> None:
    # nec2c prints five significant digits, so 144.375 MHz comes back as
    # 144.37 MHz. The helper maps it back to the plan grid before matching.
    snapshot = 144_500_000.0
    spec = _spec(snapshots=(snapshot,))

    assert reconstruction_far_field(spec, snapshot - 5_000.0).enabled
    assert not reconstruction_far_field(spec, 145_000_000.0 - 5_000.0).enabled


def test_the_request_keeps_the_planned_sampling() -> None:
    spec = _spec(snapshots=(145_000_000.0,))

    request = reconstruction_far_field(spec, 145_000_000.0)

    assert request.theta_count == 9
    assert request.phi_count == 17
    assert request.theta_stop_deg == pytest.approx(180.0)


def test_empty_snapshot_list_keeps_the_legacy_every_frequency_behavior() -> None:
    spec = _spec()

    assert reconstruction_far_field(spec, START_HZ).enabled
    assert reconstruction_far_field(spec, 145_000_000.0).enabled
    assert reconstruction_far_field(spec, STOP_HZ).enabled


def test_disabled_far_field_is_never_requested() -> None:
    spec = _spec(enabled=False, snapshots=(145_000_000.0,))

    assert not reconstruction_far_field(spec, 145_000_000.0).enabled
    assert not reconstruction_far_field(spec, START_HZ).enabled
