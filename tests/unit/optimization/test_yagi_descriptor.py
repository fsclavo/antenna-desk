# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Shape constraints for the Yagi optimizer descriptor."""

from __future__ import annotations

from dataclasses import replace

import pytest

from antennadesk.domain.antennas.yagi import (
    YagiElement,
    YagiMatchType,
    YagiParameters,
    nbs_five_element,
)
from antennadesk.domain.common.units import wavelength_m
from antennadesk.domain.design.yagi_reference import dl6wu_elements
from antennadesk.domain.optimization.families.yagi import yagi_descriptor

FREQUENCY_HZ = 14_100_000.0


def _dl6wu_yagi(
    count: int = 5,
    *,
    frequency_hz: float = FREQUENCY_HZ,
    radius_m: float = 0.001,
) -> YagiParameters:
    wavelength = wavelength_m(frequency_hz)
    return YagiParameters(
        frequency_hz=frequency_hz,
        elements=tuple(
            YagiElement(
                position_m=spacing * wavelength,
                length_m=length * wavelength,
                radius_m=radius_m,
            )
            for length, spacing in dl6wu_elements(count)
        ),
        height_m=12.0,
        driven_index=1,
    )


def _scaled_dl6wu_radius(frequency_hz: float) -> float:
    # The reference table uses a 4 mm element diameter at 432 MHz. Scale it
    # with frequency, with a 0.2 mm radius floor for thin-wire modelling.
    return max(0.0002, 0.002 * 432_000_000.0 / frequency_hz)


def _cebik_gamma() -> YagiParameters:
    inch_m = 0.0254
    return YagiParameters(
        frequency_hz=28_000_000.0,
        elements=(
            YagiElement(
                position_m=0.0,
                length_m=211.9 * inch_m,
                radius_m=0.25 * inch_m,
            ),
            YagiElement(
                position_m=50.58 * inch_m,
                length_m=190.7 * inch_m,
                radius_m=0.25 * inch_m,
            ),
        ),
        height_m=0.0,
        driven_index=1,
        match_type=YagiMatchType.GAMMA,
        match_length_m=18.47 * inch_m,
        match_spacing_m=4.0 * inch_m,
        match_rod_diameter_m=0.375 * inch_m,
        match_capacitance_f=37.15e-12,
    )


def test_yagi_gamma_descriptor_exposes_bounded_match_variables() -> None:
    parameters = _cebik_gamma()
    descriptor = yagi_descriptor(parameters)
    variables = {variable.name: variable for variable in descriptor.variables}
    driven = parameters.elements[parameters.driven_index]

    assert descriptor.context_note_key == "optimize.context.yagi_gamma"
    assert {
        "match_length_m",
        "match_spacing_m",
        "match_rod_diameter_m",
        "match_capacitance_f",
    } <= set(variables)
    assert descriptor.validate(descriptor.initial_values) == ()
    assert descriptor.build_parameters(descriptor.initial_values) == parameters

    rod_length = variables["match_length_m"]
    spacing = variables["match_spacing_m"]
    rod_diameter = variables["match_rod_diameter_m"]
    capacitance = variables["match_capacitance_f"]
    assert rod_length.label_key == "yagi.gamma_rod_length"
    assert spacing.label_key == "yagi.gamma_spacing"
    assert rod_diameter.label_key == "yagi.match_rod_diameter"
    assert capacitance.label_key == "yagi.match_capacitance"
    assert {rod_length.group, spacing.group, rod_diameter.group, capacitance.group} == {
        "optimize.group.feed"
    }
    assert rod_length.minimum == pytest.approx(parameters.match_length_m * 0.75)
    assert rod_length.maximum == pytest.approx(parameters.match_length_m * 1.25)
    minimum_spacing = driven.radius_m + parameters.match_rod_diameter_m / 2.0
    assert spacing.minimum == pytest.approx(max(minimum_spacing, parameters.match_spacing_m * 0.7))
    assert spacing.maximum == pytest.approx(parameters.match_spacing_m * 1.3)
    assert rod_diameter.minimum == pytest.approx(parameters.match_rod_diameter_m * 0.75)
    assert rod_diameter.maximum == pytest.approx(parameters.match_rod_diameter_m * 1.25)
    assert capacitance.minimum == pytest.approx(parameters.match_capacitance_f * 0.5)
    assert capacitance.maximum == pytest.approx(parameters.match_capacitance_f * 1.5)
    assert capacitance.unit == "F"
    for variable in (rod_length, spacing, rod_diameter, capacitance):
        current = descriptor.initial_values[variable.name]
        assert variable.minimum <= current <= variable.maximum
        assert 0.0 < variable.step <= variable.maximum - variable.minimum


def test_yagi_gamma_descriptor_rejects_invalid_gamma_candidates() -> None:
    parameters = _cebik_gamma()
    descriptor = yagi_descriptor(parameters)
    driven = parameters.elements[parameters.driven_index]

    too_long = dict(descriptor.initial_values)
    too_long["match_length_m"] = too_long[f"length_{parameters.driven_index}"] / 2.0
    assert any(
        violation.message_key == "optimize.constraint.gamma_rod_length"
        for violation in descriptor.validate(too_long)
    )

    too_close = dict(descriptor.initial_values)
    too_close["match_spacing_m"] = driven.radius_m + too_close["match_rod_diameter_m"] / 2.0
    assert any(
        violation.message_key == "optimize.constraint.gamma_spacing"
        for violation in descriptor.validate(too_close)
    )

    zero_capacitance = dict(descriptor.initial_values)
    zero_capacitance["match_capacitance_f"] = 0.0
    assert any(
        violation.message_key == "optimize.constraint.gamma_capacitance"
        for violation in descriptor.validate(zero_capacitance)
    )

    zero_diameter = dict(descriptor.initial_values)
    zero_diameter["match_rod_diameter_m"] = 0.0
    assert any(
        violation.message_key == "optimize.constraint.positive"
        for violation in descriptor.validate(zero_diameter)
    )

    zero_length = dict(descriptor.initial_values)
    zero_length["match_length_m"] = 0.0
    assert any(
        violation.message_key == "optimize.constraint.positive"
        for violation in descriptor.validate(zero_length)
    )


def test_yagi_gamma_descriptor_keeps_tiny_valid_values_inside_numeric_floors() -> None:
    from antennadesk.domain.optimization.variables import variable_bound_issue

    parameters = YagiParameters(
        frequency_hz=50_100_000.0,
        elements=(
            YagiElement(position_m=0.0, length_m=1.0, radius_m=0.001),
            YagiElement(position_m=0.5, length_m=1.0, radius_m=0.001),
        ),
        height_m=2.0,
        driven_index=1,
        match_type=YagiMatchType.GAMMA,
        match_length_m=1e-8,
        match_spacing_m=0.002,
        match_rod_diameter_m=1e-9,
        match_capacitance_f=1e-20,
    )
    descriptor = yagi_descriptor(parameters)

    assert descriptor.validate(descriptor.initial_values) == ()
    assert descriptor.bound_issue() is None
    for variable in descriptor.variables:
        value = descriptor.initial_values[variable.name]
        assert variable.minimum <= value <= variable.maximum, variable.name
        assert variable_bound_issue(variable, value) is None, variable.name


def test_yagi_gamma_descriptor_rejects_a_guy_wire_collision() -> None:
    from antennadesk.domain.antennas.polarization import Polarization

    parameters = YagiParameters(
        frequency_hz=50_100_000.0,
        elements=(
            YagiElement(position_m=0.0, length_m=0.02, radius_m=0.001),
            YagiElement(position_m=0.5, length_m=0.18, radius_m=0.001),
        ),
        height_m=10.0,
        driven_index=1,
        polarization=Polarization.VERTICAL,
        match_type=YagiMatchType.GAMMA,
        match_length_m=0.05,
        match_spacing_m=0.02,
        match_rod_diameter_m=0.002,
        match_capacitance_f=40e-12,
        mast_diameter_m=0.05,
        mast_offset_m=0.1,
        guy_count=2,
        guy_anchor_radius_m=60.0,
        guy_diameter_m=0.003,
    )
    descriptor = yagi_descriptor(parameters)
    assert descriptor.validate(descriptor.initial_values) == ()

    colliding = dict(descriptor.initial_values)
    colliding["length_1"] = descriptor.initial_values["length_1"] * 1.12
    violations = descriptor.validate(colliding)

    assert any(
        item.name == "match_spacing_m" and item.message_key == "optimize.constraint.gamma_collision"
        for item in violations
    )
    with pytest.raises(ValueError, match="collides with a mast or guy wire"):
        descriptor.build_parameters(colliding)

    invalid_rod = dict(descriptor.initial_values)
    invalid_rod["match_length_m"] = descriptor.initial_values["length_1"] / 2.0
    invalid_violations = descriptor.validate(invalid_rod)
    assert any(
        item.message_key == "optimize.constraint.gamma_rod_length" for item in invalid_violations
    )
    assert not any(
        item.message_key == "optimize.constraint.gamma_collision" for item in invalid_violations
    )


def test_yagi_gamma_variables_stay_relative_at_5_8_ghz() -> None:
    frequency_hz = 5_800_000_000.0
    radius = _scaled_dl6wu_radius(frequency_hz)
    base = _dl6wu_yagi(5, frequency_hz=frequency_hz, radius_m=radius)
    driven = base.elements[base.driven_index]
    rod_diameter = min(0.01, 0.004 * wavelength_m(frequency_hz))
    parameters = replace(
        base,
        match_type=YagiMatchType.GAMMA,
        match_length_m=driven.length_m / 4.0,
        match_spacing_m=2.0 * (driven.radius_m + rod_diameter / 2.0),
        match_rod_diameter_m=rod_diameter,
        match_capacitance_f=20e-12,
    )

    descriptor = yagi_descriptor(parameters)

    assert descriptor.validate(descriptor.initial_values) == ()
    assert descriptor.build_parameters(descriptor.initial_values) == parameters
    for variable in descriptor.variables:
        value = descriptor.initial_values[variable.name]
        assert variable.minimum <= value <= variable.maximum, variable.name
        assert variable.maximum > variable.minimum, variable.name
        assert 0.0 < variable.step <= variable.maximum - variable.minimum, variable.name


def test_dl6wu_starting_taper_is_feasible() -> None:
    descriptor = yagi_descriptor(_dl6wu_yagi())

    assert descriptor.validate(descriptor.initial_values) == ()
    built = descriptor.build_parameters(descriptor.initial_values)
    assert isinstance(built, YagiParameters)
    assert len(built.elements) == 5


def test_director_length_inversion_is_rejected() -> None:
    descriptor = yagi_descriptor(_dl6wu_yagi())
    values = dict(descriptor.initial_values)
    values["length_3"] = values["length_2"] * 1.02

    violations = descriptor.validate(values)

    assert any(
        violation.message_key == "optimize.constraint.director_length_taper"
        for violation in violations
    )


def test_director_length_jump_is_rejected() -> None:
    descriptor = yagi_descriptor(_dl6wu_yagi())
    values = dict(descriptor.initial_values)
    values["length_3"] = values["length_2"] * 0.90

    violations = descriptor.validate(values)

    assert any(
        violation.message_key == "optimize.constraint.director_length_taper"
        for violation in violations
    )


def test_first_director_longer_than_driven_is_rejected() -> None:
    descriptor = yagi_descriptor(_dl6wu_yagi())
    values = dict(descriptor.initial_values)
    values["length_2"] = values["length_1"] * 1.02

    violations = descriptor.validate(values)

    assert any(
        violation.message_key == "optimize.constraint.director_length_taper"
        for violation in violations
    )


def test_director_gap_inversion_is_rejected() -> None:
    descriptor = yagi_descriptor(_dl6wu_yagi())
    values = dict(descriptor.initial_values)
    values["gap_3"] = values["gap_2"] * 0.5

    violations = descriptor.validate(values)

    assert any(
        violation.message_key == "optimize.constraint.director_gap_taper"
        for violation in violations
    )


def test_nbs_non_monotonic_start_is_preserved_but_not_amplified() -> None:
    parameters = nbs_five_element(frequency_hz=FREQUENCY_HZ, height_m=12.0)
    descriptor = yagi_descriptor(parameters)

    assert descriptor.validate(descriptor.initial_values) == ()

    values = dict(descriptor.initial_values)
    values["length_4"] = values["length_3"] * 1.10

    violations = descriptor.validate(values)

    assert any(
        violation.message_key == "optimize.constraint.director_length_taper"
        for violation in violations
    )


def test_nbs_uniform_gap_trend_is_preserved() -> None:
    parameters = nbs_five_element(frequency_hz=FREQUENCY_HZ, height_m=12.0)
    descriptor = yagi_descriptor(parameters)
    values = dict(descriptor.initial_values)
    values["gap_3"] = values["gap_2"] * 1.20

    violations = descriptor.validate(values)

    assert any(
        violation.message_key == "optimize.constraint.director_gap_taper"
        for violation in violations
    )


def test_dl6wu_first_director_gap_trend_is_preserved() -> None:
    descriptor = yagi_descriptor(_dl6wu_yagi())
    values = dict(descriptor.initial_values)
    values["gap_2"] = values["gap_1"] * 1.20

    violations = descriptor.validate(values)

    assert any(
        violation.message_key == "optimize.constraint.director_gap_taper"
        for violation in violations
    )


@pytest.mark.parametrize("frequency_hz", [1_500_000_000.0, 2_400_000_000.0, 5_800_000_000.0])
@pytest.mark.parametrize("count", [5, 10, 15, 20, 32])
def test_dl6wu_high_frequency_start_is_in_bounds(
    count: int,
    frequency_hz: float,
) -> None:
    radius = _scaled_dl6wu_radius(frequency_hz)
    parameters = _dl6wu_yagi(count, frequency_hz=frequency_hz, radius_m=radius)
    descriptor = yagi_descriptor(parameters)

    assert descriptor.validate(descriptor.initial_values) == ()
    for variable in descriptor.variables:
        value = descriptor.initial_values[variable.name]
        assert variable.minimum <= value <= variable.maximum, variable.name
        span = variable.maximum - variable.minimum
        assert variable.step <= span, variable.name
        if variable.name.startswith("length_"):
            assert variable.minimum == pytest.approx(value * 0.88)
            assert variable.maximum == pytest.approx(value * 1.12)
            assert variable.step == pytest.approx(span / 100.0)

    rebuilt = descriptor.build_parameters(descriptor.initial_values)
    assert len(rebuilt.elements) == count
    for original, changed in zip(parameters.elements, rebuilt.elements, strict=True):
        assert changed.length_m == pytest.approx(original.length_m, rel=1e-12)
        assert changed.position_m == pytest.approx(original.position_m, abs=1e-12)


def test_folded_and_hairpin_yagi_variables_are_relative_at_5_8_ghz() -> None:
    frequency_hz = 5_800_000_000.0
    radius = _scaled_dl6wu_radius(frequency_hz)
    base = _dl6wu_yagi(5, frequency_hz=frequency_hz, radius_m=radius)

    folded = yagi_descriptor(
        replace(
            base,
            driven_folded=True,
            driven_fold_spacing_m=4.0 * radius,
            transformer_ratio=4.0,
        )
    )
    assert folded.validate(folded.initial_values) == ()
    fold_variable = next(
        variable for variable in folded.variables if variable.name == "driven_fold_spacing_m"
    )
    assert fold_variable.minimum == pytest.approx(4.0 * radius)

    hairpin = yagi_descriptor(
        replace(
            base,
            match_type=YagiMatchType.BETA_HAIRPIN,
            match_length_m=8.0 * radius,
            match_spacing_m=4.0 * radius,
        )
    )
    assert hairpin.validate(hairpin.initial_values) == ()
    match_length = next(
        variable for variable in hairpin.variables if variable.name == "match_length_m"
    )
    match_spacing = next(
        variable for variable in hairpin.variables if variable.name == "match_spacing_m"
    )
    assert match_length.minimum == pytest.approx(8.0 * radius)
    assert match_spacing.minimum == pytest.approx(4.0 * radius)


def test_global_shape_scaling_is_feasible() -> None:
    descriptor = yagi_descriptor(_dl6wu_yagi())
    values = dict(descriptor.initial_values)
    for name in tuple(values):
        if name.startswith("length_"):
            values[name] *= 1.03
        elif name.startswith("gap_"):
            values[name] *= 1.05

    assert descriptor.validate(values) == ()
