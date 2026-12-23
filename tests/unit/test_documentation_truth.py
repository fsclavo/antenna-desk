# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Documentation truth checks for claims that have changed in shipped behavior."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

from antennadesk import __version__
from antennadesk.domain.design.evidence import EVIDENCE
from antennadesk.persistence.constants import CONTAINER_VERSION, SCHEMA_VERSION

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
DOCS = ROOT / "docs"


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _markdown_files() -> list[Path]:
    return sorted(
        [
            *DOCS.rglob("*.md"),
            ROOT / "README.md",
            ROOT / "CHANGELOG.md",
            ROOT / "AGENTS.md",
        ]
    )


CURRENT_STATE_PATTERN = re.compile(
    r"<!-- current-state:start -->(.*?)<!-- current-state:end -->",
    re.S,
)


def _without_fenced_code(text: str) -> str:
    return re.sub(r"(?ms)^```.*?^```\s*$", "", text)


def _current_state_block() -> str:
    text = _read(DOCS / "STATUS.md")
    matches = CURRENT_STATE_PATTERN.findall(text)
    assert len(matches) == 1, "docs/STATUS.md must have exactly one current-state block"
    return matches[0]


def test_local_markdown_links_resolve() -> None:
    broken: list[str] = []
    for path in _markdown_files():
        text = _without_fenced_code(_read(path))
        for raw_target in re.findall(r"\]\(([^)]+)\)", text):
            target = raw_target.strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            file_target = target.split("#", 1)[0].strip()
            if not file_target:
                continue
            if file_target.startswith("<") and file_target.endswith(">"):
                file_target = file_target[1:-1]
            if not (path.parent / file_target).resolve().exists():
                broken.append(f"{path.relative_to(ROOT)} -> {raw_target}")

    assert not broken, "Broken local Markdown links:\n" + "\n".join(broken)


def test_changelog_sections_do_not_repeat_entries() -> None:
    text = _read(ROOT / "CHANGELOG.md")
    parts = re.split(r"(?m)^## ", text)

    for part in parts[1:]:
        release = part.splitlines()[0]
        for subsection in re.split(r"(?m)^### ", part)[1:]:
            subheader = subsection.splitlines()[0]
            entries = re.findall(
                r"(?ms)^- \*\*(.+?)\*\*(.*?)(?=^- \*\*|^### |^## |\Z)",
                subsection,
            )
            keys = [(title, " ".join(body.split())) for title, body in entries]
            duplicated = sorted({key[0] for key in keys if keys.count(key) > 1})
            assert not duplicated, f"{release} / {subheader} repeats entries: {duplicated}"


def test_readme_status_and_gain_claims_match_the_shipped_application() -> None:
    text = _read(README)

    normalized = " ".join(text.lower().split())

    assert "pre-alpha" not in text
    assert "Realized gain and directivity are not" not in text
    assert "pattern charts can display power gain, directivity, or realized gain" in normalized
    assert "EVIDENCE_AUDIT.md" in text
    assert "docs/ADR" in text


def test_solver_adapter_does_not_claim_results_and_progress_are_missing() -> None:
    text = _read(DOCS / "SOLVER_ADAPTER.md")

    assert "Results are not persisted in the project file yet." not in text
    assert "No progress reporting, because nec2c does not provide real progress" not in text
    assert "schema 30 and later" in text


def test_user_guide_limitations_match_shipped_optimizer_and_feed_line() -> None:
    text = _read(DOCS / "USER_GUIDE.md")

    assert "There are no boom-length or turning-radius constraints." not in text
    assert "does not add line loss to the pattern gain or" not in text
    assert "maximum turning-radius" in text
    assert "its loss is included in the transmitter-side" in text
    assert "EVIDENCE_AUDIT.md" in text
    assert "[ADR](ADR/)" in text


def test_persistence_documentation_describes_the_current_container() -> None:
    documents = {
        "README.md": _read(README),
        "docs/ARCHITECTURE.md": _read(DOCS / "ARCHITECTURE.md"),
        "docs/MULTIBAND_PERFORMANCE.md": _read(DOCS / "MULTIBAND_PERFORMANCE.md"),
    }

    for name, text in documents.items():
        normalized = " ".join(text.lower().split())
        assert "lossless gzip compression" not in normalized, name
        assert "gzip-compressed json" not in normalized, name
        assert "jsonprojectrepository" not in normalized, name


def test_schema_documents_name_the_current_version() -> None:
    architecture = _read(DOCS / "ARCHITECTURE.md")
    domain = _read(DOCS / "DOMAIN_MODEL.md")
    readme = _read(README)
    status = _read(DOCS / "STATUS.md")
    backlog = _read(DOCS / "AUTONOMOUS_BACKLOG.md")
    project_bundle = _read(DOCS / "PROJECT_BUNDLE.md")

    assert f"Schema version {SCHEMA_VERSION} is" in architecture
    assert f"Current version: `{SCHEMA_VERSION}`" in domain
    assert f"writes version {SCHEMA_VERSION}" in domain
    normalized_domain = " ".join(domain.split())
    assert (
        f"container version {CONTAINER_VERSION}, schema version {SCHEMA_VERSION}"
        in normalized_domain
    )
    assert "container version 1, schema version 63" not in normalized_domain
    assert f"current development schema is `{SCHEMA_VERSION}`" in readme
    assert f"**Development schema:** `{SCHEMA_VERSION}`" in status
    assert f"Schema: **{SCHEMA_VERSION}**" in backlog
    assert f"normal schema {SCHEMA_VERSION}" in project_bundle


def test_schema_migration_range_docs_match_the_current_reader() -> None:
    from antennadesk.persistence.container import ProjectContainerRepository

    migrated: list[int] = []
    for version in range(1, SCHEMA_VERSION):
        payload = json.dumps({"schema_version": version}).encode("utf-8")
        data = json.loads(ProjectContainerRepository._migrate_payload(payload))
        if data["schema_version"] == SCHEMA_VERSION:
            migrated.append(version)
    assert migrated == list(range(migrated[0], SCHEMA_VERSION))
    first = migrated[0]
    last_migrated = SCHEMA_VERSION - 1
    domain = " ".join(_read(DOCS / "DOMAIN_MODEL.md").split())
    architecture = " ".join(_read(DOCS / "ARCHITECTURE.md").split())

    assert (
        f"Container versions 1 and {CONTAINER_VERSION} are accepted, with schema versions "
        f"{first} through {last_migrated} migrated to {SCHEMA_VERSION} on open."
    ) in domain
    assert (
        f"Only the current schema and the listed {first}→{SCHEMA_VERSION} migration path "
        "are accepted."
    ) in domain
    assert (
        f"currently container version {CONTAINER_VERSION} / schema {SCHEMA_VERSION}."
    ) in architecture
    assert (
        f"schemas {first} through {last_migrated} migrate to {SCHEMA_VERSION} in place on open."
    ) in architecture


def test_current_state_block_matches_the_code_constants() -> None:
    block = _current_state_block()

    release = re.search(r"Latest published release:\*\* `([^`]+)`", block)
    prepared = re.search(r"\*\*`?([0-9]+\.[0-9]+\.[0-9]+)`? prepared\*\*", block)
    schema = re.search(r"Development schema:\*\* `(\d+)`", block)
    container = re.search(r"Container version:\*\* `(\d+)`", block)

    assert release is not None, "current-state block is missing the release"
    expected_release = prepared.group(1) if prepared is not None else release.group(1)
    assert expected_release == __version__
    assert schema is not None, "current-state block is missing the schema"
    assert int(schema.group(1)) == SCHEMA_VERSION
    assert container is not None, "current-state block is missing the container"
    assert int(container.group(1)) == CONTAINER_VERSION
    assert "Current test baseline:" in block
    assert "Current track:" in block
    assert "Last QA:" in block


def test_current_state_block_stays_concise() -> None:
    block = _current_state_block()
    lines = [line for line in block.splitlines() if line.strip()]

    assert 6 <= len(lines) <= 8
    assert max(len(line) for line in lines) <= 700
    assert (DOCS / "archive" / "STATUS_HISTORY_2026-12-22.md").is_file()
    assert "archive/STATUS_HISTORY_2026-12-22.md" in _read(DOCS / "STATUS.md")


def test_architecture_current_format_has_no_stale_version_claims() -> None:
    architecture = _read(DOCS / "ARCHITECTURE.md")

    assert "container version 1 and current schema version 77" not in architecture
    assert "schemas 59 through 77" not in architecture
    assert "the project has not shipped to users" not in architecture


def test_roadmap_header_matches_the_current_release() -> None:
    roadmap = _read(DOCS / "ROADMAP.md")
    normalized = " ".join(roadmap.split())

    assert f"after the {__version__} release" in roadmap
    assert "PF3 is closed" in roadmap
    assert "PF3 pattern-level lazy loading (planned 2026-12-09)" not in roadmap
    assert "architecture-quality track is closed" in normalized
    assert "architecture-quality track lands" not in normalized


def test_changelog_does_not_repeat_unreleased_entries_in_release_sections() -> None:
    text = _read(ROOT / "CHANGELOG.md")
    parts = re.split(r"(?m)^## ", text)
    sections = {part.splitlines()[0]: part for part in parts[1:]}
    unreleased = next(
        body for header, body in sections.items() if header.startswith("[Unreleased]")
    )
    titles = set(re.findall(r"(?m)^- \*\*(.+?)\*\*", unreleased))

    for header, body in sections.items():
        if header.startswith("[Unreleased]"):
            continue
        repeated = titles & set(re.findall(r"(?m)^- \*\*(.+?)\*\*", body))
        assert not repeated, f"{header} repeats Unreleased entries: {sorted(repeated)}"


def test_docs_index_lists_every_current_document() -> None:
    index = _read(DOCS / "README.md")
    linked = {
        (DOCS / target.split("#", 1)[0]).resolve()
        for target in re.findall(r"\]\(([^)]+\.md)(?:#[^)]*)?\)", index)
        if not target.startswith(("http://", "https://"))
    }

    for path in DOCS.rglob("*.md"):
        if path.parent == DOCS and path.name == "README.md":
            continue
        if "archive" in path.parts:
            continue
        assert path.resolve() in linked, f"{path.relative_to(ROOT)} is not indexed"


def test_docs_index_lists_every_adr_without_dead_entries() -> None:
    index = _read(DOCS / "README.md")
    linked = {
        (DOCS / target).resolve()
        for target in re.findall(r"\]\((ADR/[^)#]+\.md)(?:#[^)]*)?\)", index)
    }
    current = {path.resolve() for path in (DOCS / "ADR").glob("*.md")}

    assert not current - linked, f"unindexed ADRs: {sorted(current - linked)}"
    assert not linked - current, f"dead ADR index entries: {sorted(linked - current)}"


def test_readme_status_matches_published_state_and_version() -> None:
    block = _current_state_block()
    readme = _read(README)
    prepared = f"**`{__version__}` prepared**" in block

    if prepared:
        assert f"`{__version__}` is prepared" in readme
        assert f"Latest published release: `{__version__}`" not in readme
    else:
        assert f"Latest published release: `{__version__}`" in readme
        assert f"`{__version__}` is prepared" not in readme


def test_evidence_audit_summary_matches_registry() -> None:
    counts = Counter(entry.level.value for entry in EVIDENCE.values())
    text = _read(DOCS / "EVIDENCE_AUDIT.md")

    assert f"**A, reference-backed:** {counts['A']} templates." in text
    assert f"**B, published/heuristic:** {counts['B']} templates." in text
    assert f"**C, experimental:** {counts['C']} templates" in text
    assert "Planned post-freeze families" not in text
    assert "Planned post-freeze estimators" not in _read(DOCS / "ANTENNA_DESIGN_ESTIMATORS.md")
    assert "over 1,600 tests" not in _read(DOCS / "VALIDATION_PLAN.md")


def test_momwire_docs_record_completed_windows_verification() -> None:
    assert "Windows verification pending" not in _read(DOCS / "MW4_LIFECYCLE.md")
    assert "console visual check pending" not in _read(DOCS / "MOMWIRE_BUNDLE.md")
    assert "Windows console | **pending**" not in _read(DOCS / "MW7_EXPERIMENTAL_REVIEW.md")
    assert "visual console-hidden check remains pending" not in _read(DOCS / "MOMWIRE_ADAPTER.md")


def test_architecture_review_is_archived() -> None:
    assert not (DOCS / "ARCHITECTURE_REVIEW_2026-12-10.md").exists()
    assert (DOCS / "archive" / "reviews" / "ARCHITECTURE_REVIEW_2026-12-10.md").is_file()
    index = _read(DOCS / "README.md")
    assert "archive/reviews/ARCHITECTURE_REVIEW_2026-12-10.md" in index


def test_example_project_is_a_current_container() -> None:
    import zipfile

    path = ROOT / "examples" / "dipole_40m.antennadesk"
    with zipfile.ZipFile(path) as archive:
        manifest = json.loads(archive.read("manifest.json"))
        names = archive.namelist()

    assert manifest["container_version"] == CONTAINER_VERSION
    assert manifest["schema_version"] == SCHEMA_VERSION
    assert "project.json" in names
    domain_model = _read(DOCS / "DOMAIN_MODEL.md")
    assert "examples/dipole_40m.antennadesk" in domain_model
