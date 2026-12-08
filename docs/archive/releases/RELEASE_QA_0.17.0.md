# AntennaDesk 0.17.0 release QA

- **Version:** `0.17.0`
- **Date prepared:** 2026-12-08
- **Tag:** `v0.17.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.17.0>
- **Workflow:** <https://github.com/fsclavo/antenna-desk/actions/runs/48140914418>
- **Status:** published 2026-12-08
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

## Publication verification (2026-12-08)

The tag workflow completed successfully and published **12 assets** (six
packages and six checksums). The workflow rebuilt the native artifacts; the
published checksums below are authoritative.

| Asset | SHA-256 |
|---|---|
| `antennadesk-0.17.0-py3-none-any.whl` | `53d6446ec772c8432b41fcc88c1bc5be5f8e8625fb1550f38291b1e926e0c888` |
| `antennadesk-0.17.0.tar.gz` | `4465e382d8527b1ad94dac24e909a121e81e71d671cca650196c34f48fdda543` |
| `AntennaDesk-0.17.0-x86_64.AppImage` | `3a1019e17d693b7c4e44ea8d4407da3f73180dc822a1fbd8f6e0837104266540` |
| `antennadesk_0.17.0_amd64.deb` | `a7846fec02ba08955b9d4dd70d68f6610aaeb1d6487b63a7e27428e314e8348e` |
| `AntennaDesk-0.17.0-windows-x86_64.zip` | `6182ec26d5e719e64d95c89621567a03ba142790a215b9a9c6d6374fe8fd8603` |
| `AntennaDesk-0.17.0-windows-x86_64-setup.exe` | `e8cbff8edeaa7dc428b0424f91ad939f4e0ec15c5ca94416b9d0e1cdfe4b7e37` |

- [x] Tag `v0.17.0` and run the release workflow.
- [x] Verify all six checksums and the GitHub release asset count.
- [x] Install the published wheel in a clean venv; it imports and reports
  `0.17.0`.
- [x] Published AppImage and extracted Debian launcher report `0.17.0`; both
  bundled workers report `MoMWire 0.102.0 accelerator: avx2`.
- [x] The published Windows zip contains `_internal/momwire/libomp140…dll` and
  `msvcp140…dll` beside the `.pyd` files, plus the worker and licenses.
- [x] The Windows tag job ran the frozen and installed smoke tests, including
  `--check-accelerator`, and the real two-worker pool test ran on Linux and
  Windows in the tag CI.
- Timing was not measured by the owner; no timing claim is made.

The locally built artifacts are pre-tag checks; the tag workflow rebuild is
authoritative.

## Tag CI (2026-12-08)

The tag CI run
[`48140914416`](https://github.com/fsclavo/antenna-desk/actions/runs/48140914416)
is green: Quality, Coverage, Python 3.11/3.12/3.13, MoMWire Linux/Windows
(including the real two-worker pool), solver integration, cross-engine, and
benchmarks.
