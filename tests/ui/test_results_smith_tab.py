# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Smith-tab extraction behavior."""

from __future__ import annotations

from pytestqt.qtbot import QtBot

from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import DisplayUnits
from antennadesk.ui.widgets.results_smith_tab import SmithTab


def test_smith_tab_builds_controls_and_retranslates(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    tab = SmithTab(translator, DisplayUnits())
    qtbot.addWidget(tab)

    assert tab._smith_plane.count() == 0
    assert tab._smith_reset.text() == "Reset view"
    assert tab._smith_view.toolTip()

    translator.set_language(Language.SPANISH)
    tab.retranslate()

    assert tab._smith_reset.text() != "Reset view"
    assert tab._smith_view.toolTip()


def test_smith_tab_clears_without_result_and_exports_a_header(qtbot: QtBot) -> None:
    tab = SmithTab(Translator(Language.ENGLISH), DisplayUnits())
    qtbot.addWidget(tab)

    tab.set_result(None, target_frequency_hz=None)
    tab.refresh()

    assert not tab._smith_view.simulated_points()
    assert tab.csv_text().startswith("series,frequency_hz")


def test_smith_tab_measurement_selector_stays_explicit_when_empty(qtbot: QtBot) -> None:
    tab = SmithTab(Translator(Language.ENGLISH), DisplayUnits())
    qtbot.addWidget(tab)

    tab.set_measurements(())

    assert tab._smith_measurement.count() == 1
    assert tab._smith_measurement.currentData() is None
