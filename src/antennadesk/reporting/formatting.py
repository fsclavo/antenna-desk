# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Shared, Qt-free formatting helpers for report row and note builders."""

from __future__ import annotations

import re
from collections.abc import Iterable
from typing import cast

from ..domain.environment.ground import GroundModel
from ..presentation.units import DisplayUnits, LengthUnit
from .localization import Labeler

_LENGTH_PLACEHOLDER = re.compile(r"\{(\w+)(?::([^}]*))?\} m")
_FORMATTED_LENGTH = re.compile(r"^\s*(?P<value>[-+]?\d+(?:\.\d+)?)\s*(?P<unit>mm|cm|m|in|ft)?\s*$")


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


def format_lengths(
    values_m: Iterable[float],
    display_units: DisplayUnits | None,
    *,
    unit: LengthUnit | None = None,
    separator: str = ", ",
) -> str:
    """Format a length list with one unit per list, never per item.

    Construction notes and report rows that list several lengths share one
    unit so a reader does not have to compare centimetres with metres in the
    same value. Canonical callers keep the historical four-decimal metres.
    """

    values = tuple(float(value) for value in values_m)
    if display_units is None:
        return separator.join(f"{value:.4f} m" for value in values)
    resolved = unit or display_units.table_unit(values)
    return separator.join(
        display_units.format_length(value, unit=resolved, trim=False) for value in values
    )


def _meters_from_note_value(value: object) -> float | None:
    """Return canonical metres for a raw or already-formatted note value."""

    if isinstance(value, bool):
        return None
    if isinstance(value, int | float):
        return float(value)
    if not isinstance(value, str):
        return None
    match = _FORMATTED_LENGTH.match(value)
    if match is None:
        return None
    number = float(match.group("value"))
    unit = cast(LengthUnit, match.group("unit") or "m")
    return number * DisplayUnits.meters_per_unit(unit)


def render_note(
    labeler: Labeler,
    template: str,
    *,
    display_units: DisplayUnits | None = None,
    **values: object,
) -> str:
    """Render one localized construction paragraph.

    Length placeholders are recognized only when the source template writes
    the canonical ``m`` suffix, for example ``{length:.4f} m``. Values may be
    raw floats or already-formatted numeric strings, because several family
    builders pass preformatted values. Only those placeholder units are
    replaced; engineering reference units such as ``dB/100 m`` are untouched.
    """

    if display_units is None:
        return f"<p>{labeler(template, **values)}</p>"
    lengths: list[tuple[str, str | None, object, float]] = []
    for match in _LENGTH_PLACEHOLDER.finditer(template):
        name = match.group(1)
        raw = values.get(name)
        meters = _meters_from_note_value(raw)
        if meters is None:
            continue
        lengths.append((name, match.group(2), raw, meters))
    if not lengths:
        return f"<p>{labeler(template, **values)}</p>"
    unit = display_units.unit_for(max(abs(meters) for _, _, _, meters in lengths))
    factor = display_units.meters_per_unit(unit)
    decimals = display_units.decimals_for(unit)
    text = labeler(template, **values)
    for _name, spec, raw, meters in lengths:
        original = format(raw, spec) if spec else format(raw, "")
        converted = f"{meters / factor:.{decimals}f}"
        text = text.replace(f"{original} m", f"{converted} {unit}")
    return f"<p>{text}</p>"
