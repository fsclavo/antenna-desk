# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Phased two-element beam domain geometry, presets, and validation."""

from __future__ import annotations

import math

import pytest

from antennadesk.domain.antennas.design import (
    antenna_type_for,
    primary_dimension_m,
    with_primary_dimension,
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
from antennadesk.domain.antennas.footprint import (
    boom_length_m,
    rotation_center_m,
    turning_radius_m,
)
from antennadesk.domain.antennas.materials import ALUMINUM, COPPER
from antennadesk.domain.antennas.phased_beam import (
    ANTENNA_TYPE_PHASED_BEAM,
    PHASED_BEAM_FORWARD_WIRE_ID,
    PHASED_BEAM_REAR_WIRE_ID,
    PhasedBeamParameters,
    PhasedBeamPreset,
    PhasedBeamVariant,
    phased_beam_minimum_height_m,
    phased_beam_parameters,
)
from antennadesk.domain.antennas.polarization import Polarization
from antennadesk.domain.common import units
from antennadesk.domain.design.feed_balance import requires_current_balun
from antennadesk.domain.design.feed_connection import feed_connection_detail
from antennadesk.domain.environment.ground import GroundModel


def test_phased_beam_presets_match_the_dossier() -> None:
    zl = phased_beam_parameters(PhasedBeamPreset.ZL_SPECIAL_10M)
    wavelength = units.wavelength_m(28_500_000.0)

    assert zl.variant is PhasedBeamVariant.ZL_SPECIAL
    assert zl.frequency_hz == pytest.approx(28_500_000.0)
    assert zl.forward_length_m == pytest.approx(0.465 * wavelength)
    assert zl.rear_length_m == pytest.approx(0.506 * wavelength)
    assert zl.spacing_m == pytest.approx(0.125 * wavelength)
    assert zl.wire_radius_m == pytest.approx(0.25 * 0.0254)
    assert zl.phase_line_impedance_ohm == pytest.approx(35.0)
    assert zl.phase_line_velocity_factor == pytest.approx(0.66)
    assert zl.phase_line_length_m == pytest.approx(0.13 * wavelength)
    assert zl.phase_line_electrical_length_m == pytest.approx(0.13 * wavelength / 0.66)
    assert zl.reference_matching_line_length_m == pytest.approx(0.13 * wavelength)
    assert zl.template_name == "ZL Special"
    assert zl.is_zl_special is True
    assert zl.is_hb9cv is False

    cebik_hb = phased_beam_parameters(PhasedBeamPreset.HB9CV_10M)
    assert cebik_hb.variant is PhasedBeamVariant.HB9CV
    assert cebik_hb.frequency_hz == pytest.approx(28_500_000.0)
    assert cebik_hb.forward_length_m == pytest.approx(190.5 * 0.0254)
    assert cebik_hb.rear_length_m == pytest.approx(210.31 * 0.0254)
    assert cebik_hb.spacing_m == pytest.approx(51.77 * 0.0254)
    assert cebik_hb.wire_radius_m == pytest.approx(0.5 * 0.0254)
    assert cebik_hb.phase_line_impedance_ohm is None
    assert cebik_hb.ideal_source_amplitude_ratio == pytest.approx(0.92)
    assert cebik_hb.ideal_source_phase_deg == pytest.approx(-44.0)
    assert cebik_hb.reference_matching_line_length_m is None
    assert cebik_hb.template_name == "HB9CV"

    dk10 = phased_beam_parameters(PhasedBeamPreset.HB9CV_10M_DK7ZB)
    assert dk10.forward_length_m == pytest.approx(4.9)
    assert dk10.rear_length_m == pytest.approx(5.3)
    assert dk10.spacing_m == pytest.approx(1.33)
    assert dk10.wire_radius_m == pytest.approx(0.008)

    dk6 = phased_beam_parameters(PhasedBeamPreset.HB9CV_6M)
    assert dk6.frequency_hz == pytest.approx(50_000_000.0)
    assert dk6.forward_length_m == pytest.approx(2.77)
    assert dk6.rear_length_m == pytest.approx(3.0)
    assert dk6.spacing_m == pytest.approx(0.75)
    assert dk6.wire_radius_m == pytest.approx(0.008)

    dk2 = phased_beam_parameters(PhasedBeamPreset.HB9CV_2M)
    assert dk2.frequency_hz == pytest.approx(147_000_000.0)
    assert dk2.forward_length_m == pytest.approx(0.945)
    assert dk2.rear_length_m == pytest.approx(1.02)
    assert dk2.spacing_m == pytest.approx(0.26)
    assert dk2.wire_radius_m == pytest.approx(0.004)


def test_phased_beam_frequency_scaling_preserves_height_and_radius() -> None:
    original = phased_beam_parameters(PhasedBeamPreset.ZL_SPECIAL_10M, height_m=8.0)
    scaled = phased_beam_parameters(
        PhasedBeamPreset.ZL_SPECIAL_10M,
        frequency_hz=14_250_000.0,
        height_m=8.0,
    )

    ratio = 28.5 / 14.25
    assert scaled.frequency_hz == pytest.approx(14_250_000.0)
    assert scaled.forward_length_m == pytest.approx(original.forward_length_m * ratio)
    assert scaled.rear_length_m == pytest.approx(original.rear_length_m * ratio)
    assert scaled.spacing_m == pytest.approx(original.spacing_m * ratio)
    assert scaled.phase_line_length_m == pytest.approx(original.phase_line_length_m * ratio)
    assert scaled.height_m == pytest.approx(8.0)
    assert scaled.wire_radius_m == pytest.approx(original.wire_radius_m)
    assert scaled.phase_line_impedance_ohm == pytest.approx(original.phase_line_impedance_ohm)
    # The 0.13 lambda matching section scales with the wavelength too.
    assert scaled.reference_matching_line_length_m == pytest.approx(
        original.reference_matching_line_length_m * ratio
    )


def test_zl_special_geometry_phase_line_and_feed() -> None:
    parameters = phased_beam_parameters(
        PhasedBeamPreset.ZL_SPECIAL_10M,
        height_m=10.0,
        azimuth_deg=0.0,
    )
    model = parameters.to_antenna()
    by_id = {wire.id: wire for wire in model.wires}

    assert len(model.wires) == 2
    assert model.feed.wire_id == PHASED_BEAM_FORWARD_WIRE_ID
    assert model.feed.offset_m == pytest.approx(parameters.forward_length_m / 2.0)
    feed_point = model.feed_wire.point_at(model.feed.offset_m)
    assert feed_point.x_m == pytest.approx(parameters.spacing_m)
    assert feed_point.y_m == pytest.approx(0.0)
    assert feed_point.z_m == pytest.approx(10.0)

    rear = by_id[PHASED_BEAM_REAR_WIRE_ID]
    forward = by_id[PHASED_BEAM_FORWARD_WIRE_ID]
    assert rear.length_m == pytest.approx(parameters.rear_length_m)
    assert forward.length_m == pytest.approx(parameters.forward_length_m)
    assert rear.start.y_m == pytest.approx(-parameters.rear_length_m / 2.0)
    assert rear.start.z_m == pytest.approx(10.0)
    assert forward.start.x_m == pytest.approx(parameters.spacing_m)

    assert len(model.transmission_lines) == 1
    line = model.transmission_lines[0]
    assert line.start_wire_id == PHASED_BEAM_REAR_WIRE_ID
    assert line.end_wire_id == PHASED_BEAM_FORWARD_WIRE_ID
    assert line.start_offset_m == pytest.approx(parameters.rear_length_m / 2.0)
    assert line.end_offset_m == pytest.approx(parameters.forward_length_m / 2.0)
    assert line.characteristic_impedance_ohm == pytest.approx(35.0)
    assert line.velocity_factor == pytest.approx(0.66)
    assert line.length_m == pytest.approx(parameters.phase_line_length_m)
    assert line.phase_reversal is True
    assert model.sources == ()
    assert parameters.total_conductor_length_m == pytest.approx(
        parameters.forward_length_m + parameters.rear_length_m
    )
    assert parameters.feed_height_m == pytest.approx(10.0)
    assert parameters.boom_length_m == pytest.approx(parameters.spacing_m)


def test_zl_special_transmission_line_and_matching_section_reference() -> None:
    parameters = phased_beam_parameters(PhasedBeamPreset.ZL_SPECIAL_10M)
    source_impedance = complex(20.76, 5.70)
    matched = parameters.matching_line_input_impedance_ohm(source_impedance)

    assert matched is not None
    # Cebik step 4 reports 60.32 + j6.49 ohm at the source side of the same
    # 0.13 lambda, 35 ohm, VF 0.66 matching section.
    assert matched.real == pytest.approx(60.32, abs=0.05)
    assert matched.imag == pytest.approx(6.49, abs=0.05)

    hb = phased_beam_parameters(PhasedBeamPreset.HB9CV_10M)
    assert hb.matching_line_input_impedance_ohm(source_impedance) is None


def test_hb9cv_geometry_uses_ideal_rear_source_and_no_phase_line() -> None:
    parameters = phased_beam_parameters(PhasedBeamPreset.HB9CV_10M, height_m=10.0)
    model = parameters.to_antenna()
    by_id = {wire.id: wire for wire in model.wires}

    assert len(model.wires) == 2
    assert model.transmission_lines == ()
    assert model.feed.wire_id == PHASED_BEAM_FORWARD_WIRE_ID
    assert model.feed.offset_m == pytest.approx(parameters.forward_length_m / 2.0)
    assert len(model.sources) == 1
    source = model.sources[0]
    assert source.wire_id == PHASED_BEAM_REAR_WIRE_ID
    assert source.offset_m == pytest.approx(parameters.rear_length_m / 2.0)
    assert source.amplitude == pytest.approx(0.92)
    assert source.phase_deg == pytest.approx(316.0)
    # The rear wire is reversed in the HB9CV ideal-source convention.
    rear = by_id[PHASED_BEAM_REAR_WIRE_ID]
    assert rear.start.y_m > rear.end.y_m


def test_phased_beam_vertical_polarization_rotates_elements_and_feed() -> None:
    parameters = phased_beam_parameters(
        PhasedBeamPreset.ZL_SPECIAL_10M,
        height_m=10.0,
        azimuth_deg=90.0,
        polarization=Polarization.VERTICAL,
        material=COPPER,
    )
    model = parameters.to_antenna()
    forward = next(wire for wire in model.wires if wire.id == PHASED_BEAM_FORWARD_WIRE_ID)
    rear = next(wire for wire in model.wires if wire.id == PHASED_BEAM_REAR_WIRE_ID)

    # Boom rotates along +Y. Vertical elements run in Z centered at height_m.
    assert forward.start.x_m == pytest.approx(0.0)
    assert forward.end.x_m == pytest.approx(0.0)
    assert forward.start.y_m == pytest.approx(parameters.spacing_m)
    assert forward.end.y_m == pytest.approx(parameters.spacing_m)
    assert forward.start.z_m == pytest.approx(10.0 - parameters.forward_length_m / 2.0)
    assert forward.end.z_m == pytest.approx(10.0 + parameters.forward_length_m / 2.0)
    assert rear.start.y_m == pytest.approx(0.0)
    assert forward.material == COPPER
    assert parameters.lowest_point_m == pytest.approx(10.0 - parameters.rear_length_m / 2.0)
    assert parameters.top_height_m == pytest.approx(10.0 + parameters.rear_length_m / 2.0)


def test_phased_beam_minimum_height_uses_vertical_extent() -> None:
    horizontal = phased_beam_minimum_height_m(PhasedBeamPreset.ZL_SPECIAL_10M)
    vertical = phased_beam_minimum_height_m(
        PhasedBeamPreset.ZL_SPECIAL_10M,
        polarization=Polarization.VERTICAL,
    )
    reference = phased_beam_parameters(PhasedBeamPreset.ZL_SPECIAL_10M)
    assert horizontal == pytest.approx(0.0)
    assert vertical == pytest.approx(max(reference.forward_length_m, reference.rear_length_m) / 2.0)


def test_phased_beam_identity_has_no_single_primary_dimension() -> None:
    parameters = phased_beam_parameters()

    assert ANTENNA_TYPE_PHASED_BEAM == "phased_beam"
    assert antenna_type_for(parameters) == "phased_beam"
    assert antenna_family(parameters) is AntennaFamily.YAGI
    assert antenna_template_id(parameters) == "zl_special"
    assert antenna_template_id(phased_beam_parameters(PhasedBeamPreset.HB9CV_10M)) == "hb9cv"
    with pytest.raises(TypeError, match="no single primary dimension"):
        primary_dimension_m(parameters)
    with pytest.raises(TypeError, match="no single primary dimension"):
        with_primary_dimension(parameters, 1.0)
    assert parameters.material is ALUMINUM
    assert parameters.ground == GroundModel.free_space()


def test_phased_beam_footprint_uses_the_boom_midpoint() -> None:
    parameters = phased_beam_parameters(
        PhasedBeamPreset.ZL_SPECIAL_10M,
        height_m=10.0,
        azimuth_deg=90.0,
    )
    model = parameters.to_antenna()
    center_x, center_y = rotation_center_m(parameters, model)
    assert boom_length_m(parameters) == pytest.approx(parameters.spacing_m)
    assert center_x == pytest.approx(0.0)
    assert center_y == pytest.approx(parameters.spacing_m / 2.0)
    radius = turning_radius_m(parameters, model)
    expected = math.hypot(parameters.spacing_m / 2.0, parameters.rear_length_m / 2.0)
    assert radius == pytest.approx(expected)


def test_phased_beam_validation_rejects_invalid_geometry() -> None:
    base = phased_beam_parameters()
    with pytest.raises(ValueError, match="ZL Special requires phase_line_impedance_ohm"):
        PhasedBeamParameters(
            variant=PhasedBeamVariant.ZL_SPECIAL,
            frequency_hz=base.frequency_hz,
            forward_length_m=base.forward_length_m,
            rear_length_m=base.rear_length_m,
            spacing_m=base.spacing_m,
            wire_radius_m=base.wire_radius_m,
            height_m=base.height_m,
            phase_line_impedance_ohm=None,
            phase_line_velocity_factor=0.66,
            phase_line_length_m=base.phase_line_length_m,
        )
    with pytest.raises(ValueError, match="must be at least spacing_m"):
        PhasedBeamParameters(
            variant=PhasedBeamVariant.ZL_SPECIAL,
            frequency_hz=base.frequency_hz,
            forward_length_m=base.forward_length_m,
            rear_length_m=base.rear_length_m,
            spacing_m=base.spacing_m,
            wire_radius_m=base.wire_radius_m,
            height_m=base.height_m,
            phase_line_impedance_ohm=35.0,
            phase_line_velocity_factor=0.66,
            phase_line_length_m=base.spacing_m / 2.0,
        )
    with pytest.raises(ValueError, match="HB9CV phase-line fields are not modeled"):
        PhasedBeamParameters(
            variant=PhasedBeamVariant.HB9CV,
            frequency_hz=28_500_000.0,
            forward_length_m=base.forward_length_m,
            rear_length_m=base.rear_length_m,
            spacing_m=base.spacing_m,
            wire_radius_m=base.wire_radius_m,
            height_m=base.height_m,
            phase_line_impedance_ohm=35.0,
            phase_line_velocity_factor=0.66,
            phase_line_length_m=base.phase_line_length_m,
        )
    with pytest.raises(ValueError, match="must exceed the conductor diameter"):
        PhasedBeamParameters(
            variant=PhasedBeamVariant.ZL_SPECIAL,
            frequency_hz=base.frequency_hz,
            forward_length_m=base.wire_radius_m,
            rear_length_m=base.rear_length_m,
            spacing_m=base.spacing_m,
            wire_radius_m=base.wire_radius_m,
            height_m=base.height_m,
            phase_line_impedance_ohm=35.0,
            phase_line_velocity_factor=0.66,
            phase_line_length_m=base.phase_line_length_m,
        )
    with pytest.raises(ValueError, match="spacing must exceed the conductor diameter"):
        PhasedBeamParameters(
            variant=PhasedBeamVariant.ZL_SPECIAL,
            frequency_hz=base.frequency_hz,
            forward_length_m=base.forward_length_m,
            rear_length_m=base.rear_length_m,
            spacing_m=base.wire_radius_m,
            wire_radius_m=base.wire_radius_m,
            height_m=base.height_m,
            phase_line_impedance_ohm=35.0,
            phase_line_velocity_factor=0.66,
            phase_line_length_m=base.phase_line_length_m,
        )
    with pytest.raises(ValueError, match="extend below ground"):
        phased_beam_parameters(height_m=0.1, polarization=Polarization.VERTICAL)
    with pytest.raises(ValueError, match="must not exceed 1"):
        PhasedBeamParameters(
            variant=PhasedBeamVariant.ZL_SPECIAL,
            frequency_hz=base.frequency_hz,
            forward_length_m=base.forward_length_m,
            rear_length_m=base.rear_length_m,
            spacing_m=base.spacing_m,
            wire_radius_m=base.wire_radius_m,
            height_m=base.height_m,
            phase_line_impedance_ohm=35.0,
            phase_line_velocity_factor=1.2,
            phase_line_length_m=base.phase_line_length_m,
        )


def test_phased_beam_presets_cover_all_published_variants_and_defaults() -> None:
    assert set(PhasedBeamPreset) == {
        PhasedBeamPreset.ZL_SPECIAL_10M,
        PhasedBeamPreset.HB9CV_10M,
        PhasedBeamPreset.HB9CV_10M_DK7ZB,
        PhasedBeamPreset.HB9CV_6M,
        PhasedBeamPreset.HB9CV_2M,
    }
    parameters = phased_beam_parameters()
    assert parameters.variant is PhasedBeamVariant.ZL_SPECIAL
    assert parameters.polarization is Polarization.HORIZONTAL
    assert parameters.azimuth_deg == pytest.approx(0.0)
    assert parameters.height_m == pytest.approx(10.0)


def test_phased_beam_feed_connection_classification() -> None:
    zl = phased_beam_parameters(PhasedBeamPreset.ZL_SPECIAL_10M)
    detail = feed_connection_detail(zl, zl.to_antenna())
    assert detail.topology is FeedTopology.CENTER_FED_DIPOLE
    assert detail.interface is FeedInterface.DIRECT_COAX
    assert detail.balance is FeedBalance.BALANCED
    assert requires_current_balun(zl) is True
    assert any("matching section" in text for text in detail.not_modeled)

    hb = phased_beam_parameters(PhasedBeamPreset.HB9CV_10M)
    hb_detail = feed_connection_detail(hb, hb.to_antenna())
    assert hb_detail.topology is FeedTopology.MULTI_PORT
    assert hb_detail.interface is FeedInterface.MULTI_PORT
    assert hb_detail.balance is FeedBalance.UNBALANCED
    assert requires_current_balun(hb) is False
    assert hb_detail.match_hardware is not None
    assert "gamma/Tee" in hb_detail.match_hardware
    assert any("gamma/Tee" in text for text in hb_detail.not_modeled)
