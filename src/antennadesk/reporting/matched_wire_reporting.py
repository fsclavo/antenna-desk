# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Report builders for matched and loaded wire families."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from ..domain.antennas.fan_dipole import FanDipoleParameters
from ..domain.antennas.loaded_dipole import LoadedDipoleParameters
from ..domain.antennas.transmission_line_doublet import (
    TransmissionLineDoubletParameters,
)
from ..domain.antennas.zepp import (
    ZeppParameters,
    parallel_wire_impedance_ohm,
)
from ..presentation.units import DisplayUnits
from .formatting import format_length, format_lengths, ground_text, render_note
from .localization import Labeler


@dataclass(frozen=True, slots=True)
class MatchedWireConstructionSection:
    """The rows and note for one matched/loaded wire construction sheet."""

    feed_rows: str
    construction_note: str


def _row(label: str, value: str) -> str:
    return f"<tr><th>{label}</th><td>{value}</td></tr>"


def loaded_dipole_summary_rows(
    parameters: LoadedDipoleParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    state = (
        "links open"
        if parameters.link_open
        else (
            f"loaded, {parameters.loading_coil_inductance_h * 1e6:.3f} µH"
            if parameters.coil_active
            else "no loading coils"
        )
    )
    return (
        ("Type", parameters.template_name),
        ("Active length", format_length(parameters.active_length_m, display_units)),
        ("Full length", format_length(parameters.total_length_m, display_units)),
        ("Link offset", format_length(parameters.link_offset_m, display_units)),
        ("State", state),
        ("Coil Q", "—" if parameters.coil_q is None else f"{parameters.coil_q:.1f}"),
        ("Height", format_length(parameters.height_m, display_units)),
        ("Orientation", parameters.orientation.value),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    )


def loaded_dipole_construction_section(
    parameters: LoadedDipoleParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> MatchedWireConstructionSection:
    coil_note = (
        tr(
            "Fit two {inductance:.3f} µH loading coils at {offset} either "
            "side of the feed; each coil has {resistance:.3f} Ω series "
            "resistance.",
            inductance=parameters.loading_coil_inductance_h * 1e6,
            offset=format_length(parameters.link_offset_m, display_units),
            resistance=parameters.loading_coil_resistance_ohm,
        )
        if parameters.coil_active
        else (
            tr("Leave the links open and use only the center section.")
            if parameters.link_open
            else tr("No loading coils are fitted.")
        )
    )
    feed_rows = f"""
<tr><th>Type</th><td>{escape(tr(parameters.template_name))}</td></tr>
<tr><th>Active length</th><td>{format_length(parameters.active_length_m, display_units)}</td></tr>
<tr><th>Full length</th><td>{format_length(parameters.total_length_m, display_units)}</td></tr>
<tr><th>Link offset</th><td>{format_length(parameters.link_offset_m, display_units)}</td></tr>
<tr><th>Height</th><td>{format_length(parameters.height_m, display_units)}</td></tr>
<tr><th>Feed height above ground</th><td>{format_length(feed_height_m, display_units)}</td></tr>
"""
    construction_note = render_note(
        tr,
        "Cut the full {total} m wire and mark the link positions at {offset} m "
        "either side of the center. Feed the center. {coil_note} The coil "
        "model is an ideal series R-L load; tune it for the installed height "
        "and ground.",
        display_units=display_units,
        total=f"{parameters.total_length_m:.4f}",
        offset=f"{parameters.link_offset_m:.4f}",
        coil_note=coil_note,
    )
    return MatchedWireConstructionSection(feed_rows, construction_note)


def fan_dipole_summary_rows(
    parameters: FanDipoleParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    return (
        ("Type", "fan dipole"),
        ("Pairs", str(len(parameters.elements))),
        (
            "Element lengths",
            ", ".join(
                format_length(element.length_m, display_units) for element in parameters.elements
            ),
        ),
        (
            "Included angles",
            ", ".join(f"{element.included_angle_deg:.1f}°" for element in parameters.elements),
        ),
        (
            "End heights",
            ", ".join(
                format_length(parameters.element_end_height_m(element), display_units)
                for element in parameters.elements
            ),
        ),
        ("Apex height", format_length(parameters.apex_height_m, display_units)),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    )


def fan_dipole_construction_section(
    parameters: FanDipoleParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> MatchedWireConstructionSection:
    lengths = format_lengths(
        (element.length_m for element in parameters.elements),
        display_units,
    )
    angles = ", ".join(f"{element.included_angle_deg:.1f}°" for element in parameters.elements)
    end_heights = format_lengths(
        (parameters.element_end_height_m(element) for element in parameters.elements),
        display_units,
    )
    feed_rows = f"""
<tr><th>Pairs</th><td>{len(parameters.elements)}</td></tr>
<tr><th>Element lengths</th><td>{escape(lengths)}</td></tr>
<tr><th>Included angles</th><td>{escape(angles)}</td></tr>
<tr><th>End heights</th><td>{escape(end_heights)}</td></tr>
<tr><th>Apex height</th><td>{format_length(parameters.apex_height_m, display_units)}</td></tr>
<tr><th>Feed height above ground</th><td>{format_length(feed_height_m, display_units)}</td></tr>
"""
    construction_note = render_note(
        tr,
        "Cut {count} dipole pairs with lengths {lengths} at included angles "
        "{angles}. Join all pairs at the common apex and feed there. The ends "
        "sit at {end_heights} above ground.",
        display_units=display_units,
        count=len(parameters.elements),
        lengths=escape(lengths),
        angles=escape(angles),
        end_heights=escape(end_heights),
    )
    return MatchedWireConstructionSection(feed_rows, construction_note)


def transmission_line_doublet_summary_rows(
    parameters: TransmissionLineDoubletParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    return (
        ("Type", parameters.template_name),
        (
            "Dipole length",
            format_length(parameters.dipole_total_length_m, display_units),
        ),
        ("Height", format_length(parameters.height_m, display_units)),
        ("Feed height", format_length(parameters.feed_height_m, display_units)),
        (
            "Matching line",
            f"{parameters.line_impedance_ohm:g} Ω, "
            f"{format_length(parameters.line_length_m, display_units)}, "
            f"vf={parameters.line_velocity_factor:.3f}",
        ),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    )


def transmission_line_doublet_construction_section(
    parameters: TransmissionLineDoubletParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> MatchedWireConstructionSection:
    matching_line = (
        f"{parameters.line_impedance_ohm:g} Ω, "
        f"{format_length(parameters.line_length_m, display_units)}, "
        f"vf={parameters.line_velocity_factor:.3f}"
    )
    feed_rows = "\n".join(
        (
            _row("Type", escape(tr(parameters.template_name))),
            _row(
                "Dipole length",
                format_length(parameters.dipole_total_length_m, display_units),
            ),
            _row("Height", format_length(parameters.height_m, display_units)),
            _row("Matching line", matching_line),
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Cut one dipole conductor to {length} m and install it at {height} m. "
        "Add a short source stub at the center and a {line_length} m, "
        "{impedance} Ω matching line. The line velocity factor is {velocity}; "
        "the published dimensions are starting points.",
        display_units=display_units,
        length=f"{parameters.dipole_total_length_m:.4f}",
        height=f"{parameters.height_m:.4f}",
        line_length=f"{parameters.line_length_m:.4f}",
        impedance=parameters.line_impedance_ohm,
        velocity=parameters.line_velocity_factor,
    )
    return MatchedWireConstructionSection(feed_rows, construction_note)


def zepp_summary_rows(
    parameters: ZeppParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    impedance = parallel_wire_impedance_ohm(
        parameters.spacing_m,
        parameters.wire_radius_m,
    )
    return (
        ("Type", "Zepp"),
        ("Radiator length", format_length(parameters.radiator_length_m, display_units)),
        (
            "Matching section",
            format_length(parameters.matching_section_length_m, display_units),
        ),
        ("Spacing", format_length(parameters.spacing_m, display_units)),
        ("Base height", format_length(parameters.base_height_m, display_units)),
        (
            "Radiator height",
            format_length(
                parameters.base_height_m + parameters.matching_section_length_m,
                display_units,
            ),
        ),
        ("Estimated stub impedance", f"{impedance:.1f} Ω"),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    )


def zepp_construction_section(
    parameters: ZeppParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> MatchedWireConstructionSection:
    impedance = parallel_wire_impedance_ohm(
        parameters.spacing_m,
        parameters.wire_radius_m,
    )
    feed_rows = "\n".join(
        (
            _row(
                "Radiator length",
                format_length(parameters.radiator_length_m, display_units),
            ),
            _row(
                "Matching section",
                format_length(parameters.matching_section_length_m, display_units),
            ),
            _row(
                "Conductor spacing",
                format_length(parameters.spacing_m, display_units),
            ),
            _row("Estimated stub impedance", f"{impedance:.1f} Ω"),
            _row(
                "Base height",
                format_length(parameters.base_height_m, display_units),
            ),
            _row(
                "Radiator height",
                format_length(
                    parameters.base_height_m + parameters.matching_section_length_m,
                    display_units,
                ),
            ),
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Cut the radiator to {radiator} m and two matching-stub conductors "
        "to {stub} m, spaced {spacing} m. Join the stub conductors at the "
        "base and feed the center of that connector; leave the antenna end "
        "of the second conductor open. The estimated stub impedance is "
        "{impedance} Ω. The 1:1 common-mode choke is a construction "
        "requirement and is not part of the NEC model.",
        display_units=display_units,
        radiator=f"{parameters.radiator_length_m:.4f}",
        stub=f"{parameters.matching_section_length_m:.4f}",
        spacing=f"{parameters.spacing_m:.4f}",
        impedance=f"{impedance:.1f}",
    )
    return MatchedWireConstructionSection(feed_rows, construction_note)
