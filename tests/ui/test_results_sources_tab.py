# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Sources tab extraction: table, note, and bilingual headers."""

from __future__ import annotations

from dataclasses import replace

from helpers import make_completed_result
from pytestqt.qtbot import QtBot

from antennadesk.domain.simulation.result import SourceResult
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.widgets.results_sources_tab import SourcesTab


def _frequency():
    base = make_completed_result().frequencies[0]
    return replace(
        base,
        source_results=(
            SourceResult(
                wire_id="driven",
                offset_m=10.0,
                tag=1,
                segment=5,
                amplitude=1.0,
                phase_deg=0.0,
                voltage_v=complex(1.0, 0.0),
                current_a=complex(0.01, -0.02),
                impedance_ohm=complex(70.0, -10.0),
                power_w=0.001,
            ),
            SourceResult(
                wire_id="second",
                offset_m=0.0,
                tag=2,
                segment=4,
                amplitude=0.5,
                phase_deg=90.0,
                voltage_v=complex(0.0, 0.5),
                current_a=complex(0.005, 0.001),
                impedance_ohm=complex(40.0, 20.0),
                power_w=-0.0002,
            ),
        ),
    )


def test_sources_tab_populates_and_clears_the_table(qtbot: QtBot) -> None:
    tab = SourcesTab(Translator(Language.ENGLISH))
    qtbot.addWidget(tab)

    assert tab.set_frequencies((_frequency(),)) is True

    assert tab._table.rowCount() == 2
    assert tab._table.horizontalHeaderItem(1).text() == "Source"
    assert tab._table.item(0, 1).text() == "S1"
    assert tab._table.item(1, 1).text() == "S2"
    assert tab._table.item(1, 7).text() == "-0.000200"
    assert tab._note.text()

    assert tab.set_frequencies(()) is False
    assert tab._table.rowCount() == 0


def test_sources_tab_retranslates_headers_and_help(qtbot: QtBot) -> None:
    tab = SourcesTab(Translator(Language.SPANISH))
    qtbot.addWidget(tab)

    tab.set_frequencies((_frequency(),))

    assert tab._table.horizontalHeaderItem(0).text() == "Frecuencia (MHz)"
    assert tab._table.horizontalHeaderItem(1).text() == "Fuente"
    assert tab._table.horizontalHeader().toolTip()
    assert tab._table.horizontalHeader().accessibleDescription()
