# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""CP-aware scoring for the dual-polarization Yagi optimizer."""

from __future__ import annotations

import math
from dataclasses import replace

import pytest

from antennadesk.application.ports.antenna_solver import ProgressCallback
from antennadesk.application.ports.cancellation import CancelToken
from antennadesk.application.use_cases.optimize_antenna import (
    OptimizeAntenna,
    OptimizeAntennaCommand,
    _metrics,
    _score,
)
from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.dual_polarization_yagi import (
    DualPolarizationMode,
    dual_polarization_yagi_parameters,
)
from antennadesk.domain.common.validation import Diagnostic
from antennadesk.domain.optimization.descriptor import FamilyOptimizationObjective
from antennadesk.domain.optimization.engine import (
    OptimizationBudget,
    OptimizationStatus,
)
from antennadesk.domain.optimization.registry import optimizer_availability
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import (
    FarFieldPoint,
    FrequencyResult,
    SimulationResult,
    SimulationStatus,
)
from antennadesk.domain.simulation.solver import SolverCapabilities, SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec

FREQUENCY_HZ = 145_000_000.0


def _parameters(spacing_m: float = 0.0517):
    return replace(
        dual_polarization_yagi_parameters(
            frequency_hz=FREQUENCY_HZ,
            height_m=12.0,
            mode=DualPolarizationMode.LHCP,
        ),
        spacing_m=spacing_m,
    )


def _point(axial_ratio: float, gain_db: float = 6.0) -> FarFieldPoint:
    return FarFieldPoint(
        theta_deg=0.0,
        phi_deg=0.0,
        gain_vertical_db=gain_db,
        gain_horizontal_db=gain_db,
        gain_total_db=gain_db,
        axial_ratio=axial_ratio,
        tilt_deg=0.0,
        polarization="RHCP",
        e_theta_magnitude_v_per_m=None,
        e_theta_phase_deg=None,
        e_phi_magnitude_v_per_m=None,
        e_phi_phase_deg=None,
    )


def _result(axial_ratio: float, gain_db: float = 6.0) -> SimulationResult:
    return SimulationResult(
        status=SimulationStatus.COMPLETED,
        spec=SimulationSpec(
            frequency_plan=FrequencyPlan.single(FREQUENCY_HZ),
            far_field=FarFieldRequest(enabled=True),
        ),
        model_fingerprint="a" * 64,
        solver=SolverMetadata(name="fake", version="1.0"),
        frequencies=(
            FrequencyResult(
                frequency_hz=FREQUENCY_HZ,
                feed_tag=1,
                feed_segment=1,
                impedance_ohm=complex(50.0, 0.0),
                swr=1.0,
                input_power_w=0.001,
                far_field=(_point(axial_ratio, gain_db),),
            ),
        ),
    )


def _command(
    objective: FamilyOptimizationObjective,
    *,
    locked: frozenset[str] = frozenset(),
):
    parameters = _parameters()
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    return OptimizeAntennaCommand(
        descriptor=availability.descriptor,
        base_spec=SimulationSpec(
            frequency_plan=FrequencyPlan.single(FREQUENCY_HZ),
            far_field=FarFieldRequest(enabled=True),
        ),
        objective=objective,
        budget=OptimizationBudget(40, 20, 8),
        locked_variables=locked,
    )


def test_metrics_extracts_axial_ratio_and_cp_gain() -> None:
    circular = _metrics(
        _result(1.0),
        FREQUENCY_HZ,
        50.0,
        0.0,
        needs_gain=True,
        needs_bandwidth=False,
    )
    linear = _metrics(
        _result(100.0),
        FREQUENCY_HZ,
        50.0,
        0.0,
        needs_gain=True,
        needs_bandwidth=False,
    )

    assert circular["axial_ratio_db"] == pytest.approx(0.0)
    assert circular["cp_gain_db"] == pytest.approx(6.0)
    assert linear["axial_ratio_db"] == pytest.approx(40.0)
    assert linear["cp_gain_db"] < circular["cp_gain_db"]


def test_cp_objectives_score_the_matching_metric() -> None:
    metrics = {"axial_ratio_db": 2.5, "cp_gain_db": 5.0, "swr": 1.2}

    assert _score(_command(FamilyOptimizationObjective.MIN_AXIAL_RATIO), metrics) == pytest.approx(
        2.5
    )
    assert _score(_command(FamilyOptimizationObjective.MAX_CP_GAIN), metrics) == pytest.approx(-5.0)


class SpacingSolver:
    """A CP solver whose axial ratio is minimized at a target spacing."""

    def __init__(self, target_spacing_m: float) -> None:
        self.target_spacing_m = target_spacing_m
        self.models: list[AntennaModel] = []

    def capabilities(self) -> SolverCapabilities:
        return SolverCapabilities(
            name="spacing",
            supports_frequency_sweep=True,
            supports_currents=True,
            supports_far_field=True,
            supports_perfect_ground=True,
            supports_finite_ground=True,
            supports_extended_thin_wire_kernel=True,
        )

    def validate(self, model: AntennaModel, spec: SimulationSpec) -> tuple[Diagnostic, ...]:
        del model, spec
        return ()

    def version(self) -> SolverMetadata:
        return SolverMetadata(name="spacing", version="1.0")

    def run(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        *,
        progress_callback: ProgressCallback | None = None,
        cancel_token: CancelToken | None = None,
    ) -> SimulationResult:
        del progress_callback, cancel_token
        self.models.append(model)
        spacing = _spacing_m(model)
        axial_ratio = 1.0 + 5000.0 * (spacing - self.target_spacing_m) ** 2
        return SimulationResult(
            status=SimulationStatus.COMPLETED,
            spec=spec,
            model_fingerprint="a" * 64,
            solver=self.version(),
            frequencies=(
                FrequencyResult(
                    frequency_hz=FREQUENCY_HZ,
                    feed_tag=1,
                    feed_segment=1,
                    impedance_ohm=complex(50.0, 0.0),
                    swr=1.0,
                    input_power_w=0.001,
                    far_field=(_point(axial_ratio),),
                ),
            ),
        )


def _spacing_m(model: AntennaModel) -> float:
    horizontal = next(wire for wire in model.wires if wire.id == "H-element-1")
    vertical = next(wire for wire in model.wires if wire.id == "V-element-1")
    return abs(horizontal.start.x_m - vertical.start.x_m)


def test_cp_optimizer_moves_spacing_toward_the_target_ratio() -> None:
    target = 0.0517
    initial = _parameters(spacing_m=0.07)
    availability = optimizer_availability(initial)
    assert availability.descriptor is not None
    locked = frozenset(
        variable.name
        for variable in availability.descriptor.variables
        if variable.name != "spacing_m"
    )
    command = OptimizeAntennaCommand(
        descriptor=availability.descriptor,
        base_spec=SimulationSpec(
            frequency_plan=FrequencyPlan.single(FREQUENCY_HZ),
            far_field=FarFieldRequest(enabled=True),
        ),
        objective=FamilyOptimizationObjective.MIN_AXIAL_RATIO,
        budget=OptimizationBudget(60, 30, 10),
        locked_variables=locked,
    )

    result = OptimizeAntenna(SpacingSolver(target)).execute(command)
    second = OptimizeAntenna(SpacingSolver(target)).execute(command)

    assert result.status in {
        OptimizationStatus.CONVERGED,
        OptimizationStatus.MAX_EVALUATIONS,
    }
    assert result.best_values is not None
    assert result.best_metrics["axial_ratio_db"] < 2.0
    assert result.best_values["spacing_m"] == pytest.approx(target, abs=0.004)
    assert second.best_values == result.best_values
    assert result.best_parameters is not None
    assert math.isfinite(result.best_metrics["cp_gain_db"])
