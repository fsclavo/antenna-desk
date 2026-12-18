# GM1 — Yagi gamma-match spike and decision gate

- **Date:** 2026-12-17
- **Status:** complete; [ADR-0069](../ADR/0069-yagi-gamma-match-evaluation.md)
  records decision **A**: MoMWire-only experimental full-wave gamma.
- **Question:** is a first-class full-wave Yagi gamma match viable, which
  solver policy should govern it, and what geometry, segmentation, evidence,
  and product-path changes are required?
- **No production code, schema, dependency, or numerical reference changed in
  GM1.**

## Method

- The base 28 MHz two-element Cebik Yagi is built through the real
  `YagiParameters.to_antenna()` path: reflector `211.9 in`, driven element
  `190.7 in`, spacing `50.58 in`, element radius `0.25 in` (`0.5 in`
  diameter), copper, free space, driven index 1. The real builder emits
  `element-1` (reflector) and `element-2` (driven element), with the feed at
  `element-2` offset `2.42189 m`.
- A spike-only gamma builder mirrors the future GM2 topology around those
  canonical base wires: split the driven element at its center and at the rod
  tap, add the `0.375 in` diameter gamma rod `4 in` from the driven element
  and `18.47 in` long, add the center and far connectors, place the primary
  feed on `gamma-connector-center` at `2 in` (`0.0508 m`), and add a series
  capacitor on the same wire and offset. The baseline uses the published
  NEC-4 variant capacitance `37.15 pF`; the MININEC variant uses `38.32 pF`.
- Engines: `nec2c 1.3.3` and MoMWire `0.102.0` fixed to `bs2` through the
  real `Nec2cSolver` and `MoMWireSolver` adapters. Both engines consumed the
  same NEC decks from `write_nec2_input`; outputs passed through
  `parse_nec2_output` and `normalize_nec2_result`.
- Pattern grid: 181 theta points from 0° to 180° (1° step) x 73 phi points
  from 0° to 360° (5° step), 13,213 points per run. Maximum gain is reported
  on the physical upper hemisphere (`theta <= 90°`); the pattern peak is
  reported with `theta = 90°` as horizon, so `takeoff_deg = 90 - theta`.
  Average gain test (AGT) is the full-sphere sine-weighted average.
- Tolerance: the existing gamma cross-engine tolerance of **5 Ω per
  impedance component, 0.3 dB gain, and 0.05 AGT**. The engines are never
  averaged and no split is hidden.
- Matrix: 18 cases — a Cebik baseline, connector 1/3/5-segment sweep, driver
  10/20/40/100/200-segment sweep, rod 10/20/40-segment sweep, a combined fine
  case (connector 5, driver 200, rod 40, reflector 200), and an eight-case
  (plus baseline) rod-length/capacitance sensitivity grid around Cebik
  (`17.47`, `18.47`, `19.47 in` x `35.00`, `37.15`, `38.32 pF`).
- Determinism: every deck was run twice per engine and compared on R/X, gain,
  takeoff, AGT, and a SHA-256 digest of all far-field pattern rows. All 18
  cases were deterministic; there were no run refusals. Runtime is the
  steady-state wall time after one warm-up run on this host with one
  MoMWire worker, recorded for completeness and not as a performance
  benchmark.
- Script and raw results:
  [`spikes/gamma-match/run_spike.py`](../../spikes/gamma-match/run_spike.py),
  [`spikes/gamma-match/results.json`](../../spikes/gamma-match/results.json),
  [`spikes/gamma-match/results.md`](../../spikes/gamma-match/results.md).

## Canonical gamma model and product-path checks

The baseline canonical model contains these wire IDs, derived from the real
`YagiParameters.to_antenna()` reflector and driven element:

| Role | Canonical wire ID | Geometry / electrical detail |
|---|---|---|
| Reflector | `element-1` | x = 0, y = ±2.69113 m, radius 0.00635 m |
| Driven element, left | `element-2-left` | x = 1.284732 m, y = −2.42189 to 0 m |
| Driven element, center-to-tap | `element-2-gamma-inner` | x = 1.284732 m, y = 0 to 0.469138 m |
| Driven element, tap-to-tip | `element-2-gamma-outer` | x = 1.284732 m, y = 0.469138 to 2.42189 m |
| Gamma rod | `gamma-rod` | x = 1.386332 m, y = 0 to 0.469138 m, radius 0.0047625 m |
| Center connector | `gamma-connector-center` | (1.284732, 0, 0) to (1.386332, 0, 0) m, radius 0.00635 m |
| Far connector short | `gamma-connector-far` | (1.284732, 0.469138, 0) to (1.386332, 0.469138, 0) m |

- Feed: `gamma-connector-center` at offset `0.0508 m` (the middle of the
  connector). Load: series capacitor `gamma-capacitor` on
  `gamma-connector-center` at offset `0.0508 m`, capacitance `37.15 pF`.
- Baseline segmentation overrides:
  `element-1=100`, `element-2-left=50`, `element-2-gamma-inner=10`,
  `element-2-gamma-outer=40`, `gamma-rod=10`,
  `gamma-connector-center=3`, `gamma-connector-far=3`.
  The connector is three segments, so the source and load land on local
  segment 2 / global segment 212; both reference the same segment. The deck
  emits `EX 0 6 2 0 1.0` and
  `LD 0 6 2 2 0.000000000 0.000000000 0.000000000037`.
- Product path accepted the model in both adapters: `SimulationSpec`
  segmentation produced the expected layout, `parse_nec2_output` and
  `normalize_nec2_result` returned `completed` with the primary source on
  `gamma-connector-center` at `0.0508 m`, source tag 6 / segment 212, and a
  power budget. The series `LD` capacitor was accepted by `nec2c` and
  MoMWire.
- Segmentation warnings: the baseline emits five
  `segmentation.radius_ratio_low` warnings (`element-2-left` 7.6,
  `element-2-gamma-inner` 7.4, `element-2-gamma-outer` 7.7, both connectors
  5.3). The adapters accepted the deck; GM4/GM5 must surface or explicitly
  resolve these rather than hiding them.
- **Quality-resolution gap:** `resolve_model_quality` rewrites the explicit
  overrides because it applies the thin-wire radius-ratio heuristic even to
  explicit `wire_segments`: with 3 requested connector segments it changes the
  connector center/far to 1 segment and the driver split to 47/9/38; with 5
  requested it also changes to 1. The current UI/optimizer paths therefore
  cannot preserve the gamma segmentation contract until GM2/GM4 fixes this
  explicitly.
- **Reports:** a generic custom-wire project wrapping the same canonical wires,
  feed, and series load rendered a design summary and construction sheet
  containing the feed wire (`gamma-connector-center`) and capacitor value
  (`37.15 pF`). The feed connection was classified `Not classified` because
  `FeedTopology.GAMMA` does not exist yet; Yagi-specific summary/construction
  builders have no gamma rows yet. GM3 owns the family report rows and
  `FeedTopology.GAMMA`.
- **Optimizer:** the base two-element `YagiParameters` has an available
  `yagi` optimizer descriptor, but the public Yagi model has no gamma match
  type (`YagiMatchType` is only `none`/`beta_hairpin`) and the descriptor has
  no gamma variables or segmentation policy. GM5 must add bounded variables
  and constraints or an explicit unavailable reason; it must not optimize
  beta/hairpin fields as gamma.
- **Capability flags:** `MOMWIRE_CAPABILITIES.supports_loads` is true while
  `NEC2C_CAPABILITIES.supports_loads` is false, even though both engines
  accepted the series `LD` capacitor and the current solver path does not
  consult that flag. GM4 must resolve this rather than building the gamma gate
  on the stale flag.

## Convergence and segmentation results

All rows below use the baseline Cebik geometry (`18.47 in` rod, `37.15 pF`)
unless noted. Values are raw per-engine results; no averaging was performed.
`Within gamma tolerance` requires all of 5 Ω per R/X component, 0.3 dB gain,
and 0.05 AGT.

| Case | Segments driver/rod/refl/conn | nec2c Z Ω | MoMWire Z Ω | Gain nec/MoM dBi | AGT nec/MoM | |ΔR| / |ΔX| Ω | Within γ tolerance |
|---|---|---:|---:|---:|---:|---:|---|
| `connector-1seg` | 100/10/100/1 | 54.88+6.09j | 49.02−3.04j | 5.75 / 6.23 | 0.9234 / 1.0277 | 5.87 / 9.13 | no |
| `cebik-nec4-3seg-driver100-rod10` | 100/10/100/3 | 55.56−4.75j | 49.48−2.39j | 5.79 / 6.23 | 0.9336 / 1.0278 | 6.07 / 2.36 | no |
| `connector-5seg` | 100/10/100/5 | 57.14−4.18j | 49.82−1.94j | 5.73 / 6.23 | 0.9205 / 1.0278 | 7.32 / 2.24 | no |
| `driver-10seg` | 10/10/100/3 | 103.75+62.86j | 45.84−1.37j | 4.76 / 6.16 | 0.7366 / 1.0059 | 57.91 / 64.23 | no |
| `driver-20seg` | 20/10/100/3 | 78.41+34.53j | 47.31−1.67j | 4.58 / 6.21 | 0.7066 / 1.0218 | 31.10 / 36.20 | no |
| `driver-40seg` | 40/10/100/3 | 64.04+12.31j | 48.35−2.00j | 5.08 / 6.22 | 0.7917 / 1.0263 | 15.70 / 14.31 | no |
| `driver-200seg` | 200/10/100/3 | 53.66−8.62j | 50.26−2.68j | 6.01 / 6.23 | 0.9822 / 1.0280 | 3.40 / 5.94 | no |
| `rod-20seg` | 100/20/100/3 | 55.16−4.94j | 49.48−2.39j | 5.82 / 6.23 | 0.9394 / 1.0278 | 5.68 / 2.55 | no |
| `rod-40seg` | 100/40/100/3 | 54.80−3.20j | 48.93−1.88j | 5.84 / 6.24 | 0.9430 / 1.0278 | 5.87 / 1.32 | no |
| `fine-5seg-driver200-rod40-refl200` | 200/40/200/5 | 54.91−5.21j | 49.72−1.89j | 5.94 / 6.23 | 0.9669 / 1.0280 | 5.19 / 3.32 | no |

Observations:

- **No case passes the gamma cross-engine tolerance.** The closest impedance
  result is `driver-200seg` (3.40 Ω R, 5.94 Ω X), but X still exceeds 5 Ω; the
  fine case improves R/X to 5.19 / 3.32 Ω but AGT deltas remain 0.061 and R
  exceeds 5 Ω. The gain delta is at best 0.22 dB, while AGT delta is at best
  0.046 (both at `driver-200seg`).
- **The method split is the dominant effect.** At the baseline, `nec2c`
  reproduces Cebik NEC-4 (55.30 − 0.06j Ω, 5.80 dBi, AGT 0.902) and MoMWire
  reproduces the published corrected-MININEC comparator (50.04 + 0.07j Ω,
  6.25 dBi, AGT 1.0005). With the published MININEC capacitance `38.32 pF`,
  MoMWire gives 49.48 + 1.65j Ω (0.56 Ω / 1.58 Ω from the comparator);
  `nec2c` at `38.32 pF` gives 55.56 − 0.71j Ω (0.26 Ω / 0.65 Ω from NEC-4).
- **MoMWire convergence is materially tighter.** Across connector 1/3/5 its R
  spread is 0.80 Ω and X spread 1.10 Ω; across driver 10..200 its R moves
  45.84 → 50.26 Ω and AGT 1.0059 → 1.0280, while `nec2c` R moves 103.75 →
  53.66 Ω and X 62.86 → −8.62 Ω. Across rod 10/20/40, MoMWire R spread is
  0.55 Ω and X spread 0.51 Ω. The 100→200 driver refinement still moves
  MoMWire by 0.78 Ω R / 0.29 Ω X and AGT 0.0002; `nec2c` moves 1.90 Ω R /
  3.87 Ω X and AGT 0.0486.
- **Pattern and runtime:** all cases used 13,213 pattern points. The baseline
  pattern peak is `theta=90°` (horizon), `phi=0°`, max gain 5.79 dBi (`nec2c`)
  / 6.23 dBi (MoMWire), front-to-back 11.18 dB (`nec2c`) / 11.19 dB
  (MoMWire), with SHA-256 digests `cda1c98d…` and `2c961855…` respectively.
  Per-case pattern summaries, peak theta/phi, front-to-back, digests, and
  runtime are recorded in `results.json`. Steady-state wall runtimes on this
  host ranged 0.254–0.635 s (`nec2c`) and 0.267–1.780 s (MoMWire). All
  repeated runs matched; no engine refused a deck.

## Geometry sensitivity results

The baseline geometry/capacitance is the `18.47 in / 37.15 pF` row already in
the segmentation table. The remaining grid is below. Gain and AGT are constant
to the printed precision across capacitance at a fixed rod length; all rows
again fail the cross-engine tolerance (R difference 3.96–6.07 Ω, gain
difference 0.44 dB, AGT difference 0.094–0.095, X difference 2.36–2.89 Ω).

| Rod length | Capacitance | nec2c Z Ω | MoMWire Z Ω | Gain nec/MoM dBi | AGT nec/MoM | |ΔR| / |ΔX| Ω |
|---:|---:|---:|---:|---:|---:|---:|
| 17.47 in | 35.00 pF | 47.08−24.25j | 43.12−21.37j | 5.79 / 6.23 | 0.9334 / 1.0277 | 3.96 / 2.89 |
| 17.47 in | 37.15 pF | 47.08−15.47j | 43.12−12.59j | 5.79 / 6.23 | 0.9334 / 1.0277 | 3.96 / 2.89 |
| 17.47 in | 38.32 pF | 47.08−11.43j | 43.12−8.54j | 5.79 / 6.23 | 0.9334 / 1.0277 | 3.96 / 2.89 |
| 18.47 in | 35.00 pF | 55.56−13.53j | 49.48−11.17j | 5.79 / 6.23 | 0.9336 / 1.0278 | 6.07 / 2.36 |
| 18.47 in | 38.32 pF | 55.56−0.71j | 49.48+1.65j | 5.79 / 6.23 | 0.9336 / 1.0278 | 6.07 / 2.36 |
| 19.47 in | 35.00 pF | 62.29−3.53j | 56.54−0.66j | 5.79 / 6.23 | 0.9324 / 1.0279 | 5.75 / 2.87 |
| 19.47 in | 37.15 pF | 62.29+5.25j | 56.54+8.12j | 5.79 / 6.23 | 0.9324 / 1.0279 | 5.75 / 2.87 |
| 19.47 in | 38.32 pF | 62.29+9.29j | 56.54+12.16j | 5.79 / 6.23 | 0.9324 / 1.0279 | 5.75 / 2.87 |

The series capacitor tunes reactance strongly (roughly 12–15 Ω across
`35.00–38.32 pF`) while the rod length moves the resistance branch; neither
adjustment closes the engine split.

## Decision and follow-up

- **Decision A:** full-wave gamma may be implemented only as an explicitly
  experimental **MoMWire-only** option behind an explicit capability gate; the
  equivalent L/Pi/T network and `nec2c` default path remain unchanged. The
  rationale, rejected options, geometry/feed topology, segmentation contract,
  UI wording, evidence B/C level, ADR-0036 amendment, and DP/stacked/trap
  exclusion are recorded in
  [ADR-0069](../ADR/0069-yagi-gamma-match-evaluation.md).
- **GM2–GM6 were not started at GM1 close.** They subsequently completed and
  the gamma-match track closed 2026-12-18 with evidence B/C, no measured gamma
  reference, and the equivalent network as the product path. No schema version
  was reserved and no production code changed in GM1.
- **Concrete work exposed for later slices:** preserve explicit gamma
  segmentation through model-quality resolution (GM2/GM4), fix the loader
  capability-flag inconsistency before gating (GM4), and add gamma rows,
  `FeedTopology.GAMMA`, and the experimental limitation to reports/help
  (GM3), plus bounded optimizer variables or an explicit unavailable reason
  (GM5). All were completed in GM2–GM6; see
  [ADR-0069](../ADR/0069-yagi-gamma-match-evaluation.md) and
  [EVIDENCE_AUDIT.md](../EVIDENCE_AUDIT.md#yagi-gamma-match-evidence-gm1gm6-closed-2026-12-18).

## Limitations

- Single published-model comparator in free space; no measured gamma
  reference, no ground, boom, coax shield, balun, connector plate, shorting
  bar, or capacitor ESR. Evidence remains B/C; no level A or "high accuracy"
  claim is possible.
- Only the Cebik 28 MHz geometry and local rod-length/capacitance/segmentation
  perturbations were exercised; no DP, stacked, or trap Yagi was evaluated.
- Runtime figures are single-host steady-state observations, not a benchmark
  or performance commitment.
- The spike used a spike-only builder around the real
  `YagiParameters.to_antenna()` base wires because production `YagiParameters`
  has no gamma match type yet. GM2 must implement and test the canonical
  domain builder before any UI or schema release.

## Reproduction

```bash
NEC2C=spikes/phase0/build/nec2c \
MOMWIRE=.venv/bin/momwire-nec2c-bs2 \
  uv run python spikes/gamma-match/run_spike.py
```

The script exits non-zero if a repeated run is non-deterministic or a solver
run fails; it rewrites `results.json` and `results.md` next to the script.
