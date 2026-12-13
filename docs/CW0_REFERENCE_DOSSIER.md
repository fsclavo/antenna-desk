# CW0 reference dossier

- **Status:** active 2026-12-12 after the ADR-0068 freeze exit.
- **Scope:** the six-family post-freeze wave (CW1–CW6).
- **Rule:** one source-backed package per family before that family starts.
  Every numeric value must have a source, conditions, and a tolerance. The
  packages are regression targets, not accuracy claims.
- **Current package:** CW1 Cobweb is complete below. CW2–CW6 packages are added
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

## CW2–CW6 packages

These packages are required before their family starts. The primary references
and tolerances are already registered in the backlog; the exact geometry
tables and source URLs are added here when each family enters implementation.

| Family | Primary references already registered | Evidence ceiling |
|---|---|---|
| CW2 Quagi | N6NB/KA2LIM measured gain, ARRL 432 MHz dimensions, Cebik 2 m EZNEC | A/B |
| CW3 ZL Special / HB9CV | Cebik, DK7ZB, Rothammels | B/C |
| CW4 K9AY / Flag / Pennant | K9AY QST 1997, W8JI, K4IQJ, PA3A | B/A |
| CW5 trapped vertical | Butternut/Hustler/Cushcraft manuals, Antentop | B/C |
| CW6 Eggbeater / Turnstile | M2 manual, Antenna Test Lab, Cebik | B/A |

Do not implement a family from these shorthand rows alone; its package must
pass the same source/conditions/tolerance check as Cobweb.
