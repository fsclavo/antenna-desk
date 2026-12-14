# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Report builders for Hexbeam, trap Yagi, quad beam, and Moxon arrays."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from ..domain.antennas.hexbeam import (
    HexbeamBandSetKind,
    HexbeamParameters,
    hexbeam_band_set_kind,
)
from ..domain.antennas.moxon import MoxonParameters
from ..domain.antennas.polarization import Polarization
from ..domain.antennas.quad_beam import QuadBeamParameters
from ..domain.antennas.trap_yagi import TrapYagiParameters
from ..presentation.units import DisplayUnits
from .formatting import format_length, ground_text, render_note
from .localization import Labeler

_HEXBEAM_BAND_SET_LABELS: dict[HexbeamBandSetKind, str] = {
    HexbeamBandSetKind.PUBLISHED: "published G3TXQ",
    HexbeamBandSetKind.SCALED: "reference-scaled",
    HexbeamBandSetKind.CUSTOM: "custom",
}


def hexbeam_band_set_label(parameters: HexbeamParameters) -> str:
    """Return the report label for a multi-band HexBeam band set."""

    kind = hexbeam_band_set_kind(parameters)
    return _HEXBEAM_BAND_SET_LABELS.get(kind, "custom")


@dataclass(frozen=True, slots=True)
class BeamConstructionSection:
    """The rows and note for one beam/array construction sheet."""

    feed_rows: str
    construction_note: str


def _row(label: str, value: str) -> str:
    return f"<tr><th>{label}</th><td>{value}</td></tr>"


def hexbeam_summary_rows(
    parameters: HexbeamParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    rows: list[tuple[str, str]] = [
        ("Type", parameters.template_name),
        (
            "Driver half-length",
            format_length(parameters.driver_half_length_m, display_units),
        ),
        (
            "Reflector half-length",
            format_length(parameters.reflector_half_length_m, display_units),
        ),
        ("Turning radius", format_length(parameters.turning_radius_m, display_units)),
        ("Tip gap", format_length(parameters.tip_gap_m, display_units)),
        ("Overall span", format_length(parameters.overall_span_m, display_units)),
        ("Height", format_length(parameters.height_m, display_units)),
        ("Feed", "center of the M driver"),
        (
            "Total conductor",
            format_length(parameters.total_conductor_length_m, display_units),
        ),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    ]
    if len(parameters.bands) > 1:
        rows.append(("Band set", hexbeam_band_set_label(parameters)))
        rows.append(("Bands", str(len(parameters.bands))))
        rows.append(
            (
                "Feed model",
                "one driven band; other bands passive; coax harness and balun not modeled",
            )
        )
        for band in parameters.bands:
            rows.append(
                (
                    "Band",
                    f"{band.label}: "
                    f"driver {format_length(band.driver_half_length_m, display_units)}"
                    f" · reflector {format_length(band.reflector_half_length_m, display_units)}"
                    f" · tip gap {format_length(band.tip_gap_m, display_units)}"
                    f" · offset {format_length(band.vertical_offset_m, display_units)}",
                )
            )
    return tuple(rows)


def hexbeam_construction_section(
    parameters: HexbeamParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> BeamConstructionSection:
    band_rows = ""
    if len(parameters.bands) > 1:
        band_rows = (
            _row("Band set", hexbeam_band_set_label(parameters))
            + _row("Bands", str(len(parameters.bands)))
            + _row(
                "Feed model",
                "one driven band; other bands passive; coax harness and balun not modeled",
            )
            + "".join(
                _row(
                    "Band",
                    f"{band.label}: "
                    f"driver {format_length(band.driver_half_length_m, display_units)}"
                    f" · reflector {format_length(band.reflector_half_length_m, display_units)}"
                    f" · tip gap {format_length(band.tip_gap_m, display_units)}"
                    f" · offset {format_length(band.vertical_offset_m, display_units)}",
                )
                for band in parameters.bands
            )
        )
    feed_rows = "\n".join(
        (
            _row("Type", parameters.template_name),
            _row(
                "Driver half-length",
                format_length(parameters.driver_half_length_m, display_units),
            ),
            _row(
                "Reflector half-length",
                format_length(parameters.reflector_half_length_m, display_units),
            ),
            _row(
                "Turning radius",
                format_length(parameters.turning_radius_m, display_units),
            ),
            _row("Tip gap", format_length(parameters.tip_gap_m, display_units)),
            _row("Overall span", format_length(parameters.overall_span_m, display_units)),
            band_rows,
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Build an M-shaped driver with {driver} m half-lengths and a U-shaped "
        "reflector with {reflector} m half-lengths on a six-spreader frame "
        "with a {turning} m turning radius. Set the tip gap to {tip_gap} m and "
        "feed the center of the M. The reflector wraps the rear three sides; "
        "the frame, spreader sag, feed balun, and multi-band nesting are not "
        "modeled.",
        display_units=display_units,
        driver=f"{parameters.driver_half_length_m:.4f}",
        reflector=f"{parameters.reflector_half_length_m:.4f}",
        turning=f"{parameters.turning_radius_m:.4f}",
        tip_gap=f"{parameters.tip_gap_m:.4f}",
    )
    return BeamConstructionSection(feed_rows, construction_note)


def trap_yagi_summary_rows(
    parameters: TrapYagiParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    rows: list[tuple[str, str]] = [
        ("Type", parameters.template_name),
        ("Elements", str(parameters.element_count)),
        ("Driven element", format_length(parameters.driven_length_m, display_units)),
        ("Reflector element", format_length(parameters.reflector_length_m, display_units)),
        (
            "Reflector spacing",
            format_length(parameters.reflector_spacing_m, display_units),
        ),
        ("Boom length", format_length(parameters.boom_length_m, display_units)),
        ("Trap inset", format_length(parameters.trap_inset_m, display_units)),
        ("Trap frequency", f"{parameters.trap_frequency_hz / 1e6:.3f} MHz"),
        ("Trap inductance", f"{parameters.trap_inductance_h * 1e6:.3f} µH"),
        ("Height", format_length(parameters.height_m, display_units)),
        ("Feed", "driven element center"),
        ("Ground", ground_text(parameters.ground, labeler)),
    ]
    if parameters.element_count == 3:
        rows.insert(
            4,
            ("Director element", format_length(parameters.director_length_m, display_units)),
        )
        rows.insert(
            6,
            (
                "Director spacing",
                format_length(parameters.director_spacing_m, display_units),
            ),
        )
    return tuple(rows)


def trap_yagi_construction_section(
    parameters: TrapYagiParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> BeamConstructionSection:
    feed_rows = "\n".join(
        (
            _row("Type", escape(tr(parameters.template_name))),
            _row("Elements", str(parameters.element_count)),
            _row(
                "Driven element",
                format_length(parameters.driven_length_m, display_units),
            ),
            _row(
                "Reflector element",
                format_length(parameters.reflector_length_m, display_units),
            ),
            _row("Boom length", format_length(parameters.boom_length_m, display_units)),
            _row("Trap inset", format_length(parameters.trap_inset_m, display_units)),
            _row("Trap frequency", f"{parameters.trap_frequency_hz / 1e6:.3f} MHz"),
            _row(
                "Trap inductance",
                f"{parameters.trap_inductance_h * 1e6:.3f} µH",
            ),
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Build {count} Yagi elements with the driven element at {driven} m and "
        "the reflector at {reflector} m. Fit a parallel LC trap on each side "
        "of every element at {inset} m from its center, using {inductance} µH "
        "and the capacitance for {frequency} MHz. The trap model is ideal; boom "
        "mounting, trap loss, feed line, and matching network are not modeled.",
        display_units=display_units,
        count=parameters.element_count,
        driven=f"{parameters.driven_length_m:.4f}",
        reflector=f"{parameters.reflector_length_m:.4f}",
        inset=f"{parameters.trap_inset_m:.4f}",
        inductance=f"{parameters.trap_inductance_h * 1e6:.3f}",
        frequency=f"{parameters.trap_frequency_hz / 1e6:.3f}",
    )
    return BeamConstructionSection(feed_rows, construction_note)


def quad_beam_summary_rows(
    parameters: QuadBeamParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    rows: list[tuple[str, str]] = [
        ("Type", parameters.template_name),
        ("Loops", str(parameters.element_count)),
        ("Driven loop side", format_length(parameters.loop_side_m, display_units)),
        ("Reflector side", format_length(parameters.reflector_side_m, display_units)),
        (
            "Reflector spacing",
            format_length(parameters.reflector_spacing_m, display_units),
        ),
        ("Boom length", format_length(parameters.boom_length_m, display_units)),
        ("Height", format_length(parameters.height_m, display_units)),
        ("Feed", "driven loop side midpoint"),
        ("Polarization", "horizontal"),
        (
            "Total conductor",
            format_length(parameters.total_conductor_length_m, display_units),
        ),
        ("Feed transformer", f"{parameters.transformer_ratio:g}:1"),
        ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
        ("Ground", ground_text(parameters.ground, labeler)),
    ]
    if parameters.element_count == 3:
        rows.insert(
            4,
            ("Director side", format_length(parameters.director_side_m, display_units)),
        )
        rows.insert(
            5,
            (
                "Director spacing",
                format_length(parameters.director_spacing_m, display_units),
            ),
        )
    return tuple(rows)


def quad_beam_construction_section(
    parameters: QuadBeamParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> BeamConstructionSection:
    director_note = (
        tr(
            " The director loop is {side} per side at {spacing} in front of the driven loop.",
            side=format_length(parameters.director_side_m, display_units),
            spacing=format_length(parameters.director_spacing_m, display_units),
        )
        if parameters.element_count == 3
        else ""
    )
    feed_rows = "\n".join(
        (
            _row("Type", escape(tr(parameters.template_name))),
            _row("Loops", str(parameters.element_count)),
            _row(
                "Driven loop side",
                format_length(parameters.loop_side_m, display_units),
            ),
            _row(
                "Reflector side",
                format_length(parameters.reflector_side_m, display_units),
            ),
            _row(
                "Reflector spacing",
                format_length(parameters.reflector_spacing_m, display_units),
            ),
            _row("Boom length", format_length(parameters.boom_length_m, display_units)),
            _row("Height", format_length(parameters.height_m, display_units)),
            _row("Feed transformer", f"{parameters.transformer_ratio:g}:1"),
            _row(
                "Feed height above ground",
                format_length(parameters.feed_height_m, display_units),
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
        "Build {count} square loops with the driven loop at {side} m per side "
        "and the reflector at {reflector} m per side. Set the reflector "
        "{spacing} m behind the driven loop.{director_note} Feed the midpoint "
        "of the driven loop's left vertical side and keep the loops square. "
        "The boom, spreaders, mast, and any additional matching network are "
        "not modeled; the feed transformer is ideal. Tune the match for the "
        "installed antenna.{transformer_note}",
        display_units=display_units,
        count=parameters.element_count,
        side=f"{parameters.loop_side_m:.4f}",
        reflector=f"{parameters.reflector_side_m:.4f}",
        spacing=f"{parameters.reflector_spacing_m:.4f}",
        director_note=director_note,
        transformer_note=transformer_note,
    )
    return BeamConstructionSection(feed_rows, construction_note)


def moxon_summary_rows(
    parameters: MoxonParameters,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str], ...]:
    rows: list[tuple[str, str]] = [
        ("Type", "Moxon rectangle"),
        ("Element width", format_length(parameters.width_m, display_units)),
        ("Element spacing", format_length(parameters.depth_m, display_units)),
        ("Reflector tip", format_length(parameters.reflector_tip_m, display_units)),
        ("Driven tip", format_length(parameters.driven_tip_m, display_units)),
        ("Tip gap", format_length(parameters.gap_m, display_units)),
        ("Polarization", parameters.polarization.value),
        ("Boom height", format_length(parameters.height_m, display_units)),
    ]
    if parameters.polarization is Polarization.VERTICAL:
        rows.append(("Lowest edge", format_length(parameters.lowest_edge_m, display_units)))
    rows.extend(
        (
            ("Azimuth", f"{parameters.azimuth_deg:.1f}°"),
            ("Ground", ground_text(parameters.ground, labeler)),
        )
    )
    return tuple(rows)


def moxon_construction_section(
    parameters: MoxonParameters,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> BeamConstructionSection:
    feed_rows = "\n".join(
        (
            _row("Element width", format_length(parameters.width_m, display_units)),
            _row("Element spacing", format_length(parameters.depth_m, display_units)),
            _row(
                "Reflector tip",
                format_length(parameters.reflector_tip_m, display_units),
            ),
            _row("Driven tip", format_length(parameters.driven_tip_m, display_units)),
            _row("Tip gap", format_length(parameters.gap_m, display_units)),
            _row(
                "Feed height above ground",
                format_length(feed_height_m, display_units),
            ),
        )
    )
    construction_note = render_note(
        tr,
        "Build a Moxon rectangle with {width} m elements, {depth} m spacing, "
        "and bent tips leaving a {gap} m gap.",
        display_units=display_units,
        width=f"{parameters.width_m:.4f}",
        depth=f"{parameters.depth_m:.4f}",
        gap=f"{parameters.gap_m:.4f}",
    )
    return BeamConstructionSection(feed_rows, construction_note)
