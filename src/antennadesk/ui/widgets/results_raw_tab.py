# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Raw solver input/output tab for the results view."""

from __future__ import annotations

from PySide6.QtGui import QFontDatabase
from PySide6.QtWidgets import QPlainTextEdit, QTabWidget, QVBoxLayout, QWidget

from ..fonts import scaled_font_copy
from ..i18n import Translator


class RawTab(QWidget):
    """Own the raw NEC input/output views and their labels."""

    def __init__(self, translator: Translator, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._translator = translator
        self.tabs = QTabWidget(self)
        self.input_view = self._make_text_view()
        self.output_view = self._make_text_view()
        self.tabs.addTab(self.input_view, "")
        self.tabs.addTab(self.output_view, "")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.tabs)
        self.retranslate()

    def _make_text_view(self) -> QPlainTextEdit:
        view = QPlainTextEdit()
        view.setReadOnly(True)
        view.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
        view.setFont(scaled_font_copy(QFontDatabase.systemFont(QFontDatabase.SystemFont.FixedFont)))
        return view

    def set_raw(self, raw_input: str, raw_output: str) -> None:
        """Replace both raw views with the current run text."""

        self.input_view.setPlainText(raw_input)
        self.output_view.setPlainText(raw_output)

    def clear(self) -> None:
        """Clear both raw views when no run is selected."""

        self.input_view.clear()
        self.output_view.clear()

    def apply_scaled_font(self) -> None:
        """Reapply the scaled fixed-width font to both views."""

        font = scaled_font_copy(QFontDatabase.systemFont(QFontDatabase.SystemFont.FixedFont))
        self.input_view.setFont(font)
        self.output_view.setFont(font)

    def retranslate(self) -> None:
        """Refresh the inner tab labels, tooltips, and accessible description."""

        self.tabs.setTabText(0, self._translator.t("raw.input"))
        self.tabs.setTabText(1, self._translator.t("raw.output"))
        self.tabs.setTabToolTip(0, self._translator.t("help.tab.raw"))
        self.tabs.setTabToolTip(1, self._translator.t("help.tab.raw"))
        self.tabs.setAccessibleDescription(self._translator.t("help.tab.raw"))
