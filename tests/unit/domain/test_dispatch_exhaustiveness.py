# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Exhaustive dispatch checks for every antenna parameter type.

The runtime assertions complement the static ``assert_never`` guards. A new
union member without a branch fails mypy; a new member without a test factory
fails the inventory assertion before the per-type checks run.
"""

from __future__ import annotations

import math
from typing import get_args

import pytest

from antennadesk.domain.antennas.biquad import (
    ANTENNA_TYPE_BIQUAD,
    ANTENNA_TYPE_DOUBLE_BIQUAD,
    BiquadKind,
    BiquadParameters,
)
from antennadesk.domain.antennas.design import (
    AntennaDesignParameters,
    antenna_type_for,
    primary_dimension_m,
    with_primary_dimension,
)
from antennadesk.domain.antennas.family import (
    AntennaFamily,
    antenna_family,
    antenna_template_id,
)
from antennadesk.domain.antennas.scv import (
    ANTENNA_TYPE_BOBTAIL_CURTAIN,
    ANTENNA_TYPE_HALF_SQUARE,
    ScvKind,
    ScvParameters,
)
from antennadesk.domain.antennas.transmission_line_doublet import (
    ANTENNA_TYPE_G5RV,
    ANTENNA_TYPE_ZS6BKW,
    DoubletPreset,
    TransmissionLineDoubletParameters,
)
from antennadesk.persistence.schema import _parameters_from_domain, _payload_antenna_type
from support.family_factories import (
    PARAMETER_FACTORIES,
    UNSUPPORTED_PRIMARY_DIMENSION_TYPES,
)


def test_parameter_factories_cover_the_union() -> None:
    assert set(PARAMETER_FACTORIES) == set(get_args(AntennaDesignParameters))


@pytest.mark.parametrize(
    "parameter_type",
    get_args(AntennaDesignParameters),
    ids=lambda parameter_type: parameter_type.__name__,
)
def test_every_parameter_type_has_a_dispatch_decision(
    parameter_type: type[AntennaDesignParameters],
) -> None:
    parameters = PARAMETER_FACTORIES[parameter_type]()

    assert antenna_type_for(parameters)
    assert isinstance(antenna_family(parameters), AntennaFamily)
    assert antenna_template_id(parameters)

    if parameter_type in UNSUPPORTED_PRIMARY_DIMENSION_TYPES:
        with pytest.raises(TypeError, match="no single primary dimension"):
            primary_dimension_m(parameters)
        with pytest.raises(TypeError, match="no single primary dimension"):
            with_primary_dimension(parameters, 1.0)
        return

    dimension_m = primary_dimension_m(parameters)
    assert math.isfinite(dimension_m)
    assert dimension_m > 0.0
    assert type(with_primary_dimension(parameters, dimension_m)) is parameter_type


@pytest.mark.parametrize(
    "parameter_type",
    get_args(AntennaDesignParameters),
    ids=lambda parameter_type: parameter_type.__name__,
)
def test_schema_payload_dispatch_is_exhaustive(
    parameter_type: type[AntennaDesignParameters],
) -> None:
    parameters = PARAMETER_FACTORIES[parameter_type]()

    payload = _parameters_from_domain(parameters)

    assert _payload_antenna_type(payload) == antenna_type_for(parameters)


def test_variant_templates_have_distinct_dispatch_values() -> None:
    half_square = ScvParameters(
        frequency_hz=7_100_000.0,
        kind=ScvKind.HALF_SQUARE,
        horizontal_length_m=5.0,
        vertical_height_m=5.0,
    )
    bobtail = ScvParameters(
        frequency_hz=7_100_000.0,
        kind=ScvKind.BOBTAIL_CURTAIN,
        horizontal_length_m=5.0,
        vertical_height_m=5.0,
    )
    single_biquad = BiquadParameters(
        frequency_hz=144_000_000.0,
        loop_side_m=0.5,
        reflector_spacing_m=0.1,
        kind=BiquadKind.SINGLE,
    )
    double_biquad = BiquadParameters(
        frequency_hz=144_000_000.0,
        loop_side_m=0.5,
        reflector_spacing_m=0.1,
        kind=BiquadKind.DOUBLE,
    )
    g5rv = TransmissionLineDoubletParameters(
        frequency_hz=7_100_000.0,
        preset=DoubletPreset.G5RV,
        dipole_total_length_m=30.0,
    )
    zs6bkw = TransmissionLineDoubletParameters(
        frequency_hz=7_100_000.0,
        preset=DoubletPreset.ZS6BKW,
        dipole_total_length_m=30.0,
    )

    assert antenna_type_for(half_square) == ANTENNA_TYPE_HALF_SQUARE
    assert antenna_type_for(bobtail) == ANTENNA_TYPE_BOBTAIL_CURTAIN
    assert antenna_template_id(half_square) == "half_square"
    assert antenna_template_id(bobtail) == "bobtail_curtain"

    assert antenna_type_for(single_biquad) == ANTENNA_TYPE_BIQUAD
    assert antenna_type_for(double_biquad) == ANTENNA_TYPE_DOUBLE_BIQUAD
    assert antenna_template_id(single_biquad) == "biquad"
    assert antenna_template_id(double_biquad) == "double_biquad"

    assert antenna_type_for(g5rv) == ANTENNA_TYPE_G5RV
    assert antenna_type_for(zs6bkw) == ANTENNA_TYPE_ZS6BKW
    assert antenna_template_id(g5rv) == "g5rv"
    assert antenna_template_id(zs6bkw) == "zs6bkw"
