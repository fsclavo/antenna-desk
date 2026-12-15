# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest
from PySide6.QtWidgets import QMessageBox
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.terminated_loop import (
    TerminatedLoopParameters,
    TerminatedLoopPreset,
    TerminatedLoopVariant,
    terminated_loop_parameters,
)
from antennadesk.domain.environment.ground import GroundKind
from antennadesk.ui.dialogs.terminated_loop_dialog import TerminatedLoopDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import (
    DisplayUnits,
    LengthPolicy,
    UnitSystem,
    radius_from_m,
)


def _dialog(
    language: Language = Language.ENGLISH,
    unit_system: UnitSystem = UnitSystem.METRIC,
    **kwargs: object,
) -> TerminatedLoopDialog:
    return TerminatedLoopDialog(Translator(language), unit_system, **kwargs)


def test_terminated_loop_dialog_builds_the_default_k9ay(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)

    parameters = dialog.parameters()

    assert dialog.windowTitle() == "Terminated Loop Generator"
    assert dialog._form._preset.currentData() == TerminatedLoopPreset.K9AY_160M.value
    assert parameters.variant is TerminatedLoopVariant.K9AY
    assert parameters.frequency_hz == pytest.approx(1_825_000.0)
    assert parameters.termination_resistance_ohm == pytest.approx(390.0)
    assert parameters.transformer_ratio == pytest.approx(9.0)
    assert len(parameters.to_antenna().wires) == 5
    assert len(parameters.to_antenna().loads) == 1
    assert "K9AY" in dialog._form._geometry.text()
    assert dialog._form._ground.currentData() == GroundKind.FINITE.value
    assert dialog._form._side_height.isEnabled() is True


def test_terminated_loop_dialog_switches_variant_and_preserves_installation(
    qtbot: QtBot,
) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    form._azimuth.setValue(30.0)
    form._material.setCurrentIndex(form._material.findData(COPPER))
    form._radius.setValue(radius_from_m(0.0008, UnitSystem.METRIC))

    form._variant.setCurrentIndex(form._variant.findData(TerminatedLoopVariant.FLAG.value))

    parameters = form.parameters()
    assert parameters.variant is TerminatedLoopVariant.FLAG
    assert parameters.frequency_hz == pytest.approx(1_825_000.0)
    assert parameters.width_m == pytest.approx(29.0 * 0.3048, abs=0.002)
    assert parameters.vertical_height_m == pytest.approx(14.0 * 0.3048, abs=0.002)
    assert parameters.bottom_height_m == pytest.approx(2.0)
    assert parameters.termination_resistance_ohm == pytest.approx(900.0)
    assert parameters.transformer_ratio == pytest.approx(16.0)
    assert parameters.azimuth_deg == pytest.approx(30.0)
    assert parameters.material is COPPER
    assert parameters.wire_radius_m == pytest.approx(0.0008, abs=1e-5)
    assert form._side_height.isEnabled() is False
    assert len(parameters.to_antenna().wires) == 4
    assert form._starting_state.pristine is True


def test_terminated_loop_form_load_reference_preserves_installation_fields(
    qtbot: QtBot,
) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    form._frequency.setValue(3.5)
    form._bottom_height_field.configure(0.5)
    form._azimuth.setValue(45.0)
    form._termination_reactance.setValue(15.0)
    form._width_field.configure(10.0)

    form.load_starting_dimensions()

    parameters = form.parameters()
    reference = terminated_loop_parameters(
        TerminatedLoopPreset.K9AY_80M,
        frequency_hz=3_500_000.0,
    )
    assert parameters.frequency_hz == pytest.approx(3_500_000.0)
    assert parameters.width_m == pytest.approx(reference.width_m, abs=0.002)
    assert parameters.termination_resistance_ohm == pytest.approx(560.0)
    assert parameters.bottom_height_m == pytest.approx(0.5)
    assert parameters.azimuth_deg == pytest.approx(45.0)
    assert parameters.termination_reactance_ohm == pytest.approx(15.0)
    assert "updated" in form._starting_note.text().lower()


def test_terminated_loop_form_auto_resizes_pristine_geometry_and_respects_edits(
    qtbot: QtBot,
) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form

    form._frequency.setValue(3.505)

    assert form._starting_note.isHidden() is False
    assert "updated" in form._starting_note.text().lower()
    updated = form.parameters()
    assert updated.termination_resistance_ohm == pytest.approx(560.0)
    assert form._selected_preset() is TerminatedLoopPreset.K9AY_80M

    form._frequency.setValue(7.1)
    assert form._starting_note.isHidden() is False
    scaled = form.parameters()
    reference = terminated_loop_parameters(TerminatedLoopPreset.K9AY_80M)
    assert scaled.width_m == pytest.approx(reference.width_m * 3.505 / 7.1, abs=0.002)

    form._width_field.configure(3.0)
    form._managed_field_changed()
    form._frequency.setValue(7.0)

    assert form.parameters().width_m == pytest.approx(3.0, abs=0.002)
    assert "not resized" in form._starting_note.text().lower()


def test_terminated_loop_form_loaded_parameters_are_not_pristine(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    custom = terminated_loop_parameters(
        TerminatedLoopPreset.PENNANT_160M,
        termination_resistance_ohm=850.0,
    )
    form.set_parameters(custom)

    assert form._starting_state.pristine is False
    restored = form.parameters()
    assert restored.variant is TerminatedLoopVariant.PENNANT
    assert restored.termination_resistance_ohm == pytest.approx(850.0)
    assert restored.width_m == pytest.approx(custom.width_m, abs=0.002)
    assert restored.vertical_height_m == pytest.approx(custom.vertical_height_m, abs=0.002)
    form._frequency.setValue(1_900_000.0)

    assert form.parameters().width_m == pytest.approx(custom.width_m, abs=0.002)
    assert "not resized" in form._starting_note.text().lower()


def test_terminated_loop_form_preserves_lengths_when_switching_units(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    form = dialog._form
    before = form.parameters()

    form.set_unit_system(UnitSystem.IMPERIAL)

    after = form.parameters()
    assert after.width_m == pytest.approx(before.width_m, abs=0.002)
    assert after.bottom_height_m == pytest.approx(before.bottom_height_m, abs=0.002)
    assert after.height_m == pytest.approx(before.height_m, abs=0.002)
    assert after.side_corner_height_m == pytest.approx(
        before.side_corner_height_m or 0.0, abs=0.002
    )
    assert form._radius.suffix().strip() == "in"


def test_terminated_loop_form_uses_per_field_units_when_auto(qtbot: QtBot) -> None:
    from antennadesk.ui.widgets.terminated_loop_form import TerminatedLoopForm

    form = TerminatedLoopForm(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        display_units=DisplayUnits(UnitSystem.METRIC, LengthPolicy.AUTO),
    )
    qtbot.addWidget(form)
    form.set_parameters(terminated_loop_parameters(frequency_hz=3_505_000.0))

    assert form._width_field.unit == "m"
    assert form._radius.suffix().strip() == "mm"


def test_terminated_loop_dialog_retranslates_actions_and_labels(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    dialog = TerminatedLoopDialog(translator, UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form

    assert form._starting.text() == "Load reference geometry"
    translator.set_language(Language.SPANISH)
    form.retranslate()

    assert form._starting.text() == "Cargar geometría de referencia"
    assert form._variant.itemText(0) == translator.t("terminated_loop.variant.k9ay")
    assert form._preset.itemText(0) == translator.t("terminated_loop.preset.k9ay_160m")
    assert translator.t("terminated_loop.width") in [
        label.text() for label in form.findChildren(type(form._geometry))
    ]


def test_terminated_loop_dialog_accepts_valid_parameters(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)
    expected = dialog.parameters()

    dialog._accept()

    assert dialog.result_parameters() == expected


def test_terminated_loop_dialog_result_requires_accept(qtbot: QtBot) -> None:
    dialog = _dialog()
    qtbot.addWidget(dialog)

    with pytest.raises(ValueError, match="not produced parameters"):
        dialog.result_parameters()


def test_terminated_loop_dialog_reports_spanish_validation_error(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    dialog = _dialog(language=Language.SPANISH)
    qtbot.addWidget(dialog)
    form = dialog._form
    form._side_height_field.configure(0.1)
    captured: list[str] = []
    monkeypatch.setattr(
        QMessageBox,
        "critical",
        lambda _parent, _title, text: captured.append(str(text)),
    )

    dialog._accept()

    assert captured
    assert "soportes laterales" in captured[0]
    assert "side_corner_height_m" not in captured[0]


def test_terminated_loop_parameters_round_trip_through_dialog(qtbot: QtBot) -> None:
    parameters = terminated_loop_parameters(
        TerminatedLoopPreset.PENNANT_160M,
        azimuth_deg=120.0,
        termination_resistance_ohm=750.0,
        termination_reactance_ohm=-25.0,
    )
    dialog = _dialog(parameters=parameters)
    qtbot.addWidget(dialog)

    restored = dialog.parameters()

    assert isinstance(restored, TerminatedLoopParameters)
    assert restored.variant is TerminatedLoopVariant.PENNANT
    assert restored.frequency_hz == pytest.approx(1_825_000.0)
    assert restored.width_m == pytest.approx(parameters.width_m, abs=0.002)
    assert restored.vertical_height_m == pytest.approx(parameters.vertical_height_m, abs=0.002)
    assert restored.termination_resistance_ohm == pytest.approx(750.0)
    assert restored.termination_reactance_ohm == pytest.approx(-25.0)
    assert restored.azimuth_deg == pytest.approx(120.0)
