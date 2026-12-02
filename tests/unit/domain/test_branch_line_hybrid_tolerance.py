# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Branch-line hybrid deterministic tolerance corners."""

from __future__ import annotations

import pytest

from antennadesk.domain.antennas.branch_line_hybrid_tolerance import (
    analyze_branch_line_hybrid_tolerances,
)
from antennadesk.domain.antennas.dual_polarization_yagi import (
    DualPolarizationFeed,
    DualPolarizationFeedMode,
    DualPolarizationMode,
    DualPolarizationYagiParameters,
    dual_polarization_yagi_parameters,
)

FREQUENCY_HZ = 145_000_000.0


def _parameters(
    *,
    length_tolerance_pct: float = 0.0,
    impedance_tolerance_pct: float = 0.0,
) -> DualPolarizationYagiParameters:
    return dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
        feed=DualPolarizationFeed(
            mode=DualPolarizationFeedMode.BRANCH_LINE_HYBRID,
            branch_length_tolerance_pct=length_tolerance_pct,
            branch_impedance_tolerance_pct=impedance_tolerance_pct,
        ),
    )


def test_no_tolerance_or_non_hybrid_feed_has_no_analysis() -> None:
    assert analyze_branch_line_hybrid_tolerances(_parameters()) is None

    ideal = dual_polarization_yagi_parameters(
        frequency_hz=FREQUENCY_HZ,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
    )
    assert analyze_branch_line_hybrid_tolerances(ideal) is None


def test_length_tolerance_corners_worsen_balance_and_match() -> None:
    result = analyze_branch_line_hybrid_tolerances(_parameters(length_tolerance_pct=2.0))

    assert result is not None
    assert result.corner_count == 11
    assert result.nominal_input_return_loss_db >= 100.0
    assert result.nominal_isolation_db >= 100.0
    assert result.nominal_amplitude_imbalance_db == pytest.approx(0.0, abs=1e-6)
    assert result.nominal_phase_error_deg == pytest.approx(0.0, abs=1e-6)
    assert result.worst_input_return_loss_db < result.nominal_input_return_loss_db
    assert result.worst_isolation_db < result.nominal_isolation_db
    assert result.worst_amplitude_imbalance_db > 0.0
    assert result.worst_phase_error_deg > 0.0


def test_impedance_tolerance_corners_worsen_balance_and_match() -> None:
    result = analyze_branch_line_hybrid_tolerances(_parameters(impedance_tolerance_pct=2.0))

    assert result is not None
    assert result.corner_count == 11
    assert result.worst_input_return_loss_db < 100.0
    assert result.worst_isolation_db < 100.0
    assert result.worst_amplitude_imbalance_db > 0.0


def test_combined_tolerance_corners_are_bounded_and_deterministic() -> None:
    parameters = _parameters(
        length_tolerance_pct=1.5,
        impedance_tolerance_pct=2.5,
    )
    first = analyze_branch_line_hybrid_tolerances(parameters)
    second = analyze_branch_line_hybrid_tolerances(parameters)

    assert first is not None
    assert first == second
    assert first.corner_count == 25
    assert first.worst_input_return_loss_db <= first.nominal_input_return_loss_db
    assert first.worst_isolation_db <= first.nominal_isolation_db
    assert first.worst_amplitude_imbalance_db >= first.nominal_amplitude_imbalance_db
    assert first.worst_phase_error_deg >= first.nominal_phase_error_deg
    assert first.worst_amplitude_imbalance_db < 120.0
    assert first.worst_phase_error_deg < 180.0
