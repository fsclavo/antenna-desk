# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Bands tab: per-band summary table and the band selector bar."""

from __future__ import annotations

from collections.abc import Sequence

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...domain.simulation.band_result import BandAnalysisResult, BandResult
from ...domain.simulation.band_summary import summarize_band
from ..help import apply_help
from ..i18n import Translator


class BandBar(QWidget):
    """Own the band label and selector shown above the results tabs."""

    def __init__(self, translator: Translator, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._translator = translator
        self._bands: tuple[BandResult, ...] = ()
        self._band_label = QLabel(self)
        self._band_selector = QComboBox(self)
        self._band_selector.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToContents)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 4)
        layout.setSpacing(6)
        layout.addWidget(self._band_label)
        layout.addWidget(self._band_selector)
        layout.addStretch(1)
        self.setVisible(False)
        self.retranslate()

    def set_bands(self, bands: Sequence[BandResult]) -> None:
        """Populate the selector with the analysis bands."""

        self._bands = tuple(bands)
        self._band_selector.blockSignals(True)
        self._band_selector.clear()
        for band_result in self._bands:
            self._band_selector.addItem(band_result.band.name)
        if self._bands:
            self._band_selector.setCurrentIndex(0)
        self._band_selector.blockSignals(False)

    def clear(self) -> None:
        """Clear the selector and its band references."""

        self._bands = ()
        self._band_selector.blockSignals(True)
        self._band_selector.clear()
        self._band_selector.blockSignals(False)

    def set_current_band(self, band_result: BandResult) -> None:
        """Select the matching band without emitting a change signal."""

        index = next(
            (
                candidate_index
                for candidate_index, candidate in enumerate(self._bands)
                if candidate is band_result
            ),
            -1,
        )
        if index < 0 or index >= self._band_selector.count():
            return
        self._band_selector.blockSignals(True)
        self._band_selector.setCurrentIndex(index)
        self._band_selector.blockSignals(False)

    def retranslate(self) -> None:
        self._band_label.setText(self._translator.t("band.table.band"))
        apply_help(self._band_selector, self._translator, "band.selector")


class BandsTab(QWidget):
    """Own the per-band summary table and its selection behavior."""

    band_selected = Signal(object)
    band_activated = Signal(object)

    def __init__(self, translator: Translator, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._translator = translator
        self._analysis: BandAnalysisResult | None = None
        self._bands_table = QTableWidget(0, 8, self)
        self._configure_table(self._bands_table)
        self._bands_table.itemSelectionChanged.connect(self._on_selection_changed)
        self._bands_table.itemDoubleClicked.connect(self.on_band_double_clicked)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self._bands_table)
        self.retranslate()

    @staticmethod
    def _configure_table(table: QTableWidget) -> None:
        table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        table.setAlternatingRowColors(True)
        table.verticalHeader().setVisible(False)
        table.horizontalHeader().setStretchLastSection(True)

    def set_analysis(self, analysis: BandAnalysisResult | None) -> None:
        """Render the analysis rows and select the first band."""

        self._analysis = analysis
        self._bands_table.blockSignals(True)
        self._render_bands()
        if self._bands_table.rowCount():
            self._bands_table.selectRow(0)
        self._bands_table.blockSignals(False)

    def clear(self) -> None:
        """Clear the table without emitting a selection change."""

        self._analysis = None
        self._bands_table.blockSignals(True)
        self._bands_table.setRowCount(0)
        self._bands_table.blockSignals(False)

    def select_row(self, row: int) -> None:
        """Select a row and let the selection change propagate."""

        self._bands_table.selectRow(row)

    def select_band(self, band_result: BandResult) -> bool:
        """Select the row for a band and report whether it was found."""

        if self._analysis is None:
            return False
        row = next(
            (
                index
                for index, candidate in enumerate(self._analysis.bands)
                if candidate is band_result
            ),
            -1,
        )
        if row < 0:
            return False
        self._bands_table.blockSignals(True)
        self._bands_table.selectRow(row)
        self._bands_table.blockSignals(False)
        return True

    def current_row(self) -> int:
        return self._bands_table.currentRow()

    def current_band(self) -> BandResult | None:
        item = self._bands_table.item(self._bands_table.currentRow(), 0)
        if item is None:
            return None
        band_result = item.data(Qt.ItemDataRole.UserRole)
        return band_result if isinstance(band_result, BandResult) else None

    def on_band_double_clicked(self, item: QTableWidgetItem) -> None:
        """Select the double-clicked row and request the impedance view."""

        if item.row() < 0:
            return
        self._bands_table.selectRow(item.row())
        band_result = self.current_band()
        if band_result is not None:
            self.band_activated.emit(band_result)

    def retranslate(self) -> None:
        """Refresh the table headers, rows, and accessibility help."""

        self._bands_table.setHorizontalHeaderLabels(
            [
                self._translator.t("band.table.band"),
                self._translator.t("band.table.range"),
                self._translator.t("band.table.best_swr"),
                self._translator.t("band.table.at_frequency"),
                self._translator.t("band.table.gain"),
                self._translator.t("band.table.takeoff"),
                self._translator.t("band.table.efficiency"),
                self._translator.t("band.table.status"),
            ]
        )
        if self._analysis is not None:
            self._render_bands()
        apply_help(self._bands_table, self._translator, "table.bands")
        header_text = self._translator.t("help.table.bands")
        self._bands_table.horizontalHeader().setToolTip(header_text)
        self._bands_table.horizontalHeader().setAccessibleDescription(header_text)

    def _render_bands(self) -> None:
        self._bands_table.setRowCount(0)
        analysis = self._analysis
        if analysis is None:
            return
        for band_result in analysis.bands:
            summary = summarize_band(band_result.band, band_result.result)
            row = self._bands_table.rowCount()
            self._bands_table.insertRow(row)
            band_item = QTableWidgetItem(band_result.band.name)
            band_item.setData(Qt.ItemDataRole.UserRole, band_result)
            self._bands_table.setItem(row, 0, band_item)
            values = (
                f"{band_result.band.start_hz / 1e6:.3f} - {band_result.band.stop_hz / 1e6:.3f}",
                "—" if summary.best_swr is None else f"{summary.best_swr:.3f}",
                "—" if summary.best_swr_hz is None else f"{summary.best_swr_hz / 1e6:.6f} MHz",
                "—" if summary.max_gain_db is None else f"{summary.max_gain_db:.2f} dBi",
                "—" if summary.takeoff_deg is None else f"{summary.takeoff_deg:.1f}°",
                "—"
                if summary.efficiency_percent is None
                else f"{summary.efficiency_percent:.1f} %",
                self._translator.t(f"status.{summary.status.value}"),
            )
            for column, value in enumerate(values, start=1):
                self._bands_table.setItem(row, column, QTableWidgetItem(value))

    def _on_selection_changed(self) -> None:
        band_result = self.current_band()
        if band_result is not None:
            self.band_selected.emit(band_result)
