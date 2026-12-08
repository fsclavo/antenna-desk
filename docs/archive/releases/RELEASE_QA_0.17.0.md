# AntennaDesk 0.17.0 release QA

- **Version:** `0.17.0`
- **Date prepared:** 2026-12-08
- **Tag:** `v0.17.0` (planned)
- **Status:** prepared; not yet tagged or published
- **Schema:** 77
- **Previous release:** `0.16.2` (2026-12-08)

## Scope

- **PW1–PW5 parallel solver workers:** `SolverCapabilities.max_parallel_runs`,
  the optional `ConfigurableParallelism` seam, a bounded MoMWire resident
  worker pool, deterministic 1..N optimizer evaluation, engine-aware worker
  controls, and a report-only benchmark.
- **MoMWire pool:** lazy start, warm reuse, crash replacement, one thread per
  worker when N > 1, close-all, and real-worker integration coverage on Linux
  and Windows.
- **Determinism:** the single- and multi-worker optimizer paths share the same
  generation-synchronous batch evaluation. A fixed seed and budget produce
  identical evaluations and best design at 1, 2, or 4 workers.
- **Feed wrappers:** delegate the worker budget; only their reconstruction
  branch is serialized.
- No schema, project-format, default-solver, numerical-reference, or report
  format change. `nec2c` remains the default; MoMWire remains experimental.

## Validation

- Full suite: **5,235 passed, 1 skipped** (the Windows-only console-hiding
  check).
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- Main CI run
  [`48133027036`](https://github.com/fsclavo/antenna-desk/actions/runs/48133027036)
  is fully green, including the Linux and Windows **Parallel worker pool**
  steps.
- Real MoMWire worker (seeded 18 m dipole optimizer):
  - 1 worker: 118 evaluations, best score `22.542917110258816`, 1.088 s;
  - 2 workers: identical evaluations and best score, 1.287 s;
  - 4 workers: identical evaluations and best score.
- The light test deck is startup-dominated; the benchmark is report-only and
  no wall-time CI gate was added.
- UI tests cover a serial solver (control disabled) and a two-worker ceiling
  (control clamped, tooltip names the limit).

## Limitations

- Feed-network reconstruction remains serialized inside each wrapper.
- Per-worker memory is not auto-limited; the user-facing worker count remains
  the control.
- Windows desktop timing is optional and not part of the automated gate.
- MW3 remains waived; MoMWire stays experimental and no accuracy claim is
  made.

## Local pre-tag packaging

- [x] `antennadesk-0.17.0-py3-none-any.whl`
  (`53d6446ec772c8432b41fcc88c1bc5be5f8e8625fb1550f38291b1e926e0c888`);
  clean-venv import reports `0.17.0`.
- [x] `antennadesk-0.17.0.tar.gz`
  (`d2f7e0c6c369c2c34660f52614f51ea16f8e50a6e1c21620ae98f7ef9abac757`).
- [x] `AntennaDesk-0.17.0-x86_64.AppImage`
  (`d5eb515e77ba3686a1cee925a0f3b0c13465706724e549d0086818c2f70c1c1e`);
  `--version` reports `0.17.0`; `--check-momwire` resolves the worker; the
  bundled worker reports `MoMWire 0.102.0 accelerator: avx2`; checksum
  verifies.
- [x] `antennadesk_0.17.0_amd64.deb`
  (`3ea3d8b7e1727f417db749a8048d996a4aeba719c0f371cfa49c85bade419b38`);
  extracted launcher reports `0.17.0`; `--check-momwire` resolves the worker;
  the bundled worker reports avx2; checksum verifies.
- [ ] Windows installer and portable zip: the tag workflow builds them and runs
  the frozen `--version`, `--check-solver`, `--check-momwire`, installed
  `--check-accelerator`, and install/uninstall smoke tests.

The locally built artifacts are pre-tag checks; the tag workflow rebuilds the
native packages and its checksums are authoritative.

## Publication checklist (pending)

- [ ] Tag `v0.17.0` and run the release workflow.
- [ ] Verify the six published checksums and the release asset count.
- [ ] Run the published Windows installer/portable zip smoke tests.
