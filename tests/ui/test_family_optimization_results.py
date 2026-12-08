# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Family optimizer Results page, dynamic columns, and Pareto policy."""

from __future__ import annotations

from dataclasses import replace

from main_window_support import FakeSolver
from PySide6.QtCore import QRect
from pytestqt.qtbot import QtBot

from antennadesk.application.use_cases.optimize_antenna import OptimizeAntennaResult
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.optimization.engine import (
    CandidateEvaluation,
    OptimizationBudget,
    OptimizationStatus,
)
from antennadesk.domain.optimization.pareto import ParetoCandidate
from antennadesk.domain.optimization.registry import optimizer_availability
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.ui.dialogs.family_optimization_dialog import FamilyOptimizationDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem


def _result(
    *,
    count: int = 244,
    pareto_indices: tuple[int, ...] = (1, 2),
    pareto_metrics: tuple[str, ...] = ("max_gain_db", "swr"),
    pattern_metrics: bool = True,
    messages: bool = False,
) -> OptimizeAntennaResult:
    evaluations = []
    for index in range(1, count + 1):
        metrics = {
            "resistance_ohm": 50.0 + index * 0.1,
            "reactance_ohm": float(index % 7),
            "swr": 1.0 + (index % 10) * 0.1,
        }
        if pattern_metrics:
            metrics.update(
                {
                    "max_gain_db": 2.0 + (index % 5) * 0.2,
                    "front_to_back_db": 10.0 + (index % 3),
                    "efficiency_percent": 80.0 + (index % 4),
                }
            )
        evaluations.append(
            CandidateEvaluation(
                index=index,
                values={"total_length_m": 20.0 + index * 0.001},
                score=1.0 + index * 0.01,
                feasible=True,
                metrics=metrics,
                error="candidate warning" if messages and index % 10 == 0 else None,
            )
        )
    pareto = tuple(
        ParetoCandidate(
            index=index,
            score=evaluations[index - 1].score or 0.0,
            values=evaluations[index - 1].values,
            metrics=evaluations[index - 1].metrics,
        )
        for index in pareto_indices
    )
    return OptimizeAntennaResult(
        status=OptimizationStatus.CONVERGED,
        best_parameters=None,
        best_values={"total_length_m": 20.0},
        best_score=1.0,
        best_metrics={"swr": 1.0},
        evaluations=tuple(evaluations),
        sensitivity=(),
        budget=OptimizationBudget(4, 4, patience=2),
        seed=1,
        pareto=pareto,
        pareto_metrics=pareto_metrics,
    )


def _show(qtbot: QtBot) -> FamilyOptimizationDialog:
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    )
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    dialog = FamilyOptimizationDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        FakeSolver(),
        availability.descriptor,
        SimulationSpec(
            frequency_plan=FrequencyPlan.single(7_100_000.0),
            far_field=FarFieldRequest(enabled=False),
        ),
    )
    qtbot.addWidget(dialog)
    dialog.show()
    return dialog


def test_one_result_table_and_pareto_filter(qtbot: QtBot) -> None:
    dialog = _show(qtbot)
    dialog._on_finished(_result())

    assert dialog._tabs.currentWidget() is dialog._results_page
    assert dialog._evaluations.rowCount() == 244
    assert dialog._pareto_filter.isVisible()
    assert not dialog._evaluations.isColumnHidden(1)
    assert not hasattr(dialog, "_pareto")
    assert dialog._evaluations.currentRow() == 0
    assert dialog._evaluations.item(0, 1).text() == "Pareto"
    assert dialog._detail.text().startswith("#1")
    assert "Best score" in dialog._summary.text()
    assert "SWR" in dialog._summary.text()
    assert "Evaluations" not in dialog._summary.text()
    assert "244 evaluations" in dialog._task_progress.text
    assert "Lower score is better" in dialog._lower_is_better.text()
    assert "best optimization score" in dialog._apply.toolTip()
    assert "lowest modeled SWR" in dialog._apply_best_swr.toolTip()

    dialog._pareto_filter.setChecked(True)

    assert dialog._evaluations.rowCount() == 2
    assert dialog._evaluations.item(0, 0).text() == "1"
    assert dialog._evaluations.item(1, 0).text() == "2"


def test_footer_stays_visible_with_a_244_evaluation_result(qtbot: QtBot) -> None:
    dialog = _show(qtbot)
    dialog._on_finished(_result())
    for width, height in ((1_100, 965), (1_366, 768), (1_920, 965)):
        dialog.set_available_geometry_override(QRect(0, 0, width, height))
        dialog.resize(width, height)
        dialog.content_changed()
        qtbot.wait(5)
        assert dialog.footer.isVisible()
        assert dialog.footer.geometry().bottom() <= dialog.height()
        assert not dialog.scroll_area.horizontalScrollBar().isVisible()


def test_single_objective_hides_pareto_filter(qtbot: QtBot) -> None:
    dialog = _show(qtbot)
    dialog._on_finished(_result(pareto_metrics=(), pareto_indices=()))

    assert not dialog._pareto_filter.isVisible()
    assert dialog._evaluations.isColumnHidden(1)


def test_pareto_filter_keeps_the_global_rank(qtbot: QtBot) -> None:
    dialog = _show(qtbot)
    evaluations = tuple(
        CandidateEvaluation(
            index=index,
            values={"total_length_m": 20.0 + index * 0.1},
            score=score,
            feasible=True,
            metrics={
                "resistance_ohm": 50.0,
                "reactance_ohm": 0.0,
                "swr": 1.0 + index * 0.1,
                "max_gain_db": 2.0 + index,
            },
        )
        for index, score in ((1, 3.0), (2, 1.0), (3, 2.0))
    )
    result = replace(
        _result(count=1, pareto_indices=(), pareto_metrics=("max_gain_db", "swr")),
        evaluations=evaluations,
        pareto=(
            ParetoCandidate(
                index=1,
                score=3.0,
                values=evaluations[0].values,
                metrics=evaluations[0].metrics,
            ),
            ParetoCandidate(
                index=3,
                score=2.0,
                values=evaluations[2].values,
                metrics=evaluations[2].metrics,
            ),
        ),
    )

    dialog._on_finished(result)
    dialog._pareto_filter.setChecked(True)

    assert dialog._evaluations.rowCount() == 2
    assert [dialog._evaluations.item(row, 0).text() for row in range(2)] == ["2", "3"]
    assert [dialog._evaluations.item(row, 2).text() for row in range(2)] == ["3", "1"]


def test_an_empty_front_is_explained_without_a_filter(qtbot: QtBot) -> None:
    dialog = _show(qtbot)
    dialog._on_finished(_result(pareto_metrics=("max_gain_db", "swr"), pareto_indices=()))

    assert not dialog._pareto_filter.isVisible()
    assert "No non-dominated" in dialog._pareto_hint.text()


def test_multi_objective_with_one_metric_explains_the_missing_front(qtbot: QtBot) -> None:
    dialog = _show(qtbot)
    dialog._on_finished(_result(pareto_metrics=("swr",), pareto_indices=()))

    assert not dialog._pareto_filter.isVisible()
    assert "two" in dialog._pareto_hint.text().lower()


def test_a_front_covering_every_candidate_is_not_a_filter(qtbot: QtBot) -> None:
    dialog = _show(qtbot)
    dialog._on_finished(_result(pareto_indices=tuple(range(1, 245))))

    assert not dialog._pareto_filter.isVisible()
    assert "all" in dialog._pareto_hint.text().lower()


def test_dynamic_columns_and_detail(qtbot: QtBot) -> None:
    dialog = _show(qtbot)
    dialog._on_finished(_result(pattern_metrics=False, messages=False))

    assert dialog._evaluations.isColumnHidden(7)
    assert dialog._evaluations.isColumnHidden(8)
    assert dialog._evaluations.isColumnHidden(9)
    assert dialog._evaluations.isColumnHidden(10)
    assert "Total length" in dialog._detail.text()
    assert "SWR" in dialog._detail.text()
    assert dialog._evaluations.item(0, 7) is not None
    assert dialog._evaluations.item(0, 10) is not None

    from antennadesk.reporting.optimizer_csv import optimization_csv_rows

    header, rows = optimization_csv_rows(dialog._result.evaluations)
    assert "max_gain_db" in header
    assert rows

    dialog._on_finished(_result(pattern_metrics=True, messages=True))
    assert not dialog._evaluations.isColumnHidden(7)
    assert not dialog._evaluations.isColumnHidden(10)


def test_selection_updates_the_detail_panel(qtbot: QtBot) -> None:
    dialog = _show(qtbot)
    dialog._on_finished(_result())

    dialog._evaluations.selectRow(1)

    assert dialog._detail.text().startswith("#2")
    assert "Total length" in dialog._detail.text()
    assert "Max gain" in dialog._detail.text()
    assert "SWR" in dialog._detail.text()


def test_failure_opens_diagnostics_with_the_error_visible(qtbot: QtBot) -> None:
    dialog = _show(qtbot)
    result = replace(
        _result(count=1, pareto_indices=(), pareto_metrics=()),
        status=OptimizationStatus.ERROR,
        message="solver offline",
    )

    dialog._on_finished(result)

    assert dialog._tabs.currentWidget() is dialog._diagnostics_page
    assert "solver offline" in dialog._summary.text()
    assert "solver offline" in dialog._last_summary_label.text()
    assert dialog._diagnostics_empty.isVisible() is False
    assert dialog._last_summary_label.parent() is dialog._diagnostics_page
    assert dialog._verification.parent() is dialog._diagnostics_page
    assert dialog._sensitivity.parent() is dialog._diagnostics_page
    assert dialog._recommendations.parent() is dialog._diagnostics_page


def test_auto_switch_keeps_the_configuration_state(qtbot: QtBot) -> None:
    dialog = _show(qtbot)
    dialog._seed.setValue(99)
    dialog._band_edges.setText("7.0, 7.1, 7.2")

    dialog._on_finished(_result())

    assert dialog._tabs.currentWidget() is dialog._results_page
    assert dialog._seed.value() == 99
    assert dialog._band_edges.text() == "7.0, 7.1, 7.2"
