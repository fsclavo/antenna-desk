# ADR-0066 — Family optimizer Results and Pareto policy

- **Status:** Accepted
- **Date:** 2026-12-08
- **Deciders:** Fernando Sclavo, development
- **Phase:** UX65 (optimizer and tool-dialog layout track)
- **Related:** [ADR-0026](0026-family-optimizer-architecture.md),
  [ADR-0065](0065-tool-dialog-layout.md),
  [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §UX65

## Context

The family optimizer displayed a ranked evaluation table and a second Pareto
table at the same time. Both repeated score, impedance, and SWR columns; the
Pareto table renumbered its rows, so a candidate's rank depended on which table
the user read. Pareto membership also used every metric common to the run,
including metrics with a zero objective weight, which made the front unrelated
to the selected multi-objective trade-off. Single-objective runs could expose a
filter with no meaningful trade-off.

## Decision

### 1. One result table

Results use one table for every evaluation:

- the rank stays global when the Pareto filter is active;
- the iteration index is always visible;
- a Pareto marker column appears only when the filter is usable;
- gain, front-to-back, efficiency, and message columns are hidden when every
  value is unavailable or empty;
- rank, score, R, X, and SWR stay visible;
- the selected row feeds a detail panel with the candidate variables, all
  metrics, and the error.

The separate Pareto table is removed from the layout and the widget tree.

### 2. Active-metric Pareto front

`pareto_front()` accepts an explicit metric sequence. The application derives
it from the command objective and weights:

- multi-objective runs use only metrics with a positive weight;
- at least two active metrics are required;
- candidates missing an active metric are excluded;
- single-objective runs keep the computed front for CSV compatibility but do
  not expose the filter or marker;
- the front is ordered deterministically by `(score, index)`; equal scores
  keep every candidate and are ordered by iteration index.

Unknown explicit metrics are rejected instead of silently ignored. The score,
solver result, and candidate evaluation are unchanged.

### 3. Results and Diagnostics composition

- Results carries the status/score/SWR summary, the lower-is-better statement,
  the better-SWR hint, Export CSV, the Pareto filter, the result table, and the
  detail panel.
- Diagnostics carries the last persisted summary, seed verification,
  sensitivity, and recommendations inside the scrollable tool-dialog body.
- Run and Cancel stay in the pinned footer; Apply, Apply Best SWR, and Close
  stay pinned. Export moves to Results. Apply remains two standard buttons
  instead of a menu to preserve direct keyboard and screen-reader access; their
  help explains the score-versus-SWR difference.
- A successful run switches to Results; a failure switches to Diagnostics with
  the error visible.

## Consequences

- Ranking and Pareto are never two simultaneous tables, and filtering never
  renumbers the global rank.
- The front matches the selected objective instead of an incidental metric set.
- Export remains independent of hidden columns and the current filter.
- UX66 can reuse the single-table result pattern for the remaining optimizers.
- No solver, schema, container, report, or numerical-reference change.
