# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guided generic trapped multiband vertical generator."""

from __future__ import annotations

from PySide6.QtWidgets import QLabel, QMessageBox, QWidget

from ...domain.antennas.trapped_vertical import (
    TrappedVerticalParameters,
    TrappedVerticalPreset,
)
from ..i18n import Translator
from ..units import UnitSystem
from ..widgets.form_dialog import FormDialogFrame
from ..widgets.trapped_vertical_form import TrappedVerticalForm


class TrappedVerticalDialog(FormDialogFrame):
    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parent: QWidget | None = None,
        *,
        frequency_hz: float | None = None,
        preset: TrappedVerticalPreset = TrappedVerticalPreset.TWO_BAND_40_20,
        parameters: TrappedVerticalParameters | None = None,
    ) -> None:
        form = TrappedVerticalForm(
            translator,
            unit_system,
            parameters,
            None,
            preset=preset,
            frequency_hz=frequency_hz,
        )
        hint = QLabel(translator.t("trapped_vertical.hint"))
        hint.setWordWrap(True)
        evidence = QLabel(translator.t("trapped_vertical.evidence"))
        evidence.setWordWrap(True)
        super().__init__(
            title=translator.t("trapped_vertical.title"),
            form=form,
            notes=(hint, evidence),
            initial_size=(800, 900),
            parent=parent,
        )
        self._translator = translator
        self._trapped_vertical_form = form
        self._parameters: TrappedVerticalParameters | None = None

    def parameters(self) -> TrappedVerticalParameters:
        return self._trapped_vertical_form.parameters()

    def _accept(self) -> None:
        try:
            self._parameters = self.parameters()
        except (ValueError, TypeError) as exc:
            QMessageBox.critical(
                self,
                self._translator.t("trapped_vertical.title"),
                self._validation_text(exc),
            )
            return
        self.accept()

    def result_parameters(self) -> TrappedVerticalParameters:
        if self._parameters is None:
            raise ValueError("the dialog has not produced parameters")
        return self._parameters
