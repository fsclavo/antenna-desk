# ADR-0064 — Parallel solver runs and resident worker pools

- **Status:** Accepted
- **Date:** 2026-12-08
- **Deciders:** Fernando Sclavo, development
- **Phase:** PW1–PW5 (parallel solver execution track)
- **Related:** [ADR-0053](0053-qt-worker-task-lifecycle.md),
  [ADR-0063](0063-solver-strategy-and-evidence.md),
  [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §Parallel solver workers

## Context

The family optimizer and band analysis already accept a `parallel_workers`
setting. `OptimizeAntenna` and `AnalyzeBands` batch independent evaluations in
a `ThreadPoolExecutor`, and the results are collected in submission order. The
worker count is validated in the 1–8 range and the UI exposes 1–4, defaulting
to `min(4, CPU−1)`.

The scheduler was not effective for every adapter:

- `Nec2cSolver` is stateless per run and can launch independent processes.
- `MoMWireSolver` owns one resident `momwire-nec2c-bs2` process behind one
  `threading.Lock`, so concurrent calls queue. The optimizer's worker control
  could not produce parallel MoMWire solves. MW4 measured four workers handling
  16 light decks in 0.63 s, but MW6 shipped one worker.
- `HybridFeedSolver` and `WilkinsonFeedSolver` keep reconstruction buffers in
  instance attributes. They are safe for delegated runs but not for concurrent
  feed-network runs.

A worker count therefore needs an explicit contract: what it means, what an
adapter can actually support, how a resident pool is sized, and how the
application returns to a single-run default after a batch.

## Decision

### 1. Meaning and ownership

`parallel_workers` means **simultaneous independent solver runs**. It is not a
CPU count, a thread count, or an OpenMP setting. The application scheduler owns
the run budget; adapters own their processes and internal threads.

The public range stays 1–8 internally and 1–4 in the UI. The UI default remains
`min(4, CPU−1)`. No unbounded worker creation.

### 2. Capability and configuration

`SolverCapabilities.max_parallel_runs` reports the adapter's supported ceiling
(default 1 for adapters with shared mutable state). `nec2c` reports 8.

An adapter that can size a resident pool implements the optional
`ConfigurableParallelism.set_parallel_workers(count) -> int`. It returns the
effective count. The scheduler:

1. clamps the request to the adapter ceiling;
2. calls `set_parallel_workers(effective)` when available;
3. creates the executor only when the effective count is greater than one;
4. resets the adapter to one worker after the operation.

The optional control keeps `AntennaSolver.run` unchanged and avoids forcing
every test fake to implement another method.

### 3. MoMWire resident pool

`MoMWireSolver` owns a bounded pool of resident `momwire-nec2c-bs2` processes:

- lazy start up to the configured current size; warm reuse after the first
  deck; one deck per worker at a time;
- default current size 1; supported ceiling 8; the app constructs it with
  supported 8 and current 1;
- a dead or crashed worker is discarded on release and replaced on the next
  checkout;
- `close()` closes every worker, wakes queued callers, and waits for in-flight
  runs for a bounded time;
- the pinned `bs2` basis, `NX` framing, parser, normalizer, and timeout
  semantics are unchanged.

For N > 1, each worker starts with `MOMWIRE_THREADS=1`,
`OMP_NUM_THREADS=1`, and `OPENBLAS_NUM_THREADS=1` so independent runs do not
each start a full thread pool. A single worker keeps the deck-sized thread
rule. On Windows, every worker is started with the shared
`creation_flags()` and remains console-hidden.

### 4. Feed-network wrappers

`HybridFeedSolver` and `WilkinsonFeedSolver` delegate `capabilities()` and
`set_parallel_workers()` to the base solver. Delegated runs (no matching feed
network) may overlap. A feed-network run takes a wrapper-level lock because its
reconstruction buffers are per-run instance state. This keeps the wrappers
correct without forcing every normal optimization through a single worker.

Moving the buffers into a run-local context and removing the lock is a
possible follow-up; it is not required for the first implementation.

### 5. Determinism, cancellation, and failure isolation

- The scheduler submits independent candidates/bands and collects results in
  submission order. Candidate indices, optimizer cache keys, seed merging,
  Pareto order, and progress order do not depend on N.
- A shared `CancelToken` stops new submissions; queued futures are cancelled;
  in-flight runs observe the token and their workers/processes are terminated.
  A partial batch never promotes a result to best.
- One failed candidate or worker becomes a structured error/diagnostic; the
  other candidates continue. A resident pool replaces a dead worker.
- The application uses threads plus adapter-owned processes, not a
  `ProcessPoolExecutor` over domain models. Nothing pickles the domain model,
  the project, or Qt objects.

### 6. Thread, memory, and lifecycle limits

- The per-worker thread budget above is the first policy. A future benchmark
  may divide cores differently, but no worker may silently start a full pool
  while N > 1.
- Memory is a visible constraint: each resident worker imports NumPy/SciPy.
  The application exposes a bounded count and a warning; it does not scale
  workers by CPU alone.
- Shutdown is bounded. `TaskRunner` still owns the Qt thread; the adapter owns
  its processes; `close()` is idempotent.

## Rejected alternatives

- **One process relying on OpenMP threads only.** It does not parallelize
  independent optimizer candidates, and the observed Windows run used one
  core.
- **A generic `ProcessPoolExecutor` over `SimulationSpec`/parameters.** It
  would require pickling domain objects, duplicate solver lifecycle, and make
  Qt/worker cancellation harder.
- **Unbounded lazy workers.** Memory, startup cost, and Windows process
  management need a hard ceiling.
- **Silently accepting a worker count the adapter ignores.** The user must see
  the effective parallelism or an explicit clamp once the UI work lands.
- **Parallel feed-network reconstruction without isolation.** The shared
  buffers make that incorrect; the wrapper lock is the conservative first
  step.

## Consequences

- MoMWire optimization can use multiple resident workers without changing the
  solver's numerical path or the default solver.
- `nec2c` and MoMWire now share the same scheduler semantics and a queryable
  ceiling.
- Single simulations keep the deck-sized thread rule; batch runs use one
  thread per worker and reset to the single-run default afterward.
- Feed-network runs may remain serial at the wrapper level until their buffers
  are made run-local; normal families gain parallelism.
- No schema, project format, report format, numerical reference, or default
  solver changes.
