# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Union-derived geometry scene matrix for every antenna parameter type."""

from __future__ import annotations

import math
from typing import get_args

from antennadesk.domain.antennas.design import AntennaDesignParameters, antenna_type_for
from antennadesk.ui.geometry.builder import build_scene, type_label
from antennadesk.ui.geometry.views import recommended_view
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem
from support.family_factories import PARAMETER_FACTORIES

TRANSLATOR = Translator(Language.ENGLISH)
PARAMETER_TYPES = get_args(AntennaDesignParameters)


def test_every_parameter_type_builds_a_canonical_scene() -> None:
    for parameter_type in PARAMETER_TYPES:
        parameters = PARAMETER_FACTORIES[parameter_type]()
        model = parameters.to_antenna(name=parameter_type.__name__)
        antenna_type = antenna_type_for(parameters)
        label = parameter_type.__name__

        scene = build_scene(
            model,
            antenna_type=antenna_type,
            parameters=parameters,
            display_name=None,
            mode=recommended_view(model),
            translator=TRANSLATOR,
            unit_system=UnitSystem.METRIC,
        )

        assert scene.polylines, f"{label}: empty scene"
        assert scene.summary, f"{label}: empty scene summary"
        assert any(marker.kind == "feed" for marker in scene.markers), (
            f"{label}: missing feed marker"
        )
        assert type_label(TRANSLATOR, antenna_type, parameters) in scene.summary, (
            f"{label}: scene summary does not name the family"
        )
        for polyline in scene.polylines:
            assert len(polyline.points) >= 2, f"{label}: degenerate polyline"
            assert all(
                math.isfinite(point.x_m) and math.isfinite(point.y_m) for point in polyline.points
            ), f"{label}: non-finite scene point"
