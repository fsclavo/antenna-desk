# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Dual-polarization Yagi dialog and embedded form behavior."""

from __future__ import annotations

import pytest
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.dual_polarization_yagi import (
    DUAL_POLARIZATION_DEFAULT_SPACING_FACTOR,
    DualPolarizationMode,
    DualPolarizationYagiParameters,
    dual_polarization_yagi_parameters,
)
from antennadesk.ui.dialogs.dual_polarization_yagi_dialog import (
    DualPolarizationYagiDialog,
)
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem


def _dialog(qtbot: QtBot, **kwargs: object) -> DualPolarizationYagiDialog:
    dialog = DualPolarizationYagiDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        **kwargs,  # type: ignore[arg-type]
    )
    qtbot.addWidget(dialog)
    return dialog


def _parameters() -> DualPolarizationYagiParameters:
    return dual_polarization_yagi_parameters(
        frequency_hz=145_000_000.0,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
    )


def test_dialog_builds_the_default_horizontal_mode(qtbot: QtBot) -> None:
    dialog = _dialog(qtbot)

    parameters = dialog.parameters()
    model = parameters.to_antenna()

    assert dialog.windowTitle() == "Dual-Polarization Yagi Generator"
    assert parameters.mode is DualPolarizationMode.H
    assert parameters.spacing_m == pytest.approx(
        DUAL_POLARIZATION_DEFAULT_SPACING_FACTOR * parameters.wavelength_m,
        abs=1e-3,
    )
    assert model.feed.wire_id == "H-element-2"
    assert model.sources == ()
    assert "V-element-2-left" in {wire.id for wire in model.wires}


def test_dialog_seeds_the_current_frequency_and_starting_spacing(qtbot: QtBot) -> None:
    dialog = _dialog(qtbot, frequency_hz=50_100_000.0)

    parameters = dialog.parameters()

    assert parameters.frequency_hz == pytest.approx(50_100_000.0)
    assert parameters.spacing_m == pytest.approx(
        DUAL_POLARIZATION_DEFAULT_SPACING_FACTOR * 299_792_458.0 / 50_100_000.0,
        abs=1e-3,
    )


def test_dialog_restores_existing_parameters(qtbot: QtBot) -> None:
    parameters = _parameters()
    dialog = _dialog(qtbot, parameters=parameters)

    restored = dialog.parameters()

    assert restored.mode is parameters.mode
    assert restored.spacing_m == pytest.approx(parameters.spacing_m, abs=1e-3)
    assert restored.yagi.frequency_hz == pytest.approx(parameters.yagi.frequency_hz)
    assert restored.yagi.height_m == pytest.approx(parameters.yagi.height_m, abs=1e-3)
    assert len(restored.yagi.elements) == len(parameters.yagi.elements)
    assert restored.yagi.elements[0].length_m == pytest.approx(
        parameters.yagi.elements[0].length_m,
        abs=1e-3,
    )


def test_custom_fields_are_enabled_only_in_custom_mode(qtbot: QtBot) -> None:
    dialog = _dialog(qtbot)
    form = dialog._dual_form

    assert form._custom_amplitude.isEnabled() is False
    form._mode.setCurrentIndex(form._mode.findData(DualPolarizationMode.CUSTOM.value))
    assert form._custom_amplitude.isEnabled() is True
    assert form._custom_phase.isEnabled() is True
    form._custom_amplitude.setValue(0.8)
    form._custom_phase.setValue(30.0)

    parameters = form.parameters()

    assert parameters.mode is DualPolarizationMode.CUSTOM
    assert parameters.custom_amplitude == pytest.approx(0.8)
    assert parameters.custom_phase_deg == pytest.approx(30.0)


def test_dialog_accepts_valid_parameters_and_retranslates(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    dialog = DualPolarizationYagiDialog(translator, UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    dialog._accept()
    accepted = dialog.result_parameters()
    assert accepted.mode is DualPolarizationMode.H

    translator.set_language(Language.SPANISH)
    dialog._dual_form.retranslate()
    assert dialog._dual_form._mode.itemText(0) == "Horizontal (puerto vertical abierto)"
    dialog._dual_form.set_unit_system(UnitSystem.IMPERIAL)
    assert dialog._dual_form.parameters().mode is DualPolarizationMode.H


def test_dual_form_preserves_the_spacing_when_switching_units(qtbot: QtBot) -> None:
    dialog = _dialog(qtbot)
    form = dialog._dual_form
    before_m = form._spacing_field.value_m()

    form.set_unit_system(UnitSystem.IMPERIAL)

    assert form._spacing_field.value_m() == pytest.approx(before_m, abs=1e-3)
    assert form._spacing.suffix().strip() in {"in", "ft"}
    form.set_unit_system(UnitSystem.METRIC)
    assert form._spacing_field.value_m() == pytest.approx(before_m, abs=1e-3)
