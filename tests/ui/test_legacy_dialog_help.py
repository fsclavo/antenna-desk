# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Help coverage for Estimate Dimensions and the legacy family dialogs."""

from __future__ import annotations

import pytest
from PySide6.QtWidgets import QFormLayout, QLabel, QWidget
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.ui.dialogs.design_from_frequency_dialog import (
    DesignFromFrequencyDialog,
)
from antennadesk.ui.dialogs.doublet_dialog import DoubletDialog
from antennadesk.ui.dialogs.g5rv_dialog import G5RVDialog
from antennadesk.ui.dialogs.zepp_dialog import ZeppDialog
from antennadesk.ui.dialogs.zs6bkw_dialog import ZS6BKWDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem

LEGACY_DIALOGS: tuple[type[QWidget], ...] = (
    G5RVDialog,
    ZS6BKWDialog,
    ZeppDialog,
    DoubletDialog,
)


def _assert_dialog_rows_have_help(dialog: QWidget) -> None:
    checked = 0
    for layout in dialog.findChildren(QFormLayout):
        for row in range(layout.rowCount()):
            label_item = layout.itemAt(row, QFormLayout.ItemRole.LabelRole)
            field_item = layout.itemAt(row, QFormLayout.ItemRole.FieldRole)
            label = label_item.widget() if label_item is not None else None
            if not isinstance(label, QLabel) or not label.objectName():
                continue
            assert label.toolTip(), (type(dialog).__name__, label.objectName())
            assert label.toolTip() != label.objectName()
            field = field_item.widget() if field_item is not None else None
            if field is not None:
                assert field.toolTip(), (type(dialog).__name__, label.objectName())
            checked += 1
    assert checked, type(dialog).__name__


@pytest.mark.parametrize("dialog_type", LEGACY_DIALOGS, ids=lambda item: item.__name__)
@pytest.mark.parametrize("language", [Language.ENGLISH, Language.SPANISH])
def test_legacy_dialog_rows_have_bilingual_help(
    qtbot: QtBot,
    dialog_type: type[QWidget],
    language: Language,
) -> None:
    dialog = dialog_type(Translator(language), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    _assert_dialog_rows_have_help(dialog)


@pytest.mark.parametrize("language", [Language.ENGLISH, Language.SPANISH])
def test_design_from_frequency_rows_have_bilingual_help(
    qtbot: QtBot,
    language: Language,
) -> None:
    translator = Translator(language)
    dialog = DesignFromFrequencyDialog(
        translator,
        UnitSystem.METRIC,
        initial_parameters=DipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            height_m=10.0,
        ),
    )
    qtbot.addWidget(dialog)
    dialog.retranslate()

    _assert_dialog_rows_have_help(dialog)
    assert dialog._estimate_button.toolTip()
    assert dialog._apply.toolTip()
    assert dialog._refine.toolTip()
    assert dialog._estimate_button.whatsThis() == dialog._estimate_button.toolTip()


def test_legacy_action_and_preset_help_is_wired(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    g5rv = G5RVDialog(translator, UnitSystem.METRIC)
    qtbot.addWidget(g5rv)
    assert g5rv._line_option.toolTip()
    assert g5rv._velocity.toolTip()

    zs6 = ZS6BKWDialog(translator, UnitSystem.METRIC)
    qtbot.addWidget(zs6)
    assert zs6._variant.toolTip()

    zepp = ZeppDialog(translator, UnitSystem.METRIC)
    qtbot.addWidget(zepp)
    assert zepp._start.toolTip()

    doublet = DoubletDialog(translator, UnitSystem.METRIC)
    qtbot.addWidget(doublet)
    assert doublet._line_impedance.toolTip()
    assert doublet._line_length.toolTip()
    assert doublet._line_velocity.toolTip()
    assert doublet._line_loss.toolTip()
