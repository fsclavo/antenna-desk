# Evidence audit

**Date:** 2026-11-05; updated 2026-12-18
**Scope:** catalog templates classified as experimental in
`src/antennadesk/domain/design/evidence.py`.

This audit is the evidence-status source of truth for the catalog. Product
scope lives in [`ROADMAP.md`](ROADMAP.md) and the active execution queue in
[`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md). The audit does not promote a
template merely because its geometry looks reasonable. Level B requires a
published design rule or starting point with a traceable source and a stated
tolerance; level A requires a numerical comparison with an independent source.
A missing reference keeps the template at level C with a visible limitation.

## Post-freeze catalog wave (CW1–CW6)

The six families in the registered post-freeze catalog wave (CW1–CW6, with the
CW0 reference dossier) entered the catalog one at a time. Cobweb (CW1), Quagi
(CW2), the CW3 ZL Special/HB9CV phased beam, the CW4 K9AY/Flag/Pennant
terminated loops, the CW5 generic trapped multiband vertical, and the CW6
eggbeater/turnstile family are now implemented and have `evidence.py` entries.
The wave is recorded in
[`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md#post-freeze-catalog-wave-cw0-cw6-registered-2026-12-11).
Each entry uses the actual implemented geometry and the reference accepted in
CW0.

## Promoted so far

| Template | Previous | Current | Published reference | Tolerance |
|---|---|---|---|---|
| `delta_loop` | C | B | ON4UN, *Low-Band DXing*, Ch. 10: a resonant delta loop is approximately 1.05–1.06 λ | 1 % on resonant circumference |
| `vertical` | C | B | ARRL practical length rules: `234/f` for a quarter-wave vertical and `585/f` for a 5/8-wave vertical | 0.5 % on radiator length |
| `loaded_vertical` | C | B | K7MEM, “Short Loaded Vertical”, citing ARRL Antenna Book, 17th ed., pp. 16-5 to 16-11: a 102 in whip at 14.1 MHz needs a 4.511 µH base loading coil | 5 % on the 102 in whip length and 4.511 µH coil inductance; published example only |
| `inverted_v` | C | B | ARRL, “Wire Antennas for the Beginner”: a 120° inverted-V total length is `465.6/f` feet | 1 % on total length at 120° |
| `j_pole` | C | B | M0UKD, “Slim Jim and J Pole calculator”: 0.75 λ overall, with a 0.5 λ radiator and a 0.25 λ stub; ARRL QST, Feb 2003, conventional 2 m J-pole | 1 % on the half-wave and quarter-wave sections; 10 % on the overall height against the ARRL 2 m construction |
| `slim_jim` | C | B | F. Judd, G2BCX, “Slim Jim - 2 metre aerial”, *Practical Wireless*, 1978: about 60 in overall at 145 MHz; M0UKD calculator section fractions | 1 % on the sections; 5 % on the overall length at 2 m |
| `endfed` | C | B | ARRL End-Fed Half-Wave Antenna Kit: 66 ft on 40 m, 33 ft on 20 m, 16 ft on 10 m, 49:1 transformer, about 2500 Ω; PA9X: counterpoise 0.05 λ of the longest wavelength | 5 % on the half-wave wire length; 0.05 λ counterpoise; 49:1 ratio |
| `shortened_endfed_80_10` | C | B | G0KYA, “A shortened multi-band End-Fed Half Wave (EFHW) antenna for 80-10m”; EA7EER; G4WIF: 20.35 m + 110 µH + 2.39 m, 49:1, 100 pF | Starting dimensions only; optional inverted-L starting installation about 8 m vertical and 15 m horizontal; published SWR 1.2–3.0 on 80 m and 1.0–1.2 on 40 m |
| `shortened_endfed_40_10` | C | B | radioaficion.com / PA0EJH / kx4o schematic: 10.01 m + 23 µH + 1.85 m, 49:1, 100 pF | Starting dimensions only; no independent R/X or pattern tolerance is published |
| `trap_dipole` | C | B | RSARS, “W3DZZ Multi-band Antenna 80-40-20-15-10m”: 33 ft inner and 22 ft outer sections, 7.1 MHz traps, 5.024 µH and 100 pF | 1 % on the 33/22 ft sections; 2 % on trap resonance |
| `sloper` | C | B | Chameleon Antenna CHA LEFS Feather manual: 66.5 ft EFHW radiator, 49:1 transformer, far end about 25 ft, feed transformer about 3 ft | 5 % on the radiator length and deployment heights |
| `doublet` | C | B | VU3DXR, “94-Foot Multi Band Doublet Antenna”: 94 ft total, 41 ft of 450 Ω ladder line, 1:1 current balun, tuner | 5 % on the radiator and feed-line lengths; 450 Ω line |
| `zepp` | C | B | ARRL Antenna Book, 24th ed., Ch. 20: a true Zepp is an end-fed half-wave radiator matched by a quarter-wave open-wire line; W8JI, “End-fed vertical J-pole and horizontal Zepp”: a 1/4 λ stub feeding a 1/2 λ element with a 1:1 current balun at the tuner | 5 % on the half-wave and quarter-wave starting lengths; spacing and radius set the stub impedance |
| `biquad` | C | B | Martybugs, “Biquad Antenna Construction” (after Trevor Marshall), 2.44 GHz: quarter-wave sides (about 31 mm), 15 mm reflector spacing, and a 123 mm square solid reflector; measured 11–12 dBi | 2 % on loop side; 10 % on reflector spacing |
| `beverage` | C | B | W. Silver, N0AX, and F. Donovan, W3LPL, “The Beverage Antenna, 100 Years Later”, *QST*, November 2021, pp. 55–57: one-wavelength starting length, 500 Ω termination, 6–10 ft typical height | 1 % on the one-wavelength starting length; 500 Ω nominal termination |
| `cobweb` | — | B | S. Hunt, G3TXQ, “Cobweb Antenna” (2012): five-band per-side wire, center-to-corner, and measured SWR rows at 25 ft; ARRL/MFJ-1836H EZNEC 20 m comparison is background only | ±2 % on matched band-center resonance; ±2 Ω on the ~12 Ω 20 m pre-transformer resistance; regression gate SWR ≤1.5 at the matched band center |
| `quagi` | — | B | N6NB, “The VHF Quagi” (QST 1977) and “The Long-Boom Quagi” (QST 1978): measured 12–13 dBd (2 m 8-element) and 14–15 dBd (432 MHz 15-element) gain ranges; Cebik, “Quagi and Yagi on 2 Meters” (2001): WB4WEN 7/8-element and ARRL Handbook 7-element geometry plus modeled 2 m SWR/F/B; ARRL Antenna Book 18th ed. Table 19: 432 MHz 15-element geometry | 1 % on published dimensions; 2 m WB4WEN/Cebik direct-50 Ω SWR ≤1.9:1 across 144–148 MHz (regression accepts ≤2.0:1); 8-element F/B ≥20 dB across 144–148 MHz (accept ≥17 dB); N6NB 2 m 8-element measured gain 12–13 dBd (accept 11–14 dBd); 70 cm 15-element F/B and SWR are model baselines only |
| `zl_special` | — | B | L. B. Cebik, “Some Notes on Two-Element Horizontal Phased Arrays” Parts 3/4 (2002) and “The HB9CV Phased Array and Gain Comparisons”: 28.5 MHz ZL Special geometry and modeled 6.34 dBi / 30.15 dB F/B; M. Steyer, DK7ZB, “HB9CV-Antennen für 2 m, 6 m und 10 m”, *Funkamateur* 12/97: construction tables | ±2 % on element lengths, spacing, and phase-line physical length; 28.5 MHz free-space gain 6.34 dBi ±1 dB and F/B 30.15 dB ±3 dB; feedpoint 20.76 + j5.70 Ω (R ±2 Ω, X ±3 Ω); HB9CV ideal-source limits only; gamma/Tee/capacitor match is not a solver accuracy claim |
| `trapped_vertical` | — | B (C gain/pattern/trap loss) | L. I3RKE/AC2OG, “Antenna verticale bi-banda (20/40m) trappolata”, ARI Vittorio Veneto (2020): 5.1 + 2.0 m sections, 10.3 µH / 12 pF trap, 2 × 5.1 m + 2 × 10.4 m elevated radials; I. RK3ZK, Antentop #006 (2004), Figure 5 / 4B-W3DZZ after K2GU/ARRL Handbook 1970: 5.1 + 3.2 m sections, 5.1 µH / 25 pF trap, 4 × 10.5 m 45° counterpoises and MMANA R/X tables | ±5 % published section/radial dimensions and trap resonant frequency; printed preset L/C exact; ±10 % matched-condition R/X trend only when documented QA condition matches; ±2 dB gain report-only sanity band (C); no absolute gain/pattern/trap-loss/commercial-clone claim |
| `k9ay` | — | A (pattern/RDF) | G. Breed, K9AY, “The K9AY Terminated Loop”, *QST* 81(9), Sept 1997: 25 ft apex, ±15 ft side supports at 5 ft, 9:1 transformer, 390/560/470 Ω termination; K4IQJ/KA4PKB Dayton 2012 single-loop RDF 7.5 dB; PA3A EZNEC 160/80 m RDF; W8JI/Lewallen current/RDF cross-check | ±5 % published loop dimensions; modeled single-loop RDF 7.5 dB at 160 m and ~7.3 dB at 80 m ±1 dB when the reference ground condition is matched; null depth/F-B report-only; GN 0 finite-ground limitation documented |
| `flag` | — | B | E. W. Cunningham, K6SE, “Flags, Pennants, and Other Ground-Independent Low Band Receiving Antennas”, *QST* July 2000, reproduced by WA1ION: 29 × 14 ft rectangle, 16:1 transformer, ~900 Ω termination; W8JI comparison | ±5 % published geometry; 16:1 ratio and 900 Ω preset exact; modeled RDF 7.39 dB ±2 dB for the secondary W8JI comparison; measured null depths report-only |
| `pennant` | — | B | K6SE *QST* July 2000 / WA1ION: 14 ft vertical feed side, 29 ft 10 in sloping sides, 29 ft apex distance, 16:1 transformer, ~900 Ω termination; W8JI comparison | ±5 % published geometry; 16:1 ratio and 900 Ω preset exact; modeled RDF 7.39 dB ±2 dB for the secondary W8JI comparison; measured null depths report-only |
| `hb9cv` | — | B (C feed) | Cebik/Rothammels 10 m geometry and ideal-source limits; DK7ZB 2 m/6 m/10 m construction tables | ±2 % geometry; ideal-source gain ±1 dB and F/B ±3 dB; gamma/Tee/capacitor matching and exact input impedance are explicitly not modeled or claimed |
| `eggbeater` | — | A (C harness/loss/derived cases) | M2 EB-432/RK70CM (Rev. 02, 2015) and EB-144/RK2M (Rev. 4, 2018) assembly manuals: two #10 Copperweld full-wave loops, 29-1/8 in 70 cm loop cut length, 28 in derived 2 m loop width, RK-70CM 8 x 9 in and RK-2M 8 x 20 in radial reflectors at 1/8-wave spacing; Antenna Test Lab Example 10 (17 July 2018) independent anechoic 3D vector-gain measurement of EB-432/RK70CM, 400–470 MHz at 1 MHz and 10° steps; L. B. Cebik, W4RNL, “Some Notes on Turnstile Antenna Properties”, *QEX* March 2002, and “The Turnstile”, *AntenneX* January 2000: 50.5 MHz crossed-dipole model, 70 Ω quarter-wave phase line, 1 λ height table | 70 cm ATL measured trend ±1 dB gain and ±2 dB skyward AR only when the documented loop/reflector/ideal-feed condition is matched; ±2 % on published/derived loop circumference and diameter and ±5 % on spacing/reflector envelope; exact printed preset dimensions and exact Cebik 50.5 MHz model geometry; Cebik model ±0.5 dB gain/ripple and ±5 % feedpoint resistance; Cebik height-table ±1 dB and ±5°; no absolute gain, AR, harness-loss, or satellite-link accuracy claim (C) |

The corresponding tests are:

- `tests/unit/domain/design/test_formulas.py::test_delta_loop_circumference_matches_the_published_range`
- `tests/unit/domain/design/test_estimators.py::test_estimator_lengths_match_the_published_arrl_formulas`
- `tests/ui/test_vertical_dialog.py::test_loaded_vertical_dialog_loads_the_published_mobile_example`
- `tests/unit/domain/design/test_estimators.py::test_inverted_v_total_length_matches_the_published_120_degree_rule`
- `tests/unit/domain/design/test_estimators.py::test_j_pole_matches_the_published_three_quarter_wave_rule`
- `tests/unit/domain/design/test_estimators.py::test_j_pole_overall_height_matches_the_arrl_two_metre_construction`
- `tests/unit/domain/design/test_estimators.py::test_slim_jim_matches_the_published_two_metre_length`
- `tests/unit/domain/design/test_estimators.py::test_endfed_length_matches_the_arrl_efhw_kit`
- `tests/unit/domain/test_trap_dipole.py::test_w3dzz_parameters_match_the_published_sections`
- `tests/unit/domain/test_endfed.py::test_sloper_reference_matches_the_chameleon_lefs_geometry`
- `tests/unit/domain/test_doublet.py::test_doublet_reference_matches_the_published_94_foot_design`
- `tests/ui/test_doublet_dialog.py::test_doublet_dialog_accepts_the_published_94_foot_design`
- `tests/unit/domain/test_zepp.py::test_zepp_uses_a_half_wave_radiator_and_quarter_wave_stub`
- `tests/unit/domain/test_zepp.py::test_zepp_has_an_open_second_stub_conductor`
- `tests/unit/domain/test_biquad.py::test_biquad_starting_side_is_a_quarter_wave_and_spacing_is_half_the_side`
- `tests/unit/domain/test_beverage.py::test_beverage_starting_length_is_one_wavelength`
- `tests/integration/simulation/test_nec2c_log_periodic.py::test_cebik_10m_reference_matches_published_gain_and_currents`
- `tests/integration/simulation/test_nec2c_log_periodic.py::test_lpda_impedance_is_a_nec2c_regression_baseline`
- `tests/integration/simulation/test_cobweb_reference.py::test_cobweb_single_band_resonance_and_resistance`
- `tests/integration/simulation/test_cobweb_reference.py::test_cobweb_20m_pre_balun_resistance_is_close_to_the_published_12_ohm`
- `tests/unit/domain/test_quagi.py::test_quagi_cebik_wb4wen_presets_match_the_dossier`
- `tests/unit/domain/test_quagi.py::test_quagi_arrl_handbook_n6nb_and_432_presets_match_the_dossier`
- `tests/integration/simulation/test_quagi_reference.py::test_wb4wen_7_and_8_element_swr_and_pattern_match_the_cebik_reference`
- `tests/integration/simulation/test_quagi_reference.py::test_n6nb_8_element_gain_matches_the_measured_range`
- `tests/unit/domain/test_phased_beam.py::test_phased_beam_presets_match_the_dossier`
- `tests/unit/domain/test_phased_beam.py::test_zl_special_transmission_line_and_matching_section_reference`
- `tests/integration/simulation/test_phased_beam_reference.py::test_zl_special_two_source_and_transmission_line_match_cebik`
- `tests/unit/domain/test_terminated_loop.py::test_terminated_loop_presets_match_the_dossier`
- `tests/integration/simulation/test_terminated_loop_reference.py::test_k9ay_160_and_80_rdf_matches_reference_window`
- `tests/integration/simulation/test_terminated_loop_reference.py::test_k9ay_termination_sweep_preserves_presets_and_null_sensitivity`
- `tests/integration/simulation/test_terminated_loop_reference.py::test_flag_and_pennant_rdf_matches_w8ji_comparison`
- `tests/unit/domain/test_trapped_vertical.py::test_i3rke_two_band_preset_matches_the_dossier`
- `tests/unit/domain/test_trapped_vertical.py::test_k2gu_four_band_preset_matches_the_dossier`
- `tests/integration/simulation/test_trapped_vertical_reference.py::test_i3rke_two_band_reference_trend_and_lossless_traps`
- `tests/integration/simulation/test_trapped_vertical_reference.py::test_k2gu_ideal_ground_reference_trend`
- `tests/integration/simulation/test_phased_beam_reference.py::test_hb9cv_ideal_source_pattern_limits_match_cebik`
- `tests/unit/domain/test_eggbeater.py::test_eggbeater_presets_match_the_dossier`
- `tests/integration/simulation/test_eggbeater_reference.py::test_m2_70cm_eggbeater_reference_trend`
- `tests/integration/simulation/test_eggbeater_reference.py::test_cebik_turnstile_reference_model`

The first three rows were added on 2026-11-04; the J Pole, Slim Jim, end-fed,
trap-dipole, sloper, doublet, and Zepp rows were added on 2026-11-05. The loaded
vertical row was added on 2026-11-06 for the published mobile-whip example
preset. The biquad and Beverage rows were added on 2026-11-08 for starting
dimensions only. These promotions validate a **starting dimension**, not gain,
feedpoint impedance, or pattern accuracy. The limitations remain explicit in
the evidence registry.

## Yagi gamma-match evidence (GM1–GM6, closed 2026-12-18)

The experimental Yagi gamma match is a variant of the catalog `yagi` template,
so it does not add a catalog row or change the summary counts above. The
`yagi` row remains **A** for the published NBS TN-688 five-element preset
(9.2 dBd / 11.35 dBi, ±0.5 dB). Its gamma sub-feature is explicitly **B/C**:

| Scope | Evidence | Basis | Tolerance / limitation |
|---|---|---|---|
| Cebik 28 MHz two-element gamma comparator | **B** | Published-model method comparison (GM1 spike through the canonical product-builder geometry; Cebik's NEC-4 and corrected-MININEC branches) | Not a measurement and not a product tolerance; the 18-case GM1 segmentation/geometry-sensitivity sweep was deterministic with no refusals and **no** case met the gamma cross-engine tolerance (5 Ω / 0.3 dB / 0.05 AGT) |
| Product gamma geometry, connectors, series capacitor, segmentation, feed topology, UI, and optimizer | **C** | Product implementation and structural/QA tests only (GM2–GM5) | No measured gamma reference, no level A claim, and no accuracy claim; experimental MoMWire-only (`bs2`) with fixed junction-aligned segmentation; `nec2c` rejects before solving with no switch or fallback; equivalent L/Pi/T network remains the product path |

The published comparator split persisted: `nec2c` reproduced the NEC-4 branch
(55.56 − j4.75 Ω, 5.79 dBi, AGT 0.9336) while MoMWire `bs2` followed the
corrected-MININEC branch (49.48 − j2.39 Ω, 6.23 dBi, AGT 1.0278). Connector
plates, capacitor ESR, shorting-bar geometry, balun/common-mode behavior, and
coax shield radiation are not modeled. The equivalent network remains the
recommended answer for `nec2c` users, and the track was closed on 2026-12-18
without a schema, container, default-solver, or numerical-reference change.

The corresponding tests are:
- `tests/unit/domain/design/test_evidence.py::test_yagi_gamma_evidence_is_b_comparator_and_c_product_without_accuracy_claim`
- `tests/unit/domain/test_yagi.py::test_yagi_gamma_adds_split_driven_element_rod_connectors_and_capacitor`
- `tests/unit/domain/test_yagi.py::test_yagi_gamma_rejects_invalid_geometry_and_fields`
- `tests/unit/application/test_gamma_solver_policy.py::test_solver_policy_requires_momwire_for_gamma_and_warns_for_experimental_path`
- `tests/unit/application/test_gamma_solver_policy.py::test_yagi_gamma_spec_emits_the_fixed_junction_aligned_segmentation`
- `tests/unit/application/test_optimize_yagi_gamma.py::test_gamma_optimizer_converges_deterministically_with_fixed_segmentation`
- `tests/integration/simulation/test_yagi_gamma_optimizer.py::test_yagi_gamma_optimizer_is_rejected_by_real_nec2c_before_solving`
- `tests/integration/simulation/test_yagi_gamma_optimizer.py::test_yagi_gamma_optimizer_is_deterministic_on_real_momwire` (optional MoMWire worker; skipped when unavailable)
- `tests/ui/test_yagi_dialog.py::test_yagi_dialog_supports_an_experimental_gamma_match`
- `tests/ui/geometry/test_contract.py` gamma scene/default-view cases

## Remaining level C templates

| Template | Why it remains experimental | Possible next evidence |
|---|---|---|
| `magnetic_loop` | Small-loop geometry with an ideal series tuning capacitor and optional ESR; the coupling loop and detailed capacitor loss are not modeled. | A published magnetic-loop design with dimensions, capacitor ESR, measured impedance, and efficiency. |
| `folded_dipole_vertical` | Derived from the published horizontal folded-dipole geometry by turning it 90 degrees about its long axis; the long conductors stay horizontal, the loop plane is vertical, and the feed is on the lower conductor. Free-space rotational invariance and perfect/finite-ground sanity tests are used, not a measured vertical-plane reference. | A measured or published vertical-plane folded-dipole design with dimensions, ground conditions, and measured impedance or pattern. |
| `inverted_l` | Bent end-fed geometry; no independent numeric reference for this configuration. | A published inverted-L design with dimensions and measured impedance. |
| `fan_dipole` | Mutual coupling and the V angle are installation-specific; the elements are not independent dipoles. | A published coupled-fan measurement, not a scalar angle correction. |
| `random_wire` | Performance depends on the tuner and the installation; the length is deliberately non-resonant. | No universal numeric reference; keep experimental. |
| `ringo` | The simplified radiator and matching ring are an application preset, not a published commercial model. | Manufacturer data or an independent measurement. |
| `custom` | User-defined geometry has no fixed reference. | Imports and diagnostics only; no accuracy claim. |
| `double_biquad` | The published double biquad is a side-by-side pair on a solid reflector; the template is a four-loop vertical stack with a wire reflector, so the topology and feed impedance differ. | A published side-by-side double-biquad measurement that matches the current vertical-stack topology, or a topology change with its own reference. |
| `loaded_dipole` | The published 3.91 MHz BVARC example gives dimensions and EZNEC feed resistance, but the source does not state its ground model and the template's generic defaults use a different coil position. | A measured loaded/linked dipole with coil Q, ground, and feedpoint impedance for the template's geometry. |
| `phased_vertical` | The ideal linear phase and amplitude progression, combining network, per-element matching, and radial screen efficiency are not independently validated; impedance and SWR refer only to the primary feed. | A published phased-array design or measurement with element spacing, phase, amplitude, feed network, and measured pattern or impedance. |
| `stacked_yagi` | The splitter and equal phase-line increments set the source phase; network mode co-simulates lossless NEC TLs, the reference line, and their differential impedance transformation, while phase-line mode fixes the derived phase at the design frequency. A matched line loss plus a per-port load-mismatch correction is applied to realized gain; one shared mast and optional guy set are modeled once for the stack, and a beta/hairpin match is built at every driven element. A Wilkinson N-port mode solves an equal N-way divider with ideal components at a declared narrowband design frequency. The loss-induced input-impedance shift, broadband Wilkinson component-tolerance guarantees, and the co-simulated network mode's ideal splitter are not modeled; a folded driven element is copied to every level as geometry-only, and Wilkinson mode provides optional per-level L/Pi/T matching networks, ideal transformer ratios, matched branch loss, a series R-L with parallel-C isolation-resistor model, and a bounded design-frequency tolerance corner check. Impedance and SWR refer to the lossless primary network node (splitter node in network mode), and no stacking gain is claimed. | A published stacked-Yagi design or measurement with vertical spacing, phase, feed network, and measured pattern or impedance. |
| `dual_polarization_yagi` | The crossed geometry and spacing are a DP1 starting design, not a validated CP antenna. The inactive port is open, the sources are ideal, the boom/mounts are not modeled, and no hybrid, isolation, or CP system SWR exists until DP3. The base NBS/DL6WU Yagi evidence does not transfer to the crossed arrangement or CP metrics. | A measured or published crossed-Yagi design with two-port impedance, isolation, axial ratio, CP gain, boom/mount details, and feed conditions. |
| `quad_beam` | Quarter-wave loop sides and fifth-wave spacing are starting heuristics; boom, spreaders, mast, feed line, and matching network are not modeled, and gain and front-to-back ratio are not independently validated. | A published quad-beam design or measurement with loop dimensions, spacing, feed, and measured gain, front-to-back ratio, or impedance. |
| `discone` | The cone and disc are radial wire approximations, not solid surfaces; the coax, mast, and feed transition are not modeled, and impedance, bandwidth, and pattern are not independently validated. | A published discone design or measurement with cone/disc dimensions, feed transition, and measured impedance or pattern. |
| `trap_yagi` | The traps are ideal parallel LC loads with no core or dielectric loss; boom mounting, trap hardware, feed line, and matching network are not modeled, and gain and impedance are not independently validated. | A published trapped-Yagi design or measurement with trap values, dimensions, boom mounting, and measured impedance or gain on both bands. |

### Inverted-L evidence review (2026-11-08, B1)

No source was found that matches the current template closely enough to promote
it. The template is a straight vertical section plus a horizontal top, fed at
the base, with no radial screen.

Sources considered:

- Cebik/W4RNL, “Modeling 160-Meter Vertical Arrays, Part 4”: the 40 m inverted-L
  cases use 32-radial ground systems, and the no-radial comparison is a MININEC
  perfect-ground result that the article itself calls unrealistic. The current
  template cannot represent those radials.
- K9LA, “Another Simple 160-Meter Antenna”: 60 ft vertical with a slanted top
  down to 15 ft plus a single 129 ft radial; the template has a horizontal top
  and no radial.
- K2AV “Design Inverted L”: uses a folded counterpoise and a specific matching
  system; neither is represented by the template.
- Construction articles with measured SWR: dimensions vary by installation and
  do not provide an exact geometry plus a numeric impedance/gain result for the
  template.

The template therefore remains **level C**. Promotion would require either a
measured, no-radial simple inverted-L with exact dimensions and a numeric
metric, or extending the template to model a documented radial screen. That
extension is a separate feature, not an evidence promotion.

### Ringo evidence review (2026-11-08, B2)

The Cushcraft AR-6 manual (7/93) was reviewed. It confirms the 50–54 MHz
coverage, 3.1 m height, 33 cm ring diameter, 3.75 dB gain, and 16° radiation
angle. It also gives a tuning chart for the radiator length and tuning-rod
position, and specifies a 75 Ω coaxial tuning stub.

The current Ringo template still models a simplified closed ring connected to
the radiator base. It does not model the split tuning ring, the adjustable
tuning rod, or the 75 Ω coaxial stub, and the manual does not publish a
feedpoint resistance/reactance table that could be compared directly. The
manufacturer data therefore improves the documented starting geometry but does
not validate the electrical model. The template remains **level C** until the
matching hardware is modeled or a measured impedance is available.

### B3 evidence review: biquad, double biquad, Beverage, loaded dipole (2026-11-08)

Four level C templates were reviewed. Two starting-dimension promotions and two
keeps:

- **biquad → B (starting dimensions only).** The Martybugs construction article
  gives quarter-wave sides (about 31 mm at 2.44 GHz), 15 mm reflector spacing,
  and a measured 11–12 dBi with a 123 mm solid reflector. The template's
  quarter-wave side and half-side spacing match the published starting
  dimensions within the stated tolerance. The template's wire-rectangle
  reflector and shared rails do not reproduce the measured gain or feed
  impedance; those remain experimental.
- **Beverage → B (starting dimensions only).** The QST article gives a 1 λ
  starting length, 500 Ω termination, and 6–10 ft typical height; the template
  defaults to exactly 1 λ and 500 Ω. The 9:1 ideal feed transformer is a
  practical matching assumption for the few-hundred-ohm feedpoint, not a
  published value, and its loss is not modeled. Gain and pattern are not
  promoted because the feed and termination are ground-referenced wire stubs
  and the article's gain figure depends on a ground model the template does not
  reproduce.
- **double_biquad remains C.** The published double biquad is a side-by-side
  pair on a 110 × 220 mm solid reflector; the template is a four-loop vertical
  stack on a wire reflector. The topology, current distribution, and feed
  impedance differ, so the published dimensions and gain are not a direct
  reference.
- **loaded_dipole remains C.** The BVARC/W5RH 3.91 MHz design gives 62 ft total,
  coils about 50% out each side, and 38.6 µH each. The article's EZNEC feed
  resistance is 8/21/25 Ω at 25/35/50 ft, but it does not state the EZNEC
  ground model. A NEC2 comparison over free, perfect, and average finite ground
  did not match all three values unambiguously (perfect ground gave about
  7.7/13.2/22.0 Ω and average ground about 14.6/18.4/24.5 Ω), so no numeric
  tolerance was claimed. The template's generic defaults also use a different
  coil position.

The biquad and Beverage entries validate only the published starting
dimensions. Their gain, feedpoint impedance, pattern, ground, and construction
details remain explicit limitations.

## Follow-up review of the remaining level C templates (2026-11-06)

The remaining level C templates were reviewed for a possible promotion.
`loaded_vertical` was promoted through the published 102 in mobile example.
The other four keep their level because the available sources either describe a
different geometry or depend on installation details that the current model
cannot represent. This is a deliberate decision, not a missing citation.

| Template | Sources considered | Why it remains C |
|---|---|---|
| `ringo` | Cushcraft AR-2 Ringo: 1.2 m height and 12.7 cm ring diameter, 135–160 MHz. Cushcraft AR-6 Ringo: 3.1 m height and 33 cm ring diameter, 50–54 MHz. | A preset with the AR-6 starting dimensions is available (52 MHz, 3.05 m radiator, 0.33 m ring, 0.05 m ring height assumption). It remains C because the simplified matching ring and the 0.725λ estimator are not the commercial antenna's electrical model. |
| `fan_dipole` | No source found that provides a universal coupled-fan correction. Mutual coupling depends on element spacing, angle, height, and ground. | A scalar length or angle correction would hide the interaction and would not be a traceable reference for the generated geometry. |
| `random_wire` | No universal reference; performance depends on the tuner, counterpoise, and installation. | The template is intentionally non-resonant and tuner-assisted. No general numeric claim is possible. |
| `custom` | User-defined geometry has no fixed reference. | Imports and diagnostics are structural; any accuracy claim would depend on the imported model. |

The detailed sources are:

- K7MEM, “Short Loaded Vertical”, <https://k7mem.com/Ant_Loaded_Vertical.html>
- W8JI, “Mobile and loaded antenna”,
  <https://www.w8ji.com/mobile_and_loaded_antenna.htm>
- Universal Radio, Cushcraft AR2 Ringo specifications,
  <https://www.universal-radio.com/catalog/hamants/0633.html>
- Universal Radio, Cushcraft AR6 Ringo specifications,
  <https://www.universal-radio.com/catalog/hamants/0634.html> (10.1 ft height,
  13 in ring diameter, 50–54 MHz).

The next evidence step for `ringo` would require a model that reproduces the
commercial matching ring; the AR-6 preset is a geometry starting point only.
The loaded-vertical example now covers only the published 102 in whip. A
capacitive top hat is modeled as horizontal wires, and coil Q is exposed as an
editor convenience, but vehicle ground and mast effects remain outside the
model. The four previously reviewed C templates keep their visible experimental
warning. The inverted-L and magnetic-loop families also start at C until a
published reference supplies a traceable numeric metric or measured impedance.

## Rules for the next audit

1. Prefer a named source that specifies the geometry and the measured metric.
2. Record the metric, value, and tolerance; do not apply a universal tolerance.
3. A length rule promotes a starting dimension only. Do not claim gain or
   impedance accuracy from it.
4. If a source only describes construction, keep the template at C or B with a
   clearly limited claim.
5. Never generate a reference value with the engine under test.

## Current summary

- **A, reference-backed:** 6 templates.
- **B, published/heuristic:** 33 templates.
- **C, experimental:** 15 templates, all with a documented limitation.

The `eggbeater` template entered the catalog at level A on 2026-12-15 with a
C ceiling for the unpublished M2 harness/hub, derived EB-144 loop length,
heuristic 2 m/70 cm turnstile dimensions, and absolute/satellite-link claims.
Its matched 70 cm ATL measurement supports CP/gain/AR trend statements only
under the documented geometry/reflector/ideal-feed condition; the independent
measurement is lower than the manufacturer's 5.5 dBic/5.62 dBi annotations and
the ideal model's low axial ratio is recorded as a harness/asymmetry delta.
The Cebik turnstile entry is a published model reference, not an independent CP
measurement. See [`spikes/eggbeater-geometry.md`](spikes/eggbeater-geometry.md).

The ZS6BKW row moved from A to B on 2026-12-14. Its 0.3 SWR band is a
`nec2c` regression gate against the published Cebik/W4RNL values, not a
published accuracy or measurement tolerance. The tiny model-only source stub
also produces a low-band segmentation warning that the evidence row now
records explicitly.

The `half_square` and `bobtail_curtain` templates entered the catalog at level B
on 2026-11-07 from Cebik's published 7.15 MHz dimensions. They are new
templates, not promotions from level C; the free-space starting geometry is
published, while pattern, ground, and matching remain unvalidated.

The `log_periodic` template entered the catalog at level B on 2026-11-16. Its
Cebik 10 m straight-element geometry and transposed phase line reproduce the
published NEC-4 gain, front-to-back ratio, and element-center current phases at
29 MHz. This is a comparison with a published model, not a measurement; the
free-space reference, lossless line, and absence of a balun, rear stub, boom,
and mast remain explicit limitations.

The machine-readable registry and the generated table in
[`VALIDATION_PLAN.md`](VALIDATION_PLAN.md) remain the source of truth.
