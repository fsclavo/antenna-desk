#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build a duration and flaky-test ledger from pytest JUnit XML files.

Run ``pytest --junitxml=junit.xml`` once per desired baseline run, then pass
one or more XML files here. Passing multiple runs enables flaky detection:
tests with both passing and failure/error outcomes across runs are reported as
flaky candidates.
"""

from __future__ import annotations

import argparse
import contextlib
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from typing import Final

DEFAULT_TOP: Final = 20


@dataclass(frozen=True, slots=True)
class CaseResult:
    test_id: str
    time_s: float
    outcome: str


@dataclass(frozen=True, slots=True)
class SourceSummary:
    source: str
    cases: int
    passed: int
    failed: int
    errors: int
    skipped: int
    duration_s: float


@dataclass(frozen=True, slots=True)
class LedgerEntry:
    test_id: str
    runs: int
    passed: int
    failed: int
    errors: int
    skipped: int
    total_s: float
    max_s: float

    @property
    def mean_s(self) -> float:
        return self.total_s / self.runs if self.runs else 0.0

    @property
    def flaky(self) -> bool:
        return self.passed > 0 and (self.failed > 0 or self.errors > 0)


@dataclass(frozen=True, slots=True)
class LedgerReport:
    sources: tuple[SourceSummary, ...]
    slowest: tuple[LedgerEntry, ...]
    flaky: tuple[LedgerEntry, ...]


def _test_id(case: ET.Element) -> str:
    classname = case.attrib.get("classname", "").strip()
    name = case.attrib.get("name", "").strip()
    if classname and name:
        return f"{classname}::{name}"
    return name or classname or "<unknown>"


def _outcome(case: ET.Element) -> str:
    if case.find("error") is not None:
        return "error"
    if case.find("failure") is not None:
        return "failed"
    if case.find("skipped") is not None:
        return "skipped"
    return "passed"


def parse_junit(path: Path) -> tuple[SourceSummary, tuple[CaseResult, ...]]:
    """Parse one pytest JUnit XML file into a summary and case outcomes."""

    root = ET.parse(path).getroot()  # noqa: S314 - local pytest JUnit artifact
    cases: list[CaseResult] = []
    for element in root.iter("testcase"):
        raw_time = element.attrib.get("time", "0") or "0"
        try:
            elapsed = float(raw_time)
        except ValueError:
            elapsed = 0.0
        cases.append(
            CaseResult(
                test_id=_test_id(element),
                time_s=max(elapsed, 0.0),
                outcome=_outcome(element),
            )
        )

    suite_times: list[float] = []
    suite_elements = [root] if root.tag == "testsuite" else list(root.findall("testsuite"))
    for suite in suite_elements:
        raw = suite.attrib.get("time")
        if raw:
            with contextlib.suppress(ValueError):
                suite_times.append(float(raw))
    duration = sum(suite_times) if suite_times else sum(case.time_s for case in cases)
    summary = SourceSummary(
        source=path.name,
        cases=len(cases),
        passed=sum(case.outcome == "passed" for case in cases),
        failed=sum(case.outcome == "failed" for case in cases),
        errors=sum(case.outcome == "error" for case in cases),
        skipped=sum(case.outcome == "skipped" for case in cases),
        duration_s=duration,
    )
    return summary, tuple(cases)


def _aggregate(cases: list[tuple[str, CaseResult]]) -> tuple[LedgerEntry, ...]:
    grouped: dict[str, list[CaseResult]] = {}
    for _, case in cases:
        grouped.setdefault(case.test_id, []).append(case)
    entries: list[LedgerEntry] = []
    for test_id, results in grouped.items():
        entries.append(
            LedgerEntry(
                test_id=test_id,
                runs=len(results),
                passed=sum(result.outcome == "passed" for result in results),
                failed=sum(result.outcome == "failed" for result in results),
                errors=sum(result.outcome == "error" for result in results),
                skipped=sum(result.outcome == "skipped" for result in results),
                total_s=sum(result.time_s for result in results),
                max_s=max(result.time_s for result in results),
            )
        )
    return tuple(entries)


def build_report(paths: list[Path], *, top: int = DEFAULT_TOP) -> LedgerReport:
    """Aggregate JUnit files into summaries, slowest tests, and flaky tests."""

    summaries: list[SourceSummary] = []
    all_cases: list[tuple[str, CaseResult]] = []
    for path in paths:
        summary, cases = parse_junit(path)
        summaries.append(summary)
        all_cases.extend((path.name, case) for case in cases)
    entries = _aggregate(all_cases)
    slowest = tuple(
        sorted(
            entries,
            key=lambda entry: (entry.max_s, entry.total_s, entry.test_id),
            reverse=True,
        )[: max(top, 0)]
    )
    flaky = tuple(
        sorted(
            (entry for entry in entries if entry.flaky),
            key=lambda entry: entry.test_id,
        )
    )
    return LedgerReport(
        sources=tuple(summaries),
        slowest=slowest,
        flaky=flaky,
    )


def render_markdown(report: LedgerReport, *, top: int = DEFAULT_TOP) -> str:
    """Render a deterministic Markdown ledger."""

    lines = [
        "# Test duration and flaky ledger",
        "",
        "## Runs",
        "",
        "| Source | Cases | Passed | Failed | Errors | Skipped | Duration (s) |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for source in report.sources:
        lines.append(
            f"| {source.source} | {source.cases} | {source.passed} | "
            f"{source.failed} | {source.errors} | {source.skipped} | "
            f"{source.duration_s:.2f} |"
        )
    lines.extend(
        [
            "",
            f"## Slowest tests (top {max(top, 0)})",
            "",
            "| Test | Runs | Max (s) | Mean (s) | Passed | Failed | Errors | Skipped |",
            "|---|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for entry in report.slowest:
        lines.append(
            f"| `{entry.test_id}` | {entry.runs} | {entry.max_s:.2f} | "
            f"{entry.mean_s:.2f} | {entry.passed} | {entry.failed} | "
            f"{entry.errors} | {entry.skipped} |"
        )
    if not report.slowest:
        lines.append("| _No test cases found_ | 0 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |")
    lines.extend(["", "## Flaky candidates", ""])
    if report.flaky:
        lines.extend(
            [
                "| Test | Runs | Passed | Failed | Errors | Max (s) |",
                "|---|---:|---:|---:|---:|---:|",
            ]
        )
        for entry in report.flaky:
            lines.append(
                f"| `{entry.test_id}` | {entry.runs} | {entry.passed} | "
                f"{entry.failed} | {entry.errors} | {entry.max_s:.2f} |"
            )
    else:
        lines.append(
            "No flaky candidates: every test had a consistent outcome across the "
            "supplied runs (pass at least two runs to compare)."
        )
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("junit", nargs="+", type=Path, help="JUnit XML files to compare")
    parser.add_argument("--top", type=int, default=DEFAULT_TOP, help="slowest tests to show")
    parser.add_argument("--out", type=Path, help="write Markdown here instead of stdout")
    args = parser.parse_args(argv)
    report = build_report(args.junit, top=args.top)
    markdown = render_markdown(report, top=args.top)
    if args.out is None:
        sys.stdout.write(markdown)
    else:
        args.out.write_text(markdown, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
