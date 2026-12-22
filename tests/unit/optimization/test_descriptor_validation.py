# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Family optimizer descriptor construction checks."""

from __future__ import annotations

import pytest

from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.optimization.descriptor import (
    AntennaOptimizerDescriptor,
    FamilyOptimizationObjective,
    OptimizationWeights,
)
from antennadesk.domain.optimization.variables import OptimizationVariable

_VARIABLE = OptimizationVariable(
    "width_m",
    "field.length",
    "optimize.group.geometry",
    0.0,
    1.0,
)


def _descriptor(**overrides: object) -> AntennaOptimizerDescriptor:
    values: dict[str, object] = {
        "key": "test_descriptor",
        "variables": (_VARIABLE,),
        "initial_values": {"width_m": 0.5},
        "build_parameters": lambda values: DipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            height_m=8.0,
        ),
        "validate": lambda values: (),
        "objectives": frozenset({FamilyOptimizationObjective.TARGET_IMPEDANCE}),
    }
    values.update(overrides)
    return AntennaOptimizerDescriptor(**values)  # type: ignore[arg-type]


def test_descriptor_accepts_valid_fields() -> None:
    descriptor = _descriptor(
        context_note_key="optimize.note.context",
        structural_segmentation=lambda parameters: (),
        model_builder=lambda parameters: parameters.to_antenna(),
        evaluation_frequency_hz=lambda parameters: parameters.frequency_hz,
        start_points=({"width_m": 0.4},),
    )

    assert descriptor.key == "test_descriptor"
    assert descriptor.context_note_key == "optimize.note.context"


def test_descriptor_rejects_missing_or_empty_definition() -> None:
    with pytest.raises(ValueError, match="key must not be empty"):
        _descriptor(key="  ")
    with pytest.raises(ValueError, match="context note key must not be empty"):
        _descriptor(context_note_key="  ")
    with pytest.raises(ValueError, match="requires at least one variable"):
        _descriptor(variables=())


def test_descriptor_rejects_non_callable_hooks() -> None:
    with pytest.raises(TypeError, match="structural_segmentation must be callable"):
        _descriptor(structural_segmentation=object())
    with pytest.raises(TypeError, match="model_builder must be callable"):
        _descriptor(model_builder=object())
    with pytest.raises(TypeError, match="evaluation_frequency_hz must be callable"):
        _descriptor(evaluation_frequency_hz=object())


def test_descriptor_rejects_inconsistent_variable_contracts() -> None:
    with pytest.raises(ValueError, match="variable names must be unique"):
        _descriptor(variables=(_VARIABLE, _VARIABLE))
    with pytest.raises(ValueError, match="initial values must cover"):
        _descriptor(initial_values={"other": 0.5})
    with pytest.raises(ValueError, match="default objective must be supported"):
        _descriptor(default_objective=FamilyOptimizationObjective.MAX_GAIN)
    with pytest.raises(ValueError, match="each start point"):
        _descriptor(start_points=({"other": 0.5},))


def test_optimization_weights_require_one_positive_weight() -> None:
    with pytest.raises(ValueError, match="at least one multi-objective weight"):
        OptimizationWeights(
            gain=0.0,
            front_to_back=0.0,
            swr=0.0,
            efficiency=0.0,
        )
