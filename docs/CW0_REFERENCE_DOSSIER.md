# CW0 reference dossier

- **Status:** active 2026-12-12 after the ADR-0068 freeze exit.
- **Scope:** the six-family post-freeze wave (CW1–CW6).
- **Rule:** one source-backed package per family before that family starts.
  Every numeric value must have a source, conditions, and a tolerance. The
  packages are regression targets, not accuracy claims.
- **Current package:** CW1 Cobweb, CW2 Quagi, the CW3 phased 2-element beam,
  and the CW4 K9AY/Flag/Pennant terminated loops are accepted and implemented
  below (CW2 implemented 2026-12-14; CW3 accepted and implemented 2026-12-15;
  CW4 accepted and implemented 2026-12-15). CW5–CW6 packages are added before
  their family starts.

## CW1 — Cobweb (G3TXQ five-band primary)

### Identity and scope

Five parallel half-wave dipoles bent into a square, fed at the center through
a 1:4 ideal transformer. Primary variant: G3TXQ single-wire design for
20/17/15/12/10 m. The G3TPW twin-lead folded variant is deferred because the
twin-lead differential-mode velocity factor is not modeled. The 6 m follow-up
is out of this package.

### Published geometry

G3TXQ measured with PVC-insulated wire, outside diameter 2 mm and conductor
diameter 1 mm. The table gives the wire length **on each side of the feedpoint**
and the distance from the center of the structure to the wire corner. The total
half-wave conductor length is twice the per-side value.

| Band | Per-side length (in) | Per-side length (m) | Total conductor (m) | Center-to-corner (in) | Center-to-corner (m) | Min VSWR | 2:1 BW (kHz) | 3:1 BW (kHz) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 m | 201 | 5.1054 | 10.2108 | 72.25 | 1.8352 | 1:1 | 208 | 362 |
| 17 m | 157.5 | 4.0005 | 8.0010 | 56.75 | 1.4415 | 1:1 | 170 | 299 |
| 15 m | 135 | 3.4290 | 6.8580 | 48.25 | 1.2256 | 1:1 | 167 | 293 |
| 12 m | 114 | 2.8956 | 5.7912 | 40.25 | 1.0224 | 1:1 | 156 | 271 |
| 10 m | 100.5 | 2.5527 | 5.1054 | 34.75 | 0.8827 | 1.2:1 | 184 | 337 |

- **Source:** S. Hunt, G3TXQ, “Cobweb Antenna,” last updated 2012-05-18,
  <http://karinya.net/g3txq/cobweb>.
- **Conditions:** SWR measured at 25 ft (7.62 m) above ground; dimensions
  include the stated insulated wire. The page does not publish a universal
  formula; dimensions vary with wire insulation.
- **Impedance:** about 12 Ω at resonance before the 1:4 transformer; G3TXQ uses
  a 1:4 Guanella current balun with 0.1 dB loss at 14 MHz and 0.14 dB at 30 MHz.
- **Pattern:** G3TXQ reports a free-space azimuth eccentricity of about 4 dB;
  the turn radius is 6.25 ft (1.905 m).

### Corroborating 20 m model

- ARRL/MFJ-1836H EZNEC model at 14.15 MHz, half wave above EZNEC medium ground:
  7.21 dBi maximum at 28° elevation; 1.6 dB below a straight half-wave dipole
  broadside, with a more omnidirectional azimuth pattern.
- **Source:** “MFJ-1836H Cobweb Antenna,” ARRL/QST reprint,
  <https://static.dxengineering.com/global/images/technicalarticles/mfj-1836h_nj.pdf>.
- This is a model comparison, not a measurement and not an absolute-gain claim
  for the G3TXQ build.

### Regression tolerances

| Metric | Target | Tolerance |
|---|---|---|
| Wire length / center-to-corner | G3TXQ table | ±2% |
| 2:1 / 3:1 SWR bandwidth | G3TXQ table | ±5% |
| Feed resistance at resonance | ~12 Ω before the ideal 1:4 | ±2 Ω |
| Modeled 20 m peak gain | 7.21 dBi at 14.15 MHz, medium ground | ±1 dB |
| Modeled 20 m peak elevation | 28° | verify the trend; no exact null claim |
| 10 m minimum VSWR | 1.2:1 | regression trend, not a pass/fail accuracy claim |

The solver comparison must match the reference height, ground, wire radius,
insulation treatment, segmentation, and feed transformer. A difference inside
the tolerance is acceptable only under those conditions.

### Model implementation

- The table values are the **physical** construction dimensions.
- The solver applies a documented `electrical_length_scale = 1.04` to the
  square side and tip path. It is calibrated so the bare-NEC 20 m SWR minimum
  lands on the published 14.15 MHz row; the scale represents the stated
  PVC-insulated wire's effective electrical length and is visible in the editor
  and reports. The physical cuts remain the table values.
- The ideal 1:4 Guanella balun is stored as the impedance ratio `0.25` (the
  solver divides the antenna impedance by this value) and displayed as `1:4`.
- The common feed harness is kept in the construction/display model. The solver
  simulates one active band at a time with its six canonical element wires; the
  common-bus model is not used for the numerical result because it would
  short the dipole mode.
- The solver QA uses free space for the resonance/resistance regression so the
  comparison isolates the element geometry; select perfect or finite ground in
  the project for an installation check. The 25 ft measurement ground is not
  the default model ground.
- The 20 m gain comparison is **not** used as a pass/fail regression: the
  model geometry and ground conditions differ from the MFJ EZNEC model. The
  solver QA asserts the published resonance, pre-balun resistance, and 2:1/3:1
  trend instead.

### Evidence ceiling and limitations

- **B** for published dimensions, SWR minima/bandwidths, and the modeled 20 m
  pattern comparison.
- **C** for absolute gain and inter-band coupling.
- Not modeled: balun/choke loss beyond the ideal 1:4 transformer, common-mode
  current, exact inter-band coupling, commercial frame/hardware, wire
  insulation velocity factor, and a direct absolute-gain measurement.
- The G3TPW twin-lead variant is deferred until its velocity factor is modeled.

## CW2 — Quagi (2 m and 70 cm) — accepted and implemented 2026-12-14

### Identity and scope

A Yagi-like parasitic beam with a square full-wave loop reflector and driven
element followed by linear directors on a nonconductive boom, fed directly at
50 Ω at the bottom center of the driven loop. The package covers VHF/UHF
presets, not HF scaling:

- **2 m WB4WEN-derived 7-element** (Cebik 1/4-inch aluminum model, 146 MHz):
  primary modeled 2 m design. All-up broadband SWR and pattern reference.
- **2 m WB4WEN-derived 8-element** (Cebik 1/4-inch aluminum model, 146 MHz):
  optional longer-boom (13.58 ft) 2 m design with F/B above 20 dB across
  144–148 MHz.
- **2 m ARRL Handbook 7-element** (Cebik #14 AWG thin-wire re-model): retained
  as the reference baseline and explicit thin-wire limitation; it does not meet
  under 2:1 SWR across the full 2 m band.
- **2 m N6NB original 8-element** (QST April 1977; 144.5 and 147 MHz tables):
  the published geometry that backs the N6NB measured-gain reference. The
  N6NB measured range does **not** apply to the differently dimensioned Cebik
  8-element extension.
- **70 cm ARRL 15-element** (ARRL Antenna Book 18th ed. Table 19, 12 ft boom):
  primary 70 cm design; measured-gain reference from the N6NB 15-element
  design.

**Out of scope:** gamma/Tee matches, balun or choke models, metal-boom
correction (including the DL6WU/G3SEK correction table in the KA2LIM deck),
stacking/phasing, 1296 MHz designs, 222 MHz designs, commercial hardware,
feedline radiation/loss, and absolute impedance measurement. The W5UN Quagi 97
(11 element, 23 ft 9 in boom) is not a canonical variant: its source slide
states it was never built or verified and that its 50 Ω match remains
unverified. The 15-element 2 m Quagi built by KA2LIM has a 28 ft boom and is
also outside the 7/8-element 2 m scope.

### Published geometry

Inches are the construction units; metres are the canonical project units
(1 in = 25.4 mm). A square loop is specified by side and perimeter
(`perimeter = 4 × side`). Published loop dimensions are sometimes printed as
wire perimeters (ARRL Table 19 and N6NB table) and sometimes as EZNEC loop
sides (Cebik); the distinction is kept explicit below. The driven loop is split
at the bottom center for the source; the reflector loop is closed.

#### 2 m ARRL Handbook 7-element (Cebik NEC-4 model)

Cebik reduced the original ARRL #12 AWG wire to #14 AWG to bring the modeled
array to usable 2 m broadband performance. Elements are copper; model frequency
is 144–148 MHz; direct 50 Ω feed; boom 11.58 ft (11.58 ft = 138.96 in =
3.530 m; last director printed at 138.98 in).

| Element | Type / length | Boom position | Spacing from previous | Diameter |
|---|---:|---:|---:|---:|
| Reflector | Square loop side 21.54 in (547.1 mm); perimeter 86.16 in (2188.5 mm) | 0 in (0.0 mm) | — | 0.0641 in (1.63 mm) |
| Driven | Square loop side 21.20 in (538.5 mm); perimeter 84.80 in (2153.9 mm) | 20.90 in (530.9 mm) | 20.90 in (530.9 mm) | 0.0641 in (1.63 mm) |
| D1 | Linear 35.86 in (910.84 mm) | 36.57 in (928.9 mm) | 15.67 in (398.0 mm) | 0.0641 in (1.63 mm) |
| D2 | Linear 35.50 in (901.70 mm) | 69.55 in (1766.6 mm) | 32.98 in (837.7 mm) | 0.0641 in (1.63 mm) |
| D3 | Linear 35.12 in (892.05 mm) | 86.98 in (2209.3 mm) | 17.43 in (442.7 mm) | 0.0641 in (1.63 mm) |
| D4 | Linear 34.74 in (882.40 mm) | 112.98 in (2869.7 mm) | 26.00 in (660.4 mm) | 0.0641 in (1.63 mm) |
| D5 | Linear 34.36 in (872.74 mm) | 138.98 in (3530.1 mm) | 26.00 in (660.4 mm) | 0.0641 in (1.63 mm) |

- **Source:** L. B. Cebik, W4RNL, “Quagi and Yagi on 2 Meters: Some
  Preliminary Notes,” updated 2001-04-16, section “Quagis” (Handbook Quagi
  EZNEC extract), <https://antenna2.github.io/cebik/content/vhf/qy.html>.
- **Original construction source:** ARRL Antenna Book, 18th ed., p. 18-33
  (same design on a different page in the 19th ed.), as cited by Cebik.

#### 2 m WB4WEN-derived 7-element and 8-element (Cebik NEC-4 models)

Cebik shortened a WB4WEN 220 MHz design to 7 elements for 146 MHz and used
1/4-inch diameter aluminum elements. All elements use 0.25 in (6.35 mm)
diameter, i.e. 0.125 in (3.175 mm) radius. Boom lengths are 132.109 in
(11.01 ft, 3.3556 m) for 7 elements and 163.000 in (13.58 ft, 4.1402 m) for
8 elements.

| Element | Type / length | Boom position | Spacing from previous |
|---|---:|---:|---:|
| Reflector | Square loop side 22.398 in (568.9 mm); perimeter 89.592 in (2275.6 mm) | 0 in (0.0 mm) | — |
| Driven | Square loop side 21.400 in (543.6 mm); perimeter 85.600 in (2174.2 mm) | 21.000 in (533.4 mm) | 21.000 in (533.4 mm) |
| D1 | Linear 35.126 in (892.20 mm) | 36.369 in (923.8 mm) | 15.369 in (390.4 mm) |
| D2 | Linear 34.076 in (865.53 mm) | 67.200 in (1706.9 mm) | 30.831 in (783.1 mm) |
| D3 | Linear 34.076 in (865.53 mm) | 83.492 in (2120.7 mm) | 16.292 in (413.8 mm) |
| D4 | Linear 34.076 in (865.53 mm) | 107.769 in (2737.3 mm) | 24.277 in (616.6 mm) |
| D5 | Linear 34.076 in (865.53 mm) | 132.109 in (3355.6 mm) | 24.340 in (618.2 mm) |

The 8-element extension changes the driven loop to 21.300 in (541.0 mm) side,
85.200 in (2164.1 mm) perimeter, and adds one director:

| Element | Type / length | Boom position | Spacing from previous |
|---|---:|---:|---:|
| D6 | Linear 31.000 in (787.40 mm) | 163.000 in (4140.2 mm) | 30.891 in (784.6 mm) |

The reflector and D1–D5 are unchanged in the 8-element model. The EZNEC
printout shows a 0.002 in endpoint rounding on D5 (34.074 in instead of
34.076 in); use the table value 34.076 in and rely on the ±1% tolerance.

- **Source:** same Cebik page, sections “Modified WB4WEN Quagi” (146 MHz) and
  “8-element Quagi” (146 MHz).
- **Conditions:** NEC-4, wire loss aluminum, no ground card in the published
  extract; use free space for the geometries/SWR/pattern regressions and label
  the result as modeled free space. Horizontal polarization is the published
  orientation; the feed is a direct 50 Ω port at the driven-loop bottom
  center.

#### 2 m N6NB original 8-element (QST April 1977)

The published table gives two frequency columns. All loop values are wire
loop perimeters (No. 12 TW covered solid copper wire, closed reflector and
bottom-fed driven loop); square side is perimeter / 4. Directors are linear
elements about 1/8 in (3 mm) diameter. Spacings are from the element named in
the row to the next element. The table is reproduced by N6NB on his page; the
original article is QST April 1977, pp. 11–14.

| Element | 144.5 MHz length | 147 MHz length | 144.5 MHz spacing | 147 MHz spacing |
|---|---:|---:|---:|---:|
| Reflector | 2200 mm loop (side 550.00 mm) | 2159 mm loop (side 539.75 mm) | R–DE 533 mm | R–DE 521 mm |
| Driven | 2083 mm loop (side 520.75 mm) | 2032 mm loop (side 508.00 mm) | DE–D1 400 mm | DE–D1 391 mm |
| Directors D1–D6 | 913 to 889 mm in 5 mm steps | 897 to 873 mm in 5 mm steps | D1–D2 838 mm; D2–D3 445 mm; D3–D6 663 mm each | D1–D2 826 mm; D2–D3 435 mm; D3–D6 651 mm each |
| Boom | 14 ft nominal nonconductive boom (1 × 3 in tapered to 1 in) | same | cumulative 4205 mm (13.80 ft) | cumulative 4126 mm (13.54 ft) |

- **Source:** W. Overbeck, K6YNB/N6NB, “The Quagi Antenna” (reprint of “The
  VHF Quagi,” QST April 1977, pp. 11–14), <http://n6nb.com/quagi.htm>;
  construction-dimensions table shown there as the original QST table and
  cross-checked against the 1977 article reprint.
- **Director reconstruction:** the QST table prints only the endpoint range and
  “5 mm steps” for the six tapered directors. For a numeric table use six
  equal steps between the published endpoints: 144.5 MHz = 913.0, 908.2,
  903.4, 898.6, 893.8, 889.0 mm; 147 MHz = 897.0, 892.2, 887.4, 882.6, 877.8,
  873.0 mm. This is a derived linear taper, not extra source precision; the ±1%
  dimension tolerance absorbs the published rounding.
- **Conditions:** original construction is #12 TW copper wire loops with
  insulation left on, 1/8 in rod directors through a wooden boom, direct 50 Ω
  coax feed (SO-239 or type-N) at the driven-loop bottom center. N6NB notes
  that removing/changing insulation shifts resonance; THHN wire needs about 1%
  longer loops based on 2003 tests. The 144.5/147 MHz columns are the published
  endpoints; do not claim a single exact design frequency beyond those anchors.

#### 70 cm ARRL 15-element (ARRL Antenna Book Table 19)

Loop entries are square-loop wire perimeters (#12 TW copper wire); directors
are 1/8 in (3.175 mm) rod through a nonconductive 1 × 2 in × 12 ft Douglas fir
boom tapered to 5/8 in at the ends. Element positions are cumulative from the
reflector; spacings are the interelement values printed in Table 19. Direct
feed is at the driven-loop bottom center with a type-N connector. The table
prints “52-Ω coax”; the N6NB QST article describes a direct 50 Ω feed. Model
with a 50 Ω source and record the source-impedance assumption rather than
claiming a measured 52 Ω match.

| Element | Type / length | Boom position |
|---|---:|---:|
| Reflector | Square loop perimeter 28 in (711.20 mm); side 7 in (177.8 mm) | 0 in (0.0 mm) |
| Driven | Square loop perimeter 26-5/8 in (676.27 mm); side 6.65625 in (169.1 mm) | 7 in (177.8 mm) |
| D1 | Linear 11-3/4 in (298.45 mm) | 12.25 in (311.1 mm) |
| D2 | Linear 11-11/16 in (296.86 mm) | 23.25 in (590.5 mm) |
| D3 | Linear 11-5/8 in (295.27 mm) | 29.125 in (739.8 mm) |
| D4 | Linear 11-9/16 in (293.69 mm) | 37.875 in (962.0 mm) |
| D5 | Linear 11-1/2 in (292.10 mm) | 46.625 in (1184.3 mm) |
| D6 | Linear 11-7/16 in (290.51 mm) | 55.375 in (1406.5 mm) |
| D7 | Linear 11-3/8 in (288.93 mm) | 67.375 in (1711.3 mm) |
| D8 | Linear 11-5/16 in (287.34 mm) | 79.375 in (2016.1 mm) |
| D9 | Linear 11-5/16 in (287.34 mm) | 90.625 in (2301.9 mm) |
| D10 | Linear 11-1/4 in (285.75 mm) | 102.125 in (2594.0 mm) |
| D11 | Linear 11-3/16 in (284.16 mm) | 111.3125 in (2827.3 mm) |
| D12 | Linear 11-1/8 in (282.57 mm) | 123.6875 in (3141.7 mm) |
| D13 | Linear 11-1/16 in (280.99 mm) | 137.4375 in (3490.9 mm) |

- **Source:** ARRL Antenna Book, 18th ed., Table 19, “432-MHz, 15-Element,
  Long Boom Quagi Construction Data,” ARRL supplemental PDF,
  <http://arrl.org/files/file/Product%20Notes/Antenna%20Book/AntBk18-19.pdf>.
  The table prints 137.4375 in between reflector and last director, leaving
  6.5625 in of the 12 ft boom beyond D13.
- **Conditions:** 432 MHz design; element dimensions and boom as printed.
  Wire insulation, boom hardware, spreaders, and feedline are not modeled.
  The table gives no numeric performance target; use N6NB's measured 15-element
  gain range as the only published performance claim and treat `nec2c` F/B/SWR
  values as engine regression baselines, not accuracy references.

### Performance references and regression tolerances

The tolerances below are regression comparison windows, not measurement
uncertainty claims. The reference type distinguishes measurement from
published model.

| Metric / variant | Reference | Regression tolerance | Reference type / conditions |
|---|---|---|---|
| All geometry tables | Published dimensions above | ±1% on each length/spacing/loop side | Published construction data; wire insulation/radius conditions as stated |
| 2 m WB4WEN/Cebik 7- and 8-element SWR | Under 1.9:1 across 144–148 MHz direct 50 Ω | Compare against 1.9:1 with 0.1 SWR solver margin (accept ≤2.0:1) | Published NEC-4 model; 1/4 in Al; free space |
| 2 m Cebik 8-element F/B | Above 20 dB across 144–148 MHz (180°, average, worst case) | ±3 dB (accept ≥17 dB) | Published NEC-4 model; 1/4 in Al; free space |
| 2 m Cebik 7-element F/B | Similar curve to the Handbook quagi; not claimed >20 dB everywhere | Trend/report only; no pass/fail floor unless a source is added | Published NEC-4 model; 1/4 in Al; free space |
| 2 m Cebik 8- vs 7-element gain | +0.3 to +0.4 dB from the added director; 1/4 in gain variation under 0.6 dB across band | ±1 dB on the differential/trend | Published NEC-4 model; 1/4 in Al; free space |
| 2 m Handbook 7-element | Higher SWR/narrower 2:1 band and 0.4–0.5 dB lower gain with ~1 dB band variation vs 1/4 in models | Reproduce as a limitation/trend, not a pass/fail accuracy claim | Published NEC-4 model; #14 AWG; free space |
| 2 m N6NB 8-element measured gain | 12–13 dBd typical (up to 14.2 dBd reported; one quagi ranged 11.5–14.2 dBd across three conferences) | ±1 dB around the published 12–13 dBd range (accept 11–14 dBd); do not target 14.2 dBd | Measurement at West Coast VHF Conference range measurements against a dipole; 144 MHz |
| 70 cm N6NB 15-element measured gain | 14–15 dBd typical | ±1 dB around the published range (accept 13–16 dBd) | Measurement at VHF conference range; 432 MHz |
| 70 cm ARRL 15-element F/B and SWR | No numeric target in Table 19 | Record `nec2c` baseline with engine version/conditions; no accuracy claim | Published geometry; model baseline only |

The 432 MHz ARRL table prints element dimensions and construction materials
only; it does not publish F/B or SWR values. Do not convert a `nec2c` run into
an accuracy claim without adding a traceable independent source. The N6NB
measured gains cover the N6NB 8-element 2 m and 15-element 432 MHz designs;
only apply them as pass/fail targets to those geometries.

### Estimator

- **Method:** reference-scaled from the published 2 m WB4WEN/Cebik 7/8-element
  and 70 cm ARRL 15-element tables. Scale all longitudinal dimensions (loop
  sides/perimeters, director lengths, spacings, boom length) by
  `f_reference / f_target`; keep element diameters/radii at the published
  construction values and show that limitation.
- **Reference anchors:** 146 MHz for the Cebik 2 m models; 144.5/147 MHz for
  the N6NB 2 m table; 432 MHz for ARRL Table 19.
- **Confidence:** `reference_scaled` inside the published 2 m (144–148 MHz)
  and 70 cm anchors (use the 432 MHz design as the 70 cm anchor); outside those
  published ranges use heuristic scaling with a visible warning. Do not offer
  a frequency-first estimate below 144 MHz or outside VHF/UHF as a validated
  design.
- **Tolerance declaration:** ±1% on dimensions, ±1 dB on gain, ±3 dB on F/B,
  as registered in the backlog; state these are comparison/regression
  tolerances, not measurement uncertainties.

### Model implementation

- Store canonical geometry in metres with separate loop-radii and
  director-radii fields; wire materials remain explicit (copper loops and
  aluminum/rod directors). Keep square-loop side/perimeter consistent; the
  ARRL and N6NB tables are perimeters and the Cebik EZNEC extracts are sides.
- Geometry: reflector loop closed, driven loop split at the bottom center with
  the feed on the gap/segment; linear directors through the boom axis.
  Horizontal polarization is the primary orientation; vertical polarization
  rotates the loops/directors and feed side without changing the free-space
  physics. Nonconductive boom is the default; metal-boom correction is
  explicitly out of scope.
- Reference solver QA uses free space for the Cebik models and records the
  model/engine/version/segmentation/ground conditions; 2 m/70 cm installation
  simulation uses the user's height, ground, and orientation. Do not compare
  the free-space model directly to the N6NB conference range measurements
  without noting the condition difference.
- Feed: ideal 50 Ω source at the driven-loop bottom center; no gamma/Tee match,
  balun, choke, or feedline model. Record the ARRL printed 52-Ω note as a
  source caveat, not as a verified impedance.
- Explicit limitations: TW/THHN insulation and ~1% THHN loop-length shift,
  loop non-squareness, spreader/boom hardware, element taper/cut tolerance,
  feedline radiation, balun/choke loss, weather/icing, stacking/phasing,
  commercial hardware, and absolute impedance measurement.

### Evidence ceiling and limitations

- **A/B** for N6NB measured 2 m 8-element and 432 MHz 15-element gain ranges
  (range/contest measurements against a dipole, ±1 dB regression window).
- **B** for Cebik modeled 2 m geometry, SWR bandwidth, F/B (>20 dB for the
  8-element 1/4 in model), and relative gain trends; **B** for ARRL 70 cm
  geometry and N6NB 2 m/70 cm construction tables.
- **C** for absolute impedance, pattern details without a published numeric
  target, feedline/balun behavior, and any 70 cm F/B/SWR accuracy claim.
- Source-attribution correction for the backlog: the 13.56 dBd at 144.1 MHz
  figure in the KA2LIM slide is the **W5UN Quagi 97**, an 11-element 23 ft 9 in
  boom free-space model that the slide says was never built or verified; it is
  not a KA2LIM measurement and is excluded from the canonical package. The
  KA2LIM-built 15-element 2 m Quagi (28 ft boom) is also outside this 7/8-element
  scope.

### Source list

- W. Overbeck, K6YNB/N6NB, “The VHF Quagi,” *QST*, April 1977, pp. 11–14,
  and “The Long-Boom Quagi,” *QST*, February 1978, pp. 20–21; reprint:
  <http://n6nb.com/quagi.htm>.
- L. B. Cebik, W4RNL, “Quagi and Yagi on 2 Meters: Some Preliminary Notes,”
  updated 2001-04-16,
  <https://antenna2.github.io/cebik/content/vhf/qy.html>.
- ARRL, *The ARRL Antenna Book*, 18th ed., Table 19,
  <http://arrl.org/files/file/Product%20Notes/Antenna%20Book/AntBk18-19.pdf>.
- KA2LIM, “The Quagi Revisited,” 2019 presentation,
  <https://newsvhf.com/conference/2019-45/Presentations/KA2LIM-The_Quagi_Revisited.pdf>
  (used for the W5UN attribution correction and the out-of-scope 15-element
  build comparison).

## CW3 — Phased 2-element beam (ZL Special primary; HB9CV variant) — accepted 2026-12-15

### Identity and scope

Two horizontal half-wave elements spaced about 0.125 λ apart and connected by
a phase line. In the ZL Special the feed is at the junction of the forward
element centre and the phase line; the HB9CV feeds the two elements through
gamma/Tee matching bars and crossed phase lines. The package covers:

- **10 m ZL Special primary** — Cebik's straight-dipole 28.5 MHz model:
  forward 0.465 λ, rear 0.506 λ, spacing 0.125 λ, 1/2 in aluminium elements,
  a 35 Ω RG-83 phase line (VF 0.66) with 0.13 λ physical length, and an
  optional 0.13 λ matching section of the same line. This is the primary
  numerical solver regression.
- **10 m HB9CV** — Cebik's extract of Rothammels 10th edition geometry:
  0.46 λ forward, 0.508 λ rear, 0.125 λ spacing, 1 in tubing, with the
  gamma/Tee matching system explicitly not modeled. Solver QA is limited to
  ideal-source pattern/gain limits and the published matched-model range.
- **2 m, 6 m and 10 m HB9CV construction presets** — DK7ZB's published
  dimensions and construction data, with the gamma/C feed network documented
  but not modeled.
- **Folded-dipole measured test antenna** — Cebik/W7EL 3/8 in folded-dipole
  test build at 28.5 MHz (Belden 8230 300 Ω twinlead, VF 0.80), recorded as
  measured/qualitative corroboration, not as a canonical folded-element
  solver variant.

The canonical family model is two straight elements plus a transmission-line
phase line and feed markers. Folded-dipole elements, gamma/Tee/capacitor
matching, boom/hardware, baluns and the N7CL/capacitive-loaded or long-element
alternatives are out of scope. Presets cover 10 m ZL Special, 10 m HB9CV and
the 2 m/6 m DK7ZB HB9CV builds; 6 m/2 m ZL Special use the documented
reference scaling with a visible limitation.

### Published geometry

#### 10 m ZL Special (Cebik 28.5 MHz straight-dipole model)

At 28.5 MHz, λ = 299,792,458 / 28.5e6 = 10.5190 m = 414.135 in = 34.5113 ft
(derived from the published wavelength fractions).

| Item | Published value | Metres | Inches (feet) |
|---|---:|---:|---:|
| Forward element | 0.465 λ | 4.8914 | 192.57 (16.0477) |
| Rear element | 0.506 λ | 5.3226 | 209.55 (17.4627) |
| Element spacing (centre-to-centre) | 0.125 λ | 1.3149 | 51.77 (4.3139) |
| Element diameter | 0.500 in (0.001207 λ) | 0.01270 | 0.500 |
| Phase line | RG-83, 35 Ω, VF 0.66, physical 0.13 λ (electrical 0.197 λ) | 1.3675 | 53.84 (4.4865) |
| Feed matching section | same 35 Ω RG-83 line, 0.13 λ physical | 1.3675 | 53.84 (4.4865) |

- **Source:** L. B. Cebik, W4RNL, “Some Notes on Two-Element Horizontal
  Phased Arrays, Part 3: The Limits of a Single Phase Line: The ZL-Special,”
  updated 2002-03-14, <https://antenna2.github.io/cebik/content/phase/ph3.html>;
  originally in *National Contest Journal* (Mar/Apr 2002). Also “Modeling and
  Understanding Small Beams, Part 5: The ZL Special,” *Communications
  Quarterly* (Winter 1997), 72–90,
  <https://antenna2.github.io/cebik/content/mu/mu5a.html>; and Part 4,
  updated 2002-05-10,
  <https://antenna2.github.io/cebik/content/phase/ph4.html>.
- **Feed/orientation convention:** feed at the forward element centre joined
  to the phase-line input; the other end connects to the rear element centre
  with the half-twist represented by reversing the rear element wire
  orientation relative to the forward element (Cebik's model convention) or
  an equivalent 180° line/terminal reversal. The phase line is an ideal
  lossless NEC transmission line, not a physical wire routed near the
  elements.
- **Conditions:** element material aluminium; free-space models for the gain
  and F/B values below; Cebik's comparative ground table uses 1 λ height over
  good/real ground at 28.5 MHz. The line's electrical length is 0.13/0.66 =
  0.1970 λ (70.9° at 28.5 MHz).

**Cebik model reference values:**

- **2-source model (step 1):** forward relative current 1.0 ∠ 0°, rear
  0.8935 ∠ −44.18°; rear relative voltage 26.24 ∠ −23.58°, forward
  33.53 ∠ 31.94°; individual impedances rear 27.49 + j10.34 Ω and forward
  28.46 + j17.76 Ω. Free-space gain 6.34 dBi, 180° front-to-back 30.15 dB.
- **Transmission-line single feed (step 3):** with the 35 Ω, VF 0.66,
  0.13 λ physical line connected, rear current 0.5734 ∠ −60.80°, forward
  0.6418 ∠ −16.62°, feedpoint 1.0 ∠ 0°; source impedance
  20.76 + j5.70 Ω; net element phase difference −44.18°; same free-space
  gain 6.34 dBi and 180° F/B 30.15 dB. The line input in the isolated
  step-2 model has relative current 0.664 ∠ 44.25°, voltage
  33.56 ∠ 32.02°, and impedance 49.74 − j8.98 Ω.
- **With matching section (step 4):** input impedance 60.32 + j6.49 Ω,
  feed voltage 60.67 ∠ 6.14°, rear current 0.9774 ∠ −133.7°, forward current
  1.0939 ∠ −89.48°; Cebik reports a satisfactory 50 Ω SWR curve (no numeric
  SWR table is printed).
- **28–29 MHz sweep:** gain changes by about 0.9 dB; 180° F/B stays above
  20 dB from 28.0 MHz to above 28.8 MHz; source impedance is just above 20 Ω
  before matching.
- **1 λ above good ground at 28.5 MHz (comparative table):** gain 11.68 dBi
  at 14° take-off, second lobe 9.51 dBi at 47°, main-to-second-lobe ratio
  −2.17 dB, front-to-back 31.62 dB (same table: reflector-driver Yagi
  11.61 dBi / 12.52 dB; driver-director Yagi 11.83 dBi / 19.58 dB).
- **Cebik folded 3/8 in test model (Table 5, 35 ft over real medium earth):**
  front 16.23 ft, rear 16.34 ft, spacing 4.27 ft, 3/8 in wide folded-dipole
  elements, 300 Ω twinlead line (VF 0.80); calculated Z0 299.8 Ω with rear
  current phase −42.53° and 0.07° return-phase difference; modelled F/B
  43.20 dB, feedpoint 41.5 + j38.0 Ω (calculated 41.4 + j38.0 Ω). No gain is
  tabulated on Cebik's Table 5.

#### Folded-dipole measured test antenna and W7EL Field-Day Special

- **Cebik/W7EL 10 m folded dipole:** W7EL's Field-Day Special uses folded
  dipoles about 16 ft 2 in (4.9276 m) long and a 300 Ω phasing section
  4 ft 3¼ in (1.3018 m) long with a half twist; Cebik's tested improved 3/8 in
  model used 16.23 ft front, 16.34 ft rear, 4.27 ft spacing, 300 Ω line
  (VF 0.80). The built antenna used Belden 8230 300 Ω twinlead, was pruned
  for 28.5 MHz at slightly more than 20 ft height to 16 ft 0 in and
  16 ft 1 in (1–2% shorter for the insulation), and used 300 pF series
  capacitors in each feed leg on the antenna side of a choke balun.
  Feedpoint at resonance was about 40 Ω resistive. Point-to-point contacts
  gave a front-to-back ratio at the design frequency that rivalled a Moxon
  rectangle, and SWR stayed within 2:1 across the first MHz of 10 m; no
  numeric gain or F/B measurement is published, and the lowest SWR does not
  mark the exact rear-null frequency.
- **Source:** Cebik, “The Poor Old ZL Special,” updated 1997-03-17,
  <https://antenna2.github.io/cebik/content/a10/ant7.html>, and
  “Modeling and Understanding Small Beams, Part 5,” *Communications
  Quarterly* (Winter 1997), 72–90,
  <https://antenna2.github.io/cebik/content/mu/mu5a.html>. Cebik states that
  most decent ZL Specials show about 6.1 dBi free-space forward gain, and for
  the physically described folded version the casual 20 ft real-medium-earth
  pattern gives better than 15 dB front-to-rear across the entire backside.
  These are modelled/qualitative values, not measured absolute-gain or
  numeric F/B references.
- **Condition caveat:** the 35 ft folded model and the >20 ft built antenna
  are different environments; do not use one as a direct pass/fail target
  for the other, and do not extrapolate the >15 dB qualitative statement to
  an unmodelled antenna.

#### 10 m HB9CV (Rothammels via Cebik)

| Item | Published value | Metres | λ |
|---|---:|---:|---:|
| Forward element | 190.5 in | 4.8387 | 0.4600 |
| Rear element | 210.31 in | 5.3419 | 0.5078 |
| Element spacing | 51.77 in | 1.3150 | 0.1250 |
| Element diameter | 1.00 in | 0.02540 | 0.00241 |

- **Source:** L. B. Cebik, W4RNL, “The HB9CV Phased Array and Gain
  Comparisons,” updated 1998-02-10 and 1999-09-18,
  <https://antenna2.github.io/cebik/content/phase/hb.html>, citing
  K. Rothammel, *Antennenbuch*, 10th ed. (Berlin, 1984), provided by
  KB2YVC/DE8FGO; element lengths in Cebik's text are 0.46 λ forward and
  0.50 λ rear (rounded; Part 4 uses 0.508 λ), with 0.125 λ spacing and
  tubing diameter about 0.0025 λ. Wire versions are given as 0.47 λ and
  0.51 λ.
- **Rothammels feed context:** Cebik reports two versions, balanced-line
  (150 Ω feedpoint) and unbalanced/coax (75 Ω feedpoint), with gamma/Tee
  matching. The exact matching geometry (1 in bars/connectors, 0.0096 λ =
  4 in spacing from the main element, Tee length 0.125 λ, one-sided gamma
  length 0.053 λ, 300 Ω Tee line or 75 Ω VF 0.66 gamma line) is Cebik's
  model assumption, not a specification of the original HB9CV instruction
  set. Matching is out of scope for this package.
- **Ideal-source limits (free space, 28.5 MHz):**
  - Maximum gain 7.32 dBi with rear relative current 0.90 at −18°
    (162° standard rear phasing); 180° F/B is only 7.2 dB.
  - Maximum 180° F/B above 50 dB with rear relative current 0.92 at −44°
    (136°); gain 6.37 dBi (about 0.9 dB below maximum gain), worst-case
    rearward lobe about 20 dB down from the forward lobe.
- **Matched-model range (Cebik):** common phase-line impedances 50–450 Ω and
  varied velocity factors with Tee/gamma matching gave 6.2–6.54 dBi
  free-space gain and 19.5–26.1 dB F/B at the design centre; the most stable
  nonsymmetrical gamma model (1 in elements and bars, 75 Ω VF 0.66 line)
  gave about 6.2 dBi and 20 dB ±3 dB across 28–29 MHz with a 53 Ω source and
  at least 750 kHz of <2:1 SWR bandwidth. Cebik warns that higher reported
  gains (up to 8.2 dBi) came from invalid NEC models.

#### DK7ZB HB9CV construction data (2 m, 6 m, 10 m)

All dimensions are millimetres from Table 1 of DK7ZB's *Funkamateur*
12/97 article; R = reflector, S = radiator/forward element, A = element
spacing, RS/SS = phase-line/gamma tap offsets from the boom centre as drawn
in the article's schema, C = series capacitor at point x. The printed values
are authoritative construction dimensions.

| Band | R (mm) | S (mm) | A (mm) | RS (mm) | SS (mm) | C at x (pF) | Boom | Element tube |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 10 m | 5300 | 4900 | 1330 | 800 | 760 | 56 | 1.40 m, 25 × 25 × 2 mm square Al | 16 × 1 mm centre + 12 × 1 mm ends (telescoping) |
| 6 m | 3000 | 2770 | 750 | 450 | 430 | 30 | 0.78 m, 25 × 25 × 2 mm square Al | 16 × 1 mm centre + 12 × 1 mm ends (telescoping) |
| 2 m | 1020 | 945 | 260 | 190 | 180 | 12 | 0.26 m, 15 × 15 × 1 mm square Al | one piece 8 × 1 mm round Al per element |

- **Source:** M. Steyer, DK7ZB, “HB9CV-Antennen für 2 m, 6 m und 10 m,”
  *Funkamateur* 12/97, pp. 1446–1447,
  <https://qsl.net/dk7zb/Download/hb9cv.pdf> (also
  <http://dk7zb.darc.de/Download/hb9cv.pdf>); and “The 2-Element-HB9CV-Beam,”
  <https://dk7zb.darc.de/HB9CV/Details-HB9CV.htm> (accessed 2026-12-15).
  The 2 m SS value is 180 mm in the article's table image; the page text and
  the PDF's extracted text layer can misread it as 190 mm—use 180 mm.
- **Feed/phase-line note:** DK7ZB describes a coax-fed HB9CV with two crossed
  phase lines (225° phase difference at 0.125 λ spacing) and a gamma/series-C
  match. For 2 m the phase line is 1.5–2 mm copper wire (or 2 mm brass on
  the web page) held about 5 mm from the elements/boom; for 6 m/10 m it is
  the inner conductor plus dielectric of RG-213 coax. The 2 m web page gives
  a 15 pF trim value at x while the article's table lists 12 pF; both are
  published and the capacitor is not modeled. The 2 m page states 144–146 MHz,
  but its 1020/945 mm lengths equal the article's l(R) = 150/f and
  l(S) = 139/f at about 147 MHz; the 6 m row corresponds to about 50 MHz and
  the 10 m row to about 28.3 MHz. Use the printed dimensions and record this
  frequency discrepancy; do not silently retune the table. The 2 m printed
  RS/SS (190/180 mm) also differ from 0.076 λ/0.072 λ at 147 MHz
  (~155/147 mm); the table values are retained.
- **Published performance claims:** the 2 m DK7ZB page lists 4.15 dBd,
  F/B > 20 dB, 3 dB horizontal/vertical beamwidths printed as 69.2°/141.8°,
  and plots referenced to 0 dB = 4.17 dBd. The article states roughly 4.2 dBd
  and good F/B around 20 dB, with <1.5:1 SWR bandwidth >600 kHz on 10 m and
  nearly 1 MHz on 6 m, and notes that HB9CV resonance falls slightly when
  raised. Height/ground/model conditions for the 2 m gain, F/B and beamwidth
  figures are not stated. Treat them as construction-source sanity checks,
  not as an independent accuracy target; the printed horizontal/vertical
  beamwidth labels are retained without reinterpretation.

### Performance references and regression tolerances

The tolerances below are solver regression windows, not measurement
uncertainty claims. Geometry tolerances are ±2% on element lengths, spacing
and physical phase-line length; element diameter, Z0 and VF use the published
values exactly.

| Metric / variant | Reference | Regression tolerance | Reference type / conditions |
|---|---|---|---|
| All geometry tables | Published dimensions above | ±2% on lengths/spacing/phase-line physical length | Published construction/model data; exact diameter, Z0, VF |
| ZL Special 2-source, 10 m | Forward 1.0 ∠ 0°, rear 0.8935 ∠ −44.18°; rear 27.49 + j10.34 Ω, forward 28.46 + j17.76 Ω; 6.34 dBi, F/B 30.15 dB | Current magnitude ±5%, phase ±2°, R ±2 Ω, X ±3 Ω, gain ±1 dB, F/B ±3 dB | Cebik free-space NEC model, 0.5 in Al, 28.5 MHz |
| ZL Special transmission-line, 10 m | 35 Ω, VF 0.66, physical 0.13 λ; source 20.76 + j5.70 Ω; 6.34 dBi, F/B 30.15 dB | Feedpoint R ±2 Ω, X ±3 Ω; gain ±1 dB, F/B ±3 dB | Cebik free-space NEC model with ideal TL, 28.5 MHz |
| ZL Special matching section, 10 m | 0.13 λ of 35 Ω VF 0.66 line; source-side model 60.32 + j6.49 Ω; satisfactory 50 Ω SWR curve | Record model R/X and SWR baseline; no tighter numeric accuracy claim (source prints no SWR table) | Cebik NEC step 4, 28.5 MHz |
| ZL Special 28–29 MHz sweep | Gain change ≈0.9 dB; F/B > 20 dB from 28.0 MHz to above 28.8 MHz; source just above 20 Ω before match | Gain trend ±1 dB around published variation; accept F/B floor ≥17 dB (3 dB solver margin) over 28.0–28.8 MHz | Cebik model sweep, free space |
| ZL Special ground comparison | 1 λ above good ground: 11.68 dBi at 14°, second lobe 9.51 dBi at 47°, F/B 31.62 dB | Gain ±1 dB, F/B ±3 dB only if the solver ground model matches Cebik's “good ground” condition; otherwise trend/report only | Cebik NEC comparative table, 28.5 MHz |
| Cebik 3/8 in folded model | 35 ft real medium earth: F/B 43.20 dB, 41.5 + j38.0 Ω; Z0 299.8 Ω | F/B ±3 dB, R ±2 Ω, X ±3 Ω only if folded geometry and 300 Ω VF 0.80 line are modeled under the same condition; canonical straight-element family may record as source baseline only | Cebik NEC-4/MININEC model, no absolute-gain target |
| W7EL/Cebik measured test antenna | ~40 Ω resistive feedpoint; SWR <2:1 across first MHz; F/B qualitatively rivalled Moxon; no numeric gain/F/B | Qualitative/construction validation only; no pass/fail numeric accuracy claim | Built 3/8 in folded dipoles, Belden 8230, 28.5 MHz, >20 ft, 300 pF series caps; coarse point-to-point test |
| HB9CV 10 m geometry | 190.5 in forward, 210.31 in rear, 51.77 in spacing, 1 in diameter | ±2% on lengths/spacing | Rothammels via Cebik; construction/model geometry |
| HB9CV ideal-source maximum gain | 7.32 dBi at rear 0.90 ∠ −18°; F/B 7.2 dB | Gain ±1 dB, F/B ±3 dB, current ±5%/±2° | Cebik free-space 2-source model, 28.5 MHz, 1 in Al |
| HB9CV ideal-source maximum F/B | >50 dB at rear 0.92 ∠ −44°, gain 6.37 dBi, worst rear lobe ~20 dB down | Gain ±1 dB; 180° F/B ≥47 dB (3 dB margin below the >50 dB floor); rearward worst lobe ≥17 dB down (3 dB margin) | Cebik free-space 2-source model, 28.5 MHz |
| HB9CV matched practical range | 6.2–6.54 dBi, F/B 19.5–26.1 dB; stable gamma 6.2 dBi / F/B 20 ±3 dB, 53 Ω source | Cross-check/report only while gamma/Tee matching is not modeled; do not claim exact HB9CV input impedance | Cebik Tee/gamma NEC models; original Rothammels feed 150 Ω balanced / 75 Ω unbalanced |
| DK7ZB 2 m/6 m/10 m construction presets | Tables above | ±2% on lengths/spacing; exact tube diameters/frequencies as recorded | DK7ZB FA 12/97 and web page; geometry only |
| DK7ZB 2 m performance sanity | 4.15 dBd (6.30 dBi; article says ~4.2 dBd = 6.35 dBi), F/B >20 dB, beamwidths printed 69.2°/141.8° | Gain window 6.30 dBi ±1 dB, F/B floor accept ≥17 dB, beamwidths report-only due unstated conditions and orientation label | Published construction-source claim, conditions not stated; secondary sanity only, not a strict pass/fail |

No A-grade claim is made. The Cebik 10 m values are published model results,
the DK7ZB 2 m values are published construction/article claims without stated
solver conditions, and the test-antenna F/B is qualitative.

### Estimator

- **Method:** reference-scaled from Cebik's 28.5 MHz ZL Special and DK7ZB's
  2 m/6 m/10 m HB9CV tables. Scale element lengths and spacing inversely with
  frequency using the published anchors; scale phase-line physical length
  from its published wavelength/electrical length while keeping the published
  Z0 and VF fixed. Element diameter stays at the selected construction value
  (the resulting diameter/λ change is shown as a limitation); do not silently
  shrink tubing to preserve d/λ.
- **Reference anchors:** 28.5 MHz Cebik ZL Special; ~28.3 MHz DK7ZB 10 m;
  ~50 MHz DK7ZB 6 m; ~147 MHz DK7ZB 2 m (with the published 144–146 MHz label
  caveat). Use exact preset tables inside those designs.
- **Confidence:** `reference_scaled` inside the published 10 m, 6 m and 2 m
  ranges; heuristic outside with a visible warning. Do not present a
  frequency-first estimate as a validated design outside the published
  ranges.
- **Tolerance declaration:** ±2% element/phase-line dimensions, ±1 dB gain,
  ±3 dB F/B, as registered in the backlog; state these are comparison
  tolerances, not measurement uncertainties.

### Model implementation

- Store canonical geometry in metres: forward and rear element lengths and
  radius, spacing (centre-to-centre), boom length, phase-line Z0, VF and
  physical length, optional matching-section length/Z0/VF, feed topology,
  variant (ZL Special / HB9CV), polarization, height and ground. Preserve the
  half-twist orientation convention explicitly (rear-element reversed wire
  sense or equivalent 180° terminal reversal); do not model an untwisted
  same-sense connection.
- Draw two straight elements and the phase-line/feed markers in the scene and
  construction/report geometry. The solver phase line is an ideal NEC
  transmission line (TL) between the rear centre and the forward junction,
  not a wire routed close to the elements, because physical routing would add
  mutual coupling not present in the reference models.
- Reference solver QA uses free space for the Cebik 2-source and TL
  regressions, then optionally Cebik's 1 λ good-ground condition with matched
  ground settings. Installation simulations use the user's height, ground and
  polarization. Render horizontal polarization as primary; vertical rotates
  the element/feed geometry without changing the free-space physics.
- ZL Special feed: single source at the forward element/phase-line junction;
  the optional 0.13 λ 35 Ω RG-83 matching section may be modeled as a second
  ideal TL for the 50 Ω trend, with the direct 20.76 + j5.70 Ω feedpoint
  recorded. HB9CV feed: ideal sources or ideal-source pattern/gain only; no
  gamma/Tee/capacitor match model and no exact HB9CV input-impedance or 50 Ω
  claim. Keep the “gamma/Tee/capacitor match not modeled” limitation visible
  in the editor, reports and validation text.
- Explicit limitations: phase-line VF/Z0 sensitivity; real ground and height
  effect on F/B; folded/twinlead geometry not implemented; insulation
  shortening (1–2% measured on twinlead elements); wire/tube taper on DK7ZB
  6 m/10 m elements; metal boom/phase-line interaction; construction pruning
  and capacitor trimming; balun/choke and feedline loss/radiation; stacking;
  commercial hardware; and the published 2 m/6 m/10 m frequency and
  RS/SS/capacitor discrepancies recorded above.

### Evidence ceiling and limitations

- **B** for ZL Special published geometry, Cebik 2-source and transmission-line
  free-space gain/F/B/R-X, 28–29 MHz sweep trends, the optional matching
  section model, Cebik's ground-comparison baseline, and the constructed
  test-antenna's qualitative validation.
- **B** for HB9CV published element geometry and Cebik's ideal-source
  gain/F/B limits; **C** for HB9CV feed/gamma/Tee/capacitor matching, exact
  input impedance, real-build SWR, absolute measured gain/pattern, and the
  DK7ZB performance claims whose model/measurement conditions are not stated.
- **C** for absolute measured gain, numeric measured F/B patterns, folded
  twinlead element modeling, and any claim beyond the published ranges.
  No A claim and no invented measurement value.

### Source list

- L. B. Cebik, W4RNL, “Some Notes on Two-Element Horizontal Phased Arrays,
  Part 3: The Limits of a Single Phase Line: The ZL-Special,” updated
  2002-03-14, <https://antenna2.github.io/cebik/content/phase/ph3.html>.
- L. B. Cebik, W4RNL, “Some Notes on Two-Element Horizontal Phased Arrays,
  Part 4: Removing the Limits of a Single Phase Line by Element Matching,”
  updated 2002-05-10,
  <https://antenna2.github.io/cebik/content/phase/ph4.html>.
- L. B. Cebik, W4RNL, “Modeling and Understanding Small Beams, Part 5: The ZL
  Special,” *Communications Quarterly* (Winter 1997), 72–90,
  <https://antenna2.github.io/cebik/content/mu/mu5a.html>.
- L. B. Cebik, W4RNL, “The HB9CV Phased Array and Gain Comparisons,” updated
  1998-02-10, 1999-09-18,
  <https://antenna2.github.io/cebik/content/phase/hb.html>.
- L. B. Cebik, W4RNL, “The Poor Old ZL Special” (An-Ten-Ten-nas No. 7),
  updated 1997-03-17,
  <https://antenna2.github.io/cebik/content/a10/ant7.html>.
- M. Steyer, DK7ZB, “HB9CV-Antennen für 2 m, 6 m und 10 m,”
  *Funkamateur* 12/97, pp. 1446–1447,
  <https://qsl.net/dk7zb/Download/hb9cv.pdf> and
  <http://dk7zb.darc.de/Download/hb9cv.pdf>.
- M. Steyer, DK7ZB, “The 2-Element-HB9CV-Beam: Construction by DK7ZB for
  2m, 6m and 10m,” <https://dk7zb.darc.de/HB9CV/Details-HB9CV.htm>
  (accessed 2026-12-15).
- K. Rothammel, *Antennenbuch*, 10th ed. (Berlin, 1984), HB9CV dimensions as
  quoted by Cebik in the HB9CV article above (not independently accessed).

## CW4 — K9AY / Flag / Pennant (K9AY primary; Flag and Pennant variants) — accepted 2026-12-15

### Identity and scope

Compact terminated receiving loops in a vertical plane. They are small phased
arrays rather than conventional resonant loops: a termination resistance
controls the rear null, and the pattern is used for receive directivity. The
package covers:

- **K9AY quasi-delta primary (160/80 m)** — Gary Breed's 1997 QST loop:
  85 ft of wire on a 25 ft support, about 30 ft wide, 5 ft side supports,
  9:1 matching transformer, ground rod, and 390 Ω/560 Ω/470 Ω termination
  choices for 160 m, 80 m, and dual-band compromise. This is the primary
  numerical solver regression.
- **Flag variant** — K6SE/WA1ION rectangular 29 ft × 14 ft ground-independent
  loop, fed at the midpoint of one vertical side through a 16:1 transformer
  and terminated at the midpoint of the opposite vertical side (typically
  about 900 Ω).
- **Pennant variant** — K6SE/WA1ION triangular loop with a 14 ft vertical
  feed side, two 29 ft 10 in sloping sides meeting at a point 29 ft from the
  vertical side, fed at the vertical-side midpoint through a 16:1 transformer
  and terminated at the apex (typically about 900 Ω, principal-axis optimum
  about 700–1000 Ω).

The canonical family model is one terminated wire loop with a feed, a
termination resistance (with optional series reactance), an ideal feed
transformer ratio, vertical-plane orientation/azimuth, bottom height, wire
radius/material, and ground. K9AY is grounded at the base; Flag and Pennant
are ground-independent and use a balanced feedpoint transformer. Out of scope:
multi-loop end-fire arrays and four-squares, preamplifiers/noise figure,
transformer/choke parasitics, common-mode choking, relay/control boxes,
physical ground rod/radial conductors, mast/tree/fence coupling, on-air
patterns, receive sensitivity, and absolute gain.

### Published geometry

#### K9AY quasi-delta (QST 1997)

The QST Figure 2 loop is a four-segment closed polyline in the vertical plane:
apex at the 25 ft support, left/right side supports at 15 ft either side and
5 ft high, and the base feed/termination point at ground level. The same
figure labels 85 ft total loop wire. The corner-to-corner geometric path sums
to 81.6228 ft (24.8786 m), while the printed 85 ft (25.908 m) includes a
construction allowance/pigtails; both are recorded rather than silently
reconciled.

| Item | Published value | Metres / feet |
|---|---:|---:|
| Apex support height | 25 ft | 7.620 m |
| Side-support offset from base centreline | ±15 ft (30 ft span) | ±4.572 m (9.144 m span) |
| Side-support height above ground | 5 ft | 1.524 m |
| Base feed/termination height | ground level | 0 m |
| Corner-path loop wire length (derived) | 81.6228 ft | 24.8786 m |
| Printed loop wire length | 85 ft | 25.908 m |
| Wire recommendation | #14 copper ("almost any wire size will do") | 1.628 mm diameter / 0.814 mm radius if #14 is used |
| Matching transformer | 9:1 impedance ratio (3:1 turns ratio) | — |
| Terminating resistor | 390 Ω optimum at 160 m; 560 Ω optimum at 80 m; 470 Ω compromise | — |
| Ground rod | 3–4 ft copper pipe, 1/2–3/4 in diameter | 0.914–1.219 m |

- **Source:** Gary Breed, K9AY, “The K9AY Terminated Loop—A Compact, Directional
  Receiving Antenna,” *QST*, vol. 81, no. 9, pp. 43–46, September 1997; Figure 2
  and construction text, mirrored at
  <https://engineeringradio.us/blog/wp-content/uploads/2011/02/k9ay_orig.pdf>;
  AY Technologies construction note,
  <https://www.aytechnologies.com/TechData/LoopInstall.htm>, and FAQ,
  <https://www.aytechnologies.com/TechData/LoopFAQ.htm>.
- **Feed/orientation convention:** base grounded at the central ground rod;
  one base end connects through the 9:1 transformer to the 50 Ω feed line and
  the other through Rterm to ground. Exchanging feed and termination reverses
  the pattern. The loop fires toward the feedpoint side, away from the
  termination; the rear null is at a high elevation angle. The two-loop
  crossed four-direction system is out of scope.
- **Conditions and limits:** the QST modeling used EZNEC/NEC-2 over “real”
  ground; the article does not print the exact ground constants and notes that
  NEC-2 high-accuracy ground results vary with segmentation, while a
  MININEC-type ground gives more consistent results but the deepest measured
  null needed a lower termination than that model predicted. The QST plots
  are a “best fit” between modeled and observed performance. QST states the
  maximum loop circumference is a little over 1/4 λ at the highest operating
  frequency; the K9AY FAQ states the upper limit is about 0.3 λ overall wire
  length (about 0.1 λ diameter/longest diagonal) and that the published
  25 ft × ±15 ft dimensions are right at the 80 m limit. Using the printed
  85 ft wire, the derived electrical sizes are 0.1577 λ at 1.825 MHz,
  0.3029 λ at 3.505 MHz, and 0.1069 λ for the 30 ft span at 3.505 MHz. This
  0.30 λ value is above the backlog's provisional “<1/4 λ” optimizer
  constraint; the optimizer constraint must be corrected to accommodate the
  published 80 m geometry (use the documented 0.31 λ upper bound, or preserve
  the exact preset). The corner-path value is 0.2909 λ at 3.505 MHz.
- **Termination sweep:** QST gives 390 Ω at 160 m, 560 Ω at 80 m, and 470 Ω
  as the dual-band compromise with average ground conductivity. The K9AY FAQ
  describes an 8-step 340–680 Ω control range and says 390 Ω works for a wide
  range of soils. The canonical preset model uses the exact 390/560/470 Ω
  values; no exact F/B dB target is assigned because the ground conditions
  are not fully specified, but the optimum-R trend (higher resistance at
  80 m than 160 m, with 470 Ω between) is the regression target.

#### Flag and Pennant (K6SE/WA1ION)

The K6SE July 2000 QST article gives the ground-independent Flag and Pennant
as 14 ft × 29 ft structures. WA1ION reproduces the Flag as a rectangle and
gives the Pennant as a symmetric triangle with a 14 ft vertical feed side and
two 29 ft 10 in sloping sides meeting 29 ft from the vertical side. WA1ION's
rounded Pennant sketch (2.15 m + 2.15 m vertical, 9.15 m sloping sides) is
the same geometry to its printed precision.

| Variant/item | Published value | Metres / feet |
|---|---:|---:|
| Flag horizontal width | 29 ft | 8.8392 m |
| Flag vertical side height | 14 ft | 4.2672 m |
| Flag wire perimeter (derived) | 86 ft | 26.2128 m |
| Pennant vertical feed side | 14 ft | 4.2672 m |
| Pennant sloping sides (each) | 29 ft 10 in | 9.0932 m |
| Pennant apex horizontal distance from vertical side | 29 ft | 8.8392 m |
| Pennant perpendicular height (derived, symmetric apex) | 29 ft | 8.8392 m |
| Pennant wire perimeter (derived) | 73.6667 ft | 22.4536 m |
| Feed transformer | 16:1 impedance ratio (~800 Ω antenna to 50 Ω) | — |
| Typical termination | about 900 Ω (Flag operating range ~700–1500 Ω; Pennant principal nulls 700–1000 Ω) | — |
| Recommended minimum bottom height | about 2 m (6.6 ft); WA1ION Flag test also ran at 7 m bottom / 11.88 m top | — |

- **Feed/termination convention:** Flag is fed at the midpoint of one vertical
  side and terminated at the midpoint of the opposite vertical side; Pennant
  is fed at the midpoint of the vertical side and terminated at the apex. The
  termination is on the opposite side from the receiver feed; the null is off
  the termination end and the forward lobe is on the feedpoint side, so the
  pattern reverses by exchanging feed and termination. The feedpoint
  transformer is 16:1 (WA1ION used Mini-Circuits T16-6T-X65 or a homebrew
  equivalent). The loops are ground-independent and do not require a ground
  rod; a balanced/twinlead feed is possible but the 50 Ω coax/16:1 reference
  is the canonical preset.
- **Source:** Earl W. Cunningham, K6SE, “Flags, Pennants, and Other
  Ground-Independent Low Band Receiving Antennas,” *QST*, July 2000,
  pp. 34–37 (original article not independently accessed during preparation;
  dimensions and geometry are quoted/reproduced by WA1ION below); Mark
  Connelly, WA1ION, “Flag Antenna Construction and
  Test Results,” 18 July 2002,
  <https://qsl.net/wa1ion/flag/flag_antenna.htm>; “Pennant Antenna with Remote
  Termination Control,” 19 July 2000,
  <https://qsl.net/wa1ion/doc1/pennant.pdf>; “New Termination Control Method
  for Flag, Pennant, and similar Antennas,” 8 November 2002,
  <https://qsl.net/wa1ion/flag/tg1.pdf>. K6SE's 29 ft × 14 ft geometry is the
  canonical reference.
- **Conditions:** WA1ION's Pennant measurements were made at a West Yarmouth,
  MA site with the vertical supported from a 15 m / 50 ft pine, bottom
  insulator about 3 m and top about 7.3 m; the Flag test started with the
  bottom wire about 2 m above ground and raised it to 7 m to reduce local
  electrical noise. The K6SE/WA1ION articles report null depths and bearing
  adjustments, not absolute gain. Their measured null depths are field-test
  baselines, not exact solver regression values.

### Performance references and regression tolerances

The tolerances below are solver regression windows, not measurement
uncertainty claims. Geometry tolerances are ±5% on published loop dimensions
and wire lengths; transformer ratios and printed termination values are
exact. The K9AY reference frequencies use the K4IQJ band centres 1.825 MHz
(160 m) and 3.505 MHz (80 m); QST/PA3A/WA1ION do not all print an exact test
frequency, so exact-frequency matching is called out in each row.

| Metric / variant | Reference | Regression tolerance | Reference type / conditions |
|---|---|---|---|
| K9AY geometry and construction | Corner path 81.6228 ft (printed 85 ft), 25 ft apex, ±15 ft side offsets at 5 ft, 9:1 transformer, 390/560/470 Ω | ±5% on dimensions/wire lengths; transformer ratio exact; printed Rterm values exact | QST 1997 Figure 2/construction text; #14 wire is a recommendation, not a strict diameter |
| K9AY K4IQJ single-loop model | Forward gain −25.4 dBi, average −32.9 dBi, RDF 7.5 dB, beamwidth 167°, take-off 32°, W/C F/B 9.5 dB, down 0.8 dB at ±45° (30° elevation chart) | RDF ±1 dB; beamwidth ±10°; take-off ±10°; W/C F/B ±3 dB; absolute gains report-only with ±2 dB sanity band (C) | K4IQJ/KA4PKB Dayton 2012 slide 10; 160 m single loop; termination value and ground model are not printed on the slide, so apply the numeric targets only when the reference condition is matched, otherwise report trends |
| K9AY PA3A modeled directivity | RDF 7.5 dB at 160 m; about 7.3 dB at 80 m | RDF ±1 dB | PA3A EZNEC page/model (loop size same as popular K9AY files; termination/ground values not stated in page text) |
| K9AY W8JI comparison table | RDF 7.7 dB, 20° forward gain −26.23 dBi, average gain −33.93 dBi | RDF ±1 dB; gains report-only with ±2 dB sanity band (C) | W8JI comparison page; exact frequency/ground not stated; secondary trend cross-check only |
| K9AY W8JI/Lewallen current and cross-fire phase | Feedpoint 1.0069 A ∠ −1.27°, load 1.1526 A ∠ −41.34°; outer-point phase difference ≈22°; 180° inversion gives ≈158° cross-fire; 160 m about 1.5 ft per electrical degree, 80 m about 40° along the loop | Current magnitude ±10%; phase/phase-difference ±10° when model frequency/termination match; otherwise qualitative report-only | W8JI page current table for the K9AY_Lewallen EZNEC file; model frequency/ground/termination are not printed on the page |
| K9AY null elevation/depth | QST: null at 30–40° elevation typical (20–55° depending shape/ground); FAQ semi-delta: 35–45°; optimum null can reach 40 dB or more, and on-air 160 m F/B reached 40 dB at the right arrival angle | Elevation within ±10° of the published 35–45° semi-delta window; null depth and on-air F/B report-only (no exact dB target; verify direction and trend first) | QST 1997 and K9AY FAQ; ground/termination sensitivity is explicit; deep-null depth is not a hard solver gate |
| K9AY termination values | 390 Ω optimum 160 m, 560 Ω optimum 80 m, 470 Ω compromise; FAQ 8-step range 340–680 Ω | Values exact in sweep; trend target: optimum resistance increases from 160 m to 80 m and 470 Ω lies between; no exact F/B dB target | QST 1997 and K9AY FAQ; average ground conductivity in QST, local soil adjustment in FAQ |
| Flag geometry/feed | 29 ft × 14 ft (8.8392 × 4.2672 m), perimeter 26.2128 m, mid-side feed/termination, 16:1 transformer, typical 900 Ω, 700–1500 Ω operating range, bottom ≥2 m | ±5% on dimensions/perimeter; transformer ratio exact; 900 Ω preset exact and sweep range report-only; height is an installation condition | K6SE 2000 as reproduced by WA1ION; WA1ION Flag measurements and TG-1 notes |
| Pennant geometry/feed | Vertical 14 ft (4.2672 m), sides 29 ft 10 in (9.0932 m), apex 29 ft (8.8392 m) from vertical side, mid-side feed/apex termination, 16:1 transformer, 900 Ω preset, principal null optimum 700–1000 Ω, bottom ≥2 m | ±5% on dimensions/perimeter; transformer ratio exact; 900 Ω preset exact and 700–1000 Ω principal-null range report-only; height is an installation condition | K6SE 2000 as reproduced by WA1ION; WA1ION Pennant tests and sketch |
| Flag/Pennant modeled RDF/pattern | W8JI table: (Ewe Flag) Pennant RDF 7.39 dB, 20° forward gain −36.16 dBi, average −43.55 dBi | RDF ±2 dB; gains report-only with ±2 dB sanity band (C); forward/null directions qualitative | W8JI comparison page; exact frequency/ground not stated; secondary trend cross-check |
| Flag measured null baseline | WA1ION 4.88 × 10.36 m Flag with bottom at 7 m: design-sector average null 18.8 dB (Mini-Circuits feed) and 22.6 dB (DIY feed); some nulls >30 dB; WORC-1310 null >30 dB at 808 Ω and degrades to 25 dB at 742/847 Ω, 20 dB at 694/911 Ω, 15 dB at 568/1104 Ω, 10 dB at 305/1740 Ω | Report-only / ±3 dB sanity band if the exact geometry, feed box, 7 m height, ground and 1310 kHz signal are reproduced; never a hard gate for the canonical 29 × 14 ft preset | WA1ION Flag field tests, Billerica MA, 2002; measured AM-broadcast nulls with remote Vactrol termination |
| Pennant measured null baseline | WA1ION Pennant at bottom ~3 m/top ~7.3 m: up to 36 dB null (coax) and 39 dB (twinlead); ≥30 dB within 10° of optimum bearing for 700–1000 Ω; null slews up to ~45° off principal axis by changing termination (lower R clockwise, higher R counterclockwise) | Direction/elevation/trend verified first; report depth; no hard exact-dB gate (deep nulls are sensitive to termination/ground); ±3 dB report-only sanity if exact geometry/height/ground matched | WA1ION Pennant field tests, West Yarmouth MA, 2000; 16:1 coax feed and twinlead variant |
| K9AY/Flag/Pennant absolute gain | Published modeled values above or none | C, report-only ±2 dB sanity band; never an accuracy claim | All sources are modeled or field-null measurements; no independent absolute-gain measurement |

No A-grade absolute-gain or exact-null-depth claim is made. The strongest
reference-backed metric is the K9AY single-loop RDF/directivity comparison
(PA3A/K4IQJ/W8JI, ±1 dB when the reference condition is matched); geometry,
beamwidth, null-angle trends, termination sensitivity and Flag/Pennant
patterns are B; absolute gain, on-air/field null depths, preamplifier
performance and unmodeled hardware are C.

### Implementation note (2026-12-15)

Implemented at schema 83 with `TerminatedLoopParameters`, `TerminatedLoopVariant`
(`k9ay`, `flag`, `pennant`), and four published presets. The K9AY base node is
placed 1 ft (0.3048 m) above ground per the QST construction text ("leaving a
foot or so above ground") and a short `terminated-loop-ground` wire returns to
z=0; the modeled corner path is therefore 81.048 ft versus the ground-level
Figure 2 path of 81.6228 ft recorded above, and the apex/side-support heights
remain the published 25 ft/5 ft ground-referenced values. The 1 ft base avoids
negative-resistance failures at 1.825 MHz under the application's finite-ground
GN 0 reflection-coefficient approximation. That GN 0 model differs from the
EZNEC/QST Sommerfeld (`GN 2`) reference for this near-ground loop: the K9AY RDF
regression matches the 7.5 dB/7.3 dB windows within ±1 dB, but null elevation
and depth are report-only rather than hard gates. Flag/Pennant use canonical
mid-side feed and opposite-side/apex termination at the published 16:1 ratio
and 900 Ω preset; the forward direction is local +x (feedpoint side). The
family optimizer exposes RDF, rear null depth, and F/B objectives with the
documented 0.31 λ wire-size upper bound (the printed 85 ft wire is 0.3029 λ at
3.505 MHz). No absolute-gain or exact-null-depth claim is made.

### Estimator

- **Method:** reference-scaled from the published K9AY quasi-delta geometry
  and the K6SE/WA1ION Flag and Pennant dimensions. Scale loop coordinates and
  wire length inversely with frequency using the published anchors; keep the
  transformer ratio fixed per variant (9:1 K9AY, 16:1 Flag/Pennant) and scale
  or select termination resistance from the published per-band values where
  available (K9AY 390 Ω at 160 m, 560 Ω at 80 m, 470 Ω compromise; Flag/Pennant
  900 Ω default). Do not invent a frequency-scaled termination formula.
- **Reference anchors:** K9AY QST 160/80 m (1.8/3.5 MHz regions; K4IQJ
  reference centres 1.825/3.505 MHz); K6SE/WA1ION Flag and Pennant 14 × 29 ft
  geometry with operational ranges centered on 160/80 m and medium-wave
  reception. A 40 m scaled variant is outside the accepted reference package
  and must carry a heuristic/experimental warning until an accepted reference
  exists.
- **Confidence:** `reference_scaled` inside the accepted 160/80 m K9AY and
  Flag/Pennant anchors; `heuristic` outside with a visible warning and the
  loop-size validity warning (keep loop wire length ≤ ~0.31 λ and longest
  span ≤ ~0.11 λ at the highest frequency; do not silently emit an undersized
  loop as a validated design).
- **Tolerance declaration:** ±5% on published loop dimensions/wire lengths,
  ±1 dB on RDF inside the matched reference conditions, ±5–10° on null
  elevation/bearing; termination resistor values are exact presets (with
  published operating ranges noted), and absolute gain is not an estimator
  accuracy claim.

### Model implementation

- Store canonical geometry in metres: loop vertices/segments for the
  vertical-plane K9AY, Flag, or Pennant; variant; feed and termination
  positions; termination resistance and optional series reactance; ideal
  feed-transformer ratio; polarization/orientation azimuth; bottom height;
  wire radius/material; ground model; and whether the base is grounded.
- Draw the loop wires, feed and termination markers, and (for K9AY) a ground
  rod marker in the scene/construction geometry. K9AY is the grounded
  quasi-delta with two base terminals; Flag is the 29 × 14 ft rectangle with
  mid-side feed/termination; Pennant is the 14 ft feed side and 29 ft 10 in
  sloping sides meeting at the apex. Keep the termination end opposite the
  feed end and make the forward direction/azimuth convention explicit.
- Solver model: split or attach the source and termination at the published
  points; use the ideal transformer ratio at the feed and a series R (+
  optional X) at the termination. For K9AY, model the grounded base return
  and ground rod connection explicitly to the chosen ground; for Flag/Pennant,
  keep the balanced feedpoint/termination ground-independent (no implicit
  ground rod). Do not model relay boxes, common-mode chokes, transformer
  loss/parasitics, or physical support/mast coupling. Reference solver QA
  should use a documented finite-ground model and record its constants; use
  the QST/K4IQJ/PA3A reference conditions where stated and report trends where
  conditions are not fully specified.
- Explicit limitations: termination R/X and transformer/hardware loss;
  ground conductivity/height sensitivity for K9AY; local soil/moisture and
  installation coupling; common-mode feed-line and choke effects; wire
  insulation/construction pigtails; loop scaling validity (max ~0.3–0.31 λ
  wire length); arrays, preamplifiers and noise figure; absolute gain/pattern
  measurement; and the source conditions that are unstated (K4IQJ
  termination/ground, W8JI frequency/ground, PA3A termination/ground).

### Evidence ceiling and limitations

- **A/B for K9AY pattern/RDF/null:** A for the single-loop RDF/directivity
  comparison where the reference condition is matched (K4IQJ/PA3A/W8JI,
  ±1 dB), B for geometry, beamwidth, null elevation/termination trends and
  cross-fire phase, and B for Flag/Pennant geometry/pattern/RDF trends.
- **C for absolute gain, on-air/field null depths, preamplifier/noise
  performance, impedance/SWR, and all unmodeled hardware.** No A-grade
  absolute-gain claim and no invented measurement value.
- The PA3A model archive link was not reachable during package preparation;
  the page-level 7.5 dB (160 m) / ~7.3 dB (80 m) directivity values are
  recorded, while the backlog's PA3A reactive-termination sweep values are not
  used as solver targets until the linked EZNEC archive is accessible.

### Source list

- Gary Breed, K9AY, “The K9AY Terminated Loop—A Compact, Directional
  Receiving Antenna,” *QST*, vol. 81, no. 9, pp. 43–46, September 1997,
  mirrored at
  <https://engineeringradio.us/blog/wp-content/uploads/2011/02/k9ay_orig.pdf>.
- AY Technologies (K9AY), “How to Build the K9AY Loop Receiving Antenna,”
  <https://www.aytechnologies.com/TechData/LoopInstall.htm>; “K9AY Loop
  Frequently Asked Questions,”
  <https://www.aytechnologies.com/TechData/LoopFAQ.htm>.
- Richard C. Jaeger, K4IQJ, and Robert L. Schafer, KA4PKB, “Improving
  Performance of Arrays of K9AY Loops,” Dayton Hamvention, 18 May 2012,
  <https://sp2ddx.pl/k9ay/K4IQJ_Dayton_2012_Slides.pdf>.
- Arie Kleingeld, PA3A, “Antenna design with EZNEC,”
  <https://pa3a.nl/antenna-design-with-eznec> (accessed via the 2024 Wayback
  snapshot; linked K9AY model archive not accessible).
- Tom Rauch, W8JI, “K9AY Flag Pennant Ewe Terminated Loops,”
  <https://www.w8ji.com/k9ay_flag_pennant_ewe.htm>; “Low Noise Receiving
  Antennas and Arrays,” <https://www.w8ji.com/receiving.htm>; Roy Lewallen
  W7EL EZNEC file `k9ayloop_mod.EZ`,
  <https://www.w8ji.com/Antennas/k9ayloop_mod.EZ>.
- Mark Connelly, WA1ION, “Flag Antenna Construction and Test Results,”
  18 July 2002, <https://qsl.net/wa1ion/flag/flag_antenna.htm>; “Pennant
  Antenna with Remote Termination Control,” 19 July 2000,
  <https://qsl.net/wa1ion/doc1/pennant.pdf>; “New Termination Control Method
  for Flag, Pennant, and similar Antennas,” 8 November 2002,
  <https://qsl.net/wa1ion/flag/tg1.pdf>.
- Earl W. Cunningham, K6SE, “Flags, Pennants, and Other Ground-Independent
  Low Band Receiving Antennas,” *QST*, July 2000, pp. 34–37 (dimensions as
  quoted/reproduced by WA1ION; original QST not independently accessed).

## CW5–CW6 packages

These packages are required before their family starts. The primary references
and tolerances are already registered in the backlog; the exact geometry
tables and source URLs are added here when each family enters implementation.

| Family | Primary references already registered | Evidence ceiling |
|---|---|---|
| CW5 trapped vertical | Butternut/Hustler/Cushcraft manuals, Antentop | B/C |
| CW6 Eggbeater / Turnstile | M2 manual, Antenna Test Lab, Cebik | B/A |

Do not implement a family from these shorthand rows alone; its package must
pass the same source/conditions/tolerance check as Cobweb.
