# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Polar visualization of a far-field elevation cut."""

from __future__ import annotations

import math

from PySide6.QtCore import QEvent, QPointF, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QFont, QPainter, QPaintEvent, QPen, QPolygonF
from PySide6.QtWidgets import QApplication, QSizePolicy, QWidget

from ..fonts import scaled_font
from ..help import apply_help
from ..i18n import Translator
from ..pattern_scale import DEFAULT_FIXED_FLOOR_DB, PatternRadialScale, PatternScale
from ..theme import theme_colors


class PolarPatternView(QWidget):
    def __init__(
        self,
        translator: Translator,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self._translator = translator
        self._points: tuple[tuple[float, float], ...] = ()
        self._cut_phi: float | None = None
        self._cut_symbol = "φ"
        self._mirror = True
        self._closed = True
        self._antenna_azimuth: float | None = None
        self._antenna_vertical = False
        self._title: str | None = None
        self._metric_label = translator.t("pattern.metric.power")
        self._scale_mode = PatternRadialScale.AUTO
        self._scale_floor_db = DEFAULT_FIXED_FLOOR_DB
        self._colors = theme_colors(self.palette())
        self.setMinimumHeight(220)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        app = QApplication.instance()
        if isinstance(app, QApplication):
            app.fontChanged.connect(self._on_application_font_changed)
        self._apply_help()

    def _apply_help(self) -> None:
        apply_help(self, self._translator, "pattern.polar_view")
        self.setAccessibleName(self._title or self._translator.t("pattern.polar_canvas"))

    def retranslate(self) -> None:
        """Refresh help and accessible text after a language change."""

        self._apply_help()
        self.update()

    def _on_application_font_changed(self, font: QFont) -> None:
        del font
        self.update()

    def sizeHint(self) -> QSize:
        return QSize(420, 320)

    def set_points(self, points: tuple[tuple[float, float], ...]) -> None:
        self._points = points
        self.update()

    def set_cut(self, cut_deg: float | None, *, symbol: str = "φ") -> None:
        self._cut_phi = cut_deg
        self._cut_symbol = symbol
        self.update()

    def set_mirror(self, mirror: bool) -> None:
        self._mirror = mirror
        self.update()

    def set_closed(self, closed: bool) -> None:
        self._closed = closed
        self.update()

    def set_antenna(self, azimuth_deg: float | None, *, vertical: bool = False) -> None:
        self._antenna_azimuth = azimuth_deg
        self._antenna_vertical = vertical
        self.update()

    def set_title(self, title: str | None) -> None:
        self._title = title
        self.setAccessibleName(title or self._translator.t("pattern.polar_canvas"))
        self.update()

    def set_metric_label(self, label: str) -> None:
        self._metric_label = label
        self.update()

    def set_scale(
        self,
        mode: PatternRadialScale,
        floor_db: float = DEFAULT_FIXED_FLOOR_DB,
    ) -> None:
        """Set the radial scale used by the polar cut."""

        self._scale_mode = PatternRadialScale(mode)
        if not math.isfinite(floor_db) or floor_db <= 0.0:
            raise ValueError("pattern scale floor must be finite and positive")
        self._scale_floor_db = floor_db
        self.update()

    def _scale_caption(self, scale: PatternScale) -> str:
        if scale.is_fixed:
            return self._translator.t(
                "pattern.scale.fixed_caption",
                floor=f"{scale.floor_db:g}",
                peak=f"{scale.maximum_db:.1f}",
            )
        if scale.uniform:
            return self._translator.t(
                "pattern.scale.auto_flat",
                gain=f"{scale.minimum_db:.1f}",
            )
        return self._translator.t(
            "pattern.scale.auto_caption",
            minimum=f"{scale.minimum_db:.1f}",
            maximum=f"{scale.maximum_db:.1f}",
        )

    def changeEvent(self, event: QEvent) -> None:
        if event.type() == QEvent.Type.PaletteChange:
            self._colors = theme_colors(self.palette())
            self.update()
        super().changeEvent(event)

    def paintEvent(self, event: QPaintEvent) -> None:
        del event
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
        self._colors = theme_colors(self.palette())
        painter.fillRect(self.rect(), self._colors.background)
        rect = QRectF(self.rect())
        if rect.width() < 120.0 or rect.height() < 100.0:
            return

        points = [
            (theta, gain) for theta, gain in self._points if math.isfinite(gain) and gain > -100.0
        ]
        if len(points) < 2:
            painter.setPen(self._colors.secondary_text)
            painter.setFont(scaled_font(9))
            painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, self._translator.t("pattern.none"))
            return

        gains = [gain for _, gain in points]
        scale = PatternScale.from_gains(
            self._scale_mode,
            gains,
            self._scale_floor_db,
        )

        center = QPointF(rect.center().x(), rect.center().y() + 8.0)
        radius = min(rect.width() * 0.36, rect.height() * 0.42)
        if radius < 30.0:
            return

        painter.setFont(scaled_font(8))
        painter.setPen(QPen(self._colors.light_line, 1.0))
        if scale.is_fixed:
            for tick in scale.tick_values():
                ratio = scale.fraction(scale.maximum_db + tick)
                if ratio <= 0.0:
                    continue
                painter.drawEllipse(center, radius * ratio, radius * ratio)
                if radius >= 80.0:
                    painter.setPen(self._colors.secondary_text)
                    painter.setFont(scaled_font(7))
                    painter.drawText(
                        QRectF(
                            center.x() + radius * ratio - 58.0,
                            center.y() - 16.0,
                            54.0,
                            12.0,
                        ),
                        Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
                        f"{tick:g} dB",
                    )
                    painter.setPen(QPen(self._colors.light_line, 1.0))
                    painter.setFont(scaled_font(8))
        else:
            for step in range(4):
                ratio = (step + 1) / 4.0
                ring = radius * ratio
                painter.drawEllipse(center, ring, ring)
        painter.setPen(QPen(self._colors.light_line, 1.0, Qt.PenStyle.DashLine))
        for angle_deg in range(0, 360, 30):
            angle = math.radians(angle_deg)
            end = QPointF(
                center.x() + math.sin(angle) * radius,
                center.y() - math.cos(angle) * radius,
            )
            painter.drawLine(center, end)
            label = QPointF(
                center.x() + math.sin(angle) * (radius + 15.0),
                center.y() - math.cos(angle) * (radius + 15.0),
            )
            self._draw_label(painter, label, f"{angle_deg}°")

        mirror = self._mirror and max(theta for theta, _ in points) <= 180.0
        if mirror:
            mirrored = [(-theta, gain) for theta, gain in points if theta > 0.0]
            points = sorted([*points, *mirrored], key=lambda item: item[0])

        def to_xy(theta_deg: float, gain: float) -> QPointF:
            distance = radius * scale.fraction(gain)
            angle = math.radians(theta_deg)
            return QPointF(
                center.x() + math.sin(angle) * distance,
                center.y() - math.cos(angle) * distance,
            )

        polygon = QPolygonF([to_xy(theta, gain) for theta, gain in points])
        painter.setPen(QPen(self._colors.pattern, 2.0))
        if self._closed:
            painter.setBrush(
                QColor(
                    self._colors.pattern.red(),
                    self._colors.pattern.green(),
                    self._colors.pattern.blue(),
                    35,
                )
            )
            painter.drawPolygon(polygon)
            painter.setBrush(Qt.BrushStyle.NoBrush)
        else:
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawPolyline(polygon)

        if self._antenna_azimuth is not None:
            antenna_angle = math.radians(self._antenna_azimuth)
            length = radius * 0.72
            start = QPointF(
                center.x() - math.sin(antenna_angle) * length,
                center.y() + math.cos(antenna_angle) * length,
            )
            end = QPointF(
                center.x() + math.sin(antenna_angle) * length,
                center.y() - math.cos(antenna_angle) * length,
            )
            painter.setPen(QPen(self._colors.text, 2.0, Qt.PenStyle.DashLine))
            painter.drawLine(start, end)
            label_center = QPointF(
                center.x() + math.sin(antenna_angle) * length * 0.48 + 12.0,
                center.y() - math.cos(antenna_angle) * length * 0.48 - 12.0,
            )
            self._draw_label(
                painter,
                label_center,
                self._translator.t("pattern.antenna"),
                color=self._colors.text,
            )
        elif self._antenna_vertical:
            painter.setPen(QPen(self._colors.text, 1.5))
            painter.setBrush(self._colors.text)
            painter.drawEllipse(center, 3.0, 3.0)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            self._draw_label(
                painter,
                QPointF(center.x() + 14.0, center.y() - 10.0),
                self._translator.t("pattern.antenna"),
                color=self._colors.text,
            )

        best_theta, best_gain = max(points, key=lambda item: item[1])
        best = to_xy(best_theta, best_gain)
        painter.setPen(QPen(self._colors.feed, 2.0))
        painter.setBrush(self._colors.feed)
        painter.drawEllipse(best, 4.0, 4.0)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        self._draw_label(
            painter,
            QPointF(best.x() + 18.0, best.y() - 10.0),
            f"{best_gain:.2f} dBi",
            color=self._colors.feed,
        )

        painter.setPen(self._colors.secondary_text)
        painter.setFont(scaled_font(8))
        title = self._title or self._translator.t("pattern.polar")
        if self._cut_phi is not None:
            title = f"{title} · {self._cut_symbol}={self._cut_phi:g}°"
        painter.drawText(
            QRectF(rect.left() + 14.0, rect.top() + 8.0, rect.width() - 28.0, 18.0),
            title,
        )
        footer = self._translator.t(
            "pattern.polar_scale",
            metric=self._metric_label,
            scale=self._scale_caption(scale),
        )
        painter.drawText(
            QRectF(rect.left() + 14.0, rect.bottom() - 22.0, rect.width() - 28.0, 16.0),
            painter.fontMetrics().elidedText(
                footer,
                Qt.TextElideMode.ElideRight,
                max(int(rect.width()) - 28, 0),
            ),
        )

    def _draw_label(
        self,
        painter: QPainter,
        center: QPointF,
        text: str,
        *,
        color: QColor | None = None,
    ) -> None:
        font = scaled_font(7)
        painter.setFont(font)
        metrics = painter.fontMetrics()
        width = metrics.horizontalAdvance(text) + 6.0
        rect = QRectF(center.x() - width / 2.0, center.y() - 8.0, width, 16.0)
        painter.fillRect(rect, self._colors.background)
        painter.setPen(color or self._colors.secondary_text)
        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, text)
