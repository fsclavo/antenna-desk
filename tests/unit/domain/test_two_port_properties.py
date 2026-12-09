# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Property-based checks for two-port and link-budget invariants."""

from __future__ import annotations

import math

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from antennadesk.domain.antennas.feed_line import FeedLine
from antennadesk.domain.antennas.two_port import (
    Abcd,
    dissipative_loss_db,
    transducer_gain_db,
)
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.link import link_budget
from antennadesk.domain.simulation.spec import SimulationSpec

COEFFICIENT = st.complex_numbers(
    min_magnitude=0.0,
    max_magnitude=10.0,
    allow_nan=False,
    allow_infinity=False,
)
FREQUENCY_HZ = st.floats(
    min_value=1_800_000.0,
    max_value=450_000_000.0,
    allow_nan=False,
    allow_infinity=False,
)
LOAD_RESISTANCE = st.floats(
    min_value=0.1,
    max_value=1_000.0,
    allow_nan=False,
    allow_infinity=False,
)
LOAD_REACTANCE = st.floats(
    min_value=-1_000.0,
    max_value=1_000.0,
    allow_nan=False,
    allow_infinity=False,
)


@settings(max_examples=100, deadline=None)
@given(
    first=st.tuples(COEFFICIENT, COEFFICIENT, COEFFICIENT, COEFFICIENT),
    second=st.tuples(COEFFICIENT, COEFFICIENT, COEFFICIENT, COEFFICIENT),
    third=st.tuples(COEFFICIENT, COEFFICIENT, COEFFICIENT, COEFFICIENT),
)
def test_abcd_cascade_is_associative(
    first: tuple[complex, complex, complex, complex],
    second: tuple[complex, complex, complex, complex],
    third: tuple[complex, complex, complex, complex],
) -> None:
    a = Abcd(*first)
    b = Abcd(*second)
    c = Abcd(*third)

    left = (a @ b) @ c
    right = a @ (b @ c)

    assert left.a == pytest.approx(right.a, rel=1e-12, abs=1e-12)
    assert left.b == pytest.approx(right.b, rel=1e-12, abs=1e-12)
    assert left.c == pytest.approx(right.c, rel=1e-12, abs=1e-12)
    assert left.d == pytest.approx(right.d, rel=1e-12, abs=1e-12)


@settings(max_examples=100, deadline=None)
@given(z1=COEFFICIENT, z2=COEFFICIENT, y1=COEFFICIENT, y2=COEFFICIENT)
def test_series_and_shunt_cascades_are_reciprocal(
    z1: complex,
    z2: complex,
    y1: complex,
    y2: complex,
) -> None:
    series = Abcd.series(z1) @ Abcd.series(z2)
    shunt = Abcd.shunt(y1) @ Abcd.shunt(y2)

    assert series.b == pytest.approx(z1 + z2)
    assert series.a == pytest.approx(1.0)
    assert series.d == pytest.approx(1.0)
    assert shunt.c == pytest.approx(y1 + y2)
    assert shunt.a == pytest.approx(1.0)
    assert shunt.d == pytest.approx(1.0)


@settings(max_examples=50, deadline=None)
@given(
    length_m=st.floats(
        min_value=0.1,
        max_value=100.0,
        allow_nan=False,
        allow_infinity=False,
    ),
    velocity_factor=st.floats(
        min_value=0.5,
        max_value=1.0,
        allow_nan=False,
        allow_infinity=False,
    ),
    loss_db_per_100m=st.floats(
        min_value=0.0,
        max_value=10.0,
        allow_nan=False,
        allow_infinity=False,
    ),
    frequency_hz=FREQUENCY_HZ,
    resistance_ohm=LOAD_RESISTANCE,
    reactance_ohm=LOAD_REACTANCE,
)
def test_passive_feed_line_never_reports_positive_gain_or_negative_loss(
    length_m: float,
    velocity_factor: float,
    loss_db_per_100m: float,
    frequency_hz: float,
    resistance_ohm: float,
    reactance_ohm: float,
) -> None:
    line = FeedLine(
        characteristic_impedance_ohm=50.0,
        length_m=length_m,
        velocity_factor=velocity_factor,
        matched_loss_db_per_100m=loss_db_per_100m,
    )
    load = complex(resistance_ohm, reactance_ohm)
    cascade = line.abcd(frequency_hz)

    gain = transducer_gain_db(cascade, 50.0, load)
    loss = dissipative_loss_db(cascade, 50.0, load)

    assert gain <= 1e-9
    assert loss >= -1e-9
    if math.isfinite(gain):
        assert math.isfinite(loss)


@settings(max_examples=100, deadline=None)
@given(
    frequency_hz=FREQUENCY_HZ,
    resistance_ohm=LOAD_RESISTANCE,
    reactance_ohm=LOAD_REACTANCE,
)
def test_link_budget_balances_without_a_feed_line_or_network(
    frequency_hz: float,
    resistance_ohm: float,
    reactance_ohm: float,
) -> None:
    load = complex(resistance_ohm, reactance_ohm)
    spec = SimulationSpec(frequency_plan=FrequencyPlan.single(frequency_hz))

    budget = link_budget(
        antenna_impedance_ohm=load,
        frequency_hz=frequency_hz,
        spec=spec,
    )

    assert budget.input_impedance_ohm == pytest.approx(load)
    assert budget.mismatch_loss_db >= 0.0
    assert budget.total_loss_db + budget.transducer_gain_db == pytest.approx(
        0.0,
        abs=1e-9,
    )
