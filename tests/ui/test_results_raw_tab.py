# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Raw-tab extraction behavior and help labels."""

from __future__ import annotations

from pytestqt.qtbot import QtBot

from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.widgets.results_raw_tab import RawTab


def test_raw_tab_renders_and_clears_both_views(qtbot: QtBot) -> None:
    tab = RawTab(Translator(Language.ENGLISH))
    qtbot.addWidget(tab)

    tab.set_raw("input deck", "solver output")

    assert tab.input_view.toPlainText() == "input deck"
    assert tab.output_view.toPlainText() == "solver output"

    tab.clear()

    assert tab.input_view.toPlainText() == ""
    assert tab.output_view.toPlainText() == ""


def test_raw_tab_retranslates_labels_and_accessibility(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    tab = RawTab(translator)
    qtbot.addWidget(tab)

    assert tab.tabs.tabText(0) == "Input deck"
    assert tab.tabs.tabText(1) == "Output"
    assert tab.tabs.accessibleDescription()

    translator.set_language(Language.SPANISH)
    tab.retranslate()

    assert tab.tabs.tabText(0) == "Deck de entrada"
    assert tab.tabs.tabText(1) == "Salida"
    assert tab.tabs.accessibleDescription()
