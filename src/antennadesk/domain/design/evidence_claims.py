# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Claims-to-tests manifest for the evidence registry.

Every level A/B evidence row must point at a test that checks its stated
tolerance, or carry an explicit ``unverified`` reason. The guard test parses
the referenced test files and functions, so a renamed or removed test fails
instead of silently invalidating the evidence table.
"""

from __future__ import annotations

from dataclasses import dataclass

TRANSMISSION_LINE_DOUBLET = "tests/unit/domain/test_transmission_line_doublet.py"
ESTIMATORS = "tests/unit/domain/design/test_estimators.py"
REFERENCE = "tests/integration/simulation/test_nec2c_reference.py"
ARR_L = "tests/integration/simulation/test_arrl_reference.py"


@dataclass(frozen=True, slots=True)
class EvidenceClaim:
    """Tests that verify one evidence row, or an explicit unverified reason."""

    tests: tuple[str, ...] = ()
    unverified: str | None = None

    def __post_init__(self) -> None:
        if self.tests and self.unverified is not None:
            raise ValueError("an evidence claim cannot be both verified and unverified")
        if not self.tests and (self.unverified is None or not self.unverified.strip()):
            raise ValueError("an evidence claim needs a test or an explicit unverified reason")


EVIDENCE_CLAIMS: dict[str, EvidenceClaim] = {
    "wire_dipole": EvidenceClaim(
        tests=(
            f"{REFERENCE}::test_vertical_dipole_template_matches_manual_example3",
            f"{ARR_L}::test_arrl_free_space_100_foot_dipole_gain",
        )
    ),
    "folded_dipole": EvidenceClaim(
        tests=(f"{ARR_L}::test_arrl_folded_dipole_keeps_gain_and_quadruples_resistance",)
    ),
    "cobweb": EvidenceClaim(
        tests=(
            "tests/integration/simulation/test_cobweb_reference.py::"
            "test_cobweb_single_band_resonance_and_resistance",
            "tests/integration/simulation/test_cobweb_reference.py::"
            "test_cobweb_20m_pre_balun_resistance_is_close_to_the_published_12_ohm",
        )
    ),
    "loop": EvidenceClaim(
        tests=(
            f"{ARR_L}::test_arrl_free_space_quad_loop_resistance",
            "tests/integration/simulation/test_analytical_oracle.py::"
            "test_small_loop_radiation_resistance_matches_the_analytical_formula",
        )
    ),
    "quad_loop": EvidenceClaim(tests=(f"{ARR_L}::test_arrl_free_space_quad_loop_resistance",)),
    "delta_loop": EvidenceClaim(
        tests=(
            "tests/unit/domain/design/test_formulas.py::"
            "test_delta_loop_circumference_matches_the_published_range",
        )
    ),
    "vertical": EvidenceClaim(
        tests=(
            f"{ESTIMATORS}::test_vertical_estimate_supports_quarter_half_and_five_eighth",
            f"{ESTIMATORS}::test_estimator_lengths_match_the_published_arrl_formulas",
        )
    ),
    "loaded_vertical": EvidenceClaim(
        tests=(
            "tests/ui/test_vertical_dialog.py::"
            "test_loaded_vertical_dialog_loads_the_published_mobile_example",
        )
    ),
    "yagi": EvidenceClaim(tests=(f"{REFERENCE}::test_nbs_five_element_yagi_gain_reference",)),
    "log_periodic": EvidenceClaim(
        tests=(
            "tests/integration/simulation/test_nec2c_log_periodic.py::"
            "test_cebik_10m_reference_matches_published_gain_and_currents",
            "tests/integration/simulation/test_nec2c_log_periodic.py::"
            "test_reference_gain_and_front_to_back_are_segmentation_stable",
            "tests/integration/simulation/test_nec2c_log_periodic.py::"
            "test_lpda_impedance_is_a_nec2c_regression_baseline",
        )
    ),
    "moxon": EvidenceClaim(tests=(f"{REFERENCE}::test_moxon_20m_wire_reference",)),
    "ocfd": EvidenceClaim(tests=(f"{REFERENCE}::test_ocfd_published_feedpoint_trend",)),
    "inverted_v": EvidenceClaim(
        tests=(f"{ESTIMATORS}::test_inverted_v_total_length_matches_the_published_120_degree_rule",)
    ),
    "trap_dipole": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_trap_dipole.py::"
            "test_w3dzz_parameters_match_the_published_sections",
        )
    ),
    "t2fd": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_t2fd.py::"
            "test_t2fd_starting_dimensions_follow_the_wide_long_reference",
        )
    ),
    "endfed": EvidenceClaim(
        tests=(
            f"{ESTIMATORS}::test_endfed_length_matches_the_arrl_efhw_kit",
            "tests/unit/domain/test_endfed.py::test_efhw_presets_use_the_published_arrl_lengths",
        )
    ),
    "shortened_endfed_80_10": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_endfed.py::"
            "test_shortened_efhw_80_10_matches_the_published_geometry",
        )
    ),
    "shortened_endfed_40_10": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_endfed.py::"
            "test_shortened_efhw_40_10_matches_the_published_geometry",
        )
    ),
    "sloper": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_endfed.py::test_sloper_reference_matches_the_chameleon_lefs_geometry",
        )
    ),
    "g5rv": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_g5rv.py::test_g5rv_uses_the_published_dipole_and_matching_line",
        )
    ),
    "zs6bkw": EvidenceClaim(
        tests=(
            f"{REFERENCE}::test_zs6bkw_reference_swr",
            f"{TRANSMISSION_LINE_DOUBLET}::test_zs6bkw_typed_start_matches_the_published_defaults",
        )
    ),
    "zepp": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_zepp.py::test_zepp_uses_a_half_wave_radiator_and_quarter_wave_stub",
        )
    ),
    "j_pole": EvidenceClaim(
        tests=(
            f"{ESTIMATORS}::test_j_pole_matches_the_published_three_quarter_wave_rule",
            f"{ESTIMATORS}::test_j_pole_overall_height_matches_the_arrl_two_metre_construction",
        )
    ),
    "slim_jim": EvidenceClaim(
        tests=(f"{ESTIMATORS}::test_slim_jim_matches_the_published_two_metre_length",)
    ),
    "flower_pot": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_flower_pot.py::"
            "test_2m_published_row_keeps_physical_and_electrical_lengths_separate",
            "tests/unit/domain/test_flower_pot.py::"
            "test_6m_published_row_keeps_physical_and_electrical_lengths_separate",
        )
    ),
    "half_square": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_scv.py::"
            "test_published_cebik_reference_dimensions_match_the_scaled_start",
        )
    ),
    "bobtail_curtain": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_scv.py::"
            "test_published_cebik_reference_dimensions_match_the_scaled_start",
        )
    ),
    "biquad": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_biquad.py::"
            "test_biquad_starting_side_is_a_quarter_wave_and_spacing_is_half_the_side",
        )
    ),
    "beverage": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_beverage.py::test_beverage_starting_length_is_one_wavelength",
        )
    ),
    "hexbeam": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_hexbeam.py::test_published_hexbeam_reference_dimensions",
            "tests/unit/domain/test_hexbeam.py::test_hexbeam_tip_gap_matches_the_published_spacer",
        )
    ),
    "zl_special": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_phased_beam.py::test_phased_beam_presets_match_the_dossier",
            "tests/unit/domain/test_phased_beam.py::"
            "test_zl_special_transmission_line_and_matching_section_reference",
            "tests/integration/simulation/test_phased_beam_reference.py::"
            "test_zl_special_two_source_and_transmission_line_match_cebik",
            "tests/integration/simulation/test_phased_beam_reference.py::"
            "test_hb9cv_ideal_source_pattern_limits_match_cebik",
        )
    ),
    "hb9cv": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_phased_beam.py::test_phased_beam_presets_match_the_dossier",
            "tests/unit/domain/test_phased_beam.py::"
            "test_zl_special_transmission_line_and_matching_section_reference",
            "tests/integration/simulation/test_phased_beam_reference.py::"
            "test_zl_special_two_source_and_transmission_line_match_cebik",
            "tests/integration/simulation/test_phased_beam_reference.py::"
            "test_hb9cv_ideal_source_pattern_limits_match_cebik",
        )
    ),
    "k9ay": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_terminated_loop.py::"
            "test_terminated_loop_presets_match_the_dossier",
            "tests/integration/simulation/test_terminated_loop_reference.py::"
            "test_k9ay_160_and_80_rdf_matches_reference_window",
            "tests/integration/simulation/test_terminated_loop_reference.py::"
            "test_k9ay_termination_sweep_preserves_presets_and_null_sensitivity",
        )
    ),
    "flag": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_terminated_loop.py::"
            "test_terminated_loop_presets_match_the_dossier",
            "tests/integration/simulation/test_terminated_loop_reference.py::"
            "test_flag_and_pennant_rdf_matches_w8ji_comparison",
        )
    ),
    "pennant": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_terminated_loop.py::"
            "test_terminated_loop_presets_match_the_dossier",
            "tests/integration/simulation/test_terminated_loop_reference.py::"
            "test_flag_and_pennant_rdf_matches_w8ji_comparison",
        )
    ),
    "eggbeater": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_eggbeater.py::test_eggbeater_presets_match_the_dossier",
            "tests/integration/simulation/test_eggbeater_reference.py::"
            "test_m2_70cm_eggbeater_reference_trend",
            "tests/integration/simulation/test_eggbeater_reference.py::"
            "test_cebik_turnstile_reference_model",
        )
    ),
    "trapped_vertical": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_trapped_vertical.py::"
            "test_i3rke_two_band_preset_matches_the_dossier",
            "tests/unit/domain/test_trapped_vertical.py::"
            "test_k2gu_four_band_preset_matches_the_dossier",
            "tests/integration/simulation/test_trapped_vertical_reference.py::"
            "test_i3rke_two_band_reference_trend_and_lossless_traps",
            "tests/integration/simulation/test_trapped_vertical_reference.py::"
            "test_k2gu_ideal_ground_reference_trend",
        )
    ),
    "quagi": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_quagi.py::test_quagi_cebik_wb4wen_presets_match_the_dossier",
            "tests/unit/domain/test_quagi.py::"
            "test_quagi_arrl_handbook_n6nb_and_432_presets_match_the_dossier",
            "tests/integration/simulation/test_quagi_reference.py::"
            "test_wb4wen_7_and_8_element_swr_and_pattern_match_the_cebik_reference",
            "tests/integration/simulation/test_quagi_reference.py::"
            "test_n6nb_8_element_gain_matches_the_measured_range",
        )
    ),
    "doublet": EvidenceClaim(
        tests=(
            "tests/unit/domain/test_doublet.py::test_doublet_reference_matches_the_published_94_foot_design",
            "tests/ui/test_doublet_dialog.py::test_doublet_dialog_accepts_the_published_94_foot_design",
        )
    ),
}
