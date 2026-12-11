# Project status

**Updated:** 2026-12-11

<!-- current-state:start -->
**Latest published release:** `0.20.0` (2026-12-10)
**Development schema:** `78`
**Container version:** `2`
**Current test baseline:** 5,701 passed, 1 skipped (2026-12-11)
**Current track:** architecture quality AQ1–AQ10 (AQ1–AQ8 done; AQ9 in progress with all visible result tabs extracted; AQ10 blocked) and contextual help UX74–UX80 (planned; UX74 P0).
**Last QA:** 0.20.0 release QA; UX69–UX72 Smith-chart matrix.
<!-- current-state:end -->

## Where we are

- The architecture-quality track is the active queue. AQ1–AQ8 are done:
  ADR-0068 records the selective catalog freeze and the family-surface
  contract; the domain/schema dispatch guards, the 32-type surface matrix, the
  formula owners, the documentation guard, the main-window form registry, the
  geometry/reporting matrices, and the dead-code cleanup are in place. AQ9 has
  all visible result tabs extracted into dedicated widgets; the hidden sources
  table and the reporting row builders wait for a named feature/defect
  trigger. AQ10 is blocked on one release after the freeze plus an
  owner-approved pilot family. See
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §AQ1–AQ10.
- UX74–UX80 are planned for contextual-help and tooltip coverage. UX74 is
  **P0** because it fixes three help calls that silently produce empty
  tooltips; UX75–UX78 and UX80 are P1, and UX79 is P2. See
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §Contextual help.
- 0.20.0 is published with UX69–UX72. 0.19.0 and earlier are published; see
  [`CHANGELOG.md`](../CHANGELOG.md) and [`archive/releases/`](archive/releases/)
  for the release history.
- New-family product work is paused for two release cycles behind the
  selective catalog freeze. Bug fixes, evidence, UI, reports, tests, and
  optimizers for existing families remain in scope.
- The solver, schema, container, report format, and numerical references are
  unchanged by the AQ track. MoMWire remains experimental; MW3 is waived.

## Next

1. Start the **P0** contextual-help track with UX74, then UX75–UX80. See
   [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §Contextual help.
2. AQ9's visible result-tab slices are done; the hidden sources table and
   reporting row builders need a named feature/defect trigger. AQ10 needs one
   release after the freeze and an owner-approved pilot family. AQ4's manual
   light/dark and EN/ES visual smoke and AQ7's report visual sample remain in
   release QA.
3. Monitor QA3 through three consecutive stable weekly mutation runs before
   enforcing a behavioral threshold.
4. Keep the optional solver track closed: MW3 remains waived and MoMWire stays
   experimental.
5. Keep DP5, DL8, the measured broadband splitter, and the FP1 variants blocked
   or deferred until their evidence exists.
6. Choose the next product slice or release after the freeze.

Active execution: [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md). Product
direction: [`ROADMAP.md`](ROADMAP.md). Full history:
[`archive/STATUS_HISTORY_2026-12-10.md`](archive/STATUS_HISTORY_2026-12-10.md)
and [`CHANGELOG.md`](../CHANGELOG.md).
