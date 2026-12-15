# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Report builders for the K9AY, Flag, and Pennant receiving loops."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from ..domain.antennas.terminated_loop import (
    TerminatedLoopParameters,
)
from ..domain.antennas.transformer import format_impedance_ratio
from ..presentation.units import DisplayUnits
from .formatting import format_length, ground_text, render_note
from .localization import Labeler


@dataclass(frozen=True, slots=True)
class TerminatedLoopConstructionSection:
    """Rows and note for a terminated-loop construction sheet."""

    feed_rows: str
    construction_note: str


def _row(label: str, value: str) -> str:
    return f"<tr><th>{label}</th><td>{value}</td></tr>"


def _termination_text(parameters: TerminatedLoopParameters) -> str:
    text = f"{parameters.termination_resistance_ohm:g} Ω"
    if parameters.termination_reactance_ohm > 0.0:
        text += f" + j{parameters.termination_reactance_ohm:g} Ω (inductive)"
    elif parameters.termination_reactance_ohm < 0.0:
        text += f" - j{abs(parameters.termination_reactance_ohm):g} Ω (capacitive)"
    return text


def _feed_description(parameters: TerminatedLoopParameters) -> str:
    if parameters.is_k9ay:
        return "grounded base feed through ideal 9:1 transformer"
    if parameters.is_flag:
        return "midpoint of one vertical side through ideal 16:1 transformer"
    return "midpoint of the vertical side through ideal 16:1 transformer"


def terminated_loop_summary_rows(
    parameters: TerminatedLoopParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    rows: list[tuple[str, str]] = [
        ("Type", parameters.template_name),
        ("Variant", parameters.variant.value),
        ("Loop width", format_length(parameters.width_m, display_units)),
        ("Bottom height", format_length(parameters.bottom_height_m, display_units)),
        ("Top height", format_length(parameters.height_m, display_units)),
        ("Vertical height", format_length(parameters.vertical_height_m, display_units)),
    ]
    if parameters.is_k9ay and parameters.side_corner_height_m is not None:
        rows.append(
            (
                "Side support height",
                format_length(parameters.side_corner_height_m, display_units),
            )
        )
    rows.extend(
        [
            ("Termination", _termination_text(parameters)),
            ("Feed transformer", format_impedance_ratio(parameters.transformer_ratio)),
            ("Loop wire", format_length(parameters.loop_wire_length_m, display_units)),
        ]
    )
    if parameters.is_k9ay:
        rows.append(("Ground lead", format_length(parameters.ground_lead_length_m, display_units)))
    rows.extend(
        [
            ("Feed", _feed_description(parameters)),
            ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
            ("Ground", ground_text(parameters.ground, labeler)),
        ]
    )
    return tuple(rows)


def terminated_loop_construction_section(
    parameters: TerminatedLoopParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> TerminatedLoopConstructionSection:
    rows = [
        _row("Type", escape(tr(parameters.template_name))),
        _row("Variant", escape(parameters.variant.value)),
        _row("Loop width", format_length(parameters.width_m, display_units)),
        _row("Bottom height", format_length(parameters.bottom_height_m, display_units)),
        _row("Top height", format_length(parameters.height_m, display_units)),
        _row("Vertical height", format_length(parameters.vertical_height_m, display_units)),
    ]
    if parameters.is_k9ay and parameters.side_corner_height_m is not None:
        rows.append(
            _row(
                "Side support height",
                format_length(parameters.side_corner_height_m, display_units),
            )
        )
    rows.extend(
        [
            _row("Feed height above ground", format_length(feed_height_m, display_units)),
            _row("Termination", _termination_text(parameters)),
            _row(
                "Feed transformer",
                format_impedance_ratio(parameters.transformer_ratio),
            ),
            _row("Loop wire", format_length(parameters.loop_wire_length_m, display_units)),
        ]
    )
    if parameters.is_k9ay:
        rows.append(
            _row("Ground lead", format_length(parameters.ground_lead_length_m, display_units))
        )
        note = render_note(
            tr,
            "K9AY quasi-delta loop: width {width} m, base {bottom} m above ground, "
            "side supports {side} m above ground, apex {top} m above ground. "
            "Feed one base leg through an ideal {ratio} transformer to ground and "
            "terminate the other base leg with {termination} to ground; the short "
            "ground lead ({ground_lead} m) is a solver return connection, not a "
            "physical ground rod. Ground rod, supports, relay switching, transformer "
            "loss, common-mode choke, and feed line are not modeled.",
            display_units=display_units,
            width=f"{parameters.width_m:.4f}",
            bottom=f"{parameters.bottom_height_m:.4f}",
            side=f"{parameters.side_corner_height_m:.4f}",
            top=f"{parameters.height_m:.4f}",
            ratio=format_impedance_ratio(parameters.transformer_ratio),
            termination=_termination_text(parameters),
            ground_lead=f"{parameters.ground_lead_length_m:.4f}",
        )
    elif parameters.is_flag:
        note = render_note(
            tr,
            "Flag rectangular loop: width {width} m, vertical sides {vertical} m, "
            "bottom {bottom} m above ground. Feed the midpoint of one vertical side "
            "through an ideal {ratio} transformer, and terminate the midpoint of the "
            "opposite vertical side with {termination}. The loop is ground-independent; "
            "supports, balun/transformer loss, common-mode choke, and feed line are not "
            "modeled.",
            display_units=display_units,
            width=f"{parameters.width_m:.4f}",
            vertical=f"{parameters.vertical_height_m:.4f}",
            bottom=f"{parameters.bottom_height_m:.4f}",
            ratio=format_impedance_ratio(parameters.transformer_ratio),
            termination=_termination_text(parameters),
        )
    else:
        note = render_note(
            tr,
            "Pennant triangular loop: vertical feed side {vertical} m, apex {width} m "
            "from the vertical side, bottom {bottom} m above ground. Feed the midpoint "
            "of the vertical side through an ideal {ratio} transformer and terminate "
            "the apex with {termination}. The loop is ground-independent; supports, "
            "balun/transformer loss, common-mode choke, and feed line are not modeled.",
            display_units=display_units,
            width=f"{parameters.width_m:.4f}",
            vertical=f"{parameters.vertical_height_m:.4f}",
            bottom=f"{parameters.bottom_height_m:.4f}",
            ratio=format_impedance_ratio(parameters.transformer_ratio),
            termination=_termination_text(parameters),
        )
    return TerminatedLoopConstructionSection(
        feed_rows="\n".join(rows),
        construction_note=note,
    )
