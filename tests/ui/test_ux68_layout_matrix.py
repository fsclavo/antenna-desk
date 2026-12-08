# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""UX68 full family and tool-dialog layout matrix."""

from __future__ import annotations

import pytest
from helpers import assert_tool_dialog_layout
from PySide6.QtWidgets import QApplication
from pytestqt.qtbot import QtBot
from qt_font_support import resolved_test_font
from test_family_optimization_layout import _dialog as _family_dialog
from test_family_optimization_layout import _matrix_cases
from test_tool_dialog_layout import REGISTRY, _build

from antennadesk.application.use_cases.optimize_antenna import OptimizeAntennaResult
from antennadesk.domain.antennas.hexbeam import published_hexbeam_multiband_parameters
from antennadesk.domain.optimization.engine import (
    CandidateEvaluation,
    OptimizationBudget,
    OptimizationStatus,
)
from antennadesk.domain.optimization.registry import optimizer_availability
from antennadesk.domain.projects.project import Project
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.preferences import FontSize, FontSizeController
from antennadesk.ui.theme import ThemeController, ThemePreference

SIZES = ((1_366, 768), (1_920, 965))
LANGUAGES = (Language.ENGLISH, Language.SPANISH)
FONT_SIZES = (FontSize.MEDIUM, FontSize.LARGE)
THEMES = (ThemePreference.LIGHT, ThemePreference.DARK)
FRAME_CASES = tuple(case for case in REGISTRY if case.frame)


def _representative_result(descriptor) -> OptimizeAntennaResult:
    values = dict(descriptor.initial_values)
    metrics = {
        "resistance_ohm": 50.0,
        "reactance_ohm": 0.0,
        "swr": 1.2,
        "max_gain_db": 2.1,
        "front_to_back_db": 12.0,
        "efficiency_percent": 82.0,
    }
    evaluation = CandidateEvaluation(
        index=1,
        values=values,
        score=1.0,
        feasible=True,
        metrics=metrics,
    )
    return OptimizeAntennaResult(
        status=OptimizationStatus.CONVERGED,
        best_parameters=descriptor.build_parameters(values),
        best_values=values,
        best_score=1.0,
        best_metrics=metrics,
        evaluations=(evaluation,),
        sensitivity=(),
        budget=OptimizationBudget(4, 4, patience=2),
        seed=1,
    )


@pytest.mark.parametrize("theme", THEMES, ids=[theme.value for theme in THEMES])
@pytest.mark.parametrize("font_size", FONT_SIZES, ids=[size.value for size in FONT_SIZES])
@pytest.mark.parametrize("language", LANGUAGES, ids=[language.value for language in LANGUAGES])
def test_family_optimizer_full_layout_matrix(
    qtbot: QtBot,
    theme: ThemePreference,
    font_size: FontSize,
    language: Language,
) -> None:
    app = QApplication.instance()
    assert isinstance(app, QApplication)
    theme_controller = ThemeController()
    font_controller = FontSizeController(resolved_test_font(10.0))
    theme_controller.apply(theme)
    font_controller.apply(font_size)
    try:
        for case in _matrix_cases():
            parameters = case.builder(case.frequencies[0])
            availability = optimizer_availability(parameters)
            assert availability.descriptor is not None
            dialog = _family_dialog(parameters, language=language)
            qtbot.addWidget(dialog)
            dialog._on_finished(_representative_result(availability.descriptor))
            assert_tool_dialog_layout(dialog, qtbot, sizes=SIZES)
            dialog.close()

        parameters = published_hexbeam_multiband_parameters(labels=("20m", "15m", "10m"))
        for label in ("20m", "15m", "10m"):
            availability = optimizer_availability(parameters, hexbeam_band=label)
            assert availability.descriptor is not None
            dialog = _family_dialog(parameters, hexbeam_band=label, language=language)
            qtbot.addWidget(dialog)
            dialog._on_finished(_representative_result(availability.descriptor))
            assert_tool_dialog_layout(dialog, qtbot, sizes=SIZES)
            dialog.close()
    finally:
        font_controller.apply(FontSize.MEDIUM)
        theme_controller.apply(ThemePreference.SYSTEM)


@pytest.mark.parametrize("language", LANGUAGES, ids=[language.value for language in LANGUAGES])
def test_migrated_tool_dialogs_dark_large_font(
    qtbot: QtBot,
    sample_project: Project,
    language: Language,
) -> None:
    app = QApplication.instance()
    assert isinstance(app, QApplication)
    theme_controller = ThemeController()
    font_controller = FontSizeController(resolved_test_font(10.0))
    theme_controller.apply(ThemePreference.DARK)
    font_controller.apply(FontSize.LARGE)
    try:
        for case in FRAME_CASES:
            dialog = _build(case.name, Translator(language), qtbot, sample_project)
            assert_tool_dialog_layout(dialog, qtbot, sizes=SIZES)
            dialog.close()
    finally:
        font_controller.apply(FontSize.MEDIUM)
        theme_controller.apply(ThemePreference.SYSTEM)
