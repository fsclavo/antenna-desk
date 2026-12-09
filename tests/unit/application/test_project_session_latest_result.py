# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Latest-project-result selection from the run index."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

from antennadesk.application.project_session import (
    PatternSnapshot,
    PatternStorage,
    ProjectSession,
    RunIndexEntry,
    latest_project_result,
)
from antennadesk.application.use_cases.create_dipole_project import (
    CreateDipoleProject,
    CreateDipoleProjectCommand,
)
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.environment.site_ground import SiteGroundProfile
from antennadesk.domain.projects.project import Project
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationResult, SimulationStatus
from antennadesk.domain.simulation.run import SimulationRun
from antennadesk.domain.simulation.solver import SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec

BASE_TIME = datetime(2026, 12, 2, tzinfo=UTC)
FREQUENCY_HZ = 7_100_000.0


class RecordingStore:
    def __init__(self, runs: tuple[SimulationRun, ...]) -> None:
        self.runs = {run.id: run for run in runs}
        self.loaded: list[UUID] = []
        self.fail_ids: set[UUID] = set()

    @property
    def run_index(self) -> tuple[RunIndexEntry, ...]:
        return tuple(
            RunIndexEntry(
                id=run.id,
                design_id=run.design_id,
                created_at=run.created_at,
                band_id=run.band_id,
                batch_id=run.batch_id,
            )
            for run in self.runs.values()
        )

    @property
    def pattern_storage(self) -> PatternStorage:
        return PatternStorage.EMBEDDED

    def pattern_count(self, run_id: UUID) -> int:
        return 0

    def load_run_without_patterns(self, run_id: UUID) -> SimulationRun:
        return self.load_run(run_id)

    def load_patterns(self, run_id: UUID) -> tuple[PatternSnapshot, ...]:
        return tuple(
            PatternSnapshot(
                frequency_hz=frequency.frequency_hz,
                far_field=frequency.far_field,
            )
            for frequency in self.load_run(run_id).result.frequencies
            if frequency.far_field
        )

    def load_run(self, run_id: UUID) -> SimulationRun:
        if run_id in self.fail_ids:
            raise ValueError("this run must not be loaded")
        self.loaded.append(run_id)
        return self.runs[run_id]

    def load_all_runs(self) -> tuple[SimulationRun, ...]:
        return tuple(self.runs.values())


def _project() -> Project:
    return CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="Latest result",
            variant_name="Dipole",
            parameters=DipoleParameters(
                frequency_hz=FREQUENCY_HZ,
                total_length_m=20.0,
                height_m=8.0,
            ),
        ),
        now=BASE_TIME,
    )


def _run(
    design_id: UUID,
    offset_s: int,
    *,
    band_id: str | None = None,
    batch_id: UUID | None = None,
    site_ground: SiteGroundProfile | None = None,
) -> SimulationRun:
    result = SimulationResult(
        status=SimulationStatus.COMPLETED,
        spec=SimulationSpec(
            frequency_plan=FrequencyPlan.single(FREQUENCY_HZ),
            site_ground=site_ground,
        ),
        model_fingerprint="a" * 64,
        solver=SolverMetadata(name="fake", version="1.0"),
        frequencies=(),
    )
    return SimulationRun(
        id=uuid4(),
        design_id=design_id,
        created_at=BASE_TIME + timedelta(seconds=offset_s),
        result=result,
        band_id=band_id,
        batch_id=batch_id,
    )


def test_newer_batch_loads_only_the_batch() -> None:
    project = _project()
    design_id = project.designs[0].id
    batch_id = uuid4()
    single = _run(design_id, 0)
    low_band = _run(design_id, 10, band_id="40m", batch_id=batch_id)
    high_band = _run(design_id, 11, band_id="20m", batch_id=batch_id)
    store = RecordingStore((low_band, single, high_band))

    result = ProjectSession(project, store).latest_result(design_id)

    assert result.band_analysis is not None
    assert result.run is None
    assert store.loaded == [low_band.id, high_band.id]
    assert result.selected_band_id == "40m"


def test_newer_single_loads_only_the_single() -> None:
    project = _project()
    design_id = project.designs[0].id
    batch_id = uuid4()
    low_band = _run(design_id, 0, band_id="40m", batch_id=batch_id)
    high_band = _run(design_id, 1, band_id="20m", batch_id=batch_id)
    single = _run(design_id, 10)
    store = RecordingStore((low_band, high_band, single))

    result = ProjectSession(project, store).latest_result(design_id)

    assert result.run is not None
    assert result.band_analysis is None
    assert store.loaded == [single.id]


def test_equal_timestamps_keep_the_batch() -> None:
    project = _project()
    design_id = project.designs[0].id
    batch_id = uuid4()
    single = _run(design_id, 5)
    low_band = _run(design_id, 5, band_id="40m", batch_id=batch_id)
    high_band = _run(design_id, 6, band_id="20m", batch_id=batch_id)
    store = RecordingStore((single, low_band, high_band))

    result = ProjectSession(project, store).latest_result(design_id)

    assert result.band_analysis is not None
    assert result.run is None
    assert store.loaded == [low_band.id, high_band.id]


def test_a_corrupt_stale_loser_does_not_affect_the_batch() -> None:
    project = _project()
    design_id = project.designs[0].id
    batch_id = uuid4()
    single = _run(design_id, 0)
    band = _run(design_id, 10, band_id="40m", batch_id=batch_id)
    store = RecordingStore((single, band))
    store.fail_ids.add(single.id)

    result = ProjectSession(project, store).latest_result(design_id)

    assert result.band_analysis is not None
    assert store.loaded == [band.id]


def test_site_ground_incompatible_winner_returns_no_result() -> None:
    project = _project()
    design_id = project.designs[0].id
    profile = SiteGroundProfile(
        second_medium_relative_permittivity=13.0,
        second_medium_conductivity_s_per_m=0.005,
        edge_distance_m=50.0,
    )
    compatible_older = _run(design_id, 0)
    incompatible_newer = _run(design_id, 10)
    store = RecordingStore((compatible_older, incompatible_newer))

    result = ProjectSession(project, store).latest_result(
        design_id,
        site_ground=profile,
    )

    assert result.result is None
    assert result.run is None
    assert result.band_analysis is None
    assert result.site_ground_incompatible is True
    assert store.loaded == [incompatible_newer.id]


def test_a_design_without_runs_returns_no_result() -> None:
    project = _project()
    design_id = project.designs[0].id

    result = ProjectSession(project, RecordingStore(())).latest_result(design_id)

    assert result.result is None
    assert result.band_analysis is None
    assert result.run is None
    assert result.site_ground_incompatible is False


def test_a_newer_in_memory_run_wins_without_loading() -> None:
    project = _project()
    design_id = project.designs[0].id
    batch_id = uuid4()
    stored = _run(design_id, 0, band_id="40m", batch_id=batch_id)
    in_memory = _run(design_id, 10)
    store = RecordingStore((stored,))

    result = ProjectSession(project, store).latest_result(
        design_id,
        in_memory_runs=(in_memory,),
    )

    assert result.run is in_memory
    assert result.band_analysis is None
    assert store.loaded == []


def test_materialized_runs_use_the_same_selection_without_a_session() -> None:
    project = _project()
    design_id = project.designs[0].id
    batch_id = uuid4()
    older = _run(design_id, 0)
    newer = _run(design_id, 10, band_id="40m", batch_id=batch_id)

    result = latest_project_result((older, newer), design_id=design_id)

    assert result.band_analysis is not None
    assert result.run is None
    assert result.selected_band_id == "40m"
