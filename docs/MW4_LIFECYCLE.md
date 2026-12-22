# MoMWire process lifecycle and concurrency spike (MW4)

**Date:** 2026-12-07

**Status:** complete on Linux x86_64; Windows adapter/pool coverage added in
MW6/MW8 (see below)

**Script:** [`scripts/momwire_lifecycle_probe.py`](../scripts/momwire_lifecycle_probe.py)

**Related:** [`ADR-0063`](ADR/0063-solver-strategy-and-evidence.md), MW4 amendment;
[`SOLVER_CROSS_ENGINE.md`](SOLVER_CROSS_ENGINE.md)

This is a development-only spike. It does not add a production dependency, an
adapter, or a solver default. MoMWire 0.100.0 runs in the isolated Python 3.12
environment; the project environment only orchestrates and parses results.

## Designs compared

1. **Subprocess per run:** one `momwire-nec2c-bs2` process per deck, `EN` on
   stdin, process exits after the printout.
2. **Resident process per worker:** one `momwire-nec2c-bs2` process per worker,
   decks framed with `NX`, one pinned basis per process.
3. **In-process drop-in with a global lock:** the project process imports
   `run_deck`, configures one basis once, and serializes solves with a lock.
4. **Direct solver API:** parse the deck, call `build_solver(..., cancel=...)`,
   and time `compute_impedance()` with a `CancelToken`.

The probe uses a 20 m dipole with a 19×9 pattern for throughput, a 1000-segment
dipole without a pattern for timeout/cancel, and a thick 100-segment dipole
where `bs2` and `sg` differ by about 1.7 Ω for the mixed-basis race.

## Results

Linux x86_64, Python 3.12, MoMWire 0.100.0, `bs2`, isolated environment.

| Design | Startup | Per-deck median | Per-deck p95 | Correct |
|---|---:|---:|---:|---|
| Subprocess per run | included | 0.423 s | 0.430 s | 8/8 |
| Resident process per worker | 0.368 s | 0.004 s | 0.007 s | 8/8 |
| In-process, global lock, 4 threads | 0.345 s | 0.023 s | 0.030 s | 8/8 |
| Direct API, 1000-segment heavy deck | not measured | 0.380 s | — | 1/1 |

The resident process turns a 0.42 s per-deck startup into a one-time 0.37 s
cost, then solves the light deck in about 4–7 ms. A four-worker pool handled 16
decks in **0.627 s** wall time (per-deck median 0.0072 s, p95 0.0104 s) with no
wrong results. The in-process lock is fast on a single deck but serializes every
solve; four threads do not provide parallel throughput and a process crash takes
the application with it.

## Mixed-basis race

The in-process helper intentionally calls `configure_engine()` before every
deck, which violates MoMWire's one-invocation-per-process contract. Dedicated
runs reproduced the failure:

- **1 wrong / 320** tasks on the 100-segment thick dipole (124 s wall);
- **3 wrong / 640** tasks on the 200-segment thick dipole (586 s wall).

A wrong task returned the other basis exactly: for example, an `sg` task
returned `75.931 + 8.252j` (the `bs2` baseline) instead of
`77.666 + 8.904j`. The race is timing-dependent: the final orchestrated
320-task run returned 0/320, so the failure is not a deterministic count. The
structural hazard is real and is exactly why the ADR forbids mixed bases in one
process. The same 320-task run with the light 9-segment deck took 2.4 s; the
heavier deck and repeated `configure_engine()` calls empty the cross-deck cache
and throttle the workers.

## Cancellation, timeout, and crash recovery

- **Process timeout:** a 0.2 s timeout on the 1000-segment deck triggered, and
  killing the worker took **0.015 s**. The partial frame is discarded.
- **Crash recovery:** `SIGKILL` during a heavy solve took **0.015 s**; a new
  worker started in **0.411 s** and returned the correct result. The parent
  application stayed alive.
- **Direct API cancel:** `CancelToken.cancel()` after 50 ms aborted the solve in
  **0.293 s**. It works, but it is slower than process termination and depends
  on a private API.

## Windows behavior

The 2026-12-07 probe itself ran on Linux x86_64 only. The MW6/MW8 Windows CI
job subsequently exercised the shared `CREATE_NO_WINDOW` launch path, the
adapter smoke, the cross-engine matrix, and the parallel worker pool; the
0.16.2 owner check confirmed no console window appears with the frozen bundle,
and release smoke verifies the installed worker's `--check-accelerator`.
Timeout/crash-injection timing and process termination were measured on Linux
only and have not been repeated on Windows. MoMWire remains experimental with
no measured accuracy claim.

## Decision

Adopt **one resident MoMWire process per worker, with one pinned basis per
process** for any batch or optimizer path. Use the stock `momwire-nec2c-bs2`
daemon and its `NX` framing; do not reimplement the engine protocol. Terminate
the process for timeout/cancel and restart it after a crash. A pool of such
workers provides the parallel optimizer path.

Keep **subprocess per run** as the simple fallback for a single interactive run
and as the reference startup cost. Use the **in-process locked drop-in** only in
tests or short development probes; it is not a production lifecycle because it
serializes solves, cannot contain a crash, and exposes a process-global engine.
Reject the **direct solver API** for MW6: it is private, returns impedance
rather than the full NEC printout/pattern, and would couple the adapter to
MoMWire internals. Revisit it only if MoMWire publishes a stable public API.

## Reproduce

```bash
MOMWIRE_PYTHON=/path/to/momwire-env/bin/python \
  uv run python scripts/momwire_lifecycle_probe.py \
  --json-output /tmp/mw4.json
```

The probe skips cleanly when MoMWire is absent. It is not imported by
production code.
