# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Report builders for dipoles, loops, and the terminated folded dipole."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from ..domain.antennas.dipole import DipoleOrientation, DipoleParameters
from ..domain.antennas.loop import LoopOrientation, LoopParameters
from ..domain.antennas.magnetic_loop import MagneticLoopParameters
from ..domain.antennas.ocfd import OCFDParameters
from ..domain.antennas.t2fd import T2FDParameters
from ..domain.antennas.trap_dipole import TrapDipoleParameters
from ..presentation.units import DisplayUnits
from .formatting import format_length, render_note
from .localization import Labeler, identity_labeler


@dataclass(frozen=True, slots=True)
class WireLoopConstructionSection:
    """The rows and note for one wire/loop construction sheet."""

    feed_rows: str
    construction_note: str


def _row(label: str, value: str) -> str:
    return f"<tr><th>{label}</th><td>{value}</td></tr>"


def dipole_summary_rows(
    parameters: DipoleParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    height_label = (
        "Base height" if parameters.orientation is DipoleOrientation.VERTICAL else "Wire height"
    )
    rows: list[tuple[str, str]] = [
        ("Type", "wire dipole"),
        ("Orientation", parameters.orientation.value),
        ("Total wire length", format_length(parameters.total_length_m, display_units)),
        (height_label, format_length(parameters.height_m, display_units)),
        (
            "Azimuth",
            f"{parameters.azimuth_deg:.1f}°"
            if parameters.orientation is DipoleOrientation.HORIZONTAL
            else "—",
        ),
    ]
    if parameters.sag_m > 0.0:
        rows.extend(
            (
                ("Sag", format_length(parameters.sag_m, display_units)),
                (
                    "Conductor length",
                    format_length(parameters.conductor_length_m, display_units),
                ),
            )
        )
    return tuple(rows)


def dipole_construction_section(
    parameters: DipoleParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> WireLoopConstructionSection:
    if parameters.sag_m > 0.0:
        feed_rows = "\n".join(
            (
                _row("Span", format_length(parameters.total_length_m, display_units)),
                _row(
                    "Conductor length",
                    format_length(parameters.conductor_length_m, display_units),
                ),
                _row(
                    "Wire height at supports",
                    format_length(parameters.height_m, display_units),
                ),
                _row("Center sag", format_length(parameters.sag_m, display_units)),
                _row(
                    "Feed height above ground",
                    format_length(feed_height_m, display_units),
                ),
            )
        )
        construction_note = render_note(
            tr,
            "Cut one conductor to {conductor_length} m. Support the ends at "
            "{height} m and let the center sag by {sag} m; the feed is at the "
            "lowest point, {feed_height} m above ground. The sagged shape is "
            "approximated by straight NEC segments between the sampled points.",
            display_units=display_units,
            conductor_length=f"{parameters.conductor_length_m:.4f}",
            height=f"{parameters.height_m:.4f}",
            sag=f"{parameters.sag_m:.4f}",
            feed_height=f"{feed_height_m:.4f}",
        )
    else:
        feed_offset_m = parameters.total_length_m / 2.0
        other_leg_m = max(parameters.total_length_m - feed_offset_m, 0.0)
        feed_rows = "\n".join(
            (
                _row(
                    "First leg (from wire start)",
                    format_length(feed_offset_m, display_units),
                ),
                _row("Second leg (from feed)", format_length(other_leg_m, display_units)),
                _row("Wire height at start", format_length(parameters.height_m, display_units)),
                _row(
                    "Feed height above ground",
                    format_length(feed_height_m, display_units),
                ),
            )
        )
        construction_note = render_note(
            tr,
            "Cut the two legs to the dimensions above, leaving a small feed "
            "gap at the center. The feed point is {feed_offset} m from the "
            "start of the wire and {other_leg} m from the end.",
            display_units=display_units,
            feed_offset=f"{feed_offset_m:.4f}",
            other_leg=f"{other_leg_m:.4f}",
        )
    return WireLoopConstructionSection(feed_rows, construction_note)


def trap_dipole_summary_rows(
    parameters: TrapDipoleParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    tr = labeler or identity_labeler
    height_label = (
        "Base height" if parameters.orientation is DipoleOrientation.VERTICAL else "Wire height"
    )
    left_position, right_position = parameters.trap_positions_m
    return (
        ("Type", "trap dipole"),
        ("Orientation", parameters.orientation.value),
        ("Low band", f"{parameters.frequency_hz / 1e6:.6f} MHz"),
        ("High band", f"{parameters.high_band_frequency_hz / 1e6:.6f} MHz"),
        ("Total wire length", format_length(parameters.total_length_m, display_units)),
        ("Center section", format_length(parameters.inner_length_m, display_units)),
        (
            "Outer section",
            tr(
                "{length} each",
                length=format_length(parameters.outer_length_m, display_units),
            ),
        ),
        (
            "Trap positions",
            tr(
                "{left}, {right} from wire start",
                left=format_length(left_position, display_units),
                right=format_length(right_position, display_units),
            ),
        ),
        ("Trap frequency", f"{parameters.trap_frequency_hz / 1e6:.6f} MHz"),
        ("Trap inductance", f"{parameters.trap_inductance_h * 1e6:.4f} µH"),
        ("Trap capacitance", f"{parameters.trap_capacitance_f * 1e12:.4f} pF"),
        (height_label, format_length(parameters.height_m, display_units)),
        (
            "Azimuth",
            f"{parameters.azimuth_deg:.1f}°"
            if parameters.orientation is DipoleOrientation.HORIZONTAL
            else "—",
        ),
    )


def trap_dipole_construction_section(
    parameters: TrapDipoleParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> WireLoopConstructionSection:
    left_position, right_position = parameters.trap_positions_m
    feed_rows = "\n".join(
        (
            _row(
                "Total wire length",
                format_length(parameters.total_length_m, display_units),
            ),
            _row("Center section", format_length(parameters.inner_length_m, display_units)),
            _row(
                "Outer sections",
                escape(
                    tr(
                        "{length} each",
                        length=format_length(parameters.outer_length_m, display_units),
                    )
                ),
            ),
            _row(
                "Trap positions",
                escape(
                    tr(
                        "{left}, {right} from wire start",
                        left=format_length(left_position, display_units),
                        right=format_length(right_position, display_units),
                    )
                ),
            ),
            _row("Trap frequency", f"{parameters.trap_frequency_hz / 1e6:.6f} MHz"),
            _row("Trap inductance", f"{parameters.trap_inductance_h * 1e6:.4f} µH"),
            _row(
                "Trap capacitance",
                f"{parameters.trap_capacitance_f * 1e12:.4f} pF",
            ),
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Cut one conductor to {total} m. Mark the trap positions at {left} m "
        "and {right} m from the start, leaving a {inner} m center section. "
        "Install parallel LC traps tuned to {frequency} MHz ({inductance} µH, "
        "{capacitance} pF). Feed the center of the element.",
        display_units=display_units,
        total=f"{parameters.total_length_m:.4f}",
        left=f"{left_position:.4f}",
        right=f"{right_position:.4f}",
        inner=f"{parameters.inner_length_m:.4f}",
        frequency=f"{parameters.trap_frequency_hz / 1e6:.6f}",
        inductance=f"{parameters.trap_inductance_h * 1e6:.4f}",
        capacitance=f"{parameters.trap_capacitance_f * 1e12:.4f}",
    )
    return WireLoopConstructionSection(feed_rows, construction_note)


def t2fd_summary_rows(
    parameters: T2FDParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    height_label = (
        "Base height" if parameters.orientation is DipoleOrientation.VERTICAL else "Wire height"
    )
    return (
        ("Type", "terminated folded dipole (T2FD)"),
        ("Orientation", parameters.orientation.value),
        (
            "Design band",
            f"{parameters.frequency_hz / 1e6:.6f} MHz to "
            f"{parameters.highest_frequency_hz / 1e6:.6f} MHz",
        ),
        ("Element length", format_length(parameters.length_m, display_units)),
        ("Conductor spacing", format_length(parameters.spacing_m, display_units)),
        (
            "Total conductor length",
            format_length(parameters.total_conductor_length_m, display_units),
        ),
        (
            "Termination resistor",
            f"{parameters.termination_resistance_ohm:g} Ω non-inductive",
        ),
        ("Feed transformer", f"{parameters.transformer_ratio:g}:1"),
        (height_label, format_length(parameters.height_m, display_units)),
        (
            "Azimuth",
            f"{parameters.azimuth_deg:.1f}°"
            if parameters.orientation is DipoleOrientation.HORIZONTAL
            else "-",
        ),
    )


def t2fd_construction_section(
    parameters: T2FDParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> WireLoopConstructionSection:
    feed_rows = "\n".join(
        (
            _row(
                "Element length",
                escape(
                    tr(
                        "{length} each",
                        length=format_length(parameters.length_m, display_units),
                    )
                ),
            ),
            _row(
                "Conductor spacing",
                format_length(parameters.spacing_m, display_units),
            ),
            _row(
                "Design band",
                f"{parameters.frequency_hz / 1e6:.6f} MHz to "
                f"{parameters.highest_frequency_hz / 1e6:.6f} MHz",
            ),
            _row(
                "Termination resistor",
                f"{parameters.termination_resistance_ohm:g} Ω non-inductive",
            ),
            _row("Feed transformer", f"{parameters.transformer_ratio:g}:1"),
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Cut two equal conductors of {length} m and two end connectors of "
        "{spacing} m. Join them at both ends to form a folded loop. Feed the "
        "midpoint of one conductor through a {ratio}:1 transformer. Install a "
        "{resistance} Ω non-inductive resistor at the midpoint of the other "
        "conductor, opposite the feed point. The total conductor length is "
        "{total} m.",
        display_units=display_units,
        length=f"{parameters.length_m:.4f}",
        spacing=f"{parameters.spacing_m:.4f}",
        ratio=f"{parameters.transformer_ratio:g}",
        resistance=f"{parameters.termination_resistance_ohm:g}",
        total=f"{parameters.total_conductor_length_m:.4f}",
    )
    return WireLoopConstructionSection(feed_rows, construction_note)


def ocfd_summary_rows(
    parameters: OCFDParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    return (
        ("Type", "off-center-fed dipole"),
        ("Total wire length", format_length(parameters.total_length_m, display_units)),
        (
            "Feed offset",
            f"{format_length(parameters.feed_offset_m, display_units)} "
            f"({parameters.feed_ratio * 100:.1f}%)",
        ),
        ("Height", format_length(parameters.height_m, display_units)),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
    )


def ocfd_construction_section(
    parameters: OCFDParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> WireLoopConstructionSection:
    other_leg_m = max(parameters.total_length_m - parameters.feed_offset_m, 0.0)
    feed_rows = "\n".join(
        (
            _row(
                "Feed offset from start",
                format_length(parameters.feed_offset_m, display_units),
            ),
            _row("Remaining leg", format_length(other_leg_m, display_units)),
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Cut one conductor to {total} m. Feed it {offset} m from the start "
        "({percent}% of its length).",
        display_units=display_units,
        total=f"{parameters.total_length_m:.4f}",
        offset=f"{parameters.feed_offset_m:.4f}",
        percent=f"{parameters.feed_ratio * 100:.1f}",
    )
    return WireLoopConstructionSection(feed_rows, construction_note)


def magnetic_loop_summary_rows(
    parameters: MagneticLoopParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    return (
        ("Type", "magnetic loop"),
        ("Diameter", format_length(parameters.diameter_m, display_units)),
        ("Circumference", format_length(parameters.circumference_m, display_units)),
        (
            "Loop conductor",
            format_length(parameters.loop_conductor_length_m, display_units),
        ),
        ("Sides", str(parameters.sides)),
        ("Bottom height", format_length(parameters.height_m, display_units)),
        ("Top height", format_length(parameters.top_height_m, display_units)),
        ("Tuning gap", format_length(parameters.gap_length_m, display_units)),
        ("Tuning capacitance", f"{parameters.tuning_capacitance_f * 1e12:.3f} pF"),
        ("Capacitor ESR", f"{parameters.capacitor_esr_ohm:.3f} Ω"),
        ("Capacitor reactance", f"{parameters.capacitor_reactance_ohm:.2f} Ω"),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
    )


def magnetic_loop_construction_section(
    parameters: MagneticLoopParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> WireLoopConstructionSection:
    feed_rows = "\n".join(
        (
            _row("Loop diameter", format_length(parameters.diameter_m, display_units)),
            _row(
                "Loop circumference",
                format_length(parameters.circumference_m, display_units),
            ),
            _row(
                "Metal conductor length",
                format_length(parameters.loop_conductor_length_m, display_units),
            ),
            _row("Polygon sides", str(parameters.sides)),
            _row("Tuning gap", format_length(parameters.gap_length_m, display_units)),
            _row(
                "Tuning capacitance",
                f"{parameters.tuning_capacitance_f * 1e12:.3f} pF",
            ),
            _row("Capacitor ESR", f"{parameters.capacitor_esr_ohm:.3f} Ω"),
            _row("Bottom height", format_length(parameters.height_m, display_units)),
            _row("Top height", format_length(parameters.top_height_m, display_units)),
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Form a {diameter} m loop with {sides} sides. Leave a {gap} m gap at "
        "the top and install a {capacitance} pF capacitor with about {esr} Ω "
        "ESR. Feed the midpoint of the bottom side. Conductor loss comes from "
        "the selected material and wire radius; a coupling loop and the "
        "capacitor voltage are not modeled.",
        display_units=display_units,
        diameter=f"{parameters.diameter_m:.4f}",
        sides=parameters.sides,
        gap=f"{parameters.gap_length_m:.4f}",
        capacitance=f"{parameters.tuning_capacitance_f * 1e12:.3f}",
        esr=f"{parameters.capacitor_esr_ohm:.3f}",
    )
    return WireLoopConstructionSection(feed_rows, construction_note)


def loop_summary_rows(
    parameters: LoopParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    rows: list[tuple[str, str]] = [
        ("Type", "loop"),
        ("Orientation", parameters.orientation.value),
        ("Circumference", format_length(parameters.circumference_m, display_units)),
        ("Sides", str(parameters.sides)),
        ("Equivalent diameter", format_length(parameters.diameter_m, display_units)),
        ("Feed transformer", f"{parameters.transformer_ratio:g}:1"),
    ]
    if parameters.orientation is LoopOrientation.HORIZONTAL:
        rows.append(("Height", format_length(parameters.height_m, display_units)))
    else:
        rows.extend(
            (
                ("Bottom height", format_length(parameters.height_m, display_units)),
                ("Top height", format_length(parameters.top_height_m, display_units)),
            )
        )
    rows.append(("Azimuth", f"{parameters.azimuth_deg:.1f}°"))
    return tuple(rows)


def loop_construction_section(
    parameters: LoopParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> WireLoopConstructionSection:
    horizontal = parameters.orientation is LoopOrientation.HORIZONTAL
    height_row = (
        _row("Plane height", format_length(parameters.height_m, display_units))
        if horizontal
        else _row("Base height", format_length(parameters.height_m, display_units))
    )
    feed_rows = "\n".join(
        (
            _row("Orientation", escape(tr(parameters.orientation.value))),
            _row("Side length", format_length(parameters.side_length_m, display_units)),
            height_row,
            _row("Feed side", "loop-0"),
            _row("Feed location", escape(tr("midpoint of the first side"))),
            _row("Feed transformer", f"{parameters.transformer_ratio:g}:1"),
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    plane = tr("horizontal" if horizontal else "vertical")
    if parameters.transformer_ratio == 1.0:
        construction_note = render_note(
            tr,
            "Cut one conductor to {circumference} m and close it into {sides} "
            "equal sides of {side} m in a {plane} plane. Feed the midpoint of the "
            "first side.",
            display_units=display_units,
            circumference=f"{parameters.circumference_m:.4f}",
            sides=parameters.sides,
            side=f"{parameters.side_length_m:.4f}",
            plane=plane,
        )
    else:
        construction_note = render_note(
            tr,
            "Cut one conductor to {circumference} m and close it into {sides} "
            "equal sides of {side} m in a {plane} plane. Feed the midpoint of the "
            "first side through a {ratio}:1 transformer.",
            display_units=display_units,
            circumference=f"{parameters.circumference_m:.4f}",
            sides=parameters.sides,
            side=f"{parameters.side_length_m:.4f}",
            plane=plane,
            ratio=f"{parameters.transformer_ratio:g}",
        )
    return WireLoopConstructionSection(feed_rows, construction_note)
