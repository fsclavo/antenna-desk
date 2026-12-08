# QA pass — parallel solver workers (PW1–PW5)

- **Date:** 2026-12-08
- **Scope:** parallel solver run contract, MoMWire resident pool, deterministic
  optimizer/band scheduler, engine-aware worker controls, benchmark/integration.
- **ADR:** [ADR-0064](../../ADR/0064-parallel-solver-runs.md)
- **Backlog:** [`AUTONOMOUS_BACKLOG.md`](../../AUTONOMOUS_BACKLOG.md)
  §Parallel solver workers
- **Status:** PW1–PW5 implemented and CI-verified; optional desktop timing
  remains.

## What was implemented

- `SolverCapabilities.max_parallel_runs` (1–8) and the optional
  `ConfigurableParallelism.set_parallel_workers()` seam.
- A bounded pool of resident `momwire-nec2c-bs2` processes with lazy start,
  warm reuse, crash replacement, per-worker stderr, close-all, and a
  one-thread-per-worker environment when N > 1.
- Optimizer and band-analysis configuration: clamp to the adapter ceiling,
  size the pool, reset to one worker after the operation.
- One generation-synchronous batch path for 1..N workers. A fixed seed and
  budget produce identical evaluations and best design.
- Feed wrappers delegate the budget and serialize only their reconstruction
  branch.
- Engine-aware worker controls in the family optimizer and band-analysis
  dialogs: clamp/default from the active solver, disable for a serial adapter,
  EN/ES tooltips and accessible descriptions.
- `scripts/benchmark_parallel_optimization.py` (report-only) and
  `tests/integration/simulation/test_momwire_worker_pool.py` (real worker,
  Linux and Windows).

## Validation

- Full suite: **5,235 passed, 1 skipped** (the Windows-only console-hiding
  check).
- `ruff check`, `ruff format --check`, `mypy`, and the UI `mypy` pass.
- Real MoMWire worker, seeded 18 m dipole optimizer:
  - 1 worker: 118 evaluations, best score 22.542917110258816, 1.088 s;
  - 2 workers: identical evaluations and best score, 1.287 s.
- The light test deck is startup-dominated; the pool is intended for heavy
  candidate sets. This is recorded, not hidden behind a speed claim.
- The real-worker integration test starts two workers, asserts both decks
  complete, and asserts `worker_count == 0` after `close()`.
- UI tests cover a serial solver (control disabled) and a two-worker ceiling
  (control clamped, tooltip names the limit).

## Limitations

- No wall-time CI gate; shared-runner timing is noisy.
- Feed-network reconstruction is serialized inside each wrapper.
- Per-worker memory is not yet auto-limited; the user-facing count remains the
  control.
- The real-worker pool test runs in both advisory MoMWire CI jobs. Run
  [`48133027036`](https://github.com/fsclavo/antenna-desk/actions/runs/48133027036)
  passed the Linux and Windows `Parallel worker pool` steps.
- MW3 remains waived; MoMWire stays experimental and no accuracy claim is made.
