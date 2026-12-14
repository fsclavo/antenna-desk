# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Inline editor for the G3TXQ five-band Cobweb."""

from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from ...domain.antennas.cobweb import (
    COBWEB_DEFAULT_HARNESS_SPREAD_M,
    COBWEB_DEFAULT_MIN_TIP_GAP_M,
    COBWEB_REFERENCE_ELECTRICAL_LENGTH_SCALE,
    COBWEB_REFERENCE_FEED_OFFSET_M,
    COBWEB_REFERENCE_HEIGHT_M,
    COBWEB_REFERENCE_TRANSFORMER_RATIO,
    G3TXQ_COBWEB_BANDS,
    CobwebBand,
    CobwebParameters,
)
from ...domain.antennas.materials import COPPER, ConductorMaterial
from ...domain.antennas.transformer import format_impedance_ratio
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
    UnitSystem,
    length_from_m,
    length_unit_key,
    radius_from_m,
    radius_to_m,
)
from ..validation_i18n import translate_validation_error
from .form_i18n import FormLabels, retranslate_combo
from .form_layout import configure_form_layout
from .form_units import LengthField, LengthFieldSpec, apply_radius_units
from .ground_presets import GroundPresetController

_MAX_EDITOR_BANDS = 5


class CobwebForm(QWidget):
    changed = Signal()
    active_band_changed = Signal(str)

    def __init__(
        self,
        translator: Translator,
        unit_system: UnitSystem,
        parameters: CobwebParameters | None = None,
        parent: QWidget | None = None,
        *,
        display_units: DisplayUnits | None = None,
    ) -> None:
        super().__init__(parent)
        self._translator = translator
        self._labels = FormLabels(translator, self, family="cobweb")
        self._unit_system = unit_system
        self._display_units = display_units or DisplayUnits(
            unit_system,
            LengthPolicy.FIXED,
        )
        self._updating = False
        self._loaded_bands: tuple[CobwebBand, ...] = G3TXQ_COBWEB_BANDS
        self._band_count = len(G3TXQ_COBWEB_BANDS)
        self._band_names: list[str] = [band.name for band in G3TXQ_COBWEB_BANDS]
        self._center_ratios: list[float] = [
            band.center_to_corner_m / band.half_length_m for band in G3TXQ_COBWEB_BANDS
        ]
        self._feed_offset_m = COBWEB_REFERENCE_FEED_OFFSET_M
        self._feed_harness_spread_m = COBWEB_DEFAULT_HARNESS_SPREAD_M
        self._minimum_tip_gap_m = COBWEB_DEFAULT_MIN_TIP_GAP_M
        self._loaded_height_m = COBWEB_REFERENCE_HEIGHT_M
        self._loaded_feed_offset_m = COBWEB_REFERENCE_FEED_OFFSET_M
        self._loaded_wire_radius_m = 0.001
        self._displayed_height_m = COBWEB_REFERENCE_HEIGHT_M
        self._displayed_feed_offset_m = COBWEB_REFERENCE_FEED_OFFSET_M
        self._displayed_wire_radius = radius_from_m(0.001, unit_system)
        self._displayed_frequencies: list[float] = [
            band.frequency_hz / 1_000_000.0 for band in G3TXQ_COBWEB_BANDS
        ]
        self._displayed_halves: list[float] = [band.half_length_m for band in G3TXQ_COBWEB_BANDS]

        self._band_group = QGroupBox(self)
        self._band_group.setTitle(translator.t("cobweb.bands"))
        apply_help(self._band_group, translator, "cobweb.bands", family="cobweb")
        self._band_grid = QGridLayout()
        self._band_grid.setContentsMargins(8, 8, 8, 8)
        self._band_headers = self._build_band_headers()
        self._band_rows = self._build_band_rows()
        self._active_band_label = QLabel(
            translator.t("cobweb.active_band"),
            self._band_group,
        )
        self._active_band_label.setObjectName("cobweb.active_band")
        apply_help(
            self._active_band_label,
            translator,
            "cobweb.active_band",
            family="cobweb",
        )
        self._active_band_combo = QComboBox(self._band_group)
        self._active_band_combo.currentIndexChanged.connect(self._active_band_selection_changed)
        apply_help(
            self._active_band_combo,
            translator,
            "cobweb.active_band",
            family="cobweb",
        )
        active_row = QHBoxLayout()
        active_row.addWidget(self._active_band_label)
        active_row.addWidget(self._active_band_combo, 1)
        group_layout = QVBoxLayout(self._band_group)
        group_layout.addLayout(active_row)
        group_layout.addLayout(self._band_grid)

        self._height = QDoubleSpinBox(self)
        self._height_field = LengthField(
            self._height,
            LengthFieldSpec(0.01, 1_000.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._height_field.configure(COBWEB_REFERENCE_HEIGHT_M)

        self._azimuth = QDoubleSpinBox(self)
        self._azimuth.setRange(0.0, 359.9)
        self._azimuth.setDecimals(1)
        self._azimuth.setSuffix("°")

        self._feed_offset = QDoubleSpinBox(self)
        self._feed_offset_field = LengthField(
            self._feed_offset,
            LengthFieldSpec(0.0, 10.0, scale_hint="m"),
            translator,
            self._display_units,
        )
        self._feed_offset_field.configure(COBWEB_REFERENCE_FEED_OFFSET_M)

        self._transformer_ratio = QComboBox(self)
        for ratio in (1.0, 0.25, 1.0 / 9.0, 0.5, 2.0, 4.0):
            self._transformer_ratio.addItem(format_impedance_ratio(ratio), ratio)
        self._transformer_ratio.setCurrentIndex(
            self._transformer_ratio.findData(COBWEB_REFERENCE_TRANSFORMER_RATIO)
        )

        self._electrical_length_scale = QDoubleSpinBox(self)
        self._electrical_length_scale.setRange(0.5, 1.5)
        self._electrical_length_scale.setDecimals(3)
        self._electrical_length_scale.setSingleStep(0.005)
        self._electrical_length_scale.setValue(COBWEB_REFERENCE_ELECTRICAL_LENGTH_SCALE)

        self._wire_radius = QDoubleSpinBox(self)
        apply_radius_units(translator, unit_system, self._wire_radius)
        self._wire_radius.setValue(radius_from_m(0.001, unit_system))

        self._material = QComboBox(self)
        populate_template_material_combo(self._material, translator, "cobweb")

        self._ground = QComboBox(self)
        self._ground.addItem("", GroundKind.FREE_SPACE.value)
        self._ground.addItem("", GroundKind.PERFECT.value)
        self._ground.addItem("", GroundKind.FINITE.value)
        self._ground.setItemText(0, translator.t("ground.free_space"))
        self._ground.setItemText(1, translator.t("ground.perfect"))
        self._ground.setItemText(2, translator.t("ground.finite"))
        self._ground.setCurrentIndex(0)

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
        self._model_note = QLabel(translator.t("cobweb.model_note"))
        self._model_note.setWordWrap(True)

        form = QFormLayout()
        configure_form_layout(form)
        form.addRow(self._labels.label("field.height"), self._height)
        form.addRow(self._labels.label("field.azimuth"), self._azimuth)
        form.addRow(self._labels.label("cobweb.feed_offset"), self._feed_offset)
        form.addRow(
            self._labels.label("field.transformer_ratio"),
            self._transformer_ratio,
        )
        form.addRow(
            self._labels.label("cobweb.electrical_length_scale"),
            self._electrical_length_scale,
        )
        form.addRow(self._labels.label("field.wire_radius"), self._wire_radius)
        form.addRow(self._labels.label("field.material"), self._material)
        form.addRow(self._labels.label("field.ground"), self._ground)
        form.addRow(self._labels.label("field.soil_preset"), self._soil)
        form.addRow(self._labels.label("field.permittivity"), self._permittivity)
        form.addRow(self._labels.label("field.conductivity"), self._conductivity)

        self._load_published = QPushButton(translator.t("cobweb.load_g3txq"), self)
        apply_help(self._load_published, translator, "cobweb.load_g3txq")
        self._load_published.clicked.connect(self.load_g3txq)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self._labels.bind_form(form)
        layout.addWidget(self._band_group)
        layout.addLayout(form)
        layout.addWidget(self._load_published)
        layout.addWidget(self._geometry)
        layout.addWidget(self._model_note)

        for row in self._band_rows:
            row.frequency.valueChanged.connect(self._emit_changed)
            row.half_length.valueChanged.connect(self._emit_changed)
        for widget in (
            self._height,
            self._azimuth,
            self._feed_offset,
            self._electrical_length_scale,
            self._wire_radius,
            self._permittivity,
            self._conductivity,
        ):
            widget.valueChanged.connect(self._emit_changed)
        self._transformer_ratio.currentIndexChanged.connect(self._emit_changed)
        self._material.currentIndexChanged.connect(self._emit_changed)
        self._ground.currentIndexChanged.connect(self._ground_changed)
        if parameters is not None:
            self.set_parameters(parameters)
        else:
            self.set_parameters(CobwebParameters())
        self._update_ground_controls()
        self._update_geometry()

    def _build_band_headers(self) -> tuple[QLabel, ...]:
        keys = (
            "cobweb.band",
            "field.frequency",
            "cobweb.half_length",
            "cobweb.center_to_corner",
            "cobweb.tip_gap",
        )
        headers: list[QLabel] = []
        for column, key in enumerate(keys):
            label = QLabel(self._translator.t(key), self._band_group)
            label.setObjectName(key)
            apply_help(label, self._translator, key, family="cobweb")
            self._band_grid.addWidget(label, 0, column)
            headers.append(label)
        return tuple(headers)

    def _build_band_rows(self) -> tuple[_BandRow, ...]:
        rows: list[_BandRow] = []
        for index in range(_MAX_EDITOR_BANDS):
            band = QLabel(self._band_group)
            band.setObjectName("cobweb.band")
            apply_help(band, self._translator, "cobweb.band", family="cobweb")

            frequency = QDoubleSpinBox(self._band_group)
            frequency.setRange(0.1, 1_000.0)
            frequency.setDecimals(6)
            frequency.setSuffix(" MHz")
            apply_help(frequency, self._translator, "field.frequency", family="cobweb")

            half_length = QDoubleSpinBox(self._band_group)
            half_field = LengthField(
                half_length,
                LengthFieldSpec(0.01, 100.0, scale_hint="m"),
                self._translator,
                self._display_units,
            )
            half_field.configure(5.0)
            apply_help(
                half_length,
                self._translator,
                "cobweb.half_length",
                family="cobweb",
            )

            center_to_corner = QLabel(self._band_group)
            tip_gap = QLabel(self._band_group)
            center_to_corner.setObjectName("cobweb.center_to_corner")
            tip_gap.setObjectName("cobweb.tip_gap")
            apply_help(
                center_to_corner,
                self._translator,
                "cobweb.center_to_corner",
                family="cobweb",
            )
            apply_help(
                tip_gap,
                self._translator,
                "cobweb.tip_gap",
                family="cobweb",
            )

            self._band_grid.addWidget(band, index + 1, 0)
            self._band_grid.addWidget(frequency, index + 1, 1)
            self._band_grid.addWidget(half_length, index + 1, 2)
            self._band_grid.addWidget(center_to_corner, index + 1, 3)
            self._band_grid.addWidget(tip_gap, index + 1, 4)
            rows.append(
                _BandRow(
                    name=band,
                    frequency=frequency,
                    half_length=half_length,
                    half_field=half_field,
                    center_to_corner=center_to_corner,
                    tip_gap=tip_gap,
                )
            )
        return tuple(rows)

    def active_band(self) -> str | None:
        data = self._active_band_combo.currentData()
        if isinstance(data, str) and data:
            return data
        return self._band_names[0] if self._band_names else None

    def _refresh_active_band_combo(self, labels: tuple[str, ...]) -> None:
        current = self._active_band_combo.currentData()
        previous = self._updating
        self._updating = True
        try:
            self._active_band_combo.clear()
            for label in dict.fromkeys(labels):
                self._active_band_combo.addItem(label, label)
            if isinstance(current, str) and current in labels:
                index = labels.index(current)
            else:
                index = 0 if labels else -1
            self._active_band_combo.setCurrentIndex(index)
        finally:
            self._updating = previous
        visible = len(labels) > 1
        self._active_band_label.setVisible(visible)
        self._active_band_combo.setVisible(visible)

    def _active_band_selection_changed(self, _index: int) -> None:
        if self._updating:
            return
        band = self.active_band()
        if band is not None:
            self.active_band_changed.emit(band)

    def retranslate(self) -> None:
        self._labels.retranslate()
        self._ground_presets.retranslate()
        retranslate_material_combo(self._material, self._translator)
        retranslate_combo(
            self._ground,
            self._translator,
            ("ground.free_space", "ground.perfect", "ground.finite"),
        )
        self._band_group.setTitle(self._translator.t("cobweb.bands"))
        apply_help(
            self._band_group,
            self._translator,
            "cobweb.bands",
            family="cobweb",
        )
        self._active_band_label.setText(self._translator.t("cobweb.active_band"))
        apply_help(
            self._active_band_label,
            self._translator,
            "cobweb.active_band",
            family="cobweb",
        )
        apply_help(
            self._active_band_combo,
            self._translator,
            "cobweb.active_band",
            family="cobweb",
        )
        for key, header in zip(
            (
                "cobweb.band",
                "field.frequency",
                "cobweb.half_length",
                "cobweb.center_to_corner",
                "cobweb.tip_gap",
            ),
            self._band_headers,
            strict=True,
        ):
            header.setText(self._translator.t(key))
            apply_help(header, self._translator, key, family="cobweb")
        self._load_published.setText(self._translator.t("cobweb.load_g3txq"))
        for index in range(self._transformer_ratio.count()):
            data = self._transformer_ratio.itemData(index)
            if isinstance(data, float):
                self._transformer_ratio.setItemText(
                    index,
                    format_impedance_ratio(data),
                )
        self._model_note.setText(self._translator.t("cobweb.model_note"))
        self._update_geometry()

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

    def load_g3txq(self) -> None:
        """Restore the published G3TXQ five-band table and reference feed."""

        self.set_parameters(
            CobwebParameters(
                bands=G3TXQ_COBWEB_BANDS,
                height_m=COBWEB_REFERENCE_HEIGHT_M,
                transformer_ratio=COBWEB_REFERENCE_TRANSFORMER_RATIO,
                feed_offset_m=COBWEB_REFERENCE_FEED_OFFSET_M,
            )
        )
        self.changed.emit()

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
        apply_radius_units(
            self._translator,
            unit_system,
            self._wire_radius,
        )
        self._height_field.set_display_units(self._display_units)
        self._feed_offset_field.set_display_units(self._display_units)
        for row in self._band_rows:
            row.half_field.set_display_units(self._display_units)
        if parameters is not None:
            self.set_parameters(parameters)

    def set_parameters(self, parameters: CobwebParameters) -> None:
        if len(parameters.bands) > _MAX_EDITOR_BANDS:
            raise ValueError(f"the Cobweb editor supports at most {_MAX_EDITOR_BANDS} bands")
        self._updating = True
        try:
            self._loaded_bands = parameters.bands
            self._band_count = len(parameters.bands)
            self._band_names = [band.name for band in parameters.bands]
            self._refresh_active_band_combo(tuple(self._band_names))
            self._center_ratios = [
                band.center_to_corner_m / band.half_length_m for band in parameters.bands
            ]
            self._feed_offset_m = parameters.feed_offset_m
            self._feed_harness_spread_m = parameters.feed_harness_spread_m
            self._minimum_tip_gap_m = parameters.minimum_tip_gap_m
            self._loaded_height_m = parameters.height_m
            self._loaded_feed_offset_m = parameters.feed_offset_m
            self._loaded_wire_radius_m = parameters.wire_radius_m
            self._displayed_frequencies = []
            self._displayed_halves = []
            for index, row in enumerate(self._band_rows):
                visible = index < len(parameters.bands)
                for widget in (
                    row.name,
                    row.frequency,
                    row.half_length,
                    row.center_to_corner,
                    row.tip_gap,
                ):
                    widget.setVisible(visible)
                if not visible:
                    self._displayed_frequencies.append(0.0)
                    self._displayed_halves.append(0.0)
                    continue
                band = parameters.bands[index]
                row.name.setText(band.name)
                row.frequency.setValue(band.frequency_hz / 1_000_000.0)
                row.half_field.configure(band.half_length_m)
                self._displayed_frequencies.append(row.frequency.value())
                self._displayed_halves.append(row.half_field.value_m())
            self._height_field.configure(parameters.height_m)
            self._azimuth.setValue(parameters.azimuth_deg)
            self._feed_offset_field.configure(parameters.feed_offset_m)
            self._transformer_ratio.setCurrentIndex(
                self._transformer_index(parameters.transformer_ratio)
            )
            self._electrical_length_scale.setValue(parameters.electrical_length_scale)
            self._wire_radius.setValue(radius_from_m(parameters.wire_radius_m, self._unit_system))
            self._displayed_height_m = self._height_field.value_m()
            self._displayed_feed_offset_m = self._feed_offset_field.value_m()
            self._displayed_wire_radius = self._wire_radius.value()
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
        self._update_ground_controls()
        self._update_geometry()

    def _visible_band_count(self) -> int:
        return self._band_count

    def _transformer_index(self, ratio: float) -> int:
        index = self._transformer_ratio.findData(ratio)
        if index >= 0:
            return index
        self._transformer_ratio.addItem(format_impedance_ratio(ratio), ratio)
        return self._transformer_ratio.count() - 1

    def _band(self, index: int) -> CobwebBand:
        row = self._band_rows[index]
        half_length = row.half_field.value_m()
        loaded_half = (
            self._loaded_bands[index].half_length_m
            if index < len(self._loaded_bands)
            else half_length
        )
        unchanged = (
            index < len(self._displayed_halves)
            and abs(half_length - self._displayed_halves[index]) <= 1e-12
        )
        ratio = (
            self._center_ratios[index]
            if index < len(self._center_ratios)
            else G3TXQ_COBWEB_BANDS[0].center_to_corner_m / G3TXQ_COBWEB_BANDS[0].half_length_m
        )
        if unchanged and index < len(self._loaded_bands):
            half_length = loaded_half
            center_to_corner = self._loaded_bands[index].center_to_corner_m
        else:
            center_to_corner = half_length * ratio
        name = self._band_names[index] if index < len(self._band_names) else f"band-{index + 1}"
        frequency: float = round(row.frequency.value() * 1_000_000.0)
        if (
            index < len(self._displayed_frequencies)
            and abs(row.frequency.value() - self._displayed_frequencies[index]) <= 1e-12
            and index < len(self._loaded_bands)
        ):
            frequency = self._loaded_bands[index].frequency_hz
        return CobwebBand(
            name=name,
            frequency_hz=frequency,
            half_length_m=half_length,
            center_to_corner_m=center_to_corner,
        )

    def _unchanged_length(self, displayed: float, baseline: float, loaded: float) -> float:
        return loaded if abs(displayed - baseline) <= 1e-12 else displayed

    def parameters(self) -> CobwebParameters:
        count = self._visible_band_count()
        if count == 0:
            raise ValueError("a Cobweb needs at least one band")
        height = self._unchanged_length(
            self._height_field.value_m(),
            self._displayed_height_m,
            self._loaded_height_m,
        )
        feed_offset = self._unchanged_length(
            self._feed_offset_field.value_m(),
            self._displayed_feed_offset_m,
            self._loaded_feed_offset_m,
        )
        wire_radius = self._unchanged_length(
            radius_to_m(self._wire_radius.value(), self._unit_system),
            radius_to_m(self._displayed_wire_radius, self._unit_system),
            self._loaded_wire_radius_m,
        )
        return CobwebParameters(
            bands=tuple(self._band(index) for index in range(count)),
            height_m=height,
            azimuth_deg=self._azimuth.value(),
            wire_radius_m=wire_radius,
            material=self._selected_material(),
            ground=self._ground_model(),
            transformer_ratio=float(self._transformer_ratio.currentData()),
            electrical_length_scale=self._electrical_length_scale.value(),
            feed_offset_m=feed_offset,
            feed_harness_spread_m=self._feed_harness_spread_m,
            minimum_tip_gap_m=self._minimum_tip_gap_m,
        )

    def _update_geometry(self) -> None:
        try:
            parameters = self.parameters()
        except (ValueError, TypeError) as exc:
            self._geometry.setText(translate_validation_error(exc, self._translator))
            return
        unit = self._translator.t(length_unit_key(self._unit_system))
        rows: list[str] = []
        for band in parameters.bands:
            side = band.side_m(parameters.minimum_tip_gap_m)
            center = length_from_m(band.center_to_corner_m, self._unit_system)
            gap = length_from_m(
                band.tip_gap_m(parameters.minimum_tip_gap_m),
                self._unit_system,
            )
            rows.append(
                self._translator.t(
                    "cobweb.band_geometry",
                    band=band.name,
                    side=f"{length_from_m(side, self._unit_system):.2f}",
                    center=f"{center:.2f}",
                    gap=f"{gap:.3f}",
                    unit=unit,
                )
            )
        physical = length_from_m(
            parameters.physical_element_conductor_length_m,
            self._unit_system,
        )
        modeled = length_from_m(
            parameters.element_conductor_length_m,
            self._unit_system,
        )
        harness = length_from_m(
            parameters.feed_network_conductor_length_m,
            self._unit_system,
        )
        self._geometry.setText(
            self._translator.t(
                "cobweb.geometry",
                physical=f"{physical:.2f}",
                total=f"{modeled:.2f}",
                harness=f"{harness:.2f}",
                unit=unit,
            )
            + "\n"
            + "\n".join(rows)
        )
        for index, row in enumerate(self._band_rows):
            if index >= len(parameters.bands):
                continue
            band = parameters.bands[index]
            row.center_to_corner.setText(
                f"{length_from_m(band.center_to_corner_m, self._unit_system):.2f} {unit}"
            )
            gap = length_from_m(
                band.tip_gap_m(parameters.minimum_tip_gap_m),
                self._unit_system,
            )
            row.tip_gap.setText(f"{gap:.3f} {unit}")


class _BandRow:
    """The widgets and length helper for one editable band row."""

    __slots__ = (
        "center_to_corner",
        "frequency",
        "half_field",
        "half_length",
        "name",
        "tip_gap",
    )

    def __init__(
        self,
        *,
        name: QLabel,
        frequency: QDoubleSpinBox,
        half_length: QDoubleSpinBox,
        half_field: LengthField,
        center_to_corner: QLabel,
        tip_gap: QLabel,
    ) -> None:
        self.name = name
        self.frequency = frequency
        self.half_length = half_length
        self.half_field = half_field
        self.center_to_corner = center_to_corner
        self.tip_gap = tip_gap
