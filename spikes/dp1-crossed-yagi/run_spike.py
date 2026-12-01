# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""DP1 crossed-Yagi NEC spike.

Builds a 2 m five-element NBS/DL6WU base Yagi, copies it into horizontal and
vertical polarization, and runs the NEC2C engine for collocated, longitudinally
offset, and vertically offset geometries. The script writes a JSON record and
a Markdown table next to it.

This is a spike, not production code. It deliberately constructs the model
directly so the two polarizations and the inactive-port terminations can be
varied without changing the domain family.
"""

from __future__ import annotations

import json
import math
from dataclasses import replace
from pathlib import Path
from typing import cast

from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.feed import FeedPoint, Source
from antennadesk.domain.antennas.load import SeriesLoad
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.wire import Wire
from antennadesk.domain.antennas.yagi import nbs_five_element
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.metrics import circular_metrics
from antennadesk.domain.simulation.pattern import max_power_gain_db
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.nec2.input_writer import write_nec2_input
from antennadesk.simulation.nec2.solver import Nec2cSolver

FREQUENCY_HZ = 145_000_000.0
GAP_M = 0.02
REPO_ROOT = Path(__file__).resolve().parents[2]
NEC2C = REPO_ROOT / "spikes" / "phase0" / "build" / "nec2c"
OUT_DIR = Path(__file__).resolve().parent
DRIVEN_ID = "element-2"

BASE = nbs_five_element(frequency_hz=FREQUENCY_HZ, height_m=0.0)
BASE_WIRES = BASE.to_antenna(name="base", include_support=False).wires
DRIVEN_WIRE = next(wire for wire in BASE_WIRES if wire.id == DRIVEN_ID)
DRIVEN_OFFSET_M = DRIVEN_WIRE.length_m / 2.0


def _renamed(wire: Wire, prefix: str) -> Wire:
    return replace(wire, id=f"{prefix}-{wire.id}")


def _shift(wire: Wire, *, dx_m: float = 0.0, dz_m: float = 0.0) -> Wire:
    return replace(
        wire,
        start=replace(
            wire.start,
            x_m=wire.start.x_m + dx_m,
            z_m=wire.start.z_m + dz_m,
        ),
        end=replace(
            wire.end,
            x_m=wire.end.x_m + dx_m,
            z_m=wire.end.z_m + dz_m,
        ),
    )


def _rotate_about_boom(wire: Wire) -> Wire:
    """Rotate a horizontal element 90 degrees around the boom (x) axis."""

    return replace(
        wire,
        start=replace(
            wire.start,
            y_m=-wire.start.z_m,
            z_m=wire.start.y_m,
        ),
        end=replace(
            wire.end,
            y_m=-wire.end.z_m,
            z_m=wire.end.y_m,
        ),
    )


def _split_inactive(
    wire: Wire, *, terminator: str
) -> tuple[tuple[Wire, ...], tuple[SeriesLoad, ...]]:
    """Split an inactive driven element at its center.

    The two halves are the open port. ``short`` adds a zero-length bridge wire
    across the gap; ``terminated`` adds the same bridge with a 50 ohm series
    load. The bridge is deliberately short so it behaves as a gap termination,
    not a long transmission line.
    """

    horizontal = abs(wire.end.y_m - wire.start.y_m) > abs(wire.end.z_m - wire.start.z_m)
    half = wire.length_m / 2.0
    left_end = (
        replace(wire.start, y_m=wire.start.y_m + half - GAP_M / 2.0)
        if horizontal
        else replace(wire.start, z_m=wire.start.z_m + half - GAP_M / 2.0)
    )
    right_start = (
        replace(wire.start, y_m=wire.start.y_m + half + GAP_M / 2.0)
        if horizontal
        else replace(wire.start, z_m=wire.start.z_m + half + GAP_M / 2.0)
    )
    left = replace(wire, id=f"{wire.id}-left", end=left_end)
    right = replace(wire, id=f"{wire.id}-right", start=right_start)
    wires = (left, right)
    loads: tuple[SeriesLoad, ...] = ()
    if terminator in {"short", "terminated"}:
        bridge = Wire(
            id=f"{wire.id}-bridge",
            start=left_end,
            end=right_start,
            radius_m=min(wire.radius_m, 0.0005),
            material=COPPER,
        )
        wires = (*wires, bridge)
        if terminator == "terminated":
            loads = (
                SeriesLoad(
                    id=f"{wire.id}-termination",
                    wire_id=bridge.id,
                    offset_m=0.0,
                    resistance_ohm=50.0,
                ),
            )
    return wires, loads


def _copies(*, geometry: str, delta_m: float) -> tuple[tuple[Wire, ...], tuple[Wire, ...]]:
    horizontal = tuple(_renamed(wire, "H") for wire in BASE_WIRES)
    vertical = tuple(_renamed(_rotate_about_boom(wire), "V") for wire in BASE_WIRES)
    if geometry == "colocated" or delta_m == 0.0:
        return horizontal, vertical
    if geometry == "longitudinal":
        return (
            tuple(_shift(wire, dx_m=-delta_m / 2.0) for wire in horizontal),
            tuple(_shift(wire, dx_m=delta_m / 2.0) for wire in vertical),
        )
    if geometry == "vertical":
        return horizontal, tuple(_shift(wire, dz_m=delta_m) for wire in vertical)
    raise ValueError(f"unknown geometry: {geometry}")


def _inactive(
    wires: tuple[Wire, ...],
    *,
    terminator: str,
) -> tuple[tuple[Wire, ...], tuple[SeriesLoad, ...], str]:
    driven_id = next(wire.id for wire in wires if wire.id.endswith(f"-{DRIVEN_ID}"))
    driven = next(wire for wire in wires if wire.id == driven_id)
    if terminator == "absent":
        return (), (), driven_id
    split, loads = _split_inactive(driven, terminator=terminator)
    return (
        tuple(wire for wire in wires if wire.id != driven_id) + split,
        loads,
        driven_id,
    )


def build_model(
    *,
    geometry: str,
    delta_m: float,
    drive: str,
    inactive_termination: str = "absent",
    cp_phase_deg: float = 90.0,
) -> AntennaModel:
    horizontal, vertical = _copies(geometry=geometry, delta_m=delta_m)
    loads: tuple[SeriesLoad, ...] = ()
    sources: tuple[Source, ...] = ()

    if drive == "H":
        active = horizontal
        inactive, loads, _ = _inactive(
            vertical,
            terminator=inactive_termination,
        )
        wires = (*active, *inactive)
        feed = FeedPoint(wire_id=f"H-{DRIVEN_ID}", offset_m=DRIVEN_OFFSET_M)
    elif drive == "V":
        active = vertical
        inactive, loads, _ = _inactive(
            horizontal,
            terminator=inactive_termination,
        )
        wires = (*inactive, *active)
        feed = FeedPoint(wire_id=f"V-{DRIVEN_ID}", offset_m=DRIVEN_OFFSET_M)
    elif drive == "CP":
        wires = (*horizontal, *vertical)
        feed = FeedPoint(wire_id=f"H-{DRIVEN_ID}", offset_m=DRIVEN_OFFSET_M)
        sources = (
            Source(
                wire_id=f"V-{DRIVEN_ID}",
                offset_m=DRIVEN_OFFSET_M,
                amplitude=1.0,
                phase_deg=cp_phase_deg,
            ),
        )
    else:
        raise ValueError(f"unknown drive mode: {drive}")

    return AntennaModel(
        name=f"dp1-{geometry}-{delta_m * 100:.0f}cm-{drive}-{inactive_termination}",
        design_frequency_hz=FREQUENCY_HZ,
        wires=wires,
        feed=feed,
        loads=loads,
        sources=sources,
    )


def _peak(frequency):  # type: ignore[no-untyped-def]
    points = [
        point
        for point in frequency.far_field
        if point.gain_total_db is not None and math.isfinite(point.gain_total_db)
    ]
    if not points:
        return None
    return max(points, key=lambda point: point.gain_total_db or -math.inf)


def _summary(
    *,
    geometry: str,
    delta_m: float,
    drive: str,
    inactive_termination: str,
    result,
) -> dict[str, object]:
    base = {
        "geometry": geometry,
        "offset_cm": round(delta_m * 100.0, 2),
        "drive": drive,
        "inactive_termination": inactive_termination,
        "status": result.status.value,
        "diagnostics": [diagnostic.code for diagnostic in result.diagnostics],
    }
    if not result.frequencies:
        return {
            **base,
            "primary_z_ohm": None,
            "primary_swr": None,
            "max_gain_db": None,
            "peak_theta_deg": None,
            "peak_phi_deg": None,
            "peak_axial_ratio": None,
            "peak_polarization": None,
            "axial_ratio_db": None,
            "sense": None,
            "cp_gain_db": None,
            "xpd_db": None,
            "source_results": (),
        }
    frequency = result.frequencies[0]
    peak = _peak(frequency)
    circular = circular_metrics(frequency)
    source_rows = tuple(
        {
            "wire_id": source.wire_id,
            "resistance_ohm": source.impedance_ohm.real,
            "reactance_ohm": source.impedance_ohm.imag,
            "power_w": source.power_w,
        }
        for source in frequency.source_results
    )
    return {
        **base,
        "primary_z_ohm": [frequency.impedance_ohm.real, frequency.impedance_ohm.imag],
        "primary_swr": frequency.swr,
        "max_gain_db": max_power_gain_db(frequency.far_field),
        "peak_theta_deg": None if peak is None else peak.theta_deg,
        "peak_phi_deg": None if peak is None else peak.phi_deg,
        "peak_axial_ratio": None if peak is None else peak.axial_ratio,
        "peak_polarization": None if peak is None else peak.polarization,
        "axial_ratio_db": circular.axial_ratio_db,
        "sense": circular.sense,
        "cp_gain_db": circular.cp_gain_db,
        "xpd_db": circular.cross_polar_discrimination_db,
        "source_results": source_rows,
    }


def _row(summary: dict[str, object]) -> str:
    def fmt(value: object, digits: int = 2) -> str:
        if value is None:
            return "—"
        if isinstance(value, float):
            if math.isinf(value):
                return "inf"
            return f"{value:.{digits}f}"
        return str(value)

    z = summary["primary_z_ohm"]
    sources = cast(tuple[dict[str, object], ...], summary["source_results"])
    drive = str(summary["drive"])
    drive_label = drive
    if drive == "CP" and summary.get("cp_phase_deg") is not None:
        drive_label = f"CP {float(summary['cp_phase_deg']):+.0f}"
    if z is None:
        notes = ", ".join(str(code) for code in summary["diagnostics"]) or summary["status"]
        return (
            f"| {summary['geometry']} | {summary['offset_cm']:g} | {drive_label} | "
            f"{summary['inactive_termination']} | — | — | — | — | — | — | — | — | "
            f"{summary['status']}: {notes} |"
        )
    z_values = cast(list[float], z)
    source_text = "; ".join(
        f"{source['wire_id']}: {source['resistance_ohm']:.1f}{source['reactance_ohm']:+.1f}j"
        for source in sources
    )
    if drive in {"H", "V"}:
        axial_ratio = "—"
        sense = "linear"
        cp_gain = "—"
        xpd = "—"
    else:
        axial_ratio = fmt(summary["axial_ratio_db"])
        sense = fmt(summary["sense"])
        cp_gain = fmt(summary["cp_gain_db"])
        xpd = fmt(summary["xpd_db"])
    notes = ", ".join(str(code) for code in summary["diagnostics"])
    return (
        f"| {summary['geometry']} | {summary['offset_cm']:g} | {drive_label} | "
        f"{summary['inactive_termination']} | {z_values[0]:.1f}{z_values[1]:+.1f}j | "
        f"{summary['primary_swr']:.2f} | {fmt(summary['max_gain_db'])} | "
        f"{axial_ratio} | {sense} | {cp_gain} | {xpd} | {source_text} | "
        f"{notes} |"
    )


def main() -> int:
    if not NEC2C.is_file():
        raise SystemExit(f"nec2c not found: {NEC2C}")
    solver = Nec2cSolver(NEC2C)
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(FREQUENCY_HZ),
        far_field=FarFieldRequest(
            theta_count=37,
            phi_count=73,
            phi_stop_deg=360.0,
        ),
        segmentation=SegmentationPolicy(
            wire_segments=(
                ("H-element-2-bridge", 4),
                ("V-element-2-bridge", 4),
            ),
        ),
    )
    cases: list[dict[str, object]] = []

    def run(
        *,
        geometry: str,
        delta_m: float,
        drive: str,
        inactive_termination: str = "absent",
        cp_phase_deg: float = 90.0,
    ) -> None:
        model = build_model(
            geometry=geometry,
            delta_m=delta_m,
            drive=drive,
            inactive_termination=inactive_termination,
            cp_phase_deg=cp_phase_deg,
        )
        result = solver.run(model, spec)
        summary = _summary(
            geometry=geometry,
            delta_m=delta_m,
            drive=drive,
            inactive_termination=inactive_termination,
            result=result,
        )
        summary["cp_phase_deg"] = cp_phase_deg if drive == "CP" else None
        cases.append(summary)
        print(_row(summary))

    # Exact collocation is a diagnostic baseline, not a construction candidate.
    for drive, phase in (("H", 0.0), ("V", 0.0), ("CP", 90.0), ("CP", -90.0)):
        run(geometry="colocated", delta_m=0.0, drive=drive, cp_phase_deg=phase)

    # Symmetric longitudinal offsets are the candidate construction geometry.
    for delta_m in (0.02, 0.05, 0.10):
        for drive, phase in (("H", 0.0), ("V", 0.0), ("CP", 90.0), ("CP", -90.0)):
            run(
                geometry="longitudinal",
                delta_m=delta_m,
                drive=drive,
                inactive_termination="open",
                cp_phase_deg=phase,
            )
        run(
            geometry="longitudinal",
            delta_m=delta_m,
            drive="H",
            inactive_termination="terminated",
        )

    # Vertical offsets are a diagnostic: the vertical elements still cross the
    # horizontal element plane unless the separation exceeds half the element.
    for delta_m in (0.02, 0.05, 0.10):
        for drive, phase in (("H", 0.0), ("CP", 90.0), ("CP", -90.0)):
            run(
                geometry="vertical",
                delta_m=delta_m,
                drive=drive,
                inactive_termination="open",
                cp_phase_deg=phase,
            )

    deck_cases = (
        (
            "colocated-cp-plus90",
            {"geometry": "colocated", "delta_m": 0.0, "drive": "CP", "cp_phase_deg": 90.0},
        ),
        (
            "longitudinal-5cm-h-open",
            {
                "geometry": "longitudinal",
                "delta_m": 0.05,
                "drive": "H",
                "inactive_termination": "open",
            },
        ),
        (
            "longitudinal-5cm-h-terminated",
            {
                "geometry": "longitudinal",
                "delta_m": 0.05,
                "drive": "H",
                "inactive_termination": "terminated",
            },
        ),
        (
            "longitudinal-5cm-cp-plus90",
            {"geometry": "longitudinal", "delta_m": 0.05, "drive": "CP", "cp_phase_deg": 90.0},
        ),
        (
            "longitudinal-5cm-cp-minus90",
            {"geometry": "longitudinal", "delta_m": 0.05, "drive": "CP", "cp_phase_deg": -90.0},
        ),
        (
            "vertical-5cm-cp-plus90",
            {"geometry": "vertical", "delta_m": 0.05, "drive": "CP", "cp_phase_deg": 90.0},
        ),
    )
    decks_dir = OUT_DIR / "decks"
    decks_dir.mkdir(exist_ok=True)
    for name, kwargs in deck_cases:
        deck = write_nec2_input(build_model(**kwargs), spec)
        (decks_dir / f"{name}.nec").write_text(deck.text, encoding="utf-8")

    (OUT_DIR / "results.json").write_text(
        json.dumps(cases, indent=2, sort_keys=True),
        encoding="utf-8",
    )
    header = (
        "| Geometry | Δ cm | Drive | Inactive | Primary Z Ω | SWR | Max gain dBi | "
        "AR dB | Sense | CP gain dBi | XPD dB | Sources | Notes |\n"
        "|---|---:|---|---|---|---:|---:|---:|---|---:|---:|---|---|\n"
    )
    rows = "\n".join(_row(case) for case in cases)
    (OUT_DIR / "results.md").write_text(header + rows + "\n", encoding="utf-8")
    print(f"wrote {OUT_DIR / 'results.json'} and {OUT_DIR / 'results.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
