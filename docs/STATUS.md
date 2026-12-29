# Project status

**Updated:** 2026-12-29

<!-- current-state:start -->
**Latest published release:** `0.28.1` (2026-12-21)
**Development schema:** `86`
**Container version:** `2`
**Current test baseline:** 7,289 passed, 1 skipped (2026-12-29)
**Current track:** no product implementation slice is active after `0.28.1`; AQ1–AQ10, QG1–QG3, CW1–CW6, UX74–UX83, PF5, EV1, GM1–GM6, and FD1–FD5 are closed. The optional MoMWire solver remains experimental (MW3 waived), shared families stay on the extract-on-touch path, and the 2026-12-22 audit closed worker/entrypoint/UI-export/domain-reporting/residual/optimizer-core/length/RF-domain coverage plus menu/StartPage/polar/dynamic-button accessibility, Apply Best adapter coverage, and registry-derived layout/help/catalog/docs-drift guards, raising forty-one floors; sheet and summary helpers now sit behind unchanged facades. See [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md).
**Last QA:** 2026-12-29 full gate with `NEC2C` and `ANTENNADESK_REQUIRE_SOLVER=1`: 7,289 passed, 1 skipped (Windows-only console-hiding check; 16:08), 246 solver-marked tests, all 63 coverage floors passed (total 92.68%, domain 94.45%, reporting 95.95%, UI 91.55%, critical `main_window.py` 89.09%; events 100%), ruff/format/both mypy clean. Extracted sheet/summary/i18n and window UI/save/open/recovery/variant/import/export/analysis/config/design/construction/comparison/optimization/preferences/simulation-results/simulation/frequency/live-tuning/geometry/utility/events flows; added parity tests. Earlier QA history: [`archive/STATUS_HISTORY_2026-12-22.md`](archive/STATUS_HISTORY_2026-12-22.md).
<!-- current-state:end -->

## Where we are

- **Windows lazy-compaction quarantine is removed 2026-12-21.** The issue #11
  test `test_compaction_with_a_lazy_session_does_not_materialize` now runs on
  every platform with an explicit 60 s per-test timeout, while the non-worker
  parity test remains as direct state-transition coverage. Windows CI run
  `50910538336` on branch commit `52d4830a` passed Windows 3.12 and 3.13;
  issue #11 is closed. Test-only change; no product behavior, schema,
  container, solver, report-format, dependency, or numerical-reference change.
  See [`ADR/0025`](ADR/0025-pyside6-version-pin.md) and
  [`QUALITY_GATES.md`](QUALITY_GATES.md#timeouts-and-quarantine).
- **Windows recovery-flow flake mitigation is done 2026-12-21.** Waited for
  the complete recovery metadata and joined background autosave writer before
  constructing the restored `MainWindow` or closing in
  `tests/ui/test_recovery_flow.py`; the critical test passed 20/20 local
  repetitions and CI run `50890075713` passed three full attempts on commit
  `06ef393e` (Windows 3.12 and 3.13 UI jobs green in all three; six Windows UI
  runs total). Test-only change; no product behavior, schema, container,
  solver, report-format, dependency, or numerical-reference change. See
  [`ADR/0025`](ADR/0025-pyside6-version-pin.md) and
  [`QUALITY_GATES.md`](QUALITY_GATES.md#timeouts-and-quarantine).
- **`0.28.1` is published 2026-12-21 at schema 86.** It packages the Windows CI
  UI batch hardening (recovery-flow isolation, fresh processes per
  `test_main_window_*.py` file, and general UI chunks of at most 8 files) and
  the refreshed mutation gate (`DesignIntent` trapped-vertical boundary and
  normalization tests, the 109-entry non-behavioral survivor allowlist
  re-audited after CW4–CW6 shifted mutant ids, and validator rejection of
  non-survivor allowlist entries). No product behavior, schema, container,
  solver, report-format, dependency, or numerical-reference change. The
  release workflow `50871262958` completed green for tag `v0.28.1` on commit
  `e91d36b5` and published 12 assets (public, non-draft, non-prerelease); all
  six package checksums verified locally and the published wheel installed in a
  clean venv reports `0.28.1`. Required CI run `50866087831` completed green
  after rerunning a one-off Windows 3.13 recovery-flow timeout without code
  changes; see
  [`archive/releases/RELEASE_QA_0.28.1.md`](archive/releases/RELEASE_QA_0.28.1.md).
- **Mutation survivor refresh is done 2026-12-21.** Added `DesignIntent`
  trapped-vertical boundary and sorted-normalization tests after the weekly
  `Mutation` run reported 36 unexplained survivors. Re-audited the complete
  allowlist after the CW4–CW6 source shift: 109 documented non-behavioral
  survivors (104 message/name/typing-only, 2 equivalent, 3 defensive guards)
  with a fresh local baseline of 562 total, 453 killed, 109 survived, 0 `not
  checked`, and 100.00% behavioral score; `scripts/check_mutation_results.py`
  now also rejects allowlist entries that are not survivors. No production
  code, schema, container, solver, report-format, dependency, or
  numerical-reference change. See
  [`VALIDATION_PLAN.md`](VALIDATION_PLAN.md#mutation-testing) and
  [`CHANGELOG.md`](../CHANGELOG.md).
- **Windows CI hardening is done 2026-12-21.** Isolated
  `tests/ui/test_recovery_flow.py` in its own 180 s batch, runs each
  `tests/ui/test_main_window_*.py` file in its own 180 s process, and splits
  the remaining general UI files into batches of at most 8 per 240 s process
  after Windows 3.12 offscreen stalls in the 0.28.0 release-preparation and
  follow-up CI runs; added quality-gate meta-guards and documented the batches
  in `QUALITY_GATES.md`. Tests still run on every platform; no product
  behavior, schema, container, solver, report-format, dependency, or
  numerical-reference change. See
  [`QUALITY_GATES.md`](QUALITY_GATES.md#timeouts-and-quarantine) and
  [`CHANGELOG.md`](../CHANGELOG.md).
- **`0.28.0` is published 2026-12-18 at schema 86.** It ships the experimental
  Yagi gamma-match track GM1–GM6: additive schema-86 gamma fields and canonical
  geometry/feed/capacitor load, MoMWire-only `FULL_WAVE_GAMMA_MATCH` solver
  policy with explicit `nec2c` rejection and no fallback, fixed junction-aligned
  segmentation, Yagi editor gamma selector/conditional fields with EN/ES help,
  canonical gamma scene/default view/summary, `FeedTopology.GAMMA` feed detail/
  schematic, design-summary/construction-sheet/PDF/ZIP/CSV rows, and the
  bounded gamma optimizer descriptor/constraints/QA. Evidence is recorded as
  **B** for the Cebik 28 MHz published comparator and **C** for product gamma
  geometry/optimizer with no measured gamma reference or accuracy claim; the
  equivalent L/Pi/T network remains the product path and the track is closed.
  The release workflow `50411550140` completed green for tag `v0.28.0` on
  commit `3558cc7d` and published 12 assets (public, non-draft, non-prerelease);
  all six package checksums verified locally and the published wheel installed
  in a clean venv reports `0.28.0`. No default-solver, catalog-route, or
  numerical-reference change; see
  [`archive/releases/RELEASE_QA_0.28.0.md`](archive/releases/RELEASE_QA_0.28.0.md).
- **GM6 is done 2026-12-18.** Recorded gamma evidence as **B** for the Cebik
  28 MHz published comparator and **C** for the product geometry/optimizer
  (no level A, no measured gamma reference, no accuracy claim), including the
  persistent NEC-4/corrected-MININEC method split and the 18-case GM1 sweep in
  the evidence registry and English/Spanish evidence text. Updated
  `VALIDATION_PLAN`, `EVIDENCE_AUDIT`, `USER_GUIDE`, `DOMAIN_MODEL`, `ROADMAP`,
  the deferred table, ADR-0036/0060/0069 cross-links, `GEOMETRY_PRESENTATION`,
  `CHANGELOG`, and `STATUS`. Ran the offscreen EN/ES × light/dark ×
  125%/150% gamma QA matrix (Yagi editor, feed-connection detail, family
  optimizer dialog, and main-window gamma scene) and the solver-required full
  gate. Closed the gamma-match track with the equivalent L/Pi/T network as the
  product path; no schema, container, default-solver, catalog-route, or
  numerical-reference change by GM6 itself; release preparation and publication
  followed separately as `0.28.0`. See
  [`archive/qa/QA_PASS_2026-12-18_gamma.md`](archive/qa/QA_PASS_2026-12-18_gamma.md)
  and [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §GM6.
- **GM5 is done 2026-12-18 at schema 86.** Extended the Yagi optimizer
  descriptor with bounded gamma rod length, spacing, rod diameter, and series
  capacitance (farad-scale step and span, initial values inside bounds),
  rejected rod lengths at/beyond half the driven element, spacing at/below the
  driven-plus-rod radii sum, non-positive diameter/capacitance, and mast/guy
  collisions before any solver call, and kept the fixed junction-aligned gamma
  segmentation. Removed the obsolete gamma-unavailable reason, added EN/ES
  constraint and context messages, and gated the main-window family and legacy
  Yagi element optimizer actions on solver policy so `nec2c` fails explicitly
  before a dialog opens. Added registry/field-coverage/matrix, bounds/collision,
  budget/determinism, Apply Best dialog/UI, deterministic Cebik convergence/
  sensitivity, real `nec2c` rejection, and optional real MoMWire deterministic
  solver QA. No schema, container, default-solver, catalog-route, numerical
  reference, or accuracy claim changed. See
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §GM5.
- **GM3 is done 2026-12-18 at schema 86.** Added the experimental gamma
  choice and conditional rod-length, spacing, rod-diameter, and
  series-capacitance fields to the Yagi editor, with unit-aware validation and
  EN/ES labels/help/manifest entries replacing the old "gamma not modeled" note
  with the MoMWire-only policy and equivalent L/Pi/T fallback. The geometry
  scene draws the canonical gamma wires with gamma-aware element spans,
  centers, rod/spacing dimensions, default-view contract coverage, summary
  values, and the experimental/no-measured-reference note. Added
  `FeedTopology.GAMMA` constructive terminals/connections and schematic labels
  (center conductor to gamma rod through the series capacitor; shield/return
  to driven-element center; far connector shorting rod to element) with the
  ADR-0036 amendment marked implemented. The design summary, construction
  sheet, HTML/PDF report, ZIP package, and wire-schedule/BOM CSV exports show
  the gamma rod, spacing, diameter, capacitance, feed topology, solver
  limitation, and experimental/no-measured-reference status. No schema,
  container, default-solver, catalog-route, or numerical-reference change.
  See [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §GM3.
- **GM4 is done 2026-12-18 at schema 86.** Added the model-level
  `FULL_WAVE_GAMMA_MATCH` solver requirement and MoMWire capability; `nec2c`
  rejects a gamma model before solving with an explicit error (no auto-switch
  or fallback) and recommends the equivalent L/Pi/T network, while MoMWire
  records the experimental `bs2` warning. Fixed gamma segmentation overrides
  (50/50 driven split, rod 10, equal odd connectors 3/3, reflector 100) are
  emitted, preserved through model-quality resolution, validated as mandatory,
  and the extended thin-wire kernel choice is surfaced. Policy gates run in
  simulation, band analysis, comparison, optimization, and UI prechecks
  (gamma optimizer use became available in GM5 below). Solver
  switching clears cached results and comparison state, and results/reports/
  CSV carry solver name, version, basis, engine, and experimental status;
  `NEC2C_CAPABILITIES.supports_loads` is corrected to true. Schema remains 86,
  the default solver remains `nec2c`, and no numerical reference changed. See
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §GM4.
- **GM2 is done 2026-12-18 at schema 86.** Added `YagiMatchType.GAMMA` and
  positive `match_rod_diameter_m`/`match_capacitance_f` heuristic defaults;
  `match_length_m`/`match_spacing_m` carry gamma rod length and center-to-center
  spacing. The canonical builder emits the split driven element
  (`element-N-left`, `element-N-gamma-inner`, `element-N-gamma-outer`), gamma
  rod, center/far connectors, feed on `gamma-connector-center` at
  `match_spacing_m / 2`, and a managed `gamma-capacitor` series `SeriesLoad` on
  the same wire/offset. Validation rejects folded/tapered matches, rod length
  at/beyond half the driven element, spacing at/below the driven-plus-rod
  radius sum, non-positive rod/capacitance fields, and gamma in stacked or
  dual-polarization Yagis; vertical polarization rotates the assembly and
  mast/guy wires are checked for collision. Schema 86 adds the two payload
  fields, defaults them for schema 85 Yagi payloads, round-trips gamma projects
  while preserving user loads, and regenerates
  `examples/dipole_40m.antennadesk` at schema 86. GM2 included no UI, scene,
  help, solver policy, optimizer, report, or evidence change; GM4 and GM5
  followed. See
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §GM2.
- **GM1 is done 2026-12-17.** The Cebik 28 MHz product-builder spike ran 18
  segmentation and geometry-sensitivity cases through the real `nec2c` and
  MoMWire `bs2` solver adapters. All cases were deterministic with no
  refusals; none met the gamma cross-engine tolerance (5 Ω / 0.3 dB / 0.05
  AGT), and the NEC-4/corrected-MININEC method split persisted. MoMWire was
  materially more stable across segmentation and close to the corrected
  MININEC comparator. ADR-0069 records decision A: a conditional experimental
  MoMWire-only full-wave gamma option is allowed, while the equivalent
  L/Pi/T network and `nec2c` default remain the product path. The spike also
  found that `resolve_model_quality` rewrites explicit gamma segmentation
  overrides, reports/optimizer need GM3/GM5 work, and
  `NEC2C_CAPABILITIES.supports_loads` is inconsistent. ADR-0036 records the
  deferred gamma constructive topology; ADR-0060 is unchanged. GM2–GM6 have
  since completed and the gamma-match track closed 2026-12-18. No
  production code, schema, solver default, dependency, or numerical reference
  changed in GM1. See
  [`spikes/gamma-match-evaluation.md`](spikes/gamma-match-evaluation.md),
  [`ADR-0069`](ADR/0069-yagi-gamma-match-evaluation.md), and
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §GM1.
- **0.27.0 is published 2026-12-17.** It publishes UX82, the collapsible
  Geometry pane: collapse via the controls chevron, an always-visible slim
  Geometry restore bar, or **View → Show geometry panel** with
  `Ctrl+Shift+G`; visibility and last expanded height persist in
  `UiPreferences`/`QSettings` (clamped 200–2000 px and to available splitter
  height). Geometry PNG/SVG/PDF/DXF exports, HTML/PDF reports, and the
  construction sheet remain valid with the pane collapsed or hidden before
  first show, and toggling touches no project, undo, design, scene, camera,
  zoom, solver, or numerical value. EN/ES strings/help and the help manifest
  are updated. No schema, solver, geometry-scene, report-format, dependency,
  or numerical-reference change is included (schema remains 85). The tag
  workflow completed green with 12 assets; published wheel/sdist/package
  checksums and clean-venv import/`--version` were verified. See
  [`archive/releases/RELEASE_QA_0.27.0.md`](archive/releases/RELEASE_QA_0.27.0.md).
- UX82 is done 2026-12-16: the Geometry pane collapses via a chevron, a slim
  always-visible restore bar, or **View → Show geometry panel**
  (`Ctrl+Shift+G`), and expanded height/visibility persist in `UiPreferences`
  and `QSettings` (clamped 200–2000 px and to available splitter height).
  Hidden-state PNG/SVG/PDF/DXF and report/construction-sheet exports remain
  valid, toggling leaves the project, undo, design, scene, camera, zoom, and
  simulation state untouched, and no schema, solver, report-format, or
  numerical reference changed. Offscreen light/dark × EN/ES × font-preset ×
  three-size QA matrix passed. See
  [`archive/qa/QA_PASS_2026-12-16_ux82.md`](archive/qa/QA_PASS_2026-12-16_ux82.md)
  and [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §UX82.
- The quality-gate and trust track follows the closed AQ track. QG1 is
  implemented 2026-12-14: `main` branch protection and the `Protect release
  tags` ruleset require the checks in `.github/required_checks.json`;
  `release.yml` has a `release-preflight` job backed by
  `scripts/check_required_checks.py`; `pytest-timeout`/faulthandler enforce
  bounded per-test timeouts with solver/UI overrides; the known Windows
  lazy-compaction hang was quarantined under issue #11 with a parity test, and
  the quarantine was removed on 2026-12-21 after Windows CI passed; the
  combined line+branch coverage gate uses `--precision=2` and package plus
  critical-file floors; and `docs/QUALITY_GATES.md` plus
  `tests/unit/test_quality_gates.py` document and guard the gate.
  `scripts/check_required_checks.py` was exercised live against the post-QG1
  green commit `a0a3273` (10/10 required checks passed; full CI run
  `49386719087`: 14/14 jobs green) and the red commit `fafadbf` (failed
  `Tests (windows-latest, Python 3.12)`); the 20-run stability window is
  accumulating from the first post-QG1 push. QG1–QG3 are complete.
- QG2 is done 2026-12-14: `[tool.mutmut]` disables pytest-qt for the
  domain-only selection, `also_copy = ["src/antennadesk"]` copies the whole
  package, the mutation workflow has no `continue-on-error`/`|| true`, and
  `scripts/check_mutation_results.py` fails on empty, malformed, `not checked`,
  zero-killed, stale-allowlist, or below-threshold artifacts. Three fresh
  local runs and three consecutive repaired CI runs (`49386926880`,
  `49386939731`, `49386952314`) reported 523 total, 429 killed, 94 survived,
  0 `not checked` with byte-identical artifacts. The job now enforces a 100%
  behavioral mutation score after excluding the 94 documented non-behavioral
  survivors listed in `scripts/mutation_excluded_mutants.txt`; QA3 is closed.
  A 2026-12-21 refresh after CW4–CW6 added `DesignIntent` fields re-audited
  the allowlist to 109 documented survivors with a 562/453/109 local baseline
  and 100.00% behavioral score; the validator also rejects non-survivor
  allowlist entries. See
  [`VALIDATION_PLAN.md`](VALIDATION_PLAN.md#mutation-testing).
- QG3 is done 2026-12-14: `ANTENNADESK_REQUIRE_SOLVER=1` makes invalid
  `NEC2C` paths and deselected/skipped solver tests fail; the shared solver
  gate lives in `tests/support/solver_gate.py` and every solver module uses the
  central marker. The container rejects duplicate run frequencies when
  far-field snapshots are present, before atomic replacement, and the reader
  rejects a matching corrupt file. A real `nec2c` create→simulate→save→reopen→
  HTML-report journey runs in `tests/acceptance/test_end_to_end.py`. No schema
  or container version change. See
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §QG3.
- **0.26.0 is published 2026-12-16.** It publishes the complete bounded
  post-freeze CW4–CW6 wave: CW4 K9AY/Flag/Pennant terminated receiving loops
  (schema 83, additive payload and 82->83 migration), CW5 generic 2–4 band
  trapped multiband verticals (schema 84, additive payload and 83->84
  migration), and CW6 eggbeater/turnstile (schema 85, additive payload and
  84->85 migration). The example container is regenerated at schema 85;
  catalog/Change Template routes, inline editors/dialogs, scene/report/BOM
  rows, estimators, family optimizers, EN/ES help/validation, evidence
  rows/claims, and real `nec2c` reference/smoke QA are included. The release
  records the documented model limits: K9AY finite-ground GN 0 approximation,
  ideal trapped-vertical LC loads without commercial base matching, M2
  harness/hub and derived EB-144 loop length, Cebik turnstile published-model
  scope, and no absolute/satellite-link claims. No solver default, existing
  family numerical reference, or container-version change is included. The
  tag workflow completed green with 12 assets; published wheel/sdist/package
  checksums and clean-venv import/`--version` were verified.
- **0.25.0 is published 2026-12-15.** It publishes CW3 phased two-element
  beam: the ZL Special and HB9CV variants with five published Cebik/Rothammels
  and DK7ZB presets, schema 82 additive payload and 81->82 migration,
  catalog/Change Template routes, inline editor, plan/elevation scene with
  dashed phase-line overlay, report/construction builders, reference-scaled
  estimator, ZL Special family optimizer (HB9CV explicitly unavailable),
  evidence/claims, EN/ES help/validation, and real `nec2c` Cebik
  two-source/transmission-line and HB9CV ideal-source QA. The example
  container is regenerated at schema 82. The HB9CV gamma/Tee/capacitor match is
  explicitly not modeled; no existing solver default or numerical reference
  changed. The tag workflow completed green with 12 assets; published
  wheel/sdist/package checksums and clean-venv import/`--version` were
  verified.
- **0.24.0 is published 2026-12-15.** It publishes CW2 Quagi: the square-loop
  reflector/driven plus linear-director family with six published presets,
  schema 81 additive payload and 80->81 migration, catalog/editor, scene,
  reports, reference-scaled estimator, family optimizer, evidence/claims,
  EN/ES help/validation, and real `nec2c` SWR/F/B and measured-gain QA. The
  example container is regenerated at schema 81. No existing solver default or
  numerical reference changed. The tag workflow completed green with 12
  assets; published wheel/sdist/package checksums and clean-venv
  import/`--version` were verified.
- **0.23.0 is published 2026-12-14.** It publishes QG1–QG3 (required-check
  release preflight, solver-required gate, coverage floors, mutation artifact
  guard and enforced 100% behavioral threshold with QA3 closed), UX83 (report
  display units, 1366×768 screen fit, Spanish validation errors,
  pluralization), PF5 (autosave quiesce/epoch, pattern-cache release, expanded
  session limit, case-insensitive bundle duplicates, bounded durability), and
  EV1 (evidence claims, convergence gate, structure-corrected finite-ground
  directivity, ZS6BKW/LPDA provenance, reference types and claims-to-tests
  guard). Measurement remains blocked by hardware. No schema or
  container-version change. The tag workflow completed green with 12 assets;
  published wheel/sdist checksums and clean-venv import/`--version` were
  verified.
- PF5 is done 2026-12-14: autosave recovery writes are serialized by a lock
  and epoch, explicit save/close invalidate queued and late work before
  clearing the files, pattern-cache release drops pattern-bearing summaries
  and runs on design switch/close, session open checks the manifest expanded
  size before deferred runs, bundles reject case-insensitive duplicates, and
  project/recovery/bundle atomic replaces best-effort flush the parent
  directory. No schema or container-version change. See
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §PF5.
- EV1 is done 2026-12-14: the Cobweb evidence row now claims only the tested
  resonance, pre-balun resistance, and SWR gate; canonical convergence is a
  full-ladder solver gate with relative SWR and a refined high-Q ladder;
  finite-ground directivity is defined and tested as structure-corrected total
  directivity from the NEC power budget; ZS6BKW is B/regression with an
  explicit source-stub warning; LPDA impedance is a nec2c regression baseline
  while gain/F/B/currents remain the published oracle; the evidence registry
  carries `measurement`/`published_model`/`analytical` reference types shown
  in confidence/report rows; and a claims-to-tests manifest requires every A/B
  row to point at an existing test. The experimental measurement remains
  explicitly blocked until hardware exists. See
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §EV1.
- UX83 is done 2026-12-14: remaining design-summary rows and construction
  notes, as-built/hardware/coil tables, and BOM cost basis follow the display
  units without changing canonical values; `render_note` preserves unrelated
  reference units. `MainWindow` supports 880×460 logical pixels and is tested
  at 1366×768 with 100/125/150% scaling. Family and parameter-editor validation
  errors translate in Spanish at the UI boundary, and explicit one/other forms
  fix `1 wire`/`1 hilo`. The full solver gate reported 6,109 passed, 1 skipped.
  PF5 is next. See [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §UX83.
- The architecture-quality track is closed. AQ1–AQ9 are done:
  ADR-0068 records the selective catalog freeze and the family-surface
  contract; the domain/schema dispatch guards, the union-derived surface matrix, the
  formula owners, the documentation guard, the main-window form registry, the
  geometry/reporting matrices, the dead-code cleanup, all ResultsView tabs, the
  hidden Sources tab, and the folded-dipole reporting builders are in place.
  Future per-family tabs/builders follow the same extract-on-touch pattern.
  The owner declared the freeze closed on 2026-12-12; CW1 Cobweb is the AQ10
  pilot and is complete. AQ10's measured decision is GO for bounded per-layer
  registries. Slice 1 is done: the domain metadata manifest, the schema payload
  table, and the main-window form-panel registry. Slice 2 is done: the reporting
  builder registry, with folded and Cobweb extracted. Slice 3 is done: SCV,
  Beverage, Biquad, Ringo, and J-pole builders are registered. Slice 4 is done:
  loaded dipole, fan dipole, doublet, and Zepp builders are registered. Slice 5
  is done: vertical, inverted-L, inverted-V, and Flower Pot builders are
  registered. Slice 6 is done: dipole, trap dipole, T2FD, OCFD, magnetic loop,
  and loop builders are registered. Slice 7 is done: Hexbeam, trap Yagi, quad
  beam, and Moxon builders are registered. Slice 8 is done: discone,
  log-periodic, and phased-vertical builders are registered; shared families
  remain on the extract-on-touch path. See
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §AQ1–AQ10.
- UX74–UX80 are done and the track is closed: the help resolver accepts full
  and canonical keys, the CP overlay and axial-ratio tooltips are populated,
  Estimate Dimensions carries help in both enabled and disabled states, the
  simulation sweep, custom-pattern, geometry, toolbar, and status controls have
  EN/ES help, the pattern metrics, Measurements controls, and decision rows
  have definitions, all generator forms plus their nested controls,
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
- **0.22.0 is published 2026-12-13.** It publishes CW1 Cobweb: the G3TXQ
  20/17/15/12/10 m family, schema 80, active-band solver model, catalog/editor,
  scene, construction sheet, estimator, evidence, and EN/ES help. No solver
  default or numerical-reference change; the family optimizer is explicitly
  unavailable and the MFJ gain comparison is not asserted. The tag workflow
  completed green with 12 assets.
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
- The owner declared the ADR-0068 freeze closed on 2026-12-12. The bounded
  post-freeze six-family catalog wave (CW1–CW6, plus the CW0 reference dossier)
  is complete: CW1 Cobweb, CW2 Quagi, CW3 phased beam, CW4 K9AY/Flag/Pennant,
  CW5 generic trapped vertical, and CW6 eggbeater/turnstile are implemented,
  and the five owner decisions were confirmed 2026-12-12 (Cobweb pilot,
  generic trapped vertical, HB9CV variant with feed limitation, 5-band Cobweb
  first).
- The bounded post-freeze six-family catalog wave (CW1–CW6) is complete.
  CW1 Cobweb, CW2 Quagi, CW3 phased beam, CW4 K9AY/Flag/Pennant, CW5 trapped
  multiband vertical, and CW6 eggbeater/turnstile are implemented; no further
  family starts without a new owner-approved wave.
- CW1 Cobweb is done: the catalog has the G3TXQ 20/17/15/12/10 m family,
  schema 80 stores its five-band payload, the editor exposes the band table,
  height, azimuth, 1:4 ideal transformer, 1.04 electrical length scale, feed
  offset, material, and ground, and the solver runs one active band at a time
  with per-band band analysis. The construction/display model keeps the common
  feed harness. Solver QA checks the published resonance and pre-balun
  resistance; the MFJ gain comparison is documented but not asserted. The
  family optimizer is explicitly unavailable for the fixed multiband table.
  See [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §CW1.
- CW2 Quagi is done 2026-12-15: schema 81 adds the additive Quagi payload,
  both 2 m WB4WEN/Cebik and ARRL Handbook 7-element and N6NB 8-element presets
  plus the 70 cm ARRL 15-element Table 19 preset are in the catalog and inline
  editor, the estimator is reference-scaled inside 144–148 and 420–450 MHz and
  heuristic outside, the family optimizer exposes loop sides, spacings,
  director lengths/gaps, height, radii, and ground clearance, and the scene,
  reports, evidence, EN/ES help, and catalog routes are implemented. Solver QA
  checks the 2 m SWR/F/B trends and the N6NB measured-gain window; the 70 cm
  F/B/SWR values are recorded as nec2c baselines only. No solver default or
  numerical reference for existing families changed. See
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §CW2.
- CW6 eggbeater/turnstile is implemented 2026-12-15 (schema 85): adds the
  additive `EggbeaterParameters` payload (84->85 migration, round-trip,
  regenerated example container) for two orthogonal 16-segment vertical
  full-wave loops (eggbeater) or two crossed horizontal dipoles with a lossless
  70 Ω quarter-wave line (turnstile), with published generic M2 EB-432/RK70CM
  70 cm, derived M2 EB-144/RK2M 2 m, and Cebik 50.5 MHz presets. Catalog/Change
  Template routes, inline editor/dialog with variant/preset switching and
  conditional reflector/phase-line controls, aligned band simulation spec,
  elevation/plan scene with dashed phase-line overlay and reflection radial
  inset, report/construction builders and BOM rows, variant-aware
  reference-scaled/heuristic estimator, family optimizer (common objectives
  plus maximum CP gain default and minimum axial ratio, with the peak-pattern
  skyward/horizon limitation stated), EN/ES help/validation, evidence
  rows/claims, and real `nec2c` 70 cm/2 m eggbeater and Cebik turnstile QA are
  implemented. The ideal 90° feed uses −90° for skyward RHCP; the proprietary
  M2 harness/hub, matching sections, feed-line loss, and satellite-link
  guarantee are not modeled. See
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §CW6 and
  [`spikes/eggbeater-geometry.md`](spikes/eggbeater-geometry.md).
- CW5 trapped multiband vertical is implemented 2026-12-15 (schema 84): adds
  the additive `TrappedVerticalParameters` payload (83->84 migration,
  round-trip, regenerated example container) for generic 2–4 band verticals
  with one radiator, ordered ideal parallel RLC traps, radial groups, optional
  top hat and loading coil, base height, ground, radius, and material. The two
  generic anchors are I3RKE 40/20 m (5.1 + 2.0 m, 10.3 µH / 12 pF, elevated
  radials) and Antentop/K2GU 4B-W3DZZ 40/20/15/10 m (5.1 + 3.2 m, 5.1 µH /
  25 pF, 4 × 10.5 m 45° counterpoises with derived 7.4246 m base height).
  Catalog/Change Template routes, inline editor/dialog with band, trap, and
  radial tables plus top-hat/coil controls, trap-aligned multiband simulation
  spec and band-analysis replanning, elevation/plan scene with radial-span
  inset, report/construction builders and BOM rows, reference-scaled/heuristic
  estimator with exact printed L/C, family optimizer with SWR/efficiency
  objectives only, EN/ES help/validation, evidence rows/claims, and real
  `nec2c` two/four-band QA with documented ideal-trap conditioning and
  source-condition deltas are implemented. Trap Q/loss, base matching
  networks, and commercial brand geometry are not modeled; no absolute gain
  or pattern claim is made. The example container is regenerated at schema 84.
  No solver default or existing-family numerical reference changed. See
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §CW5 and
  [`spikes/trapped-vertical-geometry.md`](spikes/trapped-vertical-geometry.md).
- CW4 terminated receiving loops are implemented 2026-12-15 (schema 83): adds
  the additive `TerminatedLoopParameters` payload (82->83 migration, round-trip,
  regenerated example container) for grounded K9AY and ground-independent Flag
  and Pennant variants with published QST 1997 and K6SE/WA1ION presets,
  catalog/Change Template routes, inline editor, elevation scene with
  feed/termination/ground-return geometry, report/construction builders with
  BOM rows, reference-scaled estimator, family optimizer with RDF/rear-null
  objectives and the documented 0.31 λ size constraint, EN/ES help/validation,
  evidence rows/claims, and real `nec2c` K9AY 160/80 m RDF/termination-sweep
  and Flag/Pennant RDF QA. The finite-ground GN 0 reflection-coefficient model
  is documented as a limitation versus EZNEC/QST Sommerfeld; no absolute gain
  or exact null-depth claim is made. The example container is regenerated at
  schema 83. No solver default or existing-family numerical reference changed.
  See [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §CW4.
- CW3 phased beam is done 2026-12-15: schema 82 adds the additive
  `PhasedBeamParameters` payload (81->82 migration, round-trip, regenerated
  example container) for the ZL Special and HB9CV variants, with five published
  Cebik/Rothammels and DK7ZB presets, catalog/Change Template routes, inline
  editor, plan/elevation scene with dashed phase-line overlay, report and
  construction builders, reference-scaled estimator, ZL Special family
  optimizer (HB9CV explicitly unavailable), EN/ES help/validation, evidence
  rows/claims, and real `nec2c` Cebik two-source/transmission-line and HB9CV
  ideal-source QA. The HB9CV gamma/Tee/capacitor match is explicitly not
  modeled; no existing solver default or numerical reference changed. Full
  gate: 6,365 passed, 1 skipped; all 31 coverage floors passed at 89.74%
  total; 230 solver-marked tests passed. See
  [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §CW3.
- No schema, container, report format, or numerical-reference change applies
  to the AQ track. MoMWire remains experimental; MW3 is waived.

## Next

1. `0.28.1` is published 2026-12-21 with the Windows CI UI batch hardening and
   mutation survivor refresh at schema 86 via workflow `50871262958` (`v0.28.1`,
   commit `e91d36b5`, 12 verified assets; required CI `50866087831` green after
   one Windows 3.13 recovery-flow timeout rerun); `0.28.0` remains the previous
   release (2026-12-18, schema 86) with the experimental Yagi gamma-match track
   GM1–GM6, and the gamma-match track is closed. No other active P2/P3
   implementation slice is queued. See
   [`archive/releases/RELEASE_QA_0.28.1.md`](archive/releases/RELEASE_QA_0.28.1.md),
   [`archive/releases/RELEASE_QA_0.28.0.md`](archive/releases/RELEASE_QA_0.28.0.md),
   [`archive/releases/RELEASE_QA_0.27.0.md`](archive/releases/RELEASE_QA_0.27.0.md),
   [`archive/qa/QA_PASS_2026-12-16_ux82.md`](archive/qa/QA_PASS_2026-12-16_ux82.md),
   [`archive/qa/QA_PASS_2026-12-18_gamma.md`](archive/qa/QA_PASS_2026-12-18_gamma.md),
   [`CW0_REFERENCE_DOSSIER.md`](CW0_REFERENCE_DOSSIER.md), and
   [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §UX82 and §Post-freeze
   catalog wave.
2. AQ9 is closed: all visible result tabs, the hidden Sources tab, and the
   folded-dipole reporting builders are extracted; future families follow the
   same extract-on-touch pattern. AQ4's manual light/dark and EN/ES visual smoke
   and AQ7's report visual sample remain in release QA.
3. QG1–QG3 are done and QA3 is closed. The QG2 three-run CI window passed and
   its behavioral threshold is enforced; the QG1 20-run stability window is
   still accumulating while the release preflight itself guards every tag.
   UX83, PF5, and EV1 are done; the EV1 hardware measurement remains
   blocked until a VNA/range and documented installation exist. See
   [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) §Quality-gate and trust
   track and §Visible product, data robustness, and scientific evidence track.
4. Keep the optional solver track closed: MW3 remains waived and MoMWire stays
   experimental.
5. Keep DP5, DL8, the measured broadband splitter, and the FP1 variants blocked
   or deferred until their evidence exists.
6. Choose the next product slice or release after the freeze.
7. GM1 (Yagi gamma-match spike/ADR) is done with decision A; GM2 (gamma
   domain geometry/feed/load/schema 86), GM4 (solver policy, gating,
   segmentation contract, and result identity), GM3 (experimental gamma
   UI/scene/help/feed detail/reports), GM5 (bounded gamma optimizer and
   numerical/solver QA), and GM6 (B/C evidence, documentation, offscreen QA,
   and closure) are done. The equivalent L/Pi/T network remains the product
   path and the gamma-match track is closed; a future measured gamma reference
   would require a new decision.

Active execution: [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md). Product
direction: [`ROADMAP.md`](ROADMAP.md). Full history:
[`archive/STATUS_HISTORY_2026-12-22.md`](archive/STATUS_HISTORY_2026-12-22.md),
[`archive/STATUS_HISTORY_2026-12-10.md`](archive/STATUS_HISTORY_2026-12-10.md),
and [`CHANGELOG.md`](../CHANGELOG.md).
