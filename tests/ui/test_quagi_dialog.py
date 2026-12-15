# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest
from PySide6.QtWidgets import QMessageBox
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.polarization import Polarization
from antennadesk.domain.antennas.quagi import (
    QuagiParameters,
    QuagiPreset,
    quagi_parameters,
)
from antennadesk.ui.dialogs.quagi_dialog import QuagiDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import DisplayUnits, LengthPolicy, UnitSystem


def _dialog(
    language: Language = Language.ENGLISH,
    unit_system: UnitSystem = UnitSystem.METRIC,
    **kwargs: object,
) -> QuagiDialog:
    return QuagiDialog(Translator(language), unit_system, **kwargs)


def test_quagi_dialog_builds_the_default_beam(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)

    parameters = dialog.parameters()

    assert dialog.windowTitle() == "Quagi Generator"
    assert dialog._form._preset.currentData() == QuagiPreset.WB4WEN_7_2M.value
    assert parameters.frequency_hz == pytest.approx(146_000_000.0)
    assert parameters.element_count == 7
    assert parameters.director_count == 5
    assert len(parameters.to_antenna().wires) == 13
    assert "7 elements" in dialog._form._geometry.text()
    assert dialog._form._table.rowCount() == 5


def test_quagi_dialog_switches_to_the_70cm_reference_and_keeps_installation(
    qtbot: QtBot,
) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    form._height_field.set_value_m(6.5)
    form._azimuth.setValue(30.0)
    form._polarization.setCurrentIndex(form._polarization.findData(Polarization.VERTICAL.value))
    form._material.setCurrentIndex(form._material.findData(COPPER))

    form._preset.setCurrentIndex(form._preset.findData(QuagiPreset.ARRL_15_70CM.value))

    parameters = form.parameters()
    assert parameters.frequency_hz == pytest.approx(432_000_000.0)
    assert parameters.element_count == 15
    assert parameters.director_count == 13
    assert form._table.rowCount() == 13
    assert parameters.height_m == pytest.approx(6.5)
    assert parameters.azimuth_deg == pytest.approx(30.0)
    assert parameters.polarization is Polarization.VERTICAL
    assert parameters.loop_radius_m == pytest.approx(QuagiPreset.ARRL_15_70CM.default_loop_radius_m)
    assert parameters.material is COPPER
    assert form._starting_state.pristine is True


def test_quagi_form_load_reference_preserves_installation_fields(
    qtbot: QtBot,
) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    form._frequency.setValue(144.0)
    form._height_field.set_value_m(4.2)
    form._azimuth.setValue(45.0)
    form._polarization.setCurrentIndex(form._polarization.findData(Polarization.VERTICAL.value))
    form._material.setCurrentIndex(form._material.findData(COPPER))
    form._reflector_side_field.set_value_m(0.7)

    form.load_starting_dimensions()

    parameters = form.parameters()
    reference = quagi_parameters(QuagiPreset.WB4WEN_7_2M, frequency_hz=144_000_000.0)
    assert parameters.frequency_hz == pytest.approx(144_000_000.0)
    assert parameters.reflector_side_m == pytest.approx(reference.reflector_side_m, abs=0.002)
    assert parameters.height_m == pytest.approx(4.2)
    assert parameters.azimuth_deg == pytest.approx(45.0)
    assert parameters.polarization is Polarization.VERTICAL
    assert parameters.material is COPPER
    assert "updated" in form._starting_note.text().lower()


def test_quagi_form_load_reference_action_updates_geometry(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    form._frequency.setValue(144.0)
    form._reflector_side_field.set_value_m(0.7)

    form._starting.click()

    reference = quagi_parameters(QuagiPreset.WB4WEN_7_2M, frequency_hz=144_000_000.0)
    assert form.parameters().reflector_side_m == pytest.approx(
        reference.reflector_side_m, abs=0.002
    )


def test_quagi_form_auto_resizes_pristine_geometry_and_respects_edits(
    qtbot: QtBot,
) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form

    form._frequency.setValue(292.0)

    assert form._starting_note.isHidden() is False
    assert "updated" in form._starting_note.text().lower()
    scaled = form.parameters()
    assert scaled.reflector_side_m == pytest.approx(
        quagi_parameters(QuagiPreset.WB4WEN_7_2M).reflector_side_m * 0.5,
        abs=0.002,
    )

    form._reflector_side_field.set_value_m(0.4)
    form._managed_field_changed()
    form._frequency.setValue(146.0)

    assert form.parameters().reflector_side_m == pytest.approx(0.4, abs=0.002)
    assert "not resized" in form._starting_note.text().lower()


def test_quagi_form_loaded_parameters_are_not_pristine(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    custom = quagi_parameters(
        QuagiPreset.ARRL_15_70CM,
        frequency_hz=432_000_000.0,
        height_m=5.0,
    )
    form.set_parameters(custom)

    assert form._starting_state.pristine is False
    restored = form.parameters()
    assert restored.frequency_hz == pytest.approx(custom.frequency_hz)
    assert restored.height_m == pytest.approx(custom.height_m)
    assert restored.reflector_side_m == pytest.approx(custom.reflector_side_m, abs=0.002)
    form._frequency.setValue(433.0)

    assert form.parameters().frequency_hz == pytest.approx(433_000_000.0)
    assert form.parameters().reflector_side_m == pytest.approx(custom.reflector_side_m, abs=0.002)
    assert "not resized" in form._starting_note.text().lower()


def test_quagi_form_adds_and_removes_directors(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    initial = form.parameters()

    form._add_director()
    assert form._table.rowCount() == 6
    added = form.parameters()
    assert added.element_count == 8
    assert added.directors[-1].position_m > initial.directors[-1].position_m

    form._table.selectRow(5)
    form._remove_director()
    assert form._table.rowCount() == 5
    assert form.parameters().element_count == 7

    while form._table.rowCount() > 1:
        form._table.selectRow(0)
        form._remove_director()
    form._remove_director()
    assert form._table.rowCount() == 1


def test_quagi_form_preserves_lengths_when_switching_units(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    form._set_table_unit_from_directors(form.parameters().directors)
    before = form.parameters()

    form.set_unit_system(UnitSystem.IMPERIAL)

    after = form.parameters()
    assert after.reflector_side_m == pytest.approx(before.reflector_side_m, abs=0.002)
    assert after.driven_side_m == pytest.approx(before.driven_side_m, abs=0.002)
    assert after.driven_position_m == pytest.approx(before.driven_position_m, abs=0.002)
    assert after.height_m == pytest.approx(before.height_m, abs=0.002)
    for restored_director, original_director in zip(after.directors, before.directors, strict=True):
        assert restored_director.position_m == pytest.approx(
            original_director.position_m, abs=0.002
        )
        assert restored_director.length_m == pytest.approx(original_director.length_m, abs=0.002)
    assert form._radius.suffix().strip() == "in"
    assert form._director_radius.suffix().strip() == "in"


def test_quagi_form_uses_per_field_units_when_auto(qtbot: QtBot) -> None:
    from antennadesk.ui.widgets.quagi_form import QuagiForm

    form = QuagiForm(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        display_units=DisplayUnits(UnitSystem.METRIC, LengthPolicy.AUTO),
    )
    qtbot.addWidget(form)
    form.set_parameters(
        quagi_parameters(QuagiPreset.ARRL_15_70CM, frequency_hz=432_000_000.0, height_m=5.3)
    )

    assert form._reflector_side_field.unit == "cm"
    assert form._driven_side_field.unit == "cm"
    assert form._height_field.unit == "m"


def test_quagi_dialog_retranslates_actions_and_feedback(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    dialog = QuagiDialog(translator, UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form

    assert form._starting.text() == "Load reference geometry"
    assert form._add.text() == "Add director"
    form._frequency.setValue(144.0)
    assert "updated" in form._starting_note.text().lower()

    translator.set_language(Language.SPANISH)
    form.retranslate()

    assert form._starting.text() == "Cargar geometría de referencia"
    assert form._add.text() == "Agregar director"
    assert form._remove.text() == "Quitar director"
    assert form._preset.itemText(0) == translator.t(QuagiPreset.WB4WEN_7_2M.label_key)
    assert (
        translator.t("starting_dimensions.updated", frequency="144.000000")
        in form._starting_note.text()
    )


def test_quagi_dialog_seeds_starting_dimensions_at_requested_frequency(
    qtbot: QtBot,
) -> None:
    dialog = _dialog(frequency_hz=144_000_000.0)
    qtbot.addWidget(dialog)

    parameters = dialog.parameters()

    reference = quagi_parameters(QuagiPreset.WB4WEN_7_2M, frequency_hz=144_000_000.0)
    assert parameters.frequency_hz == pytest.approx(144_000_000.0)
    assert parameters.reflector_side_m == pytest.approx(reference.reflector_side_m, abs=0.002)
    assert dialog._form._starting_state.pristine is True


def test_quagi_dialog_clamps_height_to_clear_ground_at_low_frequency(
    qtbot: QtBot,
) -> None:
    dialog = _dialog(frequency_hz=1_800_000.0)
    qtbot.addWidget(dialog)

    parameters = dialog.parameters()

    assert parameters.frequency_hz == pytest.approx(1_800_000.0)
    assert parameters.lowest_point_m > 0.0
    assert parameters.height_m > parameters.reflector_side_m / 2.0


def test_quagi_dialog_accepts_valid_parameters(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    expected = dialog.parameters()

    dialog._accept()

    assert dialog.result_parameters() == expected


def test_quagi_dialog_result_requires_accept(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)

    with pytest.raises(ValueError, match="not produced parameters"):
        dialog.result_parameters()


def test_quagi_dialog_reports_spanish_validation_error(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    dialog = _dialog(language=Language.SPANISH)
    qtbot.addWidget(dialog)
    form = dialog._form
    form._reflector_side_field.set_value_m(0.001)
    form._radius.setValue(5.0)
    captured: list[str] = []
    monkeypatch.setattr(
        QMessageBox,
        "critical",
        lambda _parent, _title, text: captured.append(str(text)),
    )

    dialog._accept()

    assert captured
    assert "lado del reflector" in captured[0]
    assert "reflector_side_m" not in captured[0]


def test_quagi_parameters_round_trip_through_dialog(qtbot: QtBot) -> None:
    parameters = quagi_parameters(
        QuagiPreset.WB4WEN_8_2M,
        frequency_hz=145_500_000.0,
        height_m=9.0,
        polarization=Polarization.VERTICAL,
        material=COPPER,
    )
    dialog = _dialog(parameters=parameters)
    qtbot.addWidget(dialog)

    restored = dialog.parameters()

    assert isinstance(restored, QuagiParameters)
    assert restored.frequency_hz == pytest.approx(145_500_000.0)
    assert restored.element_count == 8
    assert restored.polarization is Polarization.VERTICAL
    assert restored.material is COPPER
    for restored_director, original_director in zip(
        restored.directors, parameters.directors, strict=True
    ):
        assert restored_director.position_m == pytest.approx(
            original_director.position_m, abs=0.002
        )
        assert restored_director.length_m == pytest.approx(original_director.length_m, abs=0.002)
