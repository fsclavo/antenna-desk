# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Inline editor for K9AY, Flag, and Pennant terminated receiving loops."""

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
from ...domain.antennas.terminated_loop import (
    TERMINATED_LOOP_PRESET_ORDER,
    TerminatedLoopParameters,
    TerminatedLoopPreset,
    TerminatedLoopVariant,
    terminated_loop_parameters,
)
from ...domain.antennas.transformer import format_impedance_ratio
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


class TerminatedLoopForm(QWidget):
    changed = Signal()

    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parameters: TerminatedLoopParameters | None = None,
        parent: QWidget | None = None,
        *,
        display_units: DisplayUnits | None = None,
        preset: TerminatedLoopPreset = TerminatedLoopPreset.K9AY_160M,
        frequency_hz: float | None = None,
    ) -> None:
        super().__init__(parent)
        self._translator = translator
        self._labels = FormLabels(translator, self, family="terminated_loop")
        self._unit_system = unit_system
        self._display_units = display_units or DisplayUnits(
            unit_system,
            LengthPolicy.FIXED,
        )
        self._updating = False
        self._initial_preset = TerminatedLoopPreset(preset)
        minimum_length, maximum_length = length_bounds(unit_system)

        self._frequency = QDoubleSpinBox(self)
        self._frequency.setRange(0.1, 100_000.0)
        self._frequency.setDecimals(6)
        self._frequency.setSuffix(" MHz")
        self._frequency.setValue(
            (frequency_hz or self._initial_preset.anchor_frequency_hz) / 1_000_000.0
        )

        self._variant = QComboBox(self)
        for variant in TerminatedLoopVariant:
            self._variant.addItem("", variant.value)
        self._retranslate_variant_combo()
        variant_index = self._variant.findData(self._initial_preset.variant.value)
        if variant_index >= 0:
            self._variant.setCurrentIndex(variant_index)

        self._preset = QComboBox(self)
        for item in TERMINATED_LOOP_PRESET_ORDER:
            self._preset.addItem(translator.t(item.label_key), item.value)
        preset_index = self._preset.findData(self._initial_preset.value)
        if preset_index >= 0:
            self._preset.setCurrentIndex(preset_index)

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

        self._width, self._width_field = length_spin()
        self._bottom_height, self._bottom_height_field = length_spin()
        self._top_height, self._top_height_field = length_spin()
        self._side_height, self._side_height_field = length_spin()

        self._termination_resistance = QDoubleSpinBox(self)
        self._termination_resistance.setRange(1.0, 100_000.0)
        self._termination_resistance.setDecimals(1)
        self._termination_resistance.setSingleStep(10.0)
        self._termination_resistance.setSuffix(" Ω")

        self._termination_reactance = QDoubleSpinBox(self)
        self._termination_reactance.setRange(-100_000.0, 100_000.0)
        self._termination_reactance.setDecimals(1)
        self._termination_reactance.setSingleStep(1.0)
        self._termination_reactance.setSuffix(" Ω")
        self._termination_reactance.setValue(0.0)

        self._transformer = QDoubleSpinBox(self)
        self._transformer.setRange(1.0, 10_000.0)
        self._transformer.setDecimals(1)
        self._transformer.setSuffix(":1")

        self._azimuth = QDoubleSpinBox(self)
        self._azimuth.setRange(0.0, 360.0)
        self._azimuth.setDecimals(1)
        self._azimuth.setSuffix("°")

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

        self._starting = QPushButton(translator.t("terminated_loop.load_reference"), self)
        self._starting.clicked.connect(self.load_starting_dimensions)
        apply_help(
            self._starting,
            translator,
            "load_reference",
            family="terminated_loop",
        )

        self._geometry = QLabel(self)
        self._geometry.setWordWrap(True)
        self._starting_note = QLabel(self)
        self._starting_note.setWordWrap(True)
        self._starting_note.setVisible(False)
        self._starting_state = StartingDimensionsState(translator, self._starting_note)

        form = QFormLayout()
        form.addRow(self._labels.label("field.frequency"), self._frequency)
        form.addRow(self._labels.label("terminated_loop.variant"), self._variant)
        form.addRow(self._labels.label("terminated_loop.preset"), self._preset)
        form.addRow(self._starting)
        form.addRow(self._labels.label("terminated_loop.width"), self._width)
        form.addRow(
            self._labels.label("terminated_loop.bottom_height"),
            self._bottom_height,
        )
        form.addRow(
            self._labels.label("terminated_loop.top_height"),
            self._top_height,
        )
        form.addRow(
            self._labels.label("terminated_loop.side_height"),
            self._side_height,
        )
        form.addRow(
            self._labels.label("terminated_loop.termination_resistance"),
            self._termination_resistance,
        )
        form.addRow(
            self._labels.label("terminated_loop.termination_reactance"),
            self._termination_reactance,
        )
        form.addRow(
            self._labels.label("terminated_loop.transformer_ratio"),
            self._transformer,
        )
        form.addRow(self._labels.label("field.azimuth"), self._azimuth)
        form.addRow(self._labels.label("field.wire_radius"), self._radius)
        form.addRow(self._labels.label("field.material"), self._material)
        form.addRow(self._labels.label("field.ground"), self._ground)
        form.addRow(self._labels.label("field.soil_preset"), self._soil)
        form.addRow(self._labels.label("field.permittivity"), self._permittivity)
        form.addRow(self._labels.label("field.conductivity"), self._conductivity)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self._labels.bind_form(form)
        layout.addLayout(form)
        layout.addWidget(self._geometry)
        layout.addWidget(self._starting_note)

        self._frequency.valueChanged.connect(self._frequency_changed)
        for widget in (
            self._width,
            self._top_height,
            self._side_height,
            self._termination_resistance,
        ):
            widget.valueChanged.connect(self._managed_field_changed)
        self._bottom_height.valueChanged.connect(self._installation_field_changed)
        for widget in (
            self._termination_reactance,
            self._transformer,
            self._azimuth,
            self._radius,
            self._permittivity,
            self._conductivity,
        ):
            widget.valueChanged.connect(self._emit_changed)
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
        self._starting.setText(self._translator.t("terminated_loop.load_reference"))
        apply_help(
            self._starting,
            self._translator,
            "load_reference",
            family="terminated_loop",
        )
        self._starting_state.retranslate()
        self._retranslate_variant_combo()
        retranslate_combo(
            self._ground,
            self._translator,
            ("ground.free_space", "ground.perfect", "ground.finite"),
        )
        retranslate_material_combo(self._material, self._translator)
        for index, item in enumerate(TERMINATED_LOOP_PRESET_ORDER):
            self._preset.setItemText(index, self._translator.t(item.label_key))
        self._update_geometry()

    def _retranslate_variant_combo(self) -> None:
        for index in range(self._variant.count()):
            variant = TerminatedLoopVariant(str(self._variant.itemData(index)))
            self._variant.setItemText(
                index,
                self._translator.t(f"terminated_loop.variant.{variant.value}"),
            )

    def _emit_changed(self, *_args: object) -> None:
        if not self._updating:
            self._update_geometry()
            self.changed.emit()

    def _installation_field_changed(self, *_args: object) -> None:
        self._emit_changed()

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
        candidates = [
            preset for preset in TERMINATED_LOOP_PRESET_ORDER if preset.variant is variant
        ]
        preset = min(
            candidates,
            key=lambda item: (
                abs(math.log(item.anchor_frequency_hz / frequency)) if frequency > 0.0 else 0.0
            ),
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
            variant_changed=True,
        )
        self._update_variant_controls()
        self._starting_state.mark_pristine(frequency_mhz=self._frequency.value())
        self.changed.emit()

    def _preset_changed(self, *_args: object) -> None:
        if self._updating:
            return
        preset = self._selected_preset()
        variant_changed = preset.variant is not self._selected_variant()
        self._updating = True
        try:
            self._select_variant(preset.variant)
        finally:
            self._updating = False
        self._load_reference_at(
            preset,
            preset.anchor_frequency_hz,
            preserve_installation=True,
            variant_changed=variant_changed,
        )
        self._update_variant_controls()
        self._starting_state.mark_pristine(frequency_mhz=self._frequency.value())
        self.changed.emit()

    def _selected_variant(self) -> TerminatedLoopVariant:
        value = self._variant.currentData()
        return (
            TerminatedLoopVariant(str(value)) if value is not None else self._initial_preset.variant
        )

    def _selected_preset(self) -> TerminatedLoopPreset:
        value = self._preset.currentData()
        return TerminatedLoopPreset(str(value)) if value is not None else self._initial_preset

    def _select_variant(self, variant: TerminatedLoopVariant) -> None:
        index = self._variant.findData(variant.value)
        if index >= 0:
            self._variant.setCurrentIndex(index)

    def _select_preset(self, preset: TerminatedLoopPreset) -> None:
        index = self._preset.findData(preset.value)
        if index >= 0:
            self._preset.setCurrentIndex(index)

    def _preset_for_parameters(
        self,
        parameters: TerminatedLoopParameters,
    ) -> TerminatedLoopPreset:
        candidates = [
            preset
            for preset in TERMINATED_LOOP_PRESET_ORDER
            if preset.variant is parameters.variant
        ]
        if len(candidates) == 1:
            return candidates[0]

        def score(preset: TerminatedLoopPreset) -> tuple[float, float]:
            reference = terminated_loop_parameters(preset)
            geometry_error = abs(
                math.log(max(parameters.width_m, 1e-9) / max(reference.width_m, 1e-9))
            ) + abs(
                math.log(
                    max(parameters.vertical_height_m, 1e-9) / max(reference.vertical_height_m, 1e-9)
                )
            )
            frequency_error = abs(math.log(reference.frequency_hz / parameters.frequency_hz))
            termination_error = abs(
                parameters.termination_resistance_ohm - reference.termination_resistance_ohm
            ) / max(reference.termination_resistance_ohm, 1.0)
            return (round(geometry_error, 6), frequency_error + termination_error)

        return min(candidates, key=score)

    def _k9ay_preset_for_frequency(self, frequency_hz: float) -> TerminatedLoopPreset:
        return (
            TerminatedLoopPreset.K9AY_160M
            if frequency_hz <= 2_500_000.0
            else TerminatedLoopPreset.K9AY_80M
        )

    def _update_variant_controls(self) -> None:
        k9ay = self._selected_variant() is TerminatedLoopVariant.K9AY
        self._side_height.setEnabled(k9ay)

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

    def load_starting_dimensions(self) -> None:
        preset = self._selected_preset()
        frequency_hz = self._frequency.value() * 1_000_000.0
        if preset.variant is TerminatedLoopVariant.K9AY:
            preset = self._k9ay_preset_for_frequency(frequency_hz)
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
        self._starting_state.mark_pristine(frequency_mhz=self._frequency.value())
        self.changed.emit()

    def _load_reference_at(
        self,
        preset: TerminatedLoopPreset,
        frequency_hz: float,
        *,
        preserve_installation: bool,
        variant_changed: bool = False,
    ) -> None:
        if preset.variant is TerminatedLoopVariant.K9AY:
            preset = self._k9ay_preset_for_frequency(frequency_hz)
            self._updating = True
            try:
                self._select_preset(preset)
            finally:
                self._updating = False
        preserve = preserve_installation and not variant_changed
        bottom_height = self._bottom_height_field.value_m() if preserve else None
        azimuth = self._azimuth.value() if preserve_installation else 0.0
        wire_radius = (
            radius_to_m(self._radius.value(), self._unit_system) if preserve_installation else None
        )
        transformer = (
            self._transformer.value() if preserve_installation and not variant_changed else None
        )
        reactance = self._termination_reactance.value() if preserve_installation else 0.0
        material = (
            self._selected_material()
            if preserve_installation
            else default_material_for_template(preset.variant.value)
        )
        ground = self._ground_model()
        parameters = terminated_loop_parameters(
            preset,
            frequency_hz=frequency_hz,
            bottom_height_m=bottom_height,
            azimuth_deg=azimuth,
            termination_reactance_ohm=reactance,
            transformer_ratio=transformer,
            wire_radius_m=wire_radius,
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
                self._width_field,
                self._bottom_height_field,
                self._top_height_field,
                self._side_height_field,
            ):
                field.set_display_units(self._display_units)
        finally:
            self._updating = previous_updating
        if parameters is not None:
            self.set_parameters(parameters)
            if was_pristine:
                self.mark_starting_dimensions_pristine()

    def set_parameters(self, parameters: TerminatedLoopParameters) -> None:
        self._updating = True
        try:
            self._frequency.setValue(parameters.frequency_hz / 1_000_000.0)
            self._select_variant(parameters.variant)
            self._select_preset(self._preset_for_parameters(parameters))
            self._width_field.configure(parameters.width_m)
            self._bottom_height_field.configure(parameters.bottom_height_m)
            self._top_height_field.configure(parameters.height_m)
            if parameters.side_corner_height_m is not None:
                self._side_height_field.configure(parameters.side_corner_height_m)
            else:
                self._side_height_field.configure(parameters.height_m)
            self._termination_resistance.setValue(parameters.termination_resistance_ohm)
            self._termination_reactance.setValue(parameters.termination_reactance_ohm)
            self._transformer.setValue(parameters.transformer_ratio)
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

    def parameters(self) -> TerminatedLoopParameters:
        variant = self._selected_variant()
        side_height = (
            self._side_height_field.value_m() if variant is TerminatedLoopVariant.K9AY else None
        )
        return TerminatedLoopParameters(
            variant=variant,
            frequency_hz=self._frequency.value() * 1_000_000.0,
            width_m=self._width_field.value_m(),
            height_m=self._top_height_field.value_m(),
            bottom_height_m=self._bottom_height_field.value_m(),
            side_corner_height_m=side_height,
            azimuth_deg=self._azimuth.value(),
            termination_resistance_ohm=self._termination_resistance.value(),
            termination_reactance_ohm=self._termination_reactance.value(),
            transformer_ratio=self._transformer.value(),
            wire_radius_m=radius_to_m(self._radius.value(), self._unit_system),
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
        termination = f"{parameters.termination_resistance_ohm:g} Ω"
        if parameters.termination_reactance_ohm:
            termination += f" {parameters.termination_reactance_ohm:+g} jΩ"
        self._geometry.setText(
            self._translator.t(
                "terminated_loop.geometry",
                variant=parameters.template_name,
                width=f"{length_from_m(parameters.width_m, self._unit_system):.3f}",
                bottom=f"{length_from_m(parameters.bottom_height_m, self._unit_system):.3f}",
                top=f"{length_from_m(parameters.height_m, self._unit_system):.3f}",
                termination=termination,
                transformer=format_impedance_ratio(parameters.transformer_ratio),
                unit=unit,
            )
        )
