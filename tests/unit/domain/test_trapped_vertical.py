# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import math
from dataclasses import replace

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
from antennadesk.domain.antennas.load import ParallelLoad, SeriesLoad
from antennadesk.domain.antennas.materials import ALUMINUM, COPPER
from antennadesk.domain.antennas.trapped_vertical import (
    ANTENNA_TYPE_TRAPPED_VERTICAL,
    I3RKE_REFERENCE_BASE_HEIGHT_M,
    I3RKE_REFERENCE_LOWER_SECTION_M,
    I3RKE_REFERENCE_UPPER_SECTION_M,
    K2GU_REFERENCE_BASE_HEIGHT_M,
    K2GU_REFERENCE_RADIAL_DROOP_DEG,
    K2GU_REFERENCE_RADIAL_LENGTH_M,
    K2GU_REFERENCE_SECTION_A_M,
    K2GU_REFERENCE_SECTION_B_M,
    TRAPPED_VERTICAL_LOADING_COIL_ID,
    TRAPPED_VERTICAL_RADIATOR_ID,
    TRAPPED_VERTICAL_TOP_HAT_PREFIX,
    TRAPPED_VERTICAL_TRAP_PREFIX,
    TrappedVerticalParameters,
    TrappedVerticalPreset,
    TrappedVerticalRadialGroup,
    TrappedVerticalTrap,
    trapped_vertical_parameters,
)
from antennadesk.domain.design.estimators import (
    estimate_intent,
    estimator_type_for,
    supports_estimation,
)
from antennadesk.domain.design.intent import DesignIntent
from antennadesk.domain.environment.ground import FREE_SPACE, GroundModel


def _two_band() -> TrappedVerticalParameters:
    return trapped_vertical_parameters(TrappedVerticalPreset.TWO_BAND_40_20)


def _four_band() -> TrappedVerticalParameters:
    return trapped_vertical_parameters(TrappedVerticalPreset.FOUR_BAND_40_20_15_10)


def test_i3rke_two_band_preset_matches_the_dossier() -> None:
    parameters = _two_band()

    assert parameters.template_name == "Trapped vertical"
    assert parameters.band_frequencies_hz == pytest.approx((7_100_000.0, 14_200_000.0))
    assert parameters.radiator_height_m == pytest.approx(
        I3RKE_REFERENCE_LOWER_SECTION_M + I3RKE_REFERENCE_UPPER_SECTION_M
    )
    assert parameters.traps[0].position_m == pytest.approx(I3RKE_REFERENCE_LOWER_SECTION_M)
    assert parameters.traps[0].inductance_h == pytest.approx(10.3e-6, rel=1e-12)
    assert parameters.traps[0].capacitance_f == pytest.approx(12e-12, rel=1e-12)
    assert parameters.traps[0].resistance_ohm == 0.0
    assert parameters.traps[0].resonant_frequency_hz == pytest.approx(14_315_644.2, abs=1.0)
    assert parameters.traps[0].resonant_frequency_hz / 14_200_000.0 == pytest.approx(
        1.008, abs=0.006
    )
    assert parameters.base_height_m == pytest.approx(I3RKE_REFERENCE_BASE_HEIGHT_M)
    assert parameters.wire_radius_m == pytest.approx(0.001)
    assert parameters.material is ALUMINUM
    assert parameters.ground is FREE_SPACE
    assert parameters.radial_count == 4
    assert parameters.radial_groups == (
        TrappedVerticalRadialGroup(
            count=2,
            length_m=5.1,
            angle_deg=0.0,
            droop_deg=0.0,
            band_frequency_hz=14_200_000.0,
        ),
        TrappedVerticalRadialGroup(
            count=2,
            length_m=10.4,
            angle_deg=90.0,
            droop_deg=0.0,
            band_frequency_hz=7_100_000.0,
        ),
    )
    assert parameters.frequency_hz == pytest.approx(7_100_000.0)
    assert parameters.top_height_m == pytest.approx(9.1)
    assert parameters.total_radial_wire_length_m == pytest.approx(2 * 5.1 + 2 * 10.4)


def test_k2gu_four_band_preset_matches_the_dossier() -> None:
    parameters = _four_band()

    assert parameters.band_frequencies_hz == pytest.approx(
        (7_100_000.0, 14_200_000.0, 21_200_000.0, 28_500_000.0)
    )
    assert parameters.radiator_height_m == pytest.approx(
        K2GU_REFERENCE_SECTION_A_M + K2GU_REFERENCE_SECTION_B_M
    )
    assert parameters.traps[0].position_m == pytest.approx(K2GU_REFERENCE_SECTION_A_M)
    assert parameters.traps[0].inductance_h == pytest.approx(5.1e-6, rel=1e-12)
    assert parameters.traps[0].capacitance_f == pytest.approx(25e-12, rel=1e-12)
    assert parameters.traps[0].resistance_ohm == 0.0
    assert parameters.traps[0].resonant_frequency_hz == pytest.approx(14_094_998.7, abs=1.0)
    assert pytest.approx(10.5) == K2GU_REFERENCE_RADIAL_LENGTH_M
    assert parameters.radial_groups == (
        TrappedVerticalRadialGroup(
            count=4,
            length_m=10.5,
            angle_deg=0.0,
            droop_deg=K2GU_REFERENCE_RADIAL_DROOP_DEG,
            band_frequency_hz=None,
        ),
    )
    assert parameters.base_height_m == pytest.approx(
        K2GU_REFERENCE_RADIAL_LENGTH_M * math.sin(math.radians(45.0))
    )
    assert parameters.base_height_m == pytest.approx(K2GU_REFERENCE_BASE_HEIGHT_M)
    assert parameters.radial_tip_height_m(parameters.radial_groups[0]) == pytest.approx(0.0)
    assert parameters.radial_count == 4


def test_trapped_vertical_metadata_and_primary_dimension() -> None:
    for parameters in (_two_band(), _four_band()):
        assert antenna_type_for(parameters) == ANTENNA_TYPE_TRAPPED_VERTICAL
        assert antenna_family(parameters) is AntennaFamily.VERTICAL
        assert antenna_template_id(parameters) == "trapped_vertical"
        assert template_load_ids(parameters) == frozenset(
            {f"{TRAPPED_VERTICAL_TRAP_PREFIX}1", TRAPPED_VERTICAL_LOADING_COIL_ID}
        )
        with pytest.raises(TypeError, match="no single primary dimension"):
            primary_dimension_m(parameters)


def test_two_band_geometry_and_parallel_trap_load() -> None:
    parameters = _two_band()
    model = parameters.to_antenna()

    assert len(model.wires) == 5
    assert len(model.loads) == 1
    assert model.feed.wire_id == TRAPPED_VERTICAL_RADIATOR_ID
    assert model.feed.offset_m == pytest.approx(0.0)
    assert model.design_frequency_hz == pytest.approx(7_100_000.0)
    radiator = model.wire_by_id(TRAPPED_VERTICAL_RADIATOR_ID)
    assert radiator.length_m == pytest.approx(7.1)
    assert radiator.start.z_m == pytest.approx(2.0)
    assert radiator.end.z_m == pytest.approx(9.1)
    trap = model.loads[0]
    assert isinstance(trap, ParallelLoad)
    assert trap.id == f"{TRAPPED_VERTICAL_TRAP_PREFIX}1"
    assert trap.offset_m == pytest.approx(5.1)
    assert trap.resistance_ohm == 0.0
    assert trap.inductance_h == pytest.approx(10.3e-6)
    assert trap.capacitance_f == pytest.approx(12e-12)
    radials = [wire for wire in model.wires if wire.id.startswith("trapped-vertical-radial-")]
    assert len(radials) == 4
    assert {round(wire.length_m, 6) for wire in radials} == {5.1, 10.4}
    assert all(wire.start.z_m == pytest.approx(2.0) for wire in radials)
    assert all(wire.end.z_m == pytest.approx(2.0) for wire in radials)
    assert model.transmission_lines == ()
    assert model.environment.ground is FREE_SPACE


def test_four_band_geometry_projects_radials_at_forty_five_degrees() -> None:
    parameters = _four_band()
    model = parameters.to_antenna()

    assert len(model.wires) == 5
    assert len(model.loads) == 1
    radials = [wire for wire in model.wires if wire.id.startswith("trapped-vertical-radial-")]
    assert len(radials) == 4
    for radial in radials:
        assert radial.length_m == pytest.approx(10.5)
        assert radial.start.z_m == pytest.approx(K2GU_REFERENCE_BASE_HEIGHT_M)
        assert radial.end.z_m == pytest.approx(0.0, abs=1e-9)
        assert math.hypot(radial.end.x_m, radial.end.y_m) == pytest.approx(10.5 / math.sqrt(2))
    angles = sorted(
        round(math.degrees(math.atan2(wire.end.y_m, wire.end.x_m)) % 360.0, 4) for wire in radials
    )
    assert angles == [0.0, 90.0, 180.0, 270.0]


def test_optional_top_hat_and_loading_coil_add_geometry_and_loads() -> None:
    parameters = replace(
        _two_band(),
        top_hat_enabled=True,
        top_hat_radius_m=0.75,
        top_hat_wire_count=4,
        loading_coil_enabled=True,
        loading_coil_offset_m=1.0,
        loading_coil_inductance_h=12e-6,
        loading_coil_resistance_ohm=0.4,
    )
    model = parameters.to_antenna()

    assert len(model.wires) == 9
    assert len(model.loads) == 2
    top_hat = [wire for wire in model.wires if wire.id.startswith(TRAPPED_VERTICAL_TOP_HAT_PREFIX)]
    assert len(top_hat) == 4
    assert all(wire.length_m == pytest.approx(0.75) for wire in top_hat)
    assert all(wire.start.z_m == pytest.approx(parameters.top_height_m) for wire in top_hat)
    assert all(wire.end.z_m == pytest.approx(parameters.top_height_m) for wire in top_hat)
    coil = next(load for load in model.loads if load.id == TRAPPED_VERTICAL_LOADING_COIL_ID)
    assert isinstance(coil, SeriesLoad)
    assert coil.offset_m == pytest.approx(1.0)
    assert coil.inductance_h == pytest.approx(12e-6)
    assert coil.resistance_ohm == pytest.approx(0.4)


def test_trapped_vertical_sorts_bands_and_preserves_override_fields() -> None:
    parameters = TrappedVerticalParameters(
        band_frequencies_hz=(14_200_000.0, 7_100_000.0),
        radiator_height_m=7.1,
        base_height_m=2.0,
        traps=(TrappedVerticalTrap(5.1, 10.3e-6, 12e-12),),
        radial_groups=(TrappedVerticalRadialGroup(2, 5.1),),
        material=COPPER,
        ground=GroundModel.perfect(),
    )
    assert parameters.band_frequencies_hz == pytest.approx((7_100_000.0, 14_200_000.0))
    assert parameters.material is COPPER
    assert parameters.ground.kind.value == "perfect"
    assert parameters.max_radial_droop_deg(4.0) == pytest.approx(30.0, abs=0.001)
    custom = trapped_vertical_parameters(
        TrappedVerticalPreset.TWO_BAND_40_20,
        material=COPPER,
        ground=GroundModel.perfect(),
        wire_radius_m=0.002,
    )
    assert custom.material is COPPER
    assert custom.ground.kind.value == "perfect"
    assert custom.wire_radius_m == pytest.approx(0.002)


@pytest.mark.parametrize(
    ("kwargs", "match"),
    [
        ({"band_frequencies_hz": (7_100_000.0,)}, "2 to 4 bands"),
        (
            {"band_frequencies_hz": (7.0e6, 14.0e6, 21.0e6, 28.0e6, 50.0e6)},
            "2 to 4 bands",
        ),
        ({"band_frequencies_hz": (14_200_000.0, 14_200_000.0)}, "distinct"),
        ({"radiator_height_m": 0.0}, "positive"),
        ({"base_height_m": -0.1}, "non-negative"),
        ({"traps": ()}, "1 to 3 traps"),
        (
            {
                "traps": (
                    TrappedVerticalTrap(5.1, 10.3e-6, 12e-12),
                    TrappedVerticalTrap(5.1, 10.3e-6, 12e-12),
                )
            },
            "strictly increasing",
        ),
        (
            {"traps": (TrappedVerticalTrap(7.1, 10.3e-6, 12e-12),)},
            "below the radiator top",
        ),
        (
            {"radial_groups": (TrappedVerticalRadialGroup(1, 5.1, droop_deg=30.0),)},
            "radial tips",
        ),
        (
            {"top_hat_enabled": True, "top_hat_radius_m": 0.0, "top_hat_wire_count": 4},
            "top_hat_radius_m",
        ),
        (
            {"top_hat_enabled": True, "top_hat_radius_m": 0.5, "top_hat_wire_count": 0},
            "top_hat_wire_count",
        ),
        (
            {
                "loading_coil_enabled": True,
                "loading_coil_offset_m": 8.0,
                "loading_coil_inductance_h": 10e-6,
            },
            "loading_coil_offset_m",
        ),
        (
            {
                "loading_coil_enabled": True,
                "loading_coil_offset_m": 1.0,
                "loading_coil_inductance_h": 0.0,
            },
            "loading_coil_inductance_h",
        ),
    ],
)
def test_trapped_vertical_validation(kwargs: dict[str, object], match: str) -> None:
    base = {
        "band_frequencies_hz": (7_100_000.0, 14_200_000.0),
        "radiator_height_m": 7.1,
        "base_height_m": 2.0,
        "traps": (TrappedVerticalTrap(5.1, 10.3e-6, 12e-12),),
    }
    base.update(kwargs)
    with pytest.raises(ValueError, match=match):
        TrappedVerticalParameters(**base)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("kwargs", "match"),
    [
        ({"position_m": 0.0}, "positive"),
        ({"inductance_h": 0.0}, "positive"),
        ({"capacitance_f": 0.0}, "positive"),
        ({"resistance_ohm": -1.0}, "non-negative"),
        ({"resistance_ohm": float("inf")}, "finite"),
    ],
)
def test_trap_validation(kwargs: dict[str, object], match: str) -> None:
    values: dict[str, object] = {
        "position_m": 5.1,
        "inductance_h": 10.3e-6,
        "capacitance_f": 12e-12,
        "resistance_ohm": 0.0,
    }
    values.update(kwargs)
    with pytest.raises(ValueError, match=match):
        TrappedVerticalTrap(**values)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("kwargs", "match"),
    [
        ({"count": 0}, "between 1 and 128"),
        ({"count": 129}, "between 1 and 128"),
        ({"length_m": 0.0}, "positive"),
        ({"angle_deg": float("nan")}, "finite"),
        ({"droop_deg": -1.0}, "between 0 and 90"),
        ({"droop_deg": 90.0}, "between 0 and 90"),
        ({"band_frequency_hz": 0.0}, "positive"),
    ],
)
def test_radial_group_validation(kwargs: dict[str, object], match: str) -> None:
    values: dict[str, object] = {
        "count": 2,
        "length_m": 5.1,
        "angle_deg": 0.0,
        "droop_deg": 0.0,
        "band_frequency_hz": None,
    }
    values.update(kwargs)
    with pytest.raises(ValueError, match=match):
        TrappedVerticalRadialGroup(**values)  # type: ignore[arg-type]


def test_trapped_vertical_estimator_exact_and_heuristic_bands() -> None:
    exact = estimate_intent(
        DesignIntent(
            frequency_hz=7_100_000.0,
            antenna_type=ANTENNA_TYPE_TRAPPED_VERTICAL,
            trapped_vertical_bands_hz=(7_100_000.0, 14_200_000.0),
        )
    )
    assert isinstance(exact.parameters, TrappedVerticalParameters)
    assert exact.confidence.value == "reference_scaled"
    assert exact.parameters.traps[0].inductance_h == pytest.approx(10.3e-6)
    assert exact.parameters.traps[0].capacitance_f == pytest.approx(12e-12)
    assert exact.parameters.traps[0].position_m == pytest.approx(5.1)
    assert "i3rke.trapped_vertical.arivv_2020" in exact.source_ids
    assert "estimator.warning.trapped_vertical_no_exact_anchor" not in exact.warnings

    four = estimate_intent(
        DesignIntent(
            frequency_hz=7_100_000.0,
            antenna_type=ANTENNA_TYPE_TRAPPED_VERTICAL,
            trapped_vertical_bands_hz=(7_100_000.0, 14_200_000.0, 21_200_000.0, 28_500_000.0),
        )
    )
    assert four.confidence.value == "reference_scaled"
    assert four.parameters.traps[0].inductance_h == pytest.approx(5.1e-6)
    assert four.parameters.traps[0].capacitance_f == pytest.approx(25e-12)
    assert four.parameters.radial_groups[0].droop_deg == pytest.approx(45.0)
    assert "k2gu.w3dzz.antentop_006_2004" in four.source_ids
    assert "estimator.warning.trapped_vertical_15_10_mismatch" in four.warnings
    assert "estimator.warning.trapped_vertical_base_match" in four.warnings

    three = estimate_intent(
        DesignIntent(
            frequency_hz=7_100_000.0,
            antenna_type=ANTENNA_TYPE_TRAPPED_VERTICAL,
            trapped_vertical_bands_hz=(7_100_000.0, 14_200_000.0, 21_200_000.0),
        )
    )
    assert three.confidence.value == "heuristic"
    assert three.parameters.band_frequencies_hz == pytest.approx(
        (7_100_000.0, 14_200_000.0, 21_200_000.0)
    )
    assert len(three.parameters.traps) == 1
    assert three.parameters.traps[0].position_m > 0.0
    assert three.parameters.traps[0].resonant_frequency_hz == pytest.approx(21_200_000.0, rel=1e-9)
    assert len(three.parameters.radial_groups) == 3
    assert all(group.count == 2 for group in three.parameters.radial_groups)
    assert len({round(group.length_m, 6) for group in three.parameters.radial_groups}) == 3
    for group in three.parameters.radial_groups:
        expected_quarter_wave = 0.25 * 299_792_458.0 / group.band_frequency_hz
        assert group.length_m == pytest.approx(expected_quarter_wave * 0.95, rel=1e-3)
    assert "estimator.warning.trapped_vertical_no_exact_anchor" in three.warnings
    assert "estimator.assumption.trapped_vertical_heuristic" in three.assumptions

    generic = estimate_intent(
        DesignIntent(
            frequency_hz=21_200_000.0,
            antenna_type=ANTENNA_TYPE_TRAPPED_VERTICAL,
        )
    )
    assert generic.parameters.band_frequencies_hz == pytest.approx(
        (7_100_000.0, 14_200_000.0, 21_200_000.0, 28_500_000.0)
    )
    assert supports_estimation(exact.parameters) is True
    assert estimator_type_for(exact.parameters) == ANTENNA_TYPE_TRAPPED_VERTICAL
