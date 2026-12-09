# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Read one native project and hydrate only its initial result."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from uuid import UUID

from ...domain.projects.project import Project
from ...domain.simulation.band_result import BandAnalysisResult
from ...domain.simulation.run import SimulationRun
from ..ports.project_repository import ProjectRepository
from ..project_session import ProjectSession
from .open_project import OpenProjectSession

ReadPhase = Callable[[str], None]


@dataclass(frozen=True, slots=True)
class ProjectReadRequest:
    path: Path
    design_id: UUID | None = None
    design_only: bool = False


@dataclass(frozen=True, slots=True)
class ProjectReadResult:
    path: Path
    project: Project
    session: ProjectSession | None
    design_id: UUID | None
    band_analysis: BandAnalysisResult | None = None
    run: SimulationRun | None = None
    warnings: tuple[str, ...] = ()
    design_only: bool = False


@dataclass(frozen=True, slots=True)
class ProjectDesignReadRequest:
    session: ProjectSession
    design_id: UUID
    in_memory_runs: tuple[SimulationRun, ...] = ()


@dataclass(frozen=True, slots=True)
class ProjectDesignReadResult:
    project: Project
    session: ProjectSession
    design_id: UUID
    band_analysis: BandAnalysisResult | None = None
    run: SimulationRun | None = None
    warnings: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class ReadProjectDesign:
    """Load one design's winning result without reopening the container."""

    def execute(self, request: ProjectDesignReadRequest) -> ProjectDesignReadResult:
        project = request.session.project
        project.design_by_id(request.design_id)
        latest = request.session.latest_result(
            request.design_id,
            in_memory_runs=request.in_memory_runs,
            site_ground=project.site_ground,
            include_patterns=False,
        )
        warnings = ("project.site_ground_incompatible",) if latest.site_ground_incompatible else ()
        return ProjectDesignReadResult(
            project=project,
            session=request.session,
            design_id=request.design_id,
            band_analysis=latest.band_analysis,
            run=latest.run,
            warnings=warnings,
        )


class ProjectReadError(Exception):
    """A read failure that preserves the structured cause and session state."""

    def __init__(self, cause: Exception, *, session_loaded: bool) -> None:
        super().__init__(str(cause))
        self.cause = cause
        self.session_loaded = session_loaded


@dataclass(frozen=True, slots=True)
class ReadProject:
    repository: ProjectRepository

    def execute(
        self,
        request: ProjectReadRequest,
        *,
        progress: ReadPhase | None = None,
    ) -> ProjectReadResult:
        if request.design_only:
            if progress is not None:
                progress("status.preparing_recovery")
            try:
                project = self.repository.open_design_only(request.path)
            except Exception as exc:
                raise ProjectReadError(exc, session_loaded=False) from exc
            if not project.designs:
                raise ProjectReadError(
                    ValueError("project has no designs"),
                    session_loaded=False,
                )
            return ProjectReadResult(
                path=request.path,
                project=project,
                session=None,
                design_id=project.designs[0].id,
                design_only=True,
            )

        if progress is not None:
            progress("status.opening")
        try:
            session = OpenProjectSession(self.repository).execute(request.path)
        except Exception as exc:
            raise ProjectReadError(exc, session_loaded=False) from exc
        project = session.project
        if not project.designs:
            raise ProjectReadError(
                ValueError("project has no designs"),
                session_loaded=True,
            )
        design_id = request.design_id or project.designs[0].id
        try:
            project.design_by_id(design_id)
        except (KeyError, ValueError) as exc:
            raise ProjectReadError(exc, session_loaded=True) from exc
        if progress is not None:
            progress("status.loading_results")
        try:
            latest = session.latest_result(
                design_id,
                site_ground=project.site_ground,
                include_patterns=False,
            )
        except Exception as exc:
            raise ProjectReadError(exc, session_loaded=True) from exc
        warnings = ("project.site_ground_incompatible",) if latest.site_ground_incompatible else ()
        return ProjectReadResult(
            path=request.path,
            project=project,
            session=session,
            design_id=design_id,
            band_analysis=latest.band_analysis,
            run=latest.run,
            warnings=warnings,
        )
