# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Runtime help-coverage guard for forms, dialogs, and Results controls.

QFormLayout rows with a named label must have help on both the label and its
field. Structural rows without a named label (buttons, hints, previews) are
intentionally skipped because their help is owned by the action/control test or
by the visible hint itself. OK/Cancel/Close buttons are not form rows and are
also outside this guard.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest
from helpers import assert_app_buttons_have_help, form_class_names_from_source
from PySide6.QtWidgets import QFormLayout, QLabel, QWidget
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.design.band_plan import default_band_plan
from antennadesk.ui.dialogs.antenna_catalog_dialog import AntennaCatalogDialog
from antennadesk.ui.dialogs.balun_loss_dialog import BalunLossDialog
from antennadesk.ui.dialogs.band_analysis_dialog import BandAnalysisDialog
from antennadesk.ui.dialogs.custom_antenna_dialog import CustomAntennaDialog
from antennadesk.ui.dialogs.design_from_frequency_dialog import (
    DesignFromFrequencyDialog,
)
from antennadesk.ui.dialogs.doublet_dialog import DoubletDialog
from antennadesk.ui.dialogs.eggbeater_dialog import EggbeaterDialog
from antennadesk.ui.dialogs.feed_line_dialog import FeedLineDialog
from antennadesk.ui.dialogs.g5rv_dialog import G5RVDialog
from antennadesk.ui.dialogs.loads_dialog import LoadsDialog
from antennadesk.ui.dialogs.matching_network_dialog import MatchingNetworkDialog
from antennadesk.ui.dialogs.preferences_dialog import PreferencesDialog
from antennadesk.ui.dialogs.zepp_dialog import ZeppDialog
from antennadesk.ui.dialogs.zs6bkw_dialog import ZS6BKWDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.preferences import UiPreferences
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
from antennadesk.ui.widgets.results_view import ResultsView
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

FORM_TYPES: tuple[type[QWidget], ...] = (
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

NO_FORM_ROWS = {
    # Direct search/list/detail widgets; covered by test_tool_dialog_help.
    "catalog": ("_search", "_list", "_detail"),
}

DIALOG_FACTORIES: tuple[tuple[str, Callable[[Translator], QWidget]], ...] = (
    ("g5rv", lambda translator: G5RVDialog(translator, UnitSystem.METRIC)),
    ("zs6bkw", lambda translator: ZS6BKWDialog(translator, UnitSystem.METRIC)),
    ("zepp", lambda translator: ZeppDialog(translator, UnitSystem.METRIC)),
    ("doublet", lambda translator: DoubletDialog(translator, UnitSystem.METRIC)),
    ("eggbeater", lambda translator: EggbeaterDialog(translator, UnitSystem.METRIC)),
    ("catalog", lambda translator: AntennaCatalogDialog(translator)),
    ("balun", lambda translator: BalunLossDialog(translator)),
    ("feed_line", lambda translator: FeedLineDialog(translator, UnitSystem.METRIC)),
    ("matching", lambda translator: MatchingNetworkDialog(translator)),
    ("custom", lambda translator: CustomAntennaDialog(translator, UnitSystem.METRIC)),
    ("preferences", lambda translator: PreferencesDialog(translator, UiPreferences())),
    (
        "loads",
        lambda translator: LoadsDialog(
            translator,
            UnitSystem.METRIC,
            {"radiator": 20.0},
            (),
        ),
    ),
    (
        "band_analysis",
        lambda translator: BandAnalysisDialog(
            translator,
            default_band_plan(
                DipoleParameters(
                    frequency_hz=7_100_000.0,
                    total_length_m=20.0,
                    height_m=8.0,
                )
            ),
            current_frequency_hz=7_100_000.0,
        ),
    ),
    (
        "estimate_dimensions",
        lambda translator: DesignFromFrequencyDialog(
            translator,
            UnitSystem.METRIC,
            initial_parameters=DipoleParameters(
                frequency_hz=7_100_000.0,
                total_length_m=20.0,
                height_m=8.0,
            ),
        ),
    ),
)


def test_form_help_matrix_covers_every_form_widget_module() -> None:
    assert {form_type.__name__ for form_type in FORM_TYPES} == form_class_names_from_source()


def _assert_channels(widget: QWidget, label: str) -> None:
    assert widget.toolTip(), label
    assert widget.whatsThis() == widget.toolTip(), label
    assert widget.accessibleDescription() == widget.toolTip(), label


def _assert_row_help(widget: QWidget) -> None:
    checked = 0
    for layout in widget.findChildren(QFormLayout):
        for row in range(layout.rowCount()):
            label_item = layout.itemAt(row, QFormLayout.ItemRole.LabelRole)
            field_item = layout.itemAt(row, QFormLayout.ItemRole.FieldRole)
            label = label_item.widget() if label_item is not None else None
            if not isinstance(label, QLabel) or not label.objectName():
                continue
            name = f"{type(widget).__name__}:{label.objectName()}"
            _assert_channels(label, name)
            field = field_item.widget() if field_item is not None else None
            if field is not None:
                _assert_channels(field, name)
                enabled = field.isEnabled()
                field.setEnabled(False)
                _assert_channels(field, name)
                field.setEnabled(enabled)
            checked += 1
    assert checked, type(widget).__name__


@pytest.mark.parametrize("form_type", FORM_TYPES, ids=lambda item: item.__name__)
@pytest.mark.parametrize("language", [Language.ENGLISH, Language.SPANISH])
def test_generator_form_rows_keep_help(
    qtbot: QtBot,
    form_type: type[QWidget],
    language: Language,
) -> None:
    translator = Translator(language)
    form = form_type(translator, UnitSystem.METRIC)
    qtbot.addWidget(form)
    form.retranslate()

    _assert_row_help(form)
    assert_app_buttons_have_help(form)


@pytest.mark.parametrize(("name", "factory"), DIALOG_FACTORIES, ids=lambda item: str(item))
@pytest.mark.parametrize("language", [Language.ENGLISH, Language.SPANISH])
def test_simple_dialog_rows_keep_help(
    qtbot: QtBot,
    name: str,
    factory: Callable[[Translator], QWidget],
    language: Language,
) -> None:
    dialog = factory(Translator(language))
    qtbot.addWidget(dialog)

    direct = NO_FORM_ROWS.get(name)
    if direct is not None:
        for attribute in direct:
            _assert_channels(getattr(dialog, attribute), f"{name}:{attribute}")
        assert_app_buttons_have_help(dialog)
        return

    _assert_row_help(dialog)
    assert_app_buttons_have_help(dialog)


@pytest.mark.parametrize("language", [Language.ENGLISH, Language.SPANISH])
def test_results_pattern_and_measurement_controls_keep_help(
    qtbot: QtBot,
    language: Language,
) -> None:
    translator = Translator(language)
    view = ResultsView(translator)
    qtbot.addWidget(view)

    for control in (
        view._pattern_frequency,
        view._azimuth_cut,
        view._elevation_cut,
        view._pattern_metric,
        view._pattern_scale,
        view._cp_gain_overlay,
        view._pattern_overlay_show,
        view._pattern_overlay_mode,
        view._measurement_selector,
        view._measurement_metric,
        view._measurement_edit,
        view._measurement_delete,
    ):
        _assert_channels(control, type(control).__name__)

    for control in (view._measurement_edit, view._measurement_delete):
        enabled = control.isEnabled()
        control.setEnabled(False)
        _assert_channels(control, type(control).__name__)
        control.setEnabled(enabled)
    assert_app_buttons_have_help(view)
