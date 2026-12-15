# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Generic family-driven antenna optimizer dialog."""

from __future__ import annotations

import math
import time
from collections.abc import Callable
from enum import StrEnum

from PySide6.QtCore import Qt
from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFileDialog,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QSizePolicy,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from ...application.cancellation import EventCancelToken
from ...application.ports.antenna_solver import AntennaSolver
from ...application.use_cases.optimize_antenna import (
    MAX_SEED_RUNS,
    OptimizeAntennaCommand,
    OptimizeAntennaResult,
)
from ...domain.antennas.design import AntennaDesignParameters
from ...domain.antennas.moxon import (
    MoxonParameters,
    moxon_geometry_near_limit,
    validate_moxon_geometry,
)
from ...domain.common import units
from ...domain.optimization.constraints import OptimizationMetric, SoftConstraint
from ...domain.optimization.descriptor import (
    AntennaOptimizerDescriptor,
    FamilyOptimizationObjective,
    OptimizationWeights,
)
from ...domain.optimization.engine import (
    BudgetProfile,
    CandidateEvaluation,
    OptimizationStatus,
    budget_for,
)
from ...domain.optimization.summary import (
    OptimizationMode,
    OptimizationRecommendation,
    OptimizationSummary,
    RecommendationSeverity,
)
from ...domain.optimization.variables import OptimizationVariable, VariableKind
from ...domain.simulation.spec import SimulationSpec
from ...reporting.optimizer_csv import write_optimization_csv
from ..help import apply_help
from ..i18n import Translator
from ..parallelism import MAX_UI_PARALLEL_WORKERS, default_parallel_workers
from ..units import DisplayUnits, LengthPolicy, UnitSystem
from ..widgets.form_units import LengthField, LengthFieldSpec
from ..widgets.task_progress import TaskProgressBar, TaskProgressState
from ..widgets.tool_dialog import ToolDialogFrame
from ..workers.family_optimization_worker import FamilyOptimizationWorker
from ..workers.task_runner import TaskRunner

_OBJECTIVE_KEYS = {
    FamilyOptimizationObjective.TARGET_IMPEDANCE: "optimize.target_impedance_objective",
    FamilyOptimizationObjective.MIN_SWR: "optimize.min_swr_edges_objective",
    FamilyOptimizationObjective.MIN_SWR_OPERATING: "optimize.min_swr_operating_objective",
    FamilyOptimizationObjective.MAX_GAIN: "optimize.max_gain_objective",
    FamilyOptimizationObjective.MAX_CP_GAIN: "optimize.max_cp_gain_objective",
    FamilyOptimizationObjective.MIN_AXIAL_RATIO: "optimize.min_axial_ratio_objective",
    FamilyOptimizationObjective.MAX_FRONT_TO_BACK: "element_optimize.objective.max_front_to_back",
    FamilyOptimizationObjective.MAX_RDF: "optimize.max_rdf_objective",
    FamilyOptimizationObjective.MAX_NULL_DEPTH: "optimize.max_null_depth_objective",
    FamilyOptimizationObjective.MAX_EFFICIENCY: "optimize.max_efficiency_objective",
    FamilyOptimizationObjective.MAX_BANDWIDTH: "optimize.max_bandwidth_objective",
    FamilyOptimizationObjective.MULTI_OBJECTIVE: "optimize.balanced_objective",
}
THOROUGH_DEFAULT_SEED_RUNS = 3

_RESULT_RANK = 0
_RESULT_PARETO = 1
_RESULT_ITERATION = 2
_RESULT_SCORE = 3
_RESULT_RESISTANCE = 4
_RESULT_REACTANCE = 5
_RESULT_SWR = 6
_RESULT_GAIN = 7
_RESULT_FRONT_TO_BACK = 8
_RESULT_EFFICIENCY = 9
_RESULT_MESSAGE = 10
_RESULT_COLUMNS = 11

_DETAIL_METRIC_LABELS = {
    "resistance_ohm": "table.resistance",
    "reactance_ohm": "table.reactance",
    "swr": "table.swr",
    "max_gain_db": "optimize.gain",
    "front_to_back_db": "yagi_optimize.front_to_back",
    "rdf_db": "optimize.rdf",
    "null_depth_db": "optimize.null_depth",
    "efficiency_percent": "optimize.efficiency",
}


class BandPlanSource(StrEnum):
    """Where the band-aware scoring frequencies came from."""

    CURRENT_PLAN = "current_plan"
    MANUAL = "manual"
    FALLBACK = "fallback"


class FamilyOptimizationDialog(ToolDialogFrame):
    """One dialog for every registered family optimizer."""

    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        solver: AntennaSolver,
        descriptor: AntennaOptimizerDescriptor,
        base_spec: SimulationSpec,
        parent: QWidget | None = None,
        *,
        topology_label: str | None = None,
        target_band_label: str | None = None,
        band_edges_hz: tuple[float, ...] = (),
        band_plan_source: BandPlanSource | None = None,
        band_plan_bands: int = 0,
        operating_frequencies_hz: tuple[float, ...] = (),
        last_summary: OptimizationSummary | None = None,
        display_units: DisplayUnits | None = None,
        candidate_spec_builder: Callable[[AntennaDesignParameters], SimulationSpec] | None = None,
    ) -> None:
        super().__init__(
            title=translator.t("optimize.family_title"),
            initial_size=(1_100, 820),
            parent=parent,
        )
        self._translator = translator
        self._unit_system = unit_system
        self._display_units = display_units or DisplayUnits(
            unit_system,
            LengthPolicy.FIXED,
        )
        self._solver = solver
        self._descriptor = descriptor
        self._base_spec = base_spec
        self._band_edges_hz = tuple(band_edges_hz)
        self._band_plan_source = band_plan_source or (
            BandPlanSource.CURRENT_PLAN if self._band_edges_hz else BandPlanSource.FALLBACK
        )
        self._band_plan_bands = max(1, band_plan_bands)
        self._operating_frequencies_hz = tuple(operating_frequencies_hz)
        self._last_summary = last_summary
        self._candidate_spec_builder = candidate_spec_builder
        self._runner = TaskRunner(self)
        self._runner.succeeded.connect(self._on_finished)
        self._runner.failed.connect(self._on_failed)
        self._runner.finished.connect(self._on_thread_finished)
        self._cancel_token: EventCancelToken | None = None
        self._result: OptimizeAntennaResult | None = None
        self._selected_parameters: AntennaDesignParameters | None = None
        self._target_band_value: QLabel | None = None
        self._variables = descriptor.variables
        self._updating = False
        self._ready = False
        self._updating_seed_runs = False
        self._seed_runs_user_set = False
        self._run_estimated_evaluations = 0
        self._last_progress_emit = 0.0

        self._objective = QComboBox(self)
        for objective in sorted(descriptor.objectives, key=lambda item: item.value):
            self._objective.addItem(translator.t(_OBJECTIVE_KEYS[objective]), objective.value)
        index = self._objective.findData(descriptor.default_objective.value)
        if index >= 0:
            self._objective.setCurrentIndex(index)
        self._objective.currentIndexChanged.connect(self._objective_changed)

        self._mode = QComboBox(self)
        for mode in (
            OptimizationMode.SINGLE,
            OptimizationMode.BAND_AWARE,
            OptimizationMode.ROBUST,
        ):
            self._mode.addItem(translator.t(f"optimize.mode.{mode.value}"), mode.value)
        self._mode.currentIndexChanged.connect(self._mode_changed)

        self._band_edges = QLineEdit(self)
        self._band_edges.setPlaceholderText(translator.t("optimize.band_edges_hint"))
        self._band_edges.setText(
            ", ".join(f"{frequency_hz / 1e6:.6f}" for frequency_hz in self._initial_band_edges())
        )
        self._band_edges.textChanged.connect(self._band_edges_changed)

        self._scope_label = QLabel(translator.t("optimize.scope"), self)
        self._scope = QLabel(self)
        self._scope.setWordWrap(True)

        self._robust_tolerance = QDoubleSpinBox(self)
        self._robust_tolerance.setRange(0.1, 10.0)
        self._robust_tolerance.setDecimals(2)
        self._robust_tolerance.setSingleStep(0.1)
        self._robust_tolerance.setValue(1.0)
        self._robust_tolerance.setSuffix(" %")
        apply_help(self._mode, translator, "optimize.mode")
        apply_help(self._band_edges, translator, "optimize.band_edges")
        apply_help(self._robust_tolerance, translator, "optimize.robust_tolerance")
        apply_help(self._scope, translator, "optimize.scope")

        self._target_r = QDoubleSpinBox(self)
        self._target_r.setRange(1.0, 10_000.0)
        self._target_r.setDecimals(3)
        self._target_r.setValue(50.0)
        self._target_r.setSuffix(" Ω")
        self._target_x = QDoubleSpinBox(self)
        self._target_x.setRange(-10_000.0, 10_000.0)
        self._target_x.setDecimals(3)
        self._target_x.setValue(0.0)
        self._target_x.setSuffix(" Ω")

        self._weight_gain = self._weight_spin(1.0)
        self._weight_fb = self._weight_spin(1.0)
        self._weight_swr = self._weight_spin(1.0)
        self._weight_efficiency = self._weight_spin(0.0)

        self._budget = QComboBox(self)
        for profile in (BudgetProfile.FAST, BudgetProfile.BALANCED, BudgetProfile.THOROUGH):
            self._budget.addItem(
                translator.t(f"optimize.budget.{profile.value}"),
                profile.value,
            )
        self._budget.setCurrentIndex(self._budget.findData(BudgetProfile.BALANCED.value))
        self._budget.currentIndexChanged.connect(self._budget_profile_changed)

        self._seed = QSpinBox(self)
        self._seed.setRange(0, 2_147_483_647)
        self._seed.setValue(0)

        self._seed_runs = QSpinBox(self)
        self._seed_runs.setRange(1, MAX_SEED_RUNS)
        self._seed_runs.setValue(1)
        self._seed_runs.setToolTip(translator.t("optimize.seed_runs_hint"))
        self._seed_runs.valueChanged.connect(self._seed_runs_changed)

        self._workers = QSpinBox(self)
        solver_max_workers = max(1, solver.capabilities().max_parallel_runs)
        max_workers = min(MAX_UI_PARALLEL_WORKERS, solver_max_workers)
        self._max_workers_allowed = max_workers
        self._workers.setRange(1, max_workers)
        self._workers.setValue(min(default_parallel_workers(), max_workers))
        self._workers.setEnabled(max_workers > 1)
        workers_hint = translator.t("optimize.workers_hint")
        if max_workers <= 1:
            workers_hint = translator.t("parallel.workers_serial_hint")
        else:
            workers_hint = (
                f"{workers_hint} {translator.t('parallel.workers_limit', count=max_workers)}"
            )
        self._workers.setToolTip(workers_hint)
        self._workers.setWhatsThis(workers_hint)
        self._workers.setAccessibleDescription(workers_hint)

        self._max_boom = QDoubleSpinBox(self)
        self._max_boom.setSpecialValueText(translator.t("optimize.no_limit"))
        self._max_turning = QDoubleSpinBox(self)
        self._max_turning.setSpecialValueText(translator.t("optimize.no_limit"))
        self._max_boom.setVisible(descriptor.supports_boom_constraint)

        self._max_boom_field = LengthField(
            self._max_boom,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._max_turning_field = LengthField(
            self._max_turning,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._max_boom_field.configure(0.0)
        self._max_turning_field.configure(0.0)

        self._max_swr = QDoubleSpinBox(self)
        self._max_swr.setRange(1.0, 20.0)
        self._max_swr.setDecimals(2)
        self._max_swr.setValue(2.0)
        self._max_swr_enabled = QCheckBox(translator.t("optimize.max_swr_constraint"), self)
        self._max_swr_row = QWidget(self)
        swr_layout = QHBoxLayout(self._max_swr_row)
        swr_layout.setContentsMargins(0, 0, 0, 0)
        swr_layout.addWidget(self._max_swr_enabled)
        swr_layout.addWidget(self._max_swr)
        self._max_swr.setEnabled(False)
        self._max_swr_enabled.toggled.connect(self._max_swr.setEnabled)

        self._budget_hint = QLabel(self)
        self._budget_hint.setWordWrap(True)
        self._locked_hint = QLabel(translator.t("optimize.locked_partial"), self)
        self._locked_hint.setWordWrap(True)
        self._locked_hint.setVisible(False)
        self._matching_override_warning = QLabel(
            translator.t("optimize.matching_override"),
            self,
        )
        self._matching_override_warning.setWordWrap(True)
        self._matching_override_warning.setStyleSheet("color: #8a5a00;")
        self._matching_override_warning.setVisible(base_spec.matching_network_override)
        apply_help(self._matching_override_warning, translator, "feed_matching.override")

        self._context_note = QLabel(self)
        self._context_note.setWordWrap(True)
        if descriptor.context_note_key:
            self._context_note.setText(translator.t(descriptor.context_note_key))
        self._context_note.setVisible(descriptor.context_note_key is not None)

        self._table = QTableWidget(len(self._variables), 6, self)
        self._table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self._table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self._table.setAlternatingRowColors(True)
        self._table.verticalHeader().setVisible(False)
        self._table.horizontalHeader().setStretchLastSection(True)
        self._table.itemChanged.connect(self._use_changed)
        self._table.setMinimumHeight(120)
        self._table.setMaximumHeight(180)
        self._table.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self._populate_variables()
        self._initial_hint = QLabel(translator.t("optimize.initial_no_clamp"), self)
        self._initial_hint.setWordWrap(True)
        self._quality_note = QLabel(self)
        self._quality_note.setWordWrap(True)
        self._quality_note.setVisible(False)
        self._populate_quality_note()

        self._evaluations = QTableWidget(0, _RESULT_COLUMNS, self)
        self._evaluations.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self._evaluations.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self._evaluations.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self._evaluations.itemSelectionChanged.connect(self._update_detail)
        self._evaluations.setAlternatingRowColors(True)
        self._evaluations.verticalHeader().setVisible(False)
        self._evaluations.horizontalHeader().setStretchLastSection(True)
        self._evaluations.setMinimumHeight(120)
        self._evaluations.setMaximumHeight(180)
        self._evaluations.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self._evaluations_label = QLabel(translator.t("optimize.evaluations"), self)

        self._summary = QLabel(self)
        self._summary.setWordWrap(True)
        self._swr_hint = QLabel(self)
        self._swr_hint.setWordWrap(True)
        self._swr_hint.setStyleSheet("font-style: italic;")
        self._swr_hint.setVisible(False)
        self._task_progress = TaskProgressBar(translator, self)
        self._verification = QLabel(self)
        self._verification.setWordWrap(True)
        self._sensitivity = QLabel(self)
        self._sensitivity.setWordWrap(True)
        self._last_summary_label = QLabel(self)
        self._last_summary_label.setWordWrap(True)
        if last_summary is not None:
            self._last_summary_label.setText(self._summary_line(last_summary))
        self._recommendations = QLabel(self)
        self._recommendations.setWordWrap(True)
        self._lower_is_better = QLabel(translator.t("optimize.lower_is_better"), self)
        self._lower_is_better.setWordWrap(True)
        self._pareto_filter = QCheckBox(translator.t("optimize.pareto_filter"), self)
        self._pareto_filter.setVisible(False)
        self._pareto_filter.toggled.connect(self._refresh_results_table)
        self._pareto_hint = QLabel(self)
        self._pareto_hint.setWordWrap(True)
        self._pareto_hint.setVisible(False)
        self._detail = QLabel(translator.t("optimize.detail_empty"), self)
        self._detail.setWordWrap(True)
        self._detail.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self._detail.setMinimumHeight(60)
        apply_help(self._evaluations, translator, "optimize.results_table")
        apply_help(self._pareto_filter, translator, "optimize.pareto_filter")
        apply_help(self._detail, translator, "optimize.detail_panel")
        self._ranked_evaluations: list[CandidateEvaluation] = []
        self._displayed_evaluations: list[CandidateEvaluation] = []
        self._pareto_indices: set[int] = set()
        self._pareto_available = False

        self._run = QPushButton(translator.t("optimize.run_family"), self)
        self._cancel = QPushButton(translator.t("optimize.cancel_run"), self)
        self._export = QPushButton(translator.t("optimize.export_csv"), self)
        self._apply = QPushButton(translator.t("optimize.apply_best"), self)
        self._apply_best_swr = QPushButton(translator.t("optimize.apply_best_swr"), self)
        apply_help(self._apply, translator, "action.optimize_apply_best")
        self._close = QPushButton(translator.t("action.close"), self)
        self._cancel.setEnabled(False)
        self._export.setEnabled(False)
        self._apply.setEnabled(False)
        self._apply_best_swr.setEnabled(False)
        self._run.clicked.connect(self._start)
        self._cancel.clicked.connect(self._cancel_run)
        self._export.clicked.connect(self._export_csv)
        self._apply.clicked.connect(self._apply_result)
        self._apply_best_swr.clicked.connect(self._apply_best_swr_result)
        self._close.clicked.connect(self.reject)
        apply_help(self._apply_best_swr, translator, "action.optimize_apply_best_swr")

        self._target_r_label = QLabel(translator.t("synthesis.target_resistance"), self)
        self._target_x_label = QLabel(translator.t("synthesis.target_reactance"), self)
        self._objective_label = QLabel(translator.t("optimize.objective"), self)
        self._mode_label = QLabel(translator.t("optimize.mode"), self)
        self._band_edges_label = QLabel(translator.t("optimize.band_edges"), self)
        self._operating_frequencies_label = QLabel(self)
        self._operating_frequencies_label.setWordWrap(True)
        self._operating_frequencies_label.setVisible(False)
        self._robust_tolerance_label = QLabel(
            translator.t("optimize.robust_tolerance"),
            self,
        )
        self._budget_label = QLabel(translator.t("optimize.budget_profile"), self)
        self._seed_label = QLabel(translator.t("optimize.seed"), self)
        self._seed_runs_label = QLabel(translator.t("optimize.seed_runs"), self)
        self._workers_label = QLabel(translator.t("optimize.workers"), self)
        self._max_boom_label = QLabel(translator.t("optimize.max_boom"), self)
        self._max_turning_label = QLabel(translator.t("optimize.max_turning"), self)
        self._max_boom_label.setVisible(descriptor.supports_boom_constraint)
        self._weight_gain_label = QLabel(translator.t("optimize.gain_weight"), self)
        self._weight_fb_label = QLabel(translator.t("element_optimize.weight_fb"), self)
        self._weight_swr_label = QLabel(translator.t("optimize.swr_weight"), self)
        self._weight_efficiency_label = QLabel(translator.t("optimize.efficiency_weight"), self)

        form = QFormLayout()
        if topology_label:
            form.addRow(QLabel(translator.t("field.template"), self), QLabel(topology_label, self))
        if target_band_label:
            self._target_band_value = QLabel(target_band_label, self)
            form.addRow(QLabel(translator.t("optimize.target_band"), self), self._target_band_value)
        form.addRow(self._objective_label, self._objective)
        form.addRow(self._mode_label, self._mode)
        form.addRow(self._scope_label, self._scope)
        form.addRow(self._band_edges_label, self._band_edges)
        form.addRow(self._operating_frequencies_label)
        form.addRow(self._robust_tolerance_label, self._robust_tolerance)
        form.addRow(self._target_r_label, self._target_r)
        form.addRow(self._target_x_label, self._target_x)
        form.addRow(self._weight_gain_label, self._weight_gain)
        form.addRow(self._weight_fb_label, self._weight_fb)
        form.addRow(self._weight_swr_label, self._weight_swr)
        form.addRow(self._weight_efficiency_label, self._weight_efficiency)
        form.addRow(self._budget_label, self._budget)
        form.addRow(self._budget_hint)
        form.addRow(self._max_swr_row)
        if descriptor.context_note_key:
            form.addRow(self._context_note)

        self._advanced = QGroupBox(translator.t("optimize.advanced"), self)
        self._advanced.setCheckable(True)
        self._advanced.setChecked(False)
        apply_help(self._advanced, translator, "optimize.advanced")
        self._advanced_content = QWidget(self._advanced)
        advanced_form = QFormLayout(self._advanced_content)
        advanced_form.addRow(self._seed_label, self._seed)
        advanced_form.addRow(self._seed_runs_label, self._seed_runs)
        advanced_form.addRow(self._workers_label, self._workers)
        advanced_form.addRow(self._max_boom_label, self._max_boom)
        advanced_form.addRow(self._max_turning_label, self._max_turning)
        advanced_layout = QVBoxLayout(self._advanced)
        advanced_layout.addWidget(self._advanced_content)
        self._advanced_content.setVisible(False)
        self._advanced.toggled.connect(self._advanced_changed)

        self._table.setHorizontalHeaderLabels(
            [
                translator.t("optimize.variables"),
                translator.t("optimize.group"),
                translator.t("optimize.use"),
                translator.t("optimize.current"),
                translator.t("optimize.minimum"),
                translator.t("optimize.maximum"),
            ]
        )
        self._evaluations.setHorizontalHeaderLabels(
            [
                translator.t("optimize.rank"),
                translator.t("optimize.pareto_marker"),
                translator.t("optimize.iteration"),
                translator.t("optimize.score"),
                translator.t("table.resistance"),
                translator.t("table.reactance"),
                translator.t("table.swr"),
                translator.t("optimize.gain"),
                translator.t("yagi_optimize.front_to_back"),
                translator.t("optimize.efficiency"),
                translator.t("optimize.message"),
            ]
        )

        buttons = QHBoxLayout()
        buttons.addWidget(self._run)
        buttons.addWidget(self._cancel)
        buttons.addStretch(1)
        buttons.addWidget(self._apply)
        buttons.addWidget(self._apply_best_swr)
        buttons.addWidget(self._close)

        self._results_empty = QLabel(translator.t("optimize.results_empty"), self)
        self._results_empty.setWordWrap(True)
        self._diagnostics_empty = QLabel(translator.t("optimize.diagnostics_empty"), self)
        self._diagnostics_empty.setWordWrap(True)
        self._diagnostics_empty.setVisible(last_summary is None)

        self._configuration_page = QWidget(self)
        configuration = QVBoxLayout(self._configuration_page)
        configuration.addLayout(form)
        configuration.addWidget(self._matching_override_warning)
        configuration.addWidget(self._locked_hint)
        configuration.addWidget(self._table)
        configuration.addWidget(self._initial_hint)
        configuration.addWidget(self._quality_note)
        configuration.addWidget(self._advanced)
        configuration.addStretch(1)

        self._results_page = QWidget(self)
        results = QVBoxLayout(self._results_page)
        results.addWidget(self._results_empty)
        results.addWidget(self._summary)
        results.addWidget(self._lower_is_better)
        results.addWidget(self._swr_hint)
        result_toolbar = QHBoxLayout()
        result_toolbar.addWidget(self._export)
        result_toolbar.addWidget(self._pareto_filter)
        result_toolbar.addStretch(1)
        results.addLayout(result_toolbar)
        results.addWidget(self._pareto_hint)
        results.addWidget(self._evaluations_label)
        results.addWidget(self._evaluations)
        results.addWidget(QLabel(self._translator.t("optimize.detail_title"), self))
        results.addWidget(self._detail)
        results.addStretch(1)

        self._diagnostics_page = QWidget(self)
        diagnostics = QVBoxLayout(self._diagnostics_page)
        diagnostics.addWidget(self._diagnostics_empty)
        diagnostics.addWidget(self._last_summary_label)
        diagnostics.addWidget(self._verification)
        diagnostics.addWidget(self._sensitivity)
        diagnostics.addWidget(self._recommendations)
        diagnostics.addStretch(1)

        self._tabs = QTabWidget(self)
        self._tabs.addTab(
            self._configuration_page,
            translator.t("optimize.tab.configuration"),
        )
        self._tabs.addTab(self._results_page, translator.t("optimize.tab.results"))
        self._tabs.addTab(
            self._diagnostics_page,
            translator.t("optimize.tab.diagnostics"),
        )
        self._tabs.setTabToolTip(0, translator.t("help.optimize.tab.configuration"))
        self._tabs.setTabToolTip(1, translator.t("help.optimize.tab.results"))
        self._tabs.setTabToolTip(2, translator.t("help.optimize.tab.diagnostics"))
        content = self.content_layout
        content.addWidget(self._tabs)

        self.footer_layout.addWidget(self._task_progress)
        self.footer_layout.addLayout(buttons)

        self._ready = True
        self._objective_changed()
        self._mode_changed()
        self._budget_changed()
        self._update_controls()

    def _weight_spin(self, value: float) -> QDoubleSpinBox:
        box = QDoubleSpinBox(self)
        box.setRange(0.0, 100.0)
        box.setDecimals(2)
        box.setSingleStep(0.1)
        box.setValue(value)
        return box

    def _initial_band_edges(self) -> tuple[float, ...]:
        if self._band_edges_hz:
            return tuple(sorted(set(self._band_edges_hz)))
        plan = self._base_spec.frequency_plan
        if plan.is_single:
            return (
                plan.start_hz * 0.95,
                plan.start_hz,
                plan.start_hz * 1.05,
            )
        return (
            plan.start_hz,
            (plan.start_hz + plan.stop_hz) / 2.0,
            plan.stop_hz,
        )

    def _mode_value(self) -> OptimizationMode:
        return OptimizationMode(str(self._mode.currentData()))

    def _band_edges_changed(self, *_args: object) -> None:
        if not self._ready:
            return
        self._band_plan_source = BandPlanSource.MANUAL
        self._budget_changed()

    def _scope_text(self) -> str:
        mode = self._mode_value()
        if mode is OptimizationMode.SINGLE:
            return self._translator.t("optimize.scope.single")
        if (
            self._objective_value() is FamilyOptimizationObjective.MIN_SWR_OPERATING
            and self._operating_frequencies_hz
        ):
            base = self._translator.t(
                "optimize.scope.operating",
                frequencies=len(self._operating_frequencies_hz),
            )
        else:
            try:
                frequencies = len(self._parse_band_edges())
            except ValueError:
                return self._translator.t("optimize.scope.invalid")
            if self._band_plan_source is BandPlanSource.CURRENT_PLAN:
                if self._band_plan_bands == 1:
                    base = self._translator.t(
                        "optimize.scope.current_plan_one",
                        frequencies=frequencies,
                    )
                else:
                    base = self._translator.t(
                        "optimize.scope.current_plan_many",
                        bands=self._band_plan_bands,
                        frequencies=frequencies,
                    )
            elif self._band_plan_source is BandPlanSource.MANUAL:
                base = self._translator.t(
                    "optimize.scope.manual",
                    frequencies=frequencies,
                )
            else:
                base = self._translator.t(
                    "optimize.scope.fallback",
                    frequencies=frequencies,
                )
        if mode is OptimizationMode.ROBUST:
            return base + " " + self._translator.t("optimize.scope.robust")
        if (
            self._objective_value() is FamilyOptimizationObjective.MIN_SWR_OPERATING
            and self._operating_frequencies_hz
        ):
            return base
        return base + " " + self._translator.t("optimize.scope.band_aware")

    def _update_scope(self) -> None:
        self._scope.setText(self._scope_text())

    def _advanced_changed(self, expanded: bool) -> None:
        self._advanced_content.setVisible(bool(expanded))
        self.content_changed()

    def _mode_changed(self, *_args: object) -> None:
        if not self._ready:
            return
        mode = self._mode_value()
        band_aware = mode is not OptimizationMode.SINGLE
        robust = mode is OptimizationMode.ROBUST
        for band_widget in (self._band_edges, self._band_edges_label):
            band_widget.setVisible(band_aware)
            band_widget.setEnabled(band_aware)
        for tolerance_widget in (self._robust_tolerance, self._robust_tolerance_label):
            tolerance_widget.setVisible(robust)
            tolerance_widget.setEnabled(robust)
        self._update_operating_frequencies_hint()
        self._budget_changed()

    def _update_operating_frequencies_hint(self) -> None:
        visible = (
            self._objective_value() is FamilyOptimizationObjective.MIN_SWR_OPERATING
            and self._mode_value() is not OptimizationMode.SINGLE
            and bool(self._operating_frequencies_hz)
        )
        self._operating_frequencies_label.setVisible(visible)
        if not visible:
            return
        frequencies = ", ".join(
            f"{frequency_hz / 1e6:.4f} MHz" for frequency_hz in self._operating_frequencies_hz
        )
        self._operating_frequencies_label.setText(
            self._translator.t("optimize.operating_frequencies", frequencies=frequencies)
        )

    def _parse_band_edges(self) -> tuple[float, ...]:
        text = self._band_edges.text().replace(";", ",")
        try:
            values = [float(part) for part in text.split(",") if part.strip()]
        except ValueError as exc:
            raise ValueError(self._translator.t("optimize.band_edges_invalid")) from exc
        if len(values) < 2:
            raise ValueError(self._translator.t("optimize.band_edges_invalid"))
        if any(not math.isfinite(value) or value <= 0.0 for value in values):
            raise ValueError(self._translator.t("optimize.band_edges_invalid"))
        return tuple(sorted({value * 1e6 for value in values}))

    def _scenario_count(self) -> int:
        return 3 if self._mode_value() is OptimizationMode.ROBUST else 1

    def _summary_line(self, summary: OptimizationSummary) -> str:
        objective: FamilyOptimizationObjective | None
        try:
            objective = FamilyOptimizationObjective(summary.objective)
        except ValueError:
            objective = None
        if objective is None:
            objective_key = "optimize.objective"
        else:
            objective_key = _OBJECTIVE_KEYS.get(objective, "optimize.objective")
        swr_metric = (
            "operating_swr_rms"
            if objective is FamilyOptimizationObjective.MIN_SWR_OPERATING
            else "swr"
        )
        return self._translator.t(
            "optimize.last_summary",
            date=summary.completed_at.strftime("%Y-%m-%d %H:%M"),
            mode=self._translator.t(f"optimize.mode.{summary.mode.value}"),
            objective=self._translator.t(objective_key),
            status=self._translator.t(f"optimize_status.{summary.status}"),
            count=summary.evaluations,
            swr=self._number(summary.best_metrics.get(swr_metric)),
        )

    def _recommendations_text(
        self,
        recommendations: tuple[OptimizationRecommendation, ...],
    ) -> str:
        if not recommendations:
            return ""
        lines: list[str] = []
        for recommendation in recommendations:
            severity = self._translator.t(
                "optimize.recommend.warning"
                if recommendation.severity is RecommendationSeverity.WARNING
                else "optimize.recommend.info"
            )
            labels = ", ".join(
                self._translator.t(
                    next(
                        (
                            variable.label_key
                            for variable in self._variables
                            if variable.name == name
                        ),
                        name,
                    )
                )
                for name in recommendation.variables
            )
            lines.append(f"{severity}: " + self._translator.t(recommendation.key, variables=labels))
        return self._translator.t("optimize.recommendations") + ": " + "\n".join(lines)

    def _configure_pareto(self, result: OptimizeAntennaResult) -> None:
        self._pareto_indices = {candidate.index for candidate in result.pareto}
        self._pareto_available = False
        self._pareto_filter.blockSignals(True)
        self._pareto_filter.setChecked(False)
        self._pareto_filter.blockSignals(False)
        active = result.pareto_metrics
        self._pareto_filter.setVisible(False)
        self._pareto_hint.setVisible(False)
        if not active:
            return
        feasible = [
            evaluation
            for evaluation in result.evaluations
            if evaluation.feasible and evaluation.score is not None
        ]
        if len(active) < 2:
            hint = self._translator.t("optimize.pareto_needs_metrics")
        elif not result.pareto:
            hint = self._translator.t("optimize.pareto_empty")
        elif len(result.pareto) >= len(feasible):
            hint = self._translator.t("optimize.pareto_all")
        else:
            self._pareto_filter.setVisible(True)
            self._pareto_available = True
            hint = self._translator.t("optimize.pareto_hint")
        self._pareto_hint.setText(hint)
        self._pareto_hint.setVisible(bool(hint))

    def _populate_variables(self) -> None:
        self._updating = True
        try:
            for row, variable in enumerate(self._variables):
                self._table.setItem(
                    row,
                    0,
                    QTableWidgetItem(self._translator.t(variable.label_key)),
                )
                self._table.setItem(
                    row,
                    1,
                    QTableWidgetItem(self._translator.t(variable.group)),
                )
                use = QTableWidgetItem("")
                use.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsUserCheckable)
                use.setCheckState(
                    Qt.CheckState.Unchecked if variable.locked_by_default else Qt.CheckState.Checked
                )
                self._table.setItem(row, 2, use)
                self._table.setItem(
                    row,
                    3,
                    QTableWidgetItem(
                        self._display(variable, self._descriptor.initial_values[variable.name])
                    ),
                )
                self._table.setItem(
                    row, 4, QTableWidgetItem(self._display(variable, variable.minimum))
                )
                self._table.setItem(
                    row, 5, QTableWidgetItem(self._display(variable, variable.maximum))
                )
        finally:
            self._updating = False
        self._locked_hint.setVisible(len(self._selected_indices()) < len(self._variables))

    def _display(self, variable: OptimizationVariable, value: float) -> str:
        if variable.kind is VariableKind.INTEGER or variable.unit == "count":
            return f"{value:.0f}"
        if variable.unit == "deg":
            return f"{value:.1f}°"
        if variable.unit == "H":
            return f"{value * 1e6:.3f} µH"
        if variable.unit == "F":
            return f"{value * 1e12:.3f} pF"
        if variable.unit == "Hz":
            return f"{value / 1e6:.6f} MHz"
        if variable.unit == "ratio":
            return f"{value:g}:1"
        if variable.unit == "fraction":
            return f"{value * 100.0:.1f}%"
        if variable.unit == "ohm":
            return f"{value:.3f} Ω"
        if variable.unit in {"m", "radius"}:
            return self._display_units.format_length(value, trim=False)
        return f"{value:g}"

    def _moxon_quality_text(self, parameters: MoxonParameters) -> str:
        wavelength = units.wavelength_m(parameters.frequency_hz)
        return self._translator.t(
            "optimize.moxon_quality",
            gap=self._display_units.format_length(parameters.gap_m, trim=False),
            wavelength_ratio=f"{parameters.gap_m / wavelength:.4f}",
            radius_ratio=f"{parameters.gap_m / parameters.wire_radius_m:.2f}",
        )

    def _populate_quality_note(self) -> None:
        try:
            parameters = self._descriptor.build_parameters(self._descriptor.initial_values)
        except Exception:
            self._quality_note.setVisible(False)
            return
        if not isinstance(parameters, MoxonParameters):
            self._quality_note.setVisible(False)
            return
        self._quality_note.setText(self._moxon_quality_text(parameters))
        self._quality_note.setVisible(True)

    def _confirm_apply(self, parameters: AntennaDesignParameters) -> bool:
        if not isinstance(parameters, MoxonParameters):
            return True
        issues = validate_moxon_geometry(
            frequency_hz=parameters.frequency_hz,
            width_m=parameters.width_m,
            depth_m=parameters.depth_m,
            reflector_tip_m=parameters.reflector_tip_m,
            driven_tip_m=parameters.driven_tip_m,
            wire_radius_m=parameters.wire_radius_m,
        )
        if issues:
            issue = issues[0]
            QMessageBox.critical(
                self,
                self.windowTitle(),
                self._translator.t(issue.message_key, **issue.message_values()),
            )
            return False
        if not moxon_geometry_near_limit(parameters):
            return True
        answer = QMessageBox.question(
            self,
            self.windowTitle(),
            self._translator.t(
                "optimize.moxon_near_limit_confirm",
                details=self._moxon_quality_text(parameters),
            ),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        return answer == QMessageBox.StandardButton.Yes

    def _selected_indices(self) -> tuple[int, ...]:
        return tuple(
            row
            for row in range(self._table.rowCount())
            if (item := self._table.item(row, 2)) is not None
            and item.checkState() == Qt.CheckState.Checked
        )

    def _use_changed(self, item: QTableWidgetItem) -> None:
        if not self._ready or self._updating or item.column() != 2:
            return
        selected = len(self._selected_indices())
        self._locked_hint.setVisible(selected < len(self._variables))
        self._update_controls()

    def _objective_value(self) -> FamilyOptimizationObjective:
        return FamilyOptimizationObjective(str(self._objective.currentData()))

    def _objective_changed(self, *_args: object) -> None:
        objective = self._objective_value()
        target = objective is FamilyOptimizationObjective.TARGET_IMPEDANCE
        multi = objective is FamilyOptimizationObjective.MULTI_OBJECTIVE
        for widget in (
            self._target_r_label,
            self._target_x_label,
            self._target_r,
            self._target_x,
        ):
            widget.setVisible(target)
        for spin in (
            self._weight_gain,
            self._weight_fb,
            self._weight_swr,
            self._weight_efficiency,
        ):
            spin.setVisible(multi)
        for label in (
            self._weight_gain_label,
            self._weight_fb_label,
            self._weight_swr_label,
            self._weight_efficiency_label,
        ):
            label.setVisible(multi)
        self._update_operating_frequencies_hint()
        self._budget_changed()

    def _budget_profile(self) -> BudgetProfile:
        return BudgetProfile(str(self._budget.currentData()))

    def _budget_profile_changed(self, *_args: object) -> None:
        if not self._ready:
            return
        if not self._seed_runs_user_set:
            self._updating_seed_runs = True
            self._seed_runs.setValue(
                THOROUGH_DEFAULT_SEED_RUNS
                if self._budget_profile() is BudgetProfile.THOROUGH
                else 1
            )
            self._updating_seed_runs = False
        self._budget_changed()

    def _seed_runs_changed(self, *_args: object) -> None:
        if not self._ready:
            return
        if not self._updating_seed_runs:
            self._seed_runs_user_set = True
        self._budget_changed()

    def _budget_changed(self, *_args: object) -> None:
        if not self._ready:
            return
        count = len(self._selected_indices())
        budget = budget_for(self._budget_profile(), max(1, count))
        multiplier = 1
        points = self._base_spec.frequency_plan.count
        key = "optimize.budget_hint"
        if self._objective_value() is FamilyOptimizationObjective.MAX_BANDWIDTH:
            multiplier = max(1, points)
            key = "optimize.budget_hint_sweep"
        elif self._mode_value() is not OptimizationMode.SINGLE:
            if (
                self._objective_value() is FamilyOptimizationObjective.MIN_SWR_OPERATING
                and self._operating_frequencies_hz
            ):
                points = len(self._operating_frequencies_hz)
            else:
                try:
                    points = len(self._parse_band_edges())
                except ValueError:
                    points = 3
            multiplier = points * self._scenario_count()
            key = "optimize.budget_hint_quality"
        seed_runs = self._seed_runs.value()
        if seed_runs > 1:
            key = f"{key}_seeds"
        runs = (budget.total + 2 * max(1, count)) * multiplier * seed_runs
        self._budget_hint.setText(
            self._translator.t(
                key,
                count=runs,
                points=points,
                scenarios=self._scenario_count(),
                seeds=seed_runs,
            )
        )
        self._update_scope()
        self._update_controls()

    def _update_controls(self) -> None:
        running = self._runner.is_running
        selected = len(self._selected_indices())
        self._run.setEnabled(not running and selected > 0)
        self._cancel.setEnabled(running)
        self._close.setEnabled(not running)
        self._export.setEnabled(not running and self._result is not None)
        self._apply.setEnabled(not running and self._selected_parameters is not None)
        self._apply_best_swr.setEnabled(not running and self._best_swr_evaluation() is not None)
        for widget in (
            self._objective,
            self._mode,
            self._target_r,
            self._target_x,
            self._weight_gain,
            self._weight_fb,
            self._weight_swr,
            self._weight_efficiency,
            self._budget,
            self._seed,
            self._seed_runs,
            self._max_boom,
            self._max_turning,
            self._table,
            self._max_swr_enabled,
            self._scope,
            self._scope_label,
        ):
            widget.setEnabled(not running)
        self._workers.setEnabled(not running and self._max_workers_allowed > 1)
        mode = self._mode_value()
        self._band_edges.setEnabled(not running and mode is not OptimizationMode.SINGLE)
        self._robust_tolerance.setEnabled(not running and mode is OptimizationMode.ROBUST)
        self._max_swr.setEnabled(not running and self._max_swr_enabled.isChecked())
        if running:
            self._apply.setEnabled(False)

    def _estimated_evaluations(self) -> int:
        count = max(1, len(self._selected_indices()))
        budget = budget_for(self._budget_profile(), count)
        return max(1, (budget.total + 2 * count) * self._seed_runs.value())

    def _on_progress(self, completed: int, best_score: object) -> None:
        if self._task_progress.state is not TaskProgressState.RUNNING:
            return
        if self._run_estimated_evaluations <= 0:
            return
        now = time.monotonic()
        if now - self._last_progress_emit < 0.1 and completed < self._run_estimated_evaluations:
            return
        self._last_progress_emit = now
        total = max(1, self._run_estimated_evaluations)
        display = min(completed, max(0, total - 1))
        score = float(best_score) if isinstance(best_score, (int, float)) else None
        self._task_progress.set_progress(
            display,
            "optimize.progress",
            completed=completed,
            total=total,
            score=self._number(score),
        )

    def _start(self) -> None:
        if self._runner.is_running:
            return
        selected = self._selected_indices()
        if not selected:
            QMessageBox.critical(
                self,
                self.windowTitle(),
                self._translator.t("element_optimize.no_variables"),
            )
            return
        selected_names = {self._variables[index].name for index in selected}
        locked = frozenset(
            variable.name for variable in self._variables if variable.name not in selected_names
        )
        issue = self._descriptor.bound_issue(selected_names)
        if issue is not None:
            QMessageBox.critical(
                self,
                self.windowTitle(),
                self._translator.t(
                    issue.reason_key,
                    **issue.reason_values(self._descriptor.key),
                ),
            )
            return
        budget = budget_for(self._budget_profile(), len(selected))
        constraints: tuple[SoftConstraint, ...] = ()
        if self._max_swr_enabled.isChecked():
            constraints = (
                SoftConstraint(
                    metric=OptimizationMetric.SWR,
                    maximum=self._max_swr.value(),
                    weight=1.0,
                ),
            )
        self._cancel_token = EventCancelToken()
        mode = self._mode_value()
        try:
            band_edges = self._parse_band_edges() if mode is not OptimizationMode.SINGLE else ()
            command = OptimizeAntennaCommand(
                descriptor=self._descriptor,
                base_spec=self._base_spec,
                objective=self._objective_value(),
                budget=budget,
                weights=OptimizationWeights(
                    gain=self._weight_gain.value(),
                    front_to_back=self._weight_fb.value(),
                    swr=self._weight_swr.value(),
                    efficiency=self._weight_efficiency.value(),
                ),
                target_resistance_ohm=self._target_r.value(),
                target_reactance_ohm=self._target_x.value(),
                soft_constraints=constraints,
                locked_variables=locked,
                seed=self._seed.value(),
                seed_runs=self._seed_runs.value(),
                parallel_workers=self._workers.value(),
                mode=mode,
                band_edges_hz=band_edges,
                operating_frequencies_hz=self._operating_frequencies_hz,
                robust_tolerance=(
                    self._robust_tolerance.value() / 100.0
                    if mode is OptimizationMode.ROBUST
                    else 0.0
                ),
                max_boom_length_m=(
                    self._max_boom_field.value_m()
                    if self._descriptor.supports_boom_constraint
                    and self._max_boom_field.value_m() > 0.0
                    else None
                ),
                max_turning_radius_m=(
                    self._max_turning_field.value_m()
                    if self._max_turning_field.value_m() > 0.0
                    else None
                ),
                budget_profile=self._budget_profile(),
                cancel_token=self._cancel_token,
                candidate_spec_builder=self._candidate_spec_builder,
            )
        except (ValueError, TypeError) as exc:
            QMessageBox.critical(self, self.windowTitle(), str(exc))
            return
        self._result = None
        self._selected_parameters = None
        self._ranked_evaluations = []
        self._displayed_evaluations = []
        self._pareto_indices = set()
        self._evaluations.setRowCount(0)
        self._pareto_available = False
        self._pareto_filter.setVisible(False)
        self._pareto_filter.blockSignals(True)
        self._pareto_filter.setChecked(False)
        self._pareto_filter.blockSignals(False)
        self._pareto_hint.clear()
        self._pareto_hint.setVisible(False)
        self._detail.setText(self._translator.t("optimize.detail_empty"))
        self._summary.setText(self._translator.t("optimize.running"))
        self._swr_hint.clear()
        self._swr_hint.setVisible(False)
        self._verification.setText("")
        self._sensitivity.setText("")
        self._recommendations.setText("")
        self._export.setEnabled(False)
        self._apply.setEnabled(False)
        self._apply_best_swr.setEnabled(False)
        self._run_estimated_evaluations = self._estimated_evaluations()
        self._last_progress_emit = 0.0
        self._task_progress.begin_determinate(
            self._run_estimated_evaluations,
            "optimize.running",
        )
        worker = FamilyOptimizationWorker(self._solver, command)
        worker.progress.connect(self._on_progress)
        self._runner.start(worker, cancel=self._cancel_token)
        self._update_controls()

    def _cancel_run(self) -> None:
        if self._cancel_token is not None:
            self._cancel_token.cancel()
            self._cancel.setEnabled(False)
            self._summary.setText(self._translator.t("optimize.running"))
            self._task_progress.mark_cancelling("status.cancelling")

    def _on_finished(self, result: OptimizeAntennaResult) -> None:
        if result.status is OptimizationStatus.CANCELLED:
            self._task_progress.cancel("progress.cancelled")
        elif result.status is OptimizationStatus.ERROR:
            self._task_progress.fail("progress.failed")
        else:
            self._task_progress.complete(
                "optimize.progress_completed",
                count=len(result.evaluations),
            )
        self._result = result
        self._selected_parameters = result.best_parameters
        self._populate_evaluations(result)
        self._summary.setText(self._summary_text(result))
        hint = self._swr_hint_text(result)
        self._swr_hint.setText(hint)
        self._swr_hint.setVisible(bool(hint))
        self._verification.setText(self._verification_text(result))
        self._sensitivity.setText(self._sensitivity_text(result))
        if result.status is OptimizationStatus.ERROR:
            self._last_summary_label.setText(self._summary.text())
            self._recommendations.clear()
        elif result.summary is not None:
            self._last_summary_label.setText(self._summary_line(result.summary))
            self._recommendations.setText(
                self._recommendations_text(result.summary.recommendations)
            )
        self._results_empty.setVisible(False)
        self._diagnostics_empty.setVisible(False)
        target = (
            self._diagnostics_page
            if result.status is OptimizationStatus.ERROR
            else self._results_page
        )
        self._tabs.setCurrentWidget(target)
        self.content_changed()

    def _on_failed(self, message: str) -> None:
        self._task_progress.fail("progress.failed")
        self._swr_hint.clear()
        self._swr_hint.setVisible(False)
        self._summary.setText(self._translator.t("error.optimize", message=message))
        self._last_summary_label.setText(self._summary.text())
        self._results_empty.setVisible(False)
        self._diagnostics_empty.setVisible(False)
        self._tabs.setCurrentWidget(self._diagnostics_page)
        self.content_changed()
        QMessageBox.critical(
            self,
            self.windowTitle(),
            self._translator.t("error.optimize", message=message),
        )

    def _on_thread_finished(self) -> None:
        self._cancel_token = None
        self._update_controls()
        self.content_changed()

    def _populate_evaluations(self, result: OptimizeAntennaResult) -> None:
        from ...domain.optimization.engine import rank_evaluations

        self._ranked_evaluations = list(rank_evaluations(result.evaluations))
        self._configure_pareto(result)
        self._refresh_results_table()

    def _refresh_results_table(self, *_args: object) -> None:
        if not self._ranked_evaluations:
            self._displayed_evaluations = []
            self._evaluations.setRowCount(0)
            self._detail.setText(self._translator.t("optimize.detail_empty"))
            return
        ranked = self._ranked_evaluations
        rank_by_index = {evaluation.index: rank for rank, evaluation in enumerate(ranked, start=1)}
        source = ranked
        if self._pareto_filter.isChecked():
            source = [
                evaluation for evaluation in ranked if evaluation.index in self._pareto_indices
            ]
        self._displayed_evaluations = list(source)
        self._evaluations.setRowCount(len(source))
        metric_fields = (
            (_RESULT_GAIN, "max_gain_db"),
            (_RESULT_FRONT_TO_BACK, "front_to_back_db"),
            (_RESULT_EFFICIENCY, "efficiency_percent"),
        )
        for column, metric in metric_fields:
            available = any(
                (value := evaluation.metrics.get(metric)) is not None and math.isfinite(value)
                for evaluation in ranked
            )
            self._evaluations.setColumnHidden(column, not available)
        messages = any(evaluation.error for evaluation in ranked)
        self._evaluations.setColumnHidden(_RESULT_MESSAGE, not messages)
        self._evaluations.setColumnHidden(_RESULT_PARETO, not self._pareto_available)
        for row, evaluation in enumerate(source):
            metrics = evaluation.metrics
            values = [
                str(rank_by_index[evaluation.index]),
                (
                    self._translator.t("optimize.pareto_marker")
                    if evaluation.index in self._pareto_indices
                    else ""
                ),
                str(evaluation.index),
                self._number(evaluation.score),
                self._number(metrics.get("resistance_ohm")),
                self._number(metrics.get("reactance_ohm")),
                self._number(metrics.get("swr")),
                self._number(metrics.get("max_gain_db")),
                self._number(metrics.get("front_to_back_db")),
                self._number(metrics.get("efficiency_percent")),
                self._localized_error(evaluation.error),
            ]
            for column, text in enumerate(values):
                item = QTableWidgetItem(text)
                if column == _RESULT_RANK:
                    item.setData(Qt.ItemDataRole.UserRole, evaluation.index)
                self._evaluations.setItem(row, column, item)
        if source:
            self._evaluations.selectRow(0)
            self._evaluations.scrollToTop()
            self._update_detail()
        else:
            self._detail.setText(self._translator.t("optimize.detail_empty"))

    def _update_detail(self) -> None:
        row = self._evaluations.currentRow()
        if row < 0 or row >= len(self._displayed_evaluations):
            self._detail.setText(self._translator.t("optimize.detail_empty"))
            return
        evaluation = self._displayed_evaluations[row]
        lines = [f"#{evaluation.index}"]
        for variable in self._variables:
            value = evaluation.values.get(variable.name)
            if value is not None:
                lines.append(f"{self._translator.t(variable.label_key)}: {value:.6g}")
        for name in sorted(evaluation.metrics):
            value = evaluation.metrics[name]
            if isinstance(value, (int, float)) and math.isfinite(value):
                label_key = _DETAIL_METRIC_LABELS.get(name)
                label = self._translator.t(label_key) if label_key else name
                lines.append(f"{label}: {value:.6g}")
        if evaluation.error:
            lines.append(self._localized_error(evaluation.error))
        self._detail.setText("\n".join(lines))

    def _localized_error(self, error: str | None) -> str:
        if not error:
            return ""
        parts = [part.strip() for part in error.split(";") if part.strip()]
        return "; ".join(
            self._translator.t(part)
            if part.startswith(("optimize.constraint.", "loaded_dipole.constraint."))
            else part
            for part in parts
        )

    @staticmethod
    def _number(value: float | None) -> str:
        if value is None or not math.isfinite(value):
            return "—"
        return f"{value:.4g}"

    def _summary_text(self, result: OptimizeAntennaResult) -> str:
        status = self._translator.t(f"optimize_status.{result.status.value}")
        if result.status is OptimizationStatus.ERROR and result.message:
            return self._translator.t("error.optimize", message=result.message)
        score = "—" if result.best_score is None else f"{result.best_score:.6g}"
        return self._translator.t(
            "optimize.family_summary",
            status=status,
            score=score,
            swr=self._number(result.best_metrics.get("swr")),
        )

    def _verification_text(self, result: OptimizeAntennaResult) -> str:
        requested = result.best_metrics.get("seed_requested")
        if requested is None or requested <= 1.0:
            return ""
        scored = result.best_metrics.get("seed_scored_count", 0.0)
        score_spread = result.best_metrics.get("seed_score_spread", 0.0)
        parameter_spread = result.best_metrics.get("seed_parameter_spread", 0.0)
        converged = result.best_metrics.get("seed_converged", 0.0) >= 0.5
        key = (
            "optimize.seed_verification_converged"
            if converged
            else "optimize.seed_verification_diverged"
        )
        return self._translator.t(
            key,
            count=int(scored),
            requested=int(requested),
            score_spread=self._number(score_spread),
            parameter_spread=f"{parameter_spread * 100.0:.1f}",
            seed=result.seed,
        )

    def _sensitivity_text(self, result: OptimizeAntennaResult) -> str:
        ranked = sorted(
            (point for point in result.sensitivity if point.delta is not None),
            key=lambda point: point.delta or 0.0,
            reverse=True,
        )
        if not ranked:
            return ""
        parts = []
        for point in ranked[:5]:
            variable = next(item for item in self._variables if item.name == point.name)
            label = self._translator.t(variable.label_key)
            parts.append(f"{label}: {point.delta:.6g}")
        return self._translator.t("optimize.sensitivity") + ": " + " · ".join(parts)

    def _export_csv(self) -> None:
        if self._result is None:
            return
        path, _selected_filter = QFileDialog.getSaveFileName(
            self,
            self._translator.t("dialog.csv_title"),
            "optimization.csv",
            self._translator.t("dialog.csv_filter"),
        )
        if not path:
            return
        try:
            write_optimization_csv(
                path,
                self._result.evaluations,
                pareto_indices=(candidate.index for candidate in self._result.pareto),
                variable_names=tuple(variable.name for variable in self._descriptor.variables),
            )
        except OSError as exc:
            QMessageBox.critical(
                self,
                self.windowTitle(),
                self._translator.t("error.optimize", message=str(exc)),
            )

    def _best_swr_evaluation(self) -> CandidateEvaluation | None:
        if self._result is None:
            return None
        candidates = [
            evaluation
            for evaluation in self._result.evaluations
            if evaluation.feasible and math.isfinite(evaluation.metrics.get("swr", math.inf))
        ]
        if not candidates:
            return None
        return min(
            candidates,
            key=lambda evaluation: (
                evaluation.metrics["swr"],
                evaluation.score if evaluation.score is not None else math.inf,
            ),
        )

    def _best_swr_parameters(self) -> AntennaDesignParameters | None:
        evaluation = self._best_swr_evaluation()
        if evaluation is None:
            return None
        # Candidate evaluations carry only the active variables; locked
        # variables are stored in the descriptor's initial values.
        values = dict(self._descriptor.initial_values)
        values.update(evaluation.values)
        try:
            return self._descriptor.build_parameters(values)
        except (TypeError, ValueError):
            return None

    def _swr_hint_text(self, result: OptimizeAntennaResult) -> str:
        selected = result.best_metrics.get("swr")
        best = self._best_swr_evaluation()
        if (
            selected is None
            or not math.isfinite(selected)
            or best is None
            or best.metrics["swr"] >= selected - 0.05
        ):
            return ""
        return self._translator.t(
            "optimize.better_swr_available",
            selected=f"{selected:.2f}",
            best=f"{best.metrics['swr']:.2f}",
        )

    def _apply_best_swr_result(self) -> None:
        parameters = self._best_swr_parameters()
        if parameters is None:
            return
        if not self._confirm_apply(parameters):
            return
        self._selected_parameters = parameters
        self.accept()

    def _apply_result(self) -> None:
        if self._selected_parameters is None:
            return
        if not self._confirm_apply(self._selected_parameters):
            return
        self.accept()

    def selected_parameters(self) -> AntennaDesignParameters | None:
        return self._selected_parameters

    def selected_result(self) -> OptimizeAntennaResult | None:
        return self._result

    def reject(self) -> None:
        if self._runner.is_running:
            self._cancel_run()
            return
        super().reject()

    def closeEvent(self, event: QCloseEvent) -> None:
        if self._runner.is_running:
            self._runner.cancel()
            QMessageBox.information(
                self,
                self.windowTitle(),
                self._translator.t("optimize.close_optimization"),
            )
            event.ignore()
            return
        super().closeEvent(event)
