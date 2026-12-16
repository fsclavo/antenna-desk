# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Inline editor for eggbeater and turnstile circular/omni antennas."""

from __future__ import annotations

import math

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QLabel,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from ...domain.antennas.eggbeater import (
    EGGBEATER_PRESET_ORDER,
    MAX_REFLECTOR_RADIALS,
    MIN_REFLECTOR_RADIALS,
    EggbeaterParameters,
    EggbeaterPreset,
    EggbeaterVariant,
    eggbeater_parameters,
)
from ...domain.antennas.material_defaults import default_material_for_template
from ...domain.antennas.materials import COPPER, ConductorMaterial
from ...domain.environment.ground import FREE_SPACE, GroundKind, GroundModel
from ..help import apply_help
from ..i18n import Translator
from ..material_combo import (
    populate_template_material_combo,
    retranslate_material_combo,
)
from ..units import (
    DisplayUnits,
    LengthPolicy,
    LengthUnit,
    UnitSystem,
    length_bounds,
    length_from_m,
    length_unit_key,
    radius_from_m,
    radius_to_m,
)
from .form_i18n import FormLabels, retranslate_combo
from .form_units import LengthField, LengthFieldSpec, apply_radius_units
from .ground_presets import GroundPresetController
from .starting_dimensions import StartingDimensionsState


class EggbeaterForm(QWidget):
    changed = Signal()

    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parameters: EggbeaterParameters | None = None,
        parent: QWidget | None = None,
        *,
        display_units: DisplayUnits | None = None,
        preset: EggbeaterPreset = EggbeaterPreset.EGGBEATER_70CM_M2,
        frequency_hz: float | None = None,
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
        self._initial_preset = EggbeaterPreset(preset)
        self._frequency_hz = frequency_hz
        minimum_length, maximum_length = length_bounds(unit_system)

        def length_spin(
            scale_hint: LengthUnit = "m",
        ) -> tuple[QDoubleSpinBox, LengthField]:
            spin = QDoubleSpinBox(self)
            spin.setRange(minimum_length, maximum_length)
            spin.setDecimals(3)
            spin.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
            field = LengthField(
                spin,
                LengthFieldSpec(0.0001, 1_000.0, scale_hint=scale_hint),
                translator,
                self._display_units,
            )
            return spin, field

        self._frequency = QDoubleSpinBox(self)
        self._frequency.setRange(0.1, 100_000.0)
        self._frequency.setDecimals(6)
        self._frequency.setSuffix(" MHz")
        self._frequency.setValue(
            (frequency_hz or self._initial_preset.anchor_frequency_hz) / 1_000_000.0
        )

        self._variant = QComboBox(self)
        for variant in EggbeaterVariant:
            self._variant.addItem(translator.t(variant.label_key), variant.value)
        variant_index = self._variant.findData(self._initial_preset.variant.value)
        if variant_index >= 0:
            self._variant.setCurrentIndex(variant_index)

        self._preset = QComboBox(self)
        for item in EGGBEATER_PRESET_ORDER:
            self._preset.addItem(translator.t(item.label_key), item.value)
        preset_index = self._preset.findData(self._initial_preset.value)
        if preset_index >= 0:
            self._preset.setCurrentIndex(preset_index)

        self._height, self._height_field = length_spin("m")
        self._loop_length, self._loop_length_field = length_spin("m")
        self._crossing_separation, self._crossing_separation_field = length_spin("mm")
        self._reflector_radial_length, self._reflector_radial_length_field = length_spin("m")
        self._reflector_spacing, self._reflector_spacing_field = length_spin("mm")

        self._reflector_enabled = QCheckBox(self)
        self._reflector_radial_count = QSpinBox(self)
        self._reflector_radial_count.setRange(MIN_REFLECTOR_RADIALS, MAX_REFLECTOR_RADIALS)
        self._reflector_radial_count.setValue(8)

        self._reflector_azimuth = QDoubleSpinBox(self)
        self._reflector_azimuth.setRange(0.0, 360.0)
        self._reflector_azimuth.setDecimals(1)
        self._reflector_azimuth.setSuffix("°")
        self._reflector_azimuth.setValue(22.5)

        self._reflector_radius = QDoubleSpinBox(self)
        apply_radius_units(translator, unit_system, self._reflector_radius)
        self._reflector_radius.setValue(radius_from_m(0.003175, unit_system))

        self._ideal_source_amplitude = QDoubleSpinBox(self)
        self._ideal_source_amplitude.setRange(0.05, 10.0)
        self._ideal_source_amplitude.setDecimals(3)
        self._ideal_source_amplitude.setValue(1.0)

        self._ideal_source_phase = QDoubleSpinBox(self)
        self._ideal_source_phase.setRange(-360.0, 360.0)
        self._ideal_source_phase.setDecimals(1)
        self._ideal_source_phase.setSuffix("°")
        self._ideal_source_phase.setValue(-90.0)

        self._dipole_length, self._dipole_length_field = length_spin("m")

        self._phase_line_impedance = QDoubleSpinBox(self)
        self._phase_line_impedance.setRange(1.0, 1_000.0)
        self._phase_line_impedance.setDecimals(1)
        self._phase_line_impedance.setSuffix(" Ω")
        self._phase_line_impedance.setValue(70.0)

        self._phase_line_velocity_factor = QDoubleSpinBox(self)
        self._phase_line_velocity_factor.setRange(0.10, 1.00)
        self._phase_line_velocity_factor.setDecimals(3)
        self._phase_line_velocity_factor.setSingleStep(0.01)
        self._phase_line_velocity_factor.setValue(1.0)

        self._phase_line_electrical_length = QDoubleSpinBox(self)
        self._phase_line_electrical_length.setRange(1.0, 359.0)
        self._phase_line_electrical_length.setDecimals(1)
        self._phase_line_electrical_length.setSuffix("°")
        self._phase_line_electrical_length.setValue(90.0)

        self._azimuth = QDoubleSpinBox(self)
        self._azimuth.setRange(0.0, 360.0)
        self._azimuth.setDecimals(1)
        self._azimuth.setSuffix("°")

        self._radius = QDoubleSpinBox(self)
        apply_radius_units(translator, unit_system, self._radius)

        self._material = QComboBox(self)
        populate_template_material_combo(self._material, translator, "eggbeater")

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

        self._starting = QPushButton(self)
        self._starting.clicked.connect(self.load_starting_dimensions)

        self._geometry = QLabel(self)
        self._geometry.setWordWrap(True)
        self._starting_note = QLabel(self)
        self._starting_note.setWordWrap(True)
        self._starting_note.setVisible(False)
        self._starting_state = StartingDimensionsState(translator, self._starting_note)

        form = QFormLayout()
        self._row_widgets: dict[str, tuple[QLabel, QWidget]] = {}
        self._groups: dict[str, list[tuple[QLabel, QWidget]]] = {
            "eggbeater": [],
            "reflector": [],
            "turnstile": [],
        }

        def add_row(
            key: str,
            widget: QWidget,
            *,
            group: str | None = None,
        ) -> None:
            label = self._labels.label(key, widget)
            form.addRow(label, widget)
            self._row_widgets[key] = (label, widget)
            if group is not None:
                self._groups[group].append((label, widget))

        add_row("field.frequency", self._frequency)
        add_row("eggbeater.variant", self._variant)
        add_row("eggbeater.preset", self._preset)
        add_row("eggbeater.height", self._height)
        add_row("eggbeater.loop_circumference", self._loop_length, group="eggbeater")
        add_row("eggbeater.reflector_enabled", self._reflector_enabled, group="reflector")
        add_row(
            "eggbeater.reflector_radial_count",
            self._reflector_radial_count,
            group="reflector",
        )
        add_row(
            "eggbeater.reflector_radial_length",
            self._reflector_radial_length,
            group="reflector",
        )
        add_row("eggbeater.reflector_spacing", self._reflector_spacing, group="reflector")
        add_row(
            "eggbeater.reflector_wire_radius",
            self._reflector_radius,
            group="reflector",
        )
        add_row(
            "eggbeater.reflector_azimuth",
            self._reflector_azimuth,
            group="reflector",
        )
        add_row("eggbeater.crossing_separation", self._crossing_separation)
        add_row(
            "eggbeater.ideal_source_amplitude",
            self._ideal_source_amplitude,
            group="eggbeater",
        )
        add_row(
            "eggbeater.ideal_source_phase",
            self._ideal_source_phase,
            group="eggbeater",
        )
        add_row("eggbeater.dipole_length", self._dipole_length, group="turnstile")
        add_row(
            "eggbeater.phase_line_impedance",
            self._phase_line_impedance,
            group="turnstile",
        )
        add_row(
            "eggbeater.phase_line_velocity_factor",
            self._phase_line_velocity_factor,
            group="turnstile",
        )
        add_row(
            "eggbeater.phase_line_electrical_length",
            self._phase_line_electrical_length,
            group="turnstile",
        )
        add_row("field.azimuth", self._azimuth)
        add_row("field.wire_radius", self._radius)
        add_row("field.material", self._material)
        add_row("field.ground", self._ground)
        add_row("field.soil_preset", self._soil)
        add_row("field.permittivity", self._permittivity)
        add_row("field.conductivity", self._conductivity)
        form.insertRow(3, self._starting)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self._labels.bind_form(form)
        layout.addLayout(form)
        layout.addWidget(self._geometry)
        layout.addWidget(self._starting_note)

        self._retranslate_buttons()

        self._frequency.valueChanged.connect(self._frequency_changed)
        for widget in (self._height, self._loop_length, self._dipole_length):
            widget.valueChanged.connect(self._managed_field_changed)
        self._reflector_radial_count.valueChanged.connect(self._emit_changed)
        for widget in (
            self._crossing_separation,
            self._reflector_radial_length,
            self._reflector_spacing,
            self._reflector_azimuth,
            self._ideal_source_amplitude,
            self._ideal_source_phase,
            self._phase_line_impedance,
            self._phase_line_velocity_factor,
            self._phase_line_electrical_length,
            self._azimuth,
            self._radius,
            self._reflector_radius,
            self._permittivity,
            self._conductivity,
        ):
            widget.valueChanged.connect(self._emit_changed)
        self._reflector_enabled.toggled.connect(self._reflector_toggled)
        self._material.currentIndexChanged.connect(self._emit_changed)
        self._ground.currentIndexChanged.connect(self._ground_changed)
        self._variant.currentIndexChanged.connect(self._variant_changed)
        self._preset.currentIndexChanged.connect(self._preset_changed)

        if parameters is not None:
            self.set_parameters(parameters)
        else:
            self._load_reference_at(
                self._initial_preset,
                self._frequency.value() * 1_000_000.0,
                preserve_installation=False,
            )
            self._starting_state.mark_pristine()
        self._update_ground_controls()
        self._update_variant_controls()
        self._update_geometry()

    def _retranslate_buttons(self) -> None:
        self._starting.setText(self._translator.t("eggbeater.load_reference"))
        apply_help(
            self._starting,
            self._translator,
            "eggbeater.load_reference",
        )

    def retranslate(self) -> None:
        self._ground_presets.retranslate()
        self._labels.retranslate()
        self._retranslate_buttons()
        self._starting_state.retranslate()
        retranslate_material_combo(self._material, self._translator)
        retranslate_combo(
            self._ground,
            self._translator,
            ("ground.free_space", "ground.perfect", "ground.finite"),
        )
        for index, variant in enumerate(EggbeaterVariant):
            self._variant.setItemText(index, self._translator.t(variant.label_key))
        for index, item in enumerate(EGGBEATER_PRESET_ORDER):
            self._preset.setItemText(index, self._translator.t(item.label_key))
        self._update_geometry()

    def _emit_changed(self, *_args: object) -> None:
        if not self._updating:
            self._update_geometry()
            self.changed.emit()

    def _managed_field_changed(self, *_args: object) -> None:
        if self._updating:
            return
        self._starting_state.mark_non_pristine()
        self._update_geometry()
        self.changed.emit()

    def _frequency_changed(self, *_args: object) -> None:
        if self._updating:
            return
        if self._starting_state.pristine:
            try:
                self.load_starting_dimensions()
            except (ValueError, TypeError):
                self._starting_state.show_stale(self._frequency.value())
                self._emit_changed()
            return
        self._starting_state.show_stale(self._frequency.value())
        self._emit_changed()

    def _reflector_toggled(self, *_args: object) -> None:
        self._update_variant_controls()
        self._emit_changed()

    def _ground_changed(self, *_args: object) -> None:
        self._update_ground_controls()
        self._emit_changed()

    def _update_ground_controls(self) -> None:
        finite = self._ground.currentData() == GroundKind.FINITE.value
        self._permittivity.setEnabled(finite)
        self._conductivity.setEnabled(finite)

    def _update_variant_controls(self) -> None:
        variant = self._selected_variant()
        eggbeater = variant is EggbeaterVariant.EGGBEATER
        for label, widget in self._groups["eggbeater"]:
            label.setVisible(eggbeater)
            widget.setVisible(eggbeater)
        for label, widget in self._groups["turnstile"]:
            label.setVisible(not eggbeater)
            widget.setVisible(not eggbeater)
        reflector_visible = eggbeater
        for label, widget in self._groups["reflector"]:
            label.setVisible(reflector_visible)
            widget.setVisible(reflector_visible)
        enabled = eggbeater and self._reflector_enabled.isChecked()
        for widget in (
            self._reflector_radial_count,
            self._reflector_radial_length,
            self._reflector_spacing,
            self._reflector_radius,
            self._reflector_azimuth,
        ):
            widget.setEnabled(enabled)

    def _selected_variant(self) -> EggbeaterVariant:
        value = self._variant.currentData()
        return EggbeaterVariant(str(value)) if value is not None else self._initial_preset.variant

    def _selected_preset(self) -> EggbeaterPreset:
        value = self._preset.currentData()
        return EggbeaterPreset(str(value)) if value is not None else self._initial_preset

    def _select_variant(self, variant: EggbeaterVariant) -> None:
        index = self._variant.findData(variant.value)
        if index >= 0:
            self._variant.setCurrentIndex(index)

    def _select_preset(self, preset: EggbeaterPreset) -> None:
        index = self._preset.findData(preset.value)
        if index >= 0:
            self._preset.setCurrentIndex(index)

    def _preset_for_variant(self, variant: EggbeaterVariant) -> EggbeaterPreset:
        if variant is EggbeaterVariant.TURNSTILE:
            return EggbeaterPreset.TURNSTILE_6M_CEBIK
        frequency = self._frequency.value() * 1_000_000.0
        if frequency <= 250_000_000.0:
            return EggbeaterPreset.EGGBEATER_2M_M2
        return EggbeaterPreset.EGGBEATER_70CM_M2

    def _variant_changed(self, *_args: object) -> None:
        if self._updating:
            return
        variant = self._selected_variant()
        preset = self._preset_for_variant(variant)
        frequency_hz = self._frequency.value() * 1_000_000.0
        self._updating = True
        try:
            self._select_preset(preset)
        finally:
            self._updating = False
        self._load_reference_at(
            preset,
            frequency_hz,
            preserve_installation=True,
        )
        self._update_variant_controls()
        self._starting_state.mark_pristine(frequency_mhz=self._frequency.value())
        self.changed.emit()

    def _preset_changed(self, *_args: object) -> None:
        if self._updating:
            return
        preset = self._selected_preset()
        frequency_hz = preset.anchor_frequency_hz
        self._updating = True
        try:
            self._frequency.setValue(frequency_hz / 1_000_000.0)
            self._select_variant(preset.variant)
        finally:
            self._updating = False
        self._load_reference_at(
            preset,
            frequency_hz,
            preserve_installation=True,
        )
        self._update_variant_controls()
        self._starting_state.mark_pristine(frequency_mhz=self._frequency.value())
        self.changed.emit()

    def _preset_for_parameters(
        self,
        parameters: EggbeaterParameters,
    ) -> EggbeaterPreset:
        candidates = [
            preset for preset in EGGBEATER_PRESET_ORDER if preset.variant is parameters.variant
        ]
        if len(candidates) == 1:
            return candidates[0]

        def score(preset: EggbeaterPreset) -> float:
            reference = eggbeater_parameters(preset)
            if parameters.is_eggbeater:
                geometry = abs(
                    math.log(
                        max(parameters.loop_circumference_m, 1e-9)
                        / max(reference.loop_circumference_m, 1e-9)
                    )
                )
            else:
                geometry = abs(
                    math.log(
                        max(parameters.dipole_length_m, 1e-9) / max(reference.dipole_length_m, 1e-9)
                    )
                )
            frequency = abs(
                math.log(max(parameters.frequency_hz, 1e-9) / max(reference.frequency_hz, 1e-9))
            )
            return round(geometry + frequency, 6)

        return min(candidates, key=score)

    def mark_starting_dimensions_pristine(self) -> None:
        self._starting_state.mark_pristine()

    def set_frequency_hz(self, frequency_hz: float) -> None:
        self._frequency.setValue(frequency_hz / 1_000_000.0)

    def load_starting_dimensions(self) -> None:
        preset = self._selected_preset()
        frequency_hz = self._frequency.value() * 1_000_000.0
        self._load_reference_at(
            preset,
            frequency_hz,
            preserve_installation=True,
        )
        self._update_variant_controls()
        self._starting_state.mark_pristine(frequency_mhz=self._frequency.value())
        self.changed.emit()

    def _ground_model(self) -> GroundModel:
        kind = self._ground.currentData()
        if kind == GroundKind.FREE_SPACE.value:
            return FREE_SPACE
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

    def _load_reference_at(
        self,
        preset: EggbeaterPreset,
        frequency_hz: float,
        *,
        preserve_installation: bool,
    ) -> None:
        azimuth_deg = self._azimuth.value() if preserve_installation else 0.0
        wire_radius_m = (
            radius_to_m(self._radius.value(), self._unit_system) if preserve_installation else None
        )
        material = (
            self._selected_material()
            if preserve_installation
            else default_material_for_template("eggbeater")
        )
        ground = self._ground_model()
        parameters = eggbeater_parameters(
            preset,
            frequency_hz=frequency_hz,
            azimuth_deg=azimuth_deg,
            wire_radius_m=wire_radius_m,
            material=material,
            ground=ground,
        )
        self._updating = True
        try:
            self.set_parameters(parameters)
            if not preserve_installation:
                self._ground.setCurrentIndex(self._ground.findData(GroundKind.FINITE.value))
                self._permittivity.setValue(13.0)
                self._conductivity.setValue(0.005)
        finally:
            self._updating = False
        self._starting_state.mark_pristine()

    def set_parameters(self, parameters: EggbeaterParameters) -> None:
        self._updating = True
        try:
            self._frequency.setValue(parameters.frequency_hz / 1_000_000.0)
            self._select_variant(parameters.variant)
            self._select_preset(self._preset_for_parameters(parameters))
            self._height_field.configure(parameters.height_m)
            self._loop_length_field.configure(parameters.loop_circumference_m)
            self._dipole_length_field.configure(parameters.dipole_length_m)
            self._crossing_separation_field.configure(parameters.crossing_separation_m)
            self._reflector_enabled.setChecked(parameters.reflector_enabled)
            self._reflector_radial_count.setValue(parameters.reflector_radial_count)
            self._reflector_radial_length_field.configure(parameters.reflector_radial_length_m)
            self._reflector_spacing_field.configure(parameters.reflector_spacing_m)
            self._reflector_radius.setValue(
                radius_from_m(parameters.reflector_wire_radius_m, self._unit_system)
            )
            self._reflector_azimuth.setValue(parameters.reflector_azimuth_deg)
            self._ideal_source_amplitude.setValue(parameters.ideal_source_amplitude_ratio)
            self._ideal_source_phase.setValue(parameters.ideal_source_phase_deg)
            self._phase_line_impedance.setValue(parameters.phase_line_impedance_ohm)
            self._phase_line_velocity_factor.setValue(parameters.phase_line_velocity_factor)
            self._phase_line_electrical_length.setValue(parameters.phase_line_electrical_length_deg)
            self._azimuth.setValue(parameters.azimuth_deg)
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
        finally:
            self._updating = False
        self._starting_state.mark_non_pristine()
        self._update_ground_controls()
        self._update_variant_controls()
        self._update_geometry()

    def parameters(self) -> EggbeaterParameters:
        variant = self._selected_variant()
        reflector_enabled = (
            self._reflector_enabled.isChecked() if variant is EggbeaterVariant.EGGBEATER else False
        )
        return EggbeaterParameters(
            frequency_hz=self._frequency.value() * 1_000_000.0,
            variant=variant,
            height_m=self._height_field.value_m(),
            azimuth_deg=self._azimuth.value(),
            loop_circumference_m=self._loop_length_field.value_m(),
            reflector_enabled=reflector_enabled,
            reflector_radial_count=self._reflector_radial_count.value(),
            reflector_radial_length_m=self._reflector_radial_length_field.value_m(),
            reflector_spacing_m=self._reflector_spacing_field.value_m(),
            reflector_wire_radius_m=radius_to_m(
                self._reflector_radius.value(),
                self._unit_system,
            ),
            reflector_azimuth_deg=self._reflector_azimuth.value(),
            dipole_length_m=self._dipole_length_field.value_m(),
            phase_line_impedance_ohm=self._phase_line_impedance.value(),
            phase_line_velocity_factor=self._phase_line_velocity_factor.value(),
            phase_line_electrical_length_deg=self._phase_line_electrical_length.value(),
            crossing_separation_m=self._crossing_separation_field.value_m(),
            ideal_source_amplitude_ratio=self._ideal_source_amplitude.value(),
            ideal_source_phase_deg=self._ideal_source_phase.value(),
            wire_radius_m=radius_to_m(self._radius.value(), self._unit_system),
            material=self._selected_material(),
            ground=self._ground_model(),
        )

    def set_unit_system(self, unit_system: UnitSystem) -> None:
        if unit_system is self._unit_system:
            return
        was_pristine = self._starting_state.pristine
        try:
            parameters = self.parameters()
        except (ValueError, TypeError):
            parameters = None
        self._unit_system = unit_system
        self._display_units = DisplayUnits(
            unit_system,
            self._display_units.length_policy,
        )
        apply_radius_units(self._translator, unit_system, self._radius)
        apply_radius_units(
            self._translator,
            unit_system,
            self._reflector_radius,
        )
        for field in (
            self._height_field,
            self._loop_length_field,
            self._crossing_separation_field,
            self._reflector_radial_length_field,
            self._reflector_spacing_field,
            self._dipole_length_field,
        ):
            field.set_display_units(self._display_units)
        if parameters is not None:
            self.set_parameters(parameters)
            if was_pristine:
                self.mark_starting_dimensions_pristine()

    def _update_geometry(self) -> None:
        try:
            parameters = self.parameters()
        except (ValueError, TypeError):
            self._geometry.setText("")
            return
        unit = self._translator.t(length_unit_key(self._unit_system))
        if parameters.is_eggbeater:
            detail = self._translator.t(
                "eggbeater.geometry_eggbeater",
                loop=f"{length_from_m(parameters.loop_circumference_m, self._unit_system):.3f}",
                diameter=f"{length_from_m(parameters.loop_diameter_m, self._unit_system):.3f}",
                radials=parameters.radial_count,
                unit=unit,
            )
        else:
            detail = self._translator.t(
                "eggbeater.geometry_turnstile",
                dipole=f"{length_from_m(parameters.dipole_length_m, self._unit_system):.3f}",
                phase=f"{parameters.phase_line_electrical_length_deg:g}",
                unit=unit,
            )
        self._geometry.setText(
            self._translator.t(
                "eggbeater.geometry",
                variant=self._translator.t(parameters.variant.label_key),
                frequency=f"{parameters.frequency_hz / 1_000_000.0:.3f}",
                height=f"{length_from_m(parameters.height_m, self._unit_system):.3f}",
                unit=unit,
                detail=detail,
            )
        )
