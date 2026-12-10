# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Smith-chart rendering for the impedance locus."""

from __future__ import annotations

import math
from collections.abc import Sequence
from pathlib import Path

from PySide6.QtCore import QEvent, QPointF, QRectF, QSize, Qt
from PySide6.QtGui import (
    QFont,
    QImage,
    QKeyEvent,
    QMouseEvent,
    QPainter,
    QPaintEvent,
    QPen,
    QPolygonF,
    QWheelEvent,
)
from PySide6.QtSvg import QSvgGenerator
from PySide6.QtWidgets import QApplication, QSizePolicy, QWidget

from ...domain.design.smith_chart import (
    SmithPoint,
    constant_reactance_arc_points,
    constant_resistance_circle_points,
)
from ..fonts import scaled_font
from ..i18n import Translator
from ..theme import theme_colors

_RESISTANCE_GRID = (0.2, 0.5, 1.0, 2.0, 5.0)
_REACTANCE_GRID = (0.2, 0.5, 1.0, 2.0, 5.0)
_DRAW_LIMIT = 700
_HOVER_RADIUS_PX = 16.0
_MIN_ZOOM = 1.0
_MAX_ZOOM = 16.0
_ZOOM_STEP = 1.25


class SmithChartView(QWidget):
    """Draw a normalized impedance locus and its reference-plane markers.

    The widget receives :class:`SmithPoint` values from the domain layer.  It
    never normalizes, transforms, or otherwise calculates an impedance itself.
    """

    def __init__(self, translator: Translator, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._translator = translator
        self._simulated: tuple[SmithPoint, ...] = ()
        self._measured: tuple[SmithPoint, ...] = ()
        self._preview: tuple[SmithPoint, ...] = ()
        self._reference_impedance_ohm = 50.0
        self._plane_label = ""
        self._preview_label = ""
        self._measured_note = ""
        self._selected_frequency_hz: float | None = None
        self._hover: tuple[int, int] | None = None
        self._zoom = _MIN_ZOOM
        self._view_center = 0j
        self._drag_start: QPointF | None = None
        self._drag_center = 0j
        self._suppress_hover = False
        self._colors = theme_colors(self.palette())
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setMinimumSize(260, 260)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        app = QApplication.instance()
        if isinstance(app, QApplication):
            app.fontChanged.connect(self._on_application_font_changed)

    def _on_application_font_changed(self, font: QFont) -> None:
        del font
        self.update()

    def sizeHint(self) -> QSize:
        return QSize(520, 520)

    def set_data(
        self,
        simulated: Sequence[SmithPoint],
        *,
        measured: Sequence[SmithPoint] = (),
        preview: Sequence[SmithPoint] = (),
        reference_impedance_ohm: float = 50.0,
        plane_label: str = "",
        preview_label: str = "",
        measured_note: str = "",
    ) -> None:
        self._simulated = tuple(simulated)
        self._measured = tuple(measured)
        self._preview = tuple(preview)
        self._reference_impedance_ohm = reference_impedance_ohm
        self._plane_label = plane_label
        self._preview_label = preview_label
        self._measured_note = measured_note
        if self._selected_frequency_hz is None and self._simulated:
            self._selected_frequency_hz = self._simulated[0].frequency_hz
        self._hover = None
        self.update()

    def set_selected_frequency(self, frequency_hz: float | None) -> None:
        self._selected_frequency_hz = frequency_hz
        self.update()

    def simulated_points(self) -> tuple[SmithPoint, ...]:
        return self._simulated

    def measured_points(self) -> tuple[SmithPoint, ...]:
        return self._measured

    def preview_points(self) -> tuple[SmithPoint, ...]:
        return self._preview

    @property
    def zoom(self) -> float:
        return self._zoom

    @property
    def view_center(self) -> complex:
        return self._view_center

    def set_zoom(self, zoom: float) -> None:
        if not math.isfinite(zoom):
            raise ValueError("zoom must be finite")
        self._zoom = min(max(zoom, _MIN_ZOOM), _MAX_ZOOM)
        self._view_center = self._clamped_center(self._view_center)
        self.update()

    def reset_view(self) -> None:
        self._zoom = _MIN_ZOOM
        self._view_center = 0j
        self._hover = None
        self.update()

    def retranslate(self) -> None:
        self.update()

    def changeEvent(self, event: QEvent) -> None:
        if event.type() == QEvent.Type.PaletteChange:
            self._colors = theme_colors(self.palette())
            self.update()
        super().changeEvent(event)

    def clear(self) -> None:
        self._simulated = ()
        self._measured = ()
        self._preview = ()
        self._selected_frequency_hz = None
        self._hover = None
        self.reset_view()

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        rect = self._plot_rect()
        radius = self._radius(rect)
        if radius <= 0.0:
            self._hover = None
            self.update()
            return
        position = event.position()
        if self._drag_start is not None:
            delta = position - self._drag_start
            scale = radius * self._zoom
            center = complex(
                self._drag_center.real - delta.x() / scale,
                self._drag_center.imag + delta.y() / scale,
            )
            self._view_center = self._clamped_center(center)
            self._hover = None
            self.update()
            return
        if not rect.contains(position):
            if self._hover is not None:
                self._hover = None
                self.update()
            return
        gamma = self._from_screen(position, rect.center(), radius)
        self._hover = self._nearest(gamma, rect)
        self.update()

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if (
            event.button() is Qt.MouseButton.LeftButton
            and self._simulated
            and self._plot_rect().contains(event.position())
        ):
            self._drag_start = event.position()
            self._drag_center = self._view_center
            self._suppress_hover = True
            self._hover = None
            self.setCursor(Qt.CursorShape.ClosedHandCursor)
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if event.button() is Qt.MouseButton.LeftButton and self._drag_start is not None:
            self._drag_start = None
            self._suppress_hover = False
            self.unsetCursor()
            event.accept()
            return
        super().mouseReleaseEvent(event)

    def mouseDoubleClickEvent(self, event: QMouseEvent) -> None:
        if event.button() is Qt.MouseButton.LeftButton:
            self.reset_view()
            event.accept()
            return
        super().mouseDoubleClickEvent(event)

    def wheelEvent(self, event: QWheelEvent) -> None:
        rect = self._plot_rect()
        if not self._simulated or not rect.contains(event.position()):
            event.ignore()
            return
        steps = event.angleDelta().y() / 120.0
        if steps == 0.0:
            event.ignore()
            return
        factor = _ZOOM_STEP**steps
        new_zoom = min(max(self._zoom * factor, _MIN_ZOOM), _MAX_ZOOM)
        if math.isclose(new_zoom, self._zoom):
            event.ignore()
            return
        radius = self._radius(rect)
        gamma = self._from_screen(event.position(), rect.center(), radius)
        scale = radius * new_zoom
        center = complex(
            gamma.real - (event.position().x() - rect.center().x()) / scale,
            gamma.imag + (event.position().y() - rect.center().y()) / scale,
        )
        self._zoom = new_zoom
        self._view_center = self._clamped_center(center)
        self._hover = None
        self.update()
        event.accept()

    def keyPressEvent(self, event: QKeyEvent) -> None:
        if event.key() in (Qt.Key.Key_Plus, Qt.Key.Key_Equal):
            self.set_zoom(self._zoom * _ZOOM_STEP)
            event.accept()
            return
        if event.key() == Qt.Key.Key_Minus:
            self.set_zoom(self._zoom / _ZOOM_STEP)
            event.accept()
            return
        if event.key() in (Qt.Key.Key_0, Qt.Key.Key_Escape):
            self.reset_view()
            event.accept()
            return
        super().keyPressEvent(event)

    def leaveEvent(self, event: QEvent) -> None:
        if self._drag_start is None:
            self._hover = None
            self.update()
        super().leaveEvent(event)

    def paintEvent(self, event: QPaintEvent) -> None:
        del event
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
        self._colors = theme_colors(self.palette())
        self._paint(painter, QRectF(self.rect()))
        painter.end()

    def save_image(self, path: Path) -> None:
        """Write a deterministic PNG or SVG image."""

        suffix = path.suffix.lower()
        if suffix not in {".png", ".svg"}:
            raise ValueError("Smith chart export requires a .png or .svg suffix")
        if suffix == ".svg":
            generator = QSvgGenerator()
            generator.setFileName(str(path))
            generator.setSize(QSize(1200, 900))
            generator.setViewBox(QRectF(0.0, 0.0, 1200.0, 900.0))
            generator.setTitle(self._translator.t("plot.smith"))
            painter = QPainter(generator)
            try:
                painter.fillRect(QRectF(0.0, 0.0, 1200.0, 900.0), self._colors.background)
                self._paint(
                    painter,
                    QRectF(0.0, 0.0, 1200.0, 900.0),
                    suppress_hover=True,
                )
            finally:
                painter.end()
            return
        image = QImage(1200, 900, QImage.Format.Format_ARGB32)
        image.fill(self._colors.background)
        painter = QPainter(image)
        try:
            self._paint(
                painter,
                QRectF(0.0, 0.0, 1200.0, 900.0),
                suppress_hover=True,
            )
        finally:
            painter.end()
        if not image.save(str(path)):
            raise OSError(f"could not write Smith chart image: {path}")

    def _paint(self, painter: QPainter, rect: QRectF, *, suppress_hover: bool = False) -> None:
        painter.fillRect(rect, self._colors.background)
        title = self._translator.t("plot.smith")
        painter.setFont(scaled_font(11, QFont.Weight.Bold))
        painter.setPen(self._colors.text)
        painter.drawText(
            QRectF(rect.left() + 12.0, rect.top() + 6.0, rect.width() - 24.0, 24.0),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            title,
        )
        if not self._simulated:
            painter.setFont(scaled_font(9))
            painter.setPen(self._colors.secondary_text)
            painter.drawText(
                rect.adjusted(12.0, 36.0, -12.0, -12.0),
                Qt.AlignmentFlag.AlignCenter,
                self._translator.t("smith.no_data"),
            )
            return

        plot_rect = self._plot_rect(rect)
        radius = self._radius(plot_rect)
        if radius <= 20.0:
            return
        center = plot_rect.center()
        painter.save()
        painter.setClipRect(plot_rect)
        self._draw_grid(painter, center, radius, plot_rect)
        self._draw_measured(painter, center, radius)
        self._draw_simulated(painter, center, radius)
        self._draw_preview(painter, center, radius)
        self._draw_target(painter, center, radius, plot_rect)
        self._draw_selected(painter, center, radius, plot_rect)
        painter.restore()
        if not suppress_hover:
            self._draw_hover(painter, center, radius, plot_rect)
        self._draw_legend(painter, rect, plot_rect)

    def _draw_grid(
        self,
        painter: QPainter,
        center: QPointF,
        radius: float,
        plot_rect: QRectF,
    ) -> None:
        painter.setPen(QPen(self._colors.light_line, 0.8))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        circle_center = self._to_screen(complex(0.0, 0.0), center, radius)
        painter.drawEllipse(circle_center, radius * self._zoom, radius * self._zoom)
        painter.setPen(QPen(self._colors.grid, 1.0))
        painter.drawLine(
            self._to_screen(complex(-1.0, 0.0), center, radius),
            self._to_screen(complex(1.0, 0.0), center, radius),
        )

        painter.setPen(QPen(self._colors.light_line, 0.7))
        painter.setFont(scaled_font(7))
        sample_count = _arc_sample_count(self._zoom)
        for resistance in _grid_values(_RESISTANCE_GRID, self._zoom):
            points = constant_resistance_circle_points(resistance, count=sample_count)
            painter.drawPolyline(
                QPolygonF([self._to_screen(point, center, radius) for point in points])
            )
            gamma = complex((resistance - 1.0) / (resistance + 1.0), 0.0)
            label = self._to_screen(gamma, center, radius)
            if _label_visible(plot_rect, label):
                painter.setPen(self._colors.secondary_text)
                painter.drawText(
                    QRectF(label.x() - 18.0, label.y() + 3.0, 36.0, 14.0),
                    Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop,
                    f"{resistance:g}",
                )
                painter.setPen(QPen(self._colors.light_line, 0.7))

        painter.setPen(QPen(self._colors.light_line, 0.7, Qt.PenStyle.DotLine))
        for reactance in _grid_values(_REACTANCE_GRID, self._zoom):
            for value in (reactance, -reactance):
                points = constant_reactance_arc_points(value, count=sample_count)
                painter.drawPolyline(
                    QPolygonF([self._to_screen(point, center, radius) for point in points])
                )
                first = points[0]
                label = self._to_screen(first, center, radius)
                if _label_visible(plot_rect, label):
                    painter.setPen(self._colors.secondary_text)
                    painter.drawText(
                        QRectF(label.x() - 14.0, label.y() - 15.0, 28.0, 13.0),
                        Qt.AlignmentFlag.AlignCenter,
                        f"{value:+g}j",
                    )
                    painter.setPen(QPen(self._colors.light_line, 0.7, Qt.PenStyle.DotLine))

        painter.setPen(self._colors.secondary_text)
        painter.setFont(scaled_font(8))
        hint = self._to_screen(complex(0.0, -1.0), center, radius)
        if _label_visible(plot_rect, hint):
            painter.drawText(
                QRectF(hint.x() - 60.0, hint.y() + 4.0, 120.0, 16.0),
                Qt.AlignmentFlag.AlignCenter,
                self._translator.t("smith.axis_hint"),
            )

    def _visible_runs(self, points: Sequence[SmithPoint]) -> tuple[tuple[SmithPoint, ...], ...]:
        return _visible_point_runs(
            points,
            zoom=self._zoom,
            center=self._view_center,
            limit=_DRAW_LIMIT,
        )

    def _draw_simulated(self, painter: QPainter, center: QPointF, radius: float) -> None:
        runs = self._visible_runs(self._simulated)
        painter.setPen(QPen(self._colors.resistance, 2.0))
        for points in runs:
            if len(points) >= 2:
                painter.drawPolyline(
                    QPolygonF([self._to_screen(point.gamma, center, radius) for point in points])
                )
        painter.setPen(QPen(self._colors.resistance, 0.8))
        painter.setBrush(self._colors.resistance)
        for points in runs:
            for point in points:
                screen = self._to_screen(point.gamma, center, radius)
                painter.drawEllipse(screen, 1.8, 1.8)

    def _draw_measured(self, painter: QPainter, center: QPointF, radius: float) -> None:
        if not self._measured:
            return
        runs = self._visible_runs(self._measured)
        painter.setPen(
            QPen(
                self._colors.reactance,
                1.4,
                Qt.PenStyle.DashLine,
            )
        )
        for points in runs:
            if len(points) >= 2:
                painter.drawPolyline(
                    QPolygonF([self._to_screen(point.gamma, center, radius) for point in points])
                )
        painter.setPen(QPen(self._colors.reactance, 1.0))
        painter.setBrush(self._colors.reactance)
        for points in runs:
            for point in points:
                screen = self._to_screen(point.gamma, center, radius)
                painter.drawEllipse(screen, 2.0, 2.0)

    def _draw_preview(self, painter: QPainter, center: QPointF, radius: float) -> None:
        if not self._preview:
            return
        runs = self._visible_runs(self._preview)
        painter.setPen(QPen(self._colors.pattern, 1.8, Qt.PenStyle.DashDotLine))
        for points in runs:
            if len(points) >= 2:
                painter.drawPolyline(
                    QPolygonF([self._to_screen(point.gamma, center, radius) for point in points])
                )
        painter.setPen(QPen(self._colors.pattern, 1.0))
        painter.setBrush(self._colors.pattern)
        for points in runs:
            for point in points:
                screen = self._to_screen(point.gamma, center, radius)
                painter.drawEllipse(screen, 2.2, 2.2)

    def _draw_target(
        self,
        painter: QPainter,
        center: QPointF,
        radius: float,
        plot_rect: QRectF,
    ) -> None:
        target = self._to_screen(complex(0.0, 0.0), center, radius)
        if not plot_rect.contains(target):
            return
        painter.setPen(QPen(self._colors.feed, 1.2))
        painter.drawLine(
            QPointF(target.x() - 5.0, target.y()),
            QPointF(target.x() + 5.0, target.y()),
        )
        painter.drawLine(
            QPointF(target.x(), target.y() - 5.0),
            QPointF(target.x(), target.y() + 5.0),
        )
        painter.setFont(scaled_font(7))
        painter.setPen(self._colors.secondary_text)
        painter.drawText(
            QRectF(target.x() + 7.0, target.y() - 14.0, 60.0, 12.0),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            self._translator.t("smith.target"),
        )

    def _draw_selected(
        self,
        painter: QPainter,
        center: QPointF,
        radius: float,
        plot_rect: QRectF,
    ) -> None:
        point = self._selected_point()
        if point is None:
            return
        screen = self._to_screen(point.gamma, center, radius)
        if not plot_rect.contains(screen):
            return
        painter.setPen(QPen(self._colors.pattern, 2.0))
        painter.setBrush(self._colors.background)
        painter.drawEllipse(screen, 5.0, 5.0)
        painter.setBrush(self._colors.pattern)
        painter.drawEllipse(screen, 2.4, 2.4)

    def _draw_hover(
        self,
        painter: QPainter,
        center: QPointF,
        radius: float,
        plot_rect: QRectF,
    ) -> None:
        if self._hover is None:
            return
        series_index, index = self._hover
        series = (self._simulated, self._measured, self._preview)
        if not 0 <= series_index < len(series):
            return
        points = series[series_index]
        if not 0 <= index < len(points):
            return
        point = points[index]
        screen = self._to_screen(point.gamma, center, radius)
        if not plot_rect.contains(screen):
            return
        painter.setPen(QPen(self._colors.text, 1.0, Qt.PenStyle.DotLine))
        painter.setBrush(self._colors.text)
        painter.drawEllipse(screen, 2.5, 2.5)
        text = self._hover_text(point)
        metrics = painter.fontMetrics()
        width = max(metrics.horizontalAdvance(line) for line in text.splitlines()) + 12.0
        height = metrics.height() * len(text.splitlines()) + 8.0
        left = screen.x() + 10.0
        top = screen.y() - height - 8.0
        if left + width > self.width() - 8.0:
            left = screen.x() - width - 10.0
        if top < 8.0:
            top = screen.y() + 10.0
        box = QRectF(left, top, width, height)
        painter.setPen(QPen(self._colors.grid, 1.0))
        painter.setBrush(self._colors.background)
        painter.drawRect(box)
        painter.setPen(self._colors.text)
        painter.setFont(scaled_font(8))
        painter.drawText(
            box.adjusted(5.0, 3.0, -5.0, -3.0),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop,
            text,
        )

    def _draw_legend(self, painter: QPainter, rect: QRectF, plot_rect: QRectF) -> None:
        painter.setFont(scaled_font(8))
        x = rect.left() + 14.0
        y = rect.top() + 34.0
        painter.setPen(QPen(self._colors.resistance, 2.0))
        painter.drawLine(QPointF(x, y), QPointF(x + 18.0, y))
        painter.setPen(self._colors.secondary_text)
        painter.drawText(
            QRectF(x + 24.0, y - 8.0, 130.0, 16.0),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            self._translator.t("smith.legend_simulated"),
        )
        if self._measured:
            y += 15.0
            painter.setPen(QPen(self._colors.reactance, 1.4, Qt.PenStyle.DashLine))
            painter.drawLine(QPointF(x, y), QPointF(x + 18.0, y))
            painter.setPen(self._colors.secondary_text)
            painter.drawText(
                QRectF(x + 24.0, y - 8.0, 160.0, 16.0),
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                self._translator.t("smith.legend_measured"),
            )
        if self._preview:
            y += 15.0
            painter.setPen(QPen(self._colors.pattern, 1.6, Qt.PenStyle.DashDotLine))
            painter.drawLine(QPointF(x, y), QPointF(x + 18.0, y))
            painter.setPen(self._colors.secondary_text)
            label = self._preview_label or self._translator.t("smith.legend_preview")
            painter.drawText(
                QRectF(x + 24.0, y - 8.0, 200.0, 16.0),
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                label,
            )
        summary = self._translator.t(
            "smith.summary",
            z0=f"{self._reference_impedance_ohm:g}",
            count=len(self._simulated),
            plane=self._plane_label,
        )
        painter.setPen(self._colors.secondary_text)
        painter.drawText(
            QRectF(
                plot_rect.left(),
                rect.bottom() - 22.0,
                rect.width() - 28.0,
                16.0,
            ),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            summary,
        )
        if self._measured_note:
            painter.drawText(
                QRectF(
                    plot_rect.left(),
                    rect.bottom() - 38.0,
                    rect.width() - 28.0,
                    16.0,
                ),
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                self._measured_note,
            )

    def _plot_rect(self, destination: QRectF | None = None) -> QRectF:
        rect = QRectF(self.rect()) if destination is None else QRectF(destination)
        wide = rect.width() > rect.height() * 1.5
        if wide:
            left = rect.left() + 12.0
            top = rect.top() + 32.0
            width = max(rect.width() - 24.0, 0.0)
            height = max(rect.height() - top - 34.0, 0.0)
            return QRectF(left, top, width, height)
        top = 52.0
        bottom = 54.0
        available = max(min(rect.width() - 24.0, rect.height() - top - bottom), 0.0)
        left = rect.left() + (rect.width() - available) / 2.0
        return QRectF(left, rect.top() + top, available, available)

    @staticmethod
    def _radius(rect: QRectF) -> float:
        return max(min(rect.width(), rect.height()) / 2.0 - 8.0, 0.0)

    def _to_screen(self, gamma: complex, center: QPointF, radius: float) -> QPointF:
        scale = radius * self._zoom
        return QPointF(
            center.x() + (gamma.real - self._view_center.real) * scale,
            center.y() - (gamma.imag - self._view_center.imag) * scale,
        )

    def _from_screen(self, position: QPointF, center: QPointF, radius: float) -> complex:
        scale = radius * self._zoom
        return complex(
            self._view_center.real + (position.x() - center.x()) / scale,
            self._view_center.imag + (center.y() - position.y()) / scale,
        )

    def _clamped_center(self, center: complex) -> complex:
        half = 1.0 / self._zoom
        limit = max(1.0 - half, 0.0)
        return complex(
            min(max(center.real, -limit), limit),
            min(max(center.imag, -limit), limit),
        )

    def _selected_point(self) -> SmithPoint | None:
        if not self._simulated:
            return None
        selected = self._selected_frequency_hz
        if selected is None:
            return self._simulated[0]
        return min(
            self._simulated,
            key=lambda point: abs(point.frequency_hz - selected),
        )

    def _nearest(self, gamma: complex, rect: QRectF) -> tuple[int, int] | None:
        radius = self._radius(rect)
        center = rect.center()
        target = self._to_screen(gamma, center, radius)
        if not rect.contains(target):
            return None
        best: tuple[int, int] | None = None
        best_distance = _HOVER_RADIUS_PX
        for series_index, points in enumerate((self._simulated, self._measured, self._preview)):
            for index, point in enumerate(points):
                screen = self._to_screen(point.gamma, center, radius)
                distance = math.hypot(screen.x() - target.x(), screen.y() - target.y())
                if distance <= best_distance:
                    best_distance = distance
                    best = (series_index, index)
        return best

    def _hover_text(self, point: SmithPoint) -> str:
        return "\n".join(
            (
                f"{point.frequency_hz / 1e6:.6f} MHz",
                f"R {point.impedance_ohm.real:.3f} Ω",
                f"X {point.impedance_ohm.imag:+.3f} Ω",
                f"|Γ| {point.gamma_magnitude:.3f}",
                f"SWR {point.swr:.3f}" if math.isfinite(point.swr) else "SWR ∞",
            )
        )


def _grid_values(base: tuple[float, ...], zoom: float) -> tuple[float, ...]:
    values = set(base)
    if zoom >= 2.0:
        values.update((0.1, 10.0))
    if zoom >= 4.0:
        values.update((0.05, 20.0))
    if zoom >= 8.0:
        values.update((0.02, 50.0))
    return tuple(sorted(values))


def _arc_sample_count(zoom: float) -> int:
    return min(721, max(121, round(121 * zoom)))


def _label_visible(rect: QRectF, point: QPointF, margin: float = 8.0) -> bool:
    return rect.adjusted(-margin, -margin, margin, margin).contains(point)


def _visible_point_runs(
    points: Sequence[SmithPoint],
    *,
    zoom: float,
    center: complex,
    limit: int,
) -> tuple[tuple[SmithPoint, ...], ...]:
    half = 1.0 / zoom
    runs: list[tuple[SmithPoint, ...]] = []
    current: list[SmithPoint] = []
    for index, point in enumerate(points):
        inside = (
            abs(point.gamma.real - center.real) <= half
            and abs(point.gamma.imag - center.imag) <= half
        )
        if inside:
            if not current and index > 0:
                current.append(points[index - 1])
            current.append(point)
            continue
        if current:
            current.append(point)
            runs.append(tuple(_decimated(current, limit)))
            current = []
    if current:
        runs.append(tuple(_decimated(current, limit)))
    return tuple(run for run in runs if run)


def _visible_points(
    points: Sequence[SmithPoint],
    *,
    zoom: float,
    center: complex,
    limit: int,
) -> tuple[SmithPoint, ...]:
    half = 1.0 / zoom
    visible = [
        point
        for point in points
        if abs(point.gamma.real - center.real) <= half
        and abs(point.gamma.imag - center.imag) <= half
    ]
    if not visible:
        return ()
    if len(visible) <= limit or limit <= 0:
        return tuple(visible)
    if limit == 1:
        return (visible[len(visible) // 2],)
    if limit == 2:
        return (visible[0], visible[-1])
    middle = _decimated(visible[1:-1], limit - 2)
    return (visible[0], *middle, visible[-1])


def _decimated(points: Sequence[SmithPoint], limit: int) -> tuple[SmithPoint, ...]:
    if len(points) <= limit or limit <= 0:
        return tuple(points)
    if limit == 1:
        return (points[len(points) // 2],)
    indices = sorted({round(index * (len(points) - 1) / (limit - 1)) for index in range(limit)})
    return tuple(points[index] for index in indices)
