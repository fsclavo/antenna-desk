# Project status history (through 2026-12-10)

This is the historical snapshot of `docs/STATUS.md` before the AQ6
documentation-truth pass. Current state lives in
[`../STATUS.md`](../STATUS.md); release history lives in
[`../../CHANGELOG.md`](../../CHANGELOG.md).

**Updated:** 2026-12-10
**Latest published release:** `0.20.0` (2026-12-10)
**Development schema:** `78`
**Current product track:** optional high-fidelity solver track (MW1–MW8
done; MW3 waived) plus the B1 bundled-worker packaging slice (published in
0.16.0); **0.17.0 published 2026-12-08 with parallel solver workers PW1–PW5**;
UX63–UX68 tool-dialog screen-fit, optimizer migrations, and the measured
layout registry implemented and QA-closed 2026-12-08; QA1–QA3 implemented
2026-12-08; **0.18.0 published 2026-12-09** with the tool-dialog and
test-strength work; **PF3 lazy pattern loading and UX73 desktop identity closed 2026-12-09; 0.19.0
published 2026-12-10; UX69–UX72 Smith-chart zoom/navigation implemented and
QA-closed 2026-12-10; 0.20.0 published 2026-12-10**

## Where we are

- **AQ1–AQ3 and AQ5 are done 2026-12-10.** ADR-0068 records the selective
  catalog freeze and the family-surface contract; the domain/schema exhaustive
  dispatchers use `assert_never`, and a 66-case union-derived dispatch test
  covers all 32 parameter types. A 104-case domain/optimizer/estimator matrix
  and a 32-case schema round-trip matrix cover every type and the main
  variants. SWR/reflection, LC/reactance, and the ideal Wilkinson branch
  impedance now have one owner each, with UI/reporting tests comparing against
  those owners. No solver, schema, container, report-format, or numerical
  change. Full gate: **5,673 passed, 1 skipped**. See
  [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §AQ1–AQ3/AQ5 and
  [`ADR-0068`](../ADR/0068-family-surface-completeness-and-catalog-freeze.md).

- 0.20.0 is **published 2026-12-10**. It publishes UX69–UX72: cursor-anchored
  1×–16× wheel zoom, drag pan, double-click/keyboard/button reset, zoom-aware
  minor grid lines, label culling, visible-run segmentation, a full-width
  viewport with an inscribed circle, and current-view PNG/SVG export. No
  solver, numerical-reference, schema, container, or report-format change. The
  tag/main CI are green; the release workflow built the assets and the
  published checksums verify after a transient GitHub API 500 on release
  creation required a manual upload. See
  [`RELEASE_QA_0.20.0.md`](../archive/releases/RELEASE_QA_0.20.0.md).

- 0.19.0 is **published 2026-12-10**. It publishes PF3 lazy pattern loading
  (container version 2 / schema 78, v1 read compatibility, pattern-free
  summaries, worker-backed Pattern/3D loading, export hydration) and UX73
  (Qt desktop identity, AppImage icon coverage, Wayland/X11 QA). No solver,
  numerical-reference, or report-format change. The tag workflow
  [`48461113472`](https://github.com/fsclavo/antenna-desk/actions/runs/48461113472)
  published **12 assets**; all six checksums verify, and the tag/main CI runs
  are green. See
  [`RELEASE_QA_0.19.0.md`](../archive/releases/RELEASE_QA_0.19.0.md).

- 0.18.0 is **published 2026-12-09**. It publishes UX63–UX68 (screen-fit tool
  dialogs, optimizer Configuration/Results/Diagnostics, consolidated results,
  and the measured dialog registry), the `Evaluation scope` overlay fix, and
  QA1–QA3 (property expansion, boundary fault matrix, and the report-only
  mutation baseline). No schema, project-format, solver, report-format, or
  numerical-reference change. The tag workflow
  [`48301013525`](https://github.com/fsclavo/antenna-desk/actions/runs/48301013525)
  published **12 assets**; all six checksums verify, and the tag CI
  [`48301013053`](https://github.com/fsclavo/antenna-desk/actions/runs/48301013053)
  is green. See
  [`RELEASE_QA_0.18.0.md`](../archive/releases/RELEASE_QA_0.18.0.md).

- **PF3a is accepted 2026-12-09.** [`ADR-0067`](../ADR/0067-pattern-entry-lazy-loading.md)
  fixes container version 2 / schema 78, per-run pattern entries and a manifest
  index, container version 1 read compatibility, the explicit
  `NO_PATTERN`/`NOT_LOADED`/`AVAILABLE`/`PRUNED` state, save/compact copying, and
  the consumer migration order. All PF3 slices are now implemented and the
  track is closed.

- **PF3b is implemented 2026-12-09.** Container version 2 and schema 78 store
  far-field points in per-run `patterns/<ordinal>.json` entries with an ordered
  `patterns/index.json`, a `pattern_count` in the run document, and manifest
  size/CRC32/SHA-256 metadata. Container version 1 still loads and is rewritten
  as version 2 on save; the example project is regenerated. Full suite:
  **5,443 passed, 1 skipped**. No lazy accessor or consumer change is included
  yet. See [`ADR-0067`](../ADR/0067-pattern-entry-lazy-loading.md).

- **PF3c is implemented 2026-12-09.** `ProjectSession` exposes
  `PatternAvailability`, `pattern_state()`, `load_run_without_patterns()`,
  `load_patterns()`, and `release_cached_patterns()`. Container v2 runs load
  pattern-free summaries and cache patterns only when requested; container v1
  keeps its embedded-pattern parity path. Full suite: **5,448 passed, 1
  skipped**. Consumer views still use the fully materialized path until PF3d.
  See [`ADR-0067`](../ADR/0067-pattern-entry-lazy-loading.md).

- **UX72 is implemented and UX69–UX72 are closed 2026-12-10.** The manual
  matrix passed: light/dark, EN/ES, 125%/150%, 1100×820/1366×768/1920×1080,
  wheel/touchpad zoom, pan clamps, reset, hover, previews, export, and the
  no-false-chord zoom check. The final zoom ceiling is 16× with minor grid
  values at 2×/4×/8×. See
  [`QA_PASS_2026-12-10_ux69_72.md`](../archive/qa/QA_PASS_2026-12-10_ux69_72.md).

- **UX69–UX71 are implemented 2026-12-10.** The Smith chart supports
  cursor-anchored 1×–16× wheel zoom, drag pan, double-click/keyboard/button
  reset, zoom-aware minor grid lines, label culling, visible-subset decimation,
  and current-view PNG/SVG export on a centered 1200×900 canvas. Help, the
  user guide, and `docs/SMITH_CHART.md` are updated. UX72 manual QA remains.
  See [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §UX69–UX72.

- **UX73c is implemented and UX73 is closed 2026-12-09.** The manual
  Wayland/X11/AppImage matrix passed with no blocking findings: correct icon in
  dock/app switcher/app grid, pin/relaunch, `set_app_id("antennadesk")`, coherent
  X11 desktop-file properties, and the same identity for source runs. See
  [`QA_PASS_2026-12-09_ux73.md`](../archive/qa/QA_PASS_2026-12-09_ux73.md).

- **UX73b is implemented 2026-12-09.** The AppImage AppDir now carries the
  256×256 PNG at its root, as `.DirIcon`, and under
  `usr/share/icons/hicolor/256x256/apps/`; the desktop entry and SVG remain at
  the root and in the system paths. The Debian package's desktop entry, SVG,
  and 256×256 PNG are covered by packaging tests. The rebuilt AppImage was
  extracted and verified. See `docs/RELEASE.md`.

- **UX73a is implemented 2026-12-09.** `QGuiApplication.setDesktopFileName`
  now uses the canonical `antennadesk` desktop ID before the first window, so
  Wayland `app_id` and X11 desktop-file properties match the installed entry.
  Application name/settings paths are unchanged. Packaging consistency and the
  Wayland/X11/AppImage QA are closed by UX73b/UX73c. See `docs/RELEASE.md`.

- **PF3e is implemented and PF3 is closed 2026-12-09.** The I/O benchmark adds
  `select-summary` and `load-patterns` steps: summary selection is **0.04 s /
  56.5 MB peak RSS** versus **5.83 s / 593.3 MB** for the full 2° run; the
  first run's five patterns load in **4.22 s / 401.1 MB**. Lazy save/compact
  remain **1.35 s / 44.1 MB** and **0.35 s / 43.9 MB**. See
  [`VALIDATION_PLAN.md`](../VALIDATION_PLAN.md#pf3-lazy-pattern-benchmark-2026-12-09).

- **PF3d is implemented 2026-12-09.** Project and design reads hydrate a
  pattern-free single-run summary; the Pattern tab/3D surface requests patterns
  through a worker and reports/exports ensure them before use. The Pattern tab
  has a stable `pattern` view id and a localized loading status. Comparison
  keeps using freshly simulated runs. Full suite: **5,451 passed, 1 skipped**.
  See [`ADR-0067`](../ADR/0067-pattern-entry-lazy-loading.md).

- UX63–UX68 are **implemented and QA-closed 2026-12-08** (ADR-0065, ADR-0066).
  `ToolDialogFrame` gives the family optimizer a scrollable body and a pinned
  footer, clamps itself to the available screen, and rechecks the layout after
  results/failure/teardown.
  The optimizer separates Configuration, Results, and Diagnostics; advanced
  controls are collapsed, inactive rows are hidden, results use one table with
  dynamic columns/detail and an optional Pareto filter, and a 29-family plus
  Hexbeam-band matrix exercises the structure. The element, length, and
  synthesis optimizers now use the same frame, hide unavailable metric columns,
  and keep the element Pareto column for multi-objective runs only. The
  measured tool-dialog registry covers 43 dialogs at 1366×768 and 1920×965 in
  English and Spanish, including large-font coverage for the migrated set.
  The dense files run in the bounded CI batch, the family/theme/font matrix is
  green, and offscreen 125%/150% scaling passes. Footer visibility is covered
  at 1100×820, 1100×965, 1366×768, and 1920×965. See
  [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §Optimizer and tool-dialog
  layout, [`TOOL_DIALOG_LAYOUT.md`](../TOOL_DIALOG_LAYOUT.md), and
  [`QA_PASS_2026-12-08_ux68.md`](../archive/qa/QA_PASS_2026-12-08_ux68.md).

- **QA1** is **implemented 2026-12-08**. The property suite now covers
  container determinism and malformed entries, schemas 59–76, segmentation,
  optimizer determinism/bounds, and two-port/link invariants. The CI Hypothesis
  profile uses bounded examples, no deadline, and no database. Fast lane:
  **2,736 passed, 1 skipped in 21.7 s**; full suite: **5,408 passed, 1
  skipped**. No production module changed. See
  [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §QA1.

- **QA2** is **implemented 2026-12-08**. Reusable test-only fault helpers cover
  ENOSPC/fsync save failures, truncated containers, nec2c spawn failure, and
  corrupt VNA/Touchstone input; existing tests cover timeout/cancel/output and
  worker stale/failure behavior. Full suite: **5,414 passed, 1 skipped**. No
  production hook or dependency was added. See
  [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §QA2.

- **QA3** is **implemented 2026-12-08 as a report-only baseline**. `mutmut` now
  covers `domain/design/formulas.py`, `intent.py`, `frequency_scale.py`, and
  `domain/antennas/dipole.py`; the working-copy config copies antenna modules
  individually so the mutated `dipole.py` is not overwritten. Final baseline:
  **523 mutants, 429 killed, 94 survived** in about 27 s with four children.
  Survivors: 89 message/name/typing-only, 2 equivalent, and 3 defensive guards
  with no observable contract change; no behavioral survivor remains. The
  weekly job stays report-only until three consecutive stable runs. No
  production module changed. See
  [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §QA3 and
  [`VALIDATION_PLAN.md`](../VALIDATION_PLAN.md#mutation-testing).

- 0.17.0 is **published 2026-12-08**. It publishes the parallel solver worker
  track PW1–PW5: a bounded MoMWire resident pool, deterministic 1..N optimizer
  evaluations, engine-aware worker controls, and a report-only benchmark. No
  schema, project-format, default-solver, or numerical-reference change. The
  tag workflow
  [`48140914418`](https://github.com/fsclavo/antenna-desk/actions/runs/48140914418)
  published **12 assets**; all six checksums verify, and the Linux and Windows
  real-worker pool tests passed in the tag CI
  [`48140914416`](https://github.com/fsclavo/antenna-desk/actions/runs/48140914416).
  The parallel implementation is recorded in ADR-0064 and
  [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §Parallel solver workers. See
  [`RELEASE_QA_0.17.0.md`](../archive/releases/RELEASE_QA_0.17.0.md).

- 0.16.2 is the **previous release, published 2026-12-08**. It fixes the frozen Windows MoMWire
  worker silently running the pure-Python fallback: the vendored OpenMP/MSVC
  DLLs were only in `_internal/momwire.libs`, so the extension's loader did not
  find them. The bundle now also places them beside the `.pyd` files, and the
  build and installer smoke tests gate on the worker's `--check-accelerator`.
  The Windows tag job and the published Linux workers report
  `MoMWire 0.102.0 accelerator: avx2`; all six checksums verify, and the user
  confirmed the published Windows build works correctly on 2026-12-08. No
  schema, project-format, default-solver, or Linux bundle change. See
  [`RELEASE_QA_0.16.2.md`](../archive/releases/RELEASE_QA_0.16.2.md) and
  [`MOMWIRE_BUNDLE.md`](../MOMWIRE_BUNDLE.md).

- 0.16.1 is the **previous release, published 2026-12-08**. It is a patch for
  the `ProjectReadError` unknown-design path plus the test/CI coverage and
  timeout follow-up. No solver, schema, or UI behavior changes; the 0.16.0
  features and bundled MoMWire worker are unchanged. The tag workflow
  [`48076569103`](https://github.com/fsclavo/antenna-desk/actions/runs/48076569103)
  published **12 assets** (six packages and six checksums); all six checksums
  verify. The published wheel, AppImage, and Debian package report `0.16.1`
  and resolve the bundled MoMWire worker; the Windows zip contains the worker
  and the MoMWire/SciPy licenses. See
  [`RELEASE_QA_0.16.1.md`](../archive/releases/RELEASE_QA_0.16.1.md).

- 0.16.0 is the **previous release, published 2026-12-08**. It contains schema 77, the optional
  experimental MoMWire adapter through the bundled worker, the MW8 dependency
  policy, and the progress-label fix. The tag workflow
  [`48059110041`](https://github.com/fsclavo/antenna-desk/actions/runs/48059110041)
  published **12 assets** (six packages and six checksums); all six checksums
  verify. Windows bundle, portable zip, and installer smoke tests passed,
  including `--check-momwire`; the visual console-hidden check remains
  pending. See
  [`RELEASE_QA_0.16.0.md`](../archive/releases/RELEASE_QA_0.16.0.md).

- B1 (bundled MoMWire worker) is **done 2026-12-07**. The onedir bundle now
  includes a second `momwire-nec2c-bs2` executable sharing `_internal`; the
  worker reports 0.102.0, the frozen app finds it with `--check-momwire`, and
  the adapter smoke and license audit pass. The Linux bundle grows from 339 MB
  to 388 MB (+49 MB). The 0.16.0 tag workflow built and smoke-tested the
  Windows bundle and installer; the visual console check is still pending.
  Release gate: **5,185 passed, 1 skipped**. See
  [`MOMWIRE_BUNDLE.md`](../MOMWIRE_BUNDLE.md).

- MW8 is **done 2026-12-07**. The `solvers` extra is
  `momwire>=0.100.0,<0.200` on Python 3.12+ and locks 0.102.0. Python 3.11 is
  excluded because both 0.100.0 and 0.102.0 fail to import there; a 3.11 app
  can use an external 3.12 worker. Dependabot keeps MoMWire in a separate
  review group with no auto-merge; the Linux/Windows `momwire-experimental`
  CI jobs are advisory but mandatory for a MoMWire update. The 0.102.0 matrix
  re-ran with the same 10 pass / 2 known results. Gate: **5,179 passed, 1
  skipped**. See [`MW8_DEPENDENCY_POLICY.md`](../MW8_DEPENDENCY_POLICY.md).

- MW7 is **done 2026-12-07**. The experimental release review kept MoMWire
  experimental and made the optional adapter eligible for the next release.
  The default `nec2c` path, MW2 matrix, lifecycle, schema 77 metadata,
  reports/UX, and packaging were reviewed. No promotion or accuracy claim;
  MW3 remains waived and Windows console verification is pending. See
  [`MW7_EXPERIMENTAL_REVIEW.md`](../MW7_EXPERIMENTAL_REVIEW.md).

- MW6 is **done 2026-12-07 on Linux**; Windows verification is pending. The
  application-level Solver preference can select **MoMWire (experimental)**
  from the optional `solvers` extra. The adapter pins `bs2`, reuses the NEC
  deck writer/parser/normalizer, keeps one resident `momwire-nec2c-bs2` worker
  with timeout/cancellation and restart, records solver/basis/engine/version
  metadata in schema 77, and never falls back to `nec2c`. Gate: **5,179
  passed, 1 skipped**. Evidence B; MW3 is waived. See
  [`MOMWIRE_ADAPTER.md`](../MOMWIRE_ADAPTER.md).

- MW3 is **waived 2026-12-07**: no traceable measurement is available and none
  is planned. MoMWire stays experimental and no accuracy claim is made. MW6–MW8
  are complete; promotion to a validated/high-fidelity mode remains unavailable
  until a measurement exists. See the ADR-0063 amendment.

- MW4 is **done 2026-12-07 on Linux**; Windows verification is pending. The
  selected lifecycle is one resident `momwire-nec2c-bs2` process per worker
  with one pinned basis, `NX` framing, process termination for timeout/cancel,
  and restart after a crash. Startup is about 0.37 s, then 4–7 ms per light
  deck; four workers handled 16 decks in 0.63 s. Subprocess per run remains the
  single-run fallback (0.42 s). Mixed-basis tasks reproduced wrong-basis
  results (1/320 and 3/640), so the in-process drop-in remains test-only. See
  [`MW4_LIFECYCLE.md`](../MW4_LIFECYCLE.md).

- MW5 is **done 2026-12-07**; MW8 later moved the extra to
  `momwire>=0.100.0,<0.200` on Python 3.12+ with 0.102.0 locked. The MIT
  license is audited and the wheel matrix covers
  Linux x86_64, Windows amd64, and macOS arm64. The extra adds about 53 MB of
  download / 160 MB installed; a frozen probe with `collect_all("momwire")`
  grew from 339 MB to 387 MB. The base 0.15.0 bundle is unchanged. MW8 later
  updated the size estimate to about 54 MB download / 170 MB installed with
  0.102.0 and added the advisory Linux/Windows CI jobs. See
  [`MW5_PACKAGING.md`](../MW5_PACKAGING.md) and
  [`MW8_DEPENDENCY_POLICY.md`](../MW8_DEPENDENCY_POLICY.md).

- MW2 is **complete 2026-12-07**. The dev-only cross-engine harness covers
  twelve cases: dipole, thick-wire `EK`, folded, NBS Yagi, Moxon, loop,
  log-periodic, trap, finite ground, stacked ideal/network, `LD`/`TL`, and the
  Cebik gamma stress case. It checks the published NBS/Moxon gains and supports
  `--check-determinism`. Ten cases pass; the gamma NEC/MININEC split and the
  high-Q trap impedance are recorded differences. Evidence B; MW3 is waived,
  so MoMWire remains experimental. See
  [`SOLVER_CROSS_ENGINE.md`](../SOLVER_CROSS_ENGINE.md).

- 0.15.0 is **published 2026-12-07**. It packages the DP3 branch-line hybrid
  (schema 76), DP4 CP optimizer and polarization view, the DP3P performance
  work, the PIO project I/O track, and the MW1 solver ADR. Gate: **5,157
  passed, 1 skipped**; solver-marked integration: **205 passed**. Tag workflow
  [`47905354428`](https://github.com/fsclavo/antenna-desk/actions/runs/47905354428)
  built and published 12 assets; all six checksums verify. See
  [`RELEASE_QA_0.15.0.md`](../archive/releases/RELEASE_QA_0.15.0.md).

- MW1 is **done 2026-12-07**. ADR-0063 fixes `nec2c` as the default,
  MoMWire as an opt-in experimental solver, application-level preference,
  solver/basis/version identity, per-model/spec capability gating, no solver
  mixing or silent fallback, evidence B while MW3 is waived, naming rules,
  and kill criteria. No production code or dependency change at MW1. MW2,
  MW4, MW6, MW7, and MW8 are complete; MW3 is waived (no measurement) and
  Windows console verification remains pending. See
  [`ADR-0063`](../ADR/0063-solver-strategy-and-evidence.md).

- PIO8 is **done 2026-12-07** after the manual desktop checklist passed with
  no blocking findings. The offscreen benchmark records 1.77 s open, 1.77 s
  heavy-design switch, 1.00 s save, and 0.01 s autosave, with the largest
  event-loop gap around 0.66 s (rendering the selected synthetic run). The
  original 10.6 s freeze is gone; read/write/autosave regressions are green.
  PIO7 is **closed as not needed**. The PIO track is closed. See
  [`QA_PASS_2026-12-07_pio8.md`](../archive/qa/QA_PASS_2026-12-07_pio8.md),
  [`PIO_RESPONSIVENESS.md`](../PIO_RESPONSIVENESS.md), and
  [`PIO_IMPORT_PERFORMANCE.md`](../PIO_IMPORT_PERFORMANCE.md).

- PIO6 is **done 2026-12-07**. Autosave/recovery writes run in a
  dedicated `TaskRunner`, coalesce to the newest pending snapshot, stay silent,
  and skip while an explicit save is active. Close stops the timers, cancels
  the pending write, and bounds the in-flight worker. Recovery cadence, 2 MiB
  guard, metadata, and round-trip behavior are unchanged. Gate: **5,155 passed,
  1 skipped**; solver-marked integration: **205 passed**.

- PIO5 is **done 2026-12-07**. `ProjectIO.write_project()` owns the whole
  prepare → confirmation → write → reopen coordinator and closes the prepared
  payload exactly once. Save, Save As, Save Design Only, and compaction no
  longer prepare or write on the GUI thread. A successful write with a failed
  reopen is reported as `written_reopen_failed`; the window keeps the in-memory
  project and marks it dirty. Gate: **5,153 passed, 1 skipped**; solver-marked
  integration: **205 passed**. PIO6 is next.

- PIO4 is **done 2026-12-03**. Undo/redo restores request only the
  selected design. Design switches use a dedicated `TaskRunner`: one read at a
  time, the newest request is coalesced, older generations are discarded, and
  failures leave the previous project usable. The initial open keeps its
  synchronous DTO fast path. Gate: **5,153 passed, 1 skipped**; solver-marked
  integration: **205 passed**.

- PIO3 is **done 2026-12-02**. `ReadProject` and `ProjectReadWorker` open the
  session, select the design, and hydrate only the initial result in one
  worker. `ProjectIO.read_project()` keeps the progress dialog open through the
  bind; File > Open, Recent Projects, startup restore, and design-only recovery
  share it. `_set_project()` consumes the DTO's cached winner without a second
  accessor call. A Qt test proves result hydration runs off the GUI thread.
  Gate: **5,153 passed, 1 skipped**; solver-marked integration: **205 passed**.
  No container/schema change.

- PIO2 is **done 2026-12-02**. `ProjectSession.latest_result()` selects the
  newest single run or band batch from `run_index.created_at`, merges
  already-materialized runs, and loads only the winner; a tie keeps the batch.
  The site-ground check runs after the winner is loaded and never falls back.
  `MainWindow` now uses one `_latest_project_result_for()` helper for open,
  design switch, and snapshot restore. Eight unit tests cover the stale loser,
  ties, corrupt losers, ground mismatch, empty designs, in-memory winners, and
  the no-session parity path. Gate: **5,152 passed, 1 skipped**; solver-marked
  integration: **205 passed**. PIO3 is next. No container, schema, solver,
  numerical, or report change.

- PIO1 is **done 2026-12-02**. ADR-0062 accepts the one-read/one-write
  contract: read/write DTOs, the `run`/`progress`/`finished`/`failed` task
  protocol, the modal/status-bar/silent progress matrix, single-owner
  `PreparedProject` lifetime, written-but-reopen-failed behavior, generation
  rules for design switches and undo/redo, centralized error mapping, and the
  full consumer inventory. No behavior or container change. See
  [`ADR-0062`](../ADR/0062-project-file-operation-contract.md).

- DP4 is **implemented 2026-12-02**. The dual-polarization
  family now has a CP-aware descriptor: base-Yagi lengths/gaps/height, H/V
  spacing, and custom amplitude/phase; the feed mode and hybrid network stay
  fixed. `MAX_CP_GAIN` and `MIN_AXIAL_RATIO` objectives use the existing stored
  far-field CP metrics, the family dialog lists them, Apply Best writes through
  the dedicated adapter, and the registry/matrix coverage is exhaustive. Tests
  cover perfect/linear synthetic patterns, spacing-driven CP optimization,
  determinism, Apply Best, and one real `nec2c` run. Gate: **5,142 passed, 1
  skipped**; solver-marked integration: **205 passed**. The Pattern tab now
  adds a Polarization view with azimuth/elevation axial-ratio cuts, a 3 dB
  reference, and a CP-gain overlay on the 2D gain cuts. DP4 is complete. See
  §DP4 in [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md).

- DP3P5 is **implemented 2026-12-02**. Frequencies without a pattern snapshot
  now skip the NEC reconstruction and build impedance, SWR, source powers, and
  losses from the extracted Y and the feed-network solution, with the same
  power scale as the reconstruction path. Wire currents and gain are absent at
  those frequencies; the Currents tab explains the circuit-only mode. 5°/100
  fell from 2.0 s/156 MB/5.6 MB to 1.0 s/116 MB/4.0 MB; 2°/100 from
  3.1 s/493 MB/24.8 MB to 1.9 s/452 MB/23.1 MB. Pattern-bearing results are
  unchanged; circuit-only points match the legacy reconstruction on the same
  mesh within 1e-6 for impedance/SWR/losses and 1% for normalized source
  powers. Gate: **5,125 passed, 1 skipped**; solver-marked integration:
  **204 passed**. The DP3P track is complete.

- DP3P4 is **implemented 2026-12-02**. The new
  `scripts/benchmark_hybrid_feed.py` measures the 2 m LHCP branch-line hybrid
  in separate processes at 5°/2°/1° and 21/51/100 points. 5°/100 fits
  (1.30 MB container, 5.6 MB run entry, 2.0 s, 156 MB); 2°/100 fits but is
  heavy (5.64 MB, 24.8 MB, 3.1 s, 493 MB); 1°/five snapshots exceeds the
  64 MiB run-entry limit. The legacy every-frequency 5°/100 case is 20×
  larger in far-field points and 13.7× larger in run JSON. The measurements
  also fixed two follow-ups: snapshot matching maps nec2c's
  five-significant-digit frequency to the plan grid, and the pattern audit now
  warns when the estimated run entry exceeds the 64 MiB limit. See
  [`HYBRID_FEED_PERFORMANCE.md`](../HYBRID_FEED_PERFORMANCE.md). Gate:
  **5,121 passed, 1 skipped**; solver-marked integration: **203 passed**.
  DP3P5 followed and is recorded above.

- DP3P3 is **implemented 2026-12-02**. A new `application/pattern_audit.py`
  compares each completed run's actual pattern frequencies, far-field points,
  calibrated project-size estimate, and raw solver-text bytes with the planned
  snapshots and the 24 MiB per-run budget. `RunSimulation` appends a
  `solver.pattern_budget_exceeded` warning when either is exceeded, with
  actual/planned counts in the message and EN/ES Diagnostics text. Tests cover
  oversized, planned, disabled-pattern, budget-only, and empty results plus the
  use-case integration. No solver, domain, schema, or numerical-reference
  change. Gate: **5,120 passed, 1 skipped**; solver-marked integration:
  **203 passed**. A DP3P4 follow-up adds the 64 MiB run-entry estimate as a
  third warning condition.

- DP3P2 is **implemented 2026-12-02**. The antenna Y-matrix extraction now
  forces the far field off and clears the pattern list for every driven run;
  only the port currents are needed. A recording fake verifies the driven
  specs, the absent patterns, and the unchanged Y matrix, and the real NEC
  hybrid, Wilkinson, and network Y-matrix regressions pass unchanged. No
  solver, domain, schema, pattern, or numerical-reference change. Gate:
  **5,112 passed, 1 skipped**; solver-marked integration: **203 passed**.

- DP3P1 is **implemented 2026-12-02**. Hybrid and Wilkinson single-frequency
  reconstructions now request the far field only at the planned pattern
  snapshots (1e-6 Hz tolerance); impedance, SWR, source powers, and losses stay
  at every sweep point. A 100-point hybrid sweep with five snapshots produces
  five patterns instead of 100, restoring the planned run and save size. An
  empty snapshot list keeps the legacy every-frequency behavior and a disabled
  far field stays disabled. No container, schema, solver, or numerical-
  reference change. Gate: **5,109 passed, 1 skipped**; solver-marked
  integration: **203 passed**. See §DP3P in
  [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md).

- DP3 **ADR-0061 is accepted 2026-12-01 and implemented 2026-12-02**.
  Phases **1–4** are complete: branch-line network, two-port antenna/Y/pattern,
  schema 76/UI/report integration, and deterministic branch-length/impedance
  tolerance corners. The branch-line quadrature hybrid uses four quarter-wave
  arms, an internally terminated isolated port, two internal port lines,
  optional per-port matching/transformers, and a two-port antenna Y-matrix. The
  hybrid input is the CP system SWR reference; branch loss, feed-line loss,
  network loss, and input-to-isolated-termination isolation are solved results.
  The editor, EN/ES help, design summary, construction sheet, result summary,
  CSV, feed-chain dialog, and tolerance summary expose the hybrid. Narrowband;
  no measured hybrid or relay data; H/V ideal modes are unchanged. Full gate
  after phase 4: **5,099 passed, 1 skipped**; solver-marked integration:
  **202 passed**. A P1 performance/save-size follow-up (**DP3P**) is queued
  before DP4. See [`ADR-0061`](../ADR/0061-quadrature-hybrid-feed.md).
- 0.14.0 is **published 2026-12-01**. It packages UX62 pattern radial scales,
  DP2 dual-polarization Yagi with schema 75, and the embedded-Yagi
  hidden-control fix. Full gate with `NEC2C`: **5,038 passed, 1 skipped**;
  solver-marked integration: **199 passed**. Tag workflow
  [`46786038967`](https://github.com/fsclavo/antenna-desk/actions/runs/46786038967)
  built and published 12 assets; all six checksums verify; the workflow
  smoke-tested the Windows installer and portable zip. See
  [`RELEASE_QA_0.14.0.md`](../archive/releases/RELEASE_QA_0.14.0.md).

- DP2 first slice is **implemented 2026-12-01** with **schema 75**. The
  dual-polarization Yagi is a composed family: one horizontal and one vertical
  copy on a shared boom and mast, symmetric longitudinal spacing (default
  0.025 λ, range 0.01–0.10 λ), H/V/RHCP/LHCP/custom ideal modes, both catalog
  routes, inline editor, scene, design/construction reports, persistence, and
  real `nec2c` coverage. H/V modes drive one port and leave the other open; CP
  modes drive both ideal sources. The primary port is the SWR reference, not a
  hybrid input; DP3 now adds the hybrid feed, isolation, per-port powers, and CP
  system SWR with schema 76. Evidence C, no CP optimizer, no conductive boom.
  Full gate with
  `NEC2C`: **5,038 passed, 1 skipped**; solver-marked integration: **199
  passed**. The manual desktop pass also passed on 2026-12-01. See
  [`ADR-0060`](../ADR/0060-dual-polarization-yagi.md) and
  [`QA_PASS_2026-12-01_dp2.md`](../archive/qa/QA_PASS_2026-12-01_dp2.md).
- DP1 is **complete 2026-12-01**. ADR-0060 accepts a composed crossed-Yagi
  family for DP2: identical H/V copies, symmetric longitudinal spacing
  (default 0.025 λ, minimum 0.01 λ), a shared boom axis and mast, H/V/RHCP/LHCP
  and custom ideal modes, an open inactive port, and primary-port SWR. The
  145 MHz NEC2C spike ran 28 cases and recorded H/V symmetry, CP sense flip,
  AR/XPD versus spacing, the invalid zero/vertical-offset cases, and the
  inactive-port open/50 Ω comparison. Evidence C; no production code or
  schema change. The hybrid input, isolation, and CP system SWR remain DP3. See
  [`ADR-0060`](../ADR/0060-dual-polarization-yagi.md) and
  [`spikes/dp1-crossed-yagi-spike.md`](../spikes/dp1-crossed-yagi-spike.md).
- UX62 is **implemented and QA-closed 2026-12-01**: the Pattern tab has a
  shared **Scale** selector for the 2D polar cuts and the 3D lobe. **Auto**
  keeps the previous min–max mapping; **−20/−30/−40/−60 dB** sets 0 dB at the
  pattern peak and clips below a fixed floor relative to that peak. The 3D
  legend shows 10 dB ticks, the back ray keeps the exact F/B value and marks
  below-floor clipping, and the selected mode is session-only. No solver,
  domain, schema, container, report, storage, or numerical-reference change.
  Full gate: **5,004 passed, 1 skipped** on 2026-12-01; the manual light/dark,
  EN/ES, compact-size, and font-scaling pass also passed. See
  [`ADR-0059`](../ADR/0059-pattern-radial-scale.md) and
  [`QA_PASS_2026-12-01_ux62.md`](../archive/qa/QA_PASS_2026-12-01_ux62.md).
- 0.13.0 is **published 2026-11-30**. It packages the manual Smith
  matching-preview editor, per-branch tuner voltage/current detail, the per-band
  worst-point sweep, and generic operator branch V/I limits. Full gate:
  **4,990 passed, 1 skipped**; real `nec2c` integration: **186 passed**. The tag
  workflow
  [`46472826790`](https://github.com/fsclavo/antenna-desk/actions/runs/46472826790)
  published 12 assets; all six checksums verify. No schema or solver change.
  See [`RELEASE_QA_0.13.0.md`](../archive/releases/RELEASE_QA_0.13.0.md).
- 0.12.0 is **published 2026-11-29**. It packages the optional 6 m HexBeam
  band and schema 74. Full gate: **4,975 passed, 1 skipped**; real `nec2c`
  integration: **186 passed**. The tag workflow
  [`46334164187`](https://github.com/fsclavo/antenna-desk/actions/runs/46334164187)
  published 12 assets; all six checksums verify. See
  [`RELEASE_QA_0.12.0.md`](../archive/releases/RELEASE_QA_0.12.0.md).
- Optional **6 m HexBeam band (C7h)** is **implemented 2026-11-28** with schema
  74. The published K4KIO/G3TXQ row is 58.5/112.5/6.5 in at 53.0 MHz, placed
  4 in below 10 m; the default five-band stack is unchanged. Editor/help,
  optimizer, reports, frame fit, and the six-band schema round-trip are
  covered. Evidence B; no performance claim. See
  [`ADR-0058`](../ADR/0058-six-band-hexbeam.md).
- 0.11.2 is **published 2026-11-27**. It packages UX58–UX61 (deterministic
  layout baseline, long-label wrapping, layout-based sizing, Medium/Large
  guard), PF2 streaming container writes, and the DL3 managed-value follow-up.
  Full gate: **4,967 passed, 1 skipped**; real `nec2c` integration: **186
  passed**. The tag workflow
  [`46085721824`](https://github.com/fsclavo/antenna-desk/actions/runs/46085721824)
  published 12 assets; all six checksums verify. Windows 3.12/3.13 and Linux
  are green, the README `tests` badge is passing, and the manual layout
  checklist passed. See
  [`RELEASE_QA_0.11.2.md`](../archive/releases/RELEASE_QA_0.11.2.md).
- 0.11.1 is **published 2026-11-27** as a patch release. It prevents optimizer
  dialogs from closing while their worker thread is running: Cancel is enabled
  during the run, Close is disabled, and the Close/Esc path cancels instead of
  destroying the `QThread`. Regression tests cover the trapped-Yagi family
  optimizer and the element optimizer. Full gate: **4,790 passed, 1 skipped**;
  real `nec2c` integration: **186 passed**. The tag workflow published and
  checksum-verified the wheel/sdist, Linux packages, and Windows packages. See
  [`RELEASE_QA_0.11.1.md`](../archive/releases/RELEASE_QA_0.11.1.md).
- 0.11.0 is **published 2026-11-27**. It packages the UX46–UX57 3D pattern
  and dialog-layout work, the extended DL6 stacked-Yagi feed network and
  tolerance checks, and FP1 with schema 73. Full gate: **4,787 passed, 1
  skipped**; real `nec2c` integration: **186 passed**. The tag workflow
  produced and published the wheel/sdist, AppImage, Debian package, Windows
  installer, portable zip, and checksums. All six published checksums were
  verified on 2026-11-27; the AppImage, wheel, sdist, and Debian package report
  `0.11.0`, and the Windows portable zip contains the bundled `nec2c`. See
  [`RELEASE_QA_0.11.0.md`](../archive/releases/RELEASE_QA_0.11.0.md).
- 0.10.1 is published (2026-11-24) with the refreshed application icon and
  the live-tuning GUI-thread worker fix. Windows 3.11/3.12/3.13 and Linux CI
  pass; the Release workflow built and checksum-verified every artifact.
- UX45 is **closed 2026-11-25**. Every UI `QThread` site now runs through
  `ui/workers/task_runner.TaskRunner`: one controller owns start, queued
  delivery, generation checks, cancellation, completion, failure, bounded
  close, and detached teardown. The modal project-I/O and end-fed paths use
  the same controller through `run_worker_blocking()`. An architecture test
  forbids `QThread(` and `moveToThread(` outside the controller. See
  [`ADR-0053`](../ADR/0053-qt-worker-task-lifecycle.md).
- 1.0 Confidence is complete (TS1–TS7, DL9).
- DL1 Smith chart and DL2 tuner matchability are complete.
- DL5 support structures are **explicitly narrowed**: the Yagi mast and guy
  wires are the delivered 1.1 slice; the conductive boom, tower, attachments,
  and structural hardware are deferred pending a dedicated ADR/spike.
- DL3 live tuning now covers managed length and non-length values plus an
  optional coarse pattern preview; **Apply and Simulate closes the dialog**.
  A non-modal tool window is **declined** (2026-11-30, workflow-only value and
  lifecycle complexity); more family values remain optional.
- VR1 adds one uniform radial droop to the vertical template (ADR-0052):
  physical radial length, ground-tip validation, schema 61 migration, editor
  and help, scene/report rows, managed live-tuning value, and a locked
  optimizer variable with a hard tip-clearance constraint. No performance
  claim; the phased vertical does not share the field. See
  [`ADR-0052`](../ADR/0052-uniform-radial-droop.md).
- DL6 stacked Yagi first slice is **implemented 2026-11-25** (ADR-0049):
  two to four identical Yagis on one vertical stack, ideal per-level sources,
  schema 71, form and both catalog routes, per-port **Sources** results, front
  elevation scene, design/construction reports, multi-boom BOM, a real `nec2c`
  two-port test, a bounded spacing/phase optimizer constrained by the
  user-set maximum top height, and an optional splitter + phase-line feed
  (reference/increment lengths, velocity factor, Z0, and splitter excess loss),
  plus a co-simulated network mode with a 1 cm numerical splitter node,
  lossless NEC TL cards including the reference line, a matched line loss plus
  a per-port mismatch correction applied to realized gain, and per-port network
  connection results. The
  splitter node is the primary input in network mode; the primary SWR remains
  the lossless input. A Wilkinson divider mode uses the pure-Python N-port
  solver: equal N-way quarter-wave branches, a star of isolation resistors,
  feed-line loss, and a reconstructed pattern from the solved port voltages.
  Its primary SWR is the splitter input; the editor, schema 71, reports, and
  tests expose it, including an optional L/Pi/T matching network, an optional
  ideal transformer ratio on each level, a matched branch loss, isolation
  resistor series/parallel parasitics, and a deterministic component-tolerance
  corner check.
  A single shared mast and optional guy set are modeled once
  across every level, and a beta/hairpin match or a folded driven element is
  modeled at every driven element. Folded elements are geometry-only; use the
  per-level ideal transformer ratios or matching networks in Wilkinson mode,
  or the feed network in the other modes. The bounded spacing/phase optimizer
  also works in Wilkinson mode by rebuilding the feed-network spec per
  candidate. The tolerance check is limited to divider/feed-line S-parameters at
  the design frequency; the loss-induced input-impedance shift and a
  measured broadband splitter/isolation model remain unavailable. Evidence is C; no stacking gain is claimed.
- UX46–UX49 are **implemented 2026-11-26**: the 3D lobe shows the
  maximum-gain ray, same-elevation back ray with F/B for explicit beam axes,
  antenna azimuth/vertical marker, azimuth reference ring, compact labels, a
  top-view plan inset, and a canonical antenna overlay centered on the beam
  symmetry plane for explicit-forward-axis families (feed-centered otherwise),
  with Auto/Full/Outline modes. The geometry controls include an opt-in **Link 3D
  views** camera link that syncs yaw/pitch only, resets both cameras on design
  change, and turns off with an explanation in Construction view. The
  construction-sheet isometric export keeps a fixed 38°/26° camera.
- UX50 is **implemented 2026-11-26**: the Yagi generator dialog uses a wide
  two-column form (geometry/support left, material/site/feed right) inside a
  scroll area, while the inline sidebar Yagi form stays single-column. The hint,
  evidence, boom note, and OK/Cancel remain visible when the form scrolls. No
  solver, domain, schema, simulation, or report change.
- UX51 is **implemented 2026-11-26**: generator dialogs now share
  `FormDialogFrame` (scroll/action split) and `SectionedForm` (atomic semantic
  columns, label/help binding, and reading-order tab chain). ADR-0056 records
  the 640 px height budget, 920 px target width, sidebar exception, and
  rejected alternatives. The Yagi dialog is the reference implementation. The
  layout guard covers 25 family dialogs in English and Spanish with no
  exceptions, and negative tests prove it rejects a 1087 px form without a
  scroll area and the old single-column Yagi shape. No solver, domain, schema,
  simulation, or report change.
- UX52 is **implemented 2026-11-26**: loaded dipole, biquad, Moxon, and
  magnetic loop now use the shared `FormDialogFrame` and `SectionedForm` with
  two semantic columns, a scroll fallback, and actions outside the scroll. All
  four open at 920×640 with the full form and actions visible, no horizontal
  scrollbar in English or Spanish, and unchanged parameter round-trips. The
  loaded-dipole orientation selector now shows its labels immediately. No
  solver, domain, schema, simulation, or report change.
- UX53 is **implemented 2026-11-26**: Beverage, SCV, J-pole, and OCFD now use
  the shared scaffold and two semantic columns, with the form scroll fallback
  and actions outside. All four fit the 920×640 budget without a horizontal
  scrollbar in English or Spanish, preserve parameter round-trips, and keep
  the OCFD band-plan footer outside the scroll. At the large Spanish preset,
  Beverage and SCV use a small vertical scroll while actions stay visible. No
  solver, domain, schema, simulation, or report change.
- UX54 is **implemented 2026-11-26**: the twelve scroll-heavy generator dialogs
  now use the shared `FormDialogFrame` and keep a single semantic column with
  the action box outside the scroll. The audit in ADR-0056 records each
  decision; no two-column migration was needed. Stacked Yagi now shows its
  level/spacing/feed controls above the embedded Yagi editor. Primary controls
  are visible at 1920×1080 and the 1366×768 cap, with no horizontal scrollbar.
  No solver, domain, schema, simulation, or report change.
- UX55 is **implemented 2026-11-26**: fan dipole, Ringo, inverted V, and
  inverted L use the shared scaffold without a form scroll, and all 26 family
  generator dialogs now use `FormDialogFrame`. The layout guard has no
  exceptions. A 400-check offscreen matrix (25 dialogs × light/dark ×
  Medium/Large × EN/ES × 1366×768/1920×1080) passed with no visible action
  outside the dialog and no horizontal scrollbar. See
  [`archive/qa/QA_PASS_2026-11-26_ux55.md`](../archive/qa/QA_PASS_2026-11-26_ux55.md).
  The manual desktop 125%/150% confirmation passed on 2026-11-26, including
  the Large font preset.
- A general QA and technical-debt pass on 2026-11-26 kept the full gate,
  lockfile, dependency audit, and package build green. It corrected stale
  project-bundle schema, release, and DL6 documentation and added a schema
  guard; see
  [`archive/qa/QA_PASS_2026-11-26.md`](../archive/qa/QA_PASS_2026-11-26.md).
- UX56–UX57 are **implemented 2026-11-26**: the schematic 3D antenna overlay
  now centers on the beam symmetry plane for families with an explicit forward
  axis while keeping the feed marker at its real offset, and the dashed
  same-elevation back ray ends at the actual rear gain. The back ray and label
  are hidden when F/B is unavailable or the marker is too close to the origin.
  No solver, domain, schema, or report change.
- FP1 is **implemented 2026-11-26** (schema 72; feed/choke semantics revised at
  schema 73, ADR-0055). The half-wave Flower Pot is a first-class VHF family:
  two collinear wires forming the radiating arms, a physical feed at the bottom
  of the choke, the construction-only choke height (45 mm at 2 m, 63 mm at 6 m),
  an ideal common-mode choke, published 2 m/6 m physical cut rows, an explicit
  **1.087 NEC electrical model scale** with its source at the arm junction and
  kept separate from the 0.88 construction factor, scaled-tip ground validation,
  catalog/editor routes, EN/ES help, estimator, top/bottom optimizer, elevation
  scene with physical feed/choke and a choke inset, design summary, construction
  cut list, BOM choke row, integrated-choke feed detail, and real `nec2c` 2 m/6 m
  regression. No 50 Ω, gain, bandwidth, or choke-impedance claim is made. See
  [ADR-0055](../ADR/0055-flower-pot-half-wave-family.md) and
  [`spikes/fp1-flower-pot-length-representation.md`](../spikes/fp1-flower-pot-length-representation.md).
- FP1 QA is **closed 2026-11-27**. The manual pass confirmed the physical feed
  below the choke, the 45/63 mm choke heights, the scene and report split, and
  the 3D pattern overlay anchored at the physical feed. Automated gate:
  **4,787 passed, 1 skipped**; real `nec2c` simulation integration: **186
  passed**. See
  [`archive/qa/QA_PASS_2026-11-27_fp1.md`](../archive/qa/QA_PASS_2026-11-27_fp1.md).
- DL7 is implemented as the bounded cliff/second-medium far-field profile
  (ADR-0051): project-level Site Ground dialog, schema 60 metadata migration,
  `GN`/`RP 2`/`RP 3` adapter, and far-field-only/SWR-unchanged notes. No
  external site reference is available, so the evidence stays B/C; the native
  radial screen remains unvalidated for SWR and is not exposed.
- A full QA and technical-debt sweep on 2026-11-20 left the complete gate green
  with no functional defect; see
  [`archive/qa/QA_PASS_2026-11-20.md`](../archive/qa/QA_PASS_2026-11-20.md).
  The follow-up extractions moved typed-family simulation-spec assembly,
  far-field pattern presets, and pattern-budget planning into the Qt-free
  application layer, catalog/template routing into `ui/catalog.py`, export
  dialogs/writer dispatch into `ui/exporters.py`, VNA/NEC/MMANA import parsing
  into `ui/import_actions.py`, project open/save workers into
  `ui/project_io.py`, autosave/recovery cadence into
  `ui/recovery_actions.py`, element-optimizer dialogs into
  `ui/element_optimization_actions.py`, family/length/synthesis dialogs into
  `ui/optimization_actions.py`, and recent-list behavior into
  `ui/recent_actions.py`. The standalone main-window decomposition is
  **closed**; the remaining UI-construction debt is left for extract-on-touch
  work, not another standalone refactor.
- PF1 is **closed 2026-11-24** after manual validation of the incident-scale
  project. `.antennadesk` is a deterministic ZIP container (container 1,
  current schema 78, container version 2) with separate project, design, run, pattern, raw-text, and
  optimization entries;
  per-entry limits, CRC32/SHA-256 checks, atomic writes, and no
  gzip/plain-JSON reader or migration from schema 58 and older. Opening is
  lazy through a `ProjectSession`; saving and compaction stream unchanged run
  entries and serialize only new runs. Design-only recovery and
  **File → Save Design Only...** are available, and `PreparedProject` reports
  honest compressed/expanded sizes. PF2 streaming write is **done 2026-11-27**
  (see below). PF3 pattern-level lazy loading is **implemented and closed**;
  [`ADR-0067`](../ADR/0067-pattern-entry-lazy-loading.md) accepts container v2 /
  schema 78 with pattern entries and v1 read compatibility. See
  [`ADR-0050`](../ADR/0050-zip-project-container.md).
- PF2 streaming container write is **done 2026-11-27**. Saving and compaction
  stage entries in a bounded temporary spool, write the manifest-first
  container one entry at a time, and stream unchanged runs from the source
  container. The bytes remain identical to the previous writer, limits and
  atomic replacement are unchanged, and the UI still reports exact compressed
  and expanded sizes. The benchmark's copy-entry save/compact peak RSS fell
  from 174/84 MB to 45 MB; materialized saves remain dominated by the
  materialized domain runs. See
  [`ADR-0057`](../ADR/0057-streaming-container-write.md).
- UX58 deterministic layout baseline is **closed 2026-11-27** as part of
  UX61. Tests pin the offscreen 96 DPI / 1× environment, normalize and restore
  a 9–10 pt test font, print the resolved font/DPI/DPR/style metrics, and run
  the dense generator-layout files in an isolated 180 s CI batch. The local
  layout batch passes 182 tests; the Windows 3.12/3.13 layout jobs pass in
  UX61. See [`ADR-0056`](../ADR/0056-antenna-dialog-layout.md) and
  [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md#windows-layout-baseline-and-cross-platform-generator-wrapping-implemented-2026-11-27).
- UX59 long-label wrapping is **closed 2026-11-27** as part of UX61. A shared
  `configure_form_layout()` applies `WrapLongRows`, growing fields, zero
  margins, and explicit spacing to every family `QFormLayout`; one-column
  labels wrap while two-column layouts keep the existing height budget. Local
  layout batch: **226 passed**; full UI suite: **2,017 passed**. The Windows
  3.12/3.13 layout jobs pass in UX61. See
  [`ADR-0056`](../ADR/0056-antenna-dialog-layout.md).
- UX60 layout-based dialog sizing is **closed 2026-11-27** as part of UX61.
  `FormDialogFrame` grows only to the measured form/chrome minimum and keeps
  the screen cap; the Yagi table uses `AdjustIgnored`; Basic Antenna's
  template/family values are compact. Local layout batch: **247 passed**; full
  UI suite: **2,024 passed**. No width exception or column collapse was needed.
  The Windows 3.12/3.13 layout jobs pass in UX61. See
  [`ADR-0056`](../ADR/0056-antenna-dialog-layout.md).
- UX61 final layout guard is **closed 2026-11-27**. The fast batch covers 26
  dialogs × English/Spanish × Medium/Large × (920×640 and each initial size),
  with no horizontal scrollbar and the action box visible and outside the form
  scroll. Windows 3.12/3.13 layout batch: **330 passed** on both jobs; local
  layout batch: **356 passed**; full gate: **4,967 passed, 1 skipped**. The
  README `tests` badge is passing and the manual Linux/Windows light-dark and
  125%/150% checklist passed; see
  [`QA_CHECKLIST_2026-11-27_ux61.md`](../archive/qa/QA_CHECKLIST_2026-11-27_ux61.md).
  The UX58–UX61 track is closed.
- Workbench polish: the Smith matching preview now has **Edit components...**
  for manual L/Pi/T values (preview-only; not saved as the project network),
  and Tuner Matchability shows per-branch L/Pi/T voltage/current detail, a
  per-band worst-point sweep over in-band simulated points, and generic operator
  branch V/I limit flags. These close the DL1 manual-preview and DL2 per-branch
  gaps. No schema or solver change.
- The adaptive length display-units track is **closed (U1–U6)**; the manual
  desktop light/dark and font-scaling QA was completed on 2026-11-24 with no
  blocking findings.
- A follow-up QA and technical-debt pass on 2026-11-24 kept the full gate green
  and closed the retired `JsonProjectRepository` alias, stale gzip/schema
  claims, two live-tuning preview races, the vertical-optimizer droop bound at
  the tip-clearance limit, and the multiband benchmark import. See
  [`archive/qa/QA_PASS_2026-11-24.md`](../archive/qa/QA_PASS_2026-11-24.md). The
  Qt worker-lifecycle duplication found there became UX45 and is now closed.

## Next

1. Monitor **QA3** through three consecutive stable weekly mutation runs before
   enforcing a behavioral threshold. QA1–QA2 are implemented and the QA3
   baseline is classified; see
   [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §QA1–QA3.
2. Continue the architecture-quality track: **AQ1–AQ3 and AQ5 are done
   2026-12-10**; next are AQ6 (docs truth) and AQ4 (form registry), in either
   order after the matrix. The selective catalog freeze pauses new families
   for two release cycles. See
   [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §AQ1–AQ10.
3. Choose the next product slice or start the next release cycle after the
   freeze. UX69–UX72 are closed and 0.20.0 is published; see
   [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md).
4. Keep the optional solver track closed: MW3 remains waived and MoMWire stays
   experimental. The B1 bundled worker is the release path. Keep DP5 blocked
   on the boom ADR and a traceable reference.
5. Keep the measured broadband splitter/isolation model blocked until measured
   S3P/S4P data and an embedded-data ADR exist; see the
   [measured-splitter spike](../spikes/dl6-measured-splitter-spike.md).
6. Keep the FP1 5/8, double 5/8, sleeve, and high-gain variants blocked until
   their own spikes and ADRs exist.
7. Keep DL8 blocked until a validated terrain model or second engine exists.

Active execution details, acceptance criteria, and blockers live in
[`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md). Product direction lives in
[`ROADMAP.md`](../ROADMAP.md). Historical records are in [`archive/`](../archive/).
