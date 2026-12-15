# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Report builders for generic 2-4 band trapped vertical antennas."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from ..domain.antennas.trapped_vertical import (
    TrappedVerticalParameters,
    TrappedVerticalRadialGroup,
    TrappedVerticalTrap,
)
from ..presentation.units import DisplayUnits
from .formatting import format_length, ground_text, render_note
from .localization import Labeler


@dataclass(frozen=True, slots=True)
class TrappedVerticalConstructionSection:
    """Rows and note for a trapped-vertical construction sheet."""

    feed_rows: str
    construction_note: str


def _row(label: str, value: str) -> str:
    return f"<tr><th>{label}</th><td>{value}</td></tr>"


def _trap_text(trap: TrappedVerticalTrap, display_units: DisplayUnits | None) -> str:
    return (
        f"{format_length(trap.position_m, display_units)} · "
        f"{trap.inductance_h * 1e6:.3f} µH · {trap.capacitance_f * 1e12:.3f} pF · "
        f"{trap.resonant_frequency_hz / 1e6:.3f} MHz · "
        f"R={trap.resistance_ohm:g} Ω"
    )


def _radial_text(
    group: TrappedVerticalRadialGroup,
    display_units: DisplayUnits | None,
) -> str:
    text = (
        f"{group.count} x {format_length(group.length_m, display_units)} · "
        f"angle {group.angle_deg:.1f}° · droop {group.droop_deg:.1f}°"
    )
    if group.band_frequency_hz is not None:
        text += f" · {group.band_frequency_hz / 1e6:.3f} MHz"
    return text


def _band_text(parameters: TrappedVerticalParameters) -> str:
    return ", ".join(f"{frequency / 1e6:.3f} MHz" for frequency in parameters.band_frequencies_hz)


def trapped_vertical_summary_rows(
    parameters: TrappedVerticalParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    rows: list[tuple[str, str]] = [
        ("Type", "Trapped vertical"),
        ("Bands", _band_text(parameters)),
        ("Radiator height", format_length(parameters.radiator_height_m, display_units)),
        ("Base height", format_length(parameters.base_height_m, display_units)),
        ("Top height", format_length(parameters.top_height_m, display_units)),
        ("Traps", str(len(parameters.traps))),
    ]
    for index, trap in enumerate(parameters.traps, start=1):
        rows.append((f"Trap {index}", _trap_text(trap, display_units)))
    rows.append(("Radials", str(parameters.radial_count)))
    for index, group in enumerate(parameters.radial_groups, start=1):
        rows.append((f"Radial group {index}", _radial_text(group, display_units)))
    rows.append(
        (
            "Total radial wire",
            format_length(parameters.total_radial_wire_length_m, display_units),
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
    if parameters.loading_coil_enabled:
        rows.append(
            (
                "Loading coil",
                f"{parameters.loading_coil_inductance_h * 1e6:.3f} µH at "
                f"{format_length(parameters.loading_coil_offset_m, display_units)}; "
                f"R={parameters.loading_coil_resistance_ohm:g} Ω",
            )
        )
    rows.extend(
        (
            (
                "Feed",
                "direct 50 Ω base feed; commercial base matching not modeled",
            ),
            ("Material", parameters.material.name),
            ("Ground", ground_text(parameters.ground, labeler)),
            (
                "Limitations",
                "ideal parallel LC traps (no Q/loss); ground and radials "
                "strongly affect match; 4B-W3DZZ 15/10 m is poorly matched in "
                "the source; gain/pattern not claimed",
            ),
        )
    )
    return tuple(rows)


def trapped_vertical_construction_section(
    parameters: TrappedVerticalParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> TrappedVerticalConstructionSection:
    rows = [
        _row("Type", escape(tr("Trapped vertical"))),
        _row("Bands", escape(_band_text(parameters))),
        _row(
            "Radiator height",
            format_length(parameters.radiator_height_m, display_units),
        ),
        _row("Base height", format_length(parameters.base_height_m, display_units)),
        _row("Top height", format_length(parameters.top_height_m, display_units)),
    ]
    for index, trap in enumerate(parameters.traps, start=1):
        rows.append(_row(f"Trap {index}", escape(_trap_text(trap, display_units))))
    rows.append(_row("Radials", str(parameters.radial_count)))
    for index, group in enumerate(parameters.radial_groups, start=1):
        rows.append(
            _row(
                f"Radial group {index}",
                escape(_radial_text(group, display_units)),
            )
        )
    rows.append(
        _row(
            "Total radial wire",
            format_length(parameters.total_radial_wire_length_m, display_units),
        )
    )
    if parameters.top_hat_enabled:
        rows.extend(
            (
                _row("Top hat wires", str(parameters.top_hat_wire_count)),
                _row(
                    "Top hat radius",
                    format_length(parameters.top_hat_radius_m, display_units),
                ),
            )
        )
    if parameters.loading_coil_enabled:
        rows.append(
            _row(
                "Loading coil",
                escape(
                    f"{parameters.loading_coil_inductance_h * 1e6:.3f} µH at "
                    f"{format_length(parameters.loading_coil_offset_m, display_units)}; "
                    f"R={parameters.loading_coil_resistance_ohm:g} Ω"
                ),
            )
        )
    rows.extend(
        (
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
            _row("Feed", escape(tr("direct 50 Ω base feed"))),
        )
    )
    trap_note = "; ".join(
        f"{format_length(trap.position_m, display_units)} / "
        f"{trap.inductance_h * 1e6:.3f} µH / {trap.capacitance_f * 1e12:.3f} pF"
        for trap in parameters.traps
    )
    radial_note = "; ".join(
        f"{group.count} x {format_length(group.length_m, display_units)}"
        for group in parameters.radial_groups
    )
    construction_note = render_note(
        tr,
        "Install a {height} m vertical radiator with its base {base} m above "
        "ground. Place the ideal parallel LC trap(s) at {traps}. Radial "
        "schedule: {radials}. Feed the base directly at 50 Ω; a commercial "
        "base matching network is not modeled. Trap Q/loss, trap thermal "
        "ratings, choke/mast coupling, and brand-specific geometry are not "
        "modeled. Verify per-band SWR and resonance with the solver or band "
        "analysis; the published 4B-W3DZZ reference is poorly matched on "
        "15/10 m and needs an ATU.",
        display_units=display_units,
        height=f"{parameters.radiator_height_m:.4f}",
        base=f"{parameters.base_height_m:.4f}",
        traps=trap_note,
        radials=radial_note,
    )
    return TrappedVerticalConstructionSection(
        feed_rows="\n".join(rows),
        construction_note=construction_note,
    )
