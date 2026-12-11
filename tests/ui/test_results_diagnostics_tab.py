# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Diagnostics-tab extraction behavior."""

from __future__ import annotations

from pytestqt.qtbot import QtBot

from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.widgets.results_diagnostics_tab import DiagnosticsTab


def test_diagnostics_tab_builds_and_retranslates(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    tab = DiagnosticsTab(translator)
    qtbot.addWidget(tab)

    assert tab._decision_table.columnCount() == 2
    assert tab._diagnostics.columnCount() == 3
    assert tab._confidence_topic.count() == 8
    assert tab._confidence_group.title()

    translator.set_language(Language.SPANISH)
    tab.retranslate()

    assert tab._diagnostics.horizontalHeaderItem(0) is not None
    assert tab._confidence_group.title() != "Design confidence"


def test_diagnostics_tab_handles_empty_context(qtbot: QtBot) -> None:
    tab = DiagnosticsTab(Translator(Language.ENGLISH))
    qtbot.addWidget(tab)

    tab.set_context(None, None, None)
    tab.refresh()

    assert tab._summary.text()
    assert tab._decision_group.isHidden() is True
    assert tab._confidence_evidence.text()
