# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Real NEC2C branch-line hybrid feed integration."""

from __future__ import annotations

import math
import os
from dataclasses import replace
from pathlib import Path

import pytest

from antennadesk.application.feed_network_y import extract_antenna_y_matrix
from antennadesk.application.hybrid_feed import HybridFeedConfig, HybridFeedSolver
from antennadesk.application.simulation_specs import build_typed_family_simulation_spec
from antennadesk.domain.antennas.dual_polarization_yagi import (
    DualPolarizationFeed,
    DualPolarizationFeedMode,
    DualPolarizationMode,
    dual_polarization_yagi_parameters,
)
from antennadesk.domain.antennas.feed import FeedPoint, Source
from antennadesk.domain.antennas.feed_network import branch_line_hybrid, solve_feed_network
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.metrics import circular_metrics
from antennadesk.domain.simulation.result import SimulationStatus
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.nec2.solver import Nec2cSolver

NEC2C = os.environ.get("NEC2C")
pytestmark = [
    pytest.mark.solver,
    pytest.mark.science,
    pytest.mark.skipif(
        not NEC2C or not Path(NEC2C).is_file(),
        reason="NEC2C must point to a nec2c executable",
    ),
]

FREQUENCY_HZ = 145_000_000.0


def _parameters():
    return dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
    )


def _spec() -> SimulationSpec:
    return SimulationSpec(
        frequency_plan=FrequencyPlan.single(FREQUENCY_HZ),
        segmentation=SegmentationPolicy(min_segments_per_wire=3),
        far_field=FarFieldRequest(
            enabled=True,
            theta_count=19,
            phi_count=37,
            phi_stop_deg=360.0,
        ),
    )


def _reconstruction_spec(spec: SimulationSpec) -> SimulationSpec:
    return replace(
        spec,
        frequency_plan=FrequencyPlan.single(FREQUENCY_HZ),
        feed_network=None,
        co_simulate_feed_network=False,
        feed_network_loss_db=0.0,
        feed_network_line_loss_db_per_100m=0.0,
        feed_line=None,
        matching_network=None,
    )


def _phase_lead_deg(leading: float, trailing: float) -> float:
    return (leading - trailing + 180.0) % 360.0 - 180.0


def test_hybrid_wrapper_reconstructs_the_cp_pattern() -> None:
    model = _parameters().to_two_port_antenna()
    base = Nec2cSolver(Path(os.environ["NEC2C"]))

    result = HybridFeedSolver(base).run(
        model,
        _spec(),
        HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
    )

    assert result.status is SimulationStatus.COMPLETED
    assert len(result.frequencies) == 1
    point = result.frequencies[0]
    assert math.isfinite(point.impedance_ohm.real)
    assert math.isfinite(point.impedance_ohm.imag)
    assert point.swr < 1.5
    assert point.power_budget is None
    assert point.far_field
    assert point.realized_gain_db is not None
    assert point.directivity_db is not None
    assert math.isfinite(point.realized_gain_db)
    assert point.mismatch_loss_db is not None
    assert point.network_loss_db is not None
    assert 0.0 < point.network_loss_db < 10.0
    assert len(point.source_results) == 2
    horizontal, vertical = point.source_results
    assert horizontal.wire_id == "H-element-2"
    assert vertical.wire_id == "V-element-2"
    assert horizontal.power_w > 0.0
    assert vertical.power_w > 0.0
    assert sum(source.power_w for source in point.source_results) <= point.input_power_w + 1e-9
    assert _phase_lead_deg(vertical.phase_deg, horizontal.phase_deg) == pytest.approx(
        90.0,
        abs=5.0,
    )

    circular = circular_metrics(point)
    assert circular.axial_ratio_db is not None
    assert circular.axial_ratio_db < 3.0
    assert circular.sense == "LHCP"

    diagnostics = {diagnostic.code for diagnostic in result.diagnostics}
    assert {
        "hybrid.pattern_reconstruction",
        "hybrid.ideal_branch_line",
        "hybrid.isolation_semantics",
    } <= diagnostics
    assert result.raw_input.count("EX 0 ") == 2


def test_hybrid_feed_spec_dispatches_through_the_wrapper() -> None:
    parameters = dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
        feed=DualPolarizationFeed(
            mode=DualPolarizationFeedMode.BRANCH_LINE_HYBRID,
            feed_line_lengths_m=(0.2, 0.2),
            feed_line_loss_db_per_100m=100.0,
            branch_loss_db_per_100m=0.2,
        ),
    )
    spec = replace(
        build_typed_family_simulation_spec(parameters),
        frequency_plan=FrequencyPlan.single(FREQUENCY_HZ),
    )
    assert spec.feed_network is not None

    result = HybridFeedSolver(Nec2cSolver(Path(os.environ["NEC2C"]))).run(
        parameters.to_antenna(),
        spec,
    )

    assert result.status is SimulationStatus.COMPLETED
    point = result.frequencies[0]
    assert point.feed_line_loss_db is not None
    assert point.feed_line_loss_db > 0.0
    assert point.network_loss_db is not None
    assert point.network_loss_db > 0.0
    assert point.isolation_db is not None
    assert math.isfinite(point.isolation_db)
    assert math.isfinite(point.swr)
    assert len(point.source_results) == 2


def test_hybrid_solution_matches_the_extracted_y_matrix_and_a_direct_nec_run() -> None:
    model = _parameters().to_two_port_antenna()
    spec = _spec()
    base = Nec2cSolver(Path(os.environ["NEC2C"]))
    result = HybridFeedSolver(base).run(
        model,
        spec,
        HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
    )
    assert result.status is SimulationStatus.COMPLETED
    point = result.frequencies[0]

    y_matrix = extract_antenna_y_matrix(base, model, spec)
    assert y_matrix.matrix[0][1] == pytest.approx(y_matrix.matrix[1][0], rel=1e-9, abs=1e-12)
    assert y_matrix.matrix[0][0] == pytest.approx(y_matrix.matrix[1][1], rel=1e-9, abs=1e-12)

    network = branch_line_hybrid(frequency_hz=FREQUENCY_HZ)
    solution = solve_feed_network(
        network,
        y_matrix.matrix,
        frequency_hz=FREQUENCY_HZ,
    )
    assert point.impedance_ohm == pytest.approx(solution.input_impedance_ohm, rel=1e-12)
    assert solution.network_loss_w > 0.0

    scale = point.input_power_w / solution.input_power_w
    voltage_scale = math.sqrt(scale)
    assert len(point.source_results) == len(y_matrix.ports)
    for source, voltage, current, impedance, power in zip(
        point.source_results,
        solution.antenna_port_voltages_v,
        solution.antenna_port_currents_a,
        solution.antenna_port_impedances_ohm,
        solution.antenna_port_powers_w,
        strict=True,
    ):
        assert source.voltage_v == pytest.approx(voltage * voltage_scale, rel=1e-9, abs=1e-12)
        assert source.current_a == pytest.approx(current * voltage_scale, rel=1e-9, abs=1e-12)
        assert source.impedance_ohm == pytest.approx(impedance, rel=1e-9, abs=1e-12)
        assert source.power_w == pytest.approx(power * scale, rel=1e-9, abs=1e-15)

    reference_index = max(
        range(len(solution.antenna_port_voltages_v)),
        key=lambda index: abs(solution.antenna_port_voltages_v[index]),
    )
    reference_voltage = solution.antenna_port_voltages_v[reference_index]
    sources = tuple(
        Source(
            wire_id=wire_id,
            offset_m=offset_m,
            amplitude=abs(solution.antenna_port_voltages_v[index] / reference_voltage),
            phase_deg=math.degrees(
                math.atan2(
                    (solution.antenna_port_voltages_v[index] / reference_voltage).imag,
                    (solution.antenna_port_voltages_v[index] / reference_voltage).real,
                )
            ),
        )
        for index, (wire_id, offset_m) in enumerate(y_matrix.ports)
        if index != reference_index
        and abs(solution.antenna_port_voltages_v[index] / reference_voltage) > 1e-12
    )
    direct_model = replace(
        model,
        feed=FeedPoint(
            wire_id=y_matrix.ports[reference_index][0],
            offset_m=y_matrix.ports[reference_index][1],
        ),
        sources=sources,
        transmission_lines=(),
    )
    direct = base.run(direct_model, _reconstruction_spec(spec))

    assert direct.status is SimulationStatus.COMPLETED
    direct_point = direct.frequencies[0]
    assert direct_point.directivity_db == pytest.approx(point.directivity_db, abs=1e-9)
    assert len(direct_point.far_field) == len(point.far_field)
    for wrapped, rebuilt in zip(point.far_field, direct_point.far_field, strict=True):
        assert wrapped.theta_deg == rebuilt.theta_deg
        assert wrapped.phi_deg == rebuilt.phi_deg
        assert wrapped.gain_total_db == pytest.approx(rebuilt.gain_total_db, abs=1e-9)


def test_hybrid_wrapper_reconstructs_patterns_only_at_planned_snapshots() -> None:
    model = _parameters().to_two_port_antenna()
    plan = FrequencyPlan.sweep(FREQUENCY_HZ * 0.99, FREQUENCY_HZ * 1.01, 21)
    snapshots = plan.snapshot_frequencies(5, preferred_frequency_hz=FREQUENCY_HZ)
    spec = replace(_spec(), frequency_plan=plan, pattern_frequencies_hz=snapshots)

    result = HybridFeedSolver(Nec2cSolver(Path(os.environ["NEC2C"]))).run(
        model,
        spec,
        HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
    )

    assert result.status is SimulationStatus.COMPLETED
    assert len(result.frequencies) == 21
    pattern_frequencies = tuple(
        point.frequency_hz for point in result.frequencies if point.far_field
    )
    assert len(pattern_frequencies) == 5
    # nec2c reports five significant digits, so compare on the plan grid.
    assert pattern_frequencies == pytest.approx(snapshots, abs=10_000.0)
    for point in result.frequencies:
        assert math.isfinite(point.impedance_ohm.real)
        assert math.isfinite(point.impedance_ohm.imag)
    for index, point in enumerate(result.frequencies):
        if index in {0, 5, 10, 15, 20}:
            continue
        assert point.far_field == ()
        assert point.realized_gain_db is None


def test_hybrid_circuit_only_frequencies_match_a_direct_reconstruction() -> None:
    model = _parameters().to_two_port_antenna()
    plan = FrequencyPlan.sweep(143_550_000.0, 146_450_000.0, 3)
    spec = replace(
        _spec(),
        frequency_plan=plan,
        pattern_frequencies_hz=(FREQUENCY_HZ,),
    )

    result = HybridFeedSolver(Nec2cSolver(Path(os.environ["NEC2C"]))).run(
        model,
        spec,
        HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
    )

    assert result.status is SimulationStatus.COMPLETED
    assert len(result.frequencies) == 3
    pattern_point = result.frequencies[1]
    assert pattern_point.far_field
    assert pattern_point.currents
    assert pattern_point.realized_gain_db is not None
    for point in (result.frequencies[0], result.frequencies[2]):
        assert point.far_field == ()
        assert point.currents == ()
        assert point.realized_gain_db is None

    # The legacy empty snapshot list reconstructs every frequency, so it gives
    # the reference result on exactly the same mesh and frequency plan.
    reference_spec = replace(
        _spec(),
        frequency_plan=plan,
        pattern_frequencies_hz=(),
    )
    reference = HybridFeedSolver(Nec2cSolver(Path(os.environ["NEC2C"]))).run(
        model,
        reference_spec,
        HybridFeedConfig(design_frequency_hz=FREQUENCY_HZ),
    )
    assert len(reference.frequencies) == 3
    for index in (0, 2):
        point = result.frequencies[index]
        expected = reference.frequencies[index]
        assert point.impedance_ohm == pytest.approx(expected.impedance_ohm, rel=1e-6)
        assert point.swr == pytest.approx(expected.swr, rel=1e-6)
        assert point.input_power_w == pytest.approx(expected.input_power_w, rel=0.01)
        assert point.network_loss_db == pytest.approx(expected.network_loss_db, rel=1e-3)
        assert point.feed_line_loss_db == pytest.approx(expected.feed_line_loss_db, rel=1e-3)
        by_wire = {source.wire_id: source for source in point.source_results}
        reference_by_wire = {source.wire_id: source for source in expected.source_results}
        assert set(by_wire) == set(reference_by_wire)
        for wire_id, source in by_wire.items():
            reference_source = reference_by_wire[wire_id]
            assert source.power_w == pytest.approx(reference_source.power_w, rel=0.01)
            assert source.current_a == pytest.approx(reference_source.current_a, rel=0.01)
