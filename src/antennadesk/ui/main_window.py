# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Main application window."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Literal
from uuid import UUID

from PySide6.QtCore import QTimer
from PySide6.QtGui import (
    QAction,
    QCloseEvent,
    QDragEnterEvent,
    QDragMoveEvent,
    QDropEvent,
    QFont,
    QShowEvent,
    QUndoStack,
)
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QGroupBox,
    QInputDialog,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMenu,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QSplitter,
    QStackedWidget,
    QTabWidget,
    QToolBar,
    QToolButton,
    QWidget,
)
from PySide6.QtWidgets import QWhatsThis as QWhatsThis

from ..application.cancellation import EventCancelToken
from ..application.pattern_resolution import (
    DEFAULT_PATTERN_STEP_DEG,
)
from ..application.ports.antenna_solver import AntennaSolver
from ..application.ports.nec_export import NecDeckExporter, PreflightRunner
from ..application.ports.project_repository import ProjectRepository
from ..application.project_payload import PreparedProject
from ..application.project_session import (
    LatestProjectResult,
    ProjectSession,
)
from ..application.simulation_specs import (
    CustomSweepOptions,
)
from ..application.use_cases.compare_designs import (
    ComparisonRun,
)
from ..application.use_cases.create_dipole_project import (
    CreateDipoleProject,
)
from ..application.use_cases.project_bundle import (
    BundleExportResult,
    BundleImportResult,
    ExportProjectBundle,
    ImportProjectBundle,
)
from ..application.use_cases.read_project import (
    ProjectReadResult,
)
from ..domain.antennas.antenna import AntennaModel
from ..domain.antennas.balun import BalunLoss
from ..domain.antennas.custom import CustomAntennaParameters
from ..domain.antennas.design import (
    AntennaDesignParameters,
)
from ..domain.antennas.feed_line import FeedLine
from ..domain.antennas.load import LumpedLoad
from ..domain.antennas.matching_network import (
    MatchingNetwork,
    MatchingNetworkPosition,
)
from ..domain.antennas.transmission_line import TransmissionLine
from ..domain.common.validation import Diagnostic
from ..domain.design.band_plan import (
    BandDefault,
    BandPlan,
)
from ..domain.design.comparison import (
    ComparisonBasis,
)
from ..domain.design.estimators import supports_estimation
from ..domain.design.frequency_scale import supports_frequency_scaling
from ..domain.design.matching_design import (
    MatchingNetworkDesign,
)
from ..domain.design.preflight import PreflightAction, PreflightReport
from ..domain.measurement import Measurement
from ..domain.optimization.registry import optimizer_availability
from ..domain.projects.project import DesignVariant, Project
from ..domain.simulation.band_result import BandAnalysisResult
from ..domain.simulation.budget import (
    PatternBudget,
)
from ..domain.simulation.frequency import FrequencyPlan
from ..domain.simulation.result import SimulationResult, SimulationStatus
from ..domain.simulation.run import SimulationRun
from ..domain.simulation.solver import SolverMetadata
from ..domain.simulation.spec import SimulationSpec
from ..importers.vna_csv import VnaColumnMapping
from . import (
    action_state_workflow,
    analysis_tools_workflow,
    comparison_workflow,
    configuration_workflow,
    construction_workflow,
    design_apply_workflow,
    design_editing_workflow,
    feed_matching_workflow,
    frequency_design_workflow,
    geometry_view_workflow,
    history_pattern_workflow,
    live_tuning_workflow,
    optimization_workflow,
    preferences_workflow,
    project_creation_workflow,
    project_export_workflow,
    project_import_workflow,
    project_open_workflow,
    project_recovery_workflow,
    project_save_workflow,
    project_state_workflow,
    project_variants_workflow,
    runtime_state_workflow,
    simulation_results_workflow,
    simulation_spec_workflow,
    simulation_workflow,
    window_events_workflow,
    window_helpers_workflow,
    window_utility_workflow,
)
from .catalog import CatalogContext
from .design_forms import FormBinding, FormPanel
from .dialogs.antenna_advisor_dialog import AntennaAdvisorDialog
from .dialogs.antenna_catalog_dialog import (
    AntennaCatalogDialog,
)
from .dialogs.balun_loss_dialog import BalunLossDialog
from .dialogs.band_analysis_dialog import BandAnalysisDialog
from .dialogs.bom_costs_dialog import BomCostsDialog
from .dialogs.comparison_dialog import ComparisonDialog
from .dialogs.component_calculator_dialog import (
    ComponentCalculatorDialog,
)
from .dialogs.construction_dialog import ConstructionDialog
from .dialogs.construction_record_dialog import ConstructionRecordDialog
from .dialogs.convergence_dialog import ConvergenceDialog
from .dialogs.custom_antenna_dialog import CustomAntennaDialog
from .dialogs.design_from_frequency_dialog import DesignFromFrequencyDialog
from .dialogs.feed_chain_dialog import FeedChainDialog
from .dialogs.feed_connection_dialog import FeedConnectionDialog
from .dialogs.feed_line_dialog import FeedLineDialog
from .dialogs.guided_experiments_dialog import GuidedExperimentsDialog
from .dialogs.installation_profile_dialog import InstallationProfileDialog
from .dialogs.inverted_l_dialog import InvertedLDialog
from .dialogs.inverted_v_dialog import InvertedVDialog
from .dialogs.journal_dialog import JournalDialog
from .dialogs.live_tuning_dialog import LiveTuningDialog
from .dialogs.loads_dialog import LoadsDialog
from .dialogs.magnetic_loop_dialog import MagneticLoopDialog
from .dialogs.matching_network_dialog import MatchingNetworkDialog
from .dialogs.materials_reference_dialog import MaterialsReferenceDialog
from .dialogs.measurement_comparison_dialog import MeasurementComparisonDialog
from .dialogs.measurement_details_dialog import MeasurementDetailsDialog
from .dialogs.measurement_sessions_dialog import MeasurementSessionsDialog
from .dialogs.ocfd_dialog import OCFDDialog
from .dialogs.parameter_sweep_dialog import ParameterSweepDialog
from .dialogs.preferences_dialog import PreferencesDialog
from .dialogs.preflight_dialog import PreflightDialog
from .dialogs.reference_library_dialog import ReferenceLibraryDialog
from .dialogs.robustness_dialog import RobustnessDialog
from .dialogs.scale_frequency_dialog import ScaleFrequencyDialog
from .dialogs.scv_dialog import ScvDialog
from .dialogs.site_ground_dialog import SiteGroundDialog
from .dialogs.transmission_lines_dialog import TransmissionLinesDialog
from .dialogs.tuner_match_dialog import TunerMatchDialog
from .dialogs.tuning_assistant_dialog import TuningAssistantDialog
from .dialogs.vertical_dialog import VerticalDialog
from .dialogs.yagi_dialog import YagiDialog
from .element_optimization_actions import (
    optimize_fan_dipole_elements,
    optimize_inverted_v_elements,
    optimize_loop_elements,
    optimize_moxon_elements,
    optimize_ringo_elements,
    optimize_vertical_elements,
    optimize_yagi_elements,
    optimize_zs6bkw_elements,
)
from .estimate_context import preserve_estimate_context
from .exporters import (
    ExportContext,
)
from .history import ProjectSnapshot, history_action
from .i18n import Language, Translator
from .import_actions import (
    choose_and_import_mmana,
    choose_and_import_nec,
    choose_vna_paths,
)
from .import_actions import (
    import_vna_paths as import_vna_files,
)
from .main_window_actions import MainWindowActionHost, bind_main_window_actions
from .main_window_translation import retranslate_window
from .main_window_ui import build_main_window_ui
from .optimization_actions import (
    run_family_optimization_dialog,
    run_length_optimization_dialog,
    run_synthesis_dialog,
)
from .preferences import (
    FontSize,
    FontSizeController,
    InMemoryPreferencesStore,
    LanguagePreference,
    PreferencesStore,
    SolverPreference,
    UiPreferences,
    clamp_geometry_panel_height,
)
from .project_io import ProjectIO
from .recent_actions import RecentProjectActions
from .recent_projects import InMemoryRecentProjectsStore, RecentProjectsStore
from .recovery import AutosaveRecovery
from .recovery_actions import RecoveryController
from .theme import ThemeController
from .units import UnitSystem
from .widgets.beverage_form import BeverageForm
from .widgets.biquad_form import BiquadForm
from .widgets.cobweb_form import CobwebForm
from .widgets.dipole_form import DipoleForm
from .widgets.discone_form import DisconeForm
from .widgets.dual_polarization_yagi_form import DualPolarizationYagiForm
from .widgets.eggbeater_form import EggbeaterForm
from .widgets.endfed_form import EndFedForm
from .widgets.fan_dipole_form import FanDipoleForm
from .widgets.feed_matching_summary import FeedMatchingSummary
from .widgets.flower_pot_form import FlowerPotForm
from .widgets.geometry_view import GeometryView
from .widgets.hexbeam_form import HexbeamForm
from .widgets.inverted_l_form import InvertedLForm
from .widgets.inverted_v_form import InvertedVForm
from .widgets.j_pole_form import JPoleForm
from .widgets.loaded_dipole_form import LoadedDipoleForm
from .widgets.log_periodic_form import LogPeriodicForm
from .widgets.magnetic_loop_form import MagneticLoopForm
from .widgets.moxon_form import MoxonForm
from .widgets.ocfd_form import OCFDForm
from .widgets.phased_beam_form import PhasedBeamForm
from .widgets.phased_vertical_form import PhasedVerticalForm
from .widgets.quad_beam_form import QuadBeamForm
from .widgets.quagi_form import QuagiForm
from .widgets.results_view import ResultsView
from .widgets.ringo_form import RingoForm
from .widgets.scv_form import ScvForm
from .widgets.stacked_yagi_form import StackedYagiForm
from .widgets.start_page import StartPage
from .widgets.t2fd_form import T2FDForm
from .widgets.task_progress import TaskProgressBar
from .widgets.terminated_loop_form import TerminatedLoopForm
from .widgets.transmission_line_doublet_form import TransmissionLineDoubletForm
from .widgets.trap_dipole_form import TrapDipoleForm
from .widgets.trap_yagi_form import TrapYagiForm
from .widgets.trapped_vertical_form import TrappedVerticalForm
from .widgets.vertical_form import VerticalForm
from .widgets.workflow_panel import NextStepPanel
from .widgets.yagi_form import YagiForm
from .widgets.zepp_form import ZeppForm
from .workers.band_analysis_worker import BandAnalysisWorker
from .workers.pattern_load_worker import PatternLoadWorker
from .workers.simulation_worker import SimulationWorker
from .workers.task_runner import TaskRunner
from .workflow import WorkflowContext, WorkflowMode


def project_size_action(estimated_bytes: int) -> Literal["ok", "warn", "block"]:
    """Classify an estimated compressed project size before a long run."""

    return simulation_workflow.project_size_action(estimated_bytes)


class MainWindow(MainWindowActionHost, QMainWindow):
    _form: DipoleForm
    _form_scroll: QScrollArea
    _ocfd_form: OCFDForm
    _ocfd_scroll: QScrollArea
    _vertical_form: VerticalForm
    _vertical_scroll: QScrollArea
    _inverted_v_form: InvertedVForm
    _inverted_v_scroll: QScrollArea
    _inverted_l_form: InvertedLForm
    _inverted_l_scroll: QScrollArea
    _magnetic_loop_form: MagneticLoopForm
    _magnetic_loop_scroll: QScrollArea
    _yagi_form: YagiForm
    _yagi_scroll: QScrollArea
    _stacked_yagi_form: StackedYagiForm
    _stacked_yagi_scroll: QScrollArea
    _dual_polarization_yagi_form: DualPolarizationYagiForm
    _dual_polarization_yagi_scroll: QScrollArea
    _moxon_form: MoxonForm
    _moxon_scroll: QScrollArea
    _fan_dipole_form: FanDipoleForm
    _fan_dipole_scroll: QScrollArea
    _trap_dipole_form: TrapDipoleForm
    _trap_dipole_scroll: QScrollArea
    _t2fd_form: T2FDForm
    _t2fd_scroll: QScrollArea
    _endfed_form: EndFedForm
    _endfed_scroll: QScrollArea
    _j_pole_form: JPoleForm
    _j_pole_scroll: QScrollArea
    _ringo_form: RingoForm
    _ringo_scroll: QScrollArea
    _flower_pot_form: FlowerPotForm
    _flower_pot_scroll: QScrollArea
    _cobweb_form: CobwebForm
    _cobweb_scroll: QScrollArea
    _scv_form: ScvForm
    _scv_scroll: QScrollArea
    _biquad_form: BiquadForm
    _biquad_scroll: QScrollArea
    _beverage_form: BeverageForm
    _beverage_scroll: QScrollArea
    _loaded_dipole_form: LoadedDipoleForm
    _loaded_dipole_scroll: QScrollArea
    _phased_vertical_form: PhasedVerticalForm
    _phased_vertical_scroll: QScrollArea
    _quad_beam_form: QuadBeamForm
    _quad_beam_scroll: QScrollArea
    _quagi_form: QuagiForm
    _quagi_scroll: QScrollArea
    _phased_beam_form: PhasedBeamForm
    _phased_beam_scroll: QScrollArea
    _terminated_loop_form: TerminatedLoopForm
    _terminated_loop_scroll: QScrollArea
    _eggbeater_form: EggbeaterForm
    _eggbeater_scroll: QScrollArea
    _trapped_vertical_form: TrappedVerticalForm
    _trapped_vertical_scroll: QScrollArea
    _log_periodic_form: LogPeriodicForm
    _log_periodic_scroll: QScrollArea
    _discone_form: DisconeForm
    _discone_scroll: QScrollArea
    _trap_yagi_form: TrapYagiForm
    _trap_yagi_scroll: QScrollArea
    _hexbeam_form: HexbeamForm
    _hexbeam_scroll: QScrollArea
    _doublet_form: TransmissionLineDoubletForm
    _doublet_scroll: QScrollArea
    _zepp_form: ZeppForm
    _zepp_scroll: QScrollArea
    _form_panels: tuple[FormPanel, ...]
    _form_registry: dict[type[AntennaDesignParameters], FormPanel]
    _form_bindings: dict[type[AntennaDesignParameters], FormBinding]
    _sweep_group: QGroupBox
    _sweep_mode_label: QLabel
    _sweep_mode: QComboBox
    _sweep_start_label: QLabel
    _sweep_start: QDoubleSpinBox
    _sweep_stop_label: QLabel
    _sweep_stop: QDoubleSpinBox
    _sweep_points_label: QLabel
    _sweep_points: QSpinBox
    _sweep_layout: QFormLayout
    _sweep_hint: QLabel
    _pattern_group: QGroupBox
    _custom_pattern_label: QLabel
    _custom_pattern_resolution: QComboBox
    _custom_pattern_frequency_label: QLabel
    _custom_pattern_frequency_mode: QComboBox
    _custom_pattern_status: QLabel
    _custom_pattern_layout: QFormLayout
    _band_group: QGroupBox
    _band_plan_label: QLabel
    _analyze_bands_button: QPushButton
    _solver_group: QGroupBox
    _solver_timeout_label: QLabel
    _solver_timeout: QSpinBox
    _solver_timeout_hint: QLabel
    _advanced_body: QWidget
    _custom_panel: QWidget
    _custom_title: QLabel
    _custom_summary: QLabel
    _custom_family: QLabel
    _custom_generator: QLabel
    _custom_edit: QPushButton
    _custom_generator_edit: QPushButton
    _custom_sweep_group: QGroupBox
    _custom_sweep: QCheckBox
    _custom_sweep_start: QDoubleSpinBox
    _custom_sweep_stop: QDoubleSpinBox
    _custom_sweep_points: QSpinBox
    _custom_sweep_center_hz: float | None
    _design_stack: QStackedWidget
    _apply_button: QPushButton
    _estimate_button: QPushButton
    _optimize_button: QPushButton
    _provenance_label: QLabel
    _feed_matching_summary: FeedMatchingSummary
    _workflow_panel: NextStepPanel
    _sidebar_tabs: QTabWidget
    _design_tab: QWidget
    _installation_label: QLabel
    _installation_edit: QPushButton
    _simulation_tab: QWidget
    _simulation_scroll: QScrollArea
    _design_tab_index: int
    _simulation_tab_index: int
    _design_panel: QWidget
    _geometry: GeometryView
    _hidden_dimension_texts: tuple[str, ...]
    _geometry_hidden_label: QLabel
    _results: ResultsView
    _geometry_body: QWidget
    _view_label: QLabel
    _view_combo: QComboBox
    _link_3d_views: QCheckBox
    _height_label: QLabel
    _height_combo: QComboBox
    _zoom_label: QLabel
    _zoom_combo: QComboBox
    _geometry_collapse_button: QToolButton
    _geometry_collapsed_bar: QToolButton
    _geometry_region: QWidget
    _right_splitter: QSplitter
    _main_splitter: QSplitter
    _start_page: StartPage
    _editor_panel: QSplitter
    _main_stack: QStackedWidget
    _toolbar: QToolBar
    _project_name_label: QLabel
    _project_name: QLineEdit
    _variant_label: QLabel
    _variant_combo: QComboBox
    _workflow_label: QLabel
    _workflow_combo: QComboBox
    _file_menu: QMenu
    _import_menu: QMenu
    _import_separator: QAction
    _export_menu: QMenu
    _edit_menu: QMenu
    _view_menu: QMenu
    _workflow_menu: QMenu
    _design_menu: QMenu
    _variants_menu: QMenu
    _custom_menu: QMenu
    _simulation_menu: QMenu
    _simulation_feed_separator: QAction
    _tools_menu: QMenu
    _help_menu: QMenu
    _status_label: QLabel
    _solver_label: QLabel
    _task_progress: TaskProgressBar

    def __init__(
        self,
        repository: ProjectRepository,
        solver: AntennaSolver | None,
        translator: Translator,
        unit_system: UnitSystem = UnitSystem.METRIC,
        parent: QWidget | None = None,
        *,
        preferences: PreferencesStore | None = None,
        recent_projects: RecentProjectsStore | None = None,
        recovery: AutosaveRecovery | None = None,
        font_size_controller: FontSizeController | None = None,
        language_preference: LanguagePreference | None = None,
        theme_controller: ThemeController | None = None,
        solver_factory: Callable[[Path], AntennaSolver] | None = None,
        solver_provider: Callable[[SolverPreference], AntennaSolver | None] | None = None,
        momwire_available: bool = False,
        preflight_runner: PreflightRunner | None = None,
        nec_deck_exporter: NecDeckExporter | None = None,
    ) -> None:
        super().__init__(parent)
        self.setAcceptDrops(True)
        self._repository = repository
        self._solver = solver
        self._solver_factory = solver_factory
        self._solver_provider = solver_provider
        self._momwire_available = momwire_available
        self._preflight_runner = preflight_runner
        self._nec_deck_exporter = nec_deck_exporter
        self._translator = translator
        self._project_io = ProjectIO(self, translator, repository)
        self._unit_system = unit_system
        self._language_preference = (
            language_preference if language_preference is not None else LanguagePreference.SYSTEM
        )
        self._preferences = preferences if preferences is not None else InMemoryPreferencesStore()
        self._recent_projects = (
            recent_projects if recent_projects is not None else InMemoryRecentProjectsStore()
        )
        self._recovery = recovery
        self._theme_controller = (
            theme_controller if theme_controller is not None else ThemeController()
        )
        loaded_preferences = self._preferences.load()
        self._solver_preference = loaded_preferences.solver
        self._autosave_enabled = loaded_preferences.autosave_enabled
        self._theme_controller.apply(loaded_preferences.theme)
        self._length_policy = loaded_preferences.length_policy
        self._workflow_mode = loaded_preferences.workflow_mode
        self._report_include_3d = loaded_preferences.report_include_3d
        self._report_include_band_3d = loaded_preferences.report_include_band_3d
        self._restore_last_project_preference = loaded_preferences.restore_last_project
        self._geometry_panel_visible = bool(loaded_preferences.geometry_panel_visible)
        self._geometry_panel_height = clamp_geometry_panel_height(
            loaded_preferences.geometry_panel_height
        )
        self._updating_geometry_panel = False
        self._geometry_panel_layout_applied = False
        self._last_applied_workflow_mode: WorkflowMode | None = None
        if font_size_controller is None:
            app = QApplication.instance()
            base_font = app.font() if isinstance(app, QApplication) else QFont()
            font_size_controller = FontSizeController(base_font)
        self._font_size_controller = font_size_controller

        self._project: Project | None = None
        self._session: ProjectSession | None = None
        self._design_id: UUID | None = None
        self._current_path: Path | None = None
        self._dirty = False
        self._design_dirty = False
        self._autosave_pending = False
        self._saving = False
        self._form_dirty = False
        self._project_name_updating = False
        self._updating_variants = False
        self._simulating = False
        self._last_result: SimulationResult | None = None
        self._simulation_results: dict[UUID, SimulationResult] = {}
        self._band_analysis_results: dict[UUID, BandAnalysisResult] = {}
        self._skip_lazy_result_load: UUID | None = None
        self._band_plans: dict[UUID, BandPlan] = {}
        self._selected_band_ids: dict[UUID, str] = {}
        self._simulation_design_id: UUID | None = None
        self._band_analysis_design_id: UUID | None = None
        self._workflow_reviewed_swr: set[UUID] = set()
        self._workflow_construction_viewed: set[UUID] = set()
        self._workflow_measurement_compared: set[UUID] = set()
        self._vna_column_mappings: dict[tuple[str, ...], VnaColumnMapping] = {}
        self._reported_run_errors: set[UUID] = set()
        self._retained_only_on_save = False
        self._loads: tuple[LumpedLoad, ...] = ()
        self._transmission_lines: tuple[TransmissionLine, ...] = ()
        self._feed_line: FeedLine | None = None
        self._matching_network: MatchingNetwork | None = None
        self._matching_network_position = MatchingNetworkPosition.FEEDPOINT
        self._matching_network_design: MatchingNetworkDesign | None = None
        self._balun_loss: BalunLoss | None = None
        self._current_balun = False
        self._custom_pattern_step_deg = DEFAULT_PATTERN_STEP_DEG
        self._custom_run_pattern_step_deg: float | None = None
        self._custom_pattern_frequency_count: int | None = None
        self._sweep_custom_initialized = False
        self._custom_last_budget: PatternBudget | None = None
        self._pending_pattern_diagnostic: Diagnostic | None = None
        self._last_status_key = "status.ready"
        self._active_task: str | None = None
        self._runner = TaskRunner(self)
        self._runner.succeeded.connect(self._on_worker_succeeded)
        self._runner.failed.connect(self._on_worker_failed)
        self._runner.finished.connect(self._on_worker_thread_finished)
        self._design_read_runner = TaskRunner(self)
        self._design_read_runner.succeeded.connect(self._on_design_read_succeeded)
        self._design_read_runner.failed.connect(self._on_design_read_failed)
        self._design_read_runner.finished.connect(self._on_design_read_finished)
        self._design_read_generation = 0
        self._design_read_active_generation = 0
        self._design_read_design_id: UUID | None = None
        self._design_read_pending: UUID | None = None
        self._pattern_runner = TaskRunner(self)
        self._pattern_runner.succeeded.connect(self._on_patterns_loaded)
        self._pattern_runner.failed.connect(self._on_patterns_failed)
        self._pattern_runner.finished.connect(self._on_patterns_finished)
        self._pattern_design_id: UUID | None = None
        self._pattern_run_id: UUID | None = None
        self._pattern_pending_run_id: UUID | None = None
        self._cancel_token: EventCancelToken | None = None
        self._comparison_dialog: ComparisonDialog | None = None
        self._comparison_basis: ComparisonBasis | None = None
        self._comparison_height_mapping: dict[UUID, tuple[bool, tuple[str, ...]]] = {}
        self._progress_started_at: float | None = None
        self._progress_timer = QTimer(self)
        self._progress_timer.setInterval(1000)
        self._progress_timer.timeout.connect(self._update_progress_elapsed)
        self._recovery_controller = RecoveryController(
            self,
            translator,
            lambda: self._recovery,
            self._autosave_now,
        )
        self._undo_stack = QUndoStack(self)
        self._undo_stack.setUndoLimit(50)
        self._history_restoring = False
        self._history_depth = 0
        self._clean_signature: tuple[object, ...] | None = None
        self._clean_run_ids: frozenset[UUID] = frozenset()

        self._build_actions()
        self._build_ui()
        self._recent_actions = RecentProjectActions(
            self._recent_projects,
            self._start_page,
            self,
            translator,
            lambda path, show_error: self._open_project_path(
                path,
                show_error=show_error,
            ),
            lambda message: self._show_error(message),
        )
        self._sync_workflow_controls()
        self._apply_workflow_mode()
        self._show_empty_state()
        self.retranslate()
        self._refresh_start_page_recents()
        if self._autosave_enabled and self._recovery_controller.available:
            self._recovery_controller.set_enabled(True)
        if self._recovery is not None or self._restore_last_project_preference:
            QTimer.singleShot(0, self._startup_recovery)

    def _build_actions(self) -> None:
        bind_main_window_actions(self)

    def _build_ui(self) -> None:
        """Build the complete main-window widget tree."""

        build_main_window_ui(self)

    def _on_sweep_mode_changed(self, _index: int) -> None:
        window_helpers_workflow._on_sweep_mode_changed(self, _index)

    def _update_sweep_controls(self) -> None:
        window_helpers_workflow._update_sweep_controls(self)

    def _initialize_sweep_from_template(self) -> None:
        window_helpers_workflow._initialize_sweep_from_template(self)

    def _refresh_auto_sweep_display(self, *, force: bool = False) -> None:
        runtime_state_workflow._refresh_auto_sweep_display(self, force=force)

    def retranslate(self) -> None:
        retranslate_window(self)

    def _update_title(self) -> None:
        runtime_state_workflow._update_title(self)

    def _update_provenance_label(self, design: DesignVariant | None) -> None:
        runtime_state_workflow._update_provenance_label(self, design)

    def _latest_project_result_for(
        self,
        project: Project,
        design_id: UUID,
    ) -> LatestProjectResult:
        return runtime_state_workflow._latest_project_result_for(self, project, design_id)

    def _latest_run_for(self, design_id: UUID) -> SimulationRun | None:
        return runtime_state_workflow._latest_run_for(self, design_id)

    def _latest_band_analysis_for(
        self,
        project: Project,
        design_id: UUID,
    ) -> BandAnalysisResult | None:
        return runtime_state_workflow._latest_band_analysis_for(self, project, design_id)

    def _materialize_session(self) -> None:
        runtime_state_workflow._materialize_session(self)

    def _has_compactable_history(self) -> bool:
        return runtime_state_workflow._has_compactable_history(self)

    def _report_run_error(self, design_id: UUID, error: Exception) -> None:
        runtime_state_workflow._report_run_error(self, design_id, error)

    def _remember_band_plan(self, analysis: BandAnalysisResult) -> None:
        runtime_state_workflow._remember_band_plan(self, analysis)

    def _default_band_default(self, design: DesignVariant) -> BandDefault:
        return runtime_state_workflow._default_band_default(self, design)

    def _default_band_for(self, design: DesignVariant) -> BandPlan:
        return runtime_state_workflow._default_band_for(self, design)

    def _current_band_plan(self, design: DesignVariant) -> BandPlan:
        return runtime_state_workflow._current_band_plan(self, design)

    def _update_band_plan_label(self) -> None:
        runtime_state_workflow._update_band_plan_label(self)

    def _invalidate_design_result(self, design_id: UUID | None) -> None:
        runtime_state_workflow._invalidate_design_result(self, design_id)

    def _update_status_text(self) -> None:
        runtime_state_workflow._update_status_text(self)

    def _start_indeterminate_progress(self, text_key: str) -> None:
        runtime_state_workflow._start_indeterminate_progress(self, text_key)

    def _start_determinate_progress(self, maximum: int, text_key: str) -> None:
        runtime_state_workflow._start_determinate_progress(self, maximum, text_key)

    def _update_progress_elapsed(self) -> None:
        runtime_state_workflow._update_progress_elapsed(self)

    def _finish_progress(self) -> None:
        runtime_state_workflow._finish_progress(self)

    def _active_solver_short_name(self) -> str:
        return runtime_state_workflow._active_solver_short_name(self)

    def _on_simulation_phase(self, phase: str) -> None:
        simulation_workflow._on_simulation_phase(self, phase)

    def _result_status_key(self, status: SimulationStatus) -> str:
        return runtime_state_workflow._result_status_key(self, status)

    @staticmethod
    def _solver_metadata(solver: AntennaSolver | None) -> SolverMetadata | None:
        return runtime_state_workflow._solver_metadata(solver)

    def _invalidate_results_for_solver_change(self) -> None:
        preferences_workflow._invalidate_results_for_solver_change(self)

    def _set_solver_preference(self, preference: SolverPreference) -> None:
        preferences_workflow._set_solver_preference(self, preference)

    def _update_solver_status(self) -> None:
        preferences_workflow._update_solver_status(self)

    def _update_actions(self) -> None:
        action_state_workflow._update_actions(
            self,
            supports_estimation=supports_estimation,
            supports_frequency_scaling=supports_frequency_scaling,
            optimizer_availability=optimizer_availability,
        )

    def _workflow_context(self) -> WorkflowContext:
        return action_state_workflow._workflow_context(self)

    def _update_workflow_ui(self) -> None:
        action_state_workflow._update_workflow_ui(self)

    def _set_workflow_mode(self, mode: WorkflowMode, *, save: bool = True) -> None:
        action_state_workflow._set_workflow_mode(self, mode, save=save)

    def _sync_workflow_controls(self) -> None:
        action_state_workflow._sync_workflow_controls(self)

    def _on_workflow_combo_changed(self, _index: int) -> None:
        action_state_workflow._on_workflow_combo_changed(self, _index)

    def _apply_workflow_mode(self) -> None:
        action_state_workflow._apply_workflow_mode(self)

    def _on_next_step_action(self, kind: object) -> None:
        action_state_workflow._on_next_step_action(self, kind)

    def _on_results_tab_changed(self, view: str) -> None:
        action_state_workflow._on_results_tab_changed(self, view)

    def _release_pattern_caches(self) -> None:
        history_pattern_workflow._release_pattern_caches(self)

    def _pattern_target_for_current_design(self) -> tuple[UUID, UUID] | None:
        return history_pattern_workflow._pattern_target_for_current_design(self)

    def _ensure_patterns_for_current_result(self) -> None:
        history_pattern_workflow._ensure_patterns_for_current_result(self)

    def _start_pattern_load(self, design_id: UUID, run_id: UUID) -> None:
        history_pattern_workflow._start_pattern_load(
            self,
            design_id,
            run_id,
            worker_service=PatternLoadWorker,
        )

    def _on_patterns_loaded(self, result: object) -> None:
        history_pattern_workflow._on_patterns_loaded(self, result)

    def _on_patterns_failed(self, error: object) -> None:
        history_pattern_workflow._on_patterns_failed(self, error)

    def _on_patterns_finished(self) -> None:
        history_pattern_workflow._on_patterns_finished(self)

    def _ensure_patterns_for_export(self) -> None:
        history_pattern_workflow._ensure_patterns_for_export(self)

    def _estimate_unavailable_message(self, parameters: AntennaDesignParameters) -> str:
        return window_helpers_workflow._estimate_unavailable_message(self, parameters)

    def _discard_form_changes_for_history(self, *, redo: bool) -> bool:
        return history_pattern_workflow._discard_form_changes_for_history(self, redo=redo)

    def _undo_project(self) -> None:
        history_pattern_workflow._undo_project(self)

    def _redo_project(self) -> None:
        history_pattern_workflow._redo_project(self)

    def _redo_stack_can_redo(self) -> bool:
        return history_pattern_workflow._redo_stack_can_redo(self)

    def _refresh_history_actions(self) -> None:
        history_pattern_workflow._refresh_history_actions(self)

    def _history_snapshot(self) -> ProjectSnapshot:
        return history_pattern_workflow._history_snapshot(self)

    def _current_project_signature(self) -> tuple[object, ...] | None:
        return history_pattern_workflow._current_project_signature(self)

    def _current_run_ids(self) -> frozenset[UUID]:
        return history_pattern_workflow._current_run_ids(self)

    def _update_dirty_from_signature(self) -> None:
        history_pattern_workflow._update_dirty_from_signature(self)

    def _record_history(
        self,
        label_key: str,
        before: ProjectSnapshot,
        after: ProjectSnapshot,
    ) -> None:
        history_pattern_workflow._record_history(self, label_key, before, after)

    def _restore_project_snapshot(self, snapshot: ProjectSnapshot) -> None:
        project_state_workflow._restore_project_snapshot(self, snapshot)

    def _populate_variants(self, target_id: UUID | None = None) -> None:
        project_state_workflow._populate_variants(self, target_id)

    def _set_variant_combo(self, design_id: UUID) -> None:
        project_state_workflow._set_variant_combo(self, design_id)

    def _update_custom_panel(self, design: DesignVariant) -> None:
        project_state_workflow._update_custom_panel(self, design)

    def _on_hexbeam_active_band_changed(self, band: str) -> None:
        window_helpers_workflow._on_hexbeam_active_band_changed(self, band)

    def _on_cobweb_active_band_changed(self, band: str) -> None:
        window_helpers_workflow._on_cobweb_active_band_changed(self, band)

    def _optimizer_hexbeam_band(self, parameters: AntennaDesignParameters | None) -> str | None:
        return window_helpers_workflow._optimizer_hexbeam_band(self, parameters)

    def _set_geometry_model(self, design: DesignVariant) -> None:
        window_helpers_workflow._set_geometry_model(self, design)

    def _build_form_bindings(self) -> dict[type[AntennaDesignParameters], FormBinding]:
        return window_helpers_workflow._build_form_bindings(self)

    def _select_design(self, design_id: UUID) -> None:
        project_state_workflow._select_design(self, design_id)

    @history_action("history.apply_design")
    def _on_variant_changed(self, *_args: object) -> None:
        project_state_workflow._on_variant_changed(self, *_args)

    def _show_empty_state(self) -> None:
        project_state_workflow._show_empty_state(self)

    def _set_project(
        self,
        project: Project,
        design_id: UUID,
        *,
        path: Path | None,
        dirty: bool,
        session: ProjectSession | None = None,
        read_result: ProjectReadResult | None = None,
    ) -> None:
        project_state_workflow._set_project(
            self,
            project,
            design_id,
            path=path,
            dirty=dirty,
            session=session,
            read_result=read_result,
        )

    def _commit_parameters(
        self,
        *,
        previous_design: DesignVariant,
        parameters: AntennaDesignParameters,
        project_name: str,
        loads_override: tuple[LumpedLoad, ...] | None,
        transmission_lines_override: tuple[TransmissionLine, ...] | None,
        attachments_changed: bool,
        refresh_attachments: bool,
        clear_last_result: bool,
    ) -> Project:
        return design_apply_workflow._commit_parameters(
            self,
            previous_design=previous_design,
            parameters=parameters,
            project_name=project_name,
            loads_override=loads_override,
            transmission_lines_override=transmission_lines_override,
            attachments_changed=attachments_changed,
            refresh_attachments=refresh_attachments,
            clear_last_result=clear_last_result,
        )

    def _apply_fields(self) -> Project:
        return design_apply_workflow._apply_fields(self)

    @history_action("history.apply_design")
    def apply_design(self) -> None:
        design_apply_workflow.apply_design(self)

    @history_action("history.feed_line")
    def configure_feed_line(self) -> None:
        feed_matching_workflow.configure_feed_line(
            self,
            dialog_service=FeedLineDialog,
        )

    def _current_matching_network_point(self) -> MatchingNetworkDesign | None:
        return feed_matching_workflow._current_matching_network_point(self)

    def _design_endfed_matching_network(self) -> None:
        feed_matching_workflow._design_endfed_matching_network(self)

    @history_action("history.matching_network")
    def configure_matching_network(self) -> None:
        feed_matching_workflow.configure_matching_network(
            self,
            dialog_service=MatchingNetworkDialog,
        )

    @history_action("history.matching_network")
    def create_matching_network_from_point(self, point: object) -> None:
        feed_matching_workflow.create_matching_network_from_point(
            self,
            point,
            dialog_service=MatchingNetworkDialog,
        )

    @history_action("history.matching_network")
    def remove_matching_network(self) -> None:
        feed_matching_workflow.remove_matching_network(self)

    def _set_matching_network(
        self,
        network: MatchingNetwork | None,
        design: MatchingNetworkDesign | None,
        position: MatchingNetworkPosition | None = None,
    ) -> None:
        feed_matching_workflow._set_matching_network(self, network, design, position)

    @history_action("history.balun_loss")
    def configure_balun_loss(self) -> None:
        feed_matching_workflow.configure_balun_loss(
            self,
            dialog_service=BalunLossDialog,
        )

    @history_action("history.current_balun")
    def set_current_balun(self, installed: bool) -> None:
        feed_matching_workflow.set_current_balun(self, installed)

    def show_component_calculators(self) -> None:
        configuration_workflow.show_component_calculators(
            self,
            dialog_service=ComponentCalculatorDialog,
        )

    @history_action("history.feed_line")
    def show_materials_reference(self) -> None:
        configuration_workflow.show_materials_reference(
            self,
            dialog_service=MaterialsReferenceDialog,
        )

    def show_feed_chain_budget(self) -> None:
        configuration_workflow.show_feed_chain_budget(
            self,
            dialog_service=FeedChainDialog,
        )

    def show_feed_connection(self) -> None:
        configuration_workflow.show_feed_connection(
            self,
            dialog_service=FeedConnectionDialog,
        )

    def _refresh_feed_matching_summary(self) -> None:
        configuration_workflow._refresh_feed_matching_summary(self)

    @history_action("history.installation_profile")
    def edit_installation_profile(self) -> None:
        configuration_workflow.edit_installation_profile(
            self,
            dialog_service=InstallationProfileDialog,
        )

    @history_action("history.site_ground")
    def show_site_ground(self) -> None:
        configuration_workflow.show_site_ground(
            self,
            dialog_service=SiteGroundDialog,
        )

    def _refresh_installation_summary(self) -> None:
        configuration_workflow._refresh_installation_summary(self)

    def _base_simulation_spec(self, design: DesignVariant) -> SimulationSpec:
        return simulation_spec_workflow._base_simulation_spec(self, design)

    def _simulation_model(self, design: DesignVariant) -> AntennaModel:
        return simulation_spec_workflow._simulation_model(self, design)

    def _supports_extended_thin_wire_kernel(self) -> bool:
        return simulation_spec_workflow._supports_extended_thin_wire_kernel(self)

    def _with_model_quality(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
    ) -> SimulationSpec:
        return simulation_spec_workflow._with_model_quality(self, model, spec)

    def _with_project_chain(
        self,
        parameters: AntennaDesignParameters,
        spec: SimulationSpec,
    ) -> SimulationSpec:
        return simulation_spec_workflow._with_project_chain(self, parameters, spec)

    def _family_simulation_spec(self, design: DesignVariant) -> SimulationSpec:
        return simulation_spec_workflow._family_simulation_spec(self, design)

    def _typed_simulation_spec(
        self,
        parameters: AntennaDesignParameters,
        *,
        active_hexbeam_band: str | None = None,
        active_cobweb_band: str | None = None,
    ) -> SimulationSpec:
        return simulation_spec_workflow._typed_simulation_spec(
            self,
            parameters,
            active_hexbeam_band=active_hexbeam_band,
            active_cobweb_band=active_cobweb_band,
        )

    def _candidate_spec_builder(
        self,
    ) -> Callable[[AntennaDesignParameters], SimulationSpec]:
        return simulation_spec_workflow._candidate_spec_builder(self)

    def _custom_sweep_options(self) -> CustomSweepOptions:
        return simulation_spec_workflow._custom_sweep_options(self)

    def _apply_sweep_override(
        self,
        design: DesignVariant,
        spec: SimulationSpec,
    ) -> SimulationSpec:
        return simulation_spec_workflow._apply_sweep_override(self, design, spec)

    def _replanned_spec(
        self,
        design: DesignVariant,
        spec: SimulationSpec,
        frequency_plan: FrequencyPlan,
    ) -> SimulationSpec:
        return simulation_spec_workflow._replanned_spec(self, design, spec, frequency_plan)

    @history_action("history.simulate")
    def simulate(self) -> None:
        simulation_workflow.simulate(self, worker_service=SimulationWorker)

    def run_convergence_study(self) -> None:
        simulation_workflow.run_convergence_study(
            self,
            dialog_service=ConvergenceDialog,
        )

    def analyze_bands(self) -> None:
        simulation_workflow.analyze_bands(
            self,
            dialog_service=BandAnalysisDialog,
        )

    def _start_band_analysis(
        self,
        design: DesignVariant,
        plan: BandPlan,
        parallel_workers: int = 1,
    ) -> None:
        simulation_workflow._start_band_analysis(
            self,
            design,
            plan,
            parallel_workers,
            worker_service=BandAnalysisWorker,
        )

    def _on_band_analysis_progress(self, index: int, total: int, band: str) -> None:
        simulation_results_workflow._on_band_analysis_progress(self, index, total, band)

    def _on_band_analysis_finished(self, analysis: BandAnalysisResult) -> None:
        simulation_results_workflow._on_band_analysis_finished(self, analysis)

    def _on_band_selected(self, band_result: object) -> None:
        simulation_results_workflow._on_band_selected(self, band_result)

    def _on_simulation_finished(self, result: SimulationResult) -> None:
        simulation_results_workflow._on_simulation_finished(self, result)

    def _on_simulation_failed(self, message: str) -> None:
        simulation_results_workflow._on_simulation_failed(self, message)

    def _on_worker_succeeded(self, result: object) -> None:
        simulation_results_workflow._on_worker_succeeded(self, result)

    def _on_worker_failed(self, message: object) -> None:
        simulation_results_workflow._on_worker_failed(self, message)

    def _on_worker_thread_finished(self) -> None:
        simulation_results_workflow._on_worker_thread_finished(self)

    def cancel_simulation(self) -> None:
        simulation_results_workflow.cancel_simulation(self)

    def _fit_spec_to_budget(self, model: object, spec: SimulationSpec) -> SimulationSpec:
        return simulation_spec_workflow._fit_spec_to_budget(self, model, spec)

    def _fit_band_specs_to_budget(
        self,
        model: object,
        specs: tuple[SimulationSpec, ...],
    ) -> tuple[tuple[SimulationSpec, ...], PatternBudget | None]:
        return simulation_spec_workflow._fit_band_specs_to_budget(self, model, specs)

    def _update_custom_sweep_controls(self) -> None:
        simulation_spec_workflow._update_custom_sweep_controls(self)

    def _custom_pattern_changed(self, _index: int) -> None:
        simulation_spec_workflow._custom_pattern_changed(self, _index)

    def _custom_pattern_frequency_changed(self, _index: int) -> None:
        simulation_spec_workflow._custom_pattern_frequency_changed(self, _index)

    def _custom_pattern_frequencies(
        self,
        frequency_plan: FrequencyPlan,
        preferred_frequency_hz: float,
    ) -> tuple[float, ...]:
        return simulation_spec_workflow._custom_pattern_frequencies(
            self,
            frequency_plan,
            preferred_frequency_hz,
        )

    def _update_custom_pattern_status(self) -> None:
        simulation_spec_workflow._update_custom_pattern_status(self)

    def _show_custom_pattern_budget(self, budget: object) -> None:
        simulation_spec_workflow._show_custom_pattern_budget(self, budget)

    def _suggested_project_name(
        self,
        parameters: AntennaDesignParameters,
        default_name: str,
    ) -> str:
        return project_creation_workflow._suggested_project_name(self, parameters, default_name)

    def _ask_project_name(self, default_name: str) -> str | None:
        return project_creation_workflow._ask_project_name(
            self,
            default_name,
            dialog_service=QInputDialog,
        )

    def _create_project_from_parameters(
        self,
        parameters: AntennaDesignParameters,
        *,
        default_name: str,
        feed_line: FeedLine | None = None,
        band_plan: BandPlan | None = None,
        description: str = "",
        ask_name: bool = True,
    ) -> bool:
        return project_creation_workflow._create_project_from_parameters(
            self,
            parameters,
            default_name=default_name,
            feed_line=feed_line,
            band_plan=band_plan,
            description=description,
            ask_name=ask_name,
            project_service=CreateDipoleProject,
        )

    def _mark_starting_dimensions_pristine(
        self,
        parameters: AntennaDesignParameters,
    ) -> None:
        project_creation_workflow._mark_starting_dimensions_pristine(self, parameters)

    @history_action("history.measurement_sessions")
    def edit_measurement_sessions(self) -> None:
        analysis_tools_workflow.edit_measurement_sessions(
            self,
            dialog_service=MeasurementSessionsDialog,
        )

    @history_action("history.project_journal")
    def edit_project_journal(self) -> None:
        analysis_tools_workflow.edit_project_journal(
            self,
            dialog_service=JournalDialog,
        )

    def compare_measurements(self, measurement: Measurement | None = None) -> None:
        analysis_tools_workflow.compare_measurements(
            self,
            measurement,
            dialog_service=MeasurementComparisonDialog,
        )

    def tolerance_robustness(self) -> None:
        analysis_tools_workflow.tolerance_robustness(
            self,
            dialog_service=RobustnessDialog,
        )

    @history_action("history.parameter_sweep")
    def parameter_sweep(self) -> None:
        analysis_tools_workflow.parameter_sweep(
            self,
            dialog_service=ParameterSweepDialog,
        )

    @history_action("history.guided_experiment")
    def guided_experiments(self) -> None:
        analysis_tools_workflow.guided_experiments(
            self,
            dialog_service=GuidedExperimentsDialog,
        )

    @history_action("history.tuning")
    def tune_measurement(self, measurement: Measurement | None = None) -> None:
        analysis_tools_workflow.tune_measurement(
            self,
            measurement,
            dialog_service=TuningAssistantDialog,
        )

    @history_action("history.measurement_edit")
    def edit_measurement(self, measurement: Measurement) -> None:
        analysis_tools_workflow.edit_measurement(
            self,
            measurement,
            dialog_service=MeasurementDetailsDialog,
        )

    @history_action("history.measurement_delete")
    def delete_measurement(self, measurement: Measurement) -> None:
        analysis_tools_workflow.delete_measurement(self, measurement)

    @history_action("history.measurement_import")
    def import_vna_data(self) -> None:
        project_import_workflow.import_vna_data(
            self,
            choose_paths=choose_vna_paths,
        )

    def import_vna_paths(self, paths: Sequence[Path]) -> None:
        project_import_workflow.import_vna_paths(
            self,
            paths,
            import_service=import_vna_files,
        )

    def import_nec_deck(self) -> None:
        project_import_workflow.import_nec_deck(
            self,
            import_service=choose_and_import_nec,
        )

    def import_mmana_file(self) -> None:
        project_import_workflow.import_mmana_file(
            self,
            import_service=choose_and_import_mmana,
        )

    def _tuning_supported(self, parameters: AntennaDesignParameters | None) -> bool:
        return analysis_tools_workflow._tuning_supported(parameters)

    def _sweep_supported(self, parameters: AntennaDesignParameters | None) -> bool:
        return analysis_tools_workflow._sweep_supported(parameters)

    def _robustness_supported(
        self,
        parameters: AntennaDesignParameters | None,
    ) -> bool:
        return analysis_tools_workflow._robustness_supported(parameters)

    def _measurement_session_names(self) -> dict[UUID, str]:
        return analysis_tools_workflow._measurement_session_names(self)

    def _refresh_measurements(self) -> None:
        analysis_tools_workflow._refresh_measurements(self)

    def _tabs_select_measurements(self) -> None:
        analysis_tools_workflow._tabs_select_measurements(self)

    @history_action("history.convert_custom")
    def convert_to_custom_wires(self) -> None:
        design_editing_workflow.convert_to_custom_wires(self)

    @history_action("history.edit_generator")
    def edit_generator(self) -> None:
        design_editing_workflow.edit_generator(
            self,
            dialog_services={
                "inverted_v": InvertedVDialog,
                "inverted_l": InvertedLDialog,
                "magnetic_loop": MagneticLoopDialog,
                "ocfd": OCFDDialog,
                "yagi": YagiDialog,
                "vertical": VerticalDialog,
                "scv": ScvDialog,
            },
        )

    @history_action("history.edit_custom")
    def edit_custom_wires(self) -> None:
        design_editing_workflow.edit_custom_wires(
            self,
            dialog_service=CustomAntennaDialog,
        )

    @history_action("history.change_template")
    def change_template(self) -> None:
        project_variants_workflow.change_template(
            self,
            catalog_service=AntennaCatalogDialog,
        )

    def show_reference_library(self) -> None:
        design_editing_workflow.show_reference_library(
            self,
            dialog_service=ReferenceLibraryDialog,
        )

    def show_antenna_advisor(self) -> None:
        design_editing_workflow.show_antenna_advisor(
            self,
            dialog_service=AntennaAdvisorDialog,
        )

    def _catalog_context(self) -> CatalogContext:
        return project_variants_workflow._catalog_context(self)

    def new_antenna_from_key(self, key: str) -> None:
        project_variants_workflow.new_antenna_from_key(self, key)

    def new_antenna(self) -> None:
        project_variants_workflow.new_antenna(
            self,
            catalog_service=AntennaCatalogDialog,
        )

    def new_dipole(self) -> None:
        self.new_antenna()

    def _refresh_start_page_recents(self) -> None:
        self._recent_actions.refresh()

    def _open_project_path(self, path: Path, *, show_error: bool = True) -> bool:
        return project_open_workflow._open_project_path(self, path, show_error=show_error)

    def _bind_project_read(self, result: ProjectReadResult) -> None:
        project_open_workflow._bind_project_read(self, result)

    def _start_design_read(self, design_id: UUID) -> None:
        project_open_workflow._start_design_read(self, design_id)

    def _on_design_read_succeeded(self, result: object) -> None:
        project_open_workflow._on_design_read_succeeded(self, result)

    def _on_design_read_failed(self, error: object) -> None:
        project_open_workflow._on_design_read_failed(self, error)

    def _on_design_read_finished(self) -> None:
        project_open_workflow._on_design_read_finished(self)

    def _offer_design_only_open(self, path: Path, message: str) -> bool:
        return project_open_workflow._offer_design_only_open(self, path, message)

    def open_project(self) -> None:
        project_open_workflow.open_project(self)

    def open_recent_project(self, path: str) -> None:
        project_recovery_workflow.open_recent_project(self, path)

    def remove_recent_project(self, path: str) -> None:
        project_recovery_workflow.remove_recent_project(self, path)

    def _restore_last_project(self) -> None:
        project_recovery_workflow._restore_last_project(self)

    def _autosave_now(self) -> bool:
        return project_recovery_workflow._autosave_now(self)

    def _on_autosave_finished(self, success: bool) -> None:
        project_recovery_workflow._on_autosave_finished(self, success)

    def _startup_recovery(self) -> None:
        project_recovery_workflow._startup_recovery(self)

    def open_example(self, kind: str) -> None:
        project_creation_workflow.open_example(self, kind)

    def save_project(self) -> bool:
        return project_save_workflow.save_project(self)

    def save_project_as(self) -> bool:
        return project_save_workflow.save_project_as(self)

    def save_design_only(self) -> bool:
        return project_save_workflow.save_design_only(self)

    def _bundle_suggested_path(self) -> Path:
        return project_save_workflow._bundle_suggested_path(self)

    @history_action("history.export_bundle")
    def export_project_bundle(self) -> None:
        project_save_workflow.export_project_bundle(
            self,
            export_service=ExportProjectBundle,
        )

    def import_project_bundle(self) -> None:
        project_save_workflow.import_project_bundle(
            self,
            import_service=ImportProjectBundle,
        )

    def _run_export_bundle(self, path: Path) -> BundleExportResult:
        return project_save_workflow._run_export_bundle(
            self,
            path,
            export_service=ExportProjectBundle,
        )

    def _run_import_bundle(
        self,
        bundle_path: Path,
        destination_parent: Path,
    ) -> BundleImportResult:
        return project_save_workflow._run_import_bundle(
            self,
            bundle_path,
            destination_parent,
            import_service=ImportProjectBundle,
        )

    def _show_bundle_missing_assets(self, assets: tuple[str, ...]) -> None:
        project_save_workflow._show_bundle_missing_assets(self, assets)

    def _save_to(
        self,
        path: Path,
        *,
        design_only: bool = False,
        retained_only: bool | None = None,
    ) -> bool:
        return project_save_workflow._save_to(
            self,
            path,
            design_only=design_only,
            retained_only=retained_only,
        )

    def _save_to_unchecked(
        self,
        path: Path,
        *,
        design_only: bool = False,
        retained_only: bool | None = None,
    ) -> bool:
        return project_save_workflow._save_to_unchecked(
            self,
            path,
            design_only=design_only,
            retained_only=retained_only,
        )

    def _confirm_save(self, prepared: PreparedProject, *, design_only: bool) -> bool:
        return project_save_workflow._confirm_save(
            self,
            prepared,
            design_only=design_only,
        )

    def _ask_oversized_project(self, size: int, limit: int) -> str:
        return project_save_workflow._ask_oversized_project(self, size, limit)

    def _handle_oversized_project(
        self,
        size: int,
        limit: int,
        *,
        path: Path,
    ) -> bool:
        return project_save_workflow._handle_oversized_project(
            self,
            size,
            limit,
            path=path,
        )

    def _maybe_save_changes(self) -> bool:
        return project_save_workflow._maybe_save_changes(self)

    @history_action("history.new_variant")
    def new_variant(self) -> None:
        project_variants_workflow.new_variant(self)

    @history_action("history.rename_variant")
    def rename_variant(self) -> None:
        project_variants_workflow.rename_variant(self)

    @history_action("history.delete_variant")
    def delete_variant(self) -> None:
        project_variants_workflow.delete_variant(self)

    @history_action("history.design_from_frequency")
    def design_from_frequency(self) -> None:
        frequency_design_workflow.design_from_frequency(
            self,
            dialog_service=DesignFromFrequencyDialog,
        )

    @history_action("history.scale_frequency")
    def scale_geometry_to_frequency(self) -> None:
        frequency_design_workflow.scale_geometry_to_frequency(
            self,
            dialog_service=ScaleFrequencyDialog,
        )

    def _preserve_estimate_context(
        self,
        previous: AntennaDesignParameters,
        estimated: AntennaDesignParameters,
    ) -> AntennaDesignParameters:
        """Keep fields that identify the current template or its matching."""

        return preserve_estimate_context(previous, estimated, self._translator)

    def _prepare_optimization(
        self,
        *,
        apply_form: bool = True,
    ) -> tuple[DesignVariant, AntennaSolver] | None:
        return optimization_workflow._prepare_optimization(
            self,
            apply_form=apply_form,
        )

    def _open_refinement_for_current_design(self) -> None:
        self.optimize_current_design()

    @history_action("history.optimize")
    def optimize_current_design(self) -> None:
        optimization_workflow.optimize_current_design(
            self,
            run_dialog_service=run_family_optimization_dialog,
        )

    def _optimizer_band_edges(self, design: DesignVariant) -> tuple[float, ...]:
        return optimization_workflow._optimizer_band_edges(self, design)

    @history_action("history.optimize")
    def optimize_length(self) -> None:
        optimization_workflow.optimize_length(
            self,
            run_service=run_length_optimization_dialog,
        )

    @history_action("history.optimize")
    def synthesize_dimensions(self) -> None:
        optimization_workflow.synthesize_dimensions(
            self,
            run_service=run_synthesis_dialog,
        )

    @history_action("history.optimize")
    def optimize_yagi_elements(self) -> None:
        optimization_workflow.optimize_yagi_elements(
            self,
            optimize_service=optimize_yagi_elements,
        )

    def optimize_fan_dipole_elements(self) -> None:
        optimization_workflow.optimize_fan_dipole_elements(
            self,
            optimize_service=optimize_fan_dipole_elements,
        )

    def optimize_moxon_elements(self) -> None:
        optimization_workflow.optimize_moxon_elements(
            self,
            optimize_service=optimize_moxon_elements,
        )

    def optimize_loop_elements(self) -> None:
        optimization_workflow.optimize_loop_elements(
            self,
            optimize_service=optimize_loop_elements,
        )

    def optimize_vertical_elements(self) -> None:
        optimization_workflow.optimize_vertical_elements(
            self,
            optimize_service=optimize_vertical_elements,
        )

    def optimize_inverted_v_elements(self) -> None:
        optimization_workflow.optimize_inverted_v_elements(
            self,
            optimize_service=optimize_inverted_v_elements,
        )

    def optimize_ringo_elements(self) -> None:
        optimization_workflow.optimize_ringo_elements(
            self,
            optimize_service=optimize_ringo_elements,
        )

    def optimize_zs6bkw_elements(self) -> None:
        optimization_workflow.optimize_zs6bkw_elements(
            self,
            optimize_service=optimize_zs6bkw_elements,
        )

    @history_action("history.loads")
    def edit_loads(self) -> None:
        construction_workflow.edit_loads(
            self,
            dialog_service=LoadsDialog,
        )

    @history_action("history.transmission_lines")
    def edit_transmission_lines(self) -> None:
        construction_workflow.edit_transmission_lines(
            self,
            dialog_service=TransmissionLinesDialog,
        )

    def _preflight_report_for_current_design(self) -> PreflightReport | None:
        return construction_workflow._preflight_report_for_current_design(self)

    def show_preflight(self) -> None:
        construction_workflow.show_preflight(
            self,
            dialog_service=PreflightDialog,
        )

    def _handle_preflight_action(self, action: PreflightAction) -> None:
        construction_workflow._handle_preflight_action(
            self,
            action,
            custom_parameters_type=CustomAntennaParameters,
        )

    @history_action("history.construction_record")
    def edit_construction_record(self) -> None:
        construction_workflow.edit_construction_record(
            self,
            dialog_service=ConstructionRecordDialog,
        )

    @history_action("history.bom_costs")
    def edit_bom_costs(self) -> None:
        construction_workflow.edit_bom_costs(
            self,
            dialog_service=BomCostsDialog,
        )

    def show_construction_sheet(self) -> None:
        construction_workflow.show_construction_sheet(
            self,
            dialog_service=ConstructionDialog,
        )

    def compare_variants(self) -> None:
        comparison_workflow.compare_variants(
            self,
            dialog_service=ComparisonDialog,
        )

    def _default_comparison_basis(self) -> ComparisonBasis:
        return comparison_workflow._default_comparison_basis(self)

    def _build_comparison_runs(
        self,
        basis: ComparisonBasis,
        design_ids: object,
    ) -> tuple[tuple[ComparisonRun, ...], dict[UUID, tuple[bool, tuple[str, ...]]]]:
        return comparison_workflow._build_comparison_runs(self, basis, design_ids)

    def _start_comparison(
        self,
        dialog: ComparisonDialog,
        basis: ComparisonBasis,
        design_ids: object,
    ) -> None:
        comparison_workflow._start_comparison(self, dialog, basis, design_ids)

    def _on_comparison_progress(self, index: int, total: int, name: str) -> None:
        comparison_workflow._on_comparison_progress(self, index, total, name)

    def _on_comparison_finished(self, outcome: object) -> None:
        comparison_workflow._on_comparison_finished(self, outcome)

    def _on_comparison_failed(self, message: str) -> None:
        comparison_workflow._on_comparison_failed(self, message)

    def _cancel_comparison_if_running(self) -> None:
        comparison_workflow._cancel_comparison_if_running(self)

    def _current_export_data(
        self,
    ) -> tuple[Project, DesignVariant, SimulationResult] | None:
        return project_export_workflow._current_export_data(self)

    def _design_export_context(self) -> ExportContext | None:
        return project_export_workflow._design_export_context(self)

    def _result_export_context(self) -> ExportContext | None:
        return project_export_workflow._result_export_context(self)

    def _run_export(self, action: Callable[..., Path | None], *args: object) -> None:
        project_export_workflow._run_export(self, action, *args)

    def export_csv(self) -> None:
        project_export_workflow.export_csv(self)

    def export_touchstone(self) -> None:
        project_export_workflow.export_touchstone(self)

    def export_sources_csv(self) -> None:
        project_export_workflow.export_sources_csv(self)

    def export_pattern_csv(self) -> None:
        project_export_workflow.export_pattern_csv(self)

    def export_pattern_png(self) -> None:
        project_export_workflow.export_pattern_png(self)

    def export_html_report(self) -> None:
        project_export_workflow.export_html_report(self)

    def export_pdf_report(self) -> None:
        project_export_workflow.export_pdf_report(self)

    def export_wire_schedule_csv(self) -> None:
        project_export_workflow.export_wire_schedule_csv(self)

    def export_bom_csv(self) -> None:
        project_export_workflow.export_bom_csv(self)

    def export_geometry_png(self) -> None:
        project_export_workflow.export_geometry_png(self)

    def export_geometry_svg(self) -> None:
        project_export_workflow.export_geometry_svg(self)

    def export_geometry_pdf(self) -> None:
        project_export_workflow.export_geometry_pdf(self)

    def export_geometry_dxf(self) -> None:
        project_export_workflow.export_geometry_dxf(self)

    def export_nec_deck(self) -> None:
        project_export_workflow.export_nec_deck(self)

    def _current_nec_deck(self) -> tuple[Project, DesignVariant, str] | None:
        return project_export_workflow._current_nec_deck(self)

    def copy_nec_deck(self) -> None:
        project_export_workflow.copy_nec_deck(self)

    def _unique_variant_name(self, base: str) -> str:
        return project_creation_workflow._unique_variant_name(self, base)

    def compact_simulation_history(self) -> None:
        window_utility_workflow.compact_simulation_history(self)

    def locate_solver(self) -> None:
        preferences_workflow.locate_solver(self)

    def _current_preferences(self) -> UiPreferences:
        return preferences_workflow._current_preferences(self)

    def _save_preferences(self) -> None:
        preferences_workflow._save_preferences(self)

    def _preferred_form_panel_width(self) -> int:
        return window_utility_workflow._preferred_form_panel_width(self)

    def _update_form_panel_widths(self) -> None:
        window_utility_workflow._update_form_panel_widths(self)

    def show_preferences(self) -> None:
        preferences_workflow.show_preferences(
            self,
            dialog_service=PreferencesDialog,
        )

    def _apply_preferences(self, preferences: UiPreferences) -> None:
        preferences_workflow._apply_preferences(self, preferences)

    def _on_show_geometry_panel_triggered(self, checked: bool) -> None:
        geometry_view_workflow._on_show_geometry_panel_triggered(self, checked)

    def _collapse_geometry_panel(self) -> None:
        geometry_view_workflow._collapse_geometry_panel(self)

    def _expand_geometry_panel(self) -> None:
        geometry_view_workflow._expand_geometry_panel(self)

    def _sync_geometry_panel_affordances(self, visible: bool) -> None:
        geometry_view_workflow._sync_geometry_panel_affordances(self, visible)

    def _set_right_splitter_sizes(
        self,
        geometry_height: int,
        results_height: int,
    ) -> None:
        geometry_view_workflow._set_right_splitter_sizes(
            self,
            geometry_height,
            results_height,
        )

    def _bounded_geometry_panel_height(self, total_height: int) -> int:
        return geometry_view_workflow._bounded_geometry_panel_height(
            self,
            total_height,
        )

    def _capture_geometry_panel_height(self) -> None:
        geometry_view_workflow._capture_geometry_panel_height(self)

    def _restore_geometry_panel_height(self) -> None:
        geometry_view_workflow._restore_geometry_panel_height(self)

    def _on_right_splitter_moved(self, pos: int, index: int) -> None:
        geometry_view_workflow._on_right_splitter_moved(self, pos, index)

    def _apply_geometry_panel_visibility(
        self,
        visible: bool,
        *,
        persist: bool,
        restore_height: bool = True,
        capture_height: bool = True,
    ) -> None:
        geometry_view_workflow._apply_geometry_panel_visibility(
            self,
            visible,
            persist=persist,
            restore_height=restore_height,
            capture_height=capture_height,
        )

    def _set_geometry_panel_visible(self, visible: bool) -> None:
        geometry_view_workflow._set_geometry_panel_visible(self, visible)

    def _set_language(self, language: Language) -> None:
        window_utility_workflow._set_language(self, language)

    def _set_font_size(self, size: FontSize) -> None:
        window_utility_workflow._set_font_size(self, size)

    def _apply_unit_system_to_forms(self, unit_system: UnitSystem) -> None:
        window_utility_workflow._apply_unit_system_to_forms(self, unit_system)

    def _set_unit_system(self, unit_system: UnitSystem) -> None:
        window_utility_workflow._set_unit_system(self, unit_system)

    def _on_view_mode_changed(self) -> None:
        geometry_view_workflow._on_view_mode_changed(self)

    def _on_camera_link_toggled(self, checked: bool) -> None:
        geometry_view_workflow._on_camera_link_toggled(self, checked)

    def _on_geometry_camera_changed(self, yaw_deg: float, pitch_deg: float) -> None:
        geometry_view_workflow._on_geometry_camera_changed(self, yaw_deg, pitch_deg)

    def _on_pattern_camera_changed(self, yaw_deg: float, pitch_deg: float) -> None:
        geometry_view_workflow._on_pattern_camera_changed(self, yaw_deg, pitch_deg)

    def _on_hidden_dimensions_changed(self, values: object) -> None:
        geometry_view_workflow._on_hidden_dimensions_changed(self, values)

    def _update_hidden_label(self) -> None:
        geometry_view_workflow._update_hidden_label(self)

    def _auto_select_view(self, design: DesignVariant) -> None:
        geometry_view_workflow._auto_select_view(self, design)

    def _update_height_control(self) -> None:
        geometry_view_workflow._update_height_control(self)

    def _on_height_scale_changed(self) -> None:
        geometry_view_workflow._on_height_scale_changed(self)

    def _on_zoom_changed(self) -> None:
        geometry_view_workflow._on_zoom_changed(self)

    def _sync_zoom_combo(self, factor: float) -> None:
        geometry_view_workflow._sync_zoom_combo(self, factor)

    def _mark_project_dirty(self, *, design: bool = True) -> None:
        window_helpers_workflow._mark_project_dirty(self, design=design)

    def _on_form_changed(self) -> None:
        window_utility_workflow._on_form_changed(self)

    def _project_name_changed(self, _text: str) -> None:
        window_utility_workflow._project_name_changed(self, _text)

    def show_live_tuning(self) -> None:
        live_tuning_workflow.show_live_tuning(
            self,
            dialog_service=LiveTuningDialog,
        )

    def _apply_live_tuning(
        self,
        design: DesignVariant,
        parameters: AntennaDesignParameters,
    ) -> None:
        live_tuning_workflow._apply_live_tuning(self, design, parameters)

    def show_tuner_matchability(self) -> None:
        live_tuning_workflow.show_tuner_matchability(
            self,
            dialog_service=TunerMatchDialog,
        )

    def show_about(self) -> None:
        live_tuning_workflow.show_about(self)

    def _show_solver_policy_errors(self, errors: tuple[Diagnostic, ...]) -> None:
        window_helpers_workflow._show_solver_policy_errors(self, errors)

    def _validation_text(self, error: BaseException) -> str:
        return window_helpers_workflow._validation_text(self, error)

    def _show_error(self, message: str) -> None:
        window_helpers_workflow._show_error(
            self,
            message,
            message_box=QMessageBox,
        )

    def dragEnterEvent(self, event: QDragEnterEvent) -> None:
        window_events_workflow.dragEnterEvent(self, event)

    def dragMoveEvent(self, event: QDragMoveEvent) -> None:
        window_events_workflow.dragMoveEvent(self, event)

    def dropEvent(self, event: QDropEvent) -> None:
        window_events_workflow.dropEvent(self, event)

    def showEvent(self, event: QShowEvent) -> None:
        super().showEvent(event)
        window_events_workflow._on_window_shown(self)

    def closeEvent(self, event: QCloseEvent) -> None:
        window_events_workflow.closeEvent(self, event)
