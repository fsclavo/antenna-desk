# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""QA2 boundary fault matrix: save, load, solver spawn, and imports."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from antennadesk.application.use_cases.create_dipole_project import (
    CreateDipoleProject,
    CreateDipoleProjectCommand,
)
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationStatus
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.solver import SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.importers.touchstone import parse_touchstone_s1p
from antennadesk.importers.vna_csv import parse_vna_csv
from antennadesk.persistence import container as container_module
from antennadesk.persistence.container import ProjectContainerRepository
from antennadesk.persistence.errors import ProjectFormatError
from antennadesk.simulation.nec2.solver import Nec2cSolver
from support.faults import (
    fail_fsync,
    fail_os_replace,
    fail_process_spawn,
    truncate_file,
)


def _project():
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    )
    return CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="Fault matrix",
            variant_name="Initial",
            parameters=parameters,
            description="",
        )
    )


def _spec() -> SimulationSpec:
    return SimulationSpec(
        frequency_plan=FrequencyPlan.single(7_100_000.0),
        segmentation=SegmentationPolicy(min_segments_per_wire=3),
        far_field=FarFieldRequest(enabled=False),
        timeout_s=1.0,
    )


def test_project_save_enospc_preserves_previous_container(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    repository = ProjectContainerRepository()
    project = _project()
    path = tmp_path / "project.antennadesk"
    repository.save(project, path)
    original = path.read_bytes()
    modified = project.with_design(
        project.designs[0].with_parameters(project.designs[0].parameters.with_length(19.5)),
        updated_at=project.updated_at,
    )

    fail_os_replace(monkeypatch)

    with pytest.raises(ProjectFormatError, match="could not save"):
        repository.save(modified, path)

    assert path.read_bytes() == original
    assert list(tmp_path.glob(".*.tmp")) == []


def test_project_save_fsync_failure_preserves_previous_container(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    repository = ProjectContainerRepository()
    project = _project()
    path = tmp_path / "project.antennadesk"
    repository.save(project, path)
    original = path.read_bytes()

    fail_fsync(monkeypatch)

    with pytest.raises(ProjectFormatError, match="could not save"):
        repository.save(project, path)

    assert path.read_bytes() == original
    assert list(tmp_path.glob(".*.tmp")) == []


def test_project_save_flushes_the_parent_directory(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    calls: list[Path] = []
    monkeypatch.setattr(container_module, "fsync_directory", calls.append)
    path = tmp_path / "durable.antennadesk"

    ProjectContainerRepository().save(_project(), path)

    assert calls == [tmp_path]


def test_truncated_container_is_rejected_without_a_partial_project(tmp_path: Path) -> None:
    repository = ProjectContainerRepository()
    path = tmp_path / "project.antennadesk"
    repository.save(_project(), path)

    truncate_file(path)

    with pytest.raises(ProjectFormatError):
        repository.load(path)


def test_nec2c_spawn_failure_is_a_solver_error_not_an_exception(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    solver = Nec2cSolver(Path("unused-nec2c"))
    solver._metadata = SolverMetadata(name="nec2c", version="test")
    model = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    ).to_antenna()

    fail_process_spawn(monkeypatch)

    result = solver.run(model, _spec())

    assert result.status is SimulationStatus.ERROR
    assert any(diagnostic.code == "solver.execution_error" for diagnostic in result.diagnostics)
    assert result.frequencies == ()


@pytest.mark.parametrize(
    ("parser", "text"),
    [
        (parse_vna_csv, "frequency_hz,r_ohm,x_ohm\nnot-a-number,1,2\n"),
        (parse_touchstone_s1p, "# MHz S RI R 50\n1.0 1.0\n"),
    ],
)
def test_corrupt_import_input_is_a_documented_value_error(
    parser: Callable[[str], object],
    text: str,
) -> None:
    with pytest.raises(ValueError):
        parser(text)
