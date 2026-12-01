# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Real NEC2C run with the dual-polarization crossed Yagi."""

from __future__ import annotations

import math
import os
from pathlib import Path

import pytest

from antennadesk.domain.antennas.dual_polarization_yagi import (
    DualPolarizationMode,
    dual_polarization_yagi_parameters,
)
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.metrics import circular_metrics
from antennadesk.domain.simulation.result import SimulationStatus
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.nec2.solver import Nec2cSolver

NEC2C = os.environ.get("NEC2C")
pytestmark = [
    pytest.mark.solver,
    pytest.mark.science,
    pytest.mark.skipif(
        not NEC2C or not Path(NEC2C).is_file(),
        reason="NEC2C must point to a nec2c executable",
    ),
]


def _spec() -> SimulationSpec:
    return SimulationSpec(
        frequency_plan=FrequencyPlan.single(145_000_000.0),
        segmentation=SegmentationPolicy(min_segments_per_wire=3),
        far_field=FarFieldRequest(
            enabled=True,
            theta_count=19,
            phi_count=37,
            phi_stop_deg=360.0,
        ),
    )


def test_crossed_yagi_reports_both_ports_and_cp_metrics() -> None:
    parameters = dual_polarization_yagi_parameters(
        frequency_hz=145_000_000.0,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
    )

    result = Nec2cSolver(Path(os.environ["NEC2C"])).run(
        parameters.to_antenna(),
        _spec(),
    )

    assert result.status is SimulationStatus.COMPLETED
    frequency = result.frequencies[0]
    assert math.isfinite(frequency.impedance_ohm.real)
    assert math.isfinite(frequency.impedance_ohm.imag)
    assert len(frequency.source_results) == 2
    assert all(math.isfinite(source.power_w) for source in frequency.source_results)
    assert frequency.far_field
    assert result.raw_input.count("EX 0 ") == 2
    circular = circular_metrics(frequency)
    assert circular.axial_ratio_db is not None
    assert circular.cp_gain_db is not None
    assert circular.sense == "LHCP"


def test_crossed_yagi_single_port_mode_has_one_source() -> None:
    parameters = dual_polarization_yagi_parameters(
        frequency_hz=145_000_000.0,
        height_m=12.0,
        mode=DualPolarizationMode.H,
    )

    result = Nec2cSolver(Path(os.environ["NEC2C"])).run(
        parameters.to_antenna(),
        _spec(),
    )

    assert result.status is SimulationStatus.COMPLETED
    frequency = result.frequencies[0]
    assert len(frequency.source_results) == 1
    assert frequency.source_results[0].wire_id == "H-element-2"
    assert result.raw_input.count("EX 0 ") == 1
    assert all(source.wire_id != "V-element-2" for source in frequency.source_results)
