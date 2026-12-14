# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Report builders for vertical, inverted-L/V, and Flower Pot families."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from ..domain.antennas.flower_pot import FlowerPotParameters
from ..domain.antennas.inverted_l import InvertedLParameters
from ..domain.antennas.inverted_v import InvertedVParameters
from ..domain.antennas.vertical import VerticalParameters
from ..presentation.units import DisplayUnits
from .formatting import format_length, ground_text, render_note
from .localization import Labeler


@dataclass(frozen=True, slots=True)
class VerticalConstructionSection:
    """The rows and note for one vertical-family construction sheet."""

    feed_rows: str
    construction_note: str


def _row(label: str, value: str) -> str:
    return f"<tr><th>{label}</th><td>{value}</td></tr>"


def vertical_summary_rows(
    parameters: VerticalParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    type_name = "loaded vertical" if parameters.loading_coil_enabled else "vertical"
    if parameters.top_hat_enabled:
        type_name = "top-loaded vertical"
    rows: list[tuple[str, str]] = [
        ("Type", type_name),
        ("Radiator length", format_length(parameters.height_m, display_units)),
        ("Base height", format_length(parameters.base_height_m, display_units)),
        ("Top height", format_length(parameters.top_height_m, display_units)),
        ("Radials", str(parameters.radial_count)),
        ("Radial length", format_length(parameters.radial_length_m, display_units)),
    ]
    if parameters.radial_count > 0:
        rows.extend(
            (
                ("Radial droop", f"{parameters.radial_droop_deg:.1f}°"),
                (
                    "Radial tip height",
                    format_length(parameters.radial_tip_height_m, display_units),
                ),
            )
        )
    if parameters.loading_coil_enabled:
        rows.append(
            (
                "Loading coil",
                f"{parameters.loading_coil_inductance_h * 1e6:.4f} µH at "
                f"{format_length(parameters.loading_coil_offset_m, display_units)}; "
                f"R={parameters.loading_coil_resistance_ohm:g} Ω",
            )
        )
    if parameters.top_hat_enabled:
        rows.extend(
            (
                ("Top hat wires", str(parameters.top_hat_wire_count)),
                (
                    "Top hat radius",
                    format_length(parameters.top_hat_radius_m, display_units),
                ),
            )
        )
    return tuple(rows)


def vertical_construction_section(
    parameters: VerticalParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> VerticalConstructionSection:
    top_hat_rows: list[str] = []
    top_hat_note = ""
    if parameters.top_hat_enabled:
        top_hat_rows = [
            _row("Top hat wires", str(parameters.top_hat_wire_count)),
            _row(
                "Top hat radius",
                format_length(parameters.top_hat_radius_m, display_units),
            ),
        ]
        top_hat_note = tr(
            " Add {count} horizontal top-hat wires of {radius} at the radiator top.",
            count=parameters.top_hat_wire_count,
            radius=format_length(parameters.top_hat_radius_m, display_units),
        )
    radial_droop_rows: list[str] = []
    radial_droop_note = ""
    if parameters.radial_count > 0:
        radial_droop_rows = [
            _row("Radial droop", f"{parameters.radial_droop_deg:.1f}°"),
            _row(
                "Radial tip height",
                format_length(parameters.radial_tip_height_m, display_units),
            ),
        ]
        if parameters.radial_droop_deg > 0.0:
            radial_droop_note = tr(
                " Slope them {droop}° downward; the tips are {tip} above ground.",
                droop=f"{parameters.radial_droop_deg:.1f}",
                tip=format_length(parameters.radial_tip_height_m, display_units),
            )
        else:
            radial_droop_note = tr(" Keep them horizontal at the base plane.")
    feed_rows = "\n".join(
        (
            _row("Radiator length", format_length(parameters.height_m, display_units)),
            _row("Base height", format_length(parameters.base_height_m, display_units)),
            _row("Radials", str(parameters.radial_count)),
            _row(
                "Radial length",
                format_length(parameters.radial_length_m, display_units),
            ),
            *radial_droop_rows,
            *top_hat_rows,
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Install a {length} m vertical radiator with its base {base} m above "
        "ground. Add {radials} radials of {radial_length} m.{radial_droop_note}"
        "{top_hat_note}",
        display_units=display_units,
        length=f"{parameters.height_m:.4f}",
        base=f"{parameters.base_height_m:.4f}",
        radials=parameters.radial_count,
        radial_length=f"{parameters.radial_length_m:.4f}",
        radial_droop_note=radial_droop_note,
        top_hat_note=top_hat_note,
    )
    return VerticalConstructionSection(feed_rows, construction_note)


def inverted_l_summary_rows(
    parameters: InvertedLParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    return (
        ("Type", "inverted L"),
        ("Vertical length", format_length(parameters.vertical_height_m, display_units)),
        ("Horizontal length", format_length(parameters.horizontal_length_m, display_units)),
        ("Total wire length", format_length(parameters.total_length_m, display_units)),
        ("Base height", format_length(parameters.base_height_m, display_units)),
        ("Top height", format_length(parameters.top_height_m, display_units)),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
    )


def inverted_l_construction_section(
    parameters: InvertedLParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> VerticalConstructionSection:
    feed_rows = "\n".join(
        (
            _row(
                "Vertical section",
                format_length(parameters.vertical_height_m, display_units),
            ),
            _row(
                "Horizontal top run",
                format_length(parameters.horizontal_length_m, display_units),
            ),
            _row("Base height", format_length(parameters.base_height_m, display_units)),
            _row("Top height", format_length(parameters.top_height_m, display_units)),
            _row(
                "Total wire length",
                format_length(parameters.total_length_m, display_units),
            ),
            _row("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Cut one conductor to {total} m. Install {vertical} m vertically "
        "with the base {base} m above ground, then run the remaining "
        "{horizontal} m horizontally at {top} m. Feed the base of the "
        "vertical section.",
        display_units=display_units,
        total=f"{parameters.total_length_m:.4f}",
        vertical=f"{parameters.vertical_height_m:.4f}",
        base=f"{parameters.base_height_m:.4f}",
        horizontal=f"{parameters.horizontal_length_m:.4f}",
        top=f"{parameters.top_height_m:.4f}",
    )
    return VerticalConstructionSection(feed_rows, construction_note)


def inverted_v_summary_rows(
    parameters: InvertedVParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    return (
        ("Type", "inverted-V"),
        ("Leg length", format_length(parameters.leg_length_m, display_units)),
        ("Apex height", format_length(parameters.apex_height_m, display_units)),
        ("End height", format_length(parameters.end_height_m, display_units)),
        ("Included angle", f"{parameters.included_angle_deg:.1f}°"),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
    )


def inverted_v_construction_section(
    parameters: InvertedVParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> VerticalConstructionSection:
    feed_rows = "\n".join(
        (
            _row("Leg length", format_length(parameters.leg_length_m, display_units)),
            _row("Apex height", format_length(parameters.apex_height_m, display_units)),
            _row("End height", format_length(parameters.end_height_m, display_units)),
            _row("Included angle", f"{parameters.included_angle_deg:.1f}°"),
        )
    )
    construction_note = render_note(
        tr,
        "Cut two legs of {leg} m and join them at the apex with an included "
        "angle of {angle}°. The apex is {apex} m above ground.",
        display_units=display_units,
        leg=f"{parameters.leg_length_m:.4f}",
        angle=f"{parameters.included_angle_deg:.1f}",
        apex=f"{parameters.apex_height_m:.4f}",
    )
    return VerticalConstructionSection(feed_rows, construction_note)


def flower_pot_summary_rows(
    parameters: FlowerPotParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    return (
        ("Type", "Flower Pot"),
        ("Physical top", format_length(parameters.top_length_m, display_units)),
        ("Physical bottom", format_length(parameters.bottom_length_m, display_units)),
        (
            "Physical total",
            format_length(parameters.physical_total_length_m, display_units),
        ),
        ("Electrical top", format_length(parameters.electrical_top_length_m, display_units)),
        (
            "Electrical bottom",
            format_length(parameters.electrical_bottom_length_m, display_units),
        ),
        (
            "Electrical total",
            format_length(parameters.electrical_total_length_m, display_units),
        ),
        (
            "Construction factor",
            f"{parameters.construction_shortening_factor:g}",
        ),
        ("Electrical model scale", f"{parameters.electrical_length_scale:g}"),
        (
            "Physical feed",
            format_length(parameters.physical_feed_height_m, display_units),
        ),
        ("Choke height", format_length(parameters.choke_height_m, display_units)),
        (
            "Lower cut height",
            format_length(parameters.lower_cut_height_m, display_units),
        ),
        (
            "Junction / NEC source height",
            format_length(parameters.physical_junction_height_m, display_units),
        ),
        (
            "Electrical lower tip",
            format_length(parameters.electrical_lower_tip_m, display_units),
        ),
        ("Choke", "ideal, not modeled"),
        ("Ground", ground_text(parameters.ground, labeler)),
    )


def flower_pot_construction_section(
    parameters: FlowerPotParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> VerticalConstructionSection:
    feed_rows = "\n".join(
        (
            _row(
                "Physical feed height",
                format_length(parameters.physical_feed_height_m, display_units),
            ),
            _row("Choke height", format_length(parameters.choke_height_m, display_units)),
            _row(
                "Lower cut height",
                format_length(parameters.lower_cut_height_m, display_units),
            ),
            _row(
                "Physical bottom cut",
                format_length(parameters.bottom_length_m, display_units),
            ),
            _row(
                "Physical top cut",
                format_length(parameters.top_length_m, display_units),
            ),
            _row(
                "Physical total",
                format_length(parameters.physical_total_length_m, display_units),
            ),
            _row(
                "Junction / NEC source height",
                format_length(parameters.physical_junction_height_m, display_units),
            ),
            _row(
                "Electrical model total",
                format_length(parameters.electrical_total_length_m, display_units),
            ),
            _row(
                "Electrical lower tip",
                format_length(parameters.electrical_lower_tip_m, display_units),
            ),
            _row(
                "Wire schedule",
                escape(tr("scaled electrical model; use the cut list above")),
            ),
            _row("Choke", "ideal, not modeled"),
        )
    )
    construction_note = render_note(
        tr,
        "The physical feed is at the bottom of the {choke} m choke. Above it, "
        "cut {bottom} m of full coax for the lower arm and {top} m of "
        "center-only conductor for the upper arm. The lower cut starts at "
        "{lower_cut} m. The solver uses a 1.087-scaled center-fed equivalent "
        "with its source at the junction, {junction} m above ground, not at "
        "the physical feed; the extra electrical tail is model-only. The "
        "choke is ideal and its impedance is not modeled.",
        display_units=display_units,
        top=f"{parameters.top_length_m:.4f}",
        bottom=f"{parameters.bottom_length_m:.4f}",
        choke=f"{parameters.choke_height_m:.4f}",
        lower_cut=f"{parameters.lower_cut_height_m:.4f}",
        junction=f"{parameters.physical_junction_height_m:.4f}",
    )
    construction_note += render_note(
        tr,
        "Use the published coax and a non-conductive conduit. Leave a drain "
        "path at the lower end, seal the feedpoint, and do not add a separate "
        "balun; the choke is integrated.",
    )
    return VerticalConstructionSection(feed_rows, construction_note)
