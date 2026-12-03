# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Lazy project session over a persisted run store.

The project metadata and designs are materialized eagerly because every screen
needs them. Simulation runs are indexed from the container manifest and loaded
only when a design or report asks for them, so opening a project with a long
history does not allocate every far-field array.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import datetime
from typing import Protocol
from uuid import UUID

from ..domain.environment.site_ground import SiteGroundProfile
from ..domain.projects.project import Project
from ..domain.simulation.band_result import BandAnalysisResult
from ..domain.simulation.result import SimulationResult
from ..domain.simulation.run import SimulationRun


@dataclass(frozen=True, slots=True)
class LatestProjectResult:
    """The newest stored result for one design, already selected and loaded."""

    design_id: UUID
    band_analysis: BandAnalysisResult | None = None
    run: SimulationRun | None = None
    site_ground_incompatible: bool = False

    @property
    def result(self) -> SimulationResult | None:
        if self.band_analysis is not None and self.band_analysis.bands:
            return self.band_analysis.bands[0].result
        if self.run is not None:
            return self.run.result
        return None

    @property
    def selected_band_id(self) -> str | None:
        if self.band_analysis is None or not self.band_analysis.bands:
            return None
        return self.band_analysis.bands[0].band.name


@dataclass(frozen=True, slots=True)
class _RunRef:
    """Run metadata with an optional already-materialized payload."""

    id: UUID
    design_id: UUID
    created_at: datetime
    band_id: str | None
    batch_id: UUID | None
    run: SimulationRun | None = None


@dataclass(frozen=True, slots=True)
class RunIndexEntry:
    """Manifest-level run metadata that does not require the run payload."""

    id: UUID
    design_id: UUID
    created_at: datetime
    band_id: str | None = None
    batch_id: UUID | None = None


class ProjectRunStore(Protocol):
    """Persistence boundary for lazy run materialization."""

    @property
    def run_index(self) -> tuple[RunIndexEntry, ...]:
        """Return the run index without reading run payloads."""

    def load_run(self, run_id: UUID) -> SimulationRun:
        """Load one run by id."""

    def load_all_runs(self) -> tuple[SimulationRun, ...]:
        """Load every run in persisted order."""


def latest_project_result(
    runs: Sequence[SimulationRun],
    *,
    design_id: UUID,
    site_ground: SiteGroundProfile | None = None,
) -> LatestProjectResult:
    """Select the newest result from already-materialized runs."""

    refs = [
        _RunRef(
            id=run.id,
            design_id=run.design_id,
            created_at=run.created_at,
            band_id=run.band_id,
            batch_id=run.batch_id,
            run=run,
        )
        for run in runs
    ]
    return _latest_result_from_refs(
        refs,
        design_id=design_id,
        site_ground=site_ground,
        loader=_missing_loader,
    )


def _missing_loader(run_id: UUID) -> SimulationRun:
    raise ValueError(f"run {run_id} has no materialized payload")


def _latest_result_from_refs(
    refs: Sequence[_RunRef],
    *,
    design_id: UUID,
    site_ground: SiteGroundProfile | None,
    loader: Callable[[UUID], SimulationRun],
) -> LatestProjectResult:
    by_id: dict[UUID, _RunRef] = {}
    for ref in refs:
        existing = by_id.get(ref.id)
        if existing is None or (existing.run is None and ref.run is not None):
            by_id[ref.id] = ref
    design_refs = [ref for ref in by_id.values() if ref.design_id == design_id]

    def materialize(ref: _RunRef) -> SimulationRun:
        if ref.run is not None:
            return ref.run
        return loader(ref.id)

    singles = [ref for ref in design_refs if ref.batch_id is None]
    latest_single = max(
        singles,
        key=lambda ref: (ref.created_at, ref.run is not None),
        default=None,
    )

    batches: dict[UUID, list[_RunRef]] = {}
    for ref in design_refs:
        if ref.batch_id is not None:
            batches.setdefault(ref.batch_id, []).append(ref)
    batch_id: UUID | None = None
    batch_refs: list[_RunRef] = []
    batch_created_at: datetime | None = None
    if batches:
        batch_id, batch_refs = max(
            batches.items(),
            key=lambda item: max(ref.created_at for ref in item[1]),
        )
        batch_created_at = max(ref.created_at for ref in batch_refs)

    if latest_single is not None and (
        batch_created_at is None or latest_single.created_at > batch_created_at
    ):
        run = materialize(latest_single)
        if run.result.spec.site_ground != site_ground:
            return LatestProjectResult(design_id, site_ground_incompatible=True)
        return LatestProjectResult(design_id, run=run)

    if batch_id is not None and batch_created_at is not None:
        ordered = sorted(batch_refs, key=lambda ref: ref.created_at)
        analysis = BandAnalysisResult.from_runs(
            design_id=design_id,
            batch_id=batch_id,
            created_at=batch_created_at,
            runs=tuple((ref.band_id or "", materialize(ref).result) for ref in ordered),
        )
        if any(band.result.spec.site_ground != site_ground for band in analysis.bands):
            return LatestProjectResult(design_id, site_ground_incompatible=True)
        return LatestProjectResult(design_id, band_analysis=analysis)

    return LatestProjectResult(design_id)


class ProjectSession:
    """A project with lazy simulation runs.

    ``project`` never contains simulation runs. Use :meth:`latest_run`,
    :meth:`latest_band_analysis`, or :meth:`materialize` to load payloads.
    """

    def __init__(self, project: Project, store: ProjectRunStore) -> None:
        if project.simulation_runs:
            raise ValueError("a project session requires a run-free project")
        self.project = project
        self._store = store
        self._cache: dict[UUID, SimulationRun] = {}

    @property
    def run_store(self) -> ProjectRunStore:
        return self._store

    @property
    def run_index(self) -> tuple[RunIndexEntry, ...]:
        return self._store.run_index

    def run_ids(self) -> tuple[UUID, ...]:
        return tuple(entry.id for entry in self.run_index)

    def run_count(self) -> int:
        return len(self.run_index)

    def latest_result(
        self,
        design_id: UUID,
        *,
        in_memory_runs: Sequence[SimulationRun] = (),
        site_ground: SiteGroundProfile | None = None,
    ) -> LatestProjectResult:
        """Return the newest result for a design, loading only the winner.

        Already-materialized runs from the live project take precedence over
        the same run id in the store. The stale loser is never loaded.
        """

        refs = [
            _RunRef(
                id=run.id,
                design_id=run.design_id,
                created_at=run.created_at,
                band_id=run.band_id,
                batch_id=run.batch_id,
                run=run,
            )
            for run in in_memory_runs
        ]
        refs.extend(
            _RunRef(
                id=entry.id,
                design_id=entry.design_id,
                created_at=entry.created_at,
                band_id=entry.band_id,
                batch_id=entry.batch_id,
            )
            for entry in self.run_index
        )
        return _latest_result_from_refs(
            refs,
            design_id=design_id,
            site_ground=site_ground,
            loader=self.load_run,
        )

    def load_run(self, run_id: UUID) -> SimulationRun:
        cached = self._cache.get(run_id)
        if cached is not None:
            return cached
        run = self._store.load_run(run_id)
        self._cache[run.id] = run
        return run

    def load_all_runs(self) -> tuple[SimulationRun, ...]:
        loaded = {run.id: run for run in self._cache.values()}
        for run in self._store.load_all_runs():
            loaded.setdefault(run.id, run)
        ordered = [loaded[entry.id] for entry in self.run_index if entry.id in loaded]
        return tuple(ordered)

    def materialize(self) -> Project:
        return replace(self.project, simulation_runs=self.load_all_runs())

    def with_project(self, project: Project) -> ProjectSession:
        if project.simulation_runs:
            raise ValueError("a project session requires a run-free project")
        session = ProjectSession(project, self._store)
        session._cache = dict(self._cache)
        return session

    def latest_run(self, design_id: UUID) -> SimulationRun | None:
        latest: RunIndexEntry | None = None
        for entry in self.run_index:
            if entry.design_id != design_id or entry.band_id is not None:
                continue
            if latest is None or entry.created_at >= latest.created_at:
                latest = entry
        return self.load_run(latest.id) if latest is not None else None

    def latest_band_analysis(self, design_id: UUID) -> BandAnalysisResult | None:
        batches: dict[UUID, list[RunIndexEntry]] = {}
        latest_single: RunIndexEntry | None = None
        for entry in self.run_index:
            if entry.design_id != design_id:
                continue
            if entry.batch_id is not None:
                batches.setdefault(entry.batch_id, []).append(entry)
            elif latest_single is None or entry.created_at > latest_single.created_at:
                latest_single = entry
        if not batches:
            return None
        batch_id, entries = max(
            batches.items(),
            key=lambda item: max(entry.created_at for entry in item[1]),
        )
        created_at = max(entry.created_at for entry in entries)
        if latest_single is not None and latest_single.created_at > created_at:
            return None
        ordered = sorted(entries, key=lambda entry: entry.created_at)
        runs = tuple((entry.band_id or "", self.load_run(entry.id).result) for entry in ordered)
        return BandAnalysisResult.from_runs(
            design_id=design_id,
            batch_id=batch_id,
            created_at=created_at,
            runs=runs,
        )

    def retained_run_ids(self) -> tuple[UUID, ...]:
        retained: set[UUID] = set()
        for design_id in {entry.design_id for entry in self.run_index}:
            latest_single: RunIndexEntry | None = None
            batches: dict[UUID, list[RunIndexEntry]] = {}
            for entry in self.run_index:
                if entry.design_id != design_id:
                    continue
                if entry.batch_id is not None:
                    batches.setdefault(entry.batch_id, []).append(entry)
                elif latest_single is None or entry.created_at >= latest_single.created_at:
                    latest_single = entry
            if latest_single is not None:
                retained.add(latest_single.id)
            if batches:
                _, entries = max(
                    batches.items(),
                    key=lambda item: max(entry.created_at for entry in item[1]),
                )
                retained.update(entry.id for entry in entries)
        return tuple(entry.id for entry in self.run_index if entry.id in retained)

    def retained_run_count(self) -> int:
        return len(self.retained_run_ids())

    def has_compactable_history(self) -> bool:
        return self.run_count() > self.retained_run_count()

    def cached_runs(self) -> Mapping[UUID, SimulationRun]:
        return dict(self._cache)
