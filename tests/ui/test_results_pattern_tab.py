# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Pattern-tab extraction behavior."""

from __future__ import annotations

from dataclasses import replace

from helpers import make_completed_result
from PySide6.QtWidgets import QWidget
from pytestqt.qtbot import QtBot

from antennadesk.domain.simulation.band_result import BandResult
from antennadesk.domain.simulation.bands import amateur_band_by_id
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.widgets.results_pattern_tab import PatternTab


def test_pattern_tab_builds_and_retranslates(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    tab = PatternTab(translator)
    qtbot.addWidget(tab)

    assert isinstance(tab, QWidget)
    assert tab._pattern_frequency.count() == 0
    assert tab._pattern_metric.count() == 3
    assert tab._pattern_scale.count() == 5
    assert tab._pattern_view_tabs.count() == 3
    assert tab._pattern_view_tabs.tabText(0) == "Cuts"

    translator.set_language(Language.SPANISH)
    tab.retranslate()

    assert tab._pattern_frequency_label.text() != "Frequency"
    assert tab._pattern_view_tabs.tabText(0) != "Cuts"
    assert tab._pattern_view_tabs.accessibleDescription()
    for polar in (tab._azimuth_polar, tab._elevation_polar):
        assert polar.accessibleName() == "Patrón de radiación polar"
        assert polar.toolTip()
        assert polar.whatsThis() == polar.toolTip()
        assert polar.accessibleDescription() == polar.toolTip()


def test_pattern_tab_populates_the_selector_and_renders(qtbot: QtBot) -> None:
    tab = PatternTab(Translator(Language.ENGLISH))
    qtbot.addWidget(tab)
    base = make_completed_result()
    first = base.frequencies[0]
    second = replace(first, frequency_hz=14_100_000.0)

    tab.set_result(base, ((None, first), (None, second)))

    assert tab._pattern_frequency.count() == 2
    assert tab._pattern_frequency.itemText(0) == "7.1 MHz (40m)"
    assert tab.selected_frequency() is first

    with qtbot.waitSignal(tab.selection_changed, timeout=1_000):
        tab._pattern_frequency.setCurrentIndex(1)

    assert tab.selected_frequency() is second

    tab.refresh()

    assert tab._azimuth_plot.listDataItems()
    assert tab._elevation_plot.listDataItems()
    assert tab._pattern_3d._points


def test_pattern_tab_requests_a_band_change(qtbot: QtBot) -> None:
    tab = PatternTab(Translator(Language.ENGLISH))
    qtbot.addWidget(tab)
    band = amateur_band_by_id("40m")
    assert band is not None
    band_result = BandResult(band, make_completed_result())
    base = make_completed_result()
    band_frequency = band_result.result.frequencies[0]
    base_frequency = base.frequencies[0]

    tab.set_result(base, ((band_result, band_frequency), (None, base_frequency)))

    assert tab._pattern_frequency.currentIndex() == 1
    with qtbot.waitSignal(tab.band_requested, timeout=1_000) as requested:
        tab._pattern_frequency.setCurrentIndex(0)

    assert requested.args[0] is band_result
