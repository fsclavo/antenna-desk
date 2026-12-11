# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Results help coverage for pattern, measurements, Smith, currents, and metrics."""

from __future__ import annotations

from helpers import make_completed_result
from pytestqt.qtbot import QtBot

from antennadesk.domain.simulation.pattern import PatternGainMetric
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.widgets.results_view import ResultsView


def test_pattern_labels_and_controls_have_matching_help(qtbot: QtBot) -> None:
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    for label, control in (
        (view._pattern_frequency_label, view._pattern_frequency),
        (view._azimuth_cut_label, view._azimuth_cut),
        (view._elevation_cut_label, view._elevation_cut),
        (view._pattern_scale_label, view._pattern_scale),
        (view._pattern_metric_label, view._pattern_metric),
    ):
        assert control.toolTip()
        assert label.toolTip() == control.toolTip()
        assert control.whatsThis() == control.toolTip()
        assert control.accessibleDescription() == control.toolTip()

    assert "Power gain" in view._pattern_metric.toolTip()
    assert view._cp_gain_overlay.toolTip()
    assert view._pattern_overlay_show.toolTip()
    assert view._pattern_overlay_mode.toolTip()


def test_pattern_metric_help_changes_with_each_choice(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    view = ResultsView(translator)
    qtbot.addWidget(view)
    tooltips: list[str] = []

    for metric in PatternGainMetric:
        index = view._pattern_metric.findData(metric.value)
        assert index >= 0
        view._pattern_metric.setCurrentIndex(index)
        tooltip = view._pattern_metric.toolTip()
        assert tooltip
        assert view._pattern_metric_label.toolTip() == tooltip
        tooltips.append(tooltip)

    assert len(set(tooltips)) == 3
    assert "accepted power" in tooltips[0]
    assert "structure losses" in tooltips[1]
    assert "feed-chain" in tooltips[2]

    translator.set_language(Language.SPANISH)
    view.retranslate()

    assert "cadena de alimentación" in view._pattern_metric.toolTip()
    assert view._pattern_metric_label.toolTip() == view._pattern_metric.toolTip()


def test_measurement_controls_have_help(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    view = ResultsView(translator)
    qtbot.addWidget(view)

    for label, control in (
        (view._measurement_selector_label, view._measurement_selector),
        (view._measurement_metric_label, view._measurement_metric),
    ):
        assert control.toolTip()
        assert label.toolTip() == control.toolTip()
        assert control.whatsThis() == control.toolTip()
        assert control.accessibleDescription() == control.toolTip()

    for button in (view._measurement_edit, view._measurement_delete):
        assert button.toolTip()
        assert button.whatsThis() == button.toolTip()
        assert button.accessibleDescription() == button.toolTip()

    translator.set_language(Language.SPANISH)
    view.retranslate()

    assert "ROE" in view._measurement_metric.toolTip()
    assert "medición" in view._measurement_selector.toolTip().lower()


def test_smith_and_currents_labels_have_help(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    view = ResultsView(translator)
    qtbot.addWidget(view)

    for label, control in (
        (view._smith_plane_label, view._smith_plane),
        (view._smith_frequency_label, view._smith_frequency),
        (view._smith_measurement_label, view._smith_measurement),
        (view._smith_feed_length_label, view._smith_feed_length),
        (view._smith_feed_z0_label, view._smith_feed_z0),
        (view._smith_feed_vf_label, view._smith_feed_vf),
        (view._smith_match_topology_label, view._smith_match_topology),
        (view._smith_match_q_label, view._smith_match_q),
        (view._currents_frequency_label, view._currents_frequency),
    ):
        assert control.toolTip()
        assert label.toolTip() == control.toolTip()
        assert control.whatsThis() == control.toolTip()
        assert control.accessibleDescription() == control.toolTip()

    translator.set_language(Language.SPANISH)
    view.retranslate()

    assert view._smith_plane_label.toolTip() == view._smith_plane.toolTip()
    assert view._currents_frequency_label.toolTip() == view._currents_frequency.toolTip()


def test_decision_table_has_a_definition_per_row(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    view = ResultsView(translator)
    qtbot.addWidget(view)
    view.set_result(make_completed_result())

    table = view._decision_table
    assert table.rowCount() >= 10
    tooltips: dict[str, str] = {}
    for row in range(table.rowCount()):
        label = table.item(row, 0)
        value = table.item(row, 1)
        assert label is not None
        assert value is not None
        assert label.toolTip()
        assert label.toolTip() == value.toolTip()
        tooltips[label.text()] = label.toolTip()

    assert "SWR" in tooltips["2:1 bandwidth"]
    assert "azimuth cut" in tooltips["HPBW azimuth"]
    assert "20 log10" in tooltips["Axial ratio"]
    assert "heuristic" in tooltips["Co-pol CP gain"]
    assert "Cross-pol discrimination" in tooltips["Cross-pol discrimination"]
    assert "solver error" in tooltips["Pattern resolution"]

    translator.set_language(Language.SPANISH)
    view.retranslate()

    table = view._decision_table
    assert table.item(0, 0).text() != "2:1 bandwidth"
    assert table.item(0, 0).toolTip()
    assert table.item(0, 0).toolTip() == table.item(0, 1).toolTip()
