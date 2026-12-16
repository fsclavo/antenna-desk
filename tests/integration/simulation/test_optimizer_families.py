# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Family optimizer smoke tests against the real NEC-2 engine."""

from __future__ import annotations

import math
import os

import pytest

from antennadesk.application.use_cases.optimize_antenna import (
    OptimizeAntenna,
    OptimizeAntennaCommand,
)
from antennadesk.domain.antennas.beverage import beverage_parameters
from antennadesk.domain.antennas.biquad import BiquadKind, biquad_parameters
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.discone import discone_parameters
from antennadesk.domain.antennas.dual_polarization_yagi import (
    DualPolarizationMode,
    dual_polarization_yagi_parameters,
)
from antennadesk.domain.antennas.endfed import EndFedParameters
from antennadesk.domain.antennas.hexbeam import (
    HexbeamParameters,
    published_hexbeam_multiband_parameters,
    published_hexbeam_parameters,
)
from antennadesk.domain.antennas.inverted_v import InvertedVParameters
from antennadesk.domain.antennas.loaded_dipole import loaded_dipole_parameters
from antennadesk.domain.antennas.loop import LoopParameters
from antennadesk.domain.antennas.moxon import MoxonParameters
from antennadesk.domain.antennas.phased_beam import phased_beam_parameters
from antennadesk.domain.antennas.phased_vertical import phased_vertical_parameters
from antennadesk.domain.antennas.quad_beam import quad_beam_parameters
from antennadesk.domain.antennas.quagi import quagi_parameters
from antennadesk.domain.antennas.scv import ScvKind, scv_parameters
from antennadesk.domain.antennas.stacked_yagi import (
    StackedYagiFeed,
    StackedYagiFeedMode,
    StackedYagiParameters,
)
from antennadesk.domain.antennas.terminated_loop import terminated_loop_parameters
from antennadesk.domain.antennas.transmission_line_doublet import (
    DoubletPreset,
    doublet_starting_parameters,
)
from antennadesk.domain.antennas.trap_yagi import trap_yagi_parameters
from antennadesk.domain.antennas.vertical import VerticalParameters
from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters
from antennadesk.domain.antennas.zepp import zepp_starting_parameters
from antennadesk.domain.common.units import wavelength_m
from antennadesk.domain.design.yagi_reference import dl6wu_elements
from antennadesk.domain.environment.ground import GroundModel
from antennadesk.domain.optimization.descriptor import FamilyOptimizationObjective
from antennadesk.domain.optimization.engine import OptimizationBudget, OptimizationStatus
from antennadesk.domain.optimization.registry import optimizer_availability
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.nec2.solver import Nec2cSolver

NEC2C = os.environ.get("NEC2C")
pytestmark = [
    pytest.mark.solver,
    pytest.mark.science,
]


def _dl6wu_yagi(frequency_hz: float, element_count: int) -> YagiParameters:
    wavelength = wavelength_m(frequency_hz)
    radius_m = max(0.0002, 0.002 * 432_000_000.0 / frequency_hz)
    return YagiParameters(
        frequency_hz=frequency_hz,
        elements=tuple(
            YagiElement(
                position_m=spacing * wavelength,
                length_m=length * wavelength,
                radius_m=radius_m,
            )
            for length, spacing in dl6wu_elements(element_count)
        ),
        height_m=1.0,
        driven_index=1,
    )


def _samples() -> list[object]:
    return [
        DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0),
        VerticalParameters(
            frequency_hz=7_100_000.0,
            height_m=5.0,
            base_height_m=0.25,
            radial_count=4,
            radial_length_m=2.5,
            top_hat_enabled=True,
            top_hat_radius_m=0.75,
            top_hat_wire_count=4,
        ),
        InvertedVParameters(
            frequency_hz=7_100_000.0,
            leg_length_m=10.0,
            apex_height_m=12.0,
        ),
        LoopParameters(
            frequency_hz=7_100_000.0,
            circumference_m=40.0,
            height_m=8.0,
            sides=4,
        ),
        EndFedParameters(frequency_hz=7_100_000.0, length_m=20.0),
        scv_parameters(ScvKind.BOBTAIL_CURTAIN, 7_150_000.0),
        biquad_parameters(BiquadKind.SINGLE),
        beverage_parameters(
            frequency_hz=7_100_000.0,
            length_m=42.0,
            ground=GroundModel.finite(
                relative_permittivity=13.0,
                conductivity_s_per_m=0.005,
            ),
        ),
        loaded_dipole_parameters(
            frequency_hz=7_100_000.0,
            total_length_m=18.0,
            link_offset_m=2.5,
        ),
        discone_parameters(
            frequency_hz=145_000_000.0,
            cone_height_m=0.5,
            cone_radius_m=0.3,
            disc_radius_m=0.5,
            wire_count=8,
        ),
        trap_yagi_parameters(
            frequency_hz=7_100_000.0,
            high_band_frequency_hz=14_100_000.0,
            element_count=3,
            driven_length_m=20.0,
            reflector_spacing_m=4.0,
            director_spacing_m=3.0,
            trap_inset_m=3.0,
        ),
        published_hexbeam_parameters(),
        phased_vertical_parameters(
            frequency_hz=14_100_000.0,
            element_count=2,
            height_m=5.0,
            spacing_m=5.0,
            phase_step_deg=90.0,
            radial_count=4,
            radial_length_m=5.0,
        ),
        quad_beam_parameters(
            frequency_hz=14_100_000.0,
            element_count=3,
            loop_side_m=5.0,
            reflector_spacing_m=4.0,
            director_spacing_m=3.0,
        ),
        quagi_parameters(frequency_hz=146_000_000.0, height_m=4.0),
        phased_beam_parameters(frequency_hz=28_500_000.0, height_m=10.0),
        terminated_loop_parameters(),
        YagiParameters(
            frequency_hz=14_100_000.0,
            elements=(
                YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
                YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
            ),
            height_m=10.0,
        ),
        StackedYagiParameters(
            yagi=YagiParameters(
                frequency_hz=14_100_000.0,
                elements=(
                    YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
                    YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
                ),
                height_m=10.0,
            ),
            count=2,
            spacing_m=10.6,
            max_top_height_m=25.0,
        ),
        MoxonParameters(
            frequency_hz=14_100_000.0,
            width_m=10.0,
            depth_m=3.0,
            reflector_tip_m=1.0,
            driven_tip_m=1.0,
            height_m=10.0,
        ),
        doublet_starting_parameters(DoubletPreset.G5RV),
        zepp_starting_parameters(),
    ]


@pytest.mark.parametrize("parameters", _samples(), ids=lambda item: type(item).__name__)
def test_family_optimizer_runs_against_nec2c(
    solver: Nec2cSolver,
    parameters: object,
) -> None:
    availability = optimizer_availability(parameters)  # type: ignore[arg-type]
    assert availability.descriptor is not None
    descriptor = availability.descriptor
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(parameters.frequency_hz),  # type: ignore[attr-defined]
        segmentation=SegmentationPolicy(min_segments_per_wire=3),
        include_conductor_losses=False,
        far_field=FarFieldRequest(enabled=False),
    )

    result = OptimizeAntenna(solver).execute(
        OptimizeAntennaCommand(
            descriptor=descriptor,
            base_spec=spec,
            objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
            budget=OptimizationBudget(4, 4, 2),
            seed=9,
        )
    )

    assert result.best_parameters is not None
    assert result.best_score is not None
    assert math.isfinite(result.best_score)
    assert result.evaluations


def test_beverage_optimizer_reaches_a_transformed_match(
    solver: Nec2cSolver,
) -> None:
    frequency_hz = 7_100_000.0
    parameters = beverage_parameters(
        frequency_hz=frequency_hz,
        ground=GroundModel.finite(
            relative_permittivity=13.0,
            conductivity_s_per_m=0.005,
        ),
    )
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(frequency_hz),
        segmentation=SegmentationPolicy(min_segments_per_wire=3),
        include_conductor_losses=False,
        far_field=FarFieldRequest(enabled=False),
    )

    result = OptimizeAntenna(solver).execute(
        OptimizeAntennaCommand(
            descriptor=availability.descriptor,
            base_spec=spec,
            objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
            budget=OptimizationBudget(60, 40, 8),
            seed=9,
        )
    )

    assert result.status is not OptimizationStatus.ERROR
    assert result.best_parameters is not None
    assert result.best_values is not None
    assert result.best_values["transformer_ratio"] in {1.0, 4.0, 9.0, 16.0}
    assert result.best_metrics["swr"] < 2.5


@pytest.mark.parametrize(
    ("frequency_hz", "element_count"),
    [
        (2_400_000_000.0, 15),
        (2_400_000_000.0, 32),
        (5_800_000_000.0, 5),
        (5_800_000_000.0, 15),
    ],
    ids=["2.4GHz-15el", "2.4GHz-32el", "5.8GHz-5el", "5.8GHz-15el"],
)
def test_high_frequency_yagi_optimizer_runs_against_nec2c(
    solver: Nec2cSolver,
    frequency_hz: float,
    element_count: int,
) -> None:
    parameters = _dl6wu_yagi(frequency_hz, element_count)
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(frequency_hz),
        segmentation=SegmentationPolicy(min_segments_per_wire=3),
        include_conductor_losses=False,
        far_field=FarFieldRequest(enabled=False),
    )

    result = OptimizeAntenna(solver).execute(
        OptimizeAntennaCommand(
            descriptor=availability.descriptor,
            base_spec=spec,
            objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
            budget=OptimizationBudget(4, 4, 2),
            seed=9,
        )
    )

    assert result.status is not OptimizationStatus.ERROR
    assert result.best_parameters is not None
    assert isinstance(result.best_parameters, YagiParameters)
    assert len(result.best_parameters.elements) == element_count
    assert result.best_score is not None
    assert math.isfinite(result.best_score)
    assert math.isfinite(result.best_metrics["resistance_ohm"])
    assert math.isfinite(result.best_metrics["reactance_ohm"])
    assert result.evaluations


def test_multiband_hexbeam_selected_band_optimizer_runs_against_nec2c(
    solver: Nec2cSolver,
) -> None:
    parameters = published_hexbeam_multiband_parameters(labels=("20m", "15m", "10m"))
    target = parameters.bands[1]
    availability = optimizer_availability(parameters, hexbeam_band="15m")
    assert availability.descriptor is not None
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(target.frequency_hz),
        segmentation=SegmentationPolicy(min_segments_per_wire=3),
        include_conductor_losses=False,
        far_field=FarFieldRequest(enabled=False),
    )

    result = OptimizeAntenna(solver).execute(
        OptimizeAntennaCommand(
            descriptor=availability.descriptor,
            base_spec=spec,
            objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
            budget=OptimizationBudget(4, 4, 2),
            seed=9,
        )
    )

    assert result.best_parameters is not None
    assert result.best_score is not None
    assert math.isfinite(result.best_score)
    best = result.best_parameters
    assert isinstance(best, HexbeamParameters)
    assert len(best.bands) == 3
    assert best.bands[0] == parameters.bands[0]
    assert best.bands[2] == parameters.bands[2]
    assert best.bands[1].frequency_hz == pytest.approx(target.frequency_hz)
    assert best.turning_radius_m == pytest.approx(parameters.turning_radius_m)
    model = best.to_antenna(active_band="15m")
    assert model.feed.wire_id == "hexbeam-band2-feed"


def test_stacked_yagi_phase_line_optimizer_runs_against_nec2c(
    solver: Nec2cSolver,
) -> None:
    parameters = StackedYagiParameters(
        yagi=YagiParameters(
            frequency_hz=14_100_000.0,
            elements=(
                YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
                YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
            ),
            height_m=10.0,
        ),
        count=2,
        spacing_m=10.6,
        max_top_height_m=25.0,
        feed=StackedYagiFeed(
            mode=StackedYagiFeedMode.PHASE_LINES,
            reference_length_m=2.0,
            line_increment_m=2.5,
            velocity_factor=0.8,
            characteristic_impedance_ohm=75.0,
            splitter_loss_db=0.4,
        ),
    )
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(parameters.frequency_hz),
        segmentation=SegmentationPolicy(min_segments_per_wire=3),
        include_conductor_losses=False,
        far_field=FarFieldRequest(enabled=False),
        feed_network_loss_db=parameters.feed.splitter_loss_db,
        co_simulate_feed_network=True,
    )

    result = OptimizeAntenna(solver).execute(
        OptimizeAntennaCommand(
            descriptor=availability.descriptor,
            base_spec=spec,
            objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
            budget=OptimizationBudget(4, 4, 2),
            seed=9,
        )
    )

    assert result.best_parameters is not None
    assert result.best_score is not None
    assert math.isfinite(result.best_score)
    assert result.evaluations


def test_stacked_yagi_network_optimizer_co_simulates_each_candidate(
    solver: Nec2cSolver,
) -> None:
    parameters = StackedYagiParameters(
        yagi=YagiParameters(
            frequency_hz=14_100_000.0,
            elements=(
                YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
                YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
            ),
            height_m=10.0,
        ),
        count=2,
        spacing_m=10.6,
        max_top_height_m=25.0,
        feed=StackedYagiFeed(
            mode=StackedYagiFeedMode.NETWORK,
            reference_length_m=2.0,
            line_increment_m=2.5,
            velocity_factor=0.8,
            characteristic_impedance_ohm=75.0,
            splitter_loss_db=0.4,
        ),
    )
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(parameters.frequency_hz),
        segmentation=SegmentationPolicy(min_segments_per_wire=3),
        include_conductor_losses=False,
        far_field=FarFieldRequest(enabled=False),
        feed_network_loss_db=parameters.feed.splitter_loss_db,
        co_simulate_feed_network=True,
    )

    result = OptimizeAntenna(solver).execute(
        OptimizeAntennaCommand(
            descriptor=availability.descriptor,
            base_spec=spec,
            objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
            budget=OptimizationBudget(4, 4, 2),
            seed=9,
        )
    )

    assert result.best_parameters is not None
    assert result.best_score is not None
    assert math.isfinite(result.best_score)
    assert result.evaluations


def test_dual_polarization_cp_optimizer_runs_against_nec2c(
    solver: Nec2cSolver,
) -> None:
    frequency_hz = 145_000_000.0
    parameters = dual_polarization_yagi_parameters(
        frequency_hz=frequency_hz,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
    )
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    descriptor = availability.descriptor
    locked = frozenset(
        variable.name for variable in descriptor.variables if variable.name != "spacing_m"
    )
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(frequency_hz),
        segmentation=SegmentationPolicy(min_segments_per_wire=3),
        far_field=FarFieldRequest(enabled=True, theta_count=19, phi_count=37),
    )

    result = OptimizeAntenna(solver).execute(
        OptimizeAntennaCommand(
            descriptor=descriptor,
            base_spec=spec,
            objective=FamilyOptimizationObjective.MIN_AXIAL_RATIO,
            budget=OptimizationBudget(12, 8, 4),
            locked_variables=locked,
            seed=9,
        )
    )

    assert result.status is not OptimizationStatus.ERROR
    assert result.best_values is not None
    assert "spacing_m" in result.best_values
    assert result.best_metrics["axial_ratio_db"] >= 0.0
    assert math.isfinite(result.best_metrics["cp_gain_db"])


def test_eggbeater_optimizer_smoke_with_nec2c(solver: Nec2cSolver) -> None:
    from antennadesk.application.simulation_specs import build_typed_family_simulation_spec
    from antennadesk.domain.antennas.eggbeater import (
        EggbeaterPreset,
        eggbeater_parameters,
    )

    parameters = eggbeater_parameters(
        EggbeaterPreset.EGGBEATER_70CM_M2,
        ground=GroundModel.free_space(),
    )
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    descriptor = availability.descriptor
    spec = build_typed_family_simulation_spec(parameters)
    result = OptimizeAntenna(solver).execute(
        OptimizeAntennaCommand(
            descriptor=descriptor,
            base_spec=spec,
            objective=FamilyOptimizationObjective.MAX_CP_GAIN,
            budget=OptimizationBudget(4, 4, 2),
            seed=4,
        )
    )

    assert result.best_parameters is not None
    assert result.best_score is not None
    assert math.isfinite(result.best_score)
    assert result.evaluations
    assert math.isfinite(result.best_metrics["cp_gain_db"])


def test_trapped_vertical_optimizer_smoke_with_nec2c(solver: Nec2cSolver) -> None:
    from antennadesk.application.simulation_specs import build_typed_family_simulation_spec
    from antennadesk.domain.antennas.trapped_vertical import (
        TrappedVerticalPreset,
        trapped_vertical_parameters,
    )

    parameters = trapped_vertical_parameters(
        TrappedVerticalPreset.TWO_BAND_40_20,
        ground=GroundModel.perfect(),
    )
    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None
    descriptor = availability.descriptor
    spec = build_typed_family_simulation_spec(parameters)
    result = OptimizeAntenna(solver).execute(
        OptimizeAntennaCommand(
            descriptor=descriptor,
            base_spec=spec,
            objective=FamilyOptimizationObjective.MIN_SWR,
            budget=OptimizationBudget(6, 4, 2),
            seed=4,
        )
    )

    assert result.best_parameters is not None
    assert result.best_score is not None
    assert math.isfinite(result.best_score)
    assert result.evaluations
    assert result.best_metrics["swr"] >= 1.0
