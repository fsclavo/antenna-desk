# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Inline editor for the dual-polarization Yagi composed family."""

from __future__ import annotations

from dataclasses import replace

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QDoubleSpinBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from ...domain.antennas.branch_line_hybrid_tolerance import (
    analyze_branch_line_hybrid_tolerances,
)
from ...domain.antennas.dual_polarization_yagi import (
    DUAL_POLARIZATION_DEFAULT_SPACING_FACTOR,
    DualPolarizationFeed,
    DualPolarizationFeedMode,
    DualPolarizationMode,
    DualPolarizationYagiParameters,
)
from ...domain.antennas.matching_network import (
    LNetwork,
    MatchingNetwork,
    PiNetwork,
    TNetwork,
)
from ...domain.antennas.polarization import Polarization
from ...domain.antennas.yagi import YagiMatchType
from ...domain.common.units import wavelength_m
from ..dialogs.matching_network_dialog import MatchingNetworkDialog
from ..help import apply_help
from ..i18n import Translator
from ..units import (
    DisplayUnits,
    LengthPolicy,
    UnitSystem,
    length_bounds,
    length_from_m,
    length_unit_key,
)
from ..validation_i18n import translate_validation_error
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
        self._feed_mode = QComboBox(self)
        self._feed_mode.addItem(
            translator.t("dual_polarization_yagi.feed_mode.ideal"),
            DualPolarizationFeedMode.IDEAL.value,
        )
        self._feed_mode.addItem(
            translator.t("dual_polarization_yagi.feed_mode.hybrid"),
            DualPolarizationFeedMode.BRANCH_LINE_HYBRID.value,
        )

        self._hybrid_group = QGroupBox(self)
        self._hybrid_group.setTitle(translator.t("dual_polarization_yagi.hybrid_group"))
        apply_help(
            self._hybrid_group,
            translator,
            "hybrid_group",
            family="dual_polarization_yagi",
        )
        self._hybrid_labels = FormLabels(
            translator,
            self._hybrid_group,
            family="dual_polarization_yagi",
        )
        self._hybrid_design_frequency = QDoubleSpinBox(self._hybrid_group)
        self._hybrid_design_frequency.setRange(0.0, 10_000.0)
        self._hybrid_design_frequency.setDecimals(4)
        self._hybrid_design_frequency.setSingleStep(0.1)
        self._hybrid_design_frequency.setSuffix(" MHz")
        self._hybrid_design_frequency.setSpecialValueText(
            translator.t("dual_polarization_yagi.hybrid_design_frequency_auto")
        )
        self._hybrid_z0 = QDoubleSpinBox(self._hybrid_group)
        self._hybrid_z0.setRange(10.0, 600.0)
        self._hybrid_z0.setDecimals(1)
        self._hybrid_z0.setSuffix(" Ω")
        self._hybrid_z0.setValue(50.0)
        self._branch_loss = QDoubleSpinBox(self._hybrid_group)
        self._branch_loss.setRange(0.0, 100.0)
        self._branch_loss.setDecimals(2)
        self._branch_loss.setSingleStep(0.1)
        self._branch_loss.setSuffix(" dB/100 m")
        self._branch_length_tolerance = QDoubleSpinBox(self._hybrid_group)
        self._branch_length_tolerance.setRange(0.0, 50.0)
        self._branch_length_tolerance.setDecimals(1)
        self._branch_length_tolerance.setSingleStep(0.5)
        self._branch_length_tolerance.setSuffix(" %")
        self._branch_impedance_tolerance = QDoubleSpinBox(self._hybrid_group)
        self._branch_impedance_tolerance.setRange(0.0, 50.0)
        self._branch_impedance_tolerance.setDecimals(1)
        self._branch_impedance_tolerance.setSingleStep(0.5)
        self._branch_impedance_tolerance.setSuffix(" %")
        self._tolerance_summary = QLabel(self._hybrid_group)
        self._tolerance_summary.setWordWrap(True)
        self._tolerance_summary.setStyleSheet("font-style: italic;")
        self._tolerance_summary.setVisible(False)
        self._feed_line_h = QDoubleSpinBox(self._hybrid_group)
        self._feed_line_h.setRange(0.0, maximum_length)
        self._feed_line_h.setDecimals(3)
        self._feed_line_h.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._feed_line_h_field = LengthField(
            self._feed_line_h,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._feed_line_v = QDoubleSpinBox(self._hybrid_group)
        self._feed_line_v.setRange(0.0, maximum_length)
        self._feed_line_v.setDecimals(3)
        self._feed_line_v.setSuffix(f" {translator.t(length_unit_key(unit_system))}")
        self._feed_line_v_field = LengthField(
            self._feed_line_v,
            LengthFieldSpec(0.0, 10_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._feed_line_velocity = QDoubleSpinBox(self._hybrid_group)
        self._feed_line_velocity.setRange(0.5, 1.0)
        self._feed_line_velocity.setDecimals(3)
        self._feed_line_velocity.setSingleStep(0.01)
        self._feed_line_velocity.setValue(1.0)
        self._feed_line_loss = QDoubleSpinBox(self._hybrid_group)
        self._feed_line_loss.setRange(0.0, 100.0)
        self._feed_line_loss.setDecimals(2)
        self._feed_line_loss.setSingleStep(0.1)
        self._feed_line_loss.setSuffix(" dB/100 m")

        self._port_matching_networks: list[MatchingNetwork | None] = [None, None]
        self._port_matching_buttons: list[QPushButton] = []
        self._port_matching_summaries: list[QLabel] = []
        self._port_matching_box = QWidget(self._hybrid_group)
        port_matching_layout = QVBoxLayout(self._port_matching_box)
        port_matching_layout.setContentsMargins(0, 0, 0, 0)
        for port_index, port_name in enumerate(("H", "V")):
            row = QWidget(self._port_matching_box)
            row_layout = QHBoxLayout(row)
            row_layout.setContentsMargins(0, 0, 0, 0)
            label = QLabel(port_name, row)
            button = QPushButton(
                translator.t("action.edit_port_matching", port=port_name),
                row,
            )
            button.clicked.connect(
                lambda _checked=False, index=port_index: self._edit_port_matching(index)
            )
            apply_help(
                button,
                translator,
                "port_matching",
                family="dual_polarization_yagi",
            )
            summary = QLabel(row)
            summary.setWordWrap(True)
            row_layout.addWidget(label)
            row_layout.addWidget(button)
            row_layout.addWidget(summary, 1)
            port_matching_layout.addWidget(row)
            self._port_matching_buttons.append(button)
            self._port_matching_summaries.append(summary)

        self._port_transformer_fields: list[QDoubleSpinBox] = []
        self._port_transformer_box = QWidget(self._hybrid_group)
        port_transformer_layout = QVBoxLayout(self._port_transformer_box)
        port_transformer_layout.setContentsMargins(0, 0, 0, 0)
        for port_name in ("H", "V"):
            row = QWidget(self._port_transformer_box)
            row_layout = QHBoxLayout(row)
            row_layout.setContentsMargins(0, 0, 0, 0)
            label = QLabel(port_name, row)
            field = QDoubleSpinBox(row)
            field.setRange(1.0, 100.0)
            field.setDecimals(2)
            field.setSingleStep(0.5)
            field.setSuffix(":1")
            field.setValue(1.0)
            apply_help(
                field,
                translator,
                "port_transformer",
                family="dual_polarization_yagi",
            )
            row_layout.addWidget(label)
            row_layout.addWidget(field)
            row_layout.addStretch(1)
            port_transformer_layout.addWidget(row)
            self._port_transformer_fields.append(field)

        self._hybrid_note = QLabel(self._hybrid_group)
        self._hybrid_note.setWordWrap(True)
        self._hybrid_note.setStyleSheet("font-style: italic;")
        self._hybrid_note.setText(translator.t("dual_polarization_yagi.hybrid_note"))

        hybrid_form = QFormLayout(self._hybrid_group)
        configure_form_layout(hybrid_form)
        hybrid_form.addRow(
            self._hybrid_labels.label("dual_polarization_yagi.hybrid_design_frequency"),
            self._hybrid_design_frequency,
        )
        hybrid_form.addRow(
            self._hybrid_labels.label("dual_polarization_yagi.hybrid_z0"),
            self._hybrid_z0,
        )
        hybrid_form.addRow(
            self._hybrid_labels.label("dual_polarization_yagi.branch_loss"),
            self._branch_loss,
        )
        hybrid_form.addRow(
            self._hybrid_labels.label("dual_polarization_yagi.branch_length_tolerance"),
            self._branch_length_tolerance,
        )
        hybrid_form.addRow(
            self._hybrid_labels.label("dual_polarization_yagi.branch_impedance_tolerance"),
            self._branch_impedance_tolerance,
        )
        hybrid_form.addRow("", self._tolerance_summary)
        hybrid_form.addRow(
            self._hybrid_labels.label("dual_polarization_yagi.feed_line_h"),
            self._feed_line_h,
        )
        hybrid_form.addRow(
            self._hybrid_labels.label("dual_polarization_yagi.feed_line_v"),
            self._feed_line_v,
        )
        hybrid_form.addRow(
            self._hybrid_labels.label("dual_polarization_yagi.feed_line_velocity"),
            self._feed_line_velocity,
        )
        hybrid_form.addRow(
            self._hybrid_labels.label("dual_polarization_yagi.feed_line_loss"),
            self._feed_line_loss,
        )
        hybrid_form.addRow(
            self._hybrid_labels.label("dual_polarization_yagi.port_matching"),
            self._port_matching_box,
        )
        hybrid_form.addRow(
            self._hybrid_labels.label("dual_polarization_yagi.port_transformer"),
            self._port_transformer_box,
        )
        hybrid_form.addRow("", self._hybrid_note)
        self._hybrid_labels.bind_form(hybrid_form)

        if parameters is not None:
            self._mode.setCurrentIndex(self._mode.findData(parameters.mode.value))
            self._custom_amplitude.setValue(parameters.custom_amplitude)
            self._custom_phase.setValue(parameters.custom_phase_deg)
            self._feed_mode.setCurrentIndex(self._feed_mode.findData(parameters.feed.mode.value))
            self._hybrid_design_frequency.setValue(
                parameters.feed.design_frequency_hz / 1_000_000.0
            )
            self._hybrid_z0.setValue(parameters.feed.characteristic_impedance_ohm)
            self._branch_loss.setValue(parameters.feed.branch_loss_db_per_100m)
            self._branch_length_tolerance.setValue(parameters.feed.branch_length_tolerance_pct)
            self._branch_impedance_tolerance.setValue(
                parameters.feed.branch_impedance_tolerance_pct
            )
            self._feed_line_h_field.configure(parameters.feed.feed_line_lengths_m[0])
            self._feed_line_v_field.configure(parameters.feed.feed_line_lengths_m[1])
            self._feed_line_velocity.setValue(parameters.feed.feed_line_velocity_factor)
            self._feed_line_loss.setValue(parameters.feed.feed_line_loss_db_per_100m)
            for index in range(2):
                if index < len(parameters.feed.level_matching_networks):
                    self._port_matching_networks[index] = parameters.feed.level_matching_networks[
                        index
                    ]
                if index < len(parameters.feed.level_transformer_ratios):
                    self._port_transformer_fields[index].setValue(
                        parameters.feed.level_transformer_ratios[index]
                    )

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
        form.addRow(
            self._labels.label("dual_polarization_yagi.feed_mode"),
            self._feed_mode,
        )
        form.addRow(self._hybrid_group)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self._labels.bind_form(form)
        layout.addLayout(form)
        layout.addWidget(self._yagi, 1)
        layout.addWidget(self._geometry)
        layout.addWidget(self._port_note)

        self._mode.currentIndexChanged.connect(self._on_mode_changed)
        self._feed_mode.currentIndexChanged.connect(self._on_feed_mode_changed)
        for widget in (self._spacing, self._custom_amplitude, self._custom_phase):
            widget.valueChanged.connect(self._emit_changed)
        for widget in (
            self._hybrid_design_frequency,
            self._hybrid_z0,
            self._branch_loss,
            self._feed_line_h,
            self._feed_line_v,
            self._feed_line_velocity,
            self._feed_line_loss,
            *self._port_transformer_fields,
        ):
            widget.valueChanged.connect(self._emit_changed)
        self._branch_length_tolerance.valueChanged.connect(self._tolerance_changed)
        self._branch_impedance_tolerance.valueChanged.connect(self._tolerance_changed)
        self._update_custom_controls()
        self._update_feed_controls()
        self._update_port_matching_rows()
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
            self._feed_mode.setCurrentIndex(self._feed_mode.findData(parameters.feed.mode.value))
            self._hybrid_design_frequency.setValue(
                parameters.feed.design_frequency_hz / 1_000_000.0
            )
            self._hybrid_z0.setValue(parameters.feed.characteristic_impedance_ohm)
            self._branch_loss.setValue(parameters.feed.branch_loss_db_per_100m)
            self._branch_length_tolerance.setValue(parameters.feed.branch_length_tolerance_pct)
            self._branch_impedance_tolerance.setValue(
                parameters.feed.branch_impedance_tolerance_pct
            )
            self._feed_line_h_field.configure(parameters.feed.feed_line_lengths_m[0])
            self._feed_line_v_field.configure(parameters.feed.feed_line_lengths_m[1])
            self._feed_line_velocity.setValue(parameters.feed.feed_line_velocity_factor)
            self._feed_line_loss.setValue(parameters.feed.feed_line_loss_db_per_100m)
            for index in range(2):
                self._port_matching_networks[index] = parameters.feed.matching_network_for_port(
                    index
                )
                self._port_transformer_fields[index].setValue(
                    parameters.feed.transformer_ratio_for_port(index)
                )
            self._update_custom_controls()
            self._update_feed_controls()
            self._update_port_matching_rows()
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
        self._feed_line_h_field.set_display_units(self._display_units)
        self._feed_line_v_field.set_display_units(self._display_units)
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
        feed_mode_data = self._feed_mode.currentData()
        feed_mode = (
            DualPolarizationFeedMode(feed_mode_data)
            if isinstance(feed_mode_data, str)
            else DualPolarizationFeedMode.IDEAL
        )
        feed = DualPolarizationFeed(
            mode=feed_mode,
            design_frequency_hz=self._hybrid_design_frequency.value() * 1_000_000.0,
            characteristic_impedance_ohm=self._hybrid_z0.value(),
            branch_loss_db_per_100m=self._branch_loss.value(),
            branch_length_tolerance_pct=self._branch_length_tolerance.value(),
            branch_impedance_tolerance_pct=self._branch_impedance_tolerance.value(),
            feed_line_lengths_m=(
                self._feed_line_h_field.value_m(),
                self._feed_line_v_field.value_m(),
            ),
            feed_line_velocity_factor=self._feed_line_velocity.value(),
            feed_line_loss_db_per_100m=self._feed_line_loss.value(),
            level_matching_networks=tuple(self._port_matching_networks),
            level_transformer_ratios=tuple(
                field.value() for field in self._port_transformer_fields
            ),
        )
        return DualPolarizationYagiParameters(
            yagi=base,
            spacing_m=self._spacing_field.value_m(),
            mode=mode,
            custom_amplitude=self._custom_amplitude.value(),
            custom_phase_deg=self._custom_phase.value(),
            feed=feed,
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
        self._update_feed_controls()
        self._emit_changed()

    def _on_feed_mode_changed(self, _index: int) -> None:
        self._update_feed_controls()
        self._update_port_matching_rows()
        self._emit_changed()

    def _update_custom_controls(self) -> None:
        custom = self._mode.currentData() == DualPolarizationMode.CUSTOM.value
        self._custom_amplitude.setEnabled(custom)
        self._custom_phase.setEnabled(custom)

    def _update_feed_controls(self) -> None:
        circular = self._mode.currentData() in {
            DualPolarizationMode.RHCP.value,
            DualPolarizationMode.LHCP.value,
        }
        self._feed_mode.setEnabled(circular)
        if (
            not circular
            and self._feed_mode.currentData() == DualPolarizationFeedMode.BRANCH_LINE_HYBRID.value
        ):
            self._feed_mode.blockSignals(True)
            try:
                self._feed_mode.setCurrentIndex(
                    self._feed_mode.findData(DualPolarizationFeedMode.IDEAL.value)
                )
            finally:
                self._feed_mode.blockSignals(False)
        hybrid = (
            circular
            and self._feed_mode.currentData() == DualPolarizationFeedMode.BRANCH_LINE_HYBRID.value
        )
        self._hybrid_group.setVisible(hybrid)
        self._update_tolerance_summary()

    def _tolerance_changed(self, _value: float) -> None:
        self._update_tolerance_summary()
        self._emit_changed()

    def _update_tolerance_summary(self) -> None:
        hybrid = self._feed_mode.currentData() == DualPolarizationFeedMode.BRANCH_LINE_HYBRID.value
        if not hybrid or (
            self._branch_length_tolerance.value() <= 0.0
            and self._branch_impedance_tolerance.value() <= 0.0
        ):
            self._tolerance_summary.setText("")
            self._tolerance_summary.setVisible(False)
            return
        try:
            result = analyze_branch_line_hybrid_tolerances(self.parameters())
        except (ValueError, TypeError):
            self._tolerance_summary.setText("")
            self._tolerance_summary.setVisible(False)
            return
        if result is None:
            self._tolerance_summary.setText("")
            self._tolerance_summary.setVisible(False)
            return
        self._tolerance_summary.setText(
            self._translator.t(
                "dual_polarization_yagi.hybrid_tolerance_summary",
                corners=result.corner_count,
                return_loss=f"{result.worst_input_return_loss_db:.1f}",
                isolation=f"{result.worst_isolation_db:.1f}",
                imbalance=f"{result.worst_amplitude_imbalance_db:.2f}",
                phase=f"{result.worst_phase_error_deg:.1f}",
            )
        )
        self._tolerance_summary.setVisible(True)

    def _update_port_matching_rows(self) -> None:
        hybrid = self._feed_mode.currentData() == DualPolarizationFeedMode.BRANCH_LINE_HYBRID.value
        for index, network in enumerate(self._port_matching_networks):
            port = "H" if index == 0 else "V"
            self._port_matching_buttons[index].setText(
                self._translator.t("action.edit_port_matching", port=port)
            )
            self._port_matching_buttons[index].setEnabled(hybrid)
            if not hybrid:
                key = "dual_polarization_yagi.port_matching_inactive"
            elif network is None:
                key = "dual_polarization_yagi.port_matching_none"
            elif isinstance(network, PiNetwork):
                key = "dual_polarization_yagi.port_matching_pi"
            elif isinstance(network, TNetwork):
                key = "dual_polarization_yagi.port_matching_t"
            elif isinstance(network, LNetwork):
                key = "dual_polarization_yagi.port_matching_l"
            else:
                key = "dual_polarization_yagi.port_matching_none"
            self._port_matching_summaries[index].setText(self._translator.t(key))
        for field in self._port_transformer_fields:
            field.setEnabled(hybrid)

    def _edit_port_matching(self, port_index: int) -> None:
        try:
            frequency_hz = self._yagi.parameters().frequency_hz
        except (ValueError, TypeError):
            return
        dialog = MatchingNetworkDialog(
            self._translator,
            self._port_matching_networks[port_index],
            self,
            frequency_hz=(self._hybrid_design_frequency.value() * 1_000_000.0 or frequency_hz),
        )
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self._port_matching_networks[port_index] = dialog.network()
            self._update_port_matching_rows()
            self._emit_changed()

    def _emit_changed(self) -> None:
        if self._updating:
            return
        self._update_geometry()
        self.changed.emit()

    def _update_geometry(self) -> None:
        try:
            parameters = self.parameters()
        except (ValueError, TypeError) as exc:
            self._geometry.setText(translate_validation_error(exc, self._translator))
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
        self._feed_mode.setItemText(
            0,
            self._translator.t("dual_polarization_yagi.feed_mode.ideal"),
        )
        self._feed_mode.setItemText(
            1,
            self._translator.t("dual_polarization_yagi.feed_mode.hybrid"),
        )
        self._hybrid_group.setTitle(self._translator.t("dual_polarization_yagi.hybrid_group"))
        self._hybrid_labels.retranslate()
        self._hybrid_note.setText(self._translator.t("dual_polarization_yagi.hybrid_note"))
        apply_help(
            self._hybrid_group,
            self._translator,
            "hybrid_group",
            family="dual_polarization_yagi",
        )
        for button in self._port_matching_buttons:
            apply_help(
                button,
                self._translator,
                "port_matching",
                family="dual_polarization_yagi",
            )
        for field in self._port_transformer_fields:
            apply_help(
                field,
                self._translator,
                "port_transformer",
                family="dual_polarization_yagi",
            )
        self._update_port_matching_rows()
        self._update_tolerance_summary()
        self._port_note.setText(self._translator.t("dual_polarization_yagi.port_note"))
        self._update_geometry()
