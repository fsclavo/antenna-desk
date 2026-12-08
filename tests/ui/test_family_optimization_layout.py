# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Family optimizer configuration tabs and descriptor-driven visibility."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

from main_window_support import FakeSolver
from PySide6.QtCore import QPoint
from PySide6.QtWidgets import QWidget
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.hexbeam import published_hexbeam_multiband_parameters
from antennadesk.domain.optimization.descriptor import FamilyOptimizationObjective
from antennadesk.domain.optimization.registry import (
    SUPPORTED_OPTIMIZER_TYPES,
    optimizer_availability,
)
from antennadesk.domain.optimization.summary import OptimizationMode
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.ui.dialogs.family_optimization_dialog import FamilyOptimizationDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem

ROOT = Path(__file__).resolve().parents[2]


def _matrix_cases():
    path = ROOT / "tests" / "unit" / "optimization" / "test_frequency_family_matrix.py"
    spec = importlib.util.spec_from_file_location("optimizer_family_cases", path)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module.CASES


def _dialog(
    parameters,
    *,
    hexbeam_band: str | None = None,
    language: Language = Language.ENGLISH,
) -> FamilyOptimizationDialog:
    availability = optimizer_availability(parameters, hexbeam_band=hexbeam_band)
    assert availability.descriptor is not None, availability.reason_key
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(parameters.frequency_hz),
        far_field=FarFieldRequest(enabled=False),
    )
    return FamilyOptimizationDialog(
        Translator(language),
        UnitSystem.METRIC,
        FakeSolver(),
        availability.descriptor,
        spec,
    )


def _dipole_dialog(language: Language = Language.ENGLISH) -> FamilyOptimizationDialog:
    return _dialog(
        DipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            height_m=8.0,
        ),
        language=language,
    )


def test_family_dialog_has_three_configuration_tabs(qtbot: QtBot) -> None:
    dialog = _dipole_dialog()
    qtbot.addWidget(dialog)

    assert dialog._tabs.count() == 3
    assert dialog._tabs.tabText(0)
    assert dialog._tabs.tabText(1)
    assert dialog._tabs.tabText(2)
    assert dialog._tabs.currentWidget() is dialog._configuration_page


def test_scope_label_is_inside_the_configuration_page(qtbot: QtBot) -> None:
    dialog = _dipole_dialog()
    qtbot.addWidget(dialog)
    dialog.show()
    qtbot.wait(1)

    assert dialog._scope_label.isVisibleTo(dialog)
    assert dialog._scope_label.parent() is dialog._configuration_page
    assert dialog._scope.parent() is dialog._configuration_page
    tab_bar = dialog._tabs.tabBar()
    tab_bar_bottom = tab_bar.mapTo(dialog, QPoint(0, tab_bar.height())).y()
    scope_top = dialog._scope_label.mapTo(dialog, QPoint(0, 0)).y()
    assert scope_top >= tab_bar_bottom


def test_advanced_section_is_collapsed_until_toggled(qtbot: QtBot) -> None:
    dialog = _dipole_dialog()
    qtbot.addWidget(dialog)
    dialog.show()
    qtbot.wait(1)

    assert not dialog._advanced.isChecked()
    assert not dialog._advanced_content.isVisible()
    assert not dialog._seed.isVisible()

    dialog._advanced.setChecked(True)
    qtbot.wait(1)
    assert dialog._advanced_content.isVisible()
    assert dialog._seed.isVisible()
    assert dialog._workers.isVisible()

    dialog._advanced.setChecked(False)
    qtbot.wait(1)
    assert not dialog._advanced_content.isVisible()


def test_mode_and_objective_rows_are_hidden_when_inactive(qtbot: QtBot) -> None:
    dialog = _dipole_dialog()
    qtbot.addWidget(dialog)
    dialog.show()
    dialog._mode.setCurrentIndex(dialog._mode.findData(OptimizationMode.SINGLE.value))
    dialog._objective.setCurrentIndex(
        dialog._objective.findData(FamilyOptimizationObjective.TARGET_IMPEDANCE.value)
    )
    qtbot.wait(1)

    assert not dialog._band_edges.isVisible()
    assert not dialog._robust_tolerance.isVisible()
    assert dialog._target_r.isVisible()

    dialog._objective.setCurrentIndex(
        dialog._objective.findData(FamilyOptimizationObjective.MULTI_OBJECTIVE.value)
    )
    dialog._mode.setCurrentIndex(dialog._mode.findData(OptimizationMode.BAND_AWARE.value))
    qtbot.wait(1)
    assert dialog._band_edges.isVisible()
    assert not dialog._robust_tolerance.isVisible()
    assert not dialog._target_r.isVisible()
    assert dialog._weight_gain.isVisible()

    dialog._mode.setCurrentIndex(dialog._mode.findData(OptimizationMode.ROBUST.value))
    qtbot.wait(1)
    assert dialog._band_edges.isVisible()
    assert dialog._robust_tolerance.isVisible()


def test_all_supported_optimizer_types_build_the_same_tabs(qtbot: QtBot) -> None:
    covered: set[type] = set()
    for case in _matrix_cases():
        parameters = case.builder(case.frequencies[0])
        dialog = _dialog(parameters)
        qtbot.addWidget(dialog)
        assert dialog._tabs.count() == 3
        assert dialog._tabs.currentWidget() is dialog._configuration_page
        assert not dialog._advanced.isChecked()
        covered.add(type(parameters))
        dialog.close()

    assert covered == set(SUPPORTED_OPTIMIZER_TYPES)


def test_each_published_hexbeam_band_builds_the_tabs(qtbot: QtBot) -> None:
    parameters = published_hexbeam_multiband_parameters(labels=("20m", "15m", "10m"))
    for label in ("20m", "15m", "10m"):
        dialog = _dialog(parameters, hexbeam_band=label)
        qtbot.addWidget(dialog)
        assert dialog._tabs.count() == 3
        assert dialog._tabs.currentWidget() is dialog._configuration_page
        assert isinstance(dialog._configuration_page, QWidget)
        dialog.close()
