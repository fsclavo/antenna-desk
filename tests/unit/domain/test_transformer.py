# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Feed-transformer impedance-ratio presentation."""

from __future__ import annotations

import pytest

from antennadesk.domain.antennas.transformer import format_impedance_ratio


@pytest.mark.parametrize(
    ("ratio", "label"),
    [
        (1.0, "1:1"),
        (4.0, "4:1"),
        (2.0, "2:1"),
        (0.25, "1:4"),
        (1.0 / 9.0, "1:9"),
    ],
)
def test_impedance_ratio_label(ratio: float, label: str) -> None:
    assert format_impedance_ratio(ratio) == label


@pytest.mark.parametrize("ratio", [0.0, -1.0, float("inf"), float("nan")])
def test_impedance_ratio_rejects_invalid_values(ratio: float) -> None:
    with pytest.raises(ValueError):
        format_impedance_ratio(ratio)
