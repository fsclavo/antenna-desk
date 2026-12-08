# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Two real MoMWire resident workers, including Windows.

The unit adapter tests use a POSIX shell wrapper, so this module deliberately
uses the installed console script and runs on every supported platform. It is
skipped when the optional solver is not installed.
"""

from __future__ import annotations

import threading

import pytest

from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.environment.ground import FREE_SPACE
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationResult, SimulationStatus
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.momwire.solver import MoMWireSolver
from antennadesk.ui.solver_locator import find_momwire

pytestmark = pytest.mark.skipif(
    find_momwire() is None,
    reason="the optional MoMWire worker is not installed",
)


def _spec() -> SimulationSpec:
    return SimulationSpec(
        frequency_plan=FrequencyPlan.single(14_100_000.0),
        segmentation=SegmentationPolicy(segments_per_wire=9),
        far_field=FarFieldRequest(enabled=False),
        include_conductor_losses=True,
        timeout_s=30.0,
    )


def _model():
    return DipoleParameters(
        frequency_hz=14_100_000.0,
        total_length_m=10.1,
        height_m=10.0,
        ground=FREE_SPACE,
    ).to_antenna(name="Integration dipole")


def test_two_real_workers_complete_and_close_cleanly() -> None:
    executable = find_momwire()
    assert executable is not None
    solver = MoMWireSolver(
        executable,
        max_parallel_workers=2,
        initial_parallel_workers=2,
    )
    results: list[SimulationResult] = []
    lock = threading.Lock()

    def run() -> None:
        result = solver.run(_model(), _spec())
        with lock:
            results.append(result)

    threads = [threading.Thread(target=run) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=40.0)

    assert all(not thread.is_alive() for thread in threads)
    assert len(results) == 2
    assert all(result.status is SimulationStatus.COMPLETED for result in results)
    assert solver.worker_count == 2
    solver.close()
    assert solver.worker_count == 0
