# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Band result validation, status aggregation, and lookup tests."""

from __future__ import annotations

from datetime import UTC, datetime
from uuid import uuid4

import pytest

from antennadesk.domain.simulation.band_result import BandAnalysisResult, BandResult
from antennadesk.domain.simulation.bands import AmateurBand, amateur_band_by_id
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationResult, SimulationStatus
from antennadesk.domain.simulation.solver import SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec

CREATED_AT = datetime(2026, 12, 22, 12, 0, 0, tzinfo=UTC)


def _result(status: SimulationStatus = SimulationStatus.COMPLETED) -> SimulationResult:
    return SimulationResult(
        status=status,
        spec=SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0)),
        model_fingerprint="a" * 64,
        solver=SolverMetadata(name="test", version="1.0"),
        frequencies=(),
    )


def _band_result(
    status: SimulationStatus = SimulationStatus.COMPLETED,
    *,
    name: str = "40m",
) -> BandResult:
    band = (
        amateur_band_by_id(name) if name == "40m" else AmateurBand(name, 7_000_000.0, 7_300_000.0)
    )
    assert band is not None
    return BandResult(band=band, result=_result(status))


def test_band_result_rejects_an_empty_band_name() -> None:
    with pytest.raises(ValueError, match="band name"):
        BandResult(
            band=AmateurBand(" ", 7_000_000.0, 7_300_000.0),
            result=_result(),
        )


def test_band_analysis_result_rejects_duplicate_bands() -> None:
    band_result = _band_result()
    with pytest.raises(ValueError, match="duplicate bands"):
        BandAnalysisResult(
            design_id=uuid4(),
            batch_id=uuid4(),
            created_at=CREATED_AT,
            bands=(band_result, band_result),
        )


def test_band_analysis_status_aggregates_band_states() -> None:
    def analysis(*statuses: SimulationStatus) -> BandAnalysisResult:
        return BandAnalysisResult(
            design_id=uuid4(),
            batch_id=uuid4(),
            created_at=CREATED_AT,
            bands=tuple(
                _band_result(status, name=f"band-{index}") for index, status in enumerate(statuses)
            ),
        )

    assert analysis().status is SimulationStatus.ERROR
    assert analysis(SimulationStatus.ERROR, SimulationStatus.ERROR).status is (
        SimulationStatus.ERROR
    )
    assert analysis(SimulationStatus.CANCELLED, SimulationStatus.ERROR).status is (
        SimulationStatus.CANCELLED
    )
    assert analysis(SimulationStatus.COMPLETED, SimulationStatus.ERROR).status is (
        SimulationStatus.PARTIAL
    )
    assert analysis(SimulationStatus.COMPLETED, SimulationStatus.COMPLETED).status is (
        SimulationStatus.COMPLETED
    )


def test_band_analysis_lookup_and_from_runs_skip_unknown_bands() -> None:
    analysis = BandAnalysisResult.from_runs(
        design_id=uuid4(),
        batch_id=uuid4(),
        created_at=CREATED_AT,
        runs=(
            ("40m", _result()),
            ("unknown", _result(SimulationStatus.ERROR)),
        ),
    )

    assert [band_result.band.name for band_result in analysis.bands] == ["40m"]
    assert analysis.result_for_band("40m") is analysis.bands[0]
    assert analysis.result_for_band("missing") is None
