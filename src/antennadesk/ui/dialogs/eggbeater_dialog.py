# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guided eggbeater / turnstile generator."""

from __future__ import annotations

from PySide6.QtWidgets import QLabel, QMessageBox, QWidget

from ...domain.antennas.eggbeater import (
    EggbeaterParameters,
    EggbeaterPreset,
)
from ..i18n import Translator
from ..units import UnitSystem
from ..widgets.eggbeater_form import EggbeaterForm
from ..widgets.form_dialog import FormDialogFrame


class EggbeaterDialog(FormDialogFrame):
    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parent: QWidget | None = None,
        *,
        frequency_hz: float | None = None,
        preset: EggbeaterPreset = EggbeaterPreset.EGGBEATER_70CM_M2,
        parameters: EggbeaterParameters | None = None,
    ) -> None:
        form = EggbeaterForm(
            translator,
            unit_system,
            parameters,
            None,
            preset=preset,
            frequency_hz=frequency_hz,
        )
        hint = QLabel(translator.t("eggbeater.hint"))
        hint.setWordWrap(True)
        evidence = QLabel(translator.t("eggbeater.evidence"))
        evidence.setWordWrap(True)
        super().__init__(
            title=translator.t("eggbeater.title"),
            form=form,
            notes=(hint, evidence),
            initial_size=(800, 900),
            parent=parent,
        )
        self._translator = translator
        self._eggbeater_form = form
        self._parameters: EggbeaterParameters | None = None

    def parameters(self) -> EggbeaterParameters:
        return self._eggbeater_form.parameters()

    def _accept(self) -> None:
        try:
            self._parameters = self.parameters()
        except (ValueError, TypeError) as exc:
            QMessageBox.critical(
                self,
                self._translator.t("eggbeater.title"),
                self._validation_text(exc),
            )
            return
        self.accept()

    def result_parameters(self) -> EggbeaterParameters:
        if self._parameters is None:
            raise ValueError("the dialog has not produced parameters")
        return self._parameters
