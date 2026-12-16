# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Shared wavelength and empirical starting-point formulas.

The factors below are deliberately explicit and documented in
`docs/ANTENNA_DESIGN_ESTIMATORS.md`. They are starting heuristics, not
universal resonant-length guarantees.
"""

from __future__ import annotations

from ..common import units

# ARRL Antenna Book, practical half-wave dipole end-effect discussion.
END_EFFECT_FACTOR = 0.95
HALF_WAVE_FACTOR = 0.5 * END_EFFECT_FACTOR
QUARTER_WAVE_FACTOR = 0.25 * END_EFFECT_FACTOR
FIVE_EIGHTH_WAVE_FACTOR = 0.625 * END_EFFECT_FACTOR
# AntennaDesk application preset calibrated with NEC-2 for the closed thin-wire
# polygon used by the loop model.  A polygon needs slightly more conductor than
# the ideal 1.0λ circular loop, and the correction grows as the side count
# falls.  The coefficients are documented in docs/ANTENNA_DESIGN_ESTIMATORS.md.
LOOP_POLYGON_BASE_FACTOR = 1.02895
LOOP_POLYGON_SIDES_FACTOR = 0.05028
LOOP_POLYGON_SIDES_SQUARED_FACTOR = 0.09665
FOLDED_SPACING_FACTOR = 0.02
RADIAL_LENGTH_FACTOR = 0.25
J_POLE_STUB_FACTOR = QUARTER_WAVE_FACTOR

RINGO_REFERENCE_FREQUENCY_HZ = 50_100_000.0

SOURCE_ARRL_DIPOLE = "arrl.antenna_book.dipole.end_effect"
SOURCE_ARRL_LOOP = "arrl.antenna_book.loop.resonant_circumference"
SOURCE_ARRL_VERTICAL = "arrl.antenna_book.vertical.quarter_wave"
SOURCE_ARRL_EFHW = "arrl.efhw.kit"
SOURCE_M0UKD_J_POLE = "m0ukd.j_pole_slim_jim.calculator"
SOURCE_PA9X_EFHW = "pa9x.efhw.counterpoise"
SOURCE_NBS_YAGI = "nbs.tn688.five_element"
SOURCE_CEBIK_MOXON = "cebik.moxon_review.table1"
SOURCE_G3TXQ_HEXBEAM = "g3txq.broadband_hexbeam.20m_reference"
SOURCE_G3TXQ_COBWEB = "g3txq.cobweb.five_band_table"
SOURCE_N6NB_QUAGI = "n6nb.quagi.qst_1977_1978"
SOURCE_CEBIK_QUAGI = "cebik.quagi_vs_yagi_2m"
SOURCE_CEBIK_ZL_SPECIAL = "cebik.zl_special.phase3"
SOURCE_DK7ZB_HB9CV = "dk7zb.hb9cv.fa_12_97"
SOURCE_K9AY_QST_1997 = "k9ay.terminated_loop.qst_1997"
SOURCE_K6SE_FLAG_PENNANT = "k6se.flag_pennant.qst_2000"
SOURCE_PA3A_K9AY = "pa3a.k9ay.eznec"
SOURCE_I3RKE_TRAPPED_VERTICAL = "i3rke.trapped_vertical.arivv_2020"
SOURCE_K2GU_TRAPPED_VERTICAL = "k2gu.w3dzz.antentop_006_2004"
SOURCE_M2_EB432_EGGBEATER = "m2.eb432_rk70cm.manual_2015"
SOURCE_M2_EB144_EGGBEATER = "m2.eb144_rk2m.manual_2018"
SOURCE_ANTENNA_TEST_LAB_EB432 = "antenna_test_lab.eb432_rk70cm.2018"
SOURCE_CEBIK_TURNSTILE_QEX = "cebik.turnstile.qex_2002"
SOURCE_CEBIK_TURNSTILE_ANTENNEX = "cebik.turnstile.antennex_2000"
SOURCE_ARRL_QUAGI_432 = "arrl.antenna_book.quagi_432_table19"
SOURCE_CEBIK_T2FD = "cebik.t2fd.wide_long"
SOURCE_DL6WU_YAGI = "cebik.dl6wu.32_element_rsgb"
SOURCE_VK2ZOI_FLOWER_POT = "vk2zoi.flower_pot.half_wave_rows"
SOURCE_VK4PK_6M_FLOWER_POT = "vk4pk.6m_flower_pot.construction"
SOURCE_APPLICATION_PRESET = "antennadesk.heuristic.application_preset"


def wavelength_m(frequency_hz: float) -> float:
    return units.wavelength_m(frequency_hz)


def half_wave_length_m(frequency_hz: float) -> float:
    return wavelength_m(frequency_hz) * HALF_WAVE_FACTOR


def frequency_for_half_wave_length(length_m: float) -> float:
    """Return the approximate half-wave frequency for a wire length."""

    if length_m <= 0.0:
        raise ValueError("length_m must be positive")
    return units.SPEED_OF_LIGHT_M_PER_S * HALF_WAVE_FACTOR / length_m


def loop_resonance_factor(sides: int) -> float:
    """Return the polygon correction for a closed loop with ``sides`` sides."""

    if sides < 3:
        raise ValueError("a loop requires at least 3 sides")
    inverse = 1.0 / sides
    return (
        LOOP_POLYGON_BASE_FACTOR
        + LOOP_POLYGON_SIDES_FACTOR * inverse
        + LOOP_POLYGON_SIDES_SQUARED_FACTOR * inverse * inverse
    )


def loop_circumference_m(frequency_hz: float, sides: int = 16) -> float:
    return wavelength_m(frequency_hz) * loop_resonance_factor(sides)


def quarter_wave_length_m(frequency_hz: float) -> float:
    return wavelength_m(frequency_hz) * QUARTER_WAVE_FACTOR


def five_eighth_wave_length_m(frequency_hz: float) -> float:
    return wavelength_m(frequency_hz) * FIVE_EIGHTH_WAVE_FACTOR


def default_radial_length_m(frequency_hz: float) -> float:
    return wavelength_m(frequency_hz) * RADIAL_LENGTH_FACTOR
