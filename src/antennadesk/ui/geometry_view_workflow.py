# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Geometry panel, view/camera linking, hidden-dimension, height, and zoom workflows."""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..domain.antennas.dipole import DipoleOrientation, DipoleParameters
from ..domain.antennas.t2fd import T2FDParameters
from ..domain.antennas.trap_dipole import TrapDipoleParameters
from ..domain.projects.project import DesignVariant
from .main_window_ui import _GEOMETRY_COLLAPSED_HEIGHT
from .preferences import clamp_geometry_panel_height
from .widgets.geometry_view import GeometryViewMode

if TYPE_CHECKING:
    from .main_window import MainWindow

_GEOMETRY_RESULTS_MIN_HEIGHT = 180
_WIDGET_MAX_HEIGHT = 16777215


def _on_show_geometry_panel_triggered(
    window: MainWindow,
    checked: bool,
) -> None:
    window._set_geometry_panel_visible(checked)


def _collapse_geometry_panel(window: MainWindow) -> None:
    window._set_geometry_panel_visible(False)


def _expand_geometry_panel(window: MainWindow) -> None:
    window._set_geometry_panel_visible(True)


def _sync_geometry_panel_affordances(
    window: MainWindow,
    visible: bool,
) -> None:
    window._show_geometry_panel_action.blockSignals(True)
    window._show_geometry_panel_action.setChecked(visible)
    window._show_geometry_panel_action.blockSignals(False)
    window._geometry_collapsed_bar.setVisible(not visible)
    window._geometry_collapsed_bar.setEnabled(not visible)
    window._geometry_collapse_button.setVisible(visible)
    window._geometry_collapse_button.setEnabled(visible)


def _set_right_splitter_sizes(
    window: MainWindow,
    geometry_height: int,
    results_height: int,
) -> None:
    previous = window._updating_geometry_panel
    window._updating_geometry_panel = True
    try:
        window._right_splitter.setSizes([max(1, geometry_height), max(1, results_height)])
    finally:
        window._updating_geometry_panel = previous


def _bounded_geometry_panel_height(
    window: MainWindow,
    total_height: int,
) -> int:
    available = max(1, total_height - _GEOMETRY_RESULTS_MIN_HEIGHT)
    return min(clamp_geometry_panel_height(window._geometry_panel_height), available)


def _capture_geometry_panel_height(window: MainWindow) -> None:
    if window._updating_geometry_panel:
        return
    sizes = window._right_splitter.sizes()
    if len(sizes) < 2:
        return
    current = sizes[0]
    if current >= 200:
        window._geometry_panel_height = clamp_geometry_panel_height(current)


def _restore_geometry_panel_height(window: MainWindow) -> None:
    if not window._geometry_panel_visible:
        return
    sizes = window._right_splitter.sizes()
    total = sum(sizes)
    if total <= 0:
        total = window._right_splitter.height()
    if total <= 0:
        total = window._geometry_panel_height + _GEOMETRY_RESULTS_MIN_HEIGHT + 100
    target = window._bounded_geometry_panel_height(total)
    window._set_right_splitter_sizes(target, max(1, total - target))


def _on_right_splitter_moved(
    window: MainWindow,
    pos: int,
    index: int,
) -> None:
    del pos, index
    if window._updating_geometry_panel or not window._geometry_panel_visible:
        return
    window._capture_geometry_panel_height()


def _apply_geometry_panel_visibility(
    window: MainWindow,
    visible: bool,
    *,
    persist: bool,
    restore_height: bool = True,
    capture_height: bool = True,
) -> None:
    if not visible and capture_height:
        window._capture_geometry_panel_height()
    window._geometry_panel_visible = visible
    if visible:
        window._geometry_region.setMaximumHeight(_WIDGET_MAX_HEIGHT)
        window._geometry_body.show()
        window._geometry_collapsed_bar.hide()
        window._geometry_collapse_button.show()
        if restore_height:
            window._restore_geometry_panel_height()
    else:
        window._geometry_body.hide()
        window._geometry_collapsed_bar.show()
        window._geometry_collapse_button.hide()
        window._geometry_region.setMaximumHeight(_GEOMETRY_COLLAPSED_HEIGHT)
        total = sum(window._right_splitter.sizes())
        if total <= 0:
            total = max(
                window._right_splitter.height(),
                window._geometry_panel_height + _GEOMETRY_RESULTS_MIN_HEIGHT,
            )
        window._set_right_splitter_sizes(
            _GEOMETRY_COLLAPSED_HEIGHT,
            max(1, total - _GEOMETRY_COLLAPSED_HEIGHT),
        )
    window._sync_geometry_panel_affordances(visible)
    if persist:
        window._save_preferences()


def _set_geometry_panel_visible(
    window: MainWindow,
    visible: bool,
) -> None:
    if visible == window._geometry_panel_visible:
        window._sync_geometry_panel_affordances(visible)
        return
    window._apply_geometry_panel_visibility(visible, persist=True)


def _on_view_mode_changed(window: MainWindow) -> None:
    value = window._view_combo.currentData()
    if not isinstance(value, str):
        return
    mode = GeometryViewMode(value)
    window._geometry.set_view_mode(mode)
    if mode is not GeometryViewMode.THREE_D and window._link_3d_views.isChecked():
        window._link_3d_views.setChecked(False)
        window._last_status_key = "status.camera_link_construction"
        window._update_status_text()
    window._update_height_control()


def _on_camera_link_toggled(
    window: MainWindow,
    checked: bool,
) -> None:
    if checked:
        if window._geometry.mode is not GeometryViewMode.THREE_D:
            index = window._view_combo.findData(GeometryViewMode.THREE_D.value)
            if index >= 0:
                window._view_combo.setCurrentIndex(index)
        yaw_deg, pitch_deg = window._geometry.camera_angles()
        window._results.set_pattern_camera(yaw_deg, pitch_deg)
        window._last_status_key = "status.camera_linked"
    else:
        window._last_status_key = "status.camera_unlinked"
    window._update_status_text()


def _on_geometry_camera_changed(
    window: MainWindow,
    yaw_deg: float,
    pitch_deg: float,
) -> None:
    if not window._link_3d_views.isChecked():
        return
    if window._geometry.mode is not GeometryViewMode.THREE_D:
        window._geometry.set_view_mode(GeometryViewMode.THREE_D)
        index = window._view_combo.findData(GeometryViewMode.THREE_D.value)
        if index >= 0 and window._view_combo.currentIndex() != index:
            window._view_combo.blockSignals(True)
            window._view_combo.setCurrentIndex(index)
            window._view_combo.blockSignals(False)
        window._update_height_control()
    window._results.set_pattern_camera(yaw_deg, pitch_deg)


def _on_pattern_camera_changed(
    window: MainWindow,
    yaw_deg: float,
    pitch_deg: float,
) -> None:
    if window._link_3d_views.isChecked():
        window._geometry.set_camera(yaw_deg, pitch_deg)


def _on_hidden_dimensions_changed(
    window: MainWindow,
    values: object,
) -> None:
    if isinstance(values, (tuple, list)):
        window._hidden_dimension_texts = tuple(str(value) for value in values)
    else:
        window._hidden_dimension_texts = ()
    window._update_hidden_label()


def _update_hidden_label(window: MainWindow) -> None:
    if not window._hidden_dimension_texts:
        window._geometry_hidden_label.clear()
        window._geometry_hidden_label.hide()
        return
    window._geometry_hidden_label.setText(
        window._translator.t(
            "geometry.hidden_values",
            values=", ".join(window._hidden_dimension_texts),
        )
    )
    window._geometry_hidden_label.show()


def _auto_select_view(
    window: MainWindow,
    design: DesignVariant,
) -> None:
    del design
    mode = (
        GeometryViewMode.THREE_D
        if window._link_3d_views.isChecked()
        else GeometryViewMode.CONSTRUCTION
    )
    window._geometry.set_view_mode(mode)
    index = window._view_combo.findData(mode.value)
    if index >= 0 and window._view_combo.currentIndex() != index:
        window._view_combo.blockSignals(True)
        window._view_combo.setCurrentIndex(index)
        window._view_combo.blockSignals(False)
    window._update_height_control()


def _update_height_control(window: MainWindow) -> None:
    vertical = False
    multi_wire = False
    if window._project is not None and window._design_id is not None:
        design = window._project.design_by_id(window._design_id)
        multi_wire = len(design.antenna.wires) > 1
        parameters = design.parameters
        if isinstance(
            parameters,
            (DipoleParameters, TrapDipoleParameters, T2FDParameters),
        ):
            vertical = parameters.orientation is DipoleOrientation.VERTICAL
    window._height_combo.setEnabled(
        window._geometry.resolved_mode() is GeometryViewMode.ELEVATION
        and not vertical
        and not multi_wire
    )


def _on_height_scale_changed(window: MainWindow) -> None:
    value = window._height_combo.currentData()
    if isinstance(value, (int, float)):
        window._geometry.set_height_exaggeration(float(value))


def _on_zoom_changed(window: MainWindow) -> None:
    value = window._zoom_combo.currentData()
    if isinstance(value, (int, float)):
        window._geometry.set_zoom(float(value))


def _sync_zoom_combo(
    window: MainWindow,
    factor: float,
) -> None:
    index = min(
        range(window._zoom_combo.count()),
        key=lambda item: abs(float(window._zoom_combo.itemData(item)) - factor),
    )
    if index == window._zoom_combo.currentIndex():
        return
    window._zoom_combo.blockSignals(True)
    window._zoom_combo.setCurrentIndex(index)
    window._zoom_combo.blockSignals(False)
