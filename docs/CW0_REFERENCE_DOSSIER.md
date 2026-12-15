# CW0 reference dossier

- **Status:** active 2026-12-12 after the ADR-0068 freeze exit.
- **Scope:** the six-family post-freeze wave (CW1–CW6).
- **Rule:** one source-backed package per family before that family starts.
  Every numeric value must have a source, conditions, and a tolerance. The
  packages are regression targets, not accuracy claims.
- **Current package:** CW1 Cobweb and CW2 Quagi are accepted and implemented
  below (CW2 accepted and implemented 2026-12-14). CW3–CW6 packages are added
  before their family starts.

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

## CW3–CW6 packages

These packages are required before their family starts. The primary references
and tolerances are already registered in the backlog; the exact geometry
tables and source URLs are added here when each family enters implementation.

| Family | Primary references already registered | Evidence ceiling |
|---|---|---|
| CW3 ZL Special / HB9CV | Cebik, DK7ZB, Rothammels | B/C |
| CW4 K9AY / Flag / Pennant | K9AY QST 1997, W8JI, K4IQJ, PA3A | B/A |
| CW5 trapped vertical | Butternut/Hustler/Cushcraft manuals, Antentop | B/C |
| CW6 Eggbeater / Turnstile | M2 manual, Antenna Test Lab, Cebik | B/A |

Do not implement a family from these shorthand rows alone; its package must
pass the same source/conditions/tolerance check as Cobweb.
