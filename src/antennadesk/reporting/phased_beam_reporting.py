# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Report builders for the phased two-element beam family."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from ..domain.antennas.phased_beam import (
    PHASED_BEAM_REFERENCE_MATCHING_LINE_IMPEDANCE_OHM,
    PHASED_BEAM_REFERENCE_MATCHING_LINE_VELOCITY_FACTOR,
    PhasedBeamParameters,
)
from ..domain.antennas.polarization import Polarization
from ..presentation.units import DisplayUnits
from .formatting import format_length, ground_text, render_note
from .localization import Labeler


@dataclass(frozen=True, slots=True)
class PhasedBeamConstructionSection:
    """Rows and note for a phased-beam construction sheet."""

    feed_rows: str
    construction_note: str


def _row(label: str, value: str) -> str:
    return f"<tr><th>{label}</th><td>{value}</td></tr>"


def _feed_description(parameters: PhasedBeamParameters) -> str:
    if parameters.is_hb9cv:
        return "ideal source pair (gamma/Tee/capacitor match not modeled)"
    if parameters.polarization is Polarization.VERTICAL:
        return "forward element center with phase line to the rear element (vertical polarization)"
    return "forward element center with phase line to the rear element (horizontal polarization)"


def phased_beam_summary_rows(
    parameters: PhasedBeamParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    rows: list[tuple[str, str]] = [
        ("Type", parameters.template_name),
        ("Variant", parameters.variant.value),
        ("Forward element", format_length(parameters.forward_length_m, display_units)),
        ("Rear element", format_length(parameters.rear_length_m, display_units)),
        ("Element spacing", format_length(parameters.spacing_m, display_units)),
        ("Boom span", format_length(parameters.boom_length_m, display_units)),
        ("Height", format_length(parameters.height_m, display_units)),
        ("Feed", _feed_description(parameters)),
        ("Polarization", parameters.polarization.value),
        ("Total conductor", format_length(parameters.total_conductor_length_m, display_units)),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    ]
    if parameters.is_zl_special:
        phase_impedance = parameters.phase_line_impedance_ohm
        phase_velocity = parameters.phase_line_velocity_factor
        phase_length = parameters.phase_line_length_m
        matching_length = parameters.reference_matching_line_length_m
        if (
            phase_impedance is None
            or phase_velocity is None
            or phase_length is None
            or matching_length is None
        ):
            raise ValueError("ZL Special requires the phase-line fields")
        rows.extend(
            [
                (
                    "Phase line",
                    f"{phase_impedance:.1f} Ω · "
                    f"VF {phase_velocity:.3f} · "
                    f"{format_length(phase_length, display_units)}",
                ),
                (
                    "Reference matching section",
                    f"{format_length(matching_length, display_units)} of "
                    f"{PHASED_BEAM_REFERENCE_MATCHING_LINE_IMPEDANCE_OHM:.0f} Ω, "
                    f"VF {PHASED_BEAM_REFERENCE_MATCHING_LINE_VELOCITY_FACTOR:.2f} "
                    "(not in solver model)",
                ),
            ]
        )
    else:
        rows.extend(
            [
                (
                    "Ideal source ratio",
                    f"{parameters.ideal_source_amplitude_ratio:.3f} at "
                    f"{parameters.ideal_source_phase_deg:.1f}°",
                ),
                ("Feed limitation", "Gamma/Tee/capacitor match is not modeled"),
            ]
        )
    return tuple(rows)


def phased_beam_construction_section(
    parameters: PhasedBeamParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> PhasedBeamConstructionSection:
    base_rows = [
        _row("Type", escape(tr(parameters.template_name))),
        _row("Variant", escape(parameters.variant.value)),
        _row(
            "Forward element",
            format_length(parameters.forward_length_m, display_units),
        ),
        _row("Rear element", format_length(parameters.rear_length_m, display_units)),
        _row("Element spacing", format_length(parameters.spacing_m, display_units)),
        _row("Boom span", format_length(parameters.boom_length_m, display_units)),
        _row("Height", format_length(parameters.height_m, display_units)),
        _row(
            "Elevation",
            "vertical elements"
            if parameters.polarization is Polarization.VERTICAL
            else "horizontal",
        ),
        _row(
            "Feed height above ground",
            format_length(feed_height_m, display_units),
        ),
    ]
    if parameters.is_zl_special:
        phase_impedance = parameters.phase_line_impedance_ohm
        phase_velocity = parameters.phase_line_velocity_factor
        phase_length = parameters.phase_line_length_m
        electrical_length = parameters.phase_line_electrical_length_m
        matching_length = parameters.reference_matching_line_length_m
        if (
            phase_impedance is None
            or phase_velocity is None
            or phase_length is None
            or electrical_length is None
            or matching_length is None
        ):
            raise ValueError("ZL Special requires the phase-line fields")
        base_rows.extend(
            [
                _row(
                    "Phase-line Z0",
                    f"{phase_impedance:.1f} Ω",
                ),
                _row(
                    "Phase-line velocity factor",
                    f"{phase_velocity:.3f}",
                ),
                _row(
                    "Phase-line physical length",
                    format_length(phase_length, display_units),
                ),
                _row(
                    "Phase-line electrical length",
                    format_length(electrical_length, display_units),
                ),
                _row(
                    "Reference matching section",
                    format_length(matching_length, display_units),
                ),
            ]
        )
        construction_note = render_note(
            tr,
            "Cut two straight elements: forward {forward} m, rear {rear} m, "
            "spaced {spacing} m between centers. Connect the rear element center "
            "to the forward element center with a {length} m lossless phase line "
            "of {z0} Ω and VF {vf}; reverse one end for the half twist. Feed the "
            "forward element center. The published 0.13 λ, 35 Ω RG-83 matching "
            "section is an analysis reference (input {matching} m) and is not in "
            "the solver model. Boom, supports, balun/choke, feed line, and "
            "construction tolerances are not modeled.",
            display_units=display_units,
            forward=f"{parameters.forward_length_m:.4f}",
            rear=f"{parameters.rear_length_m:.4f}",
            spacing=f"{parameters.spacing_m:.4f}",
            length=f"{phase_length:.4f}",
            z0=f"{phase_impedance:.1f}",
            vf=f"{phase_velocity:.3f}",
            matching=f"{matching_length:.4f}",
        )
    else:
        base_rows.extend(
            [
                _row(
                    "Ideal source ratio",
                    f"{parameters.ideal_source_amplitude_ratio:.3f}",
                ),
                _row(
                    "Ideal source phase",
                    f"{parameters.ideal_source_phase_deg:.1f}°",
                ),
            ]
        )
        construction_note = render_note(
            tr,
            "Cut two straight elements: forward {forward} m, rear {rear} m, "
            "spaced {spacing} m between centers. This HB9CV geometry uses an "
            "ideal source pair for pattern and gain study only; the gamma/Tee "
            "matching bars, crossed phase lines, series capacitor, exact input "
            "impedance, and 50 Ω match are not modeled. Boom, supports, "
            "balun/choke, and feed line are not modeled.",
            display_units=display_units,
            forward=f"{parameters.forward_length_m:.4f}",
            rear=f"{parameters.rear_length_m:.4f}",
            spacing=f"{parameters.spacing_m:.4f}",
        )
    return PhasedBeamConstructionSection(
        feed_rows="\n".join(base_rows),
        construction_note=construction_note,
    )
