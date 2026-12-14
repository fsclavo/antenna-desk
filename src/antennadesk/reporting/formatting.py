# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Shared, Qt-free formatting helpers for report row and note builders."""

from __future__ import annotations

import re

from ..domain.environment.ground import GroundModel
from ..presentation.units import DisplayUnits
from .localization import Labeler


def ground_text(ground: GroundModel, labeler: Labeler | None = None) -> str:
    """Return the shared ground description for a report row."""

    tr = labeler or (lambda text, **values: text.format(**values) if values else text)
    kind = tr(ground.kind.value)
    if ground.relative_permittivity is not None and ground.conductivity_s_per_m is not None:
        return tr(
            "{kind} (eps_r={permittivity:g}, sigma={conductivity:g} S/m)",
            kind=kind,
            permittivity=ground.relative_permittivity,
            conductivity=ground.conductivity_s_per_m,
        )
    return kind


def format_length(
    value_m: float,
    display_units: DisplayUnits | None,
    *,
    decimals: int = 4,
) -> str:
    """Format a length using the report's display-unit policy."""

    if display_units is None:
        return f"{value_m:.{decimals}f} m"
    return display_units.format_length(value_m, trim=False)


def render_note(
    labeler: Labeler,
    template: str,
    *,
    display_units: DisplayUnits | None = None,
    **values: object,
) -> str:
    """Render one localized construction paragraph."""

    if display_units is None:
        return f"<p>{labeler(template, **values)}</p>"
    names = re.findall(r"\{(\w+)(?::[^}]*)?\} m", template)
    lengths: list[float] = []
    for name in names:
        raw = values.get(name)
        try:
            lengths.append(float(raw))  # type: ignore[arg-type]
        except (TypeError, ValueError):
            continue
    if not lengths:
        return f"<p>{labeler(template, **values)}</p>"
    unit = display_units.unit_for(max(lengths))
    factor = display_units.meters_per_unit(unit)
    decimals = display_units.decimals_for(unit)
    converted = dict(values)
    for name in names:
        raw = values.get(name)
        try:
            meters = float(raw)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            continue
        converted[name] = f"{meters / factor:.{decimals}f}"
    text = labeler(template, **converted).replace(" m", f" {unit}")
    return f"<p>{text}</p>"
