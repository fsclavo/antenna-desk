# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Real create -> simulate -> save -> reopen -> report journey (QG3)."""

from __future__ import annotations

import math
import os
from pathlib import Path

import pytest

from antennadesk.application.use_cases.create_dipole_project import (
    CreateDipoleProject,
    CreateDipoleProjectCommand,
)
from antennadesk.application.use_cases.record_simulation_run import (
    RecordSimulationRun,
    RecordSimulationRunCommand,
)
from antennadesk.application.use_cases.run_simulation import (
    RunSimulation,
    RunSimulationCommand,
)
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.environment.ground import GroundModel
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationStatus
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.persistence.container import ProjectContainerRepository
from antennadesk.reporting.html_report import render_html_report, write_html_report
from antennadesk.simulation.nec2.solver import Nec2cSolver

pytestmark = [
    pytest.mark.solver,
    pytest.mark.science,
    pytest.mark.slow,
]


def test_real_dipole_simulation_survives_the_project_and_report_journey(
    tmp_path: Path,
) -> None:
    nec2c = os.environ.get("NEC2C")
    assert nec2c is not None
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        wire_radius_m=0.001,
        ground=GroundModel.free_space(),
    )
    project = CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="QG3 end-to-end",
            variant_name="40 m dipole",
            parameters=parameters,
        )
    )
    design = project.designs[0]
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(7_100_000.0),
        segmentation=SegmentationPolicy(segments_per_wire=21),
        include_conductor_losses=False,
        far_field=FarFieldRequest(enabled=False),
    )

    result = RunSimulation(Nec2cSolver(Path(nec2c))).execute(
        RunSimulationCommand(model=design.antenna, spec=spec)
    )

    assert result.status is SimulationStatus.COMPLETED
    assert len(result.frequencies) == 1
    frequency = result.frequencies[0]
    assert math.isfinite(frequency.impedance_ohm.real)
    assert math.isfinite(frequency.impedance_ohm.imag)
    assert frequency.impedance_ohm.real > 0.0
    assert not [
        diagnostic for diagnostic in result.diagnostics if diagnostic.severity.value == "error"
    ]

    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=project,
            design_id=design.id,
            result=result,
        )
    )
    path = tmp_path / "end-to-end.antennadesk"
    repository = ProjectContainerRepository()
    repository.save(project, path)
    reopened = repository.load(path)

    assert reopened == project
    reopened_design = reopened.designs[0]
    report = render_html_report(reopened, reopened_design, result)
    report_path = tmp_path / "end-to-end.html"
    write_html_report(reopened, reopened_design, result, report_path)
    assert report_path.read_text(encoding="utf-8") == report

    assert report.startswith("<!DOCTYPE html>")
    assert "QG3 end-to-end" in report
    assert "40 m dipole" in report
    assert result.model_fingerprint in report
    assert f"{frequency.impedance_ohm.real:.3f}" in report
    assert f"{frequency.impedance_ohm.imag:+.3f}" in report
    assert "Reproducibility" in report
    for raw_key in ("error.", "help.", "dialog.", "status."):
        assert raw_key not in report
    assert "{{" not in report
    assert "}}" not in report
