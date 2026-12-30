# Test duration and flaky ledger

This document records how AntennaDesk tracks slow tests and flaky-test
candidates. It complements [`QUALITY_GATES.md`](QUALITY_GATES.md), which owns
the required gates, timeouts, coverage floors, and CI layout.

## Purpose

- Make the slowest tests visible before they turn into CI timeouts.
- Compare outcomes across repeated runs instead of hiding flakiness with
  silent retries.
- Keep any quarantine explicit, bounded, and reversible; never use a
  quarantine to reduce platform coverage.

## Generating a ledger

Run pytest with JUnit XML output, then convert one or more runs into Markdown:

```bash
NEC2C=/path/to/nec2c ANTENNADESK_REQUIRE_SOLVER=1 \
  uv run pytest -q --junitxml=junit.xml
uv run python scripts/test_ledger.py junit.xml --top 20 --out test-ledger.md
```

Compare repeated runs to surface tests that both pass and fail/error across
runs:

```bash
uv run python scripts/test_ledger.py run-1.xml run-2.xml --top 20 --out test-ledger.md
```

The script writes a deterministic Markdown report with:

- per-source case, pass/fail/error/skip counts, and suite duration;
- the slowest tests by maximum and mean duration;
- flaky candidates (same test has both passing and failure/error outcomes
  across supplied runs).

The coverage CI job runs the full gate with `--junitxml=junit.xml` and
uploads `junit.xml` plus `test-ledger.md` as the `test-ledger` artifact when
the file exists. The report is advisory and never replaces the coverage gate.

## Baseline snapshot (2026-12-30)

Local full solver-required gate: **7,358 passed, 1 skipped** in **29:31**
(1,771.23 s wall time in `junit.xml`); 246 solver-marked tests; all 63 coverage
floors passed; total coverage 93.06% (domain 94.46%, reporting 95.95%, UI
92.19%, main_window 100.00%). A single run has no flaky candidates by
construction; compare repeated runs before declaring long-term stability.
Top 10 slowest tests from that run:

| Test | Max (s) |
|---|---:|
| `tests.integration.simulation.test_nec2c_patterns::test_g5rv_dense_sweep_uses_pattern_snapshots` | 12.81 |
| `tests.integration.simulation.test_nec2c_patterns::test_g5rv_default_budgeted_pattern_completes` | 12.02 |
| `tests.integration.simulation.test_yagi_gamma_optimizer::test_yagi_gamma_optimizer_is_deterministic_on_real_momwire` | 6.78 |
| `tests.integration.simulation.test_optimizer_families::test_high_frequency_yagi_optimizer_runs_against_nec2c[2.4GHz-32el]` | 4.75 |
| `tests.integration.simulation.test_optimizer_families::test_eggbeater_optimizer_smoke_with_nec2c` | 3.85 |
| `tests.ui.test_simulation_results_workflow::test_simulation_finished_adds_pending_diagnostic_and_handles_missing_ids` | 3.83 |
| `tests.ui.test_simulation_results_workflow::test_band_analysis_finished_skips_incomplete_band_and_records_completed` | 3.74 |
| `tests.ui.test_recovery_flow::test_autosave_writes_a_recovery_and_restores_the_project` | 3.66 |
| `tests.ui.test_simulation_spec_workflow::test_fit_spec_and_band_specs_guard_paths` | 3.58 |
| `tests.ui.test_simulation_spec_workflow::test_apply_sweep_override_rejects_invalid_range` | 3.46 |

Timing varies by machine and load; use the ordering and relative magnitude as
the signal, not the absolute seconds.

## Flaky-test policy

1. A flaky candidate is a test that both passes and fails/errors across
   repeated runs without a source change. Investigate the cause; do not add
   automatic retries or fixed sleeps to make it disappear.
2. UI tests wait on Qt signals, a condition helper, or a bounded timer-backed
   modal interaction. They must not synchronize with arbitrary sleeps.
3. A temporary exclusion requires an explicit recorded reason, owner, and
   expiration/review point. It must keep equivalent behavior covered wherever
   possible and must not weaken a required platform matrix.
4. The only current platform skip is the Windows-only console-hiding check in
   `tests/unit/simulation/test_nec2c_process_wait.py`, which runs on Windows.
   The historical Windows recovery-flow flake and lazy-compaction quarantine
   are resolved and documented in `QUALITY_GATES.md`.
5. Keep the bounded CI batches in `QUALITY_GATES.md` intact; isolate heavy UI
   files or batches instead of hiding failing tests.

## Duration review

- Review the top 20 slowest tests when a new release baseline is recorded or
  when a CI job approaches its timeout.
- Prefer fixing event-loop blocking, repeated Qt construction, or solver
  startup waste over raising timeouts.
- Mark tests that routinely exceed a few seconds as `slow` when they belong in
  the fast lane; keep the fast lane limited to deterministic unit tests.
- Record the full-gate wall time in the `docs/STATUS.md` Last QA line. The
  2026-12-30 baseline is 7,358 passed, 1 skipped in 29:31 (1,771.23 s) locally,
  with 246 solver-marked tests; compare new runs against that total and the
  CI timeout guardrails, not against noisy single-test timings.
