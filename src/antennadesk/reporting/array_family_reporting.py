# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Report builders for log-periodic, discone, and phased-vertical arrays."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from ..domain.antennas.discone import DisconeParameters
from ..domain.antennas.log_periodic import LogPeriodicParameters
from ..domain.antennas.phased_vertical import PhasedVerticalParameters
from ..presentation.units import DisplayUnits
from .formatting import format_length, ground_text, render_note
from .localization import Labeler


@dataclass(frozen=True, slots=True)
class ArrayConstructionSection:
    """The rows and note for one array construction sheet."""

    feed_rows: str
    construction_note: str


def _row(label: str, value: str) -> str:
    return f"<tr><th>{label}</th><td>{value}</td></tr>"


def discone_summary_rows(
    parameters: DisconeParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    return (
        ("Type", parameters.template_name),
        ("Radial wires", str(parameters.wire_count)),
        ("Cone height", format_length(parameters.cone_height_m, display_units)),
        ("Cone base radius", format_length(parameters.cone_radius_m, display_units)),
        ("Disc radius", format_length(parameters.disc_radius_m, display_units)),
        ("Base height", format_length(parameters.base_height_m, display_units)),
        ("Feed gap", format_length(parameters.disc_gap_m, display_units)),
        ("Top height", format_length(parameters.top_height_m, display_units)),
        ("Feed", "across the apex gap"),
        (
            "Total conductor",
            format_length(parameters.total_conductor_length_m, display_units),
        ),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    )


def discone_construction_section(
    parameters: DisconeParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> ArrayConstructionSection:
    feed_rows = "\n".join(
        (
            _row("Type", escape(tr(parameters.template_name))),
            _row("Radial wires", str(parameters.wire_count)),
            _row("Cone height", format_length(parameters.cone_height_m, display_units)),
            _row(
                "Cone base radius",
                format_length(parameters.cone_radius_m, display_units),
            ),
            _row("Disc radius", format_length(parameters.disc_radius_m, display_units)),
            _row("Base height", format_length(parameters.base_height_m, display_units)),
            _row(
                "Feed height above ground",
                format_length(parameters.feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Build {count} cone wires from the apex at {apex} m down to a base ring "
        "of {radius} m radius at {base} m. Add {count} disc wires of {disc} m "
        "above the apex with a {gap} m feed gap. Feed across that gap. The cone "
        "and disc are wire approximations; the coax, mast, and solid surfaces "
        "are not modeled.",
        display_units=display_units,
        count=parameters.wire_count,
        apex=f"{parameters.apex_height_m:.4f}",
        radius=f"{parameters.cone_radius_m:.4f}",
        base=f"{parameters.base_height_m:.4f}",
        disc=f"{parameters.disc_radius_m:.4f}",
        gap=f"{parameters.disc_gap_m:.4f}",
    )
    return ArrayConstructionSection(feed_rows, construction_note)


def log_periodic_summary_rows(
    parameters: LogPeriodicParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    return (
        ("Type", parameters.template_name),
        ("Elements", str(parameters.element_count)),
        (
            "Band",
            f"{parameters.frequency_low_hz / 1e6:.3f}-{parameters.frequency_high_hz / 1e6:.3f} MHz",
        ),
        (
            "Longest element",
            format_length(parameters.longest_element_length_m, display_units),
        ),
        (
            "Shortest element",
            format_length(parameters.shortest_element_length_m, display_units),
        ),
        ("Tau", f"{parameters.tau:.4f}"),
        ("Sigma", f"{parameters.sigma:.4f}"),
        ("Boom length", format_length(parameters.boom_length_m, display_units)),
        ("Phase line Z0", f"{parameters.phase_line_impedance_ohm:.1f} Ω"),
        (
            "Phase line velocity factor",
            f"{parameters.phase_line_velocity_factor:.3f}",
        ),
        ("Feed transformer", f"{parameters.feed_transformer_ratio:.1f}:1"),
        ("Height", format_length(parameters.height_m, display_units)),
        ("Feed", "front element center"),
        (
            "Total conductor",
            format_length(parameters.total_conductor_length_m, display_units),
        ),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    )


def log_periodic_construction_section(
    parameters: LogPeriodicParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> ArrayConstructionSection:
    feed_rows = "\n".join(
        (
            _row("Type", escape(tr(parameters.template_name))),
            _row("Elements", str(parameters.element_count)),
            _row(
                "Band",
                f"{parameters.frequency_low_hz / 1e6:.3f}-"
                f"{parameters.frequency_high_hz / 1e6:.3f} MHz",
            ),
            _row(
                "Longest element",
                format_length(parameters.longest_element_length_m, display_units),
            ),
            _row(
                "Shortest element",
                format_length(parameters.shortest_element_length_m, display_units),
            ),
            _row("Tau", f"{parameters.tau:.4f}"),
            _row("Sigma", f"{parameters.sigma:.4f}"),
            _row("Boom length", format_length(parameters.boom_length_m, display_units)),
            _row("Phase-line Z0", f"{parameters.phase_line_impedance_ohm:.1f} Ω"),
            _row(
                "Phase-line velocity factor",
                f"{parameters.phase_line_velocity_factor:.3f}",
            ),
            _row(
                "Feed transformer",
                f"{parameters.feed_transformer_ratio:.1f}:1",
            ),
            _row("Height", format_length(parameters.height_m, display_units)),
        )
    )
    construction_note = render_note(
        tr,
        "Cut {count} straight elements with the longest at {longest} m and "
        "the shortest at {shortest} m. Space them along the boom using the "
        "generated schedule, with the rear element at the back. Run the "
        "transposed phase line between adjacent element centers with a "
        "crossover between each pair; short the rear element center and feed "
        "the front element center through the {ratio}:1 transformer. The "
        "phase line is an ideal lossless two-port; the balun, feed-line loss, "
        "rear stub, boom, mast, and construction tolerances are not modeled.",
        display_units=display_units,
        count=parameters.element_count,
        longest=f"{parameters.longest_element_length_m:.4f}",
        shortest=f"{parameters.shortest_element_length_m:.4f}",
        ratio=f"{parameters.feed_transformer_ratio:.1f}",
    )
    return ArrayConstructionSection(feed_rows, construction_note)


def phased_vertical_summary_rows(
    parameters: PhasedVerticalParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    return (
        ("Type", parameters.template_name),
        ("Verticals", str(parameters.element_count)),
        ("Element spacing", format_length(parameters.spacing_m, display_units)),
        ("Vertical element length", format_length(parameters.height_m, display_units)),
        ("Base height", format_length(parameters.base_height_m, display_units)),
        ("Phase step", f"{parameters.phase_step_deg:.1f}°"),
        ("Amplitude taper", f"{parameters.amplitude_taper * 100.0:.0f}%"),
        ("Radials per element", str(parameters.radial_count)),
        ("Radial length", format_length(parameters.radial_length_m, display_units)),
        (
            "Total conductor",
            format_length(parameters.total_conductor_length_m, display_units),
        ),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Feed", "first vertical (primary)"),
        ("Ground", ground_text(parameters.ground, labeler)),
    )


def phased_vertical_construction_section(
    parameters: PhasedVerticalParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> ArrayConstructionSection:
    feed_rows = "\n".join(
        (
            _row("Type", escape(tr(parameters.template_name))),
            _row("Verticals", str(parameters.element_count)),
            _row(
                "Element spacing",
                format_length(parameters.spacing_m, display_units),
            ),
            _row(
                "Vertical element length",
                format_length(parameters.height_m, display_units),
            ),
            _row("Base height", format_length(parameters.base_height_m, display_units)),
            _row("Phase step", f"{parameters.phase_step_deg:.1f}°"),
            _row("Amplitude taper", f"{parameters.amplitude_taper * 100.0:.0f}%"),
            _row("Radials per element", str(parameters.radial_count)),
            _row(
                "Radial length",
                format_length(parameters.radial_length_m, display_units),
            ),
            _row(
                "Total conductor",
                format_length(parameters.total_conductor_length_m, display_units),
            ),
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Build {count} vertical radiators of {length} m, spaced {spacing} m "
        "along one line, with their bases at {base} m above ground. Fit "
        "{radials} radials of {radial_length} m to each base. Drive the first "
        "vertical as the primary feed and the remaining verticals with the "
        "listed phase and amplitude steps. The combining network is ideal and "
        "is not included; use an explicit feed network and verify the match.",
        display_units=display_units,
        count=parameters.element_count,
        length=f"{parameters.height_m:.4f}",
        spacing=f"{parameters.spacing_m:.4f}",
        base=f"{parameters.base_height_m:.4f}",
        radials=parameters.radial_count,
        radial_length=f"{parameters.radial_length_m:.4f}",
    )
    return ArrayConstructionSection(feed_rows, construction_note)
