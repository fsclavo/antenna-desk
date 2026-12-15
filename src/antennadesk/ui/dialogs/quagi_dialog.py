# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guided Quagi generator."""

from __future__ import annotations

from PySide6.QtWidgets import QLabel, QMessageBox, QWidget

from ...domain.antennas.quagi import QuagiParameters, QuagiPreset
from ..i18n import Translator
from ..units import UnitSystem
from ..widgets.form_dialog import FormDialogFrame
from ..widgets.quagi_form import QuagiForm


class QuagiDialog(FormDialogFrame):
    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parent: QWidget | None = None,
        *,
        frequency_hz: float | None = None,
        preset: QuagiPreset = QuagiPreset.WB4WEN_7_2M,
        parameters: QuagiParameters | None = None,
    ) -> None:
        form = QuagiForm(
            translator,
            unit_system,
            parameters,
            None,
            preset=preset,
            frequency_hz=frequency_hz,
        )
        hint = QLabel(translator.t("quagi.hint"))
        hint.setWordWrap(True)
        evidence = QLabel(translator.t("quagi.evidence"))
        evidence.setWordWrap(True)
        super().__init__(
            title=translator.t("quagi.title"),
            form=form,
            notes=(hint, evidence),
            initial_size=(760, 880),
            parent=parent,
        )
        self._translator = translator
        self._quagi_form = form
        self._parameters: QuagiParameters | None = None
        self._hint = hint
        self._evidence = evidence

    def parameters(self) -> QuagiParameters:
        return self._quagi_form.parameters()

    def _accept(self) -> None:
        try:
            self._parameters = self.parameters()
        except (ValueError, TypeError) as exc:
            QMessageBox.critical(
                self,
                self._translator.t("quagi.title"),
                self._validation_text(exc),
            )
            return
        self.accept()

    def result_parameters(self) -> QuagiParameters:
        if self._parameters is None:
            raise ValueError("the dialog has not produced parameters")
        return self._parameters
