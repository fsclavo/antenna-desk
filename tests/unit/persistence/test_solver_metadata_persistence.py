# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Solver metadata persistence for the optional MoMWire identity."""

from __future__ import annotations

import json

from antennadesk.domain.simulation.solver import SolverMetadata
from antennadesk.persistence.constants import SCHEMA_VERSION
from antennadesk.persistence.container import ProjectContainerRepository
from antennadesk.persistence.schema import (
    SolverMetadataPayload,
    _solver_from_domain,
    _solver_to_domain,
)


def test_solver_metadata_round_trips_basis_engine_and_experimental() -> None:
    metadata = SolverMetadata(
        name="MoMWire",
        version="0.100.0",
        executable="/opt/momwire-nec2c-bs2",
        basis="bs2",
        engine="momwire-nec2c-bs2 [sb]",
        experimental=True,
    )

    payload = _solver_from_domain(metadata)

    assert payload.basis == "bs2"
    assert payload.engine == "momwire-nec2c-bs2 [sb]"
    assert payload.experimental is True
    assert _solver_to_domain(payload) == metadata


def test_old_solver_payload_defaults_the_new_fields() -> None:
    payload = SolverMetadataPayload.model_validate(
        {"name": "nec2c", "version": "1.3.3", "executable": None}
    )

    assert payload.basis is None
    assert payload.engine is None
    assert payload.experimental is False


def test_schema_76_payload_is_rewritten_to_the_current_version() -> None:
    payload = json.dumps(
        {"schema_version": 76, "format": "antennadesk.project", "project": {}}
    ).encode("utf-8")

    migrated = ProjectContainerRepository._migrate_payload(payload)

    assert json.loads(migrated)["schema_version"] == SCHEMA_VERSION
