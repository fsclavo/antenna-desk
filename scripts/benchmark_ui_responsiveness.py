#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Measure native project UI responsiveness offscreen.

Development benchmark, not a CI timing assertion. It generates a project with
one large single run and one band batch on two designs, opens it, switches
designs, saves, and triggers an autosave while a 10 ms heartbeat records the
largest GUI event-loop gap.
"""

from __future__ import annotations

import os
import sys
import tempfile
import time
from dataclasses import replace
from datetime import UTC, datetime, timedelta
from pathlib import Path
from uuid import uuid4

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QObject, QTimer
from PySide6.QtWidgets import QApplication

from antennadesk.application.ports.antenna_solver import ProgressCallback
from antennadesk.application.ports.cancellation import CancelToken
from antennadesk.application.use_cases.create_dipole_project import (
    CreateDipoleProject,
    CreateDipoleProjectCommand,
)
from antennadesk.application.use_cases.record_simulation_run import (
    RecordSimulationRun,
    RecordSimulationRunCommand,
)
from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.common.validation import Diagnostic
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import (
    FarFieldPoint,
    FrequencyResult,
    SimulationResult,
    SimulationStatus,
)
from antennadesk.domain.simulation.solver import SolverCapabilities, SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.persistence.container import ProjectContainerRepository
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.main_window import MainWindow
from antennadesk.ui.recovery import AutosaveRecovery
from antennadesk.ui.units import UnitSystem

FREQUENCY_HZ = 7_100_000.0


class FakeSolver:
    def capabilities(self) -> SolverCapabilities:
        return SolverCapabilities(
            name="fake",
            supports_frequency_sweep=True,
            supports_currents=True,
            supports_far_field=True,
            supports_perfect_ground=True,
            supports_finite_ground=True,
            supports_extended_thin_wire_kernel=True,
        )

    def validate(self, model: AntennaModel, spec: SimulationSpec) -> tuple[Diagnostic, ...]:
        del model, spec
        return ()

    def version(self) -> SolverMetadata:
        return SolverMetadata(name="fake", version="1.0")

    def run(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        *,
        progress_callback: ProgressCallback | None = None,
        cancel_token: CancelToken | None = None,
    ) -> SimulationResult:
        del model, progress_callback, cancel_token
        return SimulationResult(
            status=SimulationStatus.COMPLETED,
            spec=spec,
            model_fingerprint="a" * 64,
            solver=self.version(),
            frequencies=(),
        )


class Heartbeat(QObject):
    def __init__(self) -> None:
        super().__init__()
        self.max_gap_s = 0.0
        self._last = time.perf_counter()
        self._timer = QTimer(self)
        self._timer.setInterval(10)
        self._timer.timeout.connect(self._tick)
        self._timer.start()

    def _tick(self) -> None:
        now = time.perf_counter()
        self.max_gap_s = max(self.max_gap_s, now - self._last)
        self._last = now

    def reset(self) -> None:
        self.max_gap_s = 0.0
        self._last = time.perf_counter()


def _far_field(points: int) -> tuple[FarFieldPoint, ...]:
    return tuple(
        FarFieldPoint(
            theta_deg=0.0,
            phi_deg=0.0,
            gain_vertical_db=2.0,
            gain_horizontal_db=None,
            gain_total_db=2.0,
            axial_ratio=1.0,
            tilt_deg=0.0,
            polarization="LINEAR",
            e_theta_magnitude_v_per_m=0.6,
            e_theta_phase_deg=-120.0,
            e_phi_magnitude_v_per_m=0.0,
            e_phi_phase_deg=0.0,
        )
        for _ in range(points)
    )


def _result(*, patterns: int, points: int, raw_mb: int) -> SimulationResult:
    plan = FrequencyPlan.sweep(FREQUENCY_HZ * 0.98, FREQUENCY_HZ * 1.02, patterns)
    far_field = _far_field(points)
    line = "FREQUENCY 7.100000E+06 60 21 0 0 0 0 0\n"
    raw = line * max(1, raw_mb * 1024 * 1024 // len(line))
    return SimulationResult(
        status=SimulationStatus.COMPLETED,
        spec=SimulationSpec(
            frequency_plan=plan,
            far_field=FarFieldRequest(enabled=True, theta_count=19, phi_count=37),
            pattern_frequencies_hz=plan.frequencies_hz,
        ),
        model_fingerprint="a" * 64,
        solver=SolverMetadata(name="nec2c", version="1.3.3"),
        frequencies=tuple(
            FrequencyResult(
                frequency_hz=frequency,
                feed_tag=1,
                feed_segment=1,
                impedance_ohm=complex(50.0, 0.0),
                swr=1.0,
                input_power_w=0.001,
                far_field=far_field,
            )
            for frequency in plan.frequencies_hz
        ),
        raw_output=raw,
    )


def _generate(path: Path) -> tuple[object, object]:
    project = CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="UI responsiveness",
            variant_name="First",
            parameters=DipoleParameters(
                frequency_hz=FREQUENCY_HZ,
                total_length_m=20.0,
                height_m=8.0,
            ),
        ),
        now=datetime(2026, 12, 7, tzinfo=UTC),
    )
    first = project.designs[0]
    second = replace(first, id=uuid4(), name="Second")
    project = project.with_design(second, updated_at=project.updated_at)
    batch_id = uuid4()
    for design, runs in (
        (first, (("single", None, None, 100, 1_000, 8), ("40m", "40m", batch_id, 30, 3_000, 2))),
        (second, (("single", None, None, 100, 1_000, 8), ("20m", "20m", batch_id, 30, 3_000, 2))),
    ):
        for index, (_, band_id, run_batch, patterns, points, raw_mb) in enumerate(runs):
            created = datetime(2026, 12, 7, tzinfo=UTC) + timedelta(minutes=index)
            project = RecordSimulationRun().execute(
                RecordSimulationRunCommand(
                    project=project,
                    design_id=design.id,
                    result=_result(patterns=patterns, points=points, raw_mb=raw_mb),
                    created_at=created,
                    band_id=band_id,
                    batch_id=run_batch,
                )
            )
    repository = ProjectContainerRepository()
    prepared = repository.prepare_payload(project)
    try:
        repository.write_payload(path, prepared)
    finally:
        prepared.close()
    return first.id, second.id


def _wait(predicate: object, timeout_s: float = 60.0) -> None:
    deadline = time.monotonic() + timeout_s
    while not predicate() and time.monotonic() < deadline:  # type: ignore[operator]
        QApplication.processEvents()
        time.sleep(0.005)


def main() -> int:
    app = QApplication.instance() or QApplication(sys.argv)
    heartbeat = Heartbeat()
    repo = ProjectContainerRepository()
    translator = Translator(Language.ENGLISH)
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        path = root / "ui-benchmark.antennadesk"
        _first_id, second_id = _generate(path)
        save_path = root / "saved.antennadesk"
        recovery = AutosaveRecovery(root / "recovery", repo)
        window = MainWindow(repo, FakeSolver(), translator, UnitSystem.METRIC, recovery=recovery)
        rows: list[tuple[str, float, float]] = []

        def measure(label: str, action: object) -> None:
            heartbeat.reset()
            started = time.perf_counter()
            action()  # type: ignore[operator]
            QApplication.processEvents()
            rows.append((label, time.perf_counter() - started, heartbeat.max_gap_s))

        measure("open path", lambda: window._open_project_path(path))

        def switch_design() -> None:
            window._select_design(second_id)
            _wait(
                lambda: window._design_id == second_id and not window._design_read_runner.is_running
            )

        measure("switch design", switch_design)
        measure("undo", window._undo_stack.undo)
        measure("redo", window._undo_stack.redo)
        measure("save", lambda: window._save_to(save_path))
        window._autosave_enabled = True
        window._design_dirty = True
        window._autosave_pending = True

        def autosave() -> None:
            window._autosave_now()
            _wait(lambda: recovery.project_path.is_file())

        measure("autosave", autosave)
        window._dirty = False
        window._design_dirty = False
        window._autosave_pending = False
        window.close()
        print("action, seconds, max_event_loop_gap_ms")
        for label, elapsed, gap in rows:
            print(f"{label}, {elapsed:.3f}, {gap * 1000.0:.1f}")
    del app
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
