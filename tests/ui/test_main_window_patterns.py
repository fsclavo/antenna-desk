# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Lazy far-field pattern loading in the main window."""

from __future__ import annotations

from pathlib import Path

from helpers import wait_for_condition
from main_window_support import FakeSolver
from pytestqt.qtbot import QtBot

from antennadesk.application.use_cases.record_simulation_run import (
    RecordSimulationRun,
    RecordSimulationRunCommand,
)
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import (
    FarFieldPoint,
    FrequencyResult,
    SimulationResult,
    SimulationStatus,
)
from antennadesk.domain.simulation.solver import SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.persistence.container import ProjectContainerRepository
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.main_window import MainWindow
from antennadesk.ui.units import UnitSystem


def _result_with_pattern() -> SimulationResult:
    return SimulationResult(
        status=SimulationStatus.COMPLETED,
        spec=SimulationSpec(
            frequency_plan=FrequencyPlan.single(7_100_000.0),
            far_field=FarFieldRequest(),
        ),
        model_fingerprint="a" * 64,
        solver=SolverMetadata(name="fake", version="1.0"),
        frequencies=(
            FrequencyResult(
                frequency_hz=7_100_000.0,
                feed_tag=1,
                feed_segment=11,
                impedance_ohm=complex(50.0, 0.0),
                swr=1.0,
                input_power_w=0.001,
                far_field=(
                    FarFieldPoint(
                        theta_deg=0.0,
                        phi_deg=0.0,
                        gain_vertical_db=2.0,
                        gain_horizontal_db=None,
                        gain_total_db=2.0,
                        axial_ratio=0.0,
                        tilt_deg=0.0,
                        polarization="LINEAR",
                        e_theta_magnitude_v_per_m=0.5,
                        e_theta_phase_deg=0.0,
                        e_phi_magnitude_v_per_m=0.0,
                        e_phi_phase_deg=0.0,
                    ),
                ),
            ),
        ),
        duration_s=0.01,
    )


def test_opening_a_project_defers_patterns_until_requested(
    window: MainWindow,
    qtbot: QtBot,
    tmp_path: Path,
) -> None:
    assert window._project is not None
    assert window._design_id is not None
    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=window._project,
            design_id=window._design_id,
            result=_result_with_pattern(),
            created_at=window._project.updated_at,
        )
    )
    window._project = project
    source = tmp_path / "lazy-patterns.antennadesk"
    assert window._save_to(source) is True

    loaded = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
    )
    qtbot.addWidget(loaded)
    assert loaded._open_project_path(source) is True
    assert loaded._design_id is not None
    assert loaded._last_result is not None
    assert all(not frequency.far_field for frequency in loaded._last_result.frequencies)

    loaded._ensure_patterns_for_current_result()
    wait_for_condition(
        lambda: (
            not loaded._pattern_runner.is_running
            and loaded._last_result is not None
            and any(frequency.far_field for frequency in loaded._last_result.frequencies)
        ),
        timeout_ms=15_000,
    )

    assert loaded._last_result is not None
    assert loaded._last_result.frequencies[0].far_field
    assert loaded._simulation_results[loaded._design_id] is loaded._last_result
    loaded._dirty = False
    loaded.close()


def test_export_forces_patterns_before_using_the_result(
    window: MainWindow,
    qtbot: QtBot,
    tmp_path: Path,
) -> None:
    assert window._project is not None
    assert window._design_id is not None
    project = RecordSimulationRun().execute(
        RecordSimulationRunCommand(
            project=window._project,
            design_id=window._design_id,
            result=_result_with_pattern(),
            created_at=window._project.updated_at,
        )
    )
    window._project = project
    source = tmp_path / "export-patterns.antennadesk"
    assert window._save_to(source) is True

    loaded = MainWindow(
        ProjectContainerRepository(),
        FakeSolver(),
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
    )
    qtbot.addWidget(loaded)
    assert loaded._open_project_path(source) is True
    assert loaded._last_result is not None
    assert all(not frequency.far_field for frequency in loaded._last_result.frequencies)

    loaded._ensure_patterns_for_export()

    assert loaded._last_result is not None
    assert loaded._last_result.frequencies[0].far_field
    loaded._dirty = False
    loaded.close()
