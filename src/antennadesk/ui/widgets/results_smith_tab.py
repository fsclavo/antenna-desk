# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Smith-chart tab: planes, measurements, feed-line/matching previews, exports."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import replace
from pathlib import Path

from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QDoubleSpinBox,
    QFileDialog,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from ...domain.antennas.feed_line import FeedLine
from ...domain.antennas.matching_network import (
    LNetwork,
    MatchingNetwork,
    PiNetwork,
    TNetwork,
)
from ...domain.design.matching_design import (
    MATCHING_DESIGN_ORIGIN_MANUAL,
    MatchingNetworkDesign,
)
from ...domain.design.smith_chart import (
    MatchingPreviewTopology,
    SmithPlane,
    SmithPoint,
    available_smith_planes,
    design_preview_network,
    smith_points_for_measurement,
    smith_points_for_result,
    transform_with_feed_line,
    transform_with_matching_network,
)
from ...domain.measurement import Measurement
from ...domain.simulation.result import SimulationResult
from ..dialogs.matching_network_dialog import MatchingNetworkDialog
from ..help import apply_help
from ..i18n import Translator
from ..units import DisplayUnits
from .form_units import LengthField, LengthFieldSpec
from .smith_chart_view import SmithChartView


class SmithTab(QWidget):
    """Own the Smith controls and all Smith-specific rendering and exports."""

    def __init__(
        self,
        translator: Translator,
        display_units: DisplayUnits,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self._translator = translator
        self._display_units = display_units
        self._result: SimulationResult | None = None
        self._measurements: tuple[Measurement, ...] = ()

        self._smith_plane = QComboBox(self)
        self._smith_plane_label = QLabel(self)
        self._smith_frequency = QComboBox(self)
        self._smith_frequency_label = QLabel(self)
        self._smith_measurement = QComboBox(self)
        self._smith_measurement.addItem(translator.t("smith.measurement.none"), None)
        self._smith_measurement_label = QLabel(self)
        self._smith_view = SmithChartView(translator, self)
        self._smith_note = QLabel(self)
        self._smith_note.setWordWrap(True)
        self._smith_export_png = QPushButton(self)
        self._smith_export_svg = QPushButton(self)
        self._smith_export_csv = QPushButton(self)
        self._smith_reset = QPushButton(self)
        self._smith_reset.clicked.connect(self._smith_view.reset_view)
        self._smith_export_png.clicked.connect(lambda: self._export_smith_image(".png"))
        self._smith_export_svg.clicked.connect(lambda: self._export_smith_image(".svg"))
        self._smith_export_csv.clicked.connect(self._export_smith_csv)
        self._smith_plane.currentIndexChanged.connect(self._on_smith_plane_changed)
        self._smith_measurement.currentIndexChanged.connect(self._render_smith)
        self._smith_frequency.currentIndexChanged.connect(self._on_smith_frequency_changed)
        self._smith_preview_network: MatchingNetwork | None = None

        self._smith_feed_group = QGroupBox(self)
        self._smith_feed_group.setCheckable(True)
        self._smith_feed_group.setChecked(False)
        self._smith_feed_length = QDoubleSpinBox(self._smith_feed_group)
        self._smith_feed_length_spec = LengthFieldSpec(
            minimum_m=0.0,
            maximum_m=10_000.0,
            step_m=0.1,
        )
        self._smith_feed_length_field = LengthField(
            self._smith_feed_length,
            self._smith_feed_length_spec,
            translator,
            self._display_units,
        )
        self._smith_feed_length_field.configure(30.0)
        self._smith_feed_z0 = QDoubleSpinBox(self._smith_feed_group)
        self._smith_feed_z0.setRange(1.0, 1_000.0)
        self._smith_feed_z0.setDecimals(1)
        self._smith_feed_z0.setValue(50.0)
        self._smith_feed_z0.setSuffix(" Ω")
        self._smith_feed_vf = QDoubleSpinBox(self._smith_feed_group)
        self._smith_feed_vf.setRange(0.10, 1.0)
        self._smith_feed_vf.setDecimals(3)
        self._smith_feed_vf.setSingleStep(0.01)
        self._smith_feed_vf.setValue(0.66)
        self._smith_feed_length_label = QLabel(self._smith_feed_group)
        self._smith_feed_z0_label = QLabel(self._smith_feed_group)
        self._smith_feed_vf_label = QLabel(self._smith_feed_group)
        self._smith_feed_group.toggled.connect(self._on_smith_feed_toggled)
        self._smith_feed_length.valueChanged.connect(self._on_smith_preview_changed)
        self._smith_feed_z0.valueChanged.connect(self._on_smith_preview_changed)
        self._smith_feed_vf.valueChanged.connect(self._on_smith_preview_changed)
        feed_layout = QHBoxLayout(self._smith_feed_group)
        feed_layout.addWidget(self._smith_feed_length_label)
        feed_layout.addWidget(self._smith_feed_length)
        feed_layout.addWidget(self._smith_feed_z0_label)
        feed_layout.addWidget(self._smith_feed_z0)
        feed_layout.addWidget(self._smith_feed_vf_label)
        feed_layout.addWidget(self._smith_feed_vf)
        feed_layout.addStretch(1)
        self._smith_feed_controls = (
            self._smith_feed_length_label,
            self._smith_feed_length,
            self._smith_feed_z0_label,
            self._smith_feed_z0,
            self._smith_feed_vf_label,
            self._smith_feed_vf,
        )

        self._smith_match_group = QGroupBox(self)
        self._smith_match_group.setCheckable(True)
        self._smith_match_group.setChecked(False)
        self._smith_match_topology = QComboBox(self._smith_match_group)
        for key, value in (
            ("smith.match.l", MatchingPreviewTopology.L.value),
            ("smith.match.pi", MatchingPreviewTopology.PI.value),
            ("smith.match.t", MatchingPreviewTopology.T.value),
        ):
            self._smith_match_topology.addItem(translator.t(key), value)
        self._smith_match_q = QDoubleSpinBox(self._smith_match_group)
        self._smith_match_q.setRange(0.0, 100.0)
        self._smith_match_q.setDecimals(2)
        self._smith_match_q.setSingleStep(0.5)
        self._smith_match_q.setValue(0.0)
        self._smith_match_q.setSuffix(" Q")
        self._smith_match_topology_label = QLabel(self._smith_match_group)
        self._smith_match_q_label = QLabel(self._smith_match_group)
        self._smith_match_status = QLabel(self._smith_match_group)
        self._smith_match_status.setWordWrap(True)
        self._smith_match_edit = QPushButton(
            translator.t("smith.match.edit"),
            self._smith_match_group,
        )
        self._smith_match_edit.setEnabled(False)
        self._smith_match_edit.clicked.connect(self._edit_smith_matching_preview)
        self._smith_match_group.toggled.connect(self._on_smith_matching_toggled)
        self._smith_match_topology.currentIndexChanged.connect(self._on_smith_matching_changed)
        self._smith_match_q.valueChanged.connect(self._on_smith_matching_changed)
        match_layout = QHBoxLayout(self._smith_match_group)
        match_layout.addWidget(self._smith_match_topology_label)
        match_layout.addWidget(self._smith_match_topology)
        match_layout.addWidget(self._smith_match_q_label)
        match_layout.addWidget(self._smith_match_q)
        match_layout.addWidget(self._smith_match_edit)
        match_layout.addWidget(self._smith_match_status, 1)
        self._smith_match_controls = (
            self._smith_match_topology_label,
            self._smith_match_topology,
            self._smith_match_q_label,
            self._smith_match_q,
            self._smith_match_edit,
            self._smith_match_status,
        )

        smith_controls = QHBoxLayout()
        smith_controls.addWidget(self._smith_plane_label)
        smith_controls.addWidget(self._smith_plane)
        smith_controls.addSpacing(12)
        smith_controls.addWidget(self._smith_frequency_label)
        smith_controls.addWidget(self._smith_frequency)
        smith_controls.addSpacing(12)
        smith_controls.addWidget(self._smith_measurement_label)
        smith_controls.addWidget(self._smith_measurement)
        smith_controls.addStretch(1)
        smith_exports = QHBoxLayout()
        smith_exports.addWidget(self._smith_note, 1)
        smith_exports.addWidget(self._smith_reset)
        smith_exports.addWidget(self._smith_export_png)
        smith_exports.addWidget(self._smith_export_svg)
        smith_exports.addWidget(self._smith_export_csv)
        smith_layout = QVBoxLayout(self)
        smith_layout.setContentsMargins(0, 0, 0, 0)
        smith_layout.addLayout(smith_controls)
        smith_previews = QHBoxLayout()
        smith_previews.addWidget(self._smith_feed_group, 1)
        smith_previews.addWidget(self._smith_match_group, 1)
        smith_layout.addLayout(smith_previews)
        smith_layout.addWidget(self._smith_view, 1)
        smith_layout.addLayout(smith_exports)
        self._set_smith_controls_enabled(False)
        self._update_smith_matching_q_enabled()
        self._set_smith_preview_controls_visible()
        self.retranslate()

    def _render_smith(self) -> None:
        result = self._result
        previous_plane = self._smith_plane.currentData()
        self._smith_plane.blockSignals(True)
        self._smith_plane.clear()
        if result is None or not result.frequencies:
            self._smith_plane.blockSignals(False)
            self._smith_view.clear()
            self._smith_note.clear()
            self._set_smith_controls_enabled(False)
            return
        planes = available_smith_planes(result)
        labels = {
            SmithPlane.SIMULATED: "smith.plane.simulated",
            SmithPlane.ANTENNA: "smith.plane.antenna",
            SmithPlane.FEED_LINE: "smith.plane.feed_line",
        }
        for plane in planes:
            self._smith_plane.addItem(self._translator.t(labels[plane]), plane.value)
        available = {plane.value for plane in planes}
        selected = previous_plane if previous_plane in available else planes[0].value
        index = self._smith_plane.findData(selected)
        self._smith_plane.setCurrentIndex(max(index, 0))
        self._smith_plane.blockSignals(False)
        plane = SmithPlane(self._smith_plane.currentData() or SmithPlane.SIMULATED.value)
        points = smith_points_for_result(result, plane)
        measurement = self._smith_selected_measurement()
        measured = (
            smith_points_for_measurement(measurement, result.spec.reference_impedance_ohm)
            if measurement is not None
            else ()
        )
        measured_note = ""
        if measurement is not None and (
            measurement.reference_impedance_ohm != result.spec.reference_impedance_ohm
        ):
            measured_note = self._translator.t(
                "smith.measured_note",
                z0=f"{result.spec.reference_impedance_ohm:g}",
                measured_z0=f"{measurement.reference_impedance_ohm:g}",
            )
        preview_points: tuple[SmithPoint, ...] = ()
        preview_label = ""
        if self._smith_feed_group.isChecked():
            source_points = points
            if plane is not SmithPlane.ANTENNA and SmithPlane.ANTENNA.value in available:
                source_points = smith_points_for_result(result, SmithPlane.ANTENNA)
            preview_line = FeedLine(
                characteristic_impedance_ohm=self._smith_feed_z0.value(),
                length_m=self._smith_feed_length_field.value_m(),
                velocity_factor=self._smith_feed_vf.value(),
            )
            preview_points = transform_with_feed_line(source_points, preview_line)
            preview_label = self._translator.t("smith.preview.feed_line")
        elif self._smith_match_group.isChecked() and self._smith_preview_network is not None:
            preview_points = transform_with_matching_network(
                points,
                self._smith_preview_network,
            )
            preview_label = self._translator.t("smith.preview.matching")
        self._smith_view.set_data(
            points,
            measured=measured,
            preview=preview_points,
            reference_impedance_ohm=result.spec.reference_impedance_ohm,
            plane_label=self._smith_plane.currentText(),
            preview_label=preview_label,
            measured_note=measured_note,
        )
        selected_frequency = self._smith_frequency.currentData()
        self._smith_view.set_selected_frequency(
            float(selected_frequency) if isinstance(selected_frequency, (int, float)) else None
        )
        note = self._translator.t(f"smith.note.{plane.value}")
        if self._smith_feed_group.isChecked():
            note = f"{note} {self._translator.t('smith.feed_note')}"
        self._smith_note.setText(note)
        self._set_smith_controls_enabled(True)
        has_points = bool(points)
        self._smith_export_png.setEnabled(has_points)
        self._smith_export_svg.setEnabled(has_points)
        self._smith_export_csv.setEnabled(has_points)
        self._smith_reset.setEnabled(has_points)

    def _set_smith_controls_enabled(self, enabled: bool) -> None:
        for widget in (
            self._smith_plane,
            self._smith_frequency,
            self._smith_measurement,
            self._smith_feed_group,
            self._smith_match_group,
            self._smith_export_png,
            self._smith_export_svg,
            self._smith_export_csv,
            self._smith_reset,
        ):
            widget.setEnabled(enabled)
        self._smith_match_edit.setEnabled(enabled and self._smith_match_group.isChecked())

    def _smith_selected_measurement(self) -> Measurement | None:
        measurement = self._smith_measurement.currentData()
        return measurement if isinstance(measurement, Measurement) else None

    def _on_smith_plane_changed(self, _index: int) -> None:
        self._on_smith_preview_changed()

    def _on_smith_frequency_changed(self, _index: int) -> None:
        self._on_smith_preview_changed()

    def _on_smith_feed_toggled(self, checked: bool) -> None:
        if checked and self._smith_match_group.isChecked():
            self._smith_match_group.setChecked(False)
        self._set_smith_preview_controls_visible()
        self._on_smith_preview_changed()

    def _on_smith_matching_toggled(self, checked: bool) -> None:
        if checked and self._smith_feed_group.isChecked():
            self._smith_feed_group.setChecked(False)
        self._update_smith_matching_q_enabled()
        self._set_smith_preview_controls_visible()
        self._on_smith_preview_changed()

    def _set_smith_preview_controls_visible(self) -> None:
        for widget in self._smith_feed_controls:
            widget.setVisible(self._smith_feed_group.isChecked())
        for control in self._smith_match_controls:
            control.setVisible(self._smith_match_group.isChecked())

    def _on_smith_matching_changed(self, *_args: object) -> None:
        self._update_smith_matching_q_enabled()
        self._on_smith_preview_changed()

    def _on_smith_preview_changed(self, *_args: object) -> None:
        self._design_smith_matching_preview()
        self._render_smith()

    def _update_smith_matching_q_enabled(self) -> None:
        topology = self._smith_match_topology.currentData()
        checked = self._smith_match_group.isChecked()
        self._smith_match_q.setEnabled(checked and topology != MatchingPreviewTopology.L.value)
        self._smith_match_edit.setEnabled(self._result is not None and checked)

    def _design_smith_matching_preview(self) -> None:
        self._smith_preview_network = None
        self._smith_match_status.clear()
        if not self._smith_match_group.isChecked():
            return
        result = self._result
        points = self._smith_base_points()
        selected = self._selected_smith_point(points)
        if result is None or selected is None:
            self._smith_match_status.setText(self._translator.t("smith.match.no_data"))
            return
        topology = MatchingPreviewTopology(
            self._smith_match_topology.currentData() or MatchingPreviewTopology.L.value
        )
        loaded_q = self._smith_match_q.value()
        network = design_preview_network(
            selected.impedance_ohm,
            selected.frequency_hz,
            topology,
            source_impedance_ohm=result.spec.reference_impedance_ohm,
            loaded_q=loaded_q if loaded_q > 0.0 else None,
        )
        if (
            network is not None
            and loaded_q > 0.0
            and isinstance(network, (LNetwork, PiNetwork, TNetwork))
        ):
            network = replace(network, q_factor=loaded_q)
        self._smith_preview_network = network
        if network is None:
            self._smith_match_status.setText(self._translator.t("smith.match.no_solution"))
            return
        summary = self._matching_summary(network)
        if loaded_q > 0.0:
            summary = (
                f"{summary} · {self._translator.t('smith.match.q_summary', q=f'{loaded_q:g}')}"
            )
        self._smith_match_status.setText(summary)

    def _edit_smith_matching_preview(self) -> None:
        result = self._result
        selected = self._selected_smith_point(self._smith_base_points())
        if result is None or selected is None:
            return
        design = MatchingNetworkDesign(
            frequency_hz=selected.frequency_hz,
            load_resistance_ohm=selected.impedance_ohm.real,
            load_reactance_ohm=selected.impedance_ohm.imag,
            source_impedance_ohm=result.spec.reference_impedance_ohm,
            origin=MATCHING_DESIGN_ORIGIN_MANUAL,
        )
        dialog = MatchingNetworkDialog(
            self._translator,
            self._smith_preview_network,
            self,
            frequency_hz=selected.frequency_hz,
            design=design,
            current_point=design,
            preview_mode=True,
        )
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        network = dialog.result_network()
        if network is None:
            return
        self._smith_preview_network = network
        self._sync_smith_match_controls(network)
        self._smith_match_status.setText(self._matching_summary(network))
        self._render_smith()

    def _sync_smith_match_controls(self, network: MatchingNetwork) -> None:
        if isinstance(network, PiNetwork):
            topology = MatchingPreviewTopology.PI.value
        elif isinstance(network, TNetwork):
            topology = MatchingPreviewTopology.T.value
        else:
            topology = MatchingPreviewTopology.L.value
        index = self._smith_match_topology.findData(topology)
        if index >= 0:
            previous = self._smith_match_topology.blockSignals(True)
            self._smith_match_topology.setCurrentIndex(index)
            self._smith_match_topology.blockSignals(previous)
        q_factor = getattr(network, "q_factor", None) or 0.0
        previous = self._smith_match_q.blockSignals(True)
        self._smith_match_q.setValue(q_factor)
        self._smith_match_q.blockSignals(previous)
        self._update_smith_matching_q_enabled()

    def _smith_base_points(self) -> tuple[SmithPoint, ...]:
        result = self._result
        if result is None or not result.frequencies:
            return ()
        plane = SmithPlane(self._smith_plane.currentData() or SmithPlane.SIMULATED.value)
        return smith_points_for_result(result, plane)

    def _selected_smith_point(
        self,
        points: Sequence[SmithPoint],
    ) -> SmithPoint | None:
        if not points:
            return None
        frequency = self._smith_frequency.currentData()
        if isinstance(frequency, (int, float)):
            return min(
                points,
                key=lambda point: abs(point.frequency_hz - float(frequency)),
            )
        return points[0]

    def _matching_summary(self, network: MatchingNetwork) -> str:
        if isinstance(network, LNetwork):
            side = self._translator.t(
                "smith.match.input" if network.shunt_at_input else "smith.match.output"
            )
            return self._translator.t(
                "smith.match.summary_l",
                series=self._component_label(
                    network.series_inductance_h,
                    network.series_capacitance_f,
                ),
                shunt=self._component_label(
                    network.shunt_inductance_h,
                    network.shunt_capacitance_f,
                ),
                side=side,
            )
        if isinstance(network, PiNetwork):
            return self._translator.t(
                "smith.match.summary_pi",
                input=self._component_label(
                    network.input_shunt_inductance_h,
                    network.input_shunt_capacitance_f,
                ),
                series=self._component_label(
                    network.series_inductance_h,
                    network.series_capacitance_f,
                ),
                output=self._component_label(
                    network.output_shunt_inductance_h,
                    network.output_shunt_capacitance_f,
                ),
            )
        if isinstance(network, TNetwork):
            return self._translator.t(
                "smith.match.summary_t",
                input=self._component_label(
                    network.input_series_inductance_h,
                    network.input_series_capacitance_f,
                ),
                shunt=self._component_label(
                    network.shunt_inductance_h,
                    network.shunt_capacitance_f,
                ),
                output=self._component_label(
                    network.output_series_inductance_h,
                    network.output_series_capacitance_f,
                ),
            )
        return ""

    def _component_label(self, inductance_h: float, capacitance_f: float) -> str:
        if inductance_h > 0.0:
            return f"{inductance_h * 1e6:.3g} {self._translator.t('smith.unit_uh')}"
        if capacitance_f > 0.0:
            return f"{capacitance_f * 1e12:.3g} {self._translator.t('smith.unit_pf')}"
        return self._translator.t("smith.match.none_component")

    def set_display_units(self, display_units: DisplayUnits) -> None:
        value_m = self._smith_feed_length_field.value_m()
        self._display_units = display_units
        self._smith_feed_length_field = LengthField(
            self._smith_feed_length,
            self._smith_feed_length_spec,
            self._translator,
            display_units,
        )
        self._smith_feed_length_field.configure(value_m)
        if self._result is not None:
            self._on_smith_preview_changed()

    def _export_smith_image(self, suffix: str) -> None:
        if not self._smith_view.simulated_points():
            return
        path_text, _ = QFileDialog.getSaveFileName(
            self,
            self._translator.t("smith.export_title"),
            str(Path.home() / f"smith{suffix}"),
            self._translator.t(
                "smith.export_filter_svg" if suffix == ".svg" else "smith.export_filter_png"
            ),
        )
        if not path_text:
            return
        try:
            self._smith_view.save_image(Path(path_text))
        except Exception as exc:
            QMessageBox.critical(
                self,
                self._translator.t("smith.export_title"),
                str(exc),
            )

    def _export_smith_csv(self) -> None:
        if not self._smith_view.simulated_points():
            return
        path_text, _ = QFileDialog.getSaveFileName(
            self,
            self._translator.t("smith.export_title"),
            str(Path.home() / "smith.csv"),
            self._translator.t("smith.export_filter_csv"),
        )
        if not path_text:
            return
        try:
            Path(path_text).write_text(self._smith_csv_text(), encoding="utf-8")
        except Exception as exc:
            QMessageBox.critical(
                self,
                self._translator.t("smith.export_title"),
                str(exc),
            )

    def _smith_csv_text(self) -> str:
        lines = [
            "series,frequency_hz,resistance_ohm,reactance_ohm,"
            "gamma_real,gamma_imag,swr,reference_impedance_ohm"
        ]
        for series, points in (
            ("simulated", self._smith_view.simulated_points()),
            ("measured", self._smith_view.measured_points()),
            ("preview", self._smith_view.preview_points()),
        ):
            for point in points:
                lines.append(
                    f"{series},{point.frequency_hz:.6f},"
                    f"{point.impedance_ohm.real:.6f},{point.impedance_ohm.imag:.6f},"
                    f"{point.gamma.real:.9f},{point.gamma.imag:.9f},"
                    f"{point.swr:.6f},{point.reference_impedance_ohm:.3f}"
                )
        return "\n".join(lines) + "\n"

    def retranslate(self) -> None:
        """Refresh Smith labels, help, and preview text."""

        self._smith_plane_label.setText(self._translator.t("smith.plane"))
        self._smith_frequency_label.setText(self._translator.t("smith.frequency"))
        self._smith_measurement_label.setText(self._translator.t("smith.measurement"))
        self._smith_export_png.setText(self._translator.t("smith.export_png"))
        self._smith_export_svg.setText(self._translator.t("smith.export_svg"))
        self._smith_reset.setText(self._translator.t("smith.reset_view"))
        self._smith_export_csv.setText(self._translator.t("smith.export_csv"))
        plane_labels = {
            SmithPlane.SIMULATED.value: "smith.plane.simulated",
            SmithPlane.ANTENNA.value: "smith.plane.antenna",
            SmithPlane.FEED_LINE.value: "smith.plane.feed_line",
        }
        for index in range(self._smith_plane.count()):
            data = self._smith_plane.itemData(index)
            if isinstance(data, str) and data in plane_labels:
                self._smith_plane.setItemText(
                    index,
                    self._translator.t(plane_labels[data]),
                )
        if self._smith_measurement.count() > 0:
            self._smith_measurement.setItemText(
                0,
                self._translator.t("smith.measurement.none"),
            )
        self._smith_feed_group.setTitle(self._translator.t("smith.feed_group"))
        self._smith_feed_length_label.setText(self._translator.t("smith.feed_length"))
        self._smith_feed_z0_label.setText(self._translator.t("smith.feed_z0"))
        self._smith_feed_vf_label.setText(self._translator.t("smith.feed_vf"))
        self._smith_match_group.setTitle(self._translator.t("smith.match_group"))
        self._smith_match_topology_label.setText(self._translator.t("smith.match_topology"))
        self._smith_match_q_label.setText(self._translator.t("smith.match_q"))
        for topology, key in (
            (MatchingPreviewTopology.L.value, "smith.match.l"),
            (MatchingPreviewTopology.PI.value, "smith.match.pi"),
            (MatchingPreviewTopology.T.value, "smith.match.t"),
        ):
            index = self._smith_match_topology.findData(topology)
            if index >= 0:
                self._smith_match_topology.setItemText(
                    index,
                    self._translator.t(key),
                )
        self._smith_view.retranslate()
        self._on_smith_preview_changed()
        self._apply_accessibility()

    def _apply_accessibility(self) -> None:
        apply_help(self._smith_view, self._translator, "chart.smith")
        for button, key in (
            (self._smith_export_png, "smith.export_png"),
            (self._smith_export_svg, "smith.export_svg"),
            (self._smith_export_csv, "smith.export_csv"),
            (self._smith_reset, "smith.reset_view"),
        ):
            apply_help(button, self._translator, key)
        for widget, key in (
            (self._smith_feed_group, "smith.feed_group"),
            (self._smith_feed_length, "smith.feed_length"),
            (self._smith_feed_z0, "smith.feed_z0"),
            (self._smith_feed_vf, "smith.feed_vf"),
            (self._smith_match_group, "smith.match_group"),
            (self._smith_match_topology, "smith.match_topology"),
            (self._smith_match_q, "smith.match_q"),
            (self._smith_match_edit, "smith.match.edit"),
        ):
            apply_help(widget, self._translator, key)
        for label, control, key in (
            (self._smith_plane_label, self._smith_plane, "smith.plane"),
            (self._smith_frequency_label, self._smith_frequency, "smith.frequency"),
            (self._smith_measurement_label, self._smith_measurement, "smith.measurement"),
            (self._smith_feed_length_label, self._smith_feed_length, "smith.feed_length"),
            (self._smith_feed_z0_label, self._smith_feed_z0, "smith.feed_z0"),
            (self._smith_feed_vf_label, self._smith_feed_vf, "smith.feed_vf"),
            (
                self._smith_match_topology_label,
                self._smith_match_topology,
                "smith.match_topology",
            ),
            (self._smith_match_q_label, self._smith_match_q, "smith.match_q"),
        ):
            apply_help(label, self._translator, key)
            apply_help(control, self._translator, key)

    def set_result(
        self,
        result: SimulationResult | None,
        *,
        target_frequency_hz: float | None,
    ) -> None:
        """Update the result, frequency list, and default frequency."""

        if result is not self._result:
            self._smith_view.reset_view()
        self._result = result
        self._smith_frequency.blockSignals(True)
        self._smith_frequency.clear()
        if result is not None:
            for frequency in result.frequencies:
                self._smith_frequency.addItem(
                    f"{frequency.frequency_hz / 1e6:g} MHz",
                    frequency.frequency_hz,
                )
        self._smith_frequency.blockSignals(False)
        if self._smith_frequency.count() > 0:
            target = (
                target_frequency_hz
                if target_frequency_hz is not None
                else float(self._smith_frequency.itemData(0))
            )
            self._smith_frequency.setCurrentIndex(
                min(
                    range(self._smith_frequency.count()),
                    key=lambda index: abs(float(self._smith_frequency.itemData(index)) - target),
                )
            )

    def set_measurements(self, measurements: tuple[Measurement, ...]) -> None:
        """Refresh the measurement selector and measured overlay."""

        self._measurements = measurements
        self._smith_measurement.blockSignals(True)
        self._smith_measurement.clear()
        self._smith_measurement.addItem(
            self._translator.t("smith.measurement.none"),
            None,
        )
        for measurement in measurements:
            self._smith_measurement.addItem(measurement.name, measurement)
        self._smith_measurement.blockSignals(False)
        self._render_smith()

    def refresh(self) -> None:
        """Render the current result, measurement, and preview state."""

        self._render_smith()

    def apply_accessibility(self) -> None:
        """Apply the Smith help and accessible descriptions."""

        self._apply_accessibility()

    def refresh_preview_if_active(self) -> None:
        """Recompute the matching preview after an external result change."""

        if self._smith_match_group.isChecked():
            self._on_smith_preview_changed()

    def on_preview_changed(self) -> None:
        self._on_smith_preview_changed()

    def on_matching_changed(self, *_args: object) -> None:
        self._on_smith_matching_changed(*_args)

    def edit_matching_preview(self) -> None:
        self._edit_smith_matching_preview()

    def csv_text(self) -> str:
        return self._smith_csv_text()
