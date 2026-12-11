# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Bands-tab extraction behavior."""

from __future__ import annotations

from datetime import UTC, datetime
from uuid import uuid4

from helpers import make_completed_result
from pytestqt.qtbot import QtBot

from antennadesk.domain.simulation.band_result import BandAnalysisResult, BandResult
from antennadesk.domain.simulation.bands import amateur_band_by_id
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.widgets.results_bands_tab import BandBar, BandsTab


def _analysis() -> BandAnalysisResult:
    result = make_completed_result()
    bands = tuple(
        BandResult(band, result)
        for band_id in ("40m", "20m")
        if (band := amateur_band_by_id(band_id)) is not None
    )
    return BandAnalysisResult(
        design_id=uuid4(),
        batch_id=uuid4(),
        created_at=datetime(2026, 12, 11, tzinfo=UTC),
        bands=bands,
    )


def test_bands_tab_populates_and_retranslates(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    tab = BandsTab(translator)
    qtbot.addWidget(tab)

    tab.set_analysis(_analysis())

    assert tab._bands_table.rowCount() == 2
    assert tab._bands_table.item(0, 0).text() == "40m"
    assert tab._bands_table.item(0, 7).text() == "Simulation completed"
    assert tab._bands_table.currentRow() == 0
    assert tab._bands_table.horizontalHeaderItem(1).text() != ""

    translator.set_language(Language.SPANISH)
    tab.retranslate()

    assert tab._bands_table.horizontalHeaderItem(0) is not None
    assert tab._bands_table.horizontalHeaderItem(0).text() != "Band"

    tab.set_analysis(None)

    assert tab._bands_table.rowCount() == 0


def test_bands_tab_emits_selection_and_activation(qtbot: QtBot) -> None:
    tab = BandsTab(Translator(Language.ENGLISH))
    qtbot.addWidget(tab)
    analysis = _analysis()
    tab.set_analysis(analysis)

    with qtbot.waitSignal(tab.band_selected, timeout=1_000) as selected:
        tab.select_row(1)

    assert selected.args[0] is analysis.bands[1]

    with qtbot.waitSignal(tab.band_activated, timeout=1_000) as activated:
        tab.on_band_double_clicked(tab._bands_table.item(0, 0))

    assert activated.args[0] is analysis.bands[0]


def test_band_bar_populates_and_syncs_current_band(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    bar = BandBar(translator)
    qtbot.addWidget(bar)
    analysis = _analysis()

    bar.set_bands(analysis.bands)

    assert bar._band_selector.count() == 2
    assert bar._band_selector.currentIndex() == 0
    assert bar._band_label.text() == "Band"

    bar.set_current_band(analysis.bands[1])

    assert bar._band_selector.currentIndex() == 1

    translator.set_language(Language.SPANISH)
    bar.retranslate()

    assert bar._band_label.text() != "Band"
    assert bar._band_selector.toolTip()

    bar.clear()

    assert bar._band_selector.count() == 0
