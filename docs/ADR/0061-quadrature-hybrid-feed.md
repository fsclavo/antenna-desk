# ADR-0061 — Quadrature hybrid feed for the dual-polarization Yagi

- **Status:** accepted 2026-12-01; phases 1–4 (branch-line network, two-port
  antenna/Y/pattern, schema/UI/report integration, and deterministic tolerance
  corners) implemented
- **Date:** 2026-12-01
- **Related:** ADR-0054, ADR-0060,
  [`../AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §DP3

## Context

DP2 exposes the crossed Yagi with ideal sources only. In CP modes the two ideal
sources are driven with equal amplitude and a 90° phase, so the pattern and CP
metrics are meaningful, but the reported SWR is still the **primary antenna
port**. That is not a CP system input: a real crossed Yagi is fed through a
quadrature hybrid, and the hybrid input sees the combined two-port antenna
impedance, not the H port alone. DP2 also cannot report isolation, per-port
powers, or a feed-network loss for the CP system.

The N-port feed-network solver from ADR-0054 already provides the required
machinery:

- an antenna short-circuit admittance matrix extracted by NEC at named ports;
- a pure-Python nodal solver with series, shunt, transmission-line, and
  two-port matching branches;
- per-port powers, input impedance, and network loss;
- a bounded, tested Wilkinson divider implementation.

DP3 adds a bounded quadrature hybrid between the input and the two antenna
ports. It must make the CP system SWR, isolation, and per-port powers real
without inventing measured hybrid data. The H/V independent modes must keep
working exactly as in DP2.

## Decision

Use a **branch-line quadrature hybrid** built from four ideal quarter-wave
transmission-line sections, solved by the existing N-port solver. Do not use a
black-box ideal S-parameter block for DP3.

### Topology and port numbering

The hybrid has three external ports plus one internal node:

| Port | Role |
|---|---|
| `input` | transmitter input |
| `h` | horizontal output, coupled arm; default LHCP mapping |
| `v` | vertical output, through arm; default LHCP mapping |
| `isolated` | internal node terminated in the reference impedance |

The branch-line is the standard four-arm network:

- series arms **input–v** and **isolated–h** are quarter-wave lines of
  `Z0 / sqrt(2)`;
- shunt arms **input–isolated** and **h–v** are quarter-wave lines of `Z0`;
- the isolated node has a shunt `Z0` termination to the common reference.

The network is solved at the hybrid design frequency `f0`, with the quarter-wave
lengths evaluated at `f0`. It is narrowband: the solver evaluates the network
at every requested frequency, but the ADR makes no broadband, coupled-line, or
multi-section guarantee. The UI must show `f0` and the frequency-sweep
limitation, as the Wilkinson mode does.

The output naming is chosen so that, for the tested +x forward axis, `v`
(through) leads `h` (coupled) by 90°. That matches the DP2 convention where the
vertical source at +90° reports LHCP. The exact sign is locked by the real NEC
CP regression; the other sense is obtained by swapping the two output
connections, not by adding a scalar phase correction. The UI labels the
selected sense and the reference port.

### Two-port antenna extraction

DP2's H/V mode splits the inactive driven element to model an open port. A
hybrid needs **both** antenna ports present and connected. DP3 therefore adds a
two-port antenna builder:

- both driven elements remain continuous;
- both have a source/port location at the center;
- the model has two external ports independent of the display mode;
- `extract_antenna_y_matrices()` is called with both port locations.

The existing center-source approximation is used, as in every Yagi and in
DP2. H/V modes keep the DP2 split-open builder; the hybrid mode uses the
two-port builder. The two models are not interchanged silently, and the report
labels which one produced the result.

The solved port voltages are applied back to the two-port model as ideal
sources to reconstruct the pattern. The feed network's isolated port is
internal; it is not an external connector.

### Feed specification

Add a DP3 feed mode to the dual-polarization family, for example
`DualPolarizationFeedMode.IDEAL` and `BRANCH_LINE_HYBRID`. The ideal mode stays
the default and preserves DP2. The hybrid mode is valid only for RHCP/LHCP;
H/V modes use the ideal direct source, and Custom remains ideal.

The hybrid feed stores:

- hybrid design frequency `f0`;
- reference impedance and branch matched loss;
- deterministic branch-length and branch-impedance error inputs for tolerance
  studies (not direct phase/amplitude sliders);
- two internal feed-line lengths, `Z0`, velocity factor, and matched loss;
- one optional L/Pi/T matching network per antenna port;
- one optional ideal transformer ratio per antenna port;
- a reference to the existing project-level feed line, which remains the
  external line from the transmitter to the hybrid input.

The two internal lines run from the hybrid outputs to the antenna ports.
Matching networks and transformer ratios are at the antenna end. The project
feed line is not reused as a hidden second-port line.

### Results and reference ports

The hybrid input is the primary network reference:

- input impedance and SWR are the hybrid input values;
- per-port H/V powers and impedances are the solved port distribution;
- **hybrid isolation** is the ratio of input power to the power in the isolated
  termination; it is not H/V output coupling;
- feed-line and branch losses are reported separately and included in the
  power balance;
- the CP pattern, axial ratio, sense, CP gain, and XPD come from the
  reconstructed far field with the solved port voltages;
- the primary reference port (hybrid input, H, V, or the existing project
  reference) is visible in results and reports.

H/V independent modes keep the DP2 semantics: active port is the SWR
reference, inactive port is open, no hybrid is present. The hybrid mode must
not change the H/V results.

### Loss and error model

- Use matched branch loss for the hybrid arms and matched line loss for the two
  internal feed lines. Do not add a scalar "isolation loss" or a post-processing
  return-loss correction.
- Isolation is a solved network result. At `f0` an ideal branch-line has
  infinite directivity; finite isolation comes from the actual branch
  imperfections and the terminated-port impedance, not from a user-entered
  scalar.
- Phase/amplitude error is studied with deterministic branch-length and
  branch-impedance error corners. The solved S-matrix shows the resulting
  imbalance. A measured hybrid black box and direct phase/amplitude sliders are
  out of scope.
- The isolated termination is an internal `Z0` load. A relay, switched
  termination, or measured load is not modeled.

### Schema and migration

DP3 uses schema **76** or the next free version at implementation time. The
payload is additive: a 75 project loads with the ideal feed mode and no hybrid
fields. The migration is metadata-only for existing designs.

## Alternatives considered

| Alternative | Reason for rejection |
|---|---|
| Keep primary-port SWR and label it "CP" | The number would be the wrong reference; DP3 exists to fix that |
| Ideal black-box hybrid with direct phase/amplitude/isolation sliders | Invents a component model and a scalar isolation; no physical network to solve or validate |
| Branch-line plus an ideal-hybrid mode in DP3 | Two hybrid models and two schemas in one slice; choose the physical branch-line first |
| Lumped LC quadrature network | A different physical topology with its own component tolerances; not the standard branch-line |
| Coupled-line broadband hybrid | Requires a coupled-line model and a measured/broadband reference; out of scope |
| Model the inactive port as an open split in the hybrid mode | The hybrid needs both antenna ports present; the split model is only for H/V independent mode |
| Scalar post-processing of isolation or mismatch loss | Does not re-solve antenna currents, mutual coupling, or the combined pattern |

## Consequences

Positive:

- CP system SWR, isolation, per-port powers, and feed losses become real
  network results.
- The branch-line is physical, reuses the N-port solver, and can be compared
  with standard equations and scikit-rf.
- H/V independent behavior remains unchanged.
- The hybrid design frequency and narrowband limitation are explicit.

Costs and limitations:

- The branch-line is narrowband; no broadband or measured-hybrid claim.
- The two-port extraction uses the center-source approximation and may differ
  slightly from the DP2 split-open H/V model.
- The hybrid, isolated termination, matching networks, and transformers are
  ideal; conductor/dielectric loss is only a matched-loss approximation.
- The relay, switched termination, and measured S-parameters are not modeled.
- Evidence remains C for the complete CP system; only the branch-line network
  has a standard equation reference.

## Validation plan

1. Build the branch-line S-matrix from the four quarter-wave lines and compare
   it with the standard branch-line equations at `f0` and with a
   development-only scikit-rf cross-check.
2. Verify the isolated-port termination, output phase relationship, and
   amplitude balance with an ideal network.
3. Extract a real two-port crossed-Yagi Y-matrix and solve the hybrid plus two
   feed lines; check input impedance, per-port powers, isolated-port power,
   power balance, and network loss.
4. Cross-check the solved input impedance and port powers against a NEC
   co-simulation of an equivalent 3-port transmission-line network.
5. Verify CP axial ratio and sense with an ideal lossless hybrid; verify that
   swapping the output connections flips the sense.
6. Perturb branch lengths and impedances deterministically and verify the
   expected phase/amplitude imbalance and isolation change.
7. Confirm H/V independent modes are unchanged.
8. Add a real `nec2c` regression, schema 75→76 migration, UI/help, design
   summary, construction-sheet rows, and a visible hybrid limitation.

## Out of scope

- Measured hybrid, relay, or terminated-port S-parameters.
- Broadband coupled-line hybrids and multi-section branch-line designs.
- A general arbitrary S-parameter block.
- Satellite link-budget analysis.
- A conductive boom or measured crossed-Yagi validation; those remain DP5.
- A CP optimizer; that remains DP4.

## Implementation status

Phase 1 is implemented 2026-12-01:

- `branch_line_hybrid()` in `domain/antennas/feed_network.py` builds the
  three-external-port network with an internal isolated `Z0` termination;
- the four quarter-wave arms use `Z0 / sqrt(2)` series and `Z0` shunt lines;
- port `v` (through) leads port `h` (coupled) by 90° for the default LHCP
  mapping;
- optional branch matched loss, velocity factor, length override, and isolated
  load are supported;
- tests cover the ideal S-matrix, the standard scikit-rf cross-check, matched
  and mismatched power balance, branch loss, the narrowband design-frequency
  behavior, and parameter validation.

Phase 2 is implemented 2026-12-02:

- `DualPolarizationYagiParameters.to_two_port_antenna()` keeps both driven
  elements continuous and exposes both center ports independent of the display
  mode;
- `application/hybrid_feed.py` extracts the 2×2 antenna Y with the existing
  `extract_antenna_y_matrices()`, solves `branch_line_hybrid()` through the
  N-port solver, and reconstructs the pattern from the solved H/V port
  voltages;
- the hybrid input impedance/SWR, per-port V/I/Z/P, total network loss
  (including isolated-termination dissipation), and the CP pattern, axial
  ratio, and sense are reported;
- real `nec2c` coverage cross-checks Y-matrix reciprocity, the circuit power
  balance, and a direct two-source NEC reconstruction of the same pattern.

Phase 3 is implemented 2026-12-02:

- `DualPolarizationFeed` stores the hybrid design frequency, system/line
  impedance, branch loss, two internal feed-line lengths and loss/velocity,
  per-port L/Pi/T matching and transformer ratios, and the isolated-load
  impedance; schema **76** migrates 75 projects with the ideal feed default;
- the branch-line builder now includes the two H/V port lines and per-port
  matching, and the N-port solver exposes internal node voltages and named
  branch-loss groups;
- the hybrid wrapper reports the hybrid input SWR, per-port V/I/Z/P, branch
  loss, feed-line loss, network loss, and input-to-isolated-termination
  isolation; the CP pattern is reconstructed from the solved port voltages;
- the dual-polarization editor exposes the ideal/hybrid excitation, the hybrid
  controls, port matching, and transformer ratios with EN/ES help; H/V modes
  remain ideal and unchanged;
- the design summary, construction sheet, result summary, CSV export, feed-chain
  dialog, and evidence limitation text expose the hybrid reference, isolation,
  and the branch-line/narrowband limitation.

Phase 4 is implemented 2026-12-02:

- `DualPolarizationFeed` stores symmetric branch-length and branch-impedance
  tolerance percentages; the editor exposes both and shows a compact worst-case
  summary;
- `branch_line_hybrid()` accepts per-arm length and impedance scales;
- `domain/antennas/branch_line_hybrid_tolerance.py` evaluates deterministic
  nominal, all-arm, per-arm, and combined corners at the design frequency and
  reports worst input return loss, isolation, amplitude imbalance, and phase
  error;
- the design summary and construction sheet list the tolerance inputs, corner
  count, and worst-case metrics;
- the analysis is bounded to the four hybrid arms; it excludes the port lines,
  matching networks, and transformers, and is not a Monte Carlo, broadband, or
  measured component model.

## Implementation phases

1. **Network slice:** branch-line builder, 3-port network with internal isolated
   termination, S-matrix and power tests.
2. **Antenna slice:** two-port model, Y-matrix extraction, pattern
   reconstruction, real NEC cross-check.
3. **UI/schema/report slice:** feed mode, schema 76, controls, help, summary,
   construction sheet, limitation text.
4. **Tolerance slice:** branch-length/impedance corners, phase/amplitude
   imbalance, isolation sweep, and reports.

## Risks

| Risk | Mitigation |
|---|---|
| Branch-line is narrowband | Require `f0`, show the sweep and limitation, keep measured/broadband out |
| Two-port extraction differs from DP2 H/V | Label the model; verify H/V modes are unchanged; compare the CP solve against NEC co-simulation |
| Sign/sense convention is ambiguous | Lock it with a real NEC CP test; swap output connections for the other sense |
| Isolation is confused with output coupling | Name hybrid isolation explicitly; report per-port powers separately |
| The N-port solver grows into a general circuit engine | Keep the branch-line bounded; add components only with tests and an ADR |
| Schema growth | Additive 75→76 migration with round-trip and 75-project tests |
| No measured hybrid | Evidence C; no component-accuracy claim; keep measured S-parameters out |
