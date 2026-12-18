# ADR-0060 — Dual-polarization Yagi as a composed family

- **Status:** accepted and implemented 2026-12-01 (DP1 spike, DP2 first slice)
- **Date:** 2026-12-01
- **Related:** ADR-0023, ADR-0049, ADR-0054, `docs/AUTONOMOUS_BACKLOG.md` §DP1,
  [`../spikes/dp1-crossed-yagi-spike.md`](../spikes/dp1-crossed-yagi-spike.md)

## Context

ADR-0023 deferred dual and circular polarization until a two-port model exists.
The codebase now has the pieces needed for a bounded first slice:

- `AntennaModel` supports additional ideal sources with amplitude and phase;
- the NEC writer emits one `EX` per source and `SourceResult` reports per-source
  V/I/Z/P;
- `FarFieldPoint` carries `e_theta`/`e_phi`, axial ratio, tilt, and
  polarization, and `circular_metrics()` derives AR, sense, CP gain, and XPD;
- the N-port feed-network solver exists for DP3.

What is missing is the orthogonal geometry, a port/reference contract, a
practical feed, and a validated crossed-Yagi reference. A `dual_polarization`
flag on `YagiParameters` would still describe one feed and hide the second
driven element, its spacing, and its port semantics. That is not acceptable.

## Decision

Implement the dual-polarization Yagi as a **composed family** in DP2, not as a
flag on `YagiParameters`.

### Family shape

1. A new `DualPolarizationYagiParameters` (final name may change) holds one base
   `YagiParameters`, a longitudinal polarization spacing, a feed mode, and the
   ideal phase/amplitude values.
2. One element table is copied twice: horizontal (elements along y) and vertical
   (elements along z) on a shared boom axis. The copies must be identical for CP
   balance; do not maintain separate H and V element tables.
3. The two copies are separated by a symmetric longitudinal offset ±Δ/2 along
   the boom. Zero spacing is rejected. The default is **Δ = 0.025 λ** (5.1 cm at
   2 m); the allowed range is **0.01–0.10 λ** (2.0–20.7 cm at 2 m). The upper
   bound keeps the pair a crossed boom rather than two separated antennas. The
   spacing is a user-visible construction approximation and adds Δ to the boom
   envelope.
4. One shared mast and optional guy set are built once, behind the rear-most
   copy. Do not copy a mast per polarization.
5. The boom is a construction axis only. A conductive boom, element mounts, and
   bonding are not modeled in DP2; DP5 owns them.

### Modes and ports

- Modes are topology, not optimizer variables: **H**, **V**, **RHCP**, **LHCP**,
  and a **custom** ideal amplitude/phase mode. The base Yagi's polarization
  selects the primary copy where possible; the UI labels which port is primary.
- H and V modes keep the other copy present as an **open** parasitic element.
  A 50 Ω terminated-port option is not in DP2. The spike measures a less than
  0.05 Ω active-port change between open and 50 Ω termination at 2–10 cm, which
  does not justify a new UI mode yet.
- CP is an ideal forced excitation. Source 1 is the horizontal driven element;
  source 2 is the vertical driven element. The phase is source 2 relative to
  source 1. For the tested +x forward axis, +90° reports LHCP and -90° reports
  RHCP; reversing the boom flips the observed sense. The UI ties RHCP/LHCP to
  the declared forward axis and says so.
- The reported SWR in DP2 is the **primary antenna port** (H by default), not a
  hybrid input. Realized gain uses the primary-port mismatch. The CP gain is a
  pattern metric from the forced excitation, not a system gain.
- The hybrid/quadrature input, isolated-port termination, two-port antenna
  extraction, input SWR, isolation, per-port powers, feed lines, and per-port
  matching are DP3. Until then, the CP system SWR is explicitly unavailable.
- The inactive port is open by default in H/V modes. The active-port SWR,
  per-port impedance, and total pattern are reported; the inactive port is not
  called a system input.

### Feed scope

DP2 uses straight driven elements only. Folded driven elements, the beta/hairpin
match, gamma matches, per-port transformer ratios, relays, terminated ports, a
second feed line, and per-port matching networks are out. Gamma remains out of
scope for dual-polarization Yagis: ADR-0060 is unchanged, and the conditional
single-Yagi, MoMWire-only experimental gamma option in
[ADR-0069](0069-yagi-gamma-match-evaluation.md) (track closed 2026-12-18)
does not add gamma to DP, stacked, or trap Yagis. DP3 adds the hybrid and feed
lines; a later bounded item can add per-port matching if needed.

### Optimizer and presentation

DP2 ships with an **unavailable** family optimizer descriptor. The current
optimizer has no axial-ratio or CP-gain objective, and optimizing the linear
base Yagi then presenting the result as CP would be misleading. DP4 adds the
CP-aware descriptor, axial-ratio/CP-gain objectives, and the axial-ratio-versus-
angle view.

### Evidence and schema

Evidence is **C** for the crossed geometry, spacing, feed, and CP metrics. The
base NBS/DL6WU Yagi evidence does not transfer to the crossed arrangement. No
published crossed-Yagi measurement or independent reference was used in DP1;
the spike is a self-consistency and starting-geometry study. DP5 or a dedicated
measurement item must close the validation gap before any accuracy claim.

The new family is additive. DP2 uses schema 75 or the next free version at
implementation time; do not reserve a version in code before the slice starts.
DP1 itself changes no production code and no schema. The single-Yagi gamma
decision in ADR-0069 (B published comparator, C product, no measured reference)
does not change the DP evidence, model, or tested scope.

## Alternatives considered

| Alternative | Reason for rejection |
|---|---|
| Add `dual_polarization` to `YagiParameters` | One feed hides the second port, spacing, and per-port results |
| Zero collocation | Coincident feeds and crossing element centers; the spike shows absorbing sources and negative resistance in CP |
| Vertical z-offset at 2–10 cm | It does not remove the element-plane crossing and turns the pair into an unintended stack (20–26 dBi) |
| Use 2 cm as the default | Best AR (0.53 dB) but only about 1.6 cm surface clearance at 4.34 mm radius; keep it as the minimum |
| Use 10 cm as the default | Worse AR (2.68 dB) and a larger boom/turning envelope |
| Separate H and V element tables | CP balance requires identical copies; two tables invite drift |
| Copy the mast per polarization | Duplicate structure and double-counted scattering |
| Report the hybrid input SWR in DP2 | No hybrid is modeled; the number would be invented |
| Add a terminated-port UI mode now | The measured active-port effect is below 0.05 Ω at the tested spacings |
| Add a CP optimizer in DP2 | The objective and presentation are DP4; a linear-Yagi optimum is not a CP optimum |

## Consequences

Positive:

- A user can explore H, V, and CP on one shared crossed boom with per-port
  results from the existing solver.
- The geometry, port, and sense conventions are explicit before UI or schema.
- DP3 can build the hybrid on a stable two-port geometry.

Costs and limitations:

- Evidence is C; CP gain, axial ratio, and isolation are descriptive until a
  measurement or published reference exists.
- The base Yagi is not matched: the primary SWR is about 9:1 at 2 m. This is not
  a CP system SWR and DP2 must label it.
- The conductive boom, mounts, mast interaction, feed network, relay, and
  terminated port remain unmodeled.
- The primary port is the only SWR reference; the CP system input is DP3.
- No optimizer, no axial-ratio chart, and no dual-band support in DP2.

## DP2 acceptance boundary

In DP2:

- the composed family, identical H/V copies, symmetric Δ = 0.025 λ default,
  0.01–0.10 λ range, shared boom axis and mast;
- H, V, RHCP, LHCP, and custom ideal modes with the port/sense contract above;
- both catalog routes, form, scene, design/construction reports, persistence,
  per-port Sources results, and real `nec2c` coverage;
- an explicit unavailable optimizer reason and visible limitation text.

Out of DP2:

- quadrature hybrid, relay, terminated inactive port, second feed line, per-port
  matching, conductive boom/mounts, CP optimizer, axial-ratio-versus-angle
  chart, dual-band, and measured validation.

## Implementation status

DP2 first slice implemented 2026-12-01 with schema 75:

- DP1 spike script, decks, results, and note under `spikes/dp1-crossed-yagi/`
  and `docs/spikes/dp1-crossed-yagi-spike.md`;
- `domain/antennas/dual_polarization_yagi.py`: composed family, H/V builders,
  inactive-port split, CP/custom sources, spacing/clearance validation;
- schema 75 payload, additive 74→75 migration, manifest/version support, and
  domain/payload round-trips;
- catalog entry and both routes, inline editor, dialog, main-window form stack,
  scene dimensions/notes, design summary, construction sheet/BOM, evidence
  registry, and the explicit optimizer-unavailable reason;
- real `nec2c` H-mode and LHCP coverage, plus domain, persistence, UI, layout,
  units, retranslate, scene, report, and optimizer tests.

DP3 has not started. The hybrid input, isolation, per-port powers, feed lines,
and CP system SWR remain unavailable.

## Amendment 2026-12-02 — DP3 hybrid and DP4 CP optimizer

DP3 is implemented with schema 76 (ADR-0061): branch-line quadrature feed,
internal isolated termination, two-port antenna Y, per-port feed lines and
matching, and CP system SWR. The H/V ideal modes are unchanged.

DP4's optimizer core is implemented. The family now registers a descriptor that
searches the base-Yagi element lengths/gaps/height, the H/V longitudinal
spacing, and the custom amplitude/phase; the feed mode and hybrid network are
topology and stay fixed. `MAX_CP_GAIN` and `MIN_AXIAL_RATIO` join the standard
objectives, and their metrics come from the stored far field through the
existing `circular_metrics`. Apply Best is routed through the dual-polarization
UI adapter. The CP objectives are model-relative and descriptive; no satellite
or absolute CP-gain claim is made. The axial-ratio-versus-angle view and CP-gain
overlay are implemented in the Pattern tab. DP4 is complete.
