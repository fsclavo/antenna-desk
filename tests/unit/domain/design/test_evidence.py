# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Consistency checks for the template evidence registry."""

from __future__ import annotations

import ast
from collections import Counter
from pathlib import Path

import pytest

from antennadesk.domain.design.evidence import (
    EVIDENCE,
    EvidenceLevel,
    ReferenceType,
    evidence_for,
    render_markdown_table,
)
from antennadesk.domain.design.evidence_claims import EVIDENCE_CLAIMS
from antennadesk.ui.dialogs.antenna_catalog_dialog import ENTRIES

START = "<!-- evidence-table:start -->"
END = "<!-- evidence-table:end -->"
DOCS = Path(__file__).resolve().parents[4] / "docs"
VALIDATION_PLAN = DOCS / "VALIDATION_PLAN.md"
EVIDENCE_AUDIT = DOCS / "EVIDENCE_AUDIT.md"


def test_every_catalog_template_has_an_evidence_entry() -> None:
    catalog = {entry.key for entry in ENTRIES}

    assert set(EVIDENCE) == catalog


def test_catalog_keys_are_unique() -> None:
    keys = [entry.key for entry in ENTRIES]

    assert len(keys) == len(set(keys))


def test_entries_are_complete_and_keyed_by_their_template() -> None:
    for key, entry in EVIDENCE.items():
        assert entry.template == key
        assert entry.source.strip()
        assert entry.tolerance.strip()
        assert entry.limitation.strip()


def test_reference_backed_entries_have_a_numeric_tolerance() -> None:
    for entry in EVIDENCE.values():
        if entry.level is not EvidenceLevel.REFERENCE:
            continue
        assert "Not applicable" not in entry.tolerance, entry.template


def test_reference_type_is_declared_for_every_entry() -> None:
    for entry in EVIDENCE.values():
        assert entry.reference_type in ReferenceType, entry.template


def test_every_ab_evidence_row_has_a_test_or_unverified_claim() -> None:
    ab_templates = {
        entry.template
        for entry in EVIDENCE.values()
        if entry.level in {EvidenceLevel.REFERENCE, EvidenceLevel.PUBLISHED}
    }

    assert set(EVIDENCE_CLAIMS) == ab_templates


def _referenced_test_exists(reference: str) -> bool:
    path_text, separator, function_name = reference.partition("::")
    assert separator, reference
    path = Path(__file__).resolve().parents[4] / path_text
    if not path.is_file():
        return False
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return any(
        isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == function_name
        for node in tree.body
    )


def test_every_claim_test_reference_exists() -> None:
    missing: list[tuple[str, str]] = []
    for template, claim in EVIDENCE_CLAIMS.items():
        for reference in claim.tests:
            if not _referenced_test_exists(reference):
                missing.append((template, reference))

    assert not missing, missing


def test_cobweb_claims_only_the_tested_tolerances() -> None:
    cobweb = EVIDENCE["cobweb"]

    assert "±2%" in cobweb.tolerance
    assert "±2 Ω" in cobweb.tolerance
    assert "bandwidth" not in cobweb.tolerance
    assert "dB" not in cobweb.tolerance
    assert cobweb.reference_type is ReferenceType.MEASUREMENT
    assert "gain comparison is not a product tolerance" in cobweb.limitation


def test_yagi_gamma_evidence_is_b_comparator_and_c_product_without_accuracy_claim() -> None:
    entry = EVIDENCE["yagi"]

    assert entry.level is EvidenceLevel.REFERENCE
    assert "NBS TN-688" in entry.source
    assert "Cebik 28 MHz" in entry.source
    assert "(B:" in entry.source
    assert "gamma comparator B" in entry.tolerance
    assert "geometry/optimizer C" in entry.tolerance
    assert "no A claim" in entry.tolerance
    assert "Gamma matches are not modeled" not in entry.limitation
    assert "published model, not a measurement" in entry.limitation
    assert "no measured gamma reference" in entry.limitation
    assert "no accuracy claim" in entry.limitation
    assert "NEC-4/corrected-MININEC method split" in entry.limitation
    assert "18-case sweep" in entry.limitation
    assert "equivalent L/Pi/T network remains the product path" in entry.limitation


def test_zs6bkw_swr_is_a_regression_claim_not_an_accuracy_claim() -> None:
    entry = EVIDENCE["zs6bkw"]

    assert entry.level is EvidenceLevel.PUBLISHED
    assert "regression" in entry.tolerance
    assert "not an accuracy" in entry.tolerance
    assert entry.reference_type is ReferenceType.PUBLISHED_MODEL


def test_validation_plan_table_matches_the_registry() -> None:
    text = VALIDATION_PLAN.read_text(encoding="utf-8")
    block = text.split(START)[1].split(END)[0].strip()

    assert block == render_markdown_table()


def test_evidence_claim_requires_a_test_or_an_unverified_reason() -> None:
    from antennadesk.domain.design.evidence_claims import EvidenceClaim

    with pytest.raises(ValueError, match="cannot be both verified and unverified"):
        EvidenceClaim(tests=("tests/example.py::test_example",), unverified="pending")
    with pytest.raises(ValueError, match="needs a test"):
        EvidenceClaim()
    with pytest.raises(ValueError, match="needs a test"):
        EvidenceClaim(unverified="   ")

    pending = EvidenceClaim(unverified="pending measurement")
    assert pending.tests == ()
    assert pending.unverified == "pending measurement"


def test_evidence_audit_lists_every_experimental_template() -> None:
    text = EVIDENCE_AUDIT.read_text(encoding="utf-8")

    for key, entry in EVIDENCE.items():
        if entry.level is EvidenceLevel.EXPERIMENTAL:
            assert f"| `{key}` |" in text


def test_evidence_audit_summary_counts_match_the_registry() -> None:
    counts = Counter(entry.level.value for entry in EVIDENCE.values())
    text = EVIDENCE_AUDIT.read_text(encoding="utf-8")

    assert f"**A, reference-backed:** {counts['A']} templates." in text
    assert f"**B, published/heuristic:** {counts['B']} templates." in text
    assert f"**C, experimental:** {counts['C']} templates" in text


def test_unknown_template_raises() -> None:
    with pytest.raises(KeyError):
        evidence_for("not-a-template")
