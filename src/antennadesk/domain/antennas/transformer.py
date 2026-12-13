# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Feed-transformer ratio presentation helpers."""

from __future__ import annotations

import math


def format_impedance_ratio(ratio: float) -> str:
    """Format an impedance ratio as a user-facing transformer label.

    The simulation convention stores the antenna-to-line impedance ratio. A
    folded dipole that steps 267 Ω down to about 67 Ω is ``4:1``; a Cobweb
    that steps 12 Ω up to 48 Ω is stored as ``0.25`` and displayed as ``1:4``.
    """

    if not math.isfinite(ratio) or ratio <= 0.0:
        raise ValueError("transformer impedance ratio must be positive and finite")
    if ratio < 1.0:
        return f"1:{1.0 / ratio:g}"
    return f"{ratio:g}:1"
