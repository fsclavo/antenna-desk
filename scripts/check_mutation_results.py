#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Validate and summarize a ``mutmut results --all`` artifact.

The weekly mutation job must prove that it actually scored mutants: an empty,
truncated, or ``not checked`` artifact is a failure, not a green report. It
also computes the behavioral mutation score after excluding the documented
equivalent/message-only survivors in ``mutation_excluded_mutants.txt`` and
fails when the score drops below the 100 % threshold.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Final

DEFAULT_RESULTS_FILE: Final = Path("mutation-results.txt")
DEFAULT_ALLOWLIST_FILE: Final = Path(__file__).with_name("mutation_excluded_mutants.txt")
MIN_BEHAVIORAL_SCORE_PERCENT: Final = 100.0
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
    outcomes: tuple[tuple[str, str], ...] = ()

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


@dataclass(frozen=True, slots=True)
class BehavioralScore:
    killed: int
    total: int
    excluded: int
    unexplained_survivors: tuple[str, ...]

    @property
    def percent(self) -> float:
        if self.total == 0:
            return 0.0
        return 100.0 * self.killed / self.total

    @property
    def raw_percent(self) -> float:
        raw_total = self.total + self.excluded
        if raw_total == 0:
            return 0.0
        return 100.0 * (self.killed + self.excluded_killed) / raw_total

    excluded_killed: int = 0


def parse_results(text: str) -> tuple[MutationResults, int]:
    """Parse result lines and return the counts plus matched line count."""

    counts: Counter[str] = Counter()
    outcomes: list[tuple[str, str]] = []
    matched = 0
    for line in text.splitlines():
        match = _RESULT_LINE.match(line)
        if match is None:
            continue
        name = match.group("name").strip()
        status = match.group("status")
        counts[status] += 1
        outcomes.append((name, status))
        matched += 1
    return (
        MutationResults(
            {status: counts[status] for status in STATUSES if counts[status]},
            tuple(outcomes),
        ),
        matched,
    )


def load_excluded_mutants(path: Path) -> frozenset[str]:
    """Load exact mutant names excluded as documented non-behavioral survivors."""

    excluded: set[str] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        excluded.add(stripped)
    return frozenset(excluded)


def compute_behavioral_score(
    results: MutationResults,
    excluded: Iterable[str],
) -> BehavioralScore:
    """Exclude documented non-behavioral mutants from the mutation score."""

    excluded_set = frozenset(excluded)
    statuses = dict(results.outcomes)
    present_excluded = excluded_set & statuses.keys()
    excluded_killed = sum(1 for name in present_excluded if statuses[name] == "killed")
    unexplained_survivors = tuple(
        sorted(
            name
            for name, status in results.outcomes
            if status == "survived" and name not in excluded_set
        )
    )
    return BehavioralScore(
        killed=results.killed - excluded_killed,
        total=results.total - len(present_excluded),
        excluded=len(present_excluded),
        unexplained_survivors=unexplained_survivors,
        excluded_killed=excluded_killed,
    )


def validate_results(
    results: MutationResults,
    *,
    excluded: Iterable[str] = (),
    min_behavioral_score: float = MIN_BEHAVIORAL_SCORE_PERCENT,
) -> tuple[str, ...]:
    """Return validation errors for an artifact; an empty tuple means valid."""

    errors: list[str] = []
    if results.total == 0:
        errors.append("artifact contains no scored mutants")
    if results.not_checked:
        errors.append(f"artifact contains {results.not_checked} not-checked mutants")
    if results.total and results.killed == 0:
        errors.append("artifact contains zero killed mutants")

    excluded_set = frozenset(excluded)
    statuses = dict(results.outcomes)
    stale = sorted(excluded_set - statuses.keys())
    if stale:
        sample = ", ".join(stale[:3])
        errors.append(
            f"allowlist contains {len(stale)} mutant(s) absent from the artifact: {sample}"
        )
    non_survivors = sorted(
        name for name in excluded_set & statuses.keys() if statuses[name] != "survived"
    )
    if non_survivors:
        sample = ", ".join(f"{name}: {statuses[name]}" for name in non_survivors[:3])
        errors.append(
            f"allowlist contains {len(non_survivors)} mutant(s) that are not survivors: {sample}"
        )

    score = compute_behavioral_score(results, excluded_set)
    if results.total and score.total == 0:
        errors.append("behavioral mutation score has no scored mutants")
    elif results.total and score.percent + 1e-9 < min_behavioral_score:
        survivors = len(score.unexplained_survivors)
        errors.append(
            f"behavioral mutation score {score.percent:.2f}% is below "
            f"{min_behavioral_score:.2f}% ({survivors} unexplained survivor(s))"
        )
    return tuple(errors)


def format_summary(
    results: MutationResults,
    *,
    excluded: Iterable[str] = (),
    min_behavioral_score: float = MIN_BEHAVIORAL_SCORE_PERCENT,
) -> str:
    score = compute_behavioral_score(results, excluded)
    lines = [
        f"total: {results.total}",
        f"killed: {results.killed}",
        f"survived: {results.survived}",
        f"not checked: {results.not_checked}",
        f"raw score: {score.raw_percent:.2f}%",
        f"behavioral score: {score.percent:.2f}% (floor {min_behavioral_score:.2f}%)",
        f"documented excluded: {score.excluded}",
        f"behavioral survivors: {len(score.unexplained_survivors)}",
    ]
    for status in STATUSES:
        if status in {"killed", "survived", "not checked"}:
            continue
        count = results.counts.get(status, 0)
        if count:
            lines.append(f"{status}: {count}")
    for name in score.unexplained_survivors:
        lines.append(f"unexplained survivor: {name}")
    return "\n".join(lines)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", nargs="?", type=Path, default=DEFAULT_RESULTS_FILE)
    parser.add_argument("--allowlist", type=Path, default=DEFAULT_ALLOWLIST_FILE)
    parser.add_argument(
        "--min-behavioral-score",
        type=float,
        default=MIN_BEHAVIORAL_SCORE_PERCENT,
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    path = args.results
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"error: could not read mutation results {path}: {exc}", file=sys.stderr)
        return 2
    try:
        excluded = load_excluded_mutants(args.allowlist)
    except OSError as exc:
        print(f"error: could not read mutation allowlist {args.allowlist}: {exc}", file=sys.stderr)
        return 2
    results, matched = parse_results(text)
    errors = list(
        validate_results(
            results,
            excluded=excluded,
            min_behavioral_score=args.min_behavioral_score,
        )
    )
    if matched == 0:
        errors = [*errors, "artifact has no recognizable mutmut result lines"]
    print(
        format_summary(
            results,
            excluded=excluded,
            min_behavioral_score=args.min_behavioral_score,
        )
    )
    if errors:
        print("mutation result validation failed:", file=sys.stderr)
        for error in errors:
            print(f"  {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
