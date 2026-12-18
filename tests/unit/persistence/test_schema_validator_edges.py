# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Defensive validator branches in the persisted payload schema."""

from __future__ import annotations

from copy import deepcopy
from uuid import uuid4

import pytest
from pydantic import ValidationError

from antennadesk.domain.projects.project import Project
from antennadesk.domain.simulation.spec import FeedNetworkKind
from antennadesk.persistence import schema


def _material() -> dict[str, object]:
    return {"name": "copper", "conductivity_s_per_m": 58_000_000.0}


def _ground() -> dict[str, object]:
    return {"kind": "perfect"}


def _yagi() -> dict[str, object]:
    return {
        "frequency_hz": 14_100_000.0,
        "elements": [
            {"position_m": 0.0, "length_m": 10.0, "radius_m": 0.001},
            {"position_m": 3.0, "length_m": 9.5, "radius_m": 0.001},
        ],
        "height_m": 15.0,
        "material": _material(),
        "ground": _ground(),
    }


def _feed_network(**overrides: object) -> dict[str, object]:
    data: dict[str, object] = {
        "kind": FeedNetworkKind.WILKINSON.value,
        "design_frequency_hz": 14_100_000.0,
        "port_count": 2,
        "feed_line_lengths_m": [1.0, 1.0],
        "feed_line_impedance_ohm": 50.0,
        "velocity_factor": 0.8,
    }
    data.update(overrides)
    return data


def _metadata_payload() -> dict[str, object]:
    return {
        "id": str(uuid4()),
        "name": "Project",
        "created_at": "2026-10-29T12:00:00Z",
        "updated_at": "2026-10-29T12:00:00Z",
    }


def test_ground_payload_rejects_electrical_values_on_perfect_ground() -> None:
    with pytest.raises(ValidationError, match="does not accept electrical parameters"):
        schema.GroundPayload.model_validate({"kind": "perfect", "relative_permittivity": 13.0})


def test_bom_cost_payload_rejects_duplicate_keys() -> None:
    with pytest.raises(ValidationError, match="duplicate BOM cost key"):
        schema.BomCostPayload.model_validate(
            {
                "lines": [
                    {"key": "wire", "unit_cost": 1.0},
                    {"key": "wire", "unit_cost": 2.0},
                ]
            }
        )


def test_stacked_yagi_feed_rejects_non_positive_transformer_ratio() -> None:
    with pytest.raises(ValidationError, match="positive and finite"):
        schema.StackedYagiFeedPayload.model_validate({"level_transformer_ratios": [0.0]})


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"yagi": {**_yagi(), "transformer_ratio": 2.0}}, "per-level transformers"),
        (
            {"feed": {"level_matching_networks": [None]}},
            "one entry per level",
        ),
        (
            {"yagi": {**_yagi(), "polarization": "vertical"}, "spacing_m": 10.0},
            "levels would overlap",
        ),
        ({"yagi": {**_yagi(), "match_type": "gamma"}}, "gamma match"),
        ({"max_top_height_m": 15.0}, "highest conductor point"),
        (
            {
                "count": 2,
                "spacing_m": 15.0,
                "yagi": {**_yagi(), "polarization": "vertical", "height_m": 15.0},
                "max_top_height_m": 32.0,
            },
            "highest conductor point",
        ),
    ],
)
def test_stacked_yagi_payload_validators(
    overrides: dict[str, object],
    message: str,
) -> None:
    data: dict[str, object] = {
        "yagi": _yagi(),
        "spacing_m": 6.0,
    }
    data.update(overrides)
    with pytest.raises(ValidationError, match=message):
        schema.StackedYagiParametersPayload.model_validate(data)


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"feed_line_lengths_m": [1.0]}, "H and V lengths"),
        ({"feed_line_lengths_m": [-1.0, 1.0]}, "finite and non-negative"),
        ({"level_matching_networks": [None]}, "H and V entries"),
        ({"level_transformer_ratios": [1.0]}, "H and V ratios"),
        ({"level_transformer_ratios": [0.0, 1.0]}, "positive and finite"),
    ],
)
def test_dual_polarization_feed_payload_validators(
    overrides: dict[str, object],
    message: str,
) -> None:
    with pytest.raises(ValidationError, match=message):
        schema.DualPolarizationFeedPayload.model_validate(overrides)


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        (
            {"mode": "h", "feed": {"mode": "branch_line_hybrid"}},
            "requires RHCP or LHCP",
        ),
        ({"yagi": {**_yagi(), "polarization": "vertical"}}, "must be horizontal"),
        ({"yagi": {**_yagi(), "driven_folded": True}}, "straight driven"),
        ({"yagi": {**_yagi(), "match_type": "beta_hairpin"}}, "beta/hairpin"),
        ({"yagi": {**_yagi(), "match_type": "gamma"}}, "beta/hairpin"),
        ({"yagi": {**_yagi(), "taper_tip_length_m": 0.1}}, "tapered"),
        ({"yagi": {**_yagi(), "transformer_ratio": 2.0}}, "base-Yagi feed transformer"),
        ({"yagi": {**_yagi(), "height_m": 4.0}}, "extend below ground"),
    ],
)
def test_dual_polarization_yagi_payload_validators(
    overrides: dict[str, object],
    message: str,
) -> None:
    data: dict[str, object] = {
        "yagi": _yagi(),
        "spacing_m": 6.0,
    }
    data.update(overrides)
    with pytest.raises(ValidationError, match=message):
        schema.DualPolarizationYagiParametersPayload.model_validate(data)


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"feed_line_lengths_m": [1.0, 2.0, 3.0]}, "one length per port"),
        (
            {"kind": "branch_line_hybrid", "port_count": 3, "feed_line_lengths_m": [1.0, 1.0, 1.0]},
            "exactly two antenna ports",
        ),
        (
            {"kind": "branch_line_hybrid", "feed_line_lengths_m": [-1.0, 1.0]},
            "finite and non-negative",
        ),
        ({"feed_line_lengths_m": [0.0, 1.0]}, "must be positive"),
        ({"level_matching_networks": [None]}, "one entry per port"),
        ({"level_transformer_ratios": [1.0]}, "one entry per port"),
        ({"level_transformer_ratios": [1.0, 0.0]}, "positive and finite"),
    ],
)
def test_feed_network_payload_validators(
    overrides: dict[str, object],
    message: str,
) -> None:
    with pytest.raises(ValidationError, match=message):
        schema.FeedNetworkSpecPayload.model_validate(_feed_network(**overrides))


def test_optimization_summary_requires_an_aware_completed_at() -> None:
    with pytest.raises(ValidationError, match="completed_at must be timezone-aware"):
        schema.OptimizationSummaryPayload.model_validate(
            {
                "method": "test",
                "mode": "single",
                "objective": "swr",
                "status": "completed",
                "budget_profile": "quick",
                "evaluations": 1,
                "seed": 1,
                "completed_at": "2026-10-29T12:00:00",
            }
        )


def test_design_payload_validators(sample_project: Project) -> None:
    payload = schema.project_payload_from_project(sample_project).model_dump(mode="json")
    design = payload["designs"][0]
    antenna = schema.AntennaPayload.model_validate(design["antenna"])
    parameters = schema.DipoleParametersPayload.model_validate(design["parameters"])

    with pytest.raises(ValidationError, match="unsupported antenna type"):
        schema.DesignPayload.model_validate(
            {
                "id": design["id"],
                "name": design["name"],
                "antenna_type": "unsupported",
                "parameters": design["parameters"],
                "antenna": design["antenna"],
            }
        )
    with pytest.raises(ValidationError):
        schema.DesignPayload.model_validate(
            {
                **design,
                "antenna_type": 1,
            }
        )
    with pytest.raises(ValidationError):
        schema.DesignPayload.model_validate(
            {
                **design,
                "parameters": object(),
            }
        )
    with pytest.raises(ValidationError, match="does not match"):
        schema.DesignPayload.model_validate(
            {
                "id": design["id"],
                "name": design["name"],
                "antenna_type": "vertical",
                "parameters": parameters,
                "antenna": antenna,
            }
        )


def test_project_metadata_validators() -> None:
    profile_a = {"id": str(uuid4()), "name": "A"}
    profile_b = {"id": str(uuid4()), "name": "B"}
    with pytest.raises(ValidationError, match="duplicate installation profile id"):
        schema.ProjectMetadataPayload.model_validate(
            {
                **_metadata_payload(),
                "installation_profiles": [
                    profile_a,
                    {"id": profile_a["id"], "name": "C"},
                ],
            }
        )
    with pytest.raises(ValidationError, match="duplicate installation profile name"):
        schema.ProjectMetadataPayload.model_validate(
            {
                **_metadata_payload(),
                "installation_profiles": [
                    profile_a,
                    {"id": profile_b["id"], "name": profile_a["name"]},
                ],
            }
        )
    with pytest.raises(ValidationError, match="is not in the profile list"):
        schema.ProjectMetadataPayload.model_validate(
            {
                **_metadata_payload(),
                "installation_profiles": [profile_a],
                "active_installation_profile_id": profile_b["id"],
            }
        )
    metadata = _metadata_payload()
    metadata["updated_at"] = "2026-10-29T11:00:00Z"
    with pytest.raises(ValidationError, match="updated_at must not be earlier"):
        schema.ProjectMetadataPayload.model_validate(metadata)


def test_project_payload_cross_reference_validators(sample_project: Project) -> None:
    base = schema.project_payload_from_project(sample_project).model_dump(mode="json")
    unknown_design = str(uuid4())
    session = {
        "id": str(uuid4()),
        "name": "Session",
        "created_at": "2026-10-29T12:00:00Z",
    }
    measurement = {
        "id": str(uuid4()),
        "name": "Measurement",
        "created_at": "2026-10-29T12:00:00Z",
        "reference_impedance_ohm": 50.0,
        "points": [
            {
                "frequency_hz": 7_100_000.0,
                "impedance_real_ohm": 50.0,
                "impedance_imag_ohm": 0.0,
            }
        ],
    }
    journal = {
        "id": str(uuid4()),
        "created_at": "2026-10-29T12:00:00Z",
        "title": "Note",
    }

    cases = [
        (
            {"measurement_sessions": [session, {**session, "name": "Other"}]},
            "duplicate measurement session id",
        ),
        (
            {"measurement_sessions": [{**session, "design_id": unknown_design}]},
            "measurement session references an unknown design",
        ),
        (
            {"measurements": [measurement, {**measurement, "name": "Other"}]},
            "duplicate measurement id",
        ),
        (
            {"measurements": [{**measurement, "session_id": str(uuid4())}]},
            "measurement references an unknown session",
        ),
        (
            {"journal_entries": [journal, {**journal, "title": "Other"}]},
            "duplicate journal entry id",
        ),
        (
            {"journal_entries": [{**journal, "design_id": unknown_design}]},
            "journal entry references an unknown design",
        ),
    ]
    for overrides, message in cases:
        data = deepcopy(base)
        data.update(overrides)
        with pytest.raises(ValidationError, match=message):
            schema.ProjectPayload.model_validate(data)


def test_unknown_payload_and_domain_mappings_raise_type_error() -> None:
    with pytest.raises(TypeError, match="no parameter payload registration"):
        schema._payload_antenna_type(object())  # type: ignore[arg-type]
    with pytest.raises(TypeError, match="no parameter payload registration"):
        schema._parameters_from_domain(object())  # type: ignore[arg-type]


def test_unknown_band_in_band_plan_raises_value_error() -> None:
    payload = schema.BandPlanPayload.model_validate(
        {"selections": [{"band_id": "not-a-band", "points": 5}]}
    )
    with pytest.raises(ValueError, match="unknown amateur band"):
        schema._band_plan_to_domain(payload)


@pytest.mark.parametrize(
    "overrides",
    [
        {"match_rod_diameter_m": 0.0},
        {"match_rod_diameter_m": -0.01},
        {"match_capacitance_f": 0.0},
        {"match_capacitance_f": -1e-12},
    ],
)
def test_yagi_payload_rejects_non_positive_gamma_fields(overrides: dict[str, object]) -> None:
    with pytest.raises(ValidationError):
        schema.YagiParametersPayload.model_validate({**_yagi(), **overrides})
