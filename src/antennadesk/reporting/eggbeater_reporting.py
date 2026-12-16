# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Report builders for eggbeater and turnstile circular/omni antennas."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from ..domain.antennas.eggbeater import EggbeaterParameters
from ..presentation.units import DisplayUnits
from .formatting import format_length, ground_text, render_note
from .localization import Labeler


@dataclass(frozen=True, slots=True)
class EggbeaterConstructionSection:
    """Rows and note for an eggbeater/turnstile construction sheet."""

    feed_rows: str
    construction_note: str


def _row(label: str, value: str) -> str:
    return f"<tr><th>{label}</th><td>{value}</td></tr>"


def _feed_description(parameters: EggbeaterParameters) -> str:
    if parameters.is_turnstile:
        return "lossless phase line to the second dipole; 1:1 balun/matching not modeled"
    return (
        "ideal 90° quadrature source pair across the loop bottom gaps; "
        "proprietary balun/phasing harness not modeled"
    )


def _limitations(parameters: EggbeaterParameters) -> str:
    if parameters.is_turnstile:
        return (
            "published Cebik 50.5 MHz model reference; 2 m/70 cm starting "
            "dimensions are heuristic; horizontal omni pattern depends on "
            "current balance and ground; phase-line loss, 1:1 balun, matching "
            "section, and harness are not modeled; no absolute gain or "
            "turnstile AR accuracy claim"
        )
    return (
        "M2 geometry reference with ideal 90° loop feed; proprietary "
        "balun/phasing harness, loss, hub plate, and radial azimuth not modeled; "
        "the 2 m loop cut length is derived from the 28 in width; 70 cm "
        "measured skyward gain/AR is modest; no absolute gain, satellite-link, "
        "or commercial-clone claim"
    )


def eggbeater_summary_rows(
    parameters: EggbeaterParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    rows: list[tuple[str, str]] = [
        ("Type", "Eggbeater / Turnstile"),
        ("Variant", parameters.variant_name),
        ("Frequency", f"{parameters.frequency_hz / 1e6:.3f} MHz"),
        ("Height", format_length(parameters.height_m, display_units)),
        ("Top height", format_length(parameters.top_height_m, display_units)),
        ("Crossing separation", format_length(parameters.crossing_separation_m, display_units)),
    ]
    if parameters.is_eggbeater:
        rows.extend(
            [
                (
                    "Loop wire length",
                    format_length(parameters.loop_circumference_m, display_units),
                ),
                (
                    "Loop diameter",
                    format_length(parameters.loop_diameter_m, display_units),
                ),
            ]
        )
        if parameters.reflector_enabled:
            rows.extend(
                [
                    ("Reflector radials", str(parameters.reflector_radial_count)),
                    (
                        "Reflector radial length",
                        format_length(parameters.reflector_radial_length_m, display_units),
                    ),
                    (
                        "Reflector spacing",
                        format_length(parameters.reflector_spacing_m, display_units),
                    ),
                    (
                        "Reflector plane height",
                        format_length(parameters.reflector_plane_height_m, display_units),
                    ),
                ]
            )
        else:
            rows.append(("Reflector", "none"))
        rows.append(
            (
                "Quadrature source",
                f"amplitude x{parameters.ideal_source_amplitude_ratio:.3f}, "
                f"phase {parameters.ideal_source_phase_deg:.1f}°",
            )
        )
    else:
        rows.extend(
            [
                (
                    "Dipole length",
                    format_length(parameters.dipole_length_m, display_units),
                ),
                (
                    "Phase line",
                    f"{parameters.phase_line_electrical_length_deg:g}° electrical, "
                    f"{parameters.phase_line_impedance_ohm:g} Ω, "
                    f"VF {parameters.phase_line_velocity_factor:g}, "
                    f"{format_length(parameters.phase_line_length_m, display_units)}",
                ),
            ]
        )
    rows.extend(
        [
            (
                "Total conductor",
                format_length(parameters.total_conductor_length_m, display_units),
            ),
            ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
            ("Feed", _feed_description(parameters)),
            ("Material", parameters.material.name),
            ("Ground", ground_text(parameters.ground, labeler)),
            ("Limitations", _limitations(parameters)),
        ]
    )
    return tuple(rows)


def eggbeater_construction_section(
    parameters: EggbeaterParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> EggbeaterConstructionSection:
    rows = [
        _row("Type", escape(tr("Eggbeater / Turnstile"))),
        _row("Variant", escape(tr(parameters.variant_name))),
        _row("Frequency", f"{parameters.frequency_hz / 1e6:.3f} MHz"),
        _row("Height", format_length(parameters.height_m, display_units)),
        _row("Top height", format_length(parameters.top_height_m, display_units)),
        _row("Feed height above ground", format_length(feed_height_m, display_units)),
        _row(
            "Crossing separation",
            format_length(parameters.crossing_separation_m, display_units),
        ),
    ]
    if parameters.is_eggbeater:
        rows.extend(
            [
                _row(
                    "Loop wire length",
                    format_length(parameters.loop_circumference_m, display_units),
                ),
                _row(
                    "Loop diameter",
                    format_length(parameters.loop_diameter_m, display_units),
                ),
            ]
        )
        if parameters.reflector_enabled:
            rows.extend(
                [
                    _row("Reflector radials", str(parameters.reflector_radial_count)),
                    _row(
                        "Reflector radial length",
                        format_length(parameters.reflector_radial_length_m, display_units),
                    ),
                    _row(
                        "Reflector spacing",
                        format_length(parameters.reflector_spacing_m, display_units),
                    ),
                ]
            )
    else:
        rows.extend(
            [
                _row(
                    "Dipole length",
                    format_length(parameters.dipole_length_m, display_units),
                ),
                _row(
                    "Phase line",
                    escape(
                        f"{parameters.phase_line_electrical_length_deg:g}° electrical, "
                        f"{parameters.phase_line_impedance_ohm:g} Ω, "
                        f"VF {parameters.phase_line_velocity_factor:g}, "
                        f"{format_length(parameters.phase_line_length_m, display_units)}"
                    ),
                ),
            ]
        )
    rows.append(_row("Feed", escape(tr(_feed_description(parameters)))))
    if parameters.is_eggbeater:
        reflector_text = (
            f"{parameters.reflector_radial_count} x "
            f"{format_length(parameters.reflector_radial_length_m, display_units)} at "
            f"{format_length(parameters.reflector_spacing_m, display_units)} below base"
            if parameters.reflector_enabled
            else "none"
        )
        note = render_note(
            tr,
            "Eggbeater: two orthogonal full-wave loops with {loop} m of wire each "
            "and {diameter} m derived circular diameter, base {height} m above "
            "ground. The canonical model uses an ideal 90° quadrature source pair "
            "(amplitude x{ratio:.3f}, phase {phase:.1f}°) across the loop bottom "
            "gaps; the proprietary commercial balun/phasing harness is not modeled. "
            "Reflector: {reflector}. The 2 m loop cut length is derived from the "
            "manual's 28 in width; the 70 cm measured skyward/AR trend is modest "
            "and manufacturer 5.5 dBic/5.62 dBi figures are not independently "
            "validated. No commercial clone or satellite-link guarantee is made.",
            display_units=display_units,
            loop=f"{parameters.loop_circumference_m:.4f}",
            diameter=f"{parameters.loop_diameter_m:.4f}",
            height=f"{parameters.height_m:.4f}",
            ratio=parameters.ideal_source_amplitude_ratio,
            phase=parameters.ideal_source_phase_deg,
            reflector=reflector_text,
        )
    else:
        note = render_note(
            tr,
            "Turnstile: two horizontal dipoles {length} m long crossed at 90° with "
            "{separation} m vertical modeling separation, centered {height} m above "
            "ground. A lossless {impedance:g} Ω, {electrical:g}° phase line connects "
            "the two dipole centers; its physical length is {line} m at VF "
            "{velocity:g}. The 50.5 MHz Cebik model is the exact reference; 2 m/70 cm "
            "starting dimensions are heuristic. The 1:1 balun, matching section, "
            "phase-line loss, and current-balance errors are not modeled; the "
            "horizontal omni pattern depends on ground and current phase.",
            display_units=display_units,
            length=f"{parameters.dipole_length_m:.4f}",
            separation=f"{parameters.crossing_separation_m:.4f}",
            height=f"{parameters.height_m:.4f}",
            impedance=parameters.phase_line_impedance_ohm,
            electrical=parameters.phase_line_electrical_length_deg,
            line=f"{parameters.phase_line_length_m:.4f}",
            velocity=parameters.phase_line_velocity_factor,
        )
    return EggbeaterConstructionSection(
        feed_rows="\n".join(rows),
        construction_note=note,
    )
