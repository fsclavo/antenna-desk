# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""DXF export of projected geometry scenes."""

from __future__ import annotations

import math
from pathlib import Path

import ezdxf
import pytest

from antennadesk.ui.geometry import dxf_export
from antennadesk.ui.geometry.dxf_export import (
    LAYER_DIMENSIONS,
    LAYER_MARKERS,
    LAYER_TEXT,
    LAYER_WIRES,
    _angular_base,
    _linear_base,
    _scene_center,
    _span,
    write_dxf,
)
from antennadesk.ui.geometry.scene import (
    AngularDimension,
    Dimension,
    GeometryScene,
    SceneMarker,
    ScenePoint,
    ScenePolyline,
)


def test_empty_scene_helpers_and_dxf_export(tmp_path: Path) -> None:
    empty = GeometryScene()

    assert _span(empty) == 1.0
    assert _scene_center(empty) == ScenePoint(0.0, 0.0)

    path = tmp_path / "empty.dxf"
    write_dxf(empty, path, "Empty")

    document = ezdxf.readfile(path)
    assert LAYER_WIRES in document.layers
    assert LAYER_MARKERS in document.layers
    assert LAYER_DIMENSIONS in document.layers
    assert LAYER_TEXT in document.layers
    assert list(document.modelspace()) == []


@pytest.mark.parametrize(
    ("side", "expected"),
    [
        ("left", (0.0, 0.0)),
        ("right", (2.0, 0.0)),
        ("above", (1.0, 1.0)),
        ("below", (1.0, -1.0)),
    ],
)
def test_linear_base_explicit_sides(
    side: str,
    expected: tuple[float, float],
) -> None:
    scene = GeometryScene(
        polylines=(ScenePolyline((ScenePoint(-10.0, -10.0), ScenePoint(10.0, -10.0))),)
    )
    dimension = Dimension(
        start=ScenePoint(0.0, 0.0),
        end=ScenePoint(2.0, 0.0),
        text="2.000 m",
        side=side,
    )

    assert _linear_base(dimension, scene, 1.0) == pytest.approx(expected)


def test_linear_base_auto_side_and_degenerate_dimension() -> None:
    above = GeometryScene(
        polylines=(ScenePolyline((ScenePoint(-10.0, 10.0), ScenePoint(10.0, 10.0))),)
    )
    below = GeometryScene(
        polylines=(ScenePolyline((ScenePoint(-10.0, -10.0), ScenePoint(10.0, -10.0))),)
    )
    dimension = Dimension(
        start=ScenePoint(0.0, 0.0),
        end=ScenePoint(2.0, 0.0),
        text="2.000 m",
    )

    assert _linear_base(dimension, above, 1.0) == pytest.approx((1.0, -1.0))
    assert _linear_base(dimension, below, 1.0) == pytest.approx((1.0, 1.0))

    degenerate = Dimension(
        start=ScenePoint(3.0, 4.0),
        end=ScenePoint(3.0, 4.0),
        text="0.000 m",
    )
    assert _linear_base(degenerate, above, 1.0) == pytest.approx((3.0, 4.0))


def test_angular_base_uses_the_smaller_span() -> None:
    center = ScenePoint(0.0, 0.0)
    first = _angular_base(center, ScenePoint(1.0, 0.0), ScenePoint(0.0, 1.0), 10.0)
    wrapped_first = _angular_base(center, ScenePoint(0.0, 1.0), ScenePoint(1.0, 0.0), 10.0)
    triangle = 10.0 * math.sqrt(0.5)

    assert first == pytest.approx((triangle, triangle))
    assert wrapped_first == pytest.approx((triangle, triangle))


def test_write_dxf_includes_wires_markers_dimensions_and_title(tmp_path: Path) -> None:
    scene = GeometryScene(
        polylines=(ScenePolyline((ScenePoint(0.0, 0.0), ScenePoint(10.0, 0.0))),),
        markers=(
            SceneMarker(ScenePoint(5.0, 0.0), "feed", "F"),
            SceneMarker(ScenePoint(0.0, 0.0), "end"),
        ),
        dimensions=(
            Dimension(
                start=ScenePoint(0.0, 0.0),
                end=ScenePoint(10.0, 0.0),
                text="10.000 m",
                side="above",
            ),
        ),
        angular_dimensions=(
            AngularDimension(
                center=ScenePoint(0.0, 0.0),
                first=ScenePoint(1.0, 0.0),
                second=ScenePoint(0.0, 1.0),
                text="90 deg",
            ),
        ),
    )
    path = tmp_path / "scene.dxf"

    write_dxf(scene, path, "Scene title")

    document = ezdxf.readfile(path)
    entities = list(document.modelspace())
    types = [entity.dxftype() for entity in entities]
    texts = [entity.dxf.text for entity in entities if entity.dxftype() == "TEXT"]
    assert types.count("LWPOLYLINE") == 1
    assert types.count("CIRCLE") == 2
    assert types.count("DIMENSION") == 2
    assert "F" in texts
    assert "Scene title" in texts
    assert document.header["$INSUNITS"] == 6


def test_write_dxf_falls_back_to_text_when_dimensions_fail(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    real_new = ezdxf.new

    def new_with_failing_dimensions(*args: object, **kwargs: object) -> object:
        document = real_new(*args, **kwargs)  # type: ignore[arg-type]
        for name, color in (
            (LAYER_WIRES, 5),
            (LAYER_MARKERS, 1),
            (LAYER_DIMENSIONS, 3),
            (LAYER_TEXT, 7),
        ):
            document.layers.add(name, color=color)
        modelspace = document.modelspace()

        class ModelspaceProxy:
            def __getattr__(self, name: str) -> object:
                return getattr(modelspace, name)

            def add_linear_dim(self, *args: object, **kwargs: object) -> None:
                raise RuntimeError("linear dimension failed")

            def add_angular_dim_3p(self, *args: object, **kwargs: object) -> None:
                raise RuntimeError("angular dimension failed")

        proxy_space = ModelspaceProxy()

        class DocumentProxy:
            @property
            def header(self) -> object:
                return document.header

            @property
            def layers(self) -> object:
                return document.layers

            def modelspace(self) -> ModelspaceProxy:
                return proxy_space

            def saveas(self, path: Path) -> None:
                document.saveas(path)

        return DocumentProxy()

    monkeypatch.setattr(dxf_export.ezdxf, "new", new_with_failing_dimensions)
    scene = GeometryScene(
        polylines=(ScenePolyline((ScenePoint(0.0, 0.0), ScenePoint(10.0, 0.0))),),
        dimensions=(Dimension(ScenePoint(0.0, 0.0), ScenePoint(10.0, 0.0), "10.000 m"),),
        angular_dimensions=(
            AngularDimension(
                center=ScenePoint(0.0, 0.0),
                first=ScenePoint(1.0, 0.0),
                second=ScenePoint(0.0, 1.0),
                text="90 deg",
            ),
        ),
    )
    path = tmp_path / "fallback.dxf"

    write_dxf(scene, path, "Fallback")

    document = ezdxf.readfile(path)
    texts = [entity.dxf.text for entity in document.modelspace() if entity.dxftype() == "TEXT"]
    assert "10.000 m" in texts
    assert "90 deg" in texts
    assert "Fallback" in texts
