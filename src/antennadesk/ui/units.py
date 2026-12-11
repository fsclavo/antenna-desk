# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Presentation-unit conversions for the GUI."""

from __future__ import annotations

from ..domain.common import units
from ..presentation.units import (  # noqa: F401
    DisplayUnits,
    LengthPolicy,
    LengthUnit,
    UnitSystem,
)


def length_from_m(value_m: float, system: UnitSystem) -> float:
    if system is UnitSystem.METRIC:
        return value_m
    return units.ft_from_m(value_m)


def length_to_m(value: float, system: UnitSystem) -> float:
    if system is UnitSystem.METRIC:
        return value
    return units.m_from_ft(value)


def length_unit_key(system: UnitSystem) -> str:
    return "unit.m" if system is UnitSystem.METRIC else "unit.ft"


def diameter_from_m(value_m: float, system: UnitSystem) -> float:
    if system is UnitSystem.METRIC:
        return units.mm_from_m(value_m)
    return units.in_from_m(value_m)


def diameter_to_m(value: float, system: UnitSystem) -> float:
    if system is UnitSystem.METRIC:
        return units.m_from_mm(value)
    return units.m_from_in(value)


def diameter_unit_key(system: UnitSystem) -> str:
    return "unit.mm" if system is UnitSystem.METRIC else "unit.in"


def radius_from_m(value_m: float, system: UnitSystem) -> float:
    if system is UnitSystem.METRIC:
        return units.mm_from_m(value_m)
    return units.in_from_m(value_m)


def radius_to_m(value: float, system: UnitSystem) -> float:
    if system is UnitSystem.METRIC:
        return units.m_from_mm(value)
    return units.m_from_in(value)


def radius_unit_key(system: UnitSystem) -> str:
    return "unit.mm" if system is UnitSystem.METRIC else "unit.in"


def current_ma_from_a(value_a: float) -> float:
    """Convert a canonical ampere value to milliamperes for display."""

    return value_a * 1_000.0


def format_current_ma(value_a: float, *, decimals: int = 1) -> str:
    """Format a canonical ampere value as a milliampere string."""

    return f"{current_ma_from_a(value_a):.{decimals}f} mA"


def length_bounds(system: UnitSystem) -> tuple[float, float]:
    # UHF construction details can be below the old 0.1 m / 0.3 ft floor.
    # Per-field LengthFieldSpec values tighten this further where needed.
    if system is UnitSystem.METRIC:
        return 0.001, 10_000.0
    return 0.003, 32_808.0


def height_bounds(system: UnitSystem) -> tuple[float, float]:
    if system is UnitSystem.METRIC:
        return 0.0, 10_000.0
    return 0.0, 32_808.0


def diameter_bounds(system: UnitSystem) -> tuple[float, float]:
    if system is UnitSystem.METRIC:
        return 0.01, 1_000.0
    return 0.001, 40.0
