# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Impedance tab: frequency table, impedance/SWR charts, and resonances."""

from __future__ import annotations

import math
from collections.abc import Sequence

import pyqtgraph as pg
from PySide6.QtCore import QPoint, Qt, Signal
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QLabel,
    QMenu,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...domain.design.matching_design import (
    MatchingNetworkDesign,
    matching_network_design_from_frequency,
)
from ...domain.simulation.bands import AMATEUR_BANDS
from ...domain.simulation.resonance import ResonancePoint, find_resonances
from ...domain.simulation.result import FrequencyResult, SimulationResult
from ..fonts import apply_plot_fonts
from ..help import apply_help
from ..i18n import Translator
from ..theme import ThemeColors, theme_colors
from .chart_cursor import ChartCursor, CursorSeries

DEFAULT_MARKER_LIMIT = 20


def marker_indices(
    count: int,
    *,
    limit: int = DEFAULT_MARKER_LIMIT,
) -> tuple[int, ...]:
    """Return bounded symbol indices spanning the full computed series.

    The line, table, cursor, and exports keep every point. Only the visible
    symbol layer is decimated; endpoints are always represented.
    """

    if count <= 0 or limit <= 0:
        return ()
    if count <= limit:
        return tuple(range(count))
    if limit == 1:
        return (count // 2,)
    return tuple(sorted({round(index * (count - 1) / (limit - 1)) for index in range(limit)}))


class ImpedanceTab(QWidget):
    """Own the impedance table, impedance/SWR charts, and resonance readout."""

    matching_network_requested = Signal(object)

    def __init__(self, translator: Translator, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._translator = translator
        self._colors = theme_colors(self.palette())
        self._result: SimulationResult | None = None
        self._band_name: str | None = None
        self._table = QTableWidget(0, 5, self)
        self._configure_table(self._table)
        self._table.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self._table.customContextMenuRequested.connect(self._show_context_menu)
        self._impedance_plot = self._make_plot()
        self._impedance_plot.addLegend()
        self._swr_plot = self._make_plot()
        self._impedance_markers: tuple[pg.ScatterPlotItem, ...] = ()
        self._swr_markers: tuple[pg.ScatterPlotItem, ...] = ()
        self._resonance_label = QLabel(self)
        self._resonance_label.setWordWrap(True)

        self._impedance_charts_splitter = QSplitter(Qt.Orientation.Horizontal, self)
        self._impedance_charts_splitter.addWidget(self._impedance_plot)
        self._impedance_charts_splitter.addWidget(self._swr_plot)
        self._impedance_charts_splitter.setStretchFactor(0, 1)
        self._impedance_charts_splitter.setStretchFactor(1, 1)

        splitter = QSplitter(Qt.Orientation.Vertical, self)
        splitter.addWidget(self._table)
        splitter.addWidget(self._impedance_charts_splitter)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 3)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self._resonance_label)
        layout.addWidget(splitter)

        self._impedance_cursor = ChartCursor(self._impedance_plot)
        self._swr_cursor = ChartCursor(self._swr_plot)
        self.retranslate()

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

    def set_result(self, result: SimulationResult | None, band_name: str | None) -> None:
        self._result = result
        self._band_name = band_name

    def set_band_name(self, band_name: str | None) -> None:
        self._band_name = band_name

    def _chart_title(self, key: str) -> str:
        title = self._translator.t(key)
        if self._band_name is None:
            return title
        return f"{title} — {self._band_name}"

    def _plots(self) -> tuple[pg.PlotWidget, ...]:
        return (self._impedance_plot, self._swr_plot)

    def apply_theme(self, colors: ThemeColors | None = None) -> None:
        """Apply the current palette to the impedance and SWR charts."""

        self._colors = colors if colors is not None else theme_colors(self.palette())
        for plot in self._plots():
            plot.setBackground(self._colors.plot_background)
            for axis_name in ("left", "bottom"):
                axis = plot.getAxis(axis_name)
                axis.setPen(self._colors.axis)
                axis.setTextPen(self._colors.axis)
            legend = plot.plotItem.legend
            if legend is not None:
                legend.setLabelTextColor(self._colors.text)
        apply_plot_fonts(self._plots())
        for cursor in (self._impedance_cursor, self._swr_cursor):
            cursor.set_colors(
                text=self._colors.text,
                background=self._colors.background,
                line=self._colors.dimension,
            )

    def apply_fonts(self) -> None:
        apply_plot_fonts(self._plots())

    def retranslate(self) -> None:
        """Refresh table headers and chart accessibility help."""

        self._table.setHorizontalHeaderLabels(
            [
                self._translator.t("table.frequency"),
                self._translator.t("table.resistance"),
                self._translator.t("table.reactance"),
                self._translator.t("table.impedance"),
                self._translator.t("table.swr"),
            ]
        )
        apply_help(self._table, self._translator, "table.impedance")
        header_text = self._translator.t("help.table.impedance")
        self._table.horizontalHeader().setToolTip(header_text)
        self._table.horizontalHeader().setAccessibleDescription(header_text)
        apply_help(self._impedance_plot, self._translator, "chart.impedance")
        apply_help(self._swr_plot, self._translator, "chart.swr")

    def matching_point_for_row(self, row: int) -> MatchingNetworkDesign | None:
        result = self._result
        if result is None or not 0 <= row < len(result.frequencies):
            return None
        return matching_network_design_from_frequency(
            result.frequencies[row],
            result.spec,
        )

    def create_context_menu(self, row: int) -> QMenu:
        point = self.matching_point_for_row(row)
        menu = QMenu(self)
        action = menu.addAction(self._translator.t("results.create_matching_network"))
        action.setEnabled(point is not None)
        action.setToolTip(self._translator.t("help.results.create_matching_network"))
        if point is not None:
            action.triggered.connect(
                lambda _checked=False, point=point: self.matching_network_requested.emit(point)
            )
        else:
            unavailable = menu.addAction(self._translator.t("results.matching_point_unavailable"))
            unavailable.setEnabled(False)
        return menu

    def _show_context_menu(self, position: QPoint) -> None:
        index = self._table.indexAt(position)
        if not index.isValid():
            return
        menu = self.create_context_menu(index.row())
        menu.exec(self._table.viewport().mapToGlobal(position))

    def _add_marker_layer(
        self,
        plot: pg.PlotWidget,
        x: Sequence[float],
        y: Sequence[float],
        color: QColor,
    ) -> pg.ScatterPlotItem | None:
        indices = marker_indices(len(x))
        if not indices:
            return None
        marker = pg.ScatterPlotItem(
            x=[x[index] for index in indices],
            y=[y[index] for index in indices],
            size=5,
            pen=pg.mkPen(color, width=1),
            brush=pg.mkBrush(color),
        )
        plot.addItem(marker, ignoreBounds=True)
        return marker

    def _add_band_edges(self, x_values: Sequence[float]) -> None:
        if len(x_values) < 2:
            return
        lower, upper = min(x_values), max(x_values)
        seen: set[float] = set()
        for band in AMATEUR_BANDS:
            if band.stop_hz / 1e6 < lower or band.start_hz / 1e6 > upper:
                continue
            for edge_hz in (band.start_hz, band.stop_hz):
                edge = edge_hz / 1e6
                if lower <= edge <= upper and edge not in seen:
                    seen.add(edge)
                    line = pg.InfiniteLine(
                        pos=edge,
                        angle=90,
                        pen=pg.mkPen(
                            self._colors.grid,
                            style=Qt.PenStyle.DotLine,
                        ),
                    )
                    line.setToolTip(self._translator.t("results.band_edge", band=band.name))
                    self._swr_plot.addItem(line)

    def refresh(self) -> None:
        self._table.setRowCount(0)
        self._impedance_plot.clear()
        self._swr_plot.clear()
        self._impedance_markers = ()
        self._swr_markers = ()

        if self._result is None or not self._result.frequencies:
            self._impedance_cursor.clear()
            self._swr_cursor.clear()
            self._table.setRowCount(0)
            self._resonance_label.setText("")
            self._resonance_label.setVisible(False)
            self._impedance_plot.setTitle(
                self._translator.t("results.none"), color=self._colors.text
            )
            self._swr_plot.setTitle(self._translator.t("results.none"), color=self._colors.text)
            return

        frequencies = self._result.frequencies
        self._table.setRowCount(len(frequencies))
        for row, frequency in enumerate(frequencies):
            values = [
                f"{frequency.frequency_hz / 1e6:.6f}",
                f"{frequency.impedance_ohm.real:.3f}",
                f"{frequency.impedance_ohm.imag:+.3f}",
                f"{abs(frequency.impedance_ohm):.3f}",
                "∞" if math.isinf(frequency.swr) else f"{frequency.swr:.3f}",
            ]
            for column, value in enumerate(values):
                item = QTableWidgetItem(value)
                item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self._table.setItem(row, column, item)
        self._table.resizeColumnsToContents()
        x = [frequency.frequency_hz / 1e6 for frequency in frequencies]
        resistance = [frequency.impedance_ohm.real for frequency in frequencies]
        reactance = [frequency.impedance_ohm.imag for frequency in frequencies]
        self._impedance_plot.setTitle(self._chart_title("plot.impedance"), color=self._colors.text)
        self._impedance_plot.setLabel(
            "bottom", self._translator.t("table.frequency"), color=self._colors.text
        )
        self._impedance_plot.setLabel(
            "left", self._translator.t("plot.impedance_axis"), color=self._colors.text
        )
        self._impedance_plot.plot(
            x,
            resistance,
            pen=pg.mkPen(self._colors.resistance, width=2),
            name=self._translator.t("table.resistance"),
        )
        self._impedance_plot.plot(
            x,
            reactance,
            pen=pg.mkPen(self._colors.reactance, width=2),
            name=self._translator.t("table.reactance"),
        )
        self._impedance_markers = tuple(
            marker
            for marker in (
                self._add_marker_layer(
                    self._impedance_plot,
                    x,
                    resistance,
                    self._colors.resistance,
                ),
                self._add_marker_layer(
                    self._impedance_plot,
                    x,
                    reactance,
                    self._colors.reactance,
                ),
            )
            if marker is not None
        )

        swr_x: list[float] = []
        swr_y: list[float] = []
        for frequency in frequencies:
            if math.isfinite(frequency.swr):
                swr_x.append(frequency.frequency_hz / 1e6)
                swr_y.append(frequency.swr)
        self._swr_plot.setTitle(self._chart_title("plot.swr"), color=self._colors.text)
        self._swr_plot.setLabel(
            "bottom", self._translator.t("table.frequency"), color=self._colors.text
        )
        self._swr_plot.setLabel("left", self._translator.t("table.swr"), color=self._colors.text)
        if swr_x:
            self._swr_plot.plot(
                swr_x,
                swr_y,
                pen=pg.mkPen(self._colors.swr, width=2),
            )
            marker = self._add_marker_layer(
                self._swr_plot,
                swr_x,
                swr_y,
                self._colors.swr,
            )
            if marker is not None:
                self._swr_markers = (marker,)
            self._add_band_edges(swr_x)

        if len(frequencies) < 2:
            resonances: tuple[ResonancePoint, ...] = ()
            self._resonance_label.setText("")
            self._resonance_label.setVisible(False)
        else:
            resonances = find_resonances(
                [frequency.frequency_hz for frequency in frequencies],
                [frequency.impedance_ohm for frequency in frequencies],
            )
            self._resonance_label.setVisible(True)
        if resonances:
            self._resonance_label.setText(
                " · ".join(
                    self._translator.t(
                        "resonance.label",
                        frequency=f"{point.frequency_hz / 1e6:.3f}",
                        resistance=f"{point.impedance_ohm.real:.2f}",
                    )
                    for point in resonances
                )
            )
            for point in resonances:
                self._impedance_plot.addItem(
                    pg.InfiniteLine(
                        pos=point.frequency_hz / 1e6,
                        angle=90,
                        pen=pg.mkPen(self._colors.grid, style=Qt.PenStyle.DashLine),
                        label=f"{point.frequency_hz / 1e6:.3f} MHz",
                        labelOpts={"position": 0.96, "color": self._colors.secondary_text},
                    )
                )
                self._swr_plot.addItem(
                    pg.InfiniteLine(
                        pos=point.frequency_hz / 1e6,
                        angle=90,
                        pen=pg.mkPen(self._colors.grid, style=Qt.PenStyle.DashLine),
                    )
                )
        else:
            self._resonance_label.setText(self._translator.t("resonance.none"))

        energy = CursorSeries(
            self._translator.t("table.resistance"),
            tuple(x),
            tuple(resistance),
            self._colors.resistance,
        )
        reactance_series = CursorSeries(
            self._translator.t("table.reactance"),
            tuple(x),
            tuple(reactance),
            self._colors.reactance,
        )
        self._impedance_cursor.set_series(
            (energy, reactance_series),
            readout_builder=lambda cursor_x, _values: self._impedance_readout(
                cursor_x, frequencies
            ),
        )
        self._swr_cursor.set_series(
            (
                CursorSeries(
                    self._translator.t("table.swr"),
                    tuple(swr_x),
                    tuple(swr_y),
                    self._colors.swr,
                ),
            ),
            readout_builder=lambda cursor_x, _values: self._swr_readout(cursor_x, frequencies),
        )

    def _impedance_readout(self, x_mhz: float, frequencies: tuple[FrequencyResult, ...]) -> str:
        frequency = min(
            frequencies,
            key=lambda item: abs(item.frequency_hz / 1e6 - x_mhz),
        )
        swr = "∞" if math.isinf(frequency.swr) else f"{frequency.swr:.3f}"
        return self._translator.t(
            "cursor.impedance_readout",
            frequency=f"{frequency.frequency_hz / 1e6:.6f} MHz",
            resistance=f"{frequency.impedance_ohm.real:.3f} Ω",
            reactance=f"{frequency.impedance_ohm.imag:+.3f} Ω",
            magnitude=f"{abs(frequency.impedance_ohm):.3f} Ω",
            swr=swr,
        )

    def _swr_readout(self, x_mhz: float, frequencies: tuple[FrequencyResult, ...]) -> str:
        frequency = min(
            frequencies,
            key=lambda item: abs(item.frequency_hz / 1e6 - x_mhz),
        )
        swr = "∞" if math.isinf(frequency.swr) else f"{frequency.swr:.3f}"
        return self._translator.t(
            "cursor.swr_readout",
            frequency=f"{frequency.frequency_hz / 1e6:.6f} MHz",
            swr=swr,
        )
