# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Currents-tab extraction behavior."""

from __future__ import annotations

from pytestqt.qtbot import QtBot

from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.widgets.results_currents_tab import CurrentsTab


def test_currents_tab_builds_and_retranslates(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    tab = CurrentsTab(translator)
    qtbot.addWidget(tab)

    assert tab._currents_frequency.count() == 0
    assert tab._currents_frequency_label.text() == "Frequency"
    assert tab._currents_plot.toolTip()

    translator.set_language(Language.SPANISH)
    tab.retranslate()

    assert tab._currents_frequency_label.text() != "Frequency"
    assert tab._currents_plot.toolTip()


def test_currents_tab_clears_without_result(qtbot: QtBot) -> None:
    tab = CurrentsTab(Translator(Language.ENGLISH))
    qtbot.addWidget(tab)

    tab.set_result(None)
    tab.refresh()

    assert not tab._currents_plot.listDataItems()
    assert not tab._currents_frequency.count()


def _result(magnitudes_a: tuple[float, ...]) -> object:
    from antennadesk.domain.simulation.frequency import FrequencyPlan
    from antennadesk.domain.simulation.result import (
        CurrentSample,
        FrequencyResult,
        SimulationResult,
        SimulationStatus,
    )
    from antennadesk.domain.simulation.solver import SolverMetadata
    from antennadesk.domain.simulation.spec import SimulationSpec

    currents = tuple(
        CurrentSample(
            segment=index,
            tag=1,
            x_m=float(index),
            y_m=0.0,
            z_m=8.0,
            length_m=1.0,
            current_a=complex(magnitude, 0.0),
            magnitude_a=magnitude,
            phase_deg=0.0,
        )
        for index, magnitude in enumerate(magnitudes_a, start=1)
    )
    frequency = FrequencyResult(
        frequency_hz=7_100_000.0,
        feed_tag=1,
        feed_segment=2,
        impedance_ohm=complex(50.0, 0.0),
        swr=1.0,
        input_power_w=0.001,
        currents=currents,
    )
    spec = SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0))
    return SimulationResult(
        status=SimulationStatus.COMPLETED,
        spec=spec,
        model_fingerprint="a" * 64,
        solver=SolverMetadata(name="fake", version="1.0"),
        frequencies=(frequency,),
    )


def test_currents_tab_plots_milliamperes_and_avoids_auto_si_suffix(
    qtbot: QtBot,
) -> None:
    translator = Translator(Language.ENGLISH)
    tab = CurrentsTab(translator)
    qtbot.addWidget(tab)
    tab.set_result(_result((0.005, 0.020, 0.010)))  # type: ignore[arg-type]
    tab.refresh()

    item = tab._currents_plot.listDataItems()[0]
    assert list(item.yData) == [5.0, 20.0, 10.0]
    axis = tab._currents_plot.getAxis("left")
    assert axis.labelText == "Current (mA)"
    assert "(x" not in axis.labelString()

    tab._currents_cursor.show_at_x(2.0)
    assert "20.0 mA" in tab._currents_cursor._label.text()

    translator.set_language(Language.SPANISH)
    tab.retranslate()
    tab.refresh()

    assert tab._currents_plot.getAxis("left").labelText == "Corriente (mA)"


def test_currents_tab_keeps_sub_milliampere_values_without_si_prefix(
    qtbot: QtBot,
) -> None:
    tab = CurrentsTab(Translator(Language.ENGLISH))
    qtbot.addWidget(tab)
    tab.set_result(_result((0.0002,)))  # type: ignore[arg-type]
    tab.refresh()

    tab._currents_cursor.show_at_x(1.0)
    assert "0.2 mA" in tab._currents_cursor._label.text()
    assert "(x" not in tab._currents_plot.getAxis("left").labelString()
