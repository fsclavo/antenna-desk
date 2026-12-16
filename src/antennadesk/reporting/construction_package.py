# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Construction package rows: as-built, hardware BOM, coils, and checklist."""

from __future__ import annotations

from dataclasses import dataclass

from ..domain.antennas.eggbeater import EggbeaterParameters
from ..domain.antennas.flower_pot import FlowerPotParameters
from ..domain.antennas.load import ParallelLoad, SeriesLoad
from ..domain.antennas.phased_beam import PhasedBeamParameters
from ..domain.antennas.stacked_yagi import (
    StackedYagiFeedMode,
    StackedYagiParameters,
)
from ..domain.antennas.terminated_loop import TerminatedLoopParameters
from ..domain.environment.ground import GroundKind
from ..domain.projects.construction import (
    CONSTRUCTION_CHECKLIST_KEYS,
    ConstructionRecord,
)
from ..domain.projects.project import DesignVariant, Project
from ..presentation.units import DisplayUnits
from .formatting import format_length
from .localization import Labeler, identity_labeler

BEAM_TYPES = frozenset(
    {
        "yagi",
        "stacked_yagi",
        "dual_polarization_yagi",
        "moxon",
        "log_periodic",
        "hexbeam",
        "trap_yagi",
        "quad_beam",
        "quagi",
        "phased_beam",
    }
)

CHECKLIST_LABELS_EN: dict[str, str] = {
    "prepare_drawings": "Prepare the construction drawing and wire schedule.",
    "check_dimensions": "Check every dimension against the design before cutting.",
    "inspect_insulators": "Inspect insulators, supports, and hardware for damage.",
    "check_feedpoint": "Check the feedpoint, balun/unun, and strain relief.",
    "seal_connectors": "Seal outdoor connectors and route the coax safely.",
    "check_supports": "Check mast, guy lines, and clearances.",
    "verify_grounding": "Verify station and antenna grounding.",
    "measure_swr": "Measure SWR and resonance with the installed feed line.",
    "record_measurement": "Record the measurement session in the project.",
    "update_as_built": "Update the as-built dimensions and notes.",
}


@dataclass(frozen=True, slots=True)
class HardwareBomRow:
    """One practical hardware line with a stable cost key."""

    key: str
    label: str
    quantity: str
    unit: str
    note: str


def _as_built_length(
    value_m: float | None,
    display_units: DisplayUnits | None,
    *,
    signed: bool = False,
) -> str:
    if value_m is None:
        return "—"
    if display_units is None:
        return f"{value_m:+.3f} m" if signed else f"{value_m:.3f} m"
    text = display_units.format_length(value_m, trim=False)
    if signed and value_m > 0.0:
        return f"+{text}"
    return text


def as_built_rows(
    record: ConstructionRecord | None,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str, str, str, str], ...]:
    """Return measured dimension rows for the construction sheet."""

    if record is None:
        return ()
    tr = labeler or identity_labeler
    rows: list[tuple[str, str, str, str, str]] = []
    for dimension in record.dimensions:
        design = _as_built_length(dimension.design_value_m, display_units)
        actual = _as_built_length(dimension.actual_value_m, display_units)
        difference = "—"
        if dimension.design_value_m is not None and dimension.actual_value_m is not None:
            difference = _as_built_length(
                dimension.actual_value_m - dimension.design_value_m,
                display_units,
                signed=True,
            )
        rows.append(
            (
                dimension.label,
                design,
                actual,
                difference,
                tr(dimension.notes),
            )
        )
    return tuple(rows)


def hardware_bom_items(
    project: Project,
    design: DesignVariant,
) -> tuple[HardwareBomRow, ...]:
    """Return the practical hardware BOM with stable cost keys."""

    parameters = design.parameters
    beam = design.antenna_type in BEAM_TYPES
    wires = design.antenna.wires
    loads = design.antenna.loads
    trap_count = sum(isinstance(load, ParallelLoad) for load in loads)
    coil_count = sum(isinstance(load, SeriesLoad) and load.inductance_h > 0.0 for load in loads)
    radial_count = int(getattr(parameters, "radial_count", 0) or 0)
    ground = getattr(parameters, "ground", None)
    ground_rod = (
        "1"
        if (ground is not None and ground.kind is GroundKind.FINITE)
        or (isinstance(parameters, TerminatedLoopParameters) and parameters.is_k9ay)
        else "0"
    )
    phase_line_length_m = (
        sum(parameters.feed.line_length_for_level(index) for index in range(parameters.count))
        if isinstance(parameters, StackedYagiParameters)
        and parameters.feed.mode is not StackedYagiFeedMode.IDEAL
        else 0.0
    )
    rows: list[HardwareBomRow] = [
        HardwareBomRow(
            key="antenna_conductor",
            label="Antenna conductor",
            quantity=f"{sum(w.length_m for w in wires):.2f}",
            unit="m",
            note="From the conductor BOM",
        ),
        HardwareBomRow(
            key="element_clamps" if beam else "end_insulators",
            label="Element clamps" if beam else "End insulators",
            quantity=str(len(wires)) if beam else "2",
            unit="pcs",
            note="Starting estimate",
        ),
        HardwareBomRow(
            key="boom",
            label="Boom",
            quantity=(
                str(getattr(parameters, "count", 1))
                if design.antenna_type == "stacked_yagi"
                else ("1" if beam else "0")
            ),
            unit="pcs",
            note="Starting estimate" if beam else "—",
        ),
        *(
            [
                HardwareBomRow(
                    key="phase_line",
                    label="Phased-beam phase line",
                    quantity=f"{parameters.phase_line_length_m:.2f}",
                    unit="m",
                    note=(
                        f"{parameters.phase_line_impedance_ohm:.0f} Ω, "
                        f"VF {parameters.phase_line_velocity_factor:.2f}, half twist"
                    ),
                ),
            ]
            if isinstance(parameters, PhasedBeamParameters) and parameters.is_zl_special
            else []
        ),
        *(
            [
                HardwareBomRow(
                    key="feed_harness",
                    label="Eggbeater quadrature feed (ideal)",
                    quantity="1",
                    unit="pcs",
                    note=(
                        "90° ideal source pair, amplitude "
                        f"x{parameters.ideal_source_amplitude_ratio:.3f}; "
                        "proprietary balun/phasing harness not modeled"
                    ),
                ),
            ]
            if isinstance(parameters, EggbeaterParameters) and parameters.is_eggbeater
            else [
                HardwareBomRow(
                    key="phase_line",
                    label="Turnstile phase line",
                    quantity=f"{parameters.phase_line_length_m:.2f}",
                    unit="m",
                    note=(
                        f"{parameters.phase_line_impedance_ohm:g} Ω, "
                        f"VF {parameters.phase_line_velocity_factor:g}, "
                        f"{parameters.phase_line_electrical_length_deg:g}° electrical"
                    ),
                ),
            ]
            if isinstance(parameters, EggbeaterParameters) and parameters.is_turnstile
            else []
        ),
        *(
            [
                HardwareBomRow(
                    key="termination_resistor",
                    label="Termination resistor",
                    quantity="1",
                    unit="pcs",
                    note=(
                        f"{parameters.termination_resistance_ohm:g} Ω"
                        + (
                            f", X {parameters.termination_reactance_ohm:+g} Ω"
                            if parameters.termination_reactance_ohm
                            else ""
                        )
                    ),
                ),
            ]
            if isinstance(parameters, TerminatedLoopParameters)
            else []
        ),
        *(
            [
                HardwareBomRow(
                    key="splitter",
                    label="Splitter",
                    quantity="1",
                    unit="pcs",
                    note="Ideal N-way splitter" if beam else "—",
                ),
                HardwareBomRow(
                    key="phase_line",
                    label="Phase-line coax",
                    quantity=f"{phase_line_length_m:.2f}",
                    unit="m",
                    note="From the feed network",
                ),
            ]
            if isinstance(parameters, StackedYagiParameters)
            and parameters.feed.mode is not StackedYagiFeedMode.IDEAL
            else []
        ),
        HardwareBomRow(
            key="feedpoint_support",
            label="Feedpoint support / insulator",
            quantity="1",
            unit="pcs",
            note="—",
        ),
        *(
            [
                HardwareBomRow(
                    key="coax_radiator",
                    label="Coax radiator",
                    quantity=f"{parameters.physical_total_length_m:.2f}",
                    unit="m",
                    note="Physical top + bottom cuts",
                ),
                HardwareBomRow(
                    key="support_conduit",
                    label="Support conduit",
                    quantity=f"{parameters.physical_total_length_m:.2f}",
                    unit="m",
                    note="Non-conductive; starting estimate",
                ),
                HardwareBomRow(
                    key="common_mode_choke",
                    label="Common-mode choke",
                    quantity="1",
                    unit="pcs",
                    note="Construction item; choke impedance not modeled",
                ),
                HardwareBomRow(
                    key="choke_former",
                    label="Choke former",
                    quantity="1",
                    unit="pcs",
                    note="Construction item; verify the published winding",
                ),
                HardwareBomRow(
                    key="end_cap",
                    label="End cap",
                    quantity="1",
                    unit="pcs",
                    note="—",
                ),
                HardwareBomRow(
                    key="feedpoint_seal",
                    label="Feedpoint seal",
                    quantity="1",
                    unit="pcs",
                    note="Seal and strain relief",
                ),
            ]
            if isinstance(parameters, FlowerPotParameters)
            else []
        ),
        HardwareBomRow(
            key="mast",
            label="Mast or support",
            quantity="1",
            unit="pcs",
            note="—",
        ),
        HardwareBomRow(
            key="coax_connector",
            label="Coaxial connector",
            quantity="2",
            unit="pcs",
            note="—",
        ),
        HardwareBomRow(
            key="balun",
            label="Balun / unun",
            quantity=(
                "1"
                if project.balun_loss is not None
                or float(getattr(parameters, "transformer_ratio", 1.0)) != 1.0
                else "0"
            ),
            unit="pcs",
            note="Use the transformer or balun in the design",
        ),
        HardwareBomRow(
            key="radial_wire",
            label="Radial wire",
            quantity=str(radial_count),
            unit="wires",
            note="Radial system" if radial_count else "—",
        ),
        HardwareBomRow(
            key="ground_rod",
            label="Ground rod",
            quantity=ground_rod,
            unit="pcs",
            note="Verify the local grounding requirement",
        ),
        HardwareBomRow(
            key="trap",
            label="Trap",
            quantity=str(trap_count),
            unit="pcs",
            note="From the load table",
        ),
        HardwareBomRow(
            key="loading_coil",
            label="Loading coil",
            quantity=str(coil_count),
            unit="pcs",
            note="From the load table",
        ),
        HardwareBomRow(
            key="guy_line",
            label="Guy line / support rope",
            quantity="1",
            unit="set",
            note="Starting estimate",
        ),
    ]
    return tuple(rows)


def hardware_bom_display_items(
    project: Project,
    design: DesignVariant,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str, str, str, str], ...]:
    """Return key-preserving hardware BOM rows in the report length unit.

    Quantities measured in metres share one table unit so the Unit column is
    internally consistent. The canonical ``hardware_bom_items`` rows are left
    untouched for cost calculations and machine-readable exports.
    """

    tr = labeler or identity_labeler
    items = hardware_bom_items(project, design)
    length_values = [float(row.quantity) for row in items if row.unit == "m"]
    table_unit = display_units.table_unit(length_values) if display_units is not None else "m"
    rows: list[tuple[str, str, str, str, str]] = []
    for row in items:
        quantity = row.quantity
        unit = row.unit
        if display_units is not None and unit == "m":
            quantity = display_units.format_number(
                float(quantity),
                unit=table_unit,
                trim=False,
            )
            unit = table_unit
        rows.append((row.key, tr(row.label), quantity, unit, tr(row.note)))
    return tuple(rows)


def hardware_bom_rows(
    project: Project,
    design: DesignVariant,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str, str, str], ...]:
    """Return the translated practical hardware BOM for the design."""

    return tuple(
        (label, quantity, unit, note)
        for _key, label, quantity, unit, note in hardware_bom_display_items(
            project,
            design,
            labeler,
            display_units,
        )
    )


def coil_trap_rows(
    design: DesignVariant,
    labeler: Labeler | None = None,
    display_units: DisplayUnits | None = None,
) -> tuple[tuple[str, str, str, str, str, str, str], ...]:
    """Return target values for every loading coil and trap."""

    tr = labeler or identity_labeler
    rows: list[tuple[str, str, str, str, str, str, str]] = []
    for load in design.antenna.loads:
        if isinstance(load, ParallelLoad):
            kind = tr("Trap")
            capacitance = f"{load.capacitance_f * 1e12:.3f} pF"
        elif isinstance(load, SeriesLoad) and load.inductance_h > 0.0:
            kind = tr("Loading coil")
            capacitance = "—"
        else:
            continue
        rows.append(
            (
                kind,
                load.wire_id,
                format_length(load.offset_m, display_units, decimals=3),
                f"{load.inductance_h * 1e6:.3f} µH",
                capacitance,
                f"{load.resistance_ohm:.3f} Ω",
                tr("Target value; verify with the solver and a measurement"),
            )
        )
    return tuple(rows)


def checklist_rows(
    record: ConstructionRecord | None,
    labeler: Labeler | None = None,
) -> tuple[tuple[str, bool], ...]:
    """Return the construction checklist in stable order."""

    tr = labeler or identity_labeler
    checked = record.checked_keys() if record is not None else frozenset()
    return tuple(
        (
            tr(CHECKLIST_LABELS_EN[key]),
            key in checked,
        )
        for key in CONSTRUCTION_CHECKLIST_KEYS
    )
