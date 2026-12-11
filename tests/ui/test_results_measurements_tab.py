# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Measurements-tab extraction behavior."""

from __future__ import annotations

from pytestqt.qtbot import QtBot

from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.widgets.results_measurements_tab import MeasurementsTab


def test_measurements_tab_builds_and_retranslates(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    tab = MeasurementsTab(translator)
    qtbot.addWidget(tab)

    assert tab._measurement_metric.count() == 4
    assert tab._measurement_table.columnCount() == 8
    assert tab._uncertainty_group.isHidden() is True
    assert tab._measurement_edit.text() == "Edit..."

    translator.set_language(Language.SPANISH)
    tab.retranslate()

    assert tab._measurement_edit.text() != "Edit..."
    assert tab._measurement_table.horizontalHeaderItem(0) is not None


def test_measurements_tab_handles_the_empty_state(qtbot: QtBot) -> None:
    tab = MeasurementsTab(Translator(Language.ENGLISH))
    qtbot.addWidget(tab)

    tab.set_result(None)
    tab.set_measurements(())
    tab.refresh()

    assert tab._measurement_table.rowCount() == 0
    assert tab._uncertainty_group.isHidden() is True
    assert tab._measurement_compare.isEnabled() is False
