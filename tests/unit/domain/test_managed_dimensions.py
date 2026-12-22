# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Managed live-tuning dimensions per family."""

from __future__ import annotations

from dataclasses import replace

import pytest

from antennadesk.domain.antennas.beverage import BeverageParameters
from antennadesk.domain.antennas.biquad import BiquadParameters
from antennadesk.domain.antennas.dimensions import (
    ManagedValueKind,
    _field_dimension,
    managed_dimensions,
)
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.discone import DisconeParameters
from antennadesk.domain.antennas.endfed import EndFedParameters
from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters
from antennadesk.domain.antennas.hexbeam import HexbeamParameters
from antennadesk.domain.antennas.inverted_v import InvertedVParameters
from antennadesk.domain.antennas.loaded_dipole import LoadedDipoleParameters
from antennadesk.domain.antennas.log_periodic import LogPeriodicParameters
from antennadesk.domain.antennas.loop import LoopParameters
from antennadesk.domain.antennas.ocfd import OCFDParameters
from antennadesk.domain.antennas.phased_vertical import PhasedVerticalParameters
from antennadesk.domain.antennas.quad_beam import QuadBeamParameters
from antennadesk.domain.antennas.scv import ScvParameters
from antennadesk.domain.antennas.t2fd import T2FDParameters
from antennadesk.domain.antennas.transmission_line_doublet import (
    TransmissionLineDoubletParameters,
)
from antennadesk.domain.antennas.trap_dipole import TrapDipoleParameters
from antennadesk.domain.antennas.trap_yagi import TrapYagiParameters
from antennadesk.domain.antennas.vertical import VerticalParameters
from antennadesk.domain.antennas.zepp import ZeppParameters
from antennadesk.domain.environment.ground import GroundModel
from support.family_factories import PARAMETER_FACTORIES


def _dipole() -> DipoleParameters:
    return DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        ground=GroundModel.finite(relative_permittivity=13.0, conductivity_s_per_m=0.005),
    )


def test_dipole_exposes_primary_and_height() -> None:
    dimensions = managed_dimensions(_dipole())

    assert [dimension.key for dimension in dimensions] == ["primary", "height"]
    assert dimensions[1].read(_dipole()) == pytest.approx(8.0)
    changed = dimensions[1].write(_dipole(), 12.0)
    assert isinstance(changed, DipoleParameters)
    assert changed.height_m == pytest.approx(12.0)
    assert changed.total_length_m == pytest.approx(20.0)


def test_vertical_adds_contextual_dimensions() -> None:
    parameters = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=10.0,
        base_height_m=0.5,
        radial_count=4,
        radial_length_m=5.0,
        loading_coil_enabled=True,
        loading_coil_offset_m=2.0,
        loading_coil_inductance_h=10e-6,
        top_hat_enabled=True,
        top_hat_radius_m=0.5,
        top_hat_wire_count=4,
    )
    keys = [dimension.key for dimension in managed_dimensions(parameters)]

    assert keys[0] == "primary"
    assert "base_height" in keys
    assert "radial_length" in keys
    assert "radial_droop" in keys
    assert "loading_coil_offset" in keys
    assert "top_hat_radius" in keys


def test_contextual_dimensions_disappear_when_disabled() -> None:
    parameters = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=10.0,
        radial_count=0,
    )
    keys = [dimension.key for dimension in managed_dimensions(parameters)]

    assert "radial_length" not in keys
    assert "radial_droop" not in keys
    assert "top_hat_radius" not in keys
    assert "loading_coil_offset" not in keys


def test_t2fd_exposes_spacing_and_height() -> None:
    parameters = T2FDParameters(
        frequency_hz=7_100_000.0,
        highest_frequency_hz=30_000_000.0,
        length_m=20.0,
        spacing_m=0.3,
        height_m=10.0,
    )
    keys = [dimension.key for dimension in managed_dimensions(parameters)]

    assert keys == ["primary", "height", "spacing"]


def test_flower_pot_exposes_feed_and_choke_heights() -> None:
    from antennadesk.domain.antennas.flower_pot import flower_pot_2m

    parameters = flower_pot_2m()
    dimensions = {item.key: item for item in managed_dimensions(parameters)}

    assert list(dimensions) == ["primary", "feed_height", "choke_height"]
    feed = dimensions["feed_height"]
    choke = dimensions["choke_height"]
    assert feed.read(parameters) == pytest.approx(parameters.base_height_m)
    assert choke.read(parameters) == pytest.approx(parameters.choke_height_m)
    changed = feed.write(parameters, 1.2)
    assert isinstance(changed, type(parameters))
    assert changed.base_height_m == pytest.approx(1.2)
    assert changed.choke_height_m == pytest.approx(parameters.choke_height_m)


def test_trapped_yagi_exposes_the_trap_inset() -> None:
    from antennadesk.domain.antennas.trap_yagi import trap_yagi_parameters

    parameters = trap_yagi_parameters()
    dimensions = {item.key: item for item in managed_dimensions(parameters)}

    assert "trap_inset" in dimensions
    inset = dimensions["trap_inset"]
    assert inset.read(parameters) == pytest.approx(parameters.trap_inset_m)
    changed = inset.write(parameters, 0.25)
    assert isinstance(changed, type(parameters))
    assert changed.trap_inset_m == pytest.approx(0.25)


def test_yagi_and_moxon_have_no_primary_dimension() -> None:
    from antennadesk.domain.antennas.moxon import moxon_20m_wire
    from antennadesk.domain.antennas.yagi import nbs_five_element

    yagi = nbs_five_element(frequency_hz=14_100_000.0, height_m=10.0)
    moxon = moxon_20m_wire(frequency_hz=14_100_000.0, height_m=10.0)

    from antennadesk.domain.antennas.quagi import quagi_parameters

    quagi = quagi_parameters()
    assert managed_dimensions(yagi) == ()
    assert managed_dimensions(moxon) == ()
    assert managed_dimensions(quagi) == ()


def test_non_length_values_report_their_kind_and_write_back() -> None:
    parameters = InvertedVParameters(
        frequency_hz=7_100_000.0,
        leg_length_m=10.0,
        apex_height_m=10.0,
        included_angle_deg=120.0,
    )
    dimensions = {item.key: item for item in managed_dimensions(parameters)}

    angle = dimensions["included_angle"]
    assert angle.kind is ManagedValueKind.ANGLE
    assert angle.read(parameters) == pytest.approx(120.0)
    changed = angle.write(parameters, 90.0)
    assert isinstance(changed, InvertedVParameters)
    assert changed.included_angle_deg == pytest.approx(90.0)

    vertical = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=10.0,
        radial_count=4,
        radial_length_m=5.0,
        top_hat_enabled=True,
        top_hat_radius_m=0.5,
        top_hat_wire_count=4,
    )
    vertical_dimensions = {item.key: item for item in managed_dimensions(vertical)}
    count = vertical_dimensions["radial_count"]
    assert count.kind is ManagedValueKind.COUNT
    assert count.write(vertical, 5.4).radial_count == 5  # type: ignore[union-attr]


def test_vertical_droop_is_bounded_by_the_current_tip_clearance() -> None:
    parameters = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=10.0,
        base_height_m=3.0,
        radial_count=4,
        radial_length_m=5.0,
        radial_droop_deg=20.0,
    )
    dimensions = {item.key: item for item in managed_dimensions(parameters)}

    droop = dimensions["radial_droop"]
    assert droop.kind is ManagedValueKind.ANGLE
    assert droop.minimum == pytest.approx(0.0)
    assert droop.maximum == pytest.approx(parameters.max_radial_droop_deg)
    assert droop.read(parameters) == pytest.approx(20.0)
    changed = droop.write(parameters, 10.0)
    assert isinstance(changed, VerticalParameters)
    assert changed.radial_droop_deg == pytest.approx(10.0)


@pytest.mark.parametrize(
    ("parameter_type", "expected_keys"),
    [
        (
            FoldedDipoleParameters,
            ["primary", "height", "spacing", "transformer_ratio"],
        ),
        (LoopParameters, ["primary", "height", "transformer_ratio"]),
        (OCFDParameters, ["primary", "height", "feed_ratio", "transformer_ratio"]),
        (
            EndFedParameters,
            ["primary", "feed_height", "end_height", "transformer_ratio"],
        ),
        (BeverageParameters, ["primary", "height"]),
        (HexbeamParameters, ["primary", "height"]),
        (LoadedDipoleParameters, ["primary"]),
        (LogPeriodicParameters, ["primary", "height"]),
        (ScvParameters, ["primary", "vertical_height", "base_height"]),
        (
            BiquadParameters,
            ["primary", "base_height", "reflector_spacing", "transformer_ratio"],
        ),
        (TrapDipoleParameters, ["primary", "height"]),
        (
            PhasedVerticalParameters,
            ["primary", "spacing", "base_height", "radial_length", "radial_count"],
        ),
        (DisconeParameters, ["primary", "base_height"]),
        (QuadBeamParameters, ["primary", "transformer_ratio"]),
        (
            TrapYagiParameters,
            [
                "primary",
                "height",
                "reflector_spacing",
                "director_spacing",
                "trap_inset",
            ],
        ),
        (
            TransmissionLineDoubletParameters,
            ["primary", "height", "feed_height"],
        ),
        (ZeppParameters, ["primary", "spacing", "base_height"]),
    ],
)
def test_managed_dimensions_cover_each_family_branch(
    parameter_type: type,
    expected_keys: list[str],
) -> None:
    parameters = PARAMETER_FACTORIES[parameter_type]()

    assert [item.key for item in managed_dimensions(parameters)] == expected_keys


def test_managed_dimensions_omit_conditional_rows_when_disabled() -> None:
    biquad = replace(
        PARAMETER_FACTORIES[BiquadParameters](),  # type: ignore[type-abstract]
        reflector_enabled=False,
    )
    assert [item.key for item in managed_dimensions(biquad)] == [
        "primary",
        "base_height",
        "transformer_ratio",
    ]

    phased = replace(
        PARAMETER_FACTORIES[PhasedVerticalParameters](),  # type: ignore[type-abstract]
        radial_count=0,
        radial_length_m=0.0,
    )
    assert [item.key for item in managed_dimensions(phased)] == [
        "primary",
        "spacing",
        "base_height",
    ]

    trap_yagi = replace(
        PARAMETER_FACTORIES[TrapYagiParameters](),  # type: ignore[type-abstract]
        element_count=2,
        director_spacing_m=0.0,
    )
    assert [item.key for item in managed_dimensions(trap_yagi)] == [
        "primary",
        "height",
        "reflector_spacing",
        "trap_inset",
    ]


def test_field_dimension_reports_a_missing_field() -> None:
    dimension = _field_dimension("missing", "field.missing", "not_a_field", 0.0, 1.0)

    with pytest.raises(TypeError, match="has no length field"):
        dimension.read(_dipole())
