# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Persisted simulation run metadata invariants."""

from __future__ import annotations

from datetime import UTC, datetime
from uuid import uuid4

import pytest

from antennadesk.domain.simulation.run import SimulationRun


def _run(**overrides: object) -> SimulationRun:
    values: dict[str, object] = {
        "id": uuid4(),
        "design_id": uuid4(),
        "created_at": datetime(2026, 12, 22, tzinfo=UTC),
        "result": object(),
    }
    values.update(overrides)
    return SimulationRun(**values)  # type: ignore[arg-type]


def test_simulation_run_accepts_single_and_band_batches() -> None:
    single = _run()
    assert single.band_id is None
    assert single.batch_id is None

    batch_id = uuid4()
    band = _run(band_id="40m", batch_id=batch_id)
    assert band.band_id == "40m"
    assert band.batch_id == batch_id


def test_simulation_run_validates_band_and_batch_pairing() -> None:
    with pytest.raises(ValueError, match="band_id must not be empty"):
        _run(band_id="  ")
    with pytest.raises(ValueError, match="requires a band_id"):
        _run(batch_id=uuid4())
    with pytest.raises(ValueError, match="requires a batch_id"):
        _run(band_id="40m")
