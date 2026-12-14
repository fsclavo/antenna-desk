# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import gc
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
# UX58: keep the offscreen layout baseline deterministic across platforms.
# These are test-environment defaults only; production font sizing is
# controlled by the user's system and the in-app S/M/L preference.
os.environ.setdefault("QT_FONT_DPI", "96")
os.environ.setdefault("QT_SCALE_FACTOR", "1")

from datetime import UTC, datetime
from uuid import UUID

import pytest
from hypothesis import HealthCheck, settings

from antennadesk.application.use_cases.create_dipole_project import (
    CreateDipoleProject,
    CreateDipoleProjectCommand,
)
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.environment.ground import GroundModel
from antennadesk.domain.projects.project import Project
from antennadesk.persistence.container import ProjectContainerRepository
from support.solver_gate import (
    REQUIRE_SOLVER_ENV,
    require_solver_enabled,
    solver_value,
    validate_solver_environment,
)
from support.solver_gate import (
    skip_reason as solver_skip_reason,
)

settings.register_profile(
    "ci",
    max_examples=50,
    deadline=None,
    database=None,
    suppress_health_check=[HealthCheck.too_slow],
)
if os.environ.get("CI"):
    settings.load_profile("ci")

# Make the local Phase 0 build discoverable without an explicit environment
# variable, so `uv run pytest` exercises the solver tests instead of silently
# skipping them.  CI still sets NEC2C explicitly.
_REPO_ROOT = Path(__file__).resolve().parents[1]
_LOCAL_SOLVER_CANDIDATES = (
    _REPO_ROOT / "spikes" / "phase0" / "build" / "nec2c",
    _REPO_ROOT / "spikes" / "phase0" / "build" / "nec2c.exe",
)
if not os.environ.get("NEC2C") and os.environ.get("ANTENNADESK_TEST_DISABLE_LOCAL_SOLVER") != "1":
    for _candidate in _LOCAL_SOLVER_CANDIDATES:
        if _candidate.is_file():
            os.environ["NEC2C"] = str(_candidate)
            break

PROJECT_ID = UUID("00000000-0000-0000-0000-000000000001")
DESIGN_ID = UUID("00000000-0000-0000-0000-000000000002")
FIXED_NOW = datetime(2026, 10, 29, 12, 0, 0, tzinfo=UTC)

# Explicit per-test timeout overrides; the default is in pyproject.toml.
SOLVER_TEST_TIMEOUT_S = 300
UI_TEST_TIMEOUT_S = 180

_SOLVER_NODEIDS: set[str] = set()
_DESELECTED_SOLVER: set[str] = set()
_SKIPPED_SOLVER: set[str] = set()


def pytest_configure(config: pytest.Config) -> None:
    del config
    error = validate_solver_environment()
    if error is not None:
        raise pytest.UsageError(f"solver gate: {error}")


def pytest_sessionstart(session: pytest.Session) -> None:
    del session
    _SOLVER_NODEIDS.clear()
    _DESELECTED_SOLVER.clear()
    _SKIPPED_SOLVER.clear()


def _is_solver_item(item: pytest.Item) -> bool:
    return item.get_closest_marker("solver") is not None


def pytest_itemcollected(item: pytest.Item) -> None:
    if _is_solver_item(item):
        _SOLVER_NODEIDS.add(item.nodeid)


@pytest.fixture(autouse=True)
def _collect_garbage_after_each_test(request):
    yield
    if "/ui/" not in str(request.node.path):
        return
    from PySide6.QtCore import QEvent
    from PySide6.QtWidgets import QApplication

    app = QApplication.instance()
    if app is not None:
        app.closeAllWindows()
        # ``deleteLater`` only schedules the deletion; it runs when the
        # deferred-delete events are dispatched.  Without this, widgets left
        # behind by a test stay alive and the next test pays for their paint
        # and palette events.
        app.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        app.processEvents()
    # A forced collection while Qt wrappers are being deleted can corrupt the
    # native heap on Windows. Keep it on Linux, where it prevents a shutdown
    # crash after the full UI suite (ADR-0025).
    if os.name != "nt":
        gc.collect()


@pytest.fixture
def dipole_parameters() -> DipoleParameters:
    return DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        azimuth_deg=0.0,
        wire_radius_m=0.001,
        ground=GroundModel.finite(
            relative_permittivity=13.0,
            conductivity_s_per_m=0.005,
        ),
    )


@pytest.fixture
def sample_project(dipole_parameters: DipoleParameters) -> Project:
    return CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="40 m dipole",
            variant_name="Initial",
            parameters=dipole_parameters,
            description="Half-wave dipole for the 40 m band.",
        ),
        project_id=PROJECT_ID,
        design_id=DESIGN_ID,
        now=FIXED_NOW,
    )


@pytest.fixture
def repository() -> ProjectContainerRepository:
    return ProjectContainerRepository()


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Apply path-, fixture-, and solver-gate markers automatically.

    ``fast`` is the unit-test lane; UI and solver markers keep those suites
    selectable without annotating every test by hand. A unit test that becomes
    slow can still be tagged ``slow`` and will drop out of the fast lane.
    """

    skip_reason = solver_skip_reason()
    for item in items:
        if item.nodeid.startswith("tests/unit/"):
            item.add_marker(pytest.mark.fast)
        if item.nodeid.startswith("tests/ui/"):
            item.add_marker(pytest.mark.ui)
        if "solver" in item.fixturenames:
            item.add_marker(pytest.mark.solver)
        if item.get_closest_marker("solver") is not None:
            _SOLVER_NODEIDS.add(item.nodeid)
            if skip_reason is not None:
                item.add_marker(pytest.mark.skipif(True, reason=skip_reason))
        if item.get_closest_marker("timeout") is None:
            if item.get_closest_marker("solver") is not None:
                item.add_marker(pytest.mark.timeout(SOLVER_TEST_TIMEOUT_S))
            elif item.get_closest_marker("ui") is not None:
                item.add_marker(pytest.mark.timeout(UI_TEST_TIMEOUT_S))


def pytest_deselected(items: list[pytest.Item]) -> None:
    for item in items:
        if _is_solver_item(item) or item.nodeid in _SOLVER_NODEIDS:
            _DESELECTED_SOLVER.add(item.nodeid)


def pytest_collection_finish(session: pytest.Session) -> None:
    if not require_solver_enabled():
        return
    if _DESELECTED_SOLVER:
        pytest.exit(
            f"{REQUIRE_SOLVER_ENV}=1 but {len(_DESELECTED_SOLVER)} solver-marked "
            "test(s) were deselected",
            returncode=pytest.ExitCode.TESTS_FAILED,
        )
    if not _SOLVER_NODEIDS:
        pytest.exit(
            f"{REQUIRE_SOLVER_ENV}=1 but no solver-marked tests were collected",
            returncode=pytest.ExitCode.TESTS_FAILED,
        )


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo[object]):
    outcome = yield
    report = outcome.get_result()
    if report.skipped and _is_solver_item(item) and require_solver_enabled():
        _SKIPPED_SOLVER.add(item.nodeid)
        report.outcome = "failed"
        report.longrepr = (
            f"{REQUIRE_SOLVER_ENV}=1 forbids skipping solver-marked test "
            f"{item.nodeid}: {report.longrepr}"
        )


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    del exitstatus
    if require_solver_enabled() and _SKIPPED_SOLVER and session.exitstatus == pytest.ExitCode.OK:
        session.exitstatus = pytest.ExitCode.TESTS_FAILED


def pytest_report_header(config: pytest.Config) -> str:
    """Report whether the solver tests will run or skip."""
    del config
    solver = solver_value()
    if solver is not None and Path(solver).is_file():
        suffix = " (solver-required gate)" if require_solver_enabled() else ""
        return f"nec2c: {solver}{suffix}"
    if solver is not None:
        return f"nec2c: invalid path {solver}"
    return "nec2c: not set; solver integration tests will skip"
