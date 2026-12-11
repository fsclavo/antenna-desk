# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Impedance-tab extraction behavior."""

from __future__ import annotations

from datetime import UTC, datetime

from pytestqt.qtbot import QtBot

from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import (
    FrequencyResult,
    SimulationResult,
    SimulationStatus,
)
from antennadesk.domain.simulation.solver import SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.widgets.results_impedance_tab import ImpedanceTab


def _result() -> SimulationResult:
    spec = SimulationSpec(frequency_plan=FrequencyPlan.sweep(7_000_000.0, 7_200_000.0, 3))
    frequencies = (
        FrequencyResult(7_000_000.0, 1, 2, complex(70.0, -10.0), 2.5, 0.001),
        FrequencyResult(7_100_000.0, 1, 2, complex(75.0, 0.0), 1.5, 0.001),
        FrequencyResult(7_200_000.0, 1, 2, complex(80.0, 10.0), 2.0, 0.001),
    )
    return SimulationResult(
        status=SimulationStatus.COMPLETED,
        spec=spec,
        model_fingerprint="a" * 64,
        solver=SolverMetadata(name="nec2c", version="1.3.3"),
        frequencies=frequencies,
        duration_s=0.1,
        started_at=datetime(2026, 12, 11, tzinfo=UTC),
        finished_at=datetime(2026, 12, 11, tzinfo=UTC),
    )


def test_impedance_tab_builds_and_retranslates(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    tab = ImpedanceTab(translator)
    qtbot.addWidget(tab)

    assert tab._table.columnCount() == 5
    assert tab._table.horizontalHeaderItem(0).text() == "Frequency (MHz)"
    assert tab._impedance_plot.toolTip()
    assert tab._swr_plot.toolTip()

    translator.set_language(Language.SPANISH)
    tab.retranslate()

    assert tab._table.horizontalHeaderItem(0).text() != "Frequency (MHz)"
    assert tab._impedance_plot.toolTip() != ""


def test_impedance_tab_populates_table_charts_and_resonance(qtbot: QtBot) -> None:
    tab = ImpedanceTab(Translator(Language.ENGLISH))
    qtbot.addWidget(tab)

    tab.set_result(_result(), "40m")
    tab.refresh()

    assert tab._table.rowCount() == 3
    assert tab._table.item(1, 3).text() == "75.000"
    assert "40m" in tab._impedance_plot.plotItem.titleLabel.text
    assert "40m" in tab._swr_plot.plotItem.titleLabel.text
    assert len(tab._impedance_markers) == 2
    assert len(tab._swr_markers) == 1
    assert "Resonance" in tab._resonance_label.text()
    assert len(tab._impedance_cursor._series) == 2
