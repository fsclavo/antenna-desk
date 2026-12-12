# Project status

**Updated:** 2026-12-11

<!-- current-state:start -->
**Latest published release:** `0.21.0` (2026-12-11)
**Development schema:** `79`
**Container version:** `2`
**Current test baseline:** 5,876 passed, 1 skipped (2026-12-11)
**Current track:** architecture quality AQ1–AQ10 (AQ1–AQ8 done; AQ9 in progress with all visible result tabs extracted; AQ10 blocked), contextual help UX74–UX80 (done and closed), UX81 Currents in mA (done), and folded-dipole vertical-plane orientation FD1–FD5 (done; offscreen light/dark, EN/ES, and 125%/150% scaling smoke passed; real desktop scaling optional).
**Last QA:** 0.21.0 release workflow (green); FD5 folded-dipole offscreen visual and font-scaling matrix; 0.20.0 release QA; UX69–UX72 Smith-chart matrix.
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
- UX74–UX80 are done and the track is closed: the help resolver accepts full
  and canonical keys, the CP overlay and axial-ratio tooltips are populated,
  Estimate Dimensions carries help in both enabled and disabled states, the
  simulation sweep, custom-pattern, geometry, toolbar, and status controls have
  EN/ES help, the pattern metrics, Measurements controls, and decision rows
  have definitions, all 24 generator forms plus their nested controls,
  checkboxes, and add/remove actions have help, Estimate Dimensions plus the
  G5RV, ZS6BKW, Zepp, and Doublet dialogs have field help, and the remaining
  tool dialogs, tables, and enable/disable checkboxes have help. The runtime
  `test_help_coverage.py` guard, manifest extension, style guide, and QA record
  are in place. Manual visual QA of font scaling, light/dark, Shift+F1, and
  Spanish passed. See [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md)
  §Contextual help.
- UX81 is done: the Currents tab plots and reads out segment current in mA,
  disables the PyQtGraph auto-SI prefix, and keeps canonical amperes in the
  domain and exports.
- PF4 is done: the container-v2 writer numbers sparse pattern entries `0..N-1`
  independently of the sweep index, so non-contiguous far-field snapshots save
  and reload. Added sparse, single non-zero-frequency, contiguous, shuffled,
  and session-save regressions; no schema or container change.
- FD1 is done: `FoldedDipoleParameters` carries a horizontal/vertical
  orientation; the vertical branch turns the horizontal loop 90 degrees about
  its long axis, so the long conductors stay horizontal, stacked by the spacing,
  and the end connectors are vertical. The horizontal geometry default is
  unchanged.
- FD2 is done: schema 79 stores the folded-dipole orientation, schema-78
  projects load as horizontal and save as 79, and horizontal/vertical payloads
  round-trip. The example container is regenerated at schema 79.
- FD3 is done: the folded-dipole form exposes orientation and base-height
  semantics, the catalog and Change Template have a vertical-plane preset
  starting at 8 m (matching the horizontal folded default), and the
  estimator/Estimate Dimensions use base height for the lower conductor.
- FD4 is done: the vertical folded scene resolves to elevation, keeps the four
  canonical wires, and adds a vertical spacing inset plus an
  orientation/base-height/top-height summary. The 3D marker follows the
  horizontal wire axis, and reports, construction sheet, and optimizer label
  follow the orientation.
- FD5 is done: free-space rotation invariance, finite-ground at the 8 m default,
  and a low-height perfect-ground sanity check pass; the docs/changelog are
  updated, and the FD1–FD5 track is closed. The offscreen light/dark, EN/ES, and
  125%/150% scaling matrix passed; a real desktop scaling pass is optional. The
  finite-ground model can still report a negative resistance for this flat loop
  below about 1 m; the documentation recommends raising the base height for
  finite-ground simulations.
- **0.21.0 is published 2026-12-11.** It publishes PF4 (sparse pattern save),
  FD1–FD5 (vertical-plane folded dipole, schema 79, 8 m preset), UX81 (Currents
  in mA), AQ1–AQ9 (architecture extraction), UX74–UX80 (contextual help), and
  the FD5 visual/localization fixes. No solver or numerical-reference change.
  The tag workflow built and smoke-tested the wheel/sdist, AppImage, Debian,
  and Windows packages. See
  [`RELEASE_QA_0.21.0.md`](archive/releases/RELEASE_QA_0.21.0.md).
- 0.20.0 is published with UX69–UX72. 0.19.0 and earlier are published; see
  [`CHANGELOG.md`](../CHANGELOG.md) and [`archive/releases/`](archive/releases/)
  for the release history.
- New-family product work is paused for two release cycles behind the
  selective catalog freeze. Bug fixes, evidence, UI, reports, tests, and
  optimizers for existing families remain in scope.
- The solver, schema, container, report format, and numerical references are
  unchanged by the AQ track. MoMWire remains experimental; MW3 is waived.

## Next

1. Choose an owner-approved **AQ10** pilot family now that 0.21.0 is published.
   Keep AQ9's hidden Sources table and reporting builders on a named feature or
   defect trigger, then choose the next product slice. See
   [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md).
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
7. GM1 (Yagi gamma-match spike/ADR) is registered as a conditional P2/P3
   evaluation. The equivalent L/Pi/T network remains the product path; do not
   start GM2–GM6 without the GM1 decision and owner approval, and do not
   preempt AQ10.

Active execution: [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md). Product
direction: [`ROADMAP.md`](ROADMAP.md). Full history:
[`archive/STATUS_HISTORY_2026-12-10.md`](archive/STATUS_HISTORY_2026-12-10.md)
and [`CHANGELOG.md`](../CHANGELOG.md).
