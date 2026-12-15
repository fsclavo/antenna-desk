# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guided K9AY / Flag / Pennant terminated-loop generator."""

from __future__ import annotations

from PySide6.QtWidgets import QLabel, QMessageBox, QWidget

from ...domain.antennas.terminated_loop import (
    TerminatedLoopParameters,
    TerminatedLoopPreset,
)
from ..i18n import Translator
from ..units import UnitSystem
from ..widgets.form_dialog import FormDialogFrame
from ..widgets.terminated_loop_form import TerminatedLoopForm


class TerminatedLoopDialog(FormDialogFrame):
    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parent: QWidget | None = None,
        *,
        frequency_hz: float | None = None,
        preset: TerminatedLoopPreset = TerminatedLoopPreset.K9AY_160M,
        parameters: TerminatedLoopParameters | None = None,
    ) -> None:
        form = TerminatedLoopForm(
            translator,
            unit_system,
            parameters,
            None,
            preset=preset,
            frequency_hz=frequency_hz,
        )
        hint = QLabel(translator.t("terminated_loop.hint"))
        hint.setWordWrap(True)
        evidence = QLabel(translator.t("terminated_loop.evidence"))
        evidence.setWordWrap(True)
        super().__init__(
            title=translator.t("terminated_loop.title"),
            form=form,
            notes=(hint, evidence),
            initial_size=(760, 900),
            parent=parent,
        )
        self._translator = translator
        self._terminated_loop_form = form
        self._parameters: TerminatedLoopParameters | None = None
        self._hint = hint
        self._evidence = evidence

    def parameters(self) -> TerminatedLoopParameters:
        return self._terminated_loop_form.parameters()

    def _accept(self) -> None:
        try:
            self._parameters = self.parameters()
        except (ValueError, TypeError) as exc:
            QMessageBox.critical(
                self,
                self._translator.t("terminated_loop.title"),
                self._validation_text(exc),
            )
            return
        self.accept()

    def result_parameters(self) -> TerminatedLoopParameters:
        if self._parameters is None:
            raise ValueError("the dialog has not produced parameters")
        return self._parameters
