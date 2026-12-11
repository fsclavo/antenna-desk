# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Results tabs: band summary, impedance, SWR, pattern, and diagnostics."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path
from uuid import UUID

import pyqtgraph as pg
from PySide6.QtCore import QEvent, Qt, Signal
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QMenu,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from ...domain.antennas.matching_network import MatchingNetwork
from ...domain.design.matching_design import (
    MatchingNetworkDesign,
)
from ...domain.measurement import Measurement, MeasurementSession
from ...domain.projects.project import DesignVariant
from ...domain.simulation.band_result import BandAnalysisResult, BandResult
from ...domain.simulation.result import (
    FrequencyResult,
    SimulationResult,
)
from ..fonts import apply_plot_fonts
from ..help import apply_help
from ..i18n import Translator
from ..theme import theme_colors
from ..units import DisplayUnits
from .results_bands_tab import BandBar, BandsTab
from .results_currents_tab import CurrentsTab
from .results_diagnostics_tab import CONFIDENCE_TOPICS as CONFIDENCE_TOPICS
from .results_diagnostics_tab import DiagnosticsTab
from .results_impedance_tab import DEFAULT_MARKER_LIMIT as DEFAULT_MARKER_LIMIT
from .results_impedance_tab import ImpedanceTab
from .results_impedance_tab import marker_indices as marker_indices
from .results_measurements_tab import MeasurementsTab
from .results_pattern_tab import PatternTab
from .results_raw_tab import RawTab
from .results_smith_tab import SmithTab


class ResultsView(QWidget):
    measurement_edit_requested = Signal(object)
    measurement_delete_requested = Signal(object)
    measurement_sessions_requested = Signal()
    measurement_compare_requested = Signal(object)
    measurement_tune_requested = Signal(object)
    band_selected = Signal(object)
    matching_network_requested = Signal(object)
    tab_changed = Signal(str)
    pattern_camera_changed = Signal(float, float)

    def __init__(
        self,
        translator: Translator,
        parent: QWidget | None = None,
        *,
        display_units: DisplayUnits | None = None,
    ) -> None:
        super().__init__(parent)
        self._translator = translator
        self._display_units = display_units or DisplayUnits()
        self._colors = theme_colors(self.palette())
        self._result: SimulationResult | None = None
        self._design: DesignVariant | None = None
        self._pattern_frequencies: tuple[FrequencyResult, ...] = ()
        self._pattern_band_results: tuple[BandResult | None, ...] = ()
        self._band_analysis: BandAnalysisResult | None = None
        self._active_band: BandResult | None = None
        self._bands_tab_index = -1

        self._band_bar = BandBar(translator, self)
        self._band_label = self._band_bar._band_label
        self._band_selector = self._band_bar._band_selector
        self._band_selector.currentIndexChanged.connect(self._on_band_selector_changed)

        self._tabs = QTabWidget(self)
        self._impedance_tab = ImpedanceTab(translator, self)
        self._pattern_tab = PatternTab(translator, self)
        self._raw_tab = RawTab(self._translator, self)
        self._bands_tab = BandsTab(translator, self)
        self._bands_table = self._bands_tab._bands_table
        self._bands_tab.band_selected.connect(self._on_band_selected)
        self._bands_tab.band_activated.connect(self._on_band_activated)
        self._bands_tab.setVisible(False)
        self._table = self._impedance_tab._table
        self._impedance_plot = self._impedance_tab._impedance_plot
        self._swr_plot = self._impedance_tab._swr_plot
        self._resonance_label = self._impedance_tab._resonance_label
        self._impedance_charts_splitter = self._impedance_tab._impedance_charts_splitter
        self._impedance_cursor = self._impedance_tab._impedance_cursor
        self._swr_cursor = self._impedance_tab._swr_cursor
        self._impedance_tab.matching_network_requested.connect(self.matching_network_requested.emit)

        self._smith_tab = SmithTab(translator, self._display_units, self)
        self._smith_view = self._smith_tab._smith_view
        self._smith_plane = self._smith_tab._smith_plane
        self._smith_plane_label = self._smith_tab._smith_plane_label
        self._smith_frequency = self._smith_tab._smith_frequency
        self._smith_frequency_label = self._smith_tab._smith_frequency_label
        self._smith_measurement = self._smith_tab._smith_measurement
        self._smith_measurement_label = self._smith_tab._smith_measurement_label
        self._smith_note = self._smith_tab._smith_note
        self._smith_export_png = self._smith_tab._smith_export_png
        self._smith_export_svg = self._smith_tab._smith_export_svg
        self._smith_export_csv = self._smith_tab._smith_export_csv
        self._smith_reset = self._smith_tab._smith_reset
        self._smith_feed_group = self._smith_tab._smith_feed_group
        self._smith_feed_length = self._smith_tab._smith_feed_length
        self._smith_feed_length_spec = self._smith_tab._smith_feed_length_spec
        self._smith_feed_length_field = self._smith_tab._smith_feed_length_field
        self._smith_feed_z0 = self._smith_tab._smith_feed_z0
        self._smith_feed_vf = self._smith_tab._smith_feed_vf
        self._smith_feed_length_label = self._smith_tab._smith_feed_length_label
        self._smith_feed_z0_label = self._smith_tab._smith_feed_z0_label
        self._smith_feed_vf_label = self._smith_tab._smith_feed_vf_label
        self._smith_feed_controls = self._smith_tab._smith_feed_controls
        self._smith_match_group = self._smith_tab._smith_match_group
        self._smith_match_topology = self._smith_tab._smith_match_topology
        self._smith_match_q = self._smith_tab._smith_match_q
        self._smith_match_topology_label = self._smith_tab._smith_match_topology_label
        self._smith_match_q_label = self._smith_tab._smith_match_q_label
        self._smith_match_status = self._smith_tab._smith_match_status
        self._smith_match_edit = self._smith_tab._smith_match_edit
        self._smith_match_controls = self._smith_tab._smith_match_controls

        self._sources_tab = QWidget(self)
        self._sources_table = QTableWidget(0, 8, self._sources_tab)
        self._configure_table(self._sources_table)
        self._sources_note = QLabel(self._sources_tab)
        self._sources_note.setWordWrap(True)
        sources_layout = QVBoxLayout(self._sources_tab)
        sources_layout.setContentsMargins(0, 0, 0, 0)
        sources_layout.addWidget(self._sources_note)
        sources_layout.addWidget(self._sources_table)

        self._pattern_frequency = self._pattern_tab._pattern_frequency
        self._pattern_frequency_label = self._pattern_tab._pattern_frequency_label
        self._azimuth_cut = self._pattern_tab._azimuth_cut
        self._azimuth_cut_label = self._pattern_tab._azimuth_cut_label
        self._elevation_cut = self._pattern_tab._elevation_cut
        self._elevation_cut_label = self._pattern_tab._elevation_cut_label
        self._pattern_metric = self._pattern_tab._pattern_metric
        self._pattern_metric_label = self._pattern_tab._pattern_metric_label
        self._pattern_scale = self._pattern_tab._pattern_scale
        self._pattern_scale_label = self._pattern_tab._pattern_scale_label
        self._pattern_metric_summary = self._pattern_tab._pattern_metric_summary
        self._azimuth_plot = self._pattern_tab._azimuth_plot
        self._elevation_plot = self._pattern_tab._elevation_plot
        self._azimuth_polar = self._pattern_tab._azimuth_polar
        self._elevation_polar = self._pattern_tab._elevation_polar
        self._pattern_3d = self._pattern_tab._pattern_3d
        self._pattern_3d_tab = self._pattern_tab._pattern_3d_tab
        self._pattern_overlay_show = self._pattern_tab._pattern_overlay_show
        self._pattern_overlay_mode = self._pattern_tab._pattern_overlay_mode
        self._cp_gain_overlay = self._pattern_tab._cp_gain_overlay
        self._polarization_tab = self._pattern_tab._polarization_tab
        self._ar_azimuth_plot = self._pattern_tab._ar_azimuth_plot
        self._ar_elevation_plot = self._pattern_tab._ar_elevation_plot
        self._cut_tab = self._pattern_tab._cut_tab
        self._pattern_view_tabs = self._pattern_tab._pattern_view_tabs
        self._azimuth_cursor = self._pattern_tab._azimuth_cursor
        self._elevation_cursor = self._pattern_tab._elevation_cursor

        self._currents_tab = CurrentsTab(translator, self)
        self._currents_frequency = self._currents_tab._currents_frequency
        self._currents_frequency_label = self._currents_tab._currents_frequency_label
        self._currents_plot = self._currents_tab._currents_plot
        self._currents_cursor = self._currents_tab._currents_cursor

        self._measurements_tab = MeasurementsTab(translator, self)
        self._measurement_selector = self._measurements_tab._measurement_selector
        self._measurement_selector_label = self._measurements_tab._measurement_selector_label
        self._measurement_metric = self._measurements_tab._measurement_metric
        self._measurement_metric_label = self._measurements_tab._measurement_metric_label
        self._measurement_edit = self._measurements_tab._measurement_edit
        self._measurement_delete = self._measurements_tab._measurement_delete
        self._measurement_sessions = self._measurements_tab._measurement_sessions
        self._measurement_compare = self._measurements_tab._measurement_compare
        self._measurement_tune = self._measurements_tab._measurement_tune
        self._measurement_table = self._measurements_tab._measurement_table
        self._measurement_plot = self._measurements_tab._measurement_plot
        self._measurement_cursor = self._measurements_tab._measurement_cursor
        self._measurement_details = self._measurements_tab._measurement_details
        self._measurement_comparison = self._measurements_tab._measurement_comparison
        self._measurement_resonance = self._measurements_tab._measurement_resonance
        self._uncertainty_group = self._measurements_tab._uncertainty_group
        self._uncertainty_level = self._measurements_tab._uncertainty_level
        self._uncertainty_factors = self._measurements_tab._uncertainty_factors
        self._uncertainty_warnings = self._measurements_tab._uncertainty_warnings
        self._uncertainty_disclaimer = self._measurements_tab._uncertainty_disclaimer
        self._measurements_tab.measurement_edit_requested.connect(
            self.measurement_edit_requested.emit
        )
        self._measurements_tab.measurement_delete_requested.connect(
            self.measurement_delete_requested.emit
        )
        self._measurements_tab.measurement_sessions_requested.connect(
            self.measurement_sessions_requested.emit
        )
        self._measurements_tab.measurement_compare_requested.connect(
            self.measurement_compare_requested.emit
        )
        self._measurements_tab.measurement_tune_requested.connect(
            self.measurement_tune_requested.emit
        )

        self._diagnostics_tab = DiagnosticsTab(translator, self)
        self._decision_group = self._diagnostics_tab._decision_group
        self._decision_table = self._diagnostics_tab._decision_table
        self._confidence_group = self._diagnostics_tab._confidence_group
        self._confidence_evidence = self._diagnostics_tab._confidence_evidence
        self._confidence_topic_label = self._diagnostics_tab._confidence_topic_label
        self._confidence_topic = self._diagnostics_tab._confidence_topic
        self._confidence_explanation = self._diagnostics_tab._confidence_explanation
        self._confidence_disclaimer = self._diagnostics_tab._confidence_disclaimer
        self._summary = self._diagnostics_tab._summary
        self._gain_summary = self._diagnostics_tab._gain_summary
        self._diagnostics = self._diagnostics_tab._diagnostics
        self._diagnostics_empty = self._diagnostics_tab._diagnostics_empty

        self._tabs.addTab(self._impedance_tab, "")
        self._tabs.addTab(self._smith_tab, "")
        self._tabs.addTab(self._sources_tab, "")
        self._tabs.addTab(self._pattern_tab, "")
        self._tabs.addTab(self._currents_tab, "")
        self._tabs.addTab(self._measurements_tab, "")
        self._tabs.addTab(self._diagnostics_tab, "")
        self._tabs.addTab(self._raw_tab, "")
        self._tabs.setTabVisible(self._tabs.indexOf(self._sources_tab), False)
        self._tabs.currentChanged.connect(self._on_tab_changed)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self._band_bar)
        layout.addWidget(self._tabs)

        self._pattern_tab.band_requested.connect(self._on_pattern_band_requested)
        self._pattern_tab.selection_changed.connect(self._render_diagnostics)
        self._pattern_tab.camera_changed.connect(self.pattern_camera_changed.emit)
        self._apply_theme()
        self.retranslate()
        app = QApplication.instance()
        if isinstance(app, QApplication):
            app.fontChanged.connect(self._on_application_font_changed)

    def _plots(self) -> tuple[pg.PlotWidget, ...]:
        return (
            self._currents_plot,
            self._measurement_plot,
        )

    @staticmethod
    def _make_plot() -> pg.PlotWidget:
        plot = pg.PlotWidget()
        plot.showGrid(x=True, y=True, alpha=0.3)
        return plot

    @property
    def _impedance_markers(self) -> tuple[pg.ScatterPlotItem, ...]:
        return self._impedance_tab._impedance_markers

    @property
    def _swr_markers(self) -> tuple[pg.ScatterPlotItem, ...]:
        return self._impedance_tab._swr_markers

    def _on_application_font_changed(self, font: QFont) -> None:
        del font
        apply_plot_fonts(self._plots())
        self._impedance_tab.apply_fonts()
        self._pattern_tab.apply_fonts()
        self._apply_raw_fonts()
        for table in (
            self._table,
            self._sources_table,
            self._bands_table,
            self._measurement_table,
            self._diagnostics,
        ):
            table.resizeColumnsToContents()

    def _apply_theme(self) -> None:
        self._colors = theme_colors(self.palette())
        self._impedance_tab.apply_theme(self._colors)
        self._measurements_tab.apply_theme()
        self._currents_tab.apply_theme()
        self._pattern_tab.apply_theme(self._colors)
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
        for cursor in (
            self._currents_cursor,
            self._measurement_cursor,
        ):
            cursor.set_colors(
                text=self._colors.text,
                background=self._colors.background,
                line=self._colors.dimension,
            )
        self._smith_view.update()

    def changeEvent(self, event: QEvent) -> None:
        if event.type() == QEvent.Type.PaletteChange:
            self._apply_theme()
            self._render()
        super().changeEvent(event)

    @staticmethod
    def _configure_table(table: QTableWidget) -> None:
        table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        table.setAlternatingRowColors(True)
        table.verticalHeader().setVisible(False)
        table.horizontalHeader().setStretchLastSection(True)

    def _apply_raw_fonts(self) -> None:
        self._raw_tab.apply_scaled_font()

    def save_pattern_image(self, path: Path) -> None:
        self._pattern_tab.save_image(path)

    def save_band_pattern_images(self, paths: Sequence[Path]) -> tuple[Path, ...]:
        """Save one current pattern view per band, then restore the selection."""

        analysis = self._band_analysis
        if analysis is None:
            raise ValueError("no band analysis is active")
        if len(paths) != len(analysis.bands):
            raise ValueError("one path is required per band")
        current_result = self._result
        current_band = self._active_band
        current_pattern_index = self._pattern_frequency.currentIndex()
        saved: list[Path] = []
        try:
            for band_result, path in zip(analysis.bands, paths, strict=True):
                if not any(frequency.far_field for frequency in band_result.result.frequencies):
                    continue
                self.set_result(band_result.result, band=band_result)
                self.save_pattern_image(path)
                saved.append(path)
        finally:
            self.set_result(current_result, band=current_band)
            if 0 <= current_pattern_index < self._pattern_frequency.count():
                self._pattern_frequency.setCurrentIndex(current_pattern_index)
        return tuple(saved)

    def set_design(self, design: DesignVariant | None) -> None:
        self._design = design
        self._pattern_tab.set_design(design)
        self._diagnostics_tab.set_design(design)
        self._render_confidence()

    def pattern_camera(self) -> tuple[float, float]:
        """Return the 3D lobe camera yaw and pitch in degrees."""

        return self._pattern_tab.camera()

    def set_pattern_camera(self, yaw_deg: float, pitch_deg: float) -> None:
        """Apply a linked camera without emitting a feedback signal."""

        self._pattern_tab.set_camera(yaw_deg, pitch_deg)

    def _render_confidence(self) -> None:
        self._diagnostics_tab.render_confidence()

    def _on_tab_changed(self, _index: int) -> None:
        self.tab_changed.emit(self.current_view())

    def current_view(self) -> str:
        """Return a stable name for the visible result tab."""

        current = self._tabs.currentWidget()
        if current is self._impedance_tab:
            return "impedance"
        if current is self._smith_tab:
            return "smith"
        if current is self._measurements_tab:
            return "measurements"
        if current is self._diagnostics_tab:
            return "diagnostics"
        if current is self._pattern_tab:
            return "pattern"
        return "other"

    def show_impedance(self) -> None:
        self._tabs.setCurrentWidget(self._impedance_tab)

    def show_smith(self) -> None:
        self._tabs.setCurrentWidget(self._smith_tab)

    def show_diagnostics(self) -> None:
        self._tabs.setCurrentWidget(self._diagnostics_tab)

    def show_measurements(self) -> None:
        self._tabs.setCurrentWidget(self._measurements_tab)

    def show_bands(self) -> None:
        if self._bands_tab_index >= 0:
            self._tabs.setCurrentWidget(self._bands_tab)

    def set_measurements(
        self,
        measurements: tuple[Measurement, ...],
        session_names: dict[UUID, str] | None = None,
        sessions: tuple[MeasurementSession, ...] = (),
    ) -> None:
        self._measurements_tab.set_measurements(measurements, session_names, sessions)
        self._smith_tab.set_measurements(measurements)

    def set_result(
        self,
        result: SimulationResult | None,
        *,
        band: BandResult | None = None,
    ) -> None:
        self._result = result
        self._active_band = band if band is not None else self._band_for_result(result)
        if band is not None:
            self._sync_band_selector(band)
        self._impedance_tab.set_result(
            result,
            self._active_band.band.name if self._active_band is not None else None,
        )
        entries = self._pattern_entries(result) if result is not None else ()
        self._pattern_tab.set_result(result, entries)
        target_frequency_hz = (
            self._design.parameters.frequency_hz if self._design is not None else None
        )
        self._smith_tab.set_result(result, target_frequency_hz=target_frequency_hz)
        self._measurements_tab.set_result(result)
        self._currents_tab.set_result(result)
        self._render()
        self._smith_tab.refresh_preview_if_active()

    def _pattern_entries(
        self,
        result: SimulationResult,
    ) -> tuple[tuple[BandResult | None, FrequencyResult], ...]:
        if self._band_analysis is not None and self._band_analysis.bands:
            return tuple(
                (band_result, frequency)
                for band_result in self._band_analysis.bands
                for frequency in band_result.result.frequencies
                if frequency.far_field
            )
        return tuple((None, frequency) for frequency in result.frequencies if frequency.far_field)

    def _band_for_result(self, result: SimulationResult | None) -> BandResult | None:
        if result is None or self._band_analysis is None:
            return None
        return next(
            (band for band in self._band_analysis.bands if band.result is result),
            None,
        )

    def set_band_analysis(self, analysis: BandAnalysisResult | None) -> None:
        self._band_analysis = analysis
        self._active_band = None
        self._impedance_tab.set_band_name(None)
        self._band_bar.clear()
        self._band_bar.setVisible(False)
        self._bands_tab.clear()
        if analysis is None or not analysis.bands:
            if self._bands_tab_index >= 0:
                if self._tabs.currentWidget() is self._bands_tab:
                    self._tabs.setCurrentWidget(self._impedance_tab)
                self._tabs.removeTab(self._bands_tab_index)
                self._bands_tab_index = -1
                self._bands_tab.setVisible(False)
            if self._result is not None:
                self._render_impedance()
            return
        if self._bands_tab_index < 0:
            self._bands_tab_index = 0
            self._tabs.insertTab(
                self._bands_tab_index,
                self._bands_tab,
                self._translator.t("tab.bands"),
            )
        self._tabs.setTabText(
            self._bands_tab_index,
            self._translator.t("tab.bands"),
        )
        self._tabs.setTabToolTip(
            self._bands_tab_index,
            self._translator.t("help.tab.bands"),
        )
        self._band_bar.set_bands(analysis.bands)
        self._band_bar.setVisible(True)
        self._bands_tab.set_analysis(analysis)

    def _on_band_selected(self, band_result: object | None = None) -> None:
        if not isinstance(band_result, BandResult):
            band_result = self._bands_tab.current_band()
        if not isinstance(band_result, BandResult):
            return
        self.set_result(band_result.result, band=band_result)
        self.band_selected.emit(band_result)

    def _on_band_activated(self, band_result: object) -> None:
        del band_result
        self._tabs.setCurrentWidget(self._impedance_tab)

    def _on_band_double_clicked(self, item: QTableWidgetItem) -> None:
        self._bands_tab.on_band_double_clicked(item)

    def _on_band_selector_changed(self, index: int) -> None:
        analysis = self._band_analysis
        if analysis is None or not 0 <= index < len(analysis.bands):
            return
        if index >= self._bands_table.rowCount():
            return
        current = self._bands_tab.current_row()
        self._bands_tab.select_row(index)
        if current == index and self._active_band is not analysis.bands[index]:
            self._on_band_selected()

    def retranslate(self) -> None:
        for widget, key, help_key in (
            (self._impedance_tab, "tab.impedance", "help.tab.impedance"),
            (self._smith_tab, "tab.smith", "help.tab.smith"),
            (self._sources_tab, "tab.sources", "help.tab.sources"),
            (self._pattern_tab, "tab.pattern", "help.tab.pattern"),
            (self._currents_tab, "tab.currents", "help.tab.currents"),
            (self._measurements_tab, "tab.measurements", "help.tab.measurements"),
            (self._diagnostics_tab, "tab.diagnostics", "help.tab.diagnostics"),
            (self._raw_tab, "tab.raw", "help.tab.raw"),
        ):
            index = self._tabs.indexOf(widget)
            self._tabs.setTabText(index, self._translator.t(key))
            self._tabs.setTabToolTip(index, self._translator.t(help_key))
        if self._bands_tab_index >= 0:
            self._tabs.setTabText(
                self._bands_tab_index,
                self._translator.t("tab.bands"),
            )
            self._tabs.setTabToolTip(
                self._bands_tab_index,
                self._translator.t("help.tab.bands"),
            )
        self._impedance_tab.retranslate()
        self._diagnostics_tab.retranslate()
        self._smith_tab.retranslate()
        self._band_bar.retranslate()
        self._bands_tab.retranslate()
        self._pattern_tab.retranslate()
        self._raw_tab.retranslate()
        self._apply_accessibility()
        self._sources_table.setHorizontalHeaderLabels(
            [
                self._translator.t("table.frequency"),
                self._translator.t("table.source"),
                self._translator.t("table.wire"),
                self._translator.t("table.amplitude"),
                self._translator.t("table.phase"),
                self._translator.t("table.resistance"),
                self._translator.t("table.reactance"),
                self._translator.t("table.power"),
            ]
        )
        self._sources_note.setText(self._translator.t("sources.note"))
        self._currents_tab.retranslate()
        self._measurements_tab.retranslate()
        for table in (
            self._table,
            self._sources_table,
            self._bands_table,
            self._measurement_table,
            self._diagnostics,
        ):
            table.resizeColumnsToContents()
        self._render()

    def _render(self) -> None:
        self._render_impedance()
        self._render_smith()
        self._pattern_tab.refresh()
        self._render_currents()
        self._render_measurements()
        self._render_diagnostics()
        self._render_raw()

    def _apply_accessibility(self) -> None:
        apply_help(self._sources_table, self._translator, "table.sources")
        text = self._translator.t("help.table.sources")
        self._sources_table.horizontalHeader().setToolTip(text)
        self._sources_table.horizontalHeader().setAccessibleDescription(text)
        self._measurements_tab.apply_accessibility()
        self._currents_tab.retranslate()
        self._diagnostics_tab.apply_accessibility()
        self._smith_tab.apply_accessibility()

    def _matching_point_for_row(self, row: int) -> MatchingNetworkDesign | None:
        return self._impedance_tab.matching_point_for_row(row)

    def _create_impedance_context_menu(self, row: int) -> QMenu:
        return self._impedance_tab.create_context_menu(row)

    def _render_smith(self) -> None:
        self._smith_tab.refresh()

    def set_display_units(self, display_units: DisplayUnits) -> None:
        self._display_units = display_units
        self._smith_tab.set_display_units(display_units)
        self._smith_feed_length_field = self._smith_tab._smith_feed_length_field

    def _on_smith_preview_changed(self, *_args: object) -> None:
        self._smith_tab.on_preview_changed()

    def _on_smith_matching_changed(self, *_args: object) -> None:
        self._smith_tab.on_matching_changed(*_args)

    def _edit_smith_matching_preview(self) -> None:
        self._smith_tab.edit_matching_preview()

    @property
    def _smith_preview_network(self) -> MatchingNetwork | None:
        return self._smith_tab._smith_preview_network

    def _smith_csv_text(self) -> str:
        return self._smith_tab.csv_text()

    def _render_impedance(self) -> None:
        self._impedance_tab.refresh()
        if self._result is not None:
            self._render_sources(self._result.frequencies)

    def _render_sources(self, frequencies: tuple[FrequencyResult, ...]) -> None:
        rows = [
            (frequency, source_index, source)
            for frequency in frequencies
            for source_index, source in enumerate(frequency.source_results, start=1)
        ]
        index = self._tabs.indexOf(self._sources_tab)
        if index >= 0:
            self._tabs.setTabVisible(index, bool(rows))
        self._sources_table.setRowCount(len(rows))
        for row, (frequency, source_index, source) in enumerate(rows):
            values = [
                f"{frequency.frequency_hz / 1e6:.6f}",
                f"S{source_index}",
                source.wire_id,
                f"{source.amplitude:.3f}",
                f"{source.phase_deg:.1f}°",
                f"{source.impedance_ohm.real:.3f}",
                f"{source.impedance_ohm.imag:+.3f}",
                f"{source.power_w:+.6f}",
            ]
            for column, value in enumerate(values):
                item = QTableWidgetItem(value)
                item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self._sources_table.setItem(row, column, item)
        self._sources_table.resizeColumnsToContents()

    def _render_currents(self) -> None:
        self._currents_tab.refresh()

    def _select_bands_row(self, band_result: BandResult) -> None:
        if self._bands_tab.select_band(band_result):
            self._band_bar.set_current_band(band_result)

    def _sync_band_selector(self, band_result: BandResult) -> None:
        self._band_bar.set_current_band(band_result)

    def _selected_pattern_frequency(self) -> FrequencyResult | None:
        return self._pattern_tab.selected_frequency()

    def _on_pattern_band_requested(self, band_result: object) -> None:
        if not isinstance(band_result, BandResult):
            return
        index = self._pattern_tab.current_index()
        self.set_result(band_result.result, band=band_result)
        self._pattern_tab.select_index(index)
        self._select_bands_row(band_result)
        self.band_selected.emit(band_result)

    def _render_measurements(self) -> None:
        self._measurements_tab.refresh()

    def _render_diagnostics(self) -> None:
        self._diagnostics_tab.set_context(
            self._result,
            self._design,
            self._selected_pattern_frequency(),
        )
        self._diagnostics_tab.refresh()

    def _render_raw(self) -> None:
        if self._result is None:
            self._raw_tab.clear()
            return
        self._raw_tab.set_raw(self._result.raw_input, self._result.raw_output)
