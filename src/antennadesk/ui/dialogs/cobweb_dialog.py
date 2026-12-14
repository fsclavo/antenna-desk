# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guided five-band Cobweb generator."""

from __future__ import annotations

from PySide6.QtWidgets import QLabel, QMessageBox, QWidget

from ...domain.antennas.cobweb import CobwebParameters
from ..i18n import Translator
from ..units import UnitSystem
from ..widgets.cobweb_form import CobwebForm
from ..widgets.form_dialog import FormDialogFrame


class CobwebDialog(FormDialogFrame):
    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parent: QWidget | None = None,
        *,
        frequency_hz: float | None = None,
        parameters: CobwebParameters | None = None,
    ) -> None:
        form = CobwebForm(translator, unit_system, parameters, None)
        hint = QLabel(translator.t("cobweb.hint"))
        hint.setWordWrap(True)
        evidence = QLabel(translator.t("cobweb.evidence"))
        evidence.setWordWrap(True)

        super().__init__(
            title=translator.t("cobweb.title"),
            form=form,
            notes=(hint, evidence),
            initial_size=(720, 860),
            parent=parent,
        )
        self._translator = translator
        self._cobweb_form = form
        self._parameters: CobwebParameters | None = None
        self._hint = hint
        self._evidence = evidence

    def parameters(self) -> CobwebParameters:
        return self._cobweb_form.parameters()

    def _accept(self) -> None:
        try:
            self._parameters = self.parameters()
        except (ValueError, TypeError) as exc:
            QMessageBox.critical(
                self, self._translator.t("cobweb.title"), self._validation_text(exc)
            )
            return
        self.accept()

    def result_parameters(self) -> CobwebParameters:
        if self._parameters is None:
            raise ValueError("the dialog has not produced parameters")
        return self._parameters
