# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Cobweb solver QA against the G3TXQ per-band rows.

The published table is measured with PVC-insulated wire at 25 ft. The model
uses the documented 1.04 electrical length scale and the ideal 1:4 balun. The
checks are regression targets for resonance and feed resistance, not an
absolute gain claim. The ARRL/MFJ-1836H gain comparison is a different model
and is intentionally not asserted here.
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from antennadesk.domain.antennas.cobweb import (
    G3TXQ_COBWEB_BANDS,
    CobwebBand,
    CobwebParameters,
)
from antennadesk.domain.environment.ground import GroundModel
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationStatus
from antennadesk.domain.simulation.segmentation import (
    SegmentationPolicy,
    aligned_policy_for_model,
)
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.nec2.solver import Nec2cSolver

NEC2C = os.environ.get("NEC2C")
pytestmark = [
    pytest.mark.solver,
    pytest.mark.science,
    pytest.mark.skipif(
        not NEC2C or not Path(NEC2C).is_file(),
        reason="NEC2C must point to a nec2c executable",
    ),
]


def _best_swr(parameters: CobwebParameters) -> tuple[float, float, float]:
    assert NEC2C is not None
    band = parameters.bands[0]
    model = parameters.to_antenna(active_band=band.name)
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.sweep(
            band.frequency_hz * 0.90,
            band.frequency_hz * 1.10,
            201,
        ),
        segmentation=aligned_policy_for_model(
            model,
            band.frequency_hz * 1.10,
            SegmentationPolicy(min_segments_per_wire=3),
        ),
        include_conductor_losses=False,
        far_field=FarFieldRequest(enabled=False),
        feed_transformer_ratio=parameters.transformer_ratio,
    )
    result = Nec2cSolver(Path(NEC2C)).run(model, spec)

    assert result.status is SimulationStatus.COMPLETED
    best = min(result.frequencies, key=lambda item: item.swr)
    return best.frequency_hz, best.impedance_ohm.real, best.swr


@pytest.mark.parametrize("band", G3TXQ_COBWEB_BANDS, ids=lambda band: band.name)
def test_cobweb_single_band_resonance_and_resistance(band: CobwebBand) -> None:
    parameters = CobwebParameters(
        bands=(band,),
        ground=GroundModel.free_space(),
    )

    frequency_hz, resistance_ohm, swr = _best_swr(parameters)

    # The published band centers are the comparison conditions. The 1.04
    # electrical scale is calibrated on 20 m; the remaining rows stay inside
    # the documented 2% wire tolerance.
    assert frequency_hz == pytest.approx(band.frequency_hz, rel=0.02)
    assert 30.0 <= resistance_ohm <= 60.0
    assert swr <= 1.5


def test_cobweb_20m_pre_balun_resistance_is_close_to_the_published_12_ohm() -> None:
    parameters = CobwebParameters(
        bands=(G3TXQ_COBWEB_BANDS[0],),
        ground=GroundModel.free_space(),
    )

    _frequency_hz, transformed_resistance_ohm, _swr = _best_swr(parameters)
    pre_balun_ohm = transformed_resistance_ohm * parameters.transformer_ratio

    assert pre_balun_ohm == pytest.approx(12.0, abs=2.0)
