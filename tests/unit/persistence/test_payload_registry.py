# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Coverage guard for the bounded schema payload registry."""

from __future__ import annotations

from typing import get_args

from antennadesk.domain.antennas.design import (
    AntennaDesignParameters,
    antenna_type_for,
)
from antennadesk.persistence import schema
from support.family_factories import PARAMETER_FACTORIES


def test_payload_registry_covers_the_parameter_union() -> None:
    registered = {
        registration.parameter_type for registration in schema._PARAMETER_PAYLOAD_REGISTRATIONS
    }

    assert registered == set(get_args(AntennaDesignParameters))


def test_payload_registry_has_unique_types_and_antenna_ids() -> None:
    registrations = schema._PARAMETER_PAYLOAD_REGISTRATIONS
    payload_types = [registration.payload_type for registration in registrations]
    antenna_types = [
        antenna_type
        for registration in registrations
        for antenna_type in registration.antenna_types
    ]

    assert len(payload_types) == len(set(payload_types))
    assert len(antenna_types) == len(set(antenna_types))


def test_every_payload_registration_round_trips_its_identity() -> None:
    for registration in schema._PARAMETER_PAYLOAD_REGISTRATIONS:
        parameters = PARAMETER_FACTORIES[registration.parameter_type]()
        payload = registration.to_payload(parameters)

        assert type(payload) is registration.payload_type
        assert registration.payload_antenna_type(payload) == antenna_type_for(parameters)
        assert (
            registration.from_payload(
                payload,
                registration.payload_antenna_type(payload),
            )
            == parameters
        )
