# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Optimizer hard and soft constraint validation."""

from __future__ import annotations

import math

import pytest

from antennadesk.domain.optimization.constraints import (
    ConstraintSeverity,
    ConstraintViolation,
    OptimizationMetric,
    SoftConstraint,
)


def test_constraint_violation_validates_name_key_and_amount() -> None:
    violation = ConstraintViolation(
        name="span",
        amount=2.5,
        message_key="optimize.constraint.span",
    )

    assert violation.severity is ConstraintSeverity.HARD
    with pytest.raises(ValueError, match="must not be empty"):
        ConstraintViolation(name=" ", amount=1.0, message_key="key")
    with pytest.raises(ValueError, match="must not be empty"):
        ConstraintViolation(name="name", amount=1.0, message_key=" ")
    for amount in (-1.0, math.inf, math.nan):
        with pytest.raises(ValueError, match="finite and non-negative"):
            ConstraintViolation(name="name", amount=amount, message_key="key")


def test_soft_constraint_validates_bounds_and_weight() -> None:
    with pytest.raises(ValueError, match="requires a minimum or maximum"):
        SoftConstraint(metric=OptimizationMetric.SWR)
    with pytest.raises(ValueError, match="maximum must not be below its minimum"):
        SoftConstraint(
            metric=OptimizationMetric.SWR,
            minimum=2.0,
            maximum=1.0,
        )
    for weight in (-0.1, math.inf, math.nan):
        with pytest.raises(ValueError, match="weight must be finite and non-negative"):
            SoftConstraint(
                metric=OptimizationMetric.SWR,
                maximum=2.0,
                weight=weight,
            )

    coerced = SoftConstraint(metric="swr", maximum=2.0)  # type: ignore[arg-type]
    assert coerced.metric is OptimizationMetric.SWR


def test_soft_constraint_normalized_violation_covers_bounds() -> None:
    lower = SoftConstraint(metric=OptimizationMetric.SWR, minimum=2.5)
    assert lower.normalized_violation({}) == 1.0
    assert lower.normalized_violation({"swr": math.nan}) == 1.0
    assert lower.normalized_violation({"swr": 2.0}) == pytest.approx(0.2)
    assert lower.normalized_violation({"swr": 3.0}) == 0.0

    upper = SoftConstraint(metric=OptimizationMetric.SWR, maximum=2.0, weight=2.0)
    assert upper.normalized_violation({"swr": 3.0}) == pytest.approx(1.0)
    assert upper.normalized_violation({"swr": 2.0}) == 0.0

    both = SoftConstraint(
        metric=OptimizationMetric.SWR,
        minimum=2.0,
        maximum=4.0,
    )
    assert both.normalized_violation({"swr": 1.0}) == pytest.approx(0.5)
    assert both.normalized_violation({"swr": 5.0}) == pytest.approx(0.25)
    assert both.normalized_violation({"swr": 3.0}) == 0.0
