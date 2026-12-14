# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import gzip
import hashlib
import io
import json
import math
import zipfile
import zlib
from dataclasses import replace
from datetime import timedelta
from pathlib import Path
from typing import Any

import pytest

from antennadesk.application.project_payload import PreparedProject
from antennadesk.application.project_session import PatternAvailability
from antennadesk.application.use_cases.create_dipole_project import (
    CreateDipoleProject,
    CreateDipoleProjectCommand,
)
from antennadesk.domain.antennas.feed_line import FeedLine
from antennadesk.domain.antennas.matching_network import design_l_network
from antennadesk.domain.antennas.stacked_yagi import (
    StackedYagiFeed,
    StackedYagiFeedMode,
    StackedYagiParameters,
    stacked_yagi_parameters,
)
from antennadesk.domain.environment.site_ground import EdgeShape, SiteGroundProfile
from antennadesk.domain.projects.project import Project
from antennadesk.domain.simulation.result import SimulationResult
from antennadesk.persistence import container as container_module
from antennadesk.persistence.constants import (
    CONTAINER_VERSION,
    MAX_PROJECT_SIZE_BYTES,
    PROJECT_FORMAT,
    PROJECT_SIZE_WARNING_BYTES,
    SCHEMA_VERSION,
)
from antennadesk.persistence.container import ProjectContainerRepository
from antennadesk.persistence.errors import (
    ProjectFormatError,
    ProjectTooLargeError,
    UnsupportedSchemaVersion,
)


def _read_entries(path: Path) -> dict[str, bytes]:
    with zipfile.ZipFile(path) as archive:
        return {info.filename: archive.read(info) for info in archive.infolist()}


def _write_entries(path: Path, entries: dict[str, bytes]) -> None:
    with zipfile.ZipFile(
        path,
        "w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=6,
    ) as archive:
        for name in sorted(entries):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o644 << 16
            archive.writestr(info, entries[name])


def _legacy_container_bytes(path: Path) -> bytes:
    """Rebuild the container with the original manifest-first writestr writer."""

    with zipfile.ZipFile(path) as archive:
        manifest = archive.read("manifest.json")
        entries = {
            info.filename: archive.read(info)
            for info in archive.infolist()
            if info.filename != "manifest.json"
        }
    buffer = io.BytesIO()
    with zipfile.ZipFile(
        buffer,
        "w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=6,
    ) as archive:
        for name, data in [("manifest.json", manifest), *sorted(entries.items())]:
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o644 << 16
            archive.writestr(info, data)
    return buffer.getvalue()


def _write_container(path: Path, entries: dict[str, bytes]) -> None:
    manifest = json.loads(entries["manifest.json"])
    preliminary = io.BytesIO()
    with zipfile.ZipFile(
        preliminary,
        "w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=6,
    ) as archive:
        for name in sorted(entries):
            if name == "manifest.json":
                continue
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o644 << 16
            archive.writestr(info, entries[name])
    with zipfile.ZipFile(preliminary) as archive:
        compressed = {info.filename: info.compress_size for info in archive.infolist()}
    for entry in manifest["entries"]:
        data = entries[entry["path"]]
        entry["uncompressed_bytes"] = len(data)
        entry["compressed_bytes"] = compressed[entry["path"]]
        entry["crc32"] = zlib.crc32(data) & 0xFFFFFFFF
        entry["sha256"] = hashlib.sha256(data).hexdigest()
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    _write_entries(path, entries)


def _load_json(path: Path) -> dict[str, Any]:
    value = json.loads(_read_entries(path)["project.json"])
    assert isinstance(value, dict)
    return value


def _write_json(path: Path, document: dict[str, Any]) -> None:
    entries = _read_entries(path)
    entries["project.json"] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)


def _load_design(path: Path, index: int = 0) -> dict[str, Any]:
    entries = _read_entries(path)
    names = sorted(name for name in entries if name.startswith("designs/"))
    value = json.loads(entries[names[index]])
    assert isinstance(value, dict)
    return value


def _write_design(path: Path, document: dict[str, Any], index: int = 0) -> None:
    entries = _read_entries(path)
    names = sorted(name for name in entries if name.startswith("designs/"))
    entries[names[index]] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)


def test_round_trip(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)

    loaded = repository.load(path)

    assert loaded == sample_project


def test_round_trip_preserves_vertical_top_hat(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from uuid import uuid4

    from antennadesk.domain.antennas.vertical import VerticalParameters
    from antennadesk.domain.projects.project import DesignVariant

    parameters = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=9.0,
        base_height_m=0.25,
        radial_count=14,
        radial_length_m=12.863,
        radial_droop_deg=0.5,
        loading_coil_enabled=True,
        loading_coil_inductance_h=10e-6,
        top_hat_enabled=True,
        top_hat_radius_m=0.5,
        top_hat_wire_count=4,
    )
    design = DesignVariant(
        id=uuid4(),
        name="Vertical",
        antenna_type="vertical",
        parameters=parameters,
        antenna=parameters.to_antenna(),
    )
    project = replace(sample_project, designs=(design,))
    path = tmp_path / "vertical.antennadesk"

    repository.save(project, path)
    loaded = repository.load(path)

    assert loaded.designs[0].parameters == parameters
    assert loaded.designs[0].antenna == design.antenna


def test_round_trip_preserves_design_band_plan(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.domain.design.band_plan import BandPlan, BandSelection
    from antennadesk.domain.simulation.bands import amateur_band_by_id

    bands = []
    for band_id in ("40m", "20m"):
        band = amateur_band_by_id(band_id)
        assert band is not None
        bands.append(BandSelection(band, points=21))
    plan = BandPlan(tuple(bands))
    design = sample_project.designs[0].with_band_plan(plan)
    project = sample_project.with_design(design, updated_at=sample_project.updated_at)
    path = tmp_path / "band-plan.antennadesk"

    repository.save(project, path)
    loaded = repository.load(path)

    assert loaded.designs[0].band_plan == plan


def _manifest(path: Path) -> dict[str, Any]:
    value = json.loads(_read_entries(path)["manifest.json"])
    assert isinstance(value, dict)
    return value


def _write_manifest(path: Path, manifest: dict[str, Any]) -> None:
    entries = _read_entries(path)
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    _write_entries(path, entries)


def _sync_pattern_manifest(path: Path) -> None:
    """Copy the current manifest-entry hashes into the run pattern index."""

    entries = _read_entries(path)
    manifest = json.loads(entries["manifest.json"])
    by_path = {entry["path"]: entry for entry in manifest["entries"]}
    for run in manifest["runs"]:
        for pattern in run.get("patterns", []):
            entry = by_path[pattern["path"]]
            for key in (
                "uncompressed_bytes",
                "compressed_bytes",
                "crc32",
                "sha256",
            ):
                pattern[key] = entry[key]
    _write_manifest(path, manifest)


def test_saved_container_envelope(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)

    manifest = _manifest(path)
    document = _load_json(path)
    design = _load_design(path)

    assert manifest["format"] == "antennadesk.project"
    assert manifest["container_version"] == CONTAINER_VERSION
    assert manifest["schema_version"] == SCHEMA_VERSION
    assert manifest["project_name"] == "40 m dipole"
    assert document["format"] == PROJECT_FORMAT
    assert document["schema_version"] == SCHEMA_VERSION
    assert "designs" not in document["project"]
    assert "simulation_runs" not in document["project"]
    assert design["design"]["antenna_type"] == "wire_dipole"
    assert design["design"]["parameters"]["total_length_m"] == pytest.approx(20.0)
    assert design["design"]["antenna"]["wires"][0]["start"]["x_m"] == pytest.approx(-10.0)


def test_atomic_save_keeps_original_on_failure(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    original_bytes = path.read_bytes()

    design = sample_project.designs[0]
    modified = sample_project.with_design(
        design.with_parameters(design.parameters.with_length(19.5)),
        updated_at=sample_project.updated_at + timedelta(hours=1),
    )

    def failing_replace(source: object, destination: object) -> None:
        raise OSError("simulated failure")

    monkeypatch.setattr(container_module.os, "replace", failing_replace)

    with pytest.raises(ProjectFormatError, match="could not save"):
        repository.save(modified, path)

    assert path.read_bytes() == original_bytes
    assert list(tmp_path.glob(".*.tmp")) == []


def test_saved_container_is_a_deterministic_zip(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    first = tmp_path / "first.antennadesk"
    second = tmp_path / "second.antennadesk"

    repository.save(sample_project, first)
    repository.save(sample_project, second)

    assert first.read_bytes().startswith(b"PK")
    assert first.read_bytes() == second.read_bytes()
    assert repository.serialized_size(sample_project) == first.stat().st_size
    assert repository.load(first) == sample_project


@pytest.mark.parametrize(
    "payload",
    [
        pytest.param(gzip.compress(b'{"format":"antennadesk-project"}'), id="gzip"),
        pytest.param(b'{"format":"antennadesk-project"}', id="plain-json"),
    ],
)
def test_legacy_project_formats_are_rejected(
    repository: ProjectContainerRepository,
    tmp_path: Path,
    payload: bytes,
) -> None:
    path = tmp_path / "legacy.antennadesk"
    path.write_bytes(payload)

    with pytest.raises(ProjectFormatError, match="legacy project format"):
        repository.load(path)


def test_prepare_rejects_total_expanded_over_limit(
    repository: ProjectContainerRepository,
    sample_project: Project,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(container_module, "MAX_PROJECT_UNCOMPRESSED_BYTES", 256)

    with pytest.raises(ProjectTooLargeError, match="expanded") as error:
        repository.prepare_payload(sample_project)

    assert error.value.expanded is True
    assert error.value.size > 256


def test_prepare_rejects_container_over_limit(
    repository: ProjectContainerRepository,
    sample_project: Project,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(container_module, "MAX_CONTAINER_BYTES", 16)

    with pytest.raises(ProjectTooLargeError, match="container is too large") as error:
        repository.prepare_payload(sample_project)

    assert error.value.expanded is False


def test_write_rejects_container_over_limit(
    repository: ProjectContainerRepository,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(container_module, "MAX_CONTAINER_BYTES", 16)
    path = tmp_path / "compressed.antennadesk"

    with pytest.raises(ProjectTooLargeError, match="container is too large"):
        repository.write_payload(path, PreparedProject(b"x" * 17, entry_count=1, expanded_bytes=17))

    assert not path.exists()


def test_write_rejects_a_non_container_payload(
    repository: ProjectContainerRepository,
    tmp_path: Path,
) -> None:
    path = tmp_path / "not-a-container.antennadesk"

    with pytest.raises(ProjectFormatError, match="not a valid ZIP"):
        repository.write_payload(
            path, PreparedProject(b"not a zip", entry_count=1, expanded_bytes=11)
        )

    assert not path.exists()


def test_save_never_writes_a_project_that_load_would_reject(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The save/load invariant: a successful save always reopens."""

    path = tmp_path / "invariant.antennadesk"
    monkeypatch.setattr(container_module, "MAX_PROJECT_UNCOMPRESSED_BYTES", 256)

    with pytest.raises(ProjectTooLargeError):
        repository.save(sample_project, path)
    assert not path.exists()

    monkeypatch.setattr(container_module, "MAX_PROJECT_UNCOMPRESSED_BYTES", 256 * 1024 * 1024)
    repository.save(sample_project, path)

    assert repository.load(path) == sample_project


def test_prepare_failure_removes_the_temporary_spool(
    repository: ProjectContainerRepository,
    sample_project: Project,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from antennadesk.persistence import container_writer

    created: list[Any] = []
    original = container_writer.tempfile.TemporaryDirectory

    def tracking(*args: Any, **kwargs: Any) -> Any:
        directory = original(*args, **kwargs)
        created.append(directory)
        return directory

    monkeypatch.setattr(container_writer.tempfile, "TemporaryDirectory", tracking)
    monkeypatch.setattr(container_module, "MAX_ENTRY_BYTES", 8)

    with pytest.raises(ProjectTooLargeError):
        repository.prepare_payload(sample_project)

    assert created
    assert not Path(created[0].name).exists()


def test_unknown_project_format_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    document = _load_json(path)
    document["format"] = "something-else"
    _write_json(path, document)

    with pytest.raises(ProjectFormatError, match="format"):
        repository.load(path)


def test_future_project_schema_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    document = _load_json(path)
    document["schema_version"] = SCHEMA_VERSION + 1
    _write_json(path, document)

    with pytest.raises(ProjectFormatError, match="schema version"):
        repository.load(path)


def test_future_container_schema_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    manifest = _manifest(path)
    manifest["schema_version"] = SCHEMA_VERSION + 1
    _write_manifest(path, manifest)

    with pytest.raises(UnsupportedSchemaVersion):
        repository.load(path)


def test_missing_schema_version_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    document = _load_json(path)
    del document["schema_version"]
    _write_json(path, document)

    with pytest.raises(ProjectFormatError, match="schema_version"):
        repository.load(path)


def test_extra_project_fields_are_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    document = _load_json(path)
    document["project"]["unexpected"] = True
    _write_json(path, document)

    with pytest.raises(ProjectFormatError, match=r"invalid project entry project\.json"):
        repository.load(path)


def test_invalid_geometry_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    design = _load_design(path)
    wire = design["design"]["antenna"]["wires"][0]
    wire["end"] = dict(wire["start"])
    _write_design(path, design)

    with pytest.raises(ProjectFormatError, match="non-zero length"):
        repository.load(path)


def test_non_finite_coordinates_are_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    design = _load_design(path)
    design["design"]["antenna"]["wires"][0]["start"]["x_m"] = float("nan")
    _write_design(path, design)

    with pytest.raises(ProjectFormatError, match="invalid project entry designs/"):
        repository.load(path)


def test_oversized_file_is_rejected(
    repository: ProjectContainerRepository,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    path.write_bytes(b" " * (MAX_PROJECT_SIZE_BYTES + 1))

    with pytest.raises(ProjectTooLargeError):
        repository.load(path)


def test_missing_file_is_rejected(
    repository: ProjectContainerRepository,
    tmp_path: Path,
) -> None:
    with pytest.raises(ProjectFormatError, match="not found"):
        repository.load(tmp_path / "missing.antennadesk")


def test_save_to_missing_directory_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "missing" / "dipole.antennadesk"

    with pytest.raises(ProjectFormatError, match="directory"):
        repository.save(sample_project, path)


def test_saved_file_is_stable_across_dataclass_replacement(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)

    unchanged = replace(sample_project)
    loaded = repository.load(path)

    assert loaded == unchanged


def test_invalid_project_json_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    entries = _read_entries(path)
    entries["project.json"] = b"{not json"
    _write_container(path, entries)

    with pytest.raises(ProjectFormatError, match=r"invalid project entry project\.json"):
        repository.load(path)


def test_non_object_project_root_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    entries = _read_entries(path)
    entries["project.json"] = b"[]"
    _write_container(path, entries)

    with pytest.raises(ProjectFormatError, match=r"invalid project entry project\.json"):
        repository.load(path)


def test_invalid_project_utf8_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    entries = _read_entries(path)
    entries["project.json"] = b"\xff\xfe\xfd"
    _write_container(path, entries)

    with pytest.raises(ProjectFormatError, match=r"invalid project entry project\.json"):
        repository.load(path)


def test_unsupported_antenna_type_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    design = _load_design(path)
    design["design"]["antenna_type"] = "unsupported_type"
    _write_design(path, design)

    with pytest.raises(ProjectFormatError, match="unsupported antenna type"):
        repository.load(path)


def test_naive_timestamp_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    document = _load_json(path)
    document["project"]["created_at"] = "2026-10-29T12:00:00"
    _write_json(path, document)

    with pytest.raises(ProjectFormatError, match="timezone-aware"):
        repository.load(path)


def test_invalid_ground_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    design = _load_design(path)
    design["design"]["parameters"]["ground"] = {"kind": "finite"}
    _write_design(path, design)

    with pytest.raises(ProjectFormatError, match="invalid project entry designs/"):
        repository.load(path)


def _rich_result() -> SimulationResult:
    from datetime import UTC, datetime

    from antennadesk.domain.antennas.balun import (
        SQUASH_PRACTICE_49_1_LOSS,
        LossPoint,
    )
    from antennadesk.domain.common.validation import Diagnostic, Severity
    from antennadesk.domain.simulation.far_field import FarFieldRequest
    from antennadesk.domain.simulation.frequency import FrequencyPlan
    from antennadesk.domain.simulation.result import (
        CurrentSample,
        FarFieldPoint,
        FrequencyResult,
        PowerBudget,
        SimulationStatus,
        SourceResult,
    )
    from antennadesk.domain.simulation.segmentation import SegmentationPolicy
    from antennadesk.domain.simulation.solver import SolverMetadata
    from antennadesk.domain.simulation.spec import SimulationSpec

    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.sweep(6_900_000.0, 7_100_000.0, 2),
        segmentation=SegmentationPolicy(
            wire_segments=(("radiator", 21),),
        ),
        far_field=FarFieldRequest(),
        pattern_frequencies_hz=(6_900_000.0,),
        feed_line=FeedLine(
            characteristic_impedance_ohm=75.0,
            length_m=30.0,
            velocity_factor=0.8,
            matched_loss_db_per_100m=1.5,
            attenuation_points=(
                LossPoint(1_000_000.0, 1.0),
                LossPoint(100_000_000.0, 5.0),
            ),
            attenuation_source="test datasheet",
        ),
        transformer_loss=SQUASH_PRACTICE_49_1_LOSS,
        feed_transformer_ratio=4.0,
    )
    current = CurrentSample(
        segment=1,
        tag=1,
        x_m=-1.0,
        y_m=0.0,
        z_m=8.0,
        length_m=1.0,
        current_a=complex(0.1, -0.05),
        magnitude_a=0.1118,
        phase_deg=-26.565,
    )
    far_field = FarFieldPoint(
        theta_deg=0.0,
        phi_deg=0.0,
        gain_vertical_db=2.14,
        gain_horizontal_db=None,
        gain_total_db=2.14,
        axial_ratio=0.0,
        tilt_deg=0.0,
        polarization="LINEAR",
        e_theta_magnitude_v_per_m=0.67,
        e_theta_phase_deg=-122.0,
        e_phi_magnitude_v_per_m=0.0,
        e_phi_phase_deg=0.0,
    )
    frequencies = (
        FrequencyResult(
            frequency_hz=6_900_000.0,
            feed_tag=1,
            feed_segment=11,
            impedance_ohm=complex(60.0, -10.0),
            swr=2.0,
            input_power_w=0.001,
            currents=(current,),
            far_field=(far_field,),
            source_results=(
                SourceResult(
                    wire_id="radiator",
                    offset_m=10.0,
                    tag=1,
                    segment=11,
                    amplitude=1.0,
                    phase_deg=0.0,
                    voltage_v=complex(1.0, 0.0),
                    current_a=complex(0.1, -0.05),
                    impedance_ohm=complex(60.0, -10.0),
                    power_w=0.001,
                ),
            ),
            power_budget=PowerBudget(0.001, 0.0009, 0.0001, 0.0, 90.0),
            directivity_db=2.20,
            realized_gain_db=1.85,
            mismatch_loss_db=0.20,
            feed_line_loss_db=0.45,
            network_loss_db=0.05,
            branch_loss_db=0.04,
            isolation_db=24.0,
            balun_loss_db=0.03,
            transformer_loss_db=0.30,
        ),
        FrequencyResult(
            frequency_hz=7_100_000.0,
            feed_tag=1,
            feed_segment=11,
            impedance_ohm=complex(70.0, 0.0),
            swr=math.inf,
            input_power_w=0.002,
        ),
    )
    return SimulationResult(
        status=SimulationStatus.COMPLETED,
        spec=spec,
        model_fingerprint="a" * 64,
        solver=SolverMetadata(name="nec2c", version="1.3.3", executable="nec2c"),
        frequencies=frequencies,
        diagnostics=(
            Diagnostic(
                code="test.warning",
                severity=Severity.WARNING,
                message="test warning",
                field="test",
            ),
        ),
        raw_input="GW 1 21 ...\n",
        raw_output="FREQUENCY ...\n",
        stderr="",
        duration_s=0.25,
        started_at=datetime(2026, 10, 29, tzinfo=UTC),
        finished_at=datetime(2026, 10, 29, tzinfo=UTC),
    )


def _sparse_result(
    *,
    frequency_count: int = 100,
    pattern_indices: tuple[int, ...] = (0, 25, 50, 74, 99),
    start_hz: float = 6_745_000.0,
    stop_hz: float = 7_455_000.0,
) -> SimulationResult:
    """Build a synthetic sweep with far-field points only at selected indices."""

    from antennadesk.domain.simulation.frequency import FrequencyPlan

    base = _rich_result()
    plan = FrequencyPlan.sweep(start_hz, stop_hz, frequency_count)
    template = base.frequencies[0]
    pattern_set = set(pattern_indices)
    frequencies = tuple(
        replace(
            template,
            frequency_hz=frequency_hz,
            far_field=template.far_field if index in pattern_set else (),
        )
        for index, frequency_hz in enumerate(plan.frequencies_hz)
    )
    pattern_frequencies_hz = tuple(plan.frequencies_hz[index] for index in pattern_indices)
    return replace(
        base,
        spec=replace(
            base.spec,
            frequency_plan=plan,
            pattern_frequencies_hz=pattern_frequencies_hz,
        ),
        frequencies=frequencies,
    )


def _project_with_sparse_patterns(
    sample_project: Project,
    *,
    frequency_count: int = 100,
    pattern_indices: tuple[int, ...] = (0, 25, 50, 74, 99),
) -> Project:
    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    return RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=sample_project,
            design_id=sample_project.designs[0].id,
            result=_sparse_result(
                frequency_count=frequency_count,
                pattern_indices=pattern_indices,
            ),
            created_at=sample_project.updated_at,
        )
    )


def test_round_trip_with_a_100_point_sweep(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )
    from antennadesk.domain.simulation.budget import estimate_compressed_project_bytes
    from antennadesk.domain.simulation.frequency import FrequencyPlan

    plan = FrequencyPlan.sweep(6_700_000.0, 7_500_000.0, 100)
    base = _rich_result()
    points = tuple(
        replace(
            base.frequencies[0],
            frequency_hz=frequency_hz,
            impedance_ohm=complex(60.0 + index * 0.1, -10.0 + index * 0.2),
            swr=1.0 + index * 0.01,
        )
        for index, frequency_hz in enumerate(plan.frequencies_hz)
    )
    result = replace(
        base,
        spec=replace(base.spec, frequency_plan=plan),
        frequencies=points,
    )
    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=sample_project,
            design_id=sample_project.designs[0].id,
            result=result,
            created_at=sample_project.updated_at,
        )
    )
    path = tmp_path / "with-100-points.antennadesk"

    repository.save(project, path)
    loaded = repository.load(path)

    assert loaded == project
    assert len(loaded.simulation_runs[0].result.frequencies) == 100
    # About 4.4 MB compressed for 100 points at 725 segments, below the
    # 32 MB warning threshold.
    estimate = estimate_compressed_project_bytes(
        frequency_count=100,
        far_field_points_per_frequency=0,
        segment_count=725,
    )
    assert estimate < PROJECT_SIZE_WARNING_BYTES
    assert path.stat().st_size < PROJECT_SIZE_WARNING_BYTES


def test_round_trip_with_a_simulation_run(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )
    from antennadesk.domain.antennas.balun import (
        SQUASH_PRACTICE_49_1_LOSS,
        LossPoint,
    )

    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=sample_project,
            design_id=sample_project.designs[0].id,
            result=_rich_result(),
            created_at=sample_project.updated_at,
        )
    )
    path = tmp_path / "with-run.antennadesk"

    repository.save(project, path)
    loaded = repository.load(path)

    assert loaded == project
    assert len(loaded.simulation_runs) == 1
    run = loaded.simulation_runs[0]
    assert run.design_id == sample_project.designs[0].id
    assert run.result.raw_output == "FREQUENCY ...\n"
    assert run.result.frequencies[0].impedance_ohm == complex(60.0, -10.0)
    assert run.result.frequencies[0].directivity_db == pytest.approx(2.20)
    assert run.result.frequencies[0].realized_gain_db == pytest.approx(1.85)
    assert run.result.frequencies[0].mismatch_loss_db == pytest.approx(0.20)
    assert run.result.frequencies[0].feed_line_loss_db == pytest.approx(0.45)
    assert run.result.frequencies[0].network_loss_db == pytest.approx(0.05)
    assert run.result.frequencies[0].branch_loss_db == pytest.approx(0.04)
    assert run.result.frequencies[0].isolation_db == pytest.approx(24.0)
    assert run.result.frequencies[0].balun_loss_db == pytest.approx(0.03)
    assert run.result.frequencies[0].transformer_loss_db == pytest.approx(0.30)
    assert run.result.spec.transformer_loss == SQUASH_PRACTICE_49_1_LOSS
    assert run.result.spec.feed_line is not None
    assert run.result.spec.feed_line.attenuation_points == (
        LossPoint(1_000_000.0, 1.0),
        LossPoint(100_000_000.0, 5.0),
    )
    assert run.result.spec.feed_line.attenuation_source == "test datasheet"
    assert run.result.frequencies[0].source_results[0].wire_id == "radiator"
    assert run.result.frequencies[0].source_results[0].impedance_ohm == complex(60.0, -10.0)
    assert run.result.frequencies[0].source_results[0].power_w == pytest.approx(0.001)
    assert math.isinf(run.result.frequencies[1].swr)
    assert run.result.spec.segmentation.wire_segments == (("radiator", 21),)
    assert run.result.spec.feed_line == FeedLine(
        characteristic_impedance_ohm=75.0,
        length_m=30.0,
        velocity_factor=0.8,
        matched_loss_db_per_100m=1.5,
        attenuation_points=(
            LossPoint(1_000_000.0, 1.0),
            LossPoint(100_000_000.0, 5.0),
        ),
        attenuation_source="test datasheet",
    )
    assert run.result.spec.feed_transformer_ratio == 4.0
    assert run.result.spec.pattern_frequencies_hz == (6_900_000.0,)


def _duplicate_frequency_result(*, far_field_indices: tuple[int, ...]) -> SimulationResult:
    base = _rich_result()
    first, second = base.frequencies
    duplicate_hz = 7_000_000.0
    pattern = first.far_field
    frequencies = tuple(
        replace(
            frequency,
            frequency_hz=duplicate_hz,
            far_field=pattern if index in far_field_indices else (),
        )
        for index, frequency in enumerate((first, second))
    )
    return replace(base, frequencies=frequencies)


@pytest.mark.parametrize(
    "far_field_indices",
    [
        pytest.param((0, 1), id="far-field-in-both"),
        pytest.param((1,), id="far-field-in-second-only"),
    ],
)
def test_duplicate_run_frequencies_with_far_field_are_rejected_before_save(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
    far_field_indices: tuple[int, ...],
) -> None:
    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    path = tmp_path / "existing.antennadesk"
    repository.save(sample_project, path)
    original = path.read_bytes()
    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=sample_project,
            design_id=sample_project.designs[0].id,
            result=_duplicate_frequency_result(far_field_indices=far_field_indices),
            created_at=sample_project.updated_at + timedelta(minutes=1),
        )
    )

    with pytest.raises(ProjectFormatError, match="duplicate frequency_hz"):
        repository.save(project, path)

    assert path.read_bytes() == original


def test_serialized_size_matches_written_file(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"

    repository.save(sample_project, path)

    assert repository.serialized_size(sample_project) == path.stat().st_size


def test_prepared_payload_can_be_written_without_recompression(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "prepared.antennadesk"

    payload = repository.prepare_payload(sample_project)
    try:
        repository.write_payload(path, payload)

        assert payload.payload is None
        assert payload.spool is not None
        assert path.read_bytes() == payload.spool.path.read_bytes()
        assert repository.serialized_size(sample_project) == payload.compressed_bytes
    finally:
        payload.close()


def test_prepared_spool_is_cleaned_up_after_close(
    repository: ProjectContainerRepository,
    sample_project: Project,
) -> None:
    prepared = repository.prepare_payload(sample_project)
    assert prepared.spool is not None
    spool_path = prepared.spool.path
    assert spool_path.is_file()

    prepared.close()

    assert not spool_path.exists()


def test_streamed_container_writer_is_byte_identical_to_writestr(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=2)
    path = tmp_path / "streamed.antennadesk"

    prepared = repository.prepare_payload(project)
    try:
        repository.write_payload(path, prepared)
    finally:
        prepared.close()

    assert path.read_bytes() == _legacy_container_bytes(path)


def test_copied_run_entries_are_byte_identical_to_a_materialized_save(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=3)
    source = tmp_path / "source.antennadesk"
    repository.save(project, source)
    session = repository.open_session(source)

    prepared = repository.prepare_session_payload(session, session.project)
    copied = tmp_path / "copied.antennadesk"
    try:
        repository.write_payload(copied, prepared)
    finally:
        prepared.close()

    materialized = tmp_path / "materialized.antennadesk"
    repository.save(project, materialized)

    assert copied.read_bytes() == materialized.read_bytes()
    assert repository.load(copied) == project


def test_prepare_session_payload_streams_copied_entries_without_reading_them(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    project = _project_with_runs(sample_project, count=2)
    source = tmp_path / "source.antennadesk"
    repository.save(project, source)
    session = repository.open_session(source)
    original = repository._read_entries

    def fail(data: dict[str, bytes]) -> object:
        del data
        raise AssertionError("the streaming save must not materialize copied entries")

    monkeypatch.setattr(repository, "_read_entries", fail)
    prepared = repository.prepare_session_payload(session, session.project)
    target = tmp_path / "streamed-copy.antennadesk"
    try:
        repository.write_payload(target, prepared)
    finally:
        prepared.close()
    monkeypatch.setattr(repository, "_read_entries", original)

    assert repository.load(target) == project


def test_round_trip_with_a_project_feed_line(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.domain.antennas.matching_network import MatchingNetworkPosition

    line = FeedLine(
        characteristic_impedance_ohm=75.0,
        length_m=30.0,
        velocity_factor=0.8,
        matched_loss_db_per_100m=1.5,
    )
    project = replace(
        sample_project,
        feed_line=line,
        matching_network_position=MatchingNetworkPosition.SHACK,
    )
    path = tmp_path / "feed-line.antennadesk"

    repository.save(project, path)
    loaded = repository.load(path)

    assert loaded.feed_line == line
    assert loaded.matching_network_position is MatchingNetworkPosition.SHACK
    assert loaded == project


def test_round_trip_with_a_construction_record(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from uuid import uuid4

    from antennadesk.domain.projects.construction import (
        AsBuiltDimension,
        ConstructionChecklistItem,
        ConstructionRecord,
    )

    record = ConstructionRecord(
        as_built_notes="Built in the back yard",
        dimensions=(
            AsBuiltDimension(
                id=uuid4(),
                label="Radiator length",
                design_value_m=20.0,
                actual_value_m=19.9,
                notes="Cut slightly long",
            ),
        ),
        checklist=(
            ConstructionChecklistItem("check_dimensions", checked=True),
            ConstructionChecklistItem("measure_swr"),
        ),
    )
    project = replace(sample_project, construction_record=record)
    path = tmp_path / "construction.antennadesk"

    repository.save(project, path)
    loaded = repository.load(path)

    assert loaded.construction_record == record
    assert loaded == project


def test_round_trip_with_installation_profiles(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from uuid import uuid4

    from antennadesk.domain.environment.ground import FREE_SPACE
    from antennadesk.domain.projects.installation import (
        InstallationProfile,
        InstallationSupport,
    )

    home = InstallationProfile(
        id=uuid4(),
        name="Home",
        available_height_m=12.0,
        available_width_m=30.0,
        orientation_deg=90.0,
        ground=FREE_SPACE,
        support=InstallationSupport.MAST,
        notes="Back yard",
        image_reference="site.png",
    )
    portable = InstallationProfile(
        id=uuid4(),
        name="Portable",
        available_height_m=4.0,
        support=InstallationSupport.PORTABLE,
    )
    project = replace(
        sample_project,
        installation_profiles=(home, portable),
        active_installation_profile_id=portable.id,
    )
    path = tmp_path / "installation.antennadesk"

    repository.save(project, path)
    loaded = repository.load(path)

    assert loaded == project
    assert loaded.active_installation_profile == portable


def test_round_trip_preserves_band_analysis_metadata(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from uuid import uuid4

    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    batch_id = uuid4()
    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=sample_project,
            design_id=sample_project.designs[0].id,
            result=_rich_result(),
            created_at=sample_project.updated_at,
            band_id="40m",
            batch_id=batch_id,
        )
    )
    path = tmp_path / "with-band-run.antennadesk"

    repository.save(project, path)
    loaded = repository.load(path)

    assert loaded == project
    run = loaded.simulation_runs[0]
    assert run.band_id == "40m"
    assert run.batch_id == batch_id
    analysis = loaded.latest_band_analysis(sample_project.designs[0].id)
    assert analysis is not None
    assert analysis.bands[0].band.name == "40m"


def _write_raw_zip(
    path: Path,
    entries: list[tuple[zipfile.ZipInfo, bytes]],
) -> None:
    with zipfile.ZipFile(path, "w") as archive:
        for info, data in entries:
            archive.writestr(info, data)


def _zip_info(
    name: str,
    *,
    compression: int = zipfile.ZIP_DEFLATED,
    flag_bits: int = 0,
    external_attr: int = 0o644 << 16,
) -> zipfile.ZipInfo:
    info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
    info.compress_type = compression
    info.flag_bits = flag_bits
    info.external_attr = external_attr
    return info


def test_missing_manifest_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    entries = _read_entries(path)
    del entries["manifest.json"]
    _write_entries(path, entries)

    with pytest.raises(ProjectFormatError, match=r"manifest\.json"):
        repository.load(path)


def test_manifest_entry_missing_from_zip_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    entries = _read_entries(path)
    entries.pop("project.json")
    _write_entries(path, entries)

    with pytest.raises(ProjectFormatError, match="mismatch"):
        repository.load(path)


def test_extra_zip_entry_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    entries = _read_entries(path)
    entries["runs/00000000-0000-0000-0000-000000000099.json"] = b"{}"
    _write_entries(path, entries)

    with pytest.raises(ProjectFormatError, match="mismatch"):
        repository.load(path)


def test_crc_mismatch_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    manifest = _manifest(path)
    manifest["entries"][0]["crc32"] = (manifest["entries"][0]["crc32"] + 1) & 0xFFFFFFFF
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="CRC mismatch"):
        repository.load(path)


def test_sha256_mismatch_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    manifest = _manifest(path)
    manifest["entries"][0]["sha256"] = "0" * 64
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="SHA-256 mismatch"):
        repository.load(path)


def test_uncompressed_size_mismatch_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    manifest = _manifest(path)
    manifest["entries"][0]["uncompressed_bytes"] += 1
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="size mismatch"):
        repository.load(path)


def test_compressed_size_mismatch_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    manifest = _manifest(path)
    manifest["entries"][0]["compressed_bytes"] += 1
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="compressed size mismatch"):
        repository.load(path)


@pytest.mark.parametrize(
    "name",
    [
        "../evil.json",
        "/absolute.json",
        "runs\\evil.json",
        "designs/not-a-uuid.json",
        "unknown/entry.json",
    ],
)
def test_unsafe_or_unknown_entry_paths_are_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
    name: str,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    entries = _read_entries(path)
    entries[name] = b"{}"
    _write_entries(path, entries)

    with pytest.raises(ProjectFormatError):
        repository.load(path)


def test_duplicate_case_insensitive_entry_names_are_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from uuid import uuid4

    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    design_id = uuid4()
    lower = f"designs/{design_id}.json"
    upper = f"designs/{str(design_id).upper()}.json"
    entries = _read_entries(path)
    entries[lower] = b"{}"
    entries[upper] = b"{}"
    _write_entries(path, entries)

    with pytest.raises(ProjectFormatError, match="case-insensitive duplicate"):
        repository.load(path)


def test_symlink_entry_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from uuid import uuid4

    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    entries = _read_entries(path)
    entries.pop("manifest.json")
    name = f"designs/{uuid4()}.json"
    _write_raw_zip(
        path,
        [(_zip_info(name, external_attr=0o120777 << 16), b"{}")],
    )

    with pytest.raises(ProjectFormatError, match="symbolic links"):
        repository.load(path)


def test_encrypted_entry_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:

    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    raw = bytearray(path.read_bytes())
    for signature, offset in ((b"PK\x03\x04", 6), (b"PK\x01\x02", 8)):
        index = raw.find(signature)
        while index != -1:
            raw[index + offset] |= 0x1
            index = raw.find(signature, index + 4)
    path.write_bytes(raw)

    with pytest.raises(ProjectFormatError, match="encrypted"):
        repository.load(path)


def test_unsupported_compression_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from uuid import uuid4

    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    name = f"designs/{uuid4()}.json"
    _write_raw_zip(
        path,
        [(_zip_info(name, compression=zipfile.ZIP_BZIP2), b"{}")],
    )

    with pytest.raises(ProjectFormatError, match="compression"):
        repository.load(path)


def test_entry_limit_is_enforced_on_save_and_load(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    monkeypatch.setattr(container_module, "MAX_ENTRY_BYTES", 64)

    with pytest.raises(ProjectTooLargeError, match="too large"):
        repository.prepare_payload(sample_project)
    with pytest.raises(ProjectTooLargeError, match="too large"):
        repository.load(path)


def test_manifest_limit_is_enforced_on_load(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    monkeypatch.setattr(container_module, "MAX_MANIFEST_BYTES", 8)

    with pytest.raises(ProjectTooLargeError, match="manifest is too large"):
        repository.load(path)


def test_entry_count_limit_is_enforced_on_save_and_load(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    monkeypatch.setattr(container_module, "MAX_ENTRIES", 2)

    with pytest.raises(ProjectTooLargeError, match="too many entries"):
        repository.prepare_payload(sample_project)
    with pytest.raises(ProjectTooLargeError, match="too many entries"):
        repository.load(path)


def test_path_length_limit_is_enforced_on_save(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(container_module, "MAX_PATH_BYTES", 5)

    with pytest.raises(ProjectTooLargeError, match="path is too long"):
        repository.prepare_payload(sample_project)


def test_run_raw_text_is_stored_in_separate_entries(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=sample_project,
            design_id=sample_project.designs[0].id,
            result=_rich_result(),
            created_at=sample_project.updated_at,
        )
    )
    path = tmp_path / "with-run.antennadesk"
    repository.save(project, path)

    entries = _read_entries(path)
    run_path = next(name for name in entries if name.startswith("runs/") and name.endswith(".json"))
    run_document = json.loads(entries[run_path])
    assert run_document["run"]["result"]["raw_input"] == ""
    assert run_document["run"]["result"]["raw_output"] == ""
    assert f"{run_path[:-5]}.raw-input.txt" in entries
    assert f"{run_path[:-5]}.raw-output.txt" in entries
    assert b"FREQUENCY" in entries[f"{run_path[:-5]}.raw-output.txt"]
    assert repository.load(path) == project


def test_optimization_is_a_separate_entry(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from datetime import UTC, datetime

    from antennadesk.domain.optimization.summary import (
        OptimizationMode,
        OptimizationSummary,
    )

    summary = OptimizationSummary(
        mode=OptimizationMode.SINGLE,
        objective="swr",
        status="ok",
        budget_profile="quick",
        evaluations=10,
        seed=1,
        best_values={"length_m": 20.0},
        best_metrics={"swr": 1.1},
        completed_at=datetime(2026, 10, 29, tzinfo=UTC),
    )
    design = sample_project.designs[0].with_optimization_summary(summary)
    project = sample_project.with_design(design, updated_at=sample_project.updated_at)
    path = tmp_path / "with-optimization.antennadesk"
    repository.save(project, path)

    entries = _read_entries(path)
    optimization_path = f"optimizations/{design.id}.json"
    design_path = f"designs/{design.id}.json"
    assert optimization_path in entries
    assert json.loads(entries[design_path])["design"].get("optimization_summary") is None
    assert repository.load(path) == project


def test_optimization_for_an_unknown_design_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from uuid import uuid4

    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    entries = _read_entries(path)
    manifest = json.loads(entries["manifest.json"])
    name = f"optimizations/{uuid4()}.json"
    entries[name] = b"{}"
    manifest["entries"].append(
        {
            "path": name,
            "kind": "optimization",
            "uncompressed_bytes": 2,
            "compressed_bytes": 4,
            "crc32": zlib.crc32(b"{}") & 0xFFFFFFFF,
            "sha256": hashlib.sha256(b"{}").hexdigest(),
        }
    )
    entries["manifest.json"] = json.dumps(manifest).encode("utf-8")
    _write_container(path, entries)

    with pytest.raises(ProjectFormatError, match="optimization"):
        repository.load(path)


def _replace_entry(path: Path, name: str, document: dict[str, Any]) -> None:
    entries = _read_entries(path)
    entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)


def test_manifest_duplicate_path_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    manifest = _manifest(path)
    manifest["entries"].append(dict(manifest["entries"][0]))
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="duplicate manifest entry path"):
        repository.load(path)


def test_manifest_self_entry_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    manifest = _manifest(path)
    manifest["entries"].append(
        {
            "path": "manifest.json",
            "kind": "metadata",
            "uncompressed_bytes": 1,
            "compressed_bytes": 1,
            "crc32": 0,
            "sha256": "0" * 64,
        }
    )
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="must not list itself"):
        repository.load(path)


def test_manifest_missing_project_entry_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    manifest = _manifest(path)
    manifest["entries"] = [
        entry for entry in manifest["entries"] if entry["path"] != "project.json"
    ]
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="missing the project metadata"):
        repository.load(path)


def test_manifest_naive_timestamp_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    manifest = _manifest(path)
    manifest["created_at"] = "2026-10-29T12:00:00"
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="timezone-aware"):
        repository.load(path)


def test_container_version_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    manifest = _manifest(path)
    manifest["container_version"] = CONTAINER_VERSION + 1
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="container version"):
        repository.load(path)


def test_invalid_manifest_json_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    entries = _read_entries(path)
    entries["manifest.json"] = b"{not json"
    _write_entries(path, entries)

    with pytest.raises(ProjectFormatError, match="invalid project manifest"):
        repository.load(path)


def test_design_with_embedded_optimization_summary_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from datetime import UTC, datetime

    from antennadesk.domain.optimization.summary import (
        OptimizationMode,
        OptimizationSummary,
    )

    summary = OptimizationSummary(
        mode=OptimizationMode.SINGLE,
        objective="swr",
        status="ok",
        budget_profile="quick",
        evaluations=1,
        seed=1,
        best_values={},
        best_metrics={},
        completed_at=datetime(2026, 10, 29, tzinfo=UTC),
    )
    design = sample_project.designs[0].with_optimization_summary(summary)
    project = sample_project.with_design(design, updated_at=sample_project.updated_at)
    path = tmp_path / "dipole.antennadesk"
    repository.save(project, path)

    entries = _read_entries(path)
    design_name = f"designs/{design.id}.json"
    design_document = json.loads(entries[design_name])
    design_document["design"]["optimization_summary"] = json.loads(
        entries[f"optimizations/{design.id}.json"]
    )["summary"]
    _replace_entry(path, design_name, design_document)

    with pytest.raises(ProjectFormatError, match="must not embed"):
        repository.load(path)


def test_run_id_mismatch_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from uuid import uuid4

    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=sample_project,
            design_id=sample_project.designs[0].id,
            result=_rich_result(),
            created_at=sample_project.updated_at,
        )
    )
    path = tmp_path / "with-run.antennadesk"
    repository.save(project, path)
    run_name = next(
        name for name in _read_entries(path) if name.startswith("runs/") and name.endswith(".json")
    )
    run_document = json.loads(_read_entries(path)[run_name])
    run_document["run"]["id"] = str(uuid4())
    _replace_entry(path, run_name, run_document)

    with pytest.raises(ProjectFormatError, match="run id does not match"):
        repository.load(path)


def test_raw_text_without_run_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from uuid import uuid4

    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    entries = _read_entries(path)
    manifest = json.loads(entries["manifest.json"])
    name = f"runs/{uuid4()}.raw-input.txt"
    entries[name] = b"CE test"
    manifest["entries"].append(
        {
            "path": name,
            "kind": "raw-input",
            "uncompressed_bytes": len(entries[name]),
            "compressed_bytes": 0,
            "crc32": zlib.crc32(entries[name]) & 0xFFFFFFFF,
            "sha256": hashlib.sha256(entries[name]).hexdigest(),
        }
    )
    entries["manifest.json"] = json.dumps(manifest).encode("utf-8")
    _write_container(path, entries)

    with pytest.raises(ProjectFormatError, match="no run entry"):
        repository.load(path)


def test_raw_text_invalid_utf8_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=sample_project,
            design_id=sample_project.designs[0].id,
            result=_rich_result(),
            created_at=sample_project.updated_at,
        )
    )
    path = tmp_path / "with-run.antennadesk"
    repository.save(project, path)
    run_name = next(
        name for name in _read_entries(path) if name.startswith("runs/") and name.endswith(".json")
    )
    raw_name = f"{run_name[:-5]}.raw-input.txt"
    entries = _read_entries(path)
    entries[raw_name] = b"\xff\xfe"
    _write_container(path, entries)

    with pytest.raises(ProjectFormatError, match="not UTF-8"):
        repository.load(path)


def test_manifest_kind_mismatch_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    manifest = _manifest(path)
    design_entry = next(
        entry for entry in manifest["entries"] if entry["path"].startswith("designs/")
    )
    design_entry["kind"] = "run"
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="kind does not match"):
        repository.load(path)


def test_invalid_uuid_entry_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    entries = _read_entries(path)
    manifest = json.loads(entries["manifest.json"])
    existing = next((name, data) for name, data in entries.items() if name.startswith("designs/"))
    name = "designs/not-a-uuid.json"
    entries[name] = existing[1]
    manifest["entries"].append(
        {
            "path": name,
            "kind": "design",
            "uncompressed_bytes": len(existing[1]),
            "compressed_bytes": 0,
            "crc32": zlib.crc32(existing[1]) & 0xFFFFFFFF,
            "sha256": hashlib.sha256(existing[1]).hexdigest(),
        }
    )
    entries["manifest.json"] = json.dumps(manifest).encode("utf-8")
    _write_container(path, entries)

    with pytest.raises(ProjectFormatError, match="not a UUID"):
        repository.load(path)


@pytest.mark.filterwarnings("ignore:Duplicate name")
def test_duplicate_zip_entry_name_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "dipole.antennadesk"
    repository.save(sample_project, path)
    entries = _read_entries(path)
    name = "designs/00000000-0000-0000-0000-000000000077.json"
    _write_raw_zip(
        path,
        [
            (_zip_info("manifest.json"), entries["manifest.json"]),
            (_zip_info(name), b"{}"),
            (_zip_info(name), b"{}"),
        ],
    )

    with pytest.raises(ProjectFormatError, match="duplicate project entry name"):
        repository.load(path)


def _project_with_runs(
    sample_project: Project,
    count: int = 3,
) -> Project:
    from datetime import timedelta

    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    project = sample_project
    for index in range(count):
        project = RecordSimulationRun().execute(
            RecordSimulationRunCommand(
                project=project,
                design_id=sample_project.designs[0].id,
                result=_rich_result(),
                created_at=sample_project.updated_at + timedelta(minutes=index),
            )
        )
    return project


def test_open_session_rejects_the_total_expanded_limit_before_reading_runs(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    project = _project_with_runs(sample_project, count=2)
    path = tmp_path / "expanded-limit.antennadesk"
    repository.save(project, path)
    with zipfile.ZipFile(path) as archive:
        manifest_info = next(
            info for info in archive.infolist() if info.filename == "manifest.json"
        )
        manifest_bytes = archive.read(manifest_info)
    manifest = json.loads(manifest_bytes)
    expanded = len(manifest_bytes) + sum(
        entry["uncompressed_bytes"] for entry in manifest["entries"]
    )
    monkeypatch.setattr(container_module, "MAX_PROJECT_UNCOMPRESSED_BYTES", expanded - 1)

    def fail_if_run_payloads_are_read(data: dict[str, bytes]) -> object:
        raise AssertionError("open_session must reject before reading deferred runs")

    monkeypatch.setattr(repository, "_read_runs", fail_if_run_payloads_are_read)

    with pytest.raises(ProjectTooLargeError, match="when expanded"):
        repository.open_session(path)


def test_open_session_keeps_runs_lazy(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    project = _project_with_runs(sample_project)
    path = tmp_path / "lazy.antennadesk"
    repository.save(project, path)
    calls: list[dict[str, bytes]] = []

    def fail_if_run_payloads_are_read(data: dict[str, bytes]) -> object:
        calls.append(data)
        raise AssertionError("open_session must not read run payloads")

    monkeypatch.setattr(repository, "_read_runs", fail_if_run_payloads_are_read)

    session = repository.open_session(path)

    assert session.project.simulation_runs == ()
    assert session.run_count() == 3
    assert calls == []


def test_session_loads_only_the_requested_run(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    project = _project_with_runs(sample_project)
    path = tmp_path / "lazy-one.antennadesk"
    repository.save(project, path)
    original = repository._read_runs
    calls: list[set[str]] = []

    def counted(
        data: dict[str, bytes],
        *,
        external_patterns: bool = False,
        include_patterns: bool = True,
    ) -> object:
        calls.append(set(data))
        return original(
            data,
            external_patterns=external_patterns,
            include_patterns=include_patterns,
        )

    monkeypatch.setattr(repository, "_read_runs", counted)
    session = repository.open_session(path)

    latest = session.latest_run(sample_project.designs[0].id)

    assert latest == project.simulation_runs[-1]
    assert len(calls) == 1
    run_id = latest.id if latest is not None else None
    assert f"runs/{run_id}.json" in calls[0]
    assert len(session.cached_runs()) == 1


def test_session_materializes_every_run_on_demand(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project)
    path = tmp_path / "materialize.antennadesk"
    repository.save(project, path)

    session = repository.open_session(path)
    materialized = session.materialize()

    assert materialized == project
    assert len(materialized.simulation_runs) == 3


def test_read_project_hydrates_a_pattern_free_single_run_summary(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.application.use_cases.read_project import (
        ProjectReadRequest,
        ReadProject,
    )

    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "read-summary.antennadesk"
    repository.save(project, path)

    result = ReadProject(repository).execute(ProjectReadRequest(path=path))

    assert result.session is not None
    assert result.run is not None
    assert result.run.id == run.id
    assert all(not frequency.far_field for frequency in result.run.result.frequencies)
    assert result.session.pattern_state(run.id) is PatternAvailability.NOT_LOADED
    assert result.session.load_run(run.id) == run


def test_session_loads_patterns_lazily_for_a_v2_run(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "lazy-patterns.antennadesk"
    repository.save(project, path)

    session = repository.open_session(path)
    assert session.pattern_state(run.id) is PatternAvailability.NOT_LOADED

    summary = session.load_run_without_patterns(run.id)
    assert summary.id == run.id
    assert all(not frequency.far_field for frequency in summary.result.frequencies)
    assert session.pattern_state(run.id) is PatternAvailability.NOT_LOADED

    patterns = session.load_patterns(run.id)
    assert len(patterns) == 1
    assert patterns[0].frequency_hz == pytest.approx(6_900_000.0)
    assert patterns[0].far_field
    assert session.pattern_state(run.id) is PatternAvailability.AVAILABLE

    loaded = session.load_run(run.id)
    assert loaded == run
    assert session.load_run(run.id) is loaded


def test_session_reports_no_pattern_for_a_v2_run_without_far_field(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    base = _rich_result()
    result = replace(
        base,
        frequencies=tuple(replace(value, far_field=()) for value in base.frequencies),
    )
    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=sample_project,
            design_id=sample_project.designs[0].id,
            result=result,
            created_at=sample_project.updated_at,
        )
    )
    run = project.simulation_runs[0]
    path = tmp_path / "session-no-pattern.antennadesk"
    repository.save(project, path)

    session = repository.open_session(path)
    assert session.pattern_state(run.id) is PatternAvailability.NO_PATTERN
    assert session.load_patterns(run.id) == ()
    assert session.load_run(run.id) == run


def test_session_reads_a_v1_run_with_embedded_patterns(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    source = tmp_path / "v2-for-v1-session.antennadesk"
    repository.save(project, source)
    v1_path = tmp_path / "v1-session.antennadesk"
    _write_v1_container(v1_path, _read_entries(source))

    session = repository.open_session(v1_path)
    assert session.pattern_state(run.id) is PatternAvailability.AVAILABLE
    summary = session.load_run_without_patterns(run.id)
    assert summary == run
    patterns = session.load_patterns(run.id)
    assert len(patterns) == 1
    assert patterns[0].far_field
    assert session.load_run(run.id) == run


def test_session_release_cached_patterns_reloads_on_demand(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "release-patterns.antennadesk"
    repository.save(project, path)
    session = repository.open_session(path)

    loaded = session.load_run(run.id)
    assert session.cached_runs()[run.id] is loaded
    session.release_cached_patterns()
    assert session.cached_runs() == {}
    assert session.pattern_state(run.id) is PatternAvailability.NOT_LOADED
    summary = session.load_run_without_patterns(run.id)
    assert summary != loaded
    assert all(not frequency.far_field for frequency in summary.result.frequencies)
    assert session.load_run(run.id) == loaded


def test_session_rejects_an_unknown_run_in_the_pattern_accessor(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from uuid import uuid4

    project = _project_with_runs(sample_project, count=1)
    path = tmp_path / "unknown-pattern-run.antennadesk"
    repository.save(project, path)
    session = repository.open_session(path)

    with pytest.raises(ValueError, match="not indexed"):
        session.pattern_state(uuid4())


def test_session_latest_band_analysis_uses_the_manifest_index(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from datetime import timedelta
    from uuid import uuid4

    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    batch_id = uuid4()
    project = sample_project
    for index, band_id in enumerate(("40m", "20m")):
        project = RecordSimulationRun().execute(
            RecordSimulationRunCommand(
                project=project,
                design_id=sample_project.designs[0].id,
                result=_rich_result(),
                created_at=sample_project.updated_at + timedelta(minutes=index),
                band_id=band_id,
                batch_id=batch_id,
            )
        )
    path = tmp_path / "band-session.antennadesk"
    repository.save(project, path)

    session = repository.open_session(path)
    analysis = session.latest_band_analysis(sample_project.designs[0].id)

    assert analysis is not None
    assert analysis.batch_id == batch_id
    assert [band.band.name for band in analysis.bands] == ["40m", "20m"]
    assert analysis.bands[0].result == project.simulation_runs[0].result


def test_open_design_only_ignores_run_entries(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project)
    path = tmp_path / "design-only.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    run_name = next(name for name in entries if name.startswith("runs/") and name.endswith(".json"))
    entries[run_name] = b"{not a run"
    _write_container(path, entries)

    recovered = repository.open_design_only(path)

    assert recovered.designs == project.designs
    assert recovered.simulation_runs == ()
    assert recovered.name == project.name


def test_manifest_run_index_must_match_the_entries(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    path = tmp_path / "bad-index.antennadesk"
    repository.save(project, path)
    manifest = _manifest(path)
    manifest["runs"] = []
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="run index"):
        repository.open_session(path)


def test_manifest_design_index_must_match_the_entries(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    path = tmp_path / "bad-design-index.antennadesk"
    repository.save(sample_project, path)
    manifest = _manifest(path)
    manifest["design_ids"] = []
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="design index"):
        repository.open_session(path)


def test_open_design_only_ignores_missing_run_entries(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    path = tmp_path / "missing-run.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    entries.pop(
        next(name for name in entries if name.startswith("runs/") and name.endswith(".json"))
    )
    _write_entries(path, entries)

    with pytest.raises(ProjectFormatError, match="mismatch"):
        repository.open_session(path)

    recovered = repository.open_design_only(path)

    assert recovered.designs == project.designs
    assert recovered.simulation_runs == ()


def test_session_surfaces_a_corrupt_run_only_when_requested(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    path = tmp_path / "corrupt-run.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    run_name = next(name for name in entries if name.startswith("runs/") and name.endswith(".json"))
    entries[run_name] = b"{not a run"
    _write_container(path, entries)

    session = repository.open_session(path)
    assert session.project.simulation_runs == ()

    with pytest.raises(ProjectFormatError, match="invalid project entry"):
        session.latest_run(sample_project.designs[0].id)


def test_prepared_project_reports_compressed_and_expanded_sizes(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    prepared = repository.prepare_payload(sample_project)
    path = tmp_path / "sizes.antennadesk"
    repository.write_payload(path, prepared)

    with zipfile.ZipFile(path) as archive:
        expanded = sum(info.file_size for info in archive.infolist())
        entries = len(archive.infolist())

    assert prepared.compressed_bytes == path.stat().st_size
    assert prepared.expanded_bytes == expanded
    assert prepared.entry_count == entries
    assert prepared.limits.container_bytes == MAX_PROJECT_SIZE_BYTES


def test_prepare_session_payload_copies_runs_without_materializing(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    project = _project_with_runs(sample_project, count=3)
    source = tmp_path / "source.antennadesk"
    repository.save(project, source)
    session = repository.open_session(source)
    original = repository._read_runs

    def fail(data: dict[str, bytes]) -> object:
        del data
        raise AssertionError("lazy save must not parse run payloads")

    monkeypatch.setattr(repository, "_read_runs", fail)
    prepared = repository.prepare_session_payload(session, session.project)
    target = tmp_path / "lazy-saved.antennadesk"
    repository.write_payload(target, prepared)

    monkeypatch.setattr(repository, "_read_runs", original)
    assert repository.load(target) == project


def test_copied_run_hash_mismatch_aborts_the_streaming_save(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    source = tmp_path / "corrupt-source.antennadesk"
    repository.save(project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    run_entry = next(entry for entry in manifest["entries"] if entry["kind"] == "run")
    run_entry["sha256"] = "0" * 64
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    _write_entries(source, entries)
    session = repository.open_session(source)

    with pytest.raises(ProjectFormatError, match="SHA-256 mismatch"):
        repository.prepare_session_payload(session, session.project)

    assert not list(tmp_path.glob(".corrupt-source.antennadesk.*.tmp"))


def test_prepare_session_payload_adds_new_runs(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    source_project = _project_with_runs(sample_project, count=1)
    source = tmp_path / "source.antennadesk"
    repository.save(source_project, source)
    session = repository.open_session(source)
    updated = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=session.project,
            design_id=session.project.designs[0].id,
            result=_rich_result(),
            created_at=source_project.updated_at + timedelta(minutes=10),
        )
    )
    prepared = repository.prepare_session_payload(session, updated)
    target = tmp_path / "with-new-run.antennadesk"
    repository.write_payload(target, prepared)

    loaded = repository.load(target)
    assert len(loaded.simulation_runs) == 2
    assert {run.id for run in loaded.simulation_runs} == {
        *[run.id for run in source_project.simulation_runs],
        updated.simulation_runs[-1].id,
    }


def test_prepare_session_payload_adds_a_sparse_pattern_run(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    source_project = _project_with_runs(sample_project, count=1)
    source = tmp_path / "source-sparse.antennadesk"
    repository.save(source_project, source)
    session = repository.open_session(source)
    sparse_result = _sparse_result(pattern_indices=(0, 25, 50, 74, 99))
    updated = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=session.project,
            design_id=session.project.designs[0].id,
            result=sparse_result,
            created_at=source_project.updated_at + timedelta(minutes=10),
        )
    )
    prepared = repository.prepare_session_payload(session, updated)
    target = tmp_path / "with-sparse-run.antennadesk"
    repository.write_payload(target, prepared)

    loaded = repository.load(target)
    assert len(loaded.simulation_runs) == 2
    expected = replace(
        source_project,
        simulation_runs=(
            source_project.simulation_runs[0],
            updated.simulation_runs[-1],
        ),
        updated_at=updated.updated_at,
    )
    assert loaded == expected


def test_prepare_session_payload_can_keep_only_retained_runs(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=3)
    source = tmp_path / "source.antennadesk"
    repository.save(project, source)
    session = repository.open_session(source)
    compacted_project = replace(project, simulation_runs=(), updated_at=project.updated_at)
    prepared = repository.prepare_session_payload(
        session,
        compacted_project,
        retained_only=True,
    )
    target = tmp_path / "retained.antennadesk"
    repository.write_payload(target, prepared)

    loaded = repository.load(target)
    assert len(loaded.simulation_runs) == 1
    assert loaded.simulation_runs[0].id in {run.id for run in project.simulation_runs}


def test_prepare_session_payload_with_new_runs_and_retention_falls_back(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    source_project = _project_with_runs(sample_project, count=2)
    source = tmp_path / "source.antennadesk"
    repository.save(source_project, source)
    session = repository.open_session(source)
    updated = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=session.project,
            design_id=session.project.designs[0].id,
            result=_rich_result(),
            created_at=source_project.updated_at + timedelta(minutes=10),
        )
    )
    prepared = repository.prepare_session_payload(
        session,
        updated,
        retained_only=True,
    )
    target = tmp_path / "retained-with-new.antennadesk"
    repository.write_payload(target, prepared)

    loaded = repository.load(target)
    assert len(loaded.simulation_runs) == 1
    assert loaded.simulation_runs[0].id == updated.simulation_runs[-1].id


def test_round_trip_with_site_ground(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    profile = SiteGroundProfile(
        second_medium_relative_permittivity=81.0,
        second_medium_conductivity_s_per_m=5.0,
        edge_distance_m=50.0,
        edge_shape=EdgeShape.CIRCULAR,
        edge_height_m=0.0,
        label="Coastal cliff",
        notes="Far-field only.",
    )
    project = sample_project.with_site_ground(
        profile,
        updated_at=sample_project.updated_at,
    )
    path = tmp_path / "site-ground.antennadesk"
    repository.save(project, path)

    loaded = repository.load(path)

    assert loaded == project
    assert loaded.site_ground == profile
    document = _load_json(path)
    assert document["project"]["site_ground"]["edge_shape"] == "circular"


def test_schema_59_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-59.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 59
    project_document = json.loads(entries["project.json"])
    project_document["schema_version"] = 59
    project_document["project"].pop("site_ground", None)
    entries["project.json"] = json.dumps(project_document, separators=(",", ":")).encode("utf-8")
    for name in entries:
        if name.startswith(("designs/", "optimizations/", "runs/")) and name.endswith(".json"):
            document = json.loads(entries[name])
            document["schema_version"] = 59
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)
    assert loaded.site_ground is None

    target = tmp_path / "schema-current.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_60_container_migrates_a_vertical_at_zero_droop(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from uuid import uuid4

    from antennadesk.domain.antennas.vertical import VerticalParameters
    from antennadesk.domain.projects.project import DesignVariant

    parameters = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=10.0,
        base_height_m=2.0,
        radial_count=8,
        radial_length_m=5.0,
    )
    design = DesignVariant(
        id=uuid4(),
        name="Vertical",
        antenna_type="vertical",
        parameters=parameters,
        antenna=parameters.to_antenna(),
    )
    source = tmp_path / "schema-60.antennadesk"
    repository.save(replace(sample_project, designs=(design,)), source)

    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 60
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    project_document = json.loads(entries["project.json"])
    project_document["schema_version"] = 60
    entries["project.json"] = json.dumps(project_document, separators=(",", ":")).encode("utf-8")
    design_entry = next(name for name in entries if name.startswith("designs/"))
    design_document = json.loads(entries[design_entry])
    design_document["schema_version"] = 60
    design_document["design"]["parameters"].pop("radial_droop_deg")
    entries[design_entry] = json.dumps(design_document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded.designs[0].parameters.radial_droop_deg == 0.0
    target = tmp_path / "schema-current-vertical.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_61_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-61.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 61
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 61
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded == sample_project
    target = tmp_path / "schema-current-61.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_62_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-62.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 62
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 62
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded == sample_project
    target = tmp_path / "schema-current-62.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_64_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-64.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 64
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 64
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded == sample_project
    target = tmp_path / "schema-current-64.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_74_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-74.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 74
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 74
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded == sample_project
    target = tmp_path / "schema-current-74.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_75_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-75.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 75
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 75
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded == sample_project
    target = tmp_path / "schema-current-75.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_65_common_level_matching_migrates_to_one_network_per_level(
    repository: ProjectContainerRepository,
    tmp_path: Path,
) -> None:
    matching = design_l_network(100.0 + 0.0j, 14_100_000.0, source_impedance_ohm=50.0)
    assert matching is not None
    parameters = StackedYagiParameters(
        yagi=stacked_yagi_parameters(
            frequency_hz=14_100_000.0,
            count=2,
            height_m=10.0,
            spacing_m=10.6,
        ).yagi,
        count=2,
        spacing_m=10.6,
        feed=StackedYagiFeed(
            mode=StackedYagiFeedMode.WILKINSON,
            reference_length_m=2.0,
            line_increment_m=0.0,
            level_matching_networks=(matching, matching),
        ),
    )
    project = CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="Schema 65 matching",
            variant_name="Stack",
            parameters=parameters,
        )
    )
    source = tmp_path / "schema-65-matching.antennadesk"
    repository.save(project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 65
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")

    def downgrade(value: object) -> None:
        if isinstance(value, list):
            for item in value:
                downgrade(item)
            return
        if not isinstance(value, dict):
            return
        networks = value.get("level_matching_networks")
        if isinstance(networks, list):
            value.pop("level_matching_networks")
            value["level_matching_network"] = networks[0] if networks else None
        for child in value.values():
            downgrade(child)

    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 65
            downgrade(document)
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded.designs[0].parameters.feed.level_matching_networks == (
        matching,
        matching,
    )


def test_schema_66_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-66.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 66
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 66
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded == sample_project
    target = tmp_path / "schema-current-66.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_67_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-67.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 67
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 67
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded == sample_project
    target = tmp_path / "schema-current-67.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_68_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-68.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 68
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 68
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded == sample_project
    target = tmp_path / "schema-current-68.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_69_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-69.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 69
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 69
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded == sample_project
    target = tmp_path / "schema-current-69.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_70_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-70.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 70
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 70
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded == sample_project
    target = tmp_path / "schema-current-70.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_71_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-71.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 71
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 71
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded == sample_project
    target = tmp_path / "schema-current-71.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_72_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-72.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 72
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 72
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded == sample_project
    target = tmp_path / "schema-current-72.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def test_schema_73_container_migrates_to_current(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    source = tmp_path / "schema-73.antennadesk"
    repository.save(sample_project, source)
    entries = _read_entries(source)
    manifest = json.loads(entries["manifest.json"])
    manifest["schema_version"] = 73
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    for name, payload in tuple(entries.items()):
        if not name.endswith(".json"):
            continue
        document = json.loads(payload)
        if isinstance(document, dict) and document.get("schema_version") == SCHEMA_VERSION:
            document["schema_version"] = 73
            entries[name] = json.dumps(document, separators=(",", ":")).encode("utf-8")
    _write_container(source, entries)

    loaded = repository.load(source)

    assert loaded == sample_project
    target = tmp_path / "schema-current-73.antennadesk"
    repository.save(loaded, target)
    assert _manifest(target)["schema_version"] == SCHEMA_VERSION


def _write_v1_container(path: Path, entries: dict[str, bytes]) -> None:
    """Rewrite a saved v2 container as a v1 container with embedded patterns."""

    manifest = json.loads(entries["manifest.json"])
    assert manifest["container_version"] == CONTAINER_VERSION
    pattern_paths: set[str] = set()
    for run in manifest["runs"]:
        run_id = run["id"]
        run_path = f"runs/{run_id}.json"
        run_document = json.loads(entries[run_path])
        for pattern in run.get("patterns", []):
            pattern_document = json.loads(entries[pattern["path"]])
            frequency = next(
                value
                for value in run_document["run"]["result"]["frequencies"]
                if value["frequency_hz"] == pattern_document["frequency_hz"]
            )
            frequency["far_field"] = pattern_document["points"]
            pattern_paths.add(pattern["path"])
        if run.get("patterns"):
            pattern_paths.add(f"runs/{run_id}/patterns/index.json")
        run["patterns"] = []
        run_document["schema_version"] = 77
        run_document["pattern_count"] = 0
        entries[run_path] = json.dumps(
            run_document,
            ensure_ascii=False,
            separators=(",", ":"),
        ).encode("utf-8")
    manifest["container_version"] = 1
    manifest["schema_version"] = 77
    manifest["entries"] = [
        entry for entry in manifest["entries"] if entry["path"] not in pattern_paths
    ]
    for pattern_path in pattern_paths:
        entries.pop(pattern_path)
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)


def test_saved_container_stores_far_field_patterns_separately(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "patterns.antennadesk"

    repository.save(project, path)

    entries = _read_entries(path)
    manifest = json.loads(entries["manifest.json"])
    run_index = next(value for value in manifest["runs"] if value["id"] == str(run.id))
    run_document = json.loads(entries[f"runs/{run.id}.json"])
    assert run_document["pattern_count"] == 1
    assert all(
        not frequency.get("far_field") for frequency in run_document["run"]["result"]["frequencies"]
    )
    assert len(run_index["patterns"]) == 1
    pattern = run_index["patterns"][0]
    assert pattern["path"] == f"runs/{run.id}/patterns/0000.json"
    assert pattern["frequency_hz"] == pytest.approx(6_900_000.0)
    index = json.loads(entries[f"runs/{run.id}/patterns/index.json"])
    assert index["entries"][0]["path"] == pattern["path"]
    assert index["entries"][0]["point_count"] == 1

    assert repository.load(path) == project


def test_saved_container_renumbers_sparse_patterns_contiguously(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    pattern_indices = (0, 25, 50, 74, 99)
    project = _project_with_sparse_patterns(sample_project, pattern_indices=pattern_indices)
    run = project.simulation_runs[0]
    path = tmp_path / "sparse-patterns.antennadesk"

    repository.save(project, path)

    entries = _read_entries(path)
    manifest = json.loads(entries["manifest.json"])
    run_index = next(value for value in manifest["runs"] if value["id"] == str(run.id))
    index = json.loads(entries[f"runs/{run.id}/patterns/index.json"])
    expected_frequencies = [run.result.frequencies[index].frequency_hz for index in pattern_indices]

    assert [entry["ordinal"] for entry in index["entries"]] == [0, 1, 2, 3, 4]
    assert [entry["path"] for entry in index["entries"]] == [
        f"runs/{run.id}/patterns/{ordinal:04d}.json" for ordinal in range(5)
    ]
    assert [entry["frequency_hz"] for entry in index["entries"]] == expected_frequencies
    assert [entry["point_count"] for entry in index["entries"]] == [1, 1, 1, 1, 1]
    assert [entry["ordinal"] for entry in run_index["patterns"]] == [0, 1, 2, 3, 4]
    assert [entry["path"] for entry in run_index["patterns"]] == [
        f"runs/{run.id}/patterns/{ordinal:04d}.json" for ordinal in range(5)
    ]
    assert [entry["frequency_hz"] for entry in run_index["patterns"]] == expected_frequencies
    for entry in index["entries"]:
        document = json.loads(entries[entry["path"]])
        assert document["frequency_hz"] == entry["frequency_hz"]
        assert len(document["points"]) == entry["point_count"] == 1
    run_document = json.loads(entries[f"runs/{run.id}.json"])
    assert run_document["pattern_count"] == 5
    assert all(
        not frequency.get("far_field") for frequency in run_document["run"]["result"]["frequencies"]
    )
    assert repository.load(path) == project


def test_saved_container_writes_a_single_nonzero_frequency_pattern_at_ordinal_zero(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    pattern_index = 50
    project = _project_with_sparse_patterns(sample_project, pattern_indices=(pattern_index,))
    run = project.simulation_runs[0]
    path = tmp_path / "single-sparse-pattern.antennadesk"

    repository.save(project, path)

    entries = _read_entries(path)
    index = json.loads(entries[f"runs/{run.id}/patterns/index.json"])
    assert len(index["entries"]) == 1
    assert index["entries"][0]["ordinal"] == 0
    assert index["entries"][0]["path"] == f"runs/{run.id}/patterns/0000.json"
    assert index["entries"][0]["frequency_hz"] == pytest.approx(
        run.result.frequencies[pattern_index].frequency_hz
    )
    loaded = repository.load(path)
    assert loaded == project
    loaded_frequency = loaded.simulation_runs[0].result.frequencies[pattern_index]
    assert loaded_frequency.far_field == run.result.frequencies[pattern_index].far_field


def test_saved_container_keeps_contiguous_pattern_ordinals_unchanged(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_sparse_patterns(
        sample_project,
        frequency_count=3,
        pattern_indices=(0, 1, 2),
    )
    run = project.simulation_runs[0]
    path = tmp_path / "contiguous-patterns.antennadesk"

    repository.save(project, path)

    entries = _read_entries(path)
    index = json.loads(entries[f"runs/{run.id}/patterns/index.json"])
    assert [entry["ordinal"] for entry in index["entries"]] == [0, 1, 2]
    assert [entry["path"] for entry in index["entries"]] == [
        f"runs/{run.id}/patterns/{ordinal:04d}.json" for ordinal in range(3)
    ]
    assert repository.load(path) == project


def test_saved_container_sorts_shuffled_pattern_frequencies_by_frequency(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_sparse_patterns(
        sample_project,
        frequency_count=3,
        pattern_indices=(0, 2),
    )
    run = project.simulation_runs[0]
    shuffled_result = replace(
        run.result,
        frequencies=tuple(reversed(run.result.frequencies)),
    )
    project = replace(
        project,
        simulation_runs=(
            replace(
                project.simulation_runs[0],
                result=shuffled_result,
            ),
        ),
    )
    path = tmp_path / "shuffled-patterns.antennadesk"

    repository.save(project, path)

    entries = _read_entries(path)
    index = json.loads(entries[f"runs/{run.id}/patterns/index.json"])
    assert [entry["frequency_hz"] for entry in index["entries"]] == [
        shuffled_result.frequencies[2].frequency_hz,
        shuffled_result.frequencies[0].frequency_hz,
    ]
    assert repository.load(path) == project


def test_saved_container_omits_pattern_entries_when_the_run_has_none(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    base = _rich_result()
    result = replace(
        base,
        frequencies=tuple(replace(value, far_field=()) for value in base.frequencies),
    )
    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=sample_project,
            design_id=sample_project.designs[0].id,
            result=result,
            created_at=sample_project.updated_at,
        )
    )
    run = project.simulation_runs[0]
    path = tmp_path / "no-pattern.antennadesk"

    repository.save(project, path)

    entries = _read_entries(path)
    assert not any(name.startswith(f"runs/{run.id}/patterns/") for name in entries)
    manifest = json.loads(entries["manifest.json"])
    run_index = next(value for value in manifest["runs"] if value["id"] == str(run.id))
    assert run_index["patterns"] == []
    assert repository.load(path) == project


def test_v1_container_with_embedded_patterns_still_loads_and_resaves_as_v2(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    source = tmp_path / "v2-source.antennadesk"
    repository.save(project, source)
    v1_path = tmp_path / "v1.antennadesk"
    _write_v1_container(v1_path, _read_entries(source))

    v1_manifest = _manifest(v1_path)
    assert v1_manifest["container_version"] == 1
    assert v1_manifest["schema_version"] == 77
    assert repository.load(v1_path) == project

    session = repository.open_session(v1_path)
    prepared = repository.prepare_session_payload(session, session.project)
    resaved = tmp_path / "v1-resaved.antennadesk"
    try:
        repository.write_payload(resaved, prepared)
    finally:
        prepared.close()

    manifest = _manifest(resaved)
    assert manifest["container_version"] == CONTAINER_VERSION
    assert manifest["schema_version"] == SCHEMA_VERSION
    run = project.simulation_runs[0]
    run_document = json.loads(_read_entries(resaved)[f"runs/{run.id}.json"])
    assert run_document["pattern_count"] == 1
    assert all(
        not frequency.get("far_field") for frequency in run_document["run"]["result"]["frequencies"]
    )
    assert repository.load(resaved) == project


def test_v2_pattern_hash_mismatch_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "corrupt-pattern.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    pattern_path = f"runs/{run.id}/patterns/0000.json"
    manifest = json.loads(entries["manifest.json"])
    pattern_entry = next(entry for entry in manifest["entries"] if entry["path"] == pattern_path)
    pattern_entry["sha256"] = "0" * 64
    run_index = next(value for value in manifest["runs"] if value["id"] == str(run.id))
    run_index["patterns"][0]["sha256"] = "0" * 64
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    _write_entries(path, entries)

    with pytest.raises(ProjectFormatError, match="SHA-256 mismatch"):
        repository.load(path)


def test_v2_pattern_index_frequency_mismatch_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "bad-index.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    index_path = f"runs/{run.id}/patterns/index.json"
    index = json.loads(entries[index_path])
    index["entries"][0]["frequency_hz"] = 7_000_000.0
    entries[index_path] = json.dumps(index, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)

    with pytest.raises(ProjectFormatError, match="frequency does not match"):
        repository.load(path)


def test_v2_run_with_embedded_far_field_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "embedded-pattern.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    run_path = f"runs/{run.id}.json"
    run_document = json.loads(entries[run_path])
    run_document["run"]["result"]["frequencies"][0]["far_field"] = [
        {
            "theta_deg": 0.0,
            "phi_deg": 0.0,
            "gain_vertical_db": 2.0,
            "gain_horizontal_db": None,
            "gain_total_db": 2.0,
            "axial_ratio": 0.0,
            "tilt_deg": 0.0,
            "polarization": "LINEAR",
            "e_theta_magnitude_v_per_m": 0.5,
            "e_theta_phase_deg": 0.0,
            "e_phi_magnitude_v_per_m": 0.0,
            "e_phi_phase_deg": 0.0,
        }
    ]
    entries[run_path] = json.dumps(run_document, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)

    with pytest.raises(ProjectFormatError, match="embeds far-field patterns"):
        repository.load(path)


def test_v2_run_that_declares_patterns_without_entries_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "missing-patterns.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    pattern_prefix = f"runs/{run.id}/patterns/"
    for name in [value for value in entries if value.startswith(pattern_prefix)]:
        entries.pop(name)
    manifest = json.loads(entries["manifest.json"])
    manifest["entries"] = [
        entry for entry in manifest["entries"] if not entry["path"].startswith(pattern_prefix)
    ]
    run_index = next(value for value in manifest["runs"] if value["id"] == str(run.id))
    run_index["patterns"] = []
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)

    with pytest.raises(ProjectFormatError, match="declares patterns"):
        repository.load(path)


def test_v2_run_with_pattern_entries_but_no_index_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "no-index.antennadesk"
    repository.save(project, path)
    manifest = _manifest(path)
    run_index = next(value for value in manifest["runs"] if value["id"] == str(run.id))
    run_index["patterns"] = []
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="pattern entries but no pattern index"):
        repository.load(path)


def test_v2_run_without_pattern_index_entry_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "missing-index.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    index_path = f"runs/{run.id}/patterns/index.json"
    entries.pop(index_path)
    manifest = json.loads(entries["manifest.json"])
    manifest["entries"] = [entry for entry in manifest["entries"] if entry["path"] != index_path]
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)

    with pytest.raises(ProjectFormatError, match="missing its pattern index"):
        repository.load(path)


def test_v2_pattern_entry_without_manifest_index_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "extra-pattern.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    pattern_path = f"runs/{run.id}/patterns/0000.json"
    extra_path = f"runs/{run.id}/patterns/0001.json"
    entries[extra_path] = entries[pattern_path]
    manifest = json.loads(entries["manifest.json"])
    manifest["entries"].append(
        {
            "path": extra_path,
            "kind": "pattern",
            "uncompressed_bytes": 0,
            "compressed_bytes": 0,
            "crc32": 0,
            "sha256": "0" * 64,
        }
    )
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)

    with pytest.raises(ProjectFormatError, match="does not match the entries"):
        repository.load(path)


def test_v2_pattern_manifest_entry_kind_is_validated(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "wrong-kind.antennadesk"
    repository.save(project, path)
    manifest = _manifest(path)
    pattern_path = f"runs/{run.id}/patterns/0000.json"
    entry = next(value for value in manifest["entries"] if value["path"] == pattern_path)
    entry["kind"] = "run"
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="does not reference a pattern entry"):
        repository.load(path)


def test_v2_pattern_entry_for_unknown_run_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    path = tmp_path / "orphan-pattern.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    orphan_path = "runs/00000000-0000-0000-0000-000000000099/patterns/0000.json"
    entries[orphan_path] = b"{}"
    manifest = json.loads(entries["manifest.json"])
    manifest["entries"].append(
        {
            "path": orphan_path,
            "kind": "pattern",
            "uncompressed_bytes": 0,
            "compressed_bytes": 0,
            "crc32": 0,
            "sha256": "0" * 64,
        }
    )
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)

    with pytest.raises(ProjectFormatError, match="unknown run"):
        repository.load(path)


def test_v2_pattern_index_path_must_match_its_ordinal(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "wrong-ordinal.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    index_path = f"runs/{run.id}/patterns/index.json"
    index = json.loads(entries[index_path])
    index["entries"][0]["path"] = f"runs/{run.id}/patterns/0001.json"
    entries[index_path] = json.dumps(index, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)
    _sync_pattern_manifest(path)

    with pytest.raises(ProjectFormatError, match="does not match its ordinal"):
        repository.load(path)


def test_v2_pattern_point_count_must_match_its_index(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "wrong-point-count.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    index_path = f"runs/{run.id}/patterns/index.json"
    index = json.loads(entries[index_path])
    index["entries"][0]["point_count"] = 2
    entries[index_path] = json.dumps(index, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)
    _sync_pattern_manifest(path)

    with pytest.raises(ProjectFormatError, match="point count does not match"):
        repository.load(path)


def test_v2_pattern_frequency_must_exist_in_the_run(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "missing-frequency.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    index_path = f"runs/{run.id}/patterns/index.json"
    pattern_path = f"runs/{run.id}/patterns/0000.json"
    index = json.loads(entries[index_path])
    index["entries"][0]["frequency_hz"] = 7_000_000.0
    pattern = json.loads(entries[pattern_path])
    pattern["frequency_hz"] = 7_000_000.0
    entries[index_path] = json.dumps(index, separators=(",", ":")).encode("utf-8")
    entries[pattern_path] = json.dumps(pattern, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)
    _sync_pattern_manifest(path)

    with pytest.raises(ProjectFormatError, match="not in the run"):
        repository.load(path)


def test_v2_manifest_pattern_frequency_must_exist_in_the_run(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "manifest-frequency.antennadesk"
    repository.save(project, path)
    manifest = _manifest(path)
    run_index = next(value for value in manifest["runs"] if value["id"] == str(run.id))
    run_index["patterns"][0]["frequency_hz"] = 7_000_000.0
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="not in run"):
        repository.load(path)


def test_v2_manifest_pattern_count_must_match_the_loaded_points(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "manifest-count.antennadesk"
    repository.save(project, path)
    manifest = _manifest(path)
    run_index = next(value for value in manifest["runs"] if value["id"] == str(run.id))
    run_index["patterns"][0]["point_count"] = 2
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="does not match the manifest"):
        repository.load(path)


def test_v2_empty_pattern_entry_is_rejected(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "empty-pattern.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    index_path = f"runs/{run.id}/patterns/index.json"
    pattern_path = f"runs/{run.id}/patterns/0000.json"
    index = json.loads(entries[index_path])
    index["entries"][0]["point_count"] = 0
    pattern = json.loads(entries[pattern_path])
    pattern["points"] = []
    entries[index_path] = json.dumps(index, separators=(",", ":")).encode("utf-8")
    entries[pattern_path] = json.dumps(pattern, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)
    _sync_pattern_manifest(path)

    with pytest.raises(ProjectFormatError, match="pattern entry is empty"):
        repository.load(path)


def test_v2_pattern_path_must_match_the_manifest_ordinal(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "manifest-ordinal.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    old_path = f"runs/{run.id}/patterns/0000.json"
    new_path = f"runs/{run.id}/patterns/0001.json"
    entries[new_path] = entries.pop(old_path)
    manifest = json.loads(entries["manifest.json"])
    for entry in manifest["entries"]:
        if entry["path"] == old_path:
            entry["path"] = new_path
    run_index = next(value for value in manifest["runs"] if value["id"] == str(run.id))
    run_index["patterns"][0]["path"] = new_path
    entries["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)
    _sync_pattern_manifest(path)

    with pytest.raises(ProjectFormatError, match="does not match its ordinal"):
        repository.load(path)


def test_v2_manifest_pattern_hash_must_match_the_entry(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "manifest-hash.antennadesk"
    repository.save(project, path)
    manifest = _manifest(path)
    run_index = next(value for value in manifest["runs"] if value["id"] == str(run.id))
    run_index["patterns"][0]["sha256"] = "0" * 64
    _write_manifest(path, manifest)

    with pytest.raises(ProjectFormatError, match="metadata does not match the entry"):
        repository.load(path)


def test_v2_pattern_index_count_must_match_the_run_document(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "index-count.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    index_path = f"runs/{run.id}/patterns/index.json"
    index = json.loads(entries[index_path])
    index["entries"] = []
    entries[index_path] = json.dumps(index, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)
    _sync_pattern_manifest(path)

    with pytest.raises(ProjectFormatError, match="pattern count does not match"):
        repository.load(path)


def test_v2_pattern_index_entry_must_exist(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    project = _project_with_runs(sample_project, count=1)
    run = project.simulation_runs[0]
    path = tmp_path / "index-missing-entry.antennadesk"
    repository.save(project, path)
    entries = _read_entries(path)
    index_path = f"runs/{run.id}/patterns/index.json"
    index = json.loads(entries[index_path])
    index["entries"].append(
        {
            "ordinal": 1,
            "path": f"runs/{run.id}/patterns/0001.json",
            "frequency_hz": 6_900_000.0,
            "point_count": 1,
        }
    )
    entries[index_path] = json.dumps(index, separators=(",", ":")).encode("utf-8")
    run_path = f"runs/{run.id}.json"
    run_document = json.loads(entries[run_path])
    run_document["pattern_count"] = 2
    entries[run_path] = json.dumps(run_document, separators=(",", ":")).encode("utf-8")
    _write_container(path, entries)
    _sync_pattern_manifest(path)

    with pytest.raises(ProjectFormatError, match="pattern entry is missing"):
        repository.load(path)


def test_round_trip_preserves_run_site_ground(
    repository: ProjectContainerRepository,
    sample_project: Project,
    tmp_path: Path,
) -> None:
    from antennadesk.application.use_cases.record_simulation_run import (
        RecordSimulationRun,
        RecordSimulationRunCommand,
    )

    site = SiteGroundProfile(
        second_medium_relative_permittivity=81.0,
        second_medium_conductivity_s_per_m=5.0,
        edge_distance_m=25.0,
        edge_shape=EdgeShape.LINEAR,
    )
    base = _rich_result()
    result = replace(base, spec=replace(base.spec, site_ground=site))
    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=sample_project,
            design_id=sample_project.designs[0].id,
            result=result,
            created_at=sample_project.updated_at,
        )
    )
    path = tmp_path / "run-site.antennadesk"

    repository.save(project, path)
    loaded = repository.load(path)

    assert loaded.simulation_runs[0].result.spec.site_ground == site
