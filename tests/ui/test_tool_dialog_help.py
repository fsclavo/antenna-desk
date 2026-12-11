# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Focused help coverage for the remaining tool dialogs (UX79)."""

from __future__ import annotations

from main_window_support import FakeSolver
from pytestqt.qtbot import QtBot

from antennadesk.application.use_cases.optimize_elements import ElementOptimizationObjective
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.geometry import Point3D
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.wire import Wire
from antennadesk.domain.design.band_plan import default_band_plan
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.ui.dialogs.antenna_catalog_dialog import AntennaCatalogDialog
from antennadesk.ui.dialogs.balun_loss_dialog import BalunLossDialog
from antennadesk.ui.dialogs.band_analysis_dialog import BandAnalysisDialog
from antennadesk.ui.dialogs.construction_dialog import ConstructionDialog
from antennadesk.ui.dialogs.custom_antenna_dialog import CustomAntennaDialog
from antennadesk.ui.dialogs.element_optimization_dialog import (
    ElementOptimizationDialog,
    ElementOptimizationVariable,
)
from antennadesk.ui.dialogs.feed_line_dialog import FeedLineDialog
from antennadesk.ui.dialogs.loads_dialog import LoadsDialog
from antennadesk.ui.dialogs.matching_network_dialog import MatchingNetworkDialog
from antennadesk.ui.dialogs.preferences_dialog import PreferencesDialog
from antennadesk.ui.dialogs.transmission_lines_dialog import TransmissionLinesDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.preferences import UiPreferences
from antennadesk.ui.units import UnitSystem


def _assert_help(widget: object, name: str) -> None:
    tooltip = widget.toolTip()  # type: ignore[attr-defined]
    assert tooltip, name
    assert widget.whatsThis() == tooltip, name  # type: ignore[attr-defined]
    assert widget.accessibleDescription() == tooltip, name  # type: ignore[attr-defined]


def test_element_optimization_rows_have_help(qtbot: QtBot) -> None:
    def build(values: dict[str, float]) -> DipoleParameters:
        return DipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=values["length_m"],
            height_m=8.0,
        )

    translator = Translator(Language.ENGLISH)
    dialog = ElementOptimizationDialog(
        translator,
        UnitSystem.METRIC,
        FakeSolver(),
        SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
        title_key="element_optimize.yagi_title",
        variables=(ElementOptimizationVariable("length_m", "Length", 20.0),),
        build_parameters=build,
        objectives=(ElementOptimizationObjective.TARGET_IMPEDANCE,),
        default_frequency_hz=7_100_000.0,
    )
    qtbot.addWidget(dialog)

    for widget in (
        dialog._label_objective,
        dialog._objective,
        dialog._label_frequency,
        dialog._frequency,
        dialog._label_r,
        dialog._target_r,
        dialog._label_x,
        dialog._target_x,
        dialog._label_weight_gain,
        dialog._weight_gain,
        dialog._label_weight_fb,
        dialog._weight_fb,
        dialog._label_weight_swr,
        dialog._weight_swr,
        dialog._label_weight_efficiency,
        dialog._weight_efficiency,
        dialog._label_bound,
        dialog._bound_percent,
        dialog._label_evaluations,
        dialog._max_evaluations,
        dialog._label_samples,
        dialog._samples,
        dialog._label_passes,
        dialog._passes,
    ):
        assert widget.toolTip()

    translator.set_language(Language.SPANISH)
    dialog._retranslate()

    assert dialog._weight_gain.toolTip()
    assert dialog._bound_percent.toolTip()


def test_band_analysis_controls_have_help(qtbot: QtBot) -> None:
    default = default_band_plan(
        DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0)
    )
    dialog = BandAnalysisDialog(
        Translator(Language.ENGLISH),
        default,
        current_frequency_hz=7_100_000.0,
    )
    qtbot.addWidget(dialog)

    _assert_help(dialog._preset, "preset")
    _assert_help(dialog._table, "table")
    assert dialog._table.horizontalHeader().toolTip()
    for row in range(dialog._table.rowCount()):
        points = dialog._table.cellWidget(row, 2)
        assert points is not None
        assert points.toolTip()


def test_catalog_search_list_and_detail_have_help(qtbot: QtBot) -> None:
    dialog = AntennaCatalogDialog(Translator(Language.ENGLISH))
    qtbot.addWidget(dialog)

    _assert_help(dialog._search, "search")
    _assert_help(dialog._list, "list")
    _assert_help(dialog._detail, "detail")


def test_construction_save_actions_have_help(
    qtbot: QtBot,
    sample_project,  # type: ignore[no-untyped-def]
) -> None:
    dialog = ConstructionDialog(
        Translator(Language.ENGLISH),
        sample_project,
        sample_project.designs[0],
        None,
    )
    qtbot.addWidget(dialog)

    _assert_help(dialog._save, "save html")
    _assert_help(dialog._save_pdf, "save pdf")
    _assert_help(dialog._save_package, "save package")


def test_preferences_language_and_font_have_help(qtbot: QtBot) -> None:
    dialog = PreferencesDialog(Translator(Language.ENGLISH), UiPreferences())
    qtbot.addWidget(dialog)

    _assert_help(dialog._language, "language")
    _assert_help(dialog._font_size, "font size")


def test_loads_and_transmission_tables_have_help(qtbot: QtBot) -> None:
    loads = LoadsDialog(Translator(Language.ENGLISH), UnitSystem.METRIC, {"radiator": 20.0}, ())
    qtbot.addWidget(loads)
    _assert_help(loads._table, "loads table")

    wires = {
        "left": Wire(
            "left",
            Point3D(-10.0, 0.0, 8.0),
            Point3D(0.0, 0.0, 8.0),
            0.001,
            COPPER,
        ),
        "right": Wire(
            "right",
            Point3D(0.0, 0.0, 8.0),
            Point3D(10.0, 0.0, 8.0),
            0.001,
            COPPER,
        ),
    }
    lines = TransmissionLinesDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        wires,
        (),
    )
    qtbot.addWidget(lines)
    _assert_help(lines._table, "transmission table")


def test_custom_wire_table_has_coordinate_help(qtbot: QtBot) -> None:
    dialog = CustomAntennaDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    _assert_help(dialog._table, "wire table")
    assert "right-handed" in dialog._table.horizontalHeader().toolTip()
    _assert_help(dialog._add, "add wire")
    _assert_help(dialog._remove, "remove wire")
    _assert_help(dialog._add_radials, "add radials")


def test_enable_checkboxes_have_help(qtbot: QtBot) -> None:
    balun = BalunLossDialog(Translator(Language.ENGLISH))
    qtbot.addWidget(balun)
    _assert_help(balun._enabled, "balun enabled")

    feed = FeedLineDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(feed)
    _assert_help(feed._enabled, "feed line enabled")

    matching = MatchingNetworkDialog(Translator(Language.ENGLISH))
    qtbot.addWidget(matching)
    _assert_help(matching._enabled, "matching enabled")
