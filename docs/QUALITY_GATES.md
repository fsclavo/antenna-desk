# Quality gates

**Updated:** 2026-12-22
**Scope:** source of truth for required CI checks, advisory jobs, timeouts,
the local gate, skip policy, coverage floors, and the release preflight.
Product scope lives in [`ROADMAP.md`](ROADMAP.md); execution status lives in
[`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md).

## Required checks

`.github/required_checks.json` is the single list of required check names.
The `main` branch protection rule requires a pull request before merging (zero
approvals), requires these status checks, forbids force pushes and deletions,
and keeps `enforce_admins: false` so the repository owner can make an explicit
override. Release tags matching `refs/tags/v*` are protected by the
`Protect release tags` repository ruleset (deletion, non-fast-forward, and tag
update blocked, with the repository owner as the explicit bypass actor).

| Required check | Workflow job | Protects |
|---|---|---|
| Quality (Linux, Python 3.12) | `quality` | lint, type checks, fast lane, UI batches |
| Tests (ubuntu-latest, Python 3.11) | `tests` matrix | Linux Python 3.11 |
| Tests (ubuntu-latest, Python 3.12) | `tests` matrix | Linux Python 3.12 |
| Tests (ubuntu-latest, Python 3.13) | `tests` matrix | Linux Python 3.13 |
| Tests (windows-latest, Python 3.12) | `tests` matrix | Windows 3.12 |
| Tests (windows-latest, Python 3.13) | `tests` matrix | Windows 3.13 |
| Tests (windows-latest, Python 3.11, non-UI) | `tests-windows-311-non-ui` | Windows 3.11 non-UI policy |
| Coverage (Linux, with solver) | `coverage` | branch coverage gate and solver run |
| Solver integration (Linux) | `solver-linux` | real `nec2c` on Linux |
| Solver integration (Windows) | `solver-windows` | real `nec2c` on Windows |

The meta-guard in `tests/unit/test_quality_gates.py` derives the CI check names
from `.github/workflows/ci.yml` and fails when the manifest, workflow job
names, or this document drift.

### Solver-required gate

`ANTENNADESK_REQUIRE_SOLVER=1` makes solver trust explicit:

- a genuinely unset `NEC2C` outside the flag skips solver tests with the visible
  reason `NEC2C is not set; point it at a real nec2c executable to run solver
  tests`;
- a defined-but-invalid `NEC2C` fails the session as a solver-gate
  configuration error, never a skip;
- under the flag, any solver-marked test that is deselected or skipped fails
  the run (including `-m "not solver"`, `-k`, or a zero-solver selection).

The Coverage (Linux, with solver) job and both Solver integration jobs set the
flag. The release preflight verifies that the flag remains configured in CI and
that the required solver/coverage checks are still in the manifest.

### Advisory and non-required jobs

- **Benchmarks (report only)** — performance data only; never blocks a merge.
- **Cross-engine (Linux, nec2++)** — cross-engine verification, not in the
  required release preflight.
- **MoMWire experimental (Linux)** and **MoMWire experimental (Windows)** —
  optional experimental solver, kept advisory with job-level
  `continue-on-error: true` until a promotion decision.
- **Mutation (Linux, mutmut)** — weekly trend/gate signal outside the
  pull-request gate. QG2 disabled pytest-qt for the domain-only selection,
  copies the whole package with `also_copy = ["src/antennadesk"]`, removed
  `continue-on-error` and `|| true`, and runs
  `scripts/check_mutation_results.py` so the job fails on an empty, malformed,
  `not checked`, zero-killed, or stale-allowlist artifact. Three consecutive
  repaired CI runs (`49386926880`, `49386939731`, `49386952314`) scored
  523/429/94 with 0 `not checked` and byte-identical artifacts. The job now
  enforces a 100% behavioral mutation-score floor after excluding the 94
  documented non-behavioral survivors listed in
  `scripts/mutation_excluded_mutants.txt`; QA3 is closed. A 2026-12-21
  refresh after CW4–CW6 added `DesignIntent` fields updated the allowlist to
  109 documented non-behavioral survivors (104 message/name/typing-only, 2
  equivalent, 3 defensive guards) with a 562/453/109 baseline, 0 `not
  checked`, and a 100.00% behavioral score; the validator also rejects
  allowlist entries that are not `survived` in the artifact.

No other job may use `continue-on-error`; the meta-guard enforces this exact
allowlist. The Package workflow builds and smoke-tests wheel/sdist artifacts
but is not part of the branch-protection required-check list.

## Release preflight

`.github/workflows/release.yml` starts with a `release-preflight` job on
`v*` tags. It resolves the tag commit with `git rev-list -n 1 "$GITHUB_REF"`,
then runs `scripts/check_required_checks.py` with the token's `checks: read`
permission. The script reads `.github/required_checks.json`, polls the check
runs for that commit (up to 40 minutes, every 30 seconds), fails fast on a
failed check, and fails if any required check is still pending or missing when
the wait expires. The `Publish GitHub release` job depends on
`release-preflight` together with the wheel, Linux package, and Windows bundle
jobs, so a red, pending, or missing required check can never publish a tag.
Tests must not bypass this preflight for a normal release.

## Timeouts and quarantine

- `pytest-timeout` 2.4.0 (MIT) is a dev-only dependency.
- `[tool.pytest.ini_options]` sets `timeout = 120`,
  `timeout_method = "thread"`, and `faulthandler_timeout = 90`. A hung test
  fails in bounded time and prints a Python stack.
- `tests/conftest.py` adds explicit per-test overrides for marked tests:
  solver tests get 300 seconds and UI tests get 180 seconds. An explicit
  `@pytest.mark.timeout(...)` on a test still wins.
- The shell `timeout` wrappers in CI remain the process-level backstop; do not
  remove them.
- `tests/ui/test_recovery_flow.py` runs in its own 180 s UI batch and is
  excluded from the general UI batch, because it builds several main windows
  and modal prompts and hit a Windows 3.12 offscreen stall during the 0.28.0
  release-preparation CI. Each `tests/ui/test_main_window_*.py` file also runs
  in its own 180 s process, and the remaining general UI files run in batches
  of at most 8 files per 240 s process. This keeps accumulated Qt offscreen
  state bounded so one stall cannot hide or block hundreds of unrelated UI
  tests. The meta-guard in `tests/unit/test_quality_gates.py` keeps these
  bounded batches isolated while still running every test on every platform.
  The recovery-flow tests wait for the complete recovery payload and metadata
  plus a joined background autosave writer before constructing another
  `MainWindow` or tearing down; the 0.28.0/0.28.1 Windows offscreen stalls
  happened while that writer was still active during Qt widget construction.
- `tests/ui/test_main_window_project.py::test_compaction_with_a_lazy_session_does_not_materialize`
  runs on every platform with an explicit 60 s per-test timeout. Issue #11
  removed the Windows quarantine; the smaller
  `test_lazy_compaction_parity_without_project_io_workers` remains as direct
  lazy-session compaction/retained-run coverage without project-I/O workers.
  Do not hide the rest of the Windows UI suite.

## Duration and flaky ledger

The full coverage job writes `junit.xml` and generates a Markdown
`test-ledger.md` with `scripts/test_ledger.py`; both files are uploaded as the
`test-ledger` artifact. The script summarizes suite counts/duration, the
slowest tests, and flaky candidates when given multiple runs. See
[`TEST_LEDGER.md`](TEST_LEDGER.md) for the generation commands, flaky-test
policy, quarantine rules, and duration review guidance. The ledger is
advisory and never replaces the required checks or coverage floors.

## Coverage gate

Coverage is measured with `branch = true` (`--cov-branch`) and judged on the
combined line+branch percentage with `--precision=2`. Floors live in
`scripts/check_coverage_gates.py` and are one point below the measured
baseline on the implementing commit; they ratchet up only with an explicit
owner decision recorded in the backlog. The persistence floor never returns
below 93.00; QG1 added the missing validator/error-path tests and raised the
floor to 94.50. `coverage.xml` is uploaded with `if: always()` even when the
gate fails.

```bash
uv run coverage report --format=total --precision=2 --fail-under=88.50
```

| Scope | Include | Floor |
|---|---|---|
| total | all source (combined line+branch) | 88.50 |
| domain | `src/antennadesk/domain/*` | 90.50 |
| simulation | `src/antennadesk/simulation/*` | 89.60 |
| persistence | `src/antennadesk/persistence/*` | 94.50 |
| application | `src/antennadesk/application/*` | 90.60 |
| importers | `src/antennadesk/importers/*` | 91.60 |
| reporting | `src/antennadesk/reporting/*` | 93.90 |
| ui | `src/antennadesk/ui/*` | 86.70 |
| critical main_window.py | `src/antennadesk/ui/main_window.py` | 76.20 |
| critical container.py | `src/antennadesk/persistence/container.py` | 90.80 |
| critical domain/design/comparison.py | `src/antennadesk/domain/design/comparison.py` | 96.20 |
| critical domain/antennas/dimensions.py | `src/antennadesk/domain/antennas/dimensions.py` | 99.00 |
| critical domain/antennas/feed_connection.py | `src/antennadesk/domain/antennas/feed_connection.py` | 99.00 |
| critical domain/design/evidence_claims.py | `src/antennadesk/domain/design/evidence_claims.py` | 99.00 |
| critical reporting/html_report.py | `src/antennadesk/reporting/html_report.py` | 99.00 |
| critical ui/geometry/dxf_export.py | `src/antennadesk/ui/geometry/dxf_export.py` | 99.00 |
| critical domain/antennas/inverted_l.py | `src/antennadesk/domain/antennas/inverted_l.py` | 91.00 |
| critical domain/antennas/two_port.py | `src/antennadesk/domain/antennas/two_port.py` | 92.10 |
| critical domain/optimization/constraints.py | `src/antennadesk/domain/optimization/constraints.py` | 99.00 |
| critical domain/simulation/run.py | `src/antennadesk/domain/simulation/run.py` | 99.00 |
| critical domain/design/yagi_reference.py | `src/antennadesk/domain/design/yagi_reference.py` | 99.00 |
| critical reporting/localization.py | `src/antennadesk/reporting/localization.py` | 99.00 |
| critical ui/dialogs/ocfd_dialog.py | `src/antennadesk/ui/dialogs/ocfd_dialog.py` | 99.00 |
| critical ui/recent_actions.py | `src/antennadesk/ui/recent_actions.py` | 99.00 |
| critical domain/optimization/descriptor.py | `src/antennadesk/domain/optimization/descriptor.py` | 99.00 |
| critical domain/optimization/multi_variable.py | `src/antennadesk/domain/optimization/multi_variable.py` | 97.80 |
| critical application/feed_network_y.py | `src/antennadesk/application/feed_network_y.py` | 94.30 |
| critical application/use_cases/optimize_dipole_length.py | `src/antennadesk/application/use_cases/optimize_dipole_length.py` | 99.00 |
| critical domain/optimization/length.py | `src/antennadesk/domain/optimization/length.py` | 96.90 |
| critical domain/antennas/feed.py | `src/antennadesk/domain/antennas/feed.py` | 99.00 |
| critical domain/antennas/feed_network.py | `src/antennadesk/domain/antennas/feed_network.py` | 98.80 |
| critical domain/design/sweep.py | `src/antennadesk/domain/design/sweep.py` | 97.70 |
| critical domain/design/tuner.py | `src/antennadesk/domain/design/tuner.py` | 99.00 |
| critical domain/simulation/band_result.py | `src/antennadesk/domain/simulation/band_result.py` | 99.00 |
| critical domain/simulation/budget.py | `src/antennadesk/domain/simulation/budget.py` | 99.00 |
| critical reporting/terminated_loop_reporting.py | `src/antennadesk/reporting/terminated_loop_reporting.py` | 99.00 |
| critical ui/construction_package.py | `src/antennadesk/ui/construction_package.py` | 99.00 |
| critical ui/app.py | `src/antennadesk/ui/app.py` | 99.00 |
| critical ui/exporters.py | `src/antennadesk/ui/exporters.py` | 99.00 |
| critical ui/dialogs/construction_dialog.py | `src/antennadesk/ui/dialogs/construction_dialog.py` | 99.00 |
| critical ui/dialogs/flower_pot_dialog.py | `src/antennadesk/ui/dialogs/flower_pot_dialog.py` | 99.00 |
| critical ui/dialogs/endfed_dialog.py | `src/antennadesk/ui/dialogs/endfed_dialog.py` | 99.00 |
| critical workers/comparison_worker.py | `src/antennadesk/ui/workers/comparison_worker.py` | 99.00 |
| critical workers/convergence_worker.py | `src/antennadesk/ui/workers/convergence_worker.py` | 99.00 |
| critical workers/element_optimization_worker.py | `src/antennadesk/ui/workers/element_optimization_worker.py` | 95.80 |
| critical workers/family_optimization_worker.py | `src/antennadesk/ui/workers/family_optimization_worker.py` | 95.80 |
| critical workers/optimization_worker.py | `src/antennadesk/ui/workers/optimization_worker.py` | 95.80 |
| critical workers/parameter_sweep_worker.py | `src/antennadesk/ui/workers/parameter_sweep_worker.py` | 95.80 |
| critical workers/pattern_load_worker.py | `src/antennadesk/ui/workers/pattern_load_worker.py` | 99.00 |
| critical workers/project_bundle_worker.py | `src/antennadesk/ui/workers/project_bundle_worker.py` | 99.00 |
| critical workers/project_read_worker.py | `src/antennadesk/ui/workers/project_read_worker.py` | 99.00 |
| critical workers/project_write_worker.py | `src/antennadesk/ui/workers/project_write_worker.py` | 99.00 |
| critical workers/recovery_write_worker.py | `src/antennadesk/ui/workers/recovery_write_worker.py` | 71.70 |
| critical workers/robustness_worker.py | `src/antennadesk/ui/workers/robustness_worker.py` | 95.80 |
| critical workers/save_project_worker.py | `src/antennadesk/ui/workers/save_project_worker.py` | 91.30 |
| critical workers/synthesis_worker.py | `src/antennadesk/ui/workers/synthesis_worker.py` | 95.80 |
| critical workers/task_runner.py | `src/antennadesk/ui/workers/task_runner.py` | 89.30 |
| critical workers/tuning_worker.py | `src/antennadesk/ui/workers/tuning_worker.py` | 95.80 |
| critical workers/band_analysis_worker.py | `src/antennadesk/ui/workers/band_analysis_worker.py` | 99.00 |
| critical workers/endfed_convergence_worker.py | `src/antennadesk/ui/workers/endfed_convergence_worker.py` | 99.00 |
| critical workers/open_project_worker.py | `src/antennadesk/ui/workers/open_project_worker.py` | 99.00 |
| critical workers/simulation_worker.py | `src/antennadesk/ui/workers/simulation_worker.py` | 99.00 |
| critical workers/__init__.py | `src/antennadesk/ui/workers/__init__.py` | 99.00 |

`tests/unit/test_quality_gates.py` also runs a synthetic branch-coverage
fixture that proves a 0.1-point regression fails at precision 2 while the same
data rounded to integer precision would pass.

The 2026-12-22 audit raised the nine worker floors covered by new direct
worker/entrypoint tests from 53.50–67.40 to 95.80–99.00 with owner approval
(measured 96.88–100.00%); the script and this table stay synchronized. The
same date's UI/export pass added 99.00 floors for `ui/app.py`,
`ui/exporters.py`, `ui/dialogs/construction_dialog.py`,
`ui/dialogs/flower_pot_dialog.py`, and `ui/dialogs/endfed_dialog.py` (all
measured 100.00% with the new direct tests). A domain/reporting/DXF pass then
added floors for `domain/design/comparison.py` (96.20; measured 97.24%),
`domain/antennas/dimensions.py`, `domain/antennas/feed_connection.py`,
`domain/design/evidence_claims.py`, `reporting/html_report.py`, and
`ui/geometry/dxf_export.py` (all 99.00; measured 100.00%). A residual coverage
pass added floors for `ui/dialogs/ocfd_dialog.py`, `ui/recent_actions.py`,
`domain/optimization/constraints.py`, `domain/simulation/run.py`,
`domain/design/yagi_reference.py`, and `reporting/localization.py` (all 99.00;
measured 100.00%), plus `domain/antennas/inverted_l.py` (91.00; measured
92.00%) and `domain/antennas/two_port.py` (92.10; measured 93.18%). An
optimizer-core pass added 99.00 floors for
`domain/optimization/descriptor.py` and
`application/use_cases/optimize_dipole_length.py` (both 100.00%), 97.80 for
`domain/optimization/multi_variable.py` (measured 98.88%), and 94.30 for
`application/feed_network_y.py` (measured 95.35%). A length-optimizer pass added
96.90 for `domain/optimization/length.py` (measured 97.98%). An RF-domain
coverage pass added 98.80 for `domain/antennas/feed_network.py` (measured
99.86%), 97.70 for `domain/design/sweep.py` (measured 98.74%), and 99.00 floors
for `domain/antennas/feed.py`, `domain/design/tuner.py`,
`domain/simulation/band_result.py`, `domain/simulation/budget.py`,
`reporting/terminated_loop_reporting.py`, and `ui/construction_package.py` (all
measured 100.00%).

## Local gate

Run before declaring a task complete:

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run mypy --config-file mypy_ui.ini
NEC2C=/path/to/nec2c ANTENNADESK_REQUIRE_SOLVER=1 uv run pytest
```

The full local gate also runs the branch-coverage suite and the floors:

```bash
NEC2C=/path/to/nec2c ANTENNADESK_REQUIRE_SOLVER=1 uv run pytest -q \
  --cov=antennadesk --cov-branch --cov-report=term-missing --cov-report=xml
uv run python scripts/check_coverage_gates.py
```

The solver requirement is explicit: a real `NEC2C` path must be provided and
the flag makes a skipped or deselected solver-marked test fail the gate.

## Skip policy

- Solver-marked tests skip only when `NEC2C` is genuinely unset and
  `ANTENNADESK_REQUIRE_SOLVER` is not set. A defined-but-invalid path is a
  session error, not a skip. The local gate and the solver/coverage CI jobs set
  the require flag, which turns deselected or skipped solver tests into a
  failure (see §Solver-required gate).
- The Windows-only console-hiding check keeps its explicit skip reason; the
  Windows 3.11 job runs non-UI coverage by documented policy.
- Platform-specific skips must state a reason. The lazy-compaction regression
  runs on every platform with a 60 s timeout, and the historical Windows UI
  quarantine (issue #11) is closed. Do not add broad platform skips or hide an
  entire required suite.
- Do not use `continue-on-error` to hide a required job; only the advisory
  allowlist above is permitted.
