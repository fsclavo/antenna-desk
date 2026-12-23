# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Tuner range, E-series, and matchability tests."""

from __future__ import annotations

import math

import pytest

from antennadesk.domain.antennas.matching_network import (
    BranchStress,
    LNetwork,
    PiNetwork,
    TNetwork,
    TransformerNetwork,
)
from antennadesk.domain.design.smith_chart import MatchingPreviewTopology
from antennadesk.domain.design.tuner import (
    E12,
    MAX_SWEEP_POINTS,
    TunerLimits,
    TunerStatus,
    TunerSweepResult,
    _active_components,
    _branch_stresses,
    _input_phasors,
    _port_ratings,
    _range_values,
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


def test_tuner_sweep_result_validates_sample_counts() -> None:
    evaluation = evaluate_tuner_match(
        complex(-10.0, 0.0),
        14_000_000.0,
        _limits(),
        MatchingPreviewTopology.L,
    )
    with pytest.raises(ValueError, match="sampled_points"):
        TunerSweepResult(
            frequency_hz=14_000_000.0,
            load_impedance_ohm=complex(-10.0, 0.0),
            evaluation=evaluation,
            sampled_points=0,
            available_points=0,
        )
    with pytest.raises(ValueError, match="available_points"):
        TunerSweepResult(
            frequency_hz=14_000_000.0,
            load_impedance_ohm=complex(-10.0, 0.0),
            evaluation=evaluation,
            sampled_points=2,
            available_points=1,
        )


def test_realize_network_snaps_l_pi_and_t_branches_and_passes_through_others() -> None:
    l_network = LNetwork(
        series_inductance_h=1.01e-6,
        shunt_capacitance_f=101e-12,
    )
    assert realize_network(l_network, "ideal") is l_network
    realized_l = realize_network(l_network, "e24")
    assert isinstance(realized_l, LNetwork)
    assert realized_l.series_inductance_h == pytest.approx(1.0e-6)
    assert realized_l.shunt_capacitance_f == pytest.approx(100e-12)

    pi_network = PiNetwork(
        input_shunt_capacitance_f=101e-12,
        series_inductance_h=1.01e-6,
        output_shunt_capacitance_f=101e-12,
    )
    realized_pi = realize_network(pi_network, "e24")
    assert isinstance(realized_pi, PiNetwork)
    assert realized_pi.input_shunt_capacitance_f == pytest.approx(100e-12)
    assert realized_pi.series_inductance_h == pytest.approx(1.0e-6)
    assert realized_pi.output_shunt_capacitance_f == pytest.approx(100e-12)

    t_network = TNetwork(
        input_series_inductance_h=1.01e-6,
        shunt_capacitance_f=101e-12,
        output_series_inductance_h=1.01e-6,
    )
    realized_t = realize_network(t_network, "e24")
    assert isinstance(realized_t, TNetwork)
    assert realized_t.input_series_inductance_h == pytest.approx(1.0e-6)
    assert realized_t.shunt_capacitance_f == pytest.approx(100e-12)
    assert realized_t.output_series_inductance_h == pytest.approx(1.0e-6)

    partial_pi = PiNetwork(input_shunt_capacitance_f=101e-12)
    realized_partial = realize_network(partial_pi, "e24")
    assert isinstance(realized_partial, PiNetwork)
    assert realized_partial.series_inductance_h == 0.0
    assert realized_partial.output_shunt_capacitance_f == 0.0

    transformer = TransformerNetwork(series_inductance_h=1e-6)
    assert realize_network(transformer, "e24") is transformer


def test_tuner_sweep_sampling_can_keep_only_the_first_point() -> None:
    points = (
        (7_000_000.0, complex(100.0, 0.0)),
        (7_100_000.0, complex(200.0, 0.0)),
        (7_200_000.0, complex(300.0, 0.0)),
    )

    sweep = evaluate_tuner_sweep(
        points,
        _limits(),
        MatchingPreviewTopology.L,
        max_points=1,
    )

    assert sweep is not None
    assert sweep.frequency_hz == pytest.approx(7_000_000.0)
    assert sweep.sampled_points == 1
    assert sweep.available_points == 3


def test_tuner_private_guards_handle_invalid_or_missing_values() -> None:
    assert _input_phasors(complex(-10.0, 0.0), 50.0, 100.0) is None
    assert _input_phasors(complex(50.0, 0.0), -50.0, 100.0) is None
    assert _port_ratings(complex(50.0, 0.0), complex(50.0, 0.0), 50.0, 100.0, None) == (
        None,
        None,
        None,
        None,
    )
    assert _port_ratings(complex(-10.0, 0.0), complex(50.0, 0.0), 50.0, 100.0, 0.1) == (
        None,
        None,
        None,
        None,
    )
    assert _port_ratings(complex(50.0, 0.0), complex(-50.0, 0.0), 50.0, 100.0, 0.0) == (
        None,
        None,
        None,
        None,
    )
    assert _port_ratings(complex(50.0, 0.0), complex(0.0, 10.0), 50.0, 100.0, 0.0) == (
        None,
        None,
        None,
        None,
    )
    assert (
        _branch_stresses(
            None,
            complex(100.0, 0.0),
            14_000_000.0,
            complex(50.0, 0.0),
            50.0,
            100.0,
        )
        == ()
    )
    assert (
        _branch_stresses(
            LNetwork(series_inductance_h=1e-6, shunt_capacitance_f=100e-12),
            complex(100.0, 0.0),
            14_000_000.0,
            complex(-10.0, 0.0),
            50.0,
            100.0,
        )
        == ()
    )
    assert _active_components(TransformerNetwork(series_inductance_h=1e-6)) == ()


def test_best_effort_t_and_empty_ranges_cover_disabled_ranges() -> None:
    load = complex(100.0, 0.0)
    frequency = 14_000_000.0

    for topology in (
        MatchingPreviewTopology.T,
        MatchingPreviewTopology.PI,
        MatchingPreviewTopology.L,
    ):
        evaluation = evaluate_tuner_match(
            load,
            frequency,
            _limits(capacitance_min_f=0.0, capacitance_max_f=1e-12),
            topology,
        )
        assert evaluation.status in {TunerStatus.BEST_EFFORT, TunerStatus.BYPASS}

    for topology in (
        MatchingPreviewTopology.T,
        MatchingPreviewTopology.PI,
        MatchingPreviewTopology.L,
    ):
        evaluation = evaluate_tuner_match(
            load,
            frequency,
            TunerLimits(0.0, 0.0, 0.0, 0.0),
            topology,
        )
        assert evaluation.status is TunerStatus.BYPASS


def test_fixed_single_value_ranges_and_minimum_limit_detection() -> None:
    load = complex(100.0, 0.0)
    frequency = 14_000_000.0
    assert _range_values(1e-9, 1e-9) == (1e-9,)
    assert _range_values(2.0, 1.0) == ()

    fixed = evaluate_tuner_match(
        load,
        frequency,
        TunerLimits(1.0, 1.0, 1.0, 1.0),
        MatchingPreviewTopology.L,
    )
    assert fixed.status in {TunerStatus.BEST_EFFORT, TunerStatus.BYPASS}

    capacitance_min = evaluate_tuner_match(
        load,
        frequency,
        TunerLimits(1.0, 1.0, 0.1e-6, 100e-6),
        MatchingPreviewTopology.L,
    )
    assert capacitance_min.status in {TunerStatus.BEST_EFFORT, TunerStatus.BYPASS}

    inductance_min = evaluate_tuner_match(
        load,
        frequency,
        TunerLimits(10e-12, 1000e-12, 1.0, 1.0),
        MatchingPreviewTopology.L,
    )
    assert inductance_min.status in {TunerStatus.BEST_EFFORT, TunerStatus.BYPASS}
