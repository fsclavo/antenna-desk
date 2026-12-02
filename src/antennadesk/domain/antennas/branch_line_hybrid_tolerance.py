# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Deterministic branch-length/impedance corners for the branch-line hybrid.

The analysis is a bounded design-frequency check of the four hybrid arms. It
excludes the two port lines, the per-port matching networks, and the ideal
transformers, which are solved by the full hybrid wrapper. It is not a Monte
Carlo study, a broadband guarantee, or a measured component model.
"""

from __future__ import annotations

import cmath
import math
from dataclasses import dataclass

from .dual_polarization_yagi import (
    DualPolarizationFeedMode,
    DualPolarizationYagiParameters,
)
from .feed_network import NPortNetwork, branch_line_hybrid, solve_feed_network

_MAX_DB = 120.0


@dataclass(frozen=True, slots=True)
class BranchLineHybridToleranceResult:
    """Worst-case hybrid S-parameter metrics over deterministic arm corners."""

    corner_count: int
    nominal_input_return_loss_db: float
    worst_input_return_loss_db: float
    nominal_isolation_db: float
    worst_isolation_db: float
    nominal_amplitude_imbalance_db: float
    worst_amplitude_imbalance_db: float
    nominal_phase_error_deg: float
    worst_phase_error_deg: float


def _db_from_magnitude(magnitude: complex, factor: float) -> float:
    return min(_MAX_DB, -factor * math.log10(max(abs(magnitude), 1e-12)))


def _imbalance_db(first: complex, second: complex) -> float:
    low = max(min(abs(first), abs(second)), 1e-12)
    high = max(abs(first), abs(second), low)
    return min(_MAX_DB, 20.0 * math.log10(high / low))


def _phase_error_deg(horizontal: complex, vertical: complex) -> float:
    if abs(horizontal) <= 1e-15 or abs(vertical) <= 1e-15:
        return 0.0
    phase = math.degrees(cmath.phase(vertical / horizontal))
    return abs((phase - 90.0 + 180.0) % 360.0 - 180.0)


def _isolation_db(
    network: NPortNetwork,
    frequency_hz: float,
    characteristic_impedance_ohm: float,
    isolated_load_ohm: float,
) -> float:
    solution = solve_feed_network(
        network,
        [
            [1.0 / characteristic_impedance_ohm + 0.0j, 0.0j],
            [0.0j, 1.0 / characteristic_impedance_ohm + 0.0j],
        ],
        frequency_hz=frequency_hz,
    )
    internal = network.internal_node_voltages(frequency_hz, solution.port_voltages_v)
    isolated_power_w = 0.5 * abs(internal[0]) ** 2 / isolated_load_ohm
    if solution.input_power_w <= 0.0:
        return 0.0
    return min(
        _MAX_DB,
        10.0 * math.log10(max(solution.input_power_w / isolated_power_w, 1e-12)),
    )


def _metrics(
    parameters: DualPolarizationYagiParameters,
    length_scales: tuple[float, ...],
    impedance_scales: tuple[float, ...],
) -> tuple[float, float, float, float]:
    feed = parameters.feed
    frequency_hz = parameters.hybrid_design_frequency_hz
    characteristic_impedance_ohm = feed.characteristic_impedance_ohm
    isolated_load_ohm = feed.isolated_load_for(characteristic_impedance_ohm)
    network = branch_line_hybrid(
        frequency_hz=frequency_hz,
        system_impedance_ohm=characteristic_impedance_ohm,
        velocity_factor=feed.branch_velocity_factor,
        branch_loss_db_per_100m=feed.branch_loss_db_per_100m,
        isolated_load_ohm=isolated_load_ohm,
        branch_length_scales=length_scales,
        branch_impedance_scales=impedance_scales,
    )
    matrix = network.s_matrix(frequency_hz, characteristic_impedance_ohm)
    input_return_loss_db = _db_from_magnitude(matrix[0][0], 20.0)
    amplitude_imbalance_db = _imbalance_db(matrix[1][0], matrix[2][0])
    phase_error_deg = _phase_error_deg(matrix[1][0], matrix[2][0])
    isolation_db = _isolation_db(
        network,
        frequency_hz,
        characteristic_impedance_ohm,
        isolated_load_ohm,
    )
    return (
        input_return_loss_db,
        isolation_db,
        amplitude_imbalance_db,
        phase_error_deg,
    )


def analyze_branch_line_hybrid_tolerances(
    parameters: DualPolarizationYagiParameters,
) -> BranchLineHybridToleranceResult | None:
    """Return deterministic branch tolerance corners, or None when not applicable."""

    feed = parameters.feed
    if feed.mode is not DualPolarizationFeedMode.BRANCH_LINE_HYBRID:
        return None
    length_tolerance = feed.branch_length_tolerance_pct / 100.0
    impedance_tolerance = feed.branch_impedance_tolerance_pct / 100.0
    if length_tolerance <= 0.0 and impedance_tolerance <= 0.0:
        return None

    nominal = (1.0, 1.0, 1.0, 1.0)
    corners: list[tuple[tuple[float, ...], tuple[float, ...]]] = []
    seen: set[tuple[tuple[float, ...], tuple[float, ...]]] = set()

    def add_corner(
        length_scales: tuple[float, ...],
        impedance_scales: tuple[float, ...],
    ) -> None:
        key = (
            tuple(round(value, 12) for value in length_scales),
            tuple(round(value, 12) for value in impedance_scales),
        )
        if key in seen:
            return
        seen.add(key)
        corners.append((length_scales, impedance_scales))

    add_corner(nominal, nominal)
    if length_tolerance > 0.0:
        add_corner(tuple(1.0 + length_tolerance for _ in range(4)), nominal)
        add_corner(tuple(1.0 - length_tolerance for _ in range(4)), nominal)
        for index in range(4):
            for sign in (1.0, -1.0):
                scales = list(nominal)
                scales[index] = 1.0 + sign * length_tolerance
                add_corner(tuple(scales), nominal)
    if impedance_tolerance > 0.0:
        add_corner(nominal, tuple(1.0 + impedance_tolerance for _ in range(4)))
        add_corner(nominal, tuple(1.0 - impedance_tolerance for _ in range(4)))
        for index in range(4):
            for sign in (1.0, -1.0):
                scales = list(nominal)
                scales[index] = 1.0 + sign * impedance_tolerance
                add_corner(nominal, tuple(scales))
    if length_tolerance > 0.0 and impedance_tolerance > 0.0:
        add_corner(
            tuple(1.0 + length_tolerance for _ in range(4)),
            tuple(1.0 + impedance_tolerance for _ in range(4)),
        )
        add_corner(
            tuple(1.0 - length_tolerance for _ in range(4)),
            tuple(1.0 - impedance_tolerance for _ in range(4)),
        )
        add_corner(
            tuple(1.0 + length_tolerance for _ in range(4)),
            tuple(1.0 - impedance_tolerance for _ in range(4)),
        )
        add_corner(
            tuple(1.0 - length_tolerance for _ in range(4)),
            tuple(1.0 + impedance_tolerance for _ in range(4)),
        )

    results = [
        _metrics(parameters, length_scales, impedance_scales)
        for length_scales, impedance_scales in corners
    ]
    nominal_metrics = results[0]
    return BranchLineHybridToleranceResult(
        corner_count=len(results),
        nominal_input_return_loss_db=nominal_metrics[0],
        worst_input_return_loss_db=min(result[0] for result in results),
        nominal_isolation_db=nominal_metrics[1],
        worst_isolation_db=min(result[1] for result in results),
        nominal_amplitude_imbalance_db=nominal_metrics[2],
        worst_amplitude_imbalance_db=max(result[2] for result in results),
        nominal_phase_error_deg=nominal_metrics[3],
        worst_phase_error_deg=max(result[3] for result in results),
    )
