# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Union-derived completeness matrix for the non-UI family surfaces.

Every ``AntennaDesignParameters`` member must have an explicit decision for the
domain metadata, the rank-1 dimension, the family optimizer, and the
frequency-first estimator. The schema round-trip lives in the sibling
persistence test so this module stays free of project I/O. The policy is
recorded in ADR-0068.
"""

from __future__ import annotations

import math
from typing import get_args

import pytest

from antennadesk.domain.antennas.biquad import BiquadKind, BiquadParameters
from antennadesk.domain.antennas.design import (
    AntennaDesignParameters,
    antenna_type_for,
    primary_dimension_m,
    with_primary_dimension,
)
from antennadesk.domain.antennas.endfed import (
    EndFedParameters,
    EndFedPreset,
    shortened_efhw_40_10_parameters,
    shortened_efhw_80_10_parameters,
)
from antennadesk.domain.antennas.family import (
    AntennaFamily,
    antenna_family,
    antenna_template_id,
)
from antennadesk.domain.antennas.scv import ScvKind, ScvParameters
from antennadesk.domain.antennas.transmission_line_doublet import (
    DoubletPreset,
    TransmissionLineDoubletParameters,
)
from antennadesk.domain.design.estimators import (
    UnsupportedEstimateError,
    estimator_type_for,
    supports_estimation,
)
from antennadesk.domain.optimization.registry import OptimizerAvailability, optimizer_availability
from support.family_factories import (
    PARAMETER_FACTORIES,
    UNSUPPORTED_PRIMARY_DIMENSION_TYPES,
)

PARAMETER_TYPES = get_args(AntennaDesignParameters)


def _label(parameter_type: type[AntennaDesignParameters]) -> str:
    return parameter_type.__name__


def _variant_id(parameters: AntennaDesignParameters) -> str:
    variant = getattr(parameters, "kind", None) or getattr(parameters, "preset", "")
    return f"{type(parameters).__name__}-{variant}"


def test_parameter_factories_cover_the_union() -> None:
    assert set(PARAMETER_FACTORIES) == set(PARAMETER_TYPES)


@pytest.mark.parametrize(
    "parameter_type",
    PARAMETER_TYPES,
    ids=_label,
)
def test_domain_metadata_and_primary_dimension_are_decided(
    parameter_type: type[AntennaDesignParameters],
) -> None:
    label = _label(parameter_type)
    parameters = PARAMETER_FACTORIES[parameter_type]()

    assert antenna_type_for(parameters), f"{label}: missing antenna_type"
    assert isinstance(antenna_family(parameters), AntennaFamily), f"{label}: invalid family"
    assert antenna_template_id(parameters), f"{label}: missing template id"

    if parameter_type in UNSUPPORTED_PRIMARY_DIMENSION_TYPES:
        with pytest.raises(TypeError, match="no single primary dimension"):
            primary_dimension_m(parameters)
        with pytest.raises(TypeError, match="no single primary dimension"):
            with_primary_dimension(parameters, 1.0)
        return

    dimension_m = primary_dimension_m(parameters)
    assert math.isfinite(dimension_m), f"{label}: primary dimension must be finite"
    assert dimension_m > 0.0, f"{label}: primary dimension must be positive"
    assert type(with_primary_dimension(parameters, dimension_m)) is parameter_type, (
        f"{label}: primary-dimension edit changed the parameter class"
    )


@pytest.mark.parametrize(
    "parameter_type",
    PARAMETER_TYPES,
    ids=_label,
)
def test_family_optimizer_has_an_explicit_decision(
    parameter_type: type[AntennaDesignParameters],
) -> None:
    label = _label(parameter_type)
    parameters = PARAMETER_FACTORIES[parameter_type]()

    availability = optimizer_availability(parameters)

    assert isinstance(availability, OptimizerAvailability), f"{label}: invalid availability"
    if availability.available:
        assert availability.descriptor is not None, f"{label}: missing descriptor"
        assert availability.descriptor.key, f"{label}: empty optimizer key"
        assert availability.descriptor.variables, f"{label}: optimizer has no variables"
    else:
        assert availability.descriptor is None, f"{label}: unexpected descriptor"
        assert availability.reason_key, f"{label}: missing unavailable reason"


@pytest.mark.parametrize(
    "parameter_type",
    PARAMETER_TYPES,
    ids=_label,
)
def test_frequency_first_estimator_has_an_explicit_decision(
    parameter_type: type[AntennaDesignParameters],
) -> None:
    label = _label(parameter_type)
    parameters = PARAMETER_FACTORIES[parameter_type]()

    supported = supports_estimation(parameters)

    if supported:
        key = estimator_type_for(parameters)
        assert key, f"{label}: empty estimator key"
        return

    with pytest.raises(UnsupportedEstimateError) as error:
        estimator_type_for(parameters)
    assert str(error.value), f"{label}: unsupported estimator needs a reason"


@pytest.mark.parametrize(
    "parameters",
    [
        ScvParameters(
            frequency_hz=7_100_000.0,
            kind=ScvKind.HALF_SQUARE,
            horizontal_length_m=5.0,
            vertical_height_m=5.0,
        ),
        ScvParameters(
            frequency_hz=7_100_000.0,
            kind=ScvKind.BOBTAIL_CURTAIN,
            horizontal_length_m=5.0,
            vertical_height_m=5.0,
        ),
        BiquadParameters(
            frequency_hz=144_000_000.0,
            loop_side_m=0.5,
            reflector_spacing_m=0.1,
            kind=BiquadKind.SINGLE,
        ),
        BiquadParameters(
            frequency_hz=144_000_000.0,
            loop_side_m=0.5,
            reflector_spacing_m=0.1,
            kind=BiquadKind.DOUBLE,
        ),
        TransmissionLineDoubletParameters(
            frequency_hz=7_100_000.0,
            preset=DoubletPreset.G5RV,
            dipole_total_length_m=30.0,
        ),
        TransmissionLineDoubletParameters(
            frequency_hz=7_100_000.0,
            preset=DoubletPreset.ZS6BKW,
            dipole_total_length_m=30.0,
        ),
    ],
    ids=_variant_id,
)
def test_variant_templates_have_explicit_optimizer_and_estimator_decisions(
    parameters: AntennaDesignParameters,
) -> None:
    label = type(parameters).__name__

    availability = optimizer_availability(parameters)
    assert availability.descriptor is not None or availability.reason_key, (
        f"{label}: missing optimizer decision"
    )

    if not supports_estimation(parameters):
        with pytest.raises(UnsupportedEstimateError):
            estimator_type_for(parameters)


def test_endfed_presets_have_distinct_estimator_decisions() -> None:
    standard = EndFedParameters(frequency_hz=7_100_000.0, length_m=20.0)
    random_wire = EndFedParameters(
        frequency_hz=7_100_000.0,
        length_m=20.0,
        preset=EndFedPreset.RANDOM_WIRE,
    )
    shortened_80 = shortened_efhw_80_10_parameters()
    shortened_40 = shortened_efhw_40_10_parameters()

    assert supports_estimation(standard) is True
    assert supports_estimation(random_wire) is False
    assert supports_estimation(shortened_80) is False
    assert supports_estimation(shortened_40) is False

    for parameters in (random_wire, shortened_80, shortened_40):
        with pytest.raises(UnsupportedEstimateError, match="no frequency-first"):
            estimator_type_for(parameters)
