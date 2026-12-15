# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Inline editor for a phased two-element beam (ZL Special / HB9CV)."""

from __future__ import annotations

import math

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from ...domain.antennas.material_defaults import default_material_for_template
from ...domain.antennas.materials import COPPER, ConductorMaterial
from ...domain.antennas.phased_beam import (
    PHASED_BEAM_DEFAULT_FREQUENCY_HZ,
    PHASED_BEAM_PRESET_ORDER,
    PhasedBeamParameters,
    PhasedBeamPreset,
    PhasedBeamVariant,
    phased_beam_minimum_height_m,
    phased_beam_parameters,
)
from ...domain.antennas.polarization import Polarization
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
    UnitSystem,
    height_bounds,
    length_bounds,
    length_from_m,
    length_unit_key,
    radius_from_m,
    radius_to_m,
)
from .form_i18n import FormLabels, retranslate_combo
from .form_layout import configure_form_layout
from .form_units import LengthField, LengthFieldSpec, apply_radius_units
from .ground_presets import GroundPresetController
from .starting_dimensions import StartingDimensionsState


class PhasedBeamForm(QWidget):
    changed = Signal()

    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parameters: PhasedBeamParameters | None = None,
        parent: QWidget | None = None,
        *,
        display_units: DisplayUnits | None = None,
        preset: PhasedBeamPreset = PhasedBeamPreset.ZL_SPECIAL_10M,
        frequency_hz: float | None = None,
    ) -> None:
        super().__init__(parent)
        self._translator = translator
        self._labels = FormLabels(translator, self, family="phased_beam")
        self._unit_system = unit_system
        self._display_units = display_units or DisplayUnits(
            unit_system,
            LengthPolicy.FIXED,
        )
        self._updating = False
        self._initial_preset = PhasedBeamPreset(preset)
        minimum_length, maximum_length = length_bounds(unit_system)
        minimum_height, maximum_height = height_bounds(unit_system)

        self._frequency = QDoubleSpinBox(self)
        self._frequency.setRange(0.1, 100_000.0)
        self._frequency.setDecimals(6)
        self._frequency.setSuffix(" MHz")
        self._frequency.setValue((frequency_hz or PHASED_BEAM_DEFAULT_FREQUENCY_HZ) / 1_000_000.0)

        self._variant = QComboBox(self)
        self._variant.addItem("", PhasedBeamVariant.ZL_SPECIAL.value)
        self._variant.addItem("", PhasedBeamVariant.HB9CV.value)
        self._retranslate_variant_combo()

        self._preset = QComboBox(self)
        for item in PHASED_BEAM_PRESET_ORDER:
            self._preset.addItem(translator.t(item.label_key), item.value)
        initial_index = self._preset.findData(self._initial_preset.value)
        if initial_index >= 0:
            self._preset.setCurrentIndex(initial_index)
        variant_index = self._variant.findData(self._initial_preset.variant.value)
        if variant_index >= 0:
            self._variant.setCurrentIndex(variant_index)

        def length_spin() -> tuple[QDoubleSpinBox, LengthField]:
            spin = QDoubleSpinBox(self)
            spin.setRange(minimum_length, maximum_length)
            spin.setDecimals(3)
            spin.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
            field = LengthField(
                spin,
                LengthFieldSpec(0.0001, 1_000.0, scale_hint="mm"),
                translator,
                self._display_units,
            )
            return spin, field

        self._forward_length, self._forward_field = length_spin()
        self._rear_length, self._rear_field = length_spin()
        self._spacing, self._spacing_field = length_spin()
        self._phase_line_length, self._phase_line_length_field = length_spin()

        self._height = QDoubleSpinBox(self)
        self._height.setRange(minimum_height, maximum_height)
        self._height.setDecimals(3)
        self._height.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._height_field = LengthField(
            self._height,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )

        self._azimuth = QDoubleSpinBox(self)
        self._azimuth.setRange(0.0, 360.0)
        self._azimuth.setDecimals(1)
        self._azimuth.setSuffix("°")

        self._polarization = QComboBox(self)
        self._polarization.addItem("", Polarization.HORIZONTAL.value)
        self._polarization.addItem("", Polarization.VERTICAL.value)
        self._polarization.setItemText(0, translator.t("orientation.horizontal"))
        self._polarization.setItemText(1, translator.t("orientation.vertical"))

        self._radius = QDoubleSpinBox(self)
        apply_radius_units(translator, unit_system, self._radius)

        self._material = QComboBox(self)
        populate_template_material_combo(
            self._material,
            translator,
            self._initial_preset.variant.value,
        )

        self._ground = QComboBox(self)
        self._ground.addItem("", GroundKind.FREE_SPACE.value)
        self._ground.addItem("", GroundKind.PERFECT.value)
        self._ground.addItem("", GroundKind.FINITE.value)
        self._ground.setItemText(0, translator.t("ground.free_space"))
        self._ground.setItemText(1, translator.t("ground.perfect"))
        self._ground.setItemText(2, translator.t("ground.finite"))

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

        self._phase_line_impedance = QDoubleSpinBox(self)
        self._phase_line_impedance.setRange(1.0, 1_000.0)
        self._phase_line_impedance.setDecimals(1)
        self._phase_line_impedance.setValue(35.0)
        self._phase_line_impedance.setSuffix(" Ω")

        self._phase_line_velocity = QDoubleSpinBox(self)
        self._phase_line_velocity.setRange(0.01, 1.0)
        self._phase_line_velocity.setDecimals(3)
        self._phase_line_velocity.setSingleStep(0.01)
        self._phase_line_velocity.setValue(0.66)

        self._ideal_source_amplitude = QDoubleSpinBox(self)
        self._ideal_source_amplitude.setRange(0.01, 10.0)
        self._ideal_source_amplitude.setDecimals(3)
        self._ideal_source_amplitude.setSingleStep(0.01)
        self._ideal_source_amplitude.setValue(0.92)

        self._ideal_source_phase = QDoubleSpinBox(self)
        self._ideal_source_phase.setRange(-360.0, 360.0)
        self._ideal_source_phase.setDecimals(1)
        self._ideal_source_phase.setSuffix("°")
        self._ideal_source_phase.setValue(-44.0)

        self._starting = QPushButton(translator.t("phased_beam.load_reference"), self)
        self._starting.clicked.connect(self.load_starting_dimensions)
        apply_help(self._starting, translator, "load_reference", family="phased_beam")

        self._geometry = QLabel(self)
        self._geometry.setWordWrap(True)
        self._starting_note = QLabel(self)
        self._starting_note.setWordWrap(True)
        self._starting_note.setVisible(False)
        self._starting_state = StartingDimensionsState(translator, self._starting_note)

        form = QFormLayout()
        configure_form_layout(form)
        form.addRow(self._labels.label("field.frequency"), self._frequency)
        form.addRow(self._labels.label("phased_beam.variant"), self._variant)
        form.addRow(self._labels.label("phased_beam.preset"), self._preset)
        form.addRow(self._starting)
        form.addRow(self._labels.label("phased_beam.forward_length"), self._forward_length)
        form.addRow(self._labels.label("phased_beam.rear_length"), self._rear_length)
        form.addRow(self._labels.label("field.spacing"), self._spacing)
        form.addRow(self._labels.label("field.height"), self._height)
        form.addRow(self._labels.label("field.azimuth"), self._azimuth)
        form.addRow(self._labels.label("field.polarization"), self._polarization)
        form.addRow(self._labels.label("field.wire_radius"), self._radius)
        form.addRow(self._labels.label("field.material"), self._material)
        form.addRow(self._labels.label("field.ground"), self._ground)
        form.addRow(self._labels.label("field.soil_preset"), self._soil)
        form.addRow(self._labels.label("field.permittivity"), self._permittivity)
        form.addRow(self._labels.label("field.conductivity"), self._conductivity)
        form.addRow(
            self._labels.label("phased_beam.phase_line_impedance"),
            self._phase_line_impedance,
        )
        form.addRow(
            self._labels.label("phased_beam.phase_line_velocity_factor"),
            self._phase_line_velocity,
        )
        form.addRow(
            self._labels.label("phased_beam.phase_line_length"),
            self._phase_line_length,
        )
        form.addRow(
            self._labels.label("phased_beam.ideal_source_amplitude"),
            self._ideal_source_amplitude,
        )
        form.addRow(
            self._labels.label("phased_beam.ideal_source_phase"),
            self._ideal_source_phase,
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self._labels.bind_form(form)
        layout.addLayout(form)
        layout.addWidget(self._geometry)
        layout.addWidget(self._starting_note)

        self._frequency.valueChanged.connect(self._frequency_changed)
        for widget in (self._forward_length, self._rear_length, self._spacing):
            widget.valueChanged.connect(self._managed_field_changed)
        for widget in (
            self._height,
            self._azimuth,
            self._radius,
            self._phase_line_impedance,
            self._phase_line_velocity,
            self._phase_line_length,
            self._ideal_source_amplitude,
            self._ideal_source_phase,
            self._permittivity,
            self._conductivity,
        ):
            widget.valueChanged.connect(self._emit_changed)
        self._polarization.currentIndexChanged.connect(self._emit_changed)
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

    def retranslate(self) -> None:
        self._ground_presets.retranslate()
        self._labels.retranslate()
        self._starting.setText(self._translator.t("phased_beam.load_reference"))
        apply_help(self._starting, self._translator, "load_reference", family="phased_beam")
        self._starting_state.retranslate()
        self._retranslate_variant_combo()
        retranslate_combo(
            self._polarization,
            self._translator,
            ("orientation.horizontal", "orientation.vertical"),
        )
        retranslate_combo(
            self._ground,
            self._translator,
            ("ground.free_space", "ground.perfect", "ground.finite"),
        )
        retranslate_material_combo(self._material, self._translator)
        for index, item in enumerate(PHASED_BEAM_PRESET_ORDER):
            self._preset.setItemText(index, self._translator.t(item.label_key))
        self._update_geometry()

    def _retranslate_variant_combo(self) -> None:
        self._variant.setItemText(
            0,
            self._translator.t("phased_beam.variant.zl_special"),
        )
        self._variant.setItemText(1, self._translator.t("phased_beam.variant.hb9cv"))

    def _emit_changed(self, *_args: object) -> None:
        if not self._updating:
            self._update_geometry()
            self.changed.emit()

    def _frequency_changed(self, _value: float) -> None:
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

    def _managed_field_changed(self, *_args: object) -> None:
        if self._updating:
            return
        self._starting_state.mark_non_pristine()
        self._emit_changed()

    def _variant_changed(self, *_args: object) -> None:
        if self._updating:
            return
        variant = self._selected_variant()
        frequency = self._frequency.value() * 1_000_000.0
        candidates = [preset for preset in PHASED_BEAM_PRESET_ORDER if preset.variant is variant]
        preset = min(
            candidates,
            key=lambda item: abs(math.log(item.anchor_frequency_hz / frequency)),
        )
        self._updating = True
        try:
            self._select_preset(preset)
        finally:
            self._updating = False
        self._load_reference_at(
            preset,
            frequency,
            preserve_installation=True,
        )
        self._update_variant_controls()
        self._starting_state.mark_pristine(frequency_mhz=self._frequency.value())
        self.changed.emit()

    def _preset_changed(self, *_args: object) -> None:
        if self._updating:
            return
        preset = self._selected_preset()
        self._updating = True
        try:
            self._select_variant(preset.variant)
        finally:
            self._updating = False
        self._load_reference_at(
            preset,
            preset.anchor_frequency_hz,
            preserve_installation=True,
        )
        self._update_variant_controls()
        self._starting_state.mark_pristine(frequency_mhz=self._frequency.value())
        self.changed.emit()

    def _selected_variant(self) -> PhasedBeamVariant:
        value = self._variant.currentData()
        return PhasedBeamVariant(str(value)) if value is not None else PhasedBeamVariant.ZL_SPECIAL

    def _selected_preset(self) -> PhasedBeamPreset:
        value = self._preset.currentData()
        return PhasedBeamPreset(str(value)) if value is not None else self._initial_preset

    def _select_variant(self, variant: PhasedBeamVariant) -> None:
        index = self._variant.findData(variant.value)
        if index >= 0:
            self._variant.setCurrentIndex(index)

    def _select_preset(self, preset: PhasedBeamPreset) -> None:
        index = self._preset.findData(preset.value)
        if index >= 0:
            self._preset.setCurrentIndex(index)

    def _preset_for_parameters(self, parameters: PhasedBeamParameters) -> PhasedBeamPreset:
        candidates = [
            preset for preset in PHASED_BEAM_PRESET_ORDER if preset.variant is parameters.variant
        ]

        def score(preset: PhasedBeamPreset) -> tuple[float, float]:
            reference = phased_beam_parameters(preset)
            forward_ratio = parameters.forward_length_m / parameters.rear_length_m
            spacing_ratio = parameters.spacing_m / parameters.rear_length_m
            reference_forward_ratio = reference.forward_length_m / reference.rear_length_m
            reference_spacing_ratio = reference.spacing_m / reference.rear_length_m
            shape_error = abs(forward_ratio - reference_forward_ratio) + abs(
                spacing_ratio - reference_spacing_ratio
            )
            frequency_error = abs(math.log(reference.frequency_hz / parameters.frequency_hz))
            return (round(shape_error, 6), frequency_error)

        return min(candidates, key=score)

    def _update_variant_controls(self) -> None:
        zl = self._selected_variant() is PhasedBeamVariant.ZL_SPECIAL
        for widget in (
            self._phase_line_impedance,
            self._phase_line_velocity,
            self._phase_line_length,
        ):
            widget.setEnabled(zl)
        for widget in (self._ideal_source_amplitude, self._ideal_source_phase):
            widget.setEnabled(not zl)

    def mark_starting_dimensions_pristine(self) -> None:
        self._starting_state.mark_pristine()

    def set_frequency_hz(self, frequency_hz: float) -> None:
        self._frequency.setValue(frequency_hz / 1_000_000.0)

    def _ground_changed(self, *_args: object) -> None:
        self._update_ground_controls()
        self._emit_changed()

    def _update_ground_controls(self) -> None:
        finite = self._ground.currentData() == GroundKind.FINITE.value
        self._permittivity.setEnabled(finite)
        self._conductivity.setEnabled(finite)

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

    def _selected_polarization(self) -> Polarization:
        return Polarization(str(self._polarization.currentData()))

    def load_starting_dimensions(self) -> None:
        self._load_reference_at(
            self._selected_preset(),
            self._frequency.value() * 1_000_000.0,
            preserve_installation=True,
        )
        self._starting_state.mark_pristine(frequency_mhz=self._frequency.value())
        self.changed.emit()

    def _load_reference_at(
        self,
        preset: PhasedBeamPreset,
        frequency_hz: float,
        *,
        preserve_installation: bool,
    ) -> None:
        height_m = self._height_field.value_m() if preserve_installation else 10.0
        azimuth = self._azimuth.value() if preserve_installation else 0.0
        polarization = (
            self._selected_polarization() if preserve_installation else Polarization.HORIZONTAL
        )
        minimum_height_m = phased_beam_minimum_height_m(
            preset,
            frequency_hz=frequency_hz,
            polarization=polarization,
        )
        height_m = max(height_m, minimum_height_m + 0.01)
        material = (
            self._selected_material()
            if preserve_installation
            else default_material_for_template(preset.variant.value)
        )
        ground = self._ground_model() if preserve_installation else FREE_SPACE
        parameters = phased_beam_parameters(
            preset,
            frequency_hz=frequency_hz,
            height_m=height_m,
            azimuth_deg=azimuth,
            polarization=polarization,
            material=material,
            ground=ground,
        )
        self._updating = True
        try:
            self.set_parameters(parameters)
        finally:
            self._updating = False
        self._starting_state.mark_pristine()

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
        previous_updating = self._updating
        self._updating = True
        try:
            apply_radius_units(self._translator, unit_system, self._radius)
            for field in (
                self._forward_field,
                self._rear_field,
                self._spacing_field,
                self._height_field,
                self._phase_line_length_field,
            ):
                field.set_display_units(self._display_units)
        finally:
            self._updating = previous_updating
        if parameters is not None:
            self.set_parameters(parameters)
            if was_pristine:
                self.mark_starting_dimensions_pristine()

    def set_parameters(self, parameters: PhasedBeamParameters) -> None:
        self._updating = True
        try:
            self._frequency.setValue(parameters.frequency_hz / 1_000_000.0)
            self._select_variant(parameters.variant)
            self._select_preset(self._preset_for_parameters(parameters))
            self._forward_field.configure(parameters.forward_length_m)
            self._rear_field.configure(parameters.rear_length_m)
            self._spacing_field.configure(parameters.spacing_m)
            self._height_field.configure(parameters.height_m)
            self._azimuth.setValue(parameters.azimuth_deg)
            polarization_index = self._polarization.findData(parameters.polarization.value)
            if polarization_index >= 0:
                self._polarization.setCurrentIndex(polarization_index)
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
            if parameters.phase_line_impedance_ohm is not None:
                self._phase_line_impedance.setValue(parameters.phase_line_impedance_ohm)
            if parameters.phase_line_velocity_factor is not None:
                self._phase_line_velocity.setValue(parameters.phase_line_velocity_factor)
            if parameters.phase_line_length_m is not None:
                self._phase_line_length_field.configure(parameters.phase_line_length_m)
            else:
                self._phase_line_length_field.configure(parameters.spacing_m)
            self._ideal_source_amplitude.setValue(parameters.ideal_source_amplitude_ratio)
            self._ideal_source_phase.setValue(parameters.ideal_source_phase_deg)
        finally:
            self._updating = False
        self._starting_state.mark_non_pristine()
        self._update_ground_controls()
        self._update_variant_controls()
        self._update_geometry()

    def parameters(self) -> PhasedBeamParameters:
        variant = self._selected_variant()
        is_zl = variant is PhasedBeamVariant.ZL_SPECIAL
        return PhasedBeamParameters(
            variant=variant,
            frequency_hz=self._frequency.value() * 1_000_000.0,
            forward_length_m=self._forward_field.value_m(),
            rear_length_m=self._rear_field.value_m(),
            spacing_m=self._spacing_field.value_m(),
            wire_radius_m=radius_to_m(self._radius.value(), self._unit_system),
            height_m=self._height_field.value_m(),
            azimuth_deg=self._azimuth.value(),
            polarization=self._selected_polarization(),
            phase_line_impedance_ohm=(self._phase_line_impedance.value() if is_zl else None),
            phase_line_velocity_factor=(self._phase_line_velocity.value() if is_zl else None),
            phase_line_length_m=(self._phase_line_length_field.value_m() if is_zl else None),
            ideal_source_amplitude_ratio=self._ideal_source_amplitude.value(),
            ideal_source_phase_deg=self._ideal_source_phase.value(),
            material=self._selected_material(),
            ground=self._ground_model(),
        )

    def _update_geometry(self) -> None:
        try:
            parameters = self.parameters()
        except (ValueError, TypeError):
            self._geometry.setText("")
            return
        unit = self._translator.t(length_unit_key(self._unit_system))
        self._geometry.setText(
            self._translator.t(
                "phased_beam.geometry",
                variant=parameters.template_name,
                forward=f"{length_from_m(parameters.forward_length_m, self._unit_system):.3f}",
                rear=f"{length_from_m(parameters.rear_length_m, self._unit_system):.3f}",
                spacing=f"{length_from_m(parameters.spacing_m, self._unit_system):.3f}",
                height=f"{length_from_m(parameters.height_m, self._unit_system):.3f}",
                unit=unit,
            )
        )
