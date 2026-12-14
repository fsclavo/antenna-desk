# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Direct editor for the basic wire dipole, folded dipole, and loop templates."""

from __future__ import annotations

from PySide6.QtWidgets import QLabel, QMessageBox, QWidget

from ...domain.antennas.design import AntennaDesignParameters, antenna_type_for
from ...domain.antennas.dipole import ANTENNA_TYPE_WIRE_DIPOLE, DipoleOrientation
from ...domain.antennas.folded_dipole import ANTENNA_TYPE_FOLDED_DIPOLE
from ...domain.antennas.loop import ANTENNA_TYPE_LOOP
from ...domain.design import (
    DesignIntent,
    LoopShape,
    UnsupportedEstimateError,
)
from ...domain.design.estimators import estimate_intent
from ...domain.environment.ground import GroundModel
from ..i18n import Translator
from ..units import UnitSystem
from ..widgets.dipole_form import DipoleForm
from ..widgets.form_dialog import FormDialogFrame

_TITLE_KEYS = {
    ANTENNA_TYPE_WIRE_DIPOLE: "antenna_type.wire_dipole",
    ANTENNA_TYPE_FOLDED_DIPOLE: "antenna_type.folded_dipole",
    ANTENNA_TYPE_LOOP: "antenna_type.loop",
}

_DESCRIPTION_KEYS = {
    ANTENNA_TYPE_WIRE_DIPOLE: "catalog.wire_dipole.description",
    ANTENNA_TYPE_FOLDED_DIPOLE: "catalog.folded_dipole.description",
    ANTENNA_TYPE_LOOP: "catalog.loop.description",
}


def _loop_shape(initial_sides: int | None) -> LoopShape:
    if initial_sides == 3:
        return LoopShape.DELTA
    if initial_sides == 4:
        return LoopShape.QUAD
    return LoopShape.LOOP


def _starting_parameters(
    antenna_type: str,
    frequency_hz: float,
    initial_sides: int | None,
    orientation: DipoleOrientation = DipoleOrientation.HORIZONTAL,
) -> AntennaDesignParameters | None:
    """Build a frequency-aware starting point with the standard field defaults."""

    vertical = orientation is DipoleOrientation.VERTICAL
    folded_vertical = vertical and antenna_type == ANTENNA_TYPE_FOLDED_DIPOLE
    intent = DesignIntent(
        frequency_hz=frequency_hz,
        antenna_type=antenna_type,
        height_m=8.0,
        base_height_m=8.0 if folded_vertical else (0.25 if vertical else 0.0),
        orientation=orientation,
        ground=GroundModel.finite(
            relative_permittivity=13.0,
            conductivity_s_per_m=0.005,
        ),
        loop_shape=_loop_shape(initial_sides),
    )
    try:
        return estimate_intent(intent).parameters
    except UnsupportedEstimateError:
        return None


class BasicAntennaDialog(FormDialogFrame):
    """Edit the variables of a basic dipole, folded dipole, or loop directly."""

    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parent: QWidget | None = None,
        *,
        antenna_type: str = ANTENNA_TYPE_WIRE_DIPOLE,
        frequency_hz: float = 7_100_000.0,
        initial_sides: int | None = None,
        initial_orientation: DipoleOrientation = DipoleOrientation.HORIZONTAL,
        parameters: AntennaDesignParameters | None = None,
        title_key: str | None = None,
        description_key: str | None = None,
    ) -> None:
        if parameters is not None:
            antenna_type = antenna_type_for(parameters)
        if antenna_type not in _TITLE_KEYS:
            raise ValueError(f"unsupported basic antenna type: {antenna_type!r}")
        form = DipoleForm(translator, unit_system)
        form.set_template_header_visible(False)
        if parameters is not None:
            form.set_parameters(parameters, reset_sweep=True)
        else:
            starting = _starting_parameters(
                antenna_type,
                frequency_hz,
                initial_sides,
                initial_orientation,
            )
            if starting is not None:
                form.set_parameters(starting, reset_sweep=True)
            else:
                form.set_antenna_type(antenna_type)
                form.set_frequency_hz(frequency_hz)
                if antenna_type == ANTENNA_TYPE_LOOP and initial_sides is not None:
                    form.set_sides(initial_sides)

        if antenna_type == ANTENNA_TYPE_LOOP and initial_sides == 3:
            default_title_key = "catalog.delta_loop"
        elif antenna_type == ANTENNA_TYPE_LOOP and initial_sides == 4:
            default_title_key = "catalog.quad_loop"
        else:
            default_title_key = _TITLE_KEYS[antenna_type]
        resolved_title_key = title_key or default_title_key
        resolved_description_key = description_key or _DESCRIPTION_KEYS[antenna_type]
        hint = QLabel(translator.t(resolved_description_key))
        hint.setWordWrap(True)

        super().__init__(
            title=translator.t(resolved_title_key),
            form=form,
            notes=(hint,),
            initial_size=(560, 740),
            parent=parent,
        )
        self._translator = translator
        self._basic_form = form
        self._parameters: AntennaDesignParameters | None = None
        self._hint = hint

    def parameters(self) -> AntennaDesignParameters:
        return self._basic_form.parameters()

    def _accept(self) -> None:
        try:
            self._parameters = self.parameters()
        except (ValueError, TypeError) as exc:
            QMessageBox.critical(
                self,
                self.windowTitle(),
                self._validation_text(exc),
            )
            return
        self.accept()

    def result_parameters(self) -> AntennaDesignParameters:
        if self._parameters is None:
            raise ValueError("the dialog has not produced parameters")
        return self._parameters
