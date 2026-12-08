# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Read-project use cases and their lazy design selection."""

from __future__ import annotations

from pathlib import Path
from uuid import UUID

import pytest

from antennadesk.application.use_cases.read_project import (
    ProjectDesignReadRequest,
    ProjectReadError,
    ProjectReadRequest,
    ReadProject,
    ReadProjectDesign,
)
from antennadesk.application.use_cases.save_project import SaveProject
from antennadesk.domain.projects.project import Project
from antennadesk.persistence.container import ProjectContainerRepository


def test_read_project_hydrates_the_selected_design(
    sample_project: Project,
    repository: ProjectContainerRepository,
    tmp_path: Path,
) -> None:
    path = tmp_path / "read-project.antennadesk"
    SaveProject(repository).execute(sample_project, path)
    phases: list[str] = []

    result = ReadProject(repository).execute(
        ProjectReadRequest(path=path),
        progress=phases.append,
    )

    assert phases == ["status.opening", "status.loading_results"]
    assert result.project == sample_project
    assert result.session is not None
    assert result.design_id == sample_project.designs[0].id
    assert result.run is None
    assert result.design_only is False

    design = ReadProjectDesign().execute(
        ProjectDesignReadRequest(
            session=result.session,
            design_id=result.design_id,
        )
    )
    assert design.project == sample_project
    assert design.design_id == result.design_id
    assert design.run is None


def test_read_project_design_only_skips_the_session(
    sample_project: Project,
    repository: ProjectContainerRepository,
    tmp_path: Path,
) -> None:
    path = tmp_path / "design-only.antennadesk"
    SaveProject(repository).execute(sample_project, path)
    phases: list[str] = []

    result = ReadProject(repository).execute(
        ProjectReadRequest(path=path, design_only=True),
        progress=phases.append,
    )

    assert phases == ["status.preparing_recovery"]
    assert result.project == sample_project
    assert result.session is None
    assert result.design_id == sample_project.designs[0].id
    assert result.design_only is True


def test_read_project_wraps_a_load_failure(
    repository: ProjectContainerRepository,
    tmp_path: Path,
) -> None:
    with pytest.raises(ProjectReadError) as raised:
        ReadProject(repository).execute(ProjectReadRequest(path=tmp_path / "missing.antennadesk"))

    assert raised.value.session_loaded is False
    assert raised.value.cause is not None


def test_read_project_design_only_wraps_a_load_failure(
    repository: ProjectContainerRepository,
    tmp_path: Path,
) -> None:
    with pytest.raises(ProjectReadError) as raised:
        ReadProject(repository).execute(
            ProjectReadRequest(
                path=tmp_path / "missing.antennadesk",
                design_only=True,
            )
        )

    assert raised.value.session_loaded is False


def test_read_project_rejects_an_unknown_design(
    sample_project: Project,
    repository: ProjectContainerRepository,
    tmp_path: Path,
) -> None:
    path = tmp_path / "unknown-design.antennadesk"
    SaveProject(repository).execute(sample_project, path)

    with pytest.raises(ProjectReadError) as raised:
        ReadProject(repository).execute(ProjectReadRequest(path=path, design_id=UUID(int=999)))

    assert raised.value.session_loaded is True
