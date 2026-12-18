# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Dual-polarization Yagi domain tests."""

from __future__ import annotations

import math
from dataclasses import replace

import pytest

from antennadesk.domain.antennas.dual_polarization_yagi import (
    DUAL_POLARIZATION_DEFAULT_SPACING_FACTOR,
    DUAL_POLARIZATION_MAX_SPACING_FACTOR,
    DUAL_POLARIZATION_MIN_SPACING_FACTOR,
    DualPolarizationFeed,
    DualPolarizationFeedMode,
    DualPolarizationMode,
    DualPolarizationYagiParameters,
    dual_polarization_yagi_parameters,
)
from antennadesk.domain.antennas.matching_network import PiNetwork
from antennadesk.domain.antennas.polarization import Polarization
from antennadesk.domain.antennas.yagi import YagiMatchType

FREQUENCY_HZ = 145_000_000.0


def test_factory_uses_the_dp1_default_spacing_and_horizontal_base() -> None:
    parameters = dual_polarization_yagi_parameters(frequency_hz=FREQUENCY_HZ, height_m=12.0)

    assert parameters.mode is DualPolarizationMode.H
    assert parameters.yagi.polarization is Polarization.HORIZONTAL
    assert parameters.spacing_m == pytest.approx(
        DUAL_POLARIZATION_DEFAULT_SPACING_FACTOR * parameters.wavelength_m
    )
    assert parameters.boom_envelope_m == pytest.approx(
        parameters.boom_length_m + parameters.spacing_m
    )
    assert parameters.lowest_tip_m > 0.0
    assert parameters.highest_tip_m > parameters.height_m


def test_h_mode_drives_horizontal_and_leaves_vertical_open() -> None:
    parameters = dual_polarization_yagi_parameters(frequency_hz=FREQUENCY_HZ, height_m=12.0)

    antenna = parameters.to_antenna()

    assert antenna.feed.wire_id == "H-element-2"
    assert antenna.sources == ()
    assert "H-element-2" in {wire.id for wire in antenna.wires}
    assert "V-element-2-left" in {wire.id for wire in antenna.wires}
    assert "V-element-2-right" in {wire.id for wire in antenna.wires}
    assert "V-element-2" not in {wire.id for wire in antenna.wires}
    assert len(antenna.wires) == 11


def test_v_mode_drives_vertical_and_leaves_horizontal_open() -> None:
    parameters = dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.V,
    )

    antenna = parameters.to_antenna()

    assert antenna.feed.wire_id == "V-element-2"
    assert antenna.sources == ()
    assert "V-element-2" in {wire.id for wire in antenna.wires}
    assert "H-element-2-left" in {wire.id for wire in antenna.wires}
    assert "H-element-2-right" in {wire.id for wire in antenna.wires}
    assert "H-element-2" not in {wire.id for wire in antenna.wires}


@pytest.mark.parametrize(
    ("mode", "expected_phase_deg", "expected_source_phase_deg"),
    [
        (DualPolarizationMode.LHCP, 90.0, 90.0),
        (DualPolarizationMode.RHCP, -90.0, 270.0),
    ],
)
def test_cp_modes_drive_both_copies_with_the_expected_sense(
    mode: DualPolarizationMode,
    expected_phase_deg: float,
    expected_source_phase_deg: float,
) -> None:
    parameters = dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=mode,
    )

    antenna = parameters.to_antenna()

    assert parameters.is_circular is True
    assert parameters.vertical_phase_deg == pytest.approx(expected_phase_deg)
    assert antenna.feed.wire_id == "H-element-2"
    assert len(antenna.sources) == 1
    assert antenna.sources[0].wire_id == "V-element-2"
    assert antenna.sources[0].phase_deg == pytest.approx(expected_source_phase_deg)
    assert len(antenna.wires) == 10


def test_custom_mode_keeps_amplitude_and_phase() -> None:
    parameters = dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.CUSTOM,
        custom_amplitude=0.7,
        custom_phase_deg=45.0,
    )

    antenna = parameters.to_antenna()

    assert parameters.vertical_amplitude == pytest.approx(0.7)
    assert parameters.vertical_phase_deg == pytest.approx(45.0)
    assert antenna.sources[0].amplitude == pytest.approx(0.7)
    assert antenna.sources[0].phase_deg == pytest.approx(45.0)


def test_copies_are_identical_and_separated_by_the_declared_spacing() -> None:
    parameters = dual_polarization_yagi_parameters(frequency_hz=FREQUENCY_HZ, height_m=12.0)
    antenna = parameters.to_antenna()
    horizontal = [wire for wire in antenna.wires if wire.id.startswith("H-element-1")]
    vertical = [wire for wire in antenna.wires if wire.id.startswith("V-element-1")]

    assert len(horizontal) == 1
    assert len(vertical) == 1
    assert horizontal[0].length_m == pytest.approx(vertical[0].length_m)
    assert vertical[0].start.x_m - horizontal[0].start.x_m == pytest.approx(parameters.spacing_m)
    assert horizontal[0].start.z_m == pytest.approx(parameters.height_m)
    assert vertical[0].start.y_m == pytest.approx(0.0)
    assert vertical[0].start.z_m == pytest.approx(
        parameters.height_m - horizontal[0].length_m / 2.0
    )


def test_hybrid_feed_requires_a_cp_mode() -> None:
    for mode in (DualPolarizationMode.H, DualPolarizationMode.V, DualPolarizationMode.CUSTOM):
        with pytest.raises(ValueError, match="RHCP or LHCP"):
            dual_polarization_yagi_parameters(
                frequency_hz=FREQUENCY_HZ,
                height_m=12.0,
                mode=mode,
                feed=DualPolarizationFeed(mode=DualPolarizationFeedMode.BRANCH_LINE_HYBRID),
            )


def test_hybrid_feed_uses_the_two_port_model_and_declared_design_frequency() -> None:
    parameters = dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
        feed=DualPolarizationFeed(
            mode=DualPolarizationFeedMode.BRANCH_LINE_HYBRID,
            design_frequency_hz=146_000_000.0,
            characteristic_impedance_ohm=50.0,
            branch_loss_db_per_100m=0.2,
            branch_velocity_factor=0.95,
            feed_line_lengths_m=(0.5, 0.75),
            feed_line_velocity_factor=0.8,
            feed_line_loss_db_per_100m=1.5,
            level_matching_networks=(PiNetwork(series_inductance_h=1e-6), None),
            level_transformer_ratios=(1.0, 1.5),
        ),
    )

    antenna = parameters.to_antenna()

    assert parameters.uses_hybrid_feed
    assert parameters.hybrid_design_frequency_hz == pytest.approx(146_000_000.0)
    assert parameters.hybrid_arm_length_m == pytest.approx(
        299_792_458.0 / 146_000_000.0 / 4.0 * 0.95
    )
    assert parameters.hybrid_series_impedance_ohm == pytest.approx(50.0 / math.sqrt(2.0))
    assert parameters.hybrid_shunt_impedance_ohm == pytest.approx(50.0)
    assert parameters.feed.matching_network_for_port(0) is not None
    assert parameters.feed.matching_network_for_port(1) is None
    assert parameters.feed.transformer_ratio_for_port(0) == pytest.approx(1.0)
    assert parameters.feed.transformer_ratio_for_port(1) == pytest.approx(1.5)
    assert parameters.feed.isolated_load_for(50.0) == pytest.approx(50.0)
    assert antenna.feed.wire_id == "H-element-2"
    assert antenna.sources[0].wire_id == "V-element-2"
    assert antenna.name == parameters.template_name


def test_hybrid_feed_defaults_the_design_frequency_to_the_antenna() -> None:
    parameters = dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.RHCP,
        feed=DualPolarizationFeed(mode=DualPolarizationFeedMode.BRANCH_LINE_HYBRID),
    )

    assert parameters.hybrid_design_frequency_hz == pytest.approx(FREQUENCY_HZ)


@pytest.mark.parametrize(
    "values",
    [
        {"feed_line_lengths_m": (0.5,)},
        {"feed_line_lengths_m": (0.5, -0.1)},
        {"level_matching_networks": (PiNetwork(series_inductance_h=1e-6),)},
        {"level_transformer_ratios": (1.0,)},
        {"level_transformer_ratios": (1.0, 0.0)},
        {"branch_velocity_factor": 1.1},
        {"feed_line_velocity_factor": 0.0},
        {"isolated_load_ohm": -1.0},
        {"branch_length_tolerance_pct": -1.0},
        {"branch_impedance_tolerance_pct": 100.0},
    ],
)
def test_hybrid_feed_rejects_invalid_values(values: dict[str, object]) -> None:
    with pytest.raises(ValueError):
        DualPolarizationFeed(**values)


def test_two_port_builder_keeps_both_driven_elements_continuous() -> None:
    for mode in DualPolarizationMode:
        parameters = dual_polarization_yagi_parameters(
            frequency_hz=FREQUENCY_HZ,
            height_m=12.0,
            mode=mode,
        )

        antenna = parameters.to_two_port_antenna()

        assert antenna.feed.wire_id == "H-element-2"
        assert len(antenna.sources) == 1
        assert antenna.sources[0].wire_id == "V-element-2"
        assert "H-element-2" in {wire.id for wire in antenna.wires}
        assert "V-element-2" in {wire.id for wire in antenna.wires}
        assert len(antenna.wires) == 10


def test_spacing_bounds_are_enforced() -> None:
    wavelength = 299_792_458.0 / FREQUENCY_HZ
    with pytest.raises(ValueError, match="at least"):
        dual_polarization_yagi_parameters(
            frequency_hz=FREQUENCY_HZ,
            height_m=12.0,
            spacing_m=DUAL_POLARIZATION_MIN_SPACING_FACTOR * wavelength / 2.0,
        )
    with pytest.raises(ValueError, match="at most"):
        dual_polarization_yagi_parameters(
            frequency_hz=FREQUENCY_HZ,
            height_m=12.0,
            spacing_m=DUAL_POLARIZATION_MAX_SPACING_FACTOR * wavelength * 2.0,
        )


def test_base_geometry_restrictions_are_enforced() -> None:
    parameters = dual_polarization_yagi_parameters(frequency_hz=FREQUENCY_HZ, height_m=12.0)
    with pytest.raises(ValueError, match="horizontal"):
        DualPolarizationYagiParameters(
            yagi=replace(parameters.yagi, polarization=Polarization.VERTICAL),
            spacing_m=parameters.spacing_m,
        )
    with pytest.raises(ValueError, match="straight driven"):
        DualPolarizationYagiParameters(
            yagi=replace(parameters.yagi, driven_folded=True),
            spacing_m=parameters.spacing_m,
        )
    with pytest.raises(ValueError, match="beta/hairpin"):
        DualPolarizationYagiParameters(
            yagi=replace(parameters.yagi, match_type=YagiMatchType.BETA_HAIRPIN),
            spacing_m=parameters.spacing_m,
        )
    with pytest.raises(ValueError, match="gamma"):
        DualPolarizationYagiParameters(
            yagi=replace(parameters.yagi, match_type=YagiMatchType.GAMMA),
            spacing_m=parameters.spacing_m,
        )
    with pytest.raises(ValueError, match="tapered"):
        DualPolarizationYagiParameters(
            yagi=replace(parameters.yagi, taper_tip_length_m=0.01, taper_tip_radius_m=0.001),
            spacing_m=parameters.spacing_m,
        )
    with pytest.raises(ValueError, match="transformer"):
        DualPolarizationYagiParameters(
            yagi=replace(parameters.yagi, transformer_ratio=2.0),
            spacing_m=parameters.spacing_m,
        )


def test_ground_clearance_uses_the_vertical_copy() -> None:
    with pytest.raises(ValueError, match="below ground"):
        dual_polarization_yagi_parameters(frequency_hz=FREQUENCY_HZ, height_m=0.5)
