# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Folded-dipole report builders, kept out of the shared report functions."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from ..domain.antennas.dipole import DipoleOrientation
from ..domain.antennas.folded_dipole import FoldedDipoleParameters
from ..presentation.units import DisplayUnits
from .formatting import format_length, render_note
from .localization import Labeler


@dataclass(frozen=True, slots=True)
class FoldedDipoleConstructionSection:
    """The folded-dipole rows and notes for a construction sheet."""

    feed_rows: str
    construction_note: str


def folded_dipole_summary_rows(
    parameters: FoldedDipoleParameters,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    """Return the design-summary rows for a folded dipole."""

    vertical = parameters.orientation is DipoleOrientation.VERTICAL
    rows: list[tuple[str, str]] = [
        ("Type", "folded dipole (vertical)" if vertical else "folded dipole"),
        ("Orientation", parameters.orientation.value),
        ("Element length", format_length(parameters.total_length_m, display_units)),
        ("Spacing", format_length(parameters.spacing_m, display_units)),
        (
            "Total conductor length",
            format_length(parameters.total_conductor_length_m, display_units),
        ),
        ("Feed transformer", f"{parameters.transformer_ratio:g}:1"),
        (
            "Base height" if vertical else "Height",
            format_length(parameters.height_m, display_units),
        ),
        *(
            [("Top height", format_length(parameters.top_height_m, display_units))]
            if vertical
            else []
        ),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
    ]
    return tuple(rows)


def folded_dipole_construction_section(
    parameters: FoldedDipoleParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> FoldedDipoleConstructionSection:
    """Return the folded-dipole feed rows and construction note."""

    vertical = parameters.orientation is DipoleOrientation.VERTICAL
    height_label = "Base height" if vertical else "Height"
    top_height_row = (
        f"<tr><th>Top height</th><td>"
        f"{format_length(parameters.top_height_m, display_units)}</td></tr>"
        if vertical
        else ""
    )
    feed_rows = "\n".join(
        (
            f"<tr><th>Orientation</th><td>{escape(tr(parameters.orientation.value))}</td></tr>",
            "<tr><th>Driven element length</th><td>"
            f"{format_length(parameters.total_length_m, display_units)}</td></tr>",
            "<tr><th>End connector length</th><td>"
            f"{format_length(parameters.spacing_m, display_units)}</td></tr>",
            f"<tr><th>Feed location</th><td>{escape(tr('center of driven element'))}</td></tr>",
            f"<tr><th>Feed transformer</th><td>{parameters.transformer_ratio:g}:1</td></tr>",
            f"<tr><th>{escape(tr(height_label))}</th><td>"
            f"{format_length(parameters.height_m, display_units)}</td></tr>",
            top_height_row,
            f"<tr><th>Azimuth</th><td>{parameters.azimuth_deg:.1f}°</td></tr>",
            "<tr><th>Feed height above ground</th><td>"
            f"{format_length(feed_height_m, display_units)}</td></tr>",
        )
    )
    if parameters.transformer_ratio == 1.0:
        construction_note = render_note(
            tr,
            "Cut two equal driven elements of {total} m and two end connectors of "
            "{spacing} m. Join them at both ends and feed the center of one "
            "element. The total conductor length is {conductor} m.",
            display_units=display_units,
            total=f"{parameters.total_length_m:.4f}",
            spacing=f"{parameters.spacing_m:.4f}",
            conductor=f"{parameters.total_conductor_length_m:.4f}",
        )
    else:
        construction_note = render_note(
            tr,
            "Cut two equal driven elements of {total} m and two end connectors of "
            "{spacing} m. Join them at both ends and feed the center of one "
            "element through a {ratio}:1 transformer. The total conductor "
            "length is {conductor} m.",
            display_units=display_units,
            total=f"{parameters.total_length_m:.4f}",
            spacing=f"{parameters.spacing_m:.4f}",
            ratio=f"{parameters.transformer_ratio:g}",
            conductor=f"{parameters.total_conductor_length_m:.4f}",
        )
    if vertical:
        construction_note += " " + render_note(
            tr,
            "This is a folded loop in a vertical plane; the two long "
            "conductors stay horizontal. The lower conductor is {base} m above "
            "ground and the upper conductor is {top} m. Azimuth {azimuth}° "
            "rotates the plane.",
            display_units=display_units,
            base=f"{parameters.height_m:.4f}",
            top=f"{parameters.top_height_m:.4f}",
            azimuth=f"{parameters.azimuth_deg:.1f}",
        )
    return FoldedDipoleConstructionSection(
        feed_rows=feed_rows,
        construction_note=construction_note,
    )
