# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Deterministic gamma-match optimizer QA on the Cebik two-element geometry.

The objective in these tests is a synthetic quadratic response used only to
exercise the bounded search, fixed segmentation contract, and sensitivity
reporting without inventing a measured gamma reference.
"""

from __future__ import annotations

import math

import pytest

from antennadesk.application.discretization import apply_model_segmentation_contract
from antennadesk.application.solver_policy import (
    GAMMA_REQUIRES_MOMWIRE_CODE,
    solver_policy_errors,
    validate_yagi_gamma_segmentation,
)
from antennadesk.application.use_cases.optimize_antenna import (
    OptimizeAntenna,
    OptimizeAntennaCommand,
)
from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.yagi import (
    YAGI_GAMMA_CAPACITOR_LOAD_ID,
    YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID,
    YAGI_GAMMA_ROD_WIRE_ID,
    YagiElement,
    YagiMatchType,
    YagiParameters,
)
from antennadesk.domain.common.validation import Diagnostic
from antennadesk.domain.environment.ground import FREE_SPACE
from antennadesk.domain.optimization.descriptor import FamilyOptimizationObjective
from antennadesk.domain.optimization.engine import OptimizationBudget, OptimizationStatus
from antennadesk.domain.optimization.registry import optimizer_availability
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import (
    FrequencyResult,
    SimulationResult,
    SimulationStatus,
)
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.solver import SolverCapabilities, SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.nec2.capabilities import NEC2C_CAPABILITIES

INCH_M = 0.0254
GAMMA_VARIABLE_NAMES = frozenset(
    {
        "match_length_m",
        "match_spacing_m",
        "match_rod_diameter_m",
        "match_capacitance_f",
    }
)


def _cebik_gamma_parameters() -> YagiParameters:
    return YagiParameters(
        frequency_hz=28_000_000.0,
        elements=(
            YagiElement(
                position_m=0.0,
                length_m=211.9 * INCH_M,
                radius_m=0.25 * INCH_M,
            ),
            YagiElement(
                position_m=50.58 * INCH_M,
                length_m=190.7 * INCH_M,
                radius_m=0.25 * INCH_M,
            ),
        ),
        height_m=0.0,
        driven_index=1,
        match_type=YagiMatchType.GAMMA,
        match_length_m=18.47 * INCH_M,
        match_spacing_m=4.0 * INCH_M,
        match_rod_diameter_m=0.375 * INCH_M,
        match_capacitance_f=37.15e-12,
        material=COPPER,
        ground=FREE_SPACE,
    )


def _base_spec(parameters: YagiParameters) -> SimulationSpec:
    model = parameters.to_antenna()
    return SimulationSpec(
        frequency_plan=FrequencyPlan.single(parameters.frequency_hz),
        segmentation=apply_model_segmentation_contract(
            model,
            SegmentationPolicy(min_segments_per_wire=3),
        ),
        far_field=FarFieldRequest(enabled=False),
    )


class GammaProbeSolver:
    """Capture every candidate model/spec and return a synthetic quadratic match."""

    def __init__(self, *, gamma_capable: bool = True) -> None:
        self.gamma_capable = gamma_capable
        self.models: list[AntennaModel] = []
        self.specs: list[SimulationSpec] = []
        self.calls = 0

    def capabilities(self) -> SolverCapabilities:
        return SolverCapabilities(
            name="MoMWire" if self.gamma_capable else "nec2c",
            supports_frequency_sweep=True,
            supports_currents=True,
            supports_far_field=True,
            supports_perfect_ground=True,
            supports_finite_ground=True,
            supports_extended_thin_wire_kernel=True,
            max_parallel_runs=4,
            supports_full_wave_gamma_match=self.gamma_capable,
        )

    def validate(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
    ) -> tuple[Diagnostic, ...]:
        del model, spec
        return ()

    def version(self) -> SolverMetadata:
        if self.gamma_capable:
            return SolverMetadata(
                name="MoMWire",
                version="0.102.0",
                basis="bs2",
                engine="momwire-nec2c-bs2 [sb]",
                experimental=True,
            )
        return SolverMetadata(name="nec2c", version="1.3.3")

    def run(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        **kwargs: object,
    ) -> SimulationResult:
        del kwargs
        self.calls += 1
        self.models.append(model)
        self.specs.append(spec)
        rod = next(wire for wire in model.wires if wire.id == YAGI_GAMMA_ROD_WIRE_ID)
        connector = next(
            wire for wire in model.wires if wire.id == YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID
        )
        capacitor = next(load for load in model.loads if load.id == YAGI_GAMMA_CAPACITOR_LOAD_ID)
        # Synthetic target inside the initial bounds; not a physical reference.
        target_rod = 0.42
        target_spacing = 0.115
        target_diameter = 0.011
        target_capacitance = 45e-12
        error = (
            ((rod.length_m - target_rod) / 0.05) ** 2
            + ((connector.length_m - target_spacing) / 0.02) ** 2
            + ((rod.radius_m * 2.0 - target_diameter) / 0.002) ** 2
            + ((capacitor.capacitance_f - target_capacitance) / 10e-12) ** 2
        )
        assert math.isfinite(error)
        frequency = FrequencyResult(
            frequency_hz=spec.frequency_plan.start_hz,
            feed_tag=1,
            feed_segment=1,
            impedance_ohm=complex(50.0 + error, 0.0),
            swr=1.0,
            input_power_w=0.001,
        )
        return SimulationResult(
            status=SimulationStatus.COMPLETED,
            spec=spec,
            model_fingerprint="a" * 64,
            solver=self.version(),
            frequencies=(frequency,),
            duration_s=0.01,
        )


def _run_gamma_optimization(
    solver: GammaProbeSolver,
    *,
    seed: int = 17,
    budget: OptimizationBudget | None = None,
):
    parameters = _cebik_gamma_parameters()
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    descriptor = availability.descriptor
    locked = frozenset(
        variable.name
        for variable in descriptor.variables
        if variable.name not in GAMMA_VARIABLE_NAMES
    )
    command_budget = budget or OptimizationBudget(180, 140, patience=12)
    result = OptimizeAntenna(solver).execute(
        OptimizeAntennaCommand(
            descriptor=descriptor,
            base_spec=_base_spec(parameters),
            objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
            budget=command_budget,
            locked_variables=locked,
            seed=seed,
        )
    )
    return parameters, descriptor, result, command_budget


def test_gamma_optimizer_converges_deterministically_with_fixed_segmentation() -> None:
    first_solver = GammaProbeSolver()
    first_parameters, descriptor, first, budget = _run_gamma_optimization(first_solver)
    second_solver = GammaProbeSolver()
    _, _, second, _ = _run_gamma_optimization(second_solver)

    assert first.status is OptimizationStatus.CONVERGED
    assert first.best_parameters is not None
    assert isinstance(first.best_parameters, YagiParameters)
    assert first.best_parameters.match_type is YagiMatchType.GAMMA
    assert first.best_parameters.elements == first_parameters.elements
    assert first.best_values is not None
    assert set(first.best_values) == GAMMA_VARIABLE_NAMES
    assert first.best_score is not None
    assert first.best_score < 0.05
    assert first.best_parameters.match_length_m == pytest.approx(0.42, abs=0.03)
    assert first.best_parameters.match_spacing_m == pytest.approx(0.115, abs=0.012)
    assert first.best_parameters.match_rod_diameter_m == pytest.approx(0.011, abs=0.0012)
    assert first.best_parameters.match_capacitance_f == pytest.approx(45e-12, abs=6e-12)
    assert (
        descriptor.validate(
            {
                **descriptor.initial_values,
                **first.best_values,
            }
        )
        == ()
    )
    # The engine may extend the global phase after a late improvement, up to
    # twice the configured budget (existing contract checked in test_engine).
    assert len(first.evaluations) <= 2 * budget.total
    assert first.evaluations
    assert all(
        evaluation.feasible and evaluation.error is None and evaluation.violation == 0.0
        for evaluation in first.evaluations
    )

    assert [point.name for point in first.sensitivity] == [
        variable.name for variable in descriptor.variables if variable.name in GAMMA_VARIABLE_NAMES
    ]
    assert all(
        point.delta is not None and math.isfinite(point.delta) for point in first.sensitivity
    )

    assert first.best_values == second.best_values
    assert first.best_score == second.best_score
    assert [evaluation.values for evaluation in first.evaluations] == [
        evaluation.values for evaluation in second.evaluations
    ]

    assert first_solver.specs
    for model, spec in zip(first_solver.models, first_solver.specs, strict=True):
        counts = dict(spec.segmentation.wire_segments)
        assert counts["element-1"] == 100
        assert counts["element-2-left"] == 50
        assert counts["element-2-gamma-inner"] + counts["element-2-gamma-outer"] == 50
        assert counts["gamma-rod"] == 10
        assert counts["gamma-connector-center"] == 3
        assert counts["gamma-connector-far"] == 3
        assert validate_yagi_gamma_segmentation(model, spec) == ()
        assert model.loads[0].id == YAGI_GAMMA_CAPACITOR_LOAD_ID


def test_gamma_optimizer_never_sends_invalid_candidates_to_the_solver() -> None:
    from dataclasses import replace

    base = _cebik_gamma_parameters()
    driven = base.elements[base.driven_index]
    parameters = replace(base, match_length_m=0.45 * driven.length_m)
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    descriptor = availability.descriptor
    solver = GammaProbeSolver()
    locked = frozenset(
        variable.name
        for variable in descriptor.variables
        if variable.name not in GAMMA_VARIABLE_NAMES
    )

    result = OptimizeAntenna(solver).execute(
        OptimizeAntennaCommand(
            descriptor=descriptor,
            base_spec=_base_spec(parameters),
            objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
            budget=OptimizationBudget(24, 24, patience=4),
            locked_variables=locked,
            seed=17,
        )
    )

    assert any(
        not evaluation.feasible
        and evaluation.error is not None
        and "optimize.constraint.gamma_rod_length" in evaluation.error
        for evaluation in result.evaluations
    )
    assert solver.models
    for model, spec in zip(solver.models, solver.specs, strict=True):
        rod = next(wire for wire in model.wires if wire.id == YAGI_GAMMA_ROD_WIRE_ID)
        assert rod.length_m < driven.length_m / 2.0
        assert validate_yagi_gamma_segmentation(model, spec) == ()


def test_gamma_optimizer_keeps_nec2c_rejected_before_solving() -> None:
    parameters = _cebik_gamma_parameters()
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    solver = GammaProbeSolver(gamma_capable=False)
    locked = frozenset(
        variable.name
        for variable in availability.descriptor.variables
        if variable.name not in GAMMA_VARIABLE_NAMES
    )

    result = OptimizeAntenna(solver).execute(
        OptimizeAntennaCommand(
            descriptor=availability.descriptor,
            base_spec=_base_spec(parameters),
            objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
            budget=OptimizationBudget(4, 4, patience=2),
            locked_variables=locked,
        )
    )

    assert result.status is OptimizationStatus.ERROR
    assert result.evaluations == ()
    assert solver.calls == 0
    assert "MoMWire" in result.message
    assert "equivalent" in result.message
    assert NEC2C_CAPABILITIES.supports_full_wave_gamma_match is False
    policy_codes = {
        diagnostic.code
        for diagnostic in solver_policy_errors(
            parameters.to_antenna(),
            _base_spec(parameters),
            solver,
        )
    }
    assert GAMMA_REQUIRES_MOMWIRE_CODE in policy_codes
