#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Validate and summarize a ``mutmut results --all`` artifact.

The weekly mutation job must prove that it actually scored mutants: an empty,
truncated, or ``not checked`` artifact is a failure, not a green report.
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Final

DEFAULT_RESULTS_FILE: Final = Path("mutation-results.txt")
STATUSES: Final = (
    "killed",
    "survived",
    "no tests",
    "timeout",
    "suspicious",
    "skipped",
    "caught by type check",
    "check was interrupted by user",
    "segfault",
    "not checked",
)
_RESULT_LINE = re.compile(
    r"^\s*(?P<name>.+?):\s*(?P<status>"
    + "|".join(re.escape(status) for status in STATUSES)
    + r")\s*$"
)


@dataclass(frozen=True, slots=True)
class MutationResults:
    counts: dict[str, int]

    @property
    def total(self) -> int:
        return sum(self.counts.values())

    @property
    def killed(self) -> int:
        return self.counts.get("killed", 0)

    @property
    def survived(self) -> int:
        return self.counts.get("survived", 0)

    @property
    def not_checked(self) -> int:
        return self.counts.get("not checked", 0)


def parse_results(text: str) -> tuple[MutationResults, int]:
    """Parse result lines and return the counts plus matched line count."""

    counts: Counter[str] = Counter()
    matched = 0
    for line in text.splitlines():
        match = _RESULT_LINE.match(line)
        if match is None:
            continue
        counts[match.group("status")] += 1
        matched += 1
    return MutationResults(
        {status: counts[status] for status in STATUSES if counts[status]}
    ), matched


def validate_results(results: MutationResults) -> tuple[str, ...]:
    """Return validation errors for an artifact; an empty tuple means valid."""

    errors: list[str] = []
    if results.total == 0:
        errors.append("artifact contains no scored mutants")
    if results.not_checked:
        errors.append(f"artifact contains {results.not_checked} not-checked mutants")
    if results.total and results.killed == 0:
        errors.append("artifact contains zero killed mutants")
    return tuple(errors)


def format_summary(results: MutationResults) -> str:
    lines = [
        f"total: {results.total}",
        f"killed: {results.killed}",
        f"survived: {results.survived}",
        f"not checked: {results.not_checked}",
    ]
    for status in STATUSES:
        if status in {"killed", "survived", "not checked"}:
            continue
        count = results.counts.get(status, 0)
        if count:
            lines.append(f"{status}: {count}")
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) > 1:
        print("usage: check_mutation_results.py [mutation-results.txt]", file=sys.stderr)
        return 2
    path = Path(args[0]) if args else DEFAULT_RESULTS_FILE
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"error: could not read mutation results {path}: {exc}", file=sys.stderr)
        return 2
    results, matched = parse_results(text)
    errors = validate_results(results)
    if matched == 0:
        errors = (*errors, "artifact has no recognizable mutmut result lines")
    print(format_summary(results))
    if errors:
        print("mutation result validation failed:", file=sys.stderr)
        for error in errors:
            print(f"  {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
