# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import math

import pytest
from pytestqt.qtbot import QtBot

from antennadesk.domain.design.component_calculators import inductive_reactance_ohm
from antennadesk.ui.dialogs.vertical_dialog import VerticalDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem


def test_vertical_dialog_builds_radiator_and_radials(qtbot: QtBot) -> None:
    dialog = VerticalDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    parameters = dialog.parameters()

    assert parameters.radial_count == 16
    assert parameters.height_m == pytest.approx(10.0)
    assert dialog._ground.currentText() == "Finite ground"
    assert dialog._material.currentText() == "Aluminum"
    assert dialog._base_height.value() == pytest.approx(0.25)
    assert "16 radials" in dialog._geometry.text()


def test_vertical_dialog_can_disable_radials(qtbot: QtBot) -> None:
    dialog = VerticalDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    dialog._radial_count.setValue(0)

    assert dialog._radial_length.isEnabled() is False
    assert dialog.parameters().radial_count == 0


def test_vertical_dialog_restores_existing_geometry(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.vertical import VerticalParameters

    original = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=10.0,
        base_height_m=0.2,
        radial_count=8,
        radial_length_m=5.0,
        radial_angle_deg=22.5,
    )
    dialog = VerticalDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        parameters=original,
    )
    qtbot.addWidget(dialog)

    restored = dialog.parameters()
    assert restored.radial_count == 8
    assert restored.radial_length_m == pytest.approx(5.0)
    assert restored.base_height_m == pytest.approx(0.2)


def test_vertical_dialog_can_enable_a_loading_coil(qtbot: QtBot) -> None:
    dialog = VerticalDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    assert dialog._form._coil_enabled.isChecked() is False
    assert dialog._form._coil_offset.isEnabled() is False
    dialog._form._coil_enabled.setChecked(True)

    assert dialog._form._coil_offset.isEnabled() is True
    assert dialog._form._coil_inductance.isEnabled() is True
    dialog._form._coil_offset.setValue(1.0)
    dialog._form._coil_inductance.setValue(12.0)
    dialog._form._coil_resistance.setValue(0.5)
    parameters = dialog.parameters()

    assert parameters.loading_coil_enabled is True
    assert parameters.loading_coil_offset_m == pytest.approx(1.0)
    assert parameters.loading_coil_inductance_h == pytest.approx(12e-6)
    assert parameters.loading_coil_resistance_ohm == pytest.approx(0.5)
    assert "12.000 µH" in dialog._form._coil_summary.text()


def test_vertical_loading_coil_q_and_resistance_stay_consistent(
    qtbot: QtBot,
) -> None:
    dialog = VerticalDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form
    form._coil_enabled.setChecked(True)
    form._frequency.setValue(14.1)
    form._coil_inductance.setValue(4.511)

    form._coil_q.setValue(100.0)

    reactance = inductive_reactance_ohm(
        inductance_h=4.511e-6,
        frequency_hz=14_100_000.0,
    )
    assert form._coil_resistance.value() == pytest.approx(
        reactance / 100.0,
        abs=0.001,
    )

    form._coil_resistance.setValue(2.0)

    assert form._coil_q.value() == pytest.approx(reactance / 2.0, abs=0.1)


def test_vertical_dialog_can_enable_a_top_hat(qtbot: QtBot) -> None:
    dialog = VerticalDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    form = dialog._form

    assert form._top_hat_enabled.isChecked() is False
    assert form._top_hat_radius.isEnabled() is False

    form._top_hat_enabled.setChecked(True)
    form._top_hat_radius.setValue(0.5)
    form._top_hat_wire_count.setValue(6)

    parameters = dialog.parameters()
    assert parameters.top_hat_enabled is True
    assert parameters.top_hat_radius_m == pytest.approx(0.5)
    assert parameters.top_hat_wire_count == 6
    assert form._top_hat_radius.isEnabled() is True


def test_loaded_vertical_dialog_uses_mobile_preset(qtbot: QtBot) -> None:
    dialog = VerticalDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        mobile=True,
    )
    qtbot.addWidget(dialog)
    parameters = dialog.parameters()

    assert dialog.windowTitle() == "Loaded vertical / mobile whip generator"
    assert parameters.height_m == pytest.approx(2.0)
    assert parameters.radial_count == 4
    assert parameters.radial_length_m == pytest.approx(1.0)
    assert parameters.loading_coil_enabled is True
    assert parameters.loading_coil_offset_m == pytest.approx(1.0)
    assert parameters.loading_coil_inductance_h == pytest.approx(10e-6)


def test_loaded_vertical_dialog_loads_the_published_mobile_example(
    qtbot: QtBot,
) -> None:
    from antennadesk.domain.antennas.vertical import (
        MOBILE_EXAMPLE_COIL_INDUCTANCE_H,
        MOBILE_EXAMPLE_FREQUENCY_HZ,
        MOBILE_EXAMPLE_HEIGHT_M,
    )

    dialog = VerticalDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        mobile=True,
    )
    qtbot.addWidget(dialog)

    dialog._example.click()

    parameters = dialog.parameters()
    assert parameters.frequency_hz == pytest.approx(MOBILE_EXAMPLE_FREQUENCY_HZ)
    assert parameters.height_m == pytest.approx(
        MOBILE_EXAMPLE_HEIGHT_M,
        abs=0.001,
    )
    assert parameters.radial_count == 0
    assert parameters.loading_coil_enabled is True
    assert parameters.loading_coil_offset_m == pytest.approx(0.0)
    assert parameters.loading_coil_inductance_h == pytest.approx(MOBILE_EXAMPLE_COIL_INDUCTANCE_H)
    assert parameters.loading_coil_resistance_ohm == pytest.approx(0.0)


def test_vertical_dialog_restores_a_loading_coil(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.vertical import VerticalParameters

    original = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=2.0,
        loading_coil_enabled=True,
        loading_coil_offset_m=1.0,
        loading_coil_inductance_h=15e-6,
        loading_coil_resistance_ohm=0.3,
    )
    dialog = VerticalDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        parameters=original,
    )
    qtbot.addWidget(dialog)

    restored = dialog.parameters()
    assert restored.loading_coil_enabled is True
    assert restored.loading_coil_offset_m == pytest.approx(1.0)
    assert restored.loading_coil_inductance_h == pytest.approx(15e-6)
    assert restored.loading_coil_resistance_ohm == pytest.approx(0.3)


def test_vertical_form_uses_per_field_units_when_auto(qtbot: QtBot) -> None:
    from antennadesk.ui.units import DisplayUnits, LengthPolicy
    from antennadesk.ui.widgets.vertical_form import VerticalForm

    form = VerticalForm(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        display_units=DisplayUnits(UnitSystem.METRIC, LengthPolicy.AUTO),
    )
    qtbot.addWidget(form)

    assert form._height_field.unit == "m"
    assert form._base_height_field.unit == "cm"
    assert form._radial_length_field.unit == "m"
    assert form._top_hat_radius_field.unit == "cm"


def test_vertical_form_applies_radial_presets_with_auto_units(qtbot: QtBot) -> None:
    from antennadesk.domain.common.units import wavelength_m
    from antennadesk.ui.units import DisplayUnits, LengthPolicy
    from antennadesk.ui.widgets.vertical_form import VerticalForm

    form = VerticalForm(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        display_units=DisplayUnits(UnitSystem.METRIC, LengthPolicy.AUTO),
    )
    qtbot.addWidget(form)
    index = form._radial_preset.findData("ground")
    assert index >= 0

    form._radial_preset.setCurrentIndex(index)

    parameters = form.parameters()
    assert parameters.base_height_m == pytest.approx(0.25)
    assert parameters.radial_length_m == pytest.approx(
        wavelength_m(parameters.frequency_hz) * 0.25,
        abs=1e-3,
    )


def test_vertical_dialog_edits_a_uniform_radial_droop(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.vertical import VerticalParameters

    original = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=10.0,
        base_height_m=3.0,
        radial_count=8,
        radial_length_m=5.0,
        radial_droop_deg=12.0,
    )
    dialog = VerticalDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        parameters=original,
    )
    qtbot.addWidget(dialog)
    form = dialog._form

    assert form._radial_droop.isEnabled() is True
    assert form._radial_droop.value() == pytest.approx(12.0)
    assert dialog.parameters().radial_droop_deg == pytest.approx(12.0)
    assert dialog.parameters().radial_tip_height_m == pytest.approx(original.radial_tip_height_m)

    form._radial_droop.setValue(20.0)
    parameters = dialog.parameters()
    assert parameters.radial_droop_deg == pytest.approx(20.0)
    assert parameters.radial_tip_height_m == pytest.approx(3.0 - 5.0 * math.sin(math.radians(20.0)))

    form._radial_count.setValue(0)
    assert form._radial_droop.isEnabled() is False


def test_vertical_dialog_clamps_droop_when_the_base_is_lowered(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.vertical import VerticalParameters

    dialog = VerticalDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        parameters=VerticalParameters(
            frequency_hz=7_100_000.0,
            height_m=10.0,
            base_height_m=3.0,
            radial_count=4,
            radial_length_m=5.0,
            radial_droop_deg=20.0,
        ),
    )
    qtbot.addWidget(dialog)
    form = dialog._form

    form._base_height.setValue(1.0)

    assert form._radial_droop.maximum() == pytest.approx(11.5)
    assert form._radial_droop.value() <= form._radial_droop.maximum()
    assert dialog.parameters().radial_tip_height_m > 0.0
