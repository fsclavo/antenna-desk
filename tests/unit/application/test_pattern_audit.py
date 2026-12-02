# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Post-run audit of far-field patterns against the planned budget."""

from __future__ import annotations

import pytest

from antennadesk.application.pattern_audit import (
    PATTERN_BUDGET_EXCEEDED_CODE,
    audit_pattern_output,
    planned_pattern_count,
)
from antennadesk.application.use_cases.run_simulation import (
    RunSimulation,
    RunSimulationCommand,
)
from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.dual_polarization_yagi import (
    DualPolarizationMode,
    dual_polarization_yagi_parameters,
)
from antennadesk.domain.common.validation import Diagnostic, Severity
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
START_HZ = FREQUENCY_HZ * 0.95
STOP_HZ = FREQUENCY_HZ * 1.05
FAR_FIELD_POINT = FarFieldPoint(
    theta_deg=0.0,
    phi_deg=0.0,
    gain_vertical_db=0.0,
    gain_horizontal_db=0.0,
    gain_total_db=6.0,
    axial_ratio=1.0,
    tilt_deg=0.0,
    polarization="linear",
    e_theta_magnitude_v_per_m=None,
    e_theta_phase_deg=None,
    e_phi_magnitude_v_per_m=None,
    e_phi_phase_deg=None,
)


def _spec(*, snapshots: int | None = 5, enabled: bool = True) -> SimulationSpec:
    plan = FrequencyPlan.sweep(START_HZ, STOP_HZ, 100)
    pattern_frequencies = (
        plan.snapshot_frequencies(snapshots, preferred_frequency_hz=FREQUENCY_HZ)
        if snapshots is not None and enabled
        else ()
    )
    return SimulationSpec(
        frequency_plan=plan,
        far_field=FarFieldRequest(enabled=enabled, theta_count=19, phi_count=37),
        pattern_frequencies_hz=pattern_frequencies,
    )


def _result(
    spec: SimulationSpec,
    *,
    pattern_indices: set[int] | None,
    raw_text: str = "",
) -> SimulationResult:
    frequencies = tuple(
        FrequencyResult(
            frequency_hz=frequency_hz,
            feed_tag=1,
            feed_segment=1,
            impedance_ohm=complex(50.0, 0.0),
            swr=1.0,
            input_power_w=1.0,
            far_field=(
                (FAR_FIELD_POINT,) if pattern_indices is None or index in pattern_indices else ()
            ),
        )
        for index, frequency_hz in enumerate(spec.frequency_plan.frequencies_hz)
    )
    return SimulationResult(
        status=SimulationStatus.COMPLETED,
        spec=spec,
        model_fingerprint="f" * 64,
        solver=SolverMetadata(name="fake", version="1.0"),
        frequencies=frequencies,
        raw_output=raw_text,
    )


def _snapshot_indices(spec: SimulationSpec) -> set[int]:
    snapshots = set(spec.pattern_frequencies_hz)
    return {
        index
        for index, frequency_hz in enumerate(spec.frequency_plan.frequencies_hz)
        if frequency_hz in snapshots
    }


def test_a_sweep_with_patterns_at_every_frequency_warns() -> None:
    spec = _spec()
    result = _result(spec, pattern_indices=None)

    audit = audit_pattern_output(result)

    assert planned_pattern_count(spec) == 5
    assert audit.exceeded
    assert audit.planned_pattern_count == 5
    assert audit.actual_pattern_count == 100
    assert audit.actual_point_count == 100
    assert audit.estimated_project_bytes > 0
    assert audit.diagnostic is not None
    assert audit.diagnostic.code == PATTERN_BUDGET_EXCEEDED_CODE
    assert audit.diagnostic.severity is Severity.WARNING
    assert audit.diagnostic.field == "far_field"
    assert "100 pattern frequencies" in audit.diagnostic.message
    assert "5-snapshot plan" in audit.diagnostic.message


def test_a_planned_five_snapshot_result_does_not_warn() -> None:
    spec = _spec()
    result = _result(spec, pattern_indices=_snapshot_indices(spec))

    audit = audit_pattern_output(result)

    assert not audit.exceeded
    assert audit.diagnostic is None
    assert audit.actual_pattern_count == 5
    assert audit.actual_point_count == 5


def test_a_disabled_far_field_result_does_not_warn() -> None:
    spec = _spec(snapshots=None, enabled=False)
    result = _result(spec, pattern_indices=set())

    audit = audit_pattern_output(result)

    assert planned_pattern_count(spec) == 0
    assert not audit.exceeded
    assert audit.actual_pattern_count == 0
    assert audit.diagnostic is None


def test_an_empty_result_does_not_warn() -> None:
    spec = _spec()
    result = SimulationResult(
        status=SimulationStatus.ERROR,
        spec=spec,
        model_fingerprint="f" * 64,
        solver=SolverMetadata(name="fake", version="1.0"),
        frequencies=(),
    )

    audit = audit_pattern_output(result)

    assert not audit.exceeded
    assert audit.diagnostic is None
    assert audit.raw_text_bytes == 0


def test_a_planned_result_over_the_per_run_budget_warns(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        "antennadesk.application.pattern_audit.DEFAULT_MAX_PROJECT_BYTES",
        1,
    )
    spec = _spec()
    result = _result(spec, pattern_indices=_snapshot_indices(spec))

    audit = audit_pattern_output(result)

    assert audit.exceeded
    assert audit.diagnostic is not None
    assert audit.diagnostic.code == PATTERN_BUDGET_EXCEEDED_CODE
    assert "run budget" in audit.diagnostic.message


def test_a_planned_result_over_the_entry_limit_warns(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        "antennadesk.application.pattern_audit.MAX_ENTRY_BYTES",
        1,
    )
    spec = _spec()
    result = _result(spec, pattern_indices=_snapshot_indices(spec))

    audit = audit_pattern_output(result)

    assert audit.entry_exceeded
    assert audit.exceeded
    assert audit.diagnostic is not None
    assert audit.diagnostic.code == PATTERN_BUDGET_EXCEEDED_CODE
    assert "entry limit" in audit.diagnostic.message


def test_run_simulation_appends_the_warning_without_changing_the_result() -> None:
    spec = _spec()
    result = _result(spec, pattern_indices=None)

    audited = RunSimulation(FixedResultSolver(result)).execute(
        RunSimulationCommand(model=_model(), spec=spec)
    )

    assert audited.frequencies == result.frequencies
    assert audited.raw_output == result.raw_output
    codes = {diagnostic.code for diagnostic in audited.diagnostics}
    assert PATTERN_BUDGET_EXCEEDED_CODE in codes


def test_run_simulation_leaves_a_planned_result_unchanged() -> None:
    spec = _spec()
    result = _result(spec, pattern_indices=_snapshot_indices(spec))

    audited = RunSimulation(FixedResultSolver(result)).execute(
        RunSimulationCommand(model=_model(), spec=spec)
    )

    assert audited is result


def _model() -> AntennaModel:
    return dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
    ).to_two_port_antenna()


class FixedResultSolver:
    """A solver double that returns one prepared result."""

    def __init__(self, result: SimulationResult) -> None:
        self.result = result

    def capabilities(self) -> SolverCapabilities:
        return SolverCapabilities(
            name="fake",
            supports_frequency_sweep=True,
            supports_currents=True,
            supports_far_field=True,
            supports_perfect_ground=True,
            supports_finite_ground=True,
            supports_extended_thin_wire_kernel=True,
        )

    def validate(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
    ) -> tuple[Diagnostic, ...]:
        del model, spec
        return ()

    def version(self) -> SolverMetadata:
        return SolverMetadata(name="fake", version="1.0")

    def run(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        *,
        progress_callback: object = None,
        cancel_token: object = None,
    ) -> SimulationResult:
        del model, spec, progress_callback, cancel_token
        return self.result
