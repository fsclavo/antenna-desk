# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Write a prepared project and reopen its session."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from ...domain.projects.project import Project
from ..project_session import ProjectSession


@dataclass(frozen=True, slots=True)
class ProjectWriteRequest:
    path: Path
    project: Project
    session: ProjectSession | None = None
    design_only: bool = False
    retained_only: bool = False


@dataclass(frozen=True, slots=True)
class ProjectWriteResult:
    path: Path
    session: ProjectSession | None
    reopen_error: Exception | None
    compressed_bytes: int
    expanded_bytes: int

    @property
    def status(self) -> str:
        return "written_reopen_failed" if self.reopen_error is not None else "written"
