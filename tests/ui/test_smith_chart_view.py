# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Smith-chart widget rendering and export tests."""

from __future__ import annotations

from pathlib import Path

import pytest
from PySide6.QtCore import QEvent, QPoint, QPointF, QRectF, Qt
from PySide6.QtGui import QImage, QMouseEvent, QWheelEvent
from pytestqt.qtbot import QtBot

from antennadesk.domain.design.smith_chart import SmithPoint, smith_locus
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.widgets.smith_chart_view import (
    SmithChartView,
    _arc_sample_count,
    _grid_values,
    _label_visible,
    _visible_point_runs,
    _visible_points,
)


def _points():
    return smith_locus(
        [14_000_000.0, 14_100_000.0, 14_200_000.0],
        [complex(50.0, 0.0), complex(75.0, 20.0), complex(30.0, -15.0)],
        50.0,
    )


def _smith_point(gamma: complex, index: int = 0) -> SmithPoint:
    return SmithPoint(
        frequency_hz=14_000_000.0 + index,
        impedance_ohm=complex(50.0, 0.0),
        reference_impedance_ohm=50.0,
        gamma=gamma,
        swr=1.0,
    )


def _wheel(position: QPointF, delta: int) -> QWheelEvent:
    return QWheelEvent(
        position,
        position,
        QPoint(0, 0),
        QPoint(0, delta),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False,
    )


def _mouse(event_type: QEvent.Type, position: QPointF) -> QMouseEvent:
    return QMouseEvent(
        event_type,
        position,
        position,
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier,
    )


def test_smith_chart_view_stores_loci_and_exports_images(qtbot: QtBot, tmp_path: Path) -> None:
    view = SmithChartView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.resize(620, 620)
    view.set_data(
        _points(),
        measured=_points(),
        reference_impedance_ohm=50.0,
        plane_label="As simulated",
    )
    view.set_selected_frequency(14_100_000.0)

    assert len(view.simulated_points()) == 3
    assert len(view.measured_points()) == 3

    pixmap = view.grab()
    assert not pixmap.isNull()

    png = tmp_path / "smith.png"
    svg = tmp_path / "smith.svg"
    view.save_image(png)
    view.save_image(svg)

    assert png.stat().st_size > 0
    assert svg.stat().st_size > 0
    assert b"<svg" in svg.read_bytes()


def test_smith_chart_view_empty_state_and_clear(qtbot: QtBot) -> None:
    view = SmithChartView(Translator(Language.SPANISH))
    qtbot.addWidget(view)
    view.resize(400, 400)

    assert view.simulated_points() == ()
    view.clear()
    assert not view.grab().isNull()

    view.set_data(_points(), reference_impedance_ohm=50.0, plane_label="Según simulación")
    assert view.simulated_points()
    view.clear()
    assert view.simulated_points() == ()


def test_smith_projection_matches_the_full_chart_at_default_view(qtbot: QtBot) -> None:
    view = SmithChartView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.resize(620, 620)
    rect = view._plot_rect()
    center = rect.center()
    radius = view._radius(rect)

    zero = view._to_screen(0j, center, radius)
    assert zero.x() == pytest.approx(center.x())
    assert zero.y() == pytest.approx(center.y())
    right = view._to_screen(1 + 0j, center, radius)
    left = view._to_screen(-1 + 0j, center, radius)
    assert right.x() == pytest.approx(center.x() + radius)
    assert left.x() == pytest.approx(center.x() - radius)
    assert view.zoom == pytest.approx(1.0)
    assert view.view_center == 0j


def test_wheel_zoom_keeps_the_pointer_gamma_and_clamps(qtbot: QtBot) -> None:
    view = SmithChartView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.resize(620, 620)
    view.set_data(_points())
    rect = view._plot_rect()
    position = rect.center() + QPointF(30.0, -20.0)
    before = view._from_screen(position, rect.center(), view._radius(rect))

    view.wheelEvent(_wheel(position, 120))

    assert view.zoom == pytest.approx(1.25)
    after = view._from_screen(position, rect.center(), view._radius(rect))
    assert after.real == pytest.approx(before.real)
    assert after.imag == pytest.approx(before.imag)

    for _ in range(30):
        view.wheelEvent(_wheel(rect.center(), 120))
    assert view.zoom == pytest.approx(16.0)
    for _ in range(40):
        view.wheelEvent(_wheel(rect.center(), -120))
    assert view.zoom == pytest.approx(1.0)
    assert view.view_center == 0j


def test_drag_pan_clamps_and_double_click_resets(qtbot: QtBot) -> None:
    view = SmithChartView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.resize(620, 620)
    view.set_data(_points())
    view.set_zoom(4.0)
    rect = view._plot_rect()
    start = rect.center()

    view.mousePressEvent(_mouse(QEvent.Type.MouseButtonPress, start))
    view.mouseMoveEvent(_mouse(QEvent.Type.MouseMove, start + QPointF(10_000.0, 10_000.0)))
    view.mouseReleaseEvent(
        _mouse(QEvent.Type.MouseButtonRelease, start + QPointF(10_000.0, 10_000.0))
    )

    assert view.view_center.real == pytest.approx(-0.75)
    assert view.view_center.imag == pytest.approx(0.75)

    view.mouseDoubleClickEvent(_mouse(QEvent.Type.MouseButtonDblClick, start))
    assert view.zoom == pytest.approx(1.0)
    assert view.view_center == 0j


def test_set_data_preserves_the_view_and_clear_resets_it(qtbot: QtBot) -> None:
    view = SmithChartView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.resize(620, 620)
    view.set_data(_points())
    view.set_zoom(4.0)
    view._view_center = complex(0.2, -0.1)

    view.set_data(_points(), measured=_points(), plane_label="Antenna")

    assert view.zoom == pytest.approx(4.0)
    assert view.view_center == pytest.approx(complex(0.2, -0.1))
    view.clear()
    assert view.zoom == pytest.approx(1.0)
    assert view.view_center == 0j


def test_hover_uses_the_inverse_view_transform(qtbot: QtBot) -> None:
    view = SmithChartView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.resize(620, 620)
    points = (
        _smith_point(0.1 + 0.1j, 0),
        _smith_point(-0.2 - 0.1j, 1),
    )
    view.set_data(points)
    view.set_zoom(2.0)
    rect = view._plot_rect()
    center = rect.center()
    radius = view._radius(rect)

    visible = view._to_screen(points[0].gamma, center, radius)
    view.mouseMoveEvent(_mouse(QEvent.Type.MouseMove, visible))
    assert view._hover == (0, 0)

    outside = view._to_screen(points[1].gamma, center, radius)
    view._view_center = complex(0.75, 0.0)
    view.mouseMoveEvent(_mouse(QEvent.Type.MouseMove, outside))
    assert view._hover is None


def test_smith_export_uses_the_destination_rect(qtbot: QtBot, tmp_path: Path) -> None:
    view = SmithChartView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.resize(620, 620)
    view.set_data(_points())
    view.set_zoom(2.0)
    rect = view._plot_rect(QRectF(0, 0, 1200, 900))

    assert rect.width() == pytest.approx(rect.height())
    assert rect.left() > 0.0
    assert rect.right() < 1200.0
    assert rect.top() > 0.0
    assert rect.bottom() < 900.0

    png = tmp_path / "smith.png"
    svg = tmp_path / "smith.svg"
    view.save_image(png)
    view.save_image(svg)
    image = QImage(str(png))
    assert (image.width(), image.height()) == (1200, 900)
    assert b'viewBox="0 0 1200 900"' in svg.read_bytes()


def test_zoomed_render_clips_outside_the_plot_rect(qtbot: QtBot) -> None:
    view = SmithChartView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.resize(620, 620)
    view.set_data(_points())
    view.set_zoom(8.0)
    image = view.grab().toImage()
    rect = view._plot_rect()
    background = image.pixelColor(2, 2)
    outside = image.pixelColor(int(rect.left()) - 4, int(rect.center().y()))
    assert outside == background


def test_wide_plot_rect_uses_the_full_width(qtbot: QtBot) -> None:
    view = SmithChartView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.resize(1536, 520)

    rect = view._plot_rect()

    assert rect.width() == pytest.approx(1536.0 - 24.0)
    assert rect.height() == pytest.approx(520.0 - 32.0 - 34.0)
    assert rect.width() > rect.height()
    assert rect.left() == pytest.approx(12.0)
    assert rect.top() == pytest.approx(32.0)


def test_visible_runs_do_not_connect_across_the_viewport() -> None:
    points = (
        _smith_point(0.0 + 0.0j, 0),
        _smith_point(0.8 + 0.0j, 1),
        _smith_point(0.9 + 0.0j, 2),
        _smith_point(0.1 + 0.0j, 3),
        _smith_point(0.2 + 0.0j, 4),
    )

    runs = _visible_point_runs(points, zoom=4.0, center=0j, limit=10)

    assert len(runs) == 2
    assert runs[0][-1] == points[1]
    assert runs[1][0] == points[2]


def test_grid_and_visible_point_helpers_are_deterministic() -> None:
    base = (0.2, 0.5, 1.0, 2.0, 5.0)
    assert _grid_values(base, 1.0) == base
    assert 0.1 in _grid_values(base, 2.0)
    assert 0.05 in _grid_values(base, 4.0)
    assert 0.02 in _grid_values(base, 8.0)
    values = _grid_values(base, 16.0)
    assert values == tuple(sorted(set(values)))
    assert _arc_sample_count(1.0) == 121
    assert _arc_sample_count(16.0) > _arc_sample_count(2.0)
    assert _arc_sample_count(100.0) == 721

    points = tuple(_smith_point(complex(index / 10.0, 0.0), index) for index in range(20))
    visible = _visible_points(points, zoom=4.0, center=0.25 + 0j, limit=5)
    assert visible
    assert all(abs(point.gamma.real - 0.25) <= 0.25 for point in visible)
    assert visible[0] == points[0]
    assert visible[-1] == points[5]

    rect = QRectF(0, 0, 100, 100)
    assert _label_visible(rect, QPointF(50, 50))
    assert not _label_visible(rect, QPointF(150, 50))
