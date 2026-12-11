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
