# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Inline editor for a parametric Yagi."""

from __future__ import annotations

import math

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QAbstractScrollArea,
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...domain.antennas.materials import COPPER, ConductorMaterial
from ...domain.antennas.polarization import Polarization
from ...domain.antennas.yagi import (
    YAGI_FOLDED_REFERENCE_TRANSFORMER_RATIO,
    YagiElement,
    YagiMatchType,
    YagiParameters,
    nbs_five_element,
)
from ...domain.environment.ground import GroundKind, GroundModel
from ..help import apply_help, set_help_text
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
    length_from_m,
    length_unit_key,
    radius_from_m,
    radius_to_m,
    radius_unit_key,
)
from .form_i18n import FormLabels, retranslate_combo
from .form_units import LengthField, LengthFieldSpec, apply_radius_units
from .ground_presets import GroundPresetController
from .sectioned_form import FormColumn, FormLayoutMode, FormRow, FormSection, SectionedForm
from .starting_dimensions import StartingDimensionsState
from .table_headers import fit_header_sections

# The editor starts on the 2 m band.  The geometry is the published NBS
# TN-688 five-element design scaled to this frequency; the published
# reference itself is at 50.1 MHz.
YAGI_DEFAULT_FREQUENCY_HZ = 145_000_000.0


class YagiForm(QWidget):
    changed = Signal()

    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parameters: YagiParameters | None = None,
        parent: QWidget | None = None,
        *,
        display_units: DisplayUnits | None = None,
        include_support_structures: bool = True,
        include_feed_hardware: bool = True,
        include_feed_transformer: bool = True,
        include_match_hardware: bool = True,
        wide_layout: bool = False,
    ) -> None:
        super().__init__(parent)
        self._translator = translator
        self._include_support_structures = include_support_structures
        self._include_feed_hardware = include_feed_hardware
        self._include_feed_transformer = include_feed_transformer
        self._include_match_hardware = include_match_hardware
        self._wide_layout = wide_layout
        self._labels = FormLabels(translator, self, family="yagi")
        self._unit_system = unit_system
        self._display_units = display_units or DisplayUnits(
            unit_system,
            LengthPolicy.AUTO,
        )
        self._table_unit: LengthUnit = "m" if unit_system is UnitSystem.METRIC else "ft"
        self._updating = False

        self._frequency = QDoubleSpinBox(self)
        self._frequency.setRange(0.1, 100_000.0)
        self._frequency.setDecimals(6)
        self._frequency.setSuffix(" MHz")
        self._frequency.setValue(YAGI_DEFAULT_FREQUENCY_HZ / 1_000_000.0)
        self._last_frequency_mhz = YAGI_DEFAULT_FREQUENCY_HZ / 1_000_000.0

        self._height = QDoubleSpinBox(self)
        self._height.setDecimals(3)
        self._height.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._height.setValue(length_from_m(12.0, unit_system))

        self._azimuth = QDoubleSpinBox(self)
        self._azimuth.setRange(0.0, 360.0)
        self._azimuth.setDecimals(1)
        self._azimuth.setSuffix("°")

        self._polarization = QComboBox(self)
        self._polarization.addItem("", Polarization.HORIZONTAL.value)
        self._polarization.addItem("", Polarization.VERTICAL.value)
        self._polarization.setItemText(0, translator.t("orientation.horizontal"))
        self._polarization.setItemText(1, translator.t("orientation.vertical"))
        set_help_text(self._polarization, translator.t("yagi.polarization_hint"))

        self._radius = QDoubleSpinBox(self)
        apply_radius_units(translator, unit_system, self._radius)
        self._radius.setValue(radius_from_m(0.00635, unit_system))

        self._taper_length = QDoubleSpinBox(self)
        self._taper_length.setDecimals(3)
        self._taper_length.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._taper_radius = QDoubleSpinBox(self)
        apply_radius_units(translator, unit_system, self._taper_radius)
        self._taper_radius.setValue(0.0)

        self._mast_diameter = QDoubleSpinBox(self)
        self._mast_diameter.setDecimals(4)
        self._mast_diameter.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._mast_offset = QDoubleSpinBox(self)
        self._mast_offset.setDecimals(3)
        self._mast_offset.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._guy_count = QComboBox(self)
        for count in (0, 2, 3, 4):
            self._guy_count.addItem(str(count), count)
        self._guy_anchor = QDoubleSpinBox(self)
        self._guy_anchor.setDecimals(3)
        self._guy_anchor.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._guy_diameter = QDoubleSpinBox(self)
        self._guy_diameter.setDecimals(4)
        self._guy_diameter.setSuffix(f" {translator.t(length_unit_key(unit_system))}")

        self._material = QComboBox(self)
        populate_template_material_combo(self._material, translator, "yagi")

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

        self._table = QTableWidget(0, 4, self)
        self._retranslate_table_headers()
        self._table.verticalHeader().setVisible(False)
        self._table.setAlternatingRowColors(True)
        self._table.setMinimumHeight(140)
        header = self._table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        fit_header_sections(self._table)
        self._table.itemChanged.connect(self._table_edited)

        self._add = QPushButton(translator.t("yagi.add_element"), self)
        self._remove = QPushButton(translator.t("yagi.remove_element"), self)
        self._preset = QPushButton(translator.t("yagi.nbs_preset"), self)
        self._add.clicked.connect(self._add_element)
        self._remove.clicked.connect(self._remove_element)
        self._preset.clicked.connect(self._load_preset)
        self._driven = QComboBox(self)
        self._driven_folded = QCheckBox(translator.t("yagi.folded_driven"), self)
        set_help_text(
            self._driven_folded,
            translator.t(
                "yagi.folded_hint" if include_feed_transformer else "yagi.folded_stack_hint"
            ),
        )
        self._driven_fold_spacing = QDoubleSpinBox(self)
        self._driven_fold_spacing.setDecimals(3)
        self._driven_fold_spacing.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._driven_fold_spacing.setValue(length_from_m(0.1, unit_system))
        self._transformer = QDoubleSpinBox(self)
        self._transformer.setRange(1.0, 100.0)
        self._transformer.setDecimals(1)
        self._transformer.setSuffix(":1")
        self._transformer.setValue(1.0)
        self._transformer_label = self._labels.label("field.transformer_ratio")

        self._match_type = QComboBox(self)
        self._match_type.addItem(translator.t("yagi.match_none"), YagiMatchType.NONE.value)
        self._match_type.addItem(
            translator.t("yagi.match_beta_hairpin"),
            YagiMatchType.BETA_HAIRPIN.value,
        )
        self._match_type.addItem(
            translator.t("yagi.match_gamma"),
            YagiMatchType.GAMMA.value,
        )
        set_help_text(self._match_type, translator.t("yagi.match_hint"))
        self._match_length = QDoubleSpinBox(self)
        self._match_length.setDecimals(3)
        self._match_length.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._match_length.setValue(length_from_m(0.2, unit_system))
        self._match_spacing = QDoubleSpinBox(self)
        self._match_spacing.setDecimals(3)
        self._match_spacing.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._match_spacing.setValue(length_from_m(0.1, unit_system))
        self._match_rod_diameter = QDoubleSpinBox(self)
        self._match_capacitance = QDoubleSpinBox(self)
        self._match_capacitance.setRange(0.001, 1_000_000.0)
        self._match_capacitance.setDecimals(3)
        self._match_capacitance.setSuffix(" pF")
        self._match_capacitance.setValue(50.0)
        self._match_note = QLabel(translator.t("yagi.gamma_note"), self)
        self._match_length_label = self._labels.label("yagi.match_length")
        self._match_spacing_label = self._labels.label("yagi.match_spacing")
        self._match_rod_diameter_label = self._labels.label("yagi.match_rod_diameter")
        self._match_capacitance_label = self._labels.label("yagi.match_capacitance")

        self._height_field = LengthField(
            self._height,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._taper_length_field = LengthField(
            self._taper_length,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="mm"),
            translator,
            self._display_units,
        )
        self._mast_diameter_field = LengthField(
            self._mast_diameter,
            LengthFieldSpec(0.0, 10.0, scale_hint="mm"),
            translator,
            self._display_units,
        )
        self._mast_offset_field = LengthField(
            self._mast_offset,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._guy_anchor_field = LengthField(
            self._guy_anchor,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._guy_diameter_field = LengthField(
            self._guy_diameter,
            LengthFieldSpec(0.0, 10.0, scale_hint="mm"),
            translator,
            self._display_units,
        )
        self._driven_fold_spacing_field = LengthField(
            self._driven_fold_spacing,
            LengthFieldSpec(0.0001, 10_000.0, scale_hint="mm"),
            translator,
            self._display_units,
        )
        self._match_length_field = LengthField(
            self._match_length,
            LengthFieldSpec(0.0001, 10_000.0, scale_hint="mm"),
            translator,
            self._display_units,
        )
        self._match_spacing_field = LengthField(
            self._match_spacing,
            LengthFieldSpec(0.0001, 10_000.0, scale_hint="mm"),
            translator,
            self._display_units,
        )
        self._match_rod_diameter_field = LengthField(
            self._match_rod_diameter,
            LengthFieldSpec(0.0001, 10.0, scale_hint="mm"),
            translator,
            self._display_units,
        )
        self._height_field.configure(12.0)
        self._taper_length_field.configure(0.0)
        self._mast_diameter_field.configure(0.0)
        self._mast_offset_field.configure(1.0)
        self._guy_anchor_field.configure(0.0)
        self._guy_diameter_field.configure(0.0)
        self._driven_fold_spacing_field.configure(0.1)
        self._match_length_field.configure(0.2)
        self._match_spacing_field.configure(0.1)
        self._match_rod_diameter_field.configure(0.01)
        self._match_note.setWordWrap(True)

        self._geometry = QLabel(self)
        self._geometry.setWordWrap(True)
        self._frequency_warning = QLabel(self)
        self._frequency_warning.setWordWrap(True)
        self._frequency_warning.setVisible(False)

        self._clearance_warning = QLabel(self)
        self._clearance_warning.setWordWrap(True)
        self._clearance_warning.setVisible(False)

        self._match_warning = QLabel(self)
        self._match_warning.setWordWrap(True)
        self._match_warning.setVisible(False)

        self._starting_note = QLabel(self)
        self._starting_note.setWordWrap(True)
        self._starting_note.setVisible(False)
        self._starting_state = StartingDimensionsState(translator, self._starting_note)

        geometry_rows: list[FormRow] = [
            FormRow("field.frequency", self._frequency),
            FormRow("field.height", self._height),
            FormRow("field.azimuth", self._azimuth),
            FormRow("field.polarization", self._polarization),
            FormRow("yagi.radius", self._radius),
            FormRow("yagi.taper_length", self._taper_length),
            FormRow("yagi.taper_radius", self._taper_radius),
        ]
        if include_support_structures:
            geometry_rows.extend(
                [
                    FormRow("yagi.mast_diameter", self._mast_diameter),
                    FormRow("yagi.mast_offset", self._mast_offset),
                    FormRow("yagi.guy_count", self._guy_count),
                    FormRow("yagi.guy_anchor", self._guy_anchor),
                    FormRow("yagi.guy_diameter", self._guy_diameter),
                ]
            )
        feed_rows: list[FormRow] = [
            FormRow("field.material", self._material),
            FormRow("field.ground", self._ground),
            FormRow("field.soil_preset", self._soil),
            FormRow("field.permittivity", self._permittivity),
            FormRow("field.conductivity", self._conductivity),
            FormRow("yagi.driven", self._driven),
        ]
        if include_feed_hardware:
            feed_rows.append(FormRow(None, self._driven_folded))
            feed_rows.append(FormRow("yagi.fold_spacing", self._driven_fold_spacing))
            if include_feed_transformer:
                feed_rows.append(FormRow(self._transformer_label, self._transformer))
        if include_feed_hardware or include_match_hardware:
            feed_rows.extend(
                [
                    FormRow("yagi.match_type", self._match_type),
                    FormRow(self._match_length_label, self._match_length),
                    FormRow(self._match_spacing_label, self._match_spacing),
                    FormRow(self._match_rod_diameter_label, self._match_rod_diameter),
                    FormRow(self._match_capacitance_label, self._match_capacitance),
                ]
            )
        if not self._include_feed_hardware and not self._include_match_hardware:
            self._match_note.setVisible(False)

        self._sectioned = SectionedForm(
            (
                FormSection(tuple(geometry_rows), column=FormColumn.LEFT),
                FormSection(tuple(feed_rows), column=FormColumn.RIGHT),
            ),
            mode=FormLayoutMode.TWO_COLUMN if wide_layout else FormLayoutMode.SINGLE,
            label_factory=self._labels.label,
            target_width_px=920 if wide_layout else None,
            parent=self,
        )
        forms = self._sectioned.forms
        self._geometry_form = forms[0]
        self._feed_form = forms[1] if len(forms) > 1 else None
        for form in forms:
            self._labels.bind_form(form)

        element_buttons = QHBoxLayout()
        element_buttons.addWidget(self._add)
        element_buttons.addWidget(self._remove)
        element_buttons.addWidget(self._preset)
        element_buttons.addStretch(1)

        # UX60: the table keeps its own scroll area; it must not drive the
        # dialog width through its content size hint.
        self._table.setSizeAdjustPolicy(QAbstractScrollArea.SizeAdjustPolicy.AdjustIgnored)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        if wide_layout:
            layout.setSpacing(4)
        layout.addWidget(self._sectioned)
        layout.addWidget(self._table, 1)
        layout.addLayout(element_buttons)
        layout.addWidget(self._match_note)
        layout.addWidget(self._starting_note)
        layout.addWidget(self._geometry)
        layout.addWidget(self._frequency_warning)
        layout.addWidget(self._clearance_warning)
        layout.addWidget(self._match_warning)
        self._sectioned.apply_tab_order(
            self._table,
            self._add,
            self._remove,
            self._preset,
        )

        self._frequency.valueChanged.connect(self._frequency_changed)
        for widget in (
            self._height,
            self._azimuth,
            self._radius,
            self._taper_length,
            self._taper_radius,
            self._mast_diameter,
            self._mast_offset,
            self._guy_anchor,
            self._guy_diameter,
            self._driven_fold_spacing,
            self._transformer,
            self._match_length,
            self._match_spacing,
            self._match_rod_diameter,
            self._match_capacitance,
            self._permittivity,
            self._conductivity,
        ):
            widget.valueChanged.connect(self._emit_changed)
        self._polarization.currentIndexChanged.connect(self._emit_changed)
        self._material.currentIndexChanged.connect(self._emit_changed)
        self._guy_count.currentIndexChanged.connect(self._emit_changed)
        self._ground.currentIndexChanged.connect(self._ground_changed)
        self._driven.currentIndexChanged.connect(self._emit_changed)
        self._driven_folded.toggled.connect(self._folded_changed)
        self._match_type.currentIndexChanged.connect(self._match_changed)
        if parameters is not None:
            self.set_parameters(parameters)
        else:
            self._load_preset()
        self._update_ground_controls()
        self._update_folded_controls()
        self._update_match_controls()
        self._hide_omitted_controls()

    def _hide_omitted_controls(self) -> None:
        """Hide controls that the selected form scope does not add to a row.

        Widgets left out of every layout keep a default (0, 0) geometry and
        would otherwise paint over the first label of the form.
        """

        if not self._include_feed_hardware:
            self._driven_folded.setVisible(False)
            self._driven_fold_spacing.setVisible(False)
        if not self._include_feed_transformer:
            self._transformer.setVisible(False)
            self._transformer_label.setVisible(False)
        if not self._include_feed_hardware and not self._include_match_hardware:
            for widget in (
                self._match_type,
                self._match_length,
                self._match_spacing,
                self._match_length_label,
                self._match_spacing_label,
                self._match_rod_diameter,
                self._match_rod_diameter_label,
                self._match_capacitance,
                self._match_capacitance_label,
                self._match_note,
                self._match_warning,
            ):
                widget.setVisible(False)
        if not self._include_support_structures:
            for widget in (
                self._mast_diameter,
                self._mast_offset,
                self._guy_count,
                self._guy_anchor,
                self._guy_diameter,
            ):
                widget.setVisible(False)

    def _emit_changed(self, *_args: object) -> None:
        if not self._updating:
            self._update_geometry()
            self.changed.emit()

    def _frequency_changed(self, value: float) -> None:
        previous = self._last_frequency_mhz
        self._last_frequency_mhz = value
        if self._updating:
            return
        if not self._starting_state.pristine:
            self._starting_state.show_stale(value)
            self._emit_changed()
            return
        if previous <= 0.0 or value <= 0.0:
            self._emit_changed()
            return
        if math.isclose(previous, value, rel_tol=1e-12, abs_tol=1e-12):
            self._emit_changed()
            return
        scale = previous / value
        scaled: dict[tuple[int, int], float] = {}
        for row in range(self._table.rowCount()):
            for column in (1, 2):
                cell = self._table.item(row, column)
                if cell is None:
                    continue
                try:
                    scaled[(row, column)] = self._table_value_m(cell.text()) * scale
                except ValueError:
                    continue
        if scaled:
            self._table_unit = self._display_units.table_unit(scaled.values())
            self._retranslate_table_headers()
        self._updating = True
        try:
            for (row, column), value_m in scaled.items():
                cell = self._table.item(row, column)
                if cell is not None:
                    cell.setText(self._table_value(value_m))
        finally:
            self._updating = False
        self._starting_state.mark_pristine(frequency_mhz=value)
        self._refresh_driven_values()
        self._update_geometry()
        self.changed.emit()

    def _ground_changed(self, *_args: object) -> None:
        self._update_ground_controls()
        self._emit_changed()

    def _folded_changed(self, *_args: object) -> None:
        if self._driven_folded.isChecked():
            index = self._match_type.findData(YagiMatchType.NONE.value)
            if index >= 0:
                self._match_type.setCurrentIndex(index)
            if self._include_feed_transformer and math.isclose(
                self._transformer.value(),
                1.0,
                abs_tol=1e-9,
            ):
                self._transformer.setValue(YAGI_FOLDED_REFERENCE_TRANSFORMER_RATIO)
        elif self._include_feed_transformer:
            self._transformer.setValue(1.0)
        self._update_folded_controls()
        self._update_match_controls()
        self._emit_changed()

    def _match_changed(self, *_args: object) -> None:
        self._update_match_controls()
        self._emit_changed()

    def _update_folded_controls(self) -> None:
        folded = self._driven_folded.isChecked()
        self._driven_fold_spacing.setEnabled(folded)
        self._match_type.setEnabled(not folded)
        show_transformer = folded and self._include_feed_transformer
        self._transformer_label.setVisible(show_transformer)
        self._transformer.setVisible(show_transformer)
        self._transformer.setEnabled(show_transformer)

    def _update_match_controls(self) -> None:
        match_type = self._selected_match_type()
        active = match_type in {YagiMatchType.BETA_HAIRPIN, YagiMatchType.GAMMA}
        gamma = match_type is YagiMatchType.GAMMA
        self._match_length.setEnabled(active)
        self._match_spacing.setEnabled(active)
        self._match_rod_diameter.setEnabled(gamma)
        self._match_capacitance.setEnabled(gamma)
        for widget in (
            self._match_rod_diameter_label,
            self._match_rod_diameter,
            self._match_capacitance_label,
            self._match_capacitance,
        ):
            widget.setVisible(gamma and self._include_match_hardware)
        self._match_note.setVisible(gamma and self._include_match_hardware)
        self._labels.set_key(
            self._match_length_label,
            "yagi.gamma_rod_length" if gamma else "yagi.match_length",
        )
        self._labels.set_key(
            self._match_spacing_label,
            "yagi.gamma_spacing" if gamma else "yagi.match_spacing",
        )

    def _selected_match_type(self) -> YagiMatchType:
        return YagiMatchType(str(self._match_type.currentData()))

    def _retranslate_table_headers(self) -> None:
        self._table.setHorizontalHeaderLabels(
            [
                self._translator.t("yagi.element"),
                f"{self._translator.t('yagi.position')} ({self._table_unit})",
                f"{self._translator.t('yagi.length')} ({self._table_unit})",
                self._translator.t("yagi.radius"),
            ]
        )
        fit_header_sections(self._table)

    def retranslate(self) -> None:
        self._ground_presets.retranslate()
        self._labels.retranslate()
        self._retranslate_table_headers()
        self._add.setText(self._translator.t("yagi.add_element"))
        self._remove.setText(self._translator.t("yagi.remove_element"))
        self._preset.setText(self._translator.t("yagi.nbs_preset"))
        apply_help(self._add, self._translator, "yagi.add_element")
        apply_help(self._remove, self._translator, "yagi.remove_element")
        apply_help(self._preset, self._translator, "yagi.nbs_preset")
        self._starting_state.retranslate()
        self._driven_folded.setText(self._translator.t("yagi.folded_driven"))
        set_help_text(
            self._driven_folded,
            self._translator.t(
                "yagi.folded_hint" if self._include_feed_transformer else "yagi.folded_stack_hint"
            ),
        )
        self._match_type.setItemText(0, self._translator.t("yagi.match_none"))
        self._match_type.setItemText(1, self._translator.t("yagi.match_beta_hairpin"))
        self._match_type.setItemText(2, self._translator.t("yagi.match_gamma"))
        set_help_text(self._match_type, self._translator.t("yagi.match_hint"))
        self._match_note.setText(self._translator.t("yagi.gamma_note"))
        self._labels.retranslate()
        self._update_match_controls()
        retranslate_combo(
            self._polarization,
            self._translator,
            ("orientation.horizontal", "orientation.vertical"),
        )
        set_help_text(self._polarization, self._translator.t("yagi.polarization_hint"))
        retranslate_material_combo(self._material, self._translator)
        retranslate_combo(
            self._ground,
            self._translator,
            ("ground.free_space", "ground.perfect", "ground.finite"),
        )
        self._update_geometry()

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

    def _selected_polarization(self) -> Polarization:
        return Polarization(str(self._polarization.currentData()))

    def _longest_element_m(self) -> float:
        lengths: list[float] = []
        for row in range(self._table.rowCount()):
            cell = self._table.item(row, 2)
            if cell is None:
                continue
            try:
                lengths.append(self._table_value_m(cell.text()))
            except ValueError:
                continue
        return max(lengths, default=0.0)

    def _update_clearance_warning(self) -> None:
        vertical = self._selected_polarization() is Polarization.VERTICAL
        required = self._longest_element_m() / 2.0
        current = self._height_field.value_m()
        invalid = vertical and required > 0.0 and current <= required
        self._clearance_warning.setText(
            self._translator.t(
                "yagi.clearance_warning",
                height=f"{length_from_m(required, self._unit_system):.3f}",
                unit=self._translator.t(length_unit_key(self._unit_system)),
            )
            if invalid
            else ""
        )
        self._clearance_warning.setVisible(invalid)

    def _radius_m(self) -> float:
        return radius_to_m(self._radius.value(), self._unit_system)

    def _table_value(self, value_m: float) -> str:
        value = value_m / self._display_units.meters_per_unit(self._table_unit)
        return f"{value:.{self._display_units.decimals_for(self._table_unit)}f}"

    def _table_value_m(self, text: str) -> float:
        return float(text) * self._display_units.meters_per_unit(self._table_unit)

    def _set_table_unit_from_elements(self, elements: tuple[YagiElement, ...]) -> None:
        values = [value for element in elements for value in (element.position_m, element.length_m)]
        self._table_unit = self._display_units.table_unit(values)
        self._retranslate_table_headers()

    def _append_element(self, element: YagiElement) -> None:
        row = self._table.rowCount()
        self._table.insertRow(row)
        values = (
            f"element-{row + 1}",
            self._table_value(element.position_m),
            self._table_value(element.length_m),
            f"{radius_from_m(element.radius_m, self._unit_system):.4f}",
        )
        previous_updating = self._updating
        self._updating = True
        try:
            for column, value in enumerate(values):
                self._table.setItem(row, column, QTableWidgetItem(value))
        finally:
            self._updating = previous_updating
        self._refresh_driven_values()

    def _table_edited(self, _item: object) -> None:
        if not self._updating:
            self._starting_state.mark_non_pristine()
        self._refresh_driven_values()

    def _load_preset(self) -> None:
        try:
            yagi = nbs_five_element(
                frequency_hz=self._frequency.value() * 1_000_000.0,
                height_m=self._height_field.value_m(),
                azimuth_deg=self._azimuth.value(),
                polarization=self._selected_polarization(),
                material=self._selected_material(),
                ground=self._ground_model(),
                radius_m=self._radius_m(),
                folded_driven=self._driven_folded.isChecked(),
                folded_spacing_m=self._driven_fold_spacing_field.value_m(),
            )
        except ValueError:
            self._update_clearance_warning()
            return
        self._table.setRowCount(0)
        self._set_table_unit_from_elements(yagi.elements)
        self._updating = True
        try:
            for element in yagi.elements:
                self._append_element(element)
        finally:
            self._updating = False
        index = self._driven.findData(yagi.driven_index)
        if index >= 0:
            self._driven.setCurrentIndex(index)
        self._transformer.setValue(yagi.transformer_ratio)
        self._starting_state.mark_pristine(frequency_mhz=self._frequency.value())
        self._update_geometry()

    def mark_starting_dimensions_pristine(self) -> None:
        """Mark the current element table as generated for its design frequency."""

        self._starting_state.mark_pristine()

    def _refresh_driven_values(self, *_args: object) -> None:
        current = self._driven.currentData()
        self._driven.blockSignals(True)
        self._driven.clear()
        for row in range(self._table.rowCount()):
            cell = self._table.item(row, 0)
            if cell is not None and cell.text().strip():
                self._driven.addItem(cell.text().strip(), row)
        self._driven.blockSignals(False)
        if isinstance(current, int):
            index = self._driven.findData(current)
            if index >= 0:
                self._driven.setCurrentIndex(index)
        if not self._updating:
            self._emit_changed()

    def _add_element(self) -> None:
        wavelength = 299_792_458.0 / (self._frequency.value() * 1_000_000.0)
        last_position = 0.0
        if self._table.rowCount():
            cell = self._table.item(self._table.rowCount() - 1, 1)
            if cell is not None:
                last_position = self._table_value_m(cell.text())
        self._append_element(
            YagiElement(
                position_m=last_position + 0.2 * wavelength,
                length_m=0.44 * wavelength,
                radius_m=self._radius_m(),
            )
        )
        self._starting_state.mark_non_pristine()

    def _remove_element(self) -> None:
        rows = sorted({index.row() for index in self._table.selectedIndexes()}, reverse=True)
        for row in rows:
            self._table.removeRow(row)
        self._starting_state.mark_non_pristine()
        self._refresh_driven_values()

    def _element_from_row(self, row: int) -> YagiElement:
        def text(column: int) -> str:
            cell = self._table.item(row, column)
            return cell.text().strip() if cell is not None else ""

        return YagiElement(
            position_m=self._table_value_m(text(1)),
            length_m=self._table_value_m(text(2)),
            radius_m=radius_to_m(float(text(3)), self._unit_system),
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
        apply_radius_units(self._translator, unit_system, self._taper_radius)
        for field in (
            self._height_field,
            self._taper_length_field,
            self._mast_diameter_field,
            self._mast_offset_field,
            self._guy_anchor_field,
            self._guy_diameter_field,
            self._driven_fold_spacing_field,
            self._match_length_field,
            self._match_spacing_field,
            self._match_rod_diameter_field,
        ):
            field.set_display_units(self._display_units)
        if parameters is not None:
            self.set_parameters(parameters)
            if was_pristine:
                self.mark_starting_dimensions_pristine()

    def set_parameters(self, parameters: YagiParameters) -> None:
        self._updating = True
        try:
            self._last_frequency_mhz = parameters.frequency_hz / 1_000_000.0
            self._frequency.setValue(parameters.frequency_hz / 1_000_000.0)
            self._height_field.configure(parameters.height_m)
            self._azimuth.setValue(parameters.azimuth_deg)
            polarization_index = self._polarization.findData(parameters.polarization.value)
            if polarization_index >= 0:
                self._polarization.setCurrentIndex(polarization_index)
            if parameters.elements:
                self._radius.setValue(
                    radius_from_m(parameters.elements[0].radius_m, self._unit_system)
                )
            self._taper_length_field.configure(parameters.taper_tip_length_m)
            self._taper_radius.setValue(
                radius_from_m(parameters.taper_tip_radius_m, self._unit_system)
            )
            self._mast_diameter_field.configure(parameters.mast_diameter_m)
            self._mast_offset_field.configure(parameters.mast_offset_m)
            guy_index = self._guy_count.findData(parameters.guy_count)
            if guy_index >= 0:
                self._guy_count.setCurrentIndex(guy_index)
            self._guy_anchor_field.configure(parameters.guy_anchor_radius_m)
            self._guy_diameter_field.configure(parameters.guy_diameter_m)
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
            self._driven_folded.setChecked(parameters.driven_folded)
            self._driven_fold_spacing_field.configure(parameters.driven_fold_spacing_m)
            self._transformer.setValue(
                parameters.transformer_ratio if self._include_feed_transformer else 1.0
            )
            match_index = self._match_type.findData(parameters.match_type.value)
            if match_index >= 0:
                self._match_type.setCurrentIndex(match_index)
            self._match_length_field.configure(parameters.match_length_m)
            self._match_spacing_field.configure(parameters.match_spacing_m)
            self._match_rod_diameter_field.configure(parameters.match_rod_diameter_m)
            self._match_capacitance.setValue(parameters.match_capacitance_f * 1e12)
            self._table.setRowCount(0)
            self._set_table_unit_from_elements(parameters.elements)
            for element in parameters.elements:
                self._append_element(element)
            index = self._driven.findData(parameters.driven_index)
            if index >= 0:
                self._driven.setCurrentIndex(index)
        finally:
            self._updating = False
        self._starting_state.mark_non_pristine()
        self._update_ground_controls()
        self._update_folded_controls()
        self._update_match_controls()
        self._update_geometry()

    def set_frequency_hz(self, frequency_hz: float) -> None:
        self._frequency.setValue(frequency_hz / 1_000_000.0)

    def _update_match_warning(self) -> None:
        driven_row = self._driven.currentData()
        if not isinstance(driven_row, int):
            self._match_warning.setVisible(False)
            return
        try:
            driven = self._element_from_row(driven_row)
            radius_m = driven.radius_m
        except (ValueError, TypeError):
            self._match_warning.setVisible(False)
            return
        invalid: list[str] = []
        match_type = self._selected_match_type()
        if self._driven_folded.isChecked():
            spacing_m = self._driven_fold_spacing_field.value_m()
            if spacing_m <= 2.0 * radius_m:
                invalid.append(
                    self._translator.t(
                        "yagi.fold_spacing_clearance",
                        minimum=f"{length_from_m(2.0 * radius_m, self._unit_system):.3f}",
                        unit=self._translator.t(length_unit_key(self._unit_system)),
                    )
                )
        if match_type is YagiMatchType.BETA_HAIRPIN:
            spacing_m = self._match_spacing_field.value_m()
            length_m = self._match_length_field.value_m()
            minimum = 2.0 * radius_m
            if spacing_m <= minimum or length_m <= minimum:
                invalid.append(
                    self._translator.t(
                        "yagi.match_clearance_warning",
                        minimum=f"{length_from_m(minimum, self._unit_system):.3f}",
                        unit=self._translator.t(length_unit_key(self._unit_system)),
                    )
                )
        if match_type is YagiMatchType.GAMMA:
            unit = self._translator.t(length_unit_key(self._unit_system))
            length_m = self._match_length_field.value_m()
            spacing_m = self._match_spacing_field.value_m()
            rod_radius_m = self._match_rod_diameter_field.value_m() / 2.0
            if length_m >= driven.length_m / 2.0:
                invalid.append(
                    self._translator.t(
                        "yagi.gamma_length_warning",
                        maximum=f"{length_from_m(driven.length_m / 2.0, self._unit_system):.3f}",
                        unit=unit,
                    )
                )
            minimum = radius_m + rod_radius_m
            if spacing_m <= minimum:
                invalid.append(
                    self._translator.t(
                        "yagi.gamma_spacing_warning",
                        minimum=f"{length_from_m(minimum, self._unit_system):.3f}",
                        unit=unit,
                    )
                )
        if match_type is not YagiMatchType.NONE and self._taper_length_field.value_m() > 0.0:
            invalid.append(self._translator.t("yagi.taper_match_warning"))
        self._match_warning.setText(" ".join(invalid))
        self._match_warning.setVisible(bool(invalid))

    def _update_geometry(self) -> None:
        self._update_clearance_warning()
        self._update_match_warning()
        try:
            parameters = self.parameters()
        except (ValueError, TypeError):
            self._geometry.setText("")
            return
        positions = [element.position_m for element in parameters.elements]
        unit = self._translator.t(length_unit_key(self._unit_system))
        wavelength = 299_792_458.0 / parameters.frequency_hz
        lengths = [element.length_m for element in parameters.elements]
        mismatch = bool(lengths) and any(
            not 0.35 * wavelength <= length <= 0.65 * wavelength for length in lengths
        )
        self._frequency_warning.setText(
            self._translator.t("yagi.frequency_mismatch") if mismatch else ""
        )
        self._frequency_warning.setVisible(mismatch)
        geometry = self._translator.t(
            "yagi.geometry",
            count=len(parameters.elements),
            boom=f"{length_from_m(max(positions) - min(positions), self._unit_system):.2f}",
            unit=unit,
        )
        if parameters.driven_folded:
            geometry += " · " + self._translator.t(
                "yagi.folded_geometry",
                spacing=f"{length_from_m(parameters.driven_fold_spacing_m, self._unit_system):.3f}",
                unit=unit,
            )
            if parameters.transformer_ratio != 1.0:
                geometry += " · " + self._translator.t(
                    "yagi.transformer_geometry",
                    ratio=f"{parameters.transformer_ratio:g}",
                )
        if parameters.match_type is YagiMatchType.BETA_HAIRPIN:
            geometry += " · " + self._translator.t(
                "yagi.match_geometry",
                length=f"{length_from_m(parameters.match_length_m, self._unit_system):.3f}",
                spacing=f"{length_from_m(parameters.match_spacing_m, self._unit_system):.3f}",
                unit=unit,
            )
        if parameters.match_type is YagiMatchType.GAMMA:
            geometry += " · " + self._translator.t(
                "yagi.gamma_geometry",
                length=f"{length_from_m(parameters.match_length_m, self._unit_system):.3f}",
                spacing=f"{length_from_m(parameters.match_spacing_m, self._unit_system):.3f}",
                diameter=f"{length_from_m(parameters.match_rod_diameter_m, self._unit_system):.3f}",
                capacitance=f"{parameters.match_capacitance_f * 1e12:.3f}",
                unit=unit,
            )
        if parameters.is_tapered:
            geometry += " · " + self._translator.t(
                "yagi.taper_geometry",
                length=f"{length_from_m(parameters.taper_tip_length_m, self._unit_system):.3f}",
                radius=f"{radius_from_m(parameters.taper_tip_radius_m, self._unit_system):.4f}",
                unit=unit,
                radius_unit=self._translator.t(radius_unit_key(self._unit_system)),
            )
        self._geometry.setText(geometry)

    def parameters(self) -> YagiParameters:
        driven_row = self._driven.currentData()
        if not isinstance(driven_row, int):
            raise ValueError("select a driven element")
        rows = [(row, self._element_from_row(row)) for row in range(self._table.rowCount())]
        rows.sort(key=lambda item: item[1].position_m)
        driven_index = next(
            index for index, (row, _element) in enumerate(rows) if row == driven_row
        )
        taper_length_m = self._taper_length_field.value_m()
        return YagiParameters(
            frequency_hz=self._frequency.value() * 1_000_000.0,
            elements=tuple(element for _row, element in rows),
            height_m=self._height_field.value_m(),
            taper_tip_length_m=taper_length_m,
            taper_tip_radius_m=(
                radius_to_m(self._taper_radius.value(), self._unit_system)
                if taper_length_m > 0.0
                else 0.0
            ),
            mast_diameter_m=(
                self._mast_diameter_field.value_m() if self._include_support_structures else 0.0
            ),
            mast_offset_m=(
                self._mast_offset_field.value_m() if self._include_support_structures else 0.0
            ),
            guy_count=(
                int(self._guy_count.currentData() or 0) if self._include_support_structures else 0
            ),
            guy_anchor_radius_m=(
                self._guy_anchor_field.value_m() if self._include_support_structures else 0.0
            ),
            guy_diameter_m=(
                self._guy_diameter_field.value_m() if self._include_support_structures else 0.0
            ),
            driven_index=driven_index,
            driven_folded=(
                self._driven_folded.isChecked() if self._include_feed_hardware else False
            ),
            driven_fold_spacing_m=self._driven_fold_spacing_field.value_m(),
            match_type=(
                self._selected_match_type() if self._include_match_hardware else YagiMatchType.NONE
            ),
            match_length_m=self._match_length_field.value_m(),
            match_spacing_m=self._match_spacing_field.value_m(),
            match_rod_diameter_m=self._match_rod_diameter_field.value_m(),
            match_capacitance_f=self._match_capacitance.value() * 1e-12,
            transformer_ratio=(
                self._transformer.value()
                if self._include_feed_hardware
                and self._include_feed_transformer
                and self._driven_folded.isChecked()
                else 1.0
            ),
            azimuth_deg=self._azimuth.value(),
            polarization=self._selected_polarization(),
            material=self._selected_material(),
            ground=self._ground_model(),
        )
