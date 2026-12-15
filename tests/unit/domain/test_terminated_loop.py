# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""K9AY, Flag, and Pennant domain geometry, presets, loads, and validation."""

from __future__ import annotations

import math

import pytest

from antennadesk.domain.antennas.design import (
    antenna_type_for,
    primary_dimension_m,
    template_load_ids,
)
from antennadesk.domain.antennas.family import (
    AntennaFamily,
    antenna_family,
    antenna_template_id,
)
from antennadesk.domain.antennas.feed_connection import (
    FeedBalance,
    FeedInterface,
    FeedTopology,
)
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.terminated_loop import (
    ANTENNA_TYPE_TERMINATED_LOOP,
    FLAG_BOTTOM_WIRE_ID,
    FLAG_FEED_WIRE_ID,
    FLAG_TERMINATION_WIRE_ID,
    FLAG_TOP_WIRE_ID,
    K9AY_FEED_LOWER_WIRE_ID,
    K9AY_FEED_UPPER_WIRE_ID,
    K9AY_GROUND_WIRE_ID,
    K9AY_TERMINATION_LOWER_WIRE_ID,
    K9AY_TERMINATION_UPPER_WIRE_ID,
    PENNANT_FEED_WIRE_ID,
    PENNANT_LOWER_WIRE_ID,
    PENNANT_UPPER_WIRE_ID,
    TERMINATED_LOOP_MAX_WIRE_LENGTH_LAMBDA,
    TERMINATED_LOOP_TERMINATION_LOAD_ID,
    TerminatedLoopParameters,
    TerminatedLoopPreset,
    TerminatedLoopVariant,
    terminated_loop_parameters,
)
from antennadesk.domain.common import units
from antennadesk.domain.design.band_plan import default_band_plan
from antennadesk.domain.design.feed_balance import feed_balance, requires_current_balun
from antennadesk.domain.design.feed_connection import feed_connection_detail
from antennadesk.domain.environment.ground import (
    GroundKind,
    GroundModel,
)


def _finite_ground() -> GroundModel:
    return GroundModel.finite(relative_permittivity=13.0, conductivity_s_per_m=0.005)


def test_terminated_loop_presets_match_the_dossier() -> None:
    k9ay = terminated_loop_parameters(TerminatedLoopPreset.K9AY_160M)

    assert k9ay.variant is TerminatedLoopVariant.K9AY
    assert k9ay.frequency_hz == pytest.approx(1_825_000.0)
    assert k9ay.width_m == pytest.approx(30.0 * 0.3048)
    assert k9ay.height_m == pytest.approx(25.0 * 0.3048)
    assert k9ay.bottom_height_m == pytest.approx(1.0 * 0.3048)
    assert k9ay.side_corner_height_m == pytest.approx(5.0 * 0.3048)
    assert k9ay.wire_radius_m == pytest.approx(1.628e-3 / 2.0)
    assert k9ay.termination_resistance_ohm == pytest.approx(390.0)
    assert k9ay.termination_reactance_ohm == pytest.approx(0.0)
    assert k9ay.transformer_ratio == pytest.approx(9.0)
    assert k9ay.template_name == "K9AY"
    assert k9ay.is_k9ay is True
    assert k9ay.is_flag is False
    assert k9ay.is_pennant is False
    # Four-segment corner path with the published 5 ft side supports and
    # 25 ft apex; the model raises the base node to the ~1 ft ground-rod
    # attachment height (QST construction text), giving 81.048 ft instead of
    # the ground-level 81.6228 ft Figure 2 corner path.
    assert k9ay.loop_wire_length_m == pytest.approx(
        2.0 * (math.hypot(15.0 * 0.3048, 4.0 * 0.3048) + math.hypot(15.0 * 0.3048, 20.0 * 0.3048))
    )
    assert k9ay.loop_wire_length_m / 0.3048 == pytest.approx(81.0483, abs=0.01)
    ground_level_path_ft = 2.0 * (math.hypot(15.0, 5.0) + math.hypot(15.0, 20.0))
    assert ground_level_path_ft == pytest.approx(81.6228, abs=0.001)
    assert k9ay.ground_lead_length_m == pytest.approx(0.3048)
    # The published 85 ft printed wire is 0.3029 lambda at 3.505 MHz.
    k9ay80 = terminated_loop_parameters(TerminatedLoopPreset.K9AY_80M)
    assert k9ay80.frequency_hz == pytest.approx(3_505_000.0)
    assert k9ay80.termination_resistance_ohm == pytest.approx(560.0)
    assert k9ay80.width_m == pytest.approx(k9ay.width_m)
    assert k9ay80.height_m == pytest.approx(k9ay.height_m)
    assert (85.0 * 0.3048) / units.wavelength_m(3_505_000.0) == pytest.approx(
        0.3029,
        abs=0.0002,
    )
    assert k9ay80.loop_wire_length_m / units.wavelength_m(3_505_000.0) <= (
        TERMINATED_LOOP_MAX_WIRE_LENGTH_LAMBDA
    )

    flag = terminated_loop_parameters(TerminatedLoopPreset.FLAG_160M)
    assert flag.variant is TerminatedLoopVariant.FLAG
    assert flag.frequency_hz == pytest.approx(1_825_000.0)
    assert flag.width_m == pytest.approx(29.0 * 0.3048)
    assert flag.vertical_height_m == pytest.approx(14.0 * 0.3048)
    assert flag.bottom_height_m == pytest.approx(2.0)
    assert flag.height_m == pytest.approx(2.0 + 14.0 * 0.3048)
    assert flag.side_corner_height_m is None
    assert flag.termination_resistance_ohm == pytest.approx(900.0)
    assert flag.transformer_ratio == pytest.approx(16.0)
    assert flag.loop_wire_length_m == pytest.approx(86.0 * 0.3048)
    assert flag.ground_lead_length_m == pytest.approx(0.0)
    assert flag.template_name == "Flag"

    pennant = terminated_loop_parameters(TerminatedLoopPreset.PENNANT_160M)
    assert pennant.variant is TerminatedLoopVariant.PENNANT
    assert pennant.width_m == pytest.approx(29.0 * 0.3048)
    assert pennant.vertical_height_m == pytest.approx(14.0 * 0.3048)
    assert pennant.bottom_height_m == pytest.approx(2.0)
    sloping = math.hypot(
        pennant.width_m,
        pennant.vertical_height_m / 2.0,
    )
    assert sloping == pytest.approx((29.0 + 10.0 / 12.0) * 0.3048, abs=0.002)
    assert pennant.loop_wire_length_m == pytest.approx(
        (14.0 + 2.0 * (29.0 + 10.0 / 12.0)) * 0.3048,
        abs=0.01,
    )
    assert pennant.termination_resistance_ohm == pytest.approx(900.0)
    assert pennant.transformer_ratio == pytest.approx(16.0)
    assert pennant.template_name == "Pennant"
    assert bool(pennant.is_pennant) is True


def test_terminated_loop_estimator_scaling_and_reference_band() -> None:
    reference = terminated_loop_parameters(TerminatedLoopPreset.K9AY_160M)
    same_band = terminated_loop_parameters(
        TerminatedLoopPreset.K9AY_160M,
        frequency_hz=2_100_000.0,
    )
    assert same_band.width_m == pytest.approx(reference.width_m)
    assert same_band.height_m == pytest.approx(reference.height_m)
    assert same_band.termination_resistance_ohm == pytest.approx(390.0)

    scaled = terminated_loop_parameters(
        TerminatedLoopPreset.K9AY_160M,
        frequency_hz=7_000_000.0,
    )
    ratio = 1.825 / 7.0
    assert scaled.width_m == pytest.approx(reference.width_m * ratio)
    assert scaled.vertical_height_m == pytest.approx(reference.vertical_height_m * ratio)
    assert scaled.bottom_height_m == pytest.approx(reference.bottom_height_m)
    assert scaled.side_corner_height_m is not None
    assert scaled.bottom_height_m < scaled.side_corner_height_m < scaled.height_m

    flag = terminated_loop_parameters(
        TerminatedLoopPreset.FLAG_160M,
        frequency_hz=7_000_000.0,
    )
    flag_reference = terminated_loop_parameters(TerminatedLoopPreset.FLAG_160M)
    assert flag.width_m == pytest.approx(flag_reference.width_m * ratio)
    assert flag.vertical_height_m == pytest.approx(flag_reference.vertical_height_m * ratio)


def test_k9ay_geometry_is_closed_with_ground_return_and_mid_leg_feed_offset() -> None:
    parameters = terminated_loop_parameters(
        TerminatedLoopPreset.K9AY_160M,
        azimuth_deg=0.0,
    )
    model = parameters.to_antenna()
    by_id = {wire.id: wire for wire in model.wires}

    assert set(by_id) == {
        K9AY_FEED_LOWER_WIRE_ID,
        K9AY_FEED_UPPER_WIRE_ID,
        K9AY_TERMINATION_UPPER_WIRE_ID,
        K9AY_TERMINATION_LOWER_WIRE_ID,
        K9AY_GROUND_WIRE_ID,
    }
    assert len(model.wires) == 5
    base = by_id[K9AY_FEED_LOWER_WIRE_ID].start
    assert base.x_m == pytest.approx(0.0)
    assert base.z_m == pytest.approx(parameters.bottom_height_m)
    ground = by_id[K9AY_GROUND_WIRE_ID]
    assert ground.length_m == pytest.approx(parameters.bottom_height_m)
    assert ground.end.z_m == pytest.approx(0.0)

    feed_corner = by_id[K9AY_FEED_LOWER_WIRE_ID].end
    termination_corner = by_id[K9AY_TERMINATION_LOWER_WIRE_ID].start
    apex = by_id[K9AY_FEED_UPPER_WIRE_ID].end
    assert feed_corner.x_m == pytest.approx(parameters.width_m / 2.0)
    assert termination_corner.x_m == pytest.approx(-parameters.width_m / 2.0)
    assert apex.x_m == pytest.approx(0.0)
    assert apex.z_m == pytest.approx(parameters.height_m)
    assert feed_corner.z_m == pytest.approx(parameters.side_corner_m)

    assert model.feed.wire_id == K9AY_FEED_LOWER_WIRE_ID
    assert model.feed.offset_m == pytest.approx(0.0)
    assert len(model.loads) == 1
    load = model.loads[0]
    assert load.id == TERMINATED_LOOP_TERMINATION_LOAD_ID
    assert load.wire_id == K9AY_TERMINATION_LOWER_WIRE_ID
    assert load.offset_m == pytest.approx(0.0)
    assert load.resistance_ohm == pytest.approx(390.0)
    assert load.inductance_h == pytest.approx(0.0)
    assert load.capacitance_f == pytest.approx(0.0)
    assert template_load_ids(parameters) == parameters.managed_load_ids
    assert parameters.managed_load_ids == frozenset({TERMINATED_LOOP_TERMINATION_LOAD_ID})


def test_k9ay_azimuth_rotates_the_loop_plane_around_the_ground_lead() -> None:
    parameters = terminated_loop_parameters(
        TerminatedLoopPreset.K9AY_160M,
        azimuth_deg=90.0,
    )
    model = parameters.to_antenna()
    feed_corner = model.wire_by_id(K9AY_FEED_LOWER_WIRE_ID).end
    assert feed_corner.x_m == pytest.approx(0.0)
    assert feed_corner.y_m == pytest.approx(parameters.width_m / 2.0)
    assert model.wire_by_id(K9AY_GROUND_WIRE_ID).start.z_m == pytest.approx(
        parameters.bottom_height_m
    )


def test_flag_geometry_rectangle_mid_side_feed_and_termination() -> None:
    parameters = terminated_loop_parameters(
        TerminatedLoopPreset.FLAG_160M,
        azimuth_deg=0.0,
    )
    model = parameters.to_antenna()
    by_id = {wire.id: wire for wire in model.wires}

    assert set(by_id) == {
        FLAG_FEED_WIRE_ID,
        FLAG_TOP_WIRE_ID,
        FLAG_TERMINATION_WIRE_ID,
        FLAG_BOTTOM_WIRE_ID,
    }
    assert len(model.wires) == 4
    assert by_id[FLAG_FEED_WIRE_ID].length_m == pytest.approx(parameters.vertical_height_m)
    assert by_id[FLAG_TERMINATION_WIRE_ID].length_m == pytest.approx(parameters.vertical_height_m)
    assert by_id[FLAG_TOP_WIRE_ID].length_m == pytest.approx(parameters.width_m)
    assert by_id[FLAG_BOTTOM_WIRE_ID].length_m == pytest.approx(parameters.width_m)
    assert model.feed.wire_id == FLAG_FEED_WIRE_ID
    assert model.feed.offset_m == pytest.approx(parameters.vertical_height_m / 2.0)
    feed_point = model.feed_wire.point_at(model.feed.offset_m)
    assert feed_point.x_m == pytest.approx(parameters.width_m / 2.0)
    assert feed_point.z_m == pytest.approx(parameters.feed_height_m)
    load = model.loads[0]
    assert load.wire_id == FLAG_TERMINATION_WIRE_ID
    assert load.offset_m == pytest.approx(parameters.vertical_height_m / 2.0)
    load_point = model.wire_by_id(load.wire_id).point_at(load.offset_m)
    assert load_point.x_m == pytest.approx(-parameters.width_m / 2.0)
    assert load_point.z_m == pytest.approx(parameters.termination_height_m)
    assert model.feed_wire.id != load.wire_id


def test_pennant_geometry_triangle_feed_and_apex_termination() -> None:
    parameters = terminated_loop_parameters(
        TerminatedLoopPreset.PENNANT_160M,
        azimuth_deg=0.0,
    )
    model = parameters.to_antenna()
    by_id = {wire.id: wire for wire in model.wires}

    assert set(by_id) == {
        PENNANT_FEED_WIRE_ID,
        PENNANT_UPPER_WIRE_ID,
        PENNANT_LOWER_WIRE_ID,
    }
    assert len(model.wires) == 3
    assert by_id[PENNANT_FEED_WIRE_ID].length_m == pytest.approx(parameters.vertical_height_m)
    sloping = math.hypot(parameters.width_m, parameters.vertical_height_m / 2.0)
    assert by_id[PENNANT_UPPER_WIRE_ID].length_m == pytest.approx(sloping)
    assert by_id[PENNANT_LOWER_WIRE_ID].length_m == pytest.approx(sloping)
    apex = by_id[PENNANT_UPPER_WIRE_ID].end
    assert apex.x_m == pytest.approx(-parameters.width_m / 2.0)
    assert apex.z_m == pytest.approx(parameters.termination_height_m)
    assert model.feed.wire_id == PENNANT_FEED_WIRE_ID
    assert model.feed.offset_m == pytest.approx(parameters.vertical_height_m / 2.0)
    load = model.loads[0]
    assert load.wire_id == PENNANT_LOWER_WIRE_ID
    assert load.offset_m == pytest.approx(0.0)
    load_point = model.wire_by_id(load.wire_id).point_at(load.offset_m)
    assert load_point.x_m == pytest.approx(-parameters.width_m / 2.0)


def test_termination_reactance_is_realized_as_an_ideal_series_l_or_c() -> None:
    inductive = terminated_loop_parameters(
        TerminatedLoopPreset.K9AY_160M,
        termination_reactance_ohm=25.0,
    )
    inductive_load = inductive.to_antenna().loads[0]
    assert inductive_load.inductance_h == pytest.approx(
        25.0 / (2.0 * math.pi * inductive.frequency_hz)
    )
    assert inductive_load.capacitance_f == pytest.approx(0.0)
    assert inductive.termination_capacitance_f == pytest.approx(0.0)

    capacitive = terminated_loop_parameters(
        TerminatedLoopPreset.K9AY_160M,
        termination_reactance_ohm=-300.0,
        termination_resistance_ohm=470.0,
    )
    capacitive_load = capacitive.to_antenna().loads[0]
    assert capacitive_load.resistance_ohm == pytest.approx(470.0)
    assert capacitive_load.inductance_h == pytest.approx(0.0)
    assert capacitive_load.capacitance_f == pytest.approx(
        1.0 / (2.0 * math.pi * capacitive.frequency_hz * 300.0)
    )
    assert capacitive.termination_inductance_h == pytest.approx(0.0)


def test_terminated_loop_family_metadata_feed_balance_band_plan_and_connection() -> None:
    k9ay = terminated_loop_parameters(TerminatedLoopPreset.K9AY_160M)
    flag = terminated_loop_parameters(TerminatedLoopPreset.FLAG_160M)
    pennant = terminated_loop_parameters(TerminatedLoopPreset.PENNANT_160M)

    assert antenna_type_for(k9ay) == ANTENNA_TYPE_TERMINATED_LOOP
    assert antenna_family(k9ay) is AntennaFamily.LOOP
    assert antenna_template_id(k9ay) == "k9ay"
    assert antenna_template_id(flag) == "flag"
    assert antenna_template_id(pennant) == "pennant"
    for parameters in (k9ay, flag, pennant):
        with pytest.raises(TypeError, match="no single primary dimension"):
            primary_dimension_m(parameters)
        plan = default_band_plan(parameters)
        assert plan.note_key == "band.note.terminated_loop"

    assert feed_balance(k9ay) is FeedBalance.UNBALANCED
    assert requires_current_balun(k9ay) is False
    assert feed_balance(flag) is FeedBalance.BALANCED
    assert requires_current_balun(flag) is True
    assert feed_balance(pennant) is FeedBalance.BALANCED

    k9ay_detail = feed_connection_detail(k9ay, k9ay.to_antenna())
    assert k9ay_detail.topology is FeedTopology.BASE_FED_VERTICAL
    assert k9ay_detail.interface is FeedInterface.TRANSFORMER
    assert k9ay_detail.transformer_ratio == pytest.approx(9.0)
    assert any("ideal series load" in note for note in k9ay_detail.not_modeled)

    flag_detail = feed_connection_detail(flag, flag.to_antenna())
    assert flag_detail.topology is FeedTopology.LOOP_GAP
    assert flag_detail.interface is FeedInterface.TRANSFORMER
    assert flag_detail.transformer_ratio == pytest.approx(16.0)
    assert flag_detail.balance is FeedBalance.BALANCED
    assert flag_detail.terminals[0].wire_id == FLAG_FEED_WIRE_ID


def test_terminated_loop_accepts_grounds_and_azimuth_normalization() -> None:
    parameters = terminated_loop_parameters(
        TerminatedLoopPreset.K9AY_160M,
        azimuth_deg=-90.0,
        ground=_finite_ground(),
        termination_reactance_ohm=12.5,
        termination_resistance_ohm=470.0,
        transformer_ratio=9.0,
        material=COPPER,
    )
    assert parameters.azimuth_deg == pytest.approx(270.0)
    assert parameters.ground.kind is GroundKind.FINITE
    assert parameters.to_antenna().environment.ground == parameters.ground
    assert parameters.to_antenna().loads[0].resistance_ohm == pytest.approx(470.0)


def test_terminated_loop_validation_rejects_invalid_geometry() -> None:
    with pytest.raises(ValueError, match="frequency_hz"):
        TerminatedLoopParameters(
            variant=TerminatedLoopVariant.FLAG,
            frequency_hz=0.0,
            width_m=1.0,
            height_m=3.0,
            bottom_height_m=1.0,
        )
    with pytest.raises(ValueError, match="height_m must exceed bottom_height_m"):
        TerminatedLoopParameters(
            variant=TerminatedLoopVariant.FLAG,
            frequency_hz=1_825_000.0,
            width_m=2.0,
            height_m=1.0,
            bottom_height_m=1.0,
        )
    with pytest.raises(ValueError, match="width_m must exceed the conductor diameter"):
        TerminatedLoopParameters(
            variant=TerminatedLoopVariant.FLAG,
            frequency_hz=1_825_000.0,
            width_m=0.002,
            height_m=3.0,
            bottom_height_m=1.0,
            wire_radius_m=0.001,
        )
    with pytest.raises(ValueError, match="K9AY requires side_corner_height_m"):
        TerminatedLoopParameters(
            variant=TerminatedLoopVariant.K9AY,
            frequency_hz=1_825_000.0,
            width_m=9.0,
            height_m=7.0,
            bottom_height_m=0.3,
            termination_resistance_ohm=390.0,
        )
    with pytest.raises(ValueError, match="side_corner_height_m must lie between"):
        TerminatedLoopParameters(
            variant=TerminatedLoopVariant.K9AY,
            frequency_hz=1_825_000.0,
            width_m=9.0,
            height_m=7.0,
            bottom_height_m=2.0,
            side_corner_height_m=1.5,
            termination_resistance_ohm=390.0,
        )
    with pytest.raises(ValueError, match="only used by the K9AY variant"):
        TerminatedLoopParameters(
            variant=TerminatedLoopVariant.FLAG,
            frequency_hz=1_825_000.0,
            width_m=9.0,
            height_m=7.0,
            bottom_height_m=1.0,
            side_corner_height_m=3.0,
            termination_resistance_ohm=900.0,
        )
    with pytest.raises(ValueError, match="vertical loop height"):
        TerminatedLoopParameters(
            variant=TerminatedLoopVariant.FLAG,
            frequency_hz=1_825_000.0,
            width_m=9.0,
            height_m=1.001,
            bottom_height_m=1.0,
            wire_radius_m=0.001,
        )
    with pytest.raises(ValueError, match="termination_reactance_ohm must be finite"):
        terminated_loop_parameters(
            TerminatedLoopPreset.K9AY_160M,
            termination_reactance_ohm=float("nan"),
        )
    with pytest.raises(ValueError, match="transformer_ratio"):
        terminated_loop_parameters(
            TerminatedLoopPreset.K9AY_160M,
            transformer_ratio=0.0,
        )
