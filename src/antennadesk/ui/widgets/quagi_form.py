# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Inline editor for a Quagi (loop reflector/driver plus linear directors)."""

from __future__ import annotations

import contextlib

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QAbstractScrollArea,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...domain.antennas.material_defaults import default_material_for_template
from ...domain.antennas.materials import COPPER, ConductorMaterial
from ...domain.antennas.polarization import Polarization
from ...domain.antennas.quagi import (
    QUAGI_DEFAULT_FREQUENCY_HZ,
    QUAGI_PRESET_ORDER,
    QuagiDirector,
    QuagiParameters,
    QuagiPreset,
    quagi_minimum_height_m,
    quagi_parameters,
)
from ...domain.common.units import SPEED_OF_LIGHT_M_PER_S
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
from .table_headers import fit_header_sections


class QuagiForm(QWidget):
    changed = Signal()

    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parameters: QuagiParameters | None = None,
        parent: QWidget | None = None,
        *,
        display_units: DisplayUnits | None = None,
        preset: QuagiPreset = QuagiPreset.WB4WEN_7_2M,
        frequency_hz: float | None = None,
    ) -> None:
        super().__init__(parent)
        self._translator = translator
        self._labels = FormLabels(translator, self, family="quagi")
        self._unit_system = unit_system
        self._display_units = display_units or DisplayUnits(
            unit_system,
            LengthPolicy.FIXED,
        )
        self._updating = False
        self._table_unit: LengthUnit = "m" if unit_system is UnitSystem.METRIC else "ft"
        self._initial_preset = QuagiPreset(preset)
        minimum_length, maximum_length = length_bounds(unit_system)
        minimum_height, maximum_height = height_bounds(unit_system)

        self._frequency = QDoubleSpinBox(self)
        self._frequency.setRange(0.1, 100_000.0)
        self._frequency.setDecimals(6)
        self._frequency.setSuffix(" MHz")
        self._frequency.setValue((frequency_hz or QUAGI_DEFAULT_FREQUENCY_HZ) / 1_000_000.0)

        self._preset = QComboBox(self)
        for item in QUAGI_PRESET_ORDER:
            self._preset.addItem(translator.t(item.label_key), item.value)
        index = self._preset.findData(self._initial_preset.value)
        if index >= 0:
            self._preset.setCurrentIndex(index)

        self._reflector_side = QDoubleSpinBox(self)
        self._reflector_side.setRange(minimum_length, maximum_length)
        self._reflector_side.setDecimals(3)
        self._reflector_side.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._reflector_side_field = LengthField(
            self._reflector_side,
            LengthFieldSpec(0.0001, 1_000.0, scale_hint="mm"),
            translator,
            self._display_units,
        )

        self._driven_side = QDoubleSpinBox(self)
        self._driven_side.setRange(minimum_length, maximum_length)
        self._driven_side.setDecimals(3)
        self._driven_side.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._driven_side_field = LengthField(
            self._driven_side,
            LengthFieldSpec(0.0001, 1_000.0, scale_hint="mm"),
            translator,
            self._display_units,
        )

        self._driven_position = QDoubleSpinBox(self)
        self._driven_position.setRange(minimum_length, maximum_length)
        self._driven_position.setDecimals(3)
        self._driven_position.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._driven_position_field = LengthField(
            self._driven_position,
            LengthFieldSpec(0.0001, 1_000.0, scale_hint="mm"),
            translator,
            self._display_units,
        )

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
        self._director_radius = QDoubleSpinBox(self)
        apply_radius_units(translator, unit_system, self._director_radius)

        self._material = QComboBox(self)
        populate_template_material_combo(self._material, translator, "quagi")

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

        self._table = QTableWidget(0, 3, self)
        self._table.verticalHeader().setVisible(False)
        self._table.setAlternatingRowColors(True)
        self._table.setMinimumHeight(140)
        self._table.setSizeAdjustPolicy(QAbstractScrollArea.SizeAdjustPolicy.AdjustIgnored)
        self._table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        header = self._table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self._retranslate_table_headers()
        self._table.itemChanged.connect(self._table_edited)

        self._add = QPushButton(translator.t("quagi.add_director"), self)
        self._remove = QPushButton(translator.t("quagi.remove_director"), self)
        self._starting = QPushButton(translator.t("quagi.load_reference"), self)
        self._add.clicked.connect(self._add_director)
        self._remove.clicked.connect(self._remove_director)
        self._starting.clicked.connect(self.load_starting_dimensions)
        apply_help(self._add, translator, "add_director", family="quagi")
        apply_help(self._remove, translator, "remove_director", family="quagi")
        apply_help(self._starting, translator, "load_reference", family="quagi")

        self._geometry = QLabel(self)
        self._geometry.setWordWrap(True)
        self._starting_note = QLabel(self)
        self._starting_note.setWordWrap(True)
        self._starting_note.setVisible(False)
        self._starting_state = StartingDimensionsState(translator, self._starting_note)

        form = QFormLayout()
        configure_form_layout(form)
        form.addRow(self._labels.label("field.frequency"), self._frequency)
        form.addRow(self._labels.label("quagi.preset"), self._preset)
        form.addRow(self._starting)
        form.addRow(self._labels.label("quagi.reflector_side"), self._reflector_side)
        form.addRow(self._labels.label("quagi.driven_side"), self._driven_side)
        form.addRow(self._labels.label("quagi.driven_position"), self._driven_position)
        form.addRow(self._labels.label("field.height"), self._height)
        form.addRow(self._labels.label("field.azimuth"), self._azimuth)
        form.addRow(self._labels.label("field.polarization"), self._polarization)
        form.addRow(self._labels.label("quagi.loop_radius"), self._radius)
        form.addRow(self._labels.label("quagi.director_radius"), self._director_radius)
        form.addRow(self._labels.label("field.material"), self._material)
        form.addRow(self._labels.label("field.ground"), self._ground)
        form.addRow(self._labels.label("field.soil_preset"), self._soil)
        form.addRow(self._labels.label("field.permittivity"), self._permittivity)
        form.addRow(self._labels.label("field.conductivity"), self._conductivity)
        form.addRow(self._labels.label("quagi.directors"), self._table)

        buttons = QHBoxLayout()
        buttons.addWidget(self._add)
        buttons.addWidget(self._remove)
        buttons.addStretch(1)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self._labels.bind_form(form)
        layout.addLayout(form)
        layout.addLayout(buttons)
        layout.addWidget(self._geometry)
        layout.addWidget(self._starting_note)

        self._frequency.valueChanged.connect(self._frequency_changed)
        for widget in (
            self._reflector_side,
            self._driven_side,
            self._driven_position,
        ):
            widget.valueChanged.connect(self._managed_field_changed)
        for widget in (
            self._height,
            self._azimuth,
            self._radius,
            self._director_radius,
            self._permittivity,
            self._conductivity,
        ):
            widget.valueChanged.connect(self._emit_changed)
        self._polarization.currentIndexChanged.connect(self._emit_changed)
        self._material.currentIndexChanged.connect(self._emit_changed)
        self._ground.currentIndexChanged.connect(self._ground_changed)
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
        self._update_geometry()

    def retranslate(self) -> None:
        self._ground_presets.retranslate()
        self._labels.retranslate()
        self._starting.setText(self._translator.t("quagi.load_reference"))
        apply_help(self._starting, self._translator, "load_reference", family="quagi")
        self._add.setText(self._translator.t("quagi.add_director"))
        apply_help(self._add, self._translator, "add_director", family="quagi")
        self._remove.setText(self._translator.t("quagi.remove_director"))
        apply_help(self._remove, self._translator, "remove_director", family="quagi")
        self._starting_state.retranslate()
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
        for index, item in enumerate(QUAGI_PRESET_ORDER):
            self._preset.setItemText(index, self._translator.t(item.label_key))
        self._retranslate_table_headers()
        self._update_geometry()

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

    def _preset_changed(self, *_args: object) -> None:
        if self._updating:
            return
        preset = self._selected_preset()
        self._load_reference_at(
            preset,
            preset.anchor_frequency_hz,
            preserve_installation=True,
        )
        self._starting_state.mark_pristine(
            frequency_mhz=self._frequency.value(),
        )
        self.changed.emit()

    def _selected_preset(self) -> QuagiPreset:
        value = self._preset.currentData()
        return QuagiPreset(str(value)) if value is not None else self._initial_preset

    def _table_edited(self, *_args: object) -> None:
        if self._updating:
            return
        self._starting_state.mark_non_pristine()
        self._update_geometry()
        self.changed.emit()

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
            preserve_radii=False,
        )
        self._starting_state.mark_pristine(frequency_mhz=self._frequency.value())
        self.changed.emit()

    def _load_reference_at(
        self,
        preset: QuagiPreset,
        frequency_hz: float,
        *,
        preserve_installation: bool,
        preserve_radii: bool = False,
    ) -> None:
        height_m = self._height_field.value_m() if preserve_installation else 10.0
        azimuth = self._azimuth.value() if preserve_installation else 0.0
        polarization = (
            self._selected_polarization() if preserve_installation else Polarization.HORIZONTAL
        )
        minimum_height_m = quagi_minimum_height_m(
            preset,
            frequency_hz=frequency_hz,
            polarization=polarization,
        )
        height_m = max(height_m, minimum_height_m + 0.01)
        material = (
            self._selected_material()
            if preserve_installation
            else default_material_for_template("quagi")
        )
        ground = self._ground_model() if preserve_installation else FREE_SPACE
        loop_radius = (
            radius_to_m(self._radius.value(), self._unit_system) if preserve_radii else None
        )
        director_radius = (
            radius_to_m(self._director_radius.value(), self._unit_system)
            if preserve_radii
            else None
        )
        parameters = quagi_parameters(
            preset,
            frequency_hz=frequency_hz,
            height_m=height_m,
            azimuth_deg=azimuth,
            polarization=polarization,
            loop_radius_m=loop_radius,
            director_radius_m=director_radius,
            material=material,
            ground=ground,
        )
        self.set_parameters(parameters)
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
            apply_radius_units(self._translator, unit_system, self._director_radius)
            for field in (
                self._reflector_side_field,
                self._driven_side_field,
                self._driven_position_field,
                self._height_field,
            ):
                field.set_display_units(self._display_units)
        finally:
            self._updating = previous_updating
        if parameters is not None:
            self.set_parameters(parameters)
            if was_pristine:
                self.mark_starting_dimensions_pristine()

    def _retranslate_table_headers(self) -> None:
        self._table.setHorizontalHeaderLabels(
            [
                self._translator.t("quagi.director"),
                f"{self._translator.t('quagi.position')} ({self._table_unit})",
                f"{self._translator.t('quagi.length')} ({self._table_unit})",
            ]
        )
        fit_header_sections(self._table)

    def _table_value(self, value_m: float) -> str:
        value = value_m / self._display_units.meters_per_unit(self._table_unit)
        return f"{value:.{self._display_units.decimals_for(self._table_unit)}f}"

    def _table_value_m(self, text: str) -> float:
        return float(text) * self._display_units.meters_per_unit(self._table_unit)

    def _set_table_unit_from_directors(self, directors: tuple[QuagiDirector, ...]) -> None:
        values = [
            value for director in directors for value in (director.position_m, director.length_m)
        ]
        self._table_unit = self._display_units.table_unit(values)
        self._retranslate_table_headers()

    def _append_director(self, director: QuagiDirector, index: int) -> None:
        row = self._table.rowCount()
        self._table.insertRow(row)
        values = (
            f"D{index}",
            self._table_value(director.position_m),
            self._table_value(director.length_m),
        )
        previous_updating = self._updating
        self._updating = True
        try:
            for column, value in enumerate(values):
                self._table.setItem(row, column, QTableWidgetItem(value))
        finally:
            self._updating = previous_updating

    def set_parameters(self, parameters: QuagiParameters) -> None:
        self._updating = True
        try:
            self._frequency.setValue(parameters.frequency_hz / 1_000_000.0)
            self._reflector_side_field.configure(parameters.reflector_side_m)
            self._driven_side_field.configure(parameters.driven_side_m)
            self._driven_position_field.configure(parameters.driven_position_m)
            self._height_field.configure(parameters.height_m)
            self._azimuth.setValue(parameters.azimuth_deg)
            polarization_index = self._polarization.findData(parameters.polarization.value)
            if polarization_index >= 0:
                self._polarization.setCurrentIndex(polarization_index)
            self._radius.setValue(radius_from_m(parameters.loop_radius_m, self._unit_system))
            self._director_radius.setValue(
                radius_from_m(parameters.director_radius_m, self._unit_system)
            )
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
            self._table.setRowCount(0)
            self._set_table_unit_from_directors(parameters.directors)
            previous_updating = self._updating
            self._updating = True
            try:
                for index, director in enumerate(parameters.directors, start=1):
                    self._append_director(director, index)
            finally:
                self._updating = previous_updating
        finally:
            self._updating = False
        self._starting_state.mark_non_pristine()
        self._update_ground_controls()
        self._update_geometry()

    def _director_from_row(self, row: int) -> QuagiDirector:
        position_cell = self._table.item(row, 1)
        length_cell = self._table.item(row, 2)
        if position_cell is None or length_cell is None:
            raise ValueError("Quagi director row is incomplete")
        return QuagiDirector(
            position_m=self._table_value_m(position_cell.text().strip()),
            length_m=self._table_value_m(length_cell.text().strip()),
        )

    def parameters(self) -> QuagiParameters:
        directors = tuple(self._director_from_row(row) for row in range(self._table.rowCount()))
        return QuagiParameters(
            frequency_hz=self._frequency.value() * 1_000_000.0,
            reflector_side_m=self._reflector_side_field.value_m(),
            driven_side_m=self._driven_side_field.value_m(),
            driven_position_m=self._driven_position_field.value_m(),
            directors=directors,
            height_m=self._height_field.value_m(),
            azimuth_deg=self._azimuth.value(),
            polarization=self._selected_polarization(),
            loop_radius_m=radius_to_m(self._radius.value(), self._unit_system),
            director_radius_m=radius_to_m(self._director_radius.value(), self._unit_system),
            material=self._selected_material(),
            ground=self._ground_model(),
        )

    def _add_director(self) -> None:
        if self._updating:
            return
        wavelength = SPEED_OF_LIGHT_M_PER_S / (self._frequency.value() * 1_000_000.0)
        last_position = self._driven_position_field.value_m()
        if self._table.rowCount():
            row = self._table.rowCount() - 1
            with contextlib.suppress(ValueError, TypeError):
                last_position = self._director_from_row(row).position_m
        row = self._table.rowCount()
        director = QuagiDirector(
            position_m=last_position + 0.2 * wavelength,
            length_m=0.45 * wavelength,
        )
        self._append_director(director, row + 1)
        self._starting_state.mark_non_pristine()
        self._update_geometry()
        self.changed.emit()

    def _remove_director(self) -> None:
        if self._updating or self._table.rowCount() <= 1:
            return
        rows = sorted({index.row() for index in self._table.selectedIndexes()}, reverse=True)
        if not rows and self._table.rowCount():
            rows = [self._table.rowCount() - 1]
        for row in rows:
            if self._table.rowCount() <= 1:
                break
            self._table.removeRow(row)
        for index, row in enumerate(range(self._table.rowCount()), start=1):
            cell = self._table.item(row, 0)
            if cell is not None:
                cell.setText(f"D{index}")
        self._starting_state.mark_non_pristine()
        self._update_geometry()
        self.changed.emit()

    def _update_geometry(self) -> None:
        try:
            parameters = self.parameters()
        except (ValueError, TypeError):
            self._geometry.setText("")
            return
        unit = self._translator.t(length_unit_key(self._unit_system))
        self._geometry.setText(
            self._translator.t(
                "quagi.geometry",
                elements=parameters.element_count,
                driven=f"{length_from_m(parameters.driven_side_m, self._unit_system):.3f}",
                boom=f"{length_from_m(parameters.boom_length_m, self._unit_system):.3f}",
                height=f"{length_from_m(parameters.height_m, self._unit_system):.3f}",
                unit=unit,
            )
        )
