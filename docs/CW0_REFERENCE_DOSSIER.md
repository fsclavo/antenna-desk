# CW0 reference dossier

- **Status:** active 2026-12-12 after the ADR-0068 freeze exit.
- **Scope:** the six-family post-freeze wave (CW1–CW6).
- **Rule:** one source-backed package per family before that family starts.
  Every numeric value must have a source, conditions, and a tolerance. The
  packages are regression targets, not accuracy claims.
- **Current package:** CW1 Cobweb, CW2 Quagi, the CW3 phased 2-element beam,
  and the CW4 K9AY/Flag/Pennant terminated loops are accepted and implemented
  below (CW2 implemented 2026-12-14; CW3 accepted and implemented 2026-12-15;
  CW4 accepted and implemented 2026-12-15). The CW5 trapped multiband vertical
  package is accepted below (2026-12-15). The CW6 eggbeater/turnstile package
  is prepared below (2026-12-15) pending owner acceptance before CW6 starts.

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

## CW5 — Trapped multiband vertical (generic 2–4 band; ideal traps) — accepted 2026-12-15

Implemented 2026-12-15 at schema 84 with `TrappedVerticalParameters`,
`TrappedVerticalTrap`, `TrappedVerticalRadialGroup`, generic presets
`two_band_40_20` and `four_band_40_20_15_10`, trap-aligned simulation specs,
reference-scaled/heuristic estimator, family optimizer, catalog/editor,
elevation scene/reporting, evidence/claims, and real `nec2c` QA; see
[`spikes/trapped-vertical-geometry.md`](spikes/trapped-vertical-geometry.md).

### Identity and scope

A generic vertical HF antenna with one or more parallel LC traps along a
single radiator, a radial screen, and optional top hat/loading coil. The
family covers **2–4 amateur bands**; it is deliberately not a clone of any
commercial trapped vertical and does not model a commercial base matching
network. The primary constructive anchors are two published generic designs:

- **Two-band 40/20 m trapped vertical (I3RKE/ARI Vittorio Veneto):** a
  base-fed vertical with lower 5.1 m and upper 2.0 m tuned sections, one
  10.3 µH / 12 pF parallel LC trap tuned near 14.2 MHz, and four elevated
  radials (2 x 5.1 m for 20 m and 2 x 10.4 m for 40 m). This is the primary
  two-band numeric and geometry reference.
- **Four-band 40/20/15/10 m one-trap vertical (Antentop #006 Figure 5,
  attributed to K2GU / ARRL Handbook 1970):** section A 5.1 m, section B
  3.2 m, one 5.1 µH / 25 pF trap tuned near 14.2 MHz, and four 10.5 m
  counterpoises labelled at 45 degrees to ground. It supplies the four-band
  geometry/trap anchor and the MMANA R/X tables; its 15 m and 10 m SWR is
  explicitly poor in the source and is a warning/trend reference, not a claim
  that the ideal trap model matches a commercial multiband match.

Auxiliary published references are recorded below: Antentop's WA1LNQ 10/15 m
vertical (geometry and MMANA R/X tables, but no printed L/C values), the
Antentop UL7GCC 5-band vertical (outside the 2–4 band scope), the W0XI 20/30
or 20/40 m trap vertical (exact coaxial-trap L/C and wire lengths), and the
Butternut HF6V, Hustler 6BTV, and Cushcraft R8 manuals (commercial context
only; their matching networks, traps, and exact dimensions are not cloned or
used as presets). The Cebik/W4RNL systematic trap study is context for trap-Q
loss and L/C-ratio sensitivity only.

The canonical family model is a vertical wire radiator from the base feed to
the top (optionally with a top hat and/or base loading coil), a list of ideal
parallel RLC traps at declared positions along the radiator, a radial screen
(one or more radial groups), base height, ground, wire radius/material, and a
direct 50 Ω base feed. Out of scope: commercial base matching networks
(75 Ω quarter-wave matching lines, base matching coils, Cushcraft matching
networks, etc.), trap core/dielectric loss and exact Q, relay/control boxes,
coax/mast/support coupling, arrays, commercial-brand clone presets, and any
validated absolute gain or pattern claim.

### Published geometry and data

#### I3RKE two-band 40/20 m trapped vertical (primary 2-band anchor)

Source: Leo I3RKE/AC2OG, “Antenna verticale bi-banda (20/40m) trappolata,”
ARI Vittorio Veneto, updated 25 July 2020, with drawings by IW3HNP and
IK3BNO as beta tester. The article PDF and Versione A/B drawings are linked
in the source list. The article describes a constructed and tuned sample,
not a commercial product.

| Item | Published value | Notes / conditions |
|---|---:|---|
| Lower section (below trap) | 5.1 m | After tuning in the IK3BNO sample |
| Upper section (above trap) | 2.0 m | After tuning in the IK3BNO sample |
| Trap inductor | 10.3 µH | 15 turns of 6 mm copper tube, winding 120 mm on a PVC Ø80 mm former (drawing) |
| Trap capacitor | 12 pF, 5 kV | Door-knob RF capacitor |
| Trap resonant frequency | ~14.2 MHz | Calculated L/C resonance 14.32 MHz; tuning target stated as ~14.2 MHz |
| Drawing overall height | 7425 mm | Drawing includes telescoping tubes and 400 mm trap/flange assembly; do not silently equate the drawing stack with the tuned 5.1 + 2.0 m electrical sections |
| Drawing upper / lower tube | 2078 mm / 5178 mm | Telescoping tube lengths before final tuning; aluminium Ø10/12 mm top, Ø25/30 mm lower |
| Radials | 2 x 5.1 m for 20 m; 2 x 10.4 m for 40 m | Four radials, elevated at least 2 m above ground for safety; final length adjusted during tuning |
| Feed | Direct 50 Ω coax at base | A 1:2 balun (25 Ω antenna side) is mentioned as optional; not modeled |
| Expected performance | Gain 1.31 dBi at 14.240 MHz, 0.75 dBi at 7.100 MHz; SWR ~1.3:1 at 14.240 MHz, ~1.2:1 at 7.100 MHz; impedance 30–40 Ω | The page labels these “expected” values; installation/ground/radial placement changes them. Treat gain as C/report-only and R/X as a ±10 % modeled trend only under a matched environment. |

The page notes that radial orientation relative to the vertical changes the
radiation lobe and that the radials must be elevated at least 2 m for safety;
it does not print a numerical base height beyond that safety statement, ground
constants, or a fixed feed height. The drawing shows the radial plane near the
lower end of the radiator; the tuning article’s 5.1 m + 2.0 m sections and the
drawing’s 7425 mm stack are recorded separately rather than reconciled.

#### Antentop 4B-W3DZZ four-band 40/20/15/10 m one-trap vertical

Source: Igor Grigorov, RK3ZK, “Multirange Trap Antennas: history and
fundamentals,” Antentop #006 (2004), pp. 47–61, Figure 5 and the 4B-W3DZZ
model tables on pp. 57–60. Figure 5 attributes the four-band vertical to K2GU
in *The Radio Amateur's Handbook* (ARRL, 1970), which was not independently
accessed; the Antentop reproduction is the traceable source used here.

| Item | Published value | Notes / conditions |
|---|---:|---|
| Section A (base to trap) | 5.1 m | Figure 5; tuned for minimum SWR on 20 m |
| Section B (above trap) | 3.2 m | Figure 5; tuned for minimum SWR on 40 m |
| Total radiator height | 8.3 m | Sum of A + B |
| Trap inductor | 5.1 µH | Figure 5 label |
| Trap capacitor | 25 pF (printed “25”) | Figure 5 label; treated as pF in this package |
| Trap resonant frequency | Tuned to 14.2 MHz | Printed L/C gives 14.10 MHz; a 3 pF capacitor was bridged during tuning to simulate antenna stray capacitance. Record both the printed L/C and the 14.2 MHz tuning target. |
| Trap physical construction | 10 turns of 2 mm copper wire, former Ø60 mm, 4 mm turn spacing | Antentop p. 60 |
| Counterpoises | 4 x 10.5 m | Figure 5 caption: “placed at corner of 45 degree to ground”; base height, ground constants, and conductor radii are not printed |
| Feed | 50 Ω coax with RF choke at base | Direct feed; ATU is noted as needed on 15 m/10 m in the source text |

Antentop’s MMANA (MININEC-based) results are recorded as the published model
baseline, with the source’s own caveats. The printed `Ga` column is the
program’s relative gain display (the pattern charts show `0.1(dBi) = 0dB` on
40 m, `-0.2(dBi) = 0dB` on 20 m, `0.7(dBi) = 0dB` on 15 m, and
`3.8(dBi) = 0dB` on 10 m); it is not an absolute-gain claim.

| Band | Frequency (MHz) | R (Ω) | X (Ω) | Ga (printed relative) | F/B (printed) |
|---|---:|---:|---:|---:|---:|
| 40 m | 6.950 | 27.3 | -14.0 | 0.1 | 0.0 |
| 40 m | 7.000 | 28.3 | -7.4 | 0.1 | 0.0 |
| 40 m | 7.050 | 29.3 | -0.6 | 0.0 | 0.0 |
| 40 m | 7.100 | 30.4 | 6.3 | 0.0 | 0.0 |
| 40 m | 7.150 | 31.6 | 13.5 | 0.0 | 0.0 |
| 20 m | 14.000 | 38.9 | 4.7 | -0.2 | 0.0 |
| 20 m | 14.100 | 40.9 | 10.5 | -0.2 | 0.0 |
| 20 m | 14.200 | 42.9 | 16.2 | -0.2 | 0.0 |
| 20 m | 14.300 | 45.1 | 21.9 | -0.2 | 0.0 |
| 20 m | 14.400 | 47.3 | 27.6 | -0.2 | 0.0 |
| 15 m | 21.000 | 637.9 | -156.0 | 0.6 | 0.0 |
| 15 m | 21.100 | 628.2 | -181.1 | 0.6 | 0.0 |
| 15 m | 21.200 | 616.5 | -204.8 | 0.6 | 0.0 |
| 15 m | 21.300 | 603.1 | -227.0 | 0.7 | 0.0 |
| 15 m | 21.400 | 588.2 | -247.4 | 0.7 | 0.0 |
| 10 m | 27.500 | 80.5 | -138.6 | 2.7 | 0.0 |
| 10 m | 28.000 | 79.3 | -115.1 | 2.6 | 0.0 |
| 10 m | 28.500 | 81.2 | -91.5 | 3.0 | 0.0 |
| 10 m | 29.000 | 86.5 | -68.1 | 3.4 | 0.0 |
| 10 m | 29.500 | 95.7 | -44.9 | 3.8 | 0.0 |

The source prints SWR curves on a 50 Ω reference (40 m about 1.65–2.0,
20 m about 1.3–1.75, 15 m about 13.5–13.9, and 10 m strongly above 2:1) and
states explicitly that the 15 m SWR is too high and an ATU is needed for
15/10 m. The 40 m and 20 m R/X tables are useful trend references; 15/10 m
are retained as warnings/negative checks, not as match targets. The
conditions missing from the source (base height, ground model, conductor
radii, exact radial elevation) must be documented explicitly in the solver QA
before any ±10 % R/X comparison is treated as a match.

#### Antentop WA1LNQ 10/15 m two-band vertical (auxiliary)

Antentop #006 reproduces Jay Rusgrove, WA1LNQ, “The Cheapie GP,” *QST*,
February 1976, p. 31 (original QST not independently accessed). The article
gives a two-band 10/15 m vertical made of two insulated tubes with a 10 m
trap: section A 2.407 m, section B **0.629 m in the text but 0.622 m in
Figure 2** (record the 7 mm discrepancy), insulating section 0.058 m; tube
OD 18–25 mm; MMANA model uses 24 mm for A and 18 mm for B. The trap is a
2-turn copper-tube coil (3–5 mm tube, 55 mm average diameter, 25 mm winding
step) with an adjustable 50 Ω coaxial capacitor starting at 0.80 m and
shortened during 10 m tuning. **No L/C values are printed**, so the trap
cannot be reconstructed as an exact L/C solver preset from this source.

The modeled MMANA tables are recorded as secondary 10/15 m trends:

| Band | Frequency (MHz) | R (Ω) | X (Ω) | Ga (printed relative) | F/B (printed) |
|---|---:|---:|---:|---:|---:|
| 10 m | 27.500 | 25.1 | -36.1 | -0.2 | 0.0 |
| 10 m | 28.000 | 29.9 | -19.7 | -0.2 | 0.0 |
| 10 m | 28.500 | 34.9 | -5.2 | -0.2 | 0.0 |
| 10 m | 29.000 | 39.9 | 8.3 | -0.2 | 0.0 |
| 10 m | 29.500 | 45.2 | 21.0 | -0.2 | 0.0 |
| 15 m | 20.800 | 33.0 | -0.4 | -0.2 | 0.0 |
| 15 m | 21.000 | 36.0 | 7.5 | -0.2 | 0.0 |
| 15 m | 21.200 | 37.3 | 16.1 | -0.2 | 0.0 |
| 15 m | 21.400 | 40.0 | 25.4 | -0.2 | 0.0 |
| 15 m | 21.600 | 43.1 | 35.7 | -0.2 | 0.0 |

The text says the 10 m input is close to 40 Ω and a 50 Ω feed is usable;
a bare quarter-wave counterpoise per band is recommended (not less than two
per band). The table/curves are kept as auxiliary geometry and trend
evidence; no L/C preset or pass/fail R/X target is claimed from WA1LNQ.

#### Auxiliary context: UL7GCC 5-band, W0XI 20/30/40 m, and commercial manuals

- **M. Chirkov, UL7GCC, “A Five Bands Vertical Trap Antenna,” Antentop #005
  (2004), p. 4:** a single-trap 80/40/20/15/10 m vertical. Figure 1 labels
  section A 10.16 m, section B 6.37 m, trap C 60 pF and L 8.3 µH (calculated
  resonance 7.13 MHz; trap for 40 m). The text instead says A = 10.1 m and
  A + B = 16.47 m, a 60 mm discrepancy from the figure; both are recorded.
  Sections are 40–50 mm diameter; four quarter-wave counterpoises per band;
  50 Ω coax with RF choke. The text states the trap is resonant on 40 m,
  inductive on 80 m (lengthening), and capacitive on 10/15/20 m (electrical
  lengths 1.75/1.25/0.75 λ). This is **outside the 2–4 band scope** and is
  recorded as context for single-trap multi-resonance, not as a preset.
- **Phil Anderson, W0XI, “A 20- & 30- or 20- & 39-Meter Trap Antenna”
  (4sqrp.com):** ground-mounted vertical with a 16.6 ft (5.06 m) 20 m base
  wire, a coaxial trap of 4.5 turns on a 1.92 in x 3.5 in PVC form, C =
  30.8 pF/ft coax, L = 1.457 µH and C = 88 pF (calculated resonance
  14.05 MHz), and 16.6 ft ground radials. Tuned upper wire is about 3.4 ft
  (1.04 m) for 30 m or 14 ft (4.27 m) for 40 m. This is a secondary 2-band
  geometry/trap cross-check; no gain/pattern target is taken from its EZNEC
  plots.
- **Butternut HF6V manual (BUT-HF6V-INS Rev 1a, 2016), commercial context
  only:** 26 ft (7.9 m), six bands (75/80, 40, 30, 20, 15, 10 m), 200 pF/67 pF
  capacitors with 80/40 m coils, a 30 m coil/capacitor tapping the 40 m coil,
  a 3/8 λ 20 m radiator with a 75 Ω quarter-wave matching coax (11 ft 4 in
  solid or 13 ft 6 in foam), a 15 m quarter-wave stub decoupler, and a
  3/4 λ 10 m radiator. Published VSWR at resonance ≤1.5; 2:1 bandwidth
  25–30 kHz on 75/80 m, 140–150 kHz on 40 m, and the entire band on
  30/20/15/10 m. Minimum radial guidance is 20 radials x 32 ft, with
  32 radials x 65 ft preferred. The matching line, base matching coil,
  commercial trap construction, and brand geometry are out of scope.
- **Hustler 6-BTV installation instructions (New-Tronics 6748-1), commercial
  context only:** approximately 25 ft six-band trap vertical covering
  75/80, 40, 30, 20, 15, 10 m with 72 + 20 + 20 + 24 + 36 in tube sections,
  10/15/20/30 m traps, a 40 m tube, and an RM-75S/RM-80S 75/80 m resonator
  with a tip rod. The manual prints A–E dimension settings for elevated,
  ground-with-radials, and ground-without-radials installations and radial
  lengths 8 ft 4 in (10 m), 11 ft 4 in (15 m), 16 ft 4 in (20 m), 23 ft 4 in
  (30 m), 32 ft 4 in (40 m), and 64 ft 4 in (75/80 m), with at least two
  radials per band (trap loops or a base-matching network are not modeled).
  The registered 52 Ω nominal rating is product background only; the manual
  prints no measured R/X table.
- **Cushcraft R8 manual, commercial context only:** 28.5 ft (8.7 m) maximum
  height, eight bands (6, 10, 12, 15, 17, 20, 30, 40 m), BT1 17/20 m and BT2
  30 m traps, X-hat rods, and a matching network (MN8). Manufacturer
  specifications list 3 dBi gain, 16° vertical radiation angle, 1.3:1 typical
  VSWR at resonance, and 2:1 bandwidths of 40 m 150 kHz, 30 m >50 kHz,
  20 m >350 kHz, 17 m >100 kHz, 15 m >450 kHz, 12 m >100 kHz, 10 m >1500 kHz,
  and 6 m >1500 kHz. These are manufacturer claims derived from numerical
  analysis and range data, not independent validation; the matching network,
  6/12/17 m extensions, and brand geometry are out of scope.

### Performance references and regression tolerances

| Metric / variant | Reference | Regression tolerance | Reference type / conditions |
|---|---|---|---|
| I3RKE two-band 40/20 geometry and trap | Lower 5.1 m, upper 2.0 m, L 10.3 µH, C 12 pF, trap ~14.2 MHz, 2 x 5.1 m + 2 x 10.4 m radials | ±5 % on section/radial lengths and trap resonant frequency; L/C presets kept exact; trap frequency derived from L/C within ±5 % of 14.2 MHz | Published constructed/tuned sample; radials elevated ≥2 m; base height/ground constants not printed |
| I3RKE two-band 40/20 pattern/match trend | Expected 1.31 dBi at 14.240 MHz and 0.75 dBi at 7.100 MHz; SWR ~1.3/1.2; impedance 30–40 Ω | R/X ±10 % only under the documented matched installation/ground/radial model; SWR and gain trend report-only; absolute gain C/report-only ±2 dB sanity band | `PRESTAZIONI ATTESE`/expected values, not measurements; installation, ground, and radial orientation dominate |
| 4B-W3DZZ four-band geometry and trap | A 5.1 m, B 3.2 m, L 5.1 µH, C 25 pF, tuned 14.2 MHz (printed L/C 14.10 MHz), 10 turns Ø2 mm on 60 mm former, 4 mm spacing, 4 x 10.5 m counterpoises | ±5 % on A/B/radial dimensions and trap resonant frequency; L/C presets kept exact; trap frequency derived from L/C within ±5 % of 14.1/14.2 MHz | Antentop #006 Figure 5/p. 60, attributed to K2GU/ARRL Handbook 1970; base height, ground constants, conductor radii, and exact radial elevation not printed |
| 4B-W3DZZ four-band R/X trend | MMANA table: 40 m R 27.3–31.6 Ω, X −14.0 to +13.5 Ω; 20 m R 38.9–47.3 Ω, X 4.7–27.6 Ω; 15 m R 588–638 Ω and high SWR; 10 m R 79–96 Ω, X −139 to −45 Ω and >2:1 SWR | R/X ±10 % only if the documented solver condition reproduces the source condition; otherwise record deltas and treat 40/20 m as trend, 15/10 m as poor-match warning; no gain/pattern gate | MMANA/MININEC model, conditions partly unstated; 15/10 m explicitly noted as poorly matched and ATU-needed |
| WA1LNQ two-band 10/15 geometry/R/X | A 2.407 m, B 0.629 m text / 0.622 m figure, insulator 0.058 m, MMANA tables above | ±5 % geometry; R/X ±10 % only if an equivalent trap L/C is documented; no L/C preset target because L/C is not printed | Antentop #006 Figure 2/pp. 48–49, after WA1LNQ QST Feb 1976; auxiliary trend only |
| Trap frequency/L/C behavior | Printed trap L/C values above | Derived resonance `f0 = 1/(2π√(LC))` exact within ±5 % of printed tuning target; trap position/band ordering checked | Antentop/I3RKE sources; ideal parallel LC model only |
| Absolute gain, pattern, and trap loss | No independent absolute-gain or pattern reference for a generic trapped vertical | C, report-only ±2 dB sanity band only when reproducing a stated source condition; never an accuracy claim | Commercial manual figures are manufacturer claims; Cebik trap study is dipole context, not a vertical target |

The ±10 % R/X windows are regression windows only when the installation,
ground, radial geometry, and segmentation are documented and matched; they are
not universal accuracy claims. The commercial manuals and the 5-band UL7GCC
design do not define solver pass/fail targets. No A-grade absolute-gain,
pattern, or trap-loss claim is made.

### Estimator

- **Method:** reference-scaled from the two published generic anchors. The
  **two-band 40/20 m** anchor selects the I3RKE 5.1 m / 2.0 m sections,
  10.3 µH/12 pF trap, and 2 x 5.1 m + 2 x 10.4 m elevated radials, using a
  2.0 m minimum elevated radial/base default and keeping the published
  radial lengths. The **four-band 40/20/15/10 m** anchor selects the
  Antentop/K2GU 5.1 m / 3.2 m radiator, 5.1 µH/25 pF trap, and four 10.5 m
  45° counterpoises with the source's 15/10 m poor-match warning. When the
  requested bands match an anchor's bands, keep the published geometry and
  trap values; scaling longitudinal sections, radial lengths, and trap
  frequency with `f_anchor/f_target` is reference-scaled only within the
  published band neighborhood. For any other 2–4 band combination (including
  three bands) use the nearest anchor as a documented heuristic: quarter-wave
  base section for the highest band, trap at the transition edge between the
  high and low groups, published anchor L/C ratio as the starting point, and
  radial lengths at quarter-wave per band; confidence becomes `heuristic` and
  a visible warning states that no exact reference exists for that band
  combination and that the base match/trap loss are not modeled.
- **Reference anchors:** I3RKE 20 m (14.0–14.4 MHz) and 40 m
  (7.0–7.3 MHz) measured/expected design; Antentop/K2GU 40 m
  (6.95–7.15 MHz), 20 m (14.0–14.4 MHz), 15 m (21.0–21.4 MHz), and 10 m
  (27.5–29.5 MHz) MMANA rows; WA1LNQ 10/15 m tables as auxiliary context.
- **Confidence:** `reference_scaled` for the exact published anchor band
  combinations and their documented local scaling; `heuristic` for other
  2–4 band combinations, with visible warnings for missing exact anchor,
  unmodeled base match, and (for the four-band anchor) 15/10 m mismatch.
- **Tolerance declaration:** ±5 % on published section/radial dimensions and
  trap resonant frequency; printed L/C values exact in presets; ±10 % R/X
  only under a matched documented solver condition; ±2 dB absolute gain
  report-only sanity band only when reproducing a source condition; no
  absolute-gain, pattern, or field-null accuracy claim.

### Model implementation plan

- **Parameters:** `TrappedVerticalParameters` stores 2–4 band design
  frequencies, vertical radiator height/base node height, ordered trap list
  (position along radiator, inductance, capacitance, optional resistance/ESR),
  radial groups (count, length, azimuth/angle, droop, optional band label),
  optional top hat and base loading coil fields, wire radius/material, ground,
  and direct 50 Ω base feed. Preset IDs are generic (`two_band_40_20`,
  `four_band_40_20_15_10`), not commercial brand names.
- **Geometry:** build one vertical radiator from the base node to the top,
  place each trap as an ideal `ParallelLoad` (parallel R/L/C; R defaults to
  zero/ideal unless the user supplies a finite loss) at its declared offset,
  build radial wires from the base node with the existing radial angle/droop
  semantics and tip-height validation, and add optional top-hat conductors or
  base series loading coil. Keep trap positions ordered and inside the
  radiator; split/validate geometry so the solver places trap loads at
  declared points and document segmentation convergence near trap resonance.
  The ideal parallel LC can present a very high impedance near resonance;
  solver QA must verify conditioning/segmentation and must not silently add a
  physical trap loss or claim a Q value.
- **Feed/matching:** direct 50 Ω delta-gap source at the base node; no
  commercial base matching network, 75 Ω matching coax, base matching coil,
  or balun is emitted. The existing project matching-network/feed-line stage
  remains the place for a user-supplied match.
- **Simulation:** expose per-band sweeps/band analysis for the declared 2–4
  bands so SWR, R/X, currents, and band-edge behavior can be inspected; state
  the finite-ground/perfect/free-space model used for any reference QA and
  record the ground constants. No full-stack single-deck claim is required.
- **Scene/reporting:** elevation scene with canonical radiator, radial wires,
  optional top hat, trap markers/positions, feed marker, semantic height/trap
  dimensions, and edge-on plan note; summary/construction rows include the
  trap table, radial schedule, per-band SWR, and an explicit limitation note
  for ideal traps, unmodeled base matching, and commercial-clone exclusion.
- **Estimator/UI:** trap table, radial groups, top hat/loading coil controls,
  base height/ground, material/radius, band selector; catalog "Trapped
  vertical" with New Antenna and Change Template routes; EN/ES help and
  validation including the base-match/trap-loss limitation.
- **Optimizer:** variables radiator height, trap positions and L/C (R only if
  exposed as loss), radial count/length, and optional top-hat/loading-coil
  dimensions; constraints trap ordering/positivity, per-band resonance/SWR
  targets, radial tip height, base height, and trap electrical ratings where
  the result model exposes them (otherwise report-only with a visible
  limitation, never an invented thermal rating); objectives band-center SWR
  and efficiency proxy (multi-objective combination as supported); gain,
  F/B, RDF, and pattern objectives explicitly unavailable. Include registry,
  field-coverage, bounded budget, determinism, Apply Best, and real `nec2c`
  smoke QA, or an explicit unavailable reason per ADR-0026.
- **Persistence:** next additive schema bump (84 after CW4's 83) adds
  `TrappedVerticalParametersPayload`, migration from 83->84, round-trip,
  old-project load, and regenerated example container; no change to existing
  family payloads or solver defaults.

### Evidence ceiling and limitations

- **B for geometry/trap values/band trends:** published section lengths,
  trap L/C and frequencies, radial geometry, and modeled R/X/SWR trends from
  the I3RKE two-band and Antentop/K2GU four-band references can support
  ±5 % dimension/trap-frequency and ±10 % matched-condition R/X regression
  statements. WA1LNQ and W0XI are auxiliary trend/geometry context; UL7GCC is
  outside the 2–4 band scope; commercial manuals are manufacturer context
  only and are not cloned.
- **C for gain, pattern, trap loss, and absolute measurements:** no
  independent absolute-gain, pattern, or field-measurement reference exists
  for the generic family. The commercial gain/angle/VSWR figures and the
  source “expected” gain values are report-only context, never accuracy
  claims. Trap Q/loss and L/C ratio materially affect gain, bandwidth, and
  feedpoint impedance (Cebik/W4RNL systematic trap modeling); the ideal
  parallel LC omits core/dielectric/radiation loss and does not predict a
  physical trap Q.
- **Explicit limitations:** commercial base matching networks (Butternut
  75 Ω/matching coil, Hustler traps/resonator, Cushcraft MN8) and brand
  geometry are out of scope; ground/radial layout and radial orientation
  strongly affect R/X/SWR and pattern; source conditions for the MMANA tables
  are partly unstated (ground constants, conductor radii, base height, exact
  radial elevation); 4B-W3DZZ 15/10 m is poorly matched in the source and
  requires an ATU; the I3RKE drawing stack and tuned 5.1 + 2.0 m sample are
  recorded separately; the UL7GCC and WA1LNQ text/figure discrepancies are
  retained; no commercial clone or exact-brand claim is made.

### Source list

- Leo Gardin, I3RKE/AC2OG, “Antenna verticale bi-banda (20/40m) trappolata,”
  ARI Vittorio Veneto, updated 25 July 2020,
  <https://arivv.it/verticale-20-40m.html>; full article
  <https://arivv.it/files/Antenna_verticale_bibanda_20-40m.pdf>; drawings
  <https://arivv.it/files/Verticale_20-40m_rev01-Versione-A.pdf> and
  <https://arivv.it/files/Verticale_20-40m_rev01-Versione-B.pdf>.
- Igor Grigorov, RK3ZK, “Multirange Trap Antennas: history and fundamentals,”
  *Antentop* #006 (2004), pp. 47–61,
  <http://antentop.org/006/files/w3dzz006.pdf>; reproduces Jay Rusgrove,
  WA1LNQ, “The Cheapie GP,” *QST*, February 1976, p. 31 (original QST not
  independently accessed), and the K2GU four-band vertical from *The Radio
  Amateur's Handbook* (ARRL, 1970; original not independently accessed).
- M. Chirkov, UL7GCC, “A Five Bands Vertical Trap Antenna,” *Antentop* #005
  (2004), p. 4, <http://antentop.org/005/files/dzz005.pdf>; citing *Radio*
  #12 (1991), p. 21.
- Butternut HF6V six-band vertical antenna manual, BUT-HF6V-INS Revision 1a,
  Butternut/PDS Electronics (2016),
  <https://qsl.net/on4ww/diverse/Butternut_HF6V/butternut-hf6v.pdf>.
- Hustler 6-BTV Trap Vertical installation instructions, New-Tronics Antenna
  Corp. 6748-1, <https://www.qsl.net/w8rid/Manuals/Antennas/hustler6btvinst.pdf>.
- Cushcraft R8 vertical antenna assembly and installation instructions,
  Cushcraft Corporation,
  <https://www.qsl.net/4/4x6on/RADIO%20MANUALS/ANTENNAS/CUSHCRAFT--R-8-User-manual.pdf>.
- Phil Anderson, W0XI, “A 20- & 30- or 20- & 39-Meter Trap Antenna,”
  <http://www.4sqrp.com/resource/w0xi_20_30m_Vertical/A%2020-30%20or%2020-40%20Meter%20%20Trap%20Antenna%20-%20120510.html>.
- L. B. Cebik, W4RNL, “Systematic Trap Modeling,”
  <https://www.antentop.org/w4rnl.001/trapg.html> (trap-Q and L/C-ratio
  context only; dipole models, not a vertical target).

## CW6 — Eggbeater / Turnstile (satellite/omni CP loops and crossed dipoles) — prepared 2026-12-15

### Identity and scope

Two related horizontal-wire families with a 90-degree quadrature feed:

- **Eggbeater (primary):** two full-wave wire loops in orthogonal vertical
  planes sharing a central support/feed axis, base-fed at the bottom of each
  loop, with an optional radial reflector screen at 1/8 wavelength below the
  base. The product references are the published M2 Antenna Systems
  EB-432/RK70CM (70 cm) and EB-144/RK2M (2 m) eggbeaters. The product produces
  horizontal polarization at the horizon and right-hand circular polarization
  overhead on the skyward axis; the internal commercial balun/phasing harness
  is not documented and is out of scope.
- **Turnstile (variant):** two crossed horizontal half-wave dipoles at right
  angles to each other at one center height, fed through a 90-degree phasing
  line. This is a horizontally polarized omnidirectional low-angle antenna
  over ground; its high-angle/satellite behavior is not a published
  circular-polarization accuracy reference. The exact published model anchor
  is L. B. Cebik's 50.5 MHz turnstile; the AntenneX height table gives a
  second published set of model trends.

The canonical model in this package is not a clone of any commercial product.
Out of scope: the proprietary M2 balun/phasing harness schematic, internal
phase/amplitude balance and loss, exact commercial gain claims, matching
networks and feed-line losses, the reflector hub plate/thickness detail, mast
or fiberglass support rod, mounting hardware, coaxial cable radiation, and any
satellite link or exact real-world pattern guarantee. Both variants use an
ideal 90-degree quadrature feed for pattern/gain/axial-ratio study.

### Published geometry and data

#### M2 EB-432/RK70CM 70 cm eggbeater (primary 70 cm anchor)

Source: M2 Antenna Systems, Incorporated, “Model EB-432/RK70CM Eggbeater
Satellite Antenna” assembly manual, Rev. 02, 28 May 2015. The product page and
the independent Antenna Test Lab measurement below describe the same
EB-432/RK70CM product.

| Item | Published value | Notes / conditions |
|---|---:|---|
| Loop count and orientation | 2 full-wave loops in orthogonal vertical planes around the central support axis | Manual part layout and ATL photographs show the two loops crossing at the top tip and entering the balun case at the bottom; the manual warns that the crossover must not be shorted. The exact loop-plane angular tolerance is not printed. |
| Loop element wire | 2 × #10 Copperweld, 29-1/8 in (29.125 in) wire length each | 29-1/8 in = 0.739775 m; each loop's wire midpoint is threaded through the crossed holes at the tip and the two ends enter the balun terminals. The loops are straightened to round circles. |
| Derived circular loop diameter | 9.2708 in (0.235478 m) from circumference 29-1/8 in | `D = L / π`; manual overall width is 9.5 in (0.2413 m), 0.229 in (2.4 %) wider than the circumference-derived circle. The shape is approximate: the elements are bent/straightened round loops, not precision circles. |
| Conductor size | #10 Copperweld (steel copper-clad wire) | #10 AWG nominal diameter 0.1019 in = 2.588 mm, radius 1.294 mm. Copper-clad steel composite conductivity and coating thickness are not modeled; use a uniform conductor radius. |
| Loop top / base datum | Loop top is at the crossed tip; loop ends meet the balun terminals at the base | The vertical loop diameter from the 29-1/8 in circumference is 9.271 in, consistent with the 13.5 in overall height including the balun/support case. The exact feed gap and terminal geometry are not printed. |
| Feed and phasing | 50 ohm N female connector into the balun case; internal balun/phasing cables drive the two loops in quadrature | No schematic, phase-balance, amplitude-balance, or loss data are published. The service note says the connector center and shield each reach two loop terminals with the loops disconnected and the connector is open; reconnecting the loops shorts the connector at DC. Model with an ideal 90-degree feed, not a copied harness. |
| Product frequency and VSWR | 400–470 MHz usable; VSWR <2.0:1 over 400–470 MHz, 1.5:1 at 420–450 MHz | Circularity optimized at 420–450 MHz but still effective 400–470 MHz per the manual. The manual does not print a single design frequency; 432 MHz is the package evaluation anchor (also the ATL example title). |
| Published gain and polarization | Gain, overhead 90°: 5.5 dBic typical; elevation chart annotation “Peak = 5.62 dBi Total Field”; RH circular overhead, horizontal at horizon | Manufacturer specifications/model annotations, not independent measurements. The narrative also says “will handle a Kilowatt in base station applications” while the specification table says 500 W max; retain both and do not use power handling as an accuracy target. |
| Size and weight | 13.5 in H × 9.5 in W (0.3429 × 0.2413 m); 2 lb | Size includes the balun/support body; exact loop-only height is not separately dimensioned. |
| Reflector kit RK-70CM | 8 radial rods, 1/4 in × 9 in (6.35 mm × 0.2286 m); radial plate 1/2 in × 2-1/2 in (M23AEB0010); U-bolts/cradles | 8 radials spaced around the plate at 45-degree azimuth. The manual does not print the radial azimuth relative to the two loop planes; the exact 8-sided hub geometry is not modeled as a conductor. |
| Reflector / plane spacing | 1/8 wavelength above a metal surface or RK-70CM reflector; printed “1/8 wave (3.5 in)” | 3.5 in = 0.0889 m printed; exact 1/8 wavelength at 432 MHz is 3.415 in (0.08675 m). Alternative plane: solid or mesh metal 15 in square or larger. The manual does not separately dimension the assembled loop-feed-to-radial-plane gap; use the published 1/8-wave spacing as the canonical reflector offset and record the 2.5 % rounding difference. |
| Reflector effect | Reflector reduces terrestrial horizontal performance by about 6 dB and raises the overhead lobe by about 6 dB | This is the manual's qualitative tradeoff; it is not a calculated absolute-gain tolerance. |

The M2 service note “Testing M2 Eggbeater Baluns” (17 June 2021) confirms that
the threaded loop ends terminate at four studs on the balun body and that the
assembly contains “balun or phasing cables”; it provides only DC continuity
checks, not the RF topology or phase/loss data. No harness accuracy or power
specification is claimed from that note.

#### M2 EB-144/RK2M 2 m eggbeater (2 m anchor; derived loop length)

Source: M2 Antenna Systems, Incorporated, “Model EB-144/RK2M Eggbeater
Satellite Antenna” assembly manual, Rev. 4, 6 April 2018.

| Item | Published value | Notes / conditions |
|---|---:|---|
| Loop count and orientation | 2 full-wave loops mounted through crossed holes at the tip and into the balun case, orthogonal around the central support | Same construction as EB-432; the manual warns not to short the loops at the crossover. No angular tolerance is printed. |
| Loop element wire | 2 × #10 Copperweld | The parts list does **not print** the loop wire length or circumference. |
| Overall size and loop width | 34 in H × 28 in W (0.8636 m × 0.7112 m) | 28 in is the published overall width across the orthogonal round loops; treating it as the circular loop diameter gives circumference `π × 28 in = 87.9646 in = 2.23430 m`. This derived circumference is flagged as a derivation, not a printed cut length. A frequency ratio cross-check from the 70 cm wire length gives 29.125 in × 432/145 = 86.79 in (1.4 % smaller); both values are recorded rather than reconciled. |
| Conductor size | #10 Copperweld | Same #10 AWG nominal 0.1019 in diameter (1.294 mm radius); composite conductivity not modeled. |
| Feed and phasing | 50 ohm SO-239 connector into the balun case; internal balun/phasing cables in quadrature | No schematic, loss, or phase balance is published; model ideal 90-degree feed. |
| Product frequency and VSWR | 135–150 MHz usable; VSWR <2.0:1 over 135–150 MHz, 1.2:1 at 144–148 MHz | Circularity optimized at 144–146 MHz but effective 135–150 MHz per the manual. The package evaluation anchor is 145 MHz. |
| Published gain and polarization | Gain, overhead 90°: 5.5 dBic typical; elevation chart annotation “Peak = 5.62 dBi Total Field”; RH circular overhead, horizontal at horizon | Manufacturer specifications/model annotations; no independent 2 m measurement is available in this package. The narrative “full Kilowatt in base station applications” conflicts with the 500 W max specification table; retained as a discrepancy, not a QA target. |
| Ground/plane guidance | No grounding or ground plane is required for operation; mounting 1/8 wave (~10 in) above a metal surface or the RK-2M reflector raises the overhead lobe by about 6 dB and reduces terrestrial performance by about 6 dB | The manual also suggests a 40 in × 40 in or larger mesh/solid plane alternative. |
| Reflector kit RK-2M | 8 radial rods, 1/4 in × 20 in (6.35 mm × 0.508 m); radial plate 1/2 in × 2.5 in, 8-sided aluminum (M2AEB0010); 1/2 in × 6 in standoff mast (0.1524 m) | The reflector kit is standard on the EB-144/RK2M package. Radials are spaced around the plate; radial azimuth relative to the loop planes is not printed. |
| Reflector / plane spacing | 1/8 wavelength above a metal surface or RK-2M reflector; printed “about 10 in” | 10 in = 0.254 m printed; exact 1/8 wavelength at 145 MHz is 10.175 in (0.25844 m). Use the printed 10 in anchor and record the 1.75 % rounding difference. |

#### Antenna Test Lab independent measured dataset (70 cm EB-432/RK70CM)

Source: Antenna Test Lab Company, “Example 10: Eggbeater LEO Satellite 432 MHz
(70cm)”, page dated 17 July 2018, and the linked Excel workbook
`2018-07-17-EB432-RK70CM-Eggbeater-Spherical.xlsx`. The laboratory measured the
M2 EB-432/RK70CM product (the RK-70CM radial reflector kit is visible in the
published chamber photographs) using 3D spherical vector-gain patterns at 10°
resolution from 400 to 470 MHz in 1 MHz steps. The workbook's “skyward axis”
is the antenna +Z boresight; “X/Y/-X/-Y Axis” are the four cardinal horizon
cuts. The workbook reports realized total gain, axial ratio, and horizontal/
vertical/RHCP/LHCP fields; it does **not** publish VSWR, port impedance, a
measurement uncertainty budget, or the calibration/range details.

| Metric (dataset column) | 420–450 MHz range | 400–470 MHz range | 432 MHz value |
|---|---:|---:|---:|
| Any-direction peak gain (dBi) | 3.03 to 4.51 | 3.03 to 5.04 | 3.53 |
| Skyward +Z realized gain (dBi) | 1.15 to 2.04 | 0.74 to 2.20 | 1.46 |
| Skyward +Z axial ratio (dB) | 4.20 to 6.36 | 4.20 to 10.43 | 4.31 |
| X-axis horizon gain (dBi) | −1.59 to +0.83 | −4.01 to +1.06 | −0.52 |
| Y-axis horizon gain (dBi) | 1.13 to 3.18 | 0.21 to 3.47 | +2.31 |
| −X-axis horizon gain (dBi) | −1.61 to +0.87 | −3.75 to +1.15 | −0.63 |
| −Y-axis horizon gain (dBi) | 0.78 to 3.05 | 0.01 to 3.35 | +2.06 |

Selected frequency rows (dBi except AR dB):

| Frequency (MHz) | Peak any dir. | Skyward +Z | +Z AR | X | Y | −X | −Y |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 400 | 4.04 | 1.31 | 9.58 | −3.51 | 2.01 | −3.23 | 1.87 |
| 420 | 4.51 | 1.85 | 6.36 | −1.27 | 3.18 | −1.25 | 3.05 |
| 430 | 4.03 | 1.90 | 4.52 | −0.29 | 2.82 | −0.38 | 2.61 |
| 432 | 3.53 | 1.46 | 4.31 | −0.52 | 2.31 | −0.63 | 2.06 |
| 435 | 3.36 | 1.39 | 4.20 | −0.25 | 2.14 | −0.39 | 1.82 |
| 440 | 3.40 | 1.70 | 4.28 | +0.36 | 1.95 | +0.23 | 1.60 |
| 450 | 3.29 | 1.52 | 5.57 | +0.77 | 1.13 | +0.84 | 0.78 |
| 460 | 3.45 | 1.24 | 7.60 | +0.94 | 0.55 | +1.04 | 0.38 |
| 470 | 3.35 | 0.83 | 10.43 | +0.60 | 0.21 | +0.67 | 0.01 |

The laboratory page summarizes the result as: peak gain about 3–5 dBi over
the operating range; skyward gain about 1–2 dBi with RHCP confirmed but modest
axial ratio (4–6 dB on the Z axis); horizon gain varying about −1 to +3 dBi
with the Y axis roughly 3 dB higher than X; and “it may be overly optimistic to
consider this a ‘+6 dBi gain’ omnidirectional antenna.” The 420–450 MHz
measured skyward AR is 4.2–6.36 dB and the full-band edge AR rises to 10.43 dB
at 470 MHz; the page's rounded 4–6 dB statement should be read against these
exact workbook ranges. The measured peak and skyward values are lower than the
manufacturer's 5.5 dBic overhead / 5.62 dBi total-field annotations; do not
treat the manufacturer annotations as validated by this measurement.

#### Cebik W4RNL turnstile published model (50.5 MHz exact model anchor)

Sources: L. B. Cebik, W4RNL, “Some Notes on Turnstile Antenna Properties,”
*QEX*, March 2002, pp. 35–46; and L. B. Cebik, W4RNL, “The Turnstile: An
Omni-Directional Horizontally Polarized Antenna,” *AntenneX*, January 2000
(updated 6 March 2000), which supplies the height table.

| Item | Published value | Notes / conditions |
|---|---:|---|
| Model frequency | 50.5 MHz | Exact model anchor frequency; `λ = 5.936484 m`. |
| Dipole elements | 2 crossed horizontal dipoles, each 111.6 in long (0.4775 λ = 2.83464 m) | 0.44 in (11.176 mm) diameter aluminum effective element diameter, representing 1/2 in and 3/8 in tubing sections. Each dipole is split into two arms at its center feed. |
| Crossed geometry | Dipoles at 90 degrees to each other, crossing in the center; they do not touch | The model vertically separates the elements by slightly over 1 in (0.005 λ = 1.169 in = 0.02968 m) to avoid modeled crossing-wire inaccuracies. The physical crossing/insulation spacing is not further dimensioned. |
| Main feed and phasing | 50 ohm main feed with 1:1 balun to dipole 1; 70 ohm lossless transmission line, 0.25 λ electrical (1.48412 m), from dipole 1 feed to dipole 2 feed; modeled velocity factor 1.0 | Practical 72 ohm coax (RG-11/RG-59-like 70–75 ohm) has VF about 0.66 solid or 0.78 foam; physical line length is electrical quarter-wave × VF. Cebik notes 50 ohm and 93 ohm phase lines give wrong current ratios; see Table 3 below. |
| Reference environment and height | 1 λ above “good ground” (ground constants not printed in the article); lowest lobe at 14 degrees; max gain about 4.7 dBi; azimuth peak-to-valley 1.03 dB | The QEX article says the model was made in EZNEC; exact ground constants are not stated. The AntenneX article's height table covers 0.25–1.5 λ above ground. |
| Model feedpoint and currents | Feedpoint impedance 35.07 − j0.03 Ω; dipole 1 current 0.489 at −0.07°, dipole 2 current 0.501 at −90.05°; current ratio 0.976, phase difference 89.98° | Dipole 1 is the center-fed dipole at the main feed; dipole 2 is the far end of the 0.25 λ 70 ohm phase line. The overall system feedpoint is about half an individual dipole impedance (~35–36 Ω), so direct 50 Ω SWR is about 1.3–1.4:1 before matching. |
| Frequency sensitivity | 49.5/50.5/51.5 MHz: current ratio 0.979/0.976/0.897; phase difference 102.95/89.98/78.76°; azimuth ripple 2.21/1.03/2.51 dB | Individual dipole impedance at 49.5/50.5/51.5 MHz: 68.7 − j18.0 / 71.8 + j0.0 / 75.1 + j18.4 Ω. SWR stays broad (~1.1:1 within ±2 %), but pattern omni-directionality degrades; do not use SWR alone as a pattern check. |
| Phase-line length sensitivity | 0.20/0.25/0.30 λ: phase difference 71.64/89.98/108.30°; current ratio stays 0.978 | Full table in QEX Table 2 covers 0.20–0.30 λ in 0.01 λ steps; current ratio is essentially constant while phase changes about 18.3° per 0.01 λ. |
| Phase-line impedance sensitivity | 50/70/93 Ω: current ratio 0.698/0.978/1.298; phase difference 89.98/89.98/91.09° | QEX Table 3; wrong line impedance makes the azimuth pattern oval without shifting phase much. A 5 Ω range around 70 Ω is insignificant in the article. |
| Height table (AntenneX) | 0.25 λ: 3.9 dBi, 45°; 0.50 λ: 5.2 dBi, 28°; 0.75 λ: 4.5* dBi, 18°; 1.00 λ: 4.7* dBi, 14°; 1.25 λ: 5.6* dBi, 11°; 1.50 λ: 5.2* dBi, 9° | Table columns also give flattening 0/2.5/1.5/2.0/1.5/1.5 dB and feedpoint Z 35.7/37.0/36.0/36.0/36.1/36.0 Ω. Starred gains are the lowest elevation lobe; at 0.75–0.875 λ an upper lobe can be stronger (at 0.75 λ the upper lobe is strongest and the lower lobe 1.25 dB weaker). The turnstile's free-space broadside gain is higher by well over 3 dB than edgewise; ground reflection creates the usable low-angle omni pattern. |

Cebik's QEX article also describes improved matching systems and a
quad-turnstile/stacked-array evolution. Those feed schemes, 2 m/70 cm turnstile
cut tables, and stacked arrays are not part of this package. The QEX article
does not publish a circular-polarization axial-ratio reference for the
turnstile; its reference is the horizontal omni pattern, gain, current phase,
and feedpoint impedance above.

### Performance references and regression tolerances

| Metric / variant | Reference | Regression tolerance | Reference type / conditions |
|---|---|---|---|
| EGGBEATER 70 cm geometry | M2 EB-432/RK70CM: 2 × 29-1/8 in #10 Copperweld loops, orthogonal vertical planes; RK-70CM 8 × 9 in radials, 1/8 λ spacing | Exact printed loop wire length, radial length/count, and 90-degree orientation in preset; ±2 % on derived circular loop circumference/diameter and ±5 % on spacing and overall envelope | Published product manual Rev. 02 (2015); exact loop shape/gap, radial azimuth, and hub plate not printed |
| EGGBEATER 2 m geometry | M2 EB-144/RK2M: 2 loops, 34 H × 28 W, #10 Copperweld; RK-2M 8 × 20 in radials, 1/8 λ spacing, 6 in standoff | Printed 28 in width, 34 in height, 8 × 20 in radials, and 6 in standoff exact in preset; ±2 % on derived circumference (28 in × π); record missing wire cut length as a visible assumption | Published product manual Rev. 4 (2018); loop wire length not printed; 70 cm frequency-ratio cross-check differs by 1.4 % |
| M2 published 70 cm/2 m gain, VSWR, and pattern specs | Overhead 90° 5.5 dBic typical; peak annotation 5.62 dBi total field; VSWR 1.5:1 420–450 / 1.2:1 144–148; RHCP overhead, horizontal horizon | Report-only manufacturer reference at evidence ceiling B; do not require model to hit 5.62 dBi or use manufacturer specs as independent validation | Manufacturer specifications/model annotations; no independent 2 m measurement; ATL 70 cm measurement below differs |
| EGGBEATER 70 cm measured gain/AR/horizon trend | ATL dataset 400–470 MHz, 10° spherical steps, 420–450 ranges above; 432 MHz peak 3.53, skyward 1.46, AR 4.31, X −0.52, Y +2.31, −X −0.63, −Y +2.06 dBi | ±1 dB on peak and skyward gain trends; ±2 dB on skyward AR and ±1 dB on horizon-cut trends over 420–450 MHz only when model conditions match the measured product (M2 loop/reflector geometry, ideal quadrature feed, free-space/anechoic equivalent); otherwise record condition deltas and do not call the difference an accuracy failure | Independent anechoic vector-gain measurement of M2 EB-432/RK70CM with RK-70CM reflector; includes product harness/balun/plate; dataset lacks VSWR, uncertainty, and calibration details; 10° resolution limits null detail |
| TURNSTILE 50.5 MHz geometry/model | Cebik 111.6 in dipoles, 0.44 in Al, 0.005 λ vertical offset, 70 Ω 0.25 λ phase line, 1 λ above good ground | Exact published model dimensions/phase line in anchor preset; ±5 % on feedpoint R and element length; ±0.5 dB on max gain, ±0.5 dB on azimuth ripple, ±2° on TO angle, ±0.05 on current ratio and ±5° on current phase under matched ground model | Published NEC/EZNEC model in QEX March 2002; ground constants and engine details not fully printed; not an independent measurement |
| TURNSTILE height table and phasing sensitivity | AntenneX height table 0.25–1.5 λ; QEX Tables 2–3 phase-line length/Z0 sensitivity | ±1 dB gain, ±5° TO angle, ±1 dB flattening, ±5 % feedpoint Z against height table; ±5° phase difference and ±0.05 current ratio against phase-line tables under exact model conditions | Published model trends; no independent measurements; Cebik notes SWR is not a sufficient pattern check |
| TURNSTILE 2 m/70 cm starting dimensions | No published 2 m/70 cm turnstile cut table in the package sources; frequency-scaled from Cebik's 0.4775 λ dipoles and 0.25 λ 70 Ω phase line | `heuristic` confidence with visible warning; conductor diameter and height are application choices; ±1 dB gain/±2 dB AR are not claimed for this derived case | Derived from Cebik electrical fractions; must not be presented as a published 2 m/70 cm turnstile reference |
| Absolute gain, AR, harness loss, and satellite performance | No independent exact harness or link reference | C/report-only outside matched conditions; never an accuracy claim; M2 ancestry/harness not cloned; no satellite link guarantee | Commercial harness loss/balance unpublished; turnstile reference is horizontal omni; ATL dataset includes commercial product, not bare ideal loops |

The tolerances are regression windows, not universal accuracy claims. The
EGGBEATER measured references are A-grade measurement context only when the
model conditions are matched and the product harness/plate limitations are
explicitly stated; geometry and turnstile references are B-grade published
model/manual data. The ATL bottom line (skyward 1–2 dBi, AR 4–6 dB, peak 3–5
dBi) is the measured product trend, not the manufacturer's 5.5 dBic/5.62 dBi
claim.

### Estimator

- **Method:** a variant-aware estimator. For **Eggbeater**, use the published
  M2 EB-432/RK70CM 70 cm geometry as the exact reference anchor at 432 MHz:
  loop wire length 29-1/8 in (0.739775 m) each, derived circular loop diameter
  0.235478 m, two orthogonal vertical loops, #10 Copperweld radius 1.294 mm,
  optional RK-70CM 8 × 9 in radials at 1/8 λ spacing (3.5 in printed anchor).
  Reference-scale loop length, derived diameter, reflector radial length, and
  reflector spacing by `432 MHz / target frequency` within the 420–450 MHz
  band neighborhood; keep the published 29-1/8 in exact at the 432 MHz
  anchor; confidence `reference_scaled`. For other frequencies, including the
  2 m band, use the nearest M2 published envelope as a **heuristic starting
  point** with a visible warning: at 145 MHz the M2 EB-144/RK2M manual gives
  34 H × 28 W, 8 × 20 in radials, 6 in standoff, and 1/8-wave (~10 in)
  spacing, but omits the loop wire cut length; derive the 28 in diameter to
  circumference `π × 28 = 87.9646 in (2.23430 m)` and flag it as derived, not
  a printed cut length. Outside the published M2 bands, scale the nearest
  anchor and mark `heuristic`; never claim a 2 m/70 cm gain or AR accuracy
  from the scaled geometry. Requested frequency is preserved; printed
  geometry is never rescaled at the exact 432 MHz anchor.
- **Turnstile:** use the exact Cebik 50.5 MHz model anchor when the requested
  frequency is 50.5 MHz (or within a documented 6 m neighborhood): two
  111.6 in (0.4775 λ) horizontal crossed dipoles, 0.44 in effective aluminum
  diameter, 0.005 λ vertical crossing offset, 70 Ω 0.25 λ phase line, 1 λ
  height above the documented ground, confidence `reference_scaled` at the
  exact anchor. At other frequencies, including 2 m/70 cm requests, derive
  starting lengths as `0.4775 λ`, phase-line electrical length `0.25 λ`, and
  default height `1 λ` (or the user’s height), mark confidence `heuristic`, and
  warn that no published 2 m/70 cm turnstile cut table is in the package and
  that conductor diameter, height, and ground strongly affect the pattern.
- **Reference anchors:** M2 EB-432/RK70CM 70 cm: loop wire 29-1/8 in, #10
  Copperweld, RK-70CM 8 × 9 in, 420–450 MHz VSWR region, 432 MHz ATL anchor;
  M2 EB-144/RK2M 2 m: 34 H × 28 W, #10 Copperweld, RK-2M 8 × 20 in, 6 in
  standoff, 144–148 MHz VSWR region, derived 28 in loop diameter (flagged);
  Cebik 50.5 MHz turnstile: exact model geometry/currents/feed; AntenneX
  height table 0.25–1.5 λ as model trend context.
- **Confidence:** `reference_scaled` for the exact M2 70 cm anchor and
  frequency-scaled values within its 420–450 MHz neighborhood; `heuristic` for
  the M2 2 m derived envelope and all other eggbeater frequencies (visible
  warnings for missing EB-144 cut length, ideal harness, and no gain/AR claim);
  `reference_scaled` for the exact 50.5 MHz Cebik turnstile model; `heuristic`
  for all other turnstile frequencies with visible warnings.
- **Tolerance declaration:** ±2 % on published/derived loop circumference and
  diameter, ±5 % on reflector spacing/envelope/height; exact printed M2
  dimensions and Cebik model geometry in anchor presets; ±1 dB gain and ±2 dB
  AR trend only for the matched 70 cm ATL condition; ±0.5 dB model gain/ripple
  and ±5 % feedpoint R for the matched Cebik model; no absolute gain, AR,
  harness-loss, or satellite-link accuracy claim from derived geometry.

### Model implementation plan

- **Parameters:** propose `EggbeaterParameters` (or the family name confirmed
  at acceptance) with a `variant` enum `eggbeater` / `turnstile`; design
  frequency; canonical metres; wire radius and material; height datum above
  ground; loop/dipole azimuth orientation; ground; and variant-specific
  fields:
  - Eggbeater: two-loop geometry with per-loop wire length/circumference (or
    diameter), orthogonal 90-degree loop planes around the vertical support
    axis, top/base crossover insulation, feed-gap convention at the bottom,
    optional reflector enabled, reflector radial count (default 8), radial
    length, reflector spacing below base, and reflector radial azimuth offset
    (default/assumption documented because the manual does not print it).
  - Turnstile: two identical crossed horizontal dipole lengths, 90-degree
    crossing azimuth, nominal vertical crossing separation (default Cebik
    0.005 λ for the 50.5 MHz model), phase-line impedance/velocity factor/
    electrical length or ideal source phase and amplitude ratio, and center
    height. Presets carry generic source-neutral IDs such as
    `eggbeater_70cm_m2`, `eggbeater_2m_m2`, and `turnstile_6m_cebik`; source
    names stay in descriptions/evidence, not as brand-clone geometry.
- **Geometry:** for Eggbeater, build two closed circular/polygonal loops in
  orthogonal vertical planes, each with a bottom feed gap near the base and
  top at the support-tip height; loop planes contain the vertical support
  axis. Keep the two loops electrically separate at the top crossover (do not
  share a node or short the loops); if coincident wire endpoints would merge
  in the solver, offset the crossover/feed terminals by a documented small
  gap/vertical separation and test that the modeled currents/pattern are not
  sensitive to the offset. The fiberglass support rod/mast is not a conductor
  in the canonical model. For an enabled reflector, build 8 radial wires
  (default 45-degree spacing) in a horizontal plane 1/8 λ below the base
  (using the published 3.5 in / 10 in anchor spacings or exact 1/8 λ for
  scaled designs); omit or explicitly document the 8-sided hub plate and
  radial azimuth assumption. The 15 in / 40 in square metal-plane
  alternatives are approximated by the existing ground/reflector option and
  must be labeled as an approximation, not a fabricated mesh.
  For Turnstile, build two straight crossed horizontal dipoles in the same
  horizontal plane with a small vertical separation at the crossing (Cebik
  0.005 λ in the 50.5 MHz model) to avoid an accidental short; split each
  dipole into two arms around its center feed. Do not model the phasing
  harness as a clone: expose the ideal quadrature source/phase-line fields and
  keep the proprietary harness limitation visible.
- **Feed/matching:** use an ideal 90-degree quadrature feed for both variants.
  For Eggbeater, place a primary feed at one loop bottom gap and an additional
  ideal source at the other loop bottom gap with ±90-degree phase chosen so
  the +Z skyward axis is RHCP for the canonical loop order; the exact sign
  must be verified against the ATL RHCP sense and documented in the geometry
  convention and tests. For Turnstile, use the same ideal-source pair or a
  lossless 70 Ω quarter-wave phase-line representation; expose phase-line
  impedance/VF/electrical length and the Cebik current-ratio/phase reference
  as ideal-source study defaults, not as a physical harness claim. No
  commercial balun/phasing harness, coax loss, 1:1 balun, matching section,
  or feed-line loss is emitted automatically. The project feed-chain stage
  remains the place for a user-supplied match (including the Cebik ~35 Ω
  matching options if the user adds one separately).
- **Simulation/analysis:** use the existing solver adapter and far-field
  metrics; no new solver or electromagnetic model is needed. Sweep the design
  band with enough points to sample the ATL/Cebik trends; request far-field
  cuts with the antenna +Z axis skyward. Evaluate skyward (θ = 0) realized
  total gain, RHCP/LHCP sense, axial ratio, CP gain (existing
  `circular_metrics`/far-field metrics), any-direction peak gain, and the
  four cardinal horizon cuts (θ = 90°, φ = 0/90/180/270) for X/Y/−X/−Y
  reporting. For Eggbeater QA, model the M2 loop and 8-radial reflector
  geometry in a free-space/anechoic equivalent condition first and record
  ground/reflector assumptions; for Turnstile QA, reproduce Cebik's 1 λ
  height and documented ground condition and compare height-table/phase-line
  trends. The 10° ATL resolution and product harness/plate remain explicit
  comparison limits; do not compare a 1 mm wire approximation to the measured
  product without recording the geometry approximation.
- **Scene/reporting:** elevation/plan scenes drawing two orthogonal vertical
  wire loops (Eggbeater) or two crossed horizontal dipoles (Turnstile),
  optional 8 radial reflector spokes, loop/dipole feed-gap markers, phase/
  quadrature source markers, loop-plane/azimuth guides, and semantic
  dimensions for loop circumference/diameter, dipole length, crossing
  separation, height, reflector spacing/radial length, and phase-line
  electrical length where modeled. Include edge-on/plan notes because the
  orthogonal loops project to crossing circles/ellipses. Summary and
  construction rows report variant, geometry, reflector, ideal-feed/phase
  assumption, CP sense, skyward/horizon gain and AR where computed, and
  limitation rows for proprietary harness, missing EB-144 cut length,
  derived 2 m geometry, and no satellite-link guarantee. Add EN/ES strings,
  help coverage manifest entries, validation messages, and Spanish report
  text following the existing family contracts.
- **Estimator/UI:** variant selector (Eggbeater/Turnstile), presets for M2
  70 cm, M2 2 m, and Cebik 6 m; fields for loop/dipole length or diameter,
  orientation/loop-plane azimuth, feed/phase source, reflector controls,
  height, wire radius/material, and ground; band/frequency selector and
  reference geometry loader. Warnings must explicitly state: 2 m EB-144 loop
  cut length is derived; M2 harness/phasing is ideal in the model; turnstile
  2 m/70 cm dimensions are heuristic; manufacturer gain/AR specs are not
  independently validated; use a user matching network for 50 Ω systems.
- **Optimizer:** descriptor variables: loop circumference/diameter or dipole
  length, height above ground/reflector spacing, reflector radial length,
  crossing separation (within non-short constraints), and phase/amplitude
  quadrature controls (90-degree target; phase-line Z0/VF/length if exposed);
  optional wire radius where bounded. Constraints: positive geometry,
  crossover insulation/non-intersection, reflector clearance below base,
  loop/dipole above ground or reflector, phase-line/feed consistency, and
  explicit CP/AR behavior only when finite far-field values exist; if a
  constraint cannot be evaluated it must report a visible limitation rather
  than invent a value. Objectives: use existing `MAX_CP_GAIN` and
  `MIN_AXIAL_RATIO` pattern metrics plus `MAX_GAIN`/`MIN_SWR` where
  meaningful. The package proposes skyward-axis CP gain/AR and low-angle
  horizon-gain objectives by evaluating explicit far-field pattern regions
  from the existing result; if a dedicated skyward/horizon objective is not
  implemented, it must be marked unavailable with a visible reason rather
  than silently using a whole-pattern peak as “skyward” or “horizon”. Include
  registry/field coverage, bounded budget, determinism, Apply Best, and real
  `nec2c` smoke QA (70 cm/2 m eggbeater and 50.5 MHz turnstile) or an
  explicit unavailable reason per ADR-0026.
- **Persistence:** next additive schema bump (85 after CW5's 84) adds
  `EggbeaterParametersPayload` (variant, loop/dipole geometry, orientation,
  crossing separation, phase/feed fields, reflector fields, height, radius,
  material, ground), 84->85 migration, round-trip, old-project load, and
  regenerated example container; no existing family payload or solver default
  changes.

### Evidence ceiling and limitations

- **A/B for measured CP/gain/AR trends:** the Antenna Test Lab 70 cm dataset
  is an independent anechoic vector-gain measurement of the M2
  EB-432/RK70CM with the RK-70CM reflector; its 420–450 MHz trend can
  support ±1 dB gain and ±1–2 dB AR regression statements only when the
  canonical M2 geometry, reflector screen, ideal 90° feed, and documented
  free-space/anechoic condition are matched, with the product harness/plate
  and 10° resolution limitations stated. **B** covers the published M2 product
  geometry/specifications (including the 2 m EB-144 envelope with its
  omitted loop cut length and the manufacturer-only 5.5 dBic/5.62 dBi/VSWR
  figures) and Cebik's published turnstile model/height/current data. No
  independent turnstile AR measurement exists; the turnstile is a horizontal
  omni model reference, not a CP accuracy reference.
- **C for harness, absolute claims, and unverified configurations:** the M2
  balun/phasing harness schematic, phase/amplitude balance, loss, connector/
  cable, hub plate, radial azimuth, and mounting are unpublished and not
  faithfully modeled. Manufacturer claims are not validated by the ATL
  measurement: at 432 MHz the measured peak is 3.53 dBi, skyward realized
  gain 1.46 dBi, and skyward AR 4.31 dB, whereas the manufacturer annotation
  is 5.62 dBi peak/5.5 dBic overhead. Derived 2 m/70 cm turnstile geometry,
  the derived EB-144 loop circumference, and any scaled/optimized design are
  starting points, not accuracy claims. No satellite link, full-sky
  coverage, polarization purity, or exact real-world gain is guaranteed.
- **Explicit limitations:** M2 manual loop shape is approximate round loops
  straightened from shipping bends; exact feed gap, crossover spacing,
  terminal geometry, loop-plane tolerance, and radial azimuth are unprinted;
  the EB-144 parts list omits loop wire length; the M2 500 W specification vs
  narrative kilowatt claim is retained as a discrepancy and power handling is
  not modeled; ATL dataset lacks VSWR, return loss, uncertainty, and
  calibration/range details and uses 10° spherical steps; ATL page's rounded
  “AR 4–6 dB” excludes the higher band-edge AR (10.43 dB at 470 MHz) and its
  “peak 3–5 dBi” full-band range includes points outside the 420–450 MHz
  optimized region; Cebik's ground constants and exact EZNEC setup are not
  printed, its model uses 0.44 in effective diameter and 70 Ω VF 1.0
  transmission line in a 50.5 MHz model, and its improved matching/stacked
  variants are out of scope; turnstile 2 m/70 cm presets are heuristic, not
  published cut tables; no absolute gain, AR, or harness-loss accuracy claim
  is made.

### Source list

- M2 Antenna Systems, Inc., “Model EB-432/RK70CM Eggbeater Satellite Antenna”
  assembly manual, Rev. 02, 28 May 2015,
  <https://www.m2inc.com/content/PDF%20MANUALS/EGGBEATERS/EB432RK70CMMAN02-W.pdf>;
  product page <https://www.m2inc.com/FGEB432RK70CM>.
- M2 Antenna Systems, Inc., “Model EB-144/RK2M Eggbeater Satellite Antenna”
  assembly manual, Rev. 4, 6 April 2018,
  <https://www.m2inc.com/content/PDF%20MANUALS/EGGBEATERS/EB144RK2MMAN04-W.pdf>;
  product page <https://www.m2inc.com/FGEB144RK2M>.
- M2 Antenna Systems, Inc., “Testing M2 Eggbeater Baluns,” M2 Support blog,
  17 June 2021,
  <https://www.m2inc.com/blog/testing-m2-eggbeater-baluns/> (DC continuity
  service note only; no RF harness schematic).
- Antenna Test Lab Company, “Example 10: Eggbeater LEO Satellite 432 MHz
  (70cm),” 17 July 2018,
  <https://antennatestlab.com/antenna-examples/example-10-eggbeater-leo-satellite-antenna-for-432-mhz-70cm>;
  measured spherical workbook
  <https://antennatestlab.com/wp-content/uploads/2025/02/2018-07-17-EB432-RK70CM-Eggbeater-Spherical.xlsx>.
- L. B. Cebik, W4RNL, “Some Notes on Turnstile Antenna Properties,” *QEX*,
  March 2002, pp. 35–46,
  <https://antenna2.github.io/cebik/content/qex/turns.pdf>.
- L. B. Cebik, W4RNL, “The Turnstile: An Omni-Directional Horizontally
  Polarized Antenna,” *AntenneX*, January 2000 (updated 6 March 2000),
  <https://www.antentop.org/w4rnl.001/turns.html>.
