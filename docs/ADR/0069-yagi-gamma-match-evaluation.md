# ADR-0069 — Yagi gamma-match evaluation and experimental scope

- **Status:** Accepted (GM1 decision gate)
- **Date:** 2026-12-17
- **Deciders:** Fernando Sclavo, development
- **Phase:** GM1 (conditional Yagi gamma-match evaluation)
- **Related:** [ADR-0036](0036-constructive-feed-connection.md) (amended below),
  [ADR-0060](0060-dual-polarization-yagi.md) (unchanged),
  [ADR-0063](0063-solver-strategy-and-evidence.md),
  [ADR-0068](0068-family-surface-completeness-and-catalog-freeze.md),
  [`spikes/gamma-match-evaluation.md`](../spikes/gamma-match-evaluation.md),
  [`spikes/gamma-match/results.json`](../../spikes/gamma-match/results.json)

## Context

The 2026-12-11 review found that MoMWire `bs2` reproduces the published
corrected-MININEC branch of the Cebik gamma comparator while `nec2c`
reproduces the published NEC-4 branch. That weakened the original
"NEC-2-alone is unreliable for close-spaced gamma assemblies" blocker, but did
not turn the comparison into a measurement. The product path has therefore
remained the equivalent L/Pi/T matching network, and GM1 was opened as a
bounded P2 spike/ADR to decide whether a first-class full-wave gamma match is
viable.

The owner approved GM1 on 2026-12-17. The spike built the Cebik 28 MHz
two-element Yagi through the real `YagiParameters.to_antenna()` path, derived a
spike-only gamma assembly around the resulting base wires, and ran 18
segmentation and geometry-sensitivity cases through both solver adapters. The
full results are in
[`spikes/gamma-match-evaluation.md`](../spikes/gamma-match-evaluation.md) and
[`spikes/gamma-match/results.json`](../../spikes/gamma-match/results.json).

Key observations:

- The Cebik reference geometry reproduced the existing benchmark and both
  published method branches: `nec2c` 55.56 − 4.75j Ω, 5.79 dBi, AGT 0.9336;
  MoMWire 49.48 − 2.39j Ω, 6.23 dBi, AGT 1.0278.
- Every one of the 18 cases failed the existing gamma cross-engine tolerance
  (5 Ω per impedance component, 0.3 dB gain, 0.05 AGT). The method split
  persisted across connector, driver, rod, and rod-length/capacitance sweeps;
  there is no segmentation or tuning case in which the two engines converge.
- MoMWire stayed close to the published corrected-MININEC comparator and was
  comparatively stable across segmentation: across the connector, driver, and
  rod sweeps its resistance stayed 45.84–50.26 Ω, gain 6.16–6.24 dBi, and AGT
  1.0059–1.0280. `nec2c` moved much more with driver segmentation and approached
  the NEC-4 branch.
- Both solver adapters accepted the canonical model with the feed on a
  non-element connector wire and a series capacitor `LD` load. The parser,
  normalizer, source results, and power budget worked. All 18 cases were
  deterministic on repeated runs; neither engine refused a deck.
- Product-path gaps were recorded: `resolve_model_quality` rewrites explicit
  thin-wire overrides (including changing 3- or 5-segment connectors to one
  segment), Yagi reports and `YagiMatchType` cannot represent gamma yet,
  `NEC2C_CAPABILITIES.supports_loads` is false even though loads work, and the
  existing Yagi optimizer has no gamma fields or gamma segmentation policy.

## Decision

### 1. Decision gate: option A — MoMWire-only full-wave gamma

Choose **A**: a first-class full-wave gamma match may be implemented later as
an explicitly experimental, **MoMWire-only** option. The equivalent L/Pi/T
network remains the default product path and the answer for `nec2c` users.

Rejected options:

- **B — both solvers with a visible `nec2c` warning:** rejected because the
  engine split is not a small warning-level delta; it is a persistent
  method-branch disagreement across every tested segmentation and tuning.
  Without a measured reference, presenting two mutually inconsistent gamma
  impedances invites users to average or cherry-pick them.
- **C — equivalent network only:** rejected because MoMWire `bs2` follows the
  published corrected-MININEC comparator, is stable across the tested
  segmentation changes, and already exists as an optional experimental
  adapter. Option A keeps that capability available behind an explicit gate
  while leaving the recorded default path untouched.

This decision does not authorize GM2–GM6 implementation. Those slices remain
conditional and require separate owner approval, including the ADR-0068
freeze exception before schema/domain changes.

### 2. Default path, solver policy, and evidence

- `nec2c` remains the default solver. The application-level solver preference
  remains the only solver choice; there is no per-antenna or per-family
  preference.
- MoMWire remains optional, experimental, fixed to `bs2`, and subject to the
  MW3 waiver and ADR-0063. No silent fallback, automatic switch, or solver
  mixing is allowed.
- The equivalent L/Pi/T network remains the documented product path for
  `nec2c` and the recommended alternative for any user who does not select the
  experimental full-wave option.
- Evidence is **B** for the Cebik published-model comparator and **C** for the
  product geometry, segmentation, UI, and optimizer. There is no measured
  gamma reference, no level A claim, and no "high accuracy" or "validated"
  wording.

### 3. Geometry, feed/capacitor topology, and schema (GM2/GM3 contract)

- Scope is a single Yagi only. Add an additive `YagiMatchType.GAMMA`; do not
  change `NONE`, folded, or beta/hairpin behavior.
- Reuse `match_length_m` and `match_spacing_m` for the gamma rod length and
  center-to-center spacing; add rod diameter and positive series capacitance
  fields in GM2. The Cebik values are a published comparator, not a universal
  product reference; product defaults and validation ranges are heuristic and
  must be labeled accordingly.
- The canonical geometry splits the straight driven element at its center and
  at the rod tap, adds the parallel gamma rod, the center connector carrying
  the source, the far connector shorting the rod to the driven element, and a
  series capacitor load on the center connector at the feed offset. The spike
  used these canonical wire IDs, derived from the real
  `YagiParameters.to_antenna()` reflector/driven wires:

  | Role | Wire ID |
  |---|---|
  | Reflector | `element-1` |
  | Driven element, left of center | `element-2-left` |
  | Driven element, center to rod tap | `element-2-gamma-inner` |
  | Driven element, rod tap to tip | `element-2-gamma-outer` |
  | Gamma rod | `gamma-rod` |
  | Center connector (source and capacitor) | `gamma-connector-center` |
  | Far connector short | `gamma-connector-far` |

- The primary feed is on `gamma-connector-center` at
  `match_spacing_m / 2`; the series capacitor is on the same wire and offset.
  The constructive physical interpretation is the ADR-0036 amendment below:
  the coax center conductor reaches the gamma rod through the series
  capacitor, and the coax shield reaches the driven-element center. The
  solver model remains an ideal source plus lumped series capacitor; it does
  not model connector plates, capacitor ESR, a shorting bar, coax shield
  radiation, a balun, or connector loss.
- The model is free-space/direct-source capable in the spike, but the product
  implementation must decide and test vertical-polarization and mast/guy
  collision handling in GM2. No schema version is reserved by GM1; GM2 uses
  the next free schema version with an additive migration.
- DP, stacked, and trap Yagi remain out of scope. [ADR-0060](0060-dual-polarization-yagi.md)
  is unchanged.

### 4. Segmentation contract

Gamma is a topology whose result is sensitive to how the close-spaced
connector and rod junctions are segmented. The product must therefore:

1. Emit explicit, junction-aligned `wire_segments` overrides for the driven
   element split, gamma rod, and both connectors; the generic Yagi heuristic
   must not silently choose these counts.
2. Use odd connector segment counts so the source and capacitor land on the
   middle segment of `gamma-connector-center`; verify that the center and far
   connectors remain aligned at their taps.
3. Preserve these explicit overrides through model-quality handling. The GM1
   spike found that the current `resolve_model_quality` reduces the requested
   3- or 5-segment connectors to one segment and shrinks the driven-element
   overrides because the thin-wire radius-ratio heuristic applies even to
   explicit overrides. GM2/GM4 must correct or bypass that behavior for the
   gamma contract rather than hiding it.
4. Keep a fixed segmentation policy for the gamma optimizer in GM5; do not
   chase segmentation noise. The spike supports a baseline policy of driver
   100 total (50 per half), rod 10, reflector 100, connector 3, with a finer
   check at driver 200, rod 40, reflector 200, connector 5. The fine case
   changes MoMWire by at most 0.24 Ω R / 0.50 Ω X against the baseline while
   `nec2c` still moves noticeably, another reason the full-wave option is
   MoMWire-only. **Implemented 2026-12-18 (GM5):** the gamma optimizer uses
   this fixed junction-aligned contract and rejects invalid candidate geometry
   before solving.
5. Reject gamma runs with an explicit diagnostic when the required
   segmentation override is missing or invalid rather than falling back to
   the generic Yagi counts.

The spike notes that the baseline segmentation produces
`segmentation.radius_ratio_low` warnings for the thin driven-element and
connector wires (segment/radius ratios about 7.4–7.7 and 5.3). GM4/GM5 must
surface these warnings or explicitly choose an acceptable kernel policy; they
must not disappear silently.

### 5. Solver gate, diagnostics, and result identity (GM4)

- The gate is a model/spec capability check, not a wire-ID or family-name
  sniff. A gamma-capable parameter set/model requires the MoMWire solver
  path; `nec2c` validation must return an explicit error before any solver
  runs, with no auto-switch and no silent fallback.
- The UI explains that full-wave gamma requires **MoMWire (experimental)** and
  offers the equivalent matching network for the default `nec2c` path. If the
  optional MoMWire worker or extra is unavailable, the gamma action is
  disabled or the run fails with an explicit diagnostic.
- Results and reports record the solver name, version, `bs2` basis, engine,
  and experimental status. Switching the application solver invalidates
  cross-solver comparisons per ADR-0063; results from different solvers are
  never merged or averaged.
- Review the existing capability flags during GM4:
  `NEC2C_CAPABILITIES.supports_loads` is currently false although the adapter
  emits and both engines accept `LD` loads, while the flags are not consulted
  by the current solver path. The gamma gate must not inherit that
  inconsistency.

### 6. UI wording and reports (GM3)

Use explicit wording such as **“Gamma match (experimental, MoMWire only)”** and
the limitation **“No measured gamma reference; equivalent matching network
recommended for NEC-2/default use.”** English and Spanish strings and help
entries are required in GM3. Reports, construction sheets, PDF/CSV exports,
and the design summary must show the gamma rod/spacing/diameter/capacitance,
the feed topology, the experimental/MoMWire-only limit, and the lack of a
measured reference. They must not reuse “gamma not modeled” after the option
is implemented, and must not claim accuracy.

**Implemented 2026-12-18 (GM3):** the Yagi selector and conditional fields,
EN/ES help and manifest, geometry scene/default view/summary, `FeedTopology.GAMMA`
feed detail/schematic, design summary, construction sheet, PDF/ZIP, and
wire-schedule/BOM CSV show the gamma assembly, feed topology, experimental
MoMWire-only solver policy, equivalent L/Pi/T fallback, and the lack of a
measured gamma reference. No schema, default-solver, catalog, or
numerical-reference change was made.

### 7. Optimizer scope (GM5)

The existing Yagi optimizer descriptor is available for ordinary Yagis but
has no gamma fields or gamma segmentation policy. GM5 must either add bounded
gamma variables/constraints and a fixed segmentation policy or return an
explicit unavailable reason; it must never optimize beta/hairpin variables and
label the result as gamma, and must never optimize the taxonomy or geometry by
silent inference.

**Implemented 2026-12-18 (GM5):** the Yagi optimizer now exposes bounded gamma
rod-length, spacing, rod-diameter, and capacitance variables with length,
spacing, positive, and mast/guy collision constraints, and rejects invalid
candidates before any solver call. It keeps the fixed junction-aligned gamma
segmentation from GM4, leaves beta/hairpin variables out when the match is
gamma, gates the UI optimizer launch on solver policy, and includes
deterministic convergence/sensitivity QA plus real `nec2c` rejection and
optional MoMWire solver QA. No numerical gamma reference or accuracy claim was
introduced.

## ADR-0036 amendment

ADR-0036 now records the deferred gamma constructive topology:

- Add `FeedTopology.GAMMA` in GM3.
- Physical terminals: center conductor to the gamma rod through the series
  capacitor; coax shield/return to the driven-element center. The far connector
  is the rod-to-driven-element shorting connection.
- The resolver remains a construction aid, not a solver input; connector
  plates, shorting-bar geometry, capacitor ESR, balun/common-mode behavior,
  and coax shield radiation remain not modeled.
- ADR-0060 remains unchanged: dual-polarization, stacked, and trap Yagi do not
  gain a gamma option in this track.

## Alternatives considered

| Alternative | Reason for rejection |
|---|---|
| A — MoMWire-only experimental full-wave gamma | Selected. It matches the published corrected-MININEC branch, is comparatively stable across segmentation, and preserves the equivalent-network/`nec2c` default path behind an explicit experimental gate. |
| B — both solvers with visible `nec2c` warning | The engines disagree beyond the gamma tolerance in every case; without a measurement there is no basis to present two conflicting numbers as ordinary alternatives. |
| C — equivalent network only | Discards a stable, published-method-consistent MoMWire branch even though it can be isolated behind the existing experimental solver policy. |
| Infer gamma from wire IDs or family name | Violates ADR-0063 capability gating and the geometry presentation rules. |
| Add gamma to DP/stacked/trap in the same track | Expands the model surface and breaks ADR-0060 before the single-Yagi case is implemented and measured. |
| Reserve a schema number in GM1 | The track decision forbids reserving a version in code before GM2; the schema remains 85. |

## Consequences

### Positive

- A bounded, evidence-based decision is recorded before any production change.
- The default `nec2c`/equivalent-network path and all existing model results
  remain unchanged.
- The constructive topology, segmentation contract, solver gate, evidence
  level, and scope exclusions are explicit for GM2–GM6.
- The spike exposed concrete product-path work (`resolve_model_quality`,
  reports, optimizer, capability flags) before UI or schema implementation.

### Negative

- The full-wave option, if approved for GM2–GM6, is MoMWire-only and therefore
  unavailable to users without the optional experimental worker.
- The product can never claim gamma accuracy; evidence is **B/C** (B for the
  published Cebik comparator, C for product geometry/optimizer), with no level
  A, until a traceable measurement exists. The track is closed 2026-12-18 with
  the equivalent network as the product path.
- The Cebik comparator remains a published-model comparison, not a
  measurement, and the two solvers will continue to disagree on gamma cases.

### Neutral

- No production code, schema, solver default, report format, dependency, or
  numerical reference changed in GM1.
- GM1 is closed; GM2–GM6 have since completed and the gamma-match track closed
  2026-12-18 with evidence B/C and no measured gamma reference.
- ADR-0036 gains the deferred topology amendment; ADR-0060 is unchanged.

## Implementation status

GM1 completed 2026-12-17: spike script, raw results, evaluation note, this ADR,
and backlog/roadmap/status cross-links are present. GM2 completed 2026-12-18 at
schema 86: canonical gamma domain geometry/feed/load, validation, additive
fields, and migration. GM4 completed 2026-12-18: model-level MoMWire-only solver
gate, explicit `nec2c` rejection, fixed junction-aligned segmentation contract,
and solver-switch/result/report identity. GM3 completed 2026-12-18: gamma UI,
help, scene, feed-connection detail/schematic, and reporting rows. GM5
completed 2026-12-18: bounded gamma optimizer descriptor, constraints,
fixed-segmentation enforcement, UI policy gating, and deterministic/solver QA.
GM6 completed 2026-12-18: evidence recorded as **B** for the Cebik 28 MHz
published comparator and **C** for the product geometry/optimizer, validation
plan/evidence audit/user guide/domain model/roadmap/ADR cross-links updated,
and the offscreen EN/ES × light/dark × 125%/150% QA matrix and full gate
completed. The gamma-match track is closed. Schema remains 86, the default
solver remains `nec2c`, and no measured gamma reference or accuracy claim was
added.
