# AntennaDesk roadmap and backlog

**Updated:** 2026-12-21
**Status:** active product roadmap after the 0.28.1 release. PF3 is closed;
the trust, station, site, solver, parallel-worker, dialog-layout, and test-strength
tracks are closed as narrowed. New-family work is paused for two release cycles
behind the selective catalog freeze while the AQ1–AQ10 architecture-quality
track lands; see [`ADR-0068`](ADR/0068-family-surface-completeness-and-catalog-freeze.md).
The bounded post-freeze six-family wave is complete: CW1–CW6 are implemented.
**Scope:** product direction, milestones, the ordered antenna expansion
backlog, and the 1.0 trust/1.1 station/1.2 site tracks. The active execution
queue is
[`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md); evidence status is in
[`EVIDENCE_AUDIT.md`](EVIDENCE_AUDIT.md).

## Product direction

AntennaDesk is a design and experimentation tool for radio amateurs, not a
catalog of reference-approved antennas. The solver must remain trustworthy, but
users must be able to create, modify, and simulate geometries that have never
been built and therefore have no external reference.

Validation therefore applies at two different levels:

1. **Solver validation:** the NEC adapter and normalization must match
   independent references. This remains strict.
2. **Template/generator validation:** a template is not blocked because no
   independent result exists. It must be labeled with its evidence level and
   must not claim more accuracy than it has.

## Evidence levels

| Level | Meaning | Required evidence |
|---|---|---|
| A. Reference-backed | Compared with an independent source | Traceable source, metric, tolerance |
| B. Published or heuristic | Based on a published design rule or starting point | Source or documented heuristic |
| C. Experimental | Arbitrary geometry or unverified generator | Structural tests and visible warning |

A 10% tolerance is acceptable for many dimension/heuristic comparisons. It is
not a universal rule for gain, nulls, or impedance; each metric keeps its own
tolerance.

## Current state

**Latest published release:** `0.28.1` (2026-12-21, schema 86) with Windows CI
UI batch hardening and the refreshed mutation survivor gate; no product
behavior, schema, container, solver, report-format, dependency, or
numerical-reference change. It follows `0.28.0` (2026-12-18, schema 86) with
the experimental Yagi gamma-match track GM1–GM6: MoMWire-only full-wave option,
bounded optimizer, canonical scene/help/feed detail/reports, evidence B/C, and
no measured gamma reference or accuracy claim. `0.28.0` follows `0.27.0`
(2026-12-17, schema 85) with the UX82 collapsible geometry panel (chevron,
restore bar, View action and `Ctrl+Shift+G`, persisted visibility and height,
hidden-state exports, and EN/ES help), on top of 0.26.0's complete CW4–CW6
post-freeze wave:
K9AY/Flag/Pennant terminated loops (schema 83), generic trapped multiband
verticals (schema 84), and eggbeater/turnstile antennas (schema 85).
0.25.0's CW3 phased two-element beam (schema 82), 0.24.0's CW2 Quagi
(schema 81), and 0.23.0's QG1–QG3, UX83, PF5, and EV1 (schema 80; CW1 Cobweb
shipped in 0.22.0). The development tree is at schema 86 with the GM2 Yagi
gamma-match canonical geometry and additive fields, the GM4 solver policy
(explicit MoMWire-only gamma gate, fixed segmentation contract, and result
identity), the GM3 gamma UI, geometry scene, help, feed-connection detail, and
reporting surfaces, and the GM5 bounded gamma optimizer descriptor and QA
(GM1 decision A: MoMWire-only experimental full-wave option). GM6 closed the
gamma-match track on 2026-12-18 with evidence B for the Cebik published
comparator and C for the product geometry/optimizer, no measured gamma
reference or accuracy claim, and the equivalent L/Pi/T network as the product
path. See
[`archive/releases/RELEASE_QA_0.28.1.md`](archive/releases/RELEASE_QA_0.28.1.md)
and
[`archive/releases/RELEASE_QA_0.28.0.md`](archive/releases/RELEASE_QA_0.28.0.md).
The
1.0 Confidence and
1.1 Station waves are complete as narrowed (DL1/DL2 done, DL5 narrowed); 1.2
Site is complete except the blocked measured broadband splitter and the
post-1.2 full terrain model. The 2026-12-08/10 work added the optional
experimental MoMWire solver, parallel solver workers, screen-fit tool dialogs,
the QA1–QA3 test-strength baseline, PF3 lazy pattern loading, the UX73
desktop identity fix, and the UX69–UX72 Smith-chart zoom/navigation. See
[`STATUS.md`](STATUS.md),
[`CHANGELOG.md`](../CHANGELOG.md), and the
[`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md).

Completed:

- Solver adapter, normalized results, persistence, imports, and reports.
- Guided dipole, folded dipole, trap dipole, T2FD, loop (generic, delta, quad,
  horizontal/sky, and magnetic), vertical (1/4λ, 1/2λ, and 5/8λ with radials,
  plus a loading-coil option, radial-system presets, and a mobile-whip preset),
  inverted-V, inverted-L, fan
  dipole, end-fed, sloper, random wire, doublet, OCFD, J Pole, Slim Jim, Ringo,
  Yagi, Moxon, and custom-wire designs.
- Series/parallel RLC loads and traps; L/Pi/T matching networks with component
  Q/loss; uniform feed-line post-processing.
- Frequency-first dimension estimation for the families with a documented
  estimator, with source identifiers, confidence, assumptions, warnings, and a
  loop polygon correction calibrated with NEC-2. The trap dipole and T2FD use
  starting-dimension helpers in their editors instead.
- Family-specific optimization descriptors with a joint deterministic hybrid
  engine, target impedance, gain, front-to-back, receiving directivity (RDF),
  rear null depth, efficiency, bandwidth, and weighted multi-objective scores,
  all typed geometry/feed/load variables,
  explicit unavailable reasons, and no generic fallback.
- Yagi element optimization: every element length, every inter-element gap,
  height, folded spacing when enabled, and beta/hairpin dimensions when
  selected are searched together; the element count and polarization stay
  fixed.
- End-fed counterpoise geometry and an ideal feed transformer ratio, with
  estimator starting values.
- VNA CSV and one-port Touchstone import, simulated Touchstone export,
  measurement conditions/reference plane, measured/simulated comparison,
  resonance differences, and project measurement records.
- Construction sheets, CSV/HTML/PDF reports, PNG/SVG/DXF exports, and
  project-level Undo/Redo with chart cursors.
- Construction view and wire schedule: family-aware front/top/auxiliary views,
  dimension-anchor checks, an embedded multi-view sheet with a dimensioned
  construction view, a complementary orthographic view, and an isometric view;
  title block and BOM, wire and BOM CSV exports, evidence/limitation rows, and
  localized HTML/PDF reports with vector construction figures and report charts,
  plus localized diagnostic messages and evidence text.
- Basic dipole, folded dipole, and loop templates open their full variable
  editor directly; the old multi-page wizard is gone.
- Wheel/sdist packaging, packaging CI, application icon, and Linux desktop
  entry.
- Native Linux AppImage, Debian package, and Windows bundle recipes with
  bundled `nec2c`, checksums, and a tag-triggered release workflow.
- Reference anchors for NEC examples, selected ARRL dipole/folded/loop
  properties, the published Cebik 20 m wire Moxon, and the NBS Yagi preset.
- Directivity and realized gain separated from NEC power gain, with a two-port
  feed-line/matching-network cascade and reported mismatch, line, and network
  losses.
- Transmission lines as geometry: NEC `TL` two-ports between wire points,
  persisted in the model, drawn as dashed construction lines, and editable from
  the design panel.
- G5RV catalog preset with the published 102 ft dipole and a 300 Ω / 450 Ω
  geometry matching line.
- ZS6BKW catalog preset with the Cebik/W4RNL reference dimensions and the
  common 450 Ω commercial variant, using a lossless geometry matching line.
- Zepp catalog preset with a real two-wire quarter-wave matching stub, an
  explicit 1:1 choke requirement, and an odd-harmonic analysis plan; labeled
  with published starting dimensions.
- Per-band multiband analysis for G5RV, OCFD, end-fed presets, fan dipole, trap
  dipole, T2FD, and doublet, with a Bands results tab and band-aware reports.
  The Pattern frequency selector lists all analyzed bands, and each band uses
  the global pattern-frequency policy.
- Global **Simulation sweep** in the Simulation tab: Auto (template) or a
  custom Start/Stop/Points override for every antenna family.
- Optional ideal OCFD feed transformer (4:1 default for new designs), preserved
  through custom-wire conversion and usable by the synthesis dialog.
- Fan dipole Simulate now covers every distinct element band automatically and
  surfaces the V-angle/coupling tuning warning. Its element optimizer has a
  synchronized band selector, per-element band labels, mismatch warning,
  lowest-element-band default, and target-frequency segmentation.
- T2FD catalog preset with a broadband series termination, an ideal feed
  transformer, and Cebik wide-long starting dimensions.
- `v0.1.0` published with wheel/sdist, AppImage, Debian package, Windows zip,
  and SHA-256 checksums. Signing is optional and deferred.
- `v0.2.0` adds inverted-L and horizontal/sky-loop generators, schema 10,
  the soil presets, asynchronous project saves, and the band-analysis UI.
- `v0.3.0` adds the construction-view and reporting overhaul, localized
  sheets/reports with vector PDF figures and multi-view grids, direct basic
  antenna editors, the expanded family catalog through schema 31, and shortened
  loaded EFHW presets.
- `v0.3.1` fixes cross-platform construction-label overlap and large-font form
  widths on Windows.
- `v0.4.0` adds the matching-network precedence/design target, Feed & matching
  visibility, impedance-point network creation, and the optional shortened-EFHW
  inverted-L bend (schema 34–35). It is published with unsigned,
  checksum-verified artifacts; the Windows bundle was built and smoke-tested in
  CI.
- `v0.4.1` adds the Windows NSIS installer and updates the author credit. It is
  published with unsigned, checksum-verified artifacts and keeps the portable
  Windows zip and all previous Linux and Python artifacts.
- `v0.4.2` hides `nec2c` console windows during Windows simulations and
  optimizations, and generates wheel/sdist checksums automatically in the
  release workflow. It is published with unsigned, checksum-verified artifacts.
- `v0.5.0` adds folded-dipole, full-wave loop, and Yagi folded-driven feed
  transformer defaults; the project current-balun record; side-by-side
  azimuth/elevation pattern cuts; metric-aware pattern views; and the
  accumulated project, measurement, construction, and workflow work through
  schema 44. It is published with unsigned, checksum-verified artifacts.
- `v0.6.0` adds the source-backed materials reference, the 16-cable coax catalog
  with feed-line presets, portable project bundles, editable BOM costs (schema
  45), and the Moxon/Yagi catalog starting frequencies. It is published with
  unsigned, checksum-verified artifacts.
- Releases `v0.7.0` through `v0.23.0` added the remaining catalog families and
  typed presets, family optimizers, measurement and matching workflows,
  multiband analysis, construction/reporting surfaces, the optional
  experimental MoMWire solver and parallel workers, the screen-fit tool-dialog
  work, the QA1–QA3 test-strength baseline, PF3 lazy pattern loading, and the
  UX73 desktop identity fix, and the QG1–QG3/UX83/PF5/EV1 quality and
  robustness work. The per-release detail lives in
  [`CHANGELOG.md`](../CHANGELOG.md); the current development schema is 86.

Deferred:

- Live VNA/hardware control.
- Additional full-wave engines. The owner approved a gated **MoMWire**
  evaluation on 2026-12-01. MW1–MW8, B1, and PW1–PW5 are implemented; MoMWire
  remains optional and experimental and `nec2c` remains the default. No
  production "high accuracy" claim is made because MW3 is waived. Other engines
  remain deferred.
- Physical antenna validation until measurements are available.

### Post-1.2 optional high-fidelity solver (MW1 accepted, gated)

Policy: [`ADR-0063`](ADR/0063-solver-strategy-and-evidence.md).

The 2026-12-01 evaluation found MoMWire technically viable as an optional
experimental solver: the Galerkin bases are consistent with the published
corrected-MININEC gamma comparator, free-space and finite-ground results agree
with `nec2c` within about 0.1 dB, the project's NEC decks parse, and the
existing parser/normalizer accept the output. Evidence is B; no measured
reference is available and MW3 is waived (2026-12-07).

The implemented track is MW1–MW8 in
[`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md):

1. **MW1** strategy ADR and evidence contract (done 2026-12-07);
2. **MW2** cross-engine regression benchmark (done 2026-12-07);
3. **MW3** measured validation gate (waived 2026-12-07; reopen if a
   measurement appears);
4. **MW4** process lifecycle, cancellation, and concurrency spike (done
   2026-12-07; Windows verified 2026-12-08);
5. **MW5** packaging, licensing, and CI spike (done 2026-12-07);
6. **MW6** optional experimental solver MVP, application-level preference,
   fixed `bs2`, capability gating (done 2026-12-07; Windows verified
   2026-12-08);
7. **MW7** experimental release/evidence decision (done 2026-12-07: keep
   experimental; promotion only with MW3);
8. **MW8** dependency maintenance and update automation (done 2026-12-07:
   range, Python 3.12+ gate, Dependabot group, CI, 0.102.0 update).

The follow-up packaging slice **B1** bundles the worker in the desktop onedir;
Linux and Windows are verified. The parallel-worker follow-up **PW1–PW5** is
implemented and published in 0.17.0. See
[`MOMWIRE_BUNDLE.md`](MOMWIRE_BUNDLE.md) and
[`ADR-0064`](ADR/0064-parallel-solver-runs.md).

The preference is application-level, not per antenna. Capability gating is per
model/spec; unsupported designs do not silently fall back. The existing gamma
equivalent-network path is independent and is not blocked by this track. GM1
is done 2026-12-17 with decision A: a conditional, experimental MoMWire-only
full-wave gamma option may be implemented in GM2–GM6 after owner approval and
the ADR-0068 freeze exception, while the equivalent network remains the product
path. GM2 is done 2026-12-18 at schema 86: the canonical gamma geometry,
feed/capacitor load, validation, additive schema fields, and schema 86
round-trip/example container are implemented. GM4 is done 2026-12-18: the
model-level MoMWire-only gamma gate, explicit `nec2c` rejection, fixed
junction-aligned segmentation contract, solver-switch result invalidation, and
solver/basis/experimental result/report identity are implemented with no
default-solver change. GM3 is done 2026-12-18: the Yagi match selector and
conditional gamma fields, EN/ES help and manifest, canonical gamma scene wires
with default view/summary, `FeedTopology.GAMMA` constructive detail/schematic,
and design-summary/construction-sheet/PDF/ZIP/CSV gamma rows are implemented
while gamma remains experimental with no measured reference. GM5 is done
2026-12-18: the bounded gamma optimizer descriptor (rod length, spacing, rod
diameter, and series capacitance with length, spacing, positivity, and mast/guy
collision constraints), fixed gamma segmentation, UI solver-policy gate, and
deterministic convergence/sensitivity plus real `nec2c`/optional MoMWire QA are
implemented. GM6 is done 2026-12-18: evidence is recorded as B for the Cebik
published comparator and C for the product geometry/optimizer, with no measured
gamma reference or accuracy claim; validation/evidence/user-guide/domain/ADR
cross-links, the offscreen EN/ES × light/dark × 125%/150% QA matrix, and the
full gate are complete. The gamma-match track is closed. See
[`spikes/gamma-match-evaluation.md`](spikes/gamma-match-evaluation.md) and
[`ADR-0069`](ADR/0069-yagi-gamma-match-evaluation.md).

## Milestones

### M1 — Parametric Yagi generator (completed)

- Element table: position along boom, total length, radius.
- Add/remove elements and arbitrary driven-element index.
- NBS 0.8λ five-element starting preset.
- Generate a first-class editable Yagi design.
- Structural tests plus a reference-backed NEC check for the NBS preset.
- UI: Yagi entry in the **New Antenna** catalog with an inline element editor.

### M2 — Inverted-V generator (completed)

- Apex height, included angle, leg length, azimuth, wire radius, ground.
- Free-space and ground simulations.
- Structural and scaling tests; reference only when a primary numeric source is
  available.

### M3 — Catalog expansion (completed)

- Delta loop and quad presets.
- Moxon rectangle.
- Off-center-fed dipole and fan dipole.
- Vertical with radial ground-screen options.
- End-fed wire, J Pole, Slim Jim, and Ringo.
- Each entry records its evidence level and limitations.

### M4 — Advanced design and measurement (completed)

- Family optimizer redesign completed 2026-11-07 (see ADR-0026): explicit
  descriptor per typed family, joint differential-evolution plus local search,
  all geometry/feed/family-load variables, Fast/Balanced/Thorough budgets with
  automatic extension, deterministic seeds, hard/soft constraints, sensitivity,
  and an exhaustive Apply Best adapter. Phase C adds band-aware and robust
  modes, a descriptive Pareto front, deterministic recommendations, and
  schema-18 persisted run summaries.
- Supported typed families: dipoles, loop, vertical/inverted-V/inverted-L,
  J Pole/Slim Jim, Ringo, SCV, biquad, Beverage, loaded/linked dipole,
  phased vertical array, quad beam, discone, trapped Yagi, hexbeam, OCFD,
  EndFed, typed G5RV/ZS6BKW/Zepp,
  fan/trap/T2FD, Yagi, and Moxon. The doublet radiator uses the dipole
  descriptor and its feed line remains in the matching stage.
- Explicitly unavailable optimizers: magnetic loop, random wire, and arbitrary
  custom/imported geometry.
- Yagi element lengths and boom gaps are bounded variables; the element count,
  polarization, folded/match topology, and driven index remain user choices.
- VNA CSV and one-port Touchstone import, simulated Touchstone export, and
  measured/simulated SWR, R, X, and |Z| comparison.
- Measurement conditions and reference-plane metadata.
- Bounded impedance synthesis for OCFD, J Pole, and Slim Jim.

### M5 — Release hardening (completed)

- Linux AppImage, Debian `.deb`, and Windows onedir bundle recipes (completed).
- Bundle `nec2c` next to the frozen executable (completed).
- Install the icon and desktop entry in the AppImage; embed the Windows icon
  (completed).
- Tag-triggered release workflow with wheel/sdist, AppImage, Debian package,
  Windows zip, and checksums (completed).
- Optional GPG detached signatures and Windows Authenticode signing hooks
  (completed, deferred for the initial release).
- Published `v0.1.0` through `v0.22.0` with unsigned, SHA-256-verified
  artifacts (completed).
- Keep the wheel/sdist smoke test as the fallback distribution path
  (completed).

### M6 — Multiband analysis (implemented)

Goal: let naturally multiband antennas be analyzed over a user-selected band
set without pretending that every family is broadband. The detailed plan is in
[`docs/archive/plans/MULTIBAND_ANALYSIS_PLAN.md`](archive/plans/MULTIBAND_ANALYSIS_PLAN.md).

Scope:

- Band catalog and validated band selections, reusing
  `domain/simulation/bands.py`.
- Per-family defaults for G5RV, OCFD, end-fed/random wire/sloper, fan dipole,
  trap dipole, T2FD, and doublet, with evidence and limitation notes. The
  doublet default is inferred from a high-impedance/open-wire project feed line.
- A batch analysis service that runs the existing single-band solver once per
  selected band, with progress, cancellation, partial results, and the global
  pattern-frequency policy applied inside each band.
- **Analyze Bands...** UI integrated with the central **Band analysis** group
  and global **Simulation pattern** settings, plus a band selection dialog and
  a **Bands** results tab showing best SWR, gain, takeoff angle, efficiency,
  and status. The top action bar stays Apply/Estimate/Optimize.
- Band/batch metadata on simulation runs, schema version 4 migration (extended
  by version 5 with OCFD/custom transformer fields, version 6 with persisted
  analysis band plans, version 7 with Yagi/Moxon polarization, version 8 with
  vertical top-hat fields, version 9 with the inverted-L design type, and
  version 10 with loop orientation, version 11 with the magnetic-loop design
  type, version 12 with the folded Yagi driven element, version 13 with the
  beta/hairpin Yagi match, version 14 with the balun/unun loss model, and
  version 15 with the Yagi matching-hardware repair), and band-aware CSV, HTML,
  PDF, and comparison summaries.
- Deferred: a segmented frequency plan in one NEC deck, only if measurements
  show that per-band runs are too slow or too large.

Acceptance criteria:

- Selecting 40/20/10 m for an OCFD runs three band analyses and presents three
  inspectable results.
- G5RV keeps its continuous "All HF" option and also supports a band list.
- The centralized action bar and global **Simulation pattern** group remain
  intact; band selection does not add per-form controls.
- Single-band Simulate remains unchanged.
- Save/open, reports, and undo/redo preserve the band analysis.
- No default claims resonance without documented evidence.

## Product backlog

This table keeps product priority and evidence. Execution status, blockers, and
acceptance criteria live in
[`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md). The 2026-11-11
product-experience review shifts the emphasis from catalog breadth to the
decide-build-measure workflow; the new track is below.

| Priority | Item | Evidence | Status |
|---|---|---|---|
| P0 | 1.0 trust, 1.1 station, and 1.2 site track (TS1–TS7, DL1–DL9; DL8 post-1.2) | B/C | 1.0 and 1.1 done as narrowed; 1.2 done except the blocked measured broadband splitter; DL8 remains post-1.2; see [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md#product-trust-and-station-wave) |
| P2 | Dual-polarization Yagi track (DP1–DP5) | C | DP1–DP4 done (schema 75–76, CP optimizer, axial-ratio view); DP5 conductive boom remains blocked on DL5 and a traceable reference; see [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md#dual-polarization-yagi-family-implemented-dp1dp2-2026-12-01) |
| P1 | **PF3 pattern-level lazy loading** | n/a | **Implemented and closed 2026-12-09.** Container v2 per-run pattern entries, pattern-free summaries, worker-backed Pattern/3D loading, export hydration, v1 compatibility, and the memory benchmark. See [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md#pf3--pattern-level-lazy-loading) |
| P1 | Parallel solver workers (PW1–PW5) | B | done 2026-12-08; published in 0.17.0 |
| P1 | Optimizer and tool-dialog layout (UX63–UX68) | n/a | done and QA-closed 2026-12-08; published in 0.18.0 |
| P2 | Test-strength track (QA1–QA3) | n/a | QA1–QA2 done; QA3 closed 2026-12-14 after three green repaired CI mutation runs and the enforced 100% behavioral threshold |
| P1 | Independent references for remaining experimental templates | A/B | partial: `delta_loop`, `vertical`, `loaded_vertical` (published preset), `inverted_v`, `j_pole`, `slim_jim`, `endfed`, `trap_dipole`, `sloper`, `doublet`, `zepp`, `biquad`, and `beverage` promoted to B for starting dimensions. Inverted L, Ringo, double biquad, and loaded dipole remain C; see [`EVIDENCE_AUDIT.md`](EVIDENCE_AUDIT.md) |
| P1 | Fan dipole V-angle calibration and angle optimization | B | investigated; lengths and angles are now searched jointly by the family optimizer, but the calibration warning remains |
| P1 | Optional ideal transformer/4:1 balun for OCFD | B | done |
| P1 | Multiband batch engine and per-family band defaults (M6) | B | done |
| P1 | Band selection UI and band summary results (M6) | B | done |
| P2 | Persist band-analysis batches and band-aware reports (M6) | B | done |
| P2 | Cross-band comparison table | B | done |
| P2 | GPG/Authenticode code signing for release artifacts | n/a | deferred |
| P2 | Evaluate PySide6 6.11.3 against the deliberate pin | n/a | done 2026-11-05: 6.11.3 evaluated with shutdown stress (ADR-0025); 6.12 remains excluded |
| P2 | Relative permeability export to NEC | B | not supported by NEC-2; warning implemented |
| P2 | Pattern metric selector for power/directivity/realized gain | B | done |
| P2 | ZS6BKW and Zepp multiband presets | B | done |
| P2 | Convert G5RV, ZS6BKW, Zepp, and doublet to typed families and add optimizers | B | done 2026-11-07: G5RV/ZS6BKW/Zepp typed with schema 17; doublet was already a typed dipole plus feed line |
| P2 | Band-aware, robust, Pareto, persisted summaries, and recommendations | B | done 2026-11-07 (Phase C, schema 18) |
| P2 | Custom/imported geometry optimization and space constraints | n/a | space constraints done 2026-11-07 (turning radius for all families, boom length for Yagi/Moxon); custom/imported geometry optimization remains deliberately unavailable |
| P2 | Live VNA/hardware control | n/a | deferred |
| P2 | Additional full-wave engines | n/a | deferred |
| P2 | Physical antenna validation | A | blocked: no measurements |
| P3 | Segmented frequency plan in one NEC deck | B | deferred; benchmark keeps per-band |
| P3 | Full terrain model (DL8) | B/C | blocked on DL7 and a validated terrain ADR |

### Antenna backlog

Ordered expansion backlog proposed on 2026-11-06. Effort assumes one
experienced developer; validation is the realistic ceiling for the current
canonical wire model, not a promise. `A` requires an exact published geometry
with an independent numeric metric; `B` requires a published rule or starting
point; `C` is structural/experimental only.

| Order | Candidate | Type | Effort | Value | Validation | Notes |
|---:|---|---|---|---|---|---|
| 1 | Inverted L | New family | M | High | C (B/A possible) | **Implemented on 2026-11-06:** first-class family with an editor, catalog route, persistence, geometry, reports, and tests. It remains experimental and has no estimator until a published reference is added. |
| 2 | Horizontal loop / sky loop | Modification of `loop` | S–M | High | B/A | **Implemented on 2026-11-06:** the loop editor now selects vertical or horizontal orientation, with schema 10 persistence, plan/elevation scene handling, and dimension/report tests. |
| 3 | Elevated radials / ground screen | Modification of `vertical` | S–M | High | B/A | **Implemented on 2026-11-06; uniform droop added 2026-11-24:** the vertical editor has no-radial, ground-radial, elevated-radial, and dense ground-screen starting presets over the existing radial fields, plus one uniform downward droop with physical radial length. The screen remains a dense radial approximation, not a bonded mesh; no performance claim. See ADR-0052. |
| 4 | Magnetic loop | New family | L | High | B/C; A only with an exact published design | **Implemented on 2026-11-07:** first-class tuned small loop with a top gap, ideal series capacitor and ESR, conductor-loss simulation, efficiency reporting, SWR-bandwidth reporting, and a dedicated editor. A coupling loop and detailed capacitor loss model remain limitations. |
| 5 | Yagi folded driven element | Modification of `yagi` | M | Medium | B/A | **Implemented on 2026-11-07:** optional two-conductor folded driven element with end connectors and adjustable spacing. The published NBS preset can be loaded with the folded element; feed impedance remains a tuning result, not a reference value. |
| 6 | Gamma / beta / hairpin match | Modification of `yagi` | M | Medium | B/A (beta); B/C (gamma) | **Partially implemented on 2026-11-07:** beta/hairpin geometry with a split driven element, shorted stub, and adjustable length/spacing. Gamma is deliberately deferred because NEC-2 close-spaced gamma assemblies are unreliable; use the matching-network dialog for an equivalent. **2026-12-11:** a conditional full-wave gamma evaluation (GM1–GM6) was registered. **2026-12-17:** GM1 is done with decision A — an experimental MoMWire-only full-wave option may be implemented in GM2–GM6 after owner approval and the ADR-0068 freeze exception; the equivalent network remains the product path. **2026-12-18:** GM2 is done at schema 86 (canonical gamma geometry/feed/load and additive fields); GM4 is done with the model-level MoMWire-only solver gate, explicit `nec2c` error, fixed segmentation contract, solver-switch invalidation, and result/report identity; GM3 is done with the experimental gamma selector/fields, EN/ES help, canonical scene/default view/summary, `FeedTopology.GAMMA` feed detail/schematic, and summary/construction/PDF/ZIP/CSV rows; GM5 is done with the bounded gamma optimizer descriptor, constraints/collision checks, fixed segmentation, and deterministic/solver QA; GM6 is done 2026-12-18 and closed the track with gamma evidence B (Cebik published comparator) / C (product geometry/optimizer), no measured gamma reference or accuracy claim, and the equivalent network as product path. See [`spikes/gamma-match-evaluation.md`](spikes/gamma-match-evaluation.md) and [`ADR-0069`](ADR/0069-yagi-gamma-match-evaluation.md). |
| 7 | Balun/unun with losses | Cross-cutting model | M | High | B/C | **Implemented on 2026-11-07:** project-level matched insertion loss with a power-law frequency fit. It reduces realized gain and is reported per frequency; it does not alter geometry, impedance, or SWR. Apply it to EFHW, OCFD, G5RV, T2FD, or any other design. |
| 8 | Capacity hat / top-loaded vertical | Modification of `vertical` | M | High | B/A | **Implemented:** the vertical template already has a capacitive top hat and loading coil. Reports, construction sheet, and scene summary now expose the hat geometry, with a dedicated scene contract case. The hat remains an application starting point, not an independently validated loading design. |
| 9 | Explicit EFHW presets for the existing EndFed + OCFD/G5RV variants | Presets/UX, not a new family | S | Medium–high | A/B | **Implemented on 2026-11-07:** the EndFed editor is labeled EFHW, exposes 40/20/10 m preset buttons using the published 66/33/16 ft lengths and 49:1 transformer, and keeps the existing harmonic band plan. OCFD/G5RV variants remain presets. |
| 10 | Half-square / bobtail curtain | New family | M | Medium | B/A | **Implemented on 2026-11-07:** one self-contained vertical-array family with half-square and bobtail-curtain variants, top-junction feed with adjustable offset, schema-16 persistence, catalog routes, editor, geometry dimensions, reports, and construction sheet. The Cebik 7.15 MHz dimensions are the published starting point; pattern, ground, and matching remain unvalidated and there is no frequency-first estimator. |
| 11 | Biquad / double biquad | New family | M | Medium | B/C | **Implemented on 2026-11-07:** two- or four-loop stack with shared rails, optional wire reflector, quarter-wave starting dimensions, inline editor, schema 19, scene contract, reports, and family optimizer. The biquad starting dimensions are published (B); the double biquad remains C because the published side-by-side topology differs from the vertical stack. |
| 12 | Beverage | New family | M | Medium | B/C | **Implemented on 2026-11-07:** long receiving wire with optional resistive termination, one-wavelength starting length, inline editor, schema 20, scene contract, reports, construction notes, and family optimizer. **Updated 2026-11-19:** ground-referenced feed/termination stubs, ideal feed transformer (default 9:1), optimizer ratio variable, and schema 56. The one-wavelength length and 500 Ω termination are published (B); the 9:1 ratio is a practical matching assumption; gain, pattern, and termination efficiency remain unvalidated. |
| 13 | Loaded / linked dipole | New family or `dipole` variant | M | Medium | B/C | **Implemented on 2026-11-07:** center-fed loaded dipole with symmetric series R-L coils or open links, schema 21, inline editor, scene contract, reports, construction notes, and family optimizer. B3 reviewed the published 3.91 MHz BVARC example; the template remains C because the source ground model is unspecified. Coil core loss, self-capacitance, and link contact resistance remain limitations. |
| 14 | Wire sag / tapered elements / boom correction | Geometry model | M | Medium | B/C | **Partially implemented 2026-11-07:** optional sampled parabolic sag on horizontal wire dipoles (schema 22) and optional tapered Yagi tips (schema 23), with scene/report/conductor-length support. Boom-mounting correction remains pending because no universal published model is available. |
| 15 | Phased verticals / arrays | Architectural | XL | High | B/A | **Implemented on 2026-11-08:** multi-source excitation, ideal linear phase and amplitude progression, 2–4 verticals with radial screens, schema 25, inline editor, scene/source markers, reports, construction notes, and family optimizer. The combining network is ideal and the family remains experimental pending a traceable array reference or measurement. |
| 16 | Quad beam / hexbeam | New family | L | Medium–high | B/A | **Implemented on 2026-11-08:** quad beam with 2–3 square loops and a separate single-band hexbeam with published G3TXQ dimensions, schema 26 and 30, editors, scene contracts, reports, construction notes, and family optimizers. The hexbeam reconstructs the bent wire path and is classified published/heuristic; frame and multi-band nesting are not modeled. |
| 17 | Log-periodic | New family | L | Medium | B | **Implemented on 2026-11-16:** straight-element log-periodic dipole array with a transposed phase line, schema 52, catalog route, inline editor, element table, scene contract, reports, construction notes, and NEC2C reference tests. The Cebik 10 m 1.0 in, 75 Ω design reproduces the published NEC-4 gain and front-to-back ratio; the ARRL/Cebik 7 MHz swept-element wire variant remains future work. Evidence is B: published-model comparison, not a measurement. |
| 18 | Discone | New family | L | Medium | B/C | **Implemented on 2026-11-08:** radial-wire cone and top disc with an apex feed gap, schema 27, inline editor, scene contract, reports, construction notes, and family optimizer. The wire approximation and missing coax/mast model keep it experimental. |
| 19 | Trapped / multiband Yagi | New family | L | High | B/C | **Implemented on 2026-11-08:** two-band Yagi with one ideal parallel LC trap pair per element, schema 28, inline editor, scene contract, reports, construction notes, and family optimizer. Trap loss, boom mounting, feed line, and matching remain unvalidated. |
| 20 | Shortened loaded EFHW | EndFed variant | M | Medium | B/C | **Implemented on 2026-11-09, matching model extended 2026-11-10, inverted-L option 2026-11-11:** 80-10 m (20.35 m + 110 µH + 2.39 m) and 40-20-10 m (10.01 m + 23 µH + 1.85 m) presets with a 49:1 transformer, editable series coil, schema 33 for the matching values, schema 34 for the project design target, and schema 35 for the optional inverted-L bend, catalog entries, band plans, reports, construction notes, and optimizer variables. The optional primary 100 pF shunt and 0.198 µH leakage estimate are modeled; an optional measured 49:1 loss table from Squash Practice/AF7NX is available, and the bend uses a sharp 90° corner with an 8 m vertical starting section and no independent validation. An optional feedpoint common-mode choke accepts measured series R/X on the coax shield (ADR-0037), and an optional design-specific L-network can replace the fixed internal match (ADR-0038); shack-end choke placement, shield transfer impedance, ground, capacitor ESR, and winding capacitance are not modeled. Edited or scaled geometry is experimental. |
| 21 | Flower Pot half-wave | New family | L | High | B/C | **Implemented 2026-11-26 (schema 72; feed/choke revision schema 73).** VK2ZOI coaxially fed vertical half-wave dipole for 2 m/6 m, with two radiating arms, a physical feed at the bottom of the choke, construction-only choke heights, a NEC equivalent source at the arm junction, a physical cut list, and a bounded top/bottom optimizer. The spike selected Option A: an explicit 1.087 NEC electrical scale over the published physical cut lengths, kept separate from the 0.88 construction factor. The 5/8, double 5/8, dual-band sleeve, and high-gain variants are deferred until their primitives and validation exist. Evidence B for the published starting dimensions and C for the coax/choke equivalent; no 50 Ω or gain claim. See ADR-0055 and [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §FP1. |

### Post-freeze catalog wave (active 2026-12-12)

The owner registered a bounded six-family wave (CW1–CW6) plus the CW0
validation reference dossier to close mainstream catalog gaps after the
ADR-0068 freeze. The owner declared the freeze closed on 2026-12-12; the wave
is now active. CW0 is complete and CW1 Cobweb was implemented as the AQ10
pilot. The execution detail, references, tests, QA, and per-family DoD are in
[`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md#post-freeze-catalog-wave-cw0-cw6-registered-2026-12-11).
The wave uses the existing canonical wire/load/transformer/transmission-line
primitives and does not change the solver. Owner decisions confirmed
2026-12-12: Cobweb is the AQ10 pilot; the trapped vertical is generic; HB9CV
is a variant with the feed limitation; the Cobweb is 5-band first.

| Order | Family | Variants | Size | Priority | Evidence ceiling | Status |
|---:|---|---|---|---|---|---|
| CW0 | Validation reference dossier | six reference packages | S–M | P1 | n/a | done 2026-12-12 |
| CW1 | Cobweb | G3TXQ 5-band primary; G3TPW deferred; optional 6 m later | L | P1 | B for dimensions/SWR/pattern; C for absolute gain and inter-band coupling | done 2026-12-12 |
| CW2 | Quagi | 2 m 7/8-element; 432 MHz 15-element | M | P1 | A/B for measured gain; B for F/B/SWR/pattern | done 2026-12-14 |
| CW3 | Phased 2-element beam | ZL Special primary; HB9CV variant with feed limitation | M–L | P2 | B for ZL Special; C for HB9CV feed | done 2026-12-15 |
| CW4 | K9AY / Flag / Pennant | K9AY primary; Flag/Pennant variants | M | P2 | B/A for pattern/RDF/null; C for absolute gain | done 2026-12-15 |
| CW5 | Trapped multiband vertical | generic 2–4 band; ideal traps; radial screen | L–XL | P3 | B/C for SWR/R/X; C for gain/pattern/trap loss | done 2026-12-15 |
| CW6 | Eggbeater / Turnstile | Eggbeater primary; Turnstile optional | M–L | P3 | B/A for CP/AR/gain; C for harness | done 2026-12-15 |

The wave is deliberately bounded: after CW6, catalog expansion closes unless
the owner opens a new wave. It does not reopen the decision-to-measurement
product focus or the per-family validation rules.

### HexBeam follow-ups (C6/C7 implemented 2026-11-18)

These extend an existing family; they are not new antenna families. The
single-band HexBeam in item 16 was corrected on 2026-11-18, and the multi-band
version is implemented.

- **HexBeam geometry correctness (M) — implemented 2026-11-18.** The
  single-band G3TXQ broadband wire path now follows the six-spreader frame:
  M-shaped driver across the front, U-shaped reflector around the rear three
  sides, and 24 in tip spacers near the lateral vertices, on the hexagon sides.
  Every wire point stays at or inside the 130 in turning radius; the overall
  span is the 6.60 m frame diameter, not a tip-derived 9.03 m. The drawn tip gap
  is the published 0.61 m, the reflector midpoint is at the rear, and the model
  has ten canonical wires. Semantic geometry, scene, adaptive-unit, optimizer,
  report, and persistence tests cover the corrected path. No schema or solver
  change. See [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) and
  [`spikes/c6-hexbeam-geometry.md`](spikes/c6-hexbeam-geometry.md).
- **Multi-band HexBeam, 1-5 bands (L) — implemented 2026-11-18.**
  One shared six-spreader frame carries nested driver/reflector pairs from the
  published G3TXQ 20/17/15/12/10 m table, with the 20 m row reconciled to
  218/412. The editor selects the band set and shows a read-only per-band
  table; the scene draws every band with the primary band emphasized, and
  reports include per-band rows. Each analysis excites one selected band while
  the other bands remain passive; a real NEC2C run completed for 20, 15, and
  10 m. Coax jumpers, inter-band coupling, the balun, spreader sag, and frame
  hardware remain unmodeled. Full multi-band optimization and automatic
  frequency scaling are explicitly unavailable.
  The optional 6 m row is implemented 2026-11-28 as a sixth band from the
  K4KIO G3TXQ table (58.5/112.5/6.5 in at 53.0 MHz, 4 in below 10 m). The
  published dimensions are starting values (B); multi-band gain, SWR, and
  front-to-back ratio are not validated. See [ADR-0058](ADR/0058-six-band-hexbeam.md).

Optional HexBeam follow-ups are queued in the execution backlog: **C7h** 6 m
band and **C7i** feed-harness/inter-band coupling (blocked on a traceable model
or measurement). **C7d** selected-band optimization is implemented: the active
band's driver and reflector halves, tip gap, and height are optimized while the
shared frame and the other bands stay fixed; full-stack optimization remains
unavailable. **C7e** active-band dimensions/highlight is implemented: the scene
dimensions and feed marker follow a transient band selector while the other
bands remain visible. **C7f** editable band rows/custom sets are implemented:
published checkboxes seed the table, rows can be added or removed, custom
labels and frequencies are marked as custom, and replacing them with a
published preset requires confirmation.
**C7g** band-aware starting-set scaling is implemented: the primary-frequency
field can uniformly scale the selected published stack within its primary band,
with a reference-scaled warning. A general multiband frequency-first estimator
is not recommended; the published rows are band-specific.

Items 1–7 were the immediate recommended sequence; items 8–14 are the next
medium-sized candidates, with 8–13 done and 14 partially done. Items 15–19 are
large or architectural and should not start until the single-feed families and
the shared geometry/load model are stable. Item 20 is an implemented EndFed
variant and does not change that rule.

EFHW is deliberately **not** listed as a new family: the standard `EndFed`
template already models it. Item 9 covers explicit EFHW presets, labels, and
band planning for that existing family.

### Product experience backlog (proposed 2026-11-11)

The 2026-11-11 review of the desired-backlog proposal keeps the product focus on
the decision-to-measurement workflow instead of adding more antenna families.
The catalog is broad enough; the next value is helping the operator choose,
understand, build, and improve a design. This is product scope, not a second
execution queue. UX1–UX17 are complete. The 0.5 **Decide**, 0.6 **Build**, 0.7
**Measure**, and 0.8 **Explore** releases are closed, and the 0.9 **Sustain**
slice is complete. UX18–UX31 are implemented. UX32–UX38 were completed on
2026-11-17. The UX queue is closed. The adaptive length display-units track
(U1–U6) is complete, including the manual desktop light/dark and font-scaling
QA on 2026-11-24; the track landed in 0.10.0 and remains current in 0.10.1.

Rules for this track:

- Every item must remove a decision or a manual step. A calculator alone is not
  enough.
- No new electromagnetic model without a traceable source or measurement. Items
  that cannot be validated are labeled experimental and show their limits.
- Progressive disclosure: Guided, Standard, and Advanced modes; no new dialog
  for every option.
- Local-first: no accounts, servers, or telemetry.
- Pause open-ended new antenna families. The existing catalog covers the
  common cases; the log-periodic straight-element family is implemented, and
  its optional 7 MHz swept-element variant is the only remaining C3 follow-up.
  The owner-approved post-freeze six-family wave (CW1–CW6, plus the CW0
  reference dossier) is the bounded exception; it does not reopen open-ended
  catalog expansion.
- Each release leaves the full gate green and is usable on its own.

| Release | ID | Item | Outcome | Size | Evidence | Status |
|---|---|---|---|---|---|---|
| 0.5 Decide | UX1 | Guided mode and next-step coach | State-driven next action and progressive disclosure | S–M | n/a | done 2026-11-11 |
| 0.5 Decide | UX2 | Installation profile | Reusable site envelope and constraints | S–M | n/a | done 2026-11-11 |
| 0.5 Decide | UX3 | Antenna suitability profiles and guided advisor | Constraint-filtered shortlist with operating intent and trade-offs | M | B/C | done 2026-11-11 |
| 0.5 Decide | UX4 | Comparison 2.0 | 2–4 designs under a common basis, recomputed | M–L | B | done 2026-11-11 |
| 0.5 Decide | UX5 | Contextual explanations and confidence card | Metric meaning, evidence, assumptions, and limits | M | A/B/C | done 2026-11-11 |
| 0.6 Build | UX6 | Feed-chain topology and loss budget | Tuner/balun position and per-stage loss | M–L | B/C | done 2026-11-11 |
| 0.6 Build | UX7 | Construction package 2.0 | As-built, hardware BOM, coil/trap sheet, checklist | M | B/C | done 2026-11-11 |
| 0.6 Build | UX8 | Integrated coil/trap/loading calculators | Prefilled calculators that apply to the design | M | B | done 2026-11-11 |
| 0.6 Build | UX9 | Construction pre-flight checks | Detect geometry, feed, segmentation, and support issues | S–M | n/a | done 2026-11-12 |
| 0.7 Measure | UX10 | Measurement sessions and timeline | Multi-session records and before/after comparison | M | A/B | done 2026-11-12 |
| 0.7 Measure | UX11 | Sensitivity-based tuning assistant | Bounded adjustment from solver sensitivity | M–L | B/C | done 2026-11-12 |
| 0.7 Measure | UX12 | Measurement uncertainty card | Calibration, reference-plane, and environment limits | S–M | B/C | done 2026-11-12 |
| 0.8 Explore | UX13 | Parameter sweeps (what-if) | 1D/2D sweeps with overlays and a budget | M | B | done 2026-11-12 |
| 0.8 Explore | UX14 | Tolerance and robustness analysis | Corner cases and Monte Carlo with critical dimensions | M–L | B/C | done 2026-11-12 |
| 0.8 Explore | UX15 | Project journal | Timeline, as-built, photos, notes, and version comparison | M | n/a | done 2026-11-12 |
| 0.8 Explore | UX16 | Guided experiments | Three tutorials built on the sweep engine | M–L | B | done 2026-11-12 |
| 0.9 Sustain | UX17 | Curated reference design library | 10–20 sourced designs; published versus simulated | M + content | A/B | done 2026-11-12 |
| 0.9 Sustain | UX18 | Minimal materials reference | Source-backed four-tab table with coax feed-line apply | S–M | B | done 2026-11-12 |
| 0.9 Sustain | UX19 | Portable project bundle | ZIP project + assets with safe import | S–M | n/a | done 2026-11-12 |
| 0.9 Sustain | UX20 | Editable BOM costs | Manual cost column and totals | S | n/a | done 2026-11-12 |
| 0.9 Sustain | UX21 | Side-by-side azimuth/elevation pattern cuts | Four-pane Cuts view with independent cuts | M | n/a | done 2026-11-12 |
| 0.9 Sustain | UX22 | Pattern metric visibility | Metric-aware titles and a three-metric summary | S–M | n/a | done 2026-11-12 |
| 0.9 Sustain | UX23 | Common coax catalog and feed-line presets | 16 source-backed cables with a shared feed-line selector | M | B | done 2026-11-12 |
| post-0.9 | UX24 | Retune catalog starting frequencies | Common operating-band defaults with coherent starting geometry | S–M | B | done 2026-11-12 |
| post-0.9 | UX25 | Stainless steel 304 conductor | Source-backed 304 preset and shared material selector | S–M | B | done 2026-11-13 |
| post-0.9 | UX26 | Geometry and pattern in exported reports | Canonical geometry and pattern cuts in HTML/PDF | M–L | B | done 2026-11-13 |
| post-0.9 | UX27 | Spanish ROE terminology | Use ROE consistently in the UI and reports | S–M | n/a | done 2026-11-13 |
| post-0.9 | UX28 | Vertical radiator length terminology | Separate physical radiator length from installation height | S–M | n/a | done 2026-11-13 |
| post-0.9 | UX29 | Constructive feed connection | Read-only feedpoint assembly and schematic | M–L | B | done 2026-11-13 |
| post-0.9 | UX30 | Per-template material defaults | Template-appropriate material preselection | S–M | B | done 2026-11-17 |
| post-0.9 | UX31 | Coax-as-coax feed schematic | Coax cross-section and per-interface drawings | S–M | B | done 2026-11-17 |
| post-0.9 | UX32 | Quad beam frequency-first starting dimensions | Frequency-seeded geometry and explicit reload | S | B | done 2026-11-17 |
| post-0.9 | UX33 | Generalize frequency-first generator seeding | Same starting behavior for four more generators | S–M | B | done 2026-11-17 |
| post-0.9 | UX34 | Design-frequency vs analysis-frequency semantics | [ADR-0043](ADR/0043-design-versus-analysis-frequency.md) and resize policy | S | n/a | done 2026-11-17 |
| post-0.9 | UX35 | Pristine-geometry frequency recalculation | Recalculate untouched geometry; never silently resize tuned designs | M | B | done 2026-11-17 |
| post-0.9 | UX36 | Quad beam frequency-first estimator | Enable **Estimate Dimensions...** for quad beam | M | B | done 2026-11-17 |
| post-0.9 | UX37 | Explicit scale-to-frequency action | Approximate scaling for tuned, allowlisted designs | M–L | B/C | done 2026-11-17 |
| post-0.9 | UX38 | Select the Design tab after creation | Keep the new design visible after New Antenna | S | n/a | done 2026-11-17 |

UX24 was added from direct user feedback after the 0.9 slice closed and was
implemented the same day. It is part of the 0.6.0 release.

### Adaptive length display units (implemented 2026-11-18)

The metric display currently uses meters for every length and millimeters for
wire diameters; imperial uses feet and inches. That is readable for HF but poor
for VHF/UHF construction: a 435 MHz Moxon gap shows `0.007 m`, and its 24.8 cm
width rounds to `0.25 m`. The same problem exists in imperial with `0.023 ft`.

The accepted policy is presentation-only and follows the magnitude, never the
band:

- Metric auto: mm below 1 cm, cm from 1 cm to below 1 m, m at 1 m and above.
- Imperial auto: in below 1 ft, ft at 1 ft and above.
- Scalar fields and dimension labels choose by value; editable and report
  tables choose one unit per table and show it in the header.
- A field or table unit is frozen while editing; it re-evaluates on model,
  preset, optimizer, undo/redo, or preference reload.
- The Units preference keeps an escape hatch: metric auto (default), metric
  fixed in meters, imperial auto (default), and imperial fixed in feet.
- Human-readable construction sheets and reports follow the policy. CSV stays
  canonical meters/mm; DXF stays canonical meters with `$INSUNITS=6` and meter
  dimension text.

Canonical storage, the domain, the solver, and the project schema are
unchanged. The normative rules and examples are in
[`DISPLAY_UNITS_SPEC.md`](DISPLAY_UNITS_SPEC.md); the decision is
[ADR-0044](ADR/0044-adaptive-length-display-units.md).

| Order | Slice | Outcome | Size | Depends on | Status |
|---:|---|---|---|---|---|
| U0 | Spec and ADR | Closed policy, examples, test matrix, and execution slices | S | none | done 2026-11-17 |
| U1 | Shared formatter and Units preference | Pure `DisplayUnits`, automatic/fixed metric and imperial, QSettings, help | S–M | U0 | done 2026-11-17 |
| U2 | Geometry scenes | Dimension labels, summaries, scale bar, insets, layout | M | U1 | done 2026-11-17 |
| U3 | Family forms and editable tables | Per-field ranges/steps, table headers, Moxon/hexbeam range fixes, adaptive Yagi table | M–L | U1 | done 2026-11-18 |
| U4 | Optimization, synthesis, and auxiliary dialogs | Same policy across every length surface | M | U1, U3 | done 2026-11-18 |
| U5 | Construction sheet and human-readable reports | Design summary, wire schedule, BOM, title block, CSV/DXF exception | M–L | U1, U2, U3 | done 2026-11-18 |
| U6 | Documentation, help audit, and visual QA | User guide, changelog, EN/ES help, light/dark/scaling QA | S–M | U2–U5 | done 2026-11-24 |

U1–U6 are complete: the formatter/preference, geometry scenes, every family
editor and editable table, the optimization/synthesis/auxiliary dialogs, the
construction/report surfaces, documentation, EN/ES help, and the manual
light/dark/font-scaling QA are all closed. The track landed in 0.10.0 and
remains current in 0.10.1; do not add a global current-units
singleton, a `UnitSystem.CM` value, frequency-based selection, or per-cell table
units.

Release sequence: **0.5 Decide** is the first slice because it has the highest
user value and the lowest modeling risk. **0.6 Build** converts a simulation into
a build package. **0.7 Measure** closes the loop with VNA data. **0.8 Explore**
adds advanced learning and robustness. **0.9 Sustain** adds content and
packaging. The names and numbers are working labels, not release commitments.

Deliberate exclusions for the UX track: server-based community projects, terrain
and obstacle modeling beyond the bounded DL7 native ground screen/cliff and the
ADR-gated DL8 full-terrain item, common-mode choke and real balun models before
G27 has measurements or traceable data, a price catalog, live VNA control,
additional full-wave engines, and new antenna families. These remain deferred,
blocked, or out of scope; they are not silently implied by the items above. DL8
is blocked on a validated terrain ADR; additional full-wave engines remain
deferred until that ADR selects one.

### Product trust and station track (proposed 2026-11-19)

The 2026-11-19 review shifts the next product slice from catalog breadth to
trust, station completeness, and site awareness. The catalog is broad enough;
the next value is answering the questions an operator asks before building:
does the model converge, does it cover the band, will the ATU match it, where
does it fall on the Smith chart, and what does the site do to the pattern.

This is product scope. Execution, acceptance criteria, dependencies, and risk
live in
[`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md#product-trust-and-station-wave).
The UX track rules apply unchanged. This track adds: table-stakes items land
before delight items; no new antenna families; terrain starts with the bounded
cliff/second-medium work; near-field/RF exposure (DL4) is canceled. Antenna content work (C7h 6 m HexBeam, the LPDA 7 MHz swept variant,
and new catalog presets) waits until this track closes.

| Release | ID | Item | Outcome | Size | Evidence | Status |
|---|---|---|---|---|---|---|
| 1.0 Confidence | TS1 | Convergence study | 3–5 density ladder with a self-consistency verdict | M | n/a | done 2026-11-19 |
| 1.0 Confidence | TS2 | Decision metrics and band overlay | 2:1 bandwidth, HPBW, F/B, takeoff, band edges | M | B | done 2026-11-19 |
| 1.0 Confidence | DL9 | Circular-polarization metrics | Axial ratio, sense, CP gain, cross-pol | S–M | B | done 2026-11-19 with TS2 |
| 1.0 Confidence | TS3 | NEC-2 deck export | Portable, auditable deck and copy action | S | n/a | done 2026-11-19 |
| 1.0 Confidence | TS4 | Autosave and crash recovery | Atomic recovery file and restore prompt | S–M | n/a | done 2026-11-19 |
| 1.0 Confidence | TS5 | VNA import 2.0 | `.s2p`, presets, mapping, locale-aware parsing | M | n/a | done 2026-11-19 |
| 1.0 Confidence | TS6 | Recent projects and start examples | Faster launch-to-design path | S | n/a | done 2026-11-19 |
| 1.0 Confidence | TS7 | Documentation truth pass | Docs match behavior; status review | S | n/a | done 2026-11-19 |
| 1.1 Station | DL1 | Smith chart and matching workbench | Interactive locus, reference planes, measured overlay, editable feed-line preview, automatic and manual L/Pi/T preview, export | M–L | n/a | done 2026-11-19; manual preview editing added 2026-11-29 |
| 1.1 Station | DL2 | Tuner matchability and realizable components | Bounded L/Pi/T check, E12/E24, Q loss, limiting part, best effort/bypass, per-band worst-point rows, port and per-branch voltage/current estimates, operator branch V/I limit flags | M–L | B/C | done 2026-11-20; per-branch detail, band sweep, and branch limits added 2026-11-30; per-part component database optional |
| 1.1 Station | DL5 | Support structures | Yagi mast and guy wires done; boom, tower, attachments, and hardware deferred pending ADR/spike | M–L | B/C | narrowed 2026-11-24 |
| 1.2 Site and exploration | DL3 | Live tuning preview | Managed length/non-length dimensions, Flower Pot feed/choke heights, trapped-Yagi trap inset, and optional coarse pattern preview implemented; Apply closes; non-modal variant declined 2026-11-30 | M–L | n/a | closed 2026-11-27 |
| 1.2 Site and exploration | DL4 | Near-field and RF exposure | Canceled 2026-11-24; not relevant to the amateur design workflow | — | — | canceled |
| 1.2 Site and exploration | DL6 | Stacked Yagi arrays | First slice done 2026-11-25: form, schema 71, catalog, per-port sources, scene/reports, splitter + phase-line specification, co-simulated TL network with the reference line, a matched line loss plus a per-port mismatch correction, one shared mast, a Wilkinson N-port divider mode with a reconstructed pattern and per-level L/Pi/T matching networks, and bounded spacing/phase optimization, plus optional per-level transformer ratios, matched branch loss, isolation-resistor series/parallel parasitics, and a deterministic tolerance corner check; a measured broadband splitter/isolation model remains | L | C | partial 2026-11-26 |
| 1.2 Site and exploration | DL7 | Native ground screen and cliff | Bounded cliff/second-medium far-field profile implemented; native screen still unvalidated for SWR | M–L | B/C | implemented 2026-11-24 |
| post-1.2 | DL8 | Full terrain model | Validated terrain model or second engine | XL | B/C | blocked on DL7/ADR |

Release sequence for this track: **1.0 Confidence** closed truth,
interoperability, convergence, metrics, and recovery on 2026-11-19. **1.1
Station** adds Smith, tuner/components, and support structures; DL1 and DL2 are
done, and DL5 is narrowed. **1.2 Site and exploration** adds live preview,
stacking, and bounded cliff ground; DL4 is canceled. **DL8** remains post-1.2 until a validated terrain
ADR exists. The names and numbers are working labels; the backlog is the
executable order.

### Closed wave — PF3 pattern-level lazy loading (closed 2026-12-09)

**Why now:** opening and selecting a large project still materializes every
far-field pattern in the selected run. The PF1/PF2 container work made run
loading lazy, but the benchmark showed a 2° run with five patterns at about
682 MB peak RSS, roughly 400 MB of domain objects. Most operations need
impedance, SWR, currents, and status first.

**Scope:** separate far-field patterns into validated per-run entries, load
them only when the Pattern/3D/comparison/report consumer asks, and make
`NOT_LOADED`, `AVAILABLE`, `PRUNED`, and `NO_PATTERN` explicit. Save and
compaction must copy unchanged pattern entries without reserializing them.
Reports and pattern-bearing CSV must request patterns explicitly and never
show a pruned pattern as zero gain.

**Sequence:** **PF3a — pattern-entry ADR** is accepted as
[`ADR-0067`](ADR/0067-pattern-entry-lazy-loading.md). **PF3b–PF3e** are
implemented and the track is **closed**: version 2/schema 80 stores patterns in
per-run entries, initial reads are pattern-free, the Pattern/3D surface or an
export requests them on demand, and the benchmark records 0.04 s / 56.5 MB for
summary selection versus 5.83 s / 593.3 MB for the full run. The full
acceptance criteria and risks are in
[`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md#pf3--pattern-level-lazy-loading).

**Target:** published in 0.19.0; no solver, numerical, or electromagnetic-model
change.

## Next

The active execution queue is
[`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md). Evidence status is in
[`EVIDENCE_AUDIT.md`](EVIDENCE_AUDIT.md). The archived 2026-11-04 phase plan is
kept at
[`archive/PENDING_WORK_PLAN_2026-11-04.md`](archive/PENDING_WORK_PLAN_2026-11-04.md).

Product track:

1. UX1–UX38, the adaptive length display units (U1–U6), and the 0.5–0.9
   releases are closed. The screen-fit tool-dialog work (UX63–UX68) is closed
   and published in 0.18.0.
2. The 2026-11-19 trust/station track is closed as narrowed: 1.0 Confidence
   and 1.1 Station are done; 1.2 Site is done except the blocked measured
   broadband splitter; DL5 boom/tower and DL8 full terrain remain blocked.
3. The optional MoMWire solver track (MW1–MW8), the bundled-worker slice (B1),
   and parallel workers (PW1–PW5) are implemented and experimental; `nec2c`
   remains the default.
4. **PF3 pattern-level lazy loading is closed 2026-12-09.** Container v2
   per-run pattern entries, pattern-free summaries, worker-backed Pattern/3D
   loading, export hydration, v1 compatibility, and the memory benchmark are
   implemented. Execution and acceptance criteria are in
   [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md#pf3--pattern-level-lazy-loading).

Modeling track:

1. Completed on 2026-11-05: refined Zepp matching-section geometry with a real
   second conductor and an explicit 1:1 choke requirement. The choke remains a
   construction note because NEC-2 cannot model it.
2. No new antenna family is active. FP1 variants, DP5, DL8, G27 core-loss
   models, and the measured broadband splitter remain blocked or deferred on
   primitives, traceable measurements, or an ADR.

Release track:

1. `v0.1.0` through `v0.28.1` are published with SHA-256-verified artifacts;
   see [`CHANGELOG.md`](../CHANGELOG.md) and the archived release QA records in
   [`archive/releases/`](archive/releases/).
2. `v0.28.1` was published 2026-12-21 with Windows CI UI batch hardening and
   the refreshed mutation survivor gate at schema 86 (no product behavior,
   schema, container, solver, report-format, dependency, or numerical-reference
   change; release-preparation full gate 6,890 passed, 1 skipped; required CI
   `50866087831` green after one Windows 3.13 recovery-flow timeout rerun;
   release workflow `50871262958` green with 12 verified assets); see
   [`archive/releases/RELEASE_QA_0.28.1.md`](archive/releases/RELEASE_QA_0.28.1.md).
   `v0.28.0` was published 2026-12-18 with the Yagi gamma-match track GM1–GM6
   at schema 86 (experimental MoMWire-only full-wave option, equivalent L/Pi/T
   network as product path, evidence B/C, no measured gamma reference or
   accuracy claim, offscreen EN/ES × light/dark × 125%/150% QA, full gate
   6,883 passed, 1 skipped, and release workflow `50411550140` green with 12
   verified assets); see
   [`archive/releases/RELEASE_QA_0.28.0.md`](archive/releases/RELEASE_QA_0.28.0.md).
   `v0.27.0` was published 2026-12-17 with UX82 collapsible
   geometry panel (chevron, restore bar, View action and `Ctrl+Shift+G`,
   persisted visibility/height, hidden-state exports, EN/ES help, and
   offscreen QA) at schema 85; full gate: 6,777 passed, 1 skipped; all 31
   coverage floors passed at 89.82% total; 245 solver-marked tests passed.
   `v0.26.0` shipped the complete CW4–CW6 wave
   (schemas 83–85): K9AY/Flag/Pennant terminated loops, generic 2–4 band
   trapped multiband verticals, and eggbeater/turnstile; full gate: 6,745
   passed, 1 skipped; all 31 coverage floors passed at 89.79% total; 245
   solver-marked tests passed. `v0.25.0` shipped the CW3 phased two-element
   beam (schema 82): five published presets, reference-scaled estimator,
   ZL Special family optimizer (HB9CV explicitly unavailable), catalog/editor,
   scene, reports, and real `nec2c` QA; gate: 6,365 passed, 1 skipped.
   `v0.24.0` shipped CW2 Quagi (schema 81): six published presets,
   reference-scaled estimator, family optimizer, catalog/editor, scene,
   reports, and real `nec2c` QA; gate: 6,255 passed, 1 skipped. `v0.23.0`
   shipped QG1–QG3, UX83, PF5, and EV1 with schema 80; gate: 6,141 passed,
   1 skipped. `v0.22.0` shipped CW1 Cobweb. PF4, FD1–FD5, UX81, AQ1–AQ9, and
   UX74–UX80 are closed. The freeze is closed; CW0, CW1 Cobweb, and the AQ10
   decision are done (bounded per-layer registries). There is no committed
   release date after 0.28.1.
3. Add GPG/Authenticode signing in a later release if required.

Validation track:

1. Independent references for remaining experimental templates. The reference
   passes promoted `delta_loop`, `vertical`, `inverted_v`, `j_pole`,
   `slim_jim`, `endfed`, `trap_dipole`, `sloper`, `doublet`, `zepp`, `biquad`,
   and `beverage` to level B for starting dimensions; the remaining level C
   templates and their next evidence needs are listed in
   [`EVIDENCE_AUDIT.md`](EVIDENCE_AUDIT.md).
2. Physical measurements when the project owner has data.

## Definition of done for a generator

- Domain generator is independent of Qt and the solver.
- Geometry invariants and feed connectivity are tested.
- Scaling with frequency is tested.
- Presets identify their source or heuristic.
- Experimental generators show a visible limitation/warning.
- A reference test is added when a traceable numeric oracle exists.
- Documentation and changelog are updated.
