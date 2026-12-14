# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Defensive validator branches in the project container document models."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from pydantic import ValidationError

from antennadesk.persistence.constants import SCHEMA_VERSION
from antennadesk.persistence.container import (
    ManifestEntry,
    PatternDocument,
    PatternIndexDocument,
    PatternIndexEntry,
    ProjectContainerRepository,
    ProjectManifest,
    RunIndexEntry,
    _pattern_ordinal,
    _pattern_run_id,
    _uuid_from_path,
)
from antennadesk.persistence.container_writer import StagedEntry
from antennadesk.persistence.errors import ProjectFormatError

NOW = datetime(2026, 10, 29, 12, 0, 0, tzinfo=UTC)


def _pattern(ordinal: int = 0, path: str | None = None) -> PatternIndexEntry:
    return PatternIndexEntry(
        ordinal=ordinal,
        path=path or f"runs/{uuid4()}/patterns/{ordinal:04d}.json",
        frequency_hz=7_100_000.0,
        point_count=1,
        uncompressed_bytes=10,
        compressed_bytes=5,
        crc32=1,
        sha256="a" * 64,
    )


def _entry(path: str = "project.json") -> ManifestEntry:
    return ManifestEntry(
        path=path,
        kind="metadata",
        uncompressed_bytes=10,
        compressed_bytes=5,
        crc32=1,
        sha256="a" * 64,
    )


def _manifest_data() -> dict[str, object]:
    return {
        "format": "antennadesk.project",
        "container_version": 2,
        "schema_version": SCHEMA_VERSION,
        "project_id": uuid4(),
        "project_name": "Project",
        "application_version": "0.1.0",
        "created_at": NOW,
        "updated_at": NOW,
        "design_ids": [uuid4()],
        "runs": [],
        "entries": [_entry()],
    }


def test_run_index_entry_validators() -> None:
    base = {
        "id": uuid4(),
        "design_id": uuid4(),
        "created_at": NOW,
    }
    with pytest.raises(ValidationError, match="run created_at must be timezone-aware"):
        RunIndexEntry.model_validate({**base, "created_at": datetime(2026, 10, 29, 12, 0)})
    with pytest.raises(ValidationError, match="requires a band_id"):
        RunIndexEntry.model_validate({**base, "batch_id": uuid4()})
    with pytest.raises(ValidationError, match="requires a batch_id"):
        RunIndexEntry.model_validate({**base, "band_id": "40m"})
    with pytest.raises(ValidationError, match="contiguous and ordered"):
        RunIndexEntry.model_validate({**base, "patterns": [_pattern(ordinal=1)]})
    duplicate = _pattern(ordinal=0, path="runs/dup/patterns/0000.json")
    with pytest.raises(ValidationError, match="duplicate run pattern path"):
        RunIndexEntry.model_validate(
            {
                **base,
                "patterns": [duplicate, _pattern(ordinal=1, path=duplicate.path)],
            }
        )


def test_project_manifest_entry_and_index_validators() -> None:
    design_id = uuid4()
    run_id = uuid4()
    base = _manifest_data()
    base["design_ids"] = [design_id]

    with pytest.raises(ValidationError, match="case-insensitive duplicate manifest"):
        ProjectManifest.model_validate(
            {**base, "entries": [_entry("project.json"), _entry("PROJECT.JSON")]}
        )
    with pytest.raises(ValidationError, match="duplicate manifest design id"):
        ProjectManifest.model_validate({**base, "design_ids": [design_id, design_id]})
    run = RunIndexEntry(id=run_id, design_id=design_id, created_at=NOW)
    with pytest.raises(ValidationError, match="duplicate manifest run id"):
        ProjectManifest.model_validate({**base, "runs": [run, run]})
    unknown = RunIndexEntry(id=run_id, design_id=uuid4(), created_at=NOW)
    with pytest.raises(ValidationError, match="references an unknown design"):
        ProjectManifest.model_validate({**base, "runs": [unknown]})
    with pytest.raises(ValidationError, match="updated_at must not be earlier"):
        ProjectManifest.model_validate({**base, "updated_at": NOW - timedelta(hours=1)})


def test_pattern_documents_reject_schema_and_ordinal_mismatches() -> None:
    index_item = {
        "ordinal": 0,
        "path": "runs/r/patterns/0000.json",
        "frequency_hz": 7_100_000.0,
        "point_count": 1,
    }
    with pytest.raises(ValidationError, match="unsupported pattern index schema version"):
        PatternIndexDocument.model_validate(
            {
                "format": "antennadesk.pattern-index",
                "schema_version": SCHEMA_VERSION + 1,
            }
        )
    with pytest.raises(ValidationError, match="contiguous and ordered"):
        PatternIndexDocument.model_validate(
            {
                "format": "antennadesk.pattern-index",
                "schema_version": SCHEMA_VERSION,
                "entries": [{**index_item, "ordinal": 1}],
            }
        )
    with pytest.raises(ValidationError, match="duplicate pattern index path"):
        PatternIndexDocument.model_validate(
            {
                "format": "antennadesk.pattern-index",
                "schema_version": SCHEMA_VERSION,
                "entries": [
                    index_item,
                    {**index_item, "ordinal": 1},
                ],
            }
        )
    with pytest.raises(ValidationError, match="unsupported pattern schema version"):
        PatternDocument.model_validate(
            {
                "format": "antennadesk.pattern",
                "schema_version": SCHEMA_VERSION + 1,
                "frequency_hz": 7_100_000.0,
            }
        )


def test_copied_entry_verification_rejects_each_metadata_mismatch() -> None:
    staged = StagedEntry(
        path="runs/run.json",
        kind="run",
        uncompressed_bytes=10,
        compressed_bytes=5,
        crc32=1,
        sha256="a" * 64,
    )
    listed = ManifestEntry(
        path="runs/run.json",
        kind="run",
        uncompressed_bytes=10,
        compressed_bytes=5,
        crc32=1,
        sha256="a" * 64,
    )

    with pytest.raises(ProjectFormatError, match="size mismatch"):
        ProjectContainerRepository._verify_copied_entry(
            staged,
            listed.model_copy(update={"uncompressed_bytes": 11}),
        )
    with pytest.raises(ProjectFormatError, match="CRC mismatch"):
        ProjectContainerRepository._verify_copied_entry(
            staged,
            listed.model_copy(update={"crc32": 2}),
        )
    with pytest.raises(ProjectFormatError, match="SHA-256 mismatch"):
        ProjectContainerRepository._verify_copied_entry(
            staged,
            listed.model_copy(update={"sha256": "b" * 64}),
        )
    with pytest.raises(ProjectFormatError, match="manifest kind does not match"):
        ProjectContainerRepository._verify_copied_entry(
            staged,
            listed.model_copy(update={"kind": "design"}),
        )


def test_container_path_helpers_report_unexpected_names() -> None:
    assert _pattern_ordinal("0001.json") == 1
    assert _pattern_ordinal("notes.txt") is None
    assert _pattern_ordinal("1.json") is None
    assert _pattern_ordinal("abcd.json") is None

    with pytest.raises(ProjectFormatError, match="unexpected pattern entry path"):
        _pattern_run_id("runs/only-two-parts")
    with pytest.raises(ProjectFormatError, match="pattern run id is not a UUID"):
        _pattern_run_id("runs/not-a-uuid/patterns/0000.json")
    with pytest.raises(ProjectFormatError, match="unexpected project entry path"):
        _uuid_from_path("runs/bad.txt", "designs", ".json")
