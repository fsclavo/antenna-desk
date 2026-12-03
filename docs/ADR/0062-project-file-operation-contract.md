# ADR-0062 — Project file operation contract

- **Status:** Accepted
- **Date:** 2026-12-02
- **Deciders:** Fernando Sclavo, development
- **Phase:** PIO1 (project file operation consistency and responsiveness)
- **Related:** [ADR-0050](0050-zip-project-container.md),
  [ADR-0053](0053-qt-worker-task-lifecycle.md),
  [ADR-0057](0057-streaming-container-write.md)

## Context

Opening a 23.5 MB compressed project (138.7 MB expanded, two runs, six run
entries) from Recent Projects froze the window for 10.6 s. The metadata opened
in 2 ms on a worker, so the 250 ms progress dialog never appeared; the GUI then
materialized the latest band analysis (5.2 s) and the latest single run (4.9 s)
just to compare their timestamps, followed by 0.8 s of rendering. The older
run was loaded although `run_index.created_at` already held the answer.

The same pattern appears in other paths:

- design switches and undo/redo call the latest-result helpers on the GUI
  thread, and undo/redo iterates every design;
- save prepares the payload in a worker but writes and reopens the session on
  the GUI thread;
- autosave/recovery prepares and writes on the GUI thread;
- bundles already use a worker but with a separate progress/error style;
- VNA/NEC/MMANA imports parse on the GUI thread.

The fix must be one read path and one write path for native `.antennadesk`
files, not a patch to the Recent Projects branch.

## Decision

### 1. One read path and one write path

All native project operations go through two application/UI coordinators:

```text
ProjectReadTask                    ProjectWriteTask
  open ProjectSession                prepare prepared project
  validate project                   return sizes (GUI confirmation)
  select design                       write atomically
  resolve latest result               reopen ProjectSession
  load only the winner                return ProjectWriteResult
  return ProjectReadResult
```

The read selection itself belongs in the application layer
(`ProjectSession.latest_result(design_id)` or an equivalent use case), never in
`MainWindow`. The task only orchestrates.

### 2. Request and result DTOs

No Qt object, widget, dialog, or signal belongs in a DTO. `ProjectSession` is
plain Python.

```text
ProjectReadRequest
  path: Path
  design_id: UUID | None        # None selects the first design
  design_only: bool = False     # recovery path; no run entries

ProjectReadResult
  path: Path
  project: Project              # run-free
  session: ProjectSession | None
  design_id: UUID | None        # resolved selected design
  result_kind: "band" | "run" | "none"
  band_analysis: BandAnalysisResult | None
  run: SimulationRun | None
  warnings: tuple[str, ...]
  design_only: bool

ProjectWriteRequest
  path: Path
  project: Project
  session: ProjectSession | None
  design_only: bool = False
  retained_only: bool = False

ProjectWriteResult
  path: Path
  status: "written" | "not_written" | "written_reopen_failed"
  session: ProjectSession | None
  prepared: PreparedProject | None   # closed before the result is returned
  compressed_bytes: int
  expanded_bytes: int
  reopen_error: Exception | None
  warnings: tuple[str, ...]
```

The read result carries exactly one winner (`band_analysis` or `run`), not a
pair to be compared by the caller. `result_kind="none"` is a successful read
with no result, not an error.

### 3. Task protocol

Both tasks are `QObject` workers used through
`ui/workers/task_runner.TaskRunner`:

```text
run()                              # worker-thread entry point
progress(phase: str, completed: int, total: int)
finished(object)                   # ProjectReadResult | ProjectWriteResult
failed(object)                     # structured exception, never str
```

- `progress` is optional; `total <= 0` means indeterminate. Phase keys are
  translated by the presenter.
- `failed` keeps the original exception object across the worker boundary.
- Cancellation is cooperative through `CancelToken`; a cancelled task emits no
  success payload. `TaskRunner` does not use `terminate()`.
- `TaskRunner` admits one task. A new read cancels the active read and keeps
  only the newest pending request; the pending read starts after `finished`.
- A worker drops every reference to the result/session after `finished` or
  `failed`. The GUI becomes the sole owner on delivery.

### 4. Progress policy

| Consumer | Task | Presenter |
|---|---|---|
| File → Open, Recent Projects, startup restore | `ProjectReadTask` | Modal progress dialog; phases **Opening**, **Loading results**, optional **Preparing recovery**; indeterminate until a real byte total exists; close before any recovery confirmation |
| Design switch, undo/redo | `ProjectReadTask.read_design` | Status-bar progress after the 250 ms threshold; no modal dialog |
| Save, Save As, Save Design Only, compaction | `ProjectWriteTask` | Modal dialog; phases **Preparing**, **Writing**, **Reopening** |
| Autosave/recovery | background `ProjectWriteTask` steps | Silent; no modal, no wait cursor, errors only through the existing recovery path |
| Bundle export/import | existing bundle workers | PIO7 may share the presenter and `failed(object)`; format use cases stay separate |
| VNA/NEC/MMANA import | simple parse path | PIO7 moves a parse to the shared presenter only when a representative file exceeds 250 ms |

A wait cursor alone is never sufficient feedback. No percentage is invented:
the write phase is determinate only if the writer exposes a real callback.

### 5. Ownership and `PreparedProject` lifetime

- `ProjectWriteTask` owns `PreparedProject` from prepare until write/reopen
  completes. It closes it exactly once in a `finally` path on success,
  confirmation cancel, write failure, reopen failure, or exception.
- The GUI receives only sizes and a closed result. `MainWindow` must not call
  `prepare_payload()`, `prepare_session_payload()`, or `write()` directly.
- `ProjectReadTask` owns the `ProjectSession` while running. After `finished`,
  the result is the only reference; the worker keeps no cache or widget.
- A design switch read never owns the container; it reuses the existing
  session and returns only the selected design's cached/loaded result.

### 6. Write succeeds, reopen fails

The file is already written. The result is
`status="written_reopen_failed"` with the written path, sizes, and
`reopen_error`; it is not reported as a failed save.

The window keeps the in-memory project, sets the current path to the written
file, marks the document dirty, shows the existing save-error text with the
reopen detail, and leaves the old session unavailable until the user reopens
the path. It does not silently continue saving into the old session.

### 7. Recovered, oversized, and error mapping

- Keep structured exceptions across the worker boundary:
  `ProjectPayloadTooLargeError`, `ProjectFormatError`,
  `ProjectCorruptionError`, and `OSError`.
- The GUI maps them to the existing EN/ES keys through one helper. Design-only
  recovery and compaction offers keep their current wording.
- On an oversized/corrupt full read, the design-only offer is shown only when
  a session existed. The recovery read uses the same `ProjectReadTask` with
  `design_only=True` and remains off the GUI thread.
- Cancel is not an error and writes/loads nothing. It closes any prepared
  payload.
- `ProjectReadResult.warnings` carries recoverable notes (for example a
  site-ground-incompatible result); they are shown through the existing
  Diagnostics/status surfaces, not as exceptions.

### 8. Latest-result selection

`ProjectSession.latest_result(design_id)` is the only selection rule:

- `latest_single` is the newest index entry with `batch_id is None`;
- `latest_batch` is the batch with the newest `created_at` entry;
- the single run wins only when strictly newer; a tie keeps the batch;
- load only the winner's runs; never load the loser to compare timestamps;
- apply the existing site-ground compatibility check after loading; an
  incompatible winner returns no result and does not fall back.

`latest_run()` and `latest_band_analysis()` remain available for reports and
tests, but `MainWindow` stops combining them.

### 9. Generation and stale results

- Every design switch/undo/redo read is tagged with a monotonically increasing
  generation and the target design id.
- Only the newest generation may bind a result, update the form stack, or
  change the status text; stale completions are discarded.
- A read for a design deleted while in flight is discarded.
- The initial open fast path binds the result already carried by
  `ProjectReadResult`; it does not start a second read.
- Result-dependent actions are disabled while a generation is in flight.

### 10. Consumer inventory

| Consumer | Current path | Target |
|---|---|---|
| File → Open | `ProjectIO.load_session` + GUI latest loads | `ProjectReadTask` (modal) |
| Recent Projects | shares `_open_project_path` | `ProjectReadTask` (modal) |
| Startup restore | shares `_open_project_path` | `ProjectReadTask` (modal) |
| Design switch | `_select_design` + GUI latest helpers | `ProjectReadTask.read_design` (status bar) |
| Undo/redo | `_restore_project_snapshot` loops all designs | `read_design` for the selected design only |
| Save / Save As | prepare worker + GUI write/reopen | `ProjectWriteTask` |
| Save Design Only | prepare worker + GUI write | `ProjectWriteTask(design_only=True)` |
| Compaction | prepare/write/reopen on GUI | `ProjectWriteTask(retained_only=True)` |
| Autosave/recovery | GUI prepare/write | background `ProjectWriteTask` (PIO6) |
| Bundle export/import | separate worker/progress style | unchanged use cases; shared presenter (PIO7) |
| VNA/NEC/MMANA imports | GUI parse | simple path; shared presenter only over 250 ms (PIO7) |

## Non-goals

- No container, manifest, schema, compression, entry-order, solver, numerical,
  report, or project-file format change.
- PF3 pattern-level lazy loading remains a separate ADR/container decision.
- No generic byte-level read/write service, thread pool, async/await framework,
  or parallel scheduler.
- Do not rely on OS or network caching for responsiveness.
- Do not rewrite unrelated import/export formats.

## Consequences

### Positive

- One place decides which run is loaded and one place owns the prepared
  payload.
- The heavy work is testable with fake slow stores and thread-id assertions.
- The progress dialog covers the whole operation, not only metadata.
- Stale design reads cannot overwrite the current design.
- The write/reopen failure has an explicit, non-destructive result.

### Negative

- More DTO and coordinator code around the existing repository.
- The save flow becomes a small state machine across the GUI confirmation.
- Design switches become asynchronous; result actions must be disabled while
  loading.

### Neutral

- The repository and container stay unchanged.
- `PreparedProject` keeps the same streaming spool contract.
- Bundle formats and import parsers stay independent.

## Tests and acceptance

- PIO2: fake recording store; stale loser never requested; tie/site-ground
  parity.
- PIO3: slow fake store proves read work is off the GUI thread; progress is
  visible after 250 ms and closes on every outcome; open/recent/restore share
  the path.
- PIO4: rapid switches apply only the newest generation; undo/redo loads only
  the selected design.
- PIO5: prepare/write/reopen happen off the GUI thread; cancel writes nothing;
  prepare/write/reopen failures are distinct; the written file is byte-identical
  to the current writer.
- PIO6: autosave coalesces, does not overlap explicit save, and closes bounded.
- PIO8: offscreen benchmark records wall time, peak RSS, and the event-loop gap;
  manual QA covers open/switch/undo/save/compact/autosave/close in light/dark,
  EN/ES, and font scaling.

PIO1 changes documentation only; no production behavior is changed by this ADR.
