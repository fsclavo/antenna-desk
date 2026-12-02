# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Audit a completed run against its planned far-field pattern budget.

The pattern planner decides how many snapshots and points a run may carry. A
feed-network wrapper or a solver regression can silently produce more patterns
than planned, which multiplies the run and project size. This module compares
the actual result with the plan and the per-run project budget, and returns a
structured warning instead of letting the oversized run reach the save flow.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from ..domain.common.validation import Diagnostic, Severity
from ..domain.simulation.budget import (
    DEFAULT_MAX_PROJECT_BYTES,
    ESTIMATED_COMPRESSION_RATIO,
    estimate_project_bytes,
)
from ..domain.simulation.result import SimulationResult
from ..domain.simulation.spec import SimulationSpec
from .project_limits import MAX_ENTRY_BYTES

PATTERN_BUDGET_EXCEEDED_CODE = "solver.pattern_budget_exceeded"


@dataclass(frozen=True, slots=True)
class PatternRunAudit:
    """The planned and actual pattern output of one run."""

    planned_pattern_count: int
    actual_pattern_count: int
    actual_point_count: int
    estimated_project_bytes: int
    estimated_compressed_bytes: int
    raw_text_bytes: int
    entry_exceeded: bool
    exceeded: bool
    diagnostic: Diagnostic | None = None


def planned_pattern_count(spec: SimulationSpec) -> int:
    """Return how many pattern frequencies the specification allows."""

    if not spec.far_field.enabled:
        return 0
    if spec.pattern_frequencies_hz:
        return len(spec.pattern_frequencies_hz)
    return spec.frequency_plan.count


def audit_pattern_output(result: SimulationResult) -> PatternRunAudit:
    """Compare a completed result with its planned snapshots and run budget."""

    planned = planned_pattern_count(result.spec)
    pattern_frequencies = tuple(point for point in result.frequencies if point.far_field)
    actual_patterns = len(pattern_frequencies)
    actual_points = sum(len(point.far_field) for point in pattern_frequencies)
    # NEC input/output is ASCII, so the character count is the byte count; this
    # avoids allocating a second copy of a potentially multi-gigabyte raw text.
    raw_text_bytes = len(result.raw_input) + len(result.raw_output)
    if not result.frequencies:
        return PatternRunAudit(
            planned_pattern_count=planned,
            actual_pattern_count=0,
            actual_point_count=0,
            estimated_project_bytes=0,
            estimated_compressed_bytes=0,
            raw_text_bytes=raw_text_bytes,
            entry_exceeded=False,
            exceeded=False,
        )
    estimated_json_bytes = estimate_project_bytes(
        frequency_count=len(result.frequencies),
        far_field_points_per_frequency=max(
            (len(point.far_field) for point in pattern_frequencies),
            default=0,
        ),
        segment_count=max(len(point.currents) for point in result.frequencies),
        pattern_frequency_count=actual_patterns,
    )
    estimated_compressed_bytes = max(
        1,
        math.ceil(estimated_json_bytes / ESTIMATED_COMPRESSION_RATIO),
    )
    count_exceeded = actual_patterns > planned
    budget_exceeded = estimated_compressed_bytes > DEFAULT_MAX_PROJECT_BYTES
    entry_exceeded = estimated_json_bytes > MAX_ENTRY_BYTES
    exceeded = count_exceeded or budget_exceeded or entry_exceeded
    diagnostic = None
    if exceeded:
        reasons: list[str] = []
        if count_exceeded:
            reasons.append(
                f"{actual_patterns} pattern frequencies against a {planned}-snapshot plan"
            )
        if budget_exceeded:
            reasons.append(
                f"{estimated_compressed_bytes / (1024 * 1024):.1f} MiB estimated against "
                f"the {DEFAULT_MAX_PROJECT_BYTES / (1024 * 1024):.0f} MiB run budget"
            )
        if entry_exceeded:
            reasons.append(
                f"{estimated_json_bytes / (1024 * 1024):.1f} MiB estimated run entry against "
                f"the {MAX_ENTRY_BYTES / (1024 * 1024):.0f} MiB entry limit"
            )
        diagnostic = Diagnostic(
            code=PATTERN_BUDGET_EXCEEDED_CODE,
            severity=Severity.WARNING,
            message=(
                f"the run produced {actual_points} far-field points "
                f"({raw_text_bytes / (1024 * 1024):.1f} MiB raw solver text): "
                + "; ".join(reasons)
                + ". Reduce sweep points, use a coarser pattern step, or disable "
                "the far-field pattern before saving."
            ),
            field="far_field",
        )
    return PatternRunAudit(
        planned_pattern_count=planned,
        actual_pattern_count=actual_patterns,
        actual_point_count=actual_points,
        estimated_project_bytes=estimated_json_bytes,
        estimated_compressed_bytes=estimated_compressed_bytes,
        raw_text_bytes=raw_text_bytes,
        entry_exceeded=entry_exceeded,
        exceeded=exceeded,
        diagnostic=diagnostic,
    )
