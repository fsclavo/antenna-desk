# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Validated, deterministic ZIP project container.

The container replaces the previous gzip JSON envelope. It keeps the project
metadata, each design, each simulation run, optional raw solver text, and each
optimization summary in separate entries so limits are enforceable per entry
and a future session can load runs lazily.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
import zipfile
import zlib
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass, replace
from datetime import datetime
from pathlib import Path, PurePosixPath
from typing import IO, Literal, TypeVar, cast
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator

from .. import __version__
from ..application.project_limits import (
    MAX_CONTAINER_BYTES,
    MAX_ENTRIES,
    MAX_ENTRY_BYTES,
    MAX_MANIFEST_BYTES,
    MAX_PATH_BYTES,
    MAX_PROJECT_UNCOMPRESSED_BYTES,
)
from ..application.project_payload import PreparedProject, PreparedSpool, ProjectLimits
from ..application.project_session import (
    PatternSnapshot,
    PatternStorage,
    ProjectSession,
)
from ..application.project_session import (
    RunIndexEntry as ApplicationRunIndexEntry,
)
from ..domain.projects.project import Project
from ..domain.simulation.run import SimulationRun
from ..durability import fsync_directory
from .constants import (
    CONTAINER_FORMAT,
    CONTAINER_VERSION,
    PROJECT_FORMAT,
    SCHEMA_VERSION,
)
from .container_writer import ContainerSpool, StagedEntry
from .errors import ProjectFormatError, ProjectTooLargeError, UnsupportedSchemaVersion
from .schema import (
    DesignPayload,
    FarFieldPointPayload,
    OptimizationSummaryPayload,
    ProjectDocument,
    ProjectMetadataDocument,
    ProjectMetadataPayload,
    ProjectPayload,
    SimulationRunPayload,
    project_from_document,
    project_payload_from_project,
    simulation_run_from_payload,
    simulation_run_payload_from_run,
)

MANIFEST_NAME = "manifest.json"
PROJECT_NAME = "project.json"
DESIGN_DIR = "designs"
RUN_DIR = "runs"
PATTERN_DIR = "patterns"
PATTERN_INDEX_NAME = "index.json"
OPTIMIZATION_DIR = "optimizations"
RAW_INPUT_SUFFIX = ".raw-input.txt"
RAW_OUTPUT_SUFFIX = ".raw-output.txt"

DESIGN_FORMAT: Literal["antennadesk.design"] = "antennadesk.design"
RUN_FORMAT: Literal["antennadesk.run"] = "antennadesk.run"
PATTERN_FORMAT: Literal["antennadesk.pattern"] = "antennadesk.pattern"
PATTERN_INDEX_FORMAT: Literal["antennadesk.pattern-index"] = "antennadesk.pattern-index"
OPTIMIZATION_FORMAT: Literal["antennadesk.optimization"] = "antennadesk.optimization"

_ModelT = TypeVar("_ModelT", bound=BaseModel)
_ENTRY_NAME = re.compile(r"^[A-Za-z0-9._/-]+$")


class ContainerModel(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        frozen=True,
        allow_inf_nan=False,
    )


EntryKind = Literal[
    "metadata",
    "design",
    "run",
    "raw-input",
    "raw-output",
    "pattern",
    "pattern-index",
    "optimization",
]


class ManifestEntry(ContainerModel):
    path: str = Field(min_length=1)
    kind: EntryKind
    uncompressed_bytes: int = Field(ge=0)
    compressed_bytes: int = Field(ge=0)
    crc32: int = Field(ge=0, le=0xFFFFFFFF)
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")


class PatternIndexEntry(ContainerModel):
    ordinal: int = Field(ge=0)
    path: str = Field(min_length=1)
    frequency_hz: float = Field(gt=0.0)
    point_count: int = Field(ge=0)
    uncompressed_bytes: int = Field(ge=0)
    compressed_bytes: int = Field(ge=0)
    crc32: int = Field(ge=0, le=0xFFFFFFFF)
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")


class RunIndexEntry(ContainerModel):
    id: UUID
    design_id: UUID
    created_at: datetime
    band_id: str | None = None
    batch_id: UUID | None = None
    patterns: list[PatternIndexEntry] = Field(default_factory=list)

    @model_validator(mode="after")
    def _validate(self) -> RunIndexEntry:
        if self.created_at.tzinfo is None or self.created_at.utcoffset() is None:
            raise ValueError("run created_at must be timezone-aware")
        if self.band_id is None and self.batch_id is not None:
            raise ValueError("a band-analysis run requires a band_id")
        if self.band_id is not None and self.batch_id is None:
            raise ValueError("a band run requires a batch_id")
        ordinals = [pattern.ordinal for pattern in self.patterns]
        if ordinals != list(range(len(ordinals))):
            raise ValueError("run pattern ordinals must be contiguous and ordered")
        paths = [pattern.path for pattern in self.patterns]
        if len(paths) != len(set(paths)):
            raise ValueError("duplicate run pattern path")
        return self


class RetentionPayload(ContainerModel):
    retained_run_ids: list[UUID] = Field(default_factory=list)


class ProjectManifest(ContainerModel):
    format: Literal["antennadesk.project"]
    container_version: int = Field(ge=1)
    schema_version: int = Field(ge=1)
    project_id: UUID
    project_name: str = Field(min_length=1)
    application_version: str = Field(min_length=1)
    created_at: datetime
    updated_at: datetime
    design_ids: list[UUID] = Field(default_factory=list)
    runs: list[RunIndexEntry] = Field(default_factory=list)
    entries: list[ManifestEntry] = Field(default_factory=list)
    retention: RetentionPayload = Field(default_factory=RetentionPayload)

    @model_validator(mode="after")
    def _validate_entries(self) -> ProjectManifest:
        paths = [entry.path for entry in self.entries]
        if len(paths) != len(set(paths)):
            raise ValueError("duplicate manifest entry path")
        folded = [path.casefold() for path in paths]
        if len(folded) != len(set(folded)):
            raise ValueError("case-insensitive duplicate manifest entry path")
        if MANIFEST_NAME in paths:
            raise ValueError("manifest.json must not list itself")
        if PROJECT_NAME not in paths:
            raise ValueError("manifest is missing the project metadata entry")
        if len(self.design_ids) != len(set(self.design_ids)):
            raise ValueError("duplicate manifest design id")
        run_ids = [run.id for run in self.runs]
        if len(run_ids) != len(set(run_ids)):
            raise ValueError("duplicate manifest run id")
        known_designs = set(self.design_ids)
        for run in self.runs:
            if run.design_id not in known_designs:
                raise ValueError("manifest run references an unknown design")
        for name, value in (
            ("created_at", self.created_at),
            ("updated_at", self.updated_at),
        ):
            if value.tzinfo is None or value.utcoffset() is None:
                raise ValueError(f"{name} must be timezone-aware")
        if self.updated_at < self.created_at:
            raise ValueError("updated_at must not be earlier than created_at")
        return self


class DesignDocument(ContainerModel):
    format: Literal["antennadesk.design"]
    schema_version: int
    design: DesignPayload

    @model_validator(mode="after")
    def _validate(self) -> DesignDocument:
        if self.schema_version != SCHEMA_VERSION:
            raise ValueError("unsupported design schema version")
        if self.design.optimization_summary is not None:
            raise ValueError("design entry must not embed an optimization summary")
        return self


class RunDocument(ContainerModel):
    format: Literal["antennadesk.run"]
    schema_version: int
    pattern_count: int = Field(default=0, ge=0)
    run: SimulationRunPayload

    @model_validator(mode="after")
    def _validate(self) -> RunDocument:
        if self.schema_version != SCHEMA_VERSION:
            raise ValueError("unsupported run schema version")
        return self


class PatternIndexItem(ContainerModel):
    ordinal: int = Field(ge=0)
    path: str = Field(min_length=1)
    frequency_hz: float = Field(gt=0.0)
    point_count: int = Field(ge=0)


class PatternIndexDocument(ContainerModel):
    format: Literal["antennadesk.pattern-index"]
    schema_version: int
    entries: list[PatternIndexItem] = Field(default_factory=list)

    @model_validator(mode="after")
    def _validate(self) -> PatternIndexDocument:
        if self.schema_version != SCHEMA_VERSION:
            raise ValueError("unsupported pattern index schema version")
        ordinals = [entry.ordinal for entry in self.entries]
        if ordinals != list(range(len(ordinals))):
            raise ValueError("pattern index ordinals must be contiguous and ordered")
        paths = [entry.path for entry in self.entries]
        if len(paths) != len(set(paths)):
            raise ValueError("duplicate pattern index path")
        return self


class PatternDocument(ContainerModel):
    format: Literal["antennadesk.pattern"]
    schema_version: int
    frequency_hz: float = Field(gt=0.0)
    points: list[FarFieldPointPayload] = Field(default_factory=list)

    @model_validator(mode="after")
    def _validate(self) -> PatternDocument:
        if self.schema_version != SCHEMA_VERSION:
            raise ValueError("unsupported pattern schema version")
        return self


@dataclass(frozen=True, slots=True)
class PatternDescriptor:
    run_id: UUID
    ordinal: int
    path: str
    frequency_hz: float
    point_count: int


class OptimizationDocument(ContainerModel):
    format: Literal["antennadesk.optimization"]
    schema_version: int
    design_id: UUID
    summary: OptimizationSummaryPayload

    @model_validator(mode="after")
    def _validate(self) -> OptimizationDocument:
        if self.schema_version != SCHEMA_VERSION:
            raise ValueError("unsupported optimization schema version")
        return self


def _migrate_level_matching_networks(
    value: object,
    inherited_count: int | None = None,
) -> None:
    """Expand the schema-65 common level network into one entry per level."""

    if isinstance(value, list):
        for item in value:
            _migrate_level_matching_networks(item, inherited_count)
        return
    if not isinstance(value, dict):
        return
    count = inherited_count
    for key in ("count", "port_count"):
        candidate = value.get(key)
        if isinstance(candidate, int) and not isinstance(candidate, bool):
            count = candidate
    if "level_matching_network" in value:
        common = value.pop("level_matching_network")
        if "level_matching_networks" not in value:
            if common is None or not isinstance(count, int) or count <= 0:
                value["level_matching_networks"] = []
            else:
                value["level_matching_networks"] = [common for _ in range(count)]
    for child in value.values():
        _migrate_level_matching_networks(child, count)


class ProjectContainerRepository:
    """Read and write versioned ZIP project containers.

    The reader accepts container version 1 and the current schema, plus the
    migration path for schemas 59 through 85. Previous gzip/plain-JSON files
    are rejected deliberately; the project has not shipped to users yet.
    """

    # -- public repository API ------------------------------------------------

    def save(self, project: Project, path: Path) -> None:
        prepared = self.prepare_payload(project)
        try:
            self.write_payload(path, prepared)
        finally:
            prepared.close()

    def prepare_payload(self, project: Project) -> PreparedProject:
        _validate_run_frequency_uniqueness(project)
        limits = self._limits()
        spool = ContainerSpool(limits)
        pattern_descriptors: list[PatternDescriptor] = []
        try:
            for path, kind, data in self._iter_project_entries(project, pattern_descriptors):
                spool.add_bytes(path, kind, data)
            staged = spool.close_stage()
            manifest = self._build_manifest(
                project,
                staged,
                limits,
                pattern_descriptors=pattern_descriptors,
            )
            size = spool.write_container(manifest, MANIFEST_NAME)
            expanded = sum(entry.uncompressed_bytes for entry in staged) + len(manifest)
            return self._prepared_from_spool(
                spool,
                size=size,
                entry_count=len(staged) + 1,
                expanded_bytes=expanded,
                limits=limits,
            )
        except BaseException:
            spool.cleanup()
            raise

    def prepare_session_payload(
        self,
        session: ProjectSession,
        project: Project,
        *,
        retained_only: bool = False,
    ) -> PreparedProject:
        """Prepare a save that copies unloaded runs instead of materializing them.

        Runs already present in ``project.simulation_runs`` are serialized
        normally. Unchanged runs are copied as validated container entries from
        the session's source container. If a custom store or a compaction with
        new in-memory runs makes that impossible, the call falls back to a full
        materialization.
        """

        _validate_run_frequency_uniqueness(project)
        store = session.run_store
        if (
            not isinstance(store, ContainerRunStore)
            or store.manifest.container_version != CONTAINER_VERSION
            or (retained_only and project.simulation_runs)
        ):
            full = session.materialize()
            if project.simulation_runs:
                merged = {run.id: run for run in full.simulation_runs}
                merged.update({run.id: run for run in project.simulation_runs})
                full = replace(full, simulation_runs=tuple(merged.values()))
            if retained_only:
                full = full.with_latest_simulation_runs_only(updated_at=project.updated_at)
            return self.prepare_payload(full)

        design_ids = {design.id for design in project.designs}
        existing_ids = {run.id for run in project.simulation_runs}
        retained_ids = set(session.retained_run_ids())
        source_runs = [
            index
            for index in store.manifest.runs
            if index.design_id in design_ids
            and index.id not in existing_ids
            and (not retained_only or index.id in retained_ids)
        ]
        runs = list(source_runs) + [
            RunIndexEntry(
                id=run.id,
                design_id=run.design_id,
                created_at=run.created_at,
                band_id=run.band_id,
                batch_id=run.batch_id,
            )
            for run in project.simulation_runs
        ]
        retained = [index.id for index in source_runs if index.id in retained_ids] + [
            run.id for run in project.simulation_runs
        ]

        limits = self._limits()
        spool = ContainerSpool(limits)
        pattern_descriptors: list[PatternDescriptor] = []
        try:
            for path, kind, data in self._iter_project_entries(project, pattern_descriptors):
                spool.add_bytes(path, kind, data)
            with store.copied_entry_streams([index.id for index in source_runs]) as streams:
                for path, listed, source in streams:
                    copied_kind = _kind_for_path(path)
                    if copied_kind is None:
                        raise ProjectFormatError(f"unexpected copied run entry: {path}")
                    staged = spool.add_stream(
                        path,
                        copied_kind,
                        source,
                        expected_bytes=listed.uncompressed_bytes,
                    )
                    self._verify_copied_entry(staged, listed)
            staged_entries = spool.close_stage()
            manifest = self._build_manifest(
                project,
                staged_entries,
                limits,
                runs=runs,
                retained_run_ids=retained,
                pattern_descriptors=pattern_descriptors,
            )
            size = spool.write_container(manifest, MANIFEST_NAME)
            expanded = sum(entry.uncompressed_bytes for entry in staged_entries) + len(manifest)
            return self._prepared_from_spool(
                spool,
                size=size,
                entry_count=len(staged_entries) + 1,
                expanded_bytes=expanded,
                limits=limits,
            )
        except BaseException:
            spool.cleanup()
            raise

    def _limits(self) -> ProjectLimits:
        return ProjectLimits(
            container_bytes=MAX_CONTAINER_BYTES,
            expanded_bytes=MAX_PROJECT_UNCOMPRESSED_BYTES,
            manifest_bytes=MAX_MANIFEST_BYTES,
            entry_bytes=MAX_ENTRY_BYTES,
            entries=MAX_ENTRIES,
            path_bytes=MAX_PATH_BYTES,
        )

    def _prepared_from_spool(
        self,
        spool: ContainerSpool,
        *,
        size: int,
        entry_count: int,
        expanded_bytes: int,
        limits: ProjectLimits,
    ) -> PreparedProject:
        if expanded_bytes > limits.expanded_bytes:
            raise ProjectTooLargeError(
                "project entries are too large when expanded "
                f"({expanded_bytes} bytes; limit is {limits.expanded_bytes} bytes)",
                size=expanded_bytes,
                limit=limits.expanded_bytes,
                expanded=True,
            )
        if size > limits.container_bytes:
            raise ProjectTooLargeError(
                "project container is too large "
                f"({size} bytes; limit is {limits.container_bytes} bytes)",
                size=size,
                limit=limits.container_bytes,
                expanded=False,
            )
        directory = spool.release_directory()
        return PreparedProject(
            entry_count=entry_count,
            expanded_bytes=expanded_bytes,
            limits=limits,
            spool=PreparedSpool(
                path=spool.container_path,
                compressed_bytes=size,
                owner=directory,
            ),
        )

    @staticmethod
    def _verify_copied_entry(staged: StagedEntry, listed: ManifestEntry) -> None:
        if staged.uncompressed_bytes != listed.uncompressed_bytes:
            raise ProjectFormatError(f"size mismatch for project entry {staged.path}")
        if staged.crc32 != listed.crc32:
            raise ProjectFormatError(f"CRC mismatch for project entry {staged.path}")
        if staged.sha256 != listed.sha256:
            raise ProjectFormatError(f"SHA-256 mismatch for project entry {staged.path}")
        if listed.kind != staged.kind:
            raise ProjectFormatError(f"manifest kind does not match entry path: {staged.path}")

    def write_payload(self, path: Path, payload: PreparedProject) -> None:
        if payload.compressed_bytes > MAX_CONTAINER_BYTES:
            raise ProjectTooLargeError(
                "project container is too large "
                f"({payload.compressed_bytes} bytes; limit is {MAX_CONTAINER_BYTES} bytes)",
                size=payload.compressed_bytes,
                limit=MAX_CONTAINER_BYTES,
                expanded=False,
            )
        try:
            with payload.open_binary() as stream:
                valid_zip = zipfile.is_zipfile(stream)
        except OSError as exc:
            raise ProjectFormatError(f"could not read prepared project payload: {exc}") from exc
        if not valid_zip:
            raise ProjectFormatError("prepared project payload is not a valid ZIP container")
        self._atomic_write_prepared(Path(path), payload)

    def load(self, path: Path) -> Project:
        return self.open_session(path).materialize()

    def open_session(self, path: Path) -> ProjectSession:
        path = self._check_path(path)
        try:
            with zipfile.ZipFile(path) as archive:
                infos = archive.infolist()
                self._validate_archive_entries(infos)
                manifest = self._require_manifest(archive, infos)
                manifest_info = next(info for info in infos if info.filename == MANIFEST_NAME)
                self._check_manifest_expanded_size(manifest, manifest_info.file_size)
                listed = {entry.path: entry for entry in manifest.entries}
                self._check_entry_set(infos, listed)
                metadata_entries = {
                    entry_path: entry
                    for entry_path, entry in listed.items()
                    if not _is_run_entry(entry_path)
                }
                data = self._read_entries(archive, infos, metadata_entries)
                metadata = self._parse_document(
                    ProjectMetadataDocument,
                    data[PROJECT_NAME],
                    PROJECT_NAME,
                )
                designs = self._read_designs(data)
                self._check_manifest_index(manifest, designs)
                project = self._project_from_parts(metadata, designs, [])
                return ProjectSession(project, ContainerRunStore(path, manifest, self))
        except zipfile.BadZipFile as exc:
            with path.open("rb") as handle:
                first = handle.read(1)
            if first in (b"{", b"\x1f"):
                raise ProjectFormatError(
                    "unsupported legacy project format; resave the project with this version"
                ) from exc
            raise ProjectFormatError(f"project container is not a valid ZIP file: {exc}") from exc
        except OSError as exc:
            raise ProjectFormatError(f"could not read project file: {exc}") from exc

    def open_design_only(self, path: Path) -> Project:
        """Recover the metadata and designs while ignoring every run entry."""

        path = self._check_path(path)
        try:
            with zipfile.ZipFile(path) as archive:
                infos = archive.infolist()
                self._validate_archive_entries(infos)
                manifest = self._require_manifest(archive, infos)
                listed = {entry.path: entry for entry in manifest.entries}
                actual = {info.filename for info in infos}
                metadata_entries = {
                    entry_path: entry
                    for entry_path, entry in listed.items()
                    if not _is_run_entry(entry_path) and entry_path in actual
                }
                if PROJECT_NAME not in metadata_entries:
                    raise ProjectFormatError(
                        "project container is missing the metadata entry for recovery"
                    )
                data = self._read_entries(archive, infos, metadata_entries)
                metadata = self._parse_document(
                    ProjectMetadataDocument,
                    data[PROJECT_NAME],
                    PROJECT_NAME,
                )
                designs = self._read_designs(data)
                return self._project_from_parts(metadata, designs, [])
        except zipfile.BadZipFile as exc:
            raise ProjectFormatError(f"project container is not a valid ZIP file: {exc}") from exc
        except OSError as exc:
            raise ProjectFormatError(f"could not read project file: {exc}") from exc

    def _check_path(self, path: Path) -> Path:
        path = Path(path)
        if not path.is_file():
            raise ProjectFormatError(f"project file not found: {path}")
        try:
            size = path.stat().st_size
        except OSError as exc:
            raise ProjectFormatError(f"could not read project file: {exc}") from exc
        if size > MAX_CONTAINER_BYTES:
            raise ProjectTooLargeError(
                "project container is too large "
                f"({size} bytes; limit is {MAX_CONTAINER_BYTES} bytes)",
                size=size,
                limit=MAX_CONTAINER_BYTES,
                expanded=False,
            )
        return path

    def _require_manifest(
        self,
        archive: zipfile.ZipFile,
        infos: list[zipfile.ZipInfo],
    ) -> ProjectManifest:
        manifest_info = next(
            (info for info in infos if info.filename == MANIFEST_NAME),
            None,
        )
        if manifest_info is None:
            raise ProjectFormatError("project container is missing manifest.json")
        manifest = self._read_manifest(archive, manifest_info)
        if manifest.container_version not in (1, CONTAINER_VERSION):
            raise ProjectFormatError(
                f"unsupported project container version {manifest.container_version}"
            )
        if manifest.schema_version not in (
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            SCHEMA_VERSION,
        ):
            raise UnsupportedSchemaVersion(
                found=manifest.schema_version,
                supported=SCHEMA_VERSION,
            )
        if manifest.schema_version != SCHEMA_VERSION:
            manifest = manifest.model_copy(update={"schema_version": SCHEMA_VERSION})
        return manifest

    @staticmethod
    def _check_entry_set(
        infos: list[zipfile.ZipInfo],
        listed: dict[str, ManifestEntry],
    ) -> None:
        actual = {info.filename for info in infos if info.filename != MANIFEST_NAME}
        if set(listed) != actual:
            missing = sorted(set(listed) - actual)
            extra = sorted(actual - set(listed))
            raise ProjectFormatError(
                f"manifest/ZIP entry mismatch (missing={missing}, extra={extra})"
            )

    def _check_manifest_index(
        self,
        manifest: ProjectManifest,
        designs: list[DesignPayload],
    ) -> None:
        design_ids = {design.id for design in designs}
        if set(manifest.design_ids) != design_ids:
            raise ProjectFormatError("manifest design index does not match the design entries")
        run_ids = {entry.id for entry in manifest.runs}
        direct_run_ids = {
            _uuid_from_path(entry.path, RUN_DIR, ".json")
            for entry in manifest.entries
            if _is_direct_run_entry(entry.path)
        }
        if run_ids != direct_run_ids:
            raise ProjectFormatError("manifest run index does not match the run entries")
        pattern_paths: dict[UUID, set[str]] = {}
        entries_by_path = {entry.path: entry for entry in manifest.entries}
        for entry in manifest.entries:
            if not _is_pattern_entry(entry.path):
                continue
            run_id = _pattern_run_id(entry.path)
            pattern_paths.setdefault(run_id, set()).add(entry.path)
        for run in manifest.runs:
            actual = pattern_paths.pop(run.id, set())
            expected = {pattern.path for pattern in run.patterns}
            if not run.patterns:
                if actual:
                    raise ProjectFormatError(
                        f"run has pattern entries but no pattern index: {run.id}"
                    )
                continue
            index_path = _pattern_index_path(run.id)
            if index_path not in actual:
                raise ProjectFormatError(f"run is missing its pattern index: {run.id}")
            if actual != expected | {index_path}:
                raise ProjectFormatError(
                    f"manifest pattern index does not match the entries for run {run.id}"
                )
            for ordinal, pattern in enumerate(run.patterns):
                if pattern.ordinal != ordinal:
                    raise ProjectFormatError(f"run pattern ordinals are not contiguous: {run.id}")
                if pattern.path != _pattern_path(run.id, ordinal):
                    raise ProjectFormatError(
                        f"run pattern path does not match its ordinal: {pattern.path}"
                    )
                entry = entries_by_path[pattern.path]
                if entry.kind != "pattern":
                    raise ProjectFormatError(
                        f"pattern index does not reference a pattern entry: {pattern.path}"
                    )
                if (
                    pattern.uncompressed_bytes != entry.uncompressed_bytes
                    or pattern.compressed_bytes != entry.compressed_bytes
                    or pattern.crc32 != entry.crc32
                    or pattern.sha256 != entry.sha256
                ):
                    raise ProjectFormatError(
                        f"pattern index metadata does not match the entry: {pattern.path}"
                    )
        if pattern_paths:
            raise ProjectFormatError("pattern entries reference an unknown run")

    def _project_from_parts(
        self,
        metadata: ProjectMetadataDocument,
        designs: list[DesignPayload],
        runs: list[SimulationRunPayload],
    ) -> Project:
        try:
            payload = ProjectPayload(
                **metadata.project.model_dump(mode="json"),
                designs=designs,
                simulation_runs=runs,
            )
            document = ProjectDocument(
                format=PROJECT_FORMAT,
                schema_version=SCHEMA_VERSION,
                project=payload,
            )
            return project_from_document(document)
        except ValidationError as exc:
            raise ProjectFormatError(f"invalid project data: {exc}") from exc
        except ValueError as exc:
            raise ProjectFormatError(f"invalid project data: {exc}") from exc

    def serialized_size(self, project: Project) -> int:
        prepared = self.prepare_payload(project)
        try:
            return prepared.compressed_bytes
        finally:
            prepared.close()

    # -- write ----------------------------------------------------------------

    def _iter_project_entries(
        self,
        project: Project,
        pattern_descriptors: list[PatternDescriptor] | None = None,
    ) -> Iterator[tuple[str, EntryKind, bytes]]:
        payload = project_payload_from_project(project, include_runs=False)
        project_data = payload.model_dump(mode="json")
        project_data.pop("designs", None)
        project_data.pop("simulation_runs", None)
        metadata = ProjectMetadataDocument(
            format=PROJECT_FORMAT,
            schema_version=SCHEMA_VERSION,
            project=ProjectMetadataPayload.model_validate(project_data),
        )
        yield PROJECT_NAME, "metadata", _json_bytes(metadata)
        for design in payload.designs:
            design_data = design.model_dump(mode="json")
            summary = design_data.pop("optimization_summary", None)
            design_document = DesignDocument(
                format=DESIGN_FORMAT,
                schema_version=SCHEMA_VERSION,
                design=DesignPayload.model_validate(design_data),
            )
            yield f"{DESIGN_DIR}/{design.id}.json", "design", _json_bytes(design_document)
            if summary is not None:
                optimization = OptimizationDocument(
                    format=OPTIMIZATION_FORMAT,
                    schema_version=SCHEMA_VERSION,
                    design_id=design.id,
                    summary=OptimizationSummaryPayload.model_validate(summary),
                )
                yield (
                    f"{OPTIMIZATION_DIR}/{design.id}.json",
                    "optimization",
                    _json_bytes(optimization),
                )
        for domain_run in project.simulation_runs:
            run = simulation_run_payload_from_run(domain_run)
            run_data = run.model_dump(mode="json")
            result = run_data["result"]
            raw_input = result.pop("raw_input", "")
            raw_output = result.pop("raw_output", "")
            pattern_entries: list[PatternIndexItem] = []
            for frequency_index, _frequency in enumerate(run.result.frequencies):
                run_data["result"]["frequencies"][frequency_index].pop("far_field", None)
            pattern_frequencies = sorted(
                (frequency for frequency in run.result.frequencies if frequency.far_field),
                key=lambda frequency: frequency.frequency_hz,
            )
            for pattern_ordinal, frequency in enumerate(pattern_frequencies):
                path = _pattern_path(run.id, pattern_ordinal)
                pattern_document = PatternDocument(
                    format=PATTERN_FORMAT,
                    schema_version=SCHEMA_VERSION,
                    frequency_hz=frequency.frequency_hz,
                    points=frequency.far_field,
                )
                pattern_entries.append(
                    PatternIndexItem(
                        ordinal=pattern_ordinal,
                        path=path,
                        frequency_hz=frequency.frequency_hz,
                        point_count=len(frequency.far_field),
                    )
                )
                if pattern_descriptors is not None:
                    pattern_descriptors.append(
                        PatternDescriptor(
                            run_id=run.id,
                            ordinal=pattern_ordinal,
                            path=path,
                            frequency_hz=frequency.frequency_hz,
                            point_count=len(frequency.far_field),
                        )
                    )
                yield path, "pattern", _json_bytes(pattern_document)
            if pattern_entries:
                index_document = PatternIndexDocument(
                    format=PATTERN_INDEX_FORMAT,
                    schema_version=SCHEMA_VERSION,
                    entries=pattern_entries,
                )
                yield (
                    _pattern_index_path(run.id),
                    "pattern-index",
                    _json_bytes(index_document),
                )
            run_document = RunDocument(
                format=RUN_FORMAT,
                schema_version=SCHEMA_VERSION,
                pattern_count=len(pattern_entries),
                run=SimulationRunPayload.model_validate(run_data),
            )
            yield f"{RUN_DIR}/{run.id}.json", "run", _json_bytes(run_document)
            if raw_input:
                yield (
                    f"{RUN_DIR}/{run.id}{RAW_INPUT_SUFFIX}",
                    "raw-input",
                    raw_input.encode("utf-8"),
                )
            if raw_output:
                yield (
                    f"{RUN_DIR}/{run.id}{RAW_OUTPUT_SUFFIX}",
                    "raw-output",
                    raw_output.encode("utf-8"),
                )

    def _build_manifest(
        self,
        project: Project,
        staged: Iterable[StagedEntry],
        limits: ProjectLimits,
        *,
        runs: list[RunIndexEntry] | None = None,
        retained_run_ids: list[UUID] | None = None,
        pattern_descriptors: list[PatternDescriptor] | None = None,
    ) -> bytes:
        staged_entries = list(staged)
        staged_by_path = {entry.path: entry for entry in staged_entries}
        patterns_by_run: dict[UUID, list[PatternIndexEntry]] = {}
        for descriptor in pattern_descriptors or ():
            entry = staged_by_path.get(descriptor.path)
            if entry is None:
                raise ProjectFormatError(
                    f"pattern entry is missing from the staged container: {descriptor.path}"
                )
            patterns_by_run.setdefault(descriptor.run_id, []).append(
                PatternIndexEntry(
                    ordinal=descriptor.ordinal,
                    path=descriptor.path,
                    frequency_hz=descriptor.frequency_hz,
                    point_count=descriptor.point_count,
                    uncompressed_bytes=entry.uncompressed_bytes,
                    compressed_bytes=entry.compressed_bytes,
                    crc32=entry.crc32,
                    sha256=entry.sha256,
                )
            )
        for entries in patterns_by_run.values():
            entries.sort(key=lambda entry: entry.ordinal)
        manifest_entries = [
            ManifestEntry(
                path=entry.path,
                kind=cast(EntryKind, entry.kind),
                uncompressed_bytes=entry.uncompressed_bytes,
                compressed_bytes=entry.compressed_bytes,
                crc32=entry.crc32,
                sha256=entry.sha256,
            )
            for entry in staged_entries
        ]
        if runs is None:
            runs = [
                RunIndexEntry(
                    id=run.id,
                    design_id=run.design_id,
                    created_at=run.created_at,
                    band_id=run.band_id,
                    batch_id=run.batch_id,
                )
                for run in project.simulation_runs
            ]
        known_run_ids = {run.id for run in runs}
        if set(patterns_by_run) - known_run_ids:
            raise ProjectFormatError("pattern entries reference an unknown run")
        runs = [
            (
                run
                if run.id not in patterns_by_run
                else run.model_copy(update={"patterns": patterns_by_run[run.id]})
            )
            for run in runs
        ]
        if retained_run_ids is None:
            retained_run_ids = [run.id for run in project.retained_simulation_runs()]
        manifest = ProjectManifest(
            format=CONTAINER_FORMAT,
            container_version=CONTAINER_VERSION,
            schema_version=SCHEMA_VERSION,
            project_id=project.id,
            project_name=project.name,
            application_version=__version__,
            created_at=project.created_at,
            updated_at=project.updated_at,
            design_ids=[design.id for design in project.designs],
            runs=runs,
            entries=manifest_entries,
            retention=RetentionPayload(retained_run_ids=retained_run_ids),
        )
        manifest_bytes = _json_bytes(manifest)
        if len(manifest_bytes) > limits.manifest_bytes:
            raise ProjectTooLargeError(
                "project manifest is too large "
                f"({len(manifest_bytes)} bytes; limit is {limits.manifest_bytes} bytes)",
                size=len(manifest_bytes),
                limit=limits.manifest_bytes,
                expanded=True,
            )
        return manifest_bytes

    # -- read -----------------------------------------------------------------

    def _validate_archive_entries(self, infos: list[zipfile.ZipInfo]) -> None:
        if len(infos) > MAX_ENTRIES:
            raise ProjectTooLargeError(
                f"project container has too many entries ({len(infos)}; limit is {MAX_ENTRIES})",
                size=len(infos),
                limit=MAX_ENTRIES,
                expanded=False,
            )
        names: list[str] = []
        for info in infos:
            name = info.filename
            if not name or name.endswith("/"):
                raise ProjectFormatError(f"invalid project entry name: {name!r}")
            self._validate_path(name)
            if info.flag_bits & 0x1:
                raise ProjectFormatError(f"encrypted project entries are not supported: {name}")
            mode = (info.external_attr >> 16) & 0o170000
            if mode == 0o120000:
                raise ProjectFormatError(f"symbolic links are not supported: {name}")
            if info.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
                raise ProjectFormatError(
                    f"unsupported compression method for project entry: {name}"
                )
            names.append(name)
        if len(names) != len(set(names)):
            raise ProjectFormatError("duplicate project entry name")
        folded = [name.casefold() for name in names]
        if len(folded) != len(set(folded)):
            raise ProjectFormatError("case-insensitive duplicate project entry name")

    def _read_manifest(
        self,
        archive: zipfile.ZipFile,
        info: zipfile.ZipInfo,
    ) -> ProjectManifest:
        if info.file_size > MAX_MANIFEST_BYTES:
            raise ProjectTooLargeError(
                f"project manifest is too large ({info.file_size} bytes; "
                f"limit is {MAX_MANIFEST_BYTES} bytes)",
                size=info.file_size,
                limit=MAX_MANIFEST_BYTES,
                expanded=True,
            )
        data = self._read_bounded(archive, info, MAX_MANIFEST_BYTES)
        try:
            return ProjectManifest.model_validate_json(data)
        except ValidationError as exc:
            raise ProjectFormatError(f"invalid project manifest: {exc}") from exc
        except ValueError as exc:
            raise ProjectFormatError(f"invalid project manifest: {exc}") from exc

    @staticmethod
    def _check_manifest_expanded_size(
        manifest: ProjectManifest,
        manifest_bytes: int,
    ) -> None:
        """Enforce the total expanded limit before any deferred run is read.

        ``open_session`` only reads metadata eagerly, so the per-read total in
        ``_read_entries`` cannot see deferred runs. The manifest already
        declares every entry size, including external pattern entries, so the
        whole container can be rejected without reading a run payload.
        """

        listed = {entry.path: entry for entry in manifest.entries}
        expanded = manifest_bytes + sum(entry.uncompressed_bytes for entry in manifest.entries)
        expanded += sum(
            pattern.uncompressed_bytes
            for run in manifest.runs
            for pattern in run.patterns
            if pattern.path not in listed
        )
        if expanded > MAX_PROJECT_UNCOMPRESSED_BYTES:
            raise ProjectTooLargeError(
                "project entries are too large when expanded "
                f"({expanded} bytes; limit is {MAX_PROJECT_UNCOMPRESSED_BYTES} bytes)",
                size=expanded,
                limit=MAX_PROJECT_UNCOMPRESSED_BYTES,
                expanded=True,
            )

    def _read_entries(
        self,
        archive: zipfile.ZipFile,
        infos: list[zipfile.ZipInfo],
        listed: dict[str, ManifestEntry],
    ) -> dict[str, bytes]:
        data: dict[str, bytes] = {}
        total = 0
        by_name = {info.filename: info for info in infos}
        for path, entry in listed.items():
            info = by_name[path]
            if info.file_size > MAX_ENTRY_BYTES:
                raise ProjectTooLargeError(
                    f"project entry {path} is too large ({info.file_size} bytes; "
                    f"limit is {MAX_ENTRY_BYTES} bytes)",
                    size=info.file_size,
                    limit=MAX_ENTRY_BYTES,
                    expanded=True,
                )
            payload = self._read_bounded(archive, info, MAX_ENTRY_BYTES)
            total += len(payload)
            if total > MAX_PROJECT_UNCOMPRESSED_BYTES:
                raise ProjectTooLargeError(
                    "project entries are too large when expanded "
                    f"({total} bytes; limit is {MAX_PROJECT_UNCOMPRESSED_BYTES} bytes)",
                    size=total,
                    limit=MAX_PROJECT_UNCOMPRESSED_BYTES,
                    expanded=True,
                )
            if len(payload) != entry.uncompressed_bytes:
                raise ProjectFormatError(f"size mismatch for project entry {path}")
            if info.compress_size != entry.compressed_bytes:
                raise ProjectFormatError(f"compressed size mismatch for project entry {path}")
            if zlib.crc32(payload) & 0xFFFFFFFF != entry.crc32:
                raise ProjectFormatError(f"CRC mismatch for project entry {path}")
            if hashlib.sha256(payload).hexdigest() != entry.sha256:
                raise ProjectFormatError(f"SHA-256 mismatch for project entry {path}")
            if entry.kind != _kind_for_path(path):
                raise ProjectFormatError(f"manifest kind does not match entry path: {path}")
            data[path] = payload
        return data

    def _read_designs(self, data: dict[str, bytes]) -> list[DesignPayload]:
        summaries: dict[UUID, OptimizationSummaryPayload] = {}
        for path, payload in data.items():
            if not path.startswith(f"{OPTIMIZATION_DIR}/"):
                continue
            optimization_document = self._parse_document(OptimizationDocument, payload, path)
            design_id = _uuid_from_path(path, OPTIMIZATION_DIR, ".json")
            if optimization_document.design_id != design_id:
                raise ProjectFormatError(f"optimization design id does not match {path}")
            if design_id in summaries:
                raise ProjectFormatError(f"duplicate optimization entry for {design_id}")
            summaries[design_id] = optimization_document.summary
        designs: list[DesignPayload] = []
        design_ids: set[UUID] = set()
        for path, payload in data.items():
            if not path.startswith(f"{DESIGN_DIR}/"):
                continue
            design_document = self._parse_document(DesignDocument, payload, path)
            design_id = _uuid_from_path(path, DESIGN_DIR, ".json")
            if design_id != design_document.design.id:
                raise ProjectFormatError(f"design id does not match {path}")
            if design_id in design_ids:
                raise ProjectFormatError(f"duplicate design entry for {design_id}")
            design_ids.add(design_id)
            summary = summaries.pop(design_id, None)
            design_data = design_document.design.model_dump(mode="json")
            if summary is not None:
                design_data["optimization_summary"] = summary.model_dump(mode="json")
            designs.append(DesignPayload.model_validate(design_data))
        if summaries:
            raise ProjectFormatError(
                f"optimization entries reference unknown designs: {sorted(summaries)}"
            )
        return designs

    def _read_runs(
        self,
        data: dict[str, bytes],
        *,
        external_patterns: bool = False,
        include_patterns: bool = True,
    ) -> list[SimulationRunPayload]:
        runs: dict[UUID, SimulationRunPayload] = {}
        pattern_counts: dict[UUID, int] = {}
        for path, payload in data.items():
            if not _is_direct_run_entry(path):
                continue
            document = self._parse_document(RunDocument, payload, path)
            run_id = _uuid_from_path(path, RUN_DIR, ".json")
            if document.run.id != run_id:
                raise ProjectFormatError(f"run id does not match {path}")
            if external_patterns and any(
                frequency.far_field for frequency in document.run.result.frequencies
            ):
                raise ProjectFormatError(
                    f"container version 2 run embeds far-field patterns: {path}"
                )
            runs[run_id] = document.run
            pattern_counts[run_id] = document.pattern_count
        if external_patterns and include_patterns:
            pattern_paths: dict[UUID, set[str]] = {}
            for path in data:
                if _is_pattern_entry(path):
                    pattern_paths.setdefault(_pattern_run_id(path), set()).add(path)
            for run_id in list(runs):
                paths = pattern_paths.pop(run_id, set())
                if not paths:
                    if pattern_counts.get(run_id, 0):
                        raise ProjectFormatError(
                            f"run declares patterns but has no pattern entries: {run_id}"
                        )
                    continue
                index_path = _pattern_index_path(run_id)
                if index_path not in paths:
                    raise ProjectFormatError(f"run is missing its pattern index: {run_id}")
                index_document = self._parse_document(
                    PatternIndexDocument,
                    data[index_path],
                    index_path,
                )
                if len(index_document.entries) != pattern_counts.get(run_id, 0):
                    raise ProjectFormatError(
                        f"run pattern count does not match its pattern index: {run_id}"
                    )
                run_data = runs[run_id].model_dump(mode="json")
                frequencies = run_data["result"]["frequencies"]
                expected_paths: set[str] = set()
                for item in index_document.entries:
                    if item.path != _pattern_path(run_id, item.ordinal):
                        raise ProjectFormatError(
                            f"pattern path does not match its ordinal: {item.path}"
                        )
                    if item.path not in paths:
                        raise ProjectFormatError(f"pattern entry is missing: {item.path}")
                    if item.path in expected_paths:
                        raise ProjectFormatError(f"duplicate pattern entry: {item.path}")
                    expected_paths.add(item.path)
                    pattern_document = self._parse_document(
                        PatternDocument,
                        data[item.path],
                        item.path,
                    )
                    if pattern_document.frequency_hz != item.frequency_hz:
                        raise ProjectFormatError(
                            f"pattern frequency does not match its index: {item.path}"
                        )
                    if len(pattern_document.points) != item.point_count:
                        raise ProjectFormatError(
                            f"pattern point count does not match its index: {item.path}"
                        )
                    if not pattern_document.points:
                        raise ProjectFormatError(f"pattern entry is empty: {item.path}")
                    matches = [
                        value for value in frequencies if value["frequency_hz"] == item.frequency_hz
                    ]
                    if not matches:
                        raise ProjectFormatError(
                            f"pattern frequency is not in the run: {item.path}"
                        )
                    if len(matches) > 1:
                        raise ProjectFormatError(
                            "run has duplicate frequency_hz values with far-field "
                            f"snapshots: {item.frequency_hz:g} Hz"
                        )
                    frequency = matches[0]
                    if frequency.get("far_field"):
                        raise ProjectFormatError(
                            f"pattern frequency has duplicate far-field points: {item.path}"
                        )
                    frequency["far_field"] = [
                        point.model_dump(mode="json") for point in pattern_document.points
                    ]
                if paths != expected_paths | {index_path}:
                    raise ProjectFormatError(
                        f"pattern entries do not match the index for run {run_id}"
                    )
                runs[run_id] = SimulationRunPayload.model_validate(run_data)
            if pattern_paths:
                raise ProjectFormatError("pattern entries reference an unknown run")
        for path, payload in data.items():
            if not path.startswith(f"{RUN_DIR}/") or not path.endswith(
                (RAW_INPUT_SUFFIX, RAW_OUTPUT_SUFFIX)
            ):
                continue
            suffix = RAW_INPUT_SUFFIX if path.endswith(RAW_INPUT_SUFFIX) else RAW_OUTPUT_SUFFIX
            run_id = _uuid_from_path(path, RUN_DIR, suffix)
            run = runs.get(run_id)
            if run is None:
                raise ProjectFormatError(f"raw solver text has no run entry: {path}")
            try:
                text = payload.decode("utf-8")
            except UnicodeDecodeError as exc:
                raise ProjectFormatError(f"raw solver text is not UTF-8: {path}") from exc
            run_data = run.model_dump(mode="json")
            if suffix == RAW_INPUT_SUFFIX:
                run_data["result"]["raw_input"] = text
            else:
                run_data["result"]["raw_output"] = text
            runs[run_id] = SimulationRunPayload.model_validate(run_data)
        return list(runs.values())

    @staticmethod
    def _migrate_payload(payload: bytes) -> bytes:
        try:
            data = json.loads(payload)
        except (json.JSONDecodeError, UnicodeDecodeError):
            return payload
        if not isinstance(data, dict) or data.get("schema_version") not in (
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
        ):
            return payload
        migrated_from = data["schema_version"]
        data["schema_version"] = SCHEMA_VERSION
        project = data.get("project")
        if migrated_from == 59 and isinstance(project, dict):
            # 59 -> 60 added the optional site_ground metadata field. The
            # 60 -> 61 radial droop field defaults to zero, so no rewrite is
            # needed for design entries.
            project.setdefault("site_ground", None)
        if migrated_from <= 70:
            _migrate_level_matching_networks(data)
        return json.dumps(
            data,
            ensure_ascii=False,
            separators=(",", ":"),
        ).encode("utf-8")

    def _parse_document(
        self,
        model: type[_ModelT],
        payload: bytes,
        path: str,
    ) -> _ModelT:
        payload = self._migrate_payload(payload)
        try:
            return model.model_validate_json(payload)
        except ValidationError as exc:
            raise ProjectFormatError(f"invalid project entry {path}: {exc}") from exc
        except ValueError as exc:
            raise ProjectFormatError(f"invalid project entry {path}: {exc}") from exc

    @staticmethod
    def _validate_path(name: str) -> None:
        if len(name.encode("utf-8")) > MAX_PATH_BYTES:
            raise ProjectTooLargeError(
                f"project entry path is too long ({name!r})",
                size=len(name),
                limit=MAX_PATH_BYTES,
                expanded=False,
            )
        if not _ENTRY_NAME.fullmatch(name):
            raise ProjectFormatError(f"invalid project entry name: {name!r}")
        pure = PurePosixPath(name)
        if pure.is_absolute() or ".." in pure.parts or "\\" in name or ":" in name:
            raise ProjectFormatError(f"unsafe project entry name: {name!r}")
        if name == MANIFEST_NAME:
            return
        if pure.parts[0] not in (
            PROJECT_NAME,
            DESIGN_DIR,
            RUN_DIR,
            OPTIMIZATION_DIR,
        ):
            raise ProjectFormatError(f"unknown project entry: {name!r}")
        if name == PROJECT_NAME:
            return
        expected = _kind_for_path(name)
        if expected is None:
            raise ProjectFormatError(f"unknown project entry: {name!r}")
        if (
            not name.endswith(".json")
            and not name.endswith(RAW_INPUT_SUFFIX)
            and not name.endswith(RAW_OUTPUT_SUFFIX)
        ):
            raise ProjectFormatError(f"unexpected project entry extension: {name!r}")

    @staticmethod
    def _read_bounded(
        archive: zipfile.ZipFile,
        info: zipfile.ZipInfo,
        limit: int,
    ) -> bytes:
        with archive.open(info) as handle:
            payload = handle.read(limit + 1)
        if len(payload) > limit:
            raise ProjectTooLargeError(
                f"project entry {info.filename} exceeds the {limit}-byte limit",
                size=len(payload),
                limit=limit,
                expanded=True,
            )
        return payload

    @staticmethod
    def _atomic_write_prepared(path: Path, payload: PreparedProject) -> None:
        parent = path.parent
        if not parent.is_dir():
            raise ProjectFormatError(f"project directory does not exist: {parent}")
        descriptor, temporary_name = tempfile.mkstemp(
            prefix=f".{path.name}.",
            suffix=".tmp",
            dir=parent,
        )
        temporary = Path(temporary_name)
        try:
            with os.fdopen(descriptor, "wb") as handle:
                payload.copy_to(handle)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary, path)
            fsync_directory(parent)
        except OSError as exc:
            temporary.unlink(missing_ok=True)
            raise ProjectFormatError(f"could not save project: {exc}") from exc
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise


@dataclass(frozen=True, slots=True)
class ContainerRunStore:
    """Load runs from one validated container without materializing the rest."""

    path: Path
    manifest: ProjectManifest
    repository: ProjectContainerRepository

    @property
    def run_index(self) -> tuple[ApplicationRunIndexEntry, ...]:
        return tuple(
            ApplicationRunIndexEntry(
                id=run.id,
                design_id=run.design_id,
                created_at=run.created_at,
                band_id=run.band_id,
                batch_id=run.batch_id,
            )
            for run in self.manifest.runs
        )

    @property
    def pattern_storage(self) -> PatternStorage:
        return (
            PatternStorage.ENTRIES
            if self.manifest.container_version >= 2
            else PatternStorage.EMBEDDED
        )

    def _run_index_entry(self, run_id: UUID) -> RunIndexEntry:
        index = next((run for run in self.manifest.runs if run.id == run_id), None)
        if index is None:
            raise ProjectFormatError(f"run is not indexed in the manifest: {run_id}")
        return index

    def pattern_count(self, run_id: UUID) -> int:
        return len(self._run_index_entry(run_id).patterns)

    def _load_run_payload(
        self,
        run_id: UUID,
        *,
        include_patterns: bool,
        include_raw: bool,
    ) -> tuple[RunIndexEntry, SimulationRunPayload]:
        index = self._run_index_entry(run_id)
        paths = {f"{RUN_DIR}/{run_id}.json"}
        if include_raw:
            paths.update(
                {
                    f"{RUN_DIR}/{run_id}{RAW_INPUT_SUFFIX}",
                    f"{RUN_DIR}/{run_id}{RAW_OUTPUT_SUFFIX}",
                }
            )
        if include_patterns and index.patterns:
            paths.add(_pattern_index_path(run_id))
            paths.update(pattern.path for pattern in index.patterns)
        listed = {entry.path: entry for entry in self.manifest.entries if entry.path in paths}
        if f"{RUN_DIR}/{run_id}.json" not in listed:
            raise ProjectFormatError(f"run entry is missing from the container: {run_id}")
        with zipfile.ZipFile(self.path) as archive:
            infos = archive.infolist()
            self.repository._validate_archive_entries(infos)
            data = self.repository._read_entries(archive, infos, listed)
        payloads = self.repository._read_runs(
            data,
            external_patterns=self.manifest.container_version >= 2,
            include_patterns=include_patterns,
        )
        if len(payloads) != 1 or payloads[0].id != run_id:
            raise ProjectFormatError(f"run entry does not match its manifest id: {run_id}")
        if payloads[0].design_id != index.design_id:
            raise ProjectFormatError(f"run design id does not match the manifest: {run_id}")
        return index, payloads[0]

    def load_run_without_patterns(self, run_id: UUID) -> SimulationRun:
        _, payload = self._load_run_payload(
            run_id,
            include_patterns=False,
            include_raw=True,
        )
        return simulation_run_from_payload(payload)

    def load_patterns(self, run_id: UUID) -> tuple[PatternSnapshot, ...]:
        index = self._run_index_entry(run_id)
        if not index.patterns:
            return ()
        _, payload = self._load_run_payload(
            run_id,
            include_patterns=True,
            include_raw=False,
        )
        run = simulation_run_from_payload(payload)
        self._verify_pattern_metadata(run, index)
        return tuple(
            PatternSnapshot(
                frequency_hz=frequency.frequency_hz,
                far_field=frequency.far_field,
            )
            for frequency in run.result.frequencies
            if frequency.far_field
        )

    def load_run(self, run_id: UUID) -> SimulationRun:
        index, payload = self._load_run_payload(
            run_id,
            include_patterns=True,
            include_raw=True,
        )
        run = simulation_run_from_payload(payload)
        self._verify_pattern_metadata(run, index)
        return run

    @staticmethod
    def _verify_pattern_metadata(run: SimulationRun, index: RunIndexEntry) -> None:
        for pattern in index.patterns:
            frequency = next(
                (
                    value
                    for value in run.result.frequencies
                    if value.frequency_hz == pattern.frequency_hz
                ),
                None,
            )
            if frequency is None:
                raise ProjectFormatError(
                    f"pattern frequency is not in run {index.id}: {pattern.path}"
                )
            if len(frequency.far_field) != pattern.point_count:
                raise ProjectFormatError(
                    f"pattern point count does not match the manifest: {pattern.path}"
                )

    @contextmanager
    def copied_entry_streams(
        self,
        run_ids: Iterable[UUID],
    ) -> Iterator[Iterator[tuple[str, ManifestEntry, IO[bytes]]]]:
        """Yield uncompressed entry streams for these runs without materializing them.

        The manifest is the authority for each entry's size, CRC32, and SHA-256;
        callers verify those values after streaming. The source archive stays
        open for the lifetime of the context.
        """

        paths: set[str] = set()
        run_index = {entry.id: entry for entry in self.manifest.runs}
        for run_id in run_ids:
            paths.update(
                {
                    f"{RUN_DIR}/{run_id}.json",
                    f"{RUN_DIR}/{run_id}{RAW_INPUT_SUFFIX}",
                    f"{RUN_DIR}/{run_id}{RAW_OUTPUT_SUFFIX}",
                }
            )
            index = run_index.get(run_id)
            if index is not None and index.patterns:
                paths.add(_pattern_index_path(run_id))
                paths.update(pattern.path for pattern in index.patterns)
        listed = {entry.path: entry for entry in self.manifest.entries if entry.path in paths}
        if not listed:
            yield iter(())
            return
        with zipfile.ZipFile(self.path) as archive:
            infos = archive.infolist()
            self.repository._validate_archive_entries(infos)
            by_name = {info.filename: info for info in infos}

            def entries() -> Iterator[tuple[str, ManifestEntry, IO[bytes]]]:
                for path, entry in listed.items():
                    kind = _kind_for_path(path)
                    if kind is None:
                        raise ProjectFormatError(f"unexpected copied run entry: {path}")
                    if entry.kind != kind:
                        raise ProjectFormatError(f"manifest kind does not match entry path: {path}")
                    info = by_name.get(path)
                    if info is None:
                        raise ProjectFormatError(f"copied run entry is missing: {path}")
                    if info.compress_size != entry.compressed_bytes:
                        raise ProjectFormatError(
                            f"compressed size mismatch for project entry {path}"
                        )
                    if info.file_size != entry.uncompressed_bytes:
                        raise ProjectFormatError(f"size mismatch for project entry {path}")
                    with archive.open(info) as source:
                        yield path, entry, source

            yield entries()

    def load_all_runs(self) -> tuple[SimulationRun, ...]:
        listed = {entry.path: entry for entry in self.manifest.entries if _is_run_entry(entry.path)}
        with zipfile.ZipFile(self.path) as archive:
            infos = archive.infolist()
            self.repository._validate_archive_entries(infos)
            data = self.repository._read_entries(archive, infos, listed)
        payloads = {
            payload.id: payload
            for payload in self.repository._read_runs(
                data,
                external_patterns=self.manifest.container_version >= 2,
            )
        }
        runs: list[SimulationRun] = []
        for index in self.manifest.runs:
            payload = payloads.get(index.id)
            if payload is None:
                raise ProjectFormatError(f"indexed run is missing from the container: {index.id}")
            if payload.design_id != index.design_id:
                raise ProjectFormatError(f"run design id does not match the manifest: {index.id}")
            run = simulation_run_from_payload(payload)
            self._verify_pattern_metadata(run, index)
            runs.append(run)
        return tuple(runs)


# -- helpers ------------------------------------------------------------------


def _validate_run_frequency_uniqueness(project: Project) -> None:
    """Reject duplicate run frequencies when far-field snapshots are present.

    The container stores one pattern entry per snapshot and resolves patterns
    by frequency_hz, so duplicate frequencies could otherwise make a saved
    project unreadable or move a far-field snapshot to the wrong sweep point.
    """

    for run in project.simulation_runs:
        if not any(frequency.far_field for frequency in run.result.frequencies):
            continue
        seen: set[float] = set()
        duplicates: set[float] = set()
        for frequency in run.result.frequencies:
            if frequency.frequency_hz in seen:
                duplicates.add(frequency.frequency_hz)
            seen.add(frequency.frequency_hz)
        if duplicates:
            values = ", ".join(f"{value:g}" for value in sorted(duplicates))
            raise ProjectFormatError(
                f"simulation run {run.id} has duplicate frequency_hz values with "
                f"far-field snapshots: {values} Hz"
            )


def _json_bytes(value: BaseModel) -> bytes:
    data = value.model_dump(mode="json")
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    return (text + "\n").encode("utf-8")


def _is_run_entry(path: str) -> bool:
    return path.startswith(f"{RUN_DIR}/") and path.endswith(
        (".json", RAW_INPUT_SUFFIX, RAW_OUTPUT_SUFFIX)
    )


def _is_direct_run_entry(path: str) -> bool:
    return path.startswith(f"{RUN_DIR}/") and path.count("/") == 1 and path.endswith(".json")


def _is_pattern_entry(path: str) -> bool:
    parts = PurePosixPath(path).parts
    return (
        len(parts) == 4
        and parts[0] == RUN_DIR
        and parts[2] == PATTERN_DIR
        and (parts[3] == PATTERN_INDEX_NAME or _pattern_ordinal(parts[3]) is not None)
    )


def _pattern_ordinal(name: str) -> int | None:
    if not name.endswith(".json"):
        return None
    stem = name[: -len(".json")]
    if not stem.isdigit() or len(stem) < 4:
        return None
    return int(stem)


def _pattern_path(run_id: UUID, ordinal: int) -> str:
    return f"{RUN_DIR}/{run_id}/{PATTERN_DIR}/{ordinal:04d}.json"


def _pattern_index_path(run_id: UUID) -> str:
    return f"{RUN_DIR}/{run_id}/{PATTERN_DIR}/{PATTERN_INDEX_NAME}"


def _pattern_run_id(path: str) -> UUID:
    parts = PurePosixPath(path).parts
    if len(parts) != 4 or parts[0] != RUN_DIR or parts[2] != PATTERN_DIR:
        raise ProjectFormatError(f"unexpected pattern entry path: {path}")
    try:
        return UUID(parts[1])
    except ValueError as exc:
        raise ProjectFormatError(f"pattern run id is not a UUID: {path}") from exc


def _kind_for_path(path: str) -> EntryKind | None:
    if path == PROJECT_NAME:
        return "metadata"
    if path.startswith(f"{DESIGN_DIR}/") and path.endswith(".json"):
        return "design"
    if _is_direct_run_entry(path):
        return "run"
    if _is_pattern_entry(path):
        return "pattern-index" if path.endswith(PATTERN_INDEX_NAME) else "pattern"
    if path.startswith(f"{RUN_DIR}/") and path.endswith(RAW_INPUT_SUFFIX):
        return "raw-input"
    if path.startswith(f"{RUN_DIR}/") and path.endswith(RAW_OUTPUT_SUFFIX):
        return "raw-output"
    if path.startswith(f"{OPTIMIZATION_DIR}/") and path.endswith(".json"):
        return "optimization"
    return None


def _uuid_from_path(path: str, directory: str, suffix: str) -> UUID:
    prefix = f"{directory}/"
    if not path.startswith(prefix) or not path.endswith(suffix):
        raise ProjectFormatError(f"unexpected project entry path: {path}")
    value = path[len(prefix) : -len(suffix)]
    try:
        return UUID(value)
    except ValueError as exc:
        raise ProjectFormatError(f"project entry name is not a UUID: {path}") from exc
