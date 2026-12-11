# Project status

**Updated:** 2026-12-11

<!-- current-state:start -->
**Latest published release:** `0.20.0` (2026-12-10)
**Development schema:** `78`
**Container version:** `2`
**Current test baseline:** 5,837 passed, 1 skipped (2026-12-11)
**Current track:** architecture quality AQ1–AQ10 (AQ1–AQ8 done; AQ9 in progress with all visible result tabs extracted; AQ10 blocked) and contextual help UX74–UX80 (implemented; automated closure green, manual visual QA pending).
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
- UX74–UX80 are implemented: the help resolver accepts full and canonical
  keys, the CP overlay and axial-ratio tooltips are populated, Estimate
  Dimensions carries help in both enabled and disabled states, the simulation
  sweep, custom-pattern, geometry, toolbar, and status controls have EN/ES
  help, the pattern metrics, Measurements controls, and decision rows have
  definitions, all 24 generator forms plus their nested controls, checkboxes,
  and add/remove actions have help, Estimate Dimensions plus the G5RV, ZS6BKW,
  Zepp, and Doublet dialogs have field help, and the remaining tool dialogs,
  tables, and enable/disable checkboxes have help. The runtime
  `test_help_coverage.py` guard, manifest extension, style guide, and QA record
  are in place. Manual visual confirmation of font scaling, light/dark,
  Shift+F1, and Spanish remains pending on a desktop session. See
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

1. Record the UX80 manual visual matrix on a desktop session (font scaling,
   light/dark, Shift+F1, Spanish), then continue with UX81 if prioritized. See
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
