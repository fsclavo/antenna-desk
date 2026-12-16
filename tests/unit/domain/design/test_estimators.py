# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest

from antennadesk.domain.antennas.custom import ANTENNA_TYPE_CUSTOM
from antennadesk.domain.antennas.dipole import DipoleOrientation
from antennadesk.domain.antennas.eggbeater import (
    EggbeaterParameters,
    EggbeaterPreset,
    EggbeaterVariant,
    eggbeater_parameters,
)
from antennadesk.domain.antennas.endfed import EndFedParameters, EndFedPreset
from antennadesk.domain.antennas.fan_dipole import FanDipoleParameters
from antennadesk.domain.antennas.hexbeam import (
    HexbeamParameters,
    published_hexbeam_parameters,
)
from antennadesk.domain.antennas.j_pole import JPoleParameters
from antennadesk.domain.antennas.loop import LoopParameters
from antennadesk.domain.antennas.moxon import MoxonParameters, moxon_20m_wire
from antennadesk.domain.antennas.phased_beam import (
    PhasedBeamParameters,
    PhasedBeamVariant,
    phased_beam_parameters,
)
from antennadesk.domain.antennas.polarization import Polarization
from antennadesk.domain.antennas.quad_beam import QuadBeamParameters
from antennadesk.domain.antennas.quagi import (
    QuagiParameters,
    QuagiPreset,
    quagi_parameters,
)
from antennadesk.domain.antennas.terminated_loop import (
    TerminatedLoopParameters,
    TerminatedLoopPreset,
    TerminatedLoopVariant,
    terminated_loop_parameters,
)
from antennadesk.domain.antennas.vertical import VerticalParameters
from antennadesk.domain.antennas.yagi import YagiParameters
from antennadesk.domain.design import (
    Confidence,
    DesignIntent,
    LoopShape,
    UnsupportedEstimateError,
    VerticalForm,
    estimate_intent,
)
from antennadesk.domain.design.estimators import (
    SUPPORTED_ESTIMATOR_TYPES,
    estimator_type_for,
    supports_estimation,
)
from antennadesk.domain.design.formulas import (
    HALF_WAVE_FACTOR,
    half_wave_length_m,
    loop_circumference_m,
    quarter_wave_length_m,
    wavelength_m,
)


def _intent(antenna_type: str, frequency_hz: float = 7_100_000.0, **kwargs: object):
    return DesignIntent(frequency_hz=frequency_hz, antenna_type=antenna_type, **kwargs)


def test_dipole_estimate_uses_half_wave_and_orientation() -> None:
    estimate = estimate_intent(
        _intent(
            "wire_dipole",
            height_m=12.0,
            orientation=DipoleOrientation.VERTICAL,
        )
    )

    from antennadesk.domain.antennas.dipole import DipoleParameters

    assert isinstance(estimate.parameters, DipoleParameters)
    assert estimate.parameters.total_length_m == pytest.approx(
        wavelength_m(7_100_000.0) * HALF_WAVE_FACTOR
    )
    assert estimate.parameters.orientation is DipoleOrientation.VERTICAL
    assert estimate.confidence is Confidence.EMPIRICAL
    assert estimate.source_ids


def test_loop_estimate_uses_shape_side_count() -> None:
    delta = estimate_intent(_intent("loop", loop_shape=LoopShape.DELTA))
    quad = estimate_intent(_intent("loop", loop_shape=LoopShape.QUAD))

    assert isinstance(delta.parameters, LoopParameters)
    assert isinstance(quad.parameters, LoopParameters)
    assert delta.parameters.sides == 3
    assert quad.parameters.sides == 4
    assert delta.parameters.transformer_ratio == pytest.approx(2.0)
    assert quad.parameters.transformer_ratio == pytest.approx(2.0)
    assert delta.parameters.circumference_m == pytest.approx(
        loop_circumference_m(7_100_000.0, sides=3)
    )
    assert quad.parameters.circumference_m == pytest.approx(
        loop_circumference_m(7_100_000.0, sides=4)
    )
    assert "estimator.warning.loop_matching" in delta.warnings


def test_quad_beam_estimate_uses_quarter_wave_side_and_fifth_wave_spacing() -> None:
    frequency = 144_000_000.0
    estimate = estimate_intent(
        _intent(
            "quad_beam",
            frequency_hz=frequency,
            height_m=8.0,
            quad_beam_elements=2,
        )
    )

    assert isinstance(estimate.parameters, QuadBeamParameters)
    assert estimate.parameters.loop_side_m == pytest.approx(quarter_wave_length_m(frequency))
    assert estimate.parameters.reflector_spacing_m == pytest.approx(wavelength_m(frequency) * 0.2)
    assert estimate.parameters.height_m == pytest.approx(8.0)
    assert estimate.parameters.element_count == 2
    assert estimate.parameters.transformer_ratio == pytest.approx(4.0)
    assert estimate.confidence is Confidence.HEURISTIC
    assert "estimator.warning.quad_beam_tuning" in estimate.warnings

    three = estimate_intent(
        _intent(
            "quad_beam",
            frequency_hz=frequency,
            quad_beam_elements=3,
        )
    ).parameters

    assert isinstance(three, QuadBeamParameters)
    assert three.element_count == 3
    assert three.transformer_ratio == pytest.approx(2.0)


def test_phased_beam_estimate_uses_published_anchors_and_limitations() -> None:
    ten = estimate_intent(_intent("phased_beam", 28_500_000.0, height_m=10.0))
    two = estimate_intent(_intent("phased_beam", 145_000_000.0, height_m=6.0))
    six = estimate_intent(_intent("phased_beam", 50_000_000.0, height_m=8.0))

    assert isinstance(ten.parameters, PhasedBeamParameters)
    assert ten.parameters.variant is PhasedBeamVariant.ZL_SPECIAL
    reference = phased_beam_parameters()
    assert ten.parameters.forward_length_m == pytest.approx(reference.forward_length_m)
    assert ten.confidence is Confidence.REFERENCE_SCALED
    assert "cebik.zl_special.phase3" in ten.source_ids
    assert "estimator.assumption.phased_beam_published_radius" in ten.assumptions
    assert "estimator.warning.phased_beam_out_of_range" not in ten.warnings
    assert ten.rows

    assert isinstance(two.parameters, PhasedBeamParameters)
    assert two.parameters.variant is PhasedBeamVariant.HB9CV
    assert two.confidence is Confidence.REFERENCE_SCALED
    assert "dk7zb.hb9cv.fa_12_97" in two.source_ids
    assert "estimator.warning.hb9cv_match_not_modeled" in two.warnings
    assert two.parameters.phase_line_impedance_ohm is None

    assert isinstance(six.parameters, PhasedBeamParameters)
    assert six.parameters.variant is PhasedBeamVariant.HB9CV
    assert six.confidence is Confidence.REFERENCE_SCALED


def test_phased_beam_estimate_is_heuristic_outside_published_anchors() -> None:
    estimate = estimate_intent(_intent("phased_beam", 1_800_000.0, height_m=20.0))

    assert isinstance(estimate.parameters, PhasedBeamParameters)
    assert estimate.parameters.variant is PhasedBeamVariant.ZL_SPECIAL
    assert estimate.confidence is Confidence.HEURISTIC
    assert "estimator.warning.phased_beam_out_of_range" in estimate.warnings


def test_terminated_loop_estimate_uses_published_anchors_and_variants() -> None:
    k9ay = estimate_intent(_intent("terminated_loop", 1_825_000.0, terminated_loop_variant="k9ay"))
    assert isinstance(k9ay.parameters, TerminatedLoopParameters)
    reference = terminated_loop_parameters(TerminatedLoopPreset.K9AY_160M)
    assert k9ay.parameters.variant is TerminatedLoopVariant.K9AY
    assert k9ay.parameters.width_m == pytest.approx(reference.width_m)
    assert k9ay.parameters.height_m == pytest.approx(reference.height_m)
    assert k9ay.parameters.termination_resistance_ohm == pytest.approx(390.0)
    assert k9ay.parameters.transformer_ratio == pytest.approx(9.0)
    assert k9ay.confidence is Confidence.REFERENCE_SCALED
    assert k9ay.method_id == "terminated_loop.published_reference_scaled"
    assert "k9ay.terminated_loop.qst_1997" in k9ay.source_ids
    assert "pa3a.k9ay.eznec" in k9ay.source_ids
    assert "estimator.assumption.terminated_loop_broadband" in k9ay.assumptions
    assert "estimator.assumption.terminated_loop_published_radius" in k9ay.assumptions
    assert "estimator.warning.terminated_loop_out_of_range" not in k9ay.warnings

    k9ay80 = estimate_intent(_intent("terminated_loop", 3_505_000.0))
    assert isinstance(k9ay80.parameters, TerminatedLoopParameters)
    assert k9ay80.parameters.width_m == pytest.approx(reference.width_m)
    assert k9ay80.parameters.termination_resistance_ohm == pytest.approx(560.0)
    assert k9ay80.confidence is Confidence.REFERENCE_SCALED

    flag = estimate_intent(_intent("terminated_loop", 1_825_000.0, terminated_loop_variant="flag"))
    assert isinstance(flag.parameters, TerminatedLoopParameters)
    assert flag.parameters.variant is TerminatedLoopVariant.FLAG
    assert flag.parameters.width_m == pytest.approx(29.0 * 0.3048)
    assert flag.parameters.termination_resistance_ohm == pytest.approx(900.0)
    assert flag.parameters.transformer_ratio == pytest.approx(16.0)
    assert flag.source_ids == ("k6se.flag_pennant.qst_2000",)
    assert flag.confidence is Confidence.REFERENCE_SCALED

    pennant = estimate_intent(
        _intent("terminated_loop", 3_505_000.0, terminated_loop_variant="pennant")
    )
    assert isinstance(pennant.parameters, TerminatedLoopParameters)
    assert pennant.parameters.variant is TerminatedLoopVariant.PENNANT
    assert pennant.parameters.loop_wire_length_m == pytest.approx(
        terminated_loop_parameters(TerminatedLoopPreset.PENNANT_160M).loop_wire_length_m
    )
    assert pennant.parameters.bottom_height_m >= 2.0


def test_eggbeater_estimate_uses_published_anchors_and_variant() -> None:
    seventy = estimate_intent(_intent("eggbeater", 432_000_000.0))
    assert isinstance(seventy.parameters, EggbeaterParameters)
    reference = eggbeater_parameters(EggbeaterPreset.EGGBEATER_70CM_M2)
    assert seventy.parameters.variant is EggbeaterVariant.EGGBEATER
    assert seventy.parameters.loop_circumference_m == pytest.approx(reference.loop_circumference_m)
    assert seventy.parameters.reflector_radial_length_m == pytest.approx(
        reference.reflector_radial_length_m
    )
    assert seventy.confidence is Confidence.REFERENCE_SCALED
    assert seventy.method_id == "eggbeater.published_reference_scaled"
    assert "m2.eb432_rk70cm.manual_2015" in seventy.source_ids
    assert "antenna_test_lab.eb432_rk70cm.2018" in seventy.source_ids
    assert "estimator.assumption.eggbeater_published_anchor" in seventy.assumptions
    assert "estimator.warning.eggbeater_ideal_harness" in seventy.warnings

    two = estimate_intent(_intent("eggbeater", 145_000_000.0))
    assert isinstance(two.parameters, EggbeaterParameters)
    assert two.parameters.loop_circumference_m == pytest.approx(
        3.141592653589793 * 0.7112, rel=1e-5
    )
    assert two.confidence is Confidence.HEURISTIC
    assert "estimator.warning.eggbeater_2m_derived" in two.warnings
    assert "m2.eb144_rk2m.manual_2018" in two.source_ids

    turnstile = estimate_intent(_intent("eggbeater", 50_500_000.0, eggbeater_variant="turnstile"))
    assert isinstance(turnstile.parameters, EggbeaterParameters)
    assert turnstile.parameters.variant is EggbeaterVariant.TURNSTILE
    assert turnstile.parameters.dipole_length_m == pytest.approx(111.6 * 0.0254)
    assert turnstile.parameters.phase_line_impedance_ohm == pytest.approx(70.0)
    assert turnstile.confidence is Confidence.REFERENCE_SCALED
    assert "cebik.turnstile.qex_2002" in turnstile.source_ids
    assert "estimator.assumption.eggbeater_turnstile_published" in turnstile.assumptions

    heuristic = estimate_intent(_intent("eggbeater", 146_000_000.0, eggbeater_variant="turnstile"))
    assert heuristic.confidence is Confidence.HEURISTIC
    assert "estimator.warning.eggbeater_no_exact_anchor" in heuristic.warnings
    assert heuristic.parameters.dipole_length_m == pytest.approx(
        0.4775 * wavelength_m(146_000_000.0)
    )
    assert heuristic.parameters.height_m == pytest.approx(wavelength_m(146_000_000.0))
    tall = estimate_intent(
        _intent(
            "eggbeater",
            146_000_000.0,
            eggbeater_variant="turnstile",
            base_height_m=7.5,
        )
    )
    assert tall.parameters.height_m == pytest.approx(7.5)


def test_turnstile_heuristic_keeps_thick_wire_clear_of_crossing() -> None:
    thick = 0.44 * 0.0254 / 2.0
    estimate = estimate_intent(
        _intent(
            "eggbeater",
            146_000_000.0,
            eggbeater_variant="turnstile",
            wire_radius_m=thick,
        )
    )
    parameters = estimate.parameters
    assert isinstance(parameters, EggbeaterParameters)
    assert parameters.wire_radius_m == pytest.approx(thick)
    assert parameters.crossing_separation_m > 2.0 * thick
    assert parameters.crossing_separation_m == pytest.approx(2.0 * thick + 0.001)


def test_terminated_loop_estimate_is_heuristic_outside_the_reference_band() -> None:
    estimate = estimate_intent(
        _intent(
            "terminated_loop",
            7_100_000.0,
            terminated_loop_variant="k9ay",
            height_m=12.0,
        )
    )
    assert isinstance(estimate.parameters, TerminatedLoopParameters)
    assert estimate.confidence is Confidence.HEURISTIC
    assert "estimator.warning.terminated_loop_out_of_range" in estimate.warnings
    assert "estimator.assumption.height_and_ground" in estimate.assumptions
    assert estimate.tolerance_m == pytest.approx(estimate.parameters.width_m * 0.10)
    reference = terminated_loop_parameters(TerminatedLoopPreset.K9AY_80M)
    assert estimate.parameters.width_m == pytest.approx(reference.width_m * 3.505 / 7.1)


def test_quagi_estimate_scales_the_published_2m_and_70cm_references() -> None:
    two_m = estimate_intent(
        _intent(
            "quagi",
            frequency_hz=146_000_000.0,
            height_m=8.0,
            polarization=Polarization.VERTICAL,
        )
    )
    seventy_cm = estimate_intent(
        _intent(
            "quagi",
            frequency_hz=432_000_000.0,
            height_m=6.0,
        )
    )

    assert isinstance(two_m.parameters, QuagiParameters)
    reference = quagi_parameters(QuagiPreset.WB4WEN_7_2M, height_m=8.0)
    assert two_m.parameters.element_count == 7
    assert two_m.parameters.reflector_side_m == pytest.approx(reference.reflector_side_m)
    assert two_m.parameters.driven_side_m == pytest.approx(reference.driven_side_m)
    assert two_m.parameters.directors == reference.directors
    assert two_m.parameters.height_m == pytest.approx(8.0)
    assert two_m.parameters.polarization is Polarization.VERTICAL
    assert two_m.confidence is Confidence.REFERENCE_SCALED
    assert "cebik.quagi_vs_yagi_2m" in two_m.source_ids
    assert "estimator.assumption.quagi_published_radii" in two_m.assumptions
    assert "estimator.warning.starting_point" in two_m.warnings
    assert "estimator.warning.quagi_out_of_range" not in two_m.warnings
    assert two_m.tolerance_m == pytest.approx(two_m.parameters.driven_side_m * 0.01)

    assert isinstance(seventy_cm.parameters, QuagiParameters)
    arrl = quagi_parameters(QuagiPreset.ARRL_15_70CM, height_m=6.0)
    assert seventy_cm.parameters.element_count == 15
    assert seventy_cm.parameters.reflector_side_m == pytest.approx(arrl.reflector_side_m)
    assert seventy_cm.parameters.driven_position_m == pytest.approx(arrl.driven_position_m)
    assert seventy_cm.confidence is Confidence.REFERENCE_SCALED
    assert "arrl.antenna_book.quagi_432_table19" in seventy_cm.source_ids


def test_quagi_estimate_raises_a_low_height_above_ground() -> None:
    estimate = estimate_intent(
        _intent(
            "quagi",
            frequency_hz=1_800_000.0,
            height_m=0.0,
        )
    )

    assert isinstance(estimate.parameters, QuagiParameters)
    assert estimate.parameters.lowest_point_m > 0.0
    assert estimate.parameters.height_m > estimate.parameters.reflector_side_m / 2.0
    assert estimate.confidence is Confidence.HEURISTIC
    assert "estimator.warning.quagi_out_of_range" in estimate.warnings


def test_quagi_estimate_is_heuristic_outside_the_published_anchor_ranges() -> None:
    estimate = estimate_intent(
        _intent(
            "quagi",
            frequency_hz=220_000_000.0,
            height_m=10.0,
        )
    )

    assert isinstance(estimate.parameters, QuagiParameters)
    assert estimate.confidence is Confidence.HEURISTIC
    assert "estimator.warning.quagi_out_of_range" in estimate.warnings
    assert estimate.tolerance_m == pytest.approx(estimate.parameters.driven_side_m * 0.05)


def test_vertical_estimate_supports_quarter_half_and_five_eighth() -> None:
    quarter = estimate_intent(
        _intent(
            "vertical",
            frequency_hz=146_000_000.0,
            vertical_form=VerticalForm.QUARTER_WAVE,
            radial_count=8,
        )
    )
    half = estimate_intent(
        _intent(
            "vertical",
            frequency_hz=146_000_000.0,
            vertical_form=VerticalForm.HALF_WAVE,
            radial_count=8,
        )
    )
    five_eighth = estimate_intent(
        _intent(
            "vertical",
            frequency_hz=146_000_000.0,
            vertical_form=VerticalForm.FIVE_EIGHTH_WAVE,
            radial_count=8,
        )
    )

    assert isinstance(quarter.parameters, VerticalParameters)
    assert isinstance(half.parameters, VerticalParameters)
    assert isinstance(five_eighth.parameters, VerticalParameters)
    assert quarter.parameters.height_m < half.parameters.height_m
    assert half.parameters.height_m < five_eighth.parameters.height_m
    assert half.parameters.height_m == pytest.approx(half_wave_length_m(146_000_000.0))
    assert half.method_id == "vertical.half_wave"
    assert quarter.parameters.radial_count == 8
    assert quarter.parameters.radial_length_m > 0.0
    assert any("vertical_matching" in warning for warning in half.warnings)
    assert any("vertical_matching" in warning for warning in five_eighth.warnings)


def test_estimator_lengths_match_the_published_arrl_formulas() -> None:
    # ARRL practical formulas: L_ft = 468/f, 234/f, and 585/f for the dipole,
    # quarter-wave vertical, and 5/8-wave vertical respectively.
    frequency_hz = 7_100_000.0
    dipole = estimate_intent(_intent("wire_dipole", frequency_hz))
    quarter = estimate_intent(
        _intent(
            "vertical",
            frequency_hz,
            vertical_form=VerticalForm.QUARTER_WAVE,
            radial_count=4,
        )
    )
    five_eighth = estimate_intent(
        _intent(
            "vertical",
            frequency_hz,
            vertical_form=VerticalForm.FIVE_EIGHTH_WAVE,
            radial_count=4,
        )
    )
    feet_to_meters = 0.3048

    assert dipole.parameters.total_length_m == pytest.approx(
        468.0 * feet_to_meters * 1e6 / frequency_hz,
        rel=0.005,
    )
    assert quarter.parameters.height_m == pytest.approx(
        234.0 * feet_to_meters * 1e6 / frequency_hz,
        rel=0.005,
    )
    assert five_eighth.parameters.height_m == pytest.approx(
        585.0 * feet_to_meters * 1e6 / frequency_hz,
        rel=0.005,
    )


def test_inverted_v_total_length_matches_the_published_120_degree_rule() -> None:
    # ARRL, "Wire Antennas for the Beginner": 120-degree inverted-V total
    # length is 465.6/f_MHz feet.
    frequency_hz = 7_100_000.0
    estimate = estimate_intent(
        _intent(
            "inverted_v",
            frequency_hz,
            height_m=20.0,
            included_angle_deg=120.0,
        )
    )

    published_length_m = 465.6 * 0.3048 * 1e6 / frequency_hz
    assert 2.0 * estimate.parameters.leg_length_m == pytest.approx(
        published_length_m,
        rel=0.01,
    )


def test_inverted_v_and_fan_estimates_keep_angle_and_bands() -> None:
    inverted = estimate_intent(_intent("inverted_v", included_angle_deg=90.0, height_m=12.0))
    fan = estimate_intent(
        _intent(
            "fan_dipole",
            fan_bands_hz=(7_100_000.0, 14_100_000.0),
            included_angle_deg=110.0,
        )
    )

    assert inverted.parameters.leg_length_m > 0.0
    assert inverted.parameters.included_angle_deg == pytest.approx(90.0)
    assert isinstance(fan.parameters, FanDipoleParameters)
    assert fan.parameters.frequency_hz == pytest.approx(7_100_000.0)
    assert len(fan.parameters.elements) == 2
    angles = [element.included_angle_deg for element in fan.parameters.elements]
    assert angles == pytest.approx([110.0, 90.0])


def test_inverted_v_estimate_flattens_the_angle_to_stay_above_ground() -> None:
    estimate = estimate_intent(
        _intent(
            "inverted_v",
            frequency_hz=1_800_000.0,
            height_m=10.0,
            included_angle_deg=120.0,
        )
    )

    assert estimate.parameters.end_height_m >= 0.0
    assert estimate.parameters.included_angle_deg > 120.0
    assert "estimator.warning.inverted_v_angle_increased" in estimate.warnings


def test_fan_dipole_estimate_uses_distinct_angles_above_ground() -> None:
    estimate = estimate_intent(
        _intent(
            "fan_dipole",
            frequency_hz=1_800_000.0,
            fan_bands_hz=(1_800_000.0, 3_500_000.0),
            height_m=10.0,
            included_angle_deg=120.0,
        )
    )

    parameters = estimate.parameters
    angles = [element.included_angle_deg for element in parameters.elements]
    assert len(set(angles)) == len(angles)
    assert all(parameters.element_end_height_m(element) >= 0.0 for element in parameters.elements)
    assert "estimator.warning.fan_angle_increased" in estimate.warnings


def test_endfed_estimate_clamps_an_unreachable_end_height() -> None:
    estimate = estimate_intent(
        _intent(
            "endfed",
            frequency_hz=28_500_000.0,
            height_m=10.0,
            end_height_m=2.0,
        )
    )

    parameters = estimate.parameters
    assert parameters.end_height_m == pytest.approx(10.0 - half_wave_length_m(28_500_000.0))
    assert "estimator.warning.endfed_end_height_clamped" in estimate.warnings


def test_j_pole_feed_offset_stays_inside_the_stub() -> None:
    estimate = estimate_intent(_intent("j_pole", frequency_hz=146_000_000.0, folded=True))
    parameters = estimate.parameters

    assert isinstance(parameters, JPoleParameters)
    assert 0.0 < parameters.feed_offset_m < parameters.stub_length_m
    assert parameters.folded is True


def test_j_pole_uses_total_three_quarter_wave_height() -> None:
    estimate = estimate_intent(_intent("j_pole", frequency_hz=146_000_000.0, folded=False))
    parameters = estimate.parameters

    assert isinstance(parameters, JPoleParameters)
    assert parameters.folded is False
    assert parameters.radiator_height_m == pytest.approx(
        half_wave_length_m(146_000_000.0) + quarter_wave_length_m(146_000_000.0)
    )
    assert parameters.feed_offset_m == pytest.approx(parameters.stub_length_m * 0.4)


def test_j_pole_matches_the_published_three_quarter_wave_rule() -> None:
    # M0UKD, "Slim Jim and J Pole calculator": a J pole is 0.75λ tall,
    # with a 0.5λ radiator and a 0.25λ matching stub. The project applies
    # the ARRL 0.95 end-effect factor used by the other wire estimators.
    frequency_hz = 146_000_000.0
    estimate = estimate_intent(_intent("j_pole", frequency_hz=frequency_hz, folded=False))
    parameters = estimate.parameters

    assert isinstance(parameters, JPoleParameters)
    wavelength = wavelength_m(frequency_hz)
    assert parameters.radiator_height_m == pytest.approx(0.75 * wavelength * 0.95, rel=0.01)
    assert parameters.stub_length_m == pytest.approx(0.25 * wavelength * 0.95, rel=0.01)
    assert "m0ukd.j_pole_slim_jim.calculator" in estimate.source_ids


def test_j_pole_overall_height_matches_the_arrl_two_metre_construction() -> None:
    # ARRL QST, Feb 2003, "The DBJ-1": the conventional 2 m ribbon J-pole
    # uses a 37.25 in radiator and a 16.5 in matching stub. The 10% tolerance
    # covers the twin-lead velocity factor, which the bare-wire estimator
    # does not model.
    frequency_hz = 146_000_000.0
    estimate = estimate_intent(_intent("j_pole", frequency_hz=frequency_hz, folded=False))
    parameters = estimate.parameters

    assert isinstance(parameters, JPoleParameters)
    published_height_m = (37.25 + 16.5) * 0.0254
    assert parameters.radiator_height_m == pytest.approx(published_height_m, rel=0.10)


def test_slim_jim_matches_the_published_two_metre_length() -> None:
    # F. Judd, G2BCX, "Slim Jim - 2 metre aerial", Practical Wireless, 1978:
    # about 60 inches overall at 145 MHz. Scale the published length to the
    # test frequency and allow 5% for the velocity factor and feed details.
    frequency_hz = 146_000_000.0
    estimate = estimate_intent(_intent("j_pole", frequency_hz=frequency_hz, folded=True))
    parameters = estimate.parameters

    assert isinstance(parameters, JPoleParameters)
    wavelength = wavelength_m(frequency_hz)
    assert parameters.radiator_height_m == pytest.approx(0.5 * wavelength * 0.95, rel=0.01)
    assert parameters.stub_length_m == pytest.approx(0.25 * wavelength * 0.95, rel=0.01)
    published_length_m = 60.0 * 0.0254 * 145_000_000.0 / frequency_hz
    overall_length_m = parameters.stub_length_m + parameters.gap_m + parameters.radiator_height_m
    assert overall_length_m == pytest.approx(published_length_m, rel=0.05)
    assert "m0ukd.j_pole_slim_jim.calculator" in estimate.source_ids


def test_yagi_supports_two_through_thirty_two_elements() -> None:
    for count in range(2, 33):
        estimate = estimate_intent(_intent("yagi", frequency_hz=144_000_000.0, yagi_elements=count))
        parameters = estimate.parameters

        assert isinstance(parameters, YagiParameters)
        assert len(parameters.elements) == count
        assert parameters.driven_index == 1
        assert [element.position_m for element in parameters.elements] == sorted(
            element.position_m for element in parameters.elements
        )
        assert estimate.method_id == "yagi.dl6wu_trimming_2_32"
        assert estimate.confidence is Confidence.REFERENCE_SCALED
        assert estimate.source_ids == ("cebik.dl6wu.32_element_rsgb",)

    with pytest.raises(ValueError):
        _intent("yagi", yagi_elements=1)
    with pytest.raises(UnsupportedEstimateError):
        estimate_intent(_intent("yagi", yagi_elements=33))


def test_moxon_estimate_rejects_a_wire_radius_that_does_not_clear_the_scaled_gap() -> None:
    with pytest.raises(UnsupportedEstimateError, match="wire radius"):
        estimate_intent(
            _intent(
                "moxon",
                frequency_hz=450_000_000.0,
                height_m=10.0,
                wire_radius_m=0.01,
            )
        )


def test_yagi_and_moxon_estimates_keep_the_requested_polarization() -> None:
    yagi = estimate_intent(
        _intent(
            "yagi",
            frequency_hz=144_000_000.0,
            height_m=8.0,
            polarization=Polarization.VERTICAL,
        )
    )
    moxon = estimate_intent(
        _intent(
            "moxon",
            frequency_hz=14_170_000.0,
            height_m=10.0,
            polarization=Polarization.VERTICAL,
        )
    )

    assert isinstance(yagi.parameters, YagiParameters)
    assert yagi.parameters.polarization is Polarization.VERTICAL
    assert isinstance(moxon.parameters, MoxonParameters)
    assert moxon.parameters.polarization is Polarization.VERTICAL
    assert (
        estimate_intent(
            _intent("moxon", frequency_hz=14_170_000.0, height_m=10.0)
        ).parameters.polarization
        is Polarization.HORIZONTAL
    )


def test_moxon_scales_the_published_reference() -> None:
    reference = moxon_20m_wire(height_m=10.0)
    estimate = estimate_intent(_intent("moxon", frequency_hz=14_170_000.0, height_m=10.0))
    parameters = estimate.parameters

    assert isinstance(parameters, MoxonParameters)
    assert parameters.width_m == pytest.approx(reference.width_m)
    assert parameters.depth_m == pytest.approx(reference.depth_m)
    assert parameters.reflector_tip_m == pytest.approx(reference.reflector_tip_m)
    assert parameters.driven_tip_m == pytest.approx(reference.driven_tip_m)
    assert estimate.confidence is Confidence.REFERENCE_SCALED
    assert estimate.assumptions == ("estimator.assumption.reference_scaling",)
    assert "estimator.warning.moxon_high_frequency" not in estimate.warnings


def test_moxon_estimate_outside_the_20m_band_is_heuristic() -> None:
    estimate = estimate_intent(
        _intent("moxon", frequency_hz=28_500_000.0, height_m=10.0, wire_radius_m=0.001)
    )

    assert estimate.confidence is Confidence.HEURISTIC
    assert "estimator.assumption.moxon_extrapolation" in estimate.assumptions
    assert "estimator.warning.moxon_high_frequency" in estimate.warnings
    assert estimate.tolerance_m >= estimate.parameters.gap_m
    assert estimate.tolerance_m == pytest.approx(estimate.parameters.width_m * 0.05)


def test_moxon_estimate_at_2_4_ghz_is_heuristic_and_radius_aware() -> None:
    estimate = estimate_intent(
        _intent(
            "moxon",
            frequency_hz=2_400_000_000.0,
            height_m=1.0,
            wire_radius_m=0.0002,
        )
    )

    assert estimate.confidence is Confidence.HEURISTIC
    assert "estimator.warning.moxon_high_frequency" in estimate.warnings
    assert estimate.tolerance_m >= estimate.parameters.gap_m
    assert estimate.parameters.gap_m > 4.0 * 0.0002


def test_moxon_estimate_rejects_a_gap_below_two_conductor_diameters() -> None:
    with pytest.raises(UnsupportedEstimateError, match="starting clearance"):
        estimate_intent(
            _intent(
                "moxon",
                frequency_hz=2_400_000_000.0,
                height_m=1.0,
                wire_radius_m=0.0005,
            )
        )


def test_custom_geometry_is_explicitly_unsupported() -> None:
    with pytest.raises(UnsupportedEstimateError):
        estimate_intent(_intent(ANTENNA_TYPE_CUSTOM))


def test_registry_covers_every_current_domain_antenna_type() -> None:
    from antennadesk.domain.antennas import (
        dipole,
        eggbeater,
        endfed,
        fan_dipole,
        folded_dipole,
        inverted_v,
        j_pole,
        loop,
        moxon,
        ocfd,
        phased_beam,
        quad_beam,
        quagi,
        ringo,
        terminated_loop,
        trapped_vertical,
        vertical,
        yagi,
    )

    modules = (
        dipole,
        eggbeater,
        endfed,
        fan_dipole,
        folded_dipole,
        inverted_v,
        j_pole,
        loop,
        moxon,
        ocfd,
        phased_beam,
        quad_beam,
        quagi,
        ringo,
        terminated_loop,
        trapped_vertical,
        vertical,
        yagi,
    )
    domain_types = {
        value
        for module in modules
        for name, value in vars(module).items()
        if name.startswith("ANTENNA_TYPE_") and isinstance(value, str)
    }

    assert domain_types <= SUPPORTED_ESTIMATOR_TYPES
    assert ANTENNA_TYPE_CUSTOM not in SUPPORTED_ESTIMATOR_TYPES


@pytest.mark.parametrize(
    ("antenna_type", "frequency_hz", "kwargs"),
    [
        ("wire_dipole", 7_100_000.0, {}),
        ("folded_dipole", 7_100_000.0, {}),
        ("loop", 7_100_000.0, {"loop_shape": LoopShape.QUAD}),
        ("vertical", 146_000_000.0, {"radial_count": 8}),
        ("inverted_v", 7_100_000.0, {"height_m": 20.0}),
        ("fan_dipole", 7_100_000.0, {"height_m": 20.0}),
        ("endfed", 7_100_000.0, {}),
        ("ocfd", 7_100_000.0, {}),
        ("j_pole", 146_000_000.0, {"folded": False}),
        ("j_pole", 146_000_000.0, {"folded": True}),
        ("ringo", 146_000_000.0, {}),
        ("quad_beam", 144_000_000.0, {"quad_beam_elements": 3}),
        ("quagi", 146_000_000.0, {}),
        ("quagi", 432_000_000.0, {}),
        ("phased_beam", 28_500_000.0, {}),
        ("phased_beam", 146_000_000.0, {}),
        ("phased_beam", 50_000_000.0, {}),
        ("yagi", 146_000_000.0, {"yagi_elements": 5}),
        ("moxon", 14_170_000.0, {}),
        ("hexbeam", 14_184_000.0, {}),
        ("t2fd", 7_100_000.0, {"highest_frequency_hz": 30_000_000.0}),
        ("terminated_loop", 1_825_000.0, {}),
        ("terminated_loop", 3_505_000.0, {"terminated_loop_variant": "flag"}),
        ("terminated_loop", 1_825_000.0, {"terminated_loop_variant": "pennant"}),
        ("eggbeater", 432_000_000.0, {}),
        ("eggbeater", 145_000_000.0, {}),
        ("eggbeater", 50_500_000.0, {"eggbeater_variant": "turnstile"}),
        ("eggbeater", 146_000_000.0, {"eggbeater_variant": "turnstile"}),
        (
            "trapped_vertical",
            7_100_000.0,
            {"trapped_vertical_bands_hz": (7_100_000.0, 14_200_000.0)},
        ),
        (
            "trapped_vertical",
            7_100_000.0,
            {
                "trapped_vertical_bands_hz": (
                    7_100_000.0,
                    14_200_000.0,
                    21_200_000.0,
                    28_500_000.0,
                )
            },
        ),
        (
            "trapped_vertical",
            7_100_000.0,
            {"trapped_vertical_bands_hz": (7_100_000.0, 14_200_000.0, 21_200_000.0)},
        ),
    ],
)
def test_every_supported_estimator_produces_a_valid_antenna(
    antenna_type: str,
    frequency_hz: float,
    kwargs: dict[str, object],
) -> None:
    estimate = estimate_intent(_intent(antenna_type, frequency_hz, **kwargs))
    model = estimate.parameters.to_antenna()

    assert model.wires
    assert all(wire.length_m > 0.0 for wire in model.wires)
    assert estimate.rows
    assert estimate.tolerance_m > 0.0
    assert estimate.source_ids
    assert estimate.confidence in {
        Confidence.PHYSICAL,
        Confidence.EMPIRICAL,
        Confidence.REFERENCE_SCALED,
        Confidence.HEURISTIC,
    }


def test_hexbeam_estimate_scales_the_published_20m_row() -> None:
    estimate = estimate_intent(_intent("hexbeam", 21_200_000.0))
    expected = published_hexbeam_parameters(frequency_hz=21_200_000.0)

    assert isinstance(estimate.parameters, HexbeamParameters)
    assert estimate.parameters.driver_half_length_m == pytest.approx(expected.driver_half_length_m)
    assert estimate.parameters.reflector_half_length_m == pytest.approx(
        expected.reflector_half_length_m
    )
    assert estimate.parameters.bands == ()
    assert estimate.confidence is Confidence.REFERENCE_SCALED
    assert "estimator.warning.hexbeam_single_band" in estimate.warnings
    assert {row.label_key for row in estimate.rows} == {
        "hexbeam.driver_half",
        "hexbeam.reflector_half",
        "hexbeam.tip_gap",
        "hexbeam.turning_radius",
        "field.height",
    }


def test_folded_and_endfed_estimates_are_dimensionally_complete() -> None:
    from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters

    folded = estimate_intent(_intent("folded_dipole")).parameters
    endfed = estimate_intent(_intent("endfed", end_height_m=12.0)).parameters

    assert isinstance(folded, FoldedDipoleParameters)
    assert folded.spacing_m > 0.0
    assert folded.transformer_ratio == pytest.approx(4.0)
    assert isinstance(endfed, EndFedParameters)
    assert endfed.length_m > 0.0
    assert endfed.feed_height_m == pytest.approx(10.0)
    assert endfed.end_height_m == pytest.approx(12.0)
    assert endfed.transformer_ratio == pytest.approx(49.0)
    assert endfed.counterpoise_length_m == pytest.approx(wavelength_m(7_100_000.0) * 0.05)
    assert endfed.counterpoise_height_m > 0.0


def test_endfed_length_matches_the_arrl_efhw_kit() -> None:
    # ARRL End-Fed Half-Wave Antenna Kit: 66 ft on 40 m, 33 ft on 20 m,
    # 16 ft on 10 m, with a 49:1 transformer and a counterpoise connection.
    # PA9X gives the 0.05λ counterpoise rule of thumb.
    for frequency_hz, published_length_ft in (
        (7_100_000.0, 66.0),
        (14_100_000.0, 33.0),
        (28_500_000.0, 16.0),
    ):
        estimate = estimate_intent(_intent("endfed", frequency_hz=frequency_hz))
        parameters = estimate.parameters

        assert isinstance(parameters, EndFedParameters)
        assert parameters.length_m == pytest.approx(
            published_length_ft * 0.3048,
            rel=0.05,
        )
        assert parameters.transformer_ratio == pytest.approx(49.0)
        assert parameters.counterpoise_length_m == pytest.approx(
            wavelength_m(frequency_hz) * 0.05,
            rel=0.01,
        )
        assert "arrl.efhw.kit" in estimate.source_ids
        assert "pa9x.efhw.counterpoise" in estimate.source_ids


def test_flower_pot_estimate_matches_the_published_2m_construction_row() -> None:
    from antennadesk.domain.antennas.flower_pot import FlowerPotParameters

    estimate = estimate_intent(_intent("flower_pot", frequency_hz=146_000_000.0))
    parameters = estimate.parameters

    assert isinstance(parameters, FlowerPotParameters)
    assert parameters.top_length_m == pytest.approx(0.457, abs=0.002)
    assert parameters.bottom_length_m == pytest.approx(0.447, abs=0.002)
    assert parameters.base_height_m == pytest.approx(1.0)
    assert parameters.choke_height_m == pytest.approx(0.045)
    assert parameters.lower_cut_height_m == pytest.approx(1.045)
    assert parameters.physical_junction_height_m == pytest.approx(
        parameters.lower_cut_height_m + parameters.bottom_length_m
    )
    assert parameters.electrical_length_scale == pytest.approx(1.087)
    assert parameters.construction_shortening_factor == pytest.approx(0.88)
    assert estimate.confidence is Confidence.REFERENCE_SCALED
    assert "vk2zoi.flower_pot.half_wave_rows" in estimate.source_ids
    assert "estimator.warning.flower_pot_electrical" in estimate.warnings


def test_flower_pot_estimate_matches_the_published_6m_construction_row() -> None:
    estimate = estimate_intent(_intent("flower_pot", frequency_hz=52_700_000.0))
    parameters = estimate.parameters

    assert parameters.top_length_m == pytest.approx(1.273, abs=0.01)
    assert parameters.bottom_length_m == pytest.approx(1.245, abs=0.01)
    assert parameters.choke_height_m == pytest.approx(0.063)
    assert parameters.lower_cut_height_m == pytest.approx(1.063)
    assert parameters.physical_junction_height_m == pytest.approx(
        parameters.lower_cut_height_m + parameters.bottom_length_m
    )
    assert estimate.confidence is Confidence.REFERENCE_SCALED
    assert "vk4pk.6m_flower_pot.construction" in estimate.source_ids


def test_flower_pot_estimate_keeps_the_scaled_tip_above_ground_below_vhf() -> None:
    parameters = estimate_intent(
        _intent("flower_pot", frequency_hz=3_500_000.0, base_height_m=0.0)
    ).parameters

    assert parameters.electrical_lower_tip_m > 0.0
    assert parameters.lower_cut_height_m > parameters.lower_tip_extension_m


def test_flower_pot_estimate_is_a_heuristic_away_from_the_published_rows() -> None:
    estimate = estimate_intent(_intent("flower_pot", frequency_hz=100_000_000.0))

    assert estimate.confidence is Confidence.HEURISTIC
    assert estimate.parameters.choke_height_m == pytest.approx(0.045)


def test_ocfd_and_ringo_estimates_have_valid_special_geometry() -> None:
    from antennadesk.domain.antennas.ocfd import OCFDParameters
    from antennadesk.domain.antennas.ringo import RingoParameters

    ocfd = estimate_intent(_intent("ocfd")).parameters
    ringo = estimate_intent(_intent("ringo", frequency_hz=146_000_000.0)).parameters

    assert isinstance(ocfd, OCFDParameters)
    assert 0.0 < ocfd.feed_ratio < 1.0
    assert ocfd.transformer_ratio == 4.0
    assert isinstance(ringo, RingoParameters)
    assert ringo.radiator_height_m > 0.0
    assert ringo.ring_diameter_m > 0.0
    assert ringo.ring_height_m > 0.0


def test_ringo_estimate_is_calibrated_for_the_simplified_geometry() -> None:
    frequency = 146_000_000.0
    parameters = estimate_intent(_intent("ringo", frequency_hz=frequency)).parameters
    wavelength = wavelength_m(frequency)

    assert parameters.radiator_height_m == pytest.approx(0.725 * wavelength, abs=0.01)
    assert parameters.ring_diameter_m == pytest.approx(0.14 * wavelength, abs=0.01)
    assert parameters.ring_height_m == pytest.approx(0.01 * wavelength, abs=0.005)


def test_t2fd_estimate_uses_the_cebik_wide_long_rule() -> None:
    from antennadesk.domain.antennas.t2fd import T2FDParameters, t2fd_starting_dimensions

    estimate = estimate_intent(
        _intent(
            "t2fd",
            frequency_hz=3_500_000.0,
            highest_frequency_hz=30_000_000.0,
        )
    )

    span_m, spacing_m = t2fd_starting_dimensions(3_500_000.0)
    assert isinstance(estimate.parameters, T2FDParameters)
    assert estimate.parameters.length_m == pytest.approx(span_m)
    assert estimate.parameters.spacing_m == pytest.approx(spacing_m)
    assert estimate.parameters.highest_frequency_hz == pytest.approx(30_000_000.0)
    assert estimate.confidence is Confidence.HEURISTIC
    assert "estimator.warning.t2fd_broadband" in estimate.warnings


def test_fan_estimate_uses_the_lowest_band_as_design_frequency() -> None:
    estimate = estimate_intent(
        _intent(
            "fan_dipole",
            frequency_hz=7_100_000.0,
            fan_bands_hz=(28_400_000.0, 14_100_000.0),
        )
    )

    assert isinstance(estimate.parameters, FanDipoleParameters)
    assert estimate.parameters.frequency_hz == pytest.approx(14_100_000.0)


def test_estimator_type_for_the_current_template() -> None:
    ringo = estimate_intent(_intent("ringo")).parameters
    flower_pot = estimate_intent(_intent("flower_pot", frequency_hz=146_000_000.0)).parameters
    dipole = estimate_intent(_intent("wire_dipole")).parameters
    quad_beam = estimate_intent(_intent("quad_beam")).parameters
    quagi = estimate_intent(_intent("quagi")).parameters
    phased_beam = estimate_intent(_intent("phased_beam", 28_500_000.0)).parameters
    hexbeam = estimate_intent(_intent("hexbeam")).parameters
    terminated_loop = estimate_intent(_intent("terminated_loop", 1_825_000.0)).parameters
    trapped_vertical = estimate_intent(_intent("trapped_vertical", 7_100_000.0)).parameters
    eggbeater = estimate_intent(_intent("eggbeater", 432_000_000.0)).parameters

    assert estimator_type_for(ringo) == "ringo"
    assert estimator_type_for(flower_pot) == "flower_pot"
    assert estimator_type_for(dipole) == "wire_dipole"
    assert estimator_type_for(quad_beam) == "quad_beam"
    assert estimator_type_for(quagi) == "quagi"
    assert estimator_type_for(phased_beam) == "phased_beam"
    assert estimator_type_for(hexbeam) == "hexbeam"
    assert estimator_type_for(terminated_loop) == "terminated_loop"
    assert estimator_type_for(trapped_vertical) == "trapped_vertical"
    assert estimator_type_for(eggbeater) == "eggbeater"
    assert supports_estimation(ringo) is True
    assert supports_estimation(quad_beam) is True
    assert supports_estimation(quagi) is True
    assert supports_estimation(phased_beam) is True
    assert supports_estimation(hexbeam) is True
    assert supports_estimation(terminated_loop) is True
    assert supports_estimation(trapped_vertical) is True
    assert supports_estimation(eggbeater) is True


def test_loaded_vertical_has_no_frequency_first_estimator() -> None:
    parameters = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=2.0,
        loading_coil_enabled=True,
        loading_coil_offset_m=1.0,
        loading_coil_inductance_h=100e-6,
        loading_coil_resistance_ohm=1.0,
    )

    assert supports_estimation(parameters) is False
    with pytest.raises(UnsupportedEstimateError):
        estimator_type_for(parameters)


def test_random_wire_has_no_resonant_estimator() -> None:
    parameters = EndFedParameters(
        frequency_hz=7_100_000.0,
        length_m=17.0,
        preset=EndFedPreset.RANDOM_WIRE,
    )

    assert supports_estimation(parameters) is False
    with pytest.raises(UnsupportedEstimateError):
        estimator_type_for(parameters)


def test_shortened_loaded_endfed_has_no_resonant_estimator() -> None:
    from antennadesk.domain.antennas.endfed import shortened_efhw_80_10_parameters

    parameters = shortened_efhw_80_10_parameters()

    assert supports_estimation(parameters) is False
    with pytest.raises(UnsupportedEstimateError):
        estimator_type_for(parameters)


def test_template_without_an_estimator_is_unsupported() -> None:
    from antennadesk.domain.antennas.trap_dipole import TrapDipoleParameters

    parameters = TrapDipoleParameters(
        frequency_hz=7_100_000.0,
        high_band_frequency_hz=14_100_000.0,
        inner_length_m=10.0,
        outer_length_m=5.0,
        trap_frequency_hz=14_100_000.0,
        trap_inductance_h=10e-6,
    )

    assert supports_estimation(parameters) is False
    with pytest.raises(UnsupportedEstimateError):
        estimator_type_for(parameters)


def test_ocfd_clamps_zero_height_to_the_ground_plane() -> None:
    from antennadesk.domain.antennas.ocfd import OCFDParameters

    estimate = estimate_intent(_intent("ocfd", height_m=0.0))

    assert isinstance(estimate.parameters, OCFDParameters)
    assert estimate.parameters.height_m == pytest.approx(0.01)


def test_horizontal_yagi_and_moxon_accept_zero_height() -> None:
    yagi = estimate_intent(_intent("yagi", height_m=0.0)).parameters
    moxon = estimate_intent(_intent("moxon", height_m=0.0)).parameters

    assert isinstance(yagi, YagiParameters)
    assert isinstance(moxon, MoxonParameters)
    assert yagi.height_m == pytest.approx(0.01)
    assert moxon.height_m == pytest.approx(0.01)


def test_vertical_yagi_rejects_a_height_below_the_element_half_length() -> None:
    with pytest.raises(UnsupportedEstimateError, match="vertical Yagi"):
        estimate_intent(
            _intent(
                "yagi",
                frequency_hz=14_100_000.0,
                height_m=1.0,
                polarization=Polarization.VERTICAL,
            )
        )


def test_vertical_moxon_rejects_a_height_below_the_half_width() -> None:
    with pytest.raises(UnsupportedEstimateError, match="vertical Moxon"):
        estimate_intent(
            _intent(
                "moxon",
                frequency_hz=14_100_000.0,
                height_m=1.0,
                polarization=Polarization.VERTICAL,
            )
        )


def test_folded_vertical_uses_base_height_and_orientation() -> None:
    from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters

    estimate = estimate_intent(
        _intent(
            "folded_dipole",
            height_m=99.0,
            base_height_m=0.5,
            orientation=DipoleOrientation.VERTICAL,
        )
    )
    parameters = estimate.parameters

    assert isinstance(parameters, FoldedDipoleParameters)
    assert parameters.orientation is DipoleOrientation.VERTICAL
    assert parameters.height_m == pytest.approx(0.5)
    assert {row.label_key for row in estimate.rows} == {
        "field.element_length",
        "field.spacing",
        "field.base_height",
    }


def test_folded_horizontal_keeps_using_height() -> None:
    from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters

    estimate = estimate_intent(_intent("folded_dipole", height_m=12.0))

    assert isinstance(estimate.parameters, FoldedDipoleParameters)
    assert estimate.parameters.orientation is DipoleOrientation.HORIZONTAL
    assert estimate.parameters.height_m == pytest.approx(12.0)
    assert "field.height" in {row.label_key for row in estimate.rows}
