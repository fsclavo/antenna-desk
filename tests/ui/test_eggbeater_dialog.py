# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import math

import pytest
from PySide6.QtWidgets import QFormLayout, QLabel, QMessageBox
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.eggbeater import (
    CEBIK_TURNSTILE_REFERENCE_HEIGHT_M,
    EggbeaterPreset,
    EggbeaterVariant,
)
from antennadesk.domain.antennas.materials import ALUMINUM, COPPER
from antennadesk.domain.environment.ground import GroundKind
from antennadesk.ui.dialogs.eggbeater_dialog import EggbeaterDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem, radius_from_m


def _dialog(
    language: Language = Language.ENGLISH,
    unit_system: UnitSystem = UnitSystem.METRIC,
    **kwargs: object,
) -> EggbeaterDialog:
    return EggbeaterDialog(Translator(language), unit_system, **kwargs)


def test_eggbeater_dialog_builds_the_70cm_preset(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    parameters = dialog.parameters()

    assert dialog.windowTitle() == "Eggbeater / Turnstile Generator"
    assert form._variant.currentData() == EggbeaterVariant.EGGBEATER.value
    assert form._preset.currentData() == EggbeaterPreset.EGGBEATER_70CM_M2.value
    assert parameters.frequency_hz == pytest.approx(432_000_000.0)
    assert parameters.loop_circumference_m == pytest.approx(0.739775, abs=0.001)
    assert parameters.reflector_enabled is True
    assert parameters.reflector_radial_count == 8
    assert parameters.reflector_radial_length_m == pytest.approx(0.2286, abs=0.001)
    assert parameters.reflector_spacing_m == pytest.approx(0.0889, abs=0.001)
    assert parameters.ideal_source_phase_deg == pytest.approx(-90.0)
    assert parameters.crossing_separation_m == pytest.approx(0.005, abs=0.001)
    assert parameters.material is COPPER
    assert parameters.ground.kind is GroundKind.FINITE
    assert len(parameters.to_antenna().wires) == 40
    assert form._loop_length.isHidden() is False
    assert form._dipole_length.isHidden() is True
    assert form._reflector_enabled.isHidden() is False
    assert form._reflector_radial_count.isEnabled() is True
    assert form._geometry.text()
    assert "432.000" in form._geometry.text()
    assert form._starting_state.pristine is True


def test_eggbeater_dialog_switches_presets_and_variant_preserving_installation(
    qtbot: QtBot,
) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    form._material.setCurrentIndex(form._material.findData(ALUMINUM))
    form._radius.setValue(radius_from_m(0.002, UnitSystem.METRIC))
    form._ground.setCurrentIndex(form._ground.findData(GroundKind.PERFECT.value))

    form._preset.setCurrentIndex(form._preset.findData(EggbeaterPreset.EGGBEATER_2M_M2.value))
    two_m = form.parameters()
    assert two_m.variant is EggbeaterVariant.EGGBEATER
    assert two_m.frequency_hz == pytest.approx(145_000_000.0)
    assert two_m.loop_circumference_m == pytest.approx(math.pi * 0.7112, abs=0.001)
    assert two_m.reflector_radial_length_m == pytest.approx(0.508, abs=0.001)
    assert two_m.reflector_spacing_m == pytest.approx(0.254, abs=0.001)
    assert two_m.material is ALUMINUM
    assert two_m.wire_radius_m == pytest.approx(0.002, abs=1e-5)
    assert two_m.ground.kind is GroundKind.PERFECT

    form._preset.setCurrentIndex(form._preset.findData(EggbeaterPreset.TURNSTILE_6M_CEBIK.value))
    turnstile = form.parameters()
    assert turnstile.variant is EggbeaterVariant.TURNSTILE
    assert turnstile.frequency_hz == pytest.approx(50_500_000.0)
    assert turnstile.dipole_length_m == pytest.approx(111.6 * 0.0254, abs=0.001)
    assert turnstile.height_m == pytest.approx(CEBIK_TURNSTILE_REFERENCE_HEIGHT_M, abs=0.001)
    assert turnstile.crossing_separation_m == pytest.approx(
        0.005 * turnstile.wavelength_m, abs=0.001
    )
    assert turnstile.phase_line_impedance_ohm == pytest.approx(70.0)
    assert turnstile.phase_line_velocity_factor == pytest.approx(1.0)
    assert turnstile.phase_line_electrical_length_deg == pytest.approx(90.0)
    assert turnstile.reflector_enabled is False
    assert turnstile.material is ALUMINUM
    assert turnstile.ground.kind is GroundKind.PERFECT
    model = turnstile.to_antenna()
    assert len(model.wires) == 2
    assert len(model.transmission_lines) == 1
    assert form._loop_length.isHidden() is True
    assert form._dipole_length.isHidden() is False
    assert form._reflector_enabled.isHidden() is True
    assert form._starting_state.pristine is True

    form._variant.setCurrentIndex(form._variant.findData(EggbeaterVariant.EGGBEATER.value))
    back = form.parameters()
    assert back.variant is EggbeaterVariant.EGGBEATER
    assert back.frequency_hz == pytest.approx(50_500_000.0)
    assert form._reflector_enabled.isHidden() is False


def test_eggbeater_variant_switch_uses_the_same_frequency_layout(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    form._variant.setCurrentIndex(form._variant.findData(EggbeaterVariant.TURNSTILE.value))
    turnstile = form.parameters()

    assert turnstile.variant is EggbeaterVariant.TURNSTILE
    assert turnstile.frequency_hz == pytest.approx(432_000_000.0)
    assert form._preset.currentData() == EggbeaterPreset.TURNSTILE_6M_CEBIK.value
    assert turnstile.height_m == pytest.approx(
        CEBIK_TURNSTILE_REFERENCE_HEIGHT_M * 50.5 / 432.0, abs=0.001
    )
    assert turnstile.dipole_length_m == pytest.approx(111.6 * 0.0254 * 50.5 / 432.0, abs=0.001)
    assert len(turnstile.to_antenna().transmission_lines) == 1

    form._variant.setCurrentIndex(form._variant.findData(EggbeaterVariant.EGGBEATER.value))
    eggbeater = form.parameters()
    assert eggbeater.variant is EggbeaterVariant.EGGBEATER
    assert eggbeater.frequency_hz == pytest.approx(432_000_000.0)
    assert eggbeater.loop_circumference_m == pytest.approx(0.739775, abs=0.001)
    assert eggbeater.reflector_enabled is True
    assert len(eggbeater.to_antenna().wires) == 40


def test_eggbeater_form_preserves_physical_lengths_across_units(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    form._height_field.configure(2.5)
    form._loop_length_field.configure(0.74)
    form._crossing_separation_field.configure(0.006)
    form._reflector_radial_length_field.configure(0.23)
    form._reflector_spacing_field.configure(0.09)
    before = form.parameters()

    form.set_unit_system(UnitSystem.IMPERIAL)

    after = form.parameters()
    assert form._height.suffix().strip() == "ft"
    assert after.height_m == pytest.approx(before.height_m, abs=0.002)
    assert after.loop_circumference_m == pytest.approx(before.loop_circumference_m, abs=0.002)
    assert after.crossing_separation_m == pytest.approx(before.crossing_separation_m, abs=0.002)
    assert after.reflector_radial_length_m == pytest.approx(
        before.reflector_radial_length_m, abs=0.002
    )
    assert after.reflector_spacing_m == pytest.approx(before.reflector_spacing_m, abs=0.002)
    assert after.wire_radius_m == pytest.approx(before.wire_radius_m, abs=0.002)
    assert after.reflector_wire_radius_m == pytest.approx(before.reflector_wire_radius_m, abs=0.002)
    form.set_unit_system(UnitSystem.METRIC)
    restored = form.parameters()
    assert restored.loop_circumference_m == pytest.approx(before.loop_circumference_m, abs=0.002)


def test_eggbeater_dialog_retranslates_labels_buttons_and_help(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    dialog = EggbeaterDialog(translator, UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form

    spanish = Translator(Language.SPANISH)
    translator.set_language(Language.SPANISH)
    form.retranslate()

    labels = [label.text() for label in form.findChildren(QLabel)]
    assert spanish.t("eggbeater.loop_circumference") in labels
    assert form._starting.text() == spanish.t("eggbeater.load_reference")
    assert form._variant.itemText(1) == spanish.t("eggbeater.variant.turnstile")
    assert form._preset.itemText(2) == spanish.t("eggbeater.preset.turnstile_6m_cebik")
    assert form._material.itemText(0) == spanish.t("material.copper")
    checked = 0
    for layout in form.findChildren(QFormLayout):
        for row in range(layout.rowCount()):
            label_item = layout.itemAt(row, QFormLayout.ItemRole.LabelRole)
            field_item = layout.itemAt(row, QFormLayout.ItemRole.FieldRole)
            label = label_item.widget() if label_item is not None else None
            if not isinstance(label, QLabel) or not label.objectName():
                continue
            assert label.toolTip(), label.objectName()
            assert label.whatsThis() == label.toolTip()
            assert label.accessibleDescription() == label.toolTip()
            field = field_item.widget() if field_item is not None else None
            if field is not None:
                assert field.toolTip()
                assert field.whatsThis() == field.toolTip()
                assert field.accessibleDescription() == field.toolTip()
            checked += 1
    assert checked
    assert form._starting.toolTip()


def test_eggbeater_dialog_accepts_valid_parameters_and_requires_accept(
    qtbot: QtBot,
) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    expected = dialog.parameters()

    with pytest.raises(ValueError):
        dialog.result_parameters()
    dialog._accept()

    assert dialog.result_parameters() == expected


def test_eggbeater_dialog_reports_spanish_validation_error(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    dialog = _dialog(Language.SPANISH)
    qtbot.addWidget(dialog)
    form = dialog._form
    form._reflector_spacing_field.configure(form._height_field.value_m() + 0.1)
    messages: list[str] = []
    monkeypatch.setattr(
        QMessageBox,
        "critical",
        lambda *args, **kwargs: messages.append(args[2]) or QMessageBox.StandardButton.Ok,
    )

    dialog._accept()

    assert messages
    assert "separación del reflector" in messages[0].lower()
    with pytest.raises(ValueError):
        dialog.result_parameters()
