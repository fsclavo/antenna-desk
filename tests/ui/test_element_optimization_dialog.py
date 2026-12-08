# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import threading

import pytest
from helpers import assert_tool_dialog_layout, wait_for_condition
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDialog
from pytestqt.qtbot import QtBot

from antennadesk.application.cancellation import EventCancelToken
from antennadesk.application.use_cases.optimize_elements import ElementOptimizationObjective
from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.common.validation import Diagnostic
from antennadesk.domain.optimization.multi_variable import BoundedStatus
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import FrequencyResult, SimulationResult, SimulationStatus
from antennadesk.domain.simulation.solver import SolverCapabilities, SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.ui.dialogs.element_optimization_dialog import (
    ElementOptimizationDialog,
    ElementOptimizationVariable,
)
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem
from antennadesk.ui.widgets.task_progress import TaskProgressState


class AnalyticalSolver:
    def capabilities(self) -> SolverCapabilities:
        return SolverCapabilities(
            name="analytical",
            supports_frequency_sweep=True,
            supports_currents=True,
            supports_far_field=True,
            supports_perfect_ground=True,
            supports_finite_ground=True,
            supports_extended_thin_wire_kernel=True,
        )

    def validate(self, model: AntennaModel, spec: SimulationSpec) -> tuple[Diagnostic, ...]:
        return ()

    def version(self) -> SolverMetadata:
        return SolverMetadata(name="analytical", version="1.0")

    def run(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        *,
        progress_callback: object = None,
        cancel_token: object = None,
    ) -> SimulationResult:
        length = model.wires[0].length_m
        impedance = complex(50.0 + 10.0 * (length - 20.0), 0.0)
        return SimulationResult(
            status=SimulationStatus.COMPLETED,
            spec=spec,
            model_fingerprint="a" * 64,
            solver=self.version(),
            frequencies=(
                FrequencyResult(
                    frequency_hz=model.design_frequency_hz,
                    feed_tag=1,
                    feed_segment=1,
                    impedance_ohm=impedance,
                    swr=1.0,
                    input_power_w=0.001,
                ),
            ),
        )


class BlockingAnalyticalSolver(AnalyticalSolver):
    def __init__(self) -> None:
        self.started = threading.Event()
        self.release = threading.Event()

    def run(self, model, spec, **kwargs):  # type: ignore[no-untyped-def]
        self.started.set()
        self.release.wait(10.0)
        return super().run(model, spec, **kwargs)


def test_element_dialog_locks_close_and_cancels_without_destroying_the_worker(
    qtbot: QtBot,
) -> None:
    base = DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0)

    def build(values: dict[str, float]) -> DipoleParameters:
        return DipoleParameters(
            frequency_hz=values["__frequency_hz"],
            total_length_m=values["length_m"],
            height_m=base.height_m,
        )

    solver = BlockingAnalyticalSolver()
    dialog = ElementOptimizationDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        solver,
        SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
        title_key="element_optimize.yagi_title",
        variables=(ElementOptimizationVariable("length_m", "Length", 20.0),),
        build_parameters=build,
        objectives=(ElementOptimizationObjective.TARGET_IMPEDANCE,),
        default_frequency_hz=7_100_000.0,
    )
    qtbot.addWidget(dialog)
    dialog.show()

    dialog._start()
    assert solver.started.wait(5.0)
    qtbot.waitUntil(lambda: dialog._runner.is_running, timeout=5_000)
    assert dialog._cancel.isEnabled()
    assert not dialog._close.isEnabled()

    dialog.reject()

    assert dialog.isVisible()
    assert dialog._runner.is_running
    assert dialog._cancel_token is not None
    assert dialog._cancel_token.is_cancelled()

    solver.release.set()
    try:
        qtbot.waitUntil(lambda: not dialog._runner.is_running, timeout=15_000)
    finally:
        if dialog._runner.is_running:
            dialog._runner.close(2_000)


@pytest.mark.parametrize("language", [Language.ENGLISH, Language.SPANISH])
def test_generic_element_dialog_applies_optimized_parameters(
    language: Language,
    qtbot: QtBot,
) -> None:
    base = DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0)

    def build(values: dict[str, float]) -> DipoleParameters:
        return DipoleParameters(
            frequency_hz=values["__frequency_hz"],
            total_length_m=values["length_m"],
            height_m=base.height_m,
        )

    dialog = ElementOptimizationDialog(
        Translator(language),
        UnitSystem.METRIC,
        AnalyticalSolver(),
        SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
        title_key="element_optimize.yagi_title",
        variables=(ElementOptimizationVariable("length_m", "Length", 20.0),),
        build_parameters=build,
        objectives=(ElementOptimizationObjective.TARGET_IMPEDANCE,),
        default_frequency_hz=7_100_000.0,
    )
    qtbot.addWidget(dialog)
    dialog._max_evaluations.setValue(30)
    dialog.show()

    dialog._run.click()

    assert dialog._task_progress.isHidden() is False
    assert dialog._task_progress.state is TaskProgressState.RUNNING
    assert dialog._task_progress.progress_maximum == dialog._run_estimated_evaluations

    wait_for_condition(lambda: not dialog._runner.is_running, timeout_ms=5_000)

    assert dialog._task_progress.state is TaskProgressState.COMPLETED
    assert dialog._result is not None
    assert dialog._result.status is BoundedStatus.CONVERGED
    assert_tool_dialog_layout(dialog, qtbot)
    assert dialog._evaluations.isColumnHidden(5)
    assert dialog._evaluations.isColumnHidden(6)
    assert dialog._evaluations.isColumnHidden(7)
    assert dialog._evaluations.isColumnHidden(8)
    assert dialog._evaluations.isColumnHidden(10)
    selected = dialog.selected_parameters()
    assert isinstance(selected, DipoleParameters)
    assert selected.total_length_m == pytest.approx(20.0, abs=0.05)

    dialog._evaluations.selectRow(1)
    assert dialog.selected_parameters() is not None
    selected_label = "Selected candidate" if language is Language.ENGLISH else "Candidato"
    assert selected_label in dialog._summary.text()

    dialog._apply.click()
    assert dialog.result() == QDialog.DialogCode.Accepted


def test_element_dialog_shows_the_pareto_column_only_for_multi_objective(
    qtbot: QtBot,
) -> None:
    dialog = ElementOptimizationDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        AnalyticalSolver(),
        SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
        title_key="element_optimize.yagi_title",
        variables=(ElementOptimizationVariable("length_m", "Length", 20.0),),
        build_parameters=lambda values: DipoleParameters(
            frequency_hz=values["__frequency_hz"],
            total_length_m=values["length_m"],
            height_m=8.0,
        ),
        objectives=(
            ElementOptimizationObjective.TARGET_IMPEDANCE,
            ElementOptimizationObjective.MULTI_OBJECTIVE,
        ),
        default_frequency_hz=7_100_000.0,
    )
    qtbot.addWidget(dialog)

    assert dialog._evaluations.isColumnHidden(8)

    dialog._objective.setCurrentIndex(1)

    assert not dialog._evaluations.isColumnHidden(8)

    dialog._objective.setCurrentIndex(0)

    assert dialog._evaluations.isColumnHidden(8)


def test_generic_element_dialog_supports_integer_variables(qtbot: QtBot) -> None:
    dialog = ElementOptimizationDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        AnalyticalSolver(),
        SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
        title_key="element_optimize.loop_title",
        variables=(
            ElementOptimizationVariable(
                "sides",
                "Sides",
                4.0,
                integer=True,
            ),
        ),
        build_parameters=lambda values: DipoleParameters(
            frequency_hz=values["__frequency_hz"],
            total_length_m=20.0,
            height_m=8.0,
        ),
        objectives=(ElementOptimizationObjective.TARGET_IMPEDANCE,),
        default_frequency_hz=7_100_000.0,
    )
    qtbot.addWidget(dialog)

    variables, starts = dialog._variables()

    assert variables[0].integer is True
    assert variables[0].minimum == pytest.approx(3.0)
    assert variables[0].maximum == pytest.approx(5.0)
    assert starts["sides"] == pytest.approx(4.0)
    assert dialog._table.item(0, 3).text() == "4"


def test_element_dialog_supports_explicit_integer_bounds(qtbot: QtBot) -> None:
    dialog = ElementOptimizationDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        AnalyticalSolver(),
        SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
        title_key="element_optimize.yagi_title",
        variables=(
            ElementOptimizationVariable(
                "element_count",
                "Elements",
                5.0,
                integer=True,
                minimum=2.0,
                maximum=8.0,
            ),
        ),
        build_parameters=lambda values: DipoleParameters(
            frequency_hz=values["__frequency_hz"],
            total_length_m=20.0,
            height_m=8.0,
        ),
        objectives=(ElementOptimizationObjective.TARGET_IMPEDANCE,),
        default_frequency_hz=7_100_000.0,
    )
    qtbot.addWidget(dialog)

    variables, starts = dialog._variables()

    assert variables[0].minimum == pytest.approx(2.0)
    assert variables[0].maximum == pytest.approx(8.0)
    assert variables[0].integer is True
    assert starts["element_count"] == pytest.approx(5.0)
    assert dialog._table.item(0, 4).text() == "2"
    assert dialog._table.item(0, 5).text() == "8"

    dialog._bound_percent.setValue(50.0)

    assert dialog._table.item(0, 4).text() == "2"
    assert dialog._table.item(0, 5).text() == "8"


def test_element_dialog_supports_a_minimum_only_bound(qtbot: QtBot) -> None:
    dialog = ElementOptimizationDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        AnalyticalSolver(),
        SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
        title_key="element_optimize.yagi_title",
        variables=(
            ElementOptimizationVariable(
                "gap",
                "Gap",
                0.05,
                minimum=0.1,
            ),
        ),
        build_parameters=lambda values: DipoleParameters(
            frequency_hz=values["__frequency_hz"],
            total_length_m=20.0,
            height_m=8.0,
        ),
        objectives=(ElementOptimizationObjective.TARGET_IMPEDANCE,),
        default_frequency_hz=7_100_000.0,
    )
    qtbot.addWidget(dialog)

    variables, _ = dialog._variables()

    assert variables[0].minimum == pytest.approx(0.1)
    assert variables[0].maximum > variables[0].minimum
    assert dialog._table.item(0, 4).text() == "0.100"


def test_element_dialog_rejects_maximum_without_minimum() -> None:
    with pytest.raises(ValueError, match="maximum requires a minimum"):
        ElementOptimizationVariable(
            "element_count",
            "Elements",
            5.0,
            integer=True,
            maximum=8.0,
        )


def test_element_dialog_labels_swr_against_the_target(qtbot: QtBot) -> None:
    dialog = ElementOptimizationDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        AnalyticalSolver(),
        SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
        title_key="element_optimize.loop_title",
        variables=(ElementOptimizationVariable("length_m", "Length", 20.0),),
        build_parameters=lambda values: DipoleParameters(
            frequency_hz=values["__frequency_hz"],
            total_length_m=values["length_m"],
            height_m=8.0,
        ),
        objectives=(
            ElementOptimizationObjective.TARGET_IMPEDANCE,
            ElementOptimizationObjective.MAX_GAIN,
        ),
        default_frequency_hz=7_100_000.0,
        default_target_resistance_ohm=100.0,
    )
    qtbot.addWidget(dialog)

    assert dialog._evaluations.horizontalHeaderItem(4).text() == "SWR (target)"
    assert dialog._target_r.value() == pytest.approx(100.0)
    assert dialog._target().resistance_ohm == pytest.approx(100.0)

    dialog._objective.setCurrentIndex(1)

    assert dialog._evaluations.horizontalHeaderItem(4).text() == "SWR"
    assert dialog._target().resistance_ohm == pytest.approx(50.0)


def test_element_dialog_syncs_band_frequency_and_selected_element(qtbot: QtBot) -> None:
    from antennadesk.ui.dialogs.element_optimization_dialog import ElementOptimizationBand

    bands = (
        ElementOptimizationBand("40m", "40m", 7_100_000.0),
        ElementOptimizationBand("10m", "10m", 28_400_000.0),
    )
    dialog = ElementOptimizationDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        AnalyticalSolver(),
        SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
        title_key="element_optimize.fan_title",
        variables=(
            ElementOptimizationVariable("length_0", "Element 1", 20.0, band_id="40m"),
            ElementOptimizationVariable("length_1", "Element 2", 5.0, band_id="10m"),
        ),
        build_parameters=lambda values: DipoleParameters(
            frequency_hz=values["__frequency_hz"],
            total_length_m=20.0,
            height_m=8.0,
        ),
        objectives=(ElementOptimizationObjective.TARGET_IMPEDANCE,),
        default_frequency_hz=7_100_000.0,
        bands=bands,
        default_band_id="10m",
    )
    qtbot.addWidget(dialog)

    assert dialog._frequency.value() == pytest.approx(28.4)
    assert dialog._band.currentData() == "10m"
    assert dialog._table.item(0, 2).text() == "40m"
    assert dialog._table.item(1, 2).text() == "10m"

    dialog._table.item(0, 1).setCheckState(Qt.CheckState.Unchecked)
    assert dialog._band.currentData() == "10m"
    assert dialog._frequency.value() == pytest.approx(28.4)

    dialog._table.item(1, 1).setCheckState(Qt.CheckState.Unchecked)
    dialog._table.item(0, 1).setCheckState(Qt.CheckState.Checked)
    assert dialog._band.currentData() == "40m"
    assert dialog._frequency.value() == pytest.approx(7.1)

    dialog._table.item(0, 1).setCheckState(Qt.CheckState.Unchecked)
    dialog._table.item(1, 1).setCheckState(Qt.CheckState.Checked)
    dialog._frequency.setValue(7.1)
    assert dialog._band.currentData() == "40m"
    assert dialog._band_warning.isHidden() is False
    assert "10m" in dialog._band_warning.text()

    dialog._frequency.setValue(21.0)
    assert dialog._band.currentData() is None
    assert dialog._band_warning.isHidden() is True


def test_element_dialog_marks_progress_as_cancelling(qtbot: QtBot) -> None:
    base = DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0)

    def build(values: dict[str, float]) -> DipoleParameters:
        return DipoleParameters(
            frequency_hz=values["__frequency_hz"],
            total_length_m=values["length_m"],
            height_m=base.height_m,
        )

    dialog = ElementOptimizationDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        AnalyticalSolver(),
        SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
        title_key="element_optimize.yagi_title",
        variables=(ElementOptimizationVariable("length_m", "Length", 20.0),),
        build_parameters=build,
        objectives=(ElementOptimizationObjective.TARGET_IMPEDANCE,),
        default_frequency_hz=7_100_000.0,
    )
    qtbot.addWidget(dialog)
    dialog._task_progress.begin_determinate(10, "element_optimize.running")
    dialog._cancel_token = EventCancelToken()

    dialog._cancel_run()

    assert dialog._task_progress.state is TaskProgressState.CANCELLING
    assert dialog._task_progress.text == "Cancelling..."
