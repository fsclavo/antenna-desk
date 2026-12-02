# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Dual-polarization Yagi dialog and embedded form behavior."""

from __future__ import annotations

import pytest
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.dual_polarization_yagi import (
    DUAL_POLARIZATION_DEFAULT_SPACING_FACTOR,
    DualPolarizationFeedMode,
    DualPolarizationMode,
    DualPolarizationYagiParameters,
    dual_polarization_yagi_parameters,
)
from antennadesk.domain.antennas.matching_network import PiNetwork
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


def _hybrid_parameters() -> DualPolarizationYagiParameters:
    from antennadesk.domain.antennas.dual_polarization_yagi import (
        DualPolarizationFeed,
    )

    return dual_polarization_yagi_parameters(
        frequency_hz=145_000_000.0,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
        feed=DualPolarizationFeed(
            mode=DualPolarizationFeedMode.BRANCH_LINE_HYBRID,
            feed_line_lengths_m=(0.4, 0.6),
        ),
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


def test_hybrid_controls_require_cp_mode_and_build_the_feed(qtbot: QtBot) -> None:
    dialog = _dialog(qtbot)
    form = dialog._dual_form

    assert form._feed_mode.isEnabled() is False
    assert form._hybrid_group.isHidden() is True

    form._mode.setCurrentIndex(form._mode.findData(DualPolarizationMode.LHCP.value))
    assert form._feed_mode.isEnabled() is True
    form._feed_mode.setCurrentIndex(
        form._feed_mode.findData(DualPolarizationFeedMode.BRANCH_LINE_HYBRID.value)
    )
    assert form._hybrid_group.isHidden() is False
    form._hybrid_design_frequency.setValue(146.0)
    form._hybrid_z0.setValue(75.0)
    form._branch_loss.setValue(0.2)
    form._branch_length_tolerance.setValue(1.0)
    form._branch_impedance_tolerance.setValue(2.0)
    form._feed_line_h_field.configure(0.4)
    form._feed_line_v_field.configure(0.6)
    form._feed_line_velocity.setValue(0.8)
    form._feed_line_loss.setValue(1.5)
    form._port_matching_networks[0] = PiNetwork(series_inductance_h=1e-6)
    form._port_transformer_fields[1].setValue(1.5)

    parameters = form.parameters()

    assert parameters.uses_hybrid_feed
    assert parameters.feed.mode is DualPolarizationFeedMode.BRANCH_LINE_HYBRID
    assert parameters.feed.design_frequency_hz == pytest.approx(146_000_000.0)
    assert parameters.feed.characteristic_impedance_ohm == pytest.approx(75.0)
    assert parameters.feed.feed_line_lengths_m == pytest.approx((0.4, 0.6))
    assert parameters.feed.branch_length_tolerance_pct == pytest.approx(1.0)
    assert parameters.feed.branch_impedance_tolerance_pct == pytest.approx(2.0)
    assert parameters.feed.feed_line_velocity_factor == pytest.approx(0.8)
    assert form._tolerance_summary.isHidden() is False
    assert "corners" in form._tolerance_summary.text()
    assert parameters.feed.level_matching_networks[0] is not None
    assert parameters.feed.level_transformer_ratios == pytest.approx((1.0, 1.5))
    assert len(parameters.to_antenna().effective_sources) == 2


def test_switching_out_of_cp_mode_falls_back_to_ideal_feed(qtbot: QtBot) -> None:
    dialog = _dialog(qtbot, parameters=_hybrid_parameters())
    form = dialog._dual_form

    assert form._feed_mode.currentData() == DualPolarizationFeedMode.BRANCH_LINE_HYBRID.value

    form._mode.setCurrentIndex(form._mode.findData(DualPolarizationMode.H.value))

    assert form._feed_mode.currentData() == DualPolarizationFeedMode.IDEAL.value
    assert form._hybrid_group.isHidden() is True
    assert form._tolerance_summary.isHidden() is True
    parameters = form.parameters()
    assert parameters.uses_hybrid_feed is False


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
