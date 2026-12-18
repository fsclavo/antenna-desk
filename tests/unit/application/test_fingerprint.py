# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import re
from dataclasses import replace

from antennadesk.application.fingerprint import model_fingerprint
from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.matching_network import MatchingNetworkOrigin
from antennadesk.domain.environment.site_ground import EdgeShape, SiteGroundProfile
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.spec import SimulationSpec


def _model(length_m: float = 20.0) -> AntennaModel:
    return DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=length_m,
        height_m=8.0,
    ).to_antenna()


def _spec() -> SimulationSpec:
    return SimulationSpec(
        frequency_plan=FrequencyPlan.single(7_100_000.0),
        segmentation=SegmentationPolicy(segments_per_wire=21),
        include_conductor_losses=False,
        far_field=FarFieldRequest(enabled=False),
    )


def test_fingerprint_is_deterministic() -> None:
    first = model_fingerprint(_model(), _spec())
    second = model_fingerprint(_model(), _spec())

    assert first == second
    assert re.fullmatch(r"[0-9a-f]{64}", first) is not None


def test_fingerprint_changes_with_model() -> None:
    assert model_fingerprint(_model(20.0), _spec()) != model_fingerprint(_model(19.5), _spec())


def test_fingerprint_changes_with_spec() -> None:
    first = model_fingerprint(_model(), _spec())
    changed = SimulationSpec(
        frequency_plan=FrequencyPlan.single(7_200_000.0),
        segmentation=SegmentationPolicy(segments_per_wire=21),
        include_conductor_losses=False,
        far_field=FarFieldRequest(enabled=False),
    )
    assert first != model_fingerprint(_model(), changed)


def test_fingerprint_changes_with_conductor_loss_setting() -> None:
    first = model_fingerprint(_model(), _spec())
    changed = SimulationSpec(
        frequency_plan=FrequencyPlan.single(7_100_000.0),
        segmentation=SegmentationPolicy(segments_per_wire=21),
        include_conductor_losses=True,
        far_field=FarFieldRequest(enabled=False),
    )
    assert first != model_fingerprint(_model(), changed)


def test_fingerprint_changes_with_feed_transformer_ratio() -> None:
    first = model_fingerprint(_model(), _spec())
    changed = replace(_spec(), feed_transformer_ratio=4.0)

    assert first != model_fingerprint(_model(), changed)


def test_matching_network_origin_does_not_change_the_fingerprint() -> None:
    first = model_fingerprint(_model(), _spec())
    changed = replace(
        _spec(),
        matching_network_origin=MatchingNetworkOrigin.INTERNAL_ENDFED,
    )

    assert first == model_fingerprint(_model(), changed)


def test_site_ground_changes_the_fingerprint() -> None:
    first = model_fingerprint(_model(), _spec())
    site = SiteGroundProfile(
        second_medium_relative_permittivity=81.0,
        second_medium_conductivity_s_per_m=5.0,
        edge_distance_m=10.0,
        edge_shape=EdgeShape.CIRCULAR,
    )
    changed = replace(_spec(), site_ground=site)

    assert first != model_fingerprint(_model(), changed)


def test_solver_requirements_change_the_fingerprint_only_when_present() -> None:
    from antennadesk.domain.antennas.yagi import (
        YagiMatchType,
        nbs_five_element,
    )
    from antennadesk.domain.simulation.solver import SolverRequirement

    plain = nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0).to_antenna(name="Yagi")
    gamma = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        match_type=YagiMatchType.GAMMA,
    ).to_antenna(name="Yagi")
    gamma_without_requirement = replace(gamma, solver_requirements=frozenset())
    gamma_with_requirement = replace(
        gamma_without_requirement,
        solver_requirements=frozenset({SolverRequirement.FULL_WAVE_GAMMA_MATCH}),
    )

    assert plain.solver_requirements == frozenset()
    assert model_fingerprint(plain, _spec()) == model_fingerprint(
        replace(plain, solver_requirements=frozenset()),
        _spec(),
    )
    assert model_fingerprint(gamma_without_requirement, _spec()) != model_fingerprint(
        gamma_with_requirement,
        _spec(),
    )
