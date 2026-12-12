# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Sources tab: per-frequency excitation table for multi-source results."""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...domain.simulation.result import FrequencyResult
from ..help import apply_help
from ..i18n import Translator


class SourcesTab(QWidget):
    """Own the hidden source table and its explanatory note."""

    HEADER_KEYS = (
        "table.frequency",
        "table.source",
        "table.wire",
        "table.amplitude",
        "table.phase",
        "table.resistance",
        "table.reactance",
        "table.power",
    )

    def __init__(self, translator: Translator, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._translator = translator
        self._table = QTableWidget(0, len(self.HEADER_KEYS), self)
        self._table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self._table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self._table.setAlternatingRowColors(True)
        self._table.verticalHeader().setVisible(False)
        self._table.horizontalHeader().setStretchLastSection(True)
        self._note = QLabel(self)
        self._note.setWordWrap(True)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self._note)
        layout.addWidget(self._table)
        self.retranslate()

    def set_frequencies(self, frequencies: tuple[FrequencyResult, ...]) -> bool:
        """Populate the table and return whether it has any source rows."""

        rows = [
            (frequency, source_index, source)
            for frequency in frequencies
            for source_index, source in enumerate(frequency.source_results, start=1)
        ]
        self._table.setRowCount(len(rows))
        for row, (frequency, source_index, source) in enumerate(rows):
            values = [
                f"{frequency.frequency_hz / 1e6:.6f}",
                f"S{source_index}",
                source.wire_id,
                f"{source.amplitude:.3f}",
                f"{source.phase_deg:.1f}°",
                f"{source.impedance_ohm.real:.3f}",
                f"{source.impedance_ohm.imag:+.3f}",
                f"{source.power_w:+.6f}",
            ]
            for column, value in enumerate(values):
                item = QTableWidgetItem(value)
                item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self._table.setItem(row, column, item)
        self.apply_scaled_font()
        return bool(rows)

    def clear(self) -> None:
        self._table.setRowCount(0)

    def retranslate(self) -> None:
        self._note.setText(self._translator.t("sources.note"))
        self._table.setHorizontalHeaderLabels([self._translator.t(key) for key in self.HEADER_KEYS])
        self.apply_accessibility()

    def apply_accessibility(self) -> None:
        apply_help(self._table, self._translator, "table.sources")
        text = self._translator.t("help.table.sources")
        self._table.horizontalHeader().setToolTip(text)
        self._table.horizontalHeader().setAccessibleDescription(text)

    def apply_scaled_font(self) -> None:
        self._table.resizeColumnsToContents()
