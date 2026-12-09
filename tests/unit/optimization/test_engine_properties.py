# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Property-based checks for deterministic bounded optimizer contracts."""

from __future__ import annotations

from hypothesis import assume, given, settings
from hypothesis import strategies as st

from antennadesk.domain.optimization.engine import (
    CandidateEvaluation,
    OptimizationBudget,
    OptimizationStatus,
    optimize_design,
)
from antennadesk.domain.optimization.variables import (
    OptimizationVariable,
    variable_bound_issue,
)

LOW = st.floats(min_value=-10.0, max_value=10.0, allow_nan=False, allow_infinity=False)
SPAN = st.floats(min_value=0.01, max_value=10.0, allow_nan=False, allow_infinity=False)
FRACTION = st.floats(min_value=0.0, max_value=1.0, allow_nan=False, allow_infinity=False)
OUTSIDE = st.floats(min_value=0.0001, max_value=100.0, allow_nan=False, allow_infinity=False)
BUDGET = OptimizationBudget(8, 8, patience=2)


def _variable(low: float, span: float) -> OptimizationVariable:
    return OptimizationVariable(
        "length_m",
        "label.length",
        "group.geometry",
        low,
        low + span,
        step=span / 50.0,
    )


def _evaluate(values: dict[str, float]) -> CandidateEvaluation:
    value = values["length_m"]
    return CandidateEvaluation(
        index=0,
        values=values,
        score=(value - 3.0) ** 2,
        feasible=True,
        metrics={"value": value},
    )


@settings(max_examples=30, deadline=None)
@given(low=LOW, span=SPAN, initial_fraction=FRACTION)
def test_same_seed_produces_the_same_bounded_result(
    low: float,
    span: float,
    initial_fraction: float,
) -> None:
    variable = _variable(low, span)
    initial = low + initial_fraction * span
    # The engine rejects spans below the ADR-0046 non-degeneracy floor. Keep
    # this determinism property limited to inputs the public contract accepts.
    assume(variable_bound_issue(variable, initial) is None)

    first = optimize_design(
        (variable,),
        {"length_m": initial},
        _evaluate,
        budget=BUDGET,
        seed=17,
    )
    second = optimize_design(
        (variable,),
        {"length_m": initial},
        _evaluate,
        budget=BUDGET,
        seed=17,
    )

    assert first == second
    assert first.status is not OptimizationStatus.ERROR
    for evaluation in first.evaluations:
        assert variable.minimum <= evaluation.values["length_m"] <= variable.maximum
    if first.best_values is not None:
        assert variable.minimum <= first.best_values["length_m"] <= variable.maximum


@settings(max_examples=30, deadline=None)
@given(low=LOW, span=SPAN, outside=OUTSIDE)
def test_out_of_bounds_initial_value_is_rejected_not_clamped(
    low: float,
    span: float,
    outside: float,
) -> None:
    variable = _variable(low, span)
    value = low + span + outside

    result = optimize_design(
        (variable,),
        {"length_m": value},
        _evaluate,
        budget=BUDGET,
        seed=3,
    )

    assert result.status is OptimizationStatus.ERROR
    assert result.best_values is None
    assert result.evaluations == ()
    assert "outside" in result.message


@settings(max_examples=100, deadline=None)
@given(low=LOW, span=SPAN, fraction=FRACTION)
def test_fraction_mapping_stays_bounded(low: float, span: float, fraction: float) -> None:
    variable = _variable(low, span)

    value = variable.from_fraction(fraction)
    round_trip = variable.to_fraction(value)

    assert variable.minimum <= value <= variable.maximum
    assert 0.0 <= round_trip <= 1.0
