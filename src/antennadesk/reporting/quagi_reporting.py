# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Report builders for the Quagi family."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from ..domain.antennas.polarization import Polarization
from ..domain.antennas.quagi import QuagiParameters
from ..presentation.units import DisplayUnits
from .formatting import format_length, ground_text, render_note
from .localization import Labeler


@dataclass(frozen=True, slots=True)
class QuagiConstructionSection:
    """Rows and note for a Quagi construction sheet."""

    feed_rows: str
    construction_note: str


def _row(label: str, value: str) -> str:
    return f"<tr><th>{label}</th><td>{value}</td></tr>"


def _feed_description(parameters: QuagiParameters) -> str:
    if parameters.polarization is Polarization.VERTICAL:
        return "driven loop side midpoint (vertical polarization)"
    return "driven loop bottom midpoint (horizontal polarization)"


def quagi_summary_rows(
    parameters: QuagiParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    director_lengths = [director.length_m for director in parameters.directors]
    rows: list[tuple[str, str]] = [
        ("Type", parameters.template_name),
        ("Elements", str(parameters.element_count)),
        ("Directors", str(parameters.director_count)),
        ("Reflector loop side", format_length(parameters.reflector_side_m, display_units)),
        ("Driven loop side", format_length(parameters.driven_side_m, display_units)),
        ("Driven spacing", format_length(parameters.driven_position_m, display_units)),
        (
            "Director length range",
            f"{format_length(min(director_lengths), display_units)} - "
            f"{format_length(max(director_lengths), display_units)}",
        ),
        ("Boom length", format_length(parameters.boom_length_m, display_units)),
        ("Height", format_length(parameters.height_m, display_units)),
        ("Feed", _feed_description(parameters)),
        ("Polarization", parameters.polarization.value),
        ("Total conductor", format_length(parameters.total_conductor_length_m, display_units)),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    ]
    return tuple(rows)


def quagi_construction_section(
    parameters: QuagiParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> QuagiConstructionSection:
    director_rows = "\n".join(
        _row(
            escape(tr("Director {index}", index=index)),
            escape(
                tr(
                    "position {position} · length {length}",
                    position=format_length(director.position_m, display_units),
                    length=format_length(director.length_m, display_units),
                )
            ),
        )
        for index, director in enumerate(parameters.directors, start=1)
    )
    feed_rows = "\n".join(
        (
            _row("Type", escape(tr(parameters.template_name))),
            _row("Elements", str(parameters.element_count)),
            _row(
                "Reflector loop side",
                format_length(parameters.reflector_side_m, display_units),
            ),
            _row(
                "Driven loop side",
                format_length(parameters.driven_side_m, display_units),
            ),
            _row("Driven spacing", format_length(parameters.driven_position_m, display_units)),
            _row("Boom length", format_length(parameters.boom_length_m, display_units)),
            director_rows,
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Build a square reflector loop ({reflector} m side) and a driven square "
        "loop ({driven} m side), then {count} linear directors on a nonconductive "
        "boom {boom} m long. Feed the driven loop at the {feed}. Boom mounting, "
        "wire insulation, spreaders, gamma/Tee match, balun, and feed line are "
        "not modeled.",
        display_units=display_units,
        reflector=f"{parameters.reflector_side_m:.4f}",
        driven=f"{parameters.driven_side_m:.4f}",
        count=parameters.director_count,
        boom=f"{parameters.boom_length_m:.4f}",
        feed=tr(_feed_description(parameters)),
    )
    return QuagiConstructionSection(feed_rows, construction_note)
