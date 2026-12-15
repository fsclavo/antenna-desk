# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Real NEC-2 QA for the generic 2-4 band trapped vertical family."""

from __future__ import annotations

import math
from dataclasses import replace

import pytest

from antennadesk.application.simulation_specs import build_typed_family_simulation_spec
from antennadesk.domain.antennas.load import ParallelLoad
from antennadesk.domain.antennas.trapped_vertical import (
    TRAPPED_VERTICAL_RADIATOR_ID,
    TrappedVerticalParameters,
    TrappedVerticalPreset,
    trapped_vertical_parameters,
)
from antennadesk.domain.environment.ground import GroundModel
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationResult, SimulationStatus
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.simulation.nec2.solver import Nec2cSolver

pytestmark = [
    pytest.mark.solver,
    pytest.mark.science,
]

_AVERAGE_GROUND = GroundModel.finite(
    relative_permittivity=13.0,
    conductivity_s_per_m=0.005,
)
_PERFECT_GROUND = GroundModel.perfect()


def _run_single(
    solver: Nec2cSolver,
    parameters: TrappedVerticalParameters,
    frequency_hz: float,
    *,
    radiator_segments: int | None = None,
    include_conductor_losses: bool = False,
) -> SimulationResult:
    model = parameters.to_antenna()
    base = build_typed_family_simulation_spec(parameters)
    segmentation = base.segmentation
    if radiator_segments is not None and segmentation.wire_segments is not None:
        segmentation = SegmentationPolicy(
            min_segments_per_wire=1,
            wire_segments=tuple(
                (
                    wire_id,
                    radiator_segments if wire_id == TRAPPED_VERTICAL_RADIATOR_ID else count,
                )
                for wire_id, count in segmentation.wire_segments
            ),
        )
    spec = replace(
        base,
        frequency_plan=FrequencyPlan.single(frequency_hz),
        segmentation=segmentation,
        far_field=FarFieldRequest(enabled=False),
        include_conductor_losses=include_conductor_losses,
    )
    result = solver.run(model, spec)
    assert result.status is SimulationStatus.COMPLETED, result.diagnostics
    assert result.frequencies
    return result


def _run_sweep(
    solver: Nec2cSolver,
    parameters: TrappedVerticalParameters,
    start_hz: float,
    stop_hz: float,
    points: int,
) -> SimulationResult:
    model = parameters.to_antenna()
    base = build_typed_family_simulation_spec(parameters)
    spec = replace(
        base,
        frequency_plan=FrequencyPlan.sweep(start_hz, stop_hz, points),
        far_field=FarFieldRequest(enabled=False),
        include_conductor_losses=False,
    )
    result = solver.run(model, spec)
    assert result.status is SimulationStatus.COMPLETED, result.diagnostics
    assert len(result.frequencies) == points
    return result


def test_i3rke_two_band_reference_trend_and_lossless_traps(solver: Nec2cSolver) -> None:
    # Perfect ground and the documented 2.0 m elevated radial plane are the
    # canonical QA condition; the I3RKE page does not print ground constants
    # or an exact feed height beyond the >=2 m safety requirement.
    parameters = trapped_vertical_parameters(
        TrappedVerticalPreset.TWO_BAND_40_20,
        ground=_PERFECT_GROUND,
    )
    assert parameters.traps[0].resistance_ohm == 0.0
    assert parameters.traps[0].resonant_frequency_hz == pytest.approx(14_315_644.0, abs=2.0)
    assert parameters.traps[0].resonant_frequency_hz / 14_200_000.0 == pytest.approx(
        1.008, abs=0.006
    )
    # The ideal parallel LC trap is emitted as a zero-loss ParallelLoad and no
    # trap loss/Q resistor is added silently.
    model = parameters.to_antenna()
    assert len(model.loads) == 1
    assert isinstance(model.loads[0], ParallelLoad)
    assert model.loads[0].resistance_ohm == 0.0

    # 20 m: 5.1 m lower section, ideal trap near resonance. The reference
    # window is 14.24 MHz expected SWR ~1.3 and the 30-40 ohm trend; ground
    # and fixed radial lengths are documented approximations.
    sweep_20 = _run_sweep(solver, parameters, 13_500_000.0, 15_200_000.0, 69)
    assert all(frequency.impedance_ohm.real > 0.0 for frequency in sweep_20.frequencies)
    resonance_20 = min(
        sweep_20.frequencies,
        key=lambda item: abs(item.impedance_ohm.imag),
    )
    assert resonance_20.frequency_hz == pytest.approx(14_240_000.0, rel=0.05)
    assert 27.0 <= resonance_20.impedance_ohm.real <= 44.0

    # 40 m: the published 10.3 uH / 12 pF ideal trap and fixed 5.1 + 2.0 m
    # sections put the model's 1 mm-wire resonance above 7.1 MHz; this delta
    # is recorded in docs/spikes/trapped-vertical-geometry.md rather than
    # hidden. The expected impedance is a 30-40 ohm trend.
    sweep_40 = _run_sweep(solver, parameters, 6_500_000.0, 8_100_000.0, 65)
    assert all(frequency.impedance_ohm.real > 0.0 for frequency in sweep_40.frequencies)
    resonance_40 = min(
        sweep_40.frequencies,
        key=lambda item: abs(item.impedance_ohm.imag),
    )
    assert 7_100_000.0 <= resonance_40.frequency_hz <= 8_000_000.0
    assert resonance_40.impedance_ohm.real > 15.0
    assert math.isfinite(resonance_40.impedance_ohm.imag)

    # The published lower tube is much thicker (25-30 mm OD) than the generic
    # 1 mm default; increasing the uniform radius confirms the source trend
    # and moves the 40 m resonance toward 7.1 MHz without changing L/C.
    thick = replace(parameters, wire_radius_m=0.015)
    thick_sweep = _run_sweep(solver, thick, 6_500_000.0, 8_000_000.0, 61)
    thick_resonance = min(
        thick_sweep.frequencies,
        key=lambda item: abs(item.impedance_ohm.imag),
    )
    assert thick_resonance.frequency_hz == pytest.approx(7_100_000.0, rel=0.05)
    assert thick_resonance.impedance_ohm.real > 15.0
    assert thick_resonance.frequency_hz < resonance_40.frequency_hz


def test_k2gu_four_band_canonical_radial_screen_and_poor_15_10_warning(
    solver: Nec2cSolver,
) -> None:
    parameters = trapped_vertical_parameters(
        TrappedVerticalPreset.FOUR_BAND_40_20_15_10,
        ground=_PERFECT_GROUND,
    )
    assert parameters.radial_groups[0].length_m == pytest.approx(10.5)
    assert parameters.radial_groups[0].droop_deg == pytest.approx(45.0)
    assert parameters.base_height_m == pytest.approx(10.5 / math.sqrt(2.0))
    assert all(load.resistance_ohm == 0.0 for load in parameters.to_antenna().loads)

    # 40 m: the source SWR curve is about 1.65-2.0; the explicit radial screen
    # with the 14.10/14.20 MHz trap gives a comparable poor-but-usable match.
    result_40 = _run_single(solver, parameters, 7_050_000.0)
    z_40 = result_40.frequencies[0].impedance_ohm
    assert z_40.real > 0.0
    assert math.isfinite(z_40.imag)
    assert 1.2 <= result_40.frequencies[0].swr <= 3.0

    # 15 m and 10 m are explicit negative checks from the source: the
    # four-band one-trap vertical is poorly matched there and needs an ATU.
    for frequency_hz in (21_200_000.0, 28_500_000.0):
        result = _run_single(solver, parameters, frequency_hz)
        z = result.frequencies[0].impedance_ohm
        assert z.real > 0.0
        assert math.isfinite(z.imag)
        assert result.frequencies[0].swr > 2.0

    # The source conditions (base height, ground, radial elevation, conductor
    # radii) are unstated. With the explicit 4 x 10.5 m radials the 20 m
    # impedance is far from the MMANA table (the long radials are near a
    # half-wave on 20 m); this trend is recorded as a visible limitation, not
    # treated as a matched-condition pass.
    result_20 = _run_single(solver, parameters, 14_200_000.0)
    z_20 = result_20.frequencies[0].impedance_ohm
    assert z_20.real > 0.0
    assert math.isfinite(z_20.imag)
    assert result_20.frequencies[0].swr > 2.0


def test_k2gu_ideal_ground_reference_trend(solver: Nec2cSolver) -> None:
    # Ideal-ground reference condition: base at z=0 over perfect ground with
    # no explicit long radial wires. This is the documented comparison used
    # to check the MMANA R/X trend when the unprinted radial elevation/ground
    # details are idealized; it is not a universal accuracy claim.
    reference = trapped_vertical_parameters(
        TrappedVerticalPreset.FOUR_BAND_40_20_15_10,
        ground=_PERFECT_GROUND,
    )
    ideal = TrappedVerticalParameters(
        band_frequencies_hz=reference.band_frequencies_hz,
        radiator_height_m=reference.radiator_height_m,
        base_height_m=0.0,
        traps=reference.traps,
        radial_groups=(),
        wire_radius_m=reference.wire_radius_m,
        ground=_PERFECT_GROUND,
    )
    result_20 = _run_single(solver, ideal, 14_200_000.0)
    z_20 = result_20.frequencies[0].impedance_ohm
    assert 30.0 <= z_20.real <= 45.0
    assert abs(z_20.imag) < 20.0
    assert 1.2 <= result_20.frequencies[0].swr <= 1.8

    result_40 = _run_single(solver, ideal, 7_100_000.0)
    z_40 = result_40.frequencies[0].impedance_ohm
    assert 20.0 <= z_40.real <= 35.0
    assert z_40.imag < 0.0

    result_15 = _run_single(solver, ideal, 21_200_000.0)
    z_15 = result_15.frequencies[0].impedance_ohm
    assert z_15.real > 500.0
    assert result_15.frequencies[0].swr > 2.0

    result_10 = _run_single(solver, ideal, 28_500_000.0)
    z_10 = result_10.frequencies[0].impedance_ohm
    assert 70.0 <= z_10.real <= 120.0
    assert z_10.imag < 0.0
    assert result_10.frequencies[0].swr > 2.0


def test_trapped_vertical_ideal_traps_are_segmentation_stable(
    solver: Nec2cSolver,
) -> None:
    for preset, ground in (
        (TrappedVerticalPreset.TWO_BAND_40_20, _PERFECT_GROUND),
        (TrappedVerticalPreset.FOUR_BAND_40_20_15_10, _AVERAGE_GROUND),
    ):
        parameters = trapped_vertical_parameters(preset, ground=ground)
        for frequency_hz in parameters.band_frequencies_hz:
            values: list[complex] = []
            for segments in (20, 40, 80):
                result = _run_single(
                    solver,
                    parameters,
                    frequency_hz,
                    radiator_segments=segments,
                    include_conductor_losses=True,
                )
                impedance = result.frequencies[0].impedance_ohm
                assert impedance.real > 0.0, (preset, frequency_hz, segments, impedance)
                assert math.isfinite(impedance.real)
                assert math.isfinite(impedance.imag)
                values.append(impedance)
            # Coarse-to-fine relative resistance change stays bounded for the
            # ideal-lossless trap; no negative-resistance conditioning event.
            assert abs(values[2].real - values[1].real) / max(values[2].real, 1.0) <= 0.25

    # Finite user-supplied trap resistance is honored as a loss input; the
    # preset itself stays at the lossless ideal R=0.
    lossless = trapped_vertical_parameters(
        TrappedVerticalPreset.TWO_BAND_40_20,
        ground=_PERFECT_GROUND,
    )
    lossy = replace(
        lossless,
        traps=(replace(lossless.traps[0], resistance_ohm=1_000.0),),
    )
    lossless_result = _run_single(solver, lossless, 14_200_000.0)
    lossy_result = _run_single(solver, lossy, 14_200_000.0)
    assert lossless_result.frequencies[0].impedance_ohm != pytest.approx(
        lossy_result.frequencies[0].impedance_ohm
    )
