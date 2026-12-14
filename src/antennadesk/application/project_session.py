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
from enum import StrEnum
from typing import Protocol
from uuid import UUID

from ..domain.environment.site_ground import SiteGroundProfile
from ..domain.projects.project import Project
from ..domain.simulation.band_result import BandAnalysisResult
from ..domain.simulation.result import FarFieldPoint, SimulationResult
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


class PatternAvailability(StrEnum):
    """Whether a run's far-field patterns are present and loaded."""

    NO_PATTERN = "no-pattern"
    NOT_LOADED = "not-loaded"
    AVAILABLE = "available"
    PRUNED = "pruned"


class PatternStorage(StrEnum):
    """How a run store keeps far-field patterns."""

    EMBEDDED = "embedded"
    ENTRIES = "entries"


@dataclass(frozen=True, slots=True)
class PatternSnapshot:
    """One immutable far-field pattern for a single frequency."""

    frequency_hz: float
    far_field: tuple[FarFieldPoint, ...]


class ProjectRunStore(Protocol):
    """Persistence boundary for lazy run materialization."""

    @property
    def run_index(self) -> tuple[RunIndexEntry, ...]:
        """Return the run index without reading run payloads."""

    @property
    def pattern_storage(self) -> PatternStorage:
        """Return how this store keeps far-field patterns."""

    def pattern_count(self, run_id: UUID) -> int:
        """Return the number of stored patterns for one run."""

    def load_run(self, run_id: UUID) -> SimulationRun:
        """Load one run by id, including its patterns."""

    def load_run_without_patterns(self, run_id: UUID) -> SimulationRun:
        """Load one run without materializing its pattern entries."""

    def load_patterns(self, run_id: UUID) -> tuple[PatternSnapshot, ...]:
        """Load every pattern snapshot for one run."""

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
    band_loader: Callable[[UUID], SimulationRun] | None = None,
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

    def materialize_band(ref: _RunRef) -> SimulationRun:
        if ref.run is not None:
            return ref.run
        return (band_loader or loader)(ref.id)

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
            runs=tuple((ref.band_id or "", materialize_band(ref).result) for ref in ordered),
        )
        if any(band.result.spec.site_ground != site_ground for band in analysis.bands):
            return LatestProjectResult(design_id, site_ground_incompatible=True)
        return LatestProjectResult(design_id, band_analysis=analysis)

    return LatestProjectResult(design_id)


def _compose_run(
    summary: SimulationRun,
    patterns: tuple[PatternSnapshot, ...],
) -> SimulationRun:
    """Return a new run with the requested pattern snapshots applied."""

    far_field_by_frequency = {pattern.frequency_hz: pattern.far_field for pattern in patterns}
    known_frequencies = {frequency.frequency_hz for frequency in summary.result.frequencies}
    missing = set(far_field_by_frequency) - known_frequencies
    if missing:
        raise ValueError(f"pattern frequencies are not in the run: {sorted(missing)}")
    frequencies = tuple(
        replace(
            frequency,
            far_field=far_field_by_frequency.get(
                frequency.frequency_hz,
                frequency.far_field,
            ),
        )
        for frequency in summary.result.frequencies
    )
    return replace(summary, result=replace(summary.result, frequencies=frequencies))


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
        self._summary_cache: dict[UUID, SimulationRun] = {}
        self._pattern_cache: dict[UUID, tuple[PatternSnapshot, ...]] = {}
        self._pattern_state: dict[UUID, PatternAvailability] = {}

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

    def _entry(self, run_id: UUID) -> RunIndexEntry:
        for entry in self.run_index:
            if entry.id == run_id:
                return entry
        raise ValueError(f"run is not indexed in the session: {run_id}")

    def latest_result(
        self,
        design_id: UUID,
        *,
        in_memory_runs: Sequence[SimulationRun] = (),
        site_ground: SiteGroundProfile | None = None,
        include_patterns: bool = True,
    ) -> LatestProjectResult:
        """Return the newest result for a design, loading only the winner.

        Already-materialized runs from the live project take precedence over
        the same run id in the store. The stale loser is never loaded. Set
        ``include_patterns=False`` to hydrate a pattern-free single-run summary;
        bands keep their full results because the band view compares patterns.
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
            loader=(self.load_run if include_patterns else self.load_run_without_patterns),
            band_loader=self.load_run if not include_patterns else None,
        )

    def pattern_state(self, run_id: UUID) -> PatternAvailability:
        """Return the explicit pattern state for one stored run."""

        cached = self._pattern_state.get(run_id)
        if cached is not None:
            return cached
        entry = self._entry(run_id)
        if self._store.pattern_storage is PatternStorage.EMBEDDED:
            run = self._summary_cache.get(run_id)
            if run is None:
                run = self._store.load_run_without_patterns(run_id)
                self._summary_cache[run_id] = run
                self._cache[run_id] = run
            state = (
                PatternAvailability.AVAILABLE
                if any(frequency.far_field for frequency in run.result.frequencies)
                else PatternAvailability.NO_PATTERN
            )
        else:
            state = (
                PatternAvailability.NOT_LOADED
                if self._store.pattern_count(entry.id)
                else PatternAvailability.NO_PATTERN
            )
        self._pattern_state[run_id] = state
        return state

    def load_run_without_patterns(self, run_id: UUID) -> SimulationRun:
        """Load the run metadata and results without reading pattern entries.

        For an embedded-pattern store this returns the fully materialized run,
        because the patterns are part of the same payload.
        """

        cached = self._summary_cache.get(run_id)
        if cached is not None:
            return cached
        run = self._store.load_run_without_patterns(run_id)
        self._summary_cache[run_id] = run
        if self._store.pattern_storage is PatternStorage.EMBEDDED:
            self._cache[run_id] = run
            self._pattern_state[run_id] = (
                PatternAvailability.AVAILABLE
                if any(frequency.far_field for frequency in run.result.frequencies)
                else PatternAvailability.NO_PATTERN
            )
        return run

    def load_patterns(self, run_id: UUID) -> tuple[PatternSnapshot, ...]:
        """Load and cache the far-field snapshots for one stored run."""

        cached = self._pattern_cache.get(run_id)
        if cached is not None:
            return cached
        self._entry(run_id)
        if self._store.pattern_storage is PatternStorage.EMBEDDED:
            run = self.load_run_without_patterns(run_id)
            patterns = tuple(
                PatternSnapshot(
                    frequency_hz=frequency.frequency_hz,
                    far_field=frequency.far_field,
                )
                for frequency in run.result.frequencies
                if frequency.far_field
            )
        else:
            patterns = self._store.load_patterns(run_id)
        self._pattern_cache[run_id] = patterns
        self._pattern_state[run_id] = (
            PatternAvailability.AVAILABLE if patterns else PatternAvailability.NO_PATTERN
        )
        return patterns

    def load_run(self, run_id: UUID) -> SimulationRun:
        cached = self._cache.get(run_id)
        if cached is not None:
            return cached
        if (
            self._store.pattern_storage is PatternStorage.ENTRIES
            and self.pattern_state(run_id) is PatternAvailability.NOT_LOADED
        ):
            run = self._store.load_run(run_id)
            self._summary_cache[run_id] = run
            self._cache[run_id] = run
            patterns = tuple(
                PatternSnapshot(
                    frequency_hz=frequency.frequency_hz,
                    far_field=frequency.far_field,
                )
                for frequency in run.result.frequencies
                if frequency.far_field
            )
            self._pattern_cache[run_id] = patterns
            self._pattern_state[run_id] = (
                PatternAvailability.AVAILABLE if patterns else PatternAvailability.NO_PATTERN
            )
            return run
        summary = self.load_run_without_patterns(run_id)
        state = self.pattern_state(run_id)
        if state is PatternAvailability.NO_PATTERN:
            self._cache[run_id] = summary
            return summary
        patterns = self.load_patterns(run_id)
        run = _compose_run(summary, patterns)
        self._cache[run_id] = run
        return run

    def adopt_loaded_run(self, run: SimulationRun) -> None:
        """Cache a fully loaded run produced by a background loader."""

        self._summary_cache[run.id] = run
        self._cache[run.id] = run
        patterns = tuple(
            PatternSnapshot(
                frequency_hz=frequency.frequency_hz,
                far_field=frequency.far_field,
            )
            for frequency in run.result.frequencies
            if frequency.far_field
        )
        self._pattern_cache[run.id] = patterns
        self._pattern_state[run.id] = (
            PatternAvailability.AVAILABLE if patterns else PatternAvailability.NO_PATTERN
        )

    def release_cached_patterns(self) -> None:
        """Drop loaded patterns while keeping pattern-free run summaries."""

        self._cache.clear()
        self._pattern_cache.clear()
        # Some paths also retain a full run in the summary cache: the
        # embedded-pattern store returns the full payload through
        # ``load_run_without_patterns``, and ``load_run``/``adopt_loaded_run``
        # cache the composed run as a summary too. Drop those entries so a
        # later pattern-free load cannot return far-field data.
        for run_id, summary in tuple(self._summary_cache.items()):
            if any(frequency.far_field for frequency in summary.result.frequencies):
                self._summary_cache.pop(run_id, None)
        for run_id, state in tuple(self._pattern_state.items()):
            if state is PatternAvailability.AVAILABLE:
                self._pattern_state.pop(run_id, None)

    def load_all_runs(self) -> tuple[SimulationRun, ...]:
        loaded = {run.id: run for run in self._cache.values()}
        for run in self._store.load_all_runs():
            loaded.setdefault(run.id, run)
            self._pattern_state[run.id] = (
                PatternAvailability.AVAILABLE
                if any(frequency.far_field for frequency in run.result.frequencies)
                else PatternAvailability.NO_PATTERN
            )
        ordered = [loaded[entry.id] for entry in self.run_index if entry.id in loaded]
        return tuple(ordered)

    def materialize(self) -> Project:
        return replace(self.project, simulation_runs=self.load_all_runs())

    def with_project(self, project: Project) -> ProjectSession:
        if project.simulation_runs:
            raise ValueError("a project session requires a run-free project")
        session = ProjectSession(project, self._store)
        session._cache = dict(self._cache)
        session._summary_cache = dict(self._summary_cache)
        session._pattern_cache = dict(self._pattern_cache)
        session._pattern_state = dict(self._pattern_state)
        return session

    def latest_run_id(self, design_id: UUID) -> UUID | None:
        latest: RunIndexEntry | None = None
        for entry in self.run_index:
            if entry.design_id != design_id or entry.band_id is not None:
                continue
            if latest is None or entry.created_at >= latest.created_at:
                latest = entry
        return latest.id if latest is not None else None

    def latest_run(self, design_id: UUID) -> SimulationRun | None:
        run_id = self.latest_run_id(design_id)
        return self.load_run(run_id) if run_id is not None else None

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
