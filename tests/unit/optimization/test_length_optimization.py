# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import math

import pytest

from antennadesk.domain.optimization.length import (
    LengthEvaluation,
    LengthOptimizationSpec,
    LengthOptimizationStatus,
    OptimizationObjective,
    optimize_length,
    rank_evaluations,
)


def _linear_evaluator(
    *,
    resonance_length_m: float = 20.0,
    slope_ohm_per_m: float = 5.0,
) -> object:
    def evaluate(length_m: float) -> LengthEvaluation:
        reactance = slope_ohm_per_m * (length_m - resonance_length_m)
        return LengthEvaluation(
            length_m=length_m,
            impedance_ohm=complex(70.0, reactance),
            swr=2.0,
        )

    return evaluate


def test_converges_on_a_linear_zero_crossing() -> None:
    spec = LengthOptimizationSpec(min_length_m=18.0, max_length_m=22.0)
    result = optimize_length(_linear_evaluator(), spec)  # type: ignore[arg-type]

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_length_m == pytest.approx(20.0, abs=0.02)
    assert result.best_impedance_ohm is not None
    assert result.best_impedance_ohm.imag == pytest.approx(0.0, abs=0.1)
    assert len(result.evaluations) <= spec.max_evaluations


def test_converges_on_a_target_reactance() -> None:
    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        target_reactance_ohm=10.0,
    )
    result = optimize_length(_linear_evaluator(), spec)  # type: ignore[arg-type]

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_length_m == pytest.approx(22.0, abs=0.1)


def test_optimizes_a_complex_impedance_target() -> None:
    def evaluate(length_m: float) -> LengthEvaluation:
        offset = length_m - 20.0
        return LengthEvaluation(
            length_m,
            complex(200.0 + 10.0 * offset, 5.0 * offset),
            1.0,
        )

    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        objective=OptimizationObjective.TARGET_IMPEDANCE,
        target_resistance_ohm=200.0,
        target_reactance_ohm=0.0,
        max_evaluations=5,
    )
    result = optimize_length(evaluate, spec)

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_length_m == pytest.approx(20.0)
    assert result.best_impedance_ohm == pytest.approx(complex(200.0, 0.0))
    assert result.best_impedance_error_ohm == pytest.approx(0.0)


def test_reports_an_unreachable_impedance_target() -> None:
    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        objective=OptimizationObjective.TARGET_IMPEDANCE,
        target_resistance_ohm=500.0,
        target_reactance_ohm=0.0,
        max_evaluations=5,
    )
    result = optimize_length(_linear_evaluator(), spec)  # type: ignore[arg-type]

    assert result.status is LengthOptimizationStatus.MAX_EVALUATIONS
    assert result.best_impedance_error_ohm is not None
    assert result.best_impedance_error_ohm > spec.impedance_tolerance_ohm


def test_rank_evaluations_orders_by_target_impedance() -> None:
    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        objective=OptimizationObjective.TARGET_IMPEDANCE,
        target_resistance_ohm=200.0,
        target_reactance_ohm=0.0,
    )
    evaluations = (
        LengthEvaluation(19.0, complex(250.0, 0.0), 1.0, index=1),
        LengthEvaluation(20.0, complex(200.0, 0.0), 1.0, index=2),
        LengthEvaluation(21.0, None, error="failed", index=3),
    )

    ordered = rank_evaluations(evaluations, spec)

    assert [evaluation.index for evaluation in ordered] == [2, 1, 3]


def test_reports_when_the_target_is_not_bracketed() -> None:
    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        target_reactance_ohm=100.0,
    )
    result = optimize_length(_linear_evaluator(), spec)  # type: ignore[arg-type]

    assert result.status is LengthOptimizationStatus.NO_BRACKET
    assert result.best_length_m == pytest.approx(22.0)


def test_stops_at_max_evaluations() -> None:
    def evaluate(length_m: float) -> LengthEvaluation:
        reactance = (length_m - 20.0) ** 3 + 0.1
        return LengthEvaluation(length_m, complex(70.0, reactance), 2.0)

    spec = LengthOptimizationSpec(
        min_length_m=19.0,
        max_length_m=21.0,
        max_evaluations=3,
        reactance_tolerance_ohm=1e-9,
        length_tolerance_m=1e-9,
    )
    result = optimize_length(evaluate, spec)

    assert result.status is LengthOptimizationStatus.MAX_EVALUATIONS
    assert len(result.evaluations) == 3


def test_honours_cancellation() -> None:
    calls = 0

    def evaluate(length_m: float) -> LengthEvaluation:
        nonlocal calls
        calls += 1
        return LengthEvaluation(length_m, complex(70.0, length_m - 20.0), 2.0)

    def cancel_check() -> bool:
        return calls >= 1

    result = optimize_length(
        evaluate,
        LengthOptimizationSpec(min_length_m=18.0, max_length_m=22.0),
        cancel_check=cancel_check,
    )

    assert result.status is LengthOptimizationStatus.CANCELLED
    assert calls == 1


def test_reports_solver_failure() -> None:
    def evaluate(length_m: float) -> LengthEvaluation:
        if length_m > 19.0:
            return LengthEvaluation(length_m, None, error="solver failed")
        return LengthEvaluation(length_m, complex(70.0, length_m - 20.0), 2.0)

    result = optimize_length(
        evaluate,
        LengthOptimizationSpec(min_length_m=18.0, max_length_m=22.0),
    )

    assert result.status is LengthOptimizationStatus.ERROR
    assert result.message == "solver failed"


def _swr_evaluator(
    *,
    minimum_length_m: float = 20.3,
    minimum_swr: float = 1.0,
) -> object:
    def evaluate(length_m: float) -> LengthEvaluation:
        swr = minimum_swr + abs(length_m - minimum_length_m)
        return LengthEvaluation(
            length_m=length_m,
            impedance_ohm=complex(50.0, 0.0),
            swr=swr,
        )

    return evaluate


def test_minimizes_swr_within_the_bounds() -> None:
    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        objective=OptimizationObjective.MIN_SWR,
    )
    result = optimize_length(_swr_evaluator(), spec)  # type: ignore[arg-type]

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_length_m == pytest.approx(20.3, abs=0.05)
    assert result.best_swr == pytest.approx(1.0, abs=0.05)


def test_swr_search_stops_at_max_evaluations() -> None:
    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        objective=OptimizationObjective.MIN_SWR,
        max_evaluations=3,
    )
    result = optimize_length(_swr_evaluator(), spec)  # type: ignore[arg-type]

    assert result.status is LengthOptimizationStatus.MAX_EVALUATIONS
    assert len(result.evaluations) == 3


def test_swr_search_reports_a_boundary_optimum() -> None:
    spec = LengthOptimizationSpec(
        min_length_m=21.0,
        max_length_m=22.0,
        objective=OptimizationObjective.MIN_SWR,
    )
    result = optimize_length(_swr_evaluator(), spec)  # type: ignore[arg-type]

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_length_m == pytest.approx(21.0)


def _bandwidth_evaluator(
    *,
    optimum_length_m: float = 20.3,
    peak_hz: float = 300_000.0,
) -> object:
    def evaluate(length_m: float) -> LengthEvaluation:
        bandwidth_hz = max(0.0, peak_hz - abs(length_m - optimum_length_m) * 100_000.0)
        return LengthEvaluation(
            length_m=length_m,
            impedance_ohm=complex(50.0, 0.0),
            swr=1.2,
            bandwidth_hz=bandwidth_hz,
        )

    return evaluate


def test_measures_contiguous_bandwidth_around_center() -> None:
    from antennadesk.domain.optimization.length import measure_bandwidth_hz

    assert measure_bandwidth_hz(
        [6.9e6, 7.0e6, 7.1e6, 7.2e6, 7.3e6],
        [3.0, 2.0, 1.5, 2.0, 3.0],
        center_hz=7.1e6,
        swr_limit=2.0,
    ) == pytest.approx(200_000.0)


def test_maximizes_bandwidth() -> None:
    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        objective=OptimizationObjective.MAX_BANDWIDTH,
        max_evaluations=30,
        length_tolerance_m=0.01,
    )
    result = optimize_length(_bandwidth_evaluator(), spec)  # type: ignore[arg-type]

    assert result.best_length_m == pytest.approx(20.3, abs=0.05)
    assert result.best_bandwidth_hz is not None
    assert result.best_bandwidth_hz > 250_000.0


def test_bandwidth_without_a_pass_band_is_no_bracket() -> None:
    def evaluate(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(
            length_m=length_m,
            impedance_ohm=complex(50.0, 0.0),
            swr=3.0,
            bandwidth_hz=0.0,
        )

    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        objective=OptimizationObjective.MAX_BANDWIDTH,
    )
    result = optimize_length(evaluate, spec)

    assert result.status is LengthOptimizationStatus.NO_BRACKET


def test_maximizes_gain() -> None:
    def evaluate(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(
            length_m=length_m,
            impedance_ohm=complex(50.0, 0.0),
            swr=1.2,
            max_gain_db=2.14 - abs(length_m - 20.3),
        )

    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        objective=OptimizationObjective.MAX_GAIN,
        max_evaluations=41,
    )
    result = optimize_length(evaluate, spec)

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_length_m == pytest.approx(20.3, abs=0.1)
    assert result.best_gain_db == pytest.approx(2.14, abs=0.1)


def test_maximizes_efficiency() -> None:
    def evaluate(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(
            length_m=length_m,
            impedance_ohm=complex(50.0, 0.0),
            swr=1.2,
            efficiency_percent=90.0 - abs(length_m - 19.5),
        )

    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        objective=OptimizationObjective.MAX_EFFICIENCY,
        max_evaluations=41,
    )
    result = optimize_length(evaluate, spec)

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_length_m == pytest.approx(19.5, abs=0.1)
    assert result.best_efficiency_percent == pytest.approx(90.0, abs=0.1)


def test_balances_swr_and_gain_with_explicit_weights() -> None:
    def evaluate(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(
            length_m=length_m,
            impedance_ohm=complex(50.0, 0.0),
            swr=1.0 + 0.5 * abs(length_m - 20.3),
            max_gain_db=2.6 - 0.05 * abs(length_m - 18.0),
        )

    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        objective=OptimizationObjective.BALANCED_SWR_GAIN,
        swr_weight=1.0,
        gain_weight=1.0,
        max_evaluations=41,
    )
    result = optimize_length(evaluate, spec)

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_length_m == pytest.approx(20.3, abs=0.1)
    assert result.best_swr == pytest.approx(1.0, abs=0.1)
    assert result.best_gain_db == pytest.approx(2.485, abs=0.1)
    assert result.best_score is not None


def test_rejects_zero_multi_objective_weights() -> None:
    with pytest.raises(ValueError, match="at least one multi-objective weight"):
        LengthOptimizationSpec(
            min_length_m=18.0,
            max_length_m=22.0,
            objective=OptimizationObjective.BALANCED_SWR_GAIN,
            swr_weight=0.0,
            gain_weight=0.0,
        )


def test_length_spec_and_helpers_validate_inputs_and_empty_results() -> None:
    from antennadesk.domain.optimization.length import (
        _best_balanced_evaluation,
        _best_bandwidth_evaluation,
        _best_efficiency_evaluation,
        _best_evaluation,
        _best_gain_evaluation,
        _best_swr_evaluation,
        _best_target_impedance_evaluation,
    )

    with pytest.raises(ValueError, match="max_length_m must be greater"):
        LengthOptimizationSpec(min_length_m=18.0, max_length_m=18.0)
    with pytest.raises(ValueError, match="max_evaluations must be at least 3"):
        LengthOptimizationSpec(min_length_m=18.0, max_length_m=22.0, max_evaluations=2)
    with pytest.raises(ValueError, match="swr_limit must be greater than 1"):
        LengthOptimizationSpec(min_length_m=18.0, max_length_m=22.0, swr_limit=1.0)

    no_impedance = LengthEvaluation(20.0, None)
    assert no_impedance.reactance_ohm is None
    assert _best_evaluation([no_impedance], 0.0) is None
    assert _best_target_impedance_evaluation([], complex(50.0, 0.0)) is None
    assert _best_swr_evaluation([]) is None
    assert _best_bandwidth_evaluation([]) is None
    assert _best_gain_evaluation([]) is None
    assert _best_efficiency_evaluation([]) is None
    assert (
        _best_balanced_evaluation(
            [],
            LengthOptimizationSpec(min_length_m=18.0, max_length_m=22.0),
        )
        is None
    )


def test_reactance_search_cancellation_and_bound_hits() -> None:
    spec = LengthOptimizationSpec(min_length_m=18.0, max_length_m=22.0)

    immediate = optimize_length(
        _linear_evaluator(),  # type: ignore[arg-type]
        spec,
        cancel_check=lambda: True,
    )
    assert immediate.status is LengthOptimizationStatus.CANCELLED
    assert immediate.evaluations == ()

    calls = 0

    def cancel_high(length_m: float) -> LengthEvaluation:
        nonlocal calls
        calls += 1
        if calls == 2:
            return LengthEvaluation(length_m, complex(70.0, 0.0), 2.0, cancelled=True)
        return LengthEvaluation(length_m, complex(70.0, length_m - 20.0), 2.0)

    high_cancelled = optimize_length(cancel_high, spec)
    assert high_cancelled.status is LengthOptimizationStatus.CANCELLED

    scan_calls = 0

    def cancel_scan(length_m: float) -> LengthEvaluation:
        nonlocal scan_calls
        scan_calls += 1
        if scan_calls == 3:
            return LengthEvaluation(length_m, complex(70.0, 0.0), 2.0, cancelled=True)
        return LengthEvaluation(length_m, complex(70.0, 5.0), 2.0)

    scan_cancelled = optimize_length(cancel_scan, spec)
    assert scan_cancelled.status is LengthOptimizationStatus.CANCELLED

    def lower_hit(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(length_m, complex(70.0, 5.0 * (length_m - 18.0)), 2.0)

    lower = optimize_length(lower_hit, spec)
    assert lower.status is LengthOptimizationStatus.CONVERGED
    assert lower.message == "lower bound is at the target"


def test_reactance_search_scan_bracket_budget_and_fallbacks() -> None:
    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        max_evaluations=3,
    )

    def constant_positive(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(length_m, complex(70.0, 1.0), 2.0)

    no_bracket = optimize_length(constant_positive, spec)
    assert no_bracket.status is LengthOptimizationStatus.NO_BRACKET

    def v_shaped(length_m: float) -> LengthEvaluation:
        reactance = abs(length_m - 20.0) * 2.0
        return LengthEvaluation(length_m, complex(70.0, reactance), 2.0)

    scan_spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        reactance_tolerance_ohm=0.1,
    )
    scanned = optimize_length(v_shaped, scan_spec)
    assert scanned.status is LengthOptimizationStatus.CONVERGED
    assert scanned.best_length_m == pytest.approx(20.0, abs=0.01)

    def huge_endpoints(length_m: float) -> LengthEvaluation:
        if math.isclose(length_m, 20.0, abs_tol=1e-9):
            return LengthEvaluation(length_m, complex(70.0, 0.0), 2.0)
        if length_m < 20.0:
            return LengthEvaluation(length_m, complex(70.0, -1e308), 2.0)
        return LengthEvaluation(length_m, complex(70.0, 1e308), 2.0)

    huge = optimize_length(huge_endpoints, scan_spec)
    assert huge.status is LengthOptimizationStatus.CONVERGED


def test_reactance_search_loop_cancellation_errors_and_tolerance() -> None:
    spec = LengthOptimizationSpec(min_length_m=18.0, max_length_m=22.0)

    checks = 0

    def cancel_before_loop() -> bool:
        nonlocal checks
        checks += 1
        return checks >= 3

    loop_cancelled = optimize_length(
        _linear_evaluator(),  # type: ignore[arg-type]
        spec,
        cancel_check=cancel_before_loop,
    )
    assert loop_cancelled.status is LengthOptimizationStatus.CANCELLED

    def error_midpoint(length_m: float) -> LengthEvaluation:
        if math.isclose(length_m, 20.0, abs_tol=1e-6):
            return LengthEvaluation(length_m, None, error="mid failed")
        return LengthEvaluation(length_m, complex(70.0, 5.0 * (length_m - 20.0)), 2.0)

    midpoint_error = optimize_length(error_midpoint, spec)
    assert midpoint_error.status is LengthOptimizationStatus.ERROR
    assert midpoint_error.message == "mid failed"

    def same_side_probe(length_m: float) -> LengthEvaluation:
        if math.isclose(length_m, 18.0, abs_tol=1e-6):
            return LengthEvaluation(length_m, complex(70.0, -10.0), 2.0)
        if math.isclose(length_m, 22.0, abs_tol=1e-6):
            return LengthEvaluation(length_m, complex(70.0, 10.0), 2.0)
        return LengthEvaluation(length_m, complex(70.0, -2.0), 2.0)

    tolerance_spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        length_tolerance_m=2.5,
        reactance_tolerance_ohm=0.1,
    )
    tolerance_hit = optimize_length(same_side_probe, tolerance_spec)
    assert tolerance_hit.status is LengthOptimizationStatus.CONVERGED
    assert tolerance_hit.message == "length tolerance reached"


def test_target_impedance_cancellation_and_invalid_evaluations() -> None:
    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        objective=OptimizationObjective.TARGET_IMPEDANCE,
        max_evaluations=4,
    )

    start_cancel = optimize_length(
        _linear_evaluator(),  # type: ignore[arg-type]
        spec,
        cancel_check=lambda: True,
    )
    assert start_cancel.status is LengthOptimizationStatus.CANCELLED

    checks = 0

    def cancel_loop() -> bool:
        nonlocal checks
        checks += 1
        return checks >= 2

    loop_cancel = optimize_length(
        _linear_evaluator(),  # type: ignore[arg-type]
        spec,
        cancel_check=cancel_loop,
    )
    assert loop_cancel.status is LengthOptimizationStatus.CANCELLED

    def cancelled_eval(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(
            length_m,
            complex(70.0, 0.0),
            1.0,
            cancelled=True,
        )

    eval_cancel = optimize_length(cancelled_eval, spec)
    assert eval_cancel.status is LengthOptimizationStatus.CANCELLED

    def failed_eval(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(length_m, None, error="failed")

    no_valid = optimize_length(failed_eval, spec)
    assert no_valid.status is LengthOptimizationStatus.ERROR
    assert no_valid.message == "no valid impedance evaluation"


def test_swr_search_cancellation_errors_and_target_hit() -> None:
    spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        objective=OptimizationObjective.MIN_SWR,
        max_evaluations=3,
    )

    assert (
        optimize_length(
            _swr_evaluator(),  # type: ignore[arg-type]
            spec,
            cancel_check=lambda: True,
        ).status
        is LengthOptimizationStatus.CANCELLED
    )

    def cancelled_eval(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(
            length_m,
            complex(50.0, 0.0),
            swr=None,
            cancelled=True,
        )

    assert optimize_length(cancelled_eval, spec).status is LengthOptimizationStatus.CANCELLED

    def missing_swr(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(
            length_m,
            complex(50.0, 0.0),
            swr=None,
            error="no swr",
        )

    missing = optimize_length(missing_swr, spec)
    assert missing.status is LengthOptimizationStatus.ERROR
    assert missing.message == "no swr"

    def nan_swr(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(length_m, complex(50.0, 0.0), swr=float("nan"))

    invalid = optimize_length(nan_swr, spec)
    assert invalid.status is LengthOptimizationStatus.ERROR
    assert invalid.message == "no valid SWR evaluation"

    def matched(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(length_m, complex(50.0, 0.0), swr=1.0)

    target = optimize_length(matched, spec)
    assert target.status is LengthOptimizationStatus.CONVERGED
    assert target.message == "SWR target reached"

    checks = 0

    def stop_during_coarse() -> bool:
        nonlocal checks
        checks += 1
        return checks >= 3

    stopped = optimize_length(
        _swr_evaluator(),  # type: ignore[arg-type]
        spec,
        cancel_check=stop_during_coarse,
    )
    assert stopped.status is LengthOptimizationStatus.CONVERGED
    assert len(stopped.evaluations) == 1


def test_swr_refinement_cancellation_errors_and_tolerance_exit() -> None:
    base_spec = LengthOptimizationSpec(
        min_length_m=18.0,
        max_length_m=22.0,
        objective=OptimizationObjective.MIN_SWR,
        max_evaluations=20,
        swr_tolerance=0.001,
        length_tolerance_m=0.001,
    )

    checks = 0

    def cancel_refinement() -> bool:
        nonlocal checks
        checks += 1
        return checks >= 9

    cancelled_loop = optimize_length(
        _swr_evaluator(),  # type: ignore[arg-type]
        base_spec,
        cancel_check=cancel_refinement,
    )
    assert cancelled_loop.status is LengthOptimizationStatus.CANCELLED

    calls = 0

    def cancel_first_refinement(length_m: float) -> LengthEvaluation:
        nonlocal calls
        calls += 1
        if calls >= 8:
            return LengthEvaluation(
                length_m,
                complex(50.0, 0.0),
                swr=None,
                cancelled=True,
            )
        return _swr_evaluator()(length_m)  # type: ignore[operator]

    assert (
        optimize_length(cancel_first_refinement, base_spec).status
        is LengthOptimizationStatus.CANCELLED
    )

    calls = 0

    def cancel_second_refinement(length_m: float) -> LengthEvaluation:
        nonlocal calls
        calls += 1
        if calls == 9:
            return LengthEvaluation(
                length_m,
                complex(50.0, 0.0),
                swr=None,
                cancelled=True,
            )
        return _swr_evaluator()(length_m)  # type: ignore[operator]

    assert (
        optimize_length(cancel_second_refinement, base_spec).status
        is LengthOptimizationStatus.CANCELLED
    )

    calls = 0

    def missing_refinement_swr(length_m: float) -> LengthEvaluation:
        nonlocal calls
        calls += 1
        if calls >= 8:
            return LengthEvaluation(
                length_m,
                complex(50.0, 0.0),
                swr=None,
                error="no refinement swr",
            )
        return _swr_evaluator()(length_m)  # type: ignore[operator]

    missing = optimize_length(missing_refinement_swr, base_spec)
    assert missing.status is LengthOptimizationStatus.ERROR
    assert missing.message == "no refinement swr"

    def symmetric_swr(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(
            length_m,
            complex(50.0, 0.0),
            swr=1.0 + abs(length_m - 20.0),
        )

    refined = optimize_length(
        symmetric_swr,
        LengthOptimizationSpec(
            min_length_m=18.0,
            max_length_m=22.0,
            objective=OptimizationObjective.MIN_SWR,
            max_evaluations=20,
            swr_tolerance=0.001,
            length_tolerance_m=0.01,
        ),
    )
    assert refined.status in {
        LengthOptimizationStatus.CONVERGED,
        LengthOptimizationStatus.MAX_EVALUATIONS,
    }

    limited = optimize_length(
        _swr_evaluator(),  # type: ignore[arg-type]
        LengthOptimizationSpec(
            min_length_m=18.0,
            max_length_m=22.0,
            objective=OptimizationObjective.MIN_SWR,
            max_evaluations=9,
            swr_tolerance=0.001,
            length_tolerance_m=0.001,
        ),
    )
    assert limited.status is LengthOptimizationStatus.MAX_EVALUATIONS

    tolerance_exit = optimize_length(
        _swr_evaluator(),  # type: ignore[arg-type]
        LengthOptimizationSpec(
            min_length_m=18.0,
            max_length_m=22.0,
            objective=OptimizationObjective.MIN_SWR,
            max_evaluations=30,
            swr_tolerance=0.001,
            length_tolerance_m=0.5,
        ),
    )
    assert tolerance_exit.status is LengthOptimizationStatus.CONVERGED
    assert tolerance_exit.message == "length tolerance reached"


def test_bandwidth_gain_efficiency_and_balanced_edge_paths() -> None:
    base = dict(min_length_m=18.0, max_length_m=22.0, max_evaluations=3)

    def cancelled_eval(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(
            length_m,
            complex(50.0, 0.0),
            cancelled=True,
            bandwidth_hz=1000.0,
            max_gain_db=2.0,
            efficiency_percent=80.0,
            swr=1.2,
        )

    specs = (
        (OptimizationObjective.MAX_BANDWIDTH, "bandwidth_hz", "no valid bandwidth evaluation"),
        (OptimizationObjective.MAX_GAIN, "max_gain_db", "no valid gain evaluation"),
        (
            OptimizationObjective.MAX_EFFICIENCY,
            "efficiency_percent",
            "no valid efficiency evaluation",
        ),
    )

    def missing_metric_for(field_name: str):
        def missing_metric(length_m: float) -> LengthEvaluation:
            values: dict[str, object] = {
                "length_m": length_m,
                "impedance_ohm": complex(50.0, 0.0),
                "swr": 1.2,
                "bandwidth_hz": 1000.0,
                "max_gain_db": 2.0,
                "efficiency_percent": 80.0,
                "error": f"missing {field_name}",
            }
            values[field_name] = None
            return LengthEvaluation(**values)  # type: ignore[arg-type]

        return missing_metric

    for objective, field, message in specs:
        spec = LengthOptimizationSpec(**base, objective=objective)
        assert (
            optimize_length(
                _linear_evaluator(),  # type: ignore[arg-type]
                spec,
                cancel_check=lambda: True,
            ).status
            is LengthOptimizationStatus.CANCELLED
        )
        assert optimize_length(cancelled_eval, spec).status is LengthOptimizationStatus.CANCELLED

        missing = optimize_length(missing_metric_for(field), spec)
        assert missing.status is LengthOptimizationStatus.ERROR
        assert missing.message == f"missing {field}"

        def nan_metric(length_m: float) -> LengthEvaluation:
            return LengthEvaluation(
                length_m,
                complex(50.0, 0.0),
                swr=1.2,
                bandwidth_hz=float("nan"),
                max_gain_db=float("nan"),
                efficiency_percent=float("nan"),
            )

        rejected = optimize_length(nan_metric, spec)
        assert rejected.status is LengthOptimizationStatus.ERROR
        assert rejected.message == message

    balanced_spec = LengthOptimizationSpec(
        **base,
        objective=OptimizationObjective.BALANCED_SWR_GAIN,
    )
    assert (
        optimize_length(
            _linear_evaluator(),  # type: ignore[arg-type]
            balanced_spec,
            cancel_check=lambda: True,
        ).status
        is LengthOptimizationStatus.CANCELLED
    )
    assert (
        optimize_length(cancelled_eval, balanced_spec).status is LengthOptimizationStatus.CANCELLED
    )

    def missing_balance_input(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(
            length_m,
            complex(50.0, 0.0),
            swr=1.2,
            max_gain_db=None,
            error="missing gain",
        )

    balanced_error = optimize_length(missing_balance_input, balanced_spec)
    assert balanced_error.status is LengthOptimizationStatus.ERROR
    assert balanced_error.message == "missing gain"

    def invalid_balance(length_m: float) -> LengthEvaluation:
        return LengthEvaluation(
            length_m,
            complex(50.0, 0.0),
            swr=1.2,
            max_gain_db=2.0,
        )

    assert invalid_balance(18.0).swr == 1.2
    balanced_missing = optimize_length(
        lambda length_m: LengthEvaluation(
            length_m,
            complex(50.0, 0.0),
            swr=None,
            max_gain_db=2.0,
        ),
        LengthOptimizationSpec(
            min_length_m=18.0,
            max_length_m=22.0,
            objective=OptimizationObjective.BALANCED_SWR_GAIN,
            max_evaluations=3,
        ),
    )
    assert balanced_missing.status is LengthOptimizationStatus.ERROR
    assert balanced_missing.message == "no valid balanced evaluation"


def test_bandwidth_search_cancellation_inside_the_grid() -> None:
    checks = 0

    def cancel_after_start() -> bool:
        nonlocal checks
        checks += 1
        return checks >= 2

    result = optimize_length(
        _linear_evaluator(),  # type: ignore[arg-type]
        LengthOptimizationSpec(
            min_length_m=18.0,
            max_length_m=22.0,
            objective=OptimizationObjective.MAX_BANDWIDTH,
        ),
        cancel_check=cancel_after_start,
    )

    assert result.status is LengthOptimizationStatus.CANCELLED
    assert result.evaluations == ()


def test_rank_evaluations_covers_every_objective_and_invalid_metric() -> None:
    valid = LengthEvaluation(
        20.0,
        complex(50.0, 0.0),
        swr=1.2,
        bandwidth_hz=1000.0,
        max_gain_db=2.0,
        efficiency_percent=80.0,
    )
    cancelled = LengthEvaluation(21.0, complex(50.0, 0.0), cancelled=True)
    cases = (
        (OptimizationObjective.MIN_SWR, LengthEvaluation(19.0, complex(50.0, 0.0))),
        (
            OptimizationObjective.MAX_BANDWIDTH,
            LengthEvaluation(19.0, complex(50.0, 0.0), bandwidth_hz=float("nan")),
        ),
        (
            OptimizationObjective.MAX_GAIN,
            LengthEvaluation(19.0, complex(50.0, 0.0), max_gain_db=None),
        ),
        (
            OptimizationObjective.MAX_EFFICIENCY,
            LengthEvaluation(19.0, complex(50.0, 0.0), efficiency_percent=float("inf")),
        ),
        (
            OptimizationObjective.BALANCED_SWR_GAIN,
            LengthEvaluation(19.0, complex(50.0, 0.0), swr=None, max_gain_db=2.0),
        ),
    )
    for objective, missing in cases:
        spec = LengthOptimizationSpec(
            min_length_m=18.0,
            max_length_m=22.0,
            objective=objective,
        )
        ordered = rank_evaluations((missing, cancelled, valid), spec)
        assert ordered == (valid, missing, cancelled), objective
