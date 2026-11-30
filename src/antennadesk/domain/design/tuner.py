# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Bounded tuner matchability checks for a simulated load.

The tuner is a design aid, not a model of a specific commercial ATU. Ranges are
entered by the operator; the domain checks whether a designed L/Pi/T network
fits those ranges and reports the limiting part. Component values can be
snapped to the E12 or E24 series before the check.
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass, replace
from enum import StrEnum

from ..antennas.matching_network import (
    BranchStress,
    LNetwork,
    MatchingNetwork,
    PiNetwork,
    TNetwork,
)
from ..antennas.two_port import dissipative_loss_db
from ..common.reflection import calculate_swr
from ..common.units import ensure_non_negative, ensure_positive
from .smith_chart import MatchingPreviewTopology, design_preview_network

E12 = (1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2)
E24 = (
    1.0,
    1.1,
    1.2,
    1.3,
    1.5,
    1.6,
    1.8,
    2.0,
    2.2,
    2.4,
    2.7,
    3.0,
    3.3,
    3.6,
    3.9,
    4.3,
    4.7,
    5.1,
    5.6,
    6.2,
    6.8,
    7.5,
    8.2,
    9.1,
)


@dataclass(frozen=True, slots=True)
class BranchRatingViolation:
    """A branch whose peak voltage or current exceeds an operator limit."""

    branch: str
    voltage_v: float
    current_a: float
    voltage_limit_v: float | None
    current_limit_a: float | None

    @property
    def voltage_exceeded(self) -> bool:
        return self.voltage_limit_v is not None and self.voltage_v > self.voltage_limit_v

    @property
    def current_exceeded(self) -> bool:
        return self.current_limit_a is not None and self.current_a > self.current_limit_a


class TunerStatus(StrEnum):
    MATCHED = "matched"
    BEST_EFFORT = "best_effort"
    BYPASS = "bypass"
    OUT_OF_RANGE = "out_of_range"
    NO_SOLUTION = "no_solution"


@dataclass(frozen=True, slots=True)
class TunerLimits:
    """Component ranges of the operator's tuner, in canonical SI units."""

    capacitance_min_f: float
    capacitance_max_f: float
    inductance_min_h: float
    inductance_max_h: float

    def __post_init__(self) -> None:
        ensure_non_negative(self.capacitance_min_f, name="capacitance_min_f")
        ensure_non_negative(self.capacitance_max_f, name="capacitance_max_f")
        ensure_non_negative(self.inductance_min_h, name="inductance_min_h")
        ensure_non_negative(self.inductance_max_h, name="inductance_max_h")
        if self.capacitance_min_f > self.capacitance_max_f:
            raise ValueError("capacitance minimum must not exceed its maximum")
        if self.inductance_min_h > self.inductance_max_h:
            raise ValueError("inductance minimum must not exceed its maximum")


@dataclass(frozen=True, slots=True)
class TunerEvaluation:
    status: TunerStatus
    network: MatchingNetwork | None
    input_impedance_ohm: complex | None
    swr: float | None
    loss_db: float | None
    limiting: str | None = None
    input_voltage_v: float | None = None
    input_current_a: float | None = None
    load_voltage_v: float | None = None
    load_current_a: float | None = None
    branch_stresses: tuple[BranchStress, ...] = ()


MAX_SWEEP_POINTS = 25


@dataclass(frozen=True, slots=True)
class TunerSweepResult:
    """Worst evaluated point in a bounded, per-band simulated sweep.

    Only simulated points are evaluated; the sweep never interpolates an
    impedance between them. When a band has more points than ``MAX_SWEEP_POINTS``,
    evenly spaced points are sampled, including both ends of the list.
    """

    frequency_hz: float
    load_impedance_ohm: complex
    evaluation: TunerEvaluation
    sampled_points: int
    available_points: int

    def __post_init__(self) -> None:
        ensure_positive(self.frequency_hz, name="frequency_hz")
        if self.sampled_points < 1:
            raise ValueError("sampled_points must be at least 1")
        if self.available_points < self.sampled_points:
            raise ValueError("available_points must not be less than sampled_points")


def nearest_e_series(value: float, series: str) -> float:
    """Return the nearest E12 or E24 value across the relevant decades."""

    if value <= 0.0:
        raise ValueError("value must be positive")
    if series not in {"e12", "e24"}:
        raise ValueError("series must be e12 or e24")
    base = E12 if series == "e12" else E24
    exponent = math.floor(math.log10(value))
    candidates: list[float] = []
    for decade in (exponent - 1, exponent, exponent + 1):
        factor = 10.0**decade
        candidates.extend(item * factor for item in base)
    return min(candidates, key=lambda candidate: abs(math.log(candidate / value)))


def realize_network(network: MatchingNetwork, series: str) -> MatchingNetwork:
    """Snap every active L/C branch to the requested E-series values."""

    if series == "ideal":
        return network
    if isinstance(network, LNetwork):
        series_l, series_c = _nearest_branch(
            network.series_inductance_h,
            network.series_capacitance_f,
            series,
        )
        shunt_l, shunt_c = _nearest_branch(
            network.shunt_inductance_h,
            network.shunt_capacitance_f,
            series,
        )
        return replace(
            network,
            series_inductance_h=series_l,
            series_capacitance_f=series_c,
            shunt_inductance_h=shunt_l,
            shunt_capacitance_f=shunt_c,
        )
    if isinstance(network, PiNetwork):
        input_l, input_c = _nearest_branch(
            network.input_shunt_inductance_h,
            network.input_shunt_capacitance_f,
            series,
        )
        series_l, series_c = _nearest_branch(
            network.series_inductance_h,
            network.series_capacitance_f,
            series,
        )
        output_l, output_c = _nearest_branch(
            network.output_shunt_inductance_h,
            network.output_shunt_capacitance_f,
            series,
        )
        return replace(
            network,
            input_shunt_inductance_h=input_l,
            input_shunt_capacitance_f=input_c,
            series_inductance_h=series_l,
            series_capacitance_f=series_c,
            output_shunt_inductance_h=output_l,
            output_shunt_capacitance_f=output_c,
        )
    if isinstance(network, TNetwork):
        input_l, input_c = _nearest_branch(
            network.input_series_inductance_h,
            network.input_series_capacitance_f,
            series,
        )
        shunt_l, shunt_c = _nearest_branch(
            network.shunt_inductance_h,
            network.shunt_capacitance_f,
            series,
        )
        output_l, output_c = _nearest_branch(
            network.output_series_inductance_h,
            network.output_series_capacitance_f,
            series,
        )
        return replace(
            network,
            input_series_inductance_h=input_l,
            input_series_capacitance_f=input_c,
            shunt_inductance_h=shunt_l,
            shunt_capacitance_f=shunt_c,
            output_series_inductance_h=output_l,
            output_series_capacitance_f=output_c,
        )
    return network


def evaluate_tuner_match(
    load_impedance_ohm: complex,
    frequency_hz: float,
    limits: TunerLimits,
    topology: MatchingPreviewTopology | str,
    *,
    source_impedance_ohm: float = 50.0,
    loaded_q: float | None = None,
    series: str = "ideal",
    power_w: float = 100.0,
) -> TunerEvaluation:
    """Design a network, snap it if requested, and check the tuner ranges."""

    ensure_positive(frequency_hz, name="frequency_hz")
    ensure_positive(power_w, name="power_w")
    if abs(load_impedance_ohm - source_impedance_ohm) <= max(1e-9, source_impedance_ohm * 1e-9):
        ratings = _port_ratings(
            load_impedance_ohm,
            load_impedance_ohm,
            source_impedance_ohm,
            power_w,
            0.0,
        )
        return TunerEvaluation(
            TunerStatus.MATCHED,
            None,
            load_impedance_ohm,
            calculate_swr(load_impedance_ohm, source_impedance_ohm),
            0.0,
            input_voltage_v=ratings[0],
            input_current_a=ratings[1],
            load_voltage_v=ratings[2],
            load_current_a=ratings[3],
        )
    network = design_preview_network(
        load_impedance_ohm,
        frequency_hz,
        topology,
        source_impedance_ohm=source_impedance_ohm,
        loaded_q=loaded_q,
    )
    if network is None:
        return TunerEvaluation(TunerStatus.NO_SOLUTION, None, None, None, None)
    if series != "ideal":
        network = realize_network(network, series)
    limiting = _limiting_component(network, limits)
    if limiting is not None:
        topology_value = MatchingPreviewTopology(topology)
        best = _best_effort(
            load_impedance_ohm,
            frequency_hz,
            limits,
            source_impedance_ohm,
            topology_value,
            q_factor=loaded_q if loaded_q is not None and loaded_q > 0.0 else None,
        )
        raw_swr = calculate_swr(load_impedance_ohm, source_impedance_ohm)
        if best is not None and best[1] < raw_swr - 0.05:
            best_network, best_swr, best_loss = best
            best_input = best_network.input_impedance(load_impedance_ohm, frequency_hz)
            ratings = _port_ratings(
                load_impedance_ohm,
                best_input,
                source_impedance_ohm,
                power_w,
                best_loss,
            )
            return TunerEvaluation(
                TunerStatus.BEST_EFFORT,
                best_network,
                best_input,
                best_swr,
                best_loss,
                None,
                *ratings,
                branch_stresses=_branch_stresses(
                    best_network,
                    load_impedance_ohm,
                    frequency_hz,
                    best_input,
                    source_impedance_ohm,
                    power_w,
                ),
            )
        ratings = _port_ratings(
            load_impedance_ohm,
            load_impedance_ohm,
            source_impedance_ohm,
            power_w,
            0.0,
        )
        return TunerEvaluation(
            TunerStatus.BYPASS,
            None,
            load_impedance_ohm,
            raw_swr,
            0.0,
            None,
            *ratings,
        )
    input_impedance = network.input_impedance(load_impedance_ohm, frequency_hz)
    loss_db = dissipative_loss_db(
        network.abcd(frequency_hz),
        source_impedance_ohm,
        load_impedance_ohm,
    )
    finite_loss = loss_db if math.isfinite(loss_db) else None
    ratings = _port_ratings(
        load_impedance_ohm,
        input_impedance,
        source_impedance_ohm,
        power_w,
        finite_loss,
    )
    return TunerEvaluation(
        status=TunerStatus.MATCHED if limiting is None else TunerStatus.OUT_OF_RANGE,
        network=network,
        input_impedance_ohm=input_impedance,
        swr=calculate_swr(input_impedance, source_impedance_ohm),
        loss_db=finite_loss,
        limiting=limiting,
        input_voltage_v=ratings[0],
        input_current_a=ratings[1],
        load_voltage_v=ratings[2],
        load_current_a=ratings[3],
        branch_stresses=_branch_stresses(
            network,
            load_impedance_ohm,
            frequency_hz,
            input_impedance,
            source_impedance_ohm,
            power_w,
        ),
    )


def evaluate_tuner_sweep(
    points: Sequence[tuple[float, complex]],
    limits: TunerLimits,
    topology: MatchingPreviewTopology | str,
    *,
    source_impedance_ohm: float = 50.0,
    loaded_q: float | None = None,
    series: str = "ideal",
    power_w: float = 100.0,
    max_points: int = MAX_SWEEP_POINTS,
) -> TunerSweepResult | None:
    """Evaluate a band's simulated points and return its worst match.

    The worst point is the one with the highest achieved SWR; a point with no
    solvable network takes precedence. Ties keep the earliest point in the
    input order, which is the simulation's frequency order.
    """

    if max_points < 1:
        raise ValueError("max_points must be at least 1")
    ordered = tuple(points)
    if not ordered:
        return None
    sampled = _sample_points(ordered, max_points)
    worst: TunerSweepResult | None = None
    for frequency_hz, load_impedance_ohm in sampled:
        evaluation = evaluate_tuner_match(
            load_impedance_ohm,
            frequency_hz,
            limits,
            topology,
            source_impedance_ohm=source_impedance_ohm,
            loaded_q=loaded_q,
            series=series,
            power_w=power_w,
        )
        if worst is None or _is_worse(evaluation, worst.evaluation):
            worst = TunerSweepResult(
                frequency_hz,
                load_impedance_ohm,
                evaluation,
                len(sampled),
                len(ordered),
            )
    return worst


def _sample_points(
    points: tuple[tuple[float, complex], ...],
    max_points: int,
) -> tuple[tuple[float, complex], ...]:
    if len(points) <= max_points:
        return points
    if max_points == 1:
        return (points[0],)
    indices = {round(index * (len(points) - 1) / (max_points - 1)) for index in range(max_points)}
    return tuple(points[index] for index in sorted(indices))


def _is_worse(candidate: TunerEvaluation, reference: TunerEvaluation) -> bool:
    if candidate.swr is None:
        return reference.swr is not None
    if reference.swr is None:
        return False
    if candidate.swr != reference.swr:
        return candidate.swr > reference.swr
    return (candidate.loss_db or 0.0) > (reference.loss_db or 0.0)


def branch_rating_violations(
    stresses: Sequence[BranchStress],
    *,
    voltage_limit_v: float | None = None,
    current_limit_a: float | None = None,
) -> tuple[BranchRatingViolation, ...]:
    """Return branches above the operator's generic peak V/I limits.

    The limits apply to every L/Pi/T branch. They are operator input, not a
    component database; both are optional and a zero-valued limit should be
    passed as ``None`` to disable that check.
    """

    if voltage_limit_v is not None:
        ensure_positive(voltage_limit_v, name="voltage_limit_v")
    if current_limit_a is not None:
        ensure_positive(current_limit_a, name="current_limit_a")
    if voltage_limit_v is None and current_limit_a is None:
        return ()
    violations: list[BranchRatingViolation] = []
    for stress in stresses:
        voltage_exceeded = voltage_limit_v is not None and stress.voltage_v > voltage_limit_v
        current_exceeded = current_limit_a is not None and stress.current_a > current_limit_a
        if voltage_exceeded or current_exceeded:
            violations.append(
                BranchRatingViolation(
                    stress.branch,
                    stress.voltage_v,
                    stress.current_a,
                    voltage_limit_v,
                    current_limit_a,
                )
            )
    return tuple(violations)


def _input_phasors(
    input_impedance_ohm: complex,
    source_impedance_ohm: float,
    power_w: float,
) -> tuple[complex, complex] | None:
    if input_impedance_ohm.real <= 0.0:
        return None
    denominator = source_impedance_ohm + input_impedance_ohm
    if abs(denominator) < 1e-18:
        return None
    source_voltage = math.sqrt(4.0 * power_w * source_impedance_ohm)
    input_current = source_voltage / denominator
    return input_current * input_impedance_ohm, input_current


def _branch_stresses(
    network: MatchingNetwork | None,
    load_impedance_ohm: complex,
    frequency_hz: float,
    input_impedance_ohm: complex,
    source_impedance_ohm: float,
    power_w: float,
) -> tuple[BranchStress, ...]:
    if not isinstance(network, (LNetwork, PiNetwork, TNetwork)):
        return ()
    phasors = _input_phasors(input_impedance_ohm, source_impedance_ohm, power_w)
    if phasors is None:
        return ()
    return network.branch_stresses(load_impedance_ohm, frequency_hz, *phasors)


def _port_ratings(
    load_impedance_ohm: complex,
    input_impedance_ohm: complex,
    source_impedance_ohm: float,
    power_w: float,
    loss_db: float | None,
) -> tuple[float | None, float | None, float | None, float | None]:
    if loss_db is None or load_impedance_ohm.real <= 0.0:
        return (None, None, None, None)
    if abs(source_impedance_ohm + input_impedance_ohm) < 1e-18:
        return (None, None, None, None)
    source_voltage = math.sqrt(4.0 * power_w * source_impedance_ohm)
    input_current = source_voltage / (source_impedance_ohm + input_impedance_ohm)
    input_voltage = input_current * input_impedance_ohm
    input_power = abs(input_current) ** 2 * input_impedance_ohm.real
    if input_power <= 0.0:
        return (None, None, None, None)
    load_power = input_power / (10.0 ** (loss_db / 10.0))
    load_current = math.sqrt(2.0 * load_power / load_impedance_ohm.real)
    load_voltage = load_current * abs(load_impedance_ohm)
    return (
        abs(input_voltage),
        abs(input_current),
        load_voltage,
        load_current,
    )


def _best_effort(
    load_impedance_ohm: complex,
    frequency_hz: float,
    limits: TunerLimits,
    source_impedance_ohm: float,
    topology: MatchingPreviewTopology,
    *,
    q_factor: float | None,
) -> tuple[MatchingNetwork, float, float] | None:
    if topology is MatchingPreviewTopology.L:
        return _best_effort_l(
            load_impedance_ohm,
            frequency_hz,
            limits,
            source_impedance_ohm,
            q_factor=q_factor,
        )
    if topology is MatchingPreviewTopology.PI:
        return _best_effort_pi(
            load_impedance_ohm,
            frequency_hz,
            limits,
            source_impedance_ohm,
            q_factor=q_factor,
        )
    return _best_effort_t(
        load_impedance_ohm,
        frequency_hz,
        limits,
        source_impedance_ohm,
        q_factor=q_factor,
    )


def _best_effort_l(
    load_impedance_ohm: complex,
    frequency_hz: float,
    limits: TunerLimits,
    source_impedance_ohm: float,
    *,
    q_factor: float | None,
) -> tuple[LNetwork, float, float] | None:
    series_l = _range_values(limits.inductance_min_h, limits.inductance_max_h)
    series_c = _range_values(limits.capacitance_min_f, limits.capacitance_max_f)
    shunt_l = series_l
    shunt_c = series_c
    if not (series_l or series_c) or not (shunt_l or shunt_c):
        return None
    best: tuple[LNetwork, float, float] | None = None
    for series_kind, series_values in (("l", series_l), ("c", series_c)):
        for series_value in series_values:
            for shunt_kind, shunt_values in (("l", shunt_l), ("c", shunt_c)):
                for shunt_value in shunt_values:
                    for shunt_at_input in (True, False):
                        network = LNetwork(
                            series_inductance_h=(series_value if series_kind == "l" else 0.0),
                            series_capacitance_f=(series_value if series_kind == "c" else 0.0),
                            shunt_inductance_h=(shunt_value if shunt_kind == "l" else 0.0),
                            shunt_capacitance_f=(shunt_value if shunt_kind == "c" else 0.0),
                            shunt_at_input=shunt_at_input,
                            q_factor=q_factor,
                        )
                        swr = calculate_swr(
                            network.input_impedance(load_impedance_ohm, frequency_hz),
                            source_impedance_ohm,
                        )
                        if best is None or swr < best[1]:
                            loss = dissipative_loss_db(
                                network.abcd(frequency_hz),
                                source_impedance_ohm,
                                load_impedance_ohm,
                            )
                            best = (
                                network,
                                swr,
                                loss if math.isfinite(loss) else 0.0,
                            )
    return best


def _best_effort_pi(
    load_impedance_ohm: complex,
    frequency_hz: float,
    limits: TunerLimits,
    source_impedance_ohm: float,
    *,
    q_factor: float | None,
) -> tuple[PiNetwork, float, float] | None:
    options = _branch_options(limits, count=5)
    if not options:
        return None
    best: tuple[PiNetwork, float, float] | None = None
    for input_l, input_c in options:
        for series_l, series_c in options:
            for output_l, output_c in options:
                network = PiNetwork(
                    input_shunt_inductance_h=input_l,
                    input_shunt_capacitance_f=input_c,
                    series_inductance_h=series_l,
                    series_capacitance_f=series_c,
                    output_shunt_inductance_h=output_l,
                    output_shunt_capacitance_f=output_c,
                    q_factor=q_factor,
                )
                swr = calculate_swr(
                    network.input_impedance(load_impedance_ohm, frequency_hz),
                    source_impedance_ohm,
                )
                if best is None or swr < best[1]:
                    loss = dissipative_loss_db(
                        network.abcd(frequency_hz),
                        source_impedance_ohm,
                        load_impedance_ohm,
                    )
                    best = (network, swr, loss if math.isfinite(loss) else 0.0)
    return best


def _best_effort_t(
    load_impedance_ohm: complex,
    frequency_hz: float,
    limits: TunerLimits,
    source_impedance_ohm: float,
    *,
    q_factor: float | None,
) -> tuple[TNetwork, float, float] | None:
    options = _branch_options(limits, count=5)
    if not options:
        return None
    best: tuple[TNetwork, float, float] | None = None
    for input_l, input_c in options:
        for shunt_l, shunt_c in options:
            for output_l, output_c in options:
                network = TNetwork(
                    input_series_inductance_h=input_l,
                    input_series_capacitance_f=input_c,
                    shunt_inductance_h=shunt_l,
                    shunt_capacitance_f=shunt_c,
                    output_series_inductance_h=output_l,
                    output_series_capacitance_f=output_c,
                    q_factor=q_factor,
                )
                swr = calculate_swr(
                    network.input_impedance(load_impedance_ohm, frequency_hz),
                    source_impedance_ohm,
                )
                if best is None or swr < best[1]:
                    loss = dissipative_loss_db(
                        network.abcd(frequency_hz),
                        source_impedance_ohm,
                        load_impedance_ohm,
                    )
                    best = (network, swr, loss if math.isfinite(loss) else 0.0)
    return best


def _branch_options(
    limits: TunerLimits,
    *,
    count: int,
) -> tuple[tuple[float, float], ...]:
    options: list[tuple[float, float]] = []
    for value in _range_values(
        limits.inductance_min_h,
        limits.inductance_max_h,
        count=count,
    ):
        options.append((value, 0.0))
    for value in _range_values(
        limits.capacitance_min_f,
        limits.capacitance_max_f,
        count=count,
    ):
        options.append((0.0, value))
    return tuple(options)


def _range_values(
    minimum: float,
    maximum: float,
    *,
    count: int = 9,
) -> tuple[float, ...]:
    if maximum <= 0.0:
        return ()
    lower = max(minimum, maximum * 1e-6)
    if lower > maximum:
        return ()
    if lower == maximum:
        return (maximum,)
    ratio = (maximum / lower) ** (1.0 / (count - 1))
    return tuple(lower * ratio**index for index in range(count))


def _nearest_branch(
    inductance_h: float,
    capacitance_f: float,
    series: str,
) -> tuple[float, float]:
    if inductance_h > 0.0:
        return nearest_e_series(inductance_h, series), 0.0
    if capacitance_f > 0.0:
        return 0.0, nearest_e_series(capacitance_f, series)
    return 0.0, 0.0


def _limiting_component(network: MatchingNetwork, limits: TunerLimits) -> str | None:
    for kind, value in _active_components(network):
        if value <= 0.0:
            continue
        if kind == "c":
            if value < limits.capacitance_min_f:
                return "capacitance_min"
            if value > limits.capacitance_max_f:
                return "capacitance_max"
        else:
            if value < limits.inductance_min_h:
                return "inductance_min"
            if value > limits.inductance_max_h:
                return "inductance_max"
    return None


def _active_components(network: MatchingNetwork) -> tuple[tuple[str, float], ...]:
    if isinstance(network, LNetwork):
        return (
            ("l", network.series_inductance_h),
            ("c", network.series_capacitance_f),
            ("l", network.shunt_inductance_h),
            ("c", network.shunt_capacitance_f),
        )
    if isinstance(network, PiNetwork):
        return (
            ("l", network.input_shunt_inductance_h),
            ("c", network.input_shunt_capacitance_f),
            ("l", network.series_inductance_h),
            ("c", network.series_capacitance_f),
            ("l", network.output_shunt_inductance_h),
            ("c", network.output_shunt_capacitance_f),
        )
    if isinstance(network, TNetwork):
        return (
            ("l", network.input_series_inductance_h),
            ("c", network.input_series_capacitance_f),
            ("l", network.shunt_inductance_h),
            ("c", network.shunt_capacitance_f),
            ("l", network.output_series_inductance_h),
            ("c", network.output_series_capacitance_f),
        )
    return ()
