#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Fail unless every required CI check passed on a commit SHA.

Used by the release preflight job: a tag can only publish when the required
checks for its commit are present, completed, and successful. The check names
live in ``.github/required_checks.json`` so the workflow, the repository
ruleset, and the documentation meta-guard share one list.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Final
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

DEFAULT_CHECKS_FILE: Final = Path(".github/required_checks.json")
DEFAULT_API_URL: Final = "https://api.github.com"
CHECK_RUNS_PER_PAGE: Final = 100


@dataclass(frozen=True, slots=True)
class CheckRun:
    name: str
    status: str
    conclusion: str | None
    url: str = ""


@dataclass(frozen=True, slots=True)
class CheckReport:
    passed: tuple[str, ...]
    pending: tuple[str, ...]
    failed: tuple[str, ...]
    missing: tuple[str, ...]

    @property
    def ok(self) -> bool:
        return not self.pending and not self.failed and not self.missing

    def lines(self) -> tuple[str, ...]:
        lines = [f"passed: {len(self.passed)}"]
        lines.extend(f"  pending: {name}" for name in self.pending)
        lines.extend(f"  failed: {name}" for name in self.failed)
        lines.extend(f"  missing: {name}" for name in self.missing)
        return tuple(lines)


def load_required_checks(path: Path) -> tuple[str, ...]:
    """Load the required check names from the shared JSON manifest."""

    payload = json.loads(path.read_text(encoding="utf-8"))
    raw = payload.get("required_checks") if isinstance(payload, dict) else None
    if not isinstance(raw, list) or not raw:
        raise ValueError(f"{path}: expected a non-empty required_checks list")
    names: list[str] = []
    for item in raw:
        if not isinstance(item, str) or not item.strip():
            raise ValueError(f"{path}: required check names must be non-empty strings")
        name = item.strip()
        if name in names:
            raise ValueError(f"{path}: duplicate required check {name!r}")
        names.append(name)
    return tuple(names)


def parse_check_runs(payload: Mapping[str, object]) -> dict[str, CheckRun]:
    """Parse a GitHub ``check-runs`` response into a name-keyed mapping."""

    raw_runs = payload.get("check_runs")
    if not isinstance(raw_runs, list):
        raise ValueError("GitHub check-runs response is missing check_runs")
    runs: dict[str, CheckRun] = {}
    for item in raw_runs:
        if not isinstance(item, Mapping):
            continue
        name = item.get("name")
        status = item.get("status")
        if not isinstance(name, str) or not isinstance(status, str):
            continue
        conclusion = item.get("conclusion")
        url = item.get("html_url")
        runs[name] = CheckRun(
            name=name,
            status=status,
            conclusion=conclusion if isinstance(conclusion, str) else None,
            url=url if isinstance(url, str) else "",
        )
    return runs


def evaluate_required_checks(
    required: Sequence[str],
    runs: Mapping[str, CheckRun],
) -> CheckReport:
    """Classify each required check as passed, pending, failed, or missing."""

    passed: list[str] = []
    pending: list[str] = []
    failed: list[str] = []
    missing: list[str] = []
    for name in required:
        run = runs.get(name)
        if run is None:
            missing.append(name)
        elif run.status != "completed":
            pending.append(f"{name} ({run.status})")
        elif run.conclusion == "success":
            passed.append(name)
        else:
            failed.append(f"{name} ({run.conclusion or 'no conclusion'})")
    return CheckReport(
        passed=tuple(passed),
        pending=tuple(pending),
        failed=tuple(failed),
        missing=tuple(missing),
    )


def fetch_check_runs(
    repository: str,
    sha: str,
    token: str,
    *,
    api_url: str = DEFAULT_API_URL,
) -> dict[str, CheckRun]:
    """Fetch the latest check run for every check name on ``sha``."""

    runs: dict[str, CheckRun] = {}
    for page in range(1, 21):
        query = urlencode({"filter": "latest", "per_page": CHECK_RUNS_PER_PAGE, "page": page})
        url = f"{api_url.rstrip('/')}/repos/{repository}/commits/{sha}/check-runs?{query}"
        request = Request(  # noqa: S310 - fixed GitHub API URL
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {token}",
                "User-Agent": "antennadesk-release-preflight",
                "X-GitHub-Api-Version": "2022-11-28",
            },
        )
        with urlopen(request, timeout=30) as response:  # noqa: S310 - fixed API URL
            payload = json.loads(response.read().decode("utf-8"))
        if not isinstance(payload, Mapping):
            raise ValueError("GitHub check-runs response is not an object")
        runs.update(parse_check_runs(payload))
        raw_runs = payload.get("check_runs")
        count = len(raw_runs) if isinstance(raw_runs, list) else 0
        total = payload.get("total_count")
        if count < CHECK_RUNS_PER_PAGE:
            break
        if isinstance(total, int) and page * CHECK_RUNS_PER_PAGE >= total:
            break
    return runs


def wait_for_required_checks(
    required: Sequence[str],
    fetch: Callable[[], Mapping[str, CheckRun]],
    *,
    wait_seconds: float = 0.0,
    poll_seconds: float = 30.0,
    sleep: Callable[[float], None] = time.sleep,
    monotonic: Callable[[], float] = time.monotonic,
) -> CheckReport:
    """Poll until all required checks pass, a check fails, or time runs out."""

    deadline = monotonic() + max(0.0, wait_seconds)
    while True:
        report = evaluate_required_checks(required, fetch())
        if report.ok or report.failed:
            return report
        remaining = deadline - monotonic()
        if remaining <= 0:
            return report
        sleep(min(poll_seconds, remaining))


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sha", default=os.environ.get("GITHUB_SHA", ""))
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", ""))
    parser.add_argument("--token", default=os.environ.get("GH_TOKEN", ""))
    parser.add_argument("--checks-file", type=Path, default=DEFAULT_CHECKS_FILE)
    parser.add_argument("--api-url", default=os.environ.get("GITHUB_API_URL", DEFAULT_API_URL))
    parser.add_argument("--wait-seconds", type=float, default=0.0)
    parser.add_argument("--poll-seconds", type=float, default=30.0)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    sha = str(args.sha).strip()
    repository = str(args.repo).strip()
    token = str(args.token).strip()
    if not sha or not repository or not token:
        print(
            "error: --sha, --repo, and --token (or GITHUB_SHA, GITHUB_REPOSITORY, "
            "and GH_TOKEN) are required",
            file=sys.stderr,
        )
        return 2
    try:
        required = load_required_checks(Path(args.checks_file))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    def fetch() -> Mapping[str, CheckRun]:
        return fetch_check_runs(repository, sha, token, api_url=str(args.api_url))

    try:
        report = wait_for_required_checks(
            required,
            fetch,
            wait_seconds=float(args.wait_seconds),
            poll_seconds=float(args.poll_seconds),
        )
    except (HTTPError, URLError, OSError, ValueError) as exc:
        print(f"error: could not read check runs for {sha}: {exc}", file=sys.stderr)
        return 2

    for line in report.lines():
        print(line)
    if not report.ok:
        print(f"required checks failed for {sha}", file=sys.stderr)
        return 1
    print(f"all {len(required)} required checks passed for {sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
