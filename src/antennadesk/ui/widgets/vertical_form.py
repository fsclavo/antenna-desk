# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Inline editor for a vertical radiator and radial plane."""

from __future__ import annotations

import math

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QGroupBox,
    QLabel,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from ...domain.antennas.materials import (
    ALUMINUM,
    COPPER,
    STAINLESS_STEEL_304,
    ConductorMaterial,
)
from ...domain.antennas.vertical import (
    MAX_RADIALS,
    MAX_TOP_HAT_WIRES,
    MOBILE_EXAMPLE_COIL_INDUCTANCE_H,
    MOBILE_EXAMPLE_FREQUENCY_HZ,
    MOBILE_EXAMPLE_HEIGHT_M,
    VerticalParameters,
)
from ...domain.design.component_calculators import inductive_reactance_ohm
from ...domain.environment.ground import GroundKind, GroundModel
from ..help import apply_help, set_help_text
from ..i18n import Translator
from ..material_combo import (
    populate_material_combo,
    retranslate_material_combo,
)
from ..units import (
    DisplayUnits,
    LengthPolicy,
    UnitSystem,
    length_from_m,
    length_unit_key,
    radius_from_m,
    radius_to_m,
)
from .form_i18n import FormLabels, retranslate_combo
from .form_layout import configure_form_layout
from .form_units import LengthField, LengthFieldSpec, apply_radius_units
from .ground_presets import GroundPresetController
from .radial_presets import RadialPresetController


class VerticalForm(QWidget):
    changed = Signal()

    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parameters: VerticalParameters | None = None,
        parent: QWidget | None = None,
        *,
        mobile: bool = False,
        display_units: DisplayUnits | None = None,
    ) -> None:
        super().__init__(parent)
        self._translator = translator
        self._labels = FormLabels(translator, self)
        self._unit_system = unit_system
        self._display_units = display_units or DisplayUnits(
            unit_system,
            LengthPolicy.FIXED,
        )
        self._updating = False

        self._frequency = QDoubleSpinBox(self)
        self._frequency.setRange(0.1, 100_000.0)
        self._frequency.setDecimals(6)
        self._frequency.setSuffix(" MHz")
        self._frequency.setValue(7.1)

        self._height = QDoubleSpinBox(self)
        self._height.setDecimals(3)
        self._height.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._height.setValue(length_from_m(10.0, unit_system))

        self._base_height = QDoubleSpinBox(self)
        self._base_height.setDecimals(3)
        self._base_height.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._base_height.setValue(length_from_m(0.25, unit_system))

        self._radial_count = QSpinBox(self)
        self._radial_count.setRange(0, MAX_RADIALS)
        self._radial_count.setValue(16)

        self._radial_length = QDoubleSpinBox(self)
        self._radial_length.setDecimals(3)
        self._radial_length.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._radial_length.setValue(length_from_m(5.0, unit_system))

        self._height_field = LengthField(
            self._height,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._base_height_field = LengthField(
            self._base_height,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._radial_length_field = LengthField(
            self._radial_length,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._height_field.configure(10.0)
        self._base_height_field.configure(0.25)
        self._radial_length_field.configure(5.0)

        self._radial_angle = QDoubleSpinBox(self)
        self._radial_angle.setRange(0.0, 360.0)
        self._radial_angle.setDecimals(1)
        self._radial_angle.setSuffix("°")

        self._radial_droop = QDoubleSpinBox(self)
        self._radial_droop.setRange(0.0, 89.9)
        self._radial_droop.setDecimals(1)
        self._radial_droop.setSingleStep(0.5)
        self._radial_droop.setSuffix("°")

        self._radial_preset = QComboBox(self)
        self._radial_presets = RadialPresetController(
            self._radial_preset,
            self._frequency,
            self._base_height,
            self._radial_count,
            self._radial_length,
            translator,
            unit_system,
            base_height_field=self._base_height_field,
            radial_length_field=self._radial_length_field,
            applied=self._radial_preset_applied,
        )

        self._radius = QDoubleSpinBox(self)
        apply_radius_units(translator, unit_system, self._radius)
        self._radius.setValue(radius_from_m(0.001, unit_system))

        self._material = QComboBox(self)
        populate_material_combo(
            self._material,
            translator,
            selected=STAINLESS_STEEL_304 if mobile else ALUMINUM,
        )

        self._ground = QComboBox(self)
        self._ground.addItem("", GroundKind.FREE_SPACE.value)
        self._ground.addItem("", GroundKind.PERFECT.value)
        self._ground.addItem("", GroundKind.FINITE.value)
        self._ground.setItemText(0, translator.t("ground.free_space"))
        self._ground.setItemText(1, translator.t("ground.perfect"))
        self._ground.setItemText(2, translator.t("ground.finite"))
        self._ground.setCurrentIndex(2)

        self._permittivity = QDoubleSpinBox(self)
        self._permittivity.setRange(1.0, 1_000.0)
        self._permittivity.setDecimals(2)
        self._permittivity.setValue(13.0)

        self._conductivity = QDoubleSpinBox(self)
        self._conductivity.setRange(0.000001, 1_000.0)
        self._conductivity.setDecimals(6)
        self._conductivity.setSingleStep(0.001)
        self._conductivity.setValue(0.005)
        self._conductivity.setSuffix(" S/m")
        self._soil = QComboBox(self)
        self._ground_presets = GroundPresetController(
            self._ground,
            self._soil,
            self._permittivity,
            self._conductivity,
            translator,
        )

        self._geometry = QLabel(self)
        self._geometry.setWordWrap(True)

        self._coil_group = QGroupBox(translator.t("vertical.loading_coil"), self)
        self._coil_enabled = QCheckBox(
            translator.t("vertical.loading_coil_enabled"), self._coil_group
        )
        self._coil_offset = QDoubleSpinBox(self._coil_group)
        self._coil_offset.setDecimals(3)
        self._coil_offset.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._coil_inductance = QDoubleSpinBox(self._coil_group)
        self._coil_inductance.setRange(0.0, 100_000.0)
        self._coil_inductance.setDecimals(3)
        self._coil_inductance.setSuffix(" µH")
        self._coil_inductance.setValue(10.0)
        self._coil_resistance = QDoubleSpinBox(self._coil_group)
        self._coil_resistance.setRange(0.0, 10_000.0)
        self._coil_resistance.setDecimals(3)
        self._coil_resistance.setSuffix(" Ω")
        self._coil_q = QDoubleSpinBox(self._coil_group)
        self._coil_q.setRange(0.0, 100_000.0)
        self._coil_q.setDecimals(1)
        self._coil_q.setValue(0.0)
        set_help_text(self._coil_q, translator.t("vertical.loading_coil_q_hint"))
        self._coil_summary = QLabel(self._coil_group)
        self._coil_summary.setWordWrap(True)

        coil_form = QFormLayout(self._coil_group)
        configure_form_layout(coil_form)
        coil_form.addRow(self._coil_enabled)
        coil_form.addRow(self._labels.label("vertical.loading_coil_offset"), self._coil_offset)
        coil_form.addRow(
            self._labels.label("vertical.loading_coil_inductance"),
            self._coil_inductance,
        )
        coil_form.addRow(
            self._labels.label("vertical.loading_coil_resistance"),
            self._coil_resistance,
        )
        coil_form.addRow(
            self._labels.label("vertical.loading_coil_q"),
            self._coil_q,
        )
        coil_form.addRow(self._coil_summary)
        self._labels.bind_form(coil_form)

        self._top_hat_group = QGroupBox(translator.t("vertical.top_hat"), self)
        self._top_hat_enabled = QCheckBox(
            translator.t("vertical.top_hat_enabled"),
            self._top_hat_group,
        )
        self._top_hat_radius = QDoubleSpinBox(self._top_hat_group)
        self._top_hat_radius.setDecimals(3)
        self._top_hat_radius.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._top_hat_radius.setValue(length_from_m(0.5, unit_system))
        self._top_hat_wire_count = QSpinBox(self._top_hat_group)
        self._top_hat_wire_count.setRange(1, MAX_TOP_HAT_WIRES)
        self._top_hat_wire_count.setValue(4)

        self._coil_offset_field = LengthField(
            self._coil_offset,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._top_hat_radius_field = LengthField(
            self._top_hat_radius,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="mm"),
            translator,
            self._display_units,
        )
        self._coil_offset_field.configure(0.0)
        self._top_hat_radius_field.configure(0.5)

        top_hat_form = QFormLayout(self._top_hat_group)
        configure_form_layout(top_hat_form)
        top_hat_form.addRow(self._top_hat_enabled)
        top_hat_form.addRow(
            self._labels.label("vertical.top_hat_radius"),
            self._top_hat_radius,
        )
        top_hat_form.addRow(
            self._labels.label("vertical.top_hat_wires"),
            self._top_hat_wire_count,
        )
        self._labels.bind_form(top_hat_form)

        if parameters is None and mobile:
            self._height_field.configure(2.0)
            self._radial_count.setValue(4)
            self._radial_length_field.configure(1.0)
            self._coil_enabled.setChecked(True)
            self._coil_offset_field.configure(1.0)

        form = QFormLayout()
        configure_form_layout(form)
        form.addRow(self._labels.label("field.frequency"), self._frequency)
        form.addRow(self._labels.label("vertical.height"), self._height)
        form.addRow(self._labels.label("vertical.base_height"), self._base_height)
        form.addRow(self._labels.label("vertical.radial_system"), self._radial_preset)
        form.addRow(self._labels.label("vertical.radial_count"), self._radial_count)
        form.addRow(self._labels.label("vertical.radial_length"), self._radial_length)
        form.addRow(self._labels.label("vertical.radial_angle"), self._radial_angle)
        form.addRow(self._labels.label("vertical.radial_droop"), self._radial_droop)
        form.addRow(self._labels.label("vertical.wire_radius"), self._radius)
        form.addRow(self._labels.label("field.material"), self._material)
        form.addRow(self._labels.label("field.ground"), self._ground)
        form.addRow(self._labels.label("field.soil_preset"), self._soil)
        form.addRow(self._labels.label("field.permittivity"), self._permittivity)
        form.addRow(self._labels.label("field.conductivity"), self._conductivity)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self._labels.bind_form(form)
        layout.addLayout(form)
        layout.addWidget(self._coil_group)
        layout.addWidget(self._top_hat_group)
        layout.addWidget(self._geometry)

        for widget in (
            self._radial_angle,
            self._radial_droop,
            self._radius,
            self._permittivity,
            self._conductivity,
            self._coil_offset,
            self._top_hat_radius,
            self._top_hat_wire_count,
        ):
            widget.valueChanged.connect(self._emit_changed)
        self._frequency.valueChanged.connect(self._coil_electrical_changed)
        self._coil_inductance.valueChanged.connect(self._coil_electrical_changed)
        self._coil_resistance.valueChanged.connect(self._coil_resistance_changed)
        self._coil_q.valueChanged.connect(self._coil_q_changed)
        self._height.valueChanged.connect(self._height_changed)
        self._base_height.valueChanged.connect(self._radial_geometry_changed)
        self._radial_length.valueChanged.connect(self._radial_geometry_changed)
        self._radial_count.valueChanged.connect(self._radial_count_changed)
        self._material.currentIndexChanged.connect(self._emit_changed)
        self._ground.currentIndexChanged.connect(self._ground_changed)
        self._coil_enabled.toggled.connect(self._coil_toggled)
        self._top_hat_enabled.toggled.connect(self._top_hat_toggled)
        if parameters is not None:
            self.set_parameters(parameters)
        self._update_ground_controls()
        self._update_radial_controls()
        self._update_coil_controls()
        self._update_top_hat_controls()
        self._update_geometry()

    def _emit_changed(self, *_args: object) -> None:
        if not self._updating:
            self._update_geometry()
            self.changed.emit()

    def _height_changed(self, *_args: object) -> None:
        self._update_coil_controls()
        self._emit_changed()

    def _radial_count_changed(self, *_args: object) -> None:
        self._update_radial_controls()
        self._emit_changed()

    def _radial_geometry_changed(self, *_args: object) -> None:
        self._update_radial_controls()
        self._emit_changed()

    def _radial_preset_applied(self) -> None:
        if self._updating:
            return
        self._update_radial_controls()
        self._update_coil_controls()
        self._emit_changed()

    def _ground_changed(self, *_args: object) -> None:
        self._update_ground_controls()
        self._emit_changed()

    def _coil_toggled(self, _checked: bool) -> None:
        self._update_coil_controls()
        self._emit_changed()

    def _coil_reactance_ohm(self) -> float:
        frequency_hz = self._frequency.value() * 1_000_000.0
        inductance_h = self._coil_inductance.value() * 1e-6
        if frequency_hz <= 0.0 or inductance_h <= 0.0:
            return 0.0
        return inductive_reactance_ohm(
            inductance_h=inductance_h,
            frequency_hz=frequency_hz,
        )

    def _coil_q_from_resistance(self) -> float:
        reactance = self._coil_reactance_ohm()
        resistance = self._coil_resistance.value()
        if reactance <= 0.0 or resistance <= 0.0:
            return 0.0
        return reactance / resistance

    def _coil_resistance_from_q(self) -> float:
        reactance = self._coil_reactance_ohm()
        q = self._coil_q.value()
        if reactance <= 0.0 or q <= 0.0:
            return 0.0
        return reactance / q

    def _coil_electrical_changed(self, *_args: object) -> None:
        if self._updating:
            return
        self._updating = True
        try:
            self._coil_resistance.setValue(self._coil_resistance_from_q())
        finally:
            self._updating = False
        self._emit_changed()

    def _coil_resistance_changed(self, *_args: object) -> None:
        if self._updating:
            return
        self._updating = True
        try:
            self._coil_q.setValue(self._coil_q_from_resistance())
        finally:
            self._updating = False
        self._emit_changed()

    def _coil_q_changed(self, *_args: object) -> None:
        if self._updating:
            return
        self._updating = True
        try:
            self._coil_resistance.setValue(self._coil_resistance_from_q())
        finally:
            self._updating = False
        self._emit_changed()

    def _top_hat_toggled(self, checked: bool) -> None:
        if checked and self._top_hat_radius.value() <= 0.0:
            self._top_hat_radius_field.configure(0.5)
        self._update_top_hat_controls()
        self._emit_changed()

    def retranslate(self) -> None:
        self._ground_presets.retranslate()
        self._radial_presets.retranslate()
        self._labels.retranslate()
        self._coil_group.setTitle(self._translator.t("vertical.loading_coil"))
        self._coil_enabled.setText(self._translator.t("vertical.loading_coil_enabled"))
        apply_help(
            self._coil_enabled,
            self._translator,
            "vertical.loading_coil_enabled",
        )
        self._top_hat_group.setTitle(self._translator.t("vertical.top_hat"))
        self._top_hat_enabled.setText(self._translator.t("vertical.top_hat_enabled"))
        apply_help(
            self._top_hat_enabled,
            self._translator,
            "vertical.top_hat_enabled",
        )
        retranslate_material_combo(self._material, self._translator)
        retranslate_combo(
            self._ground,
            self._translator,
            ("ground.free_space", "ground.perfect", "ground.finite"),
        )
        self._update_geometry()

    def _update_coil_controls(self) -> None:
        enabled = self._coil_enabled.isChecked()
        self._coil_offset.setEnabled(enabled)
        self._coil_inductance.setEnabled(enabled)
        self._coil_resistance.setEnabled(enabled)
        self._coil_q.setEnabled(enabled)
        maximum_m = self._height_field.value_m()
        factor = self._coil_offset_field.display_units.meters_per_unit(self._coil_offset_field.unit)
        maximum = maximum_m / factor
        self._coil_offset.setMaximum(maximum)
        if self._coil_offset.value() > maximum:
            self._coil_offset.setValue(maximum)

    def _maximum_droop_deg(self) -> float:
        base_height_m = self._base_height_field.value_m()
        radial_length_m = self._radial_length_field.value_m()
        if base_height_m <= 0.0 or radial_length_m <= 0.0:
            return 0.0
        ratio = min(base_height_m / radial_length_m, 1.0)
        angle = min(math.degrees(math.asin(ratio)), 89.9)
        return math.floor(angle * 10.0) / 10.0

    def _update_radial_droop_limit(self) -> None:
        maximum = self._maximum_droop_deg()
        self._radial_droop.blockSignals(True)
        try:
            self._radial_droop.setMaximum(maximum)
            if self._radial_droop.value() > maximum:
                self._radial_droop.setValue(maximum)
        finally:
            self._radial_droop.blockSignals(False)

    def _update_radial_controls(self) -> None:
        enabled = self._radial_count.value() > 0
        self._radial_length.setEnabled(enabled)
        self._radial_angle.setEnabled(enabled)
        self._radial_droop.setEnabled(enabled)
        self._update_radial_droop_limit()
        self._update_geometry()

    def _update_top_hat_controls(self) -> None:
        enabled = self._top_hat_enabled.isChecked()
        self._top_hat_radius.setEnabled(enabled)
        self._top_hat_wire_count.setEnabled(enabled)

    def load_mobile_example(self) -> None:
        """Load the published 102-inch, 14.1 MHz mobile-whip example."""

        self._updating = True
        try:
            self._frequency.setValue(MOBILE_EXAMPLE_FREQUENCY_HZ / 1_000_000.0)
            self._height_field.configure(MOBILE_EXAMPLE_HEIGHT_M)
            self._base_height_field.configure(0.0)
            self._radial_count.setValue(0)
            self._coil_enabled.setChecked(True)
            self._coil_offset_field.configure(0.0)
            self._coil_inductance.setValue(MOBILE_EXAMPLE_COIL_INDUCTANCE_H * 1e6)
            self._coil_resistance.setValue(0.0)
            self._coil_q.setValue(0.0)
            self._top_hat_enabled.setChecked(False)
        finally:
            self._updating = False
        self._update_radial_controls()
        self._update_coil_controls()
        self._update_top_hat_controls()
        self._update_geometry()
        self.changed.emit()

    def _update_ground_controls(self) -> None:
        finite = self._ground.currentData() == GroundKind.FINITE.value
        self._permittivity.setEnabled(finite)
        self._conductivity.setEnabled(finite)

    def _ground_model(self) -> GroundModel:
        kind = self._ground.currentData()
        if kind == GroundKind.FREE_SPACE.value:
            return GroundModel.free_space()
        if kind == GroundKind.PERFECT.value:
            return GroundModel.perfect()
        if kind == GroundKind.FINITE.value:
            return GroundModel.finite(
                relative_permittivity=self._permittivity.value(),
                conductivity_s_per_m=self._conductivity.value(),
            )
        raise ValueError("invalid ground model")

    def _selected_material(self) -> ConductorMaterial:
        value = self._material.currentData()
        return value if isinstance(value, ConductorMaterial) else COPPER

    def set_unit_system(self, unit_system: UnitSystem) -> None:
        if unit_system is self._unit_system:
            return
        try:
            parameters = self.parameters()
        except (ValueError, TypeError):
            parameters = None
        self._unit_system = unit_system
        self._display_units = DisplayUnits(
            unit_system,
            self._display_units.length_policy,
        )
        self._radial_presets.set_unit_system(unit_system)
        apply_radius_units(self._translator, unit_system, self._radius)
        for field in (
            self._height_field,
            self._base_height_field,
            self._radial_length_field,
            self._coil_offset_field,
            self._top_hat_radius_field,
        ):
            field.set_display_units(self._display_units)
        if parameters is not None:
            self.set_parameters(parameters)

    def set_parameters(self, parameters: VerticalParameters) -> None:
        self._updating = True
        try:
            self._frequency.setValue(parameters.frequency_hz / 1_000_000.0)
            self._height_field.configure(parameters.height_m)
            self._base_height_field.configure(parameters.base_height_m)
            self._radial_count.setValue(parameters.radial_count)
            self._radial_length_field.configure(parameters.radial_length_m)
            self._radial_angle.setValue(parameters.radial_angle_deg)
            self._update_radial_droop_limit()
            self._radial_droop.setValue(parameters.radial_droop_deg)
            self._radius.setValue(radius_from_m(parameters.wire_radius_m, self._unit_system))
            material_index = self._material.findData(parameters.material)
            if material_index >= 0:
                self._material.setCurrentIndex(material_index)
            ground_index = self._ground.findData(parameters.ground.kind.value)
            if ground_index >= 0:
                self._ground.setCurrentIndex(ground_index)
            if parameters.ground.relative_permittivity is not None:
                self._permittivity.setValue(parameters.ground.relative_permittivity)
            if parameters.ground.conductivity_s_per_m is not None:
                self._conductivity.setValue(parameters.ground.conductivity_s_per_m)
            self._coil_enabled.setChecked(parameters.loading_coil_enabled)
            self._coil_offset_field.configure(parameters.loading_coil_offset_m)
            self._coil_inductance.setValue(parameters.loading_coil_inductance_h * 1e6)
            self._coil_resistance.setValue(parameters.loading_coil_resistance_ohm)
            self._coil_q.setValue(self._coil_q_from_resistance())
            self._top_hat_enabled.setChecked(parameters.top_hat_enabled)
            self._top_hat_radius_field.configure(parameters.top_hat_radius_m)
            if parameters.top_hat_wire_count > 0:
                self._top_hat_wire_count.setValue(parameters.top_hat_wire_count)
        finally:
            self._updating = False
        self._update_ground_controls()
        self._update_radial_controls()
        self._update_coil_controls()
        self._update_top_hat_controls()
        self._radial_presets.sync_selection()
        self._update_geometry()

    def set_frequency_hz(self, frequency_hz: float) -> None:
        self._frequency.setValue(frequency_hz / 1_000_000.0)

    def _update_geometry(self) -> None:
        try:
            parameters = self.parameters()
        except (ValueError, TypeError):
            self._geometry.setText("")
            return
        unit = self._translator.t(length_unit_key(self._unit_system))
        self._geometry.setText(
            self._translator.t(
                "vertical.geometry",
                top=f"{length_from_m(parameters.top_height_m, self._unit_system):.3f}",
                unit=unit,
                count=parameters.radial_count,
            )
        )
        if parameters.loading_coil_enabled:
            coil_offset = length_from_m(
                parameters.loading_coil_offset_m,
                self._unit_system,
            )
            self._coil_summary.setText(
                self._translator.t(
                    "vertical.loading_coil_summary",
                    inductance=f"{parameters.loading_coil_inductance_h * 1e6:.3f}",
                    offset=f"{coil_offset:.3f}",
                    unit=unit,
                    resistance=f"{parameters.loading_coil_resistance_ohm:.3f}",
                )
            )
        else:
            self._coil_summary.setText("")

    def parameters(self) -> VerticalParameters:
        top_hat_enabled = self._top_hat_enabled.isChecked()
        return VerticalParameters(
            frequency_hz=self._frequency.value() * 1_000_000.0,
            height_m=self._height_field.value_m(),
            base_height_m=self._base_height_field.value_m(),
            radial_count=self._radial_count.value(),
            radial_length_m=self._radial_length_field.value_m(),
            radial_angle_deg=self._radial_angle.value(),
            radial_droop_deg=self._radial_droop.value(),
            wire_radius_m=radius_to_m(self._radius.value(), self._unit_system),
            material=self._selected_material(),
            ground=self._ground_model(),
            loading_coil_enabled=self._coil_enabled.isChecked(),
            loading_coil_offset_m=self._coil_offset_field.value_m(),
            loading_coil_inductance_h=self._coil_inductance.value() * 1e-6,
            loading_coil_resistance_ohm=self._coil_resistance.value(),
            top_hat_enabled=top_hat_enabled,
            top_hat_radius_m=(self._top_hat_radius_field.value_m() if top_hat_enabled else 0.0),
            top_hat_wire_count=(self._top_hat_wire_count.value() if top_hat_enabled else 0),
        )
