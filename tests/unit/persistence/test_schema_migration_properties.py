# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Property-based checks for the supported project schema migrations."""

from __future__ import annotations

import json

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from antennadesk.persistence.constants import SCHEMA_VERSION
from antennadesk.persistence.container import ProjectContainerRepository

SCALAR = st.one_of(
    st.none(),
    st.booleans(),
    st.integers(min_value=-100, max_value=100),
    st.text(max_size=8),
)
JSON_VALUE = st.recursive(
    SCALAR,
    lambda children: st.one_of(
        st.lists(children, max_size=2),
        st.dictionaries(st.text(min_size=1, max_size=6), children, max_size=2),
    ),
    max_leaves=6,
)
PROJECT_PAYLOAD = st.dictionaries(
    st.sampled_from(
        [
            "site_ground",
            "level_matching_network",
            "level_matching_networks",
            "count",
            "nested",
            "designs",
        ]
    ),
    JSON_VALUE,
    max_size=4,
)


@pytest.mark.parametrize("version", range(59, SCHEMA_VERSION))
@settings(max_examples=20, deadline=None)
@given(project=PROJECT_PAYLOAD)
def test_supported_schema_migrations_are_total_and_idempotent(
    version: int,
    project: dict[str, object],
) -> None:
    payload = json.dumps(
        {
            "schema_version": version,
            "project": project,
            "sentinel": {"keep": True},
        }
    ).encode("utf-8")

    migrated = ProjectContainerRepository._migrate_payload(payload)
    data = json.loads(migrated)

    assert data["schema_version"] == SCHEMA_VERSION
    assert data["sentinel"] == {"keep": True}
    assert ProjectContainerRepository._migrate_payload(migrated) == migrated


def test_schema_59_migration_adds_site_ground() -> None:
    payload = json.dumps({"schema_version": 59, "project": {}}).encode("utf-8")

    data = json.loads(ProjectContainerRepository._migrate_payload(payload))

    assert data["schema_version"] == SCHEMA_VERSION
    assert data["project"]["site_ground"] is None


def test_schema_65_migration_expands_the_common_level_network() -> None:
    payload = json.dumps(
        {
            "schema_version": 65,
            "project": {
                "stack": {
                    "count": 3,
                    "level_matching_network": {"kind": "common"},
                }
            },
        }
    ).encode("utf-8")

    data = json.loads(ProjectContainerRepository._migrate_payload(payload))
    stack = data["project"]["stack"]

    assert stack["level_matching_networks"] == [{"kind": "common"}] * 3
    assert "level_matching_network" not in stack


def test_migration_is_a_no_op_at_the_current_schema() -> None:
    payload = json.dumps(
        {
            "schema_version": SCHEMA_VERSION,
            "project": {"site_ground": None},
        }
    ).encode("utf-8")

    assert ProjectContainerRepository._migrate_payload(payload) == payload
