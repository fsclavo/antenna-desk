# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Inline editor for a multi-band fan dipole."""

from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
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

from ...domain.antennas.fan_dipole import FanDipoleParameters, FanElement
from ...domain.antennas.materials import COPPER, ConductorMaterial
from ...domain.environment.ground import GroundKind, GroundModel
from ..help import apply_help
from ..i18n import Translator
from ..material_combo import (
    populate_material_combo,
    retranslate_material_combo,
)
from ..units import (
    DisplayUnits,
    LengthPolicy,
    LengthUnit,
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
from .table_headers import fit_header_sections


class FanDipoleForm(QWidget):
    changed = Signal()

    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parameters: FanDipoleParameters | None = None,
        parent: QWidget | None = None,
        *,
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
        self._table_unit: LengthUnit = self._display_units.table_unit(())
        self._updating = False

        self._frequency = QDoubleSpinBox(self)
        self._frequency.setRange(0.1, 100_000.0)
        self._frequency.setDecimals(6)
        self._frequency.setSuffix(" MHz")
        self._frequency.setValue(7.1)

        self._apex_height = QDoubleSpinBox(self)
        self._apex_height.setDecimals(3)
        self._apex_height.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._apex_height.setValue(length_from_m(12.0, unit_system))
        self._apex_height_field = LengthField(
            self._apex_height,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._apex_height_field.configure(12.0)

        self._azimuth = QDoubleSpinBox(self)
        self._azimuth.setRange(0.0, 360.0)
        self._azimuth.setDecimals(1)
        self._azimuth.setSuffix("°")

        self._radius = QDoubleSpinBox(self)
        apply_radius_units(translator, unit_system, self._radius)
        self._radius.setValue(radius_from_m(0.001, unit_system))

        self._material = QComboBox(self)
        populate_material_combo(self._material, translator)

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

        self._table = QTableWidget(0, 2, self)
        self._retranslate_table_headers()
        self._table.verticalHeader().setVisible(False)
        self._table.setAlternatingRowColors(True)
        self._table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        self._table.itemChanged.connect(self._emit_changed)
        self._add = QPushButton(translator.t("fan.add_element"), self)
        self._remove = QPushButton(translator.t("fan.remove_element"), self)
        self._add.clicked.connect(self._add_element)
        self._remove.clicked.connect(self._remove_element)

        self._geometry = QLabel(self)
        self._geometry.setWordWrap(True)

        form = QFormLayout()
        configure_form_layout(form)
        form.addRow(self._labels.label("field.frequency"), self._frequency)
        form.addRow(self._labels.label("fan.apex_height"), self._apex_height)
        form.addRow(self._labels.label("field.azimuth"), self._azimuth)
        form.addRow(self._labels.label("fan.wire_radius"), self._radius)
        form.addRow(self._labels.label("field.material"), self._material)
        form.addRow(self._labels.label("field.ground"), self._ground)
        form.addRow(self._labels.label("field.soil_preset"), self._soil)
        form.addRow(self._labels.label("field.permittivity"), self._permittivity)
        form.addRow(self._labels.label("field.conductivity"), self._conductivity)

        buttons = QHBoxLayout()
        buttons.addWidget(self._add)
        buttons.addWidget(self._remove)
        buttons.addStretch(1)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self._labels.bind_form(form)
        layout.addLayout(form)
        layout.addWidget(self._table, 1)
        layout.addLayout(buttons)
        layout.addWidget(self._geometry)

        for widget in (
            self._frequency,
            self._apex_height,
            self._azimuth,
            self._radius,
            self._permittivity,
            self._conductivity,
        ):
            widget.valueChanged.connect(self._emit_changed)
        self._material.currentIndexChanged.connect(self._emit_changed)
        self._ground.currentIndexChanged.connect(self._ground_changed)
        if parameters is not None:
            self.set_parameters(parameters)
        else:
            self._append_element(FanElement(length_m=10.0, included_angle_deg=120.0))
            self._append_element(FanElement(length_m=5.0, included_angle_deg=90.0))
        self._update_ground_controls()

    def _emit_changed(self, *_args: object) -> None:
        if not self._updating:
            self._update_geometry()
            self.changed.emit()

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

    def _append_element(self, element: FanElement) -> None:
        row = self._table.rowCount()
        self._table.insertRow(row)
        values = (
            self._table_value(element.length_m),
            f"{element.included_angle_deg:.1f}",
        )
        self._updating = True
        try:
            for column, value in enumerate(values):
                self._table.setItem(row, column, QTableWidgetItem(value))
        finally:
            self._updating = False
        self._update_geometry()

    def _add_element(self) -> None:
        used: set[float] = set()
        for row in range(self._table.rowCount()):
            item = self._table.item(row, 1)
            if item is not None:
                used.add(float(item.text()))
        angle = max(10.0, min(used, default=120.0) - 20.0)
        self._append_element(FanElement(length_m=5.0, included_angle_deg=angle))

    def _remove_element(self) -> None:
        rows = sorted({index.row() for index in self._table.selectedIndexes()}, reverse=True)
        for row in rows:
            self._table.removeRow(row)
        self._update_geometry()
        self._emit_changed()

    def retranslate(self) -> None:
        self._ground_presets.retranslate()
        self._labels.retranslate()
        self._retranslate_table_headers()
        self._add.setText(self._translator.t("fan.add_element"))
        self._remove.setText(self._translator.t("fan.remove_element"))
        apply_help(self._add, self._translator, "fan.add_element")
        apply_help(self._remove, self._translator, "fan.remove_element")
        retranslate_material_combo(self._material, self._translator)
        retranslate_combo(
            self._ground,
            self._translator,
            ("ground.free_space", "ground.perfect", "ground.finite"),
        )
        self._update_geometry()

    def _retranslate_table_headers(self) -> None:
        self._table.setHorizontalHeaderLabels(
            [
                f"{self._translator.t('fan.length')} ({self._table_unit})",
                self._translator.t("fan.included_angle"),
            ]
        )
        fit_header_sections(self._table)

    def _table_value(self, value_m: float) -> str:
        value = value_m / self._display_units.meters_per_unit(self._table_unit)
        return f"{value:.{self._display_units.decimals_for(self._table_unit)}f}"

    def _table_value_m(self, text: str) -> float:
        return float(text) * self._display_units.meters_per_unit(self._table_unit)

    def _set_table_unit_from_elements(self, elements: tuple[FanElement, ...]) -> None:
        self._table_unit = self._display_units.table_unit(element.length_m for element in elements)
        self._retranslate_table_headers()

    def _element_from_row(self, row: int) -> FanElement:
        def text(column: int) -> str:
            cell = self._table.item(row, column)
            return cell.text().strip() if cell is not None else ""

        return FanElement(
            length_m=self._table_value_m(text(0)),
            included_angle_deg=float(text(1)),
        )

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
        apply_radius_units(self._translator, unit_system, self._radius)
        self._apex_height_field.set_display_units(self._display_units)
        if parameters is not None:
            self.set_parameters(parameters)

    def set_parameters(self, parameters: FanDipoleParameters) -> None:
        self._updating = True
        try:
            self._frequency.setValue(parameters.frequency_hz / 1_000_000.0)
            self._apex_height_field.configure(parameters.apex_height_m)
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
            self._table.setRowCount(0)
            self._set_table_unit_from_elements(parameters.elements)
            for element in parameters.elements:
                self._append_element(element)
        finally:
            self._updating = False
        self._update_ground_controls()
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
                "fan.geometry",
                count=len(parameters.elements),
                height=f"{length_from_m(parameters.apex_height_m, self._unit_system):.2f}",
                unit=unit,
            )
        )

    def parameters(self) -> FanDipoleParameters:
        elements = tuple(self._element_from_row(row) for row in range(self._table.rowCount()))
        return FanDipoleParameters(
            frequency_hz=self._frequency.value() * 1_000_000.0,
            elements=elements,
            apex_height_m=self._apex_height_field.value_m(),
            azimuth_deg=self._azimuth.value(),
            wire_radius_m=radius_to_m(self._radius.value(), self._unit_system),
            material=self._selected_material(),
            ground=self._ground_model(),
        )
