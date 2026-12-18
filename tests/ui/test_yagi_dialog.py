# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest
from PySide6.QtWidgets import QHeaderView
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters, nbs_five_element
from antennadesk.ui.dialogs.yagi_dialog import YagiDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem, radius_from_m
from antennadesk.ui.widgets.yagi_form import YAGI_DEFAULT_FREQUENCY_HZ


def test_yagi_dialog_states_that_boom_correction_is_not_modeled(
    qtbot: QtBot,
) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    assert "boom" in dialog._boom_note.text().lower()
    assert "not modeled" in dialog._boom_note.text().lower()


def test_yagi_element_table_fills_the_available_width(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    header = dialog._table.horizontalHeader()

    for column in range(dialog._table.columnCount()):
        assert header.sectionResizeMode(column) is QHeaderView.ResizeMode.Stretch
    assert dialog._table.minimumHeight() == 140


def test_yagi_form_hides_controls_that_are_not_in_its_rows(qtbot: QtBot) -> None:
    from antennadesk.ui.widgets.yagi_form import YagiForm

    form = YagiForm(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        include_feed_hardware=False,
        include_feed_transformer=False,
        include_match_hardware=False,
    )
    qtbot.addWidget(form)

    assert form._driven_folded.isHidden() is True
    assert form._driven_fold_spacing.isHidden() is True
    assert form._transformer.isHidden() is True
    assert form._transformer_label.isHidden() is True
    assert form._match_type.isHidden() is True
    assert form._match_length.isHidden() is True
    assert form._match_spacing.isHidden() is True
    assert form._match_rod_diameter.isHidden() is True
    assert form._match_capacitance.isHidden() is True
    assert form._match_note.isHidden() is True
    assert form._match_warning.isHidden() is True


def test_yagi_dialog_loads_the_nbs_preset(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    assert dialog._table.rowCount() == 5
    assert dialog._driven.currentData() == 1
    assert dialog._ground.currentText() == "Free space"
    assert dialog._material.currentText() == "Aluminum"
    assert dialog._form._polarization.currentText() == "Horizontal"
    assert dialog._form._polarization.itemText(1) == "Vertical"
    parameters = dialog.parameters()
    assert len(parameters.elements) == 5
    assert parameters.driven_index == 1
    assert parameters.frequency_hz == pytest.approx(YAGI_DEFAULT_FREQUENCY_HZ)


def test_yagi_dialog_starts_on_2m_with_scaled_nbs_geometry(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    reference = nbs_five_element(
        frequency_hz=YAGI_DEFAULT_FREQUENCY_HZ,
        height_m=12.0,
        radius_m=0.00635,
    )

    parameters = dialog.parameters()

    assert parameters.frequency_hz == pytest.approx(YAGI_DEFAULT_FREQUENCY_HZ)
    assert parameters.height_m == pytest.approx(12.0)
    assert len(parameters.elements) == len(reference.elements)
    for element, expected in zip(parameters.elements, reference.elements, strict=True):
        assert element.position_m == pytest.approx(expected.position_m, abs=1e-3)
        assert element.length_m == pytest.approx(expected.length_m, abs=1e-3)
        assert element.radius_m == pytest.approx(expected.radius_m, abs=1e-6)


def test_yagi_dialog_can_add_and_remove_elements(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    dialog._add_element()
    assert dialog._table.rowCount() == 6
    parameters = dialog.parameters()
    assert len(parameters.elements) == 6

    dialog._table.selectRow(5)
    dialog._remove_element()
    assert dialog._table.rowCount() == 5


def test_yagi_dialog_rebuilds_geometry_from_edited_lengths(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    dialog._table.item(1, 2).setText("10.000")

    parameters = dialog.parameters()

    assert parameters.elements[1].length_m == pytest.approx(10.0, abs=0.001)


def test_yagi_dialog_driven_element_mapping_survives_reordering(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    dialog._table.item(0, 1).setText("0.100")

    parameters = dialog.parameters()
    yagi = YagiParameters(
        frequency_hz=parameters.frequency_hz,
        elements=tuple(
            YagiElement(
                position_m=float(dialog._table.item(row, 1).text()),
                length_m=float(dialog._table.item(row, 2).text()),
                radius_m=float(dialog._table.item(row, 3).text()) / 1_000.0,
            )
            for row in range(dialog._table.rowCount())
        ),
        height_m=12.0,
        driven_index=1,
    )

    assert yagi.elements[0].position_m == pytest.approx(0.1)
    assert parameters.driven_index == 1


def test_yagi_dialog_restores_existing_geometry(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.yagi import nbs_five_element

    original = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        azimuth_deg=20.0,
    )
    dialog = YagiDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        parameters=original,
    )
    qtbot.addWidget(dialog)

    assert dialog._table.rowCount() == 5
    restored = dialog.parameters()
    assert restored.frequency_hz == pytest.approx(original.frequency_hz)
    assert restored.azimuth_deg == pytest.approx(original.azimuth_deg)
    assert restored.driven_index == original.driven_index


def test_yagi_dialog_restores_vertical_polarization(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.polarization import Polarization
    from antennadesk.domain.antennas.yagi import nbs_five_element

    original = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        polarization=Polarization.VERTICAL,
    )
    dialog = YagiDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        parameters=original,
    )
    qtbot.addWidget(dialog)

    restored = dialog.parameters()
    assert restored.polarization is Polarization.VERTICAL
    assert restored.height_m == pytest.approx(original.height_m)
    assert restored.azimuth_deg == pytest.approx(original.azimuth_deg)
    assert restored.driven_index == original.driven_index
    assert dialog._form._polarization.currentData() == "vertical"


def test_yagi_dialog_supports_tapered_element_tips(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form
    form._taper_length.setValue(300.0)
    form._taper_radius.setValue(radius_from_m(0.002, UnitSystem.METRIC))

    parameters = dialog.parameters()

    assert parameters.is_tapered is True
    assert parameters.taper_tip_length_m == pytest.approx(0.3, abs=1e-3)
    assert parameters.taper_tip_radius_m == pytest.approx(0.002, abs=1e-4)
    assert len(parameters.to_antenna().wires) == 3 * len(parameters.elements)


def test_yagi_dialog_rejects_taper_with_a_folded_driven_element(
    qtbot: QtBot,
) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form
    form._driven_folded.setChecked(True)
    form._taper_length.setValue(300.0)
    form._taper_radius.setValue(radius_from_m(0.002, UnitSystem.METRIC))

    with pytest.raises(ValueError, match="tapered elements"):
        form.parameters()


def test_yagi_dialog_supports_a_folded_driven_element(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    dialog._driven_folded.setChecked(True)
    dialog._driven_fold_spacing.setValue(8.0)
    parameters = dialog.parameters()

    assert parameters.driven_folded is True
    assert parameters.driven_fold_spacing_m == pytest.approx(0.08, abs=1e-3)
    assert parameters.transformer_ratio == pytest.approx(4.0)
    assert not dialog._form._transformer.isHidden()
    assert len(parameters.to_antenna().wires) == 8


def test_yagi_dialog_folded_transformer_can_be_changed(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    dialog._driven_folded.setChecked(True)
    dialog._form._transformer.setValue(6.0)

    assert dialog.parameters().transformer_ratio == pytest.approx(6.0)

    dialog._driven_folded.setChecked(False)
    assert dialog.parameters().transformer_ratio == pytest.approx(1.0)
    assert dialog._form._transformer.isHidden()


def test_yagi_dialog_supports_a_beta_hairpin_match(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.yagi import YagiMatchType

    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    index = dialog._match_type.findData(YagiMatchType.BETA_HAIRPIN.value)
    dialog._match_type.setCurrentIndex(index)
    dialog._match_length.setValue(20.0)
    dialog._match_spacing.setValue(10.0)
    parameters = dialog.parameters()

    assert parameters.match_type is YagiMatchType.BETA_HAIRPIN
    assert parameters.match_length_m == pytest.approx(0.2, abs=1e-3)
    assert parameters.match_spacing_m == pytest.approx(0.1, abs=1e-3)
    assert parameters.transformer_ratio == pytest.approx(1.0)
    assert dialog._form._transformer.isHidden()
    assert dialog._form._match_rod_diameter.isHidden() is True
    assert dialog._form._match_capacitance.isHidden() is True
    assert dialog._form._match_note.isHidden() is True
    assert dialog._form._match_length_label.objectName() == "yagi.match_length"
    assert len(parameters.to_antenna().wires) == 10


def test_yagi_dialog_supports_an_experimental_gamma_match(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.yagi import YAGI_GAMMA_ROD_WIRE_ID, YagiMatchType

    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form

    index = dialog._match_type.findData(YagiMatchType.GAMMA.value)
    assert index >= 0
    assert dialog._match_type.itemText(index) == "Gamma (experimental)"
    dialog._match_type.setCurrentIndex(index)

    assert form._match_rod_diameter.isHidden() is False
    assert form._match_capacitance.isHidden() is False
    assert form._match_note.isHidden() is False
    assert form._match_length_label.text() == "Gamma rod length"
    assert form._match_length_label.objectName() == "yagi.gamma_rod_length"
    assert form._match_spacing_label.text() == "Gamma spacing"
    assert form._match_spacing_label.objectName() == "yagi.gamma_spacing"
    assert form._match_rod_diameter_label.text() == "Gamma rod diameter"
    assert form._match_capacitance_label.text() == "Series capacitor"
    note = form._match_note.text()
    assert "Experimental gamma match (MoMWire-only)" in note
    assert "nec2c rejects gamma designs" in note
    assert "equivalent L/Pi/T" in note
    assert "not modeled" not in note.lower()

    form._match_length.setValue(20.0)
    form._match_spacing.setValue(10.0)
    form._match_rod_diameter.setValue(1.5)
    form._match_capacitance.setValue(75.0)
    parameters = dialog.parameters()
    model = parameters.to_antenna()

    assert parameters.match_type is YagiMatchType.GAMMA
    assert parameters.match_length_m == pytest.approx(0.2, abs=1e-3)
    assert parameters.match_spacing_m == pytest.approx(0.1, abs=1e-3)
    assert parameters.match_rod_diameter_m == pytest.approx(0.015, abs=1e-4)
    assert parameters.match_capacitance_f == pytest.approx(75e-12, abs=1e-15)
    assert len(model.wires) == 10
    assert any(wire.id == YAGI_GAMMA_ROD_WIRE_ID for wire in model.wires)
    assert model.feed.wire_id == "gamma-connector-center"
    assert model.feed.offset_m == pytest.approx(0.05, abs=1e-6)
    assert model.loads[0].wire_id == "gamma-connector-center"
    assert model.loads[0].offset_m == pytest.approx(0.05, abs=1e-6)
    assert model.loads[0].capacitance_f == pytest.approx(75e-12, abs=1e-15)
    assert "gamma · rod 0.200 m" in form._geometry.text()
    assert "capacitor 75.000 pF" in form._geometry.text()

    dialog._match_type.setCurrentIndex(0)

    assert form._match_rod_diameter.isHidden() is True
    assert form._match_capacitance.isHidden() is True
    assert form._match_note.isHidden() is True
    assert form._match_length_label.text() == "Hairpin length"
    assert form._match_length_label.objectName() == "yagi.match_length"


def test_yagi_dialog_warns_for_invalid_gamma_geometry(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.yagi import YagiMatchType

    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form
    form._match_type.setCurrentIndex(form._match_type.findData(YagiMatchType.GAMMA.value))
    form._match_length.setValue(1000.0)
    form._match_spacing.setValue(0.5)
    form._taper_length.setValue(300.0)

    warning = form._match_warning.text()

    assert form._match_warning.isHidden() is False
    assert "Gamma rod length must be shorter than half the driven element" in warning
    assert "Gamma spacing must exceed the driven-element and gamma-rod radii sum" in warning
    assert "Tapered elements cannot be combined" in warning
    with pytest.raises(ValueError):
        dialog.parameters()


def test_yagi_dialog_retranslates_gamma_controls(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.yagi import YagiMatchType

    translator = Translator(Language.ENGLISH)
    dialog = YagiDialog(translator, UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form
    form._match_type.setCurrentIndex(form._match_type.findData(YagiMatchType.GAMMA.value))

    translator.set_language(Language.SPANISH)
    form.retranslate()

    assert form._match_type.itemText(2) == "Adaptación gamma (experimental)"
    assert form._match_length_label.text() == "Longitud de la varilla gamma"
    assert form._match_spacing_label.text() == "Separación gamma"
    assert form._match_rod_diameter_label.text() == "Diámetro de la varilla gamma"
    assert form._match_capacitance_label.text() == "Capacitor serie"
    assert form._match_length_label.objectName() == "yagi.gamma_rod_length"
    assert "solo MoMWire" in form._match_note.text()
    assert "nec2c rechaza los diseños gamma" in form._match_note.text()
    assert "red equivalente L/Pi/T" in form._match_note.text()
    assert "varilla" in form._geometry.text()
    assert "Diámetro de la varilla gamma" in form._match_rod_diameter.toolTip()
    assert "Capacitancia serie" in form._match_capacitance.toolTip()


def test_yagi_gamma_fields_respect_feed_hardware_visibility(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.yagi import YagiMatchType
    from antennadesk.ui.widgets.yagi_form import YagiForm

    form = YagiForm(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        include_feed_hardware=False,
        include_feed_transformer=False,
        include_match_hardware=True,
    )
    qtbot.addWidget(form)
    form._match_type.setCurrentIndex(form._match_type.findData(YagiMatchType.GAMMA.value))

    assert form._match_type.isHidden() is False
    assert form._match_rod_diameter.isHidden() is False
    assert form._match_capacitance.isHidden() is False
    assert form._match_note.isHidden() is False


def test_yagi_dialog_restores_gamma_match_fields(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.yagi import YagiMatchType

    original = YagiParameters(
        frequency_hz=14_100_000.0,
        elements=(
            YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
            YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
        ),
        height_m=10.0,
        match_type=YagiMatchType.GAMMA,
        match_length_m=0.18,
        match_spacing_m=0.08,
        match_rod_diameter_m=0.012,
        match_capacitance_f=68e-12,
    )
    dialog = YagiDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        parameters=original,
    )
    qtbot.addWidget(dialog)
    form = dialog._form

    assert form._match_type.currentData() == YagiMatchType.GAMMA.value
    assert form._match_rod_diameter.isHidden() is False
    assert form._match_capacitance.isHidden() is False
    assert form._match_note.isHidden() is False
    assert form._match_length_label.text() == "Gamma rod length"
    assert form._match_length_label.objectName() == "yagi.gamma_rod_length"
    assert form._match_spacing_label.text() == "Gamma spacing"
    assert form._match_capacitance.value() == pytest.approx(68.0)
    restored = dialog.parameters()
    assert restored.match_type is YagiMatchType.GAMMA
    assert restored.match_length_m == pytest.approx(0.18)
    assert restored.match_spacing_m == pytest.approx(0.08)
    assert restored.match_rod_diameter_m == pytest.approx(0.012)
    assert restored.match_capacitance_f == pytest.approx(68e-12)


def test_yagi_dialog_does_not_scale_matching_hardware_with_frequency(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.yagi import YagiMatchType

    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    index = dialog._match_type.findData(YagiMatchType.BETA_HAIRPIN.value)
    dialog._match_type.setCurrentIndex(index)
    dialog._match_length.setValue(20.0)
    dialog._match_spacing.setValue(10.0)

    dialog._form._frequency.setValue(7.1)

    parameters = dialog.parameters()
    assert parameters.match_length_m == pytest.approx(0.2)
    assert parameters.match_spacing_m == pytest.approx(0.1)


def test_yagi_dialog_disables_match_with_folded_driven(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.yagi import YagiMatchType

    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    index = dialog._match_type.findData(YagiMatchType.BETA_HAIRPIN.value)
    dialog._match_type.setCurrentIndex(index)
    dialog._driven_folded.setChecked(True)

    assert dialog._match_type.currentData() == YagiMatchType.NONE.value
    assert dialog._match_type.isEnabled() is False
    parameters = dialog.parameters()
    assert parameters.match_type is YagiMatchType.NONE
    assert parameters.transformer_ratio == pytest.approx(4.0)


def test_yagi_dialog_restores_folded_driven_settings(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.yagi import nbs_five_element

    original = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        folded_driven=True,
        folded_spacing_m=0.12,
    )
    dialog = YagiDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        parameters=original,
    )
    qtbot.addWidget(dialog)

    assert dialog._driven_folded.isChecked() is True
    parameters = dialog.parameters()
    assert parameters.driven_fold_spacing_m == pytest.approx(0.12)
    assert parameters.transformer_ratio == pytest.approx(4.0)
    assert dialog._form._transformer.isHidden() is False


def test_yagi_dialog_warns_when_vertical_elements_reach_the_ground(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    dialog.show()
    dialog._form._height.setValue(0.1)
    index = dialog._form._polarization.findData("vertical")
    dialog._form._polarization.setCurrentIndex(index)

    assert dialog._form._clearance_warning.isHidden() is False
    assert "greater than" in dialog._form._clearance_warning.text()
    with pytest.raises(ValueError, match="below ground"):
        dialog.parameters()


def test_yagi_dialog_scales_elements_when_frequency_changes(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    original_frequency_hz = dialog.parameters().frequency_hz
    original_length = float(dialog._table.item(1, 2).text())
    original_position = float(dialog._table.item(1, 1).text())

    target_frequency_hz = original_frequency_hz / 2.0
    dialog._form._frequency.setValue(target_frequency_hz / 1_000_000.0)

    scaled_length = float(dialog._table.item(1, 2).text())
    scaled_position = float(dialog._table.item(1, 1).text())
    assert scaled_length == pytest.approx(original_length * 2.0, rel=0.02)
    assert scaled_position == pytest.approx(original_position * 2.0, rel=0.02)
    assert dialog._form._frequency_warning.isVisible() is False
    assert dialog.parameters().frequency_hz == pytest.approx(target_frequency_hz)


def test_yagi_form_does_not_resize_edited_elements(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form
    cell = dialog._table.item(1, 2)
    original = float(cell.text())
    cell.setText(f"{original * 1.1:.3f}")
    edited = cell.text()

    form._frequency.setValue(72.5)

    assert cell.text() == edited
    assert "not resized" in form._starting_note.text().lower()


def test_yagi_form_preset_restores_pristine_auto_scaling(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form
    cell = dialog._table.item(1, 2)
    cell.setText("5.000")

    form._load_preset()
    cell = dialog._table.item(1, 2)
    original = float(cell.text())
    form._frequency.setValue(72.5)
    cell = dialog._table.item(1, 2)

    assert float(cell.text()) == pytest.approx(original * 2.0, rel=0.02)
    assert "updated" in form._starting_note.text().lower()


def test_yagi_loaded_parameters_are_not_pristine(qtbot: QtBot) -> None:
    original = nbs_five_element(frequency_hz=50_100_000.0, height_m=10.0)
    dialog = YagiDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        parameters=original,
    )
    qtbot.addWidget(dialog)
    form = dialog._form
    cell = dialog._table.item(1, 2)
    original_text = cell.text()

    form._frequency.setValue(145.0)

    assert cell.text() == original_text
    assert "not resized" in form._starting_note.text().lower()


def test_yagi_dialog_warns_about_a_frequency_mismatch(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    dialog.show()
    dialog._table.item(1, 2).setText("5.000")

    assert dialog._form._frequency_warning.isHidden() is False


def test_yagi_table_uses_cm_at_435_mhz(qtbot: QtBot) -> None:
    dialog = YagiDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        frequency_hz=435_000_000.0,
    )
    qtbot.addWidget(dialog)

    assert dialog._form._table_unit == "cm"
    assert "(cm)" in dialog._table.horizontalHeaderItem(1).text()
    assert "(cm)" in dialog._table.horizontalHeaderItem(2).text()
    assert dialog._table.item(0, 2).text().count(".") == 1


def test_yagi_form_uses_per_field_units_when_auto(qtbot: QtBot) -> None:
    dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form

    assert form._height_field.unit == "m"
    assert form._driven_fold_spacing_field.unit == "cm"
    assert form._match_length_field.unit == "cm"
    assert form._match_spacing_field.unit == "cm"
    assert form._match_rod_diameter_field.unit == "cm"
    assert form._match_capacitance.suffix() == " pF"

    imperial_dialog = YagiDialog(Translator(Language.ENGLISH), UnitSystem.IMPERIAL)
    qtbot.addWidget(imperial_dialog)
    assert imperial_dialog._form._match_rod_diameter_field.unit == "in"
    assert imperial_dialog._form._match_capacitance.suffix() == " pF"
