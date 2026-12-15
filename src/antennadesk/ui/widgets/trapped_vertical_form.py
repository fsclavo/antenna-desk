# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Inline editor for generic 2-4 band trapped vertical antennas."""

from __future__ import annotations

import contextlib
import math
from dataclasses import replace

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QAbstractScrollArea,
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPushButton,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...domain.antennas.material_defaults import default_material_for_template
from ...domain.antennas.materials import ALUMINUM, ConductorMaterial
from ...domain.antennas.trapped_vertical import (
    MAX_BANDS,
    MAX_TOP_HAT_WIRES,
    MAX_TRAPS,
    MIN_BANDS,
    MIN_TRAPS,
    TRAPPED_VERTICAL_PRESET_ORDER,
    TrappedVerticalParameters,
    TrappedVerticalPreset,
    TrappedVerticalRadialGroup,
    TrappedVerticalTrap,
    trapped_vertical_parameters,
)
from ...domain.environment.ground import GroundKind, GroundModel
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
from .form_layout import configure_form_layout
from .form_units import LengthField, LengthFieldSpec, apply_radius_units
from .ground_presets import GroundPresetController
from .starting_dimensions import StartingDimensionsState
from .table_headers import fit_header_sections


class TrappedVerticalForm(QWidget):
    changed = Signal()

    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parameters: TrappedVerticalParameters | None = None,
        parent: QWidget | None = None,
        *,
        display_units: DisplayUnits | None = None,
        preset: TrappedVerticalPreset = TrappedVerticalPreset.TWO_BAND_40_20,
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
        self._initial_preset = TrappedVerticalPreset(preset)
        self._frequency_hz = frequency_hz
        self._table_unit: LengthUnit = "m" if unit_system is UnitSystem.METRIC else "ft"
        minimum_length, maximum_length = length_bounds(unit_system)

        def length_spin(scale_hint: LengthUnit = "m") -> tuple[QDoubleSpinBox, LengthField]:
            spin = QDoubleSpinBox(self)
            spin.setRange(minimum_length, maximum_length)
            spin.setDecimals(3)
            spin.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
            field = LengthField(
                spin,
                LengthFieldSpec(0.0001, 10_000.0, scale_hint=scale_hint),
                translator,
                self._display_units,
            )
            return spin, field

        self._bands = QLineEdit(self)
        self._bands.setPlaceholderText(translator.t("trapped_vertical.bands_placeholder"))
        self._bands.textChanged.connect(self._bands_changed)

        self._preset = QComboBox(self)
        for item in TRAPPED_VERTICAL_PRESET_ORDER:
            self._preset.addItem(translator.t(item.label_key), item.value)
        index = self._preset.findData(self._initial_preset.value)
        if index >= 0:
            self._preset.setCurrentIndex(index)
        self._preset.currentIndexChanged.connect(self._preset_changed)

        self._radiator_height, self._radiator_height_field = length_spin("m")
        self._base_height, self._base_height_field = length_spin("m")
        self._height = self._radiator_height

        self._radius = QDoubleSpinBox(self)
        apply_radius_units(translator, unit_system, self._radius)
        self._radius.setValue(radius_from_m(0.001, unit_system))

        self._material = QComboBox(self)
        populate_template_material_combo(self._material, translator, "trapped_vertical")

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

        self._trap_table = QTableWidget(0, 4, self)
        self._trap_table.verticalHeader().setVisible(False)
        self._trap_table.setAlternatingRowColors(True)
        self._trap_table.setMinimumHeight(96)
        self._trap_table.setSizeAdjustPolicy(QAbstractScrollArea.SizeAdjustPolicy.AdjustIgnored)
        self._trap_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self._trap_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self._trap_table.itemChanged.connect(self._table_edited)

        self._add_trap = QPushButton(self)
        self._remove_trap = QPushButton(self)
        self._add_trap.clicked.connect(self._add_trap_row)
        self._remove_trap.clicked.connect(self._remove_trap_row)

        self._radial_table = QTableWidget(0, 5, self)
        self._radial_table.verticalHeader().setVisible(False)
        self._radial_table.setAlternatingRowColors(True)
        self._radial_table.setMinimumHeight(96)
        self._radial_table.setSizeAdjustPolicy(QAbstractScrollArea.SizeAdjustPolicy.AdjustIgnored)
        self._radial_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self._radial_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self._radial_table.itemChanged.connect(self._table_edited)

        self._add_radial = QPushButton(self)
        self._remove_radial = QPushButton(self)
        self._add_radial.clicked.connect(self._add_radial_row)
        self._remove_radial.clicked.connect(self._remove_radial_row)

        self._top_hat_enabled = QCheckBox(self)
        self._top_hat_enabled.toggled.connect(self._top_hat_toggled)
        self._top_hat_radius, self._top_hat_radius_field = length_spin("mm")
        self._top_hat_wire_count = QSpinBox(self)
        self._top_hat_wire_count.setRange(1, MAX_TOP_HAT_WIRES)
        self._top_hat_wire_count.setValue(4)

        self._coil_enabled = QCheckBox(self)
        self._coil_enabled.toggled.connect(self._coil_toggled)
        self._coil_offset, self._coil_offset_field = length_spin("m")
        self._coil_inductance = QDoubleSpinBox(self)
        self._coil_inductance.setRange(0.0, 100_000.0)
        self._coil_inductance.setDecimals(3)
        self._coil_inductance.setSuffix(" µH")
        self._coil_inductance.setValue(10.0)
        self._coil_resistance = QDoubleSpinBox(self)
        self._coil_resistance.setRange(0.0, 10_000.0)
        self._coil_resistance.setDecimals(3)
        self._coil_resistance.setSuffix(" Ω")

        self._starting = QPushButton(self)
        self._starting.clicked.connect(self.load_starting_dimensions)

        self._geometry = QLabel(self)
        self._geometry.setWordWrap(True)
        self._starting_note = QLabel(self)
        self._starting_note.setWordWrap(True)
        self._starting_note.setVisible(False)
        self._starting_state = StartingDimensionsState(translator, self._starting_note)

        self._retranslate_headers()
        self._retranslate_buttons()

        form = QFormLayout()
        configure_form_layout(form)
        form.addRow(self._labels.label("trapped_vertical.bands"), self._bands)
        form.addRow(self._labels.label("trapped_vertical.preset"), self._preset)
        form.addRow(self._starting)
        form.addRow(self._labels.label("trapped_vertical.radiator_height"), self._radiator_height)
        form.addRow(self._labels.label("field.base_height"), self._base_height)
        form.addRow(self._labels.label("trapped_vertical.traps"), self._trap_table)
        form.addRow(self._labels.label("trapped_vertical.radial_groups"), self._radial_table)
        form.addRow(self._labels.label("trapped_vertical.wire_radius"), self._radius)
        form.addRow(self._labels.label("field.material"), self._material)
        form.addRow(self._labels.label("field.ground"), self._ground)
        form.addRow(self._labels.label("field.soil_preset"), self._soil)
        form.addRow(self._labels.label("field.permittivity"), self._permittivity)
        form.addRow(self._labels.label("field.conductivity"), self._conductivity)

        trap_buttons = QHBoxLayout()
        trap_buttons.addWidget(self._add_trap)
        trap_buttons.addWidget(self._remove_trap)
        trap_buttons.addStretch(1)
        radial_buttons = QHBoxLayout()
        radial_buttons.addWidget(self._add_radial)
        radial_buttons.addWidget(self._remove_radial)
        radial_buttons.addStretch(1)

        full_form = QFormLayout()
        configure_form_layout(full_form)
        full_form.addRow(self._top_hat_enabled)
        full_form.addRow(self._labels.label("vertical.top_hat_radius"), self._top_hat_radius)
        full_form.addRow(self._labels.label("vertical.top_hat_wires"), self._top_hat_wire_count)
        full_form.addRow(self._coil_enabled)
        full_form.addRow(self._labels.label("vertical.loading_coil_offset"), self._coil_offset)
        full_form.addRow(
            self._labels.label("vertical.loading_coil_inductance"),
            self._coil_inductance,
        )
        full_form.addRow(
            self._labels.label("vertical.loading_coil_resistance"),
            self._coil_resistance,
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self._labels.bind_form(form)
        self._labels.bind_form(full_form)
        layout.addLayout(form)
        layout.addLayout(trap_buttons)
        layout.addLayout(radial_buttons)
        layout.addLayout(full_form)
        layout.addWidget(self._geometry)
        layout.addWidget(self._starting_note)

        self._bands.textChanged.connect(self._managed_field_changed)
        for widget in (self._radiator_height, self._base_height):
            widget.valueChanged.connect(self._managed_field_changed)
        for control in (
            self._radius,
            self._permittivity,
            self._conductivity,
            self._top_hat_radius,
            self._top_hat_wire_count,
            self._coil_offset,
            self._coil_inductance,
            self._coil_resistance,
        ):
            control.valueChanged.connect(self._emit_changed)
        self._material.currentIndexChanged.connect(self._emit_changed)
        self._ground.currentIndexChanged.connect(self._ground_changed)

        if parameters is not None:
            self.set_parameters(parameters)
        else:
            self._load_reference_at(
                self._initial_preset,
                preserve_installation=False,
            )
            self._starting_state.mark_pristine()
        self._update_ground_controls()
        self._update_top_hat_controls()
        self._update_coil_controls()
        self._update_row_controls()
        self._update_geometry()

    def _retranslate_headers(self) -> None:
        table_unit = self._table_unit
        self._trap_table.setHorizontalHeaderLabels(
            [
                f"{self._translator.t('trapped_vertical.trap_position')} ({table_unit})",
                f"{self._translator.t('trapped_vertical.trap_inductance')} (µH)",
                f"{self._translator.t('trapped_vertical.trap_capacitance')} (pF)",
                f"{self._translator.t('trapped_vertical.trap_resistance')} (Ω)",
            ]
        )
        self._radial_table.setHorizontalHeaderLabels(
            [
                self._translator.t("trapped_vertical.radial_count_short"),
                f"{self._translator.t('trapped_vertical.radial_length')} ({table_unit})",
                f"{self._translator.t('trapped_vertical.radial_angle')} (°)",
                f"{self._translator.t('trapped_vertical.radial_droop')} (°)",
                f"{self._translator.t('trapped_vertical.radial_band')} (MHz)",
            ]
        )
        fit_header_sections(self._trap_table)
        fit_header_sections(self._radial_table)

    def _retranslate_buttons(self) -> None:
        self._starting.setText(self._translator.t("trapped_vertical.load_reference"))
        apply_help(self._starting, self._translator, "trapped_vertical.load_reference")
        self._add_trap.setText(self._translator.t("trapped_vertical.add_trap"))
        apply_help(self._add_trap, self._translator, "trapped_vertical.add_trap")
        self._remove_trap.setText(self._translator.t("trapped_vertical.remove_trap"))
        apply_help(self._remove_trap, self._translator, "trapped_vertical.remove_trap")
        self._add_radial.setText(self._translator.t("trapped_vertical.add_radial"))
        apply_help(self._add_radial, self._translator, "trapped_vertical.add_radial")
        self._remove_radial.setText(self._translator.t("trapped_vertical.remove_radial"))
        apply_help(self._remove_radial, self._translator, "trapped_vertical.remove_radial")
        self._top_hat_enabled.setText(self._translator.t("trapped_vertical.top_hat_enabled"))
        apply_help(
            self._top_hat_enabled,
            self._translator,
            "trapped_vertical.top_hat_enabled",
        )
        self._coil_enabled.setText(self._translator.t("trapped_vertical.loading_coil_enabled"))
        apply_help(
            self._coil_enabled,
            self._translator,
            "trapped_vertical.loading_coil_enabled",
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
        for index, item in enumerate(TRAPPED_VERTICAL_PRESET_ORDER):
            self._preset.setItemText(index, self._translator.t(item.label_key))
        self._retranslate_headers()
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

    def _bands_changed(self, *_args: object) -> None:
        if self._updating:
            return
        self._starting_state.mark_non_pristine()
        self._update_geometry()
        self.changed.emit()

    def _table_edited(self, *_args: object) -> None:
        if self._updating:
            return
        self._starting_state.mark_non_pristine()
        self._update_row_controls()
        self._update_geometry()
        self.changed.emit()

    def _ground_changed(self, *_args: object) -> None:
        self._update_ground_controls()
        self._emit_changed()

    def _update_ground_controls(self) -> None:
        finite = self._ground.currentData() == GroundKind.FINITE.value
        self._permittivity.setEnabled(finite)
        self._conductivity.setEnabled(finite)

    def _top_hat_toggled(self, checked: bool) -> None:
        if checked and self._top_hat_radius.value() <= 0.0:
            self._top_hat_radius_field.configure(0.5)
        self._update_top_hat_controls()
        self._emit_changed()

    def _coil_toggled(self, checked: bool) -> None:
        del checked
        self._update_coil_controls()
        self._emit_changed()

    def _update_top_hat_controls(self) -> None:
        enabled = self._top_hat_enabled.isChecked()
        self._top_hat_radius.setEnabled(enabled)
        self._top_hat_wire_count.setEnabled(enabled)

    def _update_coil_controls(self) -> None:
        enabled = self._coil_enabled.isChecked()
        self._coil_offset.setEnabled(enabled)
        self._coil_inductance.setEnabled(enabled)
        self._coil_resistance.setEnabled(enabled)

    def _update_row_controls(self) -> None:
        trap_rows = self._trap_table.rowCount()
        self._add_trap.setEnabled(trap_rows < MAX_TRAPS)
        self._remove_trap.setEnabled(trap_rows > MIN_TRAPS)
        radial_rows = self._radial_table.rowCount()
        self._add_radial.setEnabled(True)
        self._remove_radial.setEnabled(radial_rows > 0)

    def _selected_preset(self) -> TrappedVerticalPreset:
        value = self._preset.currentData()
        return TrappedVerticalPreset(str(value)) if value is not None else self._initial_preset

    def _select_preset(self, preset: TrappedVerticalPreset) -> None:
        index = self._preset.findData(preset.value)
        if index >= 0:
            self._preset.setCurrentIndex(index)

    def _preset_changed(self, *_args: object) -> None:
        if self._updating:
            return
        preset = self._selected_preset()
        self._load_reference_at(preset, preserve_installation=True)
        self._starting_state.mark_pristine()
        self.changed.emit()

    def load_starting_dimensions(self) -> None:
        self._load_reference_at(
            self._selected_preset(),
            preserve_installation=True,
        )
        self._starting_state.mark_pristine()
        self.changed.emit()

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
        return value if isinstance(value, ConductorMaterial) else ALUMINUM

    def _load_reference_at(
        self,
        preset: TrappedVerticalPreset,
        *,
        preserve_installation: bool,
    ) -> None:
        material = (
            self._selected_material()
            if preserve_installation
            else default_material_for_template("trapped_vertical")
        )
        ground = (
            self._ground_model()
            if preserve_installation
            else GroundModel.finite(relative_permittivity=13.0, conductivity_s_per_m=0.005)
        )
        wire_radius = (
            radius_to_m(self._radius.value(), self._unit_system) if preserve_installation else None
        )
        parameters = trapped_vertical_parameters(
            preset,
            wire_radius_m=wire_radius,
            material=material,
            ground=ground,
        )
        self.set_parameters(parameters)
        self._starting_state.mark_pristine()

    def mark_starting_dimensions_pristine(self) -> None:
        self._starting_state.mark_pristine()

    def set_frequency_hz(self, frequency_hz: float) -> None:
        try:
            parameters = self.parameters()
        except (ValueError, TypeError):
            return
        bands = list(parameters.band_frequencies_hz)
        bands[0] = frequency_hz
        self.set_parameters(replace(parameters, band_frequencies_hz=tuple(bands)))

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
        for field in (
            self._radiator_height_field,
            self._base_height_field,
            self._top_hat_radius_field,
            self._coil_offset_field,
        ):
            field.set_display_units(self._display_units)
        if parameters is not None:
            self.set_parameters(parameters)
            if was_pristine:
                self.mark_starting_dimensions_pristine()

    def _table_value(self, value_m: float) -> str:
        return self._table_value_in(value_m, self._table_unit)

    def _table_value_in(self, value_m: float, unit: LengthUnit) -> str:
        value = value_m / self._display_units.meters_per_unit(unit)
        return f"{value:.{self._display_units.decimals_for(unit)}f}"

    def _table_value_m(self, text: str) -> float:
        return float(text.strip()) * self._display_units.meters_per_unit(self._table_unit)

    def _set_table_unit(self, parameters: TrappedVerticalParameters) -> None:
        values = [trap.position_m for trap in parameters.traps] + [
            group.length_m for group in parameters.radial_groups
        ]
        self._table_unit = (
            self._display_units.table_unit(values)
            if values
            else ("m" if self._unit_system is UnitSystem.METRIC else "ft")
        )
        self._retranslate_headers()

    def _append_trap(self, trap: TrappedVerticalTrap) -> None:
        row = self._trap_table.rowCount()
        self._trap_table.insertRow(row)
        values = (
            self._table_value(trap.position_m),
            f"{trap.inductance_h * 1e6:.4f}",
            f"{trap.capacitance_f * 1e12:.4f}",
            f"{trap.resistance_ohm:.3f}",
        )
        previous = self._updating
        self._updating = True
        try:
            for column, value in enumerate(values):
                self._trap_table.setItem(row, column, QTableWidgetItem(value))
        finally:
            self._updating = previous

    def _append_radial(self, group: TrappedVerticalRadialGroup) -> None:
        row = self._radial_table.rowCount()
        self._radial_table.insertRow(row)
        values = (
            str(group.count),
            self._table_value(group.length_m),
            f"{group.angle_deg:.1f}",
            f"{group.droop_deg:.1f}",
            (f"{group.band_frequency_hz / 1e6:.4f}" if group.band_frequency_hz is not None else ""),
        )
        previous = self._updating
        self._updating = True
        try:
            for column, value in enumerate(values):
                self._radial_table.setItem(row, column, QTableWidgetItem(value))
        finally:
            self._updating = previous

    def _add_trap_row(self) -> None:
        if self._updating:
            return
        rows = self._trap_table.rowCount()
        if rows >= MAX_TRAPS:
            return
        try:
            height_m = self._radiator_height_field.value_m()
        except ValueError:
            height_m = 7.0
        position = height_m * 0.5 if height_m > 0.0 else 1.0
        if rows:
            last_item = self._trap_table.item(rows - 1, 0)
            if last_item is not None:
                with contextlib.suppress(ValueError):
                    position = max(position, self._table_value_m(last_item.text()) + 0.1)
        self._append_trap(
            TrappedVerticalTrap(
                position_m=min(position, max(height_m - 0.1, 0.1)),
                inductance_h=10e-6,
                capacitance_f=15e-12,
            )
        )
        self._starting_state.mark_non_pristine()
        self._update_row_controls()
        self._update_geometry()
        self.changed.emit()

    def _remove_trap_row(self) -> None:
        if self._updating:
            return
        row = self._trap_table.currentRow()
        if row < 0:
            row = self._trap_table.rowCount() - 1
        if self._trap_table.rowCount() <= MIN_TRAPS or row < 0:
            return
        self._trap_table.removeRow(row)
        self._starting_state.mark_non_pristine()
        self._update_row_controls()
        self._update_geometry()
        self.changed.emit()

    def _add_radial_row(self) -> None:
        if self._updating:
            return
        row = self._radial_table.rowCount()
        angle = (row * 90.0) % 360.0
        self._append_radial(
            TrappedVerticalRadialGroup(
                count=2,
                length_m=5.0,
                angle_deg=angle,
                droop_deg=0.0,
            )
        )
        self._starting_state.mark_non_pristine()
        self._update_row_controls()
        self._update_geometry()
        self.changed.emit()

    def _remove_radial_row(self) -> None:
        if self._updating:
            return
        row = self._radial_table.currentRow()
        if row < 0:
            row = self._radial_table.rowCount() - 1
        if row < 0:
            return
        self._radial_table.removeRow(row)
        self._starting_state.mark_non_pristine()
        self._update_row_controls()
        self._update_geometry()
        self.changed.emit()

    def _bands_from_text(self) -> tuple[float, ...]:
        raw = self._bands.text().replace(";", ",")
        parts = [part.strip() for part in raw.split(",") if part.strip()]
        if not MIN_BANDS <= len(parts) <= MAX_BANDS:
            # Let the domain produce the canonical error message.
            return tuple(float(part) * 1_000_000.0 for part in parts)
        try:
            return tuple(float(part) * 1_000_000.0 for part in parts)
        except ValueError as exc:
            raise ValueError("band_frequencies_hz must contain numeric MHz values") from exc

    def _trap_from_row(self, row: int) -> TrappedVerticalTrap:
        cells = [self._trap_table.item(row, column) for column in range(4)]
        if any(cell is None for cell in cells):
            raise ValueError("trapped_vertical table contains an incomplete row")
        try:
            return TrappedVerticalTrap(
                position_m=self._table_value_m(cells[0].text()),  # type: ignore[union-attr]
                inductance_h=float(cells[1].text().strip()) * 1e-6,  # type: ignore[union-attr]
                capacitance_f=float(cells[2].text().strip()) * 1e-12,  # type: ignore[union-attr]
                resistance_ohm=float(cells[3].text().strip()),  # type: ignore[union-attr]
            )
        except ValueError as exc:
            raise ValueError("trapped_vertical table contains an invalid number") from exc

    def _radial_from_row(self, row: int) -> TrappedVerticalRadialGroup:
        cells = [self._radial_table.item(row, column) for column in range(5)]
        if any(cell is None for cell in cells[:4]):
            raise ValueError("trapped_vertical table contains an incomplete row")
        band_cell = cells[4]
        try:
            band_text = band_cell.text().strip() if band_cell is not None else ""
            return TrappedVerticalRadialGroup(
                count=int(float(cells[0].text().strip())),  # type: ignore[union-attr]
                length_m=self._table_value_m(cells[1].text()),  # type: ignore[union-attr]
                angle_deg=float(cells[2].text().strip()),  # type: ignore[union-attr]
                droop_deg=float(cells[3].text().strip()),  # type: ignore[union-attr]
                band_frequency_hz=(float(band_text) * 1_000_000.0 if band_text else None),
            )
        except ValueError as exc:
            raise ValueError("trapped_vertical table contains an invalid number") from exc

    def set_parameters(self, parameters: TrappedVerticalParameters) -> None:
        self._updating = True
        try:
            bands_text = ", ".join(
                f"{frequency / 1_000_000.0:.3f}" for frequency in parameters.band_frequencies_hz
            )
            self._bands.setText(bands_text)
            self._radiator_height_field.configure(parameters.radiator_height_m)
            self._base_height_field.configure(parameters.base_height_m)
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
            self._top_hat_enabled.setChecked(parameters.top_hat_enabled)
            self._top_hat_radius_field.configure(
                parameters.top_hat_radius_m if parameters.top_hat_enabled else 0.5
            )
            if parameters.top_hat_wire_count > 0:
                self._top_hat_wire_count.setValue(parameters.top_hat_wire_count)
            self._coil_enabled.setChecked(parameters.loading_coil_enabled)
            self._coil_offset_field.configure(
                parameters.loading_coil_offset_m if parameters.loading_coil_enabled else 0.0
            )
            if parameters.loading_coil_enabled:
                self._coil_inductance.setValue(parameters.loading_coil_inductance_h * 1e6)
                self._coil_resistance.setValue(parameters.loading_coil_resistance_ohm)
            self._trap_table.setRowCount(0)
            self._radial_table.setRowCount(0)
            self._set_table_unit(parameters)
            previous = self._updating
            self._updating = True
            try:
                for trap in parameters.traps:
                    self._append_trap(trap)
                for group in parameters.radial_groups:
                    self._append_radial(group)
            finally:
                self._updating = previous
            self._select_preset(self._preset_for_parameters(parameters))
        finally:
            self._updating = False
        self._starting_state.mark_non_pristine()
        self._update_ground_controls()
        self._update_top_hat_controls()
        self._update_coil_controls()
        self._update_row_controls()
        self._update_geometry()

    def _preset_for_parameters(
        self,
        parameters: TrappedVerticalParameters,
    ) -> TrappedVerticalPreset:
        def score(preset: TrappedVerticalPreset) -> tuple[float, float]:
            reference = trapped_vertical_parameters(preset)
            height_error = abs(
                math.log(
                    max(parameters.radiator_height_m, 1e-9) / max(reference.radiator_height_m, 1e-9)
                )
            )
            first_trap = parameters.traps[0]
            reference_trap = reference.traps[0]
            trap_error = abs(
                math.log(max(first_trap.position_m, 1e-9) / max(reference_trap.position_m, 1e-9))
            )
            return (
                round(height_error + trap_error, 6),
                abs(len(parameters.band_frequencies_hz) - len(reference.band_frequencies_hz)),
            )

        return min(TRAPPED_VERTICAL_PRESET_ORDER, key=score)

    def parameters(self) -> TrappedVerticalParameters:
        top_hat_enabled = self._top_hat_enabled.isChecked()
        coil_enabled = self._coil_enabled.isChecked()
        traps = tuple(self._trap_from_row(row) for row in range(self._trap_table.rowCount()))
        radial_groups = tuple(
            self._radial_from_row(row) for row in range(self._radial_table.rowCount())
        )
        return TrappedVerticalParameters(
            band_frequencies_hz=self._bands_from_text(),
            radiator_height_m=self._radiator_height_field.value_m(),
            base_height_m=self._base_height_field.value_m(),
            traps=traps,
            radial_groups=radial_groups,
            wire_radius_m=radius_to_m(self._radius.value(), self._unit_system),
            material=self._selected_material(),
            ground=self._ground_model(),
            top_hat_enabled=top_hat_enabled,
            top_hat_radius_m=(self._top_hat_radius_field.value_m() if top_hat_enabled else 0.0),
            top_hat_wire_count=(self._top_hat_wire_count.value() if top_hat_enabled else 0),
            loading_coil_enabled=coil_enabled,
            loading_coil_offset_m=(self._coil_offset_field.value_m() if coil_enabled else 0.0),
            loading_coil_inductance_h=(
                self._coil_inductance.value() * 1e-6 if coil_enabled else 0.0
            ),
            loading_coil_resistance_ohm=(self._coil_resistance.value() if coil_enabled else 0.0),
        )

    def _update_geometry(self) -> None:
        try:
            parameters = self.parameters()
        except (ValueError, TypeError):
            self._geometry.setText("")
            return
        unit = self._translator.t(length_unit_key(self._unit_system))
        bands = ", ".join(
            f"{frequency / 1_000_000.0:.3f}" for frequency in parameters.band_frequencies_hz
        )
        self._geometry.setText(
            self._translator.t(
                "trapped_vertical.geometry",
                bands=bands,
                height=f"{length_from_m(parameters.radiator_height_m, self._unit_system):.3f}",
                base=f"{length_from_m(parameters.base_height_m, self._unit_system):.3f}",
                traps=len(parameters.traps),
                radials=parameters.radial_count,
                unit=unit,
            )
        )
