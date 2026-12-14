# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Cobweb report builders, kept out of the shared report functions."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from ..domain.antennas.cobweb import CobwebParameters
from ..domain.antennas.transformer import format_impedance_ratio
from ..presentation.units import DisplayUnits
from .formatting import format_length, ground_text, render_note
from .localization import Labeler, identity_labeler


@dataclass(frozen=True, slots=True)
class CobwebConstructionSection:
    """The Cobweb rows and note for a construction sheet."""

    feed_rows: str
    construction_note: str


def cobweb_summary_rows(
    parameters: CobwebParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    """Return the design-summary rows for a Cobweb."""

    tr = labeler or identity_labeler
    rows: list[tuple[str, str]] = [
        ("Type", "Cobweb"),
        ("Bands", ", ".join(band.name for band in parameters.bands)),
        (
            "Conductor per band",
            " / ".join(
                format_length(band.total_length_m, display_units) for band in parameters.bands
            ),
        ),
        (
            "Total element conductor",
            format_length(parameters.element_conductor_length_m, display_units),
        ),
        (
            "Feed harness conductor",
            format_length(parameters.feed_network_conductor_length_m, display_units),
        ),
        (
            "Total conductor",
            format_length(parameters.total_conductor_length_m, display_units),
        ),
        ("Feed transformer", format_impedance_ratio(parameters.transformer_ratio)),
        ("Electrical length scale", f"{parameters.electrical_length_scale:g}"),
        ("Feed offset", format_length(parameters.feed_offset_m, display_units)),
        ("Wire height", format_length(parameters.height_m, display_units)),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    ]
    for band in parameters.bands:
        rows.append(
            (
                "Band side / corner / tip gap",
                tr(
                    "{band}: {side} / {corner} / {gap}",
                    band=band.name,
                    side=format_length(
                        band.side_m(parameters.minimum_tip_gap_m),
                        display_units,
                    ),
                    corner=format_length(band.center_to_corner_m, display_units),
                    gap=format_length(
                        band.tip_gap_m(parameters.minimum_tip_gap_m),
                        display_units,
                    ),
                ),
            )
        )
    return tuple(rows)


def cobweb_construction_section(
    parameters: CobwebParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> CobwebConstructionSection:
    """Return the Cobweb feed rows and construction note."""

    band_rows = "".join(
        (
            "<tr><th>{name} frequency</th><td>{frequency:.6f} MHz</td></tr>"
            "<tr><th>{name} half-length per side</th><td>{half}</td></tr>"
            "<tr><th>{name} corner radius</th><td>{corner}</td></tr>"
            "<tr><th>{name} square side</th><td>{side}</td></tr>"
            "<tr><th>{name} tip gap</th><td>{gap}</td></tr>"
        ).format(
            name=escape(band.name),
            frequency=band.frequency_hz / 1e6,
            half=format_length(band.half_length_m, display_units),
            corner=format_length(band.center_to_corner_m, display_units),
            side=format_length(
                band.side_m(parameters.minimum_tip_gap_m),
                display_units,
            ),
            gap=format_length(
                band.tip_gap_m(parameters.minimum_tip_gap_m),
                display_units,
            ),
        )
        for band in parameters.bands
    )
    element_conductor = format_length(
        parameters.element_conductor_length_m,
        display_units,
    )
    harness_conductor = format_length(
        parameters.feed_network_conductor_length_m,
        display_units,
    )
    total_conductor = format_length(
        parameters.total_conductor_length_m,
        display_units,
    )
    transformer = format_impedance_ratio(parameters.transformer_ratio)
    feed_offset = format_length(parameters.feed_offset_m, display_units)
    wire_height = format_length(feed_height_m, display_units)
    feed_rows = f"""
{band_rows}
<tr><th>Total element conductor</th><td>{element_conductor}</td></tr>
<tr><th>Feed harness conductor</th><td>{harness_conductor}</td></tr>
<tr><th>Total conductor</th><td>{total_conductor}</td></tr>
<tr><th>Feed transformer</th><td>{transformer} ideal</td></tr>
<tr><th>Electrical length scale</th><td>{parameters.electrical_length_scale:g}</td></tr>
<tr><th>Feed offset from center</th><td>{feed_offset}</td></tr>
<tr><th>Wire height above ground</th><td>{wire_height}</td></tr>
"""
    construction_note = render_note(
        tr,
        "Build {count} nested square dipoles from the per-band wire lengths. "
        "Each band is open at the left side center and fed at the right side "
        "center. Join the five feedpoints to the common harness at {offset} "
        "from the center and use an ideal {ratio}:1 transformer. The harness "
        "and its short taps are an installation approximation, not part of "
        "the published element lengths. Keep the frame corners on the stated "
        "corner radius and verify the tip gap before cutting.",
        display_units=display_units,
        count=len(parameters.bands),
        offset=parameters.feed_offset_m,
        ratio=format_impedance_ratio(parameters.transformer_ratio),
    )
    return CobwebConstructionSection(
        feed_rows=feed_rows,
        construction_note=construction_note,
    )
