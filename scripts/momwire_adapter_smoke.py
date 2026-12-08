#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Smoke-test the optional MoMWire adapter through its resident worker.

This is a development/CI check. It never imports MoMWire in the project
environment; it launches the configured console script. The executable comes
from ``--executable`` or ``ANTENNADESK_MOMWIRE``. Without one, the script
skips cleanly.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.environment.ground import FREE_SPACE
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationStatus
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.momwire.solver import MoMWireSolver


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--executable", type=Path)
    args = parser.parse_args(argv)
    configured = args.executable or os.environ.get("ANTENNADESK_MOMWIRE")
    if configured is None:
        print("MoMWire skipped: set --executable or ANTENNADESK_MOMWIRE.")
        return 0
    executable = Path(configured).expanduser()
    if not executable.is_file():
        print(f"MoMWire executable not found: {executable}", file=sys.stderr)
        return 2

    parameters = DipoleParameters(
        frequency_hz=14_100_000.0,
        total_length_m=10.1,
        height_m=10.0,
        ground=FREE_SPACE,
    )
    model = parameters.to_antenna()
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(14_100_000.0),
        segmentation=SegmentationPolicy(segments_per_wire=9),
        far_field=FarFieldRequest(enabled=False),
        include_conductor_losses=True,
        timeout_s=30.0,
    )
    solver = MoMWireSolver(executable)
    try:
        metadata = solver.version()
        result = solver.run(model, spec)
    finally:
        solver.close()
    if result.status is not SimulationStatus.COMPLETED or not result.frequencies:
        print(
            f"MoMWire smoke failed: {result.status.value}; "
            f"{[diagnostic.code for diagnostic in result.diagnostics]}",
            file=sys.stderr,
        )
        return 1
    impedance = result.frequencies[0].impedance_ohm
    print(
        f"MoMWire smoke passed: {metadata.display_name}; "
        f"Z={impedance.real:.3f}{impedance.imag:+.3f}j"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
