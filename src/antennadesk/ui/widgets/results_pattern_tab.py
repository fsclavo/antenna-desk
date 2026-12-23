# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Pattern tab: frequency/cut controls, cuts, 3D lobe, and polarization."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from dataclasses import replace
from pathlib import Path

import pyqtgraph as pg
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QHBoxLayout,
    QLabel,
    QSplitter,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from ...domain.antennas.flower_pot import FlowerPotParameters
from ...domain.environment.ground import GroundKind
from ...domain.projects.project import DesignVariant
from ...domain.simulation.band_result import BandResult
from ...domain.simulation.bands import amateur_band_for
from ...domain.simulation.metrics import axial_ratio_db, cp_gain_db
from ...domain.simulation.pattern import (
    PatternGainMetric,
    front_to_back_db,
    max_power_gain_db,
    pattern_gain_offset_db,
)
from ...domain.simulation.result import FrequencyResult, SimulationResult
from ..fonts import apply_plot_fonts
from ..help import apply_help
from ..i18n import Translator
from ..pattern_orientation import antenna_orientation, forward_axis_azimuth
from ..pattern_overlay import OverlayMode, overlay_from_model
from ..pattern_scale import (
    DEFAULT_FIXED_FLOOR_DB,
    FIXED_FLOOR_CHOICES_DB,
    PatternRadialScale,
)
from ..theme import ThemeColors, theme_colors
from .chart_cursor import ChartCursor, CursorSeries
from .polar_pattern_view import PolarPatternView
from .radiation_pattern_3d_view import RadiationPattern3DView


class PatternTab(QWidget):
    """Own the cut, 3D lobe, and polarization pattern views."""

    band_requested = Signal(object)
    selection_changed = Signal()
    camera_changed = Signal(float, float)

    def __init__(self, translator: Translator, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._translator = translator
        self._colors = theme_colors(self.palette())
        self._design: DesignVariant | None = None
        self._result: SimulationResult | None = None
        self._frequencies: tuple[FrequencyResult, ...] = ()
        self._band_results: tuple[BandResult | None, ...] = ()

        self._pattern_frequency = QComboBox(self)
        self._pattern_frequency_label = QLabel(self)
        self._azimuth_cut = QComboBox(self)
        self._azimuth_cut_label = QLabel(self)
        self._elevation_cut = QComboBox(self)
        self._elevation_cut_label = QLabel(self)
        self._pattern_metric = QComboBox(self)
        for metric in PatternGainMetric:
            self._pattern_metric.addItem("", metric.value)
        self._pattern_metric_label = QLabel(self)
        self._pattern_scale = QComboBox(self)
        self._pattern_scale.addItem("", PatternRadialScale.AUTO.value)
        for floor_db in FIXED_FLOOR_CHOICES_DB:
            self._pattern_scale.addItem("", floor_db)
        self._pattern_scale_label = QLabel(self)
        self._pattern_scale.currentIndexChanged.connect(self._on_pattern_scale_changed)
        self._pattern_metric_summary = QLabel(self)
        self._pattern_metric_summary.setWordWrap(True)
        self._azimuth_plot = self._make_plot()
        self._elevation_plot = self._make_plot()
        self._azimuth_polar = PolarPatternView(translator, self)
        self._elevation_polar = PolarPatternView(translator, self)
        self._pattern_3d = RadiationPattern3DView(translator, self)
        self._pattern_3d.camera_changed.connect(self._on_camera_changed)
        self._pattern_3d_tab = QWidget(self)
        self._pattern_3d_tab_layout = QVBoxLayout(self._pattern_3d_tab)
        self._pattern_3d_tab_layout.setContentsMargins(0, 0, 0, 0)
        overlay_controls = QHBoxLayout()
        self._pattern_overlay_show = QCheckBox(self._pattern_3d_tab)
        self._pattern_overlay_mode = QComboBox(self._pattern_3d_tab)
        for mode in OverlayMode:
            self._pattern_overlay_mode.addItem("", mode.value)
        self._pattern_overlay_mode.setEnabled(False)
        self._pattern_overlay_show.toggled.connect(self._overlay_visibility_changed)
        self._pattern_overlay_mode.currentIndexChanged.connect(self._overlay_mode_changed)
        overlay_controls.addWidget(self._pattern_overlay_show)
        overlay_controls.addWidget(self._pattern_overlay_mode)
        overlay_controls.addStretch(1)
        self._pattern_3d_tab_layout.addLayout(overlay_controls)
        self._pattern_3d_tab_layout.addWidget(self._pattern_3d)
        self._cp_gain_overlay = QCheckBox(self)
        self._cp_gain_overlay.toggled.connect(self._render_patterns)
        self._polarization_tab = QWidget(self)
        self._ar_azimuth_plot = self._make_plot()
        self._ar_elevation_plot = self._make_plot()
        polarization_splitter = QSplitter(Qt.Orientation.Horizontal, self._polarization_tab)
        polarization_splitter.addWidget(self._ar_azimuth_plot)
        polarization_splitter.addWidget(self._ar_elevation_plot)
        polarization_splitter.setStretchFactor(0, 1)
        polarization_splitter.setStretchFactor(1, 1)
        polarization_layout = QVBoxLayout(self._polarization_tab)
        polarization_layout.setContentsMargins(0, 0, 0, 0)
        polarization_layout.addWidget(polarization_splitter)
        pattern_controls = QHBoxLayout()
        pattern_controls.addWidget(self._pattern_frequency_label)
        pattern_controls.addWidget(self._pattern_frequency)
        pattern_controls.addSpacing(12)
        pattern_controls.addWidget(self._azimuth_cut_label)
        pattern_controls.addWidget(self._azimuth_cut)
        pattern_controls.addSpacing(12)
        pattern_controls.addWidget(self._elevation_cut_label)
        pattern_controls.addWidget(self._elevation_cut)
        pattern_controls.addSpacing(12)
        pattern_controls.addWidget(self._pattern_metric_label)
        pattern_controls.addWidget(self._pattern_metric)
        pattern_controls.addSpacing(12)
        pattern_controls.addWidget(self._pattern_scale_label)
        pattern_controls.addWidget(self._pattern_scale)
        pattern_controls.addSpacing(12)
        pattern_controls.addWidget(self._cp_gain_overlay)
        pattern_controls.addStretch(1)
        pattern_layout = QVBoxLayout(self)
        pattern_layout.setContentsMargins(0, 0, 0, 0)
        pattern_layout.addLayout(pattern_controls)
        pattern_layout.addWidget(self._pattern_metric_summary)
        azimuth_splitter = QSplitter(Qt.Orientation.Vertical, self)
        azimuth_splitter.addWidget(self._azimuth_plot)
        azimuth_splitter.addWidget(self._azimuth_polar)
        azimuth_splitter.setStretchFactor(0, 1)
        azimuth_splitter.setStretchFactor(1, 1)
        elevation_splitter = QSplitter(Qt.Orientation.Vertical, self)
        elevation_splitter.addWidget(self._elevation_plot)
        elevation_splitter.addWidget(self._elevation_polar)
        elevation_splitter.setStretchFactor(0, 1)
        elevation_splitter.setStretchFactor(1, 1)
        cuts_splitter = QSplitter(Qt.Orientation.Horizontal, self)
        cuts_splitter.addWidget(azimuth_splitter)
        cuts_splitter.addWidget(elevation_splitter)
        cuts_splitter.setStretchFactor(0, 1)
        cuts_splitter.setStretchFactor(1, 1)
        self._cut_tab = QWidget(self)
        cut_layout = QVBoxLayout(self._cut_tab)
        cut_layout.setContentsMargins(0, 0, 0, 0)
        cut_layout.addWidget(cuts_splitter)
        self._pattern_view_tabs = QTabWidget(self)
        self._pattern_view_tabs.addTab(self._cut_tab, "")
        self._pattern_view_tabs.addTab(self._pattern_3d_tab, "")
        self._pattern_view_tabs.addTab(self._polarization_tab, "")
        pattern_layout.addWidget(self._pattern_view_tabs)

        self._azimuth_cursor = ChartCursor(self._azimuth_plot)
        self._elevation_cursor = ChartCursor(self._elevation_plot)
        self._pattern_frequency.currentIndexChanged.connect(self._on_frequency_changed)
        self._azimuth_cut.currentIndexChanged.connect(self._render_patterns)
        self._elevation_cut.currentIndexChanged.connect(self._render_patterns)
        self._pattern_metric.currentIndexChanged.connect(self._render_patterns)
        self._pattern_metric.currentIndexChanged.connect(self._update_metric_help)
        self.retranslate()

    @staticmethod
    def _make_plot() -> pg.PlotWidget:
        plot = pg.PlotWidget()
        plot.showGrid(x=True, y=True, alpha=0.3)
        return plot

    def set_design(self, design: DesignVariant | None) -> None:
        """Apply the design overlay and refresh the 3D pattern."""

        self._design = design
        overlay = overlay_from_model(
            design.antenna if design is not None else None,
            forward_azimuth=(
                forward_axis_azimuth(design.parameters) if design is not None else None
            ),
        )
        if (
            overlay is not None
            and design is not None
            and isinstance(design.parameters, FlowerPotParameters)
        ):
            # The pattern overlay is a physical-construction aid: anchor it at
            # the feed connector, not at the NEC equivalent source at the arm
            # junction. The geometry scene still marks both points separately.
            anchor = (
                0.0,
                0.0,
                design.parameters.physical_feed_height_m,
            )
            overlay = replace(overlay, feed=anchor, center=anchor)
        self._pattern_3d.set_overlay(overlay)
        self._render_patterns()

    def set_result(
        self,
        result: SimulationResult | None,
        entries: Sequence[tuple[BandResult | None, FrequencyResult]],
    ) -> None:
        """Populate the frequency selector and reset the cuts."""

        self._result = result
        self._frequencies = tuple(frequency for _band, frequency in entries)
        self._band_results = tuple(band for band, _frequency in entries)
        self._pattern_frequency.blockSignals(True)
        self._pattern_frequency.clear()
        for band_result, frequency in entries:
            band_name = (
                band_result.band.name
                if band_result is not None
                else getattr(amateur_band_for(frequency.frequency_hz), "name", None)
            )
            label = f"{frequency.frequency_hz / 1e6:g} MHz"
            if band_name is not None:
                label += f" ({band_name})"
            self._pattern_frequency.addItem(label)
        if self._frequencies:
            target = (
                self._design.parameters.frequency_hz
                if self._design is not None
                else self._frequencies[0].frequency_hz
            )
            candidate_indices = [
                index
                for index, band_result in enumerate(self._band_results)
                if band_result is None or band_result.result is result
            ]
            if not candidate_indices:
                candidate_indices = list(range(len(self._frequencies)))
            self._pattern_frequency.setCurrentIndex(
                min(
                    candidate_indices,
                    key=lambda index: abs(self._frequencies[index].frequency_hz - target),
                )
            )
        self._pattern_frequency.blockSignals(False)
        self._populate_cut_values()

    def select_index(self, index: int) -> None:
        """Select a pattern frequency without re-entering the change handler."""

        if not 0 <= index < self._pattern_frequency.count():
            return
        self._pattern_frequency.blockSignals(True)
        self._pattern_frequency.setCurrentIndex(index)
        self._pattern_frequency.blockSignals(False)
        self._populate_cut_values()
        self._render_patterns()

    def current_index(self) -> int:
        return self._pattern_frequency.currentIndex()

    def selected_frequency(self) -> FrequencyResult | None:
        return self._selected_pattern_frequency()

    def camera(self) -> tuple[float, float]:
        """Return the 3D lobe camera yaw and pitch in degrees."""

        return self._pattern_3d.camera_angles()

    def set_camera(self, yaw_deg: float, pitch_deg: float) -> None:
        """Apply a linked camera without emitting a feedback signal."""

        self._pattern_3d.set_camera(yaw_deg, pitch_deg)

    def _on_camera_changed(self, yaw_deg: float, pitch_deg: float) -> None:
        self.camera_changed.emit(yaw_deg, pitch_deg)

    def _overlay_visibility_changed(self, visible: bool) -> None:
        self._pattern_3d.set_overlay_visible(visible)
        self._pattern_overlay_mode.setEnabled(visible)
        self._pattern_3d.update()

    def _overlay_mode_changed(self, *_args: object) -> None:
        value = self._pattern_overlay_mode.currentData()
        try:
            mode = OverlayMode(str(value))
        except ValueError:
            mode = OverlayMode.AUTO
        self._pattern_3d.set_overlay_mode(mode)

    def save_image(self, path: Path) -> None:
        """Save the active pattern view as a PNG."""

        widget = self._pattern_3d if self._pattern_view_tabs.currentIndex() == 1 else self._cut_tab
        if widget is self._cut_tab:
            if widget.width() < 100 or widget.height() < 100:
                widget.resize(1_200, 800)
            layout = widget.layout()
            if layout is not None:
                layout.activate()
            pixmap = QPixmap(widget.size())
            pixmap.fill(self._colors.background)
            widget.render(pixmap)
        else:
            pixmap = widget.grab()
        if pixmap.isNull() or not pixmap.save(str(path), "PNG"):
            raise OSError(f"could not write pattern image: {path}")

    def refresh(self) -> None:
        """Refresh the cuts, 3D lobe, polarization charts, and summary."""

        self._render_patterns()

    def _plots(self) -> tuple[pg.PlotWidget, ...]:
        return (
            self._azimuth_plot,
            self._elevation_plot,
            self._ar_azimuth_plot,
            self._ar_elevation_plot,
        )

    def apply_theme(self, colors: ThemeColors | None = None) -> None:
        """Apply the current palette to pattern plots, cursors, and views."""

        self._colors = colors if colors is not None else theme_colors(self.palette())
        for plot in self._plots():
            plot.setBackground(self._colors.plot_background)
            for axis_name in ("left", "bottom"):
                axis = plot.getAxis(axis_name)
                axis.setPen(self._colors.axis)
                axis.setTextPen(self._colors.axis)
            legend = plot.plotItem.legend
            if legend is not None:
                legend.setLabelTextColor(self._colors.text)
        apply_plot_fonts(self._plots())
        for cursor in (self._azimuth_cursor, self._elevation_cursor):
            cursor.set_colors(
                text=self._colors.text,
                background=self._colors.background,
                line=self._colors.dimension,
            )
        self._azimuth_polar.update()
        self._elevation_polar.update()
        self._pattern_3d.update()

    def apply_fonts(self) -> None:
        apply_plot_fonts(self._plots())

    def retranslate(self) -> None:
        """Refresh pattern labels, tab captions, and accessibility help."""

        t = self._translator
        self._pattern_overlay_show.setText(t.t("pattern.overlay_show"))
        for index, mode in enumerate(OverlayMode):
            self._pattern_overlay_mode.setItemText(
                index,
                t.t(f"pattern.overlay_mode.{mode.value}"),
            )
        self._pattern_view_tabs.setTabText(0, t.t("pattern.cut_tab"))
        self._pattern_view_tabs.setTabText(1, t.t("pattern.3d_tab"))
        self._pattern_view_tabs.setTabText(2, t.t("pattern.polarization_tab"))
        self._pattern_view_tabs.setTabToolTip(0, t.t("help.tab.pattern"))
        self._pattern_view_tabs.setTabToolTip(1, t.t("help.tab.pattern"))
        self._pattern_view_tabs.setTabToolTip(2, t.t("help.tab.polarization"))
        self._cp_gain_overlay.setText(t.t("pattern.cp_overlay"))
        self._pattern_frequency_label.setText(t.t("pattern.frequency"))
        self._azimuth_cut_label.setText(t.t("pattern.azimuth_cut"))
        self._elevation_cut_label.setText(t.t("pattern.elevation_cut"))
        self._pattern_metric_label.setText(t.t("pattern.metric"))
        for index, metric in enumerate(PatternGainMetric):
            self._pattern_metric.setItemText(
                index,
                t.t(f"pattern.metric.{metric.value}"),
            )
        self._update_metric_help()
        self._pattern_scale_label.setText(t.t("pattern.scale"))
        self._pattern_scale.setItemText(0, t.t("pattern.scale.auto"))
        for index in range(1, self._pattern_scale.count()):
            data = self._pattern_scale.itemData(index)
            if isinstance(data, (int, float)) and not isinstance(data, bool):
                self._pattern_scale.setItemText(
                    index,
                    t.t("pattern.scale.fixed_option", floor=f"{float(data):g}"),
                )
        for plot, key in (
            (self._azimuth_plot, "chart.pattern"),
            (self._elevation_plot, "chart.pattern"),
        ):
            apply_help(plot, t, key)
        for label, control, key in (
            (self._pattern_frequency_label, self._pattern_frequency, "pattern.frequency"),
            (self._azimuth_cut_label, self._azimuth_cut, "pattern.azimuth_cut"),
            (self._elevation_cut_label, self._elevation_cut, "pattern.elevation_cut"),
            (self._pattern_scale_label, self._pattern_scale, "pattern.scale"),
        ):
            apply_help(label, t, key)
            apply_help(control, t, key)
        apply_help(self._pattern_metric_summary, t, "pattern.metric_summary")
        apply_help(self._pattern_overlay_show, t, "pattern.overlay_show")
        apply_help(self._pattern_overlay_mode, t, "pattern.overlay_mode")
        apply_help(self._cp_gain_overlay, t, "pattern.cp_overlay")
        apply_help(self._ar_azimuth_plot, t, "chart.axial_ratio")
        apply_help(self._ar_elevation_plot, t, "chart.axial_ratio")
        self._azimuth_polar.retranslate()
        self._elevation_polar.retranslate()
        self._pattern_view_tabs.setAccessibleDescription(t.t("help.tab.pattern"))

    def _on_frequency_changed(self, index: int) -> None:
        if 0 <= index < len(self._band_results):
            band_result = self._band_results[index]
            if band_result is not None and band_result.result is not self._result:
                self.band_requested.emit(band_result)
                return
        self._populate_cut_values()
        self._render_patterns()
        self.selection_changed.emit()

    def _update_metric_help(self, *_args: object) -> None:
        key = f"pattern.metric.{self._pattern_metric_value().value}"
        apply_help(self._pattern_metric, self._translator, key)
        apply_help(self._pattern_metric_label, self._translator, key)

    def _pattern_metric_value(self) -> PatternGainMetric:
        value = self._pattern_metric.currentData()
        try:
            return PatternGainMetric(str(value))
        except ValueError:
            return PatternGainMetric.POWER

    def _pattern_metric_name(self) -> str:
        return self._translator.t(f"pattern.metric.{self._pattern_metric_value().value}")

    def _selected_pattern_frequency(self) -> FrequencyResult | None:
        index = self._pattern_frequency.currentIndex()
        if 0 <= index < len(self._frequencies):
            return self._frequencies[index]
        return None

    @staticmethod
    def _cut_value(combo: QComboBox) -> float | None:
        value = combo.currentData()
        return float(value) if isinstance(value, (int, float)) else None

    @staticmethod
    def _set_cut_values(
        combo: QComboBox,
        values: Sequence[float],
        *,
        default: float | None,
        label: Callable[[float], str],
    ) -> None:
        current = combo.currentData()
        combo.blockSignals(True)
        combo.clear()
        for value in values:
            combo.addItem(label(value), value)
        combo.blockSignals(False)
        selected = (
            float(current)
            if isinstance(current, (int, float)) and float(current) in values
            else default
        )
        combo.blockSignals(True)
        combo.setCurrentIndex(combo.findData(selected) if selected is not None else -1)
        combo.blockSignals(False)

    def _populate_cut_values(self) -> None:
        frequency = self._selected_pattern_frequency()
        points = (
            [point for point in frequency.far_field if point.gain_total_db is not None]
            if frequency is not None
            else []
        )
        if not points:
            self._set_cut_values(
                self._azimuth_cut,
                (),
                default=None,
                label=lambda value: f"θ={value:g}°",
            )
            self._set_cut_values(
                self._elevation_cut,
                (),
                default=None,
                label=lambda value: f"φ={value:g}°",
            )
            return
        maximum = max(
            points,
            key=lambda point: point.gain_total_db if point.gain_total_db is not None else -math.inf,
        )
        theta_values = tuple(sorted({point.theta_deg for point in points}))
        phi_values = tuple(sorted({point.phi_deg for point in points}))
        self._set_cut_values(
            self._azimuth_cut,
            theta_values,
            default=maximum.theta_deg,
            label=lambda value: f"θ={value:g}°",
        )
        self._set_cut_values(
            self._elevation_cut,
            phi_values,
            default=maximum.phi_deg,
            label=lambda value: f"φ={value:g}°",
        )

    def _pattern_scale_value(self) -> tuple[PatternRadialScale, float]:
        data = self._pattern_scale.currentData()
        if isinstance(data, (int, float)) and not isinstance(data, bool):
            floor_db = float(data)
            if math.isfinite(floor_db) and floor_db > 0.0:
                return PatternRadialScale.FIXED_DB, floor_db
        return PatternRadialScale.AUTO, DEFAULT_FIXED_FLOOR_DB

    def _on_pattern_scale_changed(self, _index: int = -1) -> None:
        self._apply_pattern_scale()

    def _apply_pattern_scale(self) -> None:
        mode, floor_db = self._pattern_scale_value()
        self._azimuth_polar.set_scale(mode, floor_db)
        self._elevation_polar.set_scale(mode, floor_db)
        self._pattern_3d.set_scale(mode, floor_db)

    def _render_patterns(self) -> None:
        for plot in (self._azimuth_plot, self._elevation_plot):
            plot.clear()
        for plot in (self._ar_azimuth_plot, self._ar_elevation_plot):
            plot.clear()
            plot.setTitle(self._translator.t("pattern.ar_none"), color=self._colors.text)
        for cursor in (self._azimuth_cursor, self._elevation_cursor):
            cursor.clear()
        self._azimuth_polar.set_points(())
        self._elevation_polar.set_points(())
        self._pattern_3d.set_points(())
        self._pattern_metric_summary.setText("")
        self._pattern_scale.setEnabled(False)
        self._cp_gain_overlay.setEnabled(False)
        if self._result is None or not self._result.frequencies:
            self._set_empty_pattern(self._translator.t("results.none"))
            return
        frequency = self._selected_pattern_frequency()
        if frequency is None:
            title = (
                self._translator.t("pattern.negative_resistance")
                if any(item.impedance_ohm.real <= 0.0 for item in self._result.frequencies)
                else self._translator.t("pattern.none")
            )
            self._set_empty_pattern(title)
            return
        has_axial_ratio = any(axial_ratio_db(point) is not None for point in frequency.far_field)
        self._cp_gain_overlay.setEnabled(has_axial_ratio)
        if has_axial_ratio:
            self._render_polarization_cuts(frequency)
        metric = self._pattern_metric_value()
        metric_label = self._pattern_metric_name()
        offset = pattern_gain_offset_db(frequency, metric)
        if offset is None:
            title = (
                self._translator.t("pattern.negative_resistance")
                if frequency.impedance_ohm.real <= 0.0
                else self._translator.t("pattern.metric_unavailable", metric=metric_label)
            )
            self._set_empty_pattern(title)
            self._update_metric_summary(frequency)
            return
        self._azimuth_polar.set_metric_label(metric_label)
        self._elevation_polar.set_metric_label(metric_label)
        self._pattern_3d.set_metric_label(metric_label)
        self._pattern_scale.setEnabled(max_power_gain_db(frequency.far_field) is not None)
        self._render_azimuth_cut(frequency, metric_label, offset)
        self._render_elevation_cut(frequency, metric_label, offset)
        ground = (
            self._design is not None
            and self._design.antenna.environment.ground.kind is not GroundKind.FREE_SPACE
        )
        parameters = self._design.parameters if self._design is not None else None
        antenna_azimuth, antenna_vertical = antenna_orientation(parameters)
        model = self._design.antenna if self._design is not None else None
        footprint_segments = (
            tuple(
                (wire.start.x_m, wire.start.y_m, wire.end.x_m, wire.end.y_m) for wire in model.wires
            )
            if model is not None
            else ()
        )
        feed_point: tuple[float, float] | None = None
        if model is not None:
            try:
                feed_wire = model.feed_wire
                ratio = min(max(model.feed.offset_m / feed_wire.length_m, 0.0), 1.0)
                feed_point = (
                    feed_wire.start.x_m + (feed_wire.end.x_m - feed_wire.start.x_m) * ratio,
                    feed_wire.start.y_m + (feed_wire.end.y_m - feed_wire.start.y_m) * ratio,
                )
            except (ValueError, AttributeError):
                feed_point = None
        self._pattern_3d.set_points(
            tuple(
                (point.theta_deg, point.phi_deg, point.gain_total_db + offset)
                for point in frequency.far_field
                if point.gain_total_db is not None
            ),
            ground=ground,
            antenna_azimuth=antenna_azimuth,
            antenna_vertical=antenna_vertical,
            forward_azimuth=forward_axis_azimuth(parameters),
            front_to_back_db=front_to_back_db(frequency.far_field),
            footprint_segments=footprint_segments,
            feed_point=feed_point,
        )
        self._update_metric_summary(frequency)
        self._apply_pattern_scale()

    def _set_empty_pattern(self, title: str) -> None:
        for plot in (self._azimuth_plot, self._elevation_plot):
            plot.setTitle(title, color=self._colors.text)
        for cursor in (self._azimuth_cursor, self._elevation_cursor):
            cursor.clear()
        self._azimuth_polar.set_points(())
        self._elevation_polar.set_points(())
        self._pattern_3d.set_points(())
        self._pattern_scale.setEnabled(False)

    def _render_azimuth_cut(
        self,
        frequency: FrequencyResult,
        metric_label: str,
        offset: float,
    ) -> None:
        cut = self._cut_value(self._azimuth_cut)
        points = (
            [
                (point.phi_deg, point.gain_total_db + offset)
                for point in frequency.far_field
                if point.gain_total_db is not None
                and cut is not None
                and abs(point.theta_deg - cut) < 1e-6
            ]
            if cut is not None
            else []
        )
        if not points:
            self._azimuth_plot.setTitle(
                self._translator.t("pattern.none"),
                color=self._colors.text,
            )
            self._azimuth_polar.set_points(())
            return
        points.sort(key=lambda item: item[0])
        angle = [item[0] for item in points]
        gain = [item[1] for item in points]
        overlay = self._cp_overlay_points(frequency, cut=cut, axis="phi")
        title = self._translator.t(
            "pattern.azimuth_title",
            cut=f"{cut:g}",
            metric=metric_label,
        )
        if overlay:
            title = f"{title} · {self._translator.t('pattern.cp_overlay')}"
        self._azimuth_plot.setTitle(title, color=self._colors.text)
        self._azimuth_plot.setLabel(
            "bottom",
            self._translator.t("pattern.azimuth"),
            color=self._colors.text,
        )
        self._azimuth_plot.setLabel(
            "left",
            self._translator.t("pattern.metric_axis", metric=metric_label),
            color=self._colors.text,
        )
        self._azimuth_plot.plot(
            angle,
            gain,
            pen=pg.mkPen(self._colors.pattern, width=2),
            symbol="o",
            symbolSize=4,
        )
        if overlay:
            self._azimuth_plot.plot(
                [item[0] for item in overlay],
                [item[1] for item in overlay],
                pen=pg.mkPen(self._colors.series_b, width=2, style=Qt.PenStyle.DashLine),
                symbol="t",
                symbolSize=4,
            )
        self._azimuth_plot.setXRange(min(angle), max(angle), padding=0.02)
        self._azimuth_cursor.set_series(
            (
                CursorSeries(
                    metric_label,
                    tuple(angle),
                    tuple(gain),
                    self._colors.pattern,
                ),
            ),
            readout_builder=lambda cursor_x, values: self._pattern_readout(cursor_x, "φ", values),
            wrap_period=360.0,
        )
        self._azimuth_polar.set_cut(cut, symbol="θ")
        self._azimuth_polar.set_mirror(False)
        self._azimuth_polar.set_closed(True)
        parameters = self._design.parameters if self._design is not None else None
        azimuth, vertical = antenna_orientation(parameters)
        if azimuth is not None and not vertical:
            self._azimuth_polar.set_antenna(azimuth)
        else:
            self._azimuth_polar.set_antenna(None, vertical=vertical)
        self._azimuth_polar.set_title(
            f"{self._translator.t('pattern.polar_azimuth')} · {metric_label}"
        )
        self._azimuth_polar.set_points(tuple(zip(angle, gain, strict=True)))

    def _render_elevation_cut(
        self,
        frequency: FrequencyResult,
        metric_label: str,
        offset: float,
    ) -> None:
        cut = self._cut_value(self._elevation_cut)
        points = (
            [
                (point.theta_deg, point.gain_total_db + offset)
                for point in frequency.far_field
                if point.gain_total_db is not None
                and cut is not None
                and abs(point.phi_deg - cut) < 1e-6
            ]
            if cut is not None
            else []
        )
        if not points:
            self._elevation_plot.setTitle(
                self._translator.t("pattern.none"),
                color=self._colors.text,
            )
            self._elevation_polar.set_points(())
            return
        points.sort(key=lambda item: item[0])
        angle = [item[0] for item in points]
        gain = [item[1] for item in points]
        overlay = self._cp_overlay_points(frequency, cut=cut, axis="theta")
        title = self._translator.t(
            "pattern.elevation_title",
            cut=f"{cut:g}",
            metric=metric_label,
        )
        if overlay:
            title = f"{title} · {self._translator.t('pattern.cp_overlay')}"
        self._elevation_plot.setTitle(title, color=self._colors.text)
        self._elevation_plot.setLabel(
            "bottom",
            self._translator.t("pattern.elevation"),
            color=self._colors.text,
        )
        self._elevation_plot.setLabel(
            "left",
            self._translator.t("pattern.metric_axis", metric=metric_label),
            color=self._colors.text,
        )
        self._elevation_plot.plot(
            angle,
            gain,
            pen=pg.mkPen(self._colors.pattern, width=2),
            symbol="o",
            symbolSize=4,
        )
        if overlay:
            self._elevation_plot.plot(
                [item[0] for item in overlay],
                [item[1] for item in overlay],
                pen=pg.mkPen(self._colors.series_b, width=2, style=Qt.PenStyle.DashLine),
                symbol="t",
                symbolSize=4,
            )
        self._elevation_plot.setXRange(min(angle), max(angle), padding=0.02)
        self._elevation_cursor.set_series(
            (
                CursorSeries(
                    metric_label,
                    tuple(angle),
                    tuple(gain),
                    self._colors.pattern,
                ),
            ),
            readout_builder=lambda cursor_x, values: self._pattern_readout(cursor_x, "θ", values),
        )
        self._elevation_polar.set_cut(cut, symbol="φ")
        self._elevation_polar.set_mirror(True)
        self._elevation_polar.set_closed(max(angle) >= 180.0)
        parameters = self._design.parameters if self._design is not None else None
        orientation = getattr(parameters, "orientation", None)
        vertical = getattr(orientation, "value", orientation) == "vertical"
        self._elevation_polar.set_antenna(None, vertical=vertical)
        self._elevation_polar.set_title(
            f"{self._translator.t('pattern.polar_elevation')} · {metric_label}"
        )
        self._elevation_polar.set_points(tuple(zip(angle, gain, strict=True)))

    def _cp_overlay_points(
        self,
        frequency: FrequencyResult,
        *,
        cut: float | None,
        axis: str,
    ) -> list[tuple[float, float]]:
        if cut is None or not self._cp_gain_overlay.isChecked():
            return []
        points: list[tuple[float, float]] = []
        for point in frequency.far_field:
            other = point.theta_deg if axis == "phi" else point.phi_deg
            if abs(other - cut) >= 1e-6:
                continue
            value = cp_gain_db(point)
            if value is not None:
                points.append((point.phi_deg if axis == "phi" else point.theta_deg, value))
        points.sort(key=lambda item: item[0])
        return points

    def _render_polarization_cuts(self, frequency: FrequencyResult) -> None:
        azimuth_cut = self._cut_value(self._azimuth_cut)
        elevation_cut = self._cut_value(self._elevation_cut)
        azimuth: list[tuple[float, float]] = []
        if azimuth_cut is not None:
            for point in frequency.far_field:
                if abs(point.theta_deg - azimuth_cut) >= 1e-6:
                    continue
                value = axial_ratio_db(point)
                if value is not None:
                    azimuth.append((point.phi_deg, value))
        elevation: list[tuple[float, float]] = []
        if elevation_cut is not None:
            for point in frequency.far_field:
                if abs(point.phi_deg - elevation_cut) >= 1e-6:
                    continue
                value = axial_ratio_db(point)
                if value is not None:
                    elevation.append((point.theta_deg, value))
        self._plot_axial_ratio(
            self._ar_azimuth_plot,
            azimuth,
            title_key="pattern.ar_azimuth_title",
            cut=azimuth_cut,
            x_key="pattern.azimuth",
        )
        self._plot_axial_ratio(
            self._ar_elevation_plot,
            elevation,
            title_key="pattern.ar_elevation_title",
            cut=elevation_cut,
            x_key="pattern.elevation",
        )

    def _plot_axial_ratio(
        self,
        plot: pg.PlotWidget,
        points: list[tuple[float, float]],
        *,
        title_key: str,
        cut: float | None,
        x_key: str,
    ) -> None:
        if not points or cut is None:
            plot.setTitle(self._translator.t("pattern.ar_none"), color=self._colors.text)
            return
        points.sort(key=lambda item: item[0])
        angles = [item[0] for item in points]
        values = [item[1] for item in points]
        title = self._translator.t(title_key, cut=f"{cut:g}")
        title = f"{title} · {self._translator.t('pattern.ar_reference')}"
        plot.setTitle(title, color=self._colors.text)
        plot.setLabel("bottom", self._translator.t(x_key), color=self._colors.text)
        plot.setLabel("left", self._translator.t("pattern.ar_axis"), color=self._colors.text)
        plot.plot(
            angles,
            values,
            pen=pg.mkPen(self._colors.pattern, width=2),
            symbol="d",
            symbolSize=4,
        )
        plot.plot(
            [min(angles), max(angles)],
            [3.0, 3.0],
            pen=pg.mkPen(self._colors.secondary_text, width=1, style=Qt.PenStyle.DashLine),
        )
        plot.setXRange(min(angles), max(angles), padding=0.02)
        plot.setYRange(0.0, max(6.0, max(values) * 1.15))

    def _update_metric_summary(self, frequency: FrequencyResult) -> None:
        self._pattern_metric_summary.setText(
            self._translator.t(
                "pattern.metric_summary",
                power=self._metric_value(max_power_gain_db(frequency.far_field)),
                directivity=self._metric_value(frequency.directivity_db),
                realized=self._metric_value(frequency.realized_gain_db),
            )
        )

    def _metric_value(self, value: float | None) -> str:
        if value is None or not math.isfinite(value):
            return self._translator.t("pattern.metric_value_unavailable")
        return f"{value:.2f} dBi"

    def _pattern_readout(
        self,
        angle_deg: float,
        symbol: str,
        values: tuple[tuple[str, float], ...],
    ) -> str:
        gain = f"{values[0][0]}: {values[0][1]:.3f} dBi" if values else "—"
        return self._translator.t(
            "cursor.gain_readout",
            angle=f"{symbol}={angle_deg:g}°",
            gain=gain,
        )
