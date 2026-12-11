# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Generic bounded multi-element optimization dialog."""

from __future__ import annotations

import math
import time
from collections.abc import Callable
from dataclasses import dataclass

from PySide6.QtCore import Qt
from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import (
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QWidget,
)

from ...application.cancellation import EventCancelToken
from ...application.ports.antenna_solver import AntennaSolver
from ...application.use_cases.optimize_elements import (
    ElementOptimizationObjective,
    ElementOptimizationWeights,
    OptimizeElementsCommand,
)
from ...domain.antennas.design import AntennaDesignParameters
from ...domain.optimization.multi_variable import (
    BoundedEvaluation,
    BoundedResult,
    BoundedStatus,
    BoundedVariable,
    rank_bounded,
)
from ...domain.optimization.pareto import ParetoObjectives, pareto_ranks
from ...domain.optimization.synthesis import SynthesisTarget
from ...domain.simulation.bands import amateur_band_for
from ...domain.simulation.spec import SimulationSpec
from ..help import apply_form_help
from ..i18n import Translator
from ..units import UnitSystem, length_from_m, length_unit_key
from ..widgets.task_progress import TaskProgressBar, TaskProgressState
from ..widgets.tool_dialog import ToolDialogFrame
from ..workers.element_optimization_worker import ElementOptimizationWorker
from ..workers.task_runner import TaskRunner


@dataclass(frozen=True, slots=True)
class ElementOptimizationBand:
    """One band option for a frequency-dependent element optimization."""

    band_id: str
    label: str
    frequency_hz: float

    def __post_init__(self) -> None:
        if not self.band_id.strip() or not self.label.strip():
            raise ValueError("band id and label must not be empty")
        if self.frequency_hz <= 0.0:
            raise ValueError("band frequency must be positive")


@dataclass(frozen=True, slots=True)
class ElementOptimizationVariable:
    name: str
    label: str
    current_m: float
    integer: bool = False
    minimum: float | None = None
    maximum: float | None = None
    band_id: str | None = None

    def __post_init__(self) -> None:
        if self.maximum is not None and self.minimum is None:
            raise ValueError("maximum requires a minimum")
        if self.minimum is not None and self.maximum is not None and self.maximum <= self.minimum:
            raise ValueError("variable maximum must exceed minimum")
        if self.band_id is not None and not self.band_id.strip():
            raise ValueError("band_id must not be empty when provided")


BuildParameters = Callable[[dict[str, float]], AntennaDesignParameters]

_EVAL_GAIN = 5
_EVAL_FRONT_TO_BACK = 6
_EVAL_EFFICIENCY = 7
_EVAL_PARETO = 8
_EVAL_MESSAGE = 10


class ElementOptimizationDialog(ToolDialogFrame):
    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        solver: AntennaSolver,
        base_spec: SimulationSpec,
        *,
        title_key: str,
        variables: tuple[ElementOptimizationVariable, ...],
        build_parameters: BuildParameters,
        objectives: tuple[ElementOptimizationObjective, ...],
        default_frequency_hz: float,
        default_target_resistance_ohm: float = 50.0,
        hint_key: str = "element_optimize.hint",
        bands: tuple[ElementOptimizationBand, ...] = (),
        default_band_id: str | None = None,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(
            title=translator.t(title_key),
            initial_size=(1_050, 760),
            parent=parent,
        )
        self._translator = translator
        self._unit_system = unit_system
        self._solver = solver
        self._base_spec = base_spec
        self._variables_spec = variables
        self._build = build_parameters
        self._objectives = objectives
        self._bands = bands
        self._bands_by_id = {band.band_id: band for band in bands}
        self._runner = TaskRunner(self)
        self._runner.succeeded.connect(self._on_finished)
        self._runner.failed.connect(self._on_failed)
        self._runner.finished.connect(self._on_thread_finished)
        self._cancel_token: EventCancelToken | None = None
        self._result: BoundedResult | None = None
        self._selected_parameters: AntennaDesignParameters | None = None
        self._run_objective = objectives[0]
        self._run_weights = ElementOptimizationWeights()
        self._ordered_evaluations: tuple[BoundedEvaluation, ...] = ()
        self._updating = False
        self._ready = False
        self._run_estimated_evaluations = 0
        self._last_progress_emit = 0.0

        self._objective = QComboBox(self)
        for objective in objectives:
            self._objective.addItem("", objective.value)
        self._objective.currentIndexChanged.connect(self._objective_changed)

        self._frequency = QDoubleSpinBox(self)
        self._frequency.setRange(0.1, 100_000.0)
        self._frequency.setDecimals(6)
        self._frequency.setSuffix(" MHz")
        self._band: QComboBox | None = None
        initial_frequency_hz = default_frequency_hz
        if bands:
            self._band = QComboBox(self)
            for band in bands:
                self._band.addItem(band.label, band.band_id)
            self._band.addItem(translator.t("element_optimize.band_custom"), None)
            selected_band = self._bands_by_id.get(default_band_id or "")
            if selected_band is not None:
                initial_frequency_hz = selected_band.frequency_hz
            self._band.currentIndexChanged.connect(self._band_changed)
            self._frequency.valueChanged.connect(self._frequency_changed)
        self._frequency.setValue(initial_frequency_hz / 1_000_000.0)
        self._frequency.setToolTip(translator.t("element_optimize.frequency_hint"))
        if self._band is not None:
            self._sync_band_to_frequency()

        self._target_r = QDoubleSpinBox(self)
        self._target_r.setRange(1.0, 10_000.0)
        self._target_r.setDecimals(3)
        self._target_r.setValue(default_target_resistance_ohm)
        self._target_r.setSuffix(" Ω")

        self._target_x = QDoubleSpinBox(self)
        self._target_x.setRange(-10_000.0, 10_000.0)
        self._target_x.setDecimals(3)
        self._target_x.setValue(0.0)
        self._target_x.setSuffix(" Ω")

        def weight() -> QDoubleSpinBox:
            box = QDoubleSpinBox(self)
            box.setRange(0.0, 100.0)
            box.setDecimals(2)
            box.setSingleStep(0.1)
            return box

        self._weight_gain = weight()
        self._weight_gain.setValue(1.0)
        self._weight_fb = weight()
        self._weight_fb.setValue(1.0)
        self._weight_swr = weight()
        self._weight_swr.setValue(1.0)
        self._weight_efficiency = weight()
        self._weight_efficiency.setValue(0.0)
        self._label_weight_gain = QLabel(translator.t("element_optimize.weight_gain"), self)
        self._label_weight_fb = QLabel(translator.t("element_optimize.weight_fb"), self)
        self._label_weight_swr = QLabel(translator.t("element_optimize.weight_swr"), self)
        self._label_weight_efficiency = QLabel(
            translator.t("element_optimize.weight_efficiency"), self
        )

        self._bound_percent = QDoubleSpinBox(self)
        self._bound_percent.setRange(1.0, 50.0)
        self._bound_percent.setDecimals(1)
        self._bound_percent.setValue(10.0)
        self._bound_percent.setSuffix(" %")
        self._bound_percent.valueChanged.connect(self._update_bounds)

        self._max_evaluations = QSpinBox(self)
        self._max_evaluations.setRange(10, 500)
        self._max_evaluations.setValue(81)

        self._samples = QSpinBox(self)
        self._samples.setRange(3, 9)
        self._samples.setValue(5)

        self._passes = QSpinBox(self)
        self._passes.setRange(1, 8)
        self._passes.setValue(4)

        self._table = QTableWidget(len(variables), 6, self)
        self._table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self._table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self._table.setAlternatingRowColors(True)
        self._table.verticalHeader().setVisible(False)
        self._table.horizontalHeader().setStretchLastSection(True)
        self._table.itemChanged.connect(self._use_changed)

        self._label_objective = QLabel(translator.t("optimize.objective"), self)
        self._label_band = QLabel(translator.t("element_optimize.band"), self)
        self._label_frequency = QLabel(translator.t("synthesis.target_frequency"), self)
        self._label_r = QLabel(translator.t("synthesis.target_resistance"), self)
        self._label_x = QLabel(translator.t("synthesis.target_reactance"), self)
        self._label_bound = QLabel(translator.t("yagi_optimize.bound"), self)
        self._label_evaluations = QLabel(translator.t("optimize.max_evaluations"), self)
        self._label_samples = QLabel(translator.t("yagi_optimize.samples"), self)
        self._label_passes = QLabel(translator.t("yagi_optimize.passes"), self)

        for label, key in (
            (self._label_objective, "optimize.objective"),
            (self._label_band, "element_optimize.band"),
            (self._label_frequency, "synthesis.target_frequency"),
            (self._label_r, "synthesis.target_resistance"),
            (self._label_x, "synthesis.target_reactance"),
            (self._label_weight_gain, "element_optimize.weight_gain"),
            (self._label_weight_fb, "element_optimize.weight_fb"),
            (self._label_weight_swr, "element_optimize.weight_swr"),
            (self._label_weight_efficiency, "element_optimize.weight_efficiency"),
            (self._label_bound, "yagi_optimize.bound"),
            (self._label_evaluations, "optimize.max_evaluations"),
            (self._label_samples, "yagi_optimize.samples"),
            (self._label_passes, "yagi_optimize.passes"),
        ):
            label.setObjectName(key)
        form = QFormLayout()
        self._form = form
        form.addRow(self._label_objective, self._objective)
        if self._band is not None:
            form.addRow(self._label_band, self._band)
        form.addRow(self._label_frequency, self._frequency)
        form.addRow(self._label_r, self._target_r)
        form.addRow(self._label_x, self._target_x)
        form.addRow(self._label_weight_gain, self._weight_gain)
        form.addRow(self._label_weight_fb, self._weight_fb)
        form.addRow(self._label_weight_swr, self._weight_swr)
        form.addRow(self._label_weight_efficiency, self._weight_efficiency)
        form.addRow(self._label_bound, self._bound_percent)
        form.addRow(self._label_evaluations, self._max_evaluations)
        form.addRow(self._label_samples, self._samples)
        form.addRow(self._label_passes, self._passes)
        apply_form_help(form, translator)

        self._evaluations = QTableWidget(0, 11, self)
        self._evaluations.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self._evaluations.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self._evaluations.setAlternatingRowColors(True)
        self._evaluations.verticalHeader().setVisible(False)
        self._evaluations.horizontalHeader().setStretchLastSection(True)
        self._evaluations_label = QLabel(translator.t("optimize.evaluations"), self)
        self._evaluations.itemSelectionChanged.connect(self._on_evaluation_selected)

        self._summary = QLabel(self)
        self._summary.setWordWrap(True)
        self._task_progress = TaskProgressBar(translator, self)
        self._hint = QLabel(translator.t(hint_key), self)
        self._hint.setWordWrap(True)
        self._band_warning = QLabel(self)
        self._band_warning.setWordWrap(True)
        self._band_warning.setStyleSheet("color: #9a6700;")
        self._band_warning.setVisible(False)

        self._run = QPushButton(translator.t("element_optimize.run"), self)
        self._cancel = QPushButton(translator.t("optimize.cancel_run"), self)
        self._apply = QPushButton(translator.t("element_optimize.apply"), self)
        self._close = QPushButton(translator.t("action.close"), self)
        self._cancel.setEnabled(False)
        self._apply.setEnabled(False)
        self._run.clicked.connect(self._start)
        self._cancel.clicked.connect(self._cancel_run)
        self._apply.clicked.connect(self._apply_result)
        self._close.clicked.connect(self.reject)

        buttons = QHBoxLayout()
        buttons.addWidget(self._run)
        buttons.addWidget(self._cancel)
        buttons.addStretch(1)
        buttons.addWidget(self._apply)
        buttons.addWidget(self._close)

        content = self.content_layout
        content.addLayout(form)
        content.addWidget(self._band_warning)
        content.addWidget(self._table, 1)
        content.addWidget(self._evaluations_label)
        content.addWidget(self._evaluations, 1)
        content.addWidget(self._summary)
        content.addWidget(self._hint)
        self.footer_layout.addWidget(self._task_progress)
        self.footer_layout.addLayout(buttons)

        self._retranslate()
        self._populate_table()
        self._objective_changed()
        self._ready = True
        self._update_band_warning()
        self._update_controls()

    def _retranslate(self) -> None:
        t = self._translator.t
        for index, objective in enumerate(self._objectives):
            self._objective.setItemText(index, t(f"element_optimize.objective.{objective.value}"))
        self._table.setHorizontalHeaderLabels(
            [
                t("moxon_optimize.variable"),
                t("yagi_optimize.use"),
                t("element_optimize.band"),
                t("element_optimize.current_value"),
                t("yagi_optimize.minimum"),
                t("yagi_optimize.maximum"),
            ]
        )
        self._label_band.setText(t("element_optimize.band"))
        if self._band is not None:
            for index, band in enumerate(self._bands):
                self._band.setItemText(index, band.label)
            self._band.setItemText(
                self._band.count() - 1,
                t("element_optimize.band_custom"),
            )
        swr_header = (
            t("table.swr_target")
            if self._objective_value() is ElementOptimizationObjective.TARGET_IMPEDANCE
            else t("table.swr")
        )
        self._evaluations.setHorizontalHeaderLabels(
            [
                t("optimize.rank"),
                t("optimize.iteration"),
                t("table.resistance"),
                t("table.reactance"),
                swr_header,
                t("optimize.gain"),
                t("yagi_optimize.front_to_back"),
                t("optimize.efficiency"),
                t("element_optimize.pareto"),
                t("yagi_optimize.objective_value"),
                t("optimize.message"),
            ]
        )
        self._evaluations.setColumnHidden(
            _EVAL_PARETO,
            self._objective_value() is not ElementOptimizationObjective.MULTI_OBJECTIVE,
        )
        apply_form_help(self._form, self._translator)

    def _populate_table(self) -> None:
        self._updating = True
        try:
            for row, variable in enumerate(self._variables_spec):
                self._table.setItem(row, 0, QTableWidgetItem(variable.label))
                use = QTableWidgetItem("")
                use.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsUserCheckable)
                use.setCheckState(Qt.CheckState.Checked)
                self._table.setItem(row, 1, use)
                band = self._bands_by_id.get(variable.band_id or "")
                self._table.setItem(row, 2, QTableWidgetItem(band.label if band else ""))
                self._table.setItem(
                    row,
                    3,
                    QTableWidgetItem(self._variable_display(variable.current_m, variable)),
                )
        finally:
            self._updating = False
        self._update_bounds()

    def _band_changed(self, *_args: object) -> None:
        if not self._ready or self._updating or self._band is None:
            return
        band_id = self._band.currentData()
        if not isinstance(band_id, str):
            self._update_band_warning()
            return
        band = self._bands_by_id.get(band_id)
        if band is None:
            return
        self._updating = True
        try:
            self._frequency.setValue(band.frequency_hz / 1_000_000.0)
        finally:
            self._updating = False
        self._update_band_warning()

    def _frequency_changed(self, *_args: object) -> None:
        if not self._ready or self._updating or self._band is None:
            return
        self._sync_band_to_frequency()
        self._update_band_warning()

    def _sync_band_to_frequency(self) -> None:
        if self._band is None:
            return
        target = self._frequency.value()
        index = next(
            (
                index
                for index, band in enumerate(self._bands)
                if math.isclose(band.frequency_hz / 1_000_000.0, target, abs_tol=1e-4)
            ),
            self._band.count() - 1,
        )
        self._updating = True
        try:
            self._band.setCurrentIndex(index)
        finally:
            self._updating = False

    def _use_changed(self, item: QTableWidgetItem) -> None:
        if not self._ready or self._updating or self._band is None or item.column() != 1:
            return
        selected = self._selected_indices()
        if len(selected) != 1:
            return
        band_id = self._variables_spec[selected[0]].band_id
        if band_id is None:
            return
        index = self._band.findData(band_id)
        if index >= 0:
            self._band.setCurrentIndex(index)
        self._update_band_warning()

    def _update_band_warning(self) -> None:
        if self._band is None or self._band.currentData() is None:
            self._band_warning.setVisible(False)
            return
        selected_band_ids: set[str] = set()
        for index in self._selected_indices():
            band_id = self._variables_spec[index].band_id
            if band_id is not None:
                selected_band_ids.add(band_id)
        target_band = amateur_band_for(self._frequency.value() * 1_000_000.0)
        if not selected_band_ids or target_band is None or target_band.name in selected_band_ids:
            self._band_warning.setVisible(False)
            return
        selected_labels = ", ".join(sorted(selected_band_ids))
        self._band_warning.setText(
            self._translator.t(
                "element_optimize.band_mismatch",
                selected=selected_labels,
                target=target_band.name,
            )
        )
        self._band_warning.setVisible(True)

    def _update_bounds(self, *_args: object) -> None:
        if self._updating:
            return
        factor = self._bound_percent.value() / 100.0
        self._updating = True
        try:
            for row, variable in enumerate(self._variables_spec):
                low, high = self._variable_bounds(variable, factor)
                self._table.setItem(row, 4, QTableWidgetItem(self._variable_display(low, variable)))
                self._table.setItem(
                    row, 5, QTableWidgetItem(self._variable_display(high, variable))
                )
        finally:
            self._updating = False

    def _variable_display(self, value_m: float, variable: ElementOptimizationVariable) -> str:
        if variable.integer:
            return f"{value_m:.0f}"
        return f"{length_from_m(value_m, self._unit_system):.3f}"

    def _selected_indices(self) -> tuple[int, ...]:
        return tuple(
            row
            for row in range(self._table.rowCount())
            if (item := self._table.item(row, 1)) is not None
            and item.checkState() == Qt.CheckState.Checked
        )

    def _objective_value(self) -> ElementOptimizationObjective:
        return ElementOptimizationObjective(str(self._objective.currentData()))

    def _objective_changed(self, *_args: object) -> None:
        target = self._objective_value() is ElementOptimizationObjective.TARGET_IMPEDANCE
        multi = self._objective_value() is ElementOptimizationObjective.MULTI_OBJECTIVE
        self._label_r.setVisible(target)
        self._label_x.setVisible(target)
        self._target_r.setVisible(target)
        self._target_x.setVisible(target)
        for label, widget in (
            (self._label_weight_gain, self._weight_gain),
            (self._label_weight_fb, self._weight_fb),
            (self._label_weight_swr, self._weight_swr),
            (self._label_weight_efficiency, self._weight_efficiency),
        ):
            label.setVisible(multi)
            widget.setVisible(multi)
        swr_header = (
            self._translator.t("table.swr_target") if target else self._translator.t("table.swr")
        )
        self._evaluations.setHorizontalHeaderItem(4, QTableWidgetItem(swr_header))
        self._evaluations.setColumnHidden(
            _EVAL_PARETO,
            not multi,
        )

    def _target(self) -> SynthesisTarget:
        target_impedance = self._objective_value() is ElementOptimizationObjective.TARGET_IMPEDANCE
        return SynthesisTarget(
            frequency_hz=self._frequency.value() * 1_000_000.0,
            resistance_ohm=(
                self._target_r.value()
                if target_impedance
                else self._base_spec.reference_impedance_ohm
            ),
            reactance_ohm=self._target_x.value() if target_impedance else 0.0,
        )

    def _variable_bounds(
        self,
        variable: ElementOptimizationVariable,
        factor: float,
    ) -> tuple[float, float]:
        if variable.minimum is not None and variable.maximum is not None:
            low, high = variable.minimum, variable.maximum
        else:
            low = max(variable.current_m * (1.0 - factor), 1e-3)
            high = variable.current_m * (1.0 + factor)
            if variable.minimum is not None:
                low = max(low, variable.minimum)
                if high <= low:
                    high = low + max(abs(low) * 0.01, 1e-3)
        if variable.integer:
            low = float(math.floor(low))
            high = float(math.ceil(high))
            if high <= low:
                low = max(0.0, variable.current_m - 1.0)
                high = variable.current_m + 1.0
        return low, high

    def _variables(self) -> tuple[tuple[BoundedVariable, ...], dict[str, float]]:
        factor = self._bound_percent.value() / 100.0
        variables: list[BoundedVariable] = []
        starts: dict[str, float] = {}
        for index in self._selected_indices():
            variable = self._variables_spec[index]
            low, high = self._variable_bounds(variable, factor)
            variables.append(
                BoundedVariable(
                    variable.name,
                    low,
                    high,
                    integer=variable.integer,
                )
            )
            starts[variable.name] = variable.current_m
        if not variables:
            raise ValueError(self._translator.t("element_optimize.no_variables"))
        return tuple(variables), starts

    def _build_with_frequency(self, values: dict[str, float]) -> AntennaDesignParameters:
        target = self._target()
        return self._build({**values, "__frequency_hz": target.frequency_hz})

    def _on_progress(self, completed: int) -> None:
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
        self._task_progress.set_progress(
            display,
            "optimize.progress_evaluations",
            completed=completed,
            total=total,
        )

    def _start(self) -> None:
        if self._runner.is_running:
            return
        try:
            variables, starts = self._variables()
            target = self._target()
        except ValueError as exc:
            QMessageBox.critical(self, self.windowTitle(), str(exc))
            return
        self._result = None
        self._selected_parameters = None
        self._run_objective = self._objective_value()
        self._run_weights = ElementOptimizationWeights(
            gain=self._weight_gain.value(),
            front_to_back=self._weight_fb.value(),
            swr=self._weight_swr.value(),
            efficiency=self._weight_efficiency.value(),
        )
        self._evaluations.setRowCount(0)
        self._summary.setText(self._translator.t("element_optimize.running"))
        self._apply.setEnabled(False)
        self._cancel_token = EventCancelToken()
        command = OptimizeElementsCommand(
            build_parameters=lambda values: self._build_with_frequency(dict(values)),
            variables=variables,
            start_values=starts,
            target=target,
            base_spec=self._base_spec,
            objective=self._run_objective,
            weights=self._run_weights,
            max_evaluations=self._max_evaluations.value(),
            samples=self._samples.value(),
            passes=self._passes.value(),
            cancel_token=self._cancel_token,
        )
        self._run_estimated_evaluations = self._max_evaluations.value()
        self._last_progress_emit = 0.0
        self._task_progress.begin_determinate(
            self._run_estimated_evaluations,
            "element_optimize.running",
        )
        worker = ElementOptimizationWorker(self._solver, command)
        worker.progress.connect(self._on_progress)
        self._runner.start(worker, cancel=self._cancel_token)
        self._update_controls()

    def _cancel_run(self) -> None:
        if self._cancel_token is not None:
            self._cancel_token.cancel()
            self._summary.setText(self._translator.t("element_optimize.running"))
            self._cancel.setEnabled(False)
            self._task_progress.mark_cancelling("status.cancelling")

    def _on_finished(self, result: BoundedResult) -> None:
        if result.status is BoundedStatus.CANCELLED:
            self._task_progress.cancel("progress.cancelled")
        elif result.status is BoundedStatus.ERROR:
            self._task_progress.fail("progress.failed")
        else:
            self._task_progress.complete(
                "optimize.progress_completed",
                count=len(result.evaluations),
            )
        self._result = result
        self._populate_evaluations(result)
        self._summary.setText(self._summary_text(result))
        if result.best_values is not None:
            self._selected_parameters = self._build_with_frequency(dict(result.best_values))
        self._apply.setEnabled(self._selected_parameters is not None)
        self.content_changed()

    def _on_failed(self, message: str) -> None:
        self._task_progress.fail("progress.failed")
        self._summary.setText(self._translator.t("element_optimize.error", message=message))
        self.content_changed()
        QMessageBox.critical(
            self,
            self.windowTitle(),
            self._translator.t("element_optimize.error", message=message),
        )

    def _on_thread_finished(self) -> None:
        self._cancel_token = None
        self._update_controls()
        self.content_changed()

    def _update_controls(self) -> None:
        running = self._runner.is_running
        controls: list[QWidget] = [
            self._objective,
            self._frequency,
            self._target_r,
            self._target_x,
            self._weight_gain,
            self._weight_fb,
            self._weight_swr,
            self._weight_efficiency,
            self._bound_percent,
            self._max_evaluations,
            self._samples,
            self._passes,
            self._table,
        ]
        if self._band is not None:
            controls.append(self._band)
        for widget in controls:
            widget.setEnabled(not running)
        self._run.setEnabled(not running)
        self._cancel.setEnabled(running)
        self._close.setEnabled(not running)
        if running:
            self._apply.setEnabled(False)

    def _length_display(self, value_m: float) -> str:
        value = length_from_m(value_m, self._unit_system)
        unit = self._translator.t(length_unit_key(self._unit_system))
        return f"{value:.3f} {unit}"

    def _objective_text(self, evaluation: BoundedEvaluation) -> str:
        if evaluation.score is None:
            return "—"
        if self._run_objective is ElementOptimizationObjective.TARGET_IMPEDANCE:
            return f"ΔZ={evaluation.score:.3f} Ω"
        gain = evaluation.metrics.get("max_gain_db")
        front_to_back = evaluation.metrics.get("front_to_back_db")
        if self._run_objective is ElementOptimizationObjective.MAX_GAIN and gain is not None:
            return f"G={gain:.2f} dBi"
        if self._run_objective is ElementOptimizationObjective.MULTI_OBJECTIVE:
            return f"Score={-evaluation.score:.3f}"
        if front_to_back is not None:
            return f"F/B={front_to_back:.2f} dB"
        return "—"

    def _populate_evaluations(self, result: BoundedResult) -> None:
        ordered = rank_bounded(result.evaluations)
        self._ordered_evaluations = ordered
        self._evaluations.setColumnHidden(
            _EVAL_PARETO,
            self._run_objective is not ElementOptimizationObjective.MULTI_OBJECTIVE,
        )
        for column, metric_values in (
            (_EVAL_GAIN, (evaluation.metrics.get("max_gain_db") for evaluation in ordered)),
            (
                _EVAL_FRONT_TO_BACK,
                (evaluation.metrics.get("front_to_back_db") for evaluation in ordered),
            ),
            (
                _EVAL_EFFICIENCY,
                (evaluation.metrics.get("efficiency_percent") for evaluation in ordered),
            ),
        ):
            available = any(value is not None and math.isfinite(value) for value in metric_values)
            self._evaluations.setColumnHidden(column, not available)
        self._evaluations.setColumnHidden(
            _EVAL_MESSAGE,
            not any(evaluation.error for evaluation in ordered),
        )
        ranks: dict[int, int] = {}
        if self._run_objective is ElementOptimizationObjective.MULTI_OBJECTIVE:
            ranks = pareto_ranks(
                ordered,
                ParetoObjectives(
                    gain=self._run_weights.gain > 0.0,
                    front_to_back=self._run_weights.front_to_back > 0.0,
                    swr=self._run_weights.swr > 0.0,
                    efficiency=self._run_weights.efficiency > 0.0,
                ),
            )
        self._evaluations.setRowCount(len(ordered))
        for row, evaluation in enumerate(ordered):
            impedance = None
            if "resistance_ohm" in evaluation.metrics and "reactance_ohm" in evaluation.metrics:
                impedance = complex(
                    evaluation.metrics["resistance_ohm"],
                    evaluation.metrics["reactance_ohm"],
                )
            gain = evaluation.metrics.get("max_gain_db")
            front_to_back = evaluation.metrics.get("front_to_back_db")
            efficiency = evaluation.metrics.get("efficiency_percent")
            values = [
                str(row + 1),
                str(evaluation.index),
                f"{impedance.real:.3f}" if impedance is not None else "—",
                f"{impedance.imag:+.3f}" if impedance is not None else "—",
                (f"{evaluation.metrics['swr']:.3f}" if "swr" in evaluation.metrics else "—"),
                f"{gain:.2f}" if gain is not None else "—",
                f"{front_to_back:.2f}" if front_to_back is not None else "—",
                f"{efficiency:.2f}" if efficiency is not None else "—",
                str(ranks[evaluation.index]) if evaluation.index in ranks else "—",
                self._objective_text(evaluation),
                evaluation.error or "",
            ]
            for column, value in enumerate(values):
                item = QTableWidgetItem(value)
                if column in {2, 3, 4, 5, 6, 7, 8, 9}:
                    item.setTextAlignment(
                        Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
                    )
                self._evaluations.setItem(row, column, item)
        self._evaluations.resizeColumnsToContents()
        self._evaluations.horizontalHeader().setStretchLastSection(True)

    def _on_evaluation_selected(self) -> None:
        rows = sorted({index.row() for index in self._evaluations.selectedIndexes()})
        if not rows or rows[0] >= len(self._ordered_evaluations):
            return
        evaluation = self._ordered_evaluations[rows[0]]
        if evaluation.score is None:
            return
        try:
            self._selected_parameters = self._build_with_frequency(dict(evaluation.values))
        except (ValueError, TypeError):
            return
        self._apply.setEnabled(True)
        self._summary.setText(
            self._translator.t(
                "element_optimize.selected_summary",
                objective=self._objective_text(evaluation),
            )
        )

    def _summary_text(self, result: BoundedResult) -> str:
        if result.best_values is None:
            return self._translator.t("element_optimize.no_best")
        best = next(
            (
                evaluation
                for evaluation in result.evaluations
                if evaluation.values == result.best_values
            ),
            None,
        )
        variables = {variable.name: variable for variable in self._variables_spec}
        parts = []
        for name, value in sorted(result.best_values.items()):
            variable = variables.get(name)
            display = (
                self._variable_display(value, variable)
                if variable is not None
                else self._length_display(value)
            )
            parts.append(f"{name}={display}")
        dimensions = ", ".join(parts)
        return self._translator.t(
            "element_optimize.summary",
            dimensions=dimensions,
            objective=self._objective_text(best) if best is not None else "—",
        )

    def _apply_result(self) -> None:
        if self._selected_parameters is not None:
            self.accept()

    def selected_parameters(self) -> AntennaDesignParameters | None:
        return self._selected_parameters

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
                self._translator.t("element_optimize.close"),
            )
            event.ignore()
            return
        super().closeEvent(event)
