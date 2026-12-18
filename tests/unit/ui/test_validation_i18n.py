# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Boundary translation of domain validation errors."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import replace

import pytest

from antennadesk.domain.antennas.biquad import BiquadParameters
from antennadesk.domain.antennas.cobweb import CobwebParameters
from antennadesk.domain.antennas.endfed import EndFedParameters
from antennadesk.domain.antennas.fan_dipole import FanDipoleParameters, FanElement
from antennadesk.domain.antennas.inverted_v import InvertedVParameters
from antennadesk.domain.antennas.j_pole import JPoleParameters
from antennadesk.domain.antennas.loaded_dipole import LoadedDipoleParameters
from antennadesk.domain.antennas.log_periodic import LogPeriodicParameters
from antennadesk.domain.antennas.magnetic_loop import MagneticLoopParameters
from antennadesk.domain.antennas.phased_vertical import PhasedVerticalParameters
from antennadesk.domain.antennas.scv import ScvKind, ScvParameters
from antennadesk.domain.antennas.t2fd import T2FDParameters
from antennadesk.domain.antennas.trap_dipole import TrapDipoleParameters
from antennadesk.domain.antennas.trap_yagi import TrapYagiParameters
from antennadesk.domain.antennas.vertical import VerticalParameters
from antennadesk.domain.antennas.yagi import YagiMatchType, nbs_five_element
from antennadesk.domain.antennas.zepp import ZeppParameters
from antennadesk.domain.common.validation import Diagnostic, DomainValidationError, Severity
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.validation_i18n import translate_validation_error

ENGLISH_FRAGMENTS = (" must ", " the ", " from ", " with ", " wires", " feed ")


def _capture(call: Callable[[], object]) -> ValueError:
    with pytest.raises(ValueError) as error:
        call()
    return error.value


CASES: list[tuple[str, Callable[[], object], str]] = [
    (
        "trap high band order",
        lambda: TrapDipoleParameters(
            frequency_hz=7_100_000.0,
            high_band_frequency_hz=7_000_000.0,
            inner_length_m=10.0,
            outer_length_m=3.0,
            trap_frequency_hz=14_100_000.0,
            trap_inductance_h=5e-6,
        ),
        "frecuencia",
    ),
    (
        "vertical coil offset",
        lambda: VerticalParameters(
            frequency_hz=7_100_000.0,
            height_m=5.0,
            loading_coil_enabled=True,
            loading_coil_offset_m=8.0,
            loading_coil_inductance_h=10e-6,
        ),
        "bobina",
    ),
    (
        "inverted V below ground",
        lambda: InvertedVParameters(
            frequency_hz=7_100_000.0,
            leg_length_m=10.0,
            apex_height_m=1.0,
        ),
        "V invertida",
    ),
    (
        "J-pole feed offset",
        lambda: JPoleParameters(
            frequency_hz=144_000_000.0,
            radiator_height_m=1.5,
            stub_length_m=0.5,
            spacing_m=0.05,
            feed_offset_m=0.8,
        ),
        "alimentación",
    ),
    (
        "loaded dipole link offset",
        lambda: LoadedDipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            link_offset_m=15.0,
        ),
        "uniones",
    ),
    (
        "magnetic loop sides",
        lambda: MagneticLoopParameters(
            frequency_hz=7_100_000.0,
            diameter_m=1.0,
            sides=3,
        ),
        "lados",
    ),
    (
        "fan dipole below ground",
        lambda: FanDipoleParameters(
            frequency_hz=7_100_000.0,
            elements=(FanElement(10.0, included_angle_deg=90.0),),
            apex_height_m=1.0,
        ),
        "abanico",
    ),
    (
        "end-fed feed section",
        lambda: EndFedParameters(
            frequency_hz=7_100_000.0,
            length_m=20.0,
            feed_section_length_m=20.0,
        ),
        "sección de alimentación",
    ),
    (
        "SCV feed offset",
        lambda: ScvParameters(
            frequency_hz=7_100_000.0,
            kind=ScvKind.HALF_SQUARE,
            horizontal_length_m=5.0,
            vertical_height_m=5.0,
            feed_offset_m=8.0,
        ),
        "alimentación",
    ),
    (
        "T2FD band order",
        lambda: T2FDParameters(
            frequency_hz=7_100_000.0,
            highest_frequency_hz=7_000_000.0,
            length_m=10.0,
            spacing_m=0.1,
        ),
        "frecuencia",
    ),
    (
        "Zepp conductor spacing",
        lambda: ZeppParameters(
            frequency_hz=7_100_000.0,
            radiator_length_m=10.0,
            matching_section_length_m=3.0,
            spacing_m=0.001,
        ),
        "separación",
    ),
    (
        "Biquad reflector spacing",
        lambda: BiquadParameters(
            frequency_hz=144_000_000.0,
            loop_side_m=0.5,
            reflector_spacing_m=0.001,
        ),
        "separación",
    ),
    (
        "phased vertical spacing",
        lambda: PhasedVerticalParameters(
            frequency_hz=7_100_000.0,
            height_m=5.0,
            spacing_m=0.0001,
            radial_count=0,
            radial_length_m=0.0,
        ),
        "separación",
    ),
    (
        "log-periodic band order",
        lambda: LogPeriodicParameters(
            frequency_low_hz=30_000_000.0,
            frequency_high_hz=14_000_000.0,
            longest_element_length_m=10.0,
            tau=0.9,
            sigma=0.05,
        ),
        "frecuencia",
    ),
    (
        "Cobweb electrical scale",
        lambda: CobwebParameters(electrical_length_scale=2.0),
        "escala",
    ),
    (
        "trap Yagi high band",
        lambda: TrapYagiParameters(
            frequency_hz=7_100_000.0,
            high_band_frequency_hz=7_000_000.0,
            driven_length_m=10.0,
            reflector_spacing_m=4.0,
            trap_inset_m=3.0,
            trap_frequency_hz=14_100_000.0,
            trap_inductance_h=5e-6,
        ),
        "frecuencia",
    ),
    (
        "gamma rod length",
        lambda: replace(
            nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0),
            match_type=YagiMatchType.GAMMA,
            match_length_m=10.0,
        ),
        "varilla gamma",
    ),
    (
        "gamma spacing clearance",
        lambda: replace(
            nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0),
            match_type=YagiMatchType.GAMMA,
            match_spacing_m=0.001,
        ),
        "adaptador gamma",
    ),
]


@pytest.mark.parametrize(("name", "call", "expected"), CASES)
def test_real_domain_validation_error_is_translated(
    name: str,
    call: Callable[[], object],
    expected: str,
) -> None:
    error = _capture(call)
    translated = translate_validation_error(error, Translator(Language.SPANISH))

    assert translated != str(error), name
    assert expected.lower() in translated.lower(), (name, translated)
    assert "error." not in translated
    assert "help." not in translated
    for fragment in ENGLISH_FRAGMENTS:
        assert fragment not in translated.lower(), (name, translated)


def test_unknown_domain_message_uses_a_fully_spanish_fallback() -> None:
    translated = translate_validation_error(
        ValueError("some internal English phrase that is not mapped"),
        Translator(Language.SPANISH),
    )

    assert translated
    assert "some internal" not in translated.lower()
    for fragment in ENGLISH_FRAGMENTS:
        assert fragment not in translated.lower(), translated


def test_english_validation_keeps_the_domain_message() -> None:
    error = ValueError("sides must be between 3 and 12")

    assert translate_validation_error(error, Translator(Language.ENGLISH)) == str(error)


def test_domain_validation_error_uses_a_translated_diagnostic_code() -> None:
    error = DomainValidationError(
        (
            Diagnostic(
                code="antenna.wires.empty",
                severity=Severity.ERROR,
                message="The antenna has no wires.",
            ),
        )
    )

    translated = translate_validation_error(error, Translator(Language.SPANISH))

    assert "La antena no tiene hilos." in translated


def test_gamma_solver_policy_diagnostic_is_translated_to_spanish() -> None:
    error = DomainValidationError(
        (
            Diagnostic(
                code="solver.full_wave_gamma_requires_momwire",
                severity=Severity.ERROR,
                message="full-wave gamma match requires MoMWire",
            ),
        )
    )

    translated = translate_validation_error(error, Translator(Language.SPANISH))

    assert "MoMWire" in translated
    assert "L/Pi/T" in translated
    assert "equivalent matching" not in translated.lower()
