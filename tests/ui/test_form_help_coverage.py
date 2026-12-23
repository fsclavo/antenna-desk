# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Help coverage for the generator forms and their nested controls."""

from __future__ import annotations

import pytest
from helpers import assert_app_buttons_have_help, form_class_names_from_source
from PySide6.QtWidgets import QFormLayout, QLabel, QWidget
from pytestqt.qtbot import QtBot

from antennadesk.ui.dialogs.custom_antenna_dialog import CustomAntennaDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem
from antennadesk.ui.widgets.beverage_form import BeverageForm
from antennadesk.ui.widgets.biquad_form import BiquadForm
from antennadesk.ui.widgets.cobweb_form import CobwebForm
from antennadesk.ui.widgets.dipole_form import DipoleForm
from antennadesk.ui.widgets.discone_form import DisconeForm
from antennadesk.ui.widgets.dual_polarization_yagi_form import DualPolarizationYagiForm
from antennadesk.ui.widgets.eggbeater_form import EggbeaterForm
from antennadesk.ui.widgets.endfed_form import EndFedForm
from antennadesk.ui.widgets.fan_dipole_form import FanDipoleForm
from antennadesk.ui.widgets.flower_pot_form import FlowerPotForm
from antennadesk.ui.widgets.hexbeam_form import HexbeamForm
from antennadesk.ui.widgets.inverted_l_form import InvertedLForm
from antennadesk.ui.widgets.inverted_v_form import InvertedVForm
from antennadesk.ui.widgets.j_pole_form import JPoleForm
from antennadesk.ui.widgets.loaded_dipole_form import LoadedDipoleForm
from antennadesk.ui.widgets.log_periodic_form import LogPeriodicForm
from antennadesk.ui.widgets.magnetic_loop_form import MagneticLoopForm
from antennadesk.ui.widgets.moxon_form import MoxonForm
from antennadesk.ui.widgets.ocfd_form import OCFDForm
from antennadesk.ui.widgets.phased_beam_form import PhasedBeamForm
from antennadesk.ui.widgets.phased_vertical_form import PhasedVerticalForm
from antennadesk.ui.widgets.quad_beam_form import QuadBeamForm
from antennadesk.ui.widgets.quagi_form import QuagiForm
from antennadesk.ui.widgets.ringo_form import RingoForm
from antennadesk.ui.widgets.scv_form import ScvForm
from antennadesk.ui.widgets.stacked_yagi_form import StackedYagiForm
from antennadesk.ui.widgets.t2fd_form import T2FDForm
from antennadesk.ui.widgets.terminated_loop_form import TerminatedLoopForm
from antennadesk.ui.widgets.transmission_line_doublet_form import (
    TransmissionLineDoubletForm,
)
from antennadesk.ui.widgets.trap_dipole_form import TrapDipoleForm
from antennadesk.ui.widgets.trap_yagi_form import TrapYagiForm
from antennadesk.ui.widgets.trapped_vertical_form import TrappedVerticalForm
from antennadesk.ui.widgets.vertical_form import VerticalForm
from antennadesk.ui.widgets.yagi_form import YagiForm
from antennadesk.ui.widgets.zepp_form import ZeppForm

FORMS: tuple[type[QWidget], ...] = (
    BeverageForm,
    BiquadForm,
    CobwebForm,
    DipoleForm,
    DisconeForm,
    DualPolarizationYagiForm,
    EggbeaterForm,
    EndFedForm,
    FanDipoleForm,
    FlowerPotForm,
    HexbeamForm,
    InvertedLForm,
    InvertedVForm,
    JPoleForm,
    LoadedDipoleForm,
    LogPeriodicForm,
    MagneticLoopForm,
    MoxonForm,
    OCFDForm,
    PhasedVerticalForm,
    QuadBeamForm,
    QuagiForm,
    PhasedBeamForm,
    TerminatedLoopForm,
    RingoForm,
    ScvForm,
    StackedYagiForm,
    T2FDForm,
    TransmissionLineDoubletForm,
    TrapDipoleForm,
    TrapYagiForm,
    TrappedVerticalForm,
    VerticalForm,
    YagiForm,
    ZeppForm,
)


def test_form_help_matrix_covers_every_form_widget_module() -> None:
    assert {form_type.__name__ for form_type in FORMS} == form_class_names_from_source()


def _assert_form_rows_have_help(form: QWidget) -> None:
    checked = 0
    for layout in form.findChildren(QFormLayout):
        for row in range(layout.rowCount()):
            label_item = layout.itemAt(row, QFormLayout.ItemRole.LabelRole)
            field_item = layout.itemAt(row, QFormLayout.ItemRole.FieldRole)
            label = label_item.widget() if label_item is not None else None
            if not isinstance(label, QLabel) or not label.objectName():
                continue
            assert label.toolTip(), (type(form).__name__, label.objectName())
            assert label.toolTip() != label.objectName()
            field = field_item.widget() if field_item is not None else None
            if field is not None:
                assert field.toolTip(), (type(form).__name__, label.objectName())
            checked += 1
    assert checked, type(form).__name__


@pytest.mark.parametrize("form_type", FORMS, ids=lambda item: item.__name__)
def test_generator_form_rows_have_bilingual_help(
    qtbot: QtBot,
    form_type: type[QWidget],
) -> None:
    translator = Translator(Language.ENGLISH)
    form = form_type(translator, UnitSystem.METRIC)
    qtbot.addWidget(form)
    form.retranslate()

    _assert_form_rows_have_help(form)
    assert_app_buttons_have_help(form)

    translator.set_language(Language.SPANISH)
    form.retranslate()

    _assert_form_rows_have_help(form)
    assert_app_buttons_have_help(form)


def _label(form: QWidget, name: str) -> QLabel:
    return next(label for label in form.findChildren(QLabel) if label.objectName() == name)


@pytest.mark.parametrize("language", [Language.ENGLISH, Language.SPANISH])
def test_endfed_nested_loading_coil_controls_match_their_labels(
    qtbot: QtBot,
    language: Language,
) -> None:
    translator = Translator(language)
    form = EndFedForm(translator, UnitSystem.METRIC)
    qtbot.addWidget(form)
    form.retranslate()

    for key, control in (
        ("endfed.loading_coil_offset", form._loading_coil_offset),
        ("endfed.loading_coil_inductance", form._loading_coil_inductance),
        ("endfed.loading_coil_resistance", form._loading_coil_resistance),
        ("endfed.loading_coil_q", form._loading_coil_q),
    ):
        assert control.toolTip()
        assert control.toolTip() == _label(form, key).toolTip()


@pytest.mark.parametrize("language", [Language.ENGLISH, Language.SPANISH])
def test_vertical_nested_coil_and_top_hat_controls_match_their_labels(
    qtbot: QtBot,
    language: Language,
) -> None:
    translator = Translator(language)
    form = VerticalForm(translator, UnitSystem.METRIC)
    qtbot.addWidget(form)
    form.retranslate()

    for key, control in (
        ("vertical.loading_coil_offset", form._coil_offset),
        ("vertical.loading_coil_inductance", form._coil_inductance),
        ("vertical.loading_coil_resistance", form._coil_resistance),
        ("vertical.loading_coil_q", form._coil_q),
        ("vertical.top_hat_radius", form._top_hat_radius),
        ("vertical.top_hat_wires", form._top_hat_wire_count),
    ):
        assert control.toolTip()
        assert control.toolTip() == _label(form, key).toolTip()


def test_checkbox_and_action_help_is_wired(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)

    fan = FanDipoleForm(translator, UnitSystem.METRIC)
    qtbot.addWidget(fan)
    fan.retranslate()
    assert fan._add.toolTip()
    assert fan._remove.toolTip()

    yagi = YagiForm(translator, UnitSystem.METRIC)
    qtbot.addWidget(yagi)
    yagi.retranslate()
    assert yagi._add.toolTip()
    assert yagi._remove.toolTip()
    assert yagi._preset.toolTip()

    endfed = EndFedForm(translator, UnitSystem.METRIC)
    qtbot.addWidget(endfed)
    endfed.retranslate()
    assert endfed._bend_enabled.toolTip()
    assert endfed._counterpoise_enabled.toolTip()

    vertical = VerticalForm(translator, UnitSystem.METRIC)
    qtbot.addWidget(vertical)
    vertical.retranslate()
    assert vertical._coil_enabled.toolTip()
    assert vertical._top_hat_enabled.toolTip()

    custom = CustomAntennaDialog(translator, UnitSystem.METRIC)
    qtbot.addWidget(custom)
    assert custom._add.toolTip()
    assert custom._remove.toolTip()
    assert custom._add_radials.toolTip()
