# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from dataclasses import replace
from types import SimpleNamespace

import pytest

from antennadesk.application.use_cases.optimize_dipole_length import (
    OptimizeDipoleLength,
    OptimizeDipoleLengthCommand,
)
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.common.validation import Diagnostic, Severity
from antennadesk.domain.optimization.length import (
    LengthOptimizationSpec,
    LengthOptimizationStatus,
    OptimizationObjective,
)
from antennadesk.domain.optimization.synthesis import swr_for_resistance
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import (
    FrequencyResult,
    SimulationResult,
    SimulationStatus,
)
from antennadesk.domain.simulation.solver import SolverCapabilities, SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec


class AnalyticalDipoleSolver:
    def __init__(self, resonance_length_m: float = 20.3) -> None:
        self.resonance_length_m = resonance_length_m
        self.specs: list[SimulationSpec] = []
        self.lengths: list[float] = []

    def capabilities(self) -> SolverCapabilities:
        return SolverCapabilities(
            name="analytical",
            supports_frequency_sweep=True,
            supports_currents=True,
            supports_far_field=True,
            supports_perfect_ground=True,
            supports_finite_ground=True,
            supports_extended_thin_wire_kernel=True,
        )

    def validate(
        self,
        model: object,
        spec: SimulationSpec,
    ) -> tuple[Diagnostic, ...]:
        return ()

    def version(self) -> SolverMetadata:
        return SolverMetadata(name="analytical", version="1.0")

    def run(
        self,
        model: object,
        spec: SimulationSpec,
        *,
        progress_callback: object = None,
        cancel_token: object = None,
    ) -> SimulationResult:
        from antennadesk.domain.antennas.antenna import AntennaModel

        assert isinstance(model, AntennaModel)
        length = model.wires[0].length_m
        self.lengths.append(length)
        self.specs.append(spec)
        reactance = 5.0 * (length - self.resonance_length_m)
        return SimulationResult(
            status=SimulationStatus.COMPLETED,
            spec=spec,
            model_fingerprint="a" * 64,
            solver=self.version(),
            frequencies=(
                FrequencyResult(
                    frequency_hz=model.design_frequency_hz,
                    feed_tag=1,
                    feed_segment=11,
                    impedance_ohm=complex(70.0, reactance),
                    swr=2.0,
                    input_power_w=0.001,
                ),
            ),
            duration_s=0.0,
        )


def test_optimizes_length_and_computes_sensitivity() -> None:
    solver = AnalyticalDipoleSolver()
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    )
    base_spec = SimulationSpec(
        frequency_plan=FrequencyPlan.sweep(6_900_000.0, 7_300_000.0, 21),
        far_field=FarFieldRequest(enabled=True),
    )
    result = OptimizeDipoleLength(solver).execute(
        OptimizeDipoleLengthCommand(
            parameters=parameters,
            base_spec=base_spec,
            optimization_spec=LengthOptimizationSpec(
                min_length_m=18.0,
                max_length_m=22.0,
                max_evaluations=12,
                reactance_tolerance_ohm=0.05,
            ),
        )
    )

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_length_m == pytest.approx(20.3, abs=0.01)
    assert result.best_impedance_ohm is not None
    assert result.best_impedance_ohm.imag == pytest.approx(0.0, abs=0.05)
    assert len(result.sensitivity) == 4
    assert all(spec.frequency_plan.is_single for spec in solver.specs)
    assert all(spec.far_field.enabled is False for spec in solver.specs)
    assert min(solver.lengths) == pytest.approx(18.0)
    assert max(solver.lengths) == pytest.approx(22.0)


def test_reports_monotonic_evaluation_progress() -> None:
    solver = AnalyticalDipoleSolver()
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    )
    base_spec = SimulationSpec(
        frequency_plan=FrequencyPlan.sweep(6_900_000.0, 7_300_000.0, 21),
        far_field=FarFieldRequest(enabled=True),
    )
    seen: list[int] = []

    result = OptimizeDipoleLength(solver).execute(
        OptimizeDipoleLengthCommand(
            parameters=parameters,
            base_spec=base_spec,
            optimization_spec=LengthOptimizationSpec(
                min_length_m=18.0,
                max_length_m=22.0,
                max_evaluations=12,
                reactance_tolerance_ohm=0.05,
            ),
            progress=seen.append,
        )
    )

    assert seen == list(range(1, len(seen) + 1))
    assert seen[-1] == len(result.evaluations) + len(result.sensitivity)


def test_target_impedance_search_reports_swr_against_the_target() -> None:
    solver = AnalyticalDipoleSolver()
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    )
    result = OptimizeDipoleLength(solver).execute(
        OptimizeDipoleLengthCommand(
            parameters=parameters,
            base_spec=SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
            optimization_spec=LengthOptimizationSpec(
                min_length_m=19.0,
                max_length_m=21.0,
                objective=OptimizationObjective.TARGET_IMPEDANCE,
                target_resistance_ohm=300.0,
                max_evaluations=9,
            ),
        )
    )

    assert result.best_impedance_ohm is not None
    expected = swr_for_resistance(result.best_impedance_ohm, 300.0)
    assert result.best_swr == pytest.approx(expected)


def test_optimizes_a_folded_dipole_element_length() -> None:
    from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters

    solver = AnalyticalDipoleSolver()
    parameters = FoldedDipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        spacing_m=0.2,
    )
    result = OptimizeDipoleLength(solver).execute(
        OptimizeDipoleLengthCommand(
            parameters=parameters,
            base_spec=SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
            optimization_spec=LengthOptimizationSpec(
                min_length_m=18.0,
                max_length_m=22.0,
                max_evaluations=12,
            ),
        )
    )

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_length_m == pytest.approx(20.3, abs=0.01)


def test_optimizes_a_loop_circumference() -> None:
    from antennadesk.domain.antennas.loop import LoopParameters

    solver = AnalyticalDipoleSolver(resonance_length_m=10.3)
    parameters = LoopParameters(
        frequency_hz=7_100_000.0,
        circumference_m=40.0,
        height_m=8.0,
        sides=4,
    )
    result = OptimizeDipoleLength(solver).execute(
        OptimizeDipoleLengthCommand(
            parameters=parameters,
            base_spec=SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
            optimization_spec=LengthOptimizationSpec(
                min_length_m=36.0,
                max_length_m=44.0,
                max_evaluations=12,
            ),
        )
    )

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_length_m == pytest.approx(41.2, abs=0.02)
    assert max(solver.lengths) == pytest.approx(11.0)


class BandwidthSolver:
    def capabilities(self) -> SolverCapabilities:
        return SolverCapabilities(
            name="bandwidth",
            supports_frequency_sweep=True,
            supports_currents=True,
            supports_far_field=True,
            supports_perfect_ground=True,
            supports_finite_ground=True,
            supports_extended_thin_wire_kernel=True,
        )

    def validate(self, model: object, spec: SimulationSpec) -> tuple[Diagnostic, ...]:
        return ()

    def version(self) -> SolverMetadata:
        return SolverMetadata(name="bandwidth", version="1.0")

    def run(
        self,
        model: object,
        spec: SimulationSpec,
        *,
        progress_callback: object = None,
        cancel_token: object = None,
    ) -> SimulationResult:
        from antennadesk.domain.antennas.antenna import AntennaModel

        assert isinstance(model, AntennaModel)
        length = model.wires[0].length_m
        half_width = max(0.0, 200_000.0 - abs(length - 20.3) * 100_000.0)
        frequencies = tuple(
            FrequencyResult(
                frequency_hz=frequency_hz,
                feed_tag=1,
                feed_segment=11,
                impedance_ohm=complex(50.0, 0.0),
                swr=1.5 if abs(frequency_hz - 7_100_000.0) <= half_width else 3.0,
                input_power_w=0.001,
            )
            for frequency_hz in spec.frequency_plan.frequencies_hz
        )
        return SimulationResult(
            status=SimulationStatus.COMPLETED,
            spec=spec,
            model_fingerprint="a" * 64,
            solver=self.version(),
            frequencies=frequencies,
        )


def test_optimizes_for_maximum_swr_bandwidth() -> None:
    from antennadesk.domain.optimization.length import OptimizationObjective

    solver = BandwidthSolver()
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    )
    result = OptimizeDipoleLength(solver).execute(
        OptimizeDipoleLengthCommand(
            parameters=parameters,
            base_spec=SimulationSpec(
                frequency_plan=FrequencyPlan.sweep(6_800_000.0, 7_400_000.0, 13)
            ),
            optimization_spec=LengthOptimizationSpec(
                min_length_m=18.0,
                max_length_m=22.0,
                objective=OptimizationObjective.MAX_BANDWIDTH,
                swr_limit=2.0,
                max_evaluations=40,
                length_tolerance_m=0.02,
            ),
        )
    )

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_length_m is not None
    assert 19.5 <= result.best_length_m <= 21.0
    assert result.best_bandwidth_hz is not None
    assert result.best_bandwidth_hz > 250_000.0
    assert solver is not None


class EfficiencySolver(AnalyticalDipoleSolver):
    def run(
        self,
        model: object,
        spec: SimulationSpec,
        *,
        progress_callback: object = None,
        cancel_token: object = None,
    ) -> SimulationResult:
        from antennadesk.domain.antennas.antenna import AntennaModel
        from antennadesk.domain.simulation.result import PowerBudget

        assert isinstance(model, AntennaModel)
        length = model.wires[0].length_m
        efficiency = 90.0 - abs(length - 19.5)
        return SimulationResult(
            status=SimulationStatus.COMPLETED,
            spec=spec,
            model_fingerprint="a" * 64,
            solver=self.version(),
            frequencies=(
                FrequencyResult(
                    frequency_hz=model.design_frequency_hz,
                    feed_tag=1,
                    feed_segment=11,
                    impedance_ohm=complex(50.0, 0.0),
                    swr=1.2,
                    input_power_w=1.0,
                    power_budget=PowerBudget(
                        input_w=1.0,
                        radiated_w=efficiency / 100.0,
                        structure_loss_w=1.0 - efficiency / 100.0,
                        network_loss_w=0.0,
                        efficiency_percent=efficiency,
                    ),
                ),
            ),
        )


def test_optimizes_for_maximum_efficiency() -> None:
    from antennadesk.domain.optimization.length import OptimizationObjective

    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    )
    result = OptimizeDipoleLength(EfficiencySolver()).execute(
        OptimizeDipoleLengthCommand(
            parameters=parameters,
            base_spec=SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
            optimization_spec=LengthOptimizationSpec(
                min_length_m=18.0,
                max_length_m=22.0,
                objective=OptimizationObjective.MAX_EFFICIENCY,
                max_evaluations=41,
            ),
        )
    )

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_length_m == pytest.approx(19.5, abs=0.03)
    assert result.best_efficiency_percent == pytest.approx(90.0, abs=0.05)


def test_rejects_missing_sweep_or_far_field_requests() -> None:
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    )
    solver = AnalyticalDipoleSolver()
    base_spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(7_100_000.0),
        far_field=FarFieldRequest(enabled=False),
    )

    with pytest.raises(ValueError, match="requires a frequency sweep"):
        OptimizeDipoleLength(solver).execute(
            OptimizeDipoleLengthCommand(
                parameters=parameters,
                base_spec=base_spec,
                optimization_spec=LengthOptimizationSpec(
                    min_length_m=18.0,
                    max_length_m=22.0,
                    objective=OptimizationObjective.MAX_BANDWIDTH,
                ),
            )
        )

    with pytest.raises(ValueError, match="requires a far-field request"):
        OptimizeDipoleLength(solver).execute(
            OptimizeDipoleLengthCommand(
                parameters=parameters,
                base_spec=base_spec,
                optimization_spec=LengthOptimizationSpec(
                    min_length_m=18.0,
                    max_length_m=22.0,
                    objective=OptimizationObjective.MAX_GAIN,
                ),
            )
        )


def test_reports_cancelled_and_malformed_solver_results() -> None:
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    )

    class CancelledSolver(AnalyticalDipoleSolver):
        def run(
            self,
            model: object,
            spec: SimulationSpec,
            *,
            progress_callback: object = None,
            cancel_token: object = None,
        ) -> SimulationResult:
            return SimulationResult(
                status=SimulationStatus.CANCELLED,
                spec=spec,
                model_fingerprint="a" * 64,
                solver=self.version(),
                frequencies=(),
            )

    cancelled = OptimizeDipoleLength(CancelledSolver()).execute(
        OptimizeDipoleLengthCommand(
            parameters=parameters,
            base_spec=SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
            optimization_spec=LengthOptimizationSpec(
                min_length_m=18.0,
                max_length_m=22.0,
            ),
        )
    )
    assert cancelled.status is LengthOptimizationStatus.CANCELLED

    class ErrorSolver(AnalyticalDipoleSolver):
        def run(
            self,
            model: object,
            spec: SimulationSpec,
            *,
            progress_callback: object = None,
            cancel_token: object = None,
        ) -> SimulationResult:
            return SimulationResult(
                status=SimulationStatus.ERROR,
                spec=spec,
                model_fingerprint="a" * 64,
                solver=self.version(),
                frequencies=(),
                diagnostics=(
                    Diagnostic(
                        code="solver.failed",
                        severity=Severity.ERROR,
                        message="solver exploded",
                    ),
                ),
            )

    failed = OptimizeDipoleLength(ErrorSolver()).execute(
        OptimizeDipoleLengthCommand(
            parameters=parameters,
            base_spec=SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
            optimization_spec=LengthOptimizationSpec(
                min_length_m=18.0,
                max_length_m=22.0,
            ),
        )
    )
    assert failed.status is LengthOptimizationStatus.ERROR
    assert failed.message == "solver exploded"


def test_gain_objective_records_the_far_field_maximum() -> None:
    from antennadesk.domain.simulation.result import FarFieldPoint

    class GainSolver(AnalyticalDipoleSolver):
        def run(
            self,
            model: object,
            spec: SimulationSpec,
            *,
            progress_callback: object = None,
            cancel_token: object = None,
        ) -> SimulationResult:
            claim = super().run(
                model,
                spec,
                progress_callback=progress_callback,
                cancel_token=cancel_token,
            )
            frequency = claim.frequencies[0]
            point = FarFieldPoint(
                theta_deg=0.0,
                phi_deg=0.0,
                gain_vertical_db=2.0,
                gain_horizontal_db=1.0,
                gain_total_db=2.14,
                axial_ratio=1.0,
                tilt_deg=0.0,
                polarization="linear",
                e_theta_magnitude_v_per_m=None,
                e_theta_phase_deg=None,
                e_phi_magnitude_v_per_m=None,
                e_phi_phase_deg=None,
            )
            return replace(
                claim,
                frequencies=(replace(frequency, far_field=(point,)),),
            )

    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    )
    result = OptimizeDipoleLength(GainSolver()).execute(
        OptimizeDipoleLengthCommand(
            parameters=parameters,
            base_spec=SimulationSpec(
                frequency_plan=FrequencyPlan.single(7_100_000.0),
                far_field=FarFieldRequest(enabled=True),
            ),
            optimization_spec=LengthOptimizationSpec(
                min_length_m=18.0,
                max_length_m=22.0,
                objective=OptimizationObjective.MAX_GAIN,
                max_evaluations=5,
            ),
        )
    )

    assert result.status is LengthOptimizationStatus.CONVERGED
    assert result.best_gain_db == pytest.approx(2.14)


def test_sensitivity_skips_out_of_bounds_offsets_and_cancellation(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import antennadesk.application.use_cases.optimize_dipole_length as module
    from antennadesk.domain.optimization.length import LengthOptimizationResult

    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    )

    def fake_optimize(
        evaluate: object,
        spec: LengthOptimizationSpec,
        *,
        cancel_check: object = None,
    ) -> LengthOptimizationResult:
        del evaluate, spec, cancel_check
        return LengthOptimizationResult(
            status=LengthOptimizationStatus.CONVERGED,
            best_length_m=20.0,
            best_impedance_ohm=complex(50.0, 0.0),
            best_swr=1.0,
            evaluations=(),
        )

    monkeypatch.setattr(module, "optimize_length", fake_optimize)

    skipped = OptimizeDipoleLength(AnalyticalDipoleSolver()).execute(
        OptimizeDipoleLengthCommand(
            parameters=parameters,
            base_spec=SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
            optimization_spec=LengthOptimizationSpec(
                min_length_m=18.0,
                max_length_m=22.0,
                sensitivity_offsets_m=(10.0,),
            ),
        )
    )
    assert skipped.sensitivity == ()

    cancel_token = SimpleNamespace(is_cancelled=lambda: True)
    cancelled_sensitivity = OptimizeDipoleLength(AnalyticalDipoleSolver()).execute(
        OptimizeDipoleLengthCommand(
            parameters=parameters,
            base_spec=SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
            optimization_spec=LengthOptimizationSpec(
                min_length_m=18.0,
                max_length_m=22.0,
                sensitivity_offsets_m=(0.01,),
            ),
            cancel_token=cancel_token,  # type: ignore[arg-type]
        )
    )
    assert cancelled_sensitivity.sensitivity == ()


def test_sensitivity_breaks_on_a_cancelled_probe(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import antennadesk.application.use_cases.optimize_dipole_length as module
    from antennadesk.domain.optimization.length import LengthOptimizationResult

    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
    )

    def fake_optimize(
        evaluate: object,
        spec: LengthOptimizationSpec,
        *,
        cancel_check: object = None,
    ) -> LengthOptimizationResult:
        del evaluate, spec, cancel_check
        return LengthOptimizationResult(
            status=LengthOptimizationStatus.CONVERGED,
            best_length_m=20.0,
            best_impedance_ohm=complex(50.0, 0.0),
            best_swr=1.0,
            evaluations=(),
        )

    monkeypatch.setattr(module, "optimize_length", fake_optimize)

    class CancelledSolver(AnalyticalDipoleSolver):
        def run(
            self,
            model: object,
            spec: SimulationSpec,
            *,
            progress_callback: object = None,
            cancel_token: object = None,
        ) -> SimulationResult:
            del model, progress_callback, cancel_token
            return SimulationResult(
                status=SimulationStatus.CANCELLED,
                spec=spec,
                model_fingerprint="a" * 64,
                solver=self.version(),
                frequencies=(),
            )

    cancelled_probe = OptimizeDipoleLength(CancelledSolver()).execute(
        OptimizeDipoleLengthCommand(
            parameters=parameters,
            base_spec=SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
            optimization_spec=LengthOptimizationSpec(
                min_length_m=18.0,
                max_length_m=22.0,
                sensitivity_offsets_m=(0.01,),
            ),
        )
    )
    assert cancelled_probe.sensitivity == ()


def test_reports_conversion_errors_for_unsupported_parameters() -> None:
    from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters

    yagi = YagiParameters(
        frequency_hz=14_100_000.0,
        elements=(
            YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
            YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
        ),
        height_m=10.0,
    )
    unsupported = OptimizeDipoleLength(AnalyticalDipoleSolver()).execute(
        OptimizeDipoleLengthCommand(
            parameters=yagi,  # type: ignore[arg-type]
            base_spec=SimulationSpec(frequency_plan=FrequencyPlan.single(14_100_000.0)),
            optimization_spec=LengthOptimizationSpec(
                min_length_m=18.0,
                max_length_m=22.0,
            ),
        )
    )
    assert unsupported.status is LengthOptimizationStatus.ERROR
    assert unsupported.best_length_m is None
    assert unsupported.message
