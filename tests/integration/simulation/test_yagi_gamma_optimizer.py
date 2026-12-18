# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Real-solver QA for the bounded Yagi gamma-match optimizer.

The target is the ordinary 50-ohm system impedance, and this module makes no
measured-gamma-reference or accuracy claim. The `nec2c` case verifies the
explicit pre-solve policy rejection; the optional MoMWire case verifies that
the Cebik geometry runs deterministically with the fixed gamma segmentation.
"""

from __future__ import annotations

import math

import pytest

from antennadesk.application.discretization import apply_model_segmentation_contract
from antennadesk.application.solver_policy import (
    GAMMA_EXPERIMENTAL_CODE,
    GAMMA_KERNEL_POLICY_CODE,
    GAMMA_REQUIRES_MOMWIRE_CODE,
    validate_solver_policy,
    validate_yagi_gamma_segmentation,
)
from antennadesk.application.use_cases.optimize_antenna import (
    OptimizeAntenna,
    OptimizeAntennaCommand,
)
from antennadesk.application.use_cases.run_simulation import (
    RunSimulation,
    RunSimulationCommand,
)
from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.yagi import (
    YAGI_GAMMA_CAPACITOR_LOAD_ID,
    YagiElement,
    YagiMatchType,
    YagiParameters,
)
from antennadesk.domain.common.validation import Diagnostic, DomainValidationError, Severity
from antennadesk.domain.environment.ground import FREE_SPACE
from antennadesk.domain.optimization.descriptor import (
    AntennaOptimizerDescriptor,
    FamilyOptimizationObjective,
)
from antennadesk.domain.optimization.engine import OptimizationBudget, OptimizationStatus
from antennadesk.domain.optimization.registry import optimizer_availability
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.solver import (
    SolverCapabilities,
    SolverMetadata,
)
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.momwire.solver import MoMWireSolver
from antennadesk.simulation.nec2.solver import Nec2cSolver
from antennadesk.ui.solver_locator import find_momwire

pytestmark = pytest.mark.science

INCH_M = 0.0254
GAMMA_VARIABLE_NAMES = frozenset(
    {
        "match_length_m",
        "match_spacing_m",
        "match_rod_diameter_m",
        "match_capacitance_f",
    }
)


def _cebik_gamma() -> YagiParameters:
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
        include_conductor_losses=False,
        timeout_s=30.0,
    )


def _locked_non_gamma(descriptor: AntennaOptimizerDescriptor) -> frozenset[str]:
    return frozenset(
        variable.name
        for variable in descriptor.variables
        if variable.name not in GAMMA_VARIABLE_NAMES
    )


class _RecordingSolver:
    """Delegate to a real adapter while recording the exact solver calls."""

    def __init__(self, inner: object) -> None:
        self.inner = inner
        self.calls: list[tuple[AntennaModel, SimulationSpec]] = []

    def capabilities(self) -> SolverCapabilities:
        return self.inner.capabilities()  # type: ignore[attr-defined,no-any-return]

    def validate(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
    ) -> tuple[Diagnostic, ...]:
        return self.inner.validate(model, spec)  # type: ignore[attr-defined,no-any-return]

    def version(self) -> SolverMetadata:
        return self.inner.version()  # type: ignore[attr-defined,no-any-return]

    def run(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        **kwargs: object,
    ) -> object:
        self.calls.append((model, spec))
        return self.inner.run(model, spec, **kwargs)  # type: ignore[attr-defined]


def _assert_fixed_gamma_segmentation(
    calls: list[tuple[AntennaModel, SimulationSpec]],
) -> None:
    assert calls
    for model, spec in calls:
        counts = dict(spec.segmentation.wire_segments)
        assert counts["element-1"] == 100
        assert counts["element-2-left"] == 50
        assert counts["element-2-gamma-inner"] >= 1
        assert counts["element-2-gamma-outer"] >= 1
        assert counts["element-2-gamma-inner"] + counts["element-2-gamma-outer"] == 50
        assert counts["gamma-rod"] == 10
        assert counts["gamma-connector-center"] == 3
        assert counts["gamma-connector-far"] == 3
        assert validate_yagi_gamma_segmentation(model, spec) == ()
        assert spec.extended_thin_wire_kernel is True
        assert model.loads[0].id == YAGI_GAMMA_CAPACITOR_LOAD_ID


def test_yagi_gamma_optimizer_is_rejected_by_real_nec2c_before_solving(
    solver: Nec2cSolver,
) -> None:
    parameters = _cebik_gamma()
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    descriptor = availability.descriptor
    model = parameters.to_antenna(name="Cebik gamma")
    spec = _base_spec(parameters)

    policy = validate_solver_policy(model, spec, solver.capabilities())
    assert any(
        diagnostic.code == GAMMA_REQUIRES_MOMWIRE_CODE and diagnostic.severity is Severity.ERROR
        for diagnostic in policy
    )

    recorder = _RecordingSolver(solver)
    result = OptimizeAntenna(recorder).execute(  # type: ignore[arg-type]
        OptimizeAntennaCommand(
            descriptor=descriptor,
            base_spec=spec,
            objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
            budget=OptimizationBudget(4, 4, patience=2),
            locked_variables=_locked_non_gamma(descriptor),
            seed=9,
        )
    )

    assert result.status is OptimizationStatus.ERROR
    assert result.evaluations == ()
    assert recorder.calls == []
    assert "MoMWire" in result.message
    assert "equivalent" in result.message
    with pytest.raises(DomainValidationError, match="MoMWire"):
        RunSimulation(recorder).execute(  # type: ignore[arg-type]
            RunSimulationCommand(model=model, spec=spec)
        )
    assert recorder.calls == []


@pytest.mark.skipif(
    find_momwire() is None,
    reason="the optional MoMWire worker is not installed",
)
def test_yagi_gamma_optimizer_is_deterministic_on_real_momwire() -> None:
    executable = find_momwire()
    assert executable is not None
    parameters = _cebik_gamma()
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    descriptor = availability.descriptor
    locked = _locked_non_gamma(descriptor)
    spec = _base_spec(parameters)
    inner = MoMWireSolver(executable)
    recorder = _RecordingSolver(inner)

    def run_once():
        return OptimizeAntenna(recorder).execute(  # type: ignore[arg-type]
            OptimizeAntennaCommand(
                descriptor=descriptor,
                base_spec=spec,
                objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
                budget=OptimizationBudget(4, 4, patience=2),
                locked_variables=locked,
                seed=9,
            )
        )

    try:
        first = run_once()
        second = run_once()
    finally:
        inner.close()

    assert first.status not in {
        OptimizationStatus.ERROR,
        OptimizationStatus.CANCELLED,
    }
    assert second.status not in {
        OptimizationStatus.ERROR,
        OptimizationStatus.CANCELLED,
    }
    assert first.evaluations
    assert all(
        evaluation.feasible
        and evaluation.error is None
        and evaluation.score is not None
        and math.isfinite(evaluation.score)
        for evaluation in first.evaluations
    )
    assert first.best_parameters is not None
    assert isinstance(first.best_parameters, YagiParameters)
    assert first.best_parameters.match_type is YagiMatchType.GAMMA
    assert first.best_parameters.elements == parameters.elements
    assert first.best_parameters.height_m == pytest.approx(parameters.height_m)
    assert first.best_values is not None
    assert set(first.best_values) == GAMMA_VARIABLE_NAMES
    assert descriptor.validate({**descriptor.initial_values, **first.best_values}) == ()
    assert first.best_score is not None
    assert math.isfinite(first.best_score)
    assert math.isfinite(first.best_metrics["resistance_ohm"])
    assert math.isfinite(first.best_metrics["reactance_ohm"])
    assert [point.name for point in first.sensitivity] == [
        variable.name for variable in descriptor.variables if variable.name in GAMMA_VARIABLE_NAMES
    ]
    assert all(point.delta is None or math.isfinite(point.delta) for point in first.sensitivity)

    assert first.best_values == second.best_values
    assert first.best_score == second.best_score
    assert [evaluation.values for evaluation in first.evaluations] == [
        evaluation.values for evaluation in second.evaluations
    ]

    _assert_fixed_gamma_segmentation(recorder.calls)
    model, candidate_spec = recorder.calls[0]
    policy = validate_solver_policy(model, candidate_spec, inner.capabilities())
    assert all(diagnostic.severity is not Severity.ERROR for diagnostic in policy)
    codes = {diagnostic.code for diagnostic in policy}
    assert GAMMA_EXPERIMENTAL_CODE in codes
    assert GAMMA_KERNEL_POLICY_CODE in codes
    metadata = inner.version()
    assert metadata.name == "MoMWire"
    assert metadata.basis == "bs2"
    assert metadata.experimental is True
