# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest
from PySide6.QtWidgets import QMessageBox
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.phased_beam import (
    PhasedBeamParameters,
    PhasedBeamPreset,
    PhasedBeamVariant,
    phased_beam_parameters,
)
from antennadesk.domain.antennas.polarization import Polarization
from antennadesk.ui.dialogs.phased_beam_dialog import PhasedBeamDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import DisplayUnits, LengthPolicy, UnitSystem


def _dialog(
    language: Language = Language.ENGLISH,
    unit_system: UnitSystem = UnitSystem.METRIC,
    **kwargs: object,
) -> PhasedBeamDialog:
    return PhasedBeamDialog(Translator(language), unit_system, **kwargs)


def test_phased_beam_dialog_builds_the_default_zl_special(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)

    parameters = dialog.parameters()

    assert dialog.windowTitle() == "Phased Beam Generator"
    assert dialog._form._preset.currentData() == PhasedBeamPreset.ZL_SPECIAL_10M.value
    assert parameters.variant is PhasedBeamVariant.ZL_SPECIAL
    assert parameters.frequency_hz == pytest.approx(28_500_000.0)
    assert len(parameters.to_antenna().wires) == 2
    assert len(parameters.to_antenna().transmission_lines) == 1
    assert "ZL Special" in dialog._form._geometry.text()
    assert dialog._form._phase_line_impedance.isEnabled() is True
    assert dialog._form._ideal_source_amplitude.isEnabled() is False


def test_phased_beam_dialog_switches_to_hb9cv_and_keeps_installation(
    qtbot: QtBot,
) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    form._height_field.set_value_m(12.5)
    form._azimuth.setValue(30.0)
    form._polarization.setCurrentIndex(form._polarization.findData(Polarization.VERTICAL.value))
    form._material.setCurrentIndex(form._material.findData(COPPER))

    form._preset.setCurrentIndex(form._preset.findData(PhasedBeamPreset.HB9CV_2M.value))

    parameters = form.parameters()
    assert parameters.variant is PhasedBeamVariant.HB9CV
    assert parameters.frequency_hz == pytest.approx(147_000_000.0)
    assert parameters.forward_length_m == pytest.approx(0.945, abs=0.002)
    assert parameters.rear_length_m == pytest.approx(1.02, abs=0.002)
    assert parameters.spacing_m == pytest.approx(0.26, abs=0.002)
    assert parameters.phase_line_impedance_ohm is None
    assert parameters.height_m == pytest.approx(12.5)
    assert parameters.azimuth_deg == pytest.approx(30.0)
    assert parameters.polarization is Polarization.VERTICAL
    assert parameters.material is COPPER
    assert form._phase_line_impedance.isEnabled() is False
    assert form._ideal_source_amplitude.isEnabled() is True
    assert len(parameters.to_antenna().sources) == 1
    assert form._starting_state.pristine is True


def test_phased_beam_form_load_reference_preserves_installation_fields(
    qtbot: QtBot,
) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    form._frequency.setValue(14.1)
    form._height_field.set_value_m(8.2)
    form._azimuth.setValue(45.0)
    form._polarization.setCurrentIndex(form._polarization.findData(Polarization.VERTICAL.value))
    form._material.setCurrentIndex(form._material.findData(COPPER))
    form._forward_field.set_value_m(3.0)

    form.load_starting_dimensions()

    parameters = form.parameters()
    reference = phased_beam_parameters(
        PhasedBeamPreset.ZL_SPECIAL_10M,
        frequency_hz=14_100_000.0,
    )
    assert parameters.frequency_hz == pytest.approx(14_100_000.0)
    assert parameters.forward_length_m == pytest.approx(reference.forward_length_m, abs=0.002)
    assert parameters.height_m == pytest.approx(8.2)
    assert parameters.azimuth_deg == pytest.approx(45.0)
    assert parameters.polarization is Polarization.VERTICAL
    assert parameters.material is COPPER
    assert "updated" in form._starting_note.text().lower()


def test_phased_beam_form_switches_variant_without_recursion(qtbot: QtBot) -> None:
    dialog = _dialog(frequency_hz=145_000_000.0)
    qtbot.addWidget(dialog)
    form = dialog._form
    assert form.parameters().variant is PhasedBeamVariant.ZL_SPECIAL

    form._variant.setCurrentIndex(form._variant.findData(PhasedBeamVariant.HB9CV.value))

    parameters = form.parameters()
    assert parameters.variant is PhasedBeamVariant.HB9CV
    assert parameters.frequency_hz == pytest.approx(145_000_000.0)
    assert form._selected_preset() is PhasedBeamPreset.HB9CV_2M
    assert parameters.phase_line_impedance_ohm is None
    assert parameters.forward_length_m < 1.1
    assert form._ideal_source_amplitude.isEnabled() is True


def test_phased_beam_form_auto_resizes_pristine_geometry_and_respects_edits(
    qtbot: QtBot,
) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form

    form._frequency.setValue(57.0)

    assert form._starting_note.isHidden() is False
    assert "updated" in form._starting_note.text().lower()
    scaled = form.parameters()
    assert scaled.forward_length_m == pytest.approx(
        phased_beam_parameters(PhasedBeamPreset.ZL_SPECIAL_10M).forward_length_m * 0.5,
        abs=0.002,
    )

    form._forward_field.set_value_m(2.0)
    form._managed_field_changed()
    form._frequency.setValue(14.25)

    assert form.parameters().forward_length_m == pytest.approx(2.0, abs=0.002)
    assert "not resized" in form._starting_note.text().lower()


def test_phased_beam_form_loaded_parameters_are_not_pristine(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    custom = phased_beam_parameters(
        PhasedBeamPreset.HB9CV_6M,
        height_m=7.0,
    )
    form.set_parameters(custom)

    assert form._starting_state.pristine is False
    restored = form.parameters()
    assert restored.variant is PhasedBeamVariant.HB9CV
    assert restored.frequency_hz == pytest.approx(custom.frequency_hz)
    assert restored.forward_length_m == pytest.approx(custom.forward_length_m, abs=0.002)
    assert restored.height_m == pytest.approx(custom.height_m)
    form._frequency.setValue(52.0)

    assert form.parameters().forward_length_m == pytest.approx(
        custom.forward_length_m,
        abs=0.002,
    )
    assert "not resized" in form._starting_note.text().lower()


def test_phased_beam_form_preserves_lengths_when_switching_units(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    before = form.parameters()

    form.set_unit_system(UnitSystem.IMPERIAL)

    after = form.parameters()
    assert after.forward_length_m == pytest.approx(before.forward_length_m, abs=0.002)
    assert after.rear_length_m == pytest.approx(before.rear_length_m, abs=0.002)
    assert after.spacing_m == pytest.approx(before.spacing_m, abs=0.002)
    assert after.height_m == pytest.approx(before.height_m, abs=0.002)
    assert after.phase_line_length_m == pytest.approx(before.phase_line_length_m, abs=0.002)
    assert form._radius.suffix().strip() == "in"


def test_phased_beam_form_uses_per_field_units_when_auto(qtbot: QtBot) -> None:
    from antennadesk.ui.widgets.phased_beam_form import PhasedBeamForm

    form = PhasedBeamForm(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        display_units=DisplayUnits(UnitSystem.METRIC, LengthPolicy.AUTO),
    )
    qtbot.addWidget(form)
    form.set_parameters(phased_beam_parameters(frequency_hz=146_000_000.0, height_m=10.0))

    assert form._forward_field.unit == "cm"
    assert form._rear_field.unit == "m"
    assert form._spacing_field.unit == "cm"
    assert form._height_field.unit == "m"


def test_phased_beam_dialog_retranslates_actions_and_labels(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    dialog = PhasedBeamDialog(translator, UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form

    assert form._starting.text() == "Load reference geometry"
    translator.set_language(Language.SPANISH)
    form.retranslate()

    assert form._starting.text() == "Cargar geometría de referencia"
    assert form._variant.itemText(0) == translator.t("phased_beam.variant.zl_special")
    assert form._preset.itemText(0) == translator.t("phased_beam.preset.zl_special_10m")
    assert translator.t("phased_beam.forward_length") in [
        label.text() for label in form.findChildren(type(form._geometry))
    ]


def test_phased_beam_dialog_clamps_height_for_vertical_polarization(
    qtbot: QtBot,
) -> None:
    dialog = _dialog(frequency_hz=1_800_000.0)
    qtbot.addWidget(dialog)
    form = dialog._form
    form._height_field.set_value_m(0.2)
    form._polarization.setCurrentIndex(form._polarization.findData(Polarization.VERTICAL.value))
    form._load_reference_at(
        PhasedBeamPreset.ZL_SPECIAL_10M,
        1_800_000.0,
        preserve_installation=True,
    )

    parameters = form.parameters()
    assert parameters.lowest_point_m > 0.0
    assert parameters.height_m > max(parameters.forward_length_m, parameters.rear_length_m) / 2.0


def test_phased_beam_dialog_accepts_valid_parameters(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    expected = dialog.parameters()

    dialog._accept()

    assert dialog.result_parameters() == expected


def test_phased_beam_dialog_result_requires_accept(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)

    with pytest.raises(ValueError, match="not produced parameters"):
        dialog.result_parameters()


def test_phased_beam_dialog_reports_spanish_validation_error(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    dialog = _dialog(language=Language.SPANISH)
    qtbot.addWidget(dialog)
    form = dialog._form
    form._phase_line_length_field.set_value_m(0.1)
    captured: list[str] = []
    monkeypatch.setattr(
        QMessageBox,
        "critical",
        lambda _parent, _title, text: captured.append(str(text)),
    )

    dialog._accept()

    assert captured
    assert "largo de la línea de fase" in captured[0]
    assert "phase_line_length_m" not in captured[0]


def test_phased_beam_parameters_round_trip_through_dialog(qtbot: QtBot) -> None:
    parameters = phased_beam_parameters(
        PhasedBeamPreset.HB9CV_2M,
        height_m=9.0,
        polarization=Polarization.VERTICAL,
        material=COPPER,
    )
    dialog = _dialog(parameters=parameters)
    qtbot.addWidget(dialog)

    restored = dialog.parameters()

    assert isinstance(restored, PhasedBeamParameters)
    assert restored.variant is PhasedBeamVariant.HB9CV
    assert restored.frequency_hz == pytest.approx(147_000_000.0)
    assert restored.forward_length_m == pytest.approx(parameters.forward_length_m, abs=0.002)
    assert restored.rear_length_m == pytest.approx(parameters.rear_length_m, abs=0.002)
    assert restored.spacing_m == pytest.approx(parameters.spacing_m, abs=0.002)
    assert restored.polarization is Polarization.VERTICAL
    assert restored.material is COPPER
