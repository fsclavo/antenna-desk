# CW6 eggbeater/turnstile geometry and solver QA note

**Date:** 2026-12-15
**Scope:** generic eggbeater/turnstile implementation at schema 85.
**Reference package:** [`../CW0_REFERENCE_DOSSIER.md`](../CW0_REFERENCE_DOSSIER.md)
§CW6 (accepted 2026-12-15).

## Canonical model

`EggbeaterParameters` carries the design frequency, variant
(`eggbeater`/`turnstile`), height datum, azimuth, radius, material, ground,
and the variant-specific geometry:

- **Eggbeater:** two orthogonal vertical full-wave loops built from
  `EGGBEATER_LOOP_SEGMENTS = 16` straight wire segments each. The polygonal
  radius is chosen so the sum of segment lengths equals the published loop
  wire length exactly; the declared `loop_diameter_m = circumference / π`
  differs from the polygon circumdiameter by about 0.64% and is shown as a
  declared circle-diameter callout. The two loop planes are separated by
  `crossing_separation_m = 0.005 m` so their feed/crossover nodes never merge.
  The optional reflector is `reflector_radial_count` (default 8) radial wires
  at equal azimuth spacing starting at `reflector_azimuth_deg = 22.5°`; the
  manual does not print the radial azimuth relative to the loops, so this is
  recorded as an explicit assumption. The hub plate, mast, support rod, and
  balun case are not modeled.
- **Turnstile:** two crossed horizontal half-wave dipoles in the same nominal
  horizontal plane, separated vertically at the crossing by
  `crossing_separation_m` (Cebik's 0.005 λ model offset, 0.029682 m at
  50.5 MHz) to avoid an accidental short. A lossless `TransmissionLine` of
  `phase_line_impedance_ohm`, `phase_line_velocity_factor` (1.0 in the Cebik
  anchor), and `phase_line_electrical_length_deg` connects the two dipole
  centers; the main feed is the center of dipole 1.

Generic presets:

- `eggbeater_70cm_m2`: M2 EB-432/RK70CM, 432 MHz anchor, 2 x 29-1/8 in
  (0.739775 m) #10 Copperweld loops (radius 1.294 mm), RK-70CM 8 x 9 in
  (0.2286 m) radials at the printed 1/8-wave 3.5 in (0.0889 m) spacing, 2.0 m
  base height, copper default material.
- `eggbeater_2m_m2`: M2 EB-144/RK2M, 145 MHz anchor, loop circumference
  derived as `π × 28 in = 2.23430 m` because the manual omits the cut length;
  RK-2M 8 x 20 in (0.508 m) radials at the printed 10 in (0.254 m) spacing,
  2.0 m base height, #10 radius, copper default.
- `turnstile_6m_cebik`: Cebik 50.5 MHz model, 111.6 in (0.4775 λ) dipoles,
  0.44 in effective aluminum diameter (radius 5.588 mm), 0.005 λ crossing
  separation, 70 Ω 0.25 λ (1.48412 m electrical) lossless phase line, 1 λ
  (5.936484 m) height, aluminum default.

The turnstile and eggbeater use an ideal quadrature feed. No proprietary M2
balun/phasing harness, 1:1 balun, matching section, feed-line loss, or satellite
link is modeled.

## Feed phase convention

For the canonical loop order (loop 1 plane at `azimuth_deg`, loop 2 at
`azimuth_deg + 90°`), the primary feed is the middle of loop 1's bottom feed
wire and the secondary ideal source is the middle of loop 2's bottom feed wire.
With loop 1/loop 2 at azimuth 0°/90°, `ideal_source_phase_deg = -90.0` produces
right-hand circular polarization (RHCP) on the +Z skyward axis; `+90.0`
produces left-hand circular polarization. The presets and schema default use
`-90.0`, and the real-`nec2c` QA test asserts RHCP on the skyward axis.

## Canonical QA conditions and recorded deltas

The sources do not print all installation details, so the QA tests record
their conditions and deltas instead of making universal gain/AR claims.

### M2 EB-432/RK70CM 70 cm eggbeater

Condition: free-space/anechoic-equivalent ground to match the Antenna Test
Lab measurement, full M2 loop/8-radial reflector geometry, ideal 90° source
pair, #10 wire radius, 16-segment loops, aligned segmentation. At 432 MHz:

| Metric | Model | Published / measured reference | Recorded delta |
|---|---:|---:|---|
| Skyward +Z gain | 1.84 dBi | ATL 1.46 dBi at 432 MHz | +0.38 dB (inside the ±1 dB trend window) |
| Skyward +Z polarization/AR | RHCP, 0.32 dB | ATL RHCP, 4.31 dB | Ideal symmetric model is much more circular; the measured product includes its harness, hub plate, and real crossover geometry |
| Any-direction peak | 1.84 dBi at θ=0° | ATL 3.53 dBi at 432 MHz | Recorded delta; the commercial product pattern and peak direction differ from the bare ideal model |
| Horizon φ=0° | 0.61 dBi | ATL X-axis −0.52 dBi | Recorded delta; the commercial harness/installation asymmetry is not modeled |
| Feedpoint Z / direct 50 Ω SWR | 153.24 + j6.39 Ω / 3.07 | Manual VSWR spec 1.5:1 at 420–450 MHz | Manufacturer spec is report-only evidence ceiling B; the ideal two-source model does not include the unpublished matching/harness |
| Solver diagnostics | 0 warnings | — | Aligned segmentation keeps the 40 wires valid |

The manual's overhead 5.5 dBic / 5.62 dBi annotations are not the measured
product result and are not asserted as a model target.

### M2 EB-144/RK2M 2 m eggbeater

Condition: free-space/anechoic-equivalent ground, derived 28 in loop
circumference, RK-2M 8 x 20 in reflector at 10 in spacing, #10 radius, ideal
90° feed, aligned segmentation. At 145 MHz the ideal model gives 2.94 dBi RHCP
at θ=0° with 0.09 dB skyward axial ratio, 156.35 + j79.02 Ω (direct 50 Ω SWR
4.00), 0.14 dBi at the φ=0° horizon, and 0 solver warnings. The manual
publishes no independent 2 m measurement; the derived loop length and this
smoke regression are geometry/starting-point evidence only, not a gain or AR
accuracy claim.

### Cebik 50.5 MHz turnstile

Condition: 1 λ height, finite ground εr=13, σ=0.005 S/m (a documented chosen
condition because the QEX article does not print its EZNEC ground constants),
Cebik 0.44 in effective aluminum diameter, 0.005 λ crossing offset, lossless
70 Ω 0.25 λ VF 1.0 phase line. At 50.5 MHz:

| Metric | Model | Cebik published reference | Recorded delta |
|---|---:|---:|---|
| Feedpoint impedance | 35.071 − j0.017 Ω | 35.07 − j0.03 Ω | Within the ±5% R and small reactance window |
| Direct 50 Ω SWR | 1.43 | Article notes ~1.3–1.4 before matching | Trend match; no matching network modeled |
| Lowest lobe | 4.69 dBi at θ=75° (15° elevation) | 4.7 dBi at 14° elevation | +0.02° elevation rounding / within ±0.5 dB and ±2° |
| Pattern peak | 4.91 dBi at θ=40° | Article height table lowest-lobe/upper-lobe trend | Reported as model peak; the turnstile is a horizontal omni reference, not a CP/AR claim |
| Solver diagnostics | 0 warnings | — | Two canonical wires plus one dashed transmission-line overlay |

## Segmentation and axial-ratio notes

The family simulation spec sweeps 0.95–1.05 times the design frequency and
uses `aligned_policy_for_wire_centers(..., min_segments_per_wire=3)` at the
upper sweep frequency so the feed/source segment centers stay aligned on every
loop feed wire and dipole. The 16-segment loop polygon is intentionally coarse
enough to keep the solver fast while preserving the published wire length
exactly. The ideal symmetric feed produces very low axial ratio (0.32 dB at
70 cm, 0.09 dB at 2 m); the independent ATL product measurement is 4.31 dB at
432 MHz. That difference is a documented harness/plate/asymmetry limitation,
not an accuracy failure to hide, and no absolute AR claim is made for derived
or heuristic geometries. The turnstile's reference is the horizontal omni
pattern; Cebik publishes no circular-polarization axial-ratio reference.

## Schema 85 and integration

Schema 85 adds the additive `EggbeaterParametersPayload` (variant, frequency,
height/azimuth, loop circumference, reflector controls, dipole length, phase
line controls, crossing separation, ideal source ratio/phase, radius,
material, ground), an 84→85 migration that preserves 84 projects, round-trip
coverage for every preset/variant, and a regenerated example container.
Existing family payloads and solver defaults are unchanged.

The catalog has one generic `eggbeater` entry (vertical family) with routes in
both New Antenna and Change Template, an inline editor, a modal generator with
EN/ES help, validation translations, material defaults (copper), and
variant/preset switching. The estimator uses the published M2 70 cm anchor
within 420–450 MHz (`reference_scaled`), the derived M2 2 m envelope as
`heuristic`, the exact Cebik 50.5 MHz turnstile model within 49.5–51.5 MHz
(`reference_scaled`), and documented scaled heuristics outside those anchors
with visible warnings. Reports include summary/construction rows, BOM rows,
evidence row/claims, and Spanish report text.

The geometry scene draws every canonical wire (40 wires for the 70 cm preset,
2 wires for the turnstile), the dashed transmission-line overlay, feed/source
markers, semantic loop/dipole/height/reflector/crossing dimensions, and a
top-view inset for the reflector radial span. Eggbeater construction defaults
to elevation; turnstile defaults to plan because its two horizontal crossed
dipoles would collapse one wire in elevation. Plan/elevation notes call out
the edge-on/end-on view and the ideal-feed limitation. Layout guards cover the
standard and minimum sketch sizes in both projections.

The family optimizer exposes loop circumference, height, crossing separation,
reflector radial length/spacing (when enabled), ideal source amplitude/phase,
or turnstile dipole length, phase-line impedance/electrical length, and wire
radius, with clearance/phase constraints; objectives are the common set plus
`MAX_CP_GAIN` (default) and `MIN_AXIAL_RATIO`. The implementation uses the
existing whole-pattern CP/AR pattern-peak metrics; dedicated skyward-axis and
low-angle-horizon objectives are not implemented, and the optimizer context
note states that limitation plus the ideal lossless feed and no-satellite-link
guarantee.

## Definition of Done checklist

- [x] Domain parameters, validation, `to_antenna()`, `antenna_type_for()`,
  family/template identity, managed-load ownership, feed balance/connection,
  band plan, comparison, formulas, and material defaults.
- [x] Schema 85 additive payload, 84→85 migration, round-trip for both
  variants/presets, old-project load, and regenerated example container.
- [x] Catalog constant, New Antenna and Change Template routes, inline editor,
  modal generator, form binding, retranslate, units, help coverage, validation
  translations, material defaults, and layout guards.
- [x] Simulation spec with band sweep, aligned segmentation, and band-analysis
  replanning.
- [x] Reporting summary/construction rows and localizations, BOM rows,
  evidence entry/claims, and Spanish report/evidence/validation text.
- [x] Geometry scene contract, elevation/plan behavior, transmission-line
  overlay, semantic dimensions/anchor checks, markers, minimum-size layout
  guards, default-view tests, and scene snapshots/goldens.
- [x] Reference-scaled/heuristic variant-aware estimator with exact M2 70 cm,
  derived M2 2 m, exact Cebik 50.5 MHz anchors, source/assumption/warning
  declarations, and tests.
- [x] Family optimizer descriptor, registry field coverage, bounds,
  constraints, budget/determinism, Apply Best/UI adapter, objective surface,
  context note limitation, and real `nec2c` smoke test.
- [x] Real `nec2c` 70 cm/2 m eggbeater and Cebik turnstile QA, phase sign/RHCP
  check, feedpoint/lobe trend, and segmentation-stable zero-warning smoke.
- [x] Docs: estimator, domain model, architecture, evidence audit/validation
  plan, user guide, roadmap, status, backlog, changelog, and this spike note.
- [ ] Manual light/dark desktop visual QA at 125%/150% scaling remains a
  release-QA checklist item (offscreen EN/ES and medium/large font layout
  guards pass).
