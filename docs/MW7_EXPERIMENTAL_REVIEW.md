# MoMWire experimental release review (MW7)

**Date:** 2026-12-07

**Status:** complete; decision: keep experimental, eligible for release as an
optional labeled adapter. **Update 2026-12-08:** Windows runner/pool coverage
(MW8), the 0.16.2 accelerator bundle fix, and the owner's no-console
confirmation completed the pending Windows checks; see
[`MOMWIRE_ADAPTER.md`](MOMWIRE_ADAPTER.md) and
[`MOMWIRE_BUNDLE.md`](MOMWIRE_BUNDLE.md).
**Decision record:** [`ADR-0063`](ADR/0063-solver-strategy-and-evidence.md),
amendment 12

This review closes the evidence and release question for the optional MoMWire
adapter. It does **not** promote MoMWire, does not change the default solver,
and does not create an accuracy claim. MW3 is waived, so evidence remains
**B** and the product label stays **"MoMWire (experimental)"**.

## Inputs

- MW2: cross-engine benchmark, 12 cases, 10 pass, 2 known differences
  (`docs/SOLVER_CROSS_ENGINE.md`).
- MW4: process lifecycle, cancellation, timeout, crash recovery, and
  mixed-basis failure record (`docs/MW4_LIFECYCLE.md`).
- MW5: optional extra, MIT license, wheels, and size audit
  (`docs/MW5_PACKAGING.md`).
- MW6: adapter, application preference, schema 77 metadata, UI/help, and tests
  (`docs/MOMWIRE_ADAPTER.md`).
- MW3: waived 2026-12-07; no traceable measurement is available.

## Evidence audit

| Area | Result | Evidence |
|---|---|---|
| Default `nec2c` path | unchanged | full gate; default preference |
| Cross-engine matrix | 12 cases; 10 pass, 2 known | MW2 |
| Published references | NBS, Moxon, gamma per-engine range | MW2 |
| Measured accuracy | **not available** | MW3 waived |
| Lifecycle | resident worker; timeout/cancel/restart; crash contained | MW4, MW6 tests |
| Mixed-basis safety | one pinned basis per worker; race recorded and rejected | MW4 |
| Packaging/license | MIT; optional extra; wheels for Linux/Windows/macOS arm64 | MW5 |
| Metadata/schema | solver/basis/engine/version/experimental in schema 77 | MW6 |
| Reports/UX | experimental label, solver preference, no silent fallback | MW6 |
| Windows console | **verified 0.16.2** | MW6/MW8, `MOMWIRE_ADAPTER.md` |

## Review findings

- **Default path:** `nec2c` is still the default and the full project gate is
  green. Selecting MoMWire is explicit and application-level; a missing
  optional executable leaves no solver rather than silently falling back.
- **Optional path:** the complete MW2 matrix was run through the adapter and
  returned the same MoMWire values as the cross-engine harness. The adapter
  reuses the canonical deck writer, parser, and normalizer.
- **Failure behavior:** invalid models, missing executables, timeouts,
  cancellation, a closed solver, and a killed worker all produce visible
  diagnostics or a restart; unsupported features do not silently switch
  engines.
- **Reports/UX:** the status bar, results summary, report rows, comparison
  view, and NEC deck comment include the experimental identity. The preference
  is disabled when the optional console script is absent.
- **Performance:** startup is about 0.37 s, then 4–7 ms for a light deck in the
  MW4 probe; the adapter uses one serialized worker, so the optimizer gets
  correctness but not parallel speedup yet.
- **Maintenance:** the extra is opt-in, MIT, and covered by the MW5
  Dependabot/Renovate proposal. A MoMWire update must rerun MW2, the adapter
  tests, and packaging checks.
- **Windows:** the shared creation flags suppress a console window; the
  Windows advisory CI job runs the adapter smoke, cross-engine matrix, and
  parallel pool. The 0.16.2 frozen bundle fixed accelerator loading and was
  confirmed by the owner to show no console window; release smoke checks the
  installed worker's `--check-accelerator`. No Windows accuracy claim is made;
  timeout/crash-injection timing remains Linux-only.

## Decision

**Keep MoMWire experimental and make the optional adapter eligible for the
next release, clearly labeled and opt-in.**

- No default change.
- No per-antenna or per-family preference.
- No solver mixing or silent fallback.
- No "high accuracy" or "validated" claim.
- No promotion to a "high fidelity" mode.
- The promotion branch remains unavailable until a traceable measurement
  reopens MW3.
- MW8 (dependency maintenance and update automation) is the next step.

The kill criteria are not triggered: the cross-engine matrix, lifecycle,
packaging, and adapter acceptance all pass on Linux. Windows console behavior
is the remaining engineering verification.

## Release/QA notes

Release note:

> **MoMWire (experimental), optional.** Install the `solvers` extra and choose
> MoMWire in Preferences. The adapter uses the `bs2` basis, runs as a resident
> worker, records its solver identity in results and reports, and never
> replaces or silently falls back from `nec2c`. It is experimental; no
> accuracy claim is made.

QA checklist for the next release:

- Base install without the extra: MoMWire is disabled, `nec2c` still runs.
- `uv sync --extra solvers` on Linux: MoMWire selectable; a dipole, a sweep,
  an optimizer run, cancel, and timeout behave correctly.
- The status bar, results summary, report, comparison, and NEC export show
  `MoMWire (experimental)` and the `bs2` basis.
- A schema 76 project opens and saves as schema 77 with the optional solver
  metadata.
- Windows: repeat the console-hidden and windowed-bundle checks when packaging
  changes; the 0.16.2 checks are recorded in `MOMWIRE_ADAPTER.md` and
  `MOMWIRE_BUNDLE.md`.

## Evidence statement

MW2 is consistency evidence, not measurement. MW3 is waived, so the adapter is
released as experimental only. If a traceable ground/gamma measurement becomes
available, reopen MW3 and the MW7 promotion branch; until then, no accuracy or
"high fidelity" claim is permitted.
