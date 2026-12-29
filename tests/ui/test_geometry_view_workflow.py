# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error, guard, and edge paths for geometry view and panel workflows."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from antennadesk.ui import geometry_view_workflow
from antennadesk.ui.main_window import MainWindow
from antennadesk.ui.widgets.geometry_view import GeometryViewMode


def test_capture_and_restore_panel_height_edge_cases() -> None:
    updating = SimpleNamespace(
        _updating_geometry_panel=True,
        _right_splitter=SimpleNamespace(sizes=lambda: [300, 400]),
        _geometry_panel_height=280,
    )
    geometry_view_workflow._capture_geometry_panel_height(updating)
    assert updating._geometry_panel_height == 280

    short = SimpleNamespace(
        _updating_geometry_panel=False,
        _right_splitter=SimpleNamespace(sizes=lambda: [300]),
        _geometry_panel_height=280,
    )
    geometry_view_workflow._capture_geometry_panel_height(short)
    assert short._geometry_panel_height == 280

    small = SimpleNamespace(
        _updating_geometry_panel=False,
        _right_splitter=SimpleNamespace(sizes=lambda: [120, 400]),
        _geometry_panel_height=280,
    )
    geometry_view_workflow._capture_geometry_panel_height(small)
    assert small._geometry_panel_height == 280

    hidden = SimpleNamespace(_geometry_panel_visible=False)
    geometry_view_workflow._restore_geometry_panel_height(hidden)

    calls: list[tuple[int, int]] = []
    with_height = SimpleNamespace(
        _geometry_panel_visible=True,
        _geometry_panel_height=300,
        _right_splitter=SimpleNamespace(sizes=lambda: [0, 0], height=lambda: 500),
        _bounded_geometry_panel_height=lambda total: 300,
        _set_right_splitter_sizes=lambda geometry, results: calls.append((geometry, results)),
    )
    geometry_view_workflow._restore_geometry_panel_height(with_height)
    assert calls == [(300, 200)]

    zero = SimpleNamespace(
        _geometry_panel_visible=True,
        _geometry_panel_height=300,
        _right_splitter=SimpleNamespace(sizes=lambda: [0, 0], height=lambda: 0),
        _bounded_geometry_panel_height=lambda total: total,
        _set_right_splitter_sizes=lambda geometry, results: calls.append((geometry, results)),
    )
    geometry_view_workflow._restore_geometry_panel_height(zero)
    assert calls[-1] == (580, 1)


def test_apply_geometry_panel_visibility_collapse_with_zero_sizes() -> None:
    splitter_calls: list[tuple[int, int]] = []
    sync_calls: list[bool] = []
    maximums: list[int] = []
    fake = SimpleNamespace(
        _geometry_panel_visible=True,
        _geometry_panel_height=300,
        _geometry_region=SimpleNamespace(setMaximumHeight=maximums.append),
        _geometry_body=SimpleNamespace(show=lambda: None, hide=lambda: None),
        _geometry_collapsed_bar=SimpleNamespace(show=lambda: None, hide=lambda: None),
        _geometry_collapse_button=SimpleNamespace(show=lambda: None, hide=lambda: None),
        _right_splitter=SimpleNamespace(sizes=lambda: [0, 0], height=lambda: 400),
        _set_right_splitter_sizes=lambda geometry, results: splitter_calls.append(
            (geometry, results)
        ),
        _sync_geometry_panel_affordances=sync_calls.append,
    )
    geometry_view_workflow._apply_geometry_panel_visibility(
        fake,
        False,
        persist=False,
        capture_height=False,
    )
    assert fake._geometry_panel_visible is False
    assert maximums == [26]
    assert splitter_calls == [(26, 454)]
    assert sync_calls == [False]


def test_same_state_visible_syncs_affordances(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[bool] = []
    monkeypatch.setattr(window, "_sync_geometry_panel_affordances", calls.append)
    window._set_geometry_panel_visible(window._geometry_panel_visible)
    assert calls == [window._geometry_panel_visible]


def test_view_mode_camera_link_and_camera_changed_guards(
    window: MainWindow,
) -> None:
    fake_combo = SimpleNamespace(currentData=lambda: None)
    geometry_view_workflow._on_view_mode_changed(SimpleNamespace(_view_combo=fake_combo))

    window._link_3d_views.blockSignals(True)
    window._link_3d_views.setChecked(True)
    window._link_3d_views.blockSignals(False)
    window._view_combo.blockSignals(True)
    window._view_combo.setCurrentIndex(0)
    window._view_combo.blockSignals(False)
    window._on_view_mode_changed()
    assert window._link_3d_views.isChecked() is False
    assert window._last_status_key == "status.camera_link_construction"

    window._view_combo.blockSignals(True)
    window._view_combo.setCurrentIndex(0)
    window._view_combo.blockSignals(False)
    window._geometry.set_view_mode(GeometryViewMode.CONSTRUCTION)
    window._on_camera_link_toggled(True)
    assert window._geometry.mode is GeometryViewMode.THREE_D
    window._on_camera_link_toggled(False)
    assert window._last_status_key == "status.camera_unlinked"

    window._link_3d_views.blockSignals(True)
    window._link_3d_views.setChecked(True)
    window._link_3d_views.blockSignals(False)
    window._view_combo.blockSignals(True)
    window._view_combo.setCurrentIndex(0)
    window._view_combo.blockSignals(False)
    window._geometry.set_view_mode(GeometryViewMode.CONSTRUCTION)
    window._on_geometry_camera_changed(45.0, 10.0)
    assert window._geometry.mode is GeometryViewMode.THREE_D
    assert window._view_combo.currentData() == "3d"
    window._on_pattern_camera_changed(12.0, 34.0)
    assert window._geometry.camera_angles() == pytest.approx((12.0, 34.0))


def test_hidden_dimensions_non_sequence_and_auto_select_view(
    window: MainWindow,
) -> None:
    window._on_hidden_dimensions_changed("not-a-sequence")
    assert window._hidden_dimension_texts == ()
    assert window._geometry_hidden_label.isHidden() is True

    assert window._project is not None
    design = window._project.designs[0]
    window._link_3d_views.blockSignals(True)
    window._link_3d_views.setChecked(False)
    window._link_3d_views.blockSignals(False)
    window._view_combo.blockSignals(True)
    window._view_combo.setCurrentIndex(1)
    window._view_combo.blockSignals(False)
    window._auto_select_view(design)
    assert window._view_combo.currentData() == "construction"

    window._link_3d_views.blockSignals(True)
    window._link_3d_views.setChecked(True)
    window._link_3d_views.blockSignals(False)
    window._view_combo.blockSignals(True)
    window._view_combo.setCurrentIndex(0)
    window._view_combo.blockSignals(False)
    window._auto_select_view(design)
    assert window._view_combo.currentData() == "3d"


def test_geometry_workflow_remaining_guard_branches(window: MainWindow) -> None:
    captured: list[bool] = []
    fake = SimpleNamespace(
        _updating_geometry_panel=True,
        _geometry_panel_visible=True,
        _capture_geometry_panel_height=lambda: captured.append(True),
    )
    geometry_view_workflow._on_right_splitter_moved(fake, 0, 0)
    assert captured == []

    camera = SimpleNamespace(
        mode=GeometryViewMode.CONSTRUCTION,
        camera_angles=lambda: (1.0, 2.0),
    )
    pattern_calls: list[tuple[float, float]] = []
    status_calls: list[bool] = []
    fake_toggle = SimpleNamespace(
        _geometry=camera,
        _view_combo=SimpleNamespace(findData=lambda value: -1),
        _results=SimpleNamespace(
            set_pattern_camera=lambda yaw, pitch: pattern_calls.append((yaw, pitch))
        ),
        _last_status_key="",
        _update_status_text=lambda: status_calls.append(True),
    )
    geometry_view_workflow._on_camera_link_toggled(fake_toggle, True)
    assert fake_toggle._last_status_key == "status.camera_linked"
    assert pattern_calls == [(1.0, 2.0)]
    assert status_calls == [True]

    window._link_3d_views.blockSignals(True)
    window._link_3d_views.setChecked(False)
    window._link_3d_views.blockSignals(False)
    window._geometry.set_camera(5.0, 6.0)
    geometry_view_workflow._on_pattern_camera_changed(window, 30.0, 40.0)
    assert window._geometry.camera_angles() == pytest.approx((5.0, 6.0))

    window._link_3d_views.blockSignals(True)
    window._link_3d_views.setChecked(True)
    window._link_3d_views.blockSignals(False)
    index = window._view_combo.findData("3d")
    window._view_combo.blockSignals(True)
    window._view_combo.setCurrentIndex(index)
    window._view_combo.blockSignals(False)
    window._geometry.set_view_mode(GeometryViewMode.CONSTRUCTION)
    window._on_geometry_camera_changed(45.0, 10.0)
    assert window._geometry.mode is GeometryViewMode.THREE_D
    window._on_geometry_camera_changed(50.0, 20.0)


def test_height_and_zoom_controls_ignore_non_numeric_data(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window._update_height_control()

    height_calls: list[float] = []
    zoom_calls: list[float] = []
    fake = SimpleNamespace(
        _height_combo=SimpleNamespace(currentData=lambda: "invalid"),
        _zoom_combo=SimpleNamespace(currentData=lambda: None),
        _geometry=SimpleNamespace(
            set_height_exaggeration=height_calls.append,
            set_zoom=zoom_calls.append,
        ),
    )
    geometry_view_workflow._on_height_scale_changed(fake)
    geometry_view_workflow._on_zoom_changed(fake)
    assert height_calls == []
    assert zoom_calls == []
