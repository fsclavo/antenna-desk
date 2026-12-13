# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Cobweb form, dialog, and vertical-plane geometry behavior."""

from __future__ import annotations

from dataclasses import replace

import pytest
from PySide6.QtWidgets import QLabel
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.cobweb import (
    COBWEB_REFERENCE_FEED_OFFSET_M,
    COBWEB_REFERENCE_HEIGHT_M,
    COBWEB_REFERENCE_TRANSFORMER_RATIO,
    G3TXQ_COBWEB_BANDS,
    CobwebBand,
    CobwebParameters,
)
from antennadesk.ui.dialogs.cobweb_dialog import CobwebDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem
from antennadesk.ui.widgets.cobweb_form import CobwebForm


def _form(qtbot: QtBot) -> CobwebForm:
    form = CobwebForm(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(form)
    return form


def test_form_starts_from_the_published_five_band_table(qtbot: QtBot) -> None:
    form = _form(qtbot)

    parameters = form.parameters()

    assert parameters == CobwebParameters()
    assert len(parameters.bands) == 5
    assert parameters.height_m == pytest.approx(7.62)
    assert parameters.transformer_ratio == pytest.approx(0.25)
    assert parameters.feed_offset_m == pytest.approx(COBWEB_REFERENCE_FEED_OFFSET_M)

    wire = parameters.to_antenna().wire_by_id("cobweb-20m-upper-1")
    assert wire is not None
    assert wire.start.z_m == pytest.approx(COBWEB_REFERENCE_HEIGHT_M)
    assert wire.end.z_m > wire.start.z_m


def test_form_round_trips_a_loaded_design_with_one_band(qtbot: QtBot) -> None:
    form = _form(qtbot)
    loaded = replace(
        CobwebParameters(bands=G3TXQ_COBWEB_BANDS[:1]),
        height_m=6.5,
        azimuth_deg=37.0,
        transformer_ratio=0.125,
        feed_offset_m=0.8,
    )

    form.set_parameters(loaded)

    assert form.parameters() == loaded


def test_editing_a_band_scales_the_corner_and_keeps_a_positive_tip_gap(
    qtbot: QtBot,
) -> None:
    form = _form(qtbot)
    before = form.parameters()
    before_band = before.bands[0]
    before_ratio = before_band.center_to_corner_m / before_band.half_length_m
    row = form._band_rows[0]

    row.half_field.set_value_m(before_band.half_length_m * 0.9)
    updated = form.parameters().bands[0]

    assert updated.half_length_m == pytest.approx(before_band.half_length_m * 0.9, rel=1e-3)
    assert updated.center_to_corner_m / updated.half_length_m == pytest.approx(before_ratio)
    assert updated.tip_gap_m(before.minimum_tip_gap_m) > 0.0


def test_load_g3txq_restores_the_reference_geometry_and_feed(qtbot: QtBot) -> None:
    form = _form(qtbot)
    form.set_parameters(
        CobwebParameters(
            bands=(CobwebBand("custom", 21_000_000.0, 3.0, 1.0),),
            height_m=12.0,
            transformer_ratio=1.0,
        )
    )
    form.load_g3txq()

    restored = form.parameters()

    assert restored.bands == G3TXQ_COBWEB_BANDS
    assert restored.height_m == pytest.approx(COBWEB_REFERENCE_HEIGHT_M)
    assert restored.transformer_ratio == pytest.approx(COBWEB_REFERENCE_TRANSFORMER_RATIO)
    assert restored.feed_offset_m == pytest.approx(COBWEB_REFERENCE_FEED_OFFSET_M)


def test_form_units_preserve_the_geometry(qtbot: QtBot) -> None:
    form = _form(qtbot)
    before = form.parameters()

    form.set_unit_system(UnitSystem.IMPERIAL)

    after = form.parameters()
    assert after.bands == before.bands
    assert after.height_m == pytest.approx(before.height_m)
    assert form._height.suffix().strip() == "ft"
    assert form._wire_radius.suffix().strip() == "in"


def test_form_has_bilingual_help_for_band_and_feed_fields(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    form = CobwebForm(translator, UnitSystem.METRIC)
    qtbot.addWidget(form)
    labels = {label.objectName(): label for label in form.findChildren(QLabel)}

    assert "wire length on each side" in labels["cobweb.half_length"].toolTip()
    assert "common balun feed node" in labels["cobweb.feed_offset"].toolTip()
    assert "G3TXQ" in form._load_published.toolTip()

    translator.set_language(Language.SPANISH)
    form.retranslate()

    assert "Largo de hilo publicado" in labels["cobweb.half_length"].toolTip()


def test_dialog_returns_first_class_parameters(qtbot: QtBot) -> None:
    dialog = CobwebDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    assert dialog.notes
    assert isinstance(dialog.parameters(), CobwebParameters)
    dialog._accept()
    assert dialog.result_parameters() == CobwebParameters()
