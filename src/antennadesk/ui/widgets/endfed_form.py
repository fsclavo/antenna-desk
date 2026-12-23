# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Inline editor for an end-fed wire."""

from __future__ import annotations

import math
from dataclasses import replace

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from ...domain.antennas.common_mode import CommonModeChoke
from ...domain.antennas.endfed import (
    DEFAULT_BEND_VERTICAL_LENGTH_M,
    DEFAULT_FEED_SECTION_LENGTH_M,
    DEFAULT_INSTALLATION_RETURN_LENGTH_M,
    EFHW_PRESET_LENGTHS_M,
    EndFedParameters,
    EndFedPreset,
    EndFedReturnPath,
    EndFedTransformerLossModel,
    EndFedTransformerModel,
    efhw_parameters,
    endfed_model_warning_keys,
    shortened_efhw_40_10_parameters,
    shortened_efhw_80_10_parameters,
)
from ...domain.antennas.matching_network import (
    LNetwork,
    MatchingNetwork,
    PiNetwork,
    TNetwork,
)
from ...domain.antennas.materials import COPPER, ConductorMaterial
from ...domain.common import units
from ...domain.design.component_calculators import inductive_reactance_ohm
from ...domain.design.formulas import half_wave_length_m
from ...domain.design.matching_resolution import resolve_matching_network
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


class EndFedForm(QWidget):
    changed = Signal()
    matching_network_edit_requested = Signal()
    matching_network_remove_requested = Signal()
    design_matching_network_requested = Signal()

    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parameters: EndFedParameters | None = None,
        parent: QWidget | None = None,
        *,
        preset: EndFedPreset = EndFedPreset.STANDARD,
        show_override_actions: bool = True,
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
        self._preset = EndFedPreset(preset)
        self._project_matching_network: MatchingNetwork | None = None
        self._show_override_actions = show_override_actions

        self._frequency = QDoubleSpinBox(self)
        self._frequency.setRange(0.1, 100_000.0)
        self._frequency.setDecimals(6)
        self._frequency.setSuffix(" MHz")
        self._frequency.setValue(7.1)

        self._length = QDoubleSpinBox(self)
        self._length.setDecimals(3)
        self._length.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._length.setValue(length_from_m(20.0, unit_system))

        self._feed_section = QDoubleSpinBox(self)
        self._feed_section.setRange(0.0, 100_000.0)
        self._feed_section.setDecimals(3)
        self._feed_section.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._feed_section.setValue(length_from_m(DEFAULT_FEED_SECTION_LENGTH_M, unit_system))
        set_help_text(self._feed_section, translator.t("endfed.feed_section_hint"))

        self._feed_height = QDoubleSpinBox(self)
        self._feed_height.setDecimals(3)
        self._feed_height.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._feed_height.setValue(length_from_m(10.0, unit_system))

        self._end_height = QDoubleSpinBox(self)
        self._end_height.setDecimals(3)
        self._end_height.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._end_height.setValue(length_from_m(10.0, unit_system))

        self._bend_enabled = QCheckBox(translator.t("endfed.bend_enabled"), self)
        self._bend_enabled.setChecked(False)
        self._bend_vertical = QDoubleSpinBox(self)
        self._bend_vertical.setRange(0.0, 100_000.0)
        self._bend_vertical.setDecimals(3)
        self._bend_vertical.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._bend_vertical.setValue(length_from_m(DEFAULT_BEND_VERTICAL_LENGTH_M, unit_system))
        self._bend_horizontal = QLabel(self)
        self._bend_horizontal.setWordWrap(True)

        self._transformer = QDoubleSpinBox(self)
        self._transformer.setRange(1.0, 100_000.0)
        self._transformer.setDecimals(1)
        self._transformer.setValue(49.0)
        self._transformer.setSuffix(":1")

        self._transformer_model = QComboBox(self)
        for model in EndFedTransformerModel:
            self._transformer_model.addItem(
                translator.t(f"endfed.transformer_model.{model.value}"),
                model.value,
            )
        set_help_text(self._transformer_model, translator.t("endfed.transformer_model_hint"))
        self._transformer_model.currentIndexChanged.connect(self._transformer_model_changed)

        self._transformer_loss_model = QComboBox(self)
        for loss_model in EndFedTransformerLossModel:
            self._transformer_loss_model.addItem(
                translator.t(f"endfed.transformer_loss_model.{loss_model.value}"),
                loss_model.value,
            )
        set_help_text(
            self._transformer_loss_model, translator.t("endfed.transformer_loss_model_hint")
        )
        self._transformer_loss_model.currentIndexChanged.connect(
            self._transformer_loss_model_changed
        )
        self._transformer.valueChanged.connect(self._transformer_ratio_changed)

        self._matching_capacitance = QDoubleSpinBox(self)
        self._matching_capacitance.setRange(0.0, 100_000.0)
        self._matching_capacitance.setDecimals(2)
        self._matching_capacitance.setSuffix(" pF")
        self._matching_capacitance.setValue(0.0)
        set_help_text(self._matching_capacitance, translator.t("endfed.matching_capacitance_hint"))

        self._transformer_leakage = QDoubleSpinBox(self)
        self._transformer_leakage.setRange(0.0, 100_000.0)
        self._transformer_leakage.setDecimals(3)
        self._transformer_leakage.setSuffix(" µH")
        self._transformer_leakage.setValue(0.0)
        set_help_text(self._transformer_leakage, translator.t("endfed.transformer_leakage_hint"))

        self._matching_override = QLabel(self)
        self._matching_override.setWordWrap(True)
        self._matching_override.setStyleSheet("color: #8a5a00;")
        self._matching_override_edit = QPushButton(self)
        self._matching_override_edit.setFlat(True)
        self._matching_override_edit.clicked.connect(self.matching_network_edit_requested)
        self._matching_override_remove = QPushButton(self)
        self._matching_override_remove.setFlat(True)
        self._matching_override_remove.clicked.connect(self.matching_network_remove_requested)
        self._matching_override_actions = QWidget(self)
        matching_override_actions = QHBoxLayout(self._matching_override_actions)
        matching_override_actions.setContentsMargins(0, 0, 0, 0)
        matching_override_actions.addWidget(self._matching_override_edit)
        matching_override_actions.addWidget(self._matching_override_remove)
        matching_override_actions.addStretch(1)
        self._matching_override_widget = QWidget(self)
        matching_override_layout = QVBoxLayout(self._matching_override_widget)
        matching_override_layout.setContentsMargins(0, 0, 0, 0)
        matching_override_layout.addWidget(self._matching_override)
        matching_override_layout.addWidget(self._matching_override_actions)
        self._matching_override_widget.setVisible(False)

        self._loading_coil_group = QGroupBox(translator.t("endfed.loading_coil"), self)
        self._loading_coil_group.setCheckable(True)
        self._loading_coil_group.setChecked(False)
        coil_form = QFormLayout(self._loading_coil_group)
        configure_form_layout(coil_form)
        self._loading_coil_offset = QDoubleSpinBox(self._loading_coil_group)
        self._loading_coil_offset.setDecimals(3)
        self._loading_coil_offset.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._loading_coil_offset.setRange(0.0, 100_000.0)
        self._loading_coil_inductance = QDoubleSpinBox(self._loading_coil_group)
        self._loading_coil_inductance.setRange(0.0, 1_000_000.0)
        self._loading_coil_inductance.setDecimals(3)
        self._loading_coil_inductance.setSuffix(" µH")
        self._loading_coil_resistance = QDoubleSpinBox(self._loading_coil_group)
        self._loading_coil_resistance.setRange(0.0, 10_000.0)
        self._loading_coil_resistance.setDecimals(3)
        self._loading_coil_resistance.setSuffix(" Ω")
        self._loading_coil_q = QLabel(self._loading_coil_group)
        coil_form.addRow(
            self._labels.label("endfed.loading_coil_offset"),
            self._loading_coil_offset,
        )
        coil_form.addRow(
            self._labels.label("endfed.loading_coil_inductance"),
            self._loading_coil_inductance,
        )
        coil_form.addRow(
            self._labels.label("endfed.loading_coil_resistance"),
            self._loading_coil_resistance,
        )
        coil_form.addRow(
            self._labels.label("endfed.loading_coil_q"),
            self._loading_coil_q,
        )
        self._labels.bind_form(coil_form)

        self._design_network_group = QGroupBox(
            translator.t("endfed.design_matching_network"),
            self,
        )
        self._design_network_group.setCheckable(True)
        self._design_network_group.setChecked(False)
        self._design_network_group.setToolTip(translator.t("endfed.design_matching_network_hint"))
        apply_help(
            self._design_network_group,
            translator,
            "endfed.design_matching_network",
        )
        design_form = QFormLayout(self._design_network_group)
        configure_form_layout(design_form)
        self._design_topology = QComboBox(self._design_network_group)
        for topology in ("l", "pi", "t"):
            self._design_topology.addItem(
                translator.t(f"endfed.design_matching_topology.{topology}"),
                topology,
            )
        design_form.addRow(
            self._labels.label("endfed.design_matching_topology", self._design_topology),
            self._design_topology,
        )

        self._design_loaded_q = QDoubleSpinBox(self._design_network_group)
        self._design_loaded_q.setRange(0.0, 100.0)
        self._design_loaded_q.setDecimals(2)
        self._design_loaded_q.setValue(0.0)
        self._design_loaded_q.setSpecialValueText(
            translator.t("endfed.design_matching_loaded_q_auto")
        )
        apply_help(
            self._design_loaded_q,
            translator,
            "endfed.design_matching_loaded_q",
        )
        self._design_loaded_q_widget = QWidget(self._design_network_group)
        loaded_q_form = QFormLayout(self._design_loaded_q_widget)
        configure_form_layout(loaded_q_form)
        loaded_q_form.setContentsMargins(0, 0, 0, 0)
        loaded_q_form.addRow(
            self._labels.label(
                "endfed.design_matching_loaded_q",
                self._design_loaded_q,
            ),
            self._design_loaded_q,
        )
        design_form.addRow(self._design_loaded_q_widget)

        def network_spin(suffix: str) -> QDoubleSpinBox:
            box = QDoubleSpinBox(self._design_network_group)
            box.setRange(0.0, 1_000_000.0)
            box.setDecimals(3)
            box.setSuffix(suffix)
            return box

        self._design_series_l = network_spin(" µH")
        self._design_series_c = network_spin(" pF")
        self._design_shunt_l = network_spin(" µH")
        self._design_shunt_c = network_spin(" pF")
        self._design_input_shunt_l = network_spin(" µH")
        self._design_input_shunt_c = network_spin(" pF")
        self._design_output_shunt_l = network_spin(" µH")
        self._design_output_shunt_c = network_spin(" pF")
        self._design_input_series_l = network_spin(" µH")
        self._design_input_series_c = network_spin(" pF")
        self._design_output_series_l = network_spin(" µH")
        self._design_output_series_c = network_spin(" pF")
        self._design_shunt_at_input = QCheckBox(
            translator.t("endfed.design_matching_shunt_at_input"),
            self._design_network_group,
        )
        apply_help(
            self._design_shunt_at_input,
            translator,
            "endfed.design_matching_shunt_at_input",
        )

        self._design_series_widget = QWidget(self._design_network_group)
        series_form = QFormLayout(self._design_series_widget)
        configure_form_layout(series_form)
        series_form.setContentsMargins(0, 0, 0, 0)
        series_form.addRow(
            self._labels.label("endfed.design_matching_series_l", self._design_series_l),
            self._design_series_l,
        )
        series_form.addRow(
            self._labels.label("endfed.design_matching_series_c", self._design_series_c),
            self._design_series_c,
        )

        self._design_shunt_widget = QWidget(self._design_network_group)
        shunt_form = QFormLayout(self._design_shunt_widget)
        configure_form_layout(shunt_form)
        shunt_form.setContentsMargins(0, 0, 0, 0)
        shunt_form.addRow(
            self._labels.label("endfed.design_matching_shunt_l", self._design_shunt_l),
            self._design_shunt_l,
        )
        shunt_form.addRow(
            self._labels.label("endfed.design_matching_shunt_c", self._design_shunt_c),
            self._design_shunt_c,
        )
        shunt_form.addRow(self._design_shunt_at_input)

        self._design_pi_widget = QWidget(self._design_network_group)
        pi_form = QFormLayout(self._design_pi_widget)
        configure_form_layout(pi_form)
        pi_form.setContentsMargins(0, 0, 0, 0)
        pi_form.addRow(
            self._labels.label(
                "endfed.design_matching_input_shunt_l",
                self._design_input_shunt_l,
            ),
            self._design_input_shunt_l,
        )
        pi_form.addRow(
            self._labels.label(
                "endfed.design_matching_input_shunt_c",
                self._design_input_shunt_c,
            ),
            self._design_input_shunt_c,
        )
        pi_form.addRow(
            self._labels.label(
                "endfed.design_matching_output_shunt_l",
                self._design_output_shunt_l,
            ),
            self._design_output_shunt_l,
        )
        pi_form.addRow(
            self._labels.label(
                "endfed.design_matching_output_shunt_c",
                self._design_output_shunt_c,
            ),
            self._design_output_shunt_c,
        )

        self._design_t_widget = QWidget(self._design_network_group)
        t_form = QFormLayout(self._design_t_widget)
        configure_form_layout(t_form)
        t_form.setContentsMargins(0, 0, 0, 0)
        t_form.addRow(
            self._labels.label(
                "endfed.design_matching_input_series_l",
                self._design_input_series_l,
            ),
            self._design_input_series_l,
        )
        t_form.addRow(
            self._labels.label(
                "endfed.design_matching_input_series_c",
                self._design_input_series_c,
            ),
            self._design_input_series_c,
        )
        t_form.addRow(
            self._labels.label(
                "endfed.design_matching_output_series_l",
                self._design_output_series_l,
            ),
            self._design_output_series_l,
        )
        t_form.addRow(
            self._labels.label(
                "endfed.design_matching_output_series_c",
                self._design_output_series_c,
            ),
            self._design_output_series_c,
        )

        design_form.addRow(self._design_series_widget)
        design_form.addRow(self._design_shunt_widget)
        design_form.addRow(self._design_pi_widget)
        design_form.addRow(self._design_t_widget)
        self._design_network_auto = QPushButton(
            translator.t("endfed.design_matching_auto"),
            self._design_network_group,
        )
        self._design_network_auto.clicked.connect(self.design_matching_network_requested.emit)
        apply_help(
            self._design_network_auto,
            translator,
            "endfed.design_matching_auto",
        )
        design_form.addRow(self._design_network_auto)
        self._design_network_group.toggled.connect(self._design_network_toggled)
        self._design_topology.currentIndexChanged.connect(self._design_topology_changed)
        self._update_design_topology_visibility()

        self._counterpoise_enabled = QCheckBox(translator.t("endfed.counterpoise_enabled"), self)
        self._counterpoise_enabled.setChecked(False)

        self._counterpoise_length = QDoubleSpinBox(self)
        self._counterpoise_length.setRange(0.0, 100_000.0)
        self._counterpoise_length.setDecimals(3)
        self._counterpoise_length.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._counterpoise_length.setValue(0.0)

        self._counterpoise_height = QDoubleSpinBox(self)
        self._counterpoise_height.setRange(0.0, 100_000.0)
        self._counterpoise_height.setDecimals(3)
        self._counterpoise_height.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._counterpoise_height.setValue(length_from_m(0.1, unit_system))

        self._counterpoise_azimuth = QDoubleSpinBox(self)
        self._counterpoise_azimuth.setRange(0.0, 360.0)
        self._counterpoise_azimuth.setDecimals(1)
        self._counterpoise_azimuth.setSuffix("°")
        self._counterpoise_azimuth.setValue(180.0)

        self._installation_return = QDoubleSpinBox(self)
        self._installation_return.setRange(0.0, 100_000.0)
        self._installation_return.setDecimals(3)
        self._installation_return.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._installation_return.setValue(
            length_from_m(DEFAULT_INSTALLATION_RETURN_LENGTH_M, unit_system)
        )
        set_help_text(self._installation_return, translator.t("endfed.installation_return_hint"))

        self._length_field = LengthField(
            self._length,
            LengthFieldSpec(0.0001, 10_000.0, scale_hint="mm"),
            translator,
            self._display_units,
        )
        self._feed_section_field = LengthField(
            self._feed_section,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="mm"),
            translator,
            self._display_units,
        )
        self._feed_height_field = LengthField(
            self._feed_height,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._end_height_field = LengthField(
            self._end_height,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._bend_vertical_field = LengthField(
            self._bend_vertical,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._loading_coil_offset_field = LengthField(
            self._loading_coil_offset,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._counterpoise_length_field = LengthField(
            self._counterpoise_length,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._counterpoise_height_field = LengthField(
            self._counterpoise_height,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._installation_return_field = LengthField(
            self._installation_return,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._length_field.configure(20.0)
        self._feed_section_field.configure(DEFAULT_FEED_SECTION_LENGTH_M)
        self._feed_height_field.configure(10.0)
        self._end_height_field.configure(10.0)
        self._bend_vertical_field.configure(DEFAULT_BEND_VERTICAL_LENGTH_M)
        self._loading_coil_offset_field.configure(0.0)
        self._counterpoise_length_field.configure(0.0)
        self._counterpoise_height_field.configure(0.1)
        self._installation_return_field.configure(DEFAULT_INSTALLATION_RETURN_LENGTH_M)

        self._return_path = QComboBox(self)
        for path in EndFedReturnPath:
            self._return_path.addItem(
                translator.t(f"endfed.return_path.{path.value}"),
                path.value,
            )
        set_help_text(self._return_path, translator.t("endfed.return_path_hint"))
        self._return_path.currentIndexChanged.connect(self._return_path_changed)

        self._common_mode_choke_group = QGroupBox(
            translator.t("endfed.common_mode_choke"),
            self,
        )
        self._common_mode_choke_group.setCheckable(True)
        self._common_mode_choke_group.setChecked(False)
        self._common_mode_choke_group.setToolTip(translator.t("endfed.common_mode_choke_hint"))
        apply_help(
            self._common_mode_choke_group,
            translator,
            "endfed.common_mode_choke",
        )
        self._choke_resistance = QDoubleSpinBox(self)
        self._choke_resistance.setRange(0.0, 100_000.0)
        self._choke_resistance.setDecimals(1)
        self._choke_resistance.setSuffix(" Ω")
        self._choke_reactance = QDoubleSpinBox(self)
        self._choke_reactance.setRange(-100_000.0, 100_000.0)
        self._choke_reactance.setDecimals(1)
        self._choke_reactance.setSuffix(" Ω")
        self._choke_frequency = QDoubleSpinBox(self)
        self._choke_frequency.setRange(0.1, 1_000.0)
        self._choke_frequency.setDecimals(3)
        self._choke_frequency.setSuffix(" MHz")
        self._choke_frequency.setValue(7.1)
        self._choke_source = QLineEdit(self)
        self._choke_source.setPlaceholderText(
            translator.t("endfed.common_mode_choke_source_placeholder")
        )
        choke_form = QFormLayout(self._common_mode_choke_group)
        configure_form_layout(choke_form)
        choke_form.addRow(
            self._labels.label("endfed.common_mode_choke_resistance", self._choke_resistance),
            self._choke_resistance,
        )
        choke_form.addRow(
            self._labels.label("endfed.common_mode_choke_reactance", self._choke_reactance),
            self._choke_reactance,
        )
        choke_form.addRow(
            self._labels.label(
                "endfed.common_mode_choke_frequency",
                self._choke_frequency,
            ),
            self._choke_frequency,
        )
        choke_form.addRow(
            self._labels.label("endfed.common_mode_choke_source", self._choke_source),
            self._choke_source,
        )
        apply_help(
            self._choke_source,
            translator,
            "endfed.common_mode_choke_source",
        )
        self._common_mode_choke_group.toggled.connect(self._common_mode_choke_toggled)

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

        self._preset_label = QLabel(self)
        self._efhw_label = QLabel(translator.t("endfed.efhw_presets"), self)
        self._efhw_widget = QWidget(self)
        efhw_layout = QHBoxLayout(self._efhw_widget)
        efhw_layout.setContentsMargins(0, 0, 0, 0)
        efhw_layout.addWidget(self._efhw_label, 1)
        self._efhw_buttons: dict[str, QPushButton] = {}
        for band_id in EFHW_PRESET_LENGTHS_M:
            button = QPushButton(band_id, self._efhw_widget)
            button.clicked.connect(
                lambda _checked=False, band=band_id: self._load_efhw_preset(band)
            )
            apply_help(button, translator, "endfed.efhw_preset")
            efhw_layout.addWidget(button)
            self._efhw_buttons[band_id] = button
        self._shortened_label = QLabel(translator.t("endfed.shortened_presets"), self)
        self._shortened_widget = QWidget(self)
        shortened_layout = QHBoxLayout(self._shortened_widget)
        shortened_layout.setContentsMargins(0, 0, 0, 0)
        shortened_layout.addWidget(self._shortened_label, 1)
        self._shortened_buttons: dict[EndFedPreset, QPushButton] = {}
        for preset, label_key in (
            (EndFedPreset.SHORTENED_80_10, "endfed.preset.shortened_80_10"),
            (EndFedPreset.SHORTENED_40_10, "endfed.preset.shortened_40_10"),
        ):
            button = QPushButton(translator.t(label_key), self._shortened_widget)
            button.clicked.connect(
                lambda _checked=False, value=preset: self._load_shortened_preset(value)
            )
            apply_help(button, translator, "endfed.shortened_preset")
            shortened_layout.addWidget(button)
            self._shortened_buttons[preset] = button
        self._geometry = QLabel(self)
        self._geometry.setWordWrap(True)
        self._model_warning = QLabel(self)
        self._model_warning.setWordWrap(True)
        self._model_warning.setStyleSheet("color: #8a5a00;")
        self._installation_return_hint = QLabel(
            translator.t("endfed.installation_return_hint"),
            self,
        )
        self._installation_return_hint.setWordWrap(True)

        if parameters is None:
            self._apply_preset_defaults()

        form = QFormLayout()
        configure_form_layout(form)
        form.addRow(self._labels.label("field.template"), self._preset_label)
        form.addRow(self._labels.label("field.design_frequency"), self._frequency)
        form.addRow(self._labels.label("field.length"), self._length)
        form.addRow(self._labels.label("endfed.feed_section"), self._feed_section)
        form.addRow(self._labels.label("endfed.feed_height"), self._feed_height)
        form.addRow(self._labels.label("endfed.end_height"), self._end_height)
        form.addRow(self._bend_enabled)
        form.addRow(self._labels.label("endfed.bend_vertical"), self._bend_vertical)
        form.addRow(self._labels.label("endfed.bend_horizontal"), self._bend_horizontal)
        form.addRow(self._labels.label("endfed.transformer_ratio"), self._transformer)
        form.addRow(
            self._labels.label("endfed.transformer_model"),
            self._transformer_model,
        )
        form.addRow(
            self._labels.label("endfed.transformer_loss_model"),
            self._transformer_loss_model,
        )
        form.addRow(
            self._labels.label("endfed.matching_capacitance"),
            self._matching_capacitance,
        )
        form.addRow(
            self._labels.label("endfed.transformer_leakage"),
            self._transformer_leakage,
        )
        form.addRow(self._matching_override_widget)
        form.addRow(self._design_network_group)
        form.addRow(self._loading_coil_group)
        form.addRow(self._labels.label("endfed.return_path"), self._return_path)
        form.addRow(self._common_mode_choke_group)
        form.addRow(self._counterpoise_enabled)
        form.addRow(self._labels.label("endfed.counterpoise_length"), self._counterpoise_length)
        form.addRow(self._labels.label("endfed.counterpoise_height"), self._counterpoise_height)
        form.addRow(
            self._labels.label("endfed.counterpoise_azimuth"),
            self._counterpoise_azimuth,
        )
        form.addRow(self._labels.label("endfed.installation_return"), self._installation_return)
        form.addRow(self._installation_return_hint)
        form.addRow(self._labels.label("field.azimuth"), self._azimuth)
        form.addRow(self._labels.label("endfed.wire_radius"), self._radius)
        form.addRow(self._labels.label("field.material"), self._material)
        form.addRow(self._labels.label("field.ground"), self._ground)
        form.addRow(self._labels.label("field.soil_preset"), self._soil)
        form.addRow(self._labels.label("field.permittivity"), self._permittivity)
        form.addRow(self._labels.label("field.conductivity"), self._conductivity)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self._labels.bind_form(form)
        # These two fields keep their longer preset-specific hints.
        set_help_text(self._matching_capacitance, translator.t("endfed.matching_capacitance_hint"))
        set_help_text(self._transformer_leakage, translator.t("endfed.transformer_leakage_hint"))
        layout.addLayout(form)
        layout.addWidget(self._efhw_widget)
        layout.addWidget(self._shortened_widget)
        layout.addWidget(self._geometry)
        layout.addWidget(self._model_warning)

        for widget in (
            self._frequency,
            self._length,
            self._feed_section,
            self._feed_height,
            self._end_height,
            self._bend_vertical,
            self._transformer,
            self._matching_capacitance,
            self._transformer_leakage,
            self._design_series_l,
            self._design_series_c,
            self._design_shunt_l,
            self._design_shunt_c,
            self._design_input_shunt_l,
            self._design_input_shunt_c,
            self._design_output_shunt_l,
            self._design_output_shunt_c,
            self._design_input_series_l,
            self._design_input_series_c,
            self._design_output_series_l,
            self._design_output_series_c,
            self._loading_coil_offset,
            self._loading_coil_inductance,
            self._loading_coil_resistance,
            self._counterpoise_length,
            self._counterpoise_height,
            self._counterpoise_azimuth,
            self._installation_return,
            self._choke_resistance,
            self._choke_reactance,
            self._choke_frequency,
            self._azimuth,
            self._radius,
            self._permittivity,
            self._conductivity,
        ):
            widget.valueChanged.connect(self._emit_changed)
        self._loading_coil_group.toggled.connect(self._loading_coil_toggled)
        self._design_shunt_at_input.toggled.connect(self._emit_changed)
        self._bend_enabled.toggled.connect(self._bend_toggled)
        self._material.currentIndexChanged.connect(self._emit_changed)
        self._ground.currentIndexChanged.connect(self._ground_changed)
        self._choke_source.textChanged.connect(self._emit_changed)
        self._counterpoise_length.valueChanged.connect(self._counterpoise_changed)
        self._counterpoise_enabled.toggled.connect(self._counterpoise_toggled)
        if parameters is not None:
            self.set_parameters(parameters)
        else:
            self._update_preset_label()
        self._update_ground_controls()
        self._update_counterpoise_controls()
        self._update_loading_coil_controls()
        self._update_efhw_visibility()
        self._update_geometry()

    def retranslate(self) -> None:
        self._ground_presets.retranslate()
        self._labels.retranslate()
        self._counterpoise_enabled.setText(self._translator.t("endfed.counterpoise_enabled"))
        apply_help(
            self._counterpoise_enabled,
            self._translator,
            "endfed.counterpoise_enabled",
        )
        for index in range(self._return_path.count()):
            path = EndFedReturnPath(str(self._return_path.itemData(index)))
            self._return_path.setItemText(
                index,
                self._translator.t(f"endfed.return_path.{path.value}"),
            )
        set_help_text(self._return_path, self._translator.t("endfed.return_path_hint"))
        self._design_network_group.setTitle(self._translator.t("endfed.design_matching_network"))
        self._design_network_group.setToolTip(
            self._translator.t("endfed.design_matching_network_hint")
        )
        apply_help(
            self._design_network_group,
            self._translator,
            "endfed.design_matching_network",
        )
        self._design_shunt_at_input.setText(
            self._translator.t("endfed.design_matching_shunt_at_input")
        )
        for index in range(self._design_topology.count()):
            topology = str(self._design_topology.itemData(index))
            self._design_topology.setItemText(
                index,
                self._translator.t(f"endfed.design_matching_topology.{topology}"),
            )
        self._design_network_auto.setText(self._translator.t("endfed.design_matching_auto"))
        self._common_mode_choke_group.setTitle(self._translator.t("endfed.common_mode_choke"))
        self._common_mode_choke_group.setToolTip(
            self._translator.t("endfed.common_mode_choke_hint")
        )
        apply_help(
            self._common_mode_choke_group,
            self._translator,
            "endfed.common_mode_choke",
        )
        self._choke_source.setPlaceholderText(
            self._translator.t("endfed.common_mode_choke_source_placeholder")
        )
        self._installation_return_hint.setText(
            self._translator.t("endfed.installation_return_hint")
        )
        set_help_text(self._feed_section, self._translator.t("endfed.feed_section_hint"))
        set_help_text(
            self._installation_return, self._translator.t("endfed.installation_return_hint")
        )
        self._bend_enabled.setText(self._translator.t("endfed.bend_enabled"))
        set_help_text(self._bend_vertical, self._translator.t("endfed.bend_vertical_hint"))
        apply_help(self._bend_enabled, self._translator, "endfed.bend_enabled")
        apply_help(self._bend_vertical, self._translator, "endfed.bend_vertical")
        set_help_text(
            self._matching_capacitance, self._translator.t("endfed.matching_capacitance_hint")
        )
        set_help_text(
            self._transformer_leakage, self._translator.t("endfed.transformer_leakage_hint")
        )
        for index in range(self._transformer_model.count()):
            model = EndFedTransformerModel(str(self._transformer_model.itemData(index)))
            self._transformer_model.setItemText(
                index,
                self._translator.t(f"endfed.transformer_model.{model.value}"),
            )
        set_help_text(self._transformer_model, self._translator.t("endfed.transformer_model_hint"))
        for index in range(self._transformer_loss_model.count()):
            loss_model = EndFedTransformerLossModel(
                str(self._transformer_loss_model.itemData(index))
            )
            self._transformer_loss_model.setItemText(
                index,
                self._translator.t(f"endfed.transformer_loss_model.{loss_model.value}"),
            )
        set_help_text(
            self._transformer_loss_model, self._translator.t("endfed.transformer_loss_model_hint")
        )
        self._matching_override.setText(self._translator.t("endfed.matching_override"))
        self._matching_override_edit.setText(self._translator.t("feed_matching.edit"))
        self._matching_override_remove.setText(self._translator.t("feed_matching.remove"))
        apply_help(self._matching_override, self._translator, "feed_matching.override")
        apply_help(
            self._matching_override_edit,
            self._translator,
            "action.matching_network",
        )
        apply_help(
            self._matching_override_remove,
            self._translator,
            "feed_matching.remove",
        )
        self._efhw_label.setText(self._translator.t("endfed.efhw_presets"))
        self._shortened_label.setText(self._translator.t("endfed.shortened_presets"))
        self._loading_coil_group.setTitle(self._translator.t("endfed.loading_coil"))
        self._shortened_buttons[EndFedPreset.SHORTENED_80_10].setText(
            self._translator.t("endfed.preset.shortened_80_10")
        )
        self._shortened_buttons[EndFedPreset.SHORTENED_40_10].setText(
            self._translator.t("endfed.preset.shortened_40_10")
        )
        for button in self._efhw_buttons.values():
            apply_help(button, self._translator, "endfed.efhw_preset")
        for button in self._shortened_buttons.values():
            apply_help(button, self._translator, "endfed.shortened_preset")
        retranslate_material_combo(self._material, self._translator)
        retranslate_combo(
            self._ground,
            self._translator,
            ("ground.free_space", "ground.perfect", "ground.finite"),
        )
        self._update_preset_label()
        self._update_efhw_visibility()
        self._update_geometry()

    def _update_preset_label(self) -> None:
        self._preset_label.setText(self._translator.t(f"endfed.preset.{self._preset.value}"))

    def _apply_preset_defaults(self) -> None:
        if self._preset is EndFedPreset.STANDARD:
            self._update_preset_label()
            return
        if self._preset in {
            EndFedPreset.SHORTENED_80_10,
            EndFedPreset.SHORTENED_40_10,
        }:
            self.set_parameters(self._shortened_parameters(self._preset))
            return
        frequency_hz = self._frequency.value() * 1_000_000.0
        wavelength_m = 299_792_458.0 / frequency_hz
        if self._preset is EndFedPreset.SLOPER:
            length_m = half_wave_length_m(frequency_hz)
            feed_height_m = 10.0
            end_height_m = max(feed_height_m - min(0.5 * length_m, feed_height_m - 0.5), 0.5)
            self._transformer.setValue(49.0)
        else:
            length_m = 17.0
            feed_height_m = 10.0
            end_height_m = 10.0
            self._transformer.setValue(9.0)
        self._length_field.configure(length_m)
        self._feed_height_field.configure(feed_height_m)
        self._end_height_field.configure(end_height_m)
        self._counterpoise_enabled.setChecked(True)
        self._counterpoise_length_field.configure(0.05 * wavelength_m)
        self._update_preset_label()

    def _shortened_parameters(
        self,
        preset: EndFedPreset,
        *,
        preserve_installation: bool = False,
    ) -> EndFedParameters:
        builder = (
            shortened_efhw_80_10_parameters
            if preset is EndFedPreset.SHORTENED_80_10
            else shortened_efhw_40_10_parameters
        )
        azimuth_deg = self._azimuth.value()
        wire_radius_m = radius_to_m(self._radius.value(), self._unit_system)
        material = self._selected_material()
        ground = self._ground_model()
        if preserve_installation:
            try:
                parameters = builder(
                    feed_height_m=self._feed_height_field.value_m(),
                    end_height_m=self._end_height_field.value_m(),
                    azimuth_deg=azimuth_deg,
                    wire_radius_m=wire_radius_m,
                    material=material,
                    ground=ground,
                )
                return replace(
                    parameters,
                    transformer_model=self._selected_transformer_model(),
                    matching_capacitance_f=self._matching_capacitance.value() * 1e-12,
                    transformer_leakage_inductance_h=(self._transformer_leakage.value() * 1e-6),
                    bend_enabled=self._bend_enabled.isChecked(),
                    bend_vertical_length_m=self._bend_vertical_field.value_m(),
                )
            except ValueError:
                pass
        return builder(
            azimuth_deg=azimuth_deg,
            wire_radius_m=wire_radius_m,
            material=material,
            ground=ground,
        )

    def _load_shortened_preset(self, preset: EndFedPreset) -> None:
        self._updating = True
        try:
            self.set_parameters(self._shortened_parameters(preset, preserve_installation=True))
        finally:
            self._updating = False
        self.changed.emit()

    def _update_efhw_visibility(self) -> None:
        self._efhw_widget.setVisible(self._preset is EndFedPreset.STANDARD)
        self._shortened_widget.setVisible(
            self._preset
            in {
                EndFedPreset.SHORTENED_80_10,
                EndFedPreset.SHORTENED_40_10,
            }
        )

    def _load_efhw_preset(self, band_id: str) -> None:
        if self._preset is not EndFedPreset.STANDARD:
            return
        parameters = efhw_parameters(
            band_id,
            feed_height_m=self._feed_height_field.value_m(),
            end_height_m=self._end_height_field.value_m(),
            azimuth_deg=self._azimuth.value(),
            wire_radius_m=radius_to_m(self._radius.value(), self._unit_system),
            material=self._selected_material(),
            ground=self._ground_model(),
        )
        self._updating = True
        try:
            self._frequency.setValue(parameters.frequency_hz / 1_000_000.0)
            self._length_field.configure(parameters.length_m)
            self._feed_section_field.configure(parameters.feed_section_length_m)
            self._installation_return_field.configure(parameters.installation_return_length_m)
            self._transformer.setValue(parameters.transformer_ratio)
            self._counterpoise_enabled.setChecked(True)
            self._counterpoise_length_field.configure(parameters.counterpoise_length_m)
        finally:
            self._updating = False
        self._update_counterpoise_controls()
        self._update_geometry()
        self.changed.emit()

    def _emit_changed(self, *_args: object) -> None:
        if not self._updating:
            self._update_geometry()
            self.changed.emit()

    def _ground_changed(self, *_args: object) -> None:
        self._update_ground_controls()
        self._emit_changed()

    def _counterpoise_changed(self, *_args: object) -> None:
        self._update_counterpoise_controls()

    def _counterpoise_toggled(self, checked: bool) -> None:
        if checked and self._counterpoise_length_field.value_m() <= 0.0:
            wavelength = 299.792458 / self._frequency.value()
            self._counterpoise_length_field.configure(0.05 * wavelength)
        self._update_counterpoise_controls()
        if not self._updating:
            self._update_geometry()
            self.changed.emit()

    def _design_topology_key(self) -> str:
        return str(self._design_topology.currentData())

    def _update_design_topology_visibility(self) -> None:
        topology = self._design_topology_key()
        self._design_series_widget.setVisible(topology in {"l", "pi"})
        self._design_shunt_widget.setVisible(topology in {"l", "t"})
        self._design_pi_widget.setVisible(topology == "pi")
        self._design_t_widget.setVisible(topology == "t")
        self._design_loaded_q_widget.setVisible(topology in {"pi", "t"})

    def _design_network_toggled(self, checked: bool) -> None:
        if checked and not self._updating:
            topology = self._design_topology_key()
            if topology == "pi":
                if self._design_series_l.value() <= 0.0:
                    self._design_series_l.setValue(1.0)
                if self._design_input_shunt_c.value() <= 0.0:
                    self._design_input_shunt_c.setValue(100.0)
                if self._design_output_shunt_c.value() <= 0.0:
                    self._design_output_shunt_c.setValue(100.0)
            elif topology == "t":
                if self._design_input_series_l.value() <= 0.0:
                    self._design_input_series_l.setValue(1.0)
                if self._design_shunt_c.value() <= 0.0:
                    self._design_shunt_c.setValue(100.0)
                if self._design_output_series_l.value() <= 0.0:
                    self._design_output_series_l.setValue(1.0)
            elif self._design_series_l.value() <= 0.0 and self._design_shunt_c.value() <= 0.0:
                self._design_series_l.setValue(1.0)
                self._design_shunt_c.setValue(100.0)
        if not self._updating:
            self._update_geometry()
            self.changed.emit()

    def _design_topology_changed(self, *_args: object) -> None:
        self._update_design_topology_visibility()
        if not self._updating:
            self._design_network_toggled(self._design_network_group.isChecked())

    def _common_mode_choke_toggled(self, checked: bool) -> None:
        if checked and not self._updating:
            self._choke_frequency.setValue(self._frequency.value())
        if not self._updating:
            self._update_geometry()
            self.changed.emit()

    def _loading_coil_toggled(self, _checked: bool) -> None:
        self._update_loading_coil_controls()
        if not self._updating:
            self._update_geometry()
            self.changed.emit()

    def _bend_toggled(self, checked: bool) -> None:
        if checked:
            length_m = self._length_field.value_m()
            max_m = max(length_m - 0.001, 0.001)
            min_m = min(max(self._feed_section_field.value_m() + 0.001, 0.001), max_m)
            self._bend_vertical_field.set_range_m(min_m, max_m)
            if self._bend_vertical_field.value_m() <= min_m:
                default_m = min(DEFAULT_BEND_VERTICAL_LENGTH_M, max_m)
                self._bend_vertical_field.set_value_m(max(default_m, min_m))
        self._update_bend_controls()
        if not self._updating:
            self._update_geometry()
            self.changed.emit()

    def _update_bend_controls(self) -> None:
        enabled = self._bend_enabled.isChecked()
        length_m = self._length_field.value_m()
        max_m = max(length_m - 0.001, 0.001)
        min_m = (
            min(max(self._feed_section_field.value_m() + 0.001, 0.001), max_m) if enabled else 0.0
        )
        self._bend_vertical_field.set_range_m(min_m, max_m)
        self._bend_vertical.setEnabled(enabled)
        self._end_height.setEnabled(not enabled)
        if not enabled:
            self._bend_horizontal.setText(self._translator.t("endfed.bend_horizontal_none"))
            return
        vertical_m = self._bend_vertical_field.value_m()
        horizontal_m = max(length_m - vertical_m, 0.0)
        top_height_m = self._feed_height_field.value_m() + vertical_m
        unit = self._translator.t(length_unit_key(self._unit_system))
        self._bend_horizontal.setText(
            self._translator.t(
                "endfed.bend_horizontal_value",
                horizontal=f"{length_from_m(horizontal_m, self._unit_system):.2f}",
                top=f"{length_from_m(top_height_m, self._unit_system):.2f}",
                unit=unit,
            )
        )

    def _update_loading_coil_controls(self) -> None:
        enabled = self._loading_coil_group.isChecked()
        self._loading_coil_offset.setEnabled(enabled)
        self._loading_coil_inductance.setEnabled(enabled)
        self._loading_coil_resistance.setEnabled(enabled)
        if enabled and self._loading_coil_inductance.value() > 0.0:
            frequency_hz = self._frequency.value() * 1_000_000.0
            inductance_h = self._loading_coil_inductance.value() * 1e-6
            if self._loading_coil_resistance.value() > 0.0 and frequency_hz > 0.0:
                reactance = inductive_reactance_ohm(
                    inductance_h=inductance_h,
                    frequency_hz=frequency_hz,
                )
                q_value = reactance / self._loading_coil_resistance.value()
                self._loading_coil_q.setText(f"{q_value:.1f}")
            else:
                self._loading_coil_q.setText(self._translator.t("endfed.ideal_coil"))
        else:
            self._loading_coil_q.setText("—")

    def _update_counterpoise_controls(self) -> None:
        path = self._selected_return_path()
        auto = path is EndFedReturnPath.AUTO
        counterpoise = path is EndFedReturnPath.COUNTERPOISE or (
            auto and self._counterpoise_enabled.isChecked()
        )
        coax = path is EndFedReturnPath.COAX_SHIELD
        self._counterpoise_enabled.setEnabled(auto)
        self._counterpoise_length.setEnabled(counterpoise or coax)
        self._counterpoise_height.setEnabled(counterpoise)
        self._counterpoise_azimuth.setEnabled(counterpoise or coax)
        self._common_mode_choke_group.setVisible(coax)
        installation = path is EndFedReturnPath.INSTALLATION_PROXY or (auto and not counterpoise)
        self._installation_return.setEnabled(installation)
        self._installation_return_hint.setVisible(installation)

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
        apply_radius_units(self._translator, unit_system, self._radius)
        for field in (
            self._length_field,
            self._feed_section_field,
            self._feed_height_field,
            self._end_height_field,
            self._bend_vertical_field,
            self._loading_coil_offset_field,
            self._counterpoise_length_field,
            self._counterpoise_height_field,
            self._installation_return_field,
        ):
            field.set_display_units(self._display_units)
        if parameters is not None:
            self.set_parameters(parameters)

    def set_parameters(self, parameters: EndFedParameters) -> None:
        self._updating = True
        try:
            self._preset = parameters.preset
            self._frequency.setValue(parameters.frequency_hz / 1_000_000.0)
            self._length_field.configure(parameters.length_m)
            self._feed_section_field.configure(parameters.feed_section_length_m)
            self._installation_return_field.configure(parameters.installation_return_length_m)
            return_index = self._return_path.findData(parameters.return_path.value)
            if return_index >= 0:
                self._return_path.setCurrentIndex(return_index)
            choke = parameters.common_mode_choke
            self._common_mode_choke_group.setChecked(choke is not None and choke.enabled)
            if choke is not None:
                self._choke_resistance.setValue(choke.resistance_ohm)
                self._choke_reactance.setValue(choke.reactance_ohm)
                self._choke_frequency.setValue(choke.measurement_frequency_hz / 1_000_000.0)
                self._choke_source.setText(choke.source)
            self._bend_enabled.setChecked(parameters.bend_enabled)
            self._bend_vertical_field.configure(parameters.bend_vertical_length_m)
            self._feed_height_field.configure(parameters.feed_height_m)
            self._end_height_field.configure(parameters.end_height_m)
            self._transformer.setValue(parameters.transformer_ratio)
            model_index = self._transformer_model.findData(parameters.transformer_model.value)
            if model_index >= 0:
                self._transformer_model.setCurrentIndex(model_index)
            loss_model_index = self._transformer_loss_model.findData(
                parameters.transformer_loss_model.value
            )
            if loss_model_index >= 0:
                self._transformer_loss_model.setCurrentIndex(loss_model_index)
            network = parameters.design_matching_network
            self._design_network_group.setChecked(network is not None)
            if network is not None:
                self._apply_design_matching_network(network)
            self._matching_capacitance.setValue(parameters.matching_capacitance_f * 1e12)
            self._transformer_leakage.setValue(parameters.transformer_leakage_inductance_h * 1e6)
            self._loading_coil_group.setChecked(parameters.loading_coil_enabled)
            self._loading_coil_offset_field.configure(parameters.loading_coil_offset_m)
            self._loading_coil_inductance.setValue(parameters.loading_coil_inductance_h * 1e6)
            self._loading_coil_resistance.setValue(parameters.loading_coil_resistance_ohm)
            self._counterpoise_enabled.setChecked(parameters.counterpoise_active)
            self._counterpoise_length_field.configure(parameters.counterpoise_length_m)
            self._counterpoise_height_field.configure(parameters.counterpoise_height_m)
            counterpoise_azimuth = parameters.counterpoise_azimuth_deg
            if counterpoise_azimuth is None:
                counterpoise_azimuth = parameters.effective_counterpoise_azimuth_deg
            self._counterpoise_azimuth.setValue(counterpoise_azimuth)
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
        self._update_preset_label()
        self._update_ground_controls()
        self._update_counterpoise_controls()
        self._update_loading_coil_controls()
        self._update_efhw_visibility()
        self._update_matching_override()
        self._update_geometry()

    def design_matching_topology(self) -> str:
        """Return the selected design-specific network topology."""

        return self._design_topology_key()

    def design_matching_loaded_q(self) -> float:
        """Return the requested loaded Q for a Pi or T design (0 = auto)."""

        return self._design_loaded_q.value()

    def set_design_matching_network(self, network: MatchingNetwork) -> None:
        """Populate the design-specific matching network without applying it."""

        self._updating = True
        try:
            self._design_network_group.setChecked(True)
            self._apply_design_matching_network(network)
        finally:
            self._updating = False
        self._update_design_topology_visibility()
        self._update_geometry()
        self.changed.emit()

    def _apply_design_matching_network(self, network: MatchingNetwork) -> None:
        if isinstance(network, PiNetwork):
            topology = "pi"
        elif isinstance(network, TNetwork):
            topology = "t"
        else:
            topology = "l"
        index = self._design_topology.findData(topology)
        if index >= 0:
            self._design_topology.setCurrentIndex(index)
        for box in (
            self._design_series_l,
            self._design_series_c,
            self._design_shunt_l,
            self._design_shunt_c,
            self._design_input_shunt_l,
            self._design_input_shunt_c,
            self._design_output_shunt_l,
            self._design_output_shunt_c,
            self._design_input_series_l,
            self._design_input_series_c,
            self._design_output_series_l,
            self._design_output_series_c,
        ):
            box.setValue(0.0)
        if isinstance(network, PiNetwork):
            self._design_input_shunt_l.setValue(network.input_shunt_inductance_h * 1e6)
            self._design_input_shunt_c.setValue(network.input_shunt_capacitance_f * 1e12)
            self._design_series_l.setValue(network.series_inductance_h * 1e6)
            self._design_series_c.setValue(network.series_capacitance_f * 1e12)
            self._design_output_shunt_l.setValue(network.output_shunt_inductance_h * 1e6)
            self._design_output_shunt_c.setValue(network.output_shunt_capacitance_f * 1e12)
        elif isinstance(network, TNetwork):
            self._design_input_series_l.setValue(network.input_series_inductance_h * 1e6)
            self._design_input_series_c.setValue(network.input_series_capacitance_f * 1e12)
            self._design_shunt_l.setValue(network.shunt_inductance_h * 1e6)
            self._design_shunt_c.setValue(network.shunt_capacitance_f * 1e12)
            self._design_output_series_l.setValue(network.output_series_inductance_h * 1e6)
            self._design_output_series_c.setValue(network.output_series_capacitance_f * 1e12)
        elif isinstance(network, LNetwork):
            self._design_series_l.setValue(network.series_inductance_h * 1e6)
            self._design_series_c.setValue(network.series_capacitance_f * 1e12)
            self._design_shunt_l.setValue(network.shunt_inductance_h * 1e6)
            self._design_shunt_c.setValue(network.shunt_capacitance_f * 1e12)
            self._design_shunt_at_input.setChecked(network.shunt_at_input)
        else:
            raise TypeError(f"unsupported design matching network: {type(network)!r}")

    def set_frequency_hz(self, frequency_hz: float) -> None:
        self._frequency.setValue(frequency_hz / 1_000_000.0)
        if self._preset in {
            EndFedPreset.SHORTENED_80_10,
            EndFedPreset.SHORTENED_40_10,
        }:
            return
        if self._preset is not EndFedPreset.STANDARD:
            self._apply_preset_defaults()

    def set_project_matching_network(self, network: MatchingNetwork | None) -> None:
        self._project_matching_network = network
        self._update_matching_override()

    def _update_matching_override(self) -> None:
        self._matching_override.setText(self._translator.t("endfed.matching_override"))
        self._matching_override_edit.setText(self._translator.t("feed_matching.edit"))
        self._matching_override_remove.setText(self._translator.t("feed_matching.remove"))
        try:
            parameters = self.parameters()
        except (ValueError, TypeError):
            override_active = False
            design_active = False
        else:
            resolution = resolve_matching_network(
                parameters,
                self._project_matching_network,
            )
            override_active = resolution.override_active
            design_active = resolution.design_active
        self._matching_override_widget.setVisible(override_active)
        self._matching_override_actions.setVisible(override_active and self._show_override_actions)
        measured = self._selected_transformer_model() is EndFedTransformerModel.SQUASH_PRACTICE_49_1
        self._matching_capacitance.setEnabled(not override_active and not design_active)
        self._transformer_leakage.setEnabled(
            not override_active and not design_active and not measured
        )

    def _update_geometry(self) -> None:
        self._update_loading_coil_controls()
        self._update_matching_override()
        self._update_bend_controls()
        try:
            parameters = self.parameters()
        except (ValueError, TypeError):
            self._geometry.setText("")
            self._model_warning.clear()
            self._model_warning.setVisible(False)
            return
        warning_keys = endfed_model_warning_keys(parameters)
        self._model_warning.setText(" · ".join(self._translator.t(key) for key in warning_keys))
        self._model_warning.setVisible(bool(warning_keys))
        unit = self._translator.t(length_unit_key(self._unit_system))
        counterpoise = (
            f"{length_from_m(parameters.counterpoise_length_m, self._unit_system):.2f} {unit}"
            if parameters.counterpoise_active
            else "none"
        )
        vertical_display = length_from_m(
            parameters.bend_vertical_length_m,
            self._unit_system,
        )
        horizontal_display = length_from_m(
            parameters.bend_horizontal_length_m,
            self._unit_system,
        )
        top_height_display = length_from_m(
            parameters.bend_top_height_m,
            self._unit_system,
        )
        if parameters.coil_active:
            coil_position = length_from_m(
                parameters.loading_coil_offset_m,
                self._unit_system,
            )
            top_length = length_from_m(
                parameters.loading_coil_top_length_m,
                self._unit_system,
            )
            if parameters.bend_active:
                text = self._translator.t(
                    "endfed.loaded_bend_geometry",
                    feed=f"{length_from_m(parameters.feed_height_m, self._unit_system):.2f}",
                    vertical=f"{vertical_display:.2f}",
                    horizontal=f"{horizontal_display:.2f}",
                    top_height=f"{top_height_display:.2f}",
                    coil=f"{coil_position:.2f}",
                    inductance=f"{parameters.loading_coil_inductance_h * 1e6:.1f}",
                    top=f"{top_length:.2f}",
                    counterpoise=counterpoise,
                    ratio=f"{parameters.transformer_ratio:g}",
                    unit=unit,
                )
            else:
                text = self._translator.t(
                    "endfed.loaded_geometry",
                    feed=f"{length_from_m(parameters.feed_height_m, self._unit_system):.2f}",
                    end=f"{length_from_m(parameters.end_height_m, self._unit_system):.2f}",
                    coil=f"{coil_position:.2f}",
                    inductance=f"{parameters.loading_coil_inductance_h * 1e6:.1f}",
                    top=f"{top_length:.2f}",
                    counterpoise=counterpoise,
                    ratio=f"{parameters.transformer_ratio:g}",
                    unit=unit,
                )
        elif parameters.bend_active:
            text = self._translator.t(
                "endfed.bend_geometry",
                feed=f"{length_from_m(parameters.feed_height_m, self._unit_system):.2f}",
                vertical=f"{vertical_display:.2f}",
                horizontal=f"{horizontal_display:.2f}",
                top_height=f"{top_height_display:.2f}",
                counterpoise=counterpoise,
                ratio=f"{parameters.transformer_ratio:g}",
                unit=unit,
            )
        else:
            text = self._translator.t(
                "endfed.geometry",
                feed=f"{length_from_m(parameters.feed_height_m, self._unit_system):.2f}",
                end=f"{length_from_m(parameters.end_height_m, self._unit_system):.2f}",
                counterpoise=counterpoise,
                ratio=f"{parameters.transformer_ratio:g}",
                unit=unit,
            )
        if parameters.feed_section_active:
            text += " · " + self._translator.t(
                "endfed.feed_section_summary",
                value=f"{length_from_m(parameters.feed_section_length_m, self._unit_system):.2f}",
                unit=unit,
            )
        if parameters.coax_shield_active:
            coax_shield_display = length_from_m(
                parameters.effective_return_length_m,
                self._unit_system,
            )
            text += " · " + self._translator.t(
                "endfed.coax_shield_summary",
                value=f"{coax_shield_display:.2f}",
                unit=unit,
            )
        if parameters.installation_return_active:
            installation_return_display = length_from_m(
                parameters.installation_return_length_m,
                self._unit_system,
            )
            text += " · " + self._translator.t(
                "endfed.installation_return_summary",
                value=f"{installation_return_display:.2f}",
                unit=unit,
            )
        if parameters.matching_network_active:
            text += " · " + self._translator.t(
                "endfed.matching_summary",
                capacitance=f"{parameters.matching_capacitance_f * 1e12:g}",
                leakage=f"{parameters.transformer_leakage_inductance_h * 1e6:g}",
            )
        self._geometry.setText(text)

    def _selected_return_path(self) -> EndFedReturnPath:
        return EndFedReturnPath(str(self._return_path.currentData()))

    def _selected_design_matching_network(self) -> MatchingNetwork | None:
        if not self._design_network_group.isChecked():
            return None
        topology = self._design_topology_key()
        if topology == "pi":
            return PiNetwork(
                input_shunt_inductance_h=self._design_input_shunt_l.value() * 1e-6,
                input_shunt_capacitance_f=self._design_input_shunt_c.value() * 1e-12,
                series_inductance_h=self._design_series_l.value() * 1e-6,
                series_capacitance_f=self._design_series_c.value() * 1e-12,
                output_shunt_inductance_h=self._design_output_shunt_l.value() * 1e-6,
                output_shunt_capacitance_f=self._design_output_shunt_c.value() * 1e-12,
            )
        if topology == "t":
            return TNetwork(
                input_series_inductance_h=self._design_input_series_l.value() * 1e-6,
                input_series_capacitance_f=self._design_input_series_c.value() * 1e-12,
                shunt_inductance_h=self._design_shunt_l.value() * 1e-6,
                shunt_capacitance_f=self._design_shunt_c.value() * 1e-12,
                output_series_inductance_h=self._design_output_series_l.value() * 1e-6,
                output_series_capacitance_f=self._design_output_series_c.value() * 1e-12,
            )
        return LNetwork(
            series_inductance_h=self._design_series_l.value() * 1e-6,
            series_capacitance_f=self._design_series_c.value() * 1e-12,
            shunt_inductance_h=self._design_shunt_l.value() * 1e-6,
            shunt_capacitance_f=self._design_shunt_c.value() * 1e-12,
            shunt_at_input=self._design_shunt_at_input.isChecked(),
        )

    def _selected_common_mode_choke(self) -> CommonModeChoke | None:
        if (
            not self._common_mode_choke_group.isChecked()
            or self._selected_return_path() is not EndFedReturnPath.COAX_SHIELD
        ):
            return None
        return CommonModeChoke(
            enabled=True,
            measurement_frequency_hz=self._choke_frequency.value() * 1_000_000.0,
            resistance_ohm=self._choke_resistance.value(),
            reactance_ohm=self._choke_reactance.value(),
            source=self._choke_source.text(),
        )

    def _return_path_changed(self, *_args: object) -> None:
        if self._updating:
            return
        path = self._selected_return_path()
        if (
            path in {EndFedReturnPath.COUNTERPOISE, EndFedReturnPath.COAX_SHIELD}
            and self._counterpoise_length_field.value_m() <= 0.0
        ):
            wavelength_m = units.wavelength_m(self._frequency.value() * 1_000_000.0)
            self._counterpoise_length_field.configure(0.05 * wavelength_m)
        self._update_counterpoise_controls()
        self._emit_changed()

    def _selected_transformer_model(self) -> EndFedTransformerModel:
        return EndFedTransformerModel(str(self._transformer_model.currentData()))

    def _selected_transformer_loss_model(self) -> EndFedTransformerLossModel:
        return EndFedTransformerLossModel(str(self._transformer_loss_model.currentData()))

    def _transformer_model_changed(self, *_args: object) -> None:
        if self._updating:
            return
        if self._selected_transformer_model() is EndFedTransformerModel.SQUASH_PRACTICE_49_1:
            self._transformer.setValue(49.0)
        self._update_matching_override()
        self._emit_changed()

    def _transformer_loss_model_changed(self, *_args: object) -> None:
        if self._updating:
            return
        if (
            self._selected_transformer_loss_model()
            is EndFedTransformerLossModel.SQUASH_PRACTICE_49_1
        ):
            self._transformer.setValue(49.0)
        self._emit_changed()

    def _transformer_ratio_changed(self, *_args: object) -> None:
        if self._updating or math.isclose(self._transformer.value(), 49.0):
            return
        index = self._transformer_loss_model.findData(EndFedTransformerLossModel.NONE.value)
        if index >= 0 and self._transformer_loss_model.currentIndex() != index:
            self._transformer_loss_model.setCurrentIndex(index)

    def parameters(self) -> EndFedParameters:
        return EndFedParameters(
            frequency_hz=self._frequency.value() * 1_000_000.0,
            length_m=self._length_field.value_m(),
            feed_section_length_m=self._feed_section_field.value_m(),
            installation_return_length_m=self._installation_return_field.value_m(),
            bend_enabled=self._bend_enabled.isChecked(),
            bend_vertical_length_m=self._bend_vertical_field.value_m(),
            feed_height_m=self._feed_height_field.value_m(),
            end_height_m=self._end_height_field.value_m(),
            azimuth_deg=self._azimuth.value(),
            wire_radius_m=radius_to_m(self._radius.value(), self._unit_system),
            material=self._selected_material(),
            ground=self._ground_model(),
            transformer_ratio=self._transformer.value(),
            transformer_model=self._selected_transformer_model(),
            transformer_loss_model=self._selected_transformer_loss_model(),
            design_matching_network=self._selected_design_matching_network(),
            matching_capacitance_f=self._matching_capacitance.value() * 1e-12,
            transformer_leakage_inductance_h=(self._transformer_leakage.value() * 1e-6),
            return_path=self._selected_return_path(),
            common_mode_choke=self._selected_common_mode_choke(),
            counterpoise_length_m=(
                self._counterpoise_length_field.value_m()
                if (
                    self._selected_return_path()
                    in {EndFedReturnPath.COUNTERPOISE, EndFedReturnPath.COAX_SHIELD}
                    or (
                        self._selected_return_path() is EndFedReturnPath.AUTO
                        and self._counterpoise_enabled.isChecked()
                    )
                )
                else 0.0
            ),
            counterpoise_height_m=self._counterpoise_height_field.value_m(),
            counterpoise_azimuth_deg=self._counterpoise_azimuth.value(),
            loading_coil_enabled=self._loading_coil_group.isChecked(),
            loading_coil_offset_m=(
                self._loading_coil_offset_field.value_m()
                if self._loading_coil_group.isChecked()
                else 0.0
            ),
            loading_coil_inductance_h=(
                self._loading_coil_inductance.value() * 1e-6
                if self._loading_coil_group.isChecked()
                else 0.0
            ),
            loading_coil_resistance_ohm=(
                self._loading_coil_resistance.value()
                if self._loading_coil_group.isChecked()
                else 0.0
            ),
            preset=self._preset,
        )
