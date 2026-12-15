# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest
from PySide6.QtWidgets import QFormLayout, QLabel, QMessageBox
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.load import ParallelLoad, SeriesLoad
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.trapped_vertical import (
    TrappedVerticalPreset,
)
from antennadesk.domain.environment.ground import GroundKind
from antennadesk.ui.dialogs.trapped_vertical_dialog import TrappedVerticalDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem, radius_from_m


def _dialog(
    language: Language = Language.ENGLISH,
    unit_system: UnitSystem = UnitSystem.METRIC,
    **kwargs: object,
) -> TrappedVerticalDialog:
    return TrappedVerticalDialog(Translator(language), unit_system, **kwargs)


def test_trapped_vertical_dialog_builds_the_two_band_preset(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    parameters = dialog.parameters()

    assert dialog.windowTitle() == "Trapped Vertical Generator"
    assert form._preset.currentData() == TrappedVerticalPreset.TWO_BAND_40_20.value
    assert form._bands.text() == "7.100, 14.200"
    assert parameters.band_frequencies_hz == pytest.approx((7_100_000.0, 14_200_000.0))
    assert form._trap_table.rowCount() == 1
    assert form._radial_table.rowCount() == 2
    assert form._ground.currentData() == GroundKind.FINITE.value
    assert form._material.currentData().name == "aluminum"
    assert len(parameters.to_antenna().wires) == 5
    assert len(parameters.to_antenna().loads) == 1
    assert "radiator 7.100" in form._geometry.text()
    assert form._starting_state.pristine is True
    assert form._remove_trap.isEnabled() is False
    assert form._remove_radial.isEnabled() is True


def test_trapped_vertical_dialog_switches_preset_and_preserves_installation(
    qtbot: QtBot,
) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    form._material.setCurrentIndex(form._material.findData(COPPER))
    form._radius.setValue(radius_from_m(0.002, UnitSystem.METRIC))
    form._ground.setCurrentIndex(form._ground.findData(GroundKind.PERFECT.value))

    form._preset.setCurrentIndex(
        form._preset.findData(TrappedVerticalPreset.FOUR_BAND_40_20_15_10.value)
    )

    parameters = form.parameters()
    assert parameters.band_frequencies_hz == pytest.approx(
        (7_100_000.0, 14_200_000.0, 21_200_000.0, 28_500_000.0)
    )
    assert parameters.radiator_height_m == pytest.approx(8.3)
    assert parameters.base_height_m == pytest.approx(10.5 / 2**0.5, abs=0.002)
    assert parameters.traps[0].inductance_h == pytest.approx(5.1e-6)
    assert parameters.traps[0].capacitance_f == pytest.approx(25e-12)
    assert parameters.radial_groups[0].length_m == pytest.approx(10.5)
    assert parameters.radial_groups[0].droop_deg == pytest.approx(45.0)
    assert parameters.material is COPPER
    assert parameters.wire_radius_m == pytest.approx(0.002, abs=1e-5)
    assert parameters.ground.kind.value == "perfect"
    assert form._starting_state.pristine is True


def test_trapped_vertical_tables_add_edit_and_remove_rows(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form

    form._add_trap_row()
    assert form._trap_table.rowCount() == 2
    assert form._add_trap.isEnabled() is True
    form._add_radial_row()
    assert form._radial_table.rowCount() == 3
    form._trap_table.item(0, 0).setText("4.0")
    form._trap_table.item(1, 1).setText("8.0")
    form._trap_table.item(1, 2).setText("20.0")
    form._trap_table.item(1, 3).setText("0.5")
    form._radial_table.item(2, 4).setText("21.200")
    parameters = form.parameters()
    assert len(parameters.traps) == 2
    assert parameters.traps[0].position_m == pytest.approx(4.0)
    assert parameters.traps[1].inductance_h == pytest.approx(8.0e-6)
    assert parameters.traps[1].capacitance_f == pytest.approx(20.0e-12)
    assert parameters.traps[1].resistance_ohm == pytest.approx(0.5)
    assert len(parameters.radial_groups) == 3
    assert parameters.radial_groups[2].band_frequency_hz == pytest.approx(21_200_000.0)

    form._trap_table.setCurrentCell(1, 0)
    form._remove_trap_row()
    assert form._trap_table.rowCount() == 1
    assert form._remove_trap.isEnabled() is False
    form._radial_table.setCurrentCell(2, 0)
    form._remove_radial_row()
    assert form._radial_table.rowCount() == 2


def test_trapped_vertical_optional_top_hat_and_coil_controls(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form

    assert form._top_hat_radius.isEnabled() is False
    assert form._coil_offset.isEnabled() is False
    form._top_hat_enabled.setChecked(True)
    form._coil_enabled.setChecked(True)
    form._top_hat_radius_field.configure(0.75)
    form._top_hat_wire_count.setValue(4)
    form._coil_offset_field.configure(1.0)
    form._coil_inductance.setValue(12.0)
    form._coil_resistance.setValue(0.4)

    parameters = form.parameters()
    assert parameters.top_hat_enabled is True
    assert parameters.top_hat_radius_m == pytest.approx(0.75)
    assert parameters.top_hat_wire_count == 4
    assert parameters.loading_coil_enabled is True
    assert parameters.loading_coil_offset_m == pytest.approx(1.0)
    assert parameters.loading_coil_inductance_h == pytest.approx(12e-6)
    assert parameters.loading_coil_resistance_ohm == pytest.approx(0.4)
    model = parameters.to_antenna()
    assert len(model.wires) == 9
    assert sum(isinstance(load, ParallelLoad) for load in model.loads) == 1
    assert sum(isinstance(load, SeriesLoad) for load in model.loads) == 1
    assert form._top_hat_radius.isEnabled() is True
    assert form._coil_offset.isEnabled() is True


def test_trapped_vertical_form_preserves_physical_lengths_across_units(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    form._base_height_field.configure(2.5)
    form._radiator_height_field.configure(7.2)
    before = form.parameters()

    form.set_unit_system(UnitSystem.IMPERIAL)

    after = form.parameters()
    assert form._radiator_height.suffix().strip() == "ft"
    assert after.radiator_height_m == pytest.approx(before.radiator_height_m, abs=0.002)
    assert after.base_height_m == pytest.approx(before.base_height_m, abs=0.002)
    assert after.traps[0].position_m == pytest.approx(before.traps[0].position_m, abs=0.002)
    assert after.radial_groups[1].length_m == pytest.approx(
        before.radial_groups[1].length_m, abs=0.002
    )
    form.set_unit_system(UnitSystem.METRIC)
    assert form._radiator_height.suffix().strip() == "m"
    restored = form.parameters()
    assert restored.traps[0].position_m == pytest.approx(before.traps[0].position_m, abs=0.002)


def test_trapped_vertical_dialog_retranslates_labels_headers_and_help(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    dialog = TrappedVerticalDialog(translator, UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form

    spanish = Translator(Language.SPANISH)
    translator.set_language(Language.SPANISH)
    form.retranslate()

    labels = [label.text() for label in form.findChildren(QLabel)]
    assert spanish.t("trapped_vertical.radiator_height") in labels
    assert form._starting.text() == spanish.t("trapped_vertical.load_reference")
    assert form._add_trap.text() == spanish.t("trapped_vertical.add_trap")
    assert form._remove_radial.text() == spanish.t("trapped_vertical.remove_radial")
    assert form._top_hat_enabled.text() == spanish.t("trapped_vertical.top_hat_enabled")
    assert (
        form._trap_table.horizontalHeaderItem(0)
        .text()
        .startswith(spanish.t("trapped_vertical.trap_position"))
    )
    assert (
        form._radial_table.horizontalHeaderItem(4)
        .text()
        .startswith(spanish.t("trapped_vertical.radial_band"))
    )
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
    for control in (
        form._starting,
        form._add_trap,
        form._remove_trap,
        form._add_radial,
        form._remove_radial,
        form._top_hat_enabled,
        form._coil_enabled,
    ):
        assert control.toolTip()


def test_trapped_vertical_dialog_accepts_valid_parameters_and_requires_accept(
    qtbot: QtBot,
) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    expected = dialog.parameters()

    with pytest.raises(ValueError):
        dialog.result_parameters()
    dialog._accept()

    assert dialog.result_parameters() == expected


def test_trapped_vertical_dialog_reports_spanish_validation_error(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    dialog = _dialog(Language.SPANISH)
    qtbot.addWidget(dialog)
    dialog._form._trap_table.item(0, 0).setText("50.0")
    messages: list[str] = []
    monkeypatch.setattr(
        QMessageBox,
        "critical",
        lambda *args, **kwargs: messages.append(args[2]) or QMessageBox.StandardButton.Ok,
    )

    dialog._accept()

    assert messages
    assert "trampa" in messages[0].lower()
    assert "parte superior del radiador" in messages[0].lower()
    with pytest.raises(ValueError):
        dialog.result_parameters()


def test_trapped_vertical_dialog_rejects_invalid_band_text_in_spanish(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    dialog = _dialog(Language.SPANISH)
    qtbot.addWidget(dialog)
    dialog._form._bands.setText("7.1, abc")
    messages: list[str] = []
    monkeypatch.setattr(
        QMessageBox,
        "critical",
        lambda *args, **kwargs: messages.append(args[2]) or QMessageBox.StandardButton.Ok,
    )

    dialog._accept()

    assert messages
    assert "frecuencias de banda" in messages[0].lower()
    assert "numéricos" in messages[0].lower()
