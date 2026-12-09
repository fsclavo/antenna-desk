# ADR-0067 — Pattern entries and lazy pattern loading

- **Status:** accepted 2026-12-09; PF3a–PF3e implemented and closed 2026-12-09
- **Date:** 2026-12-09
- **Supersedes:** none
- **Related:** ADR-0050, ADR-0057, `docs/AUTONOMOUS_BACKLOG.md` §PF3/PF3a
- **Implements:** PF3a; PF3b–PF3e remain separate implementation milestones

## Context

The PF1 container stores one `runs/<run-id>.json` per simulation run, and the
run document contains every `FrequencyResult` with its complete `far_field`
tuple. PF2 made the writer stream unchanged entries, and PF1 made run loading
lazy at the run level, but selecting one run still materializes every pattern
point in it.

The PF1/PF2 benchmark recorded a selected 2° run with five patterns at about
682 MB peak RSS, roughly 400 MB of domain objects. Impedance, SWR, currents,
power, and status are much smaller and are usually the first values the user
needs. The Pattern tab, 3D view, comparison, and reports currently require the
same fully materialized `SimulationRun`, so there is no honest way to say
"patterns exist but are not loaded" versus "this run has no pattern".

The project has shipped through 0.18.0, so a format change must not make
existing project files unopenable. The current reader requires container
version 1, rejects unknown entry paths, and accepts schemas 59 through 77
through the migration path. The PF3 design must preserve those guarantees while
adding a lazy pattern store.

## Decision

1. **Container version 2, schema 78.** New saves write container version 2 and
   schema 78. The reader continues to accept container version 1 with schemas
   59–77 and opens it through the existing fully materialized path. Container
   version 1 projects are converted to version 2 only when the user saves; there
   is no in-place rewrite. Rejecting version 1 is explicitly not acceptable
   because the application has shipped.

2. **Pattern entry layout.** A version 2 run has:
   - `runs/<run-id>.json`: run metadata, frequency plan, impedance, SWR,
     currents, source results, power, status, diagnostics, raw-text references,
     and no `far_field` arrays;
   - `runs/<run-id>/patterns/index.json`: the ordered pattern index;
   - `runs/<run-id>/patterns/<ordinal>.json`: one immutable pattern snapshot.

   The ordinal is a zero-padded, frequency-sorted index (`0000.json`,
   `0001.json`, ...) so paths sort deterministically. A pattern document keeps
   the frequency, the existing `FarFieldPointPayload` list, and the schema
   version. The run document does not embed a second copy of the points.

3. **Manifest index.** `RunIndexEntry` gains an optional `patterns` list. Each
   entry records the pattern ordinal/path, frequency, point count, uncompressed
   and compressed bytes, CRC32, and SHA-256, plus optional grid-shape metadata
   for diagnostics. The global `entries` list also lists each pattern file and
   index file with a new `pattern`/`pattern-index` kind. Opening validates:
   - every indexed pattern path is present exactly once and is listed as a
     pattern entry;
   - every pattern entry belongs to an indexed run and frequency;
   - no orphan, duplicate, case-collision, traversal, missing, or hash-mismatched
     entry is accepted;
   - per-entry, manifest, entry-count, and total expanded limits are enforced
     without reading pattern payloads.

   The manifest is the authority. A missing pattern file is a
   `ProjectFormatError`, not an empty pattern. A future explicit prune policy
   may mark patterns as pruned; PF3 does not add automatic pruning.

4. **Explicit application state.** The domain model stays immutable and fully
   materialized. The application boundary exposes a `PatternAvailability` state
   for each run:
   - `NO_PATTERN`: the run produced no far field (disabled or circuit-only);
   - `NOT_LOADED`: pattern entries exist but are not in memory;
   - `AVAILABLE`: the requested patterns are loaded;
   - `PRUNED`: the manifest explicitly marks the patterns as removed by a
     supported prune policy (reserved for a later product decision).

   `ProjectSession`/`ProjectResultStore` provide `pattern_state(run_id)` and
   `load_patterns(run_id)`. Loading returns a new immutable result or run with
   the requested patterns; it never mutates a domain object in place. The cache
   is per selected run and is released on design switch or session close.
   Container version 1 runs report `AVAILABLE` when patterns are present in the
   loaded run document and `NO_PATTERN` when the run has none; those patterns
   are already in memory because the v1 format is fully materialized.

5. **Save and compaction.** A version 2 save writes the run document without
   pattern arrays and writes each pattern as its own entry. Unchanged version 2
   pattern entries are streamed from the source and copied without
   reserialization, matching PF2. Saving a version 1 project splits its patterns
   into version 2 entries. Compaction removes pattern entries with their run.
   Entry order, fixed timestamps, compression level, and deterministic output
   remain the PF1/PF2 contract.

6. **Consumer migration.** Consumers move one at a time:
   1. Pattern tab (2D cuts and pattern CSV);
   2. 3D view;
   3. comparison overlays;
   4. HTML/PDF reports and pattern-bearing exports.
   Each consumer asks for patterns explicitly and renders a loading or
   unavailable state. A missing/pruned pattern must never look like flat or
   zero gain. The fully materialized container version 1 path stays as the
   parity oracle until the last consumer migrates.

7. **Limits and failure behavior.** Reuse the existing per-entry, manifest,
   entry-count, path, container, and total expanded limits. Add a bounded
   per-run pattern count only if the implementation needs one; the global
   entry limit is the backstop. Any write failure removes the spool and leaves
   the previous project untouched. The atomic-replace and save/load invariants
   are unchanged.

8. **Measurement.** Use `scripts/benchmark_project_io.py` to record open,
   select-one-run without patterns, and first-pattern-load peak RSS and wall
   time. The target is a material reduction from the current ~682 MB selected
   run; no number is promised before measurement.

## Alternatives considered

- **Keep patterns in the run JSON and parse lazily.** Python's standard JSON
  reader has no bounded object-level streaming API; a partial parser would be
  fragile and would not reduce the run entry size. Rejected.
- **Binary or sidecar pattern store.** Could be faster, but adds a new format,
  migration surface, and audit burden. Rejected for the MVP.
- **Bump the container version without reading version 1.** Simpler, but breaks
  project files created by shipped 0.17/0.18 builds. Rejected.
- **Extend container version 1 with optional pattern entries.** The current
  reader rejects unknown paths, and an optional layout would make "missing" and
  "not stored" ambiguous. A clear version boundary is safer. Rejected.
- **Lazy proxy inside `SimulationRun`.** Would make the domain model depend on
  storage and break immutability. Rejected; the accessor composes a display
  result instead.
- **Automatic pattern pruning.** A product decision, not a storage detail. Out
  of scope for PF3; the state model reserves `PRUNED` for it.

## Consequences

Positive:

- Opening and selecting a large run no longer pays for every pattern.
- Pattern availability is explicit; a missing pattern cannot silently become
  zero gain.
- Existing container version 1 projects remain readable.
- Copied pattern entries keep their exact bytes and hashes.

Costs and limitations:

- Two container layouts must be supported until version 1 files are re-saved.
- The manifest, reader, writer, session accessor, and four consumer families
  change across separate milestones.
- Pattern files add entries and manifest metadata, so very large histories can
  hit the entry-count limit sooner.
- The first pattern load has a visible latency; the UI must show a loading
  state and must not block the GUI thread.

## Implementation plan

- **PF3a:** this ADR.
- **PF3b:** container version 2 writer/reader, pattern entries and index,
  manifest validation, version 1 read compatibility, save/compact copying,
  corruption and limit tests. **Implemented 2026-12-09.**
- **PF3c:** application accessor, explicit state, per-run cache and release,
  version 1 parity behavior. **Implemented 2026-12-09.**
- **PF3d:** Pattern tab, 3D view, comparison, reports, and pattern-bearing CSV
  migration with parity tests. **Implemented 2026-12-09** for the shared
  Pattern/3D surface, worker-backed tab loading, and export-time hydration;
  comparison continues to use freshly simulated runs.
- **PF3e:** memory/wall-time benchmark, full gate, and QA closure.
  **Implemented and closed 2026-12-09.**

No solver, numerical, electromagnetic-model, or report-format change is part of
PF3.
