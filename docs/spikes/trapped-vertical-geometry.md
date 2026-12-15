# CW5 trapped multiband vertical geometry and solver QA note

**Date:** 2026-12-15
**Scope:** generic 2–4 band trapped vertical implementation at schema 84.
**Reference package:** [`../CW0_REFERENCE_DOSSIER.md`](../CW0_REFERENCE_DOSSIER.md)
§CW5 (accepted 2026-12-15).

## Canonical model

`TrappedVerticalParameters` stores 2–4 sorted band frequencies, one vertical
radiator height, base-node height, an ordered tuple of 1–3 ideal parallel RLC
traps (`position_m`, `inductance_h`, `capacitance_f`, optional
`resistance_ohm=0`), radial groups (`count`, `length_m`, `angle_deg`,
`droop_deg`, optional band label), wire radius/material, ground, and optional
top-hat and series loading-coil fields. `to_antenna()` emits one vertical
`trapped-vertical-radiator` wire, one `ParallelLoad` per trap at its declared
offset, radial wires from the base node, optional horizontal top-hat wires, an
optional `SeriesLoad` loading coil, and a direct 50 Ω delta-gap source at the
base. No commercial base-matching network, 75 Ω line, base coil, or balun is
emitted.

Presets are generic IDs, not brand names:

- `two_band_40_20`: I3RKE/ARI Vittorio Veneto sections 5.1 + 2.0 m; trap
  5.1 m from base, 10.3 µH / 12 pF (derived `f0 = 14.3156 MHz`, tuned near
  14.2 MHz); 2 × 5.1 m (20 m) + 2 × 10.4 m (40 m) radials; 2.0 m elevated
  radial/base plane.
- `four_band_40_20_15_10`: Antentop #006 Figure 5 / 4B-W3DZZ sections
  5.1 + 3.2 m; trap 5.1 m from base, 5.1 µH / 25 pF (derived
  `f0 = 14.0950 MHz`, tuned toward 14.2 MHz); 4 × 10.5 m counterpoises at 45°.

The 4B-W3DZZ source does not print a base height. The preset derives
`base_height_m = 10.5 × sin(45°) = 7.4246 m` so all 45° counterpoise tips land
on the ground plane, and documents that choice as a canonical geometric
condition rather than a printed source value. The model allows radial tips at
z = 0; the NEC adapter raises a near-ground radial screen by its usual 0.01 m
ground clearance.

## Ideal-trap conditioning and loss policy

The traps remain ideal `ParallelLoad` values with `resistance_ohm = 0.0` in the
presets; no trap Q, core/dielectric loss, or thermal rating is invented and no
finite resistor is added silently. A user-supplied positive trap resistance is
preserved and emitted as the parallel loss term. Near parallel resonance the
ideal trap presents a very high impedance, so the simulation spec chooses a
radiator segment count (searching the normal heuristic target through a bounded
upper count) that minimizes the offset between each trap/base feed and a NEC
segment center. The sample-grid QA below verifies finite positive resistance,
no conditioning/negative-resistance events, and bounded change across radiator
segment counts 20/40/80.

## Canonical QA conditions and recorded deltas

The sources do not print all installation details. The QA tests therefore
document their conditions and record deltas rather than claiming universal
R/X accuracy.

### I3RKE two-band 40/20 m

Condition: preset geometry, perfect ground, 2.0 m elevated radial plane,
1 mm uniform wire radius, ideal R=0 trap, aligned segmentation. The I3RKE
expected values are 1.31 dBi at 14.240 MHz and 0.75 dBi at 7.100 MHz (C,
report-only), SWR ~1.3/1.2, and a 30–40 Ω impedance trend.

| Model sweep | Resonance (min |X|) | R at resonance | Recorded outcome |
|---|---:|---:|---|
| 20 m (13.5–15.2 MHz) | ~14.73–14.75 MHz | ~31.7 Ω | Within the ±5% frequency window around 14.24 MHz and the 30–40 Ω trend; direct 50 Ω SWR is ~1.57 rather than the source's expected ~1.3 |
| 40 m (6.5–8.1 MHz, 1 mm wire) | ~7.775 MHz | ~24.5 Ω | Resonance is high by ~9.5%; recorded delta, not hidden or treated as an accuracy claim |
| 40 m with uniform 15 mm wire (source lower tube OD 25–30 mm) | ~7.075 MHz | ~26.1 Ω | Thicker published tubing moves resonance within ~0.4% of 7.1 MHz; the template keeps one uniform radius field and defaults to 1 mm |

The 1:2 optional balun and final radial retuning in the article are not modeled;
the direct feed is 50 Ω. Gain, pattern, exact SWR, and conductor-taper details
are not accuracy claims.

### Antentop #006 / 4B-W3DZZ 40/20/15/10 m

Condition A (canonical preset with the explicit 4 × 10.5 m 45° radial screen):
perfect ground, derived 7.4246 m base height, 1 mm wire, ideal R=0 trap.

| Frequency | Z (Ω) | SWR (50 Ω) | Source/trend note |
|---:|---:|---:|---|
| 7.050 MHz | 69.1 − j35.4 | 1.96 | Source 40 m SWR curve is ~1.65–2.0; poor-but-usable trend comparable |
| 14.200 MHz | 444.3 + j183.9 | 10.43 | Far above the MMANA 40 Ω trend: with the explicit 10.5 m radials at 20 m the radials are near a half-wave; source conditions are unstated |
| 21.200 MHz | 1715.9 + j825.2 | 42.26 | Source explicitly marks 15 m as poorly matched/ATU-needed; >2 SWR warning confirmed |
| 28.500 MHz | 525.2 − j99.8 | 10.89 | Source explicitly marks 10 m as strongly >2:1 and ATU-needed; warning confirmed |

Condition B (ideal-ground MMANA comparison): base at z=0, perfect ground, no
explicit radial wires (documented idealization because base height, ground
constants, conductor radii, and exact radial elevation are not printed).

| Frequency | Model Z (Ω) | Model SWR | MMANA reference trend |
|---:|---:|---:|---|
| 7.100 MHz | 25.5 − j52.2 | 4.37 | 40 m R 27.3–31.6 Ω, X −14.0 to +13.5 Ω; R is near range but X is ~40 Ω more negative (recorded delta) |
| 14.200 MHz | 37.1 − j0.8 | 1.35 | 20 m R 38.9–47.3 Ω, X +4.7 to +27.6 Ω; R is ~5% below the low edge and X shifted ~6–28 Ω; SWR is in the source ~1.3–1.75 curve trend |
| 21.200 MHz | 1638.7 + j442.8 | 35.17 | 15 m R 588–638 Ω, X −156 to −247 Ω; both show a high-impedance poor match (X sign differs) |
| 28.500 MHz | 92.7 − j130.1 | 5.87 | 10 m R 79–96 Ω, X −139 to −45 Ω; R/X trend comparable and >2:1 warning confirmed |

Because the unprinted conditions cannot be shown to match the MMANA deck, these
are trend/regression observations at evidence ceiling B, not ±10% R/X accuracy
claims. Absolute gain, pattern, trap loss/Q, and commercial-clone geometry are
out of scope (C).

## Segmentation and trap-resistance QA

The `nec2c` tests run every declared band for the two- and four-band presets with
radiator segment counts 20, 40, and 80 (conductor losses on) and assert finite
positive resistance and bounded coarse/fine resistance change. They also verify
that the preset trap resistance stays 0 Ω and that a user-supplied finite
resistance changes the solved impedance, so loss is an explicit input rather
than an invented model term.

## Schema 84 and integration

Schema 84 adds the additive `TrappedVerticalParametersPayload` (band
frequencies, radiator/base heights, trap list, radial groups, radius,
material/ground, top-hat and loading-coil fields) with an 83→84 migration,
round-trip, and regenerated example container. The catalog has one generic
`trapped_vertical` entry for New Antenna and Change Template; the inline editor
and modal generator expose the preset selector, band field, trap table, radial
group table, top-hat/loading-coil controls, base height, material, radius, and
ground. Simulation specs sweep from the lowest band minus 5% to the highest band
plus 5% with trap-aligned radiator segmentation; band analysis replans each
selected band while keeping that segmentation. Reports include the trap table,
radial schedule, feed/limitation rows, and BOM trap/coil rows; the scene draws
the canonical radiator, radial screen, optional top hat, feed/load markers,
semantic height/trap dimensions, and a plan inset with the radial span and
edge-on note. The family optimizer exposes radiator/base heights, trap
positions/L/C (and resistance only when non-zero), radial group count/length,
wire radius, and optional top-hat/coil fields; objectives are band-center SWR
and efficiency proxy only, with gain/F/B/RDF/pattern objectives absent and trap
thermal ratings explicitly not modeled.

## DoD checklist

- [x] Domain parameters, validation, `to_antenna()`, `antenna_type_for()`,
  family/template identity, managed-load ownership, feed balance/connection.
- [x] Schema 84 additive payload, 83→84 migration, round-trip, and regenerated
  example container.
- [x] Catalog constant, New Antenna and Change Template routes, inline editor,
  modal generator, form binding, retranslate, units, help coverage, validation
  translations, and layout guards.
- [x] Simulation spec with multiband sweep, trap-aligned segmentation, and
  band-analysis replanning.
- [x] Reporting summary/construction rows and localizations, BOM trap/coil
  rows, evidence entry/claims, and Spanish report/evidence/validation text.
- [x] Geometry scene contract, elevation/plan behavior, radial-span inset,
  top-hat/loading-coil scene, semantic dimensions/anchor checks, markers, and
  scene snapshots.
- [x] Reference-scaled/heuristic estimator with band selector, exact published
  L/C presets, source/assumption/warning declarations, and tests.
- [x] Family optimizer descriptor, registry field coverage, bounds, constraints,
  budget/determinism, Apply Best/UI adapter, unavailable objective surface, and
  real `nec2c` smoke test.
- [x] Real `nec2c` two/four-band QA, trap-frequency checks, segmentation
  stability, radial/ground sensitivity, and no silent trap loss.
- [x] Docs: estimator, domain model, architecture, evidence audit/validation
  plan, user guide, roadmap, status, backlog, changelog, and this spike note.
- [ ] Manual light/dark desktop visual QA at 125%/150% scaling remains a
  release-QA checklist item (offscreen EN/ES and medium/large font layout
  guards pass).
