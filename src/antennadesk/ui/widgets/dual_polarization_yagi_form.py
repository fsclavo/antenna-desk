# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Inline editor for the dual-polarization Yagi composed family."""

from __future__ import annotations

from dataclasses import replace

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)

from ...domain.antennas.dual_polarization_yagi import (
    DUAL_POLARIZATION_DEFAULT_SPACING_FACTOR,
    DualPolarizationMode,
    DualPolarizationYagiParameters,
)
from ...domain.antennas.polarization import Polarization
from ...domain.antennas.yagi import YagiMatchType
from ...domain.common.units import wavelength_m
from ..i18n import Translator
from ..units import (
    DisplayUnits,
    LengthPolicy,
    UnitSystem,
    length_bounds,
    length_from_m,
    length_unit_key,
)
from .form_i18n import FormLabels
from .form_layout import configure_form_layout
from .form_units import LengthField, LengthFieldSpec
from .yagi_form import YagiForm


class DualPolarizationYagiForm(QWidget):
    """The base Yagi editor plus the polarization spacing and ideal mode."""

    changed = Signal()

    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parameters: DualPolarizationYagiParameters | None = None,
        parent: QWidget | None = None,
        *,
        display_units: DisplayUnits | None = None,
    ) -> None:
        super().__init__(parent)
        self._translator = translator
        self._labels = FormLabels(translator, self, family="dual_polarization_yagi")
        self._unit_system = unit_system
        self._display_units = display_units or DisplayUnits(
            unit_system,
            LengthPolicy.AUTO,
        )
        self._updating = False
        minimum_length, maximum_length = length_bounds(unit_system)

        self._yagi = YagiForm(
            translator,
            unit_system,
            None if parameters is None else parameters.yagi,
            self,
            display_units=self._display_units,
            include_support_structures=True,
            include_feed_hardware=False,
            include_feed_transformer=False,
            include_match_hardware=False,
        )
        self._yagi.changed.connect(self._emit_changed)
        self._yagi._polarization.setCurrentIndex(
            self._yagi._polarization.findData(Polarization.HORIZONTAL.value)
        )
        self._yagi._polarization.setEnabled(False)
        self._yagi._driven_folded.setChecked(False)
        self._yagi._driven_folded.setEnabled(False)
        self._yagi._driven_folded.setVisible(False)
        self._yagi._taper_length.setValue(0.0)
        self._yagi._taper_radius.setValue(0.0)
        self._yagi._taper_length.setEnabled(False)
        self._yagi._taper_radius.setEnabled(False)

        self._material = self._yagi._material
        self._radius = self._yagi._radius

        self._mode = QComboBox(self)
        for mode, key in (
            (DualPolarizationMode.H, "dual_polarization_yagi.mode.h"),
            (DualPolarizationMode.V, "dual_polarization_yagi.mode.v"),
            (DualPolarizationMode.RHCP, "dual_polarization_yagi.mode.rhcp"),
            (DualPolarizationMode.LHCP, "dual_polarization_yagi.mode.lhcp"),
            (DualPolarizationMode.CUSTOM, "dual_polarization_yagi.mode.custom"),
        ):
            self._mode.addItem(translator.t(key), mode.value)
        self._spacing = QDoubleSpinBox(self)
        self._spacing.setRange(minimum_length, maximum_length)
        self._spacing.setDecimals(3)
        self._spacing.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._spacing_field = LengthField(
            self._spacing,
            LengthFieldSpec(0.0001, 100.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        default_spacing = (
            parameters.spacing_m
            if parameters is not None
            else DUAL_POLARIZATION_DEFAULT_SPACING_FACTOR
            * wavelength_m(self._yagi.parameters().frequency_hz)
        )
        self._spacing_field.configure(default_spacing)
        self._custom_amplitude = QDoubleSpinBox(self)
        self._custom_amplitude.setRange(0.05, 2.0)
        self._custom_amplitude.setDecimals(3)
        self._custom_amplitude.setSingleStep(0.05)
        self._custom_amplitude.setValue(1.0)
        self._custom_phase = QDoubleSpinBox(self)
        self._custom_phase.setRange(-360.0, 360.0)
        self._custom_phase.setDecimals(1)
        self._custom_phase.setSuffix("°")
        self._custom_phase.setValue(0.0)
        if parameters is not None:
            self._mode.setCurrentIndex(self._mode.findData(parameters.mode.value))
            self._custom_amplitude.setValue(parameters.custom_amplitude)
            self._custom_phase.setValue(parameters.custom_phase_deg)

        self._geometry = QLabel(self)
        self._geometry.setWordWrap(True)
        self._port_note = QLabel(translator.t("dual_polarization_yagi.port_note"))
        self._port_note.setWordWrap(True)
        self._port_note.setStyleSheet("font-style: italic;")

        form = QFormLayout()
        configure_form_layout(form)
        form.addRow(self._labels.label("dual_polarization_yagi.mode"), self._mode)
        form.addRow(self._labels.label("dual_polarization_yagi.spacing"), self._spacing)
        form.addRow(
            self._labels.label("dual_polarization_yagi.custom_amplitude"),
            self._custom_amplitude,
        )
        form.addRow(
            self._labels.label("dual_polarization_yagi.custom_phase"),
            self._custom_phase,
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self._labels.bind_form(form)
        layout.addLayout(form)
        layout.addWidget(self._yagi, 1)
        layout.addWidget(self._geometry)
        layout.addWidget(self._port_note)

        self._mode.currentIndexChanged.connect(self._on_mode_changed)
        for widget in (self._spacing, self._custom_amplitude, self._custom_phase):
            widget.valueChanged.connect(self._emit_changed)
        self._update_custom_controls()
        self._update_geometry()

    def set_parameters(self, parameters: DualPolarizationYagiParameters) -> None:
        self._updating = True
        try:
            self._yagi.set_parameters(parameters.yagi)
            self._yagi._polarization.setCurrentIndex(
                self._yagi._polarization.findData(Polarization.HORIZONTAL.value)
            )
            self._yagi._driven_folded.setChecked(False)
            self._yagi._taper_length.setValue(0.0)
            self._yagi._taper_radius.setValue(0.0)
            self._mode.setCurrentIndex(self._mode.findData(parameters.mode.value))
            self._spacing_field.configure(parameters.spacing_m)
            self._custom_amplitude.setValue(parameters.custom_amplitude)
            self._custom_phase.setValue(parameters.custom_phase_deg)
            self._update_custom_controls()
            self._update_geometry()
        finally:
            self._updating = False

    def set_frequency_hz(self, frequency_hz: float) -> None:
        self._yagi.set_frequency_hz(frequency_hz)
        self._update_geometry()

    def mark_starting_dimensions_pristine(self) -> None:
        self._yagi.mark_starting_dimensions_pristine()

    def set_unit_system(self, unit_system: UnitSystem) -> None:
        self._unit_system = unit_system
        self._display_units = DisplayUnits(unit_system, LengthPolicy.AUTO)
        self._spacing_field.set_display_units(self._display_units)
        self._yagi.set_unit_system(unit_system)
        self._update_geometry()

    def parameters(self) -> DualPolarizationYagiParameters:
        base = self._yagi.parameters()
        base = replace(
            base,
            polarization=Polarization.HORIZONTAL,
            driven_folded=False,
            match_type=YagiMatchType.NONE,
            transformer_ratio=1.0,
            taper_tip_length_m=0.0,
            taper_tip_radius_m=0.0,
        )
        mode_data = self._mode.currentData()
        mode = (
            DualPolarizationMode(mode_data)
            if isinstance(mode_data, str)
            else DualPolarizationMode.H
        )
        return DualPolarizationYagiParameters(
            yagi=base,
            spacing_m=self._spacing_field.value_m(),
            mode=mode,
            custom_amplitude=self._custom_amplitude.value(),
            custom_phase_deg=self._custom_phase.value(),
        )

    def load_starting_dimensions(self) -> None:
        """Rebuild the base Yagi and reset the spacing to the DP1 default."""

        self._yagi._load_preset()
        frequency_hz = self._yagi.parameters().frequency_hz
        self._spacing_field.configure(
            DUAL_POLARIZATION_DEFAULT_SPACING_FACTOR * wavelength_m(frequency_hz)
        )
        self._update_geometry()

    def _on_mode_changed(self, _index: int) -> None:
        self._update_custom_controls()
        self._emit_changed()

    def _update_custom_controls(self) -> None:
        custom = self._mode.currentData() == DualPolarizationMode.CUSTOM.value
        self._custom_amplitude.setEnabled(custom)
        self._custom_phase.setEnabled(custom)

    def _emit_changed(self) -> None:
        if self._updating:
            return
        self._update_geometry()
        self.changed.emit()

    def _update_geometry(self) -> None:
        try:
            parameters = self.parameters()
        except (ValueError, TypeError) as exc:
            self._geometry.setText(str(exc))
            return
        unit_key = length_unit_key(self._unit_system)
        unit = self._translator.t(unit_key)
        envelope = length_from_m(parameters.boom_envelope_m, self._unit_system)
        spacing = length_from_m(parameters.spacing_m, self._unit_system)
        self._geometry.setText(
            self._translator.t(
                "dual_polarization_yagi.geometry",
                envelope=f"{envelope:.3f} {unit}",
                spacing=f"{spacing:.3f} {unit}",
            )
        )

    def retranslate(self) -> None:
        self._yagi.retranslate()
        self._labels.retranslate()
        for index, key in enumerate(
            (
                "dual_polarization_yagi.mode.h",
                "dual_polarization_yagi.mode.v",
                "dual_polarization_yagi.mode.rhcp",
                "dual_polarization_yagi.mode.lhcp",
                "dual_polarization_yagi.mode.custom",
            )
        ):
            self._mode.setItemText(index, self._translator.t(key))
        self._port_note.setText(self._translator.t("dual_polarization_yagi.port_note"))
        self._update_geometry()
