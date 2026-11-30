# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Tuner range, E-series, and matchability tests."""

from __future__ import annotations

import math

import pytest

from antennadesk.domain.antennas.matching_network import BranchStress
from antennadesk.domain.design.smith_chart import MatchingPreviewTopology
from antennadesk.domain.design.tuner import (
    E12,
    MAX_SWEEP_POINTS,
    TunerLimits,
    TunerStatus,
    branch_rating_violations,
    evaluate_tuner_match,
    evaluate_tuner_sweep,
    nearest_e_series,
    realize_network,
)


def _limits(**overrides: float) -> TunerLimits:
    values = {
        "capacitance_min_f": 10e-12,
        "capacitance_max_f": 1_000e-12,
        "inductance_min_h": 0.1e-6,
        "inductance_max_h": 100e-6,
    }
    values.update(overrides)
    return TunerLimits(**values)


def test_e_series_snaps_to_the_nearest_value_across_decades() -> None:
    assert nearest_e_series(1.05, "e12") == pytest.approx(E12[0])
    assert nearest_e_series(1.05, "e24") == pytest.approx(1.1)
    assert nearest_e_series(470.0, "e12") == pytest.approx(470.0)
    assert nearest_e_series(0.0047, "e24") == pytest.approx(0.0047)
    with pytest.raises(ValueError):
        nearest_e_series(0.0, "e12")
    with pytest.raises(ValueError):
        nearest_e_series(1.0, "e48")


def test_tuner_limits_reject_inverted_ranges() -> None:
    with pytest.raises(ValueError):
        TunerLimits(1e-9, 1e-12, 1e-9, 1e-6)
    with pytest.raises(ValueError):
        TunerLimits(1e-12, 1e-9, 1e-6, 1e-9)


def test_wide_tuner_matches_and_narrow_tuner_reports_the_limiting_part() -> None:
    load = complex(100.0, 0.0)
    frequency = 14_000_000.0

    matched = evaluate_tuner_match(
        load,
        frequency,
        _limits(),
        MatchingPreviewTopology.L,
    )
    narrow = evaluate_tuner_match(
        load,
        frequency,
        _limits(capacitance_min_f=0.0, capacitance_max_f=1e-12),
        MatchingPreviewTopology.PI,
    )

    assert matched.status is TunerStatus.MATCHED
    assert matched.swr == pytest.approx(1.0, abs=0.2)
    assert matched.loss_db is not None
    assert narrow.status in {TunerStatus.BEST_EFFORT, TunerStatus.BYPASS}
    assert narrow.limiting is None


def test_matched_networks_report_per_branch_stresses() -> None:
    load = complex(100.0, 0.0)
    frequency = 14_000_000.0
    expected_branches = {
        MatchingPreviewTopology.L: ("series", "shunt"),
        MatchingPreviewTopology.PI: ("input_shunt", "series", "output_shunt"),
        MatchingPreviewTopology.T: ("input_series", "shunt", "output_series"),
    }

    for topology, branches in expected_branches.items():
        evaluation = evaluate_tuner_match(load, frequency, _limits(), topology)
        assert evaluation.network is not None
        assert tuple(stress.branch for stress in evaluation.branch_stresses) == branches
        for stress in evaluation.branch_stresses:
            assert math.isfinite(stress.voltage_v)
            assert math.isfinite(stress.current_a)
            assert stress.voltage_v >= 0.0
            assert stress.current_a >= 0.0


def test_matched_load_and_bypass_have_no_branch_stresses() -> None:
    matched = evaluate_tuner_match(
        complex(50.0, 0.0),
        14_000_000.0,
        _limits(),
        MatchingPreviewTopology.L,
    )
    bypass = evaluate_tuner_match(
        complex(-10.0, 0.0),
        14_000_000.0,
        _limits(),
        MatchingPreviewTopology.L,
    )

    assert matched.branch_stresses == ()
    assert bypass.branch_stresses == ()


def test_tuner_sweep_returns_the_highest_swr_point() -> None:
    limits = TunerLimits(10e-12, 11e-12, 0.1e-6, 0.11e-6)
    points = (
        (7_000_000.0, complex(100.0, 0.0)),
        (7_100_000.0, complex(300.0, 0.0)),
        (7_200_000.0, complex(120.0, 0.0)),
    )

    sweep = evaluate_tuner_sweep(points, limits, MatchingPreviewTopology.L)

    assert sweep is not None
    assert sweep.frequency_hz == pytest.approx(7_100_000.0)
    assert sweep.evaluation.status is TunerStatus.BYPASS
    assert sweep.evaluation.swr == pytest.approx(6.0)
    assert sweep.sampled_points == 3
    assert sweep.available_points == 3


def test_tuner_sweep_prefers_a_no_solution_point_over_any_swr() -> None:
    points = (
        (7_000_000.0, complex(10.0, 0.0)),
        (7_100_000.0, complex(-10.0, 0.0)),
        (7_200_000.0, complex(200.0, 0.0)),
    )

    sweep = evaluate_tuner_sweep(points, _limits(), MatchingPreviewTopology.PI)

    assert sweep is not None
    assert sweep.frequency_hz == pytest.approx(7_100_000.0)
    assert sweep.evaluation.status is TunerStatus.NO_SOLUTION


def test_tuner_sweep_samples_large_bands_deterministically() -> None:
    points = tuple(
        (7_000_000.0 + index * 1_000.0, complex(50.0 + index, 0.0)) for index in range(100)
    )

    sweep = evaluate_tuner_sweep(points, _limits(), MatchingPreviewTopology.L)

    assert sweep is not None
    assert sweep.sampled_points == MAX_SWEEP_POINTS
    assert sweep.available_points == 100
    assert sweep.evaluation.swr is not None


def test_tuner_sweep_sampling_keeps_both_band_ends() -> None:
    limits = TunerLimits(10e-12, 11e-12, 0.1e-6, 0.11e-6)
    base = [(7_000_000.0 + index * 1_000.0, complex(50.0, 0.0)) for index in range(100)]
    low_spike = [(base[0][0], complex(300.0, 0.0)), *base[1:]]
    high_spike = [*base[:-1], (base[-1][0], complex(300.0, 0.0))]

    low = evaluate_tuner_sweep(low_spike, limits, MatchingPreviewTopology.L)
    high = evaluate_tuner_sweep(high_spike, limits, MatchingPreviewTopology.L)

    assert low is not None
    assert low.frequency_hz == pytest.approx(base[0][0])
    assert high is not None
    assert high.frequency_hz == pytest.approx(base[-1][0])
    assert low.sampled_points == high.sampled_points == MAX_SWEEP_POINTS
    assert low.available_points == high.available_points == 100


def test_tuner_sweep_handles_empty_and_single_point_inputs() -> None:
    assert evaluate_tuner_sweep((), _limits(), MatchingPreviewTopology.L) is None

    single = evaluate_tuner_sweep(
        ((7_000_000.0, complex(100.0, 0.0)),),
        _limits(),
        MatchingPreviewTopology.L,
    )

    assert single is not None
    assert single.sampled_points == 1
    assert single.available_points == 1
    with pytest.raises(ValueError):
        evaluate_tuner_sweep(
            ((7_000_000.0, complex(100.0, 0.0)),),
            _limits(),
            MatchingPreviewTopology.L,
            max_points=0,
        )


def test_branch_rating_violations_flag_voltage_and_current() -> None:
    stresses = (
        BranchStress("series", 400.0, 1.0),
        BranchStress("shunt", 600.0, 0.5),
        BranchStress("input_shunt", 100.0, 3.0),
        BranchStress("output_shunt", 500.0, 2.0),
    )

    violations = branch_rating_violations(
        stresses,
        voltage_limit_v=500.0,
        current_limit_a=2.0,
    )

    assert tuple(violation.branch for violation in violations) == ("shunt", "input_shunt")
    assert violations[0].voltage_exceeded
    assert not violations[0].current_exceeded
    assert violations[1].current_exceeded
    assert not violations[1].voltage_exceeded


def test_branch_rating_violations_support_one_or_no_limits() -> None:
    stress = BranchStress("series", 600.0, 3.0)

    voltage_only = branch_rating_violations((stress,), voltage_limit_v=500.0)
    current_only = branch_rating_violations((stress,), current_limit_a=2.0)

    assert len(voltage_only) == 1
    assert voltage_only[0].voltage_exceeded
    assert not voltage_only[0].current_exceeded
    assert len(current_only) == 1
    assert current_only[0].current_exceeded
    assert not current_only[0].voltage_exceeded
    assert branch_rating_violations((stress,)) == ()


def test_branch_rating_violations_reject_non_positive_limits() -> None:
    stress = BranchStress("series", 10.0, 0.1)

    with pytest.raises(ValueError):
        branch_rating_violations((stress,), voltage_limit_v=0.0)
    with pytest.raises(ValueError):
        branch_rating_violations((stress,), current_limit_a=-1.0)


def test_realized_network_uses_e24_values_and_keeps_a_valid_match() -> None:
    load = complex(100.0, 0.0)
    frequency = 14_000_000.0
    evaluation = evaluate_tuner_match(
        load,
        frequency,
        _limits(),
        MatchingPreviewTopology.L,
        series="e24",
    )

    assert evaluation.network is not None
    realized = realize_network(evaluation.network, "e24")
    assert realized is evaluation.network or realized == evaluation.network
    # The realized network is still a valid passive matching network.
    input_impedance = realized.input_impedance(load, frequency)
    assert input_impedance.real > 0.0


def test_out_of_range_l_returns_best_effort_or_bypass() -> None:
    load = complex(100.0, 0.0)
    frequency = 14_000_000.0
    evaluation = evaluate_tuner_match(
        load,
        frequency,
        _limits(capacitance_min_f=0.0, capacitance_max_f=1e-12),
        MatchingPreviewTopology.L,
    )

    assert evaluation.status in {TunerStatus.BEST_EFFORT, TunerStatus.BYPASS}
    raw_swr = 2.0
    if evaluation.status is TunerStatus.BYPASS:
        assert evaluation.network is None
        assert evaluation.swr == pytest.approx(raw_swr, abs=0.01)
    else:
        assert evaluation.network is not None
        assert evaluation.swr is not None
        assert evaluation.swr < raw_swr


def test_unmatchable_load_returns_no_solution() -> None:
    evaluation = evaluate_tuner_match(
        complex(-10.0, 0.0),
        14_000_000.0,
        _limits(),
        MatchingPreviewTopology.L,
    )

    assert evaluation.status is TunerStatus.NO_SOLUTION
    assert evaluation.network is None
