# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Measurements tab: comparison, uncertainty, resonance, and plot."""

from __future__ import annotations

import math
from uuid import UUID

import pyqtgraph as pg
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QComboBox,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...domain.measurement import Measurement, MeasurementPoint, MeasurementSession
from ...domain.measurement_comparison import compare_measurement
from ...domain.measurement_uncertainty import (
    MeasurementDocumentationStatus,
    MeasurementUncertaintyLevel,
    assess_measurement_uncertainty,
)
from ...domain.simulation.resonance import find_resonances
from ...domain.simulation.result import SimulationResult
from ..help import apply_help
from ..i18n import Translator
from ..theme import theme_colors
from .chart_cursor import ChartCursor, CursorSeries


class MeasurementsTab(QWidget):
    """Own the measurement selector, comparison table, plot, and uncertainty card."""

    measurement_edit_requested = Signal(object)
    measurement_delete_requested = Signal(object)
    measurement_sessions_requested = Signal()
    measurement_compare_requested = Signal(object)
    measurement_tune_requested = Signal(object)

    def __init__(
        self,
        translator: Translator,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self._translator = translator
        self._colors = theme_colors(self.palette())
        self._result: SimulationResult | None = None
        self._measurements: tuple[Measurement, ...] = ()
        self._measurement_session_names: dict[UUID, str] = {}
        self._measurement_session_data: dict[UUID, MeasurementSession] = {}
        self._measurement_selector = QComboBox(self)
        self._measurement_selector_label = QLabel(self)
        self._measurement_selector.currentIndexChanged.connect(self._render_measurements)
        self._measurement_metric = QComboBox(self)
        self._measurement_metric.addItem("", "swr")
        self._measurement_metric.addItem("", "resistance")
        self._measurement_metric.addItem("", "reactance")
        self._measurement_metric.addItem("", "magnitude")
        self._measurement_metric.currentIndexChanged.connect(self._render_measurements)
        self._measurement_metric_label = QLabel(self)
        self._measurement_edit = QPushButton(translator.t("measurement.edit"), self)
        self._measurement_delete = QPushButton(translator.t("measurement.delete"), self)
        self._measurement_sessions = QPushButton(translator.t("measurement.sessions"), self)
        self._measurement_compare = QPushButton(translator.t("measurement.compare"), self)
        self._measurement_tune = QPushButton(translator.t("measurement.tune"), self)
        self._measurement_edit.setEnabled(False)
        self._measurement_delete.setEnabled(False)
        self._measurement_compare.setEnabled(False)
        self._measurement_tune.setEnabled(False)
        self._measurement_edit.clicked.connect(self._request_measurement_edit)
        self._measurement_delete.clicked.connect(self._request_measurement_delete)
        self._measurement_sessions.clicked.connect(self.measurement_sessions_requested.emit)
        self._measurement_compare.clicked.connect(self._request_measurement_compare)
        self._measurement_tune.clicked.connect(self._request_measurement_tune)
        self._measurement_table = QTableWidget(0, 8, self)
        self._configure_table(self._measurement_table)
        self._measurement_plot = self._make_plot()
        self._measurement_plot.addLegend()
        self._measurement_details = QLabel(self)
        self._measurement_details.setWordWrap(True)
        self._measurement_details.setTextFormat(Qt.TextFormat.PlainText)
        self._measurement_comparison = QLabel(self)
        self._measurement_comparison.setWordWrap(True)
        self._measurement_resonance = QLabel(self)
        self._measurement_resonance.setWordWrap(True)
        measurement_controls = QHBoxLayout()
        measurement_controls.addWidget(self._measurement_selector_label)
        measurement_controls.addWidget(self._measurement_selector)
        measurement_controls.addSpacing(12)
        measurement_controls.addWidget(self._measurement_metric_label)
        measurement_controls.addWidget(self._measurement_metric)
        measurement_controls.addSpacing(12)
        measurement_controls.addWidget(self._measurement_edit)
        measurement_controls.addWidget(self._measurement_delete)
        measurement_controls.addSpacing(12)
        measurement_controls.addWidget(self._measurement_sessions)
        measurement_controls.addWidget(self._measurement_compare)
        measurement_controls.addWidget(self._measurement_tune)
        measurement_controls.addStretch(1)
        self._uncertainty_group = QGroupBox(self)
        self._uncertainty_level = QLabel(self._uncertainty_group)
        self._uncertainty_level.setTextFormat(Qt.TextFormat.PlainText)
        self._uncertainty_group.setVisible(False)
        self._uncertainty_factors = QLabel(self._uncertainty_group)
        self._uncertainty_factors.setWordWrap(True)
        self._uncertainty_factors.setTextFormat(Qt.TextFormat.PlainText)
        self._uncertainty_factors.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )
        self._uncertainty_warnings = QLabel(self._uncertainty_group)
        self._uncertainty_warnings.setWordWrap(True)
        self._uncertainty_warnings.setTextFormat(Qt.TextFormat.PlainText)
        self._uncertainty_warnings.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )
        self._uncertainty_warnings.setStyleSheet(f"color: {self._colors.reactance.name()};")
        self._uncertainty_disclaimer = QLabel(self._uncertainty_group)
        self._uncertainty_disclaimer.setWordWrap(True)
        self._uncertainty_disclaimer.setTextFormat(Qt.TextFormat.PlainText)
        self._uncertainty_disclaimer.setStyleSheet("font-style: italic;")
        uncertainty_layout = QVBoxLayout(self._uncertainty_group)
        uncertainty_layout.addWidget(self._uncertainty_level)
        uncertainty_layout.addWidget(self._uncertainty_factors)
        uncertainty_layout.addWidget(self._uncertainty_warnings)
        uncertainty_layout.addWidget(self._uncertainty_disclaimer)
        apply_help(self._uncertainty_group, self._translator, "measurement.uncertainty.title")
        apply_help(
            self._uncertainty_level,
            self._translator,
            "measurement.uncertainty.level",
        )
        apply_help(
            self._uncertainty_factors,
            self._translator,
            "measurement.uncertainty.factors",
        )
        apply_help(
            self._uncertainty_warnings,
            self._translator,
            "measurement.uncertainty.warnings",
        )
        measurement_layout = QVBoxLayout(self)
        measurement_layout.setContentsMargins(0, 0, 0, 0)
        measurement_layout.addLayout(measurement_controls)
        measurement_layout.addWidget(self._uncertainty_group)
        measurement_layout.addWidget(self._measurement_details)
        measurement_layout.addWidget(self._measurement_comparison)
        measurement_layout.addWidget(self._measurement_resonance)
        measurement_layout.addWidget(self._measurement_table, 1)
        measurement_layout.addWidget(self._measurement_plot, 2)
        self._measurement_cursor = ChartCursor(self._measurement_plot)
        self.retranslate()

    def _render_measurements(self) -> None:
        self._measurement_table.setRowCount(0)
        self._measurement_plot.clear()
        self._measurement_cursor.clear()
        self._measurement_plot.setTitle(
            self._translator.t("measurement.none"), color=self._colors.text
        )
        self._measurement_resonance.setText("")
        self._measurement_resonance.setVisible(False)
        self._uncertainty_group.setVisible(False)
        index = self._measurement_selector.currentIndex()
        valid = 0 <= index < len(self._measurements)
        self._measurement_edit.setEnabled(valid)
        self._measurement_delete.setEnabled(valid)
        self._measurement_tune.setEnabled(valid)
        if not valid:
            return
        measurement = self._measurements[index]
        self._uncertainty_group.setVisible(True)
        self._render_measurement_uncertainty(measurement)
        self._measurement_compare.setEnabled(len(self._measurements) >= 2)
        details = []
        session = (
            self._measurement_session_names.get(measurement.session_id)
            if measurement.session_id is not None
            else None
        )
        if session:
            details.append(self._translator.t("measurement.session_value", value=session))
        if measurement.source:
            details.append(self._translator.t("measurement.source_value", value=measurement.source))
        if measurement.calibration:
            details.append(
                self._translator.t("measurement.calibration_value", value=measurement.calibration)
            )
        if measurement.reference_plane:
            details.append(
                self._translator.t(
                    "measurement.reference_plane_value",
                    value=measurement.reference_plane,
                )
            )
        if measurement.feed_line:
            details.append(
                self._translator.t("measurement.feed_line_value", value=measurement.feed_line)
            )
        if measurement.notes:
            details.append(self._translator.t("measurement.notes_value", value=measurement.notes))
        self._measurement_details.setText(" · ".join(details))
        comparison = (
            compare_measurement(
                measurement,
                [frequency.frequency_hz for frequency in self._result.frequencies],
                [frequency.impedance_ohm for frequency in self._result.frequencies],
            )
            if self._result is not None and self._result.frequencies
            else None
        )
        self._measurement_table.setRowCount(
            len(comparison.points) if comparison is not None else len(measurement.points)
        )
        for row, point in enumerate(measurement.points):
            measured = point.impedance_ohm
            simulated = comparison.points[row].simulated_ohm if comparison is not None else None
            error = comparison.points[row].error_ohm if comparison is not None else None
            swr = point.swr(measurement.reference_impedance_ohm)
            values = [
                f"{point.frequency_hz / 1e6:.6f}",
                f"{measured.real:.3f}",
                f"{measured.imag:+.3f}",
                f"{abs(measured):.3f}",
                "∞" if math.isinf(swr) else f"{swr:.3f}",
                f"{simulated.real:.3f}" if simulated is not None else "—",
                f"{simulated.imag:+.3f}" if simulated is not None else "—",
                f"{error:.3f}" if error is not None else "—",
            ]
            for column, value in enumerate(values):
                item = QTableWidgetItem(value)
                item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self._measurement_table.setItem(row, column, item)
        self._measurement_table.resizeColumnsToContents()
        if comparison is None:
            self._measurement_comparison.setText("")
            self._measurement_comparison.setVisible(False)
        elif comparison.compared_count:
            self._measurement_comparison.setText(
                self._translator.t(
                    "measurement.comparison_summary",
                    count=comparison.compared_count,
                    mean=f"{comparison.mean_error_ohm:.3f}",
                    maximum=f"{comparison.max_error_ohm:.3f}",
                )
            )
            self._measurement_comparison.setVisible(True)
        else:
            self._measurement_comparison.setText(self._translator.t("measurement.comparison_none"))
            self._measurement_comparison.setVisible(True)

        metric = str(self._measurement_metric.currentData() or "swr")
        metric_label = self._measurement_metric.currentText()
        metric_colors = {
            "swr": self._colors.swr,
            "resistance": self._colors.resistance,
            "reactance": self._colors.reactance,
            "magnitude": self._colors.pattern,
        }

        def measured_value(point: MeasurementPoint) -> float:
            if metric == "resistance":
                return point.impedance_ohm.real
            if metric == "reactance":
                return point.impedance_ohm.imag
            if metric == "magnitude":
                return abs(point.impedance_ohm)
            return point.swr(measurement.reference_impedance_ohm)

        measured_series = [
            (point.frequency_hz / 1e6, measured_value(point)) for point in measurement.points
        ]
        measured_series = [
            (frequency, value) for frequency, value in measured_series if math.isfinite(value)
        ]
        simulated_series: list[tuple[float, float]] = []
        if self._result is not None and self._result.frequencies:
            for frequency in self._result.frequencies:
                if metric == "resistance":
                    metric_value = frequency.impedance_ohm.real
                elif metric == "reactance":
                    metric_value = frequency.impedance_ohm.imag
                elif metric == "magnitude":
                    metric_value = abs(frequency.impedance_ohm)
                else:
                    metric_value = frequency.swr
                if math.isfinite(metric_value):
                    simulated_series.append((frequency.frequency_hz / 1e6, metric_value))

        title_key = (
            "measurement.comparison_title" if simulated_series else "measurement.measured_title"
        )
        self._measurement_plot.setTitle(
            self._translator.t(title_key, metric=metric_label),
            color=self._colors.text,
        )
        self._measurement_plot.setLabel(
            "bottom", self._translator.t("table.frequency"), color=self._colors.text
        )
        self._measurement_plot.setLabel("left", metric_label, color=self._colors.text)
        if measured_series:
            self._measurement_plot.plot(
                [point[0] for point in measured_series],
                [point[1] for point in measured_series],
                pen=pg.mkPen(metric_colors[metric], width=2),
                name=self._translator.t("measurement.measured"),
            )
        if simulated_series:
            self._measurement_plot.plot(
                [point[0] for point in simulated_series],
                [point[1] for point in simulated_series],
                pen=pg.mkPen(self._colors.pattern, width=2, style=Qt.PenStyle.DashLine),
                name=self._translator.t("measurement.simulated"),
            )

        cursor_series: list[CursorSeries] = []
        if measured_series:
            cursor_series.append(
                CursorSeries(
                    self._translator.t("measurement.measured"),
                    tuple(point[0] for point in measured_series),
                    tuple(point[1] for point in measured_series),
                    metric_colors[metric],
                    metric_label,
                )
            )
        if simulated_series:
            cursor_series.append(
                CursorSeries(
                    self._translator.t("measurement.simulated"),
                    tuple(point[0] for point in simulated_series),
                    tuple(point[1] for point in simulated_series),
                    self._colors.pattern,
                    metric_label,
                )
            )
        if cursor_series:
            self._measurement_cursor.set_series(
                cursor_series,
                readout_builder=lambda cursor_x, values: self._measurement_readout(
                    cursor_x, values
                ),
            )

        measured_resonances = find_resonances(
            [point.frequency_hz for point in measurement.points],
            [point.impedance_ohm for point in measurement.points],
        )
        simulated_resonances = (
            find_resonances(
                [frequency.frequency_hz for frequency in self._result.frequencies],
                [frequency.impedance_ohm for frequency in self._result.frequencies],
            )
            if self._result is not None and self._result.frequencies
            else ()
        )
        resonance_parts: list[str] = []
        if measured_resonances:
            resonance_parts.append(
                " · ".join(
                    self._translator.t(
                        "measurement.resonance_measured",
                        frequency=f"{point.frequency_hz / 1e6:.3f}",
                        resistance=f"{point.impedance_ohm.real:.2f}",
                    )
                    for point in measured_resonances
                )
            )
        else:
            resonance_parts.append(self._translator.t("measurement.resonance_none"))
        if simulated_resonances:
            resonance_parts.append(
                " · ".join(
                    self._translator.t(
                        "measurement.resonance_simulated",
                        frequency=f"{point.frequency_hz / 1e6:.3f}",
                        resistance=f"{point.impedance_ohm.real:.2f}",
                    )
                    for point in simulated_resonances
                )
            )
        if len(measured_resonances) == 1 and len(simulated_resonances) == 1:
            delta = (
                measured_resonances[0].frequency_hz - simulated_resonances[0].frequency_hz
            ) / 1e6
            resonance_parts.append(
                self._translator.t("measurement.resonance_delta", delta=f"{delta:+.3f}")
            )
        self._measurement_resonance.setText(" · ".join(resonance_parts))
        self._measurement_resonance.setVisible(bool(resonance_parts))

    def _render_measurement_uncertainty(self, measurement: Measurement) -> None:
        session = (
            self._measurement_session_data.get(measurement.session_id)
            if measurement.session_id is not None
            else None
        )
        assessment = assess_measurement_uncertainty(
            measurement,
            session=session,
            simulation=self._result,
        )
        t = self._translator.t
        level = t(f"measurement.uncertainty.level.{assessment.level.value}")
        self._uncertainty_level.setText(t("measurement.uncertainty.level_label", level=level))
        level_color = {
            MeasurementUncertaintyLevel.DOCUMENTED: self._colors.swr,
            MeasurementUncertaintyLevel.PARTIAL: self._colors.reactance,
            MeasurementUncertaintyLevel.LIMITED: self._colors.feed,
        }[assessment.level]
        self._uncertainty_level.setStyleSheet(f"font-weight: bold; color: {level_color.name()};")
        lines = [
            self._documentation_line(
                "calibration",
                assessment.calibration_status,
                assessment.calibration_value,
            ),
            self._documentation_line(
                "reference_plane",
                assessment.reference_plane_status,
                assessment.reference_plane_value,
            ),
            self._documentation_line(
                "feed_line",
                assessment.feed_line_status,
                assessment.feed_line_value,
            ),
        ]
        if assessment.conditions_status is MeasurementDocumentationStatus.DOCUMENTED:
            value = assessment.conditions_value
            if assessment.session_name:
                value = f"{assessment.session_name}: {value}"
            lines.append(t("measurement.uncertainty.conditions_value", value=value))
        else:
            lines.append(t("measurement.uncertainty.conditions_missing"))
        lines.append(
            t(
                "measurement.uncertainty.points_value",
                count=assessment.point_count,
                start=f"{assessment.start_frequency_hz / 1e6:.6f}",
                stop=f"{assessment.stop_frequency_hz / 1e6:.6f}",
                gap=f"{assessment.max_spacing_hz / 1e3:.3f}",
            )
        )
        lines.append(
            t(
                "measurement.uncertainty.reference_impedance_value",
                value=f"{assessment.reference_impedance_ohm:g}",
            )
        )
        if not assessment.resonance_frequencies_hz:
            lines.append(t("measurement.uncertainty.resonance_none"))
        elif len(assessment.resonance_frequencies_hz) == 1:
            lines.append(
                t(
                    "measurement.uncertainty.resonance_one",
                    frequency=f"{assessment.resonance_frequencies_hz[0] / 1e6:.6f}",
                )
            )
        else:
            frequencies = ", ".join(
                f"{frequency / 1e6:.3f}" for frequency in assessment.resonance_frequencies_hz
            )
            lines.append(
                t(
                    "measurement.uncertainty.resonance_multiple",
                    count=len(assessment.resonance_frequencies_hz),
                    frequencies=frequencies,
                )
            )
        if assessment.compared_count is None:
            lines.append(t("measurement.uncertainty.comparison_unavailable"))
        else:
            coverage = assessment.coverage_percent or 0.0
            lines.append(
                t(
                    "measurement.uncertainty.comparison_value",
                    compared=assessment.compared_count,
                    total=assessment.point_count,
                    coverage=f"{coverage:.0f}",
                )
            )
            if assessment.simulated_max_spacing_hz is not None:
                if assessment.simulated_max_spacing_hz > 0.0:
                    lines.append(
                        t(
                            "measurement.uncertainty.simulation_spacing_value",
                            gap=f"{assessment.simulated_max_spacing_hz / 1e3:.3f}",
                        )
                    )
                else:
                    lines.append(t("measurement.uncertainty.simulation_single"))
        self._uncertainty_factors.setText("\n".join(lines))
        warnings = [t(key) for key in assessment.warnings]
        self._uncertainty_warnings.setText(
            "\n".join(warnings) if warnings else t("measurement.uncertainty.warnings_none")
        )
        self._uncertainty_warnings.setStyleSheet(f"color: {self._colors.reactance.name()};")
        self._uncertainty_disclaimer.setText(t("measurement.uncertainty.disclaimer"))

    def _documentation_line(
        self,
        prefix: str,
        status: MeasurementDocumentationStatus,
        value: str,
    ) -> str:
        if status is MeasurementDocumentationStatus.MISSING:
            return self._translator.t(f"measurement.uncertainty.{prefix}_missing")
        if status is MeasurementDocumentationStatus.UNCERTAIN:
            return self._translator.t(
                f"measurement.uncertainty.{prefix}_uncertain",
                value=value,
            )
        return self._translator.t(
            f"measurement.uncertainty.{prefix}_value",
            value=value,
        )

    def _measurement_readout(
        self,
        frequency_mhz: float,
        values: tuple[tuple[str, float], ...],
    ) -> str:
        parts = [f"{frequency_mhz:.6f} MHz"]
        parts.extend(f"{label}: {value:.3f}" for label, value in values)
        return " · ".join(parts)

    def _request_measurement_edit(self) -> None:
        index = self._measurement_selector.currentIndex()
        if 0 <= index < len(self._measurements):
            self.measurement_edit_requested.emit(self._measurements[index])

    def _request_measurement_delete(self) -> None:
        index = self._measurement_selector.currentIndex()
        if 0 <= index < len(self._measurements):
            self.measurement_delete_requested.emit(self._measurements[index])

    def _request_measurement_compare(self) -> None:
        index = self._measurement_selector.currentIndex()
        measurement = self._measurements[index] if 0 <= index < len(self._measurements) else None
        self.measurement_compare_requested.emit(measurement)

    def _request_measurement_tune(self) -> None:
        index = self._measurement_selector.currentIndex()
        if 0 <= index < len(self._measurements):
            self.measurement_tune_requested.emit(self._measurements[index])

    @staticmethod
    def _configure_table(table: QTableWidget) -> None:
        table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        table.setAlternatingRowColors(True)
        table.verticalHeader().setVisible(False)
        table.horizontalHeader().setStretchLastSection(True)

    @staticmethod
    def _make_plot() -> pg.PlotWidget:
        plot = pg.PlotWidget()
        plot.showGrid(x=True, y=True, alpha=0.3)
        return plot

    def set_result(self, result: SimulationResult | None) -> None:
        self._result = result

    def set_measurements(
        self,
        measurements: tuple[Measurement, ...],
        session_names: dict[UUID, str] | None = None,
        sessions: tuple[MeasurementSession, ...] = (),
    ) -> None:
        self._measurements = measurements
        self._measurement_session_names = session_names or {}
        self._measurement_session_data = {session.id: session for session in sessions}
        self._measurement_selector.blockSignals(True)
        self._measurement_selector.clear()
        for measurement in measurements:
            session = (
                self._measurement_session_names.get(measurement.session_id)
                if measurement.session_id is not None
                else None
            )
            label = f"{measurement.name} · {session}" if session else measurement.name
            self._measurement_selector.addItem(label)
        self._measurement_selector.blockSignals(False)
        if self._measurement_selector.count():
            self._measurement_selector.setCurrentIndex(0)
        self._measurement_compare.setEnabled(len(measurements) >= 2)
        self._render_measurements()

    def refresh(self) -> None:
        """Refresh the comparison table, plot, and uncertainty card."""

        self._render_measurements()

    def retranslate(self) -> None:
        self._measurement_selector_label.setText(self._translator.t("measurement.select"))
        self._measurement_metric_label.setText(self._translator.t("measurement.metric"))
        self._measurement_edit.setText(self._translator.t("measurement.edit"))
        self._measurement_delete.setText(self._translator.t("measurement.delete"))
        self._measurement_sessions.setText(self._translator.t("measurement.sessions"))
        self._measurement_compare.setText(self._translator.t("measurement.compare"))
        self._measurement_tune.setText(self._translator.t("measurement.tune"))
        self._uncertainty_group.setTitle(self._translator.t("measurement.uncertainty.title"))
        self._uncertainty_disclaimer.setText(
            self._translator.t("measurement.uncertainty.disclaimer")
        )
        self._measurement_metric.setItemText(0, self._translator.t("table.swr"))
        self._measurement_metric.setItemText(1, self._translator.t("table.resistance"))
        self._measurement_metric.setItemText(2, self._translator.t("table.reactance"))
        self._measurement_metric.setItemText(3, self._translator.t("table.impedance"))
        self._measurement_table.setHorizontalHeaderLabels(
            [
                self._translator.t("table.frequency"),
                self._translator.t("measurement.measured_r"),
                self._translator.t("measurement.measured_x"),
                self._translator.t("measurement.measured_z"),
                self._translator.t("measurement.measured_swr"),
                self._translator.t("measurement.simulated_r"),
                self._translator.t("measurement.simulated_x"),
                self._translator.t("measurement.impedance_error"),
            ]
        )
        self.apply_accessibility()

    def apply_accessibility(self) -> None:
        apply_help(self._measurement_plot, self._translator, "chart.measurement")
        apply_help(self._measurement_table, self._translator, "table.measurement")
        header_text = self._translator.t("help.table.measurement")
        self._measurement_table.horizontalHeader().setToolTip(header_text)
        self._measurement_table.horizontalHeader().setAccessibleDescription(header_text)
        for label, control, key in (
            (self._measurement_selector_label, self._measurement_selector, "measurement.select"),
            (self._measurement_metric_label, self._measurement_metric, "measurement.metric"),
        ):
            apply_help(label, self._translator, key)
            apply_help(control, self._translator, key)
        apply_help(self._measurement_edit, self._translator, "measurement.edit")
        apply_help(self._measurement_delete, self._translator, "measurement.delete")
        apply_help(self._measurement_sessions, self._translator, "measurement.sessions")
        apply_help(self._measurement_compare, self._translator, "measurement.compare")
        apply_help(self._measurement_tune, self._translator, "measurement.tune")
        apply_help(self._uncertainty_group, self._translator, "measurement.uncertainty.title")
        apply_help(self._uncertainty_level, self._translator, "measurement.uncertainty.level")
        apply_help(self._uncertainty_factors, self._translator, "measurement.uncertainty.factors")
        apply_help(self._uncertainty_warnings, self._translator, "measurement.uncertainty.warnings")

    def apply_theme(self) -> None:
        self._colors = theme_colors(self.palette())
        self._measurement_plot.setBackground(self._colors.plot_background)
        for axis_name in ("left", "bottom"):
            axis = self._measurement_plot.getAxis(axis_name)
            axis.setPen(self._colors.axis)
            axis.setTextPen(self._colors.axis)
        self._measurement_cursor.set_colors(
            text=self._colors.text,
            background=self._colors.background,
            line=self._colors.dimension,
        )
        self._uncertainty_warnings.setStyleSheet(f"color: {self._colors.reactance.name()};")
