# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Family optimizer descriptor and objective model."""

from __future__ import annotations

from collections.abc import Callable, Collection, Mapping
from dataclasses import dataclass, field
from enum import StrEnum

from ..antennas.antenna import AntennaModel
from ..antennas.design import AntennaDesignParameters
from ..common.units import ensure_non_negative
from .constraints import ConstraintViolation
from .variables import (
    OptimizationVariable,
    VariableBoundIssue,
    apply_default_locks,
    variable_bound_issue,
)


class FamilyOptimizationObjective(StrEnum):
    TARGET_IMPEDANCE = "target_impedance"
    MIN_SWR = "min_swr"
    MIN_SWR_OPERATING = "min_swr_operating"
    MAX_GAIN = "max_gain"
    MAX_CP_GAIN = "max_cp_gain"
    MIN_AXIAL_RATIO = "min_axial_ratio"
    MAX_FRONT_TO_BACK = "max_front_to_back"
    MAX_RDF = "max_rdf"
    MAX_NULL_DEPTH = "max_null_depth"
    MAX_EFFICIENCY = "max_efficiency"
    MAX_BANDWIDTH = "max_bandwidth"
    MULTI_OBJECTIVE = "multi_objective"


@dataclass(frozen=True, slots=True)
class OptimizationWeights:
    gain: float = 1.0
    front_to_back: float = 1.0
    swr: float = 1.0
    efficiency: float = 0.0

    def __post_init__(self) -> None:
        for name, value in (
            ("gain", self.gain),
            ("front_to_back", self.front_to_back),
            ("swr", self.swr),
            ("efficiency", self.efficiency),
        ):
            ensure_non_negative(value, name=f"weight_{name}")
        if (
            self.gain == 0.0
            and self.front_to_back == 0.0
            and self.swr == 0.0
            and self.efficiency == 0.0
        ):
            raise ValueError("at least one multi-objective weight must be positive")


ParameterBuilder = Callable[[Mapping[str, float]], AntennaDesignParameters]
ParameterValidator = Callable[[Mapping[str, float]], tuple[ConstraintViolation, ...]]
StructuralSegmentation = Callable[[AntennaDesignParameters], tuple[tuple[str, int], ...]]
ModelBuilder = Callable[[AntennaDesignParameters], AntennaModel]
EvaluationFrequency = Callable[[AntennaDesignParameters], float]


class OptimizerBoundsError(ValueError):
    """A descriptor whose current design cannot anchor a bounded search."""

    def __init__(self, family: str, issue: VariableBoundIssue) -> None:
        self.family = family
        self.issue = issue
        super().__init__(issue.describe(family))

    @property
    def reason_key(self) -> str:
        return self.issue.reason_key

    @property
    def reason_values(self) -> dict[str, object]:
        return self.issue.reason_values(self.family)


@dataclass(frozen=True, slots=True)
class AntennaOptimizerDescriptor:
    """The complete optimizer contract for one family or generator variant."""

    key: str
    variables: tuple[OptimizationVariable, ...]
    initial_values: Mapping[str, float]
    build_parameters: ParameterBuilder
    validate: ParameterValidator
    objectives: frozenset[FamilyOptimizationObjective]
    default_objective: FamilyOptimizationObjective = FamilyOptimizationObjective.TARGET_IMPEDANCE
    start_points: tuple[Mapping[str, float], ...] = field(default_factory=tuple)
    supports_boom_constraint: bool = False
    context_note_key: str | None = None
    structural_segmentation: StructuralSegmentation | None = None
    recommends_bound_hits: bool = True
    model_builder: ModelBuilder | None = None
    evaluation_frequency_hz: EvaluationFrequency | None = None

    def __post_init__(self) -> None:
        if not self.key.strip():
            raise ValueError("optimizer key must not be empty")
        if self.context_note_key is not None and not self.context_note_key.strip():
            raise ValueError("context note key must not be empty when provided")
        if self.structural_segmentation is not None and not callable(self.structural_segmentation):
            raise TypeError("structural_segmentation must be callable when provided")
        if self.model_builder is not None and not callable(self.model_builder):
            raise TypeError("model_builder must be callable when provided")
        if self.evaluation_frequency_hz is not None and not callable(self.evaluation_frequency_hz):
            raise TypeError("evaluation_frequency_hz must be callable when provided")
        variables = apply_default_locks(self.key, self.variables)
        object.__setattr__(self, "variables", variables)
        if not variables:
            raise ValueError("an optimizer requires at least one variable")
        names = [variable.name for variable in variables]
        if len(names) != len(set(names)):
            raise ValueError("optimizer variable names must be unique")
        if set(self.initial_values) != set(names):
            raise ValueError("initial values must cover every optimizer variable")
        if self.default_objective not in self.objectives:
            raise ValueError("default objective must be supported")
        for point in self.start_points:
            if set(point) != set(names):
                raise ValueError("each start point must cover every variable")
        issue = self.bound_issue()
        if issue is not None:
            raise OptimizerBoundsError(self.key, issue)

    def bound_issue(
        self,
        active_names: Collection[str] | None = None,
    ) -> VariableBoundIssue | None:
        """Return the first bound-invariant violation for the active variables.

        Locked variables are context and keep their initial values, so they do
        not need a searchable span. When ``active_names`` is omitted, the
        descriptor's default search scope is used.
        """

        names = (
            set(active_names)
            if active_names is not None
            else {variable.name for variable in self.variables if not variable.locked_by_default}
        )
        for variable in self.variables:
            if variable.name not in names:
                continue
            issue = variable_bound_issue(
                variable,
                self.initial_values[variable.name],
            )
            if issue is not None:
                return issue
        return None
