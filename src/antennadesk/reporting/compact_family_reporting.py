# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Report builders for the compact wire, loop, and vertical families."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from ..domain.antennas.beverage import BeverageParameters
from ..domain.antennas.biquad import BiquadParameters
from ..domain.antennas.j_pole import JPoleParameters
from ..domain.antennas.ringo import RingoParameters
from ..domain.antennas.scv import ScvKind, ScvParameters
from ..presentation.units import DisplayUnits
from .formatting import format_length, ground_text, render_note
from .localization import Labeler, identity_labeler


@dataclass(frozen=True, slots=True)
class CompactConstructionSection:
    """The rows and note for one compact-family construction sheet."""

    feed_rows: str
    construction_note: str


def _row(label: str, value: str) -> str:
    return f"<tr><th>{label}</th><td>{value}</td></tr>"


def scv_summary_rows(
    parameters: ScvParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    tr = labeler or identity_labeler
    return (
        ("Type", parameters.template_name.lower()),
        ("Horizontal length", format_length(parameters.horizontal_length_m, display_units)),
        ("Vertical length", format_length(parameters.vertical_height_m, display_units)),
        ("Vertical elements", str(parameters.vertical_count)),
        (
            "Horizontal segment",
            tr(
                "{length} each",
                length=format_length(parameters.horizontal_segment_m, display_units),
            ),
        ),
        ("Base height", format_length(parameters.base_height_m, display_units)),
        ("Top height", format_length(parameters.top_height_m, display_units)),
        ("Feed offset below top", format_length(parameters.feed_offset_m, display_units)),
        ("Total conductor", format_length(parameters.total_conductor_length_m, display_units)),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    )


def scv_construction_section(
    parameters: ScvParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> CompactConstructionSection:
    if parameters.kind is ScvKind.HALF_SQUARE:
        feed_point = tr("the top corner of one outer vertical")
        wire_note = tr(
            "Cut two vertical wires of {height} and one top wire of {horizontal}.",
            height=format_length(parameters.vertical_height_m, display_units),
            horizontal=format_length(parameters.horizontal_length_m, display_units),
        )
    else:
        feed_point = tr("the top junction of the center vertical and the top wires")
        wire_note = tr(
            "Cut three vertical wires of {height} and two top wires of {segment} each.",
            height=format_length(parameters.vertical_height_m, display_units),
            segment=format_length(parameters.horizontal_segment_m, display_units),
        )
    feed_rows = "\n".join(
        (
            _row("Type", escape(tr(parameters.template_name))),
            _row(
                "Horizontal length",
                format_length(parameters.horizontal_length_m, display_units),
            ),
            _row(
                "Horizontal segment",
                escape(
                    tr(
                        "{length} each",
                        length=format_length(
                            parameters.horizontal_segment_m,
                            display_units,
                        ),
                    )
                ),
            ),
            _row(
                "Vertical length",
                format_length(parameters.vertical_height_m, display_units),
            ),
            _row("Vertical elements", str(parameters.vertical_count)),
            _row(
                "Base height",
                format_length(parameters.base_height_m, display_units),
            ),
            _row(
                "Top height",
                format_length(parameters.top_height_m, display_units),
            ),
            _row(
                "Feed offset below top",
                format_length(parameters.feed_offset_m, display_units),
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
        "Build a {kind} with {count} vertical elements joined at the top. "
        "{wire_note} Keep the bottom ends insulated from ground and feed "
        "{feed_point}. The feed is {feed_offset} m below the top junction at "
        "{feed_height} m above ground.",
        display_units=display_units,
        kind=tr(parameters.template_name).lower(),
        count=parameters.vertical_count,
        wire_note=wire_note,
        feed_point=feed_point,
        feed_offset=f"{parameters.feed_offset_m:.4f}",
        feed_height=f"{feed_height_m:.4f}",
    )
    return CompactConstructionSection(feed_rows, construction_note)


def beverage_summary_rows(
    parameters: BeverageParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    tr = labeler or identity_labeler
    termination = (
        tr(
            "{resistance:.1f} Ω to ground",
            resistance=parameters.termination_resistance_ohm,
        )
        if parameters.termination_enabled
        else "disabled"
    )
    return (
        ("Type", "Beverage"),
        ("Length", format_length(parameters.length_m, display_units)),
        ("Height", format_length(parameters.height_m, display_units)),
        ("Termination", termination),
        ("Feed", "near end, ground-referenced stub"),
        ("Feed transformer", f"{parameters.transformer_ratio:.1f}:1"),
        ("Total conductor", format_length(parameters.total_conductor_length_m, display_units)),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    )


def beverage_construction_section(
    parameters: BeverageParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> CompactConstructionSection:
    termination_note = (
        tr(
            "Fit a {resistance:.1f} Ω resistor from the far end to a ground rod.",
            resistance=parameters.termination_resistance_ohm,
        )
        if parameters.termination_enabled
        else tr("Leave the far end open for a bidirectional receiving pattern.")
    )
    termination_row = (
        tr(
            "{resistance:.1f} Ω to ground",
            resistance=parameters.termination_resistance_ohm,
        )
        if parameters.termination_enabled
        else tr("disabled")
    )
    feed_rows = "\n".join(
        (
            _row("Type", escape(tr("Beverage"))),
            _row("Length", format_length(parameters.length_m, display_units)),
            _row("Height", format_length(parameters.height_m, display_units)),
            _row("Termination", termination_row),
            _row(
                escape(tr("Feed transformer")),
                f"{parameters.transformer_ratio:.1f}:1",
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
        "Run one horizontal wire of {length} m at {height} m above ground. "
        "Connect a short vertical feed stub from the near end to ground and "
        "feed it through a {ratio:.1f}:1 transformer. Keep the wire straight. "
        "{termination_note} The one-wavelength starting length, termination "
        "value, and transformer ratio are assumptions; the pattern and "
        "receiving performance are not independently validated.",
        display_units=display_units,
        length=f"{parameters.length_m:.4f}",
        height=f"{parameters.height_m:.4f}",
        ratio=parameters.transformer_ratio,
        termination_note=termination_note,
    )
    return CompactConstructionSection(feed_rows, construction_note)


def biquad_summary_rows(
    parameters: BiquadParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    tr = labeler or identity_labeler
    reflector = (
        tr(
            "{spacing} behind",
            spacing=format_length(parameters.reflector_spacing_m, display_units),
        )
        if parameters.reflector_enabled
        else "disabled"
    )
    return (
        ("Type", parameters.template_name),
        ("Loops", str(parameters.loop_count)),
        ("Loop side", format_length(parameters.loop_side_m, display_units)),
        ("Stack height", format_length(parameters.total_height_m, display_units)),
        ("Base height", format_length(parameters.base_height_m, display_units)),
        ("Top height", format_length(parameters.top_height_m, display_units)),
        ("Feed height", format_length(parameters.feed_height_m, display_units)),
        ("Reflector", reflector),
        ("Total conductor", format_length(parameters.total_conductor_length_m, display_units)),
        ("Feed transformer", f"{parameters.transformer_ratio:g}:1"),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    )


def biquad_construction_section(
    parameters: BiquadParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> CompactConstructionSection:
    reflector_note = (
        tr(
            "A wire reflector sits {spacing} behind the driven plane.",
            spacing=format_length(parameters.reflector_spacing_m, display_units),
        )
        if parameters.reflector_enabled
        else tr("This variant has no reflector.")
    )
    reflector_value = escape(
        tr(
            "{spacing} behind",
            spacing=format_length(parameters.reflector_spacing_m, display_units),
        )
    )
    feed_rows = "\n".join(
        (
            _row("Type", escape(tr(parameters.template_name))),
            _row("Loops", str(parameters.loop_count)),
            _row("Loop side", format_length(parameters.loop_side_m, display_units)),
            _row(
                "Stack height",
                format_length(parameters.total_height_m, display_units),
            ),
            _row(
                "Base height",
                format_length(parameters.base_height_m, display_units),
            ),
            _row(
                "Feed height",
                format_length(parameters.feed_height_m, display_units),
            ),
            _row("Reflector", reflector_value),
            _row(
                "Total conductor",
                format_length(parameters.total_conductor_length_m, display_units),
            ),
            _row("Feed transformer", f"{parameters.transformer_ratio:g}:1"),
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    transformer_note = (
        tr(
            " Feed the midpoint through a {ratio}:1 transformer.",
            ratio=f"{parameters.transformer_ratio:g}",
        )
        if parameters.transformer_ratio != 1.0
        else tr(" Feed the midpoint directly; no transformer is modeled.")
    )
    construction_note = render_note(
        tr,
        "Build {count} square loops with {side} m sides. Join them at the "
        "shared horizontal rails, starting at {base} m above ground, and feed "
        "the midpoint of the central rail at {feed_height} m. {reflector_note} "
        "The quarter-wave side and eighth-wave reflector spacing are starting "
        "dimensions; tune them for the installation.{transformer_note}",
        display_units=display_units,
        count=parameters.loop_count,
        side=f"{parameters.loop_side_m:.4f}",
        base=f"{parameters.base_height_m:.4f}",
        feed_height=f"{feed_height_m:.4f}",
        reflector_note=reflector_note,
        transformer_note=transformer_note,
    )
    return CompactConstructionSection(feed_rows, construction_note)


def ringo_summary_rows(
    parameters: RingoParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    return (
        ("Type", "Ringo"),
        ("Radiator length", format_length(parameters.radiator_height_m, display_units)),
        ("Ring diameter", format_length(parameters.ring_diameter_m, display_units)),
        ("Ring height", format_length(parameters.ring_height_m, display_units)),
        ("Ring sides", str(parameters.ring_sides)),
        ("Ground", ground_text(parameters.ground, labeler)),
    )


def ringo_construction_section(
    parameters: RingoParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> CompactConstructionSection:
    feed_rows = "\n".join(
        (
            _row(
                "Radiator length",
                format_length(parameters.radiator_height_m, display_units),
            ),
            _row(
                "Ring diameter",
                format_length(parameters.ring_diameter_m, display_units),
            ),
            _row(
                "Ring height",
                format_length(parameters.ring_height_m, display_units),
            ),
            _row("Ring sides", str(parameters.ring_sides)),
        )
    )
    construction_note = render_note(
        tr,
        "Build a {length} m vertical radiator with a {diameter} m matching "
        "ring at {ring_height} m above ground.",
        display_units=display_units,
        length=f"{parameters.radiator_height_m:.4f}",
        diameter=f"{parameters.ring_diameter_m:.4f}",
        ring_height=f"{parameters.ring_height_m:.4f}",
    )
    return CompactConstructionSection(feed_rows, construction_note)


def j_pole_summary_rows(
    parameters: JPoleParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    return (
        ("Type", parameters.template_name),
        ("Radiator length", format_length(parameters.radiator_height_m, display_units)),
        ("Stub length", format_length(parameters.stub_length_m, display_units)),
        ("Stub spacing", format_length(parameters.spacing_m, display_units)),
        ("Feed offset", format_length(parameters.feed_offset_m, display_units)),
        ("Base height", format_length(parameters.base_height_m, display_units)),
        ("Folded", "yes" if parameters.folded else "no"),
        ("Ground", ground_text(parameters.ground, labeler)),
    )


def j_pole_construction_section(
    parameters: JPoleParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> CompactConstructionSection:
    feed_rows = "\n".join(
        (
            _row("Type", escape(tr(parameters.template_name))),
            _row(
                "Radiator length",
                format_length(parameters.radiator_height_m, display_units),
            ),
            _row(
                "Stub length",
                format_length(parameters.stub_length_m, display_units),
            ),
            _row(
                "Stub spacing",
                format_length(parameters.spacing_m, display_units),
            ),
            _row(
                "Feed offset",
                format_length(parameters.feed_offset_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Build a {kind} with a {radiator} m radiator and a {stub} m stub spaced {spacing} m.",
        display_units=display_units,
        kind=tr(parameters.template_name),
        radiator=f"{parameters.radiator_height_m:.4f}",
        stub=f"{parameters.stub_length_m:.4f}",
        spacing=f"{parameters.spacing_m:.4f}",
    )
    return CompactConstructionSection(feed_rows, construction_note)
