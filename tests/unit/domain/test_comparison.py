# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Common comparison basis and height mapping."""

from __future__ import annotations

from uuid import uuid4

import pytest

from antennadesk.domain.antennas.design import antenna_type_for
from antennadesk.domain.antennas.dual_polarization_yagi import (
    DualPolarizationYagiParameters,
    dual_polarization_yagi_parameters,
)
from antennadesk.domain.antennas.eggbeater import EggbeaterPreset, eggbeater_parameters
from antennadesk.domain.antennas.endfed import EndFedParameters
from antennadesk.domain.antennas.fan_dipole import FanDipoleParameters, FanElement
from antennadesk.domain.antennas.inverted_l import InvertedLParameters
from antennadesk.domain.antennas.inverted_v import InvertedVParameters
from antennadesk.domain.antennas.phased_vertical import PhasedVerticalParameters
from antennadesk.domain.antennas.stacked_yagi import StackedYagiParameters
from antennadesk.domain.antennas.trapped_vertical import (
    TrappedVerticalPreset,
    trapped_vertical_parameters,
)
from antennadesk.domain.antennas.vertical import VerticalParameters
from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters
from antennadesk.domain.design.comparison import (
    ComparisonBasis,
    apply_comparison_basis,
    native_height_m,
)
from antennadesk.domain.environment.ground import GroundModel
from antennadesk.domain.projects.project import DesignVariant
from antennadesk.domain.simulation.frequency import FrequencyPlan

AVERAGE_GROUND = GroundModel.finite(
    relative_permittivity=13.0,
    conductivity_s_per_m=0.005,
)


def _basis(
    *,
    reference_height_m: float | None = 12.0,
) -> ComparisonBasis:
    return ComparisonBasis(
        frequency_plan=FrequencyPlan.sweep(7_000_000.0, 7_300_000.0, 31),
        ground=AVERAGE_GROUND,
        reference_height_m=reference_height_m,
        reference_frequency_hz=7_100_000.0,
    )


def _design(parameters: object) -> DesignVariant:
    return DesignVariant(
        id=uuid4(),
        name="Test",
        antenna_type=antenna_type_for(parameters),  # type: ignore[arg-type]
        parameters=parameters,  # type: ignore[arg-type]
        antenna=parameters.to_antenna(name="Test"),  # type: ignore[attr-defined]
    )


def test_basis_rejects_a_reference_frequency_outside_the_plan() -> None:
    with pytest.raises(ValueError, match="inside"):
        ComparisonBasis(
            frequency_plan=FrequencyPlan.sweep(7_000_000.0, 7_300_000.0, 31),
            ground=AVERAGE_GROUND,
            reference_height_m=10.0,
            reference_frequency_hz=14_100_000.0,
        )


def test_direct_height_family_is_moved_and_ground_is_replaced(
    dipole_parameters,  # type: ignore[no-untyped-def]
) -> None:
    design = _design(dipole_parameters)
    application = apply_comparison_basis(design, _basis())

    assert application.height_mapped is True
    assert application.warnings == ()
    assert application.design.parameters.height_m == 12.0  # type: ignore[attr-defined]
    assert application.design.parameters.ground == AVERAGE_GROUND  # type: ignore[attr-defined]


def test_vertical_family_maps_the_top_height_to_the_base() -> None:
    parameters = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=10.0,
        base_height_m=0.0,
    )
    application = apply_comparison_basis(_design(parameters), _basis(reference_height_m=15.0))

    assert application.height_mapped is True
    assert application.design.parameters.base_height_m == pytest.approx(5.0)  # type: ignore[attr-defined]
    assert application.design.parameters.height_m == pytest.approx(10.0)  # type: ignore[attr-defined]


def test_vertical_reference_below_the_radiator_keeps_native_height() -> None:
    parameters = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=10.0,
        base_height_m=0.0,
    )
    application = apply_comparison_basis(_design(parameters), _basis(reference_height_m=6.0))

    assert application.height_mapped is False
    assert application.warnings == ("height_too_low",)


def test_inverted_v_reference_below_the_end_height_is_rejected_cleanly() -> None:
    parameters = InvertedVParameters(
        frequency_hz=7_100_000.0,
        leg_length_m=10.0,
        apex_height_m=10.0,
        included_angle_deg=120.0,
    )
    application = apply_comparison_basis(_design(parameters), _basis(reference_height_m=4.0))

    assert application.height_mapped is False
    assert application.warnings == ("height_too_low",)


def test_ambiguous_family_keeps_native_height_with_a_warning() -> None:
    parameters = EndFedParameters(
        frequency_hz=7_100_000.0,
        length_m=20.0,
        feed_height_m=10.0,
        end_height_m=10.0,
    )
    application = apply_comparison_basis(_design(parameters), _basis())

    assert application.height_mapped is False
    assert application.warnings == ("height_mapping_unavailable",)


def test_native_height_mode_only_changes_the_ground(dipole_parameters) -> None:  # type: ignore[no-untyped-def]
    design = _design(dipole_parameters)
    application = apply_comparison_basis(
        design,
        _basis(reference_height_m=None),
    )

    assert application.height_mapped is False
    assert application.warnings == ("native_height",)
    assert application.design.parameters.height_m == dipole_parameters.height_m  # type: ignore[attr-defined]
    assert application.design.parameters.ground == AVERAGE_GROUND  # type: ignore[attr-defined]


def test_native_height_helper_covers_direct_and_vertical_families(
    dipole_parameters,  # type: ignore[no-untyped-def]
) -> None:
    vertical = VerticalParameters(frequency_hz=7_100_000.0, height_m=10.0, base_height_m=1.0)

    assert native_height_m(dipole_parameters) == dipole_parameters.height_m
    assert native_height_m(vertical) == pytest.approx(11.0)


def test_stacked_yagi_maps_the_nested_base_height_and_ground() -> None:
    stack = StackedYagiParameters(
        yagi=YagiParameters(
            frequency_hz=14_100_000.0,
            elements=(
                YagiElement(position_m=0.0, length_m=10.2, radius_m=0.001),
                YagiElement(position_m=2.1, length_m=9.8, radius_m=0.001),
            ),
            height_m=10.0,
        ),
        count=2,
        spacing_m=10.6,
    )

    assert native_height_m(stack) == pytest.approx(10.0)
    application = apply_comparison_basis(
        _design(stack),
        _basis(reference_height_m=15.0),
    )

    assert application.height_mapped is True
    mapped = application.design.parameters
    assert isinstance(mapped, StackedYagiParameters)
    assert mapped.yagi.height_m == pytest.approx(15.0)
    assert mapped.spacing_m == pytest.approx(10.6)
    assert mapped.yagi.ground == AVERAGE_GROUND


def test_native_height_helper_covers_the_structured_families() -> None:
    inverted_v = InvertedVParameters(
        frequency_hz=7_100_000.0,
        leg_length_m=10.0,
        apex_height_m=12.0,
    )
    fan = FanDipoleParameters(
        frequency_hz=7_100_000.0,
        elements=(FanElement(10.0, included_angle_deg=120.0),),
        apex_height_m=12.0,
    )
    phased = PhasedVerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=5.0,
        spacing_m=5.0,
        base_height_m=0.5,
        radial_length_m=1.0,
    )
    trapped = trapped_vertical_parameters(TrappedVerticalPreset.TWO_BAND_40_20)
    eggbeater = eggbeater_parameters(EggbeaterPreset.EGGBEATER_70CM_M2)
    dual = dual_polarization_yagi_parameters(frequency_hz=14_100_000.0, height_m=8.0)
    endfed = EndFedParameters(
        frequency_hz=7_100_000.0,
        length_m=20.0,
        feed_height_m=9.5,
        end_height_m=9.5,
    )
    inverted_l = InvertedLParameters(
        frequency_hz=7_100_000.0,
        vertical_height_m=5.0,
        horizontal_length_m=10.0,
        base_height_m=1.0,
    )

    assert native_height_m(inverted_v) == pytest.approx(12.0)
    assert native_height_m(fan) == pytest.approx(12.0)
    assert native_height_m(phased) == pytest.approx(5.5)
    assert native_height_m(trapped) == pytest.approx(
        trapped.base_height_m + trapped.radiator_height_m
    )
    assert native_height_m(eggbeater) == pytest.approx(eggbeater.top_height_m)
    assert native_height_m(dual) == pytest.approx(8.0)
    assert native_height_m(endfed) == pytest.approx(9.5)
    assert native_height_m(inverted_l) == pytest.approx(6.0)
    assert native_height_m(object()) is None


def test_dual_polarization_and_derived_families_map_height_and_ground() -> None:
    dual = dual_polarization_yagi_parameters(frequency_hz=14_100_000.0, height_m=8.0)
    dual_application = apply_comparison_basis(
        _design(dual),
        _basis(reference_height_m=15.0),
    )
    assert dual_application.height_mapped is True
    assert dual_application.warnings == ()
    mapped_dual = dual_application.design.parameters
    assert isinstance(mapped_dual, DualPolarizationYagiParameters)
    assert mapped_dual.yagi.height_m == pytest.approx(15.0)
    assert mapped_dual.yagi.ground == AVERAGE_GROUND
    low_dual = apply_comparison_basis(
        _design(dual),
        _basis(reference_height_m=1.0),
    )
    assert low_dual.height_mapped is False
    assert low_dual.warnings == ("height_too_low",)

    inverted_v = InvertedVParameters(
        frequency_hz=7_100_000.0,
        leg_length_m=10.0,
        apex_height_m=10.0,
        included_angle_deg=120.0,
    )
    inverted_v_application = apply_comparison_basis(
        _design(inverted_v),
        _basis(reference_height_m=12.0),
    )
    assert inverted_v_application.height_mapped is True
    assert inverted_v_application.warnings == ()
    assert inverted_v_application.design.parameters.apex_height_m == pytest.approx(12.0)  # type: ignore[attr-defined]

    fan = FanDipoleParameters(
        frequency_hz=7_100_000.0,
        elements=(FanElement(10.0, included_angle_deg=120.0),),
        apex_height_m=10.0,
    )
    fan_application = apply_comparison_basis(
        _design(fan),
        _basis(reference_height_m=12.0),
    )
    assert fan_application.height_mapped is True
    assert fan_application.warnings == ()
    assert fan_application.design.parameters.apex_height_m == pytest.approx(12.0)  # type: ignore[attr-defined]

    low_fan = apply_comparison_basis(_design(fan), _basis(reference_height_m=2.0))
    assert low_fan.height_mapped is False
    assert low_fan.warnings == ("height_too_low",)


def test_eggbeater_and_trapped_vertical_height_mapping() -> None:
    eggbeater = eggbeater_parameters(EggbeaterPreset.EGGBEATER_70CM_M2)
    top_offset = eggbeater.top_height_m - eggbeater.height_m
    mapped = apply_comparison_basis(
        _design(eggbeater),
        _basis(reference_height_m=2.5),
    )
    assert mapped.height_mapped is True
    assert mapped.warnings == ()
    assert mapped.design.parameters.height_m == pytest.approx(2.5 - top_offset)  # type: ignore[attr-defined]
    too_low = apply_comparison_basis(
        _design(eggbeater),
        _basis(reference_height_m=0.1),
    )
    assert too_low.height_mapped is False
    assert too_low.warnings == ("height_too_low",)

    trapped = trapped_vertical_parameters(TrappedVerticalPreset.TWO_BAND_40_20)
    mapped_trapped = apply_comparison_basis(
        _design(trapped),
        _basis(reference_height_m=trapped.radiator_height_m + 2.0),
    )
    assert mapped_trapped.height_mapped is True
    assert mapped_trapped.warnings == ()
    assert mapped_trapped.design.parameters.base_height_m == pytest.approx(2.0)  # type: ignore[attr-defined]
    low_trapped = apply_comparison_basis(
        _design(trapped),
        _basis(reference_height_m=trapped.radiator_height_m - 1.0),
    )
    assert low_trapped.height_mapped is False
    assert low_trapped.warnings == ("height_too_low",)
