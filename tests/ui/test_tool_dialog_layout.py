# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Measured layout registry for optimizer, analysis, and utility tool dialogs."""

from __future__ import annotations

import inspect
import re
from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import UUID

import pytest
from helpers import (
    assert_app_buttons_have_help,
    assert_dialog_action_row,
    assert_tool_dialog_layout,
    dialog_class_names_with_base,
    make_completed_result,
)
from main_window_support import FakeSolver
from PySide6.QtWidgets import QApplication, QDialog, QDialogButtonBox, QVBoxLayout, QWidget
from pytestqt.qtbot import QtBot
from qt_font_support import resolved_test_font

from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.geometry import Point3D
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.ocfd import OCFDParameters
from antennadesk.domain.antennas.wire import Wire
from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters
from antennadesk.domain.design.band_plan import default_band_plan
from antennadesk.domain.design.feed_connection import feed_connection_detail
from antennadesk.domain.measurement import Measurement, MeasurementPoint
from antennadesk.domain.optimization.registry import optimizer_availability
from antennadesk.domain.projects.project import DesignVariant, Project
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.reporting.journal_snapshot import journal_design_snapshot
from antennadesk.ui.dialogs.antenna_advisor_dialog import AntennaAdvisorDialog
from antennadesk.ui.dialogs.antenna_catalog_dialog import AntennaCatalogDialog
from antennadesk.ui.dialogs.balun_loss_dialog import BalunLossDialog
from antennadesk.ui.dialogs.band_analysis_dialog import BandAnalysisDialog
from antennadesk.ui.dialogs.bom_costs_dialog import BomCostsDialog
from antennadesk.ui.dialogs.comparison_dialog import ComparisonDialog
from antennadesk.ui.dialogs.component_calculator_dialog import ComponentCalculatorDialog
from antennadesk.ui.dialogs.construction_dialog import ConstructionDialog
from antennadesk.ui.dialogs.construction_record_dialog import ConstructionRecordDialog
from antennadesk.ui.dialogs.convergence_dialog import ConvergenceDialog
from antennadesk.ui.dialogs.custom_antenna_dialog import CustomAntennaDialog
from antennadesk.ui.dialogs.design_from_frequency_dialog import DesignFromFrequencyDialog
from antennadesk.ui.dialogs.doublet_dialog import DoubletDialog
from antennadesk.ui.dialogs.feed_chain_dialog import FeedChainDialog
from antennadesk.ui.dialogs.feed_connection_dialog import FeedConnectionDialog
from antennadesk.ui.dialogs.feed_line_dialog import FeedLineDialog
from antennadesk.ui.dialogs.g5rv_dialog import G5RVDialog
from antennadesk.ui.dialogs.guided_experiments_dialog import GuidedExperimentsDialog
from antennadesk.ui.dialogs.installation_profile_dialog import InstallationProfileDialog
from antennadesk.ui.dialogs.journal_comparison_dialog import (
    JournalComparisonDialog,
    JournalSnapshotChoice,
)
from antennadesk.ui.dialogs.journal_dialog import JournalDialog
from antennadesk.ui.dialogs.journal_entry_dialog import JournalEntryDialog
from antennadesk.ui.dialogs.live_tuning_dialog import LiveTuningDialog
from antennadesk.ui.dialogs.loads_dialog import LoadsDialog
from antennadesk.ui.dialogs.matching_network_dialog import MatchingNetworkDialog
from antennadesk.ui.dialogs.materials_reference_dialog import MaterialsReferenceDialog
from antennadesk.ui.dialogs.measurement_comparison_dialog import MeasurementComparisonDialog
from antennadesk.ui.dialogs.measurement_details_dialog import MeasurementDetailsDialog
from antennadesk.ui.dialogs.measurement_session_dialog import MeasurementSessionDialog
from antennadesk.ui.dialogs.measurement_sessions_dialog import MeasurementSessionsDialog
from antennadesk.ui.dialogs.parameter_sweep_dialog import ParameterSweepDialog
from antennadesk.ui.dialogs.preferences_dialog import PreferencesDialog
from antennadesk.ui.dialogs.preflight_dialog import PreflightDialog
from antennadesk.ui.dialogs.reference_library_dialog import ReferenceLibraryDialog
from antennadesk.ui.dialogs.robustness_dialog import RobustnessDialog
from antennadesk.ui.dialogs.scale_frequency_dialog import ScaleFrequencyDialog
from antennadesk.ui.dialogs.site_ground_dialog import SiteGroundDialog
from antennadesk.ui.dialogs.transmission_lines_dialog import TransmissionLinesDialog
from antennadesk.ui.dialogs.tuner_match_dialog import TunerMatchDialog
from antennadesk.ui.dialogs.tuning_assistant_dialog import TuningAssistantDialog
from antennadesk.ui.dialogs.vna_mapping_dialog import VnaMappingDialog
from antennadesk.ui.dialogs.zepp_dialog import ZeppDialog
from antennadesk.ui.dialogs.zs6bkw_dialog import ZS6BKWDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.preferences import FontSize, FontSizeController, UiPreferences
from antennadesk.ui.units import DisplayUnits, UnitSystem

LANGUAGES = (Language.ENGLISH, Language.SPANISH)
DESIGN_ID = UUID("00000000-0000-0000-0000-000000000001")


@dataclass(frozen=True, slots=True)
class ToolDialogCase:
    name: str
    frame: bool
    action_attr: str | None = None


# Every non-generator tool dialog exposed by the UI. Generator dialogs use the
# FormDialogFrame track (UX52-UX61) and are not part of this registry.
REGISTRY: tuple[ToolDialogCase, ...] = (
    ToolDialogCase("antenna_advisor", frame=False),
    ToolDialogCase("antenna_catalog", frame=False),
    ToolDialogCase("balun_loss", frame=False),
    ToolDialogCase("band_analysis", frame=False),
    ToolDialogCase("bom_costs", frame=False),
    ToolDialogCase("comparison", frame=True),
    ToolDialogCase("component_calculator", frame=False),
    ToolDialogCase("construction", frame=True),
    ToolDialogCase("construction_record", frame=False),
    ToolDialogCase("convergence", frame=False, action_attr="_close_button"),
    ToolDialogCase("custom_antenna", frame=False),
    ToolDialogCase("design_from_frequency", frame=False, action_attr="_apply"),
    ToolDialogCase("doublet", frame=False),
    ToolDialogCase("feed_chain", frame=False),
    ToolDialogCase("feed_connection", frame=False),
    ToolDialogCase("feed_line", frame=False),
    ToolDialogCase("g5rv", frame=False),
    ToolDialogCase("guided_experiments", frame=True),
    ToolDialogCase("installation_profile", frame=False),
    ToolDialogCase("journal", frame=True),
    ToolDialogCase("journal_comparison", frame=False),
    ToolDialogCase("journal_entry", frame=True),
    ToolDialogCase("live_tuning", frame=False, action_attr="_close"),
    ToolDialogCase("loads", frame=False),
    ToolDialogCase("matching_network", frame=True),
    ToolDialogCase("materials_reference", frame=False),
    ToolDialogCase("measurement_comparison", frame=True),
    ToolDialogCase("measurement_details", frame=False),
    ToolDialogCase("measurement_session", frame=False),
    ToolDialogCase("measurement_sessions", frame=True),
    ToolDialogCase("parameter_sweep", frame=True),
    ToolDialogCase("preferences", frame=False),
    ToolDialogCase("preflight", frame=False),
    ToolDialogCase("reference_library", frame=False),
    ToolDialogCase("robustness", frame=True),
    ToolDialogCase("scale_frequency", frame=False),
    ToolDialogCase("site_ground", frame=False),
    ToolDialogCase("transmission_lines", frame=False),
    ToolDialogCase("tuner_match", frame=False),
    ToolDialogCase("tuning_assistant", frame=True),
    ToolDialogCase("vna_mapping", frame=False),
    ToolDialogCase("zepp", frame=False),
    ToolDialogCase("zs6bkw", frame=False),
)

GENERATOR_DIALOGS = {
    "custom_antenna",
    "doublet",
    "g5rv",
    "zepp",
    "zs6bkw",
}


def _parameters() -> DipoleParameters:
    return DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0)


def _design(parameters: DipoleParameters | None = None) -> DesignVariant:
    parameters = parameters or _parameters()
    return DesignVariant(
        id=DESIGN_ID,
        name="40 m dipole",
        antenna_type="wire_dipole",
        parameters=parameters,
        antenna=parameters.to_antenna(name="40 m dipole"),
    )


def _spec() -> SimulationSpec:
    return SimulationSpec(
        frequency_plan=FrequencyPlan.single(7_100_000.0),
        far_field=FarFieldRequest(enabled=False),
    )


def _descriptor():
    availability = optimizer_availability(_parameters())
    assert availability.descriptor is not None
    return availability.descriptor


def _measurement(name: str, offset: float) -> Measurement:
    return Measurement(
        id=UUID(int=1 if name == "Before" else 2),
        name=name,
        created_at=datetime(2026, 11, 12, 14, 0, tzinfo=UTC),
        reference_impedance_ohm=50.0,
        points=(
            MeasurementPoint(7_000_000.0, complex(50.0 + offset, -10.0)),
            MeasurementPoint(7_100_000.0, complex(50.0 + offset, 0.0)),
            MeasurementPoint(7_200_000.0, complex(50.0 + offset, 10.0)),
        ),
    )


def _wire() -> dict[str, Wire]:
    return {
        "radiator": Wire(
            "radiator",
            Point3D(-10.0, 0.0, 8.0),
            Point3D(10.0, 0.0, 8.0),
            0.001,
            COPPER,
        )
    }


def _build(
    name: str,
    translator: Translator,
    qtbot: QtBot,
    project: Project,
) -> QDialog:
    design = project.designs[0]
    match name:
        case "antenna_advisor":
            dialog = AntennaAdvisorDialog(translator, UnitSystem.METRIC)
        case "antenna_catalog":
            dialog = AntennaCatalogDialog(translator)
        case "balun_loss":
            dialog = BalunLossDialog(translator)
        case "band_analysis":
            default = default_band_plan(
                OCFDParameters(frequency_hz=7_100_000.0, total_length_m=20.4)
            )
            dialog = BandAnalysisDialog(
                translator,
                default,
                current_frequency_hz=7_100_000.0,
            )
        case "bom_costs":
            dialog = BomCostsDialog(translator, project, design)
        case "comparison":
            dialog = ComparisonDialog(
                translator,
                project,
                {design.id: make_completed_result()},
            )
        case "component_calculator":
            dialog = ComponentCalculatorDialog(translator, UnitSystem.METRIC)
        case "construction":
            dialog = ConstructionDialog(translator, project, design, None)
        case "construction_record":
            dialog = ConstructionRecordDialog(translator, UnitSystem.METRIC, None)
        case "convergence":
            parameters = _parameters()
            dialog = ConvergenceDialog(
                translator,
                FakeSolver(),
                parameters.to_antenna(),
                _spec(),
            )
        case "custom_antenna":
            dialog = CustomAntennaDialog(translator, UnitSystem.METRIC)
        case "design_from_frequency":
            dialog = DesignFromFrequencyDialog(
                translator,
                UnitSystem.METRIC,
                initial_parameters=_parameters(),
            )
        case "doublet":
            dialog = DoubletDialog(translator, UnitSystem.METRIC)
        case "feed_chain":
            dialog = FeedChainDialog(
                translator,
                project,
                design,
                make_completed_result(),
            )
        case "feed_connection":
            yagi = YagiParameters(
                frequency_hz=14_100_000.0,
                elements=(
                    YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
                    YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
                ),
                height_m=10.0,
            )
            dialog = FeedConnectionDialog(
                translator,
                feed_connection_detail(yagi, yagi.to_antenna()),
            )
        case "feed_line":
            dialog = FeedLineDialog(translator, UnitSystem.METRIC)
        case "g5rv":
            dialog = G5RVDialog(translator, UnitSystem.METRIC)
        case "guided_experiments":
            dialog = GuidedExperimentsDialog(
                translator,
                UnitSystem.METRIC,
                FakeSolver(),
                _descriptor(),
                _design(),
                _spec(),
            )
        case "installation_profile":
            dialog = InstallationProfileDialog(translator, UnitSystem.METRIC)
        case "journal":
            dialog = JournalDialog(translator, project)
        case "journal_comparison":
            snapshot = journal_design_snapshot(project, design)
            dialog = JournalComparisonDialog(
                translator,
                (
                    JournalSnapshotChoice("Before", snapshot),
                    JournalSnapshotChoice("After", snapshot),
                ),
            )
        case "journal_entry":
            dialog = JournalEntryDialog(translator, project)
        case "live_tuning":
            dialog = LiveTuningDialog(
                translator,
                _parameters(),
                _spec(),
                FakeSolver(),
                lambda parameters: None,
            )
        case "loads":
            dialog = LoadsDialog(
                translator,
                UnitSystem.METRIC,
                {"radiator": 20.0},
                (),
            )
        case "matching_network":
            dialog = MatchingNetworkDialog(translator)
        case "materials_reference":
            dialog = MaterialsReferenceDialog(translator)
        case "measurement_comparison":
            before = _measurement("Before", 0.0)
            after = _measurement("After", 25.0)
            dialog = MeasurementComparisonDialog(
                translator,
                (before, after),
                initial_before_id=before.id,
                initial_after_id=after.id,
            )
        case "measurement_details":
            dialog = MeasurementDetailsDialog(translator, "field.csv")
        case "measurement_session":
            dialog = MeasurementSessionDialog(translator, project)
        case "measurement_sessions":
            dialog = MeasurementSessionsDialog(translator, project)
        case "parameter_sweep":
            dialog = ParameterSweepDialog(
                translator,
                UnitSystem.METRIC,
                FakeSolver(),
                _descriptor(),
                _design(),
                _spec(),
            )
        case "preferences":
            dialog = PreferencesDialog(translator, UiPreferences())
        case "preflight":
            dialog = PreflightDialog(translator, _preflight_report())
        case "reference_library":
            dialog = ReferenceLibraryDialog(translator)
        case "robustness":
            dialog = RobustnessDialog(
                translator,
                UnitSystem.METRIC,
                FakeSolver(),
                _descriptor(),
                _design(),
                _spec(),
            )
        case "scale_frequency":
            dialog = ScaleFrequencyDialog(translator, 144_000_000.0)
        case "site_ground":
            dialog = SiteGroundDialog(
                translator,
                DisplayUnits(UnitSystem.METRIC),
            )
        case "transmission_lines":
            dialog = TransmissionLinesDialog(
                translator,
                UnitSystem.METRIC,
                _wire(),
                (),
            )
        case "tuner_match":
            dialog = TunerMatchDialog(translator, make_completed_result())
        case "tuning_assistant":
            dialog = TuningAssistantDialog(
                translator,
                UnitSystem.METRIC,
                FakeSolver(),
                _design(),
                _measurement("Field", 0.0),
                _spec(),
            )
        case "vna_mapping":
            dialog = VnaMappingDialog(
                translator,
                ("frequency_hz", "resistance_ohm", "reactance_ohm"),
            )
        case "zepp":
            dialog = ZeppDialog(translator, UnitSystem.METRIC)
        case "zs6bkw":
            dialog = ZS6BKWDialog(translator, UnitSystem.METRIC)
        case _:
            raise AssertionError(f"unknown tool dialog case: {name}")
    qtbot.addWidget(dialog)
    return dialog


def _preflight_report():
    from antennadesk.domain.design.preflight import PreflightReport

    return PreflightReport()


def _action_widget(case: ToolDialogCase, dialog: QDialog) -> QWidget | None:
    if case.action_attr is not None:
        widget = getattr(dialog, case.action_attr, None)
        assert isinstance(widget, QWidget)
        return widget
    return dialog.findChild(QDialogButtonBox)


@pytest.mark.parametrize("language", LANGUAGES, ids=[language.value for language in LANGUAGES])
@pytest.mark.parametrize("case", REGISTRY, ids=[case.name for case in REGISTRY])
def test_tool_dialog_action_row_stays_inside_the_dialog(
    qtbot: QtBot,
    sample_project: Project,
    case: ToolDialogCase,
    language: Language,
) -> None:
    dialog = _build(case.name, Translator(language), qtbot, sample_project)
    assert_app_buttons_have_help(dialog)

    if case.frame:
        assert_tool_dialog_layout(dialog, qtbot)
    else:
        assert dialog.minimumSizeHint().height() <= 768, case.name
        assert_dialog_action_row(
            dialog,
            action=_action_widget(case, dialog),
        )


@pytest.mark.parametrize(
    "case",
    [case for case in REGISTRY if case.frame],
    ids=[case.name for case in REGISTRY if case.frame],
)
def test_migrated_tool_dialogs_support_large_font(
    qtbot: QtBot,
    sample_project: Project,
    case: ToolDialogCase,
) -> None:
    app = QApplication.instance()
    assert isinstance(app, QApplication)
    controller = FontSizeController(resolved_test_font(10.0))
    controller.apply(FontSize.LARGE)
    try:
        dialog = _build(case.name, Translator(Language.SPANISH), qtbot, sample_project)
        assert_tool_dialog_layout(dialog, qtbot)
    finally:
        controller.apply(FontSize.MEDIUM)


def test_guard_rejects_a_tall_dialog_without_a_scroll(qtbot: QtBot) -> None:
    dialog = QDialog()
    dialog.setWindowTitle("Tall fake body")
    layout = QVBoxLayout(dialog)
    body = QWidget()
    body.setMinimumHeight(1_200)
    layout.addWidget(body)
    box = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
    layout.addWidget(box)
    qtbot.addWidget(dialog)

    with pytest.raises(AssertionError):
        assert_dialog_action_row(dialog, action=box)


def test_registry_names_are_unique() -> None:
    names = [case.name for case in REGISTRY]

    assert len(names) == len(set(names))


def test_generator_dialogs_are_measured_without_the_tool_frame() -> None:
    by_name = {case.name: case for case in REGISTRY}

    for name in GENERATOR_DIALOGS:
        assert by_name[name].frame is False


def test_registry_and_optimizer_tracks_cover_every_tool_dialog_frame() -> None:
    registered = set(re.findall(r"dialog = (\w+Dialog)\(", inspect.getsource(_build)))
    specialized_optimizer = {
        "ElementOptimizationDialog",
        "FamilyOptimizationDialog",
        "OptimizationDialog",
        "SynthesisDialog",
    }
    tool_frames = dialog_class_names_with_base("ToolDialogFrame")

    assert (registered & tool_frames) | specialized_optimizer == tool_frames
