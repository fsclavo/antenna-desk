# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest

from antennadesk.domain.optimization.multi_variable import (
    BoundedEvaluation,
    BoundedStatus,
    BoundedVariable,
    optimize_bounded,
    rank_bounded,
)


def _quadratic(values: dict[str, float]) -> BoundedEvaluation:
    score = (values["x"] - 2.0) ** 2 + (values["y"] + 1.0) ** 2
    return BoundedEvaluation(0, dict(values), score)


def test_coordinate_search_finds_a_quadratic_minimum() -> None:
    result = optimize_bounded(
        _quadratic,
        (
            BoundedVariable("x", -5.0, 5.0),
            BoundedVariable("y", -5.0, 5.0),
        ),
        {"x": 0.0, "y": 0.0},
        max_evaluations=60,
        samples=5,
        passes=5,
    )

    assert result.status is BoundedStatus.CONVERGED
    assert result.best_values is not None
    assert result.best_values["x"] == pytest.approx(2.0, abs=0.1)
    assert result.best_values["y"] == pytest.approx(-1.0, abs=0.1)
    assert result.best_score == pytest.approx(0.0, abs=0.02)


def test_coordinate_search_honours_evaluation_budget() -> None:
    result = optimize_bounded(
        _quadratic,
        (
            BoundedVariable("x", -5.0, 5.0),
            BoundedVariable("y", -5.0, 5.0),
        ),
        {"x": 0.0, "y": 0.0},
        max_evaluations=7,
        samples=5,
        passes=4,
    )

    assert result.status is BoundedStatus.MAX_EVALUATIONS
    assert len(result.evaluations) == 7


def test_coordinate_search_honours_cancellation() -> None:
    result = optimize_bounded(
        _quadratic,
        (BoundedVariable("x", -5.0, 5.0),),
        {"x": 0.0},
        max_evaluations=20,
        cancel_check=lambda: True,
    )

    assert result.status is BoundedStatus.CANCELLED
    assert not result.evaluations


def test_rank_bounded_puts_failures_last() -> None:
    evaluations = (
        BoundedEvaluation(1, {"x": 1.0}, 2.0),
        BoundedEvaluation(2, {"x": 2.0}, 1.0),
        BoundedEvaluation(3, {"x": 3.0}, None, error="failed"),
    )

    assert [evaluation.index for evaluation in rank_bounded(evaluations)] == [2, 1, 3]


def test_integer_variable_only_evaluates_integer_values() -> None:
    def evaluate(values: dict[str, float]) -> BoundedEvaluation:
        return BoundedEvaluation(0, dict(values), abs(values["count"] - 7.0))

    result = optimize_bounded(
        evaluate,
        (BoundedVariable("count", 3.0, 11.0, integer=True),),
        {"count": 8.0},
        max_evaluations=20,
        samples=5,
        passes=3,
    )

    assert result.best_values is not None
    assert result.best_values["count"] == 7.0
    assert all(evaluation.values["count"].is_integer() for evaluation in result.evaluations)


def test_bounded_variable_validates_limits_and_name() -> None:
    with pytest.raises(ValueError, match="name must not be empty"):
        BoundedVariable("  ", 0.0, 1.0)
    for minimum, maximum in (
        (float("nan"), 1.0),
        (0.0, float("inf")),
        (1.0, 1.0),
        (2.0, 1.0),
    ):
        with pytest.raises(ValueError, match=r"finite|maximum must exceed"):
            BoundedVariable("x", minimum, maximum)


def test_sample_values_handles_a_single_sample_and_integer_rounding() -> None:
    from antennadesk.domain.optimization.multi_variable import _sample_values

    assert _sample_values(0.0, 10.0, 1) == (5.0,)
    assert _sample_values(0.0, 10.0, 1, integer=True) == (5.0,)
    assert _sample_values(0.0, 10.0, 3) == (0.0, 5.0, 10.0)


def test_optimize_bounded_validates_configuration() -> None:
    variable = BoundedVariable("x", 0.0, 1.0)

    with pytest.raises(ValueError, match="at least one bounded variable"):
        optimize_bounded(_quadratic, (), {})
    with pytest.raises(ValueError, match="max_evaluations must be positive"):
        optimize_bounded(_quadratic, (variable,), {}, max_evaluations=0)
    with pytest.raises(ValueError, match="samples must be at least 3"):
        optimize_bounded(_quadratic, (variable,), {}, samples=2)
    with pytest.raises(ValueError, match="passes must be at least 1"):
        optimize_bounded(_quadratic, (variable,), {}, passes=0)
    with pytest.raises(ValueError, match="names must be unique"):
        optimize_bounded(_quadratic, (variable, variable), {})


def test_optimize_bounded_handles_initial_and_cancellation_states() -> None:
    variable = BoundedVariable("x", 0.0, 1.0)

    def cancelled_initial(values: dict[str, float]) -> BoundedEvaluation:
        return BoundedEvaluation(0, dict(values), None, cancelled=True)

    cancelled = optimize_bounded(cancelled_initial, (variable,), {"x": 0.5})
    assert cancelled.status is BoundedStatus.CANCELLED

    def failed_initial(values: dict[str, float]) -> BoundedEvaluation:
        return BoundedEvaluation(0, dict(values), None, error="boom")

    failed = optimize_bounded(failed_initial, (variable,), {"x": 0.5})
    assert failed.status is BoundedStatus.ERROR
    assert failed.message == "boom"

    calls = 0

    def check_pass_cancel() -> bool:
        nonlocal calls
        calls += 1
        return calls >= 2

    cancelled_pass = optimize_bounded(
        _quadratic,
        (BoundedVariable("x", -1.0, 1.0), BoundedVariable("y", -1.0, 1.0)),
        {"x": 0.0, "y": 0.0},
        cancel_check=check_pass_cancel,
    )
    assert cancelled_pass.status is BoundedStatus.CANCELLED

    checks = 0

    def check_candidate_cancel() -> bool:
        nonlocal checks
        checks += 1
        return checks >= 3

    cancelled_candidate = optimize_bounded(
        _quadratic,
        (BoundedVariable("x", -1.0, 1.0), BoundedVariable("y", -1.0, 1.0)),
        {"x": 0.0, "y": 0.0},
        cancel_check=check_candidate_cancel,
    )
    assert cancelled_candidate.status is BoundedStatus.CANCELLED

    eval_calls = 0

    def cancelled_evaluation(values: dict[str, float]) -> BoundedEvaluation:
        nonlocal eval_calls
        eval_calls += 1
        if eval_calls == 1:
            return BoundedEvaluation(0, dict(values), 1.0)
        return BoundedEvaluation(0, dict(values), None, cancelled=True)

    cancelled_eval = optimize_bounded(
        cancelled_evaluation,
        (BoundedVariable("x", 0.0, 1.0),),
        {"x": 0.5},
        max_evaluations=10,
        samples=3,
        passes=1,
    )
    assert cancelled_eval.status is BoundedStatus.CANCELLED


def test_optimize_bounded_budget_and_missing_scores() -> None:
    variable = BoundedVariable("x", 0.0, 1.0)

    def valid(values: dict[str, float]) -> BoundedEvaluation:
        return BoundedEvaluation(0, dict(values), 1.0)

    exhausted_before_pass = optimize_bounded(
        valid,
        (variable,),
        {"x": 0.5},
        max_evaluations=1,
    )
    assert exhausted_before_pass.status is BoundedStatus.MAX_EVALUATIONS

    calls = 0

    def exhausted_in_samples(values: dict[str, float]) -> BoundedEvaluation:
        nonlocal calls
        calls += 1
        return BoundedEvaluation(0, dict(values), 1.0)

    exhausted_mid_pass = optimize_bounded(
        exhausted_in_samples,
        (variable,),
        {"x": 0.5},
        max_evaluations=2,
        samples=5,
        passes=1,
    )
    assert exhausted_mid_pass.status is BoundedStatus.MAX_EVALUATIONS
    assert len(exhausted_mid_pass.evaluations) == 2

    score_calls = 0

    def score_missing_after_initial(values: dict[str, float]) -> BoundedEvaluation:
        nonlocal score_calls
        score_calls += 1
        return BoundedEvaluation(0, dict(values), 1.0 if score_calls == 1 else None)

    no_candidates = optimize_bounded(
        score_missing_after_initial,
        (variable,),
        {"x": 0.5},
        max_evaluations=10,
        samples=3,
        passes=1,
    )
    assert no_candidates.status is BoundedStatus.CONVERGED
