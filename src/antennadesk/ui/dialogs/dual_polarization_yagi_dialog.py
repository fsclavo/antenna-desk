# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guided dual-polarization Yagi generator with an embedded Yagi editor."""

from __future__ import annotations

from PySide6.QtWidgets import QLabel, QMessageBox, QWidget

from ...domain.antennas.dual_polarization_yagi import DualPolarizationYagiParameters
from ..i18n import Translator
from ..units import UnitSystem
from ..widgets.dual_polarization_yagi_form import DualPolarizationYagiForm
from ..widgets.form_dialog import FormDialogFrame


class DualPolarizationYagiDialog(FormDialogFrame):
    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parent: QWidget | None = None,
        *,
        frequency_hz: float | None = None,
        parameters: DualPolarizationYagiParameters | None = None,
    ) -> None:
        form = DualPolarizationYagiForm(translator, unit_system, parameters, None)
        if frequency_hz is not None and parameters is None:
            form.set_frequency_hz(frequency_hz)
            form.load_starting_dimensions()
        hint = QLabel(translator.t("dual_polarization_yagi.hint"))
        hint.setWordWrap(True)
        evidence = QLabel(translator.t("dual_polarization_yagi.evidence"))
        evidence.setWordWrap(True)
        feed_note = QLabel(translator.t("dual_polarization_yagi.feed_note"))
        feed_note.setWordWrap(True)

        super().__init__(
            title=translator.t("dual_polarization_yagi.title"),
            form=form,
            notes=(feed_note, hint, evidence),
            initial_size=(940, 900),
            parent=parent,
        )
        self._translator = translator
        self._dual_form = form
        self._parameters: DualPolarizationYagiParameters | None = None
        self._hint = hint
        self._evidence = evidence
        self._feed_note = feed_note

    def parameters(self) -> DualPolarizationYagiParameters:
        return self._dual_form.parameters()

    def _accept(self) -> None:
        try:
            self._parameters = self.parameters()
        except (ValueError, TypeError) as exc:
            QMessageBox.critical(
                self,
                self._translator.t("dual_polarization_yagi.title"),
                self._validation_text(exc),
            )
            return
        self.accept()

    def result_parameters(self) -> DualPolarizationYagiParameters:
        if self._parameters is None:
            raise ValueError("the dialog has not produced parameters")
        return self._parameters
