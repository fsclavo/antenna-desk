# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Currents tab: frequency selector, segment-magnitude plot, and cursor."""

from __future__ import annotations

import pyqtgraph as pg
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)

from ...domain.simulation.result import CurrentSample, FrequencyResult, SimulationResult
from ..help import apply_help
from ..i18n import Translator
from ..theme import theme_colors
from ..units import current_ma_from_a, format_current_ma
from .chart_cursor import ChartCursor, CursorSeries


class CurrentsTab(QWidget):
    """Own the currents frequency selector, plot, and cursor readout."""

    def __init__(self, translator: Translator, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._translator = translator
        self._colors = theme_colors(self.palette())
        self._result: SimulationResult | None = None
        self._currents_frequency = QComboBox(self)
        self._currents_frequency_label = QLabel(self)
        self._currents_plot = self._make_plot()
        self._currents_plot.getAxis("left").enableAutoSIPrefix(False)
        controls = QHBoxLayout()
        controls.addWidget(self._currents_frequency_label)
        controls.addWidget(self._currents_frequency)
        controls.addStretch(1)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addLayout(controls)
        layout.addWidget(self._currents_plot)
        self._currents_cursor = ChartCursor(self._currents_plot)
        self._currents_frequency.currentIndexChanged.connect(self.refresh)
        self.retranslate()

    @staticmethod
    def _make_plot() -> pg.PlotWidget:
        plot = pg.PlotWidget()
        plot.showGrid(x=True, y=True, alpha=0.3)
        return plot

    def set_result(self, result: SimulationResult | None) -> None:
        self._result = result
        self._currents_frequency.blockSignals(True)
        self._currents_frequency.clear()
        if result is not None:
            for frequency in result.frequencies:
                self._currents_frequency.addItem(f"{frequency.frequency_hz / 1e6:g} MHz")
        self._currents_frequency.blockSignals(False)
        if self._currents_frequency.count() > 0:
            self._currents_frequency.setCurrentIndex(0)

    def refresh(self) -> None:
        """Refresh the plot and cursor for the selected frequency."""

        self._currents_plot.clear()
        self._currents_cursor.clear()
        if self._result is None or not self._result.frequencies:
            self._currents_plot.setTitle(
                self._translator.t("results.none"), color=self._colors.text
            )
            return
        index = self._currents_frequency.currentIndex()
        if index < 0 or index >= len(self._result.frequencies):
            return
        frequency = self._result.frequencies[index]
        currents = frequency.currents
        if not currents:
            self._currents_plot.setTitle(
                self._translator.t("currents.none"), color=self._colors.text
            )
            return

        segments = [current.segment for current in currents]
        magnitudes_ma = [current_ma_from_a(current.magnitude_a) for current in currents]
        self._currents_plot.setTitle(self._translator.t("plot.currents"), color=self._colors.text)
        self._currents_plot.setLabel(
            "bottom", self._translator.t("currents.segment"), color=self._colors.text
        )
        self._currents_plot.setLabel(
            "left", self._translator.t("currents.magnitude"), color=self._colors.text
        )
        self._currents_plot.plot(
            segments,
            magnitudes_ma,
            pen=pg.mkPen(self._colors.resistance, width=2),
            symbol="o",
            symbolSize=4,
        )
        self._currents_plot.addItem(
            pg.InfiniteLine(
                pos=frequency.feed_segment,
                angle=90,
                pen=pg.mkPen(self._colors.feed, style=Qt.PenStyle.DashLine),
                label=self._translator.t("geometry.feed"),
                labelOpts={"position": 0.95, "color": self._colors.feed},
            )
        )
        self._currents_cursor.set_series(
            (
                CursorSeries(
                    self._translator.t("currents.magnitude"),
                    tuple(float(value) for value in segments),
                    tuple(magnitudes_ma),
                    self._colors.resistance,
                ),
            ),
            readout_builder=lambda cursor_x, _values: self._currents_readout(
                cursor_x, frequency, currents
            ),
        )

    def _currents_readout(
        self,
        segment_x: float,
        frequency: FrequencyResult,
        currents: tuple[CurrentSample, ...],
    ) -> str:
        current = min(
            currents,
            key=lambda item: abs(item.segment - segment_x),
        )
        return self._translator.t(
            "cursor.current_readout",
            frequency=f"{frequency.frequency_hz / 1e6:.6f} MHz",
            segment=current.segment,
            current=format_current_ma(current.magnitude_a),
        )

    def retranslate(self) -> None:
        """Refresh the frequency label and accessibility help."""

        self._currents_frequency_label.setText(self._translator.t("currents.frequency"))
        apply_help(self._currents_plot, self._translator, "chart.currents")
        apply_help(self._currents_frequency_label, self._translator, "currents.frequency")
        apply_help(self._currents_frequency, self._translator, "currents.frequency")

    def apply_theme(self) -> None:
        self._colors = theme_colors(self.palette())
        self._currents_plot.setBackground(self._colors.plot_background)
        for axis_name in ("left", "bottom"):
            axis = self._currents_plot.getAxis(axis_name)
            axis.setPen(self._colors.axis)
            axis.setTextPen(self._colors.axis)
        self._currents_cursor.set_colors(
            text=self._colors.text,
            background=self._colors.background,
            line=self._colors.dimension,
        )
