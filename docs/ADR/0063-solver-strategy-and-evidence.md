# ADR-0063 — Optional high-fidelity solver strategy and evidence contract

- **Status:** Accepted
- **Date:** 2026-12-07
- **Deciders:** Fernando Sclavo, development
- **Phase:** MW1 (optional high-fidelity solver track)
- **Related:** [ADR-0001](0001-solver-selection.md),
  [`spikes/momwire-solver-evaluation.md`](../spikes/momwire-solver-evaluation.md)

## Context

`nec2c` is the production solver and the reference for every existing numerical
test. The 2026-12-01 evaluation found that MoMWire 0.100.0 can consume the same
NEC-2 decks, reuses the existing parser/normalizer, and is numerically
consistent with published references and with `nec2c` on free-space and
finite-ground cases. That evidence is **B**: it is a published-model and
cross-engine comparison, not a measurement.

The evaluation also found two properties that shape the policy:

- the basis changes the answer (`bs2`/`sg` differ from the NEC-2-compatible
  `sinusoidal` basis), so the basis is part of the solver identity;
- the current drop-in configures a process-global engine, and mixed-basis
  parallel tasks produced wrong-basis results, so basis isolation is a hard
  engineering constraint.

The owner approved a gated evaluation, not a wholesale migration. This ADR fixes
the policy before any adapter code is written.

## Decision

### 1. Default and opt-in solver

- `nec2c` remains the default and the only solver used without an explicit
  user choice.
- MoMWire is an **opt-in experimental** solver.
- The preference is **application-level**, never per antenna, family, design,
  or run.
- Selecting MoMWire is explicit. A failed MoMWire run never retries silently
  with `nec2c`; the user sees the failure and may switch deliberately.

### 2. Solver identity in results and reports

Every result records, and reports expose:

- solver name and version;
- engine/accelerator and platform when the adapter knows it;
- numerical basis (`bs2`, `sg`, or `sinusoidal`) for MoMWire;
- the fact that the solver was experimental at run time.

A run made with one solver is never presented as if it were made with another.
Persisted runs keep their solver identity. CSV, HTML/PDF, and comparison views
include the solver label when more than one solver exists in the project.

### 3. Capability gating per model and spec

- Capability checks are per canonical model and `SimulationSpec`, not per
  family name.
- The adapter reuses the existing capabilities and the NEC deck path. If a
  model or spec uses an unsupported feature, the solver is unavailable or the
  run fails with an explicit diagnostic.
- There is no silent fallback, no partial deck, and no "try the other solver"
  behavior inside a run.

### 4. No solver mixing inside one operation

- One simulation, band batch, optimization, comparison, or report uses one
  solver and one basis.
- Switching the application-level solver invalidates cross-solver comparisons;
  the UI must state this and require a new comparison.
- Results from different solvers may be shown side by side only as an explicit
  comparison, each labeled with its solver and basis.
- A project may contain runs from different solvers over time; it must not
  merge them into one unlabeled aggregate.

### 5. Basis and process isolation

- MoMWire pins one basis per process/worker. The candidate is `bs2`.
- If a future adapter supports multiple bases, it serializes them or isolates
  them in separate processes; it must never share a process-global mixed-basis
  configuration.
- Parallel optimizer/batch workers must not share a mutable solver engine.

### 6. Evidence and naming

- Evidence stays **B** while MW3 is waived (2026-12-07; see amendment 11),
  or until it measures at least one ground case and one gamma/close-spaced
  case. The UI and reports say **"MoMWire (experimental)"**.
- "High accuracy", "validated", or equivalent claims are prohibited before
  MW3 and MW7.
- Numerical differences are reported as model-relative; no absolute accuracy or
  measurement claim is implied by cross-engine agreement.

### 7. Packaging, licensing, and availability

- MoMWire is an optional dependency/extra, never a mandatory install.
- MW5 must complete the license audit, wheel/accelerator coverage, and
  Linux/Windows/macOS packaging spike before MW6.
- If the optional dependency is unavailable on a platform, the option is
  disabled with an explicit reason. No automatic download at runtime.

### 8. Kill criteria

The track closes as a development-only cross-engine evaluation, and MoMWire
stays out of production, if any of these fail:

- MW2 cross-engine tolerances or feature coverage;
- MW4 lifecycle, cancellation, timeout, concurrency, or Windows behavior;
- MW5 packaging, licensing, or CI feasibility;
- MW3 measured evidence, which prevents any high-accuracy promotion even if the
  engineering spikes pass. In that case MoMWire remains experimental and
  unlabelled for accuracy.

### 9. Promotion gate

MW7 decides promotion only after MW3, MW6, and a report/UX review. Promotion
requires measured evidence, stable parallel optimizer behavior, a performance
budget, and an explicit release note. The experimental release review depends
on MW6 alone; promotion remains unavailable while MW3 is waived (amendment 11).
It is a separate decision from this ADR.

### 10. Amendment 2026-12-07 — MW4 lifecycle

MW4 measured four lifecycle designs on Linux x86_64 with MoMWire 0.100.0. The
**resident `momwire-nec2c-bs2` process per worker** is selected for batch and
optimizer paths: one pinned basis per process, `NX` framing, process
termination for timeout/cancel, restart after a crash, and a pool of workers
for parallel optimization. Startup is paid once (about 0.37 s), then a light
deck solves in 4–7 ms; four workers handled 16 decks in 0.63 s.

Subprocess per run remains the single-run fallback (0.42 s per deck). The
in-process drop-in with a global lock is test-only: it serializes solves, a
crash takes down the application, and mixed-basis tasks reproduced wrong-basis
results (1/320 and 3/640 in dedicated runs). The direct solver API is not used
in MW6: it is private and returns impedance only.

Windows console hiding and crash behavior remain to be verified on a Windows
runner before MW6 enables the extra. Evidence stays B; this amendment does not
change the default solver or any numerical result. See
[`MW4_LIFECYCLE.md`](../MW4_LIFECYCLE.md).

### 11. Amendment 2026-12-07 — MW3 waived; experimental-only continuation

No traceable measurement is available and none is planned. MW3 is waived; the
project will not claim "high accuracy" or promote MoMWire to a validated mode.
MoMWire remains opt-in, evidence B, and labeled **"MoMWire (experimental)"**
indefinitely.

MW6 may implement the optional experimental adapter. MW7 reviews it as an
experimental release and may keep it experimental, keep it as a validation tool,
or close the track. The promotion branch of MW7 remains unavailable until a
reopened MW3 produces a traceable measurement; it is not a blocker for the
experimental path. All other constraints remain: no default change, no solver
mixing, no silent fallback, per-model/spec capability gating, and explicit
limitations. If a measurement appears later, reopen MW3 and the promotion
branch.

### 12. Amendment 2026-12-07 — MW7 experimental release decision

MW7 reviewed the MW2 cross-engine matrix, the MW4 lifecycle, the MW5 packaging
audit, and the MW6 adapter. The default `nec2c` path is unchanged; the complete
MW2 matrix works through the optional adapter; cancellation, timeout, restart,
schema 77 metadata, reports/UX, and the optional packaging are acceptable on
Linux. Windows console verification remains pending.

The decision is to **keep MoMWire experimental and make the optional adapter
eligible for the next release**, clearly labeled and opt-in. There is no default
change, no per-antenna preference, no solver mixing, no silent fallback, no
promotion, and no accuracy claim. The promotion branch remains unavailable
until a traceable measurement reopens MW3. MW8 is the next maintenance step.
See [`MW7_EXPERIMENTAL_REVIEW.md`](../MW7_EXPERIMENTAL_REVIEW.md).

### 13. Amendment 2026-12-07 — MW8 dependency policy

The optional `solvers` extra is `momwire>=0.100.0,<0.200` on **Python 3.12+**;
the lock pins 0.102.0. Python 3.11 is excluded because both 0.100.0 and 0.102.0
fail to import there; a 3.11 application can still use an external 3.12 worker
through `ANTENNADESK_MOMWIRE`. Dependabot keeps `momwire` in a separate review
group and never auto-merges. Every update must pass the MW2 matrix with
`--fail-on-failures`, the adapter smoke, the Linux/Windows advisory CI jobs, and
the packaging/license checks. A failed update is pinned back; the default
`nec2c` path and the no-fallback rule are unchanged. The full procedure is in
[`MW8_DEPENDENCY_POLICY.md`](../MW8_DEPENDENCY_POLICY.md).

## Consequences

### Positive

- The default path stays unchanged and trustworthy.
- Solver identity and basis are never hidden.
- Unsupported features fail visibly instead of silently changing engines.
- The gated track can stop cheaply if packaging or measured evidence fails.

### Negative

- An optional dependency, packaging matrix, and license audit remain.
- The UI needs explicit solver labels and cross-solver comparison warnings.
- MoMWire remains experimental for longer than a pure cross-engine comparison
  would require.

### Neutral

- The canonical model, NEC deck writer, parser, normalizer, and project schema
  stay unchanged by MW1.
- Gamma equivalent-network work is separate from this track.

## Alternatives considered

| Alternative | Reason for rejection |
|---|---|
| Switch the default solver to MoMWire | No measured evidence and unproven packaging/concurrency |
| Per-antenna solver preference | Multiplies the result identity matrix and invites silent mixing |
| Silent fallback to `nec2c` | Hides solver failure and corrupts comparisons |
| Present cross-engine agreement as accuracy | Evidence B is consistency, not measurement |
| Add MoMWire as a mandatory dependency now | License, wheel, accelerator, and platform audit not done |

## Follow-up

- MW2: dev-only cross-engine harness with explicit tolerances.
- MW3: waived 2026-12-07; blocks any accuracy claim and promotion until
  reopened by a traceable measurement.
- MW4: process lifecycle and concurrency spike.
- MW5: packaging, licensing, and CI spike.
- MW6–MW8: optional experimental MVP, experimental release review, and
  maintenance; promotion only after a reopened MW3.
