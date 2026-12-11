# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Diagnostics tab: decision metrics, confidence, summary, and diagnostics."""

from __future__ import annotations

import math

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QGroupBox,
    QHeaderView,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...domain.common.validation import Diagnostic, Severity
from ...domain.projects.project import DesignVariant
from ...domain.simulation.metrics import decision_metrics
from ...domain.simulation.result import FrequencyResult, SimulationResult, SimulationStatus
from ...reporting.design_summary import design_evidence_rows
from ...reporting.result_summary import representative_gain_frequency
from ..help import apply_help, help_text
from ..i18n import Translator

CONFIDENCE_TOPICS: tuple[str, ...] = (
    "impedance",
    "swr",
    "efficiency",
    "gain",
    "takeoff",
    "bandwidth",
    "ground",
    "feed_loss",
)


class DiagnosticsTab(QWidget):
    """Own the decision metrics, confidence card, summary, and diagnostics table."""

    def __init__(self, translator: Translator, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._translator = translator
        self._result: SimulationResult | None = None
        self._design: DesignVariant | None = None
        self._selected_frequency: FrequencyResult | None = None
        self._decision_group = QGroupBox(self)
        self._decision_table = QTableWidget(0, 2, self._decision_group)
        self._configure_table(self._decision_table)
        self._decision_table.horizontalHeader().setVisible(False)
        decision_layout = QVBoxLayout(self._decision_group)
        decision_layout.addWidget(self._decision_table)
        self._decision_group.setLayout(decision_layout)
        apply_help(self._decision_group, self._translator, "results.decision_metrics")
        apply_help(self._decision_table, self._translator, "results.decision_metrics")

        self._confidence_group = QGroupBox(self)
        self._confidence_evidence = QLabel(self._confidence_group)
        self._confidence_evidence.setWordWrap(True)
        self._confidence_evidence.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )
        self._confidence_topic_label = QLabel(self._confidence_group)
        self._confidence_topic = QComboBox(self._confidence_group)
        for topic in CONFIDENCE_TOPICS:
            self._confidence_topic.addItem("", topic)
        self._confidence_topic.currentIndexChanged.connect(self._render_confidence_explanation)
        self._confidence_explanation = QLabel(self._confidence_group)
        self._confidence_explanation.setWordWrap(True)
        self._confidence_explanation.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )
        self._confidence_disclaimer = QLabel(self._confidence_group)
        self._confidence_disclaimer.setWordWrap(True)
        self._confidence_disclaimer.setStyleSheet("font-style: italic;")
        confidence_layout = QVBoxLayout(self._confidence_group)
        confidence_layout.addWidget(self._confidence_evidence)
        confidence_layout.addWidget(self._confidence_topic_label)
        confidence_layout.addWidget(self._confidence_topic)
        confidence_layout.addWidget(self._confidence_explanation)
        confidence_layout.addWidget(self._confidence_disclaimer)
        apply_help(self._confidence_group, self._translator, "confidence.title")
        apply_help(self._confidence_topic, self._translator, "confidence.topic")
        apply_help(
            self._confidence_explanation,
            self._translator,
            "confidence.topic",
        )

        self._summary = QLabel(self)
        self._summary.setWordWrap(True)
        self._summary.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self._gain_summary = QLabel(self)
        self._gain_summary.setWordWrap(True)
        self._gain_summary.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self._gain_summary.setVisible(False)
        self._diagnostics = QTableWidget(0, 3, self)
        self._configure_table(self._diagnostics)
        self._diagnostics_empty = QLabel(self)
        diagnostics_layout = QVBoxLayout(self)
        diagnostics_layout.setContentsMargins(0, 0, 0, 0)
        diagnostics_layout.addWidget(self._decision_group)
        diagnostics_layout.addWidget(self._confidence_group)
        diagnostics_layout.addWidget(self._summary)
        diagnostics_layout.addWidget(self._gain_summary)
        diagnostics_layout.addWidget(self._diagnostics)
        diagnostics_layout.addWidget(self._diagnostics_empty)
        self.retranslate()

    def _render_diagnostics(self) -> None:
        self._render_decision_metrics()
        self._render_confidence()
        self._diagnostics.setRowCount(0)
        if self._result is None:
            self._summary.setText(self._translator.t("results.none"))
            self._gain_summary.setText("")
            self._gain_summary.setVisible(False)
            self._diagnostics_empty.setText("")
            self._diagnostics_empty.setVisible(False)
            return

        status = self._status_text(self._result.status)
        self._summary.setText(
            self._translator.t(
                "results.summary",
                status=status,
                solver=self._result.solver.display_name,
                frequencies=len(self._result.frequencies),
                duration=self._result.duration_s,
                fingerprint=self._result.model_fingerprint[:12],
            )
        )
        gain_summary = self._gain_summary_text()
        self._gain_summary.setText(gain_summary)
        self._gain_summary.setVisible(bool(gain_summary))
        diagnostics = self._result.diagnostics
        self._diagnostics.setRowCount(len(diagnostics))
        for row, diagnostic in enumerate(diagnostics):
            self._diagnostics.setItem(
                row,
                0,
                QTableWidgetItem(self._severity_text(diagnostic.severity)),
            )
            self._diagnostics.setItem(row, 1, QTableWidgetItem(diagnostic.code))
            message = QTableWidgetItem(self._diagnostic_message(diagnostic))
            message.setToolTip(diagnostic.message)
            self._diagnostics.setItem(row, 2, message)
        self._diagnostics.resizeColumnsToContents()
        self._diagnostics.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        self._diagnostics_empty.setText(self._translator.t("diagnostic.none"))
        self._diagnostics_empty.setVisible(not diagnostics)

    def _render_decision_metrics(self) -> None:
        self._decision_table.setRowCount(0)
        if self._result is None or not self._result.frequencies:
            self._decision_group.setVisible(False)
            return
        frequency = self._selected_frequency
        if frequency is None:
            target = (
                self._design.parameters.frequency_hz
                if self._design is not None
                else self._result.frequencies[0].frequency_hz
            )
            frequency = min(
                self._result.frequencies,
                key=lambda item: abs(item.frequency_hz - target),
            )
        metrics = decision_metrics(frequency, self._result.frequencies)
        t = self._translator.t
        bandwidth = metrics.swr_bandwidth_2_1
        if bandwidth.bandwidth_hz is not None:
            bandwidth_text = f"{bandwidth.bandwidth_hz / 1e6:.3f} MHz"
        elif bandwidth.lower_hz is not None and bandwidth.upper_hz is not None:
            bandwidth_text = t("results.metric.unbracketed")
        else:
            bandwidth_text = t("results.metric.unavailable")
        rows = (
            ("results.metric.bandwidth", bandwidth_text),
            (
                "results.metric.hpbw_azimuth",
                self._beamwidth_text(
                    metrics.hpbw_azimuth.width_deg,
                    metrics.hpbw_azimuth.bracketed,
                ),
            ),
            (
                "results.metric.hpbw_elevation",
                self._beamwidth_text(
                    metrics.hpbw_elevation.width_deg,
                    metrics.hpbw_elevation.bracketed,
                ),
            ),
            (
                "results.metric.front_to_back",
                self._metric_value_text(metrics.front_to_back_db, "dB"),
            ),
            ("results.metric.sidelobe", self._metric_value_text(metrics.sidelobe_level_db, "dB")),
            ("results.metric.takeoff", self._metric_value_text(metrics.takeoff_deg, "°")),
            (
                "results.metric.efficiency",
                self._metric_value_text(metrics.efficiency_percent, "%"),
            ),
            ("results.metric.directivity", self._metric_value_text(metrics.directivity_db, "dBi")),
            ("results.metric.realized", self._metric_value_text(metrics.realized_gain_db, "dBi")),
            (
                "results.metric.axial_ratio",
                self._metric_value_text(metrics.axial_ratio_db, "dB"),
            ),
            (
                "results.metric.polarization",
                metrics.polarization_sense or t("results.metric.unavailable"),
            ),
            ("results.metric.cp_gain", self._metric_value_text(metrics.cp_gain_db, "dBi")),
            (
                "results.metric.xpd",
                "∞"
                if metrics.cross_polar_discrimination_db == math.inf
                else (
                    t("results.metric.unavailable")
                    if metrics.cross_polar_discrimination_db is None
                    else f"{metrics.cross_polar_discrimination_db:.1f} dB"
                ),
            ),
            (
                "results.metric.resolution",
                self._metric_value_text(metrics.pattern_resolution_deg, "°"),
            ),
        )
        self._decision_table.setRowCount(len(rows))
        for row, (key, value) in enumerate(rows):
            row_help = help_text(self._translator, key) or ""
            label_item = QTableWidgetItem(t(key))
            label_item.setToolTip(row_help)
            self._decision_table.setItem(row, 0, label_item)
            item = QTableWidgetItem(value)
            item.setToolTip(row_help)
            item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            self._decision_table.setItem(row, 1, item)
        self._decision_table.resizeColumnsToContents()
        self._decision_table.horizontalHeader().setSectionResizeMode(
            0,
            QHeaderView.ResizeMode.Stretch,
        )
        self._decision_group.setVisible(True)

    def _beamwidth_text(self, value: float | None, bracketed: bool) -> str:
        if value is not None:
            return f"{value:.1f}°"
        if not bracketed:
            return self._translator.t("results.metric.unbracketed")
        return self._translator.t("results.metric.unavailable")

    def _metric_value_text(self, value: float | None, suffix: str) -> str:
        if value is None:
            return self._translator.t("results.metric.unavailable")
        if math.isinf(value):
            return "∞"
        return f"{value:.2f} {suffix}"

    def _gain_summary_text(self) -> str:
        if self._result is None:
            return ""
        metrics: tuple[float | None, ...] = (
            self._result.max_total_gain_db,
            self._result.max_directivity_db,
            self._result.max_realized_gain_db,
        )
        frequency = representative_gain_frequency(self._result)
        if frequency is not None:
            metrics = (
                *metrics,
                frequency.mismatch_loss_db,
                frequency.feed_line_loss_db,
                frequency.branch_loss_db,
                frequency.network_loss_db,
                frequency.isolation_db,
                frequency.balun_loss_db,
                frequency.transformer_loss_db,
            )
        if all(metric is None for metric in metrics):
            return ""
        t = self._translator.t

        def value(value: float | None, suffix: str) -> str:
            return f"{value:.2f} {suffix}" if value is not None else "—"

        first = t(
            "results.gain_summary",
            gain=value(self._result.max_total_gain_db, "dBi"),
            directivity=value(self._result.max_directivity_db, "dBi"),
            realized=value(self._result.max_realized_gain_db, "dBi"),
        )
        if frequency is None:
            return first
        second = t(
            "results.link_summary",
            frequency=f"{frequency.frequency_hz / 1e6:.3f}",
            mismatch=value(frequency.mismatch_loss_db, "dB"),
            line=value(frequency.feed_line_loss_db, "dB"),
            branch=value(frequency.branch_loss_db, "dB"),
            network=value(frequency.network_loss_db, "dB"),
            isolation=value(frequency.isolation_db, "dB"),
            balun=value(frequency.balun_loss_db, "dB"),
            transformer=value(frequency.transformer_loss_db, "dB"),
        )
        return f"{first} · {second}"

    def _status_text(self, status: SimulationStatus) -> str:
        return self._translator.t(f"status_value.{status.value}")

    def _severity_text(self, severity: Severity) -> str:
        return self._translator.t(f"severity.{severity.value}")

    def _diagnostic_message(self, diagnostic: Diagnostic) -> str:
        key = f"diagnostic.{diagnostic.code}"
        translated = self._translator.t(key)
        return diagnostic.message if translated == key else translated

    def _render_confidence(self) -> None:
        t = self._translator.t
        if self._design is None:
            self._confidence_evidence.setText(t("confidence.no_design"))
            self._confidence_topic.setEnabled(False)
        else:
            rows = design_evidence_rows(
                self._design,
                labeler=self._translator.report,
            )
            lines = [
                f"{self._translator.report(label)}: {self._translator.report(value)}"
                for label, value in rows
            ]
            lines.append(t("confidence.modeled"))
            lines.append(t("confidence.uncertainties"))
            self._confidence_evidence.setText("\n".join(lines))
            self._confidence_topic.setEnabled(True)
        self._confidence_disclaimer.setText(t("confidence.disclaimer"))
        self._render_confidence_explanation()

    def _render_confidence_explanation(self, *_args: object) -> None:
        if self._design is None:
            self._confidence_explanation.clear()
            return
        topic = self._confidence_topic.currentData()
        if isinstance(topic, str):
            self._confidence_explanation.setText(self._translator.t(f"confidence.explain.{topic}"))

    @staticmethod
    def _configure_table(table: QTableWidget) -> None:
        table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        table.setAlternatingRowColors(True)
        table.verticalHeader().setVisible(False)
        table.horizontalHeader().setStretchLastSection(True)

    def set_context(
        self,
        result: SimulationResult | None,
        design: DesignVariant | None,
        selected_frequency: FrequencyResult | None,
    ) -> None:
        self._result = result
        self._design = design
        self._selected_frequency = selected_frequency

    def set_design(self, design: DesignVariant | None) -> None:
        self._design = design

    def render_confidence(self) -> None:
        """Refresh the confidence card for the current design."""

        self._render_confidence()

    def refresh(self) -> None:
        """Refresh decision metrics, confidence, summary, and diagnostics."""

        self._render_diagnostics()

    def retranslate(self) -> None:
        """Refresh the diagnostics/confidence labels and help."""

        self._confidence_group.setTitle(self._translator.t("confidence.title"))
        self._confidence_topic_label.setText(self._translator.t("confidence.topic_label"))
        for index, topic in enumerate(CONFIDENCE_TOPICS):
            self._confidence_topic.setItemText(
                index,
                self._translator.t(f"confidence.topic.{topic}"),
            )
        self._decision_group.setTitle(self._translator.t("results.decision_metrics"))
        self._diagnostics.setHorizontalHeaderLabels(
            [
                self._translator.t("diagnostic.severity"),
                self._translator.t("diagnostic.code"),
                self._translator.t("diagnostic.message"),
            ]
        )
        self.apply_accessibility()

    def apply_accessibility(self) -> None:
        apply_help(self._decision_group, self._translator, "results.decision_metrics")
        apply_help(self._decision_table, self._translator, "results.decision_metrics")
        apply_help(self._confidence_group, self._translator, "confidence.title")
        apply_help(self._confidence_topic, self._translator, "confidence.topic")
        apply_help(self._confidence_explanation, self._translator, "confidence.topic")
        apply_help(self._diagnostics, self._translator, "table.diagnostics")
        header_text = self._translator.t("help.table.diagnostics")
        self._diagnostics.horizontalHeader().setToolTip(header_text)
        self._diagnostics.horizontalHeader().setAccessibleDescription(header_text)
