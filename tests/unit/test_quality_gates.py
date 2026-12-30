# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Meta-guards for the CI/release quality gates (QG1)."""

from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[2]
WORKFLOWS = ROOT / ".github" / "workflows"
REQUIRED_CHECKS_FILE = ROOT / ".github" / "required_checks.json"
QUALITY_GATES = ROOT / "docs" / "QUALITY_GATES.md"
CONFTEST = ROOT / "tests" / "conftest.py"

EXPECTED_REQUIRED_CHECKS = (
    "Quality (Linux, Python 3.12)",
    "Tests (ubuntu-latest, Python 3.11)",
    "Tests (ubuntu-latest, Python 3.12)",
    "Tests (ubuntu-latest, Python 3.13)",
    "Tests (windows-latest, Python 3.12)",
    "Tests (windows-latest, Python 3.13)",
    "Tests (windows-latest, Python 3.11, non-UI)",
    "Coverage (Linux, with solver)",
    "Solver integration (Linux)",
    "Solver integration (Windows)",
)
EXPECTED_CONTINUE_ON_ERROR = (
    ("ci.yml", "momwire-experimental-linux"),
    ("ci.yml", "momwire-experimental-windows"),
)


def _jobs(path: Path) -> dict[str, str]:
    """Split a workflow into top-level job blocks without a YAML dependency."""

    jobs: dict[str, list[str]] = {}
    in_jobs = False
    current: str | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not in_jobs:
            if line == "jobs:":
                in_jobs = True
            continue
        if line and not line.startswith(" "):
            break
        match = re.match(r"^  ([A-Za-z0-9_-]+):\s*$", line)
        if match:
            current = match.group(1)
            jobs[current] = [line]
        elif current is not None:
            jobs[current].append(line)
    return {name: "\n".join(lines) for name, lines in jobs.items()}


def _job_name(block: str) -> str:
    match = re.search(r"(?m)^    name:\s*(.+?)\s*$", block)
    assert match is not None, block
    return match.group(1)


def _ci_check_names() -> set[str]:
    names: set[str] = set()
    for block in _jobs(WORKFLOWS / "ci.yml").values():
        name = _job_name(block)
        if "matrix.os" not in name and "matrix.python-version" not in name:
            names.add(name)
            continue
        os_match = re.search(r"(?m)^        os:\s*\[([^\]]+)\]", block)
        python_match = re.search(r"(?m)^        python-version:\s*\[([^\]]+)\]", block)
        assert os_match is not None
        assert python_match is not None
        oses = [item.strip().strip("\"'") for item in os_match.group(1).split(",")]
        pythons = [item.strip().strip("\"'") for item in python_match.group(1).split(",")]
        excluded = {
            (match.group(1).strip("\"'"), match.group(2).strip("\"'"))
            for match in re.finditer(
                r"(?m)^          - os:\s*(\S+)\n            python-version:\s*(\S+)",
                block,
            )
        }
        for os_name in oses:
            for python in pythons:
                if (os_name, python) in excluded:
                    continue
                expanded = name.replace("${{ matrix.os }}", os_name).replace(
                    "${{ matrix.python-version }}", python
                )
                names.add(expanded)
    return names


def _load_script_module(name: str, relative_path: str) -> ModuleType:
    path = ROOT / relative_path
    spec = importlib.util.spec_from_file_location(f"quality_gate_{name}", path)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_required_checks_manifest_matches_ci_workflow() -> None:
    payload = json.loads(REQUIRED_CHECKS_FILE.read_text(encoding="utf-8"))
    required = tuple(payload["required_checks"])

    assert required == EXPECTED_REQUIRED_CHECKS
    assert len(required) == len(set(required))
    ci_names = _ci_check_names()
    missing = sorted(set(required) - ci_names)
    assert not missing, f"required checks not produced by ci.yml: {missing}"


def test_continue_on_error_is_limited_to_advisory_jobs() -> None:
    observed: list[tuple[str, str]] = []
    for path in sorted(WORKFLOWS.glob("*.yml")):
        for job_id, block in _jobs(path).items():
            for line in block.splitlines():
                stripped = line.strip()
                if stripped.startswith("#"):
                    continue
                if "continue-on-error" in stripped:
                    observed.append((path.name, job_id))

    assert sorted(observed) == sorted(EXPECTED_CONTINUE_ON_ERROR)
    ci_jobs = _jobs(WORKFLOWS / "ci.yml")
    for job_id in ("momwire-experimental-linux", "momwire-experimental-windows"):
        block = ci_jobs[job_id]
        assert "continue-on-error: true" in block
        assert "experimental" in _job_name(block).lower()


def test_release_publish_requires_the_release_preflight() -> None:
    jobs = _jobs(WORKFLOWS / "release.yml")
    assert "release-preflight" in jobs
    preflight = jobs["release-preflight"]

    assert "if: startsWith(github.ref, 'refs/tags/v')" in preflight
    assert "checks: read" in preflight
    assert "git rev-list -n 1" in preflight
    assert "scripts/check_required_checks.py" in preflight
    assert ".github/required_checks.json" in preflight
    assert "continue-on-error" not in preflight

    release_block = jobs["release"]
    assert "if: startsWith(github.ref, 'refs/tags/v')" in release_block
    needs_match = re.search(r"(?m)^    needs:\n((?:      - .+\n)+)", release_block)
    assert needs_match is not None
    needs = {line.strip()[2:].strip() for line in needs_match.group(1).splitlines()}
    assert {
        "release-preflight",
        "wheel",
        "linux-packages",
        "windows-bundle",
    } <= needs


def test_pytest_timeout_and_faulthandler_configuration() -> None:
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    ini = config["tool"]["pytest"]["ini_options"]
    default_timeout = int(ini["timeout"])
    assert 30 <= default_timeout <= 300
    assert ini["timeout_method"] == "thread"
    assert int(ini["faulthandler_timeout"]) > 0
    dev = config["dependency-groups"]["dev"]
    assert any(str(dep).replace(" ", "").startswith("pytest-timeout") for dep in dev)

    text = CONFTEST.read_text(encoding="utf-8")
    solver_match = re.search(r"SOLVER_TEST_TIMEOUT_S = (\d+)", text)
    ui_match = re.search(r"UI_TEST_TIMEOUT_S = (\d+)", text)
    assert solver_match is not None
    assert ui_match is not None
    assert int(solver_match.group(1)) > default_timeout
    assert int(ui_match.group(1)) > default_timeout
    assert 'item.get_closest_marker("timeout")' in text
    assert 'item.get_closest_marker("solver")' in text
    assert 'item.get_closest_marker("ui")' in text
    assert "pytest.mark.timeout(" in text


def test_windows_lazy_compaction_regression_runs_everywhere_with_bounded_timeout() -> None:
    text = (ROOT / "tests" / "ui" / "test_main_window_project.py").read_text(encoding="utf-8")

    assert 'sys.platform == "win32"' not in text
    assert "issues/11" not in text
    assert "def test_compaction_with_a_lazy_session_does_not_materialize(" in text
    assert "@pytest.mark.timeout(60)" in text
    assert "test_lazy_compaction_parity_without_project_io_workers" in text


def test_recovery_flow_and_heavy_ui_files_run_in_bounded_batches() -> None:
    block = _jobs(WORKFLOWS / "ci.yml")["tests"]
    recovery = "timeout 180s uv run pytest tests/ui/test_recovery_flow.py -q"
    main_window_loop = (
        "for file in tests/ui/test_main_window_*.py; do\n"
        '            timeout 180s uv run pytest "$file" -q\n'
        "          done"
    )
    general_loop = (
        'timeout 240s uv run pytest "${ui_files[@]:index:8}" -q\n            index=$((index + 8))'
    )

    assert recovery in block
    assert main_window_loop in block
    assert "ui_files=()" in block
    assert general_loop in block
    assert "uv run pytest tests/ui/test_main_window_*.py" not in block
    assert "uv run pytest tests/ui --ignore" not in block
    assert block.index(recovery) < block.index("ui_files=()")


def test_required_checks_script_loads_and_classifies_checks() -> None:
    module = _load_script_module("check_required_checks", "scripts/check_required_checks.py")
    required = module.load_required_checks(REQUIRED_CHECKS_FILE)
    assert required == EXPECTED_REQUIRED_CHECKS

    runs = module.parse_check_runs(
        {
            "check_runs": [
                {
                    "name": "A",
                    "status": "completed",
                    "conclusion": "success",
                    "html_url": "https://example.invalid/a",
                },
                {"name": "B", "status": "in_progress", "conclusion": None},
                {"name": "C", "status": "completed", "conclusion": "failure"},
            ]
        }
    )
    report = module.evaluate_required_checks(("A", "B", "C", "D"), runs)

    assert report.passed == ("A",)
    assert report.pending == ("B (in_progress)",)
    assert report.failed == ("C (failure)",)
    assert report.missing == ("D",)
    assert report.ok is False


def test_required_checks_wait_stops_on_success_failure_and_timeout() -> None:
    module = _load_script_module("check_required_checks", "scripts/check_required_checks.py")
    check_run = module.CheckRun

    responses = iter(
        [
            {"A": check_run("A", "in_progress", None)},
            {"A": check_run("A", "completed", "success")},
        ]
    )
    sleeps: list[float] = []
    report = module.wait_for_required_checks(
        ("A",),
        lambda: next(responses),
        wait_seconds=10.0,
        poll_seconds=3.0,
        sleep=sleeps.append,
        monotonic=lambda: 0.0,
    )
    assert report.ok is True
    assert sleeps == [3.0]

    failed = module.wait_for_required_checks(
        ("A",),
        lambda: {"A": check_run("A", "completed", "timed_out")},
        wait_seconds=10.0,
        poll_seconds=3.0,
        sleep=sleeps.append,
        monotonic=lambda: 0.0,
    )
    assert failed.failed == ("A (timed_out)",)
    assert sleeps == [3.0]

    clock = [0.0]

    def sleep(seconds: float) -> None:
        sleeps.append(seconds)
        clock[0] += seconds

    timed_out = module.wait_for_required_checks(
        ("A",),
        dict,
        wait_seconds=5.0,
        poll_seconds=2.0,
        sleep=sleep,
        monotonic=lambda: clock[0],
    )
    assert timed_out.missing == ("A",)
    assert sleeps[-3:] == [2.0, 2.0, 1.0]


def test_coverage_precision_two_rejects_sub_point_regression(tmp_path: Path) -> None:
    (tmp_path / "m.py").write_text(
        "def f(x):\n    if x:\n        return 1\n    return 2\n",
        encoding="utf-8",
    )
    (tmp_path / "t.py").write_text("from m import f\nassert f(True) == 1\n", encoding="utf-8")

    run = subprocess.run(
        [sys.executable, "-m", "coverage", "run", "--branch", "--source=m", "t.py"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert run.returncode == 0, run.stderr
    strict = subprocess.run(
        [
            sys.executable,
            "-m",
            "coverage",
            "report",
            "--format=total",
            "--precision=2",
            "--fail-under=66.68",
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert strict.returncode == 2, strict.stdout + strict.stderr
    assert strict.stdout.splitlines()[0].strip() == "66.67"

    rounded = subprocess.run(
        [
            sys.executable,
            "-m",
            "coverage",
            "report",
            "--format=total",
            "--precision=0",
            "--fail-under=67",
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert rounded.returncode == 0
    assert rounded.stdout.splitlines()[0].strip() == "67"


def test_quality_gates_document_matches_the_workflows() -> None:
    document = QUALITY_GATES.read_text(encoding="utf-8")
    for name in EXPECTED_REQUIRED_CHECKS:
        assert name in document
    assert "Benchmarks (report only)" in document
    assert "MoMWire experimental (Linux)" in document
    assert "MoMWire experimental (Windows)" in document
    assert "Mutation (Linux, mutmut)" in document
    assert "QG2" in document
    assert "pytest-timeout" in document
    assert "faulthandler" in document
    assert "NEC2C=" in document
    assert "--precision=2" in document
    assert "test_compaction_with_a_lazy_session_does_not_materialize" in document
    assert "runs on every platform with an explicit 60 s per-test timeout" in document
    assert "Windows UI quarantine points" not in document
    assert "release-preflight" in document
    assert "ANTENNADESK_REQUIRE_SOLVER=1" in document
    ci_text = (WORKFLOWS / "ci.yml").read_text(encoding="utf-8")
    assert 'ANTENNADESK_REQUIRE_SOLVER: "1"' in ci_text
    release_text = (WORKFLOWS / "release.yml").read_text(encoding="utf-8")
    assert "Verify the solver-required gate is configured" in release_text

    coverage_job = _jobs(WORKFLOWS / "ci.yml")["coverage"]
    assert "scripts/check_coverage_gates.py" in coverage_job
    assert "--cov-branch" in coverage_job
    assert "--junitxml=junit.xml" in coverage_job
    assert "scripts/test_ledger.py" in coverage_job
    assert "test-ledger.md" in coverage_job
    assert "name: test-ledger" in coverage_job
    upload = coverage_job[coverage_job.index("Upload coverage report") :]
    assert "if: always()" in upload

    module = _load_script_module("check_coverage_gates", "scripts/check_coverage_gates.py")
    assert module.COVERAGE_REPORT_ARGS == ("--format=total", "--precision=2")
    floors = module.FLOORS
    persistence = next(floor for floor in floors if floor.label == "persistence")
    assert persistence.minimum >= 93.0
    includes = {floor.include for floor in floors}
    assert "src/antennadesk/ui/main_window.py" in includes
    assert "src/antennadesk/persistence/container.py" in includes
    worker_floors = [
        floor
        for floor in floors
        if floor.include is not None and floor.include.startswith("src/antennadesk/ui/workers/")
    ]
    assert len(worker_floors) >= 20
    for floor in floors:
        if floor.include is not None:
            assert floor.include in document
        assert f"{floor.minimum:.2f}" in document
    floor_table = document.split("| Scope | Include | Floor |", 1)[1].split("\n\n", 1)[0]
    floor_rows = [line for line in floor_table.splitlines() if line.startswith("| ")]
    assert len(floor_rows) == len(floors)
    status_text = (ROOT / "docs" / "STATUS.md").read_text(encoding="utf-8")
    assert f"all {len(floors)} coverage floors passed" in status_text

    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "docs/QUALITY_GATES.md" in agents
    assert "ANTENNADESK_REQUIRE_SOLVER=1" in agents
    release = (ROOT / "docs" / "RELEASE.md").read_text(encoding="utf-8")
    assert "QUALITY_GATES.md" in release
    assert "release-preflight" in release
    assert "ANTENNADESK_REQUIRE_SOLVER=1" in release
    index = (ROOT / "docs" / "README.md").read_text(encoding="utf-8")
    assert "QUALITY_GATES.md" in index
    assert "TEST_LEDGER.md" in index
    ledger = (ROOT / "docs" / "TEST_LEDGER.md").read_text(encoding="utf-8")
    assert "scripts/test_ledger.py" in ledger
    assert "flaky" in ledger.lower()
    assert "QUALITY_GATES.md" in ledger
