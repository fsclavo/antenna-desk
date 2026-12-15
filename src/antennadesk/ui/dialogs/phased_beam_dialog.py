# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guided phased two-element beam generator (ZL Special / HB9CV)."""

from __future__ import annotations

from PySide6.QtWidgets import QLabel, QMessageBox, QWidget

from ...domain.antennas.phased_beam import (
    PhasedBeamParameters,
    PhasedBeamPreset,
)
from ..i18n import Translator
from ..units import UnitSystem
from ..widgets.form_dialog import FormDialogFrame
from ..widgets.phased_beam_form import PhasedBeamForm


class PhasedBeamDialog(FormDialogFrame):
    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parent: QWidget | None = None,
        *,
        frequency_hz: float | None = None,
        preset: PhasedBeamPreset = PhasedBeamPreset.ZL_SPECIAL_10M,
        parameters: PhasedBeamParameters | None = None,
    ) -> None:
        form = PhasedBeamForm(
            translator,
            unit_system,
            parameters,
            None,
            preset=preset,
            frequency_hz=frequency_hz,
        )
        hint = QLabel(translator.t("phased_beam.hint"))
        hint.setWordWrap(True)
        evidence = QLabel(translator.t("phased_beam.evidence"))
        evidence.setWordWrap(True)
        super().__init__(
            title=translator.t("phased_beam.title"),
            form=form,
            notes=(hint, evidence),
            initial_size=(760, 960),
            parent=parent,
        )
        self._translator = translator
        self._phased_beam_form = form
        self._parameters: PhasedBeamParameters | None = None
        self._hint = hint
        self._evidence = evidence

    def parameters(self) -> PhasedBeamParameters:
        return self._phased_beam_form.parameters()

    def _accept(self) -> None:
        try:
            self._parameters = self.parameters()
        except (ValueError, TypeError) as exc:
            QMessageBox.critical(
                self,
                self._translator.t("phased_beam.title"),
                self._validation_text(exc),
            )
            return
        self.accept()

    def result_parameters(self) -> PhasedBeamParameters:
        if self._parameters is None:
            raise ValueError("the dialog has not produced parameters")
        return self._parameters
