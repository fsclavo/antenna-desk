# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed

- **Test duration and flaky-test ledger (2026-12-30).** Added
  `scripts/test_ledger.py` to aggregate pytest JUnit XML into deterministic
  Markdown summaries with suite counts/duration, the slowest tests, and flaky
  candidates across repeated runs; added `docs/TEST_LEDGER.md` with the
  baseline snapshot, generation commands, flaky-test/quarantine policy, and
  duration review guidance; attached `junit.xml` and `test-ledger.md` to the
  coverage job's `test-ledger` artifact; and added 4 unit tests covering
  parsing, slowest/flaky aggregation, Markdown rendering, and CLI output.
  Full solver-required branch-coverage gate: 7,358 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 93.06% (domain 94.46%, reporting
  95.95%, UI 92.19%, critical `main_window.py` 100.00%). Process/QA-only
  change; no product behavior, schema, container, solver, report-format,
  dependency, or numerical-reference change.
- **PDF/HTML content assertions (2026-12-30).** Added
  `tests/ui/pdf_text_support.py`, which extracts rendered text from
  QPdfWriter PDFs by decoding embedded ToUnicode CMaps and text operators, and
  strengthened report/construction PDF and exporter HTML tests to assert
  section headings, solver/status/fingerprint content, pattern cuts and 3D
  pattern labels, diagnostics, Spanish labels, construction records,
  checklist state, preflight findings, BOM totals/currency, multi-view
  captions, and wire schedules. Added 1 new test and expanded existing
  PDF/HTML/construction-dialog assertions. Full solver-required branch-coverage
  gate: 7,354 passed, 1 skipped, 246 solver-marked tests, 63/63 floors, total
  93.06% (domain 94.46%, reporting 95.95%, UI 92.19%, critical
  `main_window.py` 100.00%). Test-only QA change; no product behavior, schema,
  container, solver, report-format, dependency, or numerical-reference change.
- **Real-modal interaction matrix expansion (2026-12-30).** Added timer-driven
  real `QDialog.exec()` coverage for the preferences, feed-line, site-ground,
  loads, and balun-loss dialogs through the `MainWindow` workflows, using a
  shared modal runner and OK/cancel click helpers in
  `tests/ui/test_modal_interaction.py`. Coverage includes preferences
  accept/cancel, feed-line enabled/accept with project persistence, loads
  accept, balun-loss accept, and site-ground accept. Added 6 tests (8 total in
  that module). Full solver-required branch-coverage gate: 7,353 passed, 1
  skipped, 246 solver-marked tests, 63/63 floors, total 93.06% (domain 94.46%,
  reporting 95.95%, UI 92.19%, critical `main_window.py` 100.00%). Test-only
  QA change; no product behavior, schema, container, solver, report-format,
  dependency, or numerical-reference change.
- **Main-window action-binding cleanup and full coverage (2026-12-30).** Added
  `MainWindowActionHost` (typed action attribute mixin) and
  `bind_main_window_actions` in `ui/main_window_actions.py`; replaced the 78
  explicit action assignments in `MainWindow._build_actions` with one binding
  call. `ui/main_window.py` drops from 2,089 to 2,011 lines. Added 2 tests in
  `tests/ui/test_window_actions_binding.py` covering typed field binding and
  the workflow-combo wrapper; both `main_window.py` and
  `main_window_actions.py` reached 100% branch coverage. Full solver-required
  branch-coverage gate: 7,347 passed, 1 skipped, 246 solver-marked tests,
  63/63 floors, total 93.05% (domain 94.46%, reporting 95.95%, UI 92.18%,
  critical `main_window.py` 100.00%). Internal UI refactor plus test-only
  coverage; no behavior, schema, container, solver, report-format, dependency,
  or numerical-reference change.
- **Main-window helper workflow extraction and coverage (2026-12-30).** Moved
  sweep-mode/control initialization, estimate-unavailable messages,
  HexBeam/Cobweb active-band callbacks, HexBeam optimizer band selection,
  geometry-model updates, form binding construction, project dirty marking,
  solver-policy error reporting, validation text, and error dialogs into
  `ui/window_helpers_workflow.py` (174 lines); `MainWindow` keeps wrappers and
  injects `QMessageBox` for error display so monkeypatches stay compatible.
  `ui/main_window.py` drops from 2,161 to 2,089 lines. Added 5 tests in
  `tests/ui/test_window_helpers_workflow.py` covering auto sweep controls,
  random-wire estimate messages, active-band callbacks with real/fake geometry,
  HexBeam fallback/filtered bands, and autosave-disabled dirty marking;
  `window_helpers_workflow.py` reached 100% branch coverage. Full
  solver-required branch-coverage gate: 7,345 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 93.05% (domain 94.46%, reporting
  95.95%, UI 92.17%, critical `main_window.py` 99.91% against its 76.20%
  floor). Internal UI refactor plus test-only coverage; no behavior, schema,
  container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window project-creation workflow extraction and coverage (2026-12-30).**
  Moved suggested/asked project naming, project creation from parameters,
  starting-dimension pristine marking, example opening, and unique variant
  naming into `ui/project_creation_workflow.py` (191 lines); `MainWindow`
  keeps wrappers and injects the input dialog and project creator services so
  existing monkeypatches stay compatible. `ui/main_window.py` drops from
  2,278 to 2,161 lines. Added 2 tests in
  `tests/ui/test_project_creation_workflow.py` covering cancelled examples,
  dipole/vertical/unknown examples, and missing-project/duplicate suffix
  variant naming; `project_creation_workflow.py` reached 100% branch
  coverage. Full solver-required branch-coverage gate: 7,340 passed, 1
  skipped, 246 solver-marked tests, 63/63 floors, total 93.04% (domain 94.46%,
  reporting 95.95%, UI 92.15%, critical `main_window.py` 99.03% against its
  76.20% floor). Internal UI refactor plus test-only coverage; no behavior,
  schema, container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window simulation-spec workflow extraction and coverage (2026-12-30).**
  Moved base/family/typed simulation-spec assembly, model-quality and project
  chain wiring, candidate spec capture, custom sweep options/override and
  replanning, single/band budget fitting, custom pattern-resolution/frequency
  controls, status text, and budget display into
  `ui/simulation_spec_workflow.py` (370 lines); `MainWindow` keeps wrappers.
  `ui/main_window.py` drops from 2,487 to 2,278 lines. Added 5 tests in
  `tests/ui/test_simulation_spec_workflow.py` covering solver capability
  guards, invalid sweep ranges, invalid-model and disabled-pattern budget
  paths, custom sweep/pattern status branches, and budget display/reduction
  paths; `simulation_spec_workflow.py` reached 100% branch coverage. Full
  solver-required branch-coverage gate: 7,338 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 93.01% (domain 94.46%, reporting
  95.95%, UI 92.11%, critical `main_window.py` 97.58% against its 76.20%
  floor). Internal UI refactor plus test-only coverage; no behavior, schema,
  container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window history-pattern workflow extraction and coverage (2026-12-30).**
  Moved pattern-cache release, target detection, lazy/export loading, pattern
  result/failure/finished callbacks, form-change discard prompts, undo/redo,
  history action refresh, snapshots/signatures/run IDs, dirty derivation, and
  history recording into `ui/history_pattern_workflow.py` (238 lines);
  `MainWindow` keeps wrappers and injects `PatternLoadWorker` into pattern
  loading so monkeypatches stay compatible. `ui/main_window.py` drops from
  2,605 to 2,487 lines. Added 7 tests in
  `tests/ui/test_history_pattern_workflow.py` covering running-runner cache
  release, pattern target/current/export guards, runner rejection, loaded
  result guards and other-design updates, failure and pending-finished paths,
  undo/redo guards and discard prompts, broken-stack exceptions, projectless
  run IDs, and history-recording guards; `history_pattern_workflow.py` reached
  100% branch coverage. Full solver-required branch-coverage gate: 7,333
  passed, 1 skipped, 246 solver-marked tests, 63/63 floors, total 92.98%
  (domain 94.46%, reporting 95.95%, UI 92.05%, critical `main_window.py`
  95.97% against its 76.20% floor). Internal UI refactor plus test-only
  coverage; no behavior, schema, container, solver, report-format, dependency,
  or numerical-reference change.
- **Main-window runtime-state workflow extraction and coverage (2026-12-29).**
  Moved auto-sweep/title/provenance updates, latest-result/session lookup and
  materialization, history compaction checks, run-error reporting, band-plan
  helpers, result invalidation, status text, progress helpers, solver short
  name/metadata, and result status keys into `ui/runtime_state_workflow.py`
  (300 lines); `MainWindow` keeps thin wrappers. `ui/main_window.py` drops
  from 2,739 to 2,605 lines. Added 8 tests in
  `tests/ui/test_runtime_state_workflow.py` covering sweep/provenance guards,
  session-backed lookups, session materialization and invalid-design
  filtering, deduplicated run errors, empty band plans and label fallbacks,
  result invalidation guards, status/progress guards, and solver helper
  failures; `runtime_state_workflow.py` reached 100% branch coverage. Full
  solver-required branch-coverage gate: 7,326 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 92.91% (domain 94.46%, reporting
  95.95%, UI 91.93%, critical `main_window.py` 93.05% against its 76.20%
  floor). Internal UI refactor plus test-only coverage; no behavior, schema,
  container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window action-state workflow extraction and coverage (2026-12-29).**
  Moved `_update_actions`, `_workflow_context`, `_update_workflow_ui`,
  `_set_workflow_mode`, `_sync_workflow_controls`, `_on_workflow_combo_changed`,
  `_apply_workflow_mode`, `_on_next_step_action`, and
  `_on_results_tab_changed` into `ui/action_state_workflow.py` (345 lines);
  `MainWindow` keeps wrappers and injects the domain availability helpers so
  existing monkeypatches on `main_window` keep working. `ui/main_window.py`
  drops from 3,008 to 2,739 lines. Added 5 tests in
  `tests/ui/test_action_state_workflow.py` covering missing workflow panels,
  combo/control guards, invalid workflow modes, review paths without a
  selected design, and results-tab marking paths; `action_state_workflow.py`
  reached 100% branch coverage. Full solver-required branch-coverage gate:
  7,318 passed, 1 skipped, 246 solver-marked tests, 63/63 floors, total 92.87%
  (domain 94.46%, reporting 95.95%, UI 91.85%, critical `main_window.py`
  91.42% against its 76.20% floor). Internal UI refactor plus test-only
  coverage; no behavior, schema, container, solver, report-format, dependency,
  or numerical-reference change.
- **Main-window project-state workflow extraction and coverage (2026-12-29).**
  Moved `_restore_project_snapshot`, `_populate_variants`, `_set_variant_combo`,
  `_update_custom_panel`, `_select_design`, `_on_variant_changed`,
  `_show_empty_state`, and `_set_project` into `ui/project_state_workflow.py`
  (424 lines); `MainWindow` keeps wrappers and the
  `history.apply_design` decorator on variant changes. `ui/main_window.py`
  drops from 3,357 to 3,008 lines. Added 12 tests in
  `tests/ui/test_project_state_workflow.py` covering snapshot guards and
  design fallbacks, variant combo population/index guards, custom-panel
  branch paths, missing form bindings, lazy design reads and result lookup
  errors/fallbacks, variant dirty-switch/error paths, and project loading with
  session release, read results, latest project results, recent paths, and
  autosave scheduling; `project_state_workflow.py` reached 100% branch
  coverage. Full solver-required branch-coverage gate: 7,313 passed, 1
  skipped, 246 solver-marked tests, 63/63 floors, total 92.84% (domain 94.46%,
  reporting 95.95%, UI 91.82%, critical `main_window.py` 91.76% against its
  76.20% floor). Internal UI refactor plus test-only coverage; no behavior,
  schema, container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window design-apply workflow extraction and coverage (2026-12-29).**
  Moved `_commit_parameters`, `_apply_fields`, and `apply_design` into
  `ui/design_apply_workflow.py` (139 lines); `MainWindow` keeps the
  `history.apply_design` decorator and thin wrappers. `ui/main_window.py`
  drops from 3,444 to 3,357 lines. Added 4 tests in
  `tests/ui/test_design_apply_workflow.py` covering missing project/design
  guards, empty project name, missing form binding, custom-design attachment
  updates with result invalidation, and validation-error reporting;
  `design_apply_workflow.py` reached 100% branch coverage. Full
  solver-required branch-coverage gate: 7,301 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 92.77% (domain 94.46%, reporting
  95.95%, UI 91.69%, critical `main_window.py` 90.59% against its 76.20%
  floor). Internal UI refactor plus test-only coverage; no behavior, schema,
  container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window feed-matching workflow extraction and coverage (2026-12-29).**
  Moved feed-line configuration, matching-network dialog/design-point/removal
  flows, balun-loss configuration, and the current-balun flag into
  `ui/feed_matching_workflow.py` (308 lines); `MainWindow` keeps history
  decorators and injects the dialog services for existing monkeypatches.
  `ui/main_window.py` drops from 3,653 to 3,444 lines. Added 8 tests in
  `tests/ui/test_feed_matching_workflow.py` covering feed-line and balun-loss
  accept/reject/projectless paths, matching-network defaults and cancel
  review marking, point-creation and removal guards, current-balun no-op and
  projectless paths, and T-network endfed design population;
  `feed_matching_workflow.py` reached 100% branch coverage. Full
  solver-required branch-coverage gate: 7,297 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 92.75% (domain 94.46%, reporting
  95.95%, UI 91.66%, critical `main_window.py` 90.23% against its 76.20%
  floor). Internal UI refactor plus test-only coverage; no behavior, schema,
  container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window event-handler workflow extraction and coverage (2026-12-29).**
  Moved `dragEnterEvent`, `dragMoveEvent`, `dropEvent`, the geometry-panel
  layout-on-show helper, `closeEvent`, and `VNA_SUFFIXES` into
  `ui/window_events_workflow.py` (88 lines); `MainWindow` keeps wrappers and
  still calls `super().showEvent` before the layout helper. `ui/main_window.py`
  drops from 3,706 to 3,653 lines. Added 4 tests in
  `tests/ui/test_window_events_workflow.py` covering local/non-local drag and
  drop paths, one-time show layout initialization, simulating close refusal,
  solver close/capture/save/recovery/undo cleanup, hidden-panel close, and
  ignored save prompts; `window_events_workflow.py` reached 100% branch
  coverage. Full solver-required branch-coverage gate: 7,289 passed, 1
  skipped, 246 solver-marked tests, 63/63 floors, total 92.68% (domain 94.45%,
  reporting 95.95%, UI 91.55%, critical `main_window.py` 89.09% against its
  76.20% floor). Internal UI refactor plus test-only coverage; no behavior,
  schema, container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window window-utility workflow extraction and coverage (2026-12-29).**
  Moved `compact_simulation_history`, `_preferred_form_panel_width`,
  `_update_form_panel_widths`, `_set_language`, `_set_font_size`,
  `_apply_unit_system_to_forms`, `_set_unit_system`, `_on_form_changed`, and
  `_project_name_changed` into `ui/window_utility_workflow.py` (143 lines);
  `MainWindow` keeps thin wrappers. `ui/main_window.py` drops from 3,779 to
  3,706 lines. Added 4 tests in `tests/ui/test_window_utility_workflow.py`
  covering compact-history missing-project/not-compactable/cancel paths,
  splitter expansion, form-change guards, and project-name dirty flows;
  `window_utility_workflow.py` reached 100% branch coverage. Full
  solver-required branch-coverage gate: 7,285 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 92.65% (domain 94.45%, reporting
  95.95%, UI 91.49%, critical `main_window.py` 88.28% against its 76.20%
  floor). Internal UI refactor plus test-only coverage; no behavior, schema,
  container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window geometry-view/panel workflow extraction and coverage
  (2026-12-29).** Moved geometry panel visibility/height helpers, view-mode
  and camera-link handlers, hidden-dimension labels, auto-view selection, and
  height/zoom controls into `ui/geometry_view_workflow.py` (300 lines);
  `MainWindow` keeps thin wrappers. `ui/main_window.py` drops from 3,915 to
  3,779 lines. Added 7 tests in `tests/ui/test_geometry_view_workflow.py`
  covering panel-height edge cases, zero-size collapse, same-state visibility,
  view/camera guards, hidden-dimension non-sequences, auto-view selection, and
  non-numeric zoom/height data; `geometry_view_workflow.py` reached 100%
  branch coverage. Full solver-required branch-coverage gate: 7,281 passed, 1
  skipped, 246 solver-marked tests, 63/63 floors, total 92.64% (domain 94.45%,
  reporting 95.95%, UI 91.47%, critical `main_window.py` 88.24% against its
  76.20% floor). Internal UI refactor plus test-only coverage; no behavior,
  schema, container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window live-tuning/About workflow extraction and coverage
  (2026-12-29).** Moved `show_live_tuning`, `_apply_live_tuning`,
  `show_tuner_matchability`, and `show_about` into
  `ui/live_tuning_workflow.py` (98 lines); `MainWindow` keeps thin wrappers
  and injects dialog services so existing test monkeypatches keep working.
  `ui/main_window.py` drops from 3,959 to 3,915 lines. Added 4 tests in
  `tests/ui/test_live_tuning_workflow.py` covering missing-project/solver/form
  validation, unsupported dimensions, live tuning dialog callback/apply,
  simulation guard, tuner-match missing-result/dialog paths, and About
  version/translation output; `live_tuning_workflow.py` reached 100% branch
  coverage. Full solver-required branch-coverage gate: 7,274 passed, 1
  skipped, 246 solver-marked tests, 63/63 floors, total 92.59% (domain 94.45%,
  reporting 95.95%, UI 91.39%, critical `main_window.py` 87.84% against its
  76.20% floor). Internal UI refactor plus test-only coverage; no behavior,
  schema, container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window frequency-design workflow extraction and coverage
  (2026-12-29).** Moved `design_from_frequency` and
  `scale_geometry_to_frequency` into `ui/frequency_design_workflow.py` (136
  lines); `MainWindow` keeps wrappers with the same history decorators and
  injects dialog services so existing test monkeypatches keep working.
  `ui/main_window.py` drops from 4,043 to 3,959 lines. Added 2 tests in
  `tests/ui/test_frequency_design_workflow.py` covering missing-project,
  form-validation, unsupported-estimator/scaling, dialog-cancel, and
  scale-failure paths; `frequency_design_workflow.py` reached 100% branch
  coverage. Full solver-required branch-coverage gate: 7,270 passed, 1
  skipped, 246 solver-marked tests, 63/63 floors, total 92.53% (domain 94.45%,
  reporting 95.95%, UI 91.29%, critical `main_window.py` 86.33% against its
  76.20% floor). Internal UI refactor plus test-only coverage; no behavior,
  schema, container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window simulation-launch workflow extraction and coverage
  (2026-12-29).** Moved `_on_simulation_phase`, `simulate`,
  `run_convergence_study`, `analyze_bands`, `_start_band_analysis`, and the
  `project_size_action` helper (re-exported by `main_window` for existing
  callers) into `ui/simulation_workflow.py` (356 lines); `MainWindow` keeps
  thin wrappers with the same history decorator and injects worker/dialog
  services so existing test monkeypatches keep working. `ui/main_window.py`
  drops from 4,320 to 4,043 lines. Added 10 tests in
  `tests/ui/test_simulation_workflow.py` covering phase updates, simulation
  guards/solver/apply errors, Yagi mismatch declines/accepts, single-band fan
  simulation, convergence/analyze guards, empty-plan dialogs, band-analysis
  project/same-plan branches, typed family specs, and budget none/warning-
  accepted worker starts; `simulation_workflow.py` reached 100% branch
  coverage. Full solver-required branch-coverage gate: 7,268 passed, 1
  skipped, 246 solver-marked tests, 63/63 floors, total 92.49% (domain 94.45%,
  reporting 95.95%, UI 91.23%, critical `main_window.py` 85.70% against its
  76.20% floor). Internal UI refactor plus test-only coverage; no behavior,
  schema, container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window simulation-results workflow extraction and coverage
  (2026-12-29).** Moved band-analysis progress/finished callbacks, band
  selection, simulation finished/failed callbacks, worker success/failure/
  thread-finished dispatch, and `cancel_simulation` into
  `ui/simulation_results_workflow.py` (207 lines); `MainWindow` keeps thin
  wrappers. `ui/main_window.py` drops from 4,465 to 4,320 lines. Added 6
  tests in `tests/ui/test_simulation_results_workflow.py` covering empty-band
  and missing-project analysis, incomplete-band skipping/recording, pending
  diagnostics, error-result diagnostics/fallback, band-selection guards,
  worker dispatch, and cancel guards; `simulation_results_workflow.py`
  reached 100% branch coverage. Full solver-required branch-coverage gate:
  7,258 passed, 1 skipped, 246 solver-marked tests, 63/63 floors, total 92.42%
  (domain 94.45%, reporting 95.95%, UI 91.11%, critical `main_window.py`
  84.92% against its 76.20% floor). Internal UI refactor plus test-only
  coverage; no behavior, schema, container, solver, report-format,
  dependency, or numerical-reference change.
- **Main-window preferences/solver workflow extraction and coverage
  (2026-12-28).** Moved `_invalidate_results_for_solver_change`,
  `_set_solver_preference`, `_update_solver_status`, `locate_solver`,
  `_current_preferences`, `_save_preferences`, `show_preferences`, and
  `_apply_preferences` into `ui/preferences_workflow.py` (216 lines);
  `MainWindow` keeps thin wrappers and injects `PreferencesDialog` so existing
  test monkeypatches keep working. `ui/main_window.py` drops from 4,614 to
  4,465 lines. Added 7 tests in `tests/ui/test_preferences_workflow.py`
  covering optional-result invalidation, provider/error/close/unchanged solver
  switches, solver-status failures, locate-solver cancel/missing-factory/
  close/same-solver paths, rejected preferences, geometry visibility/height
  branches, and autosave enabled/disabled transitions;
  `preferences_workflow.py` reached 100% branch coverage. Full
  solver-required branch-coverage gate: 7,252 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 92.39% (domain 94.45%, reporting
  95.95%, UI 91.05%, critical `main_window.py` 84.62% against its 76.20%
  floor). Internal UI refactor plus test-only coverage; no behavior, schema,
  container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window optimization workflow extraction and coverage (2026-12-28).**
  Moved `_prepare_optimization`, `optimize_current_design`,
  `_optimizer_band_edges`, `optimize_length`, `synthesize_dimensions`, and all
  element optimizers into `ui/optimization_workflow.py` (580 lines);
  `MainWindow` keeps thin wrappers with the same history decorators and
  injects optimizer dialog/action services so existing test monkeypatches keep
  working. `ui/main_window.py` drops from 5,028 to 4,614 lines. Added 14 tests
  in `tests/ui/test_optimization_workflow.py` covering preparation validation,
  current-design adapter/hexbeam fallbacks, length/synthesis errors and
  cancellation, element-family guards, fan success/apply failures, and
  zs6bkw non-generator/missing-project paths; `optimization_workflow.py`
  reached 100% branch coverage. Full solver-required branch-coverage gate:
  7,245 passed, 1 skipped, 246 solver-marked tests, 63/63 floors, total 92.34%
  (domain 94.45%, reporting 95.95%, UI 90.97%, critical `main_window.py`
  84.23% against its 76.20% floor). Internal UI refactor plus test-only
  coverage; no behavior, schema, container, solver, report-format,
  dependency, or numerical-reference change.
- **Main-window comparison workflow extraction and coverage (2026-12-28).**
  Moved `compare_variants`, `_default_comparison_basis`,
  `_build_comparison_runs`, `_start_comparison`,
  `_on_comparison_progress`, `_on_comparison_finished`,
  `_on_comparison_failed`, and `_cancel_comparison_if_running` into
  `ui/comparison_workflow.py` (241 lines); `MainWindow` keeps thin wrappers
  and injects `ComparisonDialog` so existing test monkeypatches keep
  working. `ui/main_window.py` drops from 5,190 to 5,028 lines. Added 6
  tests in `tests/ui/test_comparison_workflow.py` covering two-design
  gating/dialog signal wiring, missing-project basis/runs errors, frequency
  fallback, start-comparison guards/worker start, progress/finish/failure
  callbacks, and cancel-if-running paths; `comparison_workflow.py` reached
  100% branch coverage. Full solver-required branch-coverage gate: 7,231
  passed, 1 skipped, 246 solver-marked tests, 63/63 floors, total 92.20%
  (domain 94.45%, reporting 95.95%, UI 90.73%, critical `main_window.py`
  82.79% against its 76.20% floor). Internal UI refactor plus test-only
  coverage; no behavior, schema, container, solver, report-format,
  dependency, or numerical-reference change.
- **Main-window construction workflow extraction and coverage (2026-12-28).**
  Moved `edit_loads`, `edit_transmission_lines`,
  `_preflight_report_for_current_design`, `show_preflight`,
  `_handle_preflight_action`, `edit_construction_record`, `edit_bom_costs`,
  and `show_construction_sheet` into `ui/construction_workflow.py` (297
  lines); `MainWindow` keeps thin wrappers with the same history decorators
  and injects dialog classes so existing test monkeypatches keep working.
  `ui/main_window.py` drops from 5,386 to 5,190 lines. Added 5 tests in
  `tests/ui/test_construction_workflow.py` covering loads/lines
  missing-project/form-dirty/cancel paths, preflight report/dialog errors,
  preflight action NONE/unknown/current-widget fallback, construction/BOM
  cancel paths, and geometry OSError fallbacks;
  `construction_workflow.py` reached 100% branch coverage. Full
  solver-required branch-coverage gate: 7,225 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 92.10% (domain 94.45%, reporting
  95.95%, UI 90.56%, critical `main_window.py` 81.32% against its 76.20%
  floor). Internal UI refactor plus test-only coverage; no behavior, schema,
  container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window configuration workflow extraction and coverage (2026-12-28).**
  Moved `show_component_calculators`, `show_materials_reference`,
  `show_feed_chain_budget`, `show_feed_connection`,
  `_refresh_feed_matching_summary`, `edit_installation_profile`,
  `show_site_ground`, and `_refresh_installation_summary` into
  `ui/configuration_workflow.py` (237 lines); `MainWindow` keeps thin
  wrappers with the same history decorators and injects dialog classes so
  existing test monkeypatches keep working. `ui/main_window.py` drops from
  5,524 to 5,386 lines. Added 7 tests in
  `tests/ui/test_configuration_workflow.py` covering calculator seeding,
  materials acceptance without feed line/project, feed-chain errors and
  success, feed-connection/installation/site-ground missing-project paths,
  cancel/unchanged branches, and missing installation widgets;
  `configuration_workflow.py` reached 100% branch coverage. Full
  solver-required branch-coverage gate: 7,220 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 92.02% (domain 94.45%, reporting
  95.95%, UI 90.41%, critical `main_window.py` 80.50% against its 76.20%
  floor). Internal UI refactor plus test-only coverage; no behavior, schema,
  container, solver, report-format, dependency, or numerical-reference
  change.
- **Main-window design-editing workflow extraction and coverage (2026-12-28).**
  Moved `convert_to_custom_wires`, `edit_generator`, `edit_custom_wires`,
  `show_reference_library`, and `show_antenna_advisor` into
  `ui/design_editing_workflow.py` (255 lines); `MainWindow` keeps thin
  wrappers with the same history decorators and injects dialog services so
  existing test monkeypatches keep working. `ui/main_window.py` drops from
  5,698 to 5,524 lines. Added 4 tests in
  `tests/ui/test_design_editing_workflow.py` covering missing-project,
  custom-conversion failure, custom edit cancel/error/success, reference
  library cancel/no-selection/band-plan failure/create failure, and advisor
  cancel/rejected/no-selection branches; `design_editing_workflow.py` reached
  100% branch coverage. Full solver-required branch-coverage gate: 7,213
  passed, 1 skipped, 246 solver-marked tests, 63/63 floors, total 91.98%
  (domain 94.45%, reporting 95.95%, UI 90.34%, critical `main_window.py`
  80.21% against its 76.20% floor). Internal UI refactor plus test-only
  coverage; no behavior, schema, container, solver, report-format,
  dependency, or numerical-reference change.
- **Main-window analysis-tools workflow extraction and coverage (2026-12-28).**
  Moved `edit_measurement_sessions`, `edit_project_journal`,
  `compare_measurements`, `tolerance_robustness`, `parameter_sweep`,
  `guided_experiments`, `tune_measurement`, `edit_measurement`,
  `delete_measurement`, and their support helpers into
  `ui/analysis_tools_workflow.py` (473 lines); `MainWindow` keeps thin
  wrappers with the same history decorators and injects dialog classes so
  existing test monkeypatches keep working. `ui/main_window.py` drops from
  6,017 to 5,698 lines. Added 11 tests in
  `tests/ui/test_analysis_tools_workflow.py` covering missing-project,
  solver, form-validation, cancel, empty-selection, apply-failure, and
  comparison-selection branches; `analysis_tools_workflow.py` reached 100%
  branch coverage. Full solver-required branch-coverage gate: 7,209 passed,
  1 skipped, 246 solver-marked tests, 63/63 floors, total 91.91% (domain
  94.45%, reporting 95.95%, UI 90.23%, critical `main_window.py` 79.77%
  against its 76.20% floor). Internal UI refactor plus test-only coverage;
  no behavior, schema, container, solver, report-format, dependency, or
  numerical-reference change.
- **Main-window import/export workflow extraction and coverage (2026-12-28).**
  Moved `import_vna_data`, `import_vna_paths`, `import_nec_deck`, and
  `import_mmana_file` into `ui/project_import_workflow.py` (134 lines), and
  moved `_current_export_data`, `_design_export_context`,
  `_result_export_context`, `_run_export`, the result/design/geometry/report/
  NEC export handlers, `_current_nec_deck`, and `copy_nec_deck` into
  `ui/project_export_workflow.py` (240 lines); `MainWindow` keeps thin
  wrappers and injects import services so existing test monkeypatches keep
  working. `ui/main_window.py` drops from 6,232 to 6,017 lines. Added 18
  tests in `tests/ui/test_project_import_export_workflow.py` covering
  missing-project/cancel paths, import failures and warnings, export
  failures, and NEC-deck solver/exporter errors; both new modules reached
  100% branch coverage. Full solver-required branch-coverage gate: 7,198
  passed, 1 skipped, 246 solver-marked tests, 63/63 floors, total 91.77%
  (domain 94.45%, reporting 95.95%, UI 89.99%, critical `main_window.py`
  78.71% against its 76.20% floor). Internal UI refactor plus test-only
  coverage; no behavior, schema, container, solver, report-format,
  dependency, or numerical-reference change.
- **Project variant/template workflow coverage (2026-12-28).** Added 13 tests in
  `tests/ui/test_project_variants_workflow.py` covering missing-project, save
  prompt, catalog cancel/empty/unknown selection, selection and apply failures,
  declined confirmation, stacked/dual Yagi material preservation, and
  variant create/rename/delete validation and cancel paths.
  `project_variants_workflow.py` reached 100% branch coverage. Full
  solver-required branch-coverage gate: 7,180 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 91.69% (domain 94.45%, reporting
  95.95%, UI 89.86%, critical `main_window.py` 78.26% against its 76.20%
  floor). Test-only change; no behavior, schema, container, solver,
  report-format, dependency, or numerical-reference change.
- **Main-window variant/template workflow extraction (2026-12-28).** Moved
  `change_template`, `_catalog_context`, `new_antenna_from_key`, `new_antenna`,
  `new_variant`, `rename_variant`, and `delete_variant` into
  `ui/project_variants_workflow.py` (298 lines); `MainWindow` keeps thin
  wrappers with the same history decorators, and catalog dialogs are passed
  from wrappers so tests that monkeypatch `main_window_module` keep working.
  `ui/main_window.py` drops from 6,466 to 6,232 lines. All 210
  template/preset/material/project/undo/advisor tests pass. Full
  solver-required branch-coverage gate: 7,167 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 91.61% (domain 94.45%, reporting
  95.95%, UI 89.73%, critical `main_window.py` 78.26% against its 76.20%
  floor). Internal UI refactor only; no behavior, schema, container, solver,
  report-format, dependency, or numerical-reference change.
- **Project recovery workflow coverage (2026-12-28).** Added three tests to
  `tests/ui/test_project_workflows.py` covering cancel-before-open recent
  actions, restore-missing status updates, autosave form/save failures and
  finished retry state, disabled-recovery clearing, and fallback-to-last-recent
  startup preference. `project_recovery_workflow.py` reached 100% branch
  coverage; `project_open_workflow.py` is 99.15% and `project_save_workflow.py`
  99.35%. Full solver-required branch-coverage gate: 7,167 passed, 1 skipped,
  246 solver-marked tests, 63/63 floors, total 91.61% (domain 94.45%,
  reporting 95.95%, UI 89.72%, critical `main_window.py` 77.81% against its
  76.20% floor). Test-only change; no behavior, schema, container, solver,
  report-format, dependency, or numerical-reference change.
- **Main-window recovery/recent workflow extraction (2026-12-28).** Moved six
  recent-project, autosave, and startup-recovery methods
  (`open_recent_project`, `remove_recent_project`, `_restore_last_project`,
  `_autosave_now`, `_on_autosave_finished`, and `_startup_recovery`) into
  `ui/project_recovery_workflow.py` (86 lines); `MainWindow` keeps thin
  wrappers with unchanged signatures and callbacks. `ui/main_window.py` drops
  from 6,513 to 6,466 lines. All 119 recovery/recent/project/preferences tests
  pass. Full solver-required branch-coverage gate: 7,164 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 91.59% (domain 94.45%, reporting
  95.95%, UI 89.69%, critical `main_window.py` 77.81% against its 76.20%
  floor). Internal UI refactor only; no behavior, schema, container, solver,
  report-format, dependency, or numerical-reference change.
- **Project workflow error-path coverage (2026-12-28).** Added
  `tests/ui/test_project_workflows.py` with 14 tests covering open/read errors
  with `show_error` on/off, design-only recovery reject/error, bind-without-
  design validation, design-read worker start/cancel and callbacks (including
  stale results and band/run hydration), save confirmation and overwrite error
  paths, missing/invalid bundle results, cancellation branches, oversized-project
  prompt choices, and the compacting-session branch. `project_open_workflow.py`
  reached 99.15% and `project_save_workflow.py` 99.35% branch coverage. Full
  solver-required branch-coverage gate: 7,164 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 91.58% (domain 94.45%, reporting
  95.95%, UI 89.69%, critical `main_window.py` 77.70% against its 76.20%
  floor). Test-only change; no behavior, schema, container, solver,
  report-format, dependency, or numerical-reference change.
- **Main-window project-open workflow extraction (2026-12-23).** Moved eight
  opening, read-callback, lazy-design-load, design-only-recovery, and file-pick
  methods (`_open_project_path`, `_bind_project_read`, `_start_design_read`,
  `_on_design_read_succeeded`, `_on_design_read_failed`,
  `_on_design_read_finished`, `_offer_design_only_open`, and `open_project`)
  into `ui/project_open_workflow.py` (156 lines); `MainWindow` keeps thin
  wrappers with unchanged signatures and worker callbacks. `ui/main_window.py`
  drops from 6,614 to 6,513 lines. All 74 project/pattern/bundle/recent tests
  pass and the UI state snapshot remains identical. Full solver-required
  branch-coverage gate: 7,150 passed, 1 skipped, 246 solver-marked tests, 63/63
  floors, total 91.41% (domain 94.45%, reporting 95.95%, UI 89.39%, critical
  `main_window.py` 77.57% against its 76.20% floor). Internal UI refactor only;
  no behavior, schema, container, solver, report-format, dependency, or
  numerical-reference change.
- **Main-window save/bundle workflow extraction (2026-12-23).** Moved 15
  save, design-only save, bundle, oversized-project, confirmation, and
  save-changes methods into `ui/project_save_workflow.py` (458 lines);
  `MainWindow` keeps thin public/private wrappers, retains the
  `history_action` decorator on export, and passes `ExportProjectBundle` /
  `ImportProjectBundle` from the wrappers so existing test monkeypatches keep
  working. `ui/main_window.py` drops from 6,903 to 6,614 lines. All 130
  project/bundle/recovery tests pass and the UI state snapshot remains
  identical. Full solver-required branch-coverage gate: 7,150 passed,
  1 skipped, 246 solver-marked tests, 63/63 floors, total 91.41% (domain
  94.45%, reporting 95.95%, UI 89.40%, critical `main_window.py` 76.77%
  against its 76.20% floor). Internal UI refactor only; no behavior, schema,
  container, solver, report-format, dependency, or numerical-reference change.
- **Main-window UI-builder extraction and dispatch coverage (2026-12-23).**
  Moved the 1,054-line `MainWindow._build_ui` body into
  `ui/main_window_ui.py` as `build_main_window_ui(window)`, with all 172 widget
  attributes declared on `MainWindow` and assigned by the extracted builder so
  `mypy_ui` keeps full attribute checking; `MainWindow._build_ui()` remains a
  thin wrapper. `ui/main_window.py` drops from 7,795 to 6,903 lines. The UI
  state snapshot was verified identical across 4,368–4,377 widgets and 122
  actions per scenario for empty, dipole, and custom windows in English and
  Spanish. Added `tests/ui/test_main_window_internal_dispatch.py` with 10
  focused tests covering every next-step action kind, starting-dimension
  pristine dispatch for all 14 families, and every generator-editing branch
  (seven dialog families plus cancel, error, unknown-generator, and
  no-project paths); this raised critical `main_window.py` coverage from
  74.54% to 76.57% after the extraction. Full solver-required branch-coverage
  gate: 7,150 passed, 1 skipped, 246 solver-marked tests, 63/63 floors, total
  91.42% (domain 94.45%, reporting 95.95%, UI 89.39%, critical
  `main_window.py` 76.57% against its 76.20% floor). Internal UI refactor and
  tests only; no behavior, schema, container, solver, report-format,
  dependency, or numerical-reference change.
- **Main-window action-builder extraction (2026-12-23).** Moved the 214-line
  `MainWindow._build_actions` body into `ui/main_window_actions.py` as
  `build_main_window_actions(window)`, returning a typed `MainWindowActions`
  dataclass of all 78 action-related attributes (actions, workflow map, and
  group). `MainWindow._build_actions()` remains a wrapper assigning them to the
  existing private attributes so `mypy_ui` keeps checking every consumer; the
  explicit `QWhatsThis` re-export stays in `main_window.py` for existing
  monkeypatch-based UI tests. `ui/main_window.py` drops from 7,932 to 7,795
  lines. The UI state snapshot was verified identical across 4,368–4,377
  widgets and 122 actions per scenario for empty, dipole, and custom windows
  in English and Spanish. Full solver-required branch-coverage gate: 7,140
  passed, 1 skipped, 246 solver-marked tests, 63/63 floors, total 91.26%
  (domain 94.45%, reporting 95.95%, UI 89.11%, critical `main_window.py` 76.76%
  against its 76.20% floor). Internal UI refactor only; no behavior, schema,
  container, solver, report-format, dependency, or numerical-reference change.
- **Main-window retranslation extraction (2026-12-23).** Moved the 404-line
  `MainWindow.retranslate` body into `ui/main_window_translation.py` as
  `retranslate_window(window)`, leaving `MainWindow.retranslate()` as a thin
  wrapper and removing now-unused help imports from `main_window.py`.
  `ui/main_window.py` drops from 8,334 to 7,932 lines. The complete UI state
  snapshot was verified identical across 4,368–4,377 widgets and 122 actions
  per scenario for empty, dipole, and custom windows in English and Spanish.
  Full solver-required branch-coverage gate: 7,140 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 91.24% (domain 94.45%, reporting
  95.95%, UI 89.08%, critical `main_window.py` 77.14% against its 76.20%
  floor). Internal UI refactor only; no behavior, schema, container, solver,
  report-format, dependency, or numerical-reference change.
- **Main-window planning helper extraction (2026-12-23).** Extracted the pure
  `MainWindow._preserve_estimate_context` and `_replanned_spec` bodies into
  `ui/estimate_context.py` and `ui/segmentation_planning.py`; `MainWindow`
  keeps thin wrappers with the same private signatures and behavior.
  `ui/main_window.py` drops from 8,563 to 8,334 lines, and the extraction
  removes now-unused domain/application imports from it. Results and errors
  were verified identical across 1,980 estimate-context pairs and 432
  replanned-spec scenarios covering all 38 families and custom-generator
  conversions. Full solver-required branch-coverage gate: 7,140 passed,
  1 skipped, 246 solver-marked tests, 63/63 floors, total 91.23% (domain
  94.45%, reporting 95.95%, UI 89.08%, critical `main_window.py` 78.11% against
  its 76.20% floor). Internal UI refactor only; no behavior, schema, container,
  solver, report-format, dependency, or numerical-reference change.
- **UI translation-table split (2026-12-23).** Reduced `ui/i18n.py` from
  23,272 to 97 lines by moving its 4,465 bilingual entries into nine
  domain-separated modules under `ui/i18n_tables/` (`core`, `design`,
  `analysis`, `optimization`, `diagnostics`, `families`, `help_families`,
  `help_ui`, `help_workflows`). `_TRANSLATIONS` is assembled from those tables
  and re-exported with `Language` (now defined in `ui/language.py`) and
  `Translator` unchanged. The complete key/value mapping was verified
  identical before and after formatting; the duplicate-key AST guard now scans
  every table module and checks total key count against `_TRANSLATIONS`. Added
  the table package to the existing translation-table E501 ignore. Full
  solver-required branch-coverage gate: 7,140 passed, 1 skipped, 246
  solver-marked tests, 63/63 floors, total 91.23% (domain 94.45%, reporting
  95.95%, UI 89.07%). Internal table refactor only; no UI text, behavior,
  schema, container, solver, report-format, dependency, or numerical-reference
  change.
- **Geometry scene-summary extraction (2026-12-23).** Split the 1,331-line
  `_summary` body out of `ui/geometry/builder.py` into
  `ui/geometry/summary_sections.py`: a shared `SummaryContext`, one focused
  helper per antenna family plus generic/finalizer helpers, and the unchanged
  `_summary` wrapper as the public entry point. Summary strings and note
  mutations were verified byte-for-byte identical across 7,612 scenarios
  covering all 38 parameter types in English and Spanish, `DisplayUnits` and
  legacy formatters, plan/elevation/3D modes, multi-band active bands,
  contract cases, legacy `parameters=None`/custom-generator fallbacks, and
  `build_scene` integration. Full solver-required branch-coverage gate:
  7,140 passed, 1 skipped, 246 solver-marked tests, 63/63 floors, total 91.23%
  (domain 94.45%, reporting 95.95%, UI 89.06%). Internal geometry refactor
  only; no behavior, schema, container, solver, report-format, dependency, or
  numerical-reference change.
- **Construction-sheet section extraction (2026-12-23).** Split the
  1,140-line `render_construction_sheet` body into
  `reporting/construction_sheet_sections.py`: a shared render context, section
  builders for dimensions, BOM/hardware, as-built, schedule, coils, checklist,
  figures, evidence, simulation, feed connection, and per-family feed/note
  helpers, with the public `render_construction_sheet` and
  `write_construction_sheet` facade unchanged. Output was verified byte-for-byte
  identical across all 38 parameter types in English and Spanish plus rich
  result, preflight, figure, and imperial-unit scenarios. Added the new module
  to the existing HTML-template E501 ignore. Full solver-required
  branch-coverage gate: 7,140 passed, 1 skipped, 246 solver-marked tests, 63/63
  floors, total 91.20% (domain 94.45%, reporting 95.95%, UI 88.99%). Internal
  reporting refactor only; no behavior, schema, container, solver,
  report-format, dependency, or numerical-reference change.
- **Registry-derived layout/help/catalog and docs drift guards (2026-12-22).**
  Added source-derived form and dialog layout coverage guards, including
  `CobwebDialog` in the generator layout matrix and a wider 820 px initial size
  for Spanish/large-font fit; added parameter-type-derived catalog entry/label
  checks; added schema-migration range and coverage-floor count guards against
  the actual reader, script, quality-gate table, and STATUS baseline; refreshed
  the UI help style guide. Full solver-required branch-coverage gate: 7,140
  passed, 1 skipped, 246 solver-marked tests, 63/63 floors, total 91.18%
  (domain 94.45%, reporting 95.73%, UI 88.99%). UI layout guard and test/doc
  changes only; no solver, schema, container, report-format, dependency, or
  numerical-reference change.
- **Exhaustive Apply Best adapter coverage (2026-12-22).** Added a
  family-parameterized adapter test that builds each supported optimizer's
  simulation spec, applies perturbed parameters through its UI adapter, commits
  the design, and verifies the selected form and stored project preserve the
  optimized field for all 34 supported families. Full solver-required
  branch-coverage gate: 7,091 passed, 1 skipped, 246 solver-marked tests, 63/63
  floors, total 91.18% (domain 94.45%, reporting 95.73%, UI 88.98%). Test-only
  change; no product behavior, schema, container, solver, report-format,
  dependency, or numerical-reference change.
- **Dynamic-button and toolbar help accessibility (2026-12-22).** Added help
  and accessible text to EndFed preset buttons, Moxon reference preset, custom
  panel actions, Loads/transmission/component-calculator/convergence/
  live-tuning/tuner/preferences actions, and toolbar action buttons; fixed the
  dipole family row tooltip; and expanded the help-coverage matrices to every
  concrete form plus a generic app-button guard across forms, dialogs, and tool
  dialogs. Full solver-required branch-coverage gate: 7,090 passed, 1 skipped,
  246 solver-marked tests, 63/63 floors, total 91.18% (domain 94.45%,
  reporting 95.73%, UI 88.98%). UI help and tests only; no solver, schema,
  container, numerical-reference, or report-format change.
- **Menu, StartPage, and polar-view help accessibility (2026-12-22).** Added
  bilingual help and accessible text for every menu and submenu plus previously
  missing menu actions; added help for StartPage example actions and the empty
  recent-projects state; and added accessible names, tooltips, What's This,
  accessible descriptions, and live language refresh to polar pattern views.
  Added menu/StartPage/polar accessibility tests. Full solver-required
  branch-coverage gate: 7,074 passed, 1 skipped, 246 solver-marked tests, 63/63
  floors, total 91.18% (domain 94.45%, reporting 95.73%, UI 88.98%). UI help and
  tests only; no solver, schema, container, numerical-reference, or
  report-format change.
- **RF-domain edge-path coverage (2026-12-22).** Added tests for N-port
  feed-network branch validation, loss groups, Wilkinson/hybrid option
  validation, and half-wave lines; tuner E-series/Pi/T realization, best-effort
  sweep, and range edge paths; sweep/budget/band-result validation and
  summaries; feed-point/source validation; terminated-loop construction notes
  and reactive terminations; and construction-package notes, coil/trap rows,
  preflight statuses, and PNG fallback. Added 98.80 floor for
  `domain/antennas/feed_network.py` (measured 99.86%), 97.70 for
  `domain/design/sweep.py` (measured 98.74%), and 99.00 floors for
  `domain/antennas/feed.py`, `domain/design/tuner.py`,
  `domain/simulation/band_result.py`, `domain/simulation/budget.py`,
  `reporting/terminated_loop_reporting.py`, and
  `ui/construction_package.py` (all 100.00%). Full solver-required
  branch-coverage gate: 7,070 passed, 1 skipped, 246 solver-marked tests,
  63/63 floors, total 91.17%. Test and quality-gate changes only; no product
  behavior, schema, container, solver, report-format, dependency, or
  numerical-reference change.
- **Length-optimizer edge-path coverage (2026-12-22).** Added tests for
  length-spec limits, empty evaluators, reactance lower-bound and
  non-monotonic scan brackets, cancellation during endpoint/scan/loop
  refinement, interpolation fallback/errors, target-impedance cancellation and
  invalid evaluations, SWR coarse/refinement/error/tolerance paths,
  bandwidth/gain/efficiency/balanced cancellation and invalid-metric paths,
  and rank ordering across objectives. Added 96.90 floor for
  `domain/optimization/length.py` (measured 97.98%). Full solver-required
  branch-coverage gate: 7,040 passed, 1 skipped, 246 solver-marked tests,
  55/55 floors, total 90.83%. Test and quality-gate changes only; no product
  behavior, schema, container, solver, report-format, dependency, or
  numerical-reference change.
- **Optimizer-core coverage (2026-12-22).** Added tests for optimizer
  descriptor validation (weights, keys, hooks, variables, initial values,
  objectives, start points), multi-variable bounded search
  validation/cancellation/budget/candidate edge paths, antenna Y-matrix
  port/index/run/missing-port errors, and dipole-length optimization missing
  sweep/far-field rejection, cancelled/error solver results, far-field gain
  extraction, sensitivity skips/cancellation, and unsupported-parameter
  conversion errors. Added 99.00 floors for
  `domain/optimization/descriptor.py` and
  `application/use_cases/optimize_dipole_length.py` (both 100%), 97.80 for
  `domain/optimization/multi_variable.py` (measured 98.88%), and 94.30 for
  `application/feed_network_y.py` (measured 95.35%). Full solver-required
  branch-coverage gate: 7,030 passed, 1 skipped, 246 solver-marked tests,
  54/54 floors, total 90.68%. Test and quality-gate changes only; no product
  behavior, schema, container, solver, report-format, dependency, or
  numerical-reference change.
- **Residual domain/UI coverage (2026-12-22).** Added tests for OCFD
  frequency prefill, band-plan, and accept validation; recent-project actions
  and start-page synchronization; optimizer constraint validation and
  violation math; simulation-run band/batch invariants; two-port
  singular/degenerate inputs; DL6WU reference bounds; localization without a
  labeler and empty HTML labels; and inverted-L custom-geometry rejection.
  Added 99.00 floors for `ui/dialogs/ocfd_dialog.py`, `ui/recent_actions.py`,
  `domain/optimization/constraints.py`, `domain/simulation/run.py`,
  `domain/design/yagi_reference.py`, and `reporting/localization.py` (all
  100%), plus 91.00 for `domain/antennas/inverted_l.py` (measured 92.00%) and
  92.10 for `domain/antennas/two_port.py` (measured 93.18%). Full
  solver-required branch-coverage gate: 7,012 passed, 1 skipped, 246
  solver-marked tests, 50/50 floors, total 90.56%. Test and quality-gate
  changes only; no product behavior, schema, container, solver, report-format,
  dependency, or numerical-reference change.
- **Domain, reporting, and DXF coverage (2026-12-22).** Added tests for
  comparison height/ground mapping across dual-polarization Yagi, eggbeater,
  trapped vertical, fan/inverted-V, and native-height helpers; managed
  dimension rows for every family including conditional rows; evidence-claim
  validation; feed-connection terminal lookup; HTML empty-data/lobe fallbacks;
  and DXF scene, dimension, angular, and text-fallback exports. Added floors
  for `domain/design/comparison.py` (96.20; measured 97.24%) and 99.00 floors
  for `domain/antennas/dimensions.py`,
  `domain/antennas/feed_connection.py`, `domain/design/evidence_claims.py`,
  `reporting/html_report.py`, and `ui/geometry/dxf_export.py` (all 100%). Full
  solver-required branch-coverage gate: 6,991 passed, 1 skipped, 246
  solver-marked tests, 42/42 floors, total 90.45%. Test and quality-gate
  changes only; no product behavior, schema, container, solver, report-format,
  dependency, or numerical-reference change.
- **UI/export reliability and content coverage (2026-12-22).** Added direct
  tests for exporter cancellation, suffix normalization, band branches, and
  no-result errors; startup/composition-root wiring and NEC deck export;
  construction-sheet HTML/PDF/package exports including error handling; and
  Flower Pot/End Fed dialog validation and band-plan flows. Added 99.00 floors
  for `ui/app.py`, `ui/exporters.py`,
  `ui/dialogs/construction_dialog.py`, `ui/dialogs/flower_pot_dialog.py`, and
  `ui/dialogs/endfed_dialog.py` (all 100%). Full solver-required
  branch-coverage gate: 6,957 passed, 1 skipped, 246 solver-marked tests,
  36/36 floors, total 90.29%. Test and quality-gate changes only; no product
  behavior, schema, container, solver, report-format, dependency, or
  numerical-reference change.
- **Quality audit closure and coverage floor ratchet (2026-12-22).** Full
  solver-required branch-coverage gate passed: 6,914 passed, 1 skipped, 246
  solver-marked tests, all 31 coverage floors, total 90.01%. Raised the nine
  critical worker floors covered by the new tests to 95.80–99.00 with owner
  approval; compacted the `STATUS.md` current-state block into archived
  history and added the UI-importer architecture ratchet. Documentation, test,
  and quality-gate changes only; no product behavior, schema, container,
  solver, report-format, dependency, or numerical-reference change.
- **Worker and module-entrypoint test coverage (2026-12-22).** Added direct
  tests for comparison, convergence, parameter-sweep, robustness, tuning,
  pattern-load, project read/design-read, project write (including reopen and
  write failures), and project bundle export/import workers, plus a
  `python -m antennadesk --version` entrypoint check. Test-only change; no
  product behavior, schema, container, solver, report-format, dependency, or
  numerical-reference change.
- **Windows lazy-compaction quarantine removed (2026-12-21).** Removed the
  Windows-only skip from `test_compaction_with_a_lazy_session_does_not_materialize`,
  added an explicit 60 s per-test timeout, and updated the quality-gate
  meta-guards and docs. Issue #11 is closed after Windows 3.12 and 3.13 CI
  passed on the unquarantined test; test-only change with no product behavior,
  schema, container, solver, report-format, dependency, or numerical-reference
  change.
- **Windows recovery-flow offscreen stall mitigation (2026-12-21).** Waited
  for the complete recovery metadata and a joined background autosave writer
  before constructing the restored `MainWindow` or closing in
  `tests/ui/test_recovery_flow.py`. The 0.28.0 and 0.28.1 Windows offscreen
  stalls occurred while that writer was still active during Qt widget
  construction (`QComboBox.addItem`). Test-only change; no product behavior,
  schema, container, solver, report-format, dependency, or numerical-reference
  change.

## [0.28.1] - 2026-12-21

### Changed

- **Mutation survivor refresh (2026-12-21).** Added boundary and
  normalization tests for `DesignIntent.trapped_vertical_bands_hz` (1/5 band
  counts, non-positive/duplicate bands, sorted float tuples). Re-audited the
  mutation allowlist after CW4–CW6 added `DesignIntent` fields and shifted
  positional mutant ids: the current 109 documented non-behavioral survivors
  are 104 message/name/typing-only, 2 equivalent, and 3 defensive guards, with
  a fresh local baseline of 562 total, 453 killed, 109 survived, 0 not
  checked, and 100.00% behavioral score. `scripts/check_mutation_results.py`
  now also rejects allowlist entries that are not survivors in the artifact.
  No production code, schema, container, solver, report-format, dependency, or
  numerical-reference change.
- **Windows CI UI test batch hardening (2026-12-21).** Moved
  `tests/ui/test_recovery_flow.py` into its own 180 s CI batch, ran each
  `tests/ui/test_main_window_*.py` file in its own 180 s process, and split the
  remaining general UI files into bounded batches of at most 8 files per 240 s
  process after repeated Windows 3.12 offscreen stalls during the 0.28.0
  release-preparation CI. Added quality-gate meta-guards and documented the
  bounded batches in `QUALITY_GATES.md`; all tests still run on every platform
  with no behavior change.

## [0.28.0] - 2026-12-18

### Added

- **Yagi gamma-match evidence, documentation, QA, and closure, GM6 (2026-12-18).**
  Recorded the experimental Yagi gamma match as **B** in the evidence registry
  for the Cebik 28 MHz published-model comparator and **C** for the product
  geometry/optimizer/feed/segmentation/UI, with no level A claim, no measured
  gamma reference, and no accuracy claim; the persistent NEC-4/corrected-
  MININEC method split and the 18-case GM1 tolerance result are documented for
  English and Spanish evidence. Updated `VALIDATION_PLAN`, `EVIDENCE_AUDIT`,
  `USER_GUIDE`, `DOMAIN_MODEL`, `ROADMAP` item 6, the deferred table,
  ADR-0036/0060/0069 cross-links, `GEOMETRY_PRESENTATION`, `CHANGELOG`, and
  `STATUS`. Ran the offscreen EN/ES × light/dark × 125%/150% gamma QA matrix
  covering the Yagi editor, feed-connection detail, family optimizer dialog,
  and main-window gamma scene, plus the solver-required full gate and real
  `nec2c`/optional MoMWire solver QA. Closed the gamma-match track with the
  equivalent L/Pi/T network as the default product path; no schema, container,
  default-solver, catalog-route, or numerical-reference change, and no release
  or tag was created by GM6.
- **Yagi gamma-match optimizer and numerical QA, GM5 (2026-12-18).**
  Extended the Yagi family optimizer descriptor with bounded gamma rod-length,
  spacing, rod-diameter, and capacitance variables (the capacitance uses a
  farad-scale step/span and all variables keep valid initial values inside
  their bounds). Added positive, rod-length, spacing-clearance, and mast/guy
  collision constraints, rejecting invalid candidates before any solver call
  while preserving the fixed junction-aligned gamma segmentation. Removed the
  obsolete gamma-unavailable registry reason, added EN/ES constraint and
  context messages, and gated the main-window family and legacy Yagi element
  optimizer actions on solver policy so `nec2c` fails explicitly before a
  dialog opens. Added registry/field-coverage/matrix, bounds/collision,
  budget/determinism, Apply Best dialog/UI, deterministic Cebik convergence/
  sensitivity, real `nec2c` rejection, and optional real MoMWire deterministic
  solver QA. No schema, container, default-solver, catalog-route, or
  numerical-reference change; gamma remains experimental with no measured
  reference.
- **Yagi gamma-match UI, scene, feed detail, and reports, GM3 (2026-12-18).**
  Added the experimental gamma choice and conditional rod-length, spacing,
  rod-diameter, and series-capacitance fields to the Yagi match selector,
  with unit-aware validation and EN/ES labels/help/manifest entries replacing
  the old "gamma not modeled" note with the experimental MoMWire-only policy
  and equivalent L/Pi/T fallback. Rendered the canonical split driven
  element, gamma rod, center/far connectors, ideal source, and series
  capacitor in the geometry scene, with gamma-aware element spans/centers,
  rod and spacing dimensions, default-view coverage, and an experimental/no-
  measured-reference summary note. Added `FeedTopology.GAMMA` constructive
  terminals and connections (center conductor to gamma rod through the series
  capacitor; shield/return to driven-element center; far connector shorting
  rod to element), plus gamma schematic labels and notes and ADR-0036
  implementation status. Added gamma rod/spacing/diameter/capacitance, feed
  topology, solver limitation, and reference-status rows to the design
  summary, construction sheet, HTML/PDF report, ZIP package, and wire
  schedule/BOM CSV exports. No schema version change, default-solver change,
  catalog route, or measured gamma reference.
- **Yagi gamma-match solver policy and result identity, GM4 (2026-12-18).**
  Added model-level solver capability requirements
  (`SolverRequirement.FULL_WAVE_GAMMA_MATCH`) and
  `SolverCapabilities.supports_full_wave_gamma_match`: MoMWire advertises the
  experimental gamma path while `nec2c` rejects a gamma run before solving with
  an explicit diagnostic, no auto-switch, and no fallback, recommending the
  equivalent L/Pi/T matching network. MoMWire gamma runs carry the
  experimental/`bs2` warning. Added fixed junction-aligned gamma segmentation
  overrides (driven split 50/50, rod 10, equal odd connectors 3/3, reflector
  100), preserved explicit overrides through model-quality resolution, and
  reject missing or invalid gamma overrides; the extended thin-wire kernel
  choice is surfaced as a warning. Added solver-policy gates to simulation,
  band analysis, comparison, and optimization (gamma optimization remains
  explicitly unavailable until its descriptor slice); switching the application
  solver clears cached results and comparisons; results, reports, and CSV
  exports record solver name, version, basis, engine, and experimental status;
  fixed `NEC2C_CAPABILITIES.supports_loads`. No default-solver change, schema
  version change, or numerical-reference change.
- **Yagi gamma-match domain geometry and schema, GM2 (2026-12-18).** Added
  `YagiMatchType.GAMMA`, `match_rod_diameter_m` and `match_capacitance_f`
  fields with heuristic positive defaults, and the canonical gamma assembly:
  split driven element, gamma rod, center/far connectors, feed on the center
  connector, and a managed series capacitor load. Added validation for straight
  driven elements, rod length/spacing/radii clearance, positive fields, rotated
  vertical geometry, and mast/guy clearance; gamma is rejected in stacked and
  dual-polarization Yagis. Added additive schema 86 payload fields/migration,
  round-trip tests, and regenerated the example container at schema 86. No UI,
  solver policy, optimizer, report, or numerical-reference change yet.
- **Yagi gamma-match evaluation, GM1 (2026-12-17).** Added the reproducible
  Cebik 28 MHz product-builder convergence and geometry-sensitivity spike plus
  ADR-0069, selecting decision A: an experimental MoMWire-only full-wave gamma
  option while the equivalent L/Pi/T network remains the product path. Recorded
  the persistent NEC/MININEC method split, segmentation requirements, and
  product-path gaps; no production code, schema, solver default, or numerical
  reference changed.

## [0.27.0] - 2026-12-17

### Added

- **Collapsible geometry panel, UX82 (2026-12-16).** Added a collapse chevron
  to the geometry controls, a slim always-visible Geometry restore bar, and a
  checkable **View → Show geometry panel** action with `Ctrl+Shift+G`. The
  collapsed state and last expanded height persist per user in `UiPreferences`
  / `QSettings` (defaults expanded and 350 px; height clamped to 200–2000 px
  and to the available splitter height while keeping results usable). Toggling
  touches no project, undo, design, scene, camera, zoom, solver, or numerical
  value; geometry PNG/SVG/PDF/DXF exports, HTML/PDF reports, and the
  construction sheet remain valid when the pane is collapsed or hidden before
  first show. Added EN/ES strings, help and manifest entries, offscreen QA, and
  focused behavior/export/preferences tests.

## [0.26.0] - 2026-12-16

### Added

- **Eggbeater / turnstile family, CW6 (2026-12-15).** Added
  `EggbeaterParameters` for the eggbeater primary (two orthogonal vertical
  full-wave 16-segment circular-polygon loops with an ideal 90° source pair and
  optional eight-radial reflector) and turnstile variant (two crossed
  horizontal dipoles with a lossless 70 Ω quarter-wave phase line). Added the
  published generic M2 EB-432/RK70CM 70 cm, derived M2 EB-144/RK2M 2 m, and
  Cebik 50.5 MHz turnstile presets (exact printed geometry; 2 m loop
  circumference derived from the 28 in width), schema 85 additive payload with
  an 84->85 migration, round-trip, and regenerated example container. Added
  catalog and Change Template routes, inline editor/dialog with variant/preset
  selection and conditional reflector/phase-line controls, aligned-segmentation
  band simulation spec, reference-scaled/heuristic variant-aware estimator,
  family optimizer (loop/dipole geometry, height, crossing separation,
  reflector, ideal source/phase line, radius; common objectives plus maximum
  CP gain default and minimum axial ratio, with the whole-pattern skyward/
  horizon limitation stated), plan/elevation scene with dashed phase-line
  overlay and reflector radial inset, summary/construction reporting and BOM
  rows, EN/ES help/validation/report text, evidence row/claims, and real
  `nec2c` 70 cm/2 m eggbeater and Cebik turnstile QA documenting the ideal
  harness, RHCP phase sign, matched-condition deltas, and no absolute gain/AR
  or satellite-link claim. No existing solver default or numerical reference
  changed.
- **Trapped multiband vertical family, CW5 (2026-12-15).** Added
  `TrappedVerticalParameters` with generic 2–4 band frequencies, one vertical
  radiator, ordered ideal parallel RLC traps, radial groups, optional top hat
  and loading coil, base height, ground, material, and radius. Added the
  published generic I3RKE 40/20 m and Antentop/K2GU 4B-W3DZZ 40/20/15/10 m
  presets (exact printed L/C; 4B-W3DZZ base height derived from the 45°
  counterpoise geometry), schema 84 additive payload with an 83->84 migration,
  round-trip, and regenerated example container. Added catalog and Change
  Template routes, inline editor/dialog with band field, trap and radial-group
  tables, and top-hat/coil controls; trap-aligned multiband simulation spec and
  band-analysis replanning; reference-scaled/heuristic estimator; family
  optimizer with SWR/efficiency objectives and no gain/F/B/RDF/pattern
  objectives; elevation/plan scene with trap/radial/top-hat geometry, semantic
  dimensions, markers, and radial-span inset; summary/construction reporting
  and BOM rows; EN/ES help and validation translations; evidence rows/claims;
  and real `nec2c` two/four-band QA documenting ideal-trap conditioning,
  segmentation stability, and source-condition deltas. Trap Q/loss, base
  matching networks, and commercial brand geometry are not modeled and no
  absolute gain or pattern claim is made. No existing solver default or
  numerical reference changed.
- **Terminated receiving-loop family, CW4 (2026-12-15).** Added
  `TerminatedLoopParameters` with the grounded K9AY quasi-delta and the
  ground-independent Flag rectangle and Pennant triangle variants, published
  QST 1997 and K6SE/WA1ION presets (390/560/470 Ω K9AY termination, ~900 Ω and
  16:1 transformer for Flag/Pennant, 9:1 K9AY transformer), exact geometry in
  metres, ideal series termination reactance, azimuth, material, and ground.
  Schema 83 adds the additive payload with an 82->83 migration, round-trip, and
  regenerated example container. Added catalog and Change Template routes,
  inline editor/dialog, elevation scene with canonical loop and K9AY
  ground-return wires, feed/termination markers and semantic dimensions,
  summary/construction report builders and BOM rows, reference-scaled
  estimator with out-of-range heuristic warning, family optimizer with
  receiving-directivity and rear-null-depth objectives and the documented
  0.31 λ wire-size constraint, EN/ES help and validation translations,
  evidence rows/claims, and real `nec2c` K9AY 160/80 m RDF and
  termination-sweep plus Flag/Pennant RDF QA. The K9AY base node is modeled
  about 1 ft above ground per QST construction text with a short ground-return
  wire; the GN 0 finite-ground approximation is documented as a limitation
  versus the reference Sommerfeld model, and absolute gain or exact
  null-depth is not claimed. No existing solver default or numerical
  reference changed.

## [0.25.0] - 2026-12-15

### Added

- **Phased two-element beam family, CW3 (2026-12-15).** Added
  `PhasedBeamParameters` for the ZL Special and HB9CV variants with published
  Cebik/Rothammels and DK7ZB reference presets, phase-line Z0/VF/length, ideal
  HB9CV source ratio/phase, polarization, height, material, and ground. The ZL
  Special uses a single feed at the forward element center and a reversible
  ideal lossless phase line; HB9CV geometry uses ideal sources with the
  gamma/Tee/capacitor match explicitly not modeled. Schema 82 adds the additive
  payload with an 81->82 migration, round-trip, and regenerated example
  container. Added the catalog/Change Template routes (ZL Special and HB9CV),
  inline editor and dialog, plan/elevation scene with dashed phase-line
  overlay, construction sheet/report builders, reference-scaled estimator,
  ZL Special family optimizer (HB9CV explicitly unavailable), EN/ES help and
  validation translations, evidence rows/claims, and real `nec2c` reference QA
  for the Cebik ZL Special two-source/transmission-line model and HB9CV
  ideal-source pattern limits. No existing solver default or numerical
  reference changed.

## [0.24.0] - 2026-12-15

### Added

- **Quagi family, CW2 (2026-12-14).** Added `QuagiParameters` with square
  loop reflector/driven elements, linear directors on a nonconductive boom,
  separate loop/director radii, polarization, height, azimuth, material, and
  ground. Six published presets cover the 2 m WB4WEN-derived 7/8-element
  Cebik models, the ARRL Handbook 7-element model, the N6NB original 8-element
  144.5/147 MHz tables, and the 70 cm ARRL Table 19 15-element design. Schema
  81 adds the additive payload with an 80->81 migration and round-trip; the
  catalog, Change Template, inline editor, scene, construction sheet, evidence
  row, estimator (`quagi.published_reference_scaled` in 144–148 and
  420–450 MHz, heuristic outside), and available family optimizer (loop sides,
  driven spacing, director lengths/gaps, height, radii, ground clearance, and
  boom constraint) are wired in. EN/ES help and validation translations are
  included. Solver QA covers the Cebik 2 m SWR/F/B trends, the N6NB 8-element
  measured-gain window, and the 70 cm Table 19 geometry as an engine baseline
  only; no existing solver default or numerical reference changed.

## [0.23.0] - 2026-12-14

### Changed

- **Scientific evidence and convergence guard, EV1 (2026-12-14).** Corrected
  the Cobweb evidence row to remove the untested bandwidth and gain tolerances,
  leaving only the resonance, pre-balun resistance, and SWR regression claims
  covered by solver tests. Convergence now compares SWR by relative change;
  the canonical solver gate uses the full four-density ladder (dipole
  converged; radial vertical and Yagi accepted marginal with a refined ladder
  verifying convergence). Defined finite-ground directivity as
  structure-corrected total directivity from the NEC power budget and added a
  finite-ground budget/pattern test. Lowered ZS6BKW to B with a documented
  nec2c regression tolerance and source-stub warning, and renamed the LPDA
  impedance check as a nec2c baseline while keeping published gain/F/B and
  current checks. Added evidence reference types
  (`measurement`/`published_model`/`analytical`) to confidence and report
  rows, plus a claims-to-tests manifest and guard. The hardware measurement
  remains explicitly blocked. No solver, schema, container, or numerical
  reference change.
- **Data robustness and recovery, PF5 (2026-12-14).** Autosave now uses an
  epoch/generation gate: an explicit save or close discards queued snapshots,
  ignores late worker callbacks, waits for the active write, and only then
  removes recovery files, so a slow writer cannot recreate an obsolete
  recovery. `ProjectSession.release_cached_patterns()` drops pattern-bearing
  summaries and the main window calls it on design switches and close.
  `open_session()` enforces the total expanded limit from the manifest,
  including patterns, before reading any deferred run. Portable bundles reject
  case-insensitive duplicate ZIP entries and asset paths. Atomic project,
  recovery, and bundle replaces flush the parent directory on a best-effort
  basis after `os.replace`. No schema, container-version, solver, or
  numerical-reference change.
- **Visible product correctness, UX83 (2026-12-14).** Converted the remaining
  human-readable report lengths to the display-unit policy: trap sections and
  positions, OCFD feed offset, loaded-dipole/end-fed/vertical coil positions,
  Yagi tapered tips, end-fed feed section/return/counterpoise, top-hat radius,
  radial tips, as-built values, hardware BOM quantities/units, and coil/trap
  positions. Construction notes now format nested and preformatted lengths
  consistently without rewriting unrelated `dB/100 m` references; internal BOM
  unit costs follow the report length unit while line totals and stored
  per-metre costs stay canonical. Lowered the main-window minimum to 880×460
  logical pixels and tested 1366×768 at 100/125/150% scaling so the toolbar,
  design actions, and status bar remain reachable. Added Spanish boundary
  translations for family and parameter-validation errors (no raw
  `error.*`/`help.*` keys or English domain phrases) and explicit singular /
  plural catalog forms (`1 wire`/`1 hilo`), plus an identical-EN/ES allowlist
  and Spanish style guard. No canonical value, schema, container, solver, or
  numerical-reference change.
- **Quality-gate and trust track, QG3 (2026-12-14).** Added the central solver
  gate: a defined-but-invalid `NEC2C` is a failure instead of a skip, a genuinely
  unset value skips only outside `ANTENNADESK_REQUIRE_SOLVER=1`, and the flag
  fails on deselected or skipped solver-marked tests. The solver mark now lives
  in `tests/support/solver_gate.py` and all solver modules use it; the Coverage
  and Solver integration CI jobs set the flag and the release preflight verifies
  it. Added the additive run-frequency invariant: duplicate `frequency_hz`
  values with far-field snapshots are rejected before atomic save and on read,
  with no schema/container version change. Added a real `nec2c`
  create→simulate→save→reopen→HTML-report acceptance test asserting finite
  positive impedance, exact reload equality, fingerprint/design/R-X content,
  and no raw keys or placeholders. Full gate with the strict solver flag:
  6,065 passed, 1 skipped; all 31 coverage floors passed (total 89.62%,
  persistence 95.69%); 215 solver-marked tests ran with zero skips. No solver
  result, schema, container, report-format, or numerical-reference change.
- **Quality-gate and trust track, QG2 (2026-12-14).** Repaired the weekly
  mutation job: disabled pytest-qt for the domain-only selection so no Qt
  runtime libraries are needed, replaced the hand-maintained `also_copy` list
  with the whole `src/antennadesk` package copy, removed `continue-on-error`
  and `|| true`, and added `scripts/check_mutation_results.py` plus
  `tests/unit/test_mutmut_config.py` to reject empty, malformed, `not checked`,
  or zero-killed artifacts. Three fresh local runs: 523 mutants, 429 killed,
  94 survived, 0 `not checked`, 25-28 s, byte-identical results; full gate
  6,054 passed, 1 skipped, all 31 coverage floors passed. Three consecutive
  repaired CI runs (`49386926880`, `49386939731`, `49386952314`) then scored
  the same 523/429/94 with 0 `not checked` and byte-identical artifacts; the
  script now enforces a 100% behavioral mutation-score floor after excluding
  the 94 documented non-behavioral survivors in
  `scripts/mutation_excluded_mutants.txt`, closing QA3. Final threshold gate:
  6,141 passed, 1 skipped; all 31 coverage floors passed. No solver, schema,
  container, report-format, or numerical-reference change.
- **Quality-gate and trust track, QG1 (2026-12-14).** Added dev-only
  `pytest-timeout` with a bounded per-test timeout, thread method,
  `faulthandler_timeout`, and explicit solver/UI overrides; quarantined the
  known Windows offscreen lazy-compaction hang with issue #11 and added a
  smaller non-hanging parity test. Added `release-preflight` and
  `scripts/check_required_checks.py` so a tag cannot publish unless its
  required CI checks are green, configured `main` branch protection and `v*`
  tag protection, calibrated the combined line+branch coverage gate with
  `--precision=2` and per-package/critical-file floors, and added
  `docs/QUALITY_GATES.md` plus workflow/documentation meta-guards. Added the
  missing persistence validator/error-path tests (persistence coverage
  91.39% -> 95.71%; full gate 6,048 passed, 1 skipped; all 31 coverage
  floors passed). No solver, schema, container, report-format, or
  numerical-reference change.
- **AQ10 per-layer registries, slice 1 (2026-12-13).** Added
  `domain/antennas/family_manifest.py` with one metadata record per parameter
  type for antenna type, family, and template identity; added a bounded
  parameter/payload registration table in `persistence/schema.py`; and replaced
  the main window's parallel form-panel, binding, retranslate, and unit-system
  lists with one `FormPanel` registry. The registry guards cover the full
  parameter union, unique payload/antenna IDs, and round-trip identity. No
  behavior, solver, schema, container, report-format, or numerical change.
- **AQ10 reporting registry, slice 2 (2026-12-14).** Added a bounded
  `reporting/family_reporting.py` registry and extracted the Cobweb summary and
  construction builders into `reporting/cobweb_reporting.py`; the folded
  dipole is registered through the same table. Shared report functions keep the
  existing output and the remaining families stay on the documented
  extract-on-touch path. Moved the shared `ground_text` formatter into
  `reporting/formatting.py`. No behavior, solver, schema, container,
  report-format, or numerical change.
- **AQ10 reporting registry, slice 3 (2026-12-14).** Extracted the SCV,
  Beverage, Biquad, Ringo, and J-pole summary and construction builders into
  `reporting/compact_family_reporting.py` and registered them alongside the
  folded dipole and Cobweb. Shared report functions retain their output for all
  other families, which stay on the documented extract-on-touch path. Added a
  registry coverage test for the seven registered types. No behavior, solver,
  schema, container, report-format, or numerical change.
- **AQ10 reporting registry, slice 4 (2026-12-14).** Extracted the loaded/linked
  dipole, fan dipole, transmission-line doublet (G5RV/ZS6BKW), and Zepp summary
  and construction builders into `reporting/matched_wire_reporting.py` and
  registered them. The reporting registry now covers eleven families; the
  remaining families keep the shared report path and its output until their
  surface is touched. Added the new types to the registry coverage test. No
  behavior, solver, schema, container, report-format, or numerical change.
- **AQ10 reporting registry, slice 5 (2026-12-14).** Extracted the vertical,
  inverted-L, inverted-V, and Flower Pot summary and construction builders into
  `reporting/vertical_family_reporting.py` and registered them. The reporting
  registry now covers fifteen families. Shared report functions retain their
  output for the remaining families, which stay on the documented
  extract-on-touch path. Added the new types to the registry coverage test. No
  behavior, solver, schema, container, report-format, or numerical change.
- **AQ10 reporting registry, slice 6 (2026-12-14).** Extracted the wire dipole,
  trap dipole, T2FD, OCFD, magnetic loop, and loop summary and construction
  builders into `reporting/wire_loop_reporting.py` and registered them. The
  reporting registry now covers twenty-one families; the first shared
  `if/elif` summary chain is gone. The remaining array/family blocks keep the
  shared report path until touched. Added the new types to the registry
  coverage test. No behavior, solver, schema, container, report-format, or
  numerical change.
- **AQ10 reporting registry, slice 7 (2026-12-14).** Extracted the Hexbeam,
  trap Yagi, quad beam, and Moxon summary and construction builders into
  `reporting/beam_reporting.py` and registered them. The reporting registry now
  covers twenty-five families. The HexBeam band-set label moved with its
  builder. The remaining Yagi variants and shared families keep the shared
  report path until touched. Added the new types to the registry coverage test.
  No behavior, solver, schema, container, report-format, or numerical change.
- **AQ10 reporting registry, slice 8 (2026-12-14).** Extracted the discone,
  log-periodic, and phased-vertical summary and construction builders into
  `reporting/array_family_reporting.py` and registered them. The reporting
  registry now covers twenty-eight families. The remaining EndFed and Yagi
  variants, plus custom geometry, keep the shared report path until touched.
  Added the new types to the registry coverage test. No behavior, solver,
  schema, container, report-format, or numerical change.

## [0.22.0] - 2026-12-13

### Changed

- **CW1 Cobweb family (2026-12-12).** Added the G3TXQ 20/17/15/12/10 m
  single-wire Cobweb to the catalog. `CobwebParameters` stores the five
  physical band rows, height, azimuth, material, ground, ideal 1:4 impedance
  ratio (`0.25`), 1.04 electrical length scale, feed offset, harness spread,
  and minimum tip gap; schema 80 adds the additive payload with 79->80
  migration. The editor, catalog/Change Template routes, scene, dimensions,
  summary, construction sheet, estimator, and EN/ES help are implemented. The
  solver uses one active band at a time because the common feed harness shorts
  the dipole mode; **Analyze Bands** runs each selected band with its own
  six-wire model. `nec2c` QA checks the published resonance and pre-balun
  resistance on all five bands. The family optimizer is explicitly unavailable
  for the fixed multiband table; the ARRL/MFJ 20 m gain comparison is
  documented but not a pass/fail target. Balun loss, common-mode current,
  inter-band coupling, and the G3TPW twin-lead variant remain limitations.
- **ResultsView Sources tab and folded reporting extraction (AQ9 closure,
  2026-12-11).** Added `SourcesTab` for the hidden per-frequency source table,
  headers, note, visibility, and accessibility; `ResultsView` dropped from 711
  to 659 lines. Extracted the folded-dipole design-summary and construction
  builders into `reporting/folded_dipole_reporting.py`, with shared length/note
  formatting in `reporting/formatting.py`. Added focused unit/UI tests and kept
  the report output unchanged. Other families follow the same extract-on-touch
  pattern; AQ9 is closed.
- **Catalog freeze exit and CW0 Cobweb dossier (2026-12-12).** The owner
  declared the ADR-0068 freeze closed after 0.21.0 and AQ1–AQ9. The bounded
  post-freeze wave is active: CW0 reference dossier first, then CW1 Cobweb as
  the AQ10 pilot. The Cobweb package records the G3TXQ geometry/SWR table and
  the ARRL/MFJ 20 m model reference with conditions, tolerances, and explicit
  limitations. No runtime, solver, schema, or numerical change.

## [0.21.0] - 2026-12-11

### Changed

- **Architecture quality AQ1–AQ2 (2026-12-10).** Added
  [ADR-0068](docs/ADR/0068-family-surface-completeness-and-catalog-freeze.md)
  for the selective two-cycle catalog freeze and the family-surface contract.
  The domain and schema family dispatchers now end with `assert_never`; the
  loop payload branch in `_payload_antenna_type` is explicit instead of a
  silent fallback. Added a 32-type factory inventory and a 66-case
  union-derived dispatch test. No solver, schema, container, report-format, or
  numerical change.
- **Single-source engineering formulas (AQ5, 2026-12-10).** Measurement
  reflection/SWR delegates to `common.reflection`; the trap dialog, vertical
  and end-fed coil Q, and Wilkinson branch displays use the domain
  calculators; `StackedYagiFeed` and `StackedYagiParameters` own the ideal
  branch impedance. A trap-model parity test and updated UI/reporting
  assertions keep the displayed values aligned. No solver, schema,
  container, report-format, or numerical change.
- **Family surface completeness matrix (AQ3, 2026-12-10).** Added a 104-case
  domain/optimizer/estimator matrix and a 32-case schema round-trip matrix for
  every antenna parameter type and the main variants. Test-only; no production
  behavior change.
- **Documentation truth and guard (AQ6, 2026-12-10).** `ARCHITECTURE` now
  states container 2/schema 78 and no longer claims the project has not
  shipped; `ROADMAP` is 0.20.0/PF3 closed; `STATUS` is one screen with a
  guarded current-state block. The old status history and 78 completed queue
  rows moved to `docs/archive/`, and the docs truth guard checks release,
  schema, and container constants. No code change.
- **Main-window form registry (AQ4, 2026-12-10).** The 29-branch design
  selection and the 17-copy apply flow are now one `FormBinding` registry and
  one `_commit_parameters` tail; the custom panel remains separate. The
  32-type UI matrix and the existing main-window suite pass. `MainWindow`
  dropped from 8,383 to 7,890 lines. No domain, schema, report-format, or
  numerical change.
- **Geometry and reporting surface matrix (AQ7, 2026-12-11).** A union-derived
  scene matrix covers all 32 parameter types with canonical polylines, feed
  markers, finite points, and family labels. A reporting matrix covers every
  type's summary, construction sheet, and primary dimension. Test-only; no
  production or report-format change.
- **ResultsView raw-tab extraction (AQ9 first slice, 2026-12-11).** The raw NEC
  input/output views, fixed-font scaling, labels, tooltips, and accessibility
  now live in `RawTab`; ResultsView keeps tab composition and shared result
  state. No report-format, domain, schema, or numerical change.
- **ResultsView Smith-tab extraction (AQ9 second slice, 2026-12-11).** Smith
  planes, selectors, feed-line and matching previews, exports, labels, help,
  and accessibility now live in `SmithTab`; `ResultsView` dropped from 3,439 to
  2,822 lines. No report-format, domain, schema, or numerical change.
- **ResultsView Measurements-tab extraction (AQ9 third slice, 2026-12-11).**
  The measurement selector, comparison table and plot, resonance readout,
  uncertainty card, and edit/delete/sessions/compare/tune signals now live in
  `MeasurementsTab`; `ResultsView` dropped from 2,822 to 2,281 lines. No
  report-format, domain, schema, or numerical change.
- **ResultsView Currents-tab extraction (AQ9 fourth slice, 2026-12-11).** The
  currents frequency selector, segment plot, feed marker, cursor, theme, and
  help now live in `CurrentsTab`; `ResultsView` dropped from 2,281 to 2,194
  lines. No report-format, domain, schema, or numerical change.
- **ResultsView Diagnostics-tab extraction (AQ9 fifth slice, 2026-12-11).**
  Decision metrics, confidence, result/gain summaries, and the diagnostics
  table now live in `DiagnosticsTab`; `ResultsView` dropped from 2,194 to 1,881
  lines. No report-format, domain, schema, or numerical change.
- **ResultsView Bands-tab extraction (AQ9 sixth slice, 2026-12-11).** The
  per-band summary table, selection/activation behavior, headers, and help now
  live in `BandsTab`, and the band label/selector live in `BandBar`;
  `ResultsView` dropped from 1,881 to 1,784 lines. No report-format, domain,
  schema, or numerical change.
- **ResultsView Pattern-tab extraction (AQ9 seventh slice, 2026-12-11).** The
  frequency/cut controls, azimuth/elevation cuts, polar views, 3D lobe,
  polarization charts, metric summary, radial scale, overlay controls, camera
  forwarding, and pattern image rendering now live in `PatternTab`;
  `ResultsView` dropped from 1,784 to 1,040 lines. No report-format, domain,
  schema, or numerical change.
- **ResultsView Impedance/SWR-tab extraction (AQ9 eighth slice, 2026-12-11).**
  The impedance table, impedance and SWR charts, cursors, marker layers,
  resonance readout, band-edge guides, and raw matching-network context menu
  now live in `ImpedanceTab`; `ResultsView` dropped from 1,040 to 711 lines. No
  report-format, domain, schema, or numerical change.
- **Contextual help resolver and known broken tooltips (UX74, 2026-12-11).**
  `help_text()` accepts full and canonical `help.` keys, the CP overlay and
  axial-ratio tooltips are populated and define their metrics in EN/ES, and
  Estimate Dimensions carries help in both enabled and disabled states. Added
  resolver and regression tests. No layout, solver, schema, report, or
  numerical change.
- **Simulation, pattern-settings, geometry, and toolbar help (UX75,
  2026-12-11).** The sweep mode and fields, custom pattern resolution and
  frequency count, geometry view/vertical scale/zoom, project name, design
  variant, and status label now have EN/ES help on both labels and controls.
  Added focused main-window help tests. No layout, solver, schema, report, or
  numerical change.
- **Results pattern, measurements, and decision-metric help (UX76,
  2026-12-11).** Per-choice power-gain, directivity, and realized-gain
  definitions; Measurements selector/metric/edit/delete help; matching help
  on Pattern, Smith, Currents, and Measurements labels; and per-row decision
  metric definitions. Added focused results-help tests. No numerical or
  reporting change.
- **Generator form help completion (UX77, 2026-12-11).** Added the missing
  EN/ES help for all 24 generator forms, wired nested EndFed/Vertical
  coil/top-hat controls through `bind_form()`, and covered the non-obvious
  checkboxes plus add/remove/set-starting actions. Added a 24-form bilingual
  coverage test. No layout, geometry, solver, schema, report, or numerical
  change.
- **Estimate Dimensions and legacy dialog help (UX78, 2026-12-11).** Added
  row help to Estimate Dimensions, G5RV, ZS6BKW, Zepp, and Doublet, including
  the dynamic estimator rows and the Estimate/Apply/Open-optimizer actions.
  Added a shared `add_help_row()` helper and a bilingual legacy-dialog test.
  No geometry or estimator behavior change.
- **Remaining tool-dialog help (UX79, 2026-12-11).** Added help to the element
  optimizer, band-analysis preset/points, convergence table columns, catalog
  search/list/detail, construction save actions, preferences language/font
  size, loads/transmission tables, custom wire-coordinate convention, and the
  balun/feed-line/matching enable checkboxes. Added focused dialog-help tests.
  No layout or behavior change.
- **Runtime help-coverage guard and closure (UX80, 2026-12-11).** Added a
  parameterized guard over the 24 generator forms, the simple tool dialogs,
  and the Pattern/Measurements controls; extended `HELP_MANIFEST` with the new
  keys; documented the full-key, nested-form, and per-item help rules; and
  added the pure resolver test plus a QA record. Manual visual QA passed. No
  solver, schema, report, or numerical change.
- **Currents tab milliampere display (UX81, 2026-12-11).** The segment-current
  plot, axis label, and cursor now use mA with auto-SI prefixing disabled, so
  normal and sub-mA values cannot show `(x0.001)`. Canonical amperes, schema,
  solver, reports, and exports are unchanged.
- **Folded dipole vertical-plane orientation (FD1–FD5, 2026-12-11).** The
  folded dipole can be turned into a vertical plane: the two long conductors
  stay horizontal, one above the other, with vertical end connectors and the
  feed on the lower conductor. Base height, top height (base + spacing), an
  8 m catalog preset matching the horizontal folded default, schema 79
  persistence, estimator and form labels, elevation geometry with a vertical
  spacing inset, a horizontal wire-axis pattern marker, report/construction
  rows, and a base-height optimizer label follow the orientation. Horizontal
  behavior and the 4:1 transformer remain unchanged. Free-space rotation,
  finite-ground at the 8 m default, and a low-height perfect-ground sanity
  check pass; the finite-ground model can report negative resistance for this
  flat loop below about 1 m, so raise the base height or use perfect ground for
  a sanity check.

### Fixed

- **Container-v2 sparse pattern save (PF4, 2026-12-11).** The writer now
  numbers pattern entries `0..N-1` independently of the sweep index, so a run
  whose far-field snapshots land on non-contiguous frequencies saves and
  reloads. The index and manifest keep frequency order; single
  non-zero-frequency, contiguous, shuffled, pattern-free, and session-save
  cases are covered. No schema, container version, solver, or numerical change.
- **Folded-dipole vertical visual QA fixes (2026-12-11).** The spacing inset now
  centers and shows its dimension, with an opaque theme background so the main
  ground line cannot bleed through. The construction-sheet preview stays
  print-light in dark mode, and report geometry figures use the light export
  theme. Spanish reports now translate the vertical folded-dipole type and the
  simulation rows.

### Removed

- **Retired the phase-1 `EditDipoleLength` use case (AQ8).** It had no
  production consumer; `UpdateDipoleDesign` is the single design-edit path and
  covers every family. The acceptance/unit tests now exercise
  `UpdateDipoleDesign`, and the architecture use-case list no longer names the
  retired command. The optimizer reason-key set is exercised by a bilingual
  completeness test, and the custom-antenna wire radius no longer contains a
  no-op conductivity expression. No solver, schema, container, report-format,
  or numerical change.

## [0.20.0] - 2026-12-10

### Added

- **Smith chart zoom and navigation (UX69–UX72).** The Smith tab now supports
  cursor-anchored wheel zoom from 1× to 16×, left-drag pan, double-click and
  keyboard reset, a **Reset view** button, and zoom-aware minor grid lines,
  label culling, and visible-subset decimation. The visible locus is split into
  contiguous runs at the viewport boundary, so the renderer never draws a
  false chord between two points that are visible but separated by an
  off-screen excursion. Inactive feed-line/matching preview rows collapse and
  sit side by side; the viewport fills the full section width while the circle
  stays inscribed and centred, with the legend and summary in the side margins.
  PNG/SVG export uses the current view on a correctly centered 1200×900 canvas
  and suppresses hover decorations. Help, the user guide, and the Smith-chart
  contract are updated. The light/dark, EN/ES, 125%/150%, and
  1100×820/1366×768/1920×1080 manual matrix passed; the 16× ceiling and
  2×/4×/8× minor-grid policy are recorded in
  [`QA_PASS_2026-12-10_ux69_72.md`](docs/archive/qa/QA_PASS_2026-12-10_ux69_72.md).
  No solver, domain, schema, container, report-format, or numerical change.

## [0.19.0] - 2026-12-10

### Changed

- **Linux desktop identity QA (UX73c).** The rebuilt package/AppImage passed
  the Wayland/X11 manual matrix: correct dock/app-switcher/app-grid icon,
  `set_app_id("antennadesk")`, coherent X11 desktop-file properties, and the
  same identity for source runs. No code change.
- **AppImage desktop icon coverage (UX73b).** The AppImage AppDir now includes
  the 256×256 PNG at the root, as `.DirIcon`, and under
  `usr/share/icons/hicolor/256x256/apps/` in addition to the SVG and desktop
  entry. The Debian package's desktop entry and both icon sizes remain covered
  by packaging tests. No runtime dependency or settings change.
- **Qt desktop identity (UX73a).** The application now sets
  `QGuiApplication.setDesktopFileName("antennadesk")` before creating the first
  window, so Wayland `app_id` and X11 desktop-file properties match the
  installed `antennadesk.desktop`. Application name and settings paths are
  unchanged. See `docs/RELEASE.md`.
- **PF3 lazy-pattern benchmark and closure.** The project I/O benchmark now
  measures summary selection and first-pattern loading. On the default
  synthetic project, summary selection dropped from 5.83 s / 593.3 MB to
  0.04 s / 56.5 MB; the first run's five patterns load separately in 4.22 s /
  401.1 MB. Lazy save/compact remain 1.35 s / 44.1 MB and 0.35 s / 43.9 MB.
  The PF3 track is closed. No solver, numerical, or report-format change.
- **Lazy pattern consumers (PF3d).** Project and design reads now hydrate a
  pattern-free run summary; the Pattern tab requests the far-field patterns in
  a worker thread, reports/exports ensure them before use, and container v1
  keeps its embedded-pattern path. The Pattern tab now has a stable `pattern`
  view id and a localized loading status. No solver, numerical, or
  report-format change.
- **Lazy pattern accessor (PF3c).** `ProjectSession` now exposes
  `pattern_state()` and `load_patterns()`, loads a run summary without pattern
  entries, caches patterns per run, and can release them again. Container v1
  runs report their embedded patterns as available; v2 runs report
  `NOT_LOADED` until requested. Consumer views still use the fully materialized
  parity path until PF3d. No solver, numerical, or report-format change.
- **Pattern-level project storage (PF3b).** Projects now use container version
  2 and schema 78. Far-field patterns are stored as immutable
  `runs/<run-id>/patterns/<ordinal>.json` entries with a per-run
  `patterns/index.json` and manifest hashes instead of being embedded in
  `runs/<run-id>.json`. Container version 1 remains readable with its fully
  materialized layout and is rewritten as version 2 on save; no lazy accessor
  or consumer change is included yet. No solver, numerical, or report-format
  change.

## [0.18.0] - 2026-12-09

### Fixed

- **Family optimizer scope label overlay.** The `Evaluation scope` label was
  created without a layout row and floated over the tab bar. It is now a normal
  form row under the evaluation mode, with a regression test that checks it
  stays inside the Configuration page below the tabs.
- **Family optimizer action bar stays on screen.** Tool dialogs now use a
  scrollable body with a pinned footer and a screen clamp; the family
  optimizer's variable/evaluation/Pareto tables are bounded and the layout is
  rechecked after results, failure, and teardown. Footer visibility is covered
  at 1100×820, 1100×965, and 1366×768 in English and Spanish. See ADR-0065.

### Changed

- **QA3 mutation scope and survivor classification.** `mutmut` now also covers
  `domain/design/frequency_scale.py`. The working copy copies antenna modules
  individually so the mutated `dipole.py` is not overwritten, and
  `frequency_scale.py` is no longer copied while it is a mutation target.
  Deterministic sag and frequency-scale tests were added for the real gaps.
  Final baseline: 523 mutants, 429 killed, 94 survivors; every survivor is
  classified as message/name/typing-only (89), equivalent (2), or a defensive
  guard with no observable contract change (3). The weekly job stays
  report-only until three consecutive stable runs. No production module
  changed.
- **QA2 boundary fault matrix.** Added reusable test-only save/fsync/spawn
  fault helpers and deterministic coverage for ENOSPC/fsync save failures,
  truncated containers, nec2c spawn failure, and corrupt VNA/Touchstone input.
  Existing tests complete the timeout/cancel/output and UI worker matrix. No
  production hooks or new dependency.
- **QA1 property-test expansion.** Added deterministic Hypothesis coverage for
  container save determinism, malformed entries, schemas 59–76, segmentation
  bounds/feed alignment, optimizer determinism/bounds/rejection, and
  two-port/link invariants. The CI profile sets bounded examples, no deadline,
  and no database; no production module changed. The optimizer determinism
  property filters generated bounds below the ADR-0046 non-degeneracy floor so
  it exercises only inputs the public contract accepts.
- **Tool-dialog layout track closed.** The dense layout files run in the
  bounded CI batch. A 29-family plus Hexbeam matrix covers 1366×768 and
  1920×965 in English and Spanish, Medium and Large fonts, and light/dark
  palettes; the 43-dialog registry and 125%/150% offscreen scaling runs are
  green. See UX68 and `docs/archive/qa/QA_PASS_2026-12-08_ux68.md`.
- **Tool-dialog layout audit and migration.** Eleven high-risk tool dialogs
  (comparison, parameter sweep, robustness, tuning assistant, guided
  experiments, journal, journal entry, measurement comparison/sessions,
  matching network, construction) now use `ToolDialogFrame` with a scrollable
  body and pinned actions. A 43-dialog registry guards the action row at
  1366×768 and 1920×965 in English and Spanish, including large-font coverage
  for the migrated set. See UX67 and `docs/TOOL_DIALOG_LAYOUT.md`.
- **Optimizer tool dialogs share the screen-fit frame.** The element, length,
  and synthesis optimizers now use `ToolDialogFrame` with a scrollable body and
  a pinned progress/action footer. Optional result columns hide when no
  candidate reports them, and the element optimizer shows its integrated Pareto
  column only for multi-objective runs. Layout coverage populates results at
  1100×965, 1366×768, and 1920×965. No solver, schema, or numerical change.
- **Family optimizer Results consolidation.** One result table now carries the
  global rank, an optional Pareto marker, dynamic gain/F-B/efficiency/message
  columns, and a selection detail panel. The separate Pareto table is removed;
  single-objective runs hide the filter, multi-objective runs use only positive
  weighted metrics, and empty/all/missing-metric cases are explained. Export
  moves to Results; Run/Cancel/Apply/Close stay pinned. See UX65.
- **Family optimizer progressive disclosure.** The dialog now separates
  Configuration, Results, and Diagnostics; seed/seed-run/worker/geometric
  limits live in a collapsed Advanced section, inactive objective/mode rows are
  hidden, and the scope hint sits under the mode. A 29-family construction
  matrix and each published Hexbeam band use the same structure. See UX64.

## [0.17.0] - 2026-12-08

### Added

- **MoMWire parallel optimization.** The resident adapter now owns a bounded
  pool of `momwire-nec2c-bs2` workers (default one; supported ceiling eight).
  The family optimizer and band analysis configure the pool from their worker
  count, use one thread per worker when running in parallel, and reset to the
  single-run default afterward. The single-worker and multi-worker paths now
  share the same generation-synchronous batch evaluation, so a fixed seed and
  budget produce the same evaluations and best design for any worker count.

### Fixed

- Feed-network wrappers serialize only their reconstruction branch; delegated
  runs can overlap, and `set_parallel_workers()` is forwarded to the base
  solver.

### Changed

- The family optimizer and band-analysis dialogs take their worker limit from
  the active solver, disable the control when the adapter is serial, and
  explain the limit in English and Spanish. The new report-only benchmark and
  a real-worker integration test cover 1/2/4-worker runs without a wall-time
  CI gate.


## [0.16.2] - 2026-12-08

### Fixed

- **The Windows MoMWire worker now loads its compiled accelerator.** The
  vendored `libomp140`/`msvcp140` DLLs were collected only into
  `_internal/momwire.libs`, where the frozen process did not resolve them for
  the extension modules, so every Windows solve silently ran the pure-Python
  path. The bundle now also places those DLLs beside the `.pyd` files, matching
  MoMWire's own frozen-engine recipe. The Windows and Linux build scripts fail
  if `momwire.accelerator_variant` is `None`, and the installer smoke test runs
  the installed worker's `--check-accelerator`. The default solver, schema,
  project format, and Linux bundle content are unchanged.

## [0.16.1] - 2026-12-08

### Fixed

- **Unknown project designs fail with a structured read error.** `ReadProject`
  now wraps the `KeyError` raised by `Project.design_by_id()` in
  `ProjectReadError`, matching the existing `ValueError` path. No solver,
  schema, or UI behavior changes.

### Changed

- Test and CI follow-up: MoMWire adapter and read-project coverage, feed-wrapper
  coverage, and a 600 s bound for the main-window UI batches. The published
  0.16.0 artifacts are unchanged.

## [0.16.0] - 2026-12-08

This release adds the optional experimental MoMWire adapter, schema 77 solver
metadata, the frozen worker in the desktop bundle, and the maintenance policy.
`nec2c` remains the default; MW3 is waived and no accuracy claim is made.

### Added

- **Cross-engine solver benchmark completed (MW2).** The dev-only
  `nec2c`/MoMWire harness now covers the Cebik gamma stress case and the `EK`
  card, checks the published NBS/Moxon gain references, and supports
  `--check-determinism`. Ten cases pass the cross-engine tolerances; the gamma
  NEC/MININEC split and the high-Q trap impedance remain recorded differences.
  No production dependency, schema, or solver default changes.
- **MoMWire lifecycle spike completed (MW4).** Selected one resident
  `momwire-nec2c-bs2` process per worker with one pinned basis, process
  termination for timeout/cancel, and restart after a crash. Startup is about
  0.37 s, then 4–7 ms per light deck; four workers handled 16 decks in 0.63 s.
  Mixed-basis tasks reproduced wrong-basis results (1/320 and 3/640), so the
  in-process drop-in remains test-only. Windows verification is pending.
- **MoMWire stays experimental; the MW3 measurement is waived.** No traceable
  measurement is available, so the optional solver will not be promoted or
  claim high accuracy. MW6 can implement the experimental adapter; MW7 reviews
  the experimental release. Promotion remains blocked on a future measurement.
- **Optional MoMWire solver adapter (MW6).** The application-level Solver
  preference can select "MoMWire (experimental)" from the optional `solvers`
  extra. The adapter pins `bs2`, reuses the NEC deck writer/parser/normalizer,
  keeps one resident worker with timeout/cancellation and restart, records
  solver/basis/engine/version metadata in schema 77, and never falls back to
  `nec2c`. Windows verification remains pending. Evidence B; MW3 waived.
- **MoMWire experimental release review (MW7).** Kept MoMWire experimental and
  made the optional adapter eligible for the next release. No default change,
  no promotion, and no accuracy claim; MW3 remains waived. Windows console
  verification is pending.
- **MoMWire dependency policy and 0.102.0 update (MW8).** The `solvers` extra
  now allows `momwire>=0.100.0,<0.200` on Python 3.12+ and locks 0.102.0;
  Python 3.11 is excluded because both 0.100.0 and 0.102.0 fail to import
  there. Dependabot keeps MoMWire in a separate review group with no
  auto-merge; advisory Linux/Windows CI jobs run the MW2 matrix and adapter
  smoke. The 0.102.0 matrix stayed at 10 pass / 2 known. No default change or
  accuracy claim.
- **MoMWire worker bundled in the desktop application (spike B).** The Linux
  onedir now includes a second `momwire-nec2c-bs2` executable sharing
  `_internal`; the worker reports 0.102.0, the frozen app locates it with
  `--check-momwire`, and the adapter smoke and license audit pass. The bundle
  grows from 339 MB to 388 MB. The Windows build scripts are updated and
  pending verification.

### Fixed

- **Simulation progress names the active solver.** The status progress text no
  longer says "Running NEC-2..." when MoMWire is selected; it uses the active
  solver's short name. Applying an optimizer result still re-simulates by
  design; rejecting the optimizer does not.

## [0.15.0] - 2026-12-07

### Fixed

- **Project progress dialogs no longer show raw phase keys or a clipped
  title.** Added EN/ES labels for loading results and recovery preparation, and
  gave the dialog a font-scaled minimum width so the window title fits.
- **Autosave runs off the GUI thread.** Recovery writes use a dedicated task
  runner, coalesce rapid edits to the newest snapshot, stay silent, and skip
  while an explicit save is active. Closing the window bounds the in-flight
  write instead of blocking indefinitely.
- **Project saves use one prepare→confirm→write→reopen coordinator.** The
  prepared payload has a single owner and is closed exactly once; write and
  reopen run off the GUI thread, and a successful write with a failed reopen
  is reported distinctly while the in-memory project stays usable and dirty.
- **Project saves write and reopen off the GUI thread.** The prepared
  container is written and its session reopened in one worker; a successful
  write with a failed reopen is reported as such instead of a save failure.
- **Design switches read results asynchronously.** A dedicated task runner
  loads only the selected design's winner, coalesces rapid switches, and
  discards stale completions. Undo/redo no longer requests unrelated designs.
- **Undo/redo no longer loads every design.** Snapshot restore loads the
  selected design's result only; other designs stay lazy until selected.
- **Project open hydrates the initial result off the GUI thread.** One read
  worker opens the session, selects the design, and loads only the winning
  result; the progress dialog covers metadata plus result hydration and stays
  open through the bind. Recent Projects, startup restore, and design-only
  recovery use the same path.
- **Project open and design switch load only the winning result.** The
  application selects the newest single run or band batch from the run index
  and loads only that winner; the stale loser is never materialized for a
  timestamp comparison. Result identity, band selection, the tie rule, and the
  site-ground compatibility check are preserved.
- **Ideal H/V dual-polarization simulations no longer fail the hybrid port
  check.** The hybrid wrapper now requires two antenna ports only when the
  simulation actually carries a branch-line hybrid feed, so a normal H or V
  design runs through the base solver again.
- **Hybrid and Wilkinson pattern reconstruction no longer inherits sweep
  pattern frequencies.** The single-frequency reconstruction clears the
  selected pattern-frequency list before running, so a sweep selection no
  longer fails the single-frequency plan validation.
- **Hybrid and Wilkinson sweeps compute the far field only at planned pattern
  snapshots.** Each single-frequency reconstruction requests a pattern only
  when its frequency is in the planned snapshot list; impedance, SWR, source
  powers, and losses remain at every sweep point. A 100-point hybrid run with
  five planned snapshots now carries five patterns instead of 100, restoring
  the planned run and save size. A disabled far field and the legacy empty
  snapshot list keep their previous behavior.
- **Antenna Y-matrix extraction no longer computes far fields.** The driven
  extraction runs only need port currents, so `extract_antenna_y_matrices()`
  forces the far field off and clears the pattern list. Hybrid and Wilkinson
  results are unchanged; the two extraction runs no longer spend time or memory
  on pattern output.
- **Oversized pattern runs now raise a visible warning.** After each run,
  `RunSimulation` compares the actual pattern frequencies, far-field points,
  calibrated project-size estimate, and raw solver-text bytes with the planned
  snapshots and the 24 MiB per-run budget. An oversized result gets a
  translated `solver.pattern_budget_exceeded` warning in Diagnostics before the
  save flow, with the actual and planned counts.
- **Hybrid snapshot matching uses the plan grid.** `nec2c` reports frequencies
  with five significant digits, so a planned 141.375 MHz snapshot can come
  back as 141.370 MHz. The reconstruction now maps the reported value to the
  nearest plan point instead of silently dropping the pattern.
- **The pattern audit also checks the 64 MiB run-entry limit.** A fine 1°
  hybrid run at five snapshots is estimated over the per-entry limit even when
  its compressed estimate fits the 24 MiB run budget; it now reaches
  Diagnostics before the save fails.
- **Hybrid and Wilkinson sweeps use the circuit solution without a pattern.**
  Frequencies outside the planned snapshots now skip the NEC reconstruction and
  report impedance, SWR, source powers, and losses from the extracted Y and
  feed-network solution. Wire currents and gain are absent at those
  frequencies; the Currents tab explains the circuit-only mode. A 100-point
  5° hybrid run fell from 2.0 s/156 MB/5.6 MB to 1.0 s/116 MB/4.0 MB.

### Added

- **CP-aware dual-polarization Yagi optimizer.** The family now offers a
  descriptor over the base-Yagi lengths, gaps, height, H/V spacing, and custom
  amplitude/phase; `MAX_CP_GAIN` and `MIN_AXIAL_RATIO` objectives; and Apply
  Best through the family adapter. The feed mode and hybrid network stay fixed.
  Axial ratio and CP gain come from the stored far field and are
  model-relative; no satellite-gain claim is made.
- **Polarization view and CP-gain overlay.** The Pattern tab adds an
  axial-ratio-versus-angle view for the selected azimuth and elevation cuts,
  with a 3 dB reference, plus a CP-gain overlay on the 2D gain cuts. Both use
  the stored far field; no second solver path is added.
- **Dual-polarization branch-line hybrid feed (schema 76).** The crossed Yagi
  now offers ideal and branch-line quadrature-hybrid excitation for RHCP/LHCP.
  The editor stores the hybrid design frequency, system/line impedance, branch
  loss, two internal port lines, per-port L/Pi/T matching and transformer
  ratios, and an internal isolated termination. Both driven elements remain
  continuous for the 2×2 antenna Y solve. Results report hybrid input SWR,
  per-port powers and impedances, branch/line/network loss, and
  input-to-isolated-termination isolation; the CP pattern is reconstructed from
  the solved port voltages. H/V ideal modes are unchanged. Evidence C; the
  hybrid is ideal and narrowband, with no measured S-parameters.
- **Deterministic hybrid branch-tolerance corners.** The hybrid editor accepts
  symmetric branch-length and branch-impedance percentages and shows a compact
  worst-case summary. The design summary and construction sheet report the
  corner count, worst input return loss, isolation, amplitude imbalance, and
  phase error. The analysis is bounded to the four hybrid arms at the design
  frequency; port lines, matching networks, and transformers are excluded.

## [0.14.0] - 2026-12-01

### Added

- **Dual-polarization Yagi (schema 75).** A composed crossed-Yagi family copies
  one horizontal and one vertical Yagi onto a shared boom and mast. It offers
  H, V, RHCP, LHCP, and custom ideal amplitude/phase modes, a longitudinal
  spacing field (default 0.025 λ, range 0.01–0.10 λ), per-port source results,
  and CP metrics from the existing far field. The active port is the SWR
  reference; the inactive port is open. DP2 uses ideal sources only: no hybrid,
  feed line, relay, isolation, conductive boom, or CP system SWR. Evidence C.
- **Pattern radial scale selector.** The Pattern tab now offers a shared
  **Scale** selector for the 2D polar cuts and the 3D lobe. **Auto** keeps the
  current min–max mapping; **−20/−30/−40/−60 dB** puts 0 dB at the pattern peak
  and uses a fixed floor relative to that peak. Below-floor directions clamp to
  the center and are labeled **≤ -X dB**, the 3D legend shows 10 dB ticks, and
  the F/B readout still comes from the original far field. No solver, domain,
  schema, storage, or report change.

### Fixed

- **Dual-polarization generator hidden-control overlap.** The embedded Yagi
  editor now hides the folded/match/transformer controls that its reduced scope
  does not place in a form row, so they no longer paint over the Frequency row.

## [0.13.0] - 2026-11-30

### Added

- **Per-branch tuner voltage/current detail.** Tuner Matchability now shows the
  selected row's series, shunt, and input/output branch voltage and current for
  L, Pi, and T networks. These are circuit estimates, not component ratings.
- **Per-band tuner worst-point sweep.** Band rows evaluate the simulated points
  inside each band (up to 25 evenly spaced samples) and report the highest-SWR
  point instead of a single band-center estimate. Bands without an in-band
  simulated point are omitted; no impedance is interpolated.
- **Operator branch voltage/current limits.** Tuner Matchability accepts generic
  peak branch V/I limits, flags each L/Pi/T branch that exceeds them, and states
  when a row is within limits. Zero disables each check; the values are operator
  input, not a component database.

### Changed

- **Manual Smith matching-preview editing.** The matching preview now has an
  **Edit components...** action that opens a preview-only L/Pi/T editor. Edited
  values update the locus immediately and are not saved as the project matching
  network. Network optimization remains a follow-up.

## [0.12.0] - 2026-11-29

### Added

- **Optional 6 m HexBeam band (schema 74).** The HexBeam can add the published
  K4KIO/G3TXQ 6 m row: 58.5 in driver half, 112.5 in reflector total, 6.5 in
  tip gap, 53.0 MHz, placed 4 in below the 10 m element. The editor, help,
  active-band selector, optimizer, reports, and construction sheet cover the
  sixth band; the default remains the published five-band stack. Evidence B for
  the starting dimensions; no performance, harness, or inter-band coupling
  claim. Five-band projects load unchanged through the additive 73 → 74 path.

## [0.11.2] - 2026-11-27

### Added

- **Live tuning for Flower Pot and trapped-Yagi trap inset.** The live tuning
  selector now exposes the Flower Pot physical feed and choke heights and the
  trapped-Yagi trap inset, in addition to each family's primary and existing
  managed values. The new controls use the normal debounced preview,
  cancellation, stale-result guard, and apply/full-run path.

### Changed

- **Streaming project-container write.** Saving and compaction now stage
  entries in a bounded temporary spool, write the manifest-first container one
  entry at a time, and stream unchanged runs from the source container instead
  of materializing them. The output remains byte-identical, the exact
  compressed/expanded sizes and atomic replacement are unchanged, and the
  copy-entry save/compact benchmark peak RSS fell from 174/84 MB to 45 MB.
- **Deterministic offscreen UI layout baseline.** UI tests now pin the offscreen
  96 DPI / 1× environment, normalize and restore a 9–10 pt test font, record the
  resolved font/DPI/style metrics, and run the dense generator-layout guard in
  an isolated 180 s CI batch. Production font and dialog sizing are unchanged.
- **Generator form long-label wrapping.** Every family `QFormLayout` now uses
  the shared `WrapLongRows` policy with zero outer margins and explicit
  spacing; one-column labels wrap and two-column layouts keep their height
  budget. Long Spanish labels no longer force horizontal scrolling in the
  tested dialogs.
- **Layout-based generator dialog sizing.** The frame grows to the measured
  form/chrome minimum only when needed and keeps the 90%-screen cap. The Yagi
  element table no longer drives the dialog width, and Basic Antenna's
  family/template values have a compact policy at narrow widths and Large font.
- **Medium/Large generator layout guard.** The fast UI batch covers 26 dialogs
  in English and Spanish at Medium and Large fonts, at 920×640 and each
  dialog's initial size, with no horizontal scrollbar and the action box
  visible and outside the form scroll. Windows 3.12/3.13 and Linux are green;
  the README `tests` badge is passing and the manual Linux/Windows light-dark
  and 125%/150% checklist passed.

## [0.11.1] - 2026-11-27

### Fixed

- **Optimizer dialog close and cancel lifecycle.** The family, length,
  synthesis, and element optimization dialogs now update their controls after
  the `TaskRunner` starts, so Cancel is enabled and Close is disabled during a
  run. The Close button and Esc route through cancellation while a worker is
  active instead of hiding the dialog and destroying its running `QThread`.
  This fixes the manual trapped-Yagi optimization crash
  (`QThread: Destroyed while thread is still running`) on Linux and Windows.

## [0.11.0] - 2026-11-27

### Added

- **Flower Pot physical feed and choke (schema 73).** `base_height_m` now means
  the physical feed connector at the bottom of the choke, and the new
  construction-only `choke_height_m` places the lower radiating cut 45 mm above
  the feed on the published 2 m row and 63 mm above it on 6 m. The lower
  full-coax arm and upper center-only arm remain the two NEC equivalent wires,
  but the equivalent source is now labeled at the arm junction rather than at
  the physical feed. The scene dimensions the feed, choke, lower cut, junction,
  and electrical tail; the form, reports, help, estimator, and optimizer follow
  the same split. Schema 73 is additive: old payloads load with a zero choke and
  unchanged lower-cut geometry. No solver or 1.087-scale change.
- **3D lobe presentation corrections (UX56–UX57).** The schematic antenna
  overlay now centers on the beam symmetry plane for families with an explicit
  forward axis, while the feed marker keeps its real cross-boom offset;
  verticals, dipoles, loops without a declared axis, and custom models remain
  feed-centered. The dashed same-elevation back ray now ends at the actual rear
  gain (`max gain − F/B`) and is hidden when F/B is unavailable or the marker is
  below the legibility guard. No solver, domain, schema, or report change.
- **Flower Pot half-wave family (FP1, schema 72).** A first-class VK2ZOI-style
  coax vertical with two radiating arms, a physical feed at the bottom of the
  choke, an ideal common-mode choke, published 2 m/6 m physical cut rows, and an
  **1.087 NEC electrical model scale** kept separate from the 0.88 construction
  factor. The lower electrical tip is validated above ground, the catalog and
  editor work in both routes with EN/ES help, the estimator and bounded
  top/bottom optimizer are registered, the elevation scene dimensions the
  physical cuts and shows a not-to-scale choke inset, and the design summary,
  construction cut list, BOM, and integrated-choke feed detail are present. A
  real `nec2c` 2 m/6 m regression completes with finite impedance. No 50 Ω,
  gain, bandwidth, or choke-impedance claim is made; the 5/8, double 5/8,
  sleeve, and high-gain variants remain out of scope.
- **Stacked Yagi first slice (DL6).** Two to four identical Yagis can be
  composed on one vertical stack with a level count, boom spacing, ideal phase
  step, and additional-level voltage ratio. In ideal and phase-line mode level 1
  is the primary impedance/SWR reference; the **Sources** table reports every
  driven level.
  The embedded Yagi editor uses its mast/guy fields as one shared support model
  across every level. A beta/hairpin match or folded driven element can be built
  at every driven element; per-level transformers stay disabled. Schema 62 adds the composed payload with a metadata-only 61→62
  migration; schema 63 adds the optional maximum top height and the splitter/
  phase-line feed specification, including a matched line loss and a per-port
  load-mismatch correction; schema 64 adds the Wilkinson feed network and its
  design frequency; schema 65 adds a common level matching network, schema 66
  makes it per-level, schema 67 adds optional per-level transformer ratios, and
  schema 68 adds zero-default component tolerance percentages, schema 69 adds
  zero-default matched branch loss, and schema 70 adds zero-default
  isolation-resistor parasitic inductance, and schema 71 adds zero-default
  isolation-resistor parallel capacitance. The slice includes
  both catalog routes, a front-elevation scene with level spacing, design and
  construction reports, a multi-boom BOM, a vertical-polarization overlap
  guard, and a real `nec2c` two-port test. A bounded optimizer searches level
  spacing and phase step inside the optional maximum top-height envelope; the
  level count, base Yagi, and amplitude ratio stay context. Phase-line mode
  derives the excitation phase from a reference line and an additional length
  per level, records the velocity factor and characteristic impedance, and
  applies the splitter excess loss to realized gain; the line phase is fixed
  at the design frequency across a sweep. In this mode the solver still uses
  ideal voltage sources and does not model line loss or line impedance
  transformation. One shared mast and optional guy set are modeled across all
  levels, and a beta/hairpin match is built at every driven element. Per-level
  matching networks remain unavailable in that first slice; later entries add
  per-level matching, folded geometry, and per-level ideal transformer ratios. A network mode adds a 1 cm numerical splitter
  node and co-simulates lossless NEC TL cards from that node to every level,
  including the reference line; it reports every network connection point. The
  reference line and differential TL impedance transformation are included. The
  splitter node is the primary input. A matched line loss plus a per-port
  load-mismatch correction is applied to realized gain, while the primary SWR
  remains the lossless input; the loss-induced input-impedance shift and
  splitter internal mismatch are not modeled.
  Evidence is C and no stacking gain is claimed. See
  [`ADR-0049`](docs/ADR/0049-stacked-yagi-composed-family.md).

- **Wilkinson divider mode for the stacked Yagi (DL6).** A new **Wilkinson
  divider** feed mode solves an equal 2–4-way divider with a pure-Python N-port
  solver: quarter-wave branches of `Z0 × sqrt(N)`, a star of isolation
  resistors, and the feed lines to each level. The primary SWR is the splitter
  input; the per-level source results come from the solved port distribution,
  and the combined pattern is reconstructed with ideal sources at the solved
  port voltages. The editor, schema 71, reports, and construction sheet show
  the divider design frequency, branch impedance, isolation resistors, and the
  ideal/narrowband limitation. Branches, resistors, and feed lines are ideal in
  that first slice; branch loss and a bounded tolerance check arrive in later
  entries, while broadband component-tolerance guarantees remain unavailable. Each
  level can carry its own optional L/Pi/T matching network between the feed
  line and the level. The existing ideal, phase-line, and co-simulated NEC
  modes remain selectable.

- **Parallel capacitance for Wilkinson isolation resistors (DL6).** The
  isolation resistor model now includes both series inductance and parallel
  capacitance. The N-port solver evaluates the resulting R-L || C admittance at
  every frequency, extending the frequency dependence of isolation, input
  return loss, and balance. The editor, reports, construction sheet, and schema
  71 expose the value. Measured component S-parameters and a broadband splitter
  data block remain unavailable.

- **Frequency-dependent Wilkinson isolation-resistor parasitics (DL6).** Each
  star isolation resistor can now include a series parasitic inductance. The
  N-port solver evaluates the resulting R-L impedance at every frequency, so
  isolation, input return loss, and balance vary across a sweep. The editor,
  reports, construction sheet, and schema 70 expose the value. This is a
  bounded series R-L model, not a measured component S-parameter or a
  broadband isolation guarantee.

- **Matched Wilkinson branch loss (DL6).** The divider now accepts a matched
  loss in dB per 100 m for each quarter-wave branch. The N-port solver uses a
  lossy transmission-line two-port, so the loss appears in divider efficiency,
  input return loss, isolation, and imbalance. Feed-line loss remains separate.
  The editor, reports, construction sheet, and schema 69 expose the value. This
  is a matched attenuation model, not a frequency-dependent component
  S-parameter or isolation model.

- **Bounded Wilkinson component-tolerance analysis (DL6).** The divider accepts
  symmetric branch-impedance and isolation-resistor tolerance percentages. A
  deterministic design-frequency corner analysis checks nominal, all-high,
  all-low, and single-component deviations, and reports worst input return
  loss, output isolation, and output imbalance for the divider plus feed lines.
  Matching networks and transformers are excluded from this S-parameter check;
  it is not a Monte Carlo or broadband tolerance guarantee.

- **Per-level transformer ratios for the Wilkinson feed (DL6).** The stack feed
  spec accepts one optional ideal impedance ratio per level. The N-port solver
  places the transformer at each antenna boundary, so a folded element can be
  stepped to the feed impedance without consuming an L/Pi/T matching network.
  The editor, reports, construction sheet, and schema 67 expose the values;
  other feed modes ignore them. No transformer loss or frequency-dependent
  transformer model is implied.

- **Folded driven elements in the stacked Yagi (DL6).** The embedded Yagi
  editor now exposes the folded driven element and fold spacing inside a stack,
  and the geometry is copied to every level. The folded element is
  geometry-only: no ideal per-level 4:1 transformer is applied. Use the feed
  network or per-level L/Pi/T matching to transform its impedance. A
  beta/hairpin match remains exclusive with a folded driven element. The
  reports and construction sheet state the geometry-only boundary.

- **Wilkinson optimizer integration (DL6).** The family optimizer now
  rebuilds the stacked-Yagi feed-network specification for every candidate, so
  spacing and line increment can be optimized while the Wilkinson divider,
  feed lines, and per-level matching networks are preserved. The candidate
  builder also carries the project feed chain and solver timeout. Existing
  phase-line and network optimization is unchanged.

- **Measured splitter model spiked (DL6).** A documentation spike evaluates
  measured two-port branch and three/four-port splitter blocks. It keeps the
  measured S3P/S4P model blocked on data, multi-port Touchstone support, and an
  embedded-data/provenance ADR; the bounded Wilkinson model remains the
  supported result.
- **Flower Pot length-representation spiked (FP1).** A NEC-2 spike selected
  Option A: an explicit 1.087 electrical model scale over the published
  physical cut lengths, kept separate from the 0.88 construction factor. The
  physical cut list remains authoritative; `nec2c` rejects the `IS`/`LD 7`
  coating cards and the naive `1/0.88` scale resonates too low. No family,
  schema, or UI implementation has started.

- **3D lobe orientation indicators (UX46).** The 3D pattern view now draws a
  maximum-gain ray, a dashed same-elevation back ray with the project F/B value,
  and an antenna azimuth arrow or vertical dot using an explicit forward-axis
  registry. A faint azimuth reference ring, compact labels, shared antenna
  color/feed-marker tokens, and EN/ES help and accessibility text complete the
  presentation layer. No solver, domain, schema, simulation, or report change.

- **Plan mini-map in the 3D lobe (UX47).** The 3D pattern view now shows a
  theme-aware top-view inset with the canonical wire footprint, the shared feed
  marker, and antenna and maximum-gain azimuth arrows. It hides below the
  compact-size threshold and when it would collide with the maximum-gain label.
  No solver, domain, schema, simulation, or report change.

- **Schematic antenna overlay in the 3D lobe (UX48).** The 3D pattern tab now
  offers a default-off **Show antenna** checkbox and an **Auto / Full / Outline**
  selector. The overlay is feed-centered, uniformly scaled to about 35 % of the
  pattern radius, retains canonical support wires (thinner/dashed), and uses the
  shared antenna color and feed marker. Outline is a convex-hull projection of
  canonical endpoints, never a synthetic family shape. The existing PNG export
  respects the overlay state. No solver, domain, schema, simulation, or report
  change.

- **Linked geometry and pattern 3D cameras (UX49).** The geometry controls now
  include a default-off **Link 3D views** checkbox. Link-on adopts the geometry
  camera and syncs yaw/pitch only; zoom and pan stay independent. Dragging or
  double-clicking either view propagates the camera, and a design change resets
  both cameras while keeping the geometry view in 3D. Selecting Construction
  turns the link off with a status explanation. Both views now use one shared
  precomputed orthographic projection. The construction-sheet isometric export
  uses a fixed 38°/26° camera so sheets stay reproducible. No solver, domain,
  schema, simulation, or report change.

- **Wide Yagi generator dialog (UX50).** The Yagi generator now opens at
  920×860 with a two-column form: geometry and support on the left; material,
  site, ground, and feed on the right. The form scrolls inside a scroll area
  while the hint, evidence, boom note, and OK/Cancel stay visible. The inline
  sidebar Yagi editor remains single-column. No solver, domain, schema,
  simulation, or report change.

- **Shared generator-dialog layout and height guard (UX51).** Family generator
  dialogs now share `FormDialogFrame` for the form/scroll/notes/action split and
  `SectionedForm` for atomic semantic columns. The Yagi dialog is the reference
  implementation; the inline sidebar forms remain single-column. ADR-0056
  records the 640 px height budget, the 920 px target width, the sidebar
  exception, and the accessibility/tab-order contract. A new registry test
  checks 25 family dialogs in English and Spanish, and negative tests prove
  the guard rejects a tall form without a scroll area. No solver, domain,
  schema, simulation, or report change.

- **Wide dialogs for the complex family wave 1 (UX52).** Loaded dipole, biquad,
  Moxon, and magnetic loop now use the shared `FormDialogFrame` and
  `SectionedForm` with two semantic columns, a form scroll fallback, and the
  notes and OK/Cancel outside the scroll. All four open at 920×640 with the
  form and actions visible and no horizontal scrollbar in English or Spanish.
  The loaded-dipole orientation selector now shows its labels immediately. No
  solver, domain, schema, simulation, or report change.

- **Wide dialogs for the complex family wave 2 (UX53).** Beverage, SCV,
  J-pole, and OCFD now use the shared `FormDialogFrame` and `SectionedForm`
  with two semantic columns, a form scroll fallback, and actions outside the
  scroll. All four fit 920×640 without a horizontal scrollbar in English or
  Spanish, and the OCFD band-plan footer stays outside the scroll. No solver,
  domain, schema, simulation, or report change.

- **Scroll-heavy generator dialog audit (UX54).** The twelve tall generator
  dialogs now use the shared `FormDialogFrame` with a single semantic column,
  a form scroll, and notes and OK/Cancel outside the scroll. ADR-0056 records
  the per-dialog decision; no two-column migration was needed. Stacked Yagi
  now places its level, spacing, and feed controls above the embedded Yagi
  editor. Primary controls stay visible at 1920×1080 and the 1366×768 cap,
  with no horizontal scrollbar. No solver, domain, schema, simulation, or
  report change.

- **Generator dialog layout track closure (UX55).** Fan dipole, Ringo, inverted
  V, and inverted L now use `FormDialogFrame` without a form scroll, and all 25
  family generator dialogs use the shared scaffold. The layout guard has no
  exceptions. A 400-check offscreen matrix (25 dialogs × light/dark ×
  Medium/Large × EN/ES × 1366×768/1920×1080) found no action outside the dialog
  and no horizontal scrollbar. The final interactive desktop 125%/150% scaling
  confirmation remains manual. No solver, domain, schema, simulation, or report
  change.

### Changed

- **Shared Qt worker lifecycle (UX45).** All 14 UI `QThread` sites now run
  through one `TaskRunner` controller. It queues worker results to the GUI
  thread, ignores late results from abandoned tasks, emits terminal signals
  only after the thread stops, cancels cooperatively, and closes with a bounded
  wait. A worker that does not stop in time is detached and deletes itself
  instead of destroying a running thread. The modal project open/save and
  end-fed convergence paths use the same controller. An architecture test now
  forbids direct `QThread`/`moveToThread` use outside the controller. No
  schema, solver, domain, or project-format change. See
  [`ADR-0053`](docs/ADR/0053-qt-worker-task-lifecycle.md).

## [0.10.1] - 2026-11-24

### Fixed

- **Live tuning worker handoff.** Preview results are now queued back to the
  dialog's GUI thread, and closing while a preview is running detaches a
  still-running worker instead of destroying its `QThread`. This removes the
  unsafe cross-thread widget updates that caused the Windows 3.12/3.13 UI
  suite to hang or abort.

### Changed

- **Application icon refresh.** Replaced the flat antenna badge with a larger,
  higher-contrast Yagi emblem on a deep blue gradient, keeping the orange feed
  point. The SVG master, 256 px PNG, and multi-resolution Windows ICO were
  regenerated. No functional change.

## [0.10.0] - 2026-11-24

### Added

- **Uniform radial droop for verticals (VR1).** The vertical template adds one
  downward angle for every radial. Radial length stays the physical conductor
  length, so the horizontal span and tip height are explicit and the tips must
  stay above ground when the base is elevated. Schema 61 adds
  `radial_droop_deg` with a no-value-rewrite 60→61 migration; older projects
  load at 0° with unchanged geometry. The editor, EN/ES help, scene summary and
  plan span, design summary, construction sheet, live tuning, and a locked
  family-optimizer variable with a hard tip-clearance constraint are covered.
  The phased vertical does not share the field, and there is no performance
  claim. See [`ADR-0052`](docs/ADR/0052-uniform-radial-droop.md).
- **Live tuning preview.** **Tools → Live Tuning...** debounces a coarse
  single-frequency solve while the operator drags the primary dimension, with
  pattern disabled and no saved result. The dialog reports SWR, R, X, and |Z|,
  cancels stale previews, and **Apply and simulate** routes the dimension
  through the normal design/undo path before the full run. Apply closes the
  dialog and starts the full simulation. The preview discards any in-flight
  result when the dimension, value, or pattern option changes, and stops its
  debounce timer when the dialog is applied, closed, or rejected. A dimension
  selector exposes family-specific length dimensions such as height, spacing,
  radial length, feed height, and reflector spacing, not only the primary
  dimension. The selector also covers managed
  angles, counts (radial and top-hat wires), and transformer/feed ratios. An
  optional coarse elevation-cut pattern preview accompanies the impedance
  preview when the solver supports far fields. No schema or solver change.
- **Yagi mast conductor (first support-structure slice).** A Yagi can include
  one optional vertical mast wire behind the reflector, with editable diameter
  and offset. It uses the element material, is drawn and included in the wire
  schedule/BOM, and is persisted in schema 57 with zero defaults. Optional
  guy wires from the mast top to 2–4 ground anchors are persisted in schema 58.
  The mast is not connected to the elements; boom mounting, towers, and
  structural hardware remain unmodeled. No solver change. See
  [`ADR-0048`](docs/ADR/0048-yagi-mast-conductor.md).
- **Tuner matchability.** **Tools → Tuner Matchability...** checks a bounded
  L, Pi, or T tuner at the simulated frequencies. It accepts capacitance and
  inductance ranges, ideal/E12/E24 component values, and a Pi/T design Q; the
  read-only table reports frequency, band, load R/X, matched/out-of-range/no
  solution, SWR, loss, and the limiting part. Out-of-range L/Pi/T designs try a
  bounded best-effort search and fall back to bypass when they do not improve
  the raw SWR. The table can show simulated frequencies or amateur-band centers,
  and reports input/load voltage and current for the entered power. Ranges are
  operator inputs, not a specific commercial ATU model, and the check does not
  run a solver. Per-component branch ratings remain optional follow-ups. No
  solver or schema change.
- **Smith chart and matching workbench.** The results area now has a
  **Smith** tab with a normalized impedance locus, constant-resistance circles
  and reactance arcs, a hover readout, and a frequency marker. A reference-plane
  selector shows the post-chain result, the raw antenna feedpoint, or a
  project-feed-line-only preview. Imported measurements can be overlaid on the
  display reference impedance. A lossless feed-line preview accepts editable
  length, `Z0`, and velocity factor, and a matching preview designs an L, Pi, or
  T network from the marker point to the display `Z0` with an optional design Q.
  The chart exports to PNG/SVG or CSV with every simulated, measured, and
  preview point. Manual matching-component entry and network optimization remain
  follow-ups. No solver, schema, or electromagnetic-model change. See
  [`docs/SMITH_CHART.md`](docs/SMITH_CHART.md).
- **VNA import 2.0.** Import multiple CSV, `.s1p`, or `.s2p` files or drop
  them onto the main window. CSV parsing handles decimal commas, semicolon
  delimiters, thousands separators, per-row Hz–GHz units, and NanoVNA
  Saver/RigExpert/miniVNA/DG8SAQ detection, with a manual column-mapping fallback
  remembered for the session. `.s2p` uses only the explicitly selected port
  (S11 or S22), never S21. Duplicate names ask to replace or create a numbered
  copy, malformed rows report row context, and oversized files are rejected.
  No solver or project-schema change.
- **Decision metrics, band-edge overlay, and circular polarization.** The
  Diagnostics tab now shows 2:1 SWR bandwidth (bracketed or sweep-edge
  unbracketed), HPBW in both planes, front-to-back, sidelobe level, takeoff,
  efficiency, directivity, realized gain, pattern resolution, axial ratio,
  polarization sense, co-pol CP gain, and cross-polar discrimination. The SWR
  chart marks catalog amateur-band edges. Frequency CSV and HTML/PDF reports
  include the new metrics, and missing pattern data is explicitly unavailable.
  The circular values use the stored axial ratio and are labelled descriptive,
  not a validated circular-gain reference. No solver or schema change.
- **Segmentation convergence study.** **Simulation → Convergence study...**
  runs the canonical model at 0.10, 0.05, 0.025, and 0.0125 wavelength per
  segment, reports R/X/|Z|/SWR and per-wire segment/radius metrics, and computes
  a self-consistency verdict with documented converged/marginal thresholds.
  Pattern gain and takeoff are evaluated at the coarsest and finest densities
  only. Cancellation keeps completed densities, invalid points stay visible, and
  the table exports to CSV. The UI and report explicitly say self-consistency,
  not validated accuracy. No schema or solver change.
- **Autosave and crash recovery.** While a project has unsaved changes,
  AntennaDesk writes an atomic `.antennadesk` recovery copy plus metadata in
  the application-data folder. Startup offers **Recover** or **Discard**; a
  normal save or close removes the copy, and a crash leaves it intact. A missing
  original path opens the recovered project as untitled so **Save** falls back
  to **Save As**. Autosave is enabled by default and can be disabled in
  Preferences. No project-schema change.
- **Recent projects and start-page examples.** The start page now lists up to
  ten recent files from local QSettings, shows only their file names, opens a
  project on activation, removes missing or selected entries, and creates
  normal editable 40 m dipole, 20 m Yagi, and 20 m vertical examples. The
  reference-library button opens the existing catalog. An optional **Restore
  the last project on startup** preference reopens the newest recent project
  when its file still exists. No project-schema change.
- **Portable NEC-2 deck export and copy.** **File → Export → NEC Deck...**
  writes the current model and simulation spec as a deterministic `.nec` file,
  and **Copy NEC Deck** puts the same text on the clipboard. The provenance
  header records project, design, antenna type, application/solver versions,
  frequency plan, reference impedance, ground, segmentation, transformer, and
  post-processed feed-line/matching context. It never includes raw solver
  output or local paths. A real NEC2C round-trip reproduces the simulated
  feedpoint impedance.
- **Beverage feed matching and ground-referenced stubs.** Beverage designs now
  include a short vertical feed stub at the near end, a grounded termination
  stub, and an ideal feed transformer (default 9:1) that is applied to the
  reported impedance and SWR. The editor exposes the transformer ratio, the
  family optimizer searches it with 1:1, 4:1, 9:1, and 16:1 choices, and the
  construction sheet and summary report it. Schema 56 adds the transformer
  field without rewriting existing geometry. The transformer is an ideal
  matching assumption, not a validated loss model.
- **Multi-band HexBeam domain and schema.** `HexbeamParameters` now accepts an
  optional tuple of `HexbeamBand` records for one to five nested bands on the
  shared six-spreader frame. The largest band defines the turning radius; each
  higher band uses a linearly scaled nested radius. Each band adds its own
  driver/reflector halves, tip gap, feed gap, and vertical offset; each
  simulation excites one selected band while the other bands remain passive.
  Schema 55 adds the optional band list without rewriting existing single-band
  values. The published five-band preset, editor, nested scene, and per-band
  reports were added in C7b; full multi-band optimization and frequency scaling
  are explicitly unavailable, and the selected-band optimizer is described
  below. The real coax harness, coupling, and balun are not modeled.
- **HexBeam frequency-first estimate.** **Estimate Dimensions...** now scales
  the published G3TXQ 20 m row linearly to the requested frequency and creates a
  single-band starting design. The result warns that the other published bands
  must be added in the editor; no multi-band performance or feed-harness claim
  is made.
- **Selectable active HexBeam band.** A transient **Active band** selector
  chooses which band's feed marker, half-lengths, tip gap, turning radius, span,
  and detail inset are shown. The selected band's wires are emphasized and the
  other bands remain visible. The selection is view-only and not persisted.
- **Editable HexBeam band table and custom band sets.** Published checkboxes
  now seed an editable table with label, frequency, driver/reflector halves,
  tip gap, feed gap, and vertical offset columns. Rows can be added or removed
  within one to five bands; removing down to one row returns to a single-band
  design. Rows must stay ordered from lowest to highest frequency. Unchanged
  cells keep their exact canonical values, custom labels and frequencies are
  allowed, and custom sets are marked in the editor and in reports. Switching
  to a published preset asks before discarding custom or reference-scaled rows.
- **Optional 3D report figures.** Preferences now includes **Include static 3D
  far-field figure**, enabled by default, and **Include 3D figure in each
  analyzed band**, disabled by default because it enlarges band reports.
  Turning the primary option off omits all 3D wireframes from both HTML and PDF
  reports while keeping the 2D cuts and Pattern tab unchanged. Both settings
  are persisted with the other UI preferences.
- **Band analysis defaults to 100 points per band.** Family band plans,
  including broadband families and explicit two-band plans, now start with 100
  points per band. Before a run, the pattern budget is fitted as before and the
  estimated compressed project size is checked: above 32 MB the app asks for
  confirmation, and above the 64 MB project limit it blocks the run with a
  message to reduce points or bands. The pattern resolution may still be
  coarsened or disabled to fit the storage budget, and the effective choice is
  reported.
- **Static 3D far-field wireframe in reports.** The HTML and native PDF reports
  now include one deterministic vector 3D total-gain wireframe in the primary
  far-field section. It uses the stored angular grid, a numeric dBi legend,
  maximum-gain marker and direction, X/Y/Z cues, and a ground ring for grounded
  models. The displayed mesh is capped at 19×37 vertices while the stored
  pattern and 2D cuts stay at full resolution. Band sections keep the 2D cuts
  only, and single-cut or missing-grid results show an explicit unavailable
  message instead of a synthesized surface.
- **Dense generated impedance/SWR sweeps.** Generated single-design templates
  now default to 100 computed points, including the two-band shared plan and
  the G5RV, ZS6BKW, and Zepp custom presets. The impedance and SWR charts keep
  every computed point in the line, table, cursor, and exports; only the
  visible symbol layer is thinned above 20 points. Custom sweeps still override
  the template plan, and band-analysis defaults are unchanged.
- **Optimizer evaluation-mode scope.** The optimizer dialog now labels the
  modes **Single frequency**, **Band-edge sweep**, and **Robust (dimensional
  tolerance)**. A new evaluation-scope line shows the resolved plan source and
  size, distinguishes the current band plan from manual edges and the
  design-frequency fallback, and explains that a monoband design can use a
  three-point band-edge sweep without running Analyze Bands. Robust remains a
  dimensional-tolerance mode independent of the band plan. The unused
  descriptor capability flags were removed; both modes are generic.
- **Design-frequency consistency for Moxon and Yagi.** Both editors now track
  whether their managed geometry is still the generated default. A pristine
  frequency change regenerates the Moxon 20 m reference or scales the Yagi
  table; after an edit, add/remove, loaded project, or optimizer result, the
  geometry is preserved and a stale message names the explicit rebuild action.
  The Moxon form warns when the rectangle width is grossly inconsistent with
  the design frequency, and a grossly mismatched Yagi is rejected by the
  optimizer with `optimize.unavailable.frequency_mismatch` before the solver
  starts.
- **Frequency/family optimizer regression matrix.** A 243-test matrix now
  covers 1.8, 3.5, 7, 14, 28, 50, 144, 435, 1296, 2400, and 5800 MHz across
  every supported optimizer family. It asserts initial bounds, non-degenerate
  spans, exact rebuilds, and valid starting geometry. A 2.4 GHz Moxon
  regression rejects the old `0.67 λ` gap, and real NEC2C runs cover
  high-frequency Moxon, Yagi, quad beam, biquad, discone, dipole, and vertical
  designs. These are invariant and completion checks; no accuracy claim is
  added.
- **Optimizer diagnostics and Moxon Apply Best guard.** Bound-hit
  recommendations now apply to every family. The optimizer variable table uses
  adaptive units and states that Current is the start with no silent clamp.
  Moxon dialogs show initial gap/λ and gap/radius; Apply Best and Apply Best SWR
  revalidate the selection and ask for confirmation within 5% of a geometry
  envelope edge or below two conductor diameters. The Moxon default objective
  is now Target impedance, matching the 50Ω reference.
- **Thin-wire model-quality gate.** High-frequency models now get a shared
  segment/radius policy. Short wires reduce their segment count to reach a
  ratio of 8 when the resulting segment is still at most 0.1λ; otherwise the
  extended thin-wire kernel is selected automatically when the solver supports
  it. The optimizer rejects candidates with a ratio below 2 or over-segmented
  long wires, while tiny feed/load/return structural wires keep their
  intentional segmentation. This removes the 2.4 GHz Moxon tip warning without
  changing the gap geometry. NEC2C comparisons document the kernel's impedance
  effect; no accuracy claim is made.
- **Moxon high-frequency estimate policy.** The Cebik 20 m Moxon is
  reference-scaled only inside the 20 m band (14.0–14.35 MHz). Outside it, the
  estimate is explicitly heuristic with a wider `max(5% width, gap)` tolerance,
  an extrapolation assumption, and a high-frequency warning that the wire
  radius is not scaled. The starting gap must clear two conductor diameters;
  otherwise the estimate is unsupported. The 14.17 MHz reference stays exact,
  the 28.5 MHz default stays heuristic, and no high-frequency published
  reference is implied.
- **High-frequency Yagi bounds and QA.** The Yagi optimizer no longer uses the
  absolute 0.05 m element floor or 0.01 m steps. Element, gap, height, folded,
  and beta-hairpin bounds are relative to the current frequency-scaled design,
  with conductor spacing based on the element radius. A 5/10/15/20/32-element
  matrix at 1.5/2.4/5.8 GHz verifies initial bounds, DL6WU taper constraints,
  span-normalized steps, and exact rebuild. Real NEC2C smoke runs complete for
  2.4 GHz 15/32 elements and 5.8 GHz 5/15 elements; no gain claim is made.
- **Moxon gap geometry contract.** The Moxon optimizer now moves the gap
  directly and derives the driven tip instead of exposing two redundant tip
  variables. A shared validator enforces gap/λ, gap/depth, gap/width,
  width/depth, tip/depth, tip-sum/depth, and conductor-clearance limits anchored
  to the Cebik 20 m reference and the 2.4 GHz high-frequency control. The editor
  warns before the design becomes invalid, the domain constructor rejects it,
  and the old 0.67λ gap failure is infeasible. The pre-HF6 estimator reports a
  scaled gap that cannot clear the conductor as explicitly unsupported instead
  of changing the wire radius.
- **Frequency-aware optimizer bounds.** Family search ranges are now relative to
  the current design instead of using fixed 0.1/0.5/0.05 m floors. This restores
  sensible Moxon, vertical, Yagi, quad, discone, hexbeam, J-pole, Ringo, and
  other VHF/UHF searches without clamping the starting antenna. Remaining hard
  floors are physical: zero height/base planes, conductor clearance for gaps and
  spacings, the end-fed feed section, electrical component minima, and the
  biquad small-feature reference. Optimizer steps scale with the search span.
- **No silent optimizer clamping at VHF/UHF.** Family optimizer descriptors now
  reject a current design whose active variables are outside their search
  bounds, non-finite, represented by a degenerate span, or unrepresentable for
  an integer/choice variable. **Optimize** is disabled with a message naming
  the family, variable, value, and bounds; unlocking a bad variable in the
  dialog is blocked before the solver starts, and the engine returns an error
  instead of evaluating a clamped design. Locked variables remain context and
  keep their initial values. This makes high-frequency Moxon, vertical, and
  Yagi designs fail explicitly until HF3 supplies frequency-aware bounds.
- **Selected-band HexBeam optimizer.** For a multi-band design, **Optimize**
  targets the **Active band**. It searches only that band's driver/reflector
  halves, tip gap, and height while the shared turning radius, conductor, and
  every other band stay fixed. Validation enforces the band's nested frame,
  conductor spacing, and a conductor-diameter clearance between adjacent band
  radii. Each candidate excites only the target band and is evaluated at its
  frequency, and the dialog shows the target band. Full multi-band optimization
  remains unavailable.
- **Multi-band HexBeam stack scaling.** In multi-band mode, changing the
  primary frequency uniformly scales the selected published stack while the
  target remains inside the primary band. Band frequencies, lengths, gaps,
  offsets, and the shared radius scale together; the editor preserves the
  scaled rows, marks them reference-scaled with nominal labels, and rejects
  out-of-band targets. This is a starting-set scaler, not a general multiband
  estimator or optimizer.
- **Multi-band HexBeam preset and editor.** The HexBeam editor now offers
  checkboxes for the published 20/17/15/12/10 m set, a read-only per-band table,
  and nested scene rendering. Two or more selected bands use the G3TXQ table;
  the largest band defines the shared turning radius and the lowest band sets
  the reference height. The single-band 20 m reference was reconciled from
  219/207 to 218/412 in driver/reflector dimensions. Reports include per-band
  rows. Each analysis excites one selected band while the other bands remain
  passive; real NEC2C runs complete for 20, 15, and 10 m. Full multi-band
  optimization and automatic frequency scaling remain unavailable; the
  selected-band optimizer is described above, and the coax harness, inter-band
  coupling, and balun are not modeled.
- **Biquad and double-biquad feed transformer.** New designs start with an
  ideal 4:1 feed transformer, editable in the design panel and persisted in
  schema 53. The ratio is applied to the reported SWR and to the feed-connection
  guidance; it does not change the NEC geometry. Set 1.0 to show the raw
  antenna impedance. The transformer is ideal: balun loss, common-mode current,
  balance, and power handling are not modeled. The family remains experimental;
  the 4:1 starting ratio is a practical convenience, not a validated
  feedpoint-impedance claim.
- **Quad-beam feed transformer.** New two-element beams start with an ideal
  4:1 transformer and three-element beams with 2:1, editable in the design
  panel and persisted in schema 54. The ratio is applied to the reported SWR
  and feed-connection guidance without changing the NEC geometry; set 1.0 for
  the raw impedance. The transformer is ideal, and the family remains
  experimental.
- **Quad beam frequency-first estimator.** **Estimate Dimensions...** now
  supports two- and three-element quad beams with the documented quarter-wave
  side and fifth-wave spacing heuristic. The dialog asks for the element count;
  applying preserves the reflector/director scales, transformer ratio, and
  installation height. At 144 MHz the starting side is about 0.494 m. The
  estimate remains heuristic and does not claim validated gain or impedance. No
  schema or solver change.
- **Explicit scale-to-frequency action.** **Design → Scale Geometry to
  Frequency...** scales an already tuned design by the old/new frequency ratio
  for the wire dipole, folded dipole, loop, quad beam, biquad, discone, and
  hexbeam. Installation height, conductor, ground, feed line, and matching
  values are preserved. The action is approximate, not an optimizer, and is
  disabled with an explanation for loaded, trapped, multiband, Yagi/Moxon, and
  fan-dipole designs. It enters undo history; no schema or solver change.

### Changed

- **Adaptive length display units U1–U6.** The display-units track is complete
  after the manual desktop light/dark and font-scaling QA on 2026-11-24; no
  blocking findings. The automatic/fixed metric and imperial policy, adaptive
  scenes, family editors, dialogs, reports, and CSV/DXF exceptions are closed.
- **Bounded cliff site ground (DL7).** `ADR-0051` implements a project-level
  cliff/second-medium profile that changes far-field patterns only; SWR and
  currents stay on the design's first-medium ground. Schema 60 adds
  `site_ground` with a metadata-only 59→60 migration. **Tools → Site Ground...**
  edits the profile, the NEC adapter emits the second medium and `RP 2`/`RP 3`,
  and the NEC/HTML notes state the far-field-only limitation. A real nec2c test
  confirms unchanged impedance with a changed pattern. The native radial screen
  remains unavailable until a validated reference exists. No external site
  reference is available, so the DL7 evidence label stays B/C. DL4 (near-field
  and RF exposure) is canceled as not relevant enough to the amateur design
  workflow.
- **ZIP project container (PF1 slice 1).** `.antennadesk` is now a
  deterministic ZIP container (container version 1, schema 59) with separate
  metadata, design, run, raw-solver-text, and optimization entries. The
  manifest records each entry's kind, sizes, CRC32, and SHA-256; reads are
  bounded and verified. Container, total, manifest, per-entry, entry-count, and
  path limits are enforced on save and load. Writes remain atomic. Gzip, plain
  JSON, and schema 58 and older are rejected deliberately; there is no legacy
  reader or migration. Opening now uses a manifest-indexed `ProjectSession`:
  metadata and designs load eagerly, while runs load only for the selected
  design or a report. A failed oversized open offers design-only recovery, and
  **File → Save Design Only...** writes metadata and designs without runs or
  optimization summaries. `prepare_payload()` now returns a `PreparedProject`
  with the exact compressed and expanded sizes, entry count, and limits, and
  the large-project warning reports both sizes. Saving and compaction now copy
  unchanged run entries from the source container, serialize only new runs, and
  reopen the session after writing; the fallback is a full materialization for
  custom stores or new runs plus retention. Manual validation of the
  incident-scale project passed on 2026-11-24. See
  [`ADR-0050`](docs/ADR/0050-zip-project-container.md).
- **Typed simulation-spec assembly moved out of the main window.** The
  per-family `SimulationSpec` builders and far-field pattern presets now live
  in the Qt-free application layer (`application/simulation_specs.py` and
  `application/pattern_resolution.py`). The main window keeps only the
  form-controlled basic dipole/folded/loop path and applies the project chain.
  No solver, schema, or user-visible behavior change.
- **Pattern-budget planning moved out of the main window.**
  `application/pattern_planning.py` now chooses pattern snapshots, the finest
  fitting angular step, the disabled-pattern fallback, and the shared per-band
  step. The main window only presents the budget and stores the pending
  diagnostic. No behavior change.
- **Catalog and template routing moved out of the main window.**
  `ui/catalog.py` owns the New Antenna and Change Template dialog tables,
  including variant keys, presets, feed-line, band-plan, and typed-parameter
  extraction. The main window keeps the save prompt, project creation, undo
  history, and template application. No behavior change.
- **Export file plumbing moved out of the main window.**
  `ui/exporters.py` owns the save dialogs, suffix normalization, writer
  dispatch, geometry/report figure generation, and pattern-image batch paths.
  The main window keeps only the current project/result context, error dialog,
  and exported-status update. No behavior change.
- **Measurement and wire-model imports moved out of the main window.**
  `ui/import_actions.py` owns the VNA file picker, `.s2p` port choice, column
  mapping fallback, duplicate-name handling, measurement record building, and
  the NEC-2/MMANA parse-and-create flow. The main window keeps save prompts,
  project application, dirty state, and measurement refresh. No behavior
  change.
- **Project file workers and progress moved out of the main window.**
  `ui/project_io.py` owns the open/save file pickers, worker threads, modal
  progress dialogs, payload preparation, and bundle-worker execution. The main
  window keeps project state, history, size warnings, recent files, and
  recovery policy. No behavior change.
- **Autosave and recovery cadence moved out of the main window.**
  `ui/recovery_actions.py` owns the 30-second autosave timer, the 2-second
  debounce, recovery-file clear/load/save, the corrupt-file warning, and the
  startup restore/discard prompt. The main window supplies the current project
  and policy callbacks. No behavior change.
- **Element-optimizer dialogs moved out of the main window.**
  `ui/element_optimization_actions.py` owns the Yagi, fan-dipole, Moxon, loop,
  vertical, inverted-V, Ringo, and ZS6BKW variable/build/band setup and dialog
  execution. The main window keeps the shared solver/form checks, applies the
  selected parameters, and starts the full simulation. No behavior change.
- **Family, length, and synthesis dialogs moved out of the main window.**
  `ui/optimization_actions.py` owns the dialog construction and selected-result
  extraction for the family optimizer, primary-dimension search, and impedance
  synthesis. The main window keeps band-plan/context assembly, parameter
  application, optimization-summary persistence, and the final simulation. No
  behavior change.
- **UI adapter boundary closed.** Project-size limits moved to
  `application/project_limits.py`; the solver factory, pre-flight runner, and
  NEC deck exporter are injected by `ui/app.py`. `ui/main_window.py` no longer
  imports persistence or solver details, and the architecture allowlist now
  contains only composition-root entries. No behavior change.
- **Recent-project actions moved out of the main window.**
  `ui/recent_actions.py` owns recent-list refresh, missing-file removal, and
  restore-last-project behavior; the main window keeps the save prompt and the
  status update. No behavior change.

### Fixed

- **Save/load size invariant.** Saving a project now checks the expanded JSON
  size before touching the destination file, re-checks it in the write path,
  and refuses to create a file that could not be reopened. The save flow
  reports compressed and expanded limits separately and offers to compact the
  simulation history and retry. A new invariant test asserts that `save()`
  either raises or produces a file `load()` accepts. No schema or solver
  change; the ZIP container remains PF1. See
  [`ADR-0050`](docs/ADR/0050-zip-project-container.md).
- **Bounded project decompression.** Loading a gzip-compressed project now
  stops at 256 MB of expanded JSON and reports a size error instead of
  materializing an unbounded payload. Normal project files are unchanged.
- **Oversized import guard.** NEC-2, MMANA, and VNA text imports reject files
  above 16 MB before decoding. Parser-specific row and character limits still
  apply; normal files are unchanged.
- **Autosave CPU regression after simulations.** Recovery snapshots now exclude
  completed simulation runs and their raw NEC input/output, update on a
  debounced design-change trigger instead of every five seconds, and are capped
  at 2 MB. Recording a simulation result no longer starts an autosave when the
  design was already saved. A normal save still clears the recovery copy. This
  removes the sustained compression/write load after Simulate while preserving
  crash recovery for design, measurement, and journal edits.
- **Documentation truth pass.** README status is now pre-1.0 instead of
  pre-alpha. The architecture, domain, solver-adapter, and user-guide text no
  longer claims that directivity/realized gain are unseparated, that simulation
  results are not persisted, that progress is unavailable, that only power gain
  is shown, that feed-line loss is absent from realized gain, or that the
  optimizer has no mechanical constraints. The current schema is documented as
  56, and a documentation test guards the corrected claims.
- **Grounded vertical connections are no longer lifted by the NEC clearance.**
  The 1 cm ground clearance is now applied only when a wire lies in or near the
  ground plane. A vertical wire that ends on the ground plane keeps its
  endpoint at `z = 0`, so Beverage feed and termination stubs are actually
  connected to ground and the termination resistor absorbs the traveling wave.
  Ground-mounted radials and horizontal wires at ground level retain the
  clearance approximation and its warning.
- **Multi-band HexBeam analysis and estimator.** **Analyze Bands** now
  defaults to the bands selected in the design and excites one band at a time,
  leaving the other bands as passive conductors. This removes the negative
  input resistance and "Simulation failed" results at 15 and 10 m caused by
  driving several separated ideal sources simultaneously. **Estimate
  Dimensions...** is enabled for a single-band reference-scaled HexBeam start.
  Multi-band optimization remains explicitly unavailable.
- **HexBeam geometry.** The single-band model now routes the M-shaped driver
  and rear U-shaped reflector on the six-spreader frame instead of solving the
  wire tips outside the turning radius. At 20 m the span is the 6.60 m frame
  diameter, the drawn tip gap is the 24 in spacer, every wire point stays inside
  the 130 in radius, and the reflector midpoint sits at the rear side. The model
  now has ten canonical wires (feed, four driver segments, and five reflector
  segments); the former 9.03 m span and 0.67 m drawn gap are gone. The
  reflector fore-aft trim replaces the former center-offset meaning, and the
  total conductor reports the sum of the modeled wires. Existing projects keep
  their stored parameters; their derived geometry changes when reopened. No
  schema or solver change.
- **Quad beam frequency-first starting dimensions.** A new or changed-template
  quad beam now seeds its loop side and reflector/director spacing from the
  requested design frequency instead of the 14.1 MHz default. At 144 MHz the
  starting side is about 0.494 m instead of 5 m. The editor also exposes
  **Load starting dimensions**; the action preserves the installation height,
  conductor, ground, length factors, and transformer instead of resetting the
  height to a quarter wave. No schema, solver, or numerical-model change.
- **Frequency-first starting dimensions for the remaining generators.**
  Hexbeam, discone, trapped Yagi, and phased-vertical generators now load
  their published or quarter-wave starting geometry at the requested frequency
  instead of only changing the frequency field. Each editor exposes **Load
  starting dimensions** and preserves its installation and matching fields.
  No schema or solver change.
- **Moxon height range.** The Moxon height field no longer inherits Qt's
  `99.99` maximum, so tall installation heights can be entered.
- **Hexbeam UHF small features.** The tip gap, feed gap, and element separation
  fields now use a smaller minimum and four decimals, so the 435 MHz published
  geometry can be entered without clamping.
- **Adaptive Yagi element table.** The editable element table now chooses one
  length unit per table from its largest position/length and shows it in the
  header: meters at 145 MHz and centimeters at 435 MHz. Radius cells remain
  mm/in. The table unit re-evaluates on frequency, preset, and model loads.
- **Adaptive log-periodic table.** The read-only element table follows the same
  per-table unit policy and shows the selected unit in its headers.
- **Small UHF feature floor.** The shared length bounds now allow 1 mm in metric
  and 0.003 ft in imperial instead of the old 0.1 m / 0.3 ft floor, so UHF gaps
  and small construction features are no longer clamped by the generic range.
- **LengthFieldSpec helper.** Added a shared per-field specification and
  `LengthField` wrapper for physical ranges, steps, decimals, suffixes, scale
  hints, and metric/imperial/automatic unit conversion. It is tested but not yet
  wired into every family form.
- **Discone form migration.** The cone height, cone radius, and disc radius now
  use `LengthFieldSpec`; with the automatic policy they switch to cm for UHF
  designs while fixed-unit forms keep the previous behavior.
- **Moxon form migration.** Width, depth, reflector/driven tips, and height now
  use `LengthFieldSpec`; the automatic policy shows the 435 MHz dimensions in
  cm while preserving the installation height in meters.
- **Hexbeam form migration.** Driver/reflector half-lengths, turning radius,
  tip gap, feed gap, element separation, and height now use `LengthFieldSpec`;
  automatic units show the 435 MHz details in cm while keeping the installation
  height in meters.
- **Quad-beam form migration.** Loop side, reflector/director spacing, and
  height now use `LengthFieldSpec`; automatic units show UHF loop dimensions in
  cm while keeping the installation height in meters.
- **Trap-Yagi form migration.** Driven length, reflector/director spacing, trap
  inset, and height now use `LengthFieldSpec`; automatic units show UHF element
  details in cm while keeping the installation height in meters.
- **Phased-vertical form migration.** Element spacing, element height, base
  height, and radial length now use `LengthFieldSpec`; automatic units choose
  the unit per field, so a 14 MHz array keeps its main dimensions in meters
  while a 0.25 m base height shows in centimeters.
- **Discone form completion.** Base height and disc gap now use
  `LengthFieldSpec` too, completing the per-field migration for that family.
- **Vertical form migration.** Radiator height, base height, radial length,
  loading-coil offset, and top-hat radius now use `LengthFieldSpec`. Radial
  presets write canonical meters through the fields, so applying a preset with
  automatic units keeps the correct physical geometry; a 14 MHz vertical shows
  its radiator and radials in meters and the base/top-hat details in
  centimeters.
- **OCFD and Beverage migrations.** OCFD length/height and Beverage
  length/height now use `LengthFieldSpec`; automatic units keep a 20 m OCFD in
  meters while a 0.25 m height shows in centimeters.
- **Fan-dipole migration.** Apex height uses `LengthFieldSpec`, and the editable
  element table now chooses one length unit per table and shows it in the
  header. A 435 MHz fan shows short elements in centimeters while the 12 m
  apex stays in meters.
- **Inverted-L and inverted-V migrations.** Inverted-L vertical/horizontal/base
  dimensions and inverted-V apex/leg lengths now use `LengthFieldSpec`;
  automatic units show a 0.25 m base or apex detail in centimeters while the
  main HF wires stay in meters.
- **Magnetic-loop migration.** Loop diameter, height, and gap now use
  `LengthFieldSpec`; automatic units keep the 1 m loop in meters and show the
  5 cm gap in centimeters.
- **Biquad and Ringo migrations.** Biquad loop side/reflector spacing/base and
  Ringo radiator/ring diameter/ring height now use `LengthFieldSpec`; automatic
  units keep the Ringo radiator in meters while its 0.33 m ring shows in
  centimeters.
- **Trap and loaded dipole migrations.** Trap-dipole inner/outer lengths/height
  and loaded-dipole total length/height/link offset now use `LengthFieldSpec`;
  automatic units show UHF dipole sections in centimeters while the 10 m
  installation height stays in meters.
- **Main dipole/folded-dipole/loop migration.** The shared design form now uses
  `LengthFieldSpec` for length, folded-element spacing, height, and sag. This
  covers the wire dipole, folded dipole, and loop templates and preserves the
  canonical geometry through unit changes.
- **Moxon and quad-beam follow-up.** Clearance warnings, reference presets, and
  starting-dimension reloads now read the `LengthField` values instead of
  converting the spin-box text with the old fixed unit, so automatic units
  cannot corrupt the generated geometry.
- **SCV, T2FD, and Zepp migrations.** SCV horizontal/vertical/base/feed-offset
  dimensions, T2FD length/spacing/height, and Zepp radiator/matching/spacing/
  base dimensions now use `LengthFieldSpec`; automatic units keep long HF wires
  in meters while short spacing and low base heights use centimeters.
- **J-pole and transmission-line-doublet migrations.** J-pole/Slim-Jim
  radiator/stub/spacing/feed/gap/base dimensions and the G5RV/ZS6BKW doublet
  dipole/height/feed/line dimensions now use `LengthFieldSpec`; a 145 MHz
  J-pole shows its 1 m radiator in meters and its small stub/gap details in
  centimeters.
- **Yagi detail and log-periodic field migrations.** Yagi height, taper tip,
  folded-driven spacing, and beta-hairpin length/spacing now use
  `LengthFieldSpec` alongside the adaptive element table. The log-periodic
  longest-element and height fields use the same wrapper; its existing
  frequency scaling now works in canonical meters, so the table and field units
  stay consistent.
- **End-fed form migration.** End-fed length, feed section, feed/end heights,
  bend height, loading-coil offset, counterpoise length/height, and installation
  return now use `LengthFieldSpec`. The bend range is enforced in canonical
  meters, so mixed auto units cannot clamp or reinterpret the bend geometry.
  The shared `LengthField` now exposes a dynamic physical range and a value
  setter that keeps the chosen display unit.
- **U3 family-editor audit.** Every antenna-family editor now uses
  `LengthFieldSpec`, and the editable Yagi, log-periodic, and fan-dipole tables
  use one unit per table. New parameterized tests cover all 26 forms for
  automatic metric/imperial round-trips and frozen field suffixes while
  editing, alongside the existing fixed-unit and radius coverage.
- **Canonical-result regressions.** New tests assert that unit changes preserve
  the canonical Moxon solver geometry, design-from-frequency estimates, bounded
  optimization bounds, and synthesis variable bounds. These complement the
  unchanged solver/domain suites and prove that the presentation work does not
  alter simulation, estimation, or optimization inputs.
- **U4 optimization and synthesis dialogs.** The bounded length optimizer,
  family-optimizer boom/turning constraints, feed-line length, G5RV/ZS6BKW
  heights, synthesis bounds, and design-from-frequency height/base/end fields
  use `LengthFieldSpec` and accept `DisplayUnits`. Result strings choose their
  unit from each value, and fixed-unit callers keep the previous presentation.
- **U4 auxiliary dialogs.** Comparison reference height, transmission-line
  offsets/lengths, custom-wire coordinate tables, radial length, and feed offset
  use the same policy. The custom table shows one coordinate unit in its
  headers while radius stays mm/in; robustness result rows format each length
  with `DisplayUnits`.
- **U5 report summary and schedule migration.** Construction-sheet and
  HTML/PDF report summary rows, installation profiles, feed/matching rows,
  loads, transmission lines, BOM totals, feed height, family dimension tables,
  and wire schedules now accept `DisplayUnits`. The wire schedule picks one unit
  per table and shows it in the HTML header; the PDF schedule uses the same
  unit. The title block and footer state metric/imperial auto/fixed. CSV stays
  canonical meters/mm and DXF keeps meter coordinates with `$INSUNITS=6`.
  `DisplayUnits` now lives in a Qt-free `presentation` module shared by the UI
  and reporting layers.
- **U5 construction notes and family dimensions.** Every family-specific
  construction dimension row now uses `DisplayUnits`, and construction-prose
  notes choose one unit per note from their largest length while preserving the
  canonical geometry. Fixed-unit callers retain the previous four-decimal meter
  presentation. This closes U5.

### Changed

- **Pristine-only frequency recalculation.** The quad beam, hexbeam, discone,
  trapped Yagi, and phased vertical now regenerate their starting dimensions
  when the design frequency changes only while the managed geometry is still
  the generated default. After a managed dimension is edited, the geometry is
  preserved and the editor shows a message with the **Load starting dimensions**
  action. Modal generators update locally; project-editor changes remain normal
  unsaved form edits. The existing Yagi table scaling is unchanged and remains
  a documented follow-up. No schema or solver change.
- **Design tab after antenna creation.** A successful New Antenna creation now
  selects the **Design** tab, including in Advanced mode where the Simulation
  tab is normally opened. Cancelled or failed creations leave the current tab
  unchanged. Change Template, project open, imports, and new variants are
  unchanged. No schema or solver change.
- **Adaptive length display foundation.** Added the Qt-free `DisplayUnits`
  policy and a four-option Units preference: metric auto (mm/cm/m), metric
  fixed in meters, imperial auto (in/ft), and imperial fixed in feet. Existing
  form and report rendering remains on the current fixed presentation until the
  remaining U3–U5 slices wire the policy. Legacy metric/imperial settings map to
  the automatic policy. No schema or solver change.
- **Adaptive geometry scenes.** Geometry dimension labels, summaries, detail
  insets, and the scale bar now follow the display policy. The scale-bar steps
  are unit-aware, and the dimension-anchor tolerance tightens to `max(0.5 mm,
  1%)` for small features. Legacy `unit_system=` scene callers keep the
  previous fixed strings and goldens. No schema or solver change.

## [0.9.0] - 2026-11-17

### Added

- **Touchstone `.s1p` measurement import and simulated export.** The VNA import
  action accepts one-port Touchstone files with RI, MA, or DB data, Hz–GHz
  frequency units, inline comments, and the file's reference impedance. The
  Export menu writes the current simulated sweep as a one-port Touchstone file,
  converting the impedance shown in the results table (including the configured
  feed chain) to S11. Malformed rows are rejected or skipped with visible
  warnings; the imported data remains untrusted project input. No schema or
  solver change.

### Changed

- **Per-template conductor material defaults.** New designs preselect aluminum
  for the Yagi, beam, vertical, and wire-beam templates, stainless 304 for the
  loaded vertical, and copper for dipoles, loops, end-fed wires, and traps.
  Existing projects and source-backed reference designs keep their stored
  material, and the selector remains editable. This is a defaults change only;
  the material presets, solver, schema, and existing projects are unchanged.

### Fixed

- **Feed schematic now draws coax as coax.** Direct coax no longer appears as a
  middle device box or as two parallel lines. The drawing uses a cable with a
  center conductor and an outer shield, a cross-section inset, interface-specific
  drawings for a current balun, transformer, balanced line, multi-port, and
  unknown wiring, and terminal labels derived from `ground`, `counterpoise`, or
  `return`. A recommended but unrecorded choke is dashed and labeled. The
  connection table, dialog, HTML construction sheet, native PDF, and ZIP still
  use the same detail. No domain, solver, schema, or numerical change.
- **Chart cursor teardown.** The reusable chart cursor now ignores pending
  hover and leave events after its plot or series has started tearing down,
  instead of raising from inside the Qt event loop.

## [0.8.2] - 2026-11-16

### Fixed

- **Element-table header clipping at narrow sizes.** The Yagi and log-periodic
  element tables now keep a minimum column width based on the widest header
  label, so a capped dialog or a large font scale cannot clip labels such as
  “Posición en el boom”. The tables scroll horizontally when the columns do not
  fit. This also restores the font-scaling CI check on Linux and Windows.

## [0.8.1] - 2026-11-16

### Fixed

- **Log-periodic feed connection classification.** The LPDA design panel now
  reports a balanced center-fed connection with the transposed phase-line note,
  recommends a 1:1 current balun/choke for a direct coax feed, and shows the
  ideal feed transformer when a ratio other than 1:1 is configured. Previously
  the new family appeared as an unclassified, unbalanced feed.
- **Scaled dialog size cap.** Dialog initial sizes are now capped to 90 % of the
  available screen, so a large font scale cannot place the title bar or buttons
  off-screen. The content remains scrollable and the dialog is still resizable.

## [0.8.0] - 2026-11-16

### Added

- **Log-periodic dipole array (LPDA).** Added a straight-element LPDA family
  with τ/σ geometry, a front-element feed, a common-boom element table, and a
  transposed phase line built from the existing `TransmissionLine` primitive.
  The generic `phase_reversal` flag maps to the NEC negative-characteristic-
  impedance convention; no separate solver or model type was added. The Cebik
  10 m 1.0 in, 75 Ω reference reproduces the published NEC-4 gain (7.37 vs
  7.36 dBi), front-to-back ratio (22.01 dB), and element-center phases (within
  1.6°) at 29 MHz, with segmentation-stable results. Evidence is **B**: a
  published-model comparison, not a measurement. Schema 52 persists the family
  and the phase-reversal flag. See
  [ADR-0041](docs/ADR/0041-log-periodic-transposed-feed.md) and the
  [spike record](docs/spikes/c3-log-periodic-spike.md).
- **Automatic Pi/T matching-network synthesis.** The project matching-network
  dialog and the design-specific end-fed network action now synthesize L, Pi,
  or T networks from the current load. Pi/T use a user-visible total design Q
  (0 selects an automatic value above the minimum); a Q below the physical
  minimum is rejected instead of being silently changed. The synthesis remains
  lossless; the separate component-Q field still models component loss.
  See the [ADR-0038 amendment](docs/ADR/0038-design-specific-matching-network.md).

### Changed

- **Schema 52.** Existing projects migrate transmission lines with
  `phase_reversal: false`, preserving their previous behavior.

## [0.7.1] - 2026-11-16

### Fixed

- **Yagi element table layout.** The element table now stretches its columns to
  the full section width and keeps a minimum height that shows four rows
  completely instead of two clipped rows. The Yagi generator looks consistent on
  Windows and Linux without changing the antenna model, schema, optimizer, or
  solver.

## [0.7.0] - 2026-11-15

### Added

- **Stainless steel 304 conductor.** Added a source-backed 304 preset
  (1.389 MS/m, μr = 1.0) to every antenna editor and the component calculator.
  The materials reference now includes its ASM source and the higher-loss,
  corrosion-resistant use case; the solver emits conductivity through `LD 5`
  and does not trigger the permeability warning. Copper remains the default and
  the project schema is unchanged.
- **Feed-chain loss audit.** `LinkBudget.total_loss_db` now sums mismatch,
  feed-line, network, balun, and transformer losses, with
  `loss_balance_db = total_loss_db + transducer_gain_db` expected to be zero for
  finite results. The reports add a **Total feed-chain loss** row. NEC conductor
  and load losses, including the feedpoint common-mode choke, remain in the
  antenna power budget and are not subtracted again. See
  [ADR-0040](docs/ADR/0040-loss-accounting.md).
- **Frequency-dependent coax attenuation.** `FeedLine` can carry a source-backed
  attenuation table. RG-58A/U (Belden 8219) and RG-213/U (Belden 8267) catalog
  entries now fill 1–1000 MHz and 1–4000 MHz tables. Values are interpolated in
  log frequency; outside the range the endpoint values are used and preflight
  warns. Manual edits clear the table and return to constant loss. Schema 51
  persists the table and source; older projects migrate with an empty table.
  See [ADR-0039](docs/ADR/0039-frequency-dependent-coax-attenuation.md).
- **Design L-network from the current result.** The design-specific L-network
  section can synthesize a lossless L-network from the current feedpoint
  impedance, using the primary-side load and the existing `design_l_network`
  calculation. It only populates the editor for review; it does not apply the
  design automatically. If no solution exists or no simulation result is
  available, the UI says so explicitly. See the ADR-0038 amendment.
- **Design-specific L/Pi/T network for end-fed designs.** The End-fed editor can
  add an optional primary-side L, Pi, or T network owned by the design, with
  editable component L/C values and an input/antenna-side shunt choice for the
  L topology. Precedence is
  **project network > design-specific network > internal fixed unit**; the
  design network is retained but not applied when a project network overrides
  it, and networks are never cascaded. The optimizer exposes only the active
  L/C components as bounded variables; automatic synthesis remains L-only.
  Schema 50 persists the network; reports,
  the feed-matching summary, construction sheet, and EN/ES help distinguish the
  three layers. See [ADR-0038](docs/ADR/0038-design-specific-matching-network.md).
- **Feedpoint common-mode choke model.** The End-fed editor can add an optional
  measured series R/X choke at the feedpoint of the coax-shield return path,
  with a required measurement source. Positive X becomes a series inductance and
  negative X a series capacitance; R is held constant. The model warns when the
  measurement frequency differs from the design or when the choke is
  predominantly reactive. It is a bounded feedpoint model, not a shack-end
  choke, a frequency-interpolated `Zcm(f)` table, or a shield-transfer-impedance
  model. Schema 49 persists it; reports, the construction sheet, and EN/ES help
  expose the R/X, frequency, source, and limitations. See
  [ADR-0037](docs/ADR/0037-common-mode-return-model.md).
- **Optional measured 49:1 transformer loss.** The End-fed editor can apply
  Squash Practice/AF7NX's measured loss table for the 2xFT114-43, 5T/30T
  reference: 0.43/0.33/0.30/0.32 dB at the 80/40/20/10 m band centers. Values
  are interpolated in log frequency between 3.75 and 28.5 MHz and clamped
  outside that range. The model is off by default, requires a 49:1 ratio, and
  is reported separately from mismatch loss and the project balun/unun loss.
  Schema 48 persists the selector and the per-frequency transformer loss; CSV,
  feed-chain, results, and report rows expose it. It is a reference build, not
  a universal transformer loss model; common-mode choke and coax-shield loss
  remain unmodeled.
- **Selectable end-fed return path.** The End-fed editor now offers
  **Automatic (legacy)**, **Installation proxy**, **Counterpoise**, and
  **Coax shield** return paths. Counterpoise and coax shield use the existing
  return length/height/azimuth fields; the coax shield is a model-only wire
  approximation, not a common-mode choke or shield-transfer-impedance model.
  `Automatic` preserves the previous behavior exactly. Schema 47 persists the
  selector; the optimizer searches the return length for counterpoise/coax and
  keeps the height variable only for a physical counterpoise. Reports, the
  construction sheet, the scene note, and EN/ES help expose the limitation.
- **Measured 49:1 transformer preset.** The End-fed editor can select an optional
  measured 49:1 reference model from Squash Practice's 2xFT114-43, 5T/30T build:
  198 nH leakage, 2.7 pF secondary winding capacitance, and 25.8 µH magnetizing
  inductance. The preset is a primary-referred reactive model, not a claim about
  the user's transformer; core/frequency-dependent loss remains a follow-up.
  Schema 46 persists the selector; the ideal-ratio model remains the default.
- **Geometry and pattern in simulation reports.** The HTML and native PDF
  simulation reports now include a canonical geometry figure and azimuth plus
  elevation pattern cuts at the maximum-gain direction. The figure is rendered
  from the design snapshot at a fixed size and light theme; band analysis adds
  one pattern section per band using the band center. Far-field-disabled and
  missing-row states are explicit, and the new headings/axes are EN/ES. No
  schema or solver change.

### Changed

- **Spanish ROE terminology.** Spanish UI and report text now use **ROE**
  (relación de ondas estacionarias) instead of **SWR**; English remains SWR.
  The first explanatory use expands the acronym, chart and table labels are
  localized, and the construction-sheet bandwidth row is translated. Internal
  identifiers, report keys, CSV columns, solver messages, and domain names are
  unchanged. No schema or solver change.
- **Vertical length terminology.** English and Spanish labels now call the
  physical vertical radiator dimension **length**/**largo** while base, feed,
  top, ring, coil, apex, stack, boom, and available heights remain
  **height**/**altura**. Internal field names, schema, optimizer variables, and
  CSV/JSON keys are unchanged. The Zepp “Radiator height” and discone “Cone
  height” exceptions remain.
- **Constructive feed connection.** The **Feed & matching** summary now has a
  **Connection** row and **View feed connection...** action, and **Design →
  Feed Connection Detail...** opens a read-only dialog with a schematic, a
  terminal connection table, and separate **Modeled**, **Recorded**,
  **Recommended**, and **Not modeled** states. The construction sheet, native
  PDF, and ZIP include the same feedpoint assembly. The detail resolves the
  Yagi straight, folded, and beta/hairpin cases explicitly and returns an
  explicit unknown state for unclassified geometries. It does not change
  `FeedPoint`, the NEC deck, the solver, simulation results, or the schema.
  Common-mode current, real balun balance, coax shield radiation, connector
  loss, and gamma/delta matches remain unmodeled. See
  [ADR-0036](docs/ADR/0036-constructive-feed-connection.md).

### Fixed

- **End-fed matching tooltips.** The primary capacitor and leakage hints now
  state that the shortened presets start at 100 pF and 0.198 µH while the
  standard EFHW starts at 0 pF and 0 µH. This removes the misleading “100 pF
  starting value” wording from the standard preset.
- **Apply Best SWR with locked variables.** The optimizer stores candidate
  values for active variables only; **Apply Best SWR** now merges the
  descriptor's initial values before building the parameters. This fixes the
  `KeyError` for locked fields such as `feed_height_m` and `ring_height_m` on
  shortened EFHW, Ringo, and any family with locked variables.
- **Shortened-EFHW optimizer segmentation.** Family optimization candidates for
  the shortened EFHW presets now keep the fixed three-segment feed section and
  loading-coil section while the radiator counts are recalculated. The lumped
  loading coil therefore lands on the same part of the wire in the optimizer and
  in the applied design. Standard end-fed, sloper, random wire, and every other
  family keep the previous segmentation path. No schema, solver, or UI change.
- **Shortened-EFHW matching-topology warning.** Results now warn when the fixed
  internal input-shunt matching network (100 pF plus 198 nH) cannot match a
  transformed load resistance above the source reference, and report the
  theoretical SWR floor. The warning is gated to the internal end-fed network,
  is excluded from the model fingerprint, and is not persisted; project
  matching networks and other families are unchanged. No schema change.
- **Shortened-EFHW confidence warnings.** The shortened presets now flag the
  0.10 m installation-return proxy as a model proxy, not a physical
  counterpoise, and the results confidence card and reports add a **Model
  confidence** row that marks absolute SWR as informational. Standard end-fed,
  sloper, random wire, and every other family are unchanged. No solver,
  numerical, schema, or fingerprint change.
- **Shortened-EFHW optimizer objective.** The shortened presets now open with
  **Minimum SWR** instead of **Target impedance**; other families keep their
  previous default. The optimizer dialog warns when another feasible candidate
  has a better SWR and adds **Apply Best SWR**, independent of the selected
  objective. Objective help now explains that target impedance minimizes
  `|Z−Z0|`, not SWR. No scoring, schema, or solver change.
- **Shortened-EFHW bound-hit guidance.** When the best candidate is within 1 %
  of a continuous search bound, the optimizer summary names the limiting
  variables and recommends widening the range only if the result is buildable.
  The advice is opt-in for the shortened EFHW presets; other families keep the
  previous recommendations. No automatic bound expansion, schema, or solver
  change.
- **40-20-10 shortened-EFHW convergence note.** A segmentation spike found no
  single coil-section length that improves both shortened presets; widening it
  makes 40-10 converge but degrades 80-10. The model stays unchanged, the R/X
  convergence check and informational SWR policy remain, and the 40-10 editor
  now carries an explicit warning to verify the installed antenna with a VNA.
  Thresholds were not relaxed. No solver or numerical change.

## [0.6.0] - 2026-11-12

### Added

- **Materials reference.** **Tools → Materials Reference...** adds source-backed
  wire, coax, ferrite, and insulator tables with citations and limitations. The
  coax tab can apply a datasheet impedance, velocity factor, and matched loss to
  the project feed line while preserving its length; the simulation keeps a
  constant matched loss. Wire conductivity, ferrite mixes, and insulator
  dielectric strength are reference data and do not change the solver model. No
  schema change.
- **Common coax catalog.** The materials reference now lists 16 source-backed
  cables: RG-58A/U, RG-8X, RG-8/U, RG-213/U, RG-214/U, RG-174/U, RG-316/U,
  RG-400/U, RG-6/U, RG-11/U, LMR-240, LMR-400, LMR-600, Belden 9913, LDF4-50A,
  and Ultraflex 7. The feed-line editor has a **Catalog** selector that fills
  impedance, velocity factor, and matched loss while keeping the length
  editable; manual edits to those three fields switch back to **Custom**. The
  catalog key is not persisted, and the simulation keeps a constant matched loss
  at the displayed datasheet reference frequency. No schema change.
- **Portable project bundles.** **File → Export Project Bundle...** writes a
  `.antennadesk-bundle` ZIP with the native project payload, a manifest, and
  every referenced installation/journal image. **File → Import Project
  Bundle...** validates paths, sizes, manifest version, and asset hashes, then
  extracts into a new local folder and opens the project. Missing images are
  recorded and reported; import rejects traversal, symlinks, encrypted or
  unknown entries, unlisted assets, and checksum mismatches. No schema change.
- **Editable BOM costs.** **Design → BOM Costs...** records manual unit costs
  for the current design's conductor and hardware BOM rows, with a free-form
  currency label, line totals, and a BOM total. Costs are saved with the project
  and enter undo/redo; no price catalog, currency conversion, tax, shipping, or
  labor is included. The construction sheet, native PDF, construction package,
  and conductor BOM CSV show the costs and totals when present. Schema 45 adds
  the optional record; older projects migrate with no costs.

### Changed

- **Catalog starting frequencies.** New Moxon editors start at **28.500 MHz**
  with the Cebik 20 m wire reference scaled to that frequency. New Yagi editors
  start at **145.000 MHz** with the NBS five-element preset scaled from its
  published **50.1 MHz** reference. The scaled defaults are heuristic starting
  points; the Cebik and NBS reference actions still rescale to the current
  frequency. Ringo (50.100 MHz) and loaded vertical/mobile whip (7.100 MHz)
  defaults are unchanged. No schema change.

## [0.5.0] - 2026-11-12

### Added

- **Side-by-side pattern cuts.** The **Cuts** tab now shows azimuth and
  elevation side by side, each with its own line chart and polar lobe. The
  azimuth pane selects an elevation angle θ and sweeps φ; the elevation pane
  selects an azimuth plane φ and sweeps θ. Both default to the maximum-gain
  direction and preserve their selections across frequency and band changes.
  The shared metric and frequency controls remain, each pane has its own title,
  axes, cursor readout, and empty state, and the pattern PNG export saves the
  whole 2×2 Cuts view; the 3D tab still saves the 3D view.
- **Pattern metric visibility.** The metric selector now names the selected
  metric in both cut titles, axis labels, polar scale footers, 3D label, and
  cursor readout. A summary lists power gain, directivity, and realized gain
  for the selected frequency, with an explicit localized unavailable value
  instead of a silent omission. The lobe shape and metric definitions are
  unchanged; no schema or solver changes.
- **Folded-dipole feed transformer.** New folded dipoles start with an ideal
  **4:1** feed transformer, matching the common equal-conductor balun. The ratio
  is editable to **6:1**, **1:1**, or another value and is applied by the
  simulation link budget without changing the NEC geometry. The estimator,
  form, optimizer, design summary, construction sheet, and reports show the
  modeled ratio; a 4:1 leaves about 67 Ω on a ~267 Ω folded dipole, so the
  residual SWR is about 1.3 and a matching network is still needed for an exact
  50 Ω match. Schema 41 adds the field and migrates folded dipoles to 4:1.
- **Full-wave loop feed transformer.** New loops start with an ideal **2:1**
  feed transformer, matching the common 100-150 Ω full-wave loop to a 50 Ω
  system. The ratio is editable to **1:1**, **4:1**, or another value and is
  applied by the simulation link budget without changing the NEC geometry. The
  estimator, form, family and element optimizers, design summary, construction
  sheet, and reports show the modeled ratio; the element optimizer target is
  now transmitter-side 50 Ω instead of raw-loop 100 Ω. A 2:1 leaves about 50-75 Ω
  on a 100-150 Ω loop, so the residual SWR is about 1.0-1.5 and a matching
  network may still be needed for an exact 50 Ω match. Schema 42 adds the field
  and migrates loops to 2:1.
- **Yagi folded-driven transformer.** Enabling **Folded driven element** in the
  Yagi editor now sets an editable ideal **4:1** feed transformer, matching the
  common balun for a folded driven element. The field is hidden and forced to
  1.0 for a straight driven element or a beta/hairpin match, so the two
  matching mechanisms are not cascaded. The ratio is applied through the
  simulation link budget, preserved through custom-wire conversion, and shown
  in the design summary and construction sheet. Schema 43 adds the field and
  migrates existing Yagis to 1.0; new folded designs and the NBS folded preset
  start at 4:1. A 4:1 transformer alone may not fix a reactive folded feed;
  tune the geometry, beta/hairpin, or matching network.
- **Current balun / balanced-feed record.** The **Feed & matching** summary now
  shows a **Feed balance** note and a **Current balun/choke installed**
  checkbox. Balanced families (dipoles, loops, Yagis, Moxons, quads, hexbeams,
  biquads, fan/trap/loaded dipoles, inverted Vs, T2FDs, OCFDs, SCV arrays,
  Zepps, and doublets) are flagged as normally requiring a current balun/choke;
  unbalanced families are flagged as not requiring one. The checkbox is a
  project-level construction record, persisted with undo/redo and shown in the
  construction sheet, HTML report, and native PDFs. It does not model
  common-mode current or change SWR or gain; use Balun/Unun Loss for insertion
  loss. Schema 44 adds the record and migrates existing projects to off.
- **Project journal.** **Tools → Project Journal...** adds a manual, local
  timeline of dated notes, decisions, as-built records, measurements, tuning
  notes, and photos. Entries store a title, kind, UTC date, free notes, an
  optional design link, and up to twelve local image references; images are
  referenced by path and are not embedded. When a design is linked at creation,
  the entry can capture an immutable design snapshot with the summary rows and
  canonical model counts. **Compare versions...** reports changed, added, and
  removed fields between two stored snapshots or between a snapshot and the
  current design; it does not judge which version is better. Editing an entry
  never recaptures its snapshot, and deleting a design detaches the link while
  preserving the snapshot. Journal changes enter project undo. Schema 40 adds
  the optional journal; older projects migrate with an empty journal.
- **Reference design library.** **File → Reference Design Library...** adds
  twelve source-backed starting designs: ARRL 40 m half-wave dipole, Cebik
  20 m Moxon, NBS 6 m five-element Yagi, W3DZZ trap dipole, G3TXQ 20 m hexbeam,
  G5RV and ZS6BKW doublets, Cebik half square and bobtail curtain, ARRL 40 m
  EFHW, Chameleon LEFS sloper, and ARRL 120° inverted V. Search filters by
  name, band, family, or source term. Each entry shows its published reference,
  modeled scope, evidence level, source, published tolerance, and limits.
  Opening creates a normal project and can run the normal simulation; no
  published value is presented as pre-validated. The library reuses the
  evidence registry and existing family parameters. No schema change.
- **Guided experiments.** **Tools → Guided Experiments...** adds three curated
  sweeps over the existing family optimizer variables: **Resonance and match**
  (primary length), **Height above ground** (separate height dimension), and
  **Two dimensions at once** (length-by-height interaction). The chooser shows
  the question, steps, range, what to look for, limits, and an explicit
  availability reason for incompatible families. Starting an experiment opens
  the normal **Parameter Sweep** dialog with the axes preset and a guide banner;
  ranges, points, metric, and apply behavior remain unchanged. The experiments
  evaluate one target frequency and do not establish bandwidth, efficiency,
  pattern, or an optimum between points. No schema change.
- **Guided, Standard, and Advanced workflow modes.** The mode is selectable
  from the new **View → Workflow mode** menu or the toolbar **Mode** selector,
  persists across windows, and is also available in **Preferences**. Guided
  hides advanced actions and shows only the Design tab; Standard keeps the full
  editor with both sidebar tabs and Design selected; Advanced opens the
  Simulation tab with the solver, sweep, pattern, and band-analysis controls.
  Guided mode
  exposes a **Show advanced options** action, so no feature is permanently
  removed.
- **Theme preference.** **Edit → Preferences...** can select **System**,
  **Light**, or **Dark**. System keeps the operating-system palette captured at
  startup; Light and Dark apply fixed palettes immediately to widgets, the
  antenna sketch, charts, and pattern views. The widget style remains Fusion so
  theme changes only swap colors, and the choice persists with the other UI
  preferences.
- The next-step coach follows the project state: create a project, configure
  the solver, simulate, review diagnostics, inspect a high-SWR match, open the
  construction sheet, import a VNA measurement, compare measured and simulated
  results, or export the final report. The panel is available in Guided and
  Standard modes and has English/Spanish help.
- **Installation profiles.** A project can now store named site profiles with
  available height and horizontal space, orientation, support type, ground
  preset, notes, and an optional local image reference. Profiles can be added,
  duplicated, removed, and selected as active; the active profile is shown in
  the design panel and in construction sheets and HTML/PDF reports. Profiles are
  metadata and do not change the antenna model or apply their ground
  automatically. Schema 36 adds the optional profile list and active-profile
  identifier; older projects migrate with no profiles.
- **Antenna advisor.** A new **Help me choose...** entry on the start page and
  in the File menu asks for bands, available height and space, permanent or
  portable use, main operating intent, tuner availability, construction
  effort, pattern preference, and whether one antenna must cover all selected
  bands. It applies hard constraints and returns up to three catalog families
  with fit status, typical space and height, feed arrangement, reasons,
  warnings, evidence, and limitations. The advisor is deterministic, does not
  simulate every candidate, and opens the selected family in its normal editor.
  It uses the active installation profile as initial values and covers the HF
  bands in this first slice.
- **Comparison 2.0.** The comparison dialog now compares two to four designs
  under an explicit common basis: shared frequency sweep, ground, reference
  height, and reference frequency. **Recompute comparison** runs every selected
  design with the same conditions; stored results from different conditions are
  no longer presented as directly comparable. The table adds footprint, maximum
  height, conductor length, wire/load/line counts, and build effort; the band
  summary and SWR/pattern overlays are dynamic. Height mapping is conservative
  and warns when a family keeps its native height. See
  [ADR-0029](docs/ADR/0029-comparison-basis.md).
- **Result confidence and contextual explanations.** The Diagnostics tab now
  starts with a confidence card showing the template evidence level, source,
  tolerance, limitation, modeled scope, and dominant uncertainties. A **What
  does this mean?** selector explains impedance, SWR, efficiency,
  gain/directivity/realized gain, takeoff angle, bandwidth, ground, and
  feed-line/matching losses with practical bilingual text. The card is
  available without a completed simulation because the evidence belongs to the
  design.
- **Feed-chain position and loss budget.** The matching network can now be
  placed at the antenna feedpoint or in the shack before the feed line. The
  chain order is persisted in the project and in simulation specs (schema 37);
  older projects default to feedpoint. Feed-line and matching-network losses are
  now the actual dissipative losses under the modeled impedances, not the
  matched-line value. A new **Feed-Chain Loss Budget...** dialog shows the path,
  per-frequency SWR, mismatch, line, network, balun, delivered, and radiated
  power, and the dominant loss stage. See
  [ADR-0030](docs/ADR/0030-feed-chain-topology.md).
- **Construction package 2.0.** The construction sheet now includes an as-built
  record with design/actual/difference dimensions and notes, a starting
  hardware BOM, target values for loading coils and traps, and a printable
  construction checklist. A new **As-Built / Checklist...** editor persists the
  measured dimensions, notes, and checklist state in the project (schema 38).
  The construction sheet dialog can export a single ZIP package with the HTML
  sheet, native PDF, wire schedule CSV, conductor BOM CSV, and build notes.
- **Component calculators.** Added a **Tools → Component Calculators...**
  dialog with Wheeler coil inductance/turns, ideal trap/LC resonance, ideal
  balun/unun turns and impedance ratios, copper/aluminum conductor resistance
  and skin-depth estimates, and common-mode choke reference notes. The loads
  editor can open the coil/trap calculator seeded from the current load and
  apply the result back to the form. Warnings state that these are construction
  aids, not antenna models.
- **Construction pre-flight.** Added **Design → Construction Pre-flight...**,
  a read-only report grouped into errors, warnings, and information. It checks
  below-ground geometry, ground clearance, ground-mounted conductors, wire
  crossings/overlaps, short wires, feed/load/source/line positions, feed and
  line segment centering, segmentation quality, active installation height and
  width, profile ground consistency, simulation status/staleness, and missing
  as-built or checklist data. **Go to problem** opens the relevant editor. The
  status never says ready while an error exists. The same section is included
  in the construction sheet, native PDF, and ZIP package (`preflight.txt`), and
  the solver adapter and pre-flight now share the NEC-2 assumption validator.
  No schema change.
- **Measurement sessions and before/after comparison.** Measurements can now
  be grouped into named field sessions with a date and time, optional design,
  location, conditions, and notes. The **Measurements** tab has **Sessions...**
  and **Compare...** actions; the timeline lists sessions newest first, keeps
  unassigned legacy measurements accessible, and supports creating, editing,
  deleting, and reassigning measurements. Deleting a session keeps its
  measurements and detaches them instead of deleting data. The comparison
  dialog aligns two measurements on their overlapping frequency range, shows
  R/X/SWR and `Δ|Z|`/`ΔSWR` per point, mean/max impedance change, mean SWR, and
  a resonance shift when unambiguous, and warns when calibration, reference
  plane, or feed-line conditions differ. Schema 39 adds sessions and the
  optional measurement session link; older projects migrate with no sessions
  and unassigned measurements.
- **Sensitivity tuning assistant.** Added **Measurements → Tune...** and
  **Tools → Tuning Assistant...** for families with an editable primary
  dimension. The assistant selects the measured resonance nearest the target
  (or the minimum-SWR frequency when no resonance exists), probes the solver at
  the current, lower, and higher dimensions, estimates the local resonance
  slope, and proposes a dimension change clipped to a user-selected maximum.
  A verification probe reports the model resonance and SWR at the target. The
  proposal is never applied automatically; applying it updates the design
  through the existing family adapter, records undo history, and runs a normal
  simulation. The dialog states that this is local model guidance, not a
  measurement or a guarantee.
- **Measurement uncertainty card.** The **Measurements** tab now shows a
  documentation and comparison-limits card for the selected sweep. It reports
  calibration, reference plane, feed line/accessories, session conditions,
  point count, span, maximum spacing, reference impedance, resonance count, and
  how many measured points fall inside the simulated range. It classifies the
  record as documented, partially documented, or limited documentation and
  lists explicit warnings for missing metadata, no/multiple resonances, and
  no/partial coverage. The card is deliberately qualitative: it does not
  invent ±Ω or ±dB uncertainty values.
- **Parameter sweeps (what-if).** Added **Tools → Parameter Sweep...** for
  bounded 1D and 2D sweeps over family optimizer variables. The dialog shows a
  solver-run budget (capped at 400 points and warned above 100), evaluates the
  selected grid at one target frequency, and reports SWR, R, X, and |Z|.
  One-dimensional results use a metric plot with R/X/|Z| overlays and a
  current-design marker; two-dimensional results use a selectable colored grid.
  Invalid points and solver errors stay visible. **Apply selected** and
  **Apply best SWR** update the design through the normal family adapter, enter
  undo history, and run a simulation. Sweeps are transient and do not imply
  optimization between points. No schema change.
- **Tolerance and robustness analysis.** Added **Tools → Tolerance &
  Robustness...** with a bounded nominal, corner-case, and seeded Monte Carlo
  study over up to five continuous length/radius dimensions. The analysis uses
  one fractional tolerance band, reports nominal and worst-corner SWR,
  Monte Carlo median/P90/P95 and pass fraction against an SWR limit, and shows
  the sampled SWR histogram and full scenario table. Invalid scenarios and
  solver errors stay visible. Monte Carlo perturbations are independent and
  uniform inside the band; the dialog states that this is a what-if assumption,
  not a calibrated manufacturing distribution. The analysis is read-only,
  transient, and does not change the project. No schema change.

### Changed

- The design sidebar now separates **Design** and **Simulation** into tabs.
  Design keeps the family form, feed/matching summary, and installation
  profile; Simulation contains the solver, sweep, pattern, and band-analysis
  settings in its own scroll area. Standard selects Design and Advanced opens
  Simulation; both tabs remain available in those modes.

### Fixed

- Family optimization now applies the candidate feed-transformer ratio to each
  simulated point instead of reusing the starting spec. This corrects OCFD,
  T2FD, end-fed, folded-dipole, and custom optimizations when the transformer
  variable is unlocked; previously the reported impedance and SWR could belong
  to the starting ratio while the optimizer table showed a different one.
- The toolbar **Mode** selector no longer shows only two of its three options
  with scroll arrows after changing between **System** and **Light/Dark**. The
  application now uses Fusion as its single widget style and themes only swap
  palettes, avoiding stale `QComboBox` popup geometry from runtime style
  changes.
- The simulation sweep, pattern, and band controls no longer overlap when the
  window is shorter than the full sidebar. The Simulation tab guarantees its
  content its minimum height and scrolls instead of compressing
  `QFormLayout` rows.

## [0.4.2] - 2026-11-11

### Fixed

- Windows simulations and optimizations no longer flash a console window for
  every `nec2c` process. The adapter now launches the solver with
  `CREATE_NO_WINDOW`, which also removes the console-allocation and window-show
  overhead from repeated optimization evaluations.
- The release workflow now generates `.sha256` assets for the wheel and sdist
  automatically, so every published artifact has a companion checksum.

## [0.4.1] - 2026-11-11

### Added

- Windows releases now include an **NSIS installer** in addition to the portable
  onedir zip. The installer places AntennaDesk under `Program Files`, creates
  Start Menu and Desktop shortcuts, registers an uninstaller in Add/Remove
  Programs, and ships the same bundled `nec2c` and license notices as the zip.
  The release workflow installs NSIS, builds both artifacts with checksums, and
  silently installs, exercises, and uninstalls the packaged app before upload.

### Changed

- The README, documentation index, package metadata, Debian packaging, and
  **About** dialog now credit the author as Fernando Sclavo (LU2EFI).

## [0.4.0] - 2026-11-11

### Added

- Shortened EFHW designs now support an optional **Inverted-L bend**. The editor
  takes the vertical conductor length from the feed, derives the horizontal run
  from the remaining wire length, and shows the resulting top height; the
  straight horizontal installation remains the default. Schema 35 migrates
  older end-fed designs with the bend disabled. The scene, dimensions, wire
  schedule/BOM, design summary, construction sheet, optimizer, and validation
  notes describe the vertical and horizontal sections. The G0KYA starting
  installation is about 8 m vertical and 15 m horizontal; the model uses a sharp
  90° corner and the bend has no independent numerical validation.
- The Impedance/SWR table now offers **Create Project Matching Network...** in
  its context menu. The action uses the raw feed impedance from the solver
  source result divided by the ideal transformer ratio, not the post-chain
  impedance, and preloads the matching-network dialog with the frequency, load
  R/X, and real reference impedance. It is disabled when raw impedance is
  unavailable, confirms replacement of an existing network, and warns when the
  design has active internal EFHW matching.
- The matching-network dialog now stores a project-level design target with
  frequency, load R/X, source impedance, and an optional origin. Schema 34 adds
  the record, removing the project network clears it, and the dialog preloads
  the stored values. The dialog is split into **Design target** and
  **Components**, offers **Use current simulation point** from the raw
  primary-side feed impedance, shows only the component fields that apply to
  the selected L/Pi/T topology, and its enable label and hint now cover all
  three topologies.
- The design panel now has a persistent **Feed & matching** summary with
  separate EFHW internal, project matching-network, feed-line, and balun rows.
  End-fed designs mark their internal matching values as retained but inactive
  while a project network overrides them, disable those fields, and offer
  **Edit project network** and **Remove project network** actions. The
  matching-network and optimizer dialogs show the override warning, and design
  summaries, construction sheets, HTML/PDF reports, and the EFHW construction
  note show the effective project chain and the retained/not-applied state.
- Added the optional UI-help foundation: `Translator.optional()` returns
  translated help or `None`, and `ui/help.py` resolves an explicit key, a
  family override, shared `help.<key>` text, or the existing `<key>_hint`
  fallback. All 33 shared `field.*` labels now have English and Spanish help;
  family editors pair labels with their controls, and the main window exposes
  design, advanced-simulation, action, geometry, and result-tab help. Missing
  help omits the tooltip instead of showing a raw key. The authoring rules are
  in `docs/UI_HELP_STYLE.md`.
- Added accessibility coverage to the help system: `apply_help()` now sets the
  tooltip, the What's This text, and the accessible description together;
  **Help → What's This?** (Shift+F1) exposes the same text without a mouse.
  Result tables, charts, band/pattern/current controls, status indicators, and
  secondary actions have help and accessible descriptions. A bilingual help
  manifest enforces coverage, the length limit, and raw-key rejection.
- Simulate and band analysis now show a shared progress bar in the status bar.
  A single solver run uses an indeterminate bar with elapsed time and phase
  labels (preparing model, running NEC-2, processing results); a multi-band
  analysis uses a determinate counter for the selected bands. Cancelling or
  failing a run resets the bar, and the family and length optimizer dialogs
  now reuse the same widget.
- The family, length, element, and synthesis optimizer dialogs now show a
  determinate progress bar with completed and estimated evaluations. The family
  bar also shows the best score seen so far. Updates are throttled, the estimate
  is labeled, and the bar completes when the optimizer stops early.
- End-fed/EFHW designs now include a fixed **feed section** (0.5 m modeling
  partition of the same wire, three segments) and, when no real counterpoise
  is enabled, a short **installation return** (0.10 m proxy for the coax,
  mast, or earth path). The proxy is not drawn and is excluded from the wire
  schedule, bill of materials, and construction dimensions. The editor
  explains that neither is an extra physical radial, warns when legacy designs
  lack them, and provides a **Check convergence** action over 10/21/51
  radiator segments. The shortened EFHW presets use the same feed section and
  return proxy by default. Schema 32 migrates older projects with both fields
  at zero, preserving their previous model.
- The shortened EFHW loading coil now sits at a fixed model node. The radiator
  is split at the published coil offset into lower, coil, and top sections; the
  coil section stays at three segments, so changing the radiator segmentation
  no longer moves the coil. The wire schedule and bill of materials still
  report one physical conductor. This makes the convergence check measure the
  same antenna at every segment count.
- The shortened EFHW presets now model the published **100 pF matching
  capacitor** as an ideal shunt across the 49:1 transformer primary, together
  with an editable **0.198 µH transformer leakage** starting estimate. The
  leakage value comes from a measured 49:1 transformer, not the exact preset
  build; core loss, winding capacitance, capacitor ESR, choke, ground, and the
  inverted-L bend remain unmodeled. Schema 33 migrates older projects with both
  fields at zero, preserving their previous model.
- The shortened EFHW **Check convergence** verdict now uses **R and X only**
  for the 80-10 and 40-20-10 presets: absolute R spread up to 1 Ω and X spread
  up to 10 Ω. The SWR is shown as informational because the matching unit is
  not fully modeled. With the current model the 80-10 preset is
  impedance-converged and the 40-20-10 preset remains R/X-sensitive. The
  matching capacitor and transformer leakage stay as optimizer context values,
  with an explicit note that they are not optimized until a measured
  transformer model is available.
- Opening a project now reads, decompresses, migrates, and validates it in a
  worker thread with a window-modal busy progress dialog, so large saved
  projects no longer freeze the UI. The project is applied only after
  validation succeeds.
- The family optimizer can now run **1–4 seeds** and compare the resulting
  designs. **Thorough** defaults to three consecutive seeds, the best-scoring
  run is selected, and the winning seed is stored in the optimization summary.
  The dialog reports the score and parameter spread, the recommendations warn
  when the designs diverge, and a single seed run keeps the previous behavior.
  Verification metrics include `seed_base`, `seed_requested`, `seed_count`,
  `seed_scored_count`, `seed_evaluations_total`, `seed_score_spread`,
  `seed_parameter_spread`, and `seed_converged`.

### Fixed

- The End-fed **Check convergence** action now keeps at least three segments
  on the auxiliary and return wires, matching the normal simulation, so the
  shortened EFHW presets no longer fail with a negative-resistance error. The
  installation-return proxy now terminates at the ground plane instead of
  floating 0.1 m above it, avoiding a near-short for ground-mounted shortened
  presets. When a segment count fails, the dialog reports the actual error
  diagnostic instead of the first warning.

### Changed

- Documented the matching-network precedence policy in
  [ADR-0028](docs/ADR/0028-matching-network-precedence.md) and the user guide:
  an active project network replaces the internal EFHW matching unit for every
  end-fed design with active internal matching, the two networks are never
  cascaded, the project network is global, and removing it restores the
  internal unit.
- Matching-network precedence for end-fed designs is now explicit: an active
  project matching network replaces the internal EFHW matching capacitor and
  transformer-leakage model, while the internal model remains effective when
  no project network is active. Single simulation, band analysis, family
  optimization, synthesis, and the convergence check share one resolver; the
  override is derived at runtime, reported as the
  `matching_network.override` diagnostic, and cascading two matching networks
  is still not modeled. The ideal transformer ratio is unchanged.
- The shortened EFHW presets now open **horizontally at 10 m** by default,
  matching the standard End-fed template. Set different feed and end heights
  for a sloper or vertical installation.

## [0.3.1] - 2026-11-10

### Fixed

- Construction-view dimension labels no longer overlap when the system font is
  wider than the development font (notably on Windows); a label that cannot be
  placed without overlapping another label is omitted instead of drawn on top.
- Large-font Spanish forms now widen the design panel to the widest form
  instead of being clipped at a fixed 680 px.

## [0.3.0] - 2026-11-10

### Added

- Added two **shortened EFHW** catalog presets with an optional series loading
  coil: **80-10 m** (20.35 m + 110 µH + 2.39 m) and **40-20-10 m** (10.01 m +
  23 µH + 1.85 m), both with a 49:1 transformer. The coil position,
  inductance, and series resistance are editable and persisted in schema 31;
  the matching unit, capacitor, choke, and ground remain documented
  limitations. The 80-10 m reference is G0KYA/EA7EER/G4WIF; the 40-20-10 m
  reference is the radioaficion.com/PA0EJH schematic. Automatic frequency-first
  estimation is disabled for these loaded presets.
- The construction sheet now builds a **multi-view grid**: the dimensioned
  construction view, the complementary front/top view when the family has one,
  and an **isometric 3D view**. The HTML sheet uses a responsive two-column
  grid; the native PDF draws the additional views side by side with captions
  and keeps them vector. Single-view families still get the construction view
  plus the isometric view.
- Native PDF construction sheets and simulation reports now keep the
  construction view, auxiliary view, and simulation charts as **vector
  graphics** when an SVG source is available. The construction sheet falls
  back to the raster preview if SVG rendering fails, and the HTML preview still
  uses PNG. The report charts and construction figures no longer become image
  XObjects in the PDF.
- The **construction sheet**, **HTML simulation report**, and native **PDF**
  exports now follow the UI language. Reporting stays Qt-free and accepts an
  optional labeler; the UI passes `Translator.report`. Table headers, title
  blocks, section headings, evidence rows, design-summary labels, construction
  notes, and chart titles are translated. Technical values, wire identifiers,
  units, and user project names remain canonical.
- Band analysis can now run independent bands in parallel with **1–4 bounded
  workers** in the dialog (command 1–8; the sequential path remains the
  default). Results and progress stay in the selected band order, cancellation
  is propagated to every running band, and completed bands are kept. A
  four-worker benchmark measured **1.3–1.8×** speedup with about 14 MiB of
  additional parent peak RSS; see `docs/MULTIBAND_PERFORMANCE.md`.
- The family optimizer can now evaluate independent candidates in parallel
  with **1–4 bounded workers** in the dialog (default
  `min(4, max(1, CPU count - 1))`); the command accepts 1–8 and defaults to the
  sequential one-worker path. Candidate results remain deterministic and
  ordered, and cancellation is propagated to every in-flight solver process.
  Each worker launches its own solver process, so CPU and memory use grow with
  the worker count.
- Added a first-class **hexbeam** family: a W-shaped driven element and a
  U-shaped reflector on a six-spreader frame, with published G3TXQ 20 m
  starting dimensions, linear frequency scaling, schema-30 persistence,
  catalog route, inline editor, scene dimensions, reports, construction notes,
  and a family optimizer. The model reconstructs the bent wire path; the frame,
  spreader sag, feed balun, and multi-band nesting are not modeled.
- Added **per-source input results** to multi-source simulations: each
  frequency stores the ideal source voltage, current, impedance, amplitude,
  phase, and power for every driven port, and the results view exposes them in
  a **Sources** tab. The HTML report lists the same source inputs, and a
  separate CSV export contains one row per frequency and source. A warning is
  recorded when an ideal source absorbs power. The primary feed remains the
  impedance/SWR reference. This is persisted in schema 29.
- Added a first-class **trapped Yagi** family: a two-band reflector/driven/
  optional-director array with one ideal parallel LC trap pair on every
  element, schema-28 persistence, catalog route, inline editor, scene
  dimensions, reports, construction notes, and a family optimizer. Trap loss,
  boom mounting, feed line, and matching network are not modeled; the family is
  experimental.
- Added a first-class **discone** family: a radial-wire cone and top disc with
  a source across a small apex gap, quarter-wave starting dimensions, schema-27
  persistence, catalog route, inline editor, scene dimensions and summary,
  reports, construction notes, and a family optimizer. The cone and disc are
  wire approximations; the coax, mast, and solid surfaces are not modeled, and
  the family is experimental.
- Added a first-class **quad beam** family: two or three square loops with a
  reflector, driven loop, and optional director, quarter-wave loop and
  fifth-wave spacing starting dimensions, schema-26 persistence, catalog route,
  inline editor, scene dimensions and summary, reports, construction notes, and
  a family optimizer. The boom, spreaders, mast, feed line, and matching network
  are not modeled; the family is experimental pending a traceable design or
  measurement.
- Added a first-class **phased vertical array** family: two to four vertical
  radiators spaced along one line with an ideal linear phase step and amplitude
  taper, a radial screen per element, schema-25 persistence, catalog route,
  inline editor, scene dimensions and additional-source markers, reports,
  construction notes, and a family optimizer. The first vertical is the primary
  feed; the combining network is ideal and the reported impedance/SWR refer only
  to the primary feed. The family is experimental pending a traceable array
  reference or measurement.
- Added optional **additional antenna sources** with amplitude and phase to the
  canonical model. The NEC adapter emits one `EX` card per effective source;
  the primary feed remains the impedance/SWR reference. This is the
  architecture groundwork for phased arrays and is persisted in schema 24.
- Added optimizer **CSV export** with the ranked evaluation log, metrics,
  errors, Pareto flags, and every design variable. The export is independent of
  the project file.
- Added optimizer **space constraints**: an optional maximum turning radius for
  every family and maximum boom length for Yagi/Moxon. Limits are hard
  candidates filters, are reported when violated, and are stored in the
  optimization summary. The turning radius uses the boom midpoint for arrays
  and the feed's horizontal projection for other families.
- Added optional **tapered Yagi element tips**: a shared tip length and smaller
  tip radius add two outer segments to every element, persisted in schema 23.
  The model does not include a boom-mounting correction; use published or
  measured element lengths where the boom and clamps matter.
- Added optional **wire sag** to horizontal wire dipoles: a sampled parabolic
  path replaces the straight span, the feed stays at the center segment, and
  the scene, reports, and construction sheet show the sag and the longer
  conductor path. The option persists in schema 22. Other families remain
  straight; tapered Yagi elements and boom correction are still pending.
- Added a first-class **Loaded / linked dipole**: a center-fed dipole with
  symmetric series R-L loading coils or open links that leave only the center
  section active. It includes schema-21 persistence, catalog route, inline
  editor, scene contract, reports, construction notes, and a family optimizer.
  Coil Q is reported from the explicit series resistance; core loss,
  self-capacitance, and link contact resistance are not modeled.
- Added a first-class **Beverage** receiving antenna: a long horizontal wire
  fed at the near end with an optional resistive termination to ground, a
  one-wavelength starting length, schema-20 persistence, catalog route, inline
  editor, scene contract, reports, construction notes, and a family optimizer.
  The model is experimental; its low gain, pattern, and termination efficiency
  are not independently validated.
- Added first-class **Biquad** and **Double biquad** designs: two or four
  stacked square loops with shared rails, an optional rectangular wire
  reflector, quarter-wave starting dimensions, schema-19 persistence, catalog
  routes, inline editing, scene contracts, reports, construction notes, and a
  family optimizer. The family is classified experimental; gain, feedpoint
  impedance, and bandwidth are not independently validated.
- Added first-class typed **G5RV**, **ZS6BKW**, and **Zepp** designs with inline
  editors, schema-17 persistence, reports, construction rows, scene summaries,
  and family optimizers. Existing custom-generator projects remain loadable;
  the doublet is already a typed dipole radiator plus a project-level feed line.
- Replaced the mixed optimization paths with a **family optimizer
  architecture**. Each supported typed family has an explicit descriptor and
  QA coverage; there is no generic dipole fallback. The shared engine combines
  deterministic differential evolution with bounded local refinement, searches
  all geometry, feed, and family-load variables jointly, and keeps topology,
  frequency, ground, and material as user context. The dialog exposes every
  variable, lock controls, objective and constraints, Fast/Balanced/Thorough
  budgets with automatic extension, a reproducible seed, ranked results,
  sensitivity, and Apply Best routed through an exhaustive editor adapter.
  Magnetic loops, random wires, and arbitrary custom/imported geometry report
  an explicit unavailable reason instead of falling back.
- Optimization now supports **band-aware** and **robust** operating modes, a
  descriptive **Pareto front**, deterministic post-run recommendations, and a
  compact **optimization summary** persisted with each design in schema 18.
  Band-aware runs aggregate worst-case metrics across editable band edges;
  robust runs add ± dimensional-tolerance corners and a variance penalty.
  Summaries keep the mode, objective, status, seed, evaluation count, winning
  vector, metrics, and recommendation keys without storing every evaluation.
- Added a first-class **Half square / Bobtail curtain** family. Both variants
  share one self-contained vertical-array editor, are fed at a top junction
  with an adjustable feed offset, persist in schema 16, and include catalog
  routes, geometry dimensions, reports, and a construction sheet. The default
  dimensions scale Cebik's published 7.15 MHz 62.4 x 39 ft and 125 x 38 ft
  starting geometries; pattern, ground, and matching remain unvalidated.
- The EndFed template is now labeled **End-fed half-wave (EFHW)** and offers
  explicit 40/20/10 m preset buttons using the published ARRL 66/33/16 ft
  lengths, 49:1 transformer, and 0.05λ counterpoise starting point.
- Top-loaded vertical reports, construction sheets, and scene summaries now
  include the capacitive-hat wire count and radius. A mixed radial/top-hat/
  loading-coil scene contract covers the existing vertical template.
- Added a project-level **Balun/Unun loss** model with a frequency-dependent
  power-law fit. It reduces realized gain and is reported per frequency without
  changing geometry, impedance, or SWR; the setting is saved with the project
  and simulation runs.
- Yagi designs now support an optional **beta/hairpin match**: the straight
  driven element is split at the centre, a shorted two-conductor stub runs along
  the boom, and the feed sits across the driven-element gap. A gamma match is
  documented as deferred because NEC-2 close-spaced gamma assemblies are
  unreliable; the matching-network dialog remains the equivalent.
- Yagi designs now support an optional **folded driven element**: two parallel
  conductors with end connectors and adjustable spacing. The NBS 5-element
  preset can be loaded with the published folded geometry. The feed impedance
  changes with the fold spacing and remains a simulation/tuning result.
- Added a first-class **Magnetic loop** generator: a vertical small loop with a
  top gap, ideal series tuning capacitor with ESR, conductor-loss simulation,
  efficiency and SWR-bandwidth reporting, schema-11 persistence, a dedicated
  editor, catalog route, reports, and construction sheet. A coupling loop and
  detailed capacitor loss model are not included; the template is experimental.
- Vertical and loaded-vertical editors now offer a **Radial system** selector
  with starting presets for no radials, ground radials, elevated radials, and
  a dense ground-screen approximation. The presets set the base/radial-plane
  height, radial count, and radial length; the numeric fields remain editable
  and the preset itself is not persisted.

### Changed

- The optimizer adds **Minimum SWR at operating frequencies**, which balances
  the RMS SWR at the OCFD harmonics inside each selected band (for example 7.1,
  14.2, and 28.4 MHz) and at band centers for other families. The **Thorough**
  profile now runs at least 1,500 global and 1,000 local candidate evaluations
  before the frequency/scenario multiplier, instead of a few hundred
  candidates.
- The family optimizer now starts with installation context unchecked:
  installation height, feed-point placement, conductor radius/diameter, and
  transformer/balun ratios. They remain selectable; excluding them marks the
  run as partial. The default search focuses on the dimensions users typically
  tune.
- Reports now localize diagnostic messages and the evidence registry's source,
  tolerance, and limitation text. Diagnostics use the existing
  `diagnostic.<code>` catalog with an English fallback for unknown codes;
  evidence text is translated per template and field. Tests enforce coverage of
  every diagnostic code and every evidence entry.
- The **wire dipole**, **folded dipole**, and **loop** catalog entries now open
  the same full variable editor used after creation instead of a multi-page
  wizard. The editor starts from frequency-aware estimator dimensions, keeps
  the frequency/height/ground/material defaults, hides the Family and Template
  rows (the template is already selected in the catalog), and asks for the
  project name after the template is accepted. Delta and quad loop entries
  still preselect three or four sides.
- Consolidated the planning documents: [`docs/ROADMAP.md`](docs/ROADMAP.md) is
  the product scope and antenna backlog, `docs/AUTONOMOUS_BACKLOG.md` is the
  only active execution queue, and the 2026-11-04 phase plan moved to
  [`docs/archive/`](docs/archive/PENDING_WORK_PLAN_2026-11-04.md). Added
  [`docs/README.md`](docs/README.md) as the documentation index.
- The **Moxon** reference preset now scales the published Cebik 20 m wire
  dimensions to the current frequency and preserves the current height,
  ground, wire radius, polarization, and material. The **half-square/bobtail**
  reference preset does the same from its 7.15 MHz Cebik dimensions and also
  preserves the feed offset. Scaled geometry is a heuristic starting point;
  only the exact published frequency case is reference-backed. The Ringo and
  vertical-mobile example buttons now show their fixed frequency in the label.
- Beam construction views now carry their build dimensions: the Yagi plan
  labels every element (E1, E2, …) and each inter-element spacing; the Moxon
  adds a tip-detail inset with both tip lengths and the gap; the hexbeam adds
  the spreader angle, turning radius, and a half-detail inset with the four
  segment lengths; the trapped Yagi labels all element lengths and spacings and
  adds a symmetric trap-detail inset; the quad beam labels each loop and the
  director spacing. Detail insets are larger so the labels remain legible.
- The discone construction view now shows the full cone angle and reports the
  half-angle and radial step; phased verticals label each additional source
  with its phase and amplitude; the biquad dimensions the loop-side stack; and
  the quad beam adds a driven-loop front detail inset with the square side.
- Single-wire and vertical construction views now dimension the feed offset
  and every load position. The loaded dipole measures link/coil offsets from
  the feed, the trap dipole measures trap positions from the wire start,
  verticals dimension the loading-coil height and top-hat radius,
  half-square/bobtail dimension a nonzero feed offset below the top, and fan
  dipoles label each leg and report included angles and end heights in the
  construction sheet.
- The geometry panel now exposes a single **Construction** view plus **3D**.
  Construction resolves to the projection that shows the family's principal
  plane: front for vertical antennas, top for horizontal beams and loops, top
  for the cubical quad, and front with a top inset for non-planar models.
  Edge-on projections are no longer offered as construction views. The
  construction sheet and native PDF now include a wire schedule with every
  wire's endpoints, length, diameter, material, and the primary feed point.
  They also embed the rendered construction view; the dialog preview loads the
  same image through a document resource. When Construction is a top view, the
  sheet adds an **Installation view (front)** with height, ground line, and
  feed height. For front-view families whose top layout adds information
  (fan dipole, inverted V/L, end-fed wire, Beverage), the sheet adds a **Top
  layout** view instead. The sheet also has a title block (project, design, antenna,
  frequency, units, date) and a bill of materials with conductor totals grouped
  by material and diameter, plus load, line, and source counts. The wire
  schedule can also be exported as CSV from **File → Export → Export wire
  schedule CSV... and the grouped conductor totals as **Export bill of
  materials CSV...**. The sheet also carries an **Evidence and limitations**
  section with the template's evidence level, source, tolerance, and the
  unmodeled items (frame, boom, balun, trap loss, and so on).
- Every linear construction dimension now matches the distance between its
  anchors within 1% or 5 mm; a contract test covers every family in elevation
  and plan. Sloped custom wires no longer show a 3D feed offset on a projected
  plan anchor.
- The geometry sketch now has a **compact layout** for small panes: smaller
  header, margins, offsets, and label font; detail insets are hidden when the
  pane is too small, and the hidden-dimension notice points to the schedule.
  A compact strip below the sketch now lists the hidden dimension values, so
  they remain visible without enlarging the drawing.**.
- The **biquad** and **Beverage** starting dimensions are now classified as
  published evidence (B) instead of experimental (C). The biquad claim covers
  the quarter-wave loop side and eighth-wave reflector spacing; the Beverage
  claim covers the one-wavelength length and 500 Ω nominal termination. The
  wire-reflector construction, termination ground system, gain, and feedpoint
  impedance remain explicit limitations. Double biquad and loaded dipole remain
  experimental after the same review.
- The default solver timeout is now **180 s** instead of 60 s and can be
  adjusted from 10–3600 s in **Advanced simulation → Solver**. It applies to
  single simulations, band analysis, and family optimizations.
- The discone now defaults to a heuristic broadband band plan from 0.5x to 1.5x
  its design frequency instead of the current amateur band only. The model and
  its limitations are unchanged.

### Fixed

- Optimizer evaluations now derive the segmentation from each candidate
  geometry instead of freezing the starting design's segment counts. An
  identical candidate therefore produces the same solver input regardless of
  the geometry used to start the optimization. Robust tolerance now perturbs
  only active variables, so locked installation context is not silently varied.
- **Apply Best** no longer discards the optimization summary during the
  post-apply form write-back. The summary is preserved when the form rewrites
  identical parameters, loads, and transmission lines, and invalidated when the
  geometry actually changes.
- In **band-aware** and **robust** modes, **Apply Best** now applies the best
  nominal parameters and immediately runs the full band analysis for the
  current band plan, so the Bands tab and per-band charts show the optimized
  geometry; robust mode analyzes the nominal case, not the tolerance corners.
  Single-frequency mode still runs one simulation.
- The nec2c adapter now waits for the solver process with
  `Popen.wait(timeout=...)` instead of a fixed 50 ms polling sleep. A
  226-evaluation optimization dropped from 11.8 s to 0.47 s on one worker and
  from 5.2 s to 0.30 s on four workers; cancellation checks remain at 50 ms
  intervals.
- The antenna catalog now shows each template's translated name instead of the
  raw `catalog.<type>.description` key. Custom item data uses Qt user roles, so
  the description no longer overwrites the visible text; the detail pane shows
  the family, description, and evidence level.
- The Beverage construction view no longer discards its length dimension: the
  far-end selection now chooses the endpoint farther from the feed.
- The hexbeam span dimension now anchors to the widest tips, and the drawn
  tip-to-tip gap is the actual clear distance between the tips rather than the
  published construction parameter.
- The magnetic-loop drawing no longer labels a polygon chord as the loop
  diameter; the circumscribed diameter stays in the summary and schedule.
- The discone plan view no longer draws vertical heights on the plan's Y axis.
- J-Pole and Slim Jim construction views now dimension the feed offset, base
  height, stub or upper/lower sections, gap, and spacing, with distinct labels
  for repeated values.
- Hidden-dimension notices are now drawn separately from the elided summary, so
  they remain visible when the summary is truncated.
- Band analysis now records the next unprocessed band as cancelled when a
  cancellation arrives during a solver run, so a truncated sequential or
  parallel batch is reported as partial instead of completed.
- The phased vertical editor now warns when adjacent radial screens overlap
  because twice the radial length exceeds the element spacing. Intersecting
  screens can produce unstable NEC impedance or negative primary resistance;
  shorten the radials, increase spacing, or model the bonded screen explicitly.
- The trapped-Yagi trap loads are now registered as template-managed loads, so
  editing the design or converting templates preserves them instead of treating
  them as user-added loads.
- **Apply Best** now uses the family-specific editor adapter. A half-square or
  bobtail-curtain result updates the shared array editor instead of passing
  `ScvParameters` to the basic dipole form; the same exhaustive adapter covers
  every other supported typed family.
- Removed an intermittent PySide6 shutdown crash in the optimizer dialogs by
  letting the dialog and Python own the worker thread and worker object instead
  of deleting them from the thread's own `finished` signal.

## [0.2.0] - 2026-11-06

### Added

- The loop editor now supports **vertical** and **horizontal / sky-loop**
  orientation. Horizontal loops use plan view by default, keep their polygon
  when dimensioned and reported, and persist in schema 10 with existing loops
  migrated as vertical.
- Added a first-class **Inverted L** generator: a vertical section fed at the
  base, a horizontal top run, configurable base height and azimuth, a
  dedicated editor, catalog route, schema-9 persistence, geometry dimensions,
  reports, construction sheet, and tests. It is labeled experimental until an
  independent reference exists.
- Finite-ground editors now offer a **Soil preset** list with typical starting
  values for average soil / clay, rich soil / loam, dry sand, rocky soil, fresh
  water, and salt water. The permittivity and conductivity fields remain
  editable; changing either value switches the preset to **Custom / measured**.
  The presets are broad HF starting points, not measured site data.
- Persistent UI font-size presets (**Small**, **Normal**, **Large**) in
  **Edit → Preferences...**. Normal restores the system default; the choice is
  applied at startup. Standard widgets, custom-painted sketches, pattern views,
  chart axes and legends, and the start-page headline follow the preset.
  Exported reports keep their fixed typography.
- **Edit → Preferences...** now sets language, display units, and font size in
  one dialog. Language and units persist across restarts, and dialog initial
  sizes follow the font preset. The language selector includes **System** to
  follow the operating system, and **Restore Defaults** returns to System,
  metric units, and Normal font size. The redundant Language, Units, and Font
  Size submenus were removed; Preferences is the single entry point.
- Mutation testing now includes `dipole.py`: 240/304 mutants killed (79 %), and
  the 64 survivors are message-only. The run found and fixed a missing
  conductor-material assertion in `to_antenna()`.
- CI has a report-only benchmark job for the NEC output parser, pattern metrics,
  and compressed project save/load. It uploads `benchmark.json` and does not
  enforce a threshold yet.
- The test suite has a fast unit-test lane: `pytest -m "fast and not slow"`
  runs 735 tests in about 6 s. `fast`, `ui`, and `solver` markers are applied
  automatically by path or fixture; the two G5RV pattern-budget tests are
  marked `slow`.
- Every native artifact now carries `COPYING`, `THIRD_PARTY_NOTICES.md`, the
  LGPL-3.0 text, installed dependency license files, and the nec2c source
  tarball/patch. The packaging build fails when a required notice is missing.
- An SPDX header test checks the copyright and GPL-3.0-or-later identifier in
  Python, shell, PowerShell, spec, and desktop source files. The desktop entry
  now carries the header.
- Re-measured coverage after the property, i18n, and catalog tests: 85 % total,
  importers 90 %. The importers gate moved from 88 to 89; the other gates were
  already one point below their measured values.
- A changelog structure test checks the Unreleased entry, release dates,
  unique versions, descending order, and Keep a Changelog subsection names.
- A static UI translation test checks every literal key passed to the
  translator and every literal text setter, so missing keys and untranslated
  labels fail the build.
- Hypothesis property tests now cover all 13 estimator families and the
  project document, repository, and v1-to-current migration round trips. The
  geometry properties found and fixed the zero-height and vertical-array
  clearance edge cases below.
- Yagi and Moxon designs now support selectable **horizontal or vertical
  polarization** while keeping the boom horizontal. Vertical Yagi elements
  rotate around the boom; the Moxon rectangle lies in a vertical plane. Height
  remains the boom centerline and the geometry is rejected when the elements or
  rectangle would reach the ground. Existing designs and projects default to
  horizontal. Project schema version 7 migrates them explicitly.
- The 3D pattern high-resolution paint mesh now uses a 40% coarser angular
  step for large patterns, reducing vertex and segment counts by about half.
  Stored far-field data, cuts, and exports are unchanged.
- Added a reproducible multiband benchmark. The measured 3/5/8-band batches
  keep the per-band solver architecture; see `docs/MULTIBAND_PERFORMANCE.md`.
- OCFD and End-fed generators now label the frequency as the fundamental/design
  frequency and let the user choose the harmonic analysis band plan at
  creation. The plan is persisted with the design, restored on reopen, and does
  not change geometry. Random-wire uses the same selector for its tuner-assisted
  80–10 m analysis plan.
- **Zepp** catalog preset: half-wave end-fed radiator with a real two-conductor
  quarter-wave matching stub. One conductor feeds the radiator, the second is
  open at the antenna end, and the feed is the middle of the base connector.
  The 1:1 common-mode choke is an explicit construction requirement because
  NEC-2 cannot model it; the coax and common-mode current are not modeled. The
  preset includes starting dimensions from frequency and an odd-harmonic
  analysis plan. Projects saved with the earlier simplified transmission-line
  geometry keep their saved wires.
- Construction sheets now handle custom-generator wires instead of raising an
  error. The Zepp sheet lists the radiator, matching stub, conductor spacing,
  estimated stub impedance, and the unmodeled 1:1 choke requirement.
- T2FD now has a frequency-first **Estimate Dimensions...** path using the
  Cebik wide-long broadband starting rule. It requires the lowest and highest
  design frequencies and preserves the current termination and transformer.
- ZS6BKW has a template-specific optimizer for dipole wire length and matching
  line length, while keeping the line impedance and velocity factor fixed.
- **ZS6BKW** catalog preset with a 28.4 m / 400 Ω / 13.6 m Cebik/W4RNL
  reference variant and a 27.5 m / 450 Ω / 12.2 m commercial variant, modeled
  with a lossless geometry transmission line. The default band analysis uses
  the 40/20/17/12/10 m no-ATU set and a 61-point 7.0–29.7 MHz sweep.
- **Simulation sweep** in **Advanced simulation** provides Auto (template) and
  Custom Start/Stop/Points modes for every antenna family, including generated
  templates that previously used a fixed sweep with no UI control.
- During a band analysis, the **Pattern** frequency selector now lists pattern
  frequencies from every analyzed band and switches the active band when one is
  selected. The **Bands** tab remains synchronized.
- Band analysis now applies the global **Pattern frequencies** policy inside
  each band instead of forcing one snapshot per band.
- The main window now starts on a **Start an antenna project** page instead of
  creating a demo 40 m dipole. **New Antenna...** creates the first project and
  **Open Project...** loads an existing file; project and design controls appear
  only after a project is open.
- **Estimate Dimensions...** now refines only the template already loaded in the
  editor. The dialog preselects the current family, preloads its frequency and
  template-specific fields, and refuses to replace the template. Templates
  without an estimator show the action disabled with an explanation.
- OCFD designs support an optional ideal feed transformer, defaulting to the
  common 4:1 balun for new designs while old projects remain untransformed.
  The ratio is editable, applies to impedance/SWR/realized gain, and preserves
  pattern geometry. Custom designs also carry an optional transformer ratio.
- Pattern charts, polar plots, the 3D lobe, and cursor readouts can now switch
  between power gain, directivity, and realized gain.
- Pattern PNG export on a band analysis now writes one image per band into a
  selected folder while preserving the current pattern selection.
- Multiband analysis for G5RV, OCFD, end-fed/random-wire/sloper, fan dipole,
  trap dipole, T2FD, and doublet designs. **Analyze Bands...** runs the existing solver
  once per selected band, stores band/batch metadata on simulation runs, and
  adds a **Bands** results tab with best SWR, gain, takeoff angle, efficiency,
  and status. Band summaries are included in CSV, HTML, and PDF exports.
- The 3D radiation-pattern wireframe is colored by gain (green, yellow, red)
  with a min/max dBi legend, while keeping the lobe interior transparent.
- The 3D lobe maximum-gain marker now reports the takeoff angle above the
  ground plane (or elevation for free-space models) alongside the gain.
- End-fed designs support a user-selectable counterpoise (drop plus horizontal
  wire) and an ideal feed transformer ratio. The one-time estimator starts with
  a 49:1 transformer and a 0.05λ counterpoise as application starting points.
- Frequency-first vertical estimation supports the half-wave form
  (`0.5λ × 0.95`) in addition to quarter-wave and five-eighth-wave, with a
  matching warning for the high half-wave feed impedance.
- Vertical templates support an optional series loading coil at a selected
  height above the base. A loaded vertical / mobile whip catalog preset starts
  with a 2.0 m radiator, four short radials, and an editable 10 µH coil as
  application starting points.
- Trap-dipole templates support two parallel LC traps, automatic trap
  capacitance from the target frequency and inductance, and a starting-dimension
  helper for the low and high bands.
- T2FD (terminated folded dipole) templates support a broadband 800 Ω series
  termination, an ideal feed transformer, horizontal or vertical geometry, and
  a Cebik wide-long starting-dimension helper (`300/F` span, `10/F` spacing).
- Catalog presets for a sloper, a random wire, and a doublet. Sloper and random
  wire use the end-fed template with preset metadata; the doublet creates a
  center-fed dipole and configures a project-level open-wire feed line.
- Directivity and realized gain are now separated from NEC power gain. The
  results summary and reports show power gain, directivity, realized gain, and
  the mismatch, feed-line, and matching-network loss components. The feed
  line, matching network, and ideal transformer are evaluated as a two-port
  cascade; the pattern charts remain NEC power gain.
- Transmission lines can be modeled as geometry: a lossless two-port between
  two wire offsets, persisted with the design, emitted as NEC `TL` cards,
  drawn as dashed construction lines, and edited from the design panel. This is
  separate from the transmitter feed-line post-processing model.
- G5RV catalog preset with the published 102 ft dipole and a 300 Ω / 8.84 m or
  450 Ω / 10.36 m lossless geometry matching line, plus a 41-point wideband
  custom sweep.
- Simulations choose the finest pattern resolution that fits the project size
  budget. Custom designs expose an Auto (max) setting, an estimated-size
  indicator, and a pattern-disabled fallback; generated templates coarsen the
  selected resolution automatically and report an informational diagnostic.
  Oversized solver output now reports a specific `solver.output_too_large`
  diagnostic.
- Sweeps longer than five points now compute the far-field pattern at
  amateur-band snapshots while keeping every impedance/SWR point. Custom designs
  can choose Auto (bands), 5, 9, 13, 17, or 21 pattern frequencies. The pattern tab
  lists the snapshots, so a 200-point G5RV sweep can show nine bands at 5°
  instead of a 30° pattern at every point. The project-size budget accounts for
  the sweep and pattern snapshot counts separately.
- Added `docs/QA_STRATEGY.md` and the Phase 0 test tooling: the suite now
  auto-detects `spikes/phase0/build/nec2c` so solver tests do not skip silently
  on a developer machine, registers `science`, `solver`, `slow`, `golden`, and
  `ui` markers, and the CI caches the uv environment. The UI teardown now
  dispatches deferred deletes, which cuts the full suite from 142 s to 56 s.
- Added a coverage job with per-package thresholds, a permissive mypy pass over
  58 of the 75 UI modules (`mypy_ui.ini`), English/Spanish translation parity
  tests, and Hypothesis property tests for units and the three importers. The
  3,654-line main-window test module is split into eight feature modules, and
  the two-port math is cross-checked against scikit-rf. Every catalog template
  now has a machine-readable evidence entry, rendered into the validation plan.
  The solver is also cross-checked against nec2++ for three canonical
  geometries, physical invariants cover power balance, pattern-integral
  directivity, and rotation invariance, and weekly mutation testing runs
  `mutmut` on the design formulas and intent. A curated MMANA corpus with a
  checksum manifest now covers structural regression and a NEC2C smoke run,
  and analytical closed forms cover the short-dipole and small-loop limits.
  The 1,442-line nec2c adapter test module is split into four modules.
- Added `docs/EXPERIMENTAL_VALIDATION_PROTOCOL.md`, the level 3 measurement
  protocol for a half-wave dipole with an IEEE 149-2021 / GUM uncertainty
  budget. No measurement is recorded yet.

### Changed

- Multiband results now place the **Bands** tab first and add a **Band**
  selector above the result tabs, available from every view. Double-clicking a
  band opens its impedance/SWR charts, and those titles include the active band
  name.
- Saving a project now serializes and compresses the payload in a worker thread
  and shows a modal **Preparing project...** progress dialog for large projects.
  The payload is serialized once and then written atomically, so the Qt event
  loop stays responsive and Linux does not show a “not responding” warning.
- Raised the compressed project-size warning to **32 MB** and the hard limit to
  **64 MB**, keeping room for longer sweeps and high-resolution pattern
  snapshots. The save warning and compaction guidance are unchanged.
- Added a published **102 in mobile-whip** example to the loaded-vertical
  generator: 14.1 MHz, 2.5908 m radiator, and a 4.511 µH base loading coil from
  K7MEM/ARRL. The `loaded_vertical` evidence level moved to B for that preset
  only; arbitrary loaded verticals remain experimental.
- Added a **Cushcraft AR-6** starting-dimensions preset to the Ringo generator:
  52 MHz, 3.05 m radiator, 0.33 m ring, and a 0.05 m ring-height modeling
  assumption. It remains evidence level C because the matching-ring model is
  simplified.
- The vertical generator now supports a **capacitive top hat**: a configurable
  number of horizontal wires at the radiator top, with radius and wire count.
  The hat survives the custom-wire round trip.
- The loaded-vertical editor now exposes **coil Q** and keeps it consistent with
  the series resistance and coil reactance. Q remains an input aid; vehicle
  ground and mast effects remain outside the model.
- Reviewed the remaining level C templates for Phase 5. `ringo`, `fan_dipole`,
  `random_wire`, and `custom` were not promoted because the published sources
  describe different geometries or installation details than the current
  models. The review, sources, and model gaps are recorded in
  [`docs/EVIDENCE_AUDIT.md`](docs/EVIDENCE_AUDIT.md).
- Audited the experimental templates in
  [`docs/EVIDENCE_AUDIT.md`](docs/EVIDENCE_AUDIT.md). The delta loop, vertical,
  and inverted-V generators moved from evidence level C to B after checking
  their published length rules, with explicit tolerances and regression tests.
  The J Pole and Slim Jim estimators also moved from C to B after checking
  M0UKD's 0.75λ section rule and the G2BCX 2 m Slim Jim length. The end-fed
  estimator moved to B after matching the ARRL EFHW kit's 66/33/16 ft lengths
  and PA9X's 0.05λ counterpoise rule. The trap dipole moved to B after checking
  the W3DZZ 33/22 ft sections and its 7.1 MHz, 5.024 µH / 100 pF traps. The
  sloper moved to B after matching the Chameleon LEFS Feather's 66.5 ft
  radiator and 3 ft → 25 ft deployment. The doublet moved to B after checking
  the 94 ft radiator and 41 ft of 450 Ω line. The Zepp moved to B after
  replacing the simplified transmission-line model with the published
  3/4-wave, real two-conductor stub topology. The remaining experimental
  templates and their next evidence needs are documented.
- CI now pins every action by commit SHA, runs `uv lock --check` and
  `pip-audit --skip-editable`, and Dependabot tracks GitHub Actions and Python
  dependencies. Dependabot keeps PySide6 in its own group so Qt upgrades are
  evaluated deliberately instead of riding along with routine updates.
- Updated pydantic from 2.14.1 to 2.14.3, which includes the 2.14.2 security
  fixes. PySide6 is handled in a separate update.
- Updated PySide6 from 6.9.3 to 6.11.3 after the full CI matrix and a repeated
  shutdown stress of the main window and pyqtgraph views. The 6.12 exclusion
  remains; ADR-0025 records the evaluation and the upgrade procedure.
- Ruff now enables bandit (`S`), pytest-style (`PT`), `T20`, and annotation
  (`ANN`) checks. Runtime assertions in the source were replaced with explicit
  guards or early returns; tests exempt `S101`/`PT011`/`ANN`, and CLI entry
  points exempt `T201`.
- Catalog evidence labels now follow the evidence registry: the J Pole, Slim
  Jim, end-fed, inverted-V, OCFD, and vertical entries say “published starting
  dimensions” instead of “experimental”. Tests cross-check estimator support,
  catalog identity, New Antenna routes, and both language tables.
- Renumbered the duplicate ADR 0014: undo/redo is now ADR 0024. Added tests for
  unique, contiguous ADR numbering and matching headings.
- All 75 UI modules, including the antenna wizard, are now type-checked: the
  mypy UI ratchet is closed.
- **New Variant...** is now **New Design in Project...**, and the design
  selector, menus, comparison dialog, and history labels use “design” instead of
  “variant”.
- The basic wire/folded/loop template field is read-only and has a **Change...**
  button. **Change Template...** preselects the current catalog entry and still
  requires confirmation before replacing the design.
- Specialized antenna generators now choose the template first and ask for the
  project name afterwards, with a suggested band/template name.
- **Simulation pattern** and **Band analysis** now live in a collapsible
  **Advanced simulation** section below the design form. The design form starts
  directly under the Apply/Estimate/Optimize action bar.
- **Apply design** remains an explicit save without simulation, while
  **Simulate** saves the current form values and runs the solver.
- Fan dipole **Simulate** now analyzes every distinct element band
  automatically and opens the Bands tab, so a 10 m element is no longer hidden
  by a 40 m-only sweep. The estimator warning and user guide now call out the
  V-angle/coupling shift on the highest band.
- The fan-element optimizer now has a synchronized Band selector and a Band
  column, preselects the band active in the Bands tab, warns when the target
  frequency and selected elements disagree, and recomputes segmentation for the
  target frequency. Its default frequency is the lowest element band rather than
  a stale design frequency, and it explains that unchecked elements still
  affect the antenna.
- Project schema version 6 adds optional per-design analysis band plans on top
  of the version 5 transformer fields. Older projects migrate without changing
  their geometry or results.
- Project schema version 5 adds optional OCFD/custom feed-transformer ratios
  on top of the version 4 band/batch run metadata. Older projects migrate
  without changing their geometry or results.
- Project schema version 4 adds optional `band_id` and `batch_id` metadata to
  simulation runs. Version 3 projects migrate without changing their data.
- The design panel now has one action bar (**Apply design**, **Estimate
  Dimensions...**, **Optimize...**) and a compact global **Simulation pattern**
  group. The duplicate per-form pattern controls and bottom Apply/Optimize
  buttons were removed.
- Pattern resolution and pattern-frequency controls are now global to every
  antenna family. Generated dipoles, Yagis, loops, verticals, and future
  templates use the same Auto (max)/Auto (bands) policy as the G5RV and get 1°
  or 2° band snapshots when they fit the compressed budget.
- The 3D pattern view draws a coarser display mesh while rotating or zooming
  and returns to the full-resolution wireframe when the movement stops. This
  keeps 1° and 2° patterns responsive without removing stored data.
- Project files are now compact JSON compressed losslessly with gzip. Existing
  plain-JSON projects still load. The 32 MB hard limit and 20 MB warning apply
  to the compressed file, so a 200-point G5RV with 13 band snapshots at 2° is
  about 8 MB, and nine band snapshots at 1° is about 20 MB.
- The project storage budget is now 24 MB compressed, with a save warning above 20 MB and
  a 32 MB hard limit. This lets pattern-rich runs keep more band snapshots and
  a finer angular step: a 200-point G5RV with 13, 17, or 21 snapshots uses
  5°, and with five snapshots it can use 2°.

### Fixed

- Yagi folded and beta/hairpin matching hardware can no longer be saved with
  spacing or length smaller than twice the driven-element radius. Changing the
  Yagi frequency no longer rescales the matching hardware. Schema 15 repairs
  previously saved undersized values to four radii spacing and eight radii
  hairpin length, which avoids overlapping conductors and NEC-2 segment-length
  warnings that produced negative input resistance.
- Yagi optimization now keeps the element count fixed. It only adjusts the
  selected element lengths and boom gaps; it no longer adds or removes
  directors.
- Yagi optimization now preserves the starting director-length taper and
  inter-director gap trend. Adjacent directors and gaps cannot invert the
  initial shape, so a DL6WU start stays DL6WU-like and the NBS preset keeps its
  published small non-monotonicity.
- The Bands page no longer appears as a floating table over the results tabs
  before the first multiband analysis. It stays hidden until the analysis
  inserts it.
- Finite-ground simulations with conductors at or near ground level now add a
  warning that the 1 cm NEC clearance is not a buried-wire model. The warning
  explains that impedance and gain can be numerically unreliable and points to
  a sensitivity study, measurement, or a higher radial plane.
- Vertical top-hat parameters are now persisted in schema version 8. Version 7
  projects that already contain `top-hat-*` wires migrate the radius and wire
  count from the saved geometry instead of failing the consistency check.
- Simulations with negative input resistance are no longer marked completed
  without gains. They report a diagnostic explaining that the passive model is
  invalid and that the radial height or ground model must be corrected; the
  pattern views no longer appear silently empty.
- Switching the language now retranslates every antenna-family editor, not only
  the dipole form. The Preferences dialog applies the change consistently to
  all open forms.
- Switching display units now converts every antenna-family editor and keeps
  its physical dimensions; previously only the dipole form and the sketch
  changed units. **Ctrl+,** opens the Preferences dialog.
- The main editor panel now reserves enough width for the widest family form
  at the active language and font preset, avoiding a horizontal scrollbar at
  **Large**. The Preferences dialog uses translated OK/Cancel labels.
- The G5RV, ZS6BKW, Zepp, and Doublet dialogs now show wire radius in mm or
  inches. The custom-wire table and the design comparison table also use the
  selected display units for radius, diameter, lengths, and heights.
- Fan-dipole, Yagi, and load tables size their columns to their headers, so
  Spanish headers are no longer clipped at **Large**.
- The Yagi editor now populates its driven-element selector when it starts from
  the default preset.
- Three translation keys used by the UI were missing and rendered as raw keys:
  `dialog.all_files`, `error.import_nec`, and `measurement.impedance_error`.
  The antenna wizard placeholder now uses `wizard.project_placeholder`.
- Estimator edge cases found by the new geometry property tests: OCFD and
  horizontal Yagi/Moxon estimates with zero height now clamp to 0.01 m, and
  vertical Yagi/Moxon estimates whose elements would cross the ground raise a
  clear unsupported-estimate error instead of a domain validation error.
- Five-eighth-wave vertical estimates now apply the same end-effect factor as
  the quarter- and half-wave estimates, matching the ARRL 585/f practical
  formula. The estimated radiator is about 5% shorter than before, and the
  estimate is labeled empirical instead of physical.
- A NEC deck line containing only separators (for example `,`) no longer raises
  an `IndexError`; it is ignored like a blank line. Imported files are untrusted
  data, so the parser now reports malformed cards as `ValueError`.
- `normalize_azimuth_degrees` now returns `0.0` for tiny negative angles. The
  modulo result (`360.0 - 1e-15`) rounded to exactly `360.0`, which violated
  the documented `[0, 360)` range.
- Added segmentation diagnostics `segmentation.segment_too_short` and
  `segmentation.radius_ratio_low`, with the computed Δ/λ and Δ/a in the
  message, following the NEC-2 User's Guide modeling guidelines. The solver
  integration suite now includes a segmentation-convergence study of the
  30.48 m dipole in free space and over finite ground.
- Frequency-first estimator geometries stay above ground: inverted-V estimates
  widen the included angle (and raise the apex if needed), fan-dipole estimates
  use distinct progressively narrower element angles, and end-fed estimates
  clamp an unreachable end height. Fan dipoles now reject two elements with the
  same included angle because their wires would overlap.
- Ground-mounted vertical radials are raised 1 cm in the NEC deck. A freshly
  estimated vertical with finite ground previously failed with `nec2c exited
  with code 255` because the radials lay exactly on the ground plane. Wires
  below ground now produce a clear `geometry.below_ground` diagnostic instead.
- NEC `LD` and `TL` cards now use local segment numbers within each wire tag;
  loads on wires after the first were previously mapped to global segment
  numbers.

## [0.1.0] - 2026-11-02

### Added

- Project-level Undo/Redo for applied design, variant, template, load, feed-line,
  matching-network, measurement, and estimator changes, with protected
  simulation-run history.
- Hover cursors on impedance, SWR, pattern, currents, and measurement charts
  with nearest-point readouts and theme-aware overlays.
- Menu ergonomics: standard File/Edit order, Change Template in the Design
  menu, grouped Import/Export entries, and Language/Units under Tools.
- The design panel now leads with **Estimate Dimensions...** as the primary
  frequency-first action; Change Template remains in the Design menu and keeps
  its Ctrl+Shift+T shortcut.
- Single-sourced package version from `antennadesk.__version__`, About-dialog
  version display, and a Hatchling wheel/sdist build with a package smoke-test
  workflow.
- Native release packages: Linux AppImage, Debian `.deb`, and Windows onedir
  zip recipes with bundled `nec2c`, application icons, SHA-256 checksums, and
  optional GPG or Authenticode signing hooks.
- Tag-triggered release workflow that builds the wheel/sdist, AppImage, Debian
  package, and Windows zip and attaches them to the GitHub release.
- Shared PyInstaller bundle builder and a packaging cleanup script so local
  validation can run in temporary directories without orphan build artifacts.
- Optional release signing: detached GPG signatures for every artifact,
  embedded AppImage signatures, and Windows Authenticode for both executables.
- `antennadesk --version` for packaged-application smoke tests.
- Frequency-first dimension estimation for dipoles, folded dipoles, loops,
  verticals (1/4λ, 1/2λ, and 5/8λ), inverted-V, fan dipoles, end-fed, OCFD,
  J Pole, Slim Jim, Ringo, Yagi (2–32 elements from the DL6WU trimming
  reference), and Moxon (Cebik reference scaled by frequency).
- `Design → Design from Frequency...` dialog with assumptions, warnings,
  confidence, sources, dimension table, apply-to-current-design flow, and an
  optional one-step handoff to the matching optimizer or synthesis dialog.
- Applied estimates persist their method, confidence, assumptions, warnings,
  tolerance, and source identifiers as optional design provenance; editing the
  design clears it.
- Estimator provenance is shown in HTML reports and PDF construction/simulation
  sheets alongside the design dimensions.
- Yagi frequency changes rescale the current element table by wavelength, and a
  warning flags element dimensions that do not match the current frequency.
- Traceable estimator contract with source identifiers and explicit unsupported
  cases for custom geometry and Yagi element counts outside 2–32.
- Phase 1 domain model for units, geometry, conductors, feed points, ground
  models, environments, and horizontal half-wave dipoles.
- Immutable project and design-variant model with validation.
- Versioned JSON project format with atomic saves and a migration framework.
- Create, save, open, and edit-length use cases.
- A 40 m dipole example project.
- Unit, integration, and acceptance tests for Phase 1.
- Architecture, domain-model, and validation-plan documentation.
- CI for lint, formatting, type checking, and tests on Linux and Windows.
- Phase 2 simulation model: frequency plans, far-field requests, segmentation
  policy, solver metadata/capabilities, and normalized results.
- `nec2c` solver adapter with input generation, process execution,
  cancellation, timeouts, output parsing, SWR normalization, currents, power
  budget, and far-field patterns.
- Conductor conductivity (`LD 5`) support, toggleable for perfect-conductor
  reference cases.
- Reference validation against the NEC-2 User's Guide examples.
- A reproducible reference-simulation script for the production adapter.
- Phase 3 guided GUI: main window, dipole wizard, design panel, 2D geometry
  view, asynchronous simulation with cancellation, results charts, and
  diagnostics.
- English/Spanish UI and metric/imperial presentation units.
- PySide6 and PyQtGraph dependencies, with PySide6 pinned below 6.10 to avoid a
  shutdown crash observed with 6.12.
- Offscreen UI tests with `pytest-qt`.
- Dimensioned construction-sketch geometry view with total and per-leg
  dimensions, height dimension, feed/center/end markers, ground hatching,
  scale bar, and azimuth compass.
- Elevation and plan view modes, plus optional vertical exaggeration for
  low-height layouts.
- Phase 4 design-variant management: add, rename, delete, and switch variants.
- A/B comparison dialog with metrics, SWR overlay, and gain-pattern overlay.
- Currents tab and resonance markers on impedance/SWR sweeps.
- CSV export and self-contained HTML reports with inline SVG charts.
- Phase 5 bounded dipole length optimization with min/max limits, target
  reactance, evaluation log, and ±10/25 mm sensitivity probes.
- Optimization dialog with worker thread, cancellation, and apply-best-length
  flow.
- Printable/HTML construction sheet with leg lengths, feed position, simulated
  result, resonance, and construction notes.
- Phase 6 first slice: vertical center-fed dipole template and orientation
  selector in the form and wizard.
- Project schema version 2 with dipole orientation and an explicit v1 to v2
  migration.
- Vertical geometry sketch, orientation-aware construction sheet, and NEC-2
  Example 3 reference validation.
- Persisted simulation runs in project schema version 3, including normalized
  results, diagnostics, and raw solver text; v2 projects migrate to an empty
  run list.
- Simulation save/reopen flow: the latest run per variant is restored for
  comparison, reports, and construction sheets across sessions.
- Solver integration jobs on Linux and Windows.
- Phase 6 second slice: parametric folded-dipole and regular-polygon loop
  templates, antenna-type union, and type/geometry consistency validation.
- Antenna-type selector with conditional spacing/sides fields; design
  conversion updates the derived geometry and switches multi-wire designs to
  Plan view.
- Generic New Antenna wizard with type selection, type-aware geometry and
  review pages, and the current design type as the initial choice.
- Additive schema v3 payloads for folded dipole and loop parameters, with
  round-trip and mismatch tests; existing wire-dipole documents are unchanged.
- Multi-wire geometry rendering, type-aware construction sheets and HTML
  reports, and mixed-geometry comparison.
- Geometry-view roles clarified: Plan carries construction dimensions (including
  feed legs and folded/loop measurements); Elevation shows installation height,
  feed height, and ground for all geometries. Folded plans show two elements
  with exaggerated spacing, and elevation adds a two-conductor section; loop
  plans show a circle with diameter, circumference, and side count fitted to
  the view, and loop elevation shows a vertical edge-on line with bottom height
  and diameter.
- Folded dipole and loop solver integration tests run against `nec2c`; these
  currently provide topology and sanity coverage, not independent impedance
  references.
- UI diagnostics for known stable codes are localized; the raw English
  solver message remains in the tooltip.
- Native PDF construction sheet with type-aware dimensions, simulation rows,
  notes, and footer.
- Native PDF simulation report with design/configuration tables, impedance
  table, resonance, SVG-derived charts, diagnostics, and footer.
- Compact simulation history action that keeps only the latest run per design,
  reducing project size.
- Save-time warning when a project exceeds 8 MB and a clear block above the
  10 MB native-file limit.
- Independent ARRL Antenna Book reference checks for free-space dipole gain
  and the folded-dipole gain/pattern/resistance relationship.
- Far-field pattern CSV export with frequency, angles, gains, polarization,
  and E-field components, plus PNG export of the current pattern view and
  geometry view.
- Custom straight-wire antennas with a coordinate editor, persistence, and
  simulation flow; optimization is disabled for custom designs.
- Practical NEC-2 deck import (GW, EX, FR, GE/GN, LD 0/1) into custom designs,
  with warnings for unsupported cards.
- Basic MMANA-GAL `.maa` geometry/source import into custom designs; ground and
  loads are explicitly reported as not imported.
- NEC import accepts comma-separated cards; custom wire editing reports short,
  overlapping, and crossing wires.
- Maximum-gain and maximum-efficiency optimization objectives, a weighted
  balanced SWR + gain objective, an experimental ground-radial wire generator
  in the custom editor, an ARRL free-space quad-loop resistance reference, load
  markers in Plan/3D geometry views, and conversion from a template to custom
  wires.
- Configurable pattern resolution (10°, 5°, 2°, or 1°) with point-count
  estimates, and a 100-point default for the frequency sweep.
- Series and parallel RLC loads on wires: validation, load editor,
  design/persistence support, NEC `LD 0`/`LD 1` export, and
  report/construction-sheet rows.
- Isometric 3D geometry view with ground grid, feed marker, axes, and scale.
- Polar pattern diagram in the Pattern tab with selectable azimuth/elevation
  cuts, alongside the existing line chart. The UI requests a full phi sweep.
- Projected 3D radiation-pattern wireframe in a separate Pattern sub-tab.
- Azimuth polar plots show the antenna direction and default to the
  highest-gain elevation cut; above-ground elevation cuts use open arcs to
  avoid a misleading closed lobe.
- Per-wire segmentation overrides and a feed-aligned count heuristic; the UI
  derives counts from the selected model, gives short folded connectors at
  least three segments, and persists the overrides additively in schema v3.
- Palette-aware diagram theme: the geometry sketch and pyqtgraph charts follow
  the GUI light/dark palette, including backgrounds, axes, labels, grids, and
  series colors, with runtime updates when the palette changes.
- Renderer-neutral geometry scene and orthographic view policy: the sketch now
  projects the canonical wire model instead of synthesizing circles or lines
  per antenna type, with true front/plan views, shape-aware auto-selection,
  collision-aware dimension placement, detail insets, and a scriptable scene
  that can later feed SVG, PDF, or DXF export.
- Semantic construction dimensions for loops, folded dipoles, J Pole/Slim Jim,
  Ringo, Yagi, Moxon, end-fed, inverted-V, fan dipole, vertical, OCFD, and
  generic custom wires, including a gap detail inset for Slim Jim, a spacing
  detail inset for closely spaced folded dipoles, Moxon tip/gap dimensions,
  and a top inset for Ringo/radial verticals.
- Legacy custom generator designs keep their semantic Yagi/Vertical/summary
  labels instead of falling back to a generic wire count.
- The geometry header reports when low-priority dimensions had to be hidden
  for space at small window sizes.
- Vector geometry export to SVG and PDF from the same scene used by the
  on-screen sketch.
- `docs/GEOMETRY_PRESENTATION.md`: normative presentation contract, required
  tests, anti-patterns, and Definition of Done for new antenna families.
- Contract tests covering wire preservation, default views, dimension validity,
  layout collisions, presentation-type registration, and catalog routing for
  both New Antenna and Change Template.
- Angular construction dimensions for inverted-V and fan-dipole included
  angles, with collision-aware arc and label placement.
- Layered DXF export of the current geometry scene, including wires, feed/load
  markers, linear dimensions, angular dimensions, and a title, using `ezdxf`
  (MIT, GPL-3.0-compatible).
- Deterministic scene snapshots for every antenna family and 2D view, with an
  explicit update command for intentional shape changes.
- Performance-safe simulation defaults: 0.05λ segmentation target and 31-point
  sweeps for generated templates, fixing 60-second timeouts on large radial
  vertical models while keeping reference cases explicitly fine-segmented.
- Interactive isometric geometry rotation with mouse drag and double-click
  reset.

### Changed

- Release signing is optional and deferred for the initial release. Unsigned
  native packages are published with SHA-256 checksums; GPG and Authenticode
  hooks remain available for later releases.
- Refreshed the roadmap, README, architecture, domain-model, validation-plan,
  and user-guide status to reflect the completed catalog, estimators,
  measurements, optimization, matching, and packaging work.
- Removed redundant New Antenna, Open Project, and Save toolbar buttons; the
  actions remain available in the File menu and by keyboard shortcut.
- Added an optional uniform feed line with characteristic impedance, length,
  velocity factor, matched loss, transmitter-side impedance/SWR, project/run
  persistence, diagnostics, and dialog integration.
- Added a parametric Yagi generator with an editable element table, driven
  element selection, and an NBS TN-688 5-element starting preset.
- Added an experimental inverted-V generator with apex height, leg length,
  included angle, azimuth, geometry preview, and editable custom-wire output.
- Consolidated antenna creation into a searchable **New Antenna** catalog with
  an Antenna Type selector and family grouping; removed per-type New menu
  entries.
- Separated antenna Family from Template in the design panel, including
  generated custom designs.
- Reorganized the menu bar into File, Design, Simulation, Tools, Language,
  Units, and Help, with Import/Export, Variants, and Custom Wires submenus.
- Added an experimental vertical generator with an optional radial plane and
  catalog entry.
- Added generator editing for inverted-V designs, automatic elevation view for
  vertical-plane multi-wire geometry, and 100-point sweep controls for custom
  and generated designs.
- Added Change Template to replace the current design from the antenna catalog.
- Generalized Edit Generator to Yagi and vertical designs by reconstructing
  their parameters from custom geometry.
- Inverted-V now defaults to finite ground, and the 3D pattern view draws the
  ground plane for grounded models.
- Localized ground and material selector labels in the generator and custom
  antenna dialogs.
- Added drag rotation, wheel zoom, and double-click reset to the 3D radiation
  pattern view.
- Clip below-ground pattern points from the 3D view for grounded models.
- Fix the 3D projection so positive height is drawn above the ground plane in
  both pattern and geometry views.
- Increase the default radiation-pattern resolution from 10° to 5°, doubling
  the angular points per axis.
- Raise the vertical generator's default base/radial-plane height to 0.25 m to
  avoid numerical instability over finite ground.
- Added an experimental off-center-fed dipole generator with feed-offset,
  catalog, editing, and persistence integration.
- Promoted OCFD to a first-class template with an inline design-panel editor and
  native project persistence.
- Promoted Yagi, inverted-V, and vertical generators to first-class templates
  with inline editors, native persistence, and reporting support.
- Added inline editing, schema round trips, and reporting coverage for all
  first-class generators.
- Added delta-loop and quad-loop catalog presets that initialize the loop editor
  with three or four sides.
- Added an experimental first-class Moxon rectangle generator with inline
  editing, catalog, persistence, and reporting support.
- Added an experimental first-class fan dipole generator with editable pairs,
  catalog, persistence, and reporting support.
- Added an experimental first-class end-fed wire generator with optional sloping
  geometry, catalog, persistence, and reporting support.
- Added experimental first-class J Pole and Slim Jim generators with inline
  editors, catalog, persistence, and reporting support.
- Added an experimental first-class Ringo vertical with a base matching ring,
  catalog, persistence, and reporting support.
- Raised J Pole and Ringo default base/ring heights to 0.25 m so their ground
  connectors do not lie in the finite-ground plane.
- Added dedicated J Pole and Slim Jim plan/elevation views with radiator, stub,
  spacing, and template-specific labels.
- Fixed Slim Jim geometry headers when the antenna model name is the generic
  variant name.
- Corrected Slim Jim topology: a folded rectangle with horizontal top and
  bottom connectors and a gap in one vertical leg between the radiator and
  matching stub.
- Placed the impedance and SWR charts side by side and reduced the default
  geometry pane height to give results more room.
- Change Template is always reachable from the Design menu and with
  Ctrl+Shift+T.
- Added VNA CSV import for R/X, S11 real/imaginary, and magnitude/phase data,
  persisted measurements, measurement conditions/reference plane, and a
  measured/simulated SWR tab.
- Persist generator metadata (`generator_id`, `generator_name`) in custom
  designs and show it in the custom design panel.
- Fixed NEC `EX` source segment numbering for feeds on tags other than the
  first wire.
- Length optimization is generalized to the primary dimension: wire/folded
  element length or loop circumference. `EditDipoleLength` remains limited to
  wire dipoles.
- Optimization objective selector: target reactance, minimum SWR, maximum SWR
  bandwidth, maximum power gain, maximum efficiency, or balanced SWR + gain,
  with objective-specific limits, weights, and grid resolution.
- Added bounded two-variable impedance synthesis for OCFD, J Pole, and Slim Jim
  designs. It searches length/feed ratio or radiator/feed-offset (stub for Slim
  Jim) over user bounds, evaluates at the target frequency, and applies the best
  dimensions for a full validation sweep.
- Added a target-impedance objective to dimension optimization. It accepts a
  selectable complex target `R + jX` and ranks candidates by impedance error;
  OCFD and end-fed wire designs can now be length-optimized against that
  target.
- Optimization and synthesis result tables are ranked from best to worst by the
  active objective, with a visible rank column, the original evaluation number,
  and failed evaluations last. Synthesis rows also show the complex impedance
  error against the target.
- Measurement comparison now plots measured and simulated SWR, resistance,
  reactance, or impedance magnitude, and reports measured/simulated series
  resonances with their frequency difference.
- Measurements can now be edited (metadata and conditions) and deleted from
  the Measurements tab, with project persistence and confirmation before
  deletion.
- Added a reference-backed Moxon validation test using the published 20 m wire
  dimensions and free-space gain, impedance, and front-to-back values from
  L. B. Cebik, W4RNL.
- Added a published/heuristic OCFD sanity test for the 0.2 L feedpoint
  resistance range and the documented trend toward lower R as the feed moves
  toward the centre.
- Fixed the frequency-first J Pole estimate: the non-folded J Pole now uses the
  total 3/4-wave height and a 40% stub feed point; Slim Jim keeps its half-wave
  radiator estimate.
- Added parameterized domain and NEC smoke tests for every frequency-first
  estimator, including folded dipole, end-fed, OCFD, Ringo, J Pole/Slim Jim,
  Yagi, Moxon, loops, verticals, inverted-V, and fan dipoles.
- Recalibrated the Ringo estimator for the simplified Ringo geometry, improving
  the 146 MHz estimate from a very high SWR to approximately 1.3.
- Added a **Load 20 m wire reference preset** button to the Moxon editor and
  marked that preset as reference-backed in the catalog.
- Added a bounded multi-variable coordinate-search optimizer in the domain.
- Added the first multi-element Yagi workflow: select element lengths and boom
  gaps, set a target R/X, constrain the search around the current dimensions,
  enforce a minimum gap and keep the first element fixed, review a ranked
  evaluation table, and apply the best geometry for a full simulation. Radii
  remain fixed in this slice.
- Yagi optimization now supports target impedance, maximum power gain, and
  maximum front-to-back ratio objectives. Gain and F/B evaluations use the
  far-field pattern; the ranked table reports the selected objective.
- Added bounded fan-dipole element-length optimization against a target
  impedance, with selectable elements, search bounds, ranked evaluations, and
  apply-and-simulate flow.
- Added bounded Moxon optimization of width, spacing, reflector tip, and driven
  tip for target impedance, maximum gain, or maximum front-to-back ratio.
- Unified the Yagi, fan-dipole, and Moxon element optimizers on a shared
  bounded evaluation engine while keeping their template-specific dialogs.
- The shared engine now drives a generic multi-element dialog used by Yagi,
  fan-dipole, and Moxon optimization, with template-specific variables and
  builders.
- Added a weighted multi-objective mode for multi-element optimization,
  combining gain, front-to-back, SWR penalty, and efficiency with transparent
  user weights.
- Multi-objective results now include a Pareto rank column, with successive
  non-dominated fronts computed from the selected metrics.
- Optimization result rows can be selected to apply a specific candidate or
  Pareto compromise instead of only the best weighted score.
- Multi-element optimization supports integer variables; vertical radial count,
  loop side count, and Ringo ring sides are searched discretely.
- Yagi optimization can include element count as a discrete variable. Added
  directors follow the DL6WU reference scaled to frequency, the driven element
  is preserved, and gaps keep a fixed 0.1 m minimum.
- Loop optimization now preserves the selected loop shape and side count, and
  documents that full-wave loops normally need a balun or matching network for
  a 50 Ω system.
- The loop estimator applies a NEC-2-calibrated polygon correction, so quad,
  delta, and generic loops start near resonance instead of several percent
  short. The loop optimizer starts its target resistance at 100 Ω for a 2:1
  balun.
- Target-impedance searches report SWR relative to the target resistance;
  folded dipoles, loops, OCFDs, and 5/8-wave verticals now show their matching
  limitation explicitly.
- Removed the obsolete template-specific optimization dialogs and workers; the
  generic dialog is now the only multi-element optimization UI.
- Replaced the separate optimization menu actions with one **Optimize...**
  action that dispatches from the current template, plus an Optimize button in
  the design panel. Frequency-first estimation is now **Estimate Dimensions...**.
- Added the AntennaDesk application icon and a Linux desktop-entry file for
  release packaging.
- Added a lossless L matching network evaluated before the feed line, with
  project/run persistence and impedance/SWR diagnostics.
- The matching-network dialog can auto-design an L section from a load R/X at
  the design frequency, or report that a single L section cannot match it.
- Matching-network support now includes manual Pi and T topologies with
  project/run persistence and input-impedance evaluation.
- Matching networks can include component loss through a Q factor; loss is
  reflected in input impedance/SWR, not in reported antenna gain.
- Added a parallel-trap helper to the load editor that computes capacitance from
  inductance and resonant frequency.

- Documentation and README are now in English.

### Fixed

- Geometry view now resets zoom, pan, and vertical exaggeration when the model
  changes, so switching antennas always fits the new drawing.
- Change Template now handles the Delta loop and Quad loop catalog entries and
  opens the loop wizard with 3 or 4 sides instead of silently keeping the
  previous design.
- Quad and delta loops are drawn as their real polygons; vertical loops use a
  front view and their plan view is correctly shown edge-on.
- End-fed sloping wires, Yagi/Moxon elements, Ringo rings, J Pole stubs, and
  loads are no longer collapsed or hidden by type-specific shortcuts.
- Slim Jim feed offset is measured from the stub base, and loop top height is
  exact for odd side counts and rotated azimuths.
- End-fed wire length now means the physical conductor length, not just its
  horizontal run; steep slopes are rejected when they exceed the wire length.
- Dimension labels are measured, prioritized, and placed with collision
  avoidance; units and translations are rebuilt on change.
- The geometry compass labels the X/Y axes, matching the documented +X toward
  +Y azimuth convention.

## [0.1.0.dev0] - 2026-10-29

### Added

- Phase 0 solver spike selecting `nec2c 1.3.3` as the external NEC-2 engine.
- Reproducible reference cases from the NEC-2 User's Guide.
- Linux and Windows build scripts, including a Windows portability patch.
- GitHub Actions workflow for the solver spike.
- Project documentation: blueprint, ADR-0001, project decisions, and solver
  evaluation.

[Unreleased]: https://github.com/fsclavo/antenna-desk/compare/v0.28.1...HEAD
[0.28.1]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.28.1
[0.28.0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.28.0
[0.27.0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.27.0
[0.26.0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.26.0
[0.25.0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.25.0
[0.24.0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.24.0
[0.23.0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.23.0
[0.22.0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.22.0
[0.21.0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.21.0
[0.20.0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.20.0
[0.11.1]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.11.1
[0.11.0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.11.0
[0.10.1]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.10.1
[0.10.0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.10.0
[0.2.0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.2.0
[0.1.0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.1.0
[0.1.0.dev0]: https://github.com/fsclavo/antenna-desk/releases/tag/v0.1.0.dev0
