# AntennaDesk 0.16.2 release QA

- **Version:** `0.16.2`
- **Date prepared:** 2026-12-08
- **Tag:** `v0.16.2`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.16.2>
- **Workflow:** <https://github.com/fsclavo/antenna-desk/actions/runs/48098759813>
- **Status:** published 2026-12-08
- **Schema:** 77
- **Previous release:** `0.16.1` (2026-12-08)

## Scope

- **Windows MoMWire accelerator fix:** the frozen worker was falling back to
  MoMWire's pure-Python path because the vendored `libomp140`/`msvcp140` DLLs
  were only in `_internal/momwire.libs`. The bundle now also places them beside
  the `.pyd` files, where the Windows loader looks first.
- **Packaging gate:** the worker exposes `--check-accelerator`; the Linux and
  Windows bundle builds and the installed-Windows smoke test fail if
  `momwire.accelerator_variant` is `None`.
- No schema, project-format, default-solver, or Linux bundle-content change.
  `nec2c` remains the default; MoMWire remains experimental.

## Validation

- **Packaging workflow
  [`48088263776`](https://github.com/fsclavo/antenna-desk/actions/runs/48088263776)
  (workflow_dispatch, no publication) is green:** wheel/sdist, Linux packages,
  and the Windows bundle/installer all built and smoke-tested.
- Main CI run
  [`48095044294`](https://github.com/fsclavo/antenna-desk/actions/runs/48095044294)
  is green. An earlier run hit the coverage job's 20-minute job timeout during a
  slow runner setup; the job now has a 30-minute budget and completed in 12m6s.
- Windows frozen worker: **`MoMWire 0.102.0 accelerator: avx2`**; the
  pure-Python fallback warning is gone.
- Windows installed worker (`Program Files\AntennaDesk`):
  `--check-accelerator` passed.
- Linux AppImage and Debian frozen workers: **`MoMWire 0.102.0 accelerator:
  avx2`**.
- Local Linux bundle build: `--check-accelerator` passed; adapter smoke
  passed with `Z = 68.544 − 30.450j`.
- The Windows dispatch artifact's portable zip contains
  `_internal/momwire/libomp140…dll` and `msvcp140…dll` beside the `.pyd` files
  (in addition to `_internal/momwire.libs`).
- Local full suite: **5,211 passed, 1 skipped** (the Windows-only
  console-hiding check).
- Local checks: `uv run ruff check .`, `uv run ruff format --check .`,
  `uv run mypy`, and `uv run mypy --config-file mypy_ui.ini` pass.

## Expected effect

The accelerator removes the pure-Python penalty; MoMWire's compiled kernels
are the intended fast path. A single frequency solve still runs in one worker
process and is not parallelized across cores; optimization calls are serial
within that worker. The fix does not change answers, schema, or the default
solver.

## Publication verification (2026-12-08)

The tag workflow completed successfully and published **12 assets** (six
packages and six checksums). The workflow rebuilt the native artifacts; the
published checksums below are authoritative.

| Asset | SHA-256 |
|---|---|
| `antennadesk-0.16.2-py3-none-any.whl` | `c06aeed0f93dc74af116c27a3001ae7bf382c4dfdbcde174ac9381508f7f6528` |
| `antennadesk-0.16.2.tar.gz` | `b834e7f56db34e394ef59f0b6fcd2ba9746133df45903a928b9e9f2b89e96a7c` |
| `AntennaDesk-0.16.2-x86_64.AppImage` | `e7dfe772fe6ebcb8f3548ba14d33cf77c6bcfd59c34e06cd7161d13eed3a1f37` |
| `antennadesk_0.16.2_amd64.deb` | `5169454840dfeea5698f634c96ed2f5b75d69fbc0ebcad09ed0f57d060172477` |
| `AntennaDesk-0.16.2-windows-x86_64.zip` | `6db69ceb4749177e664880126ff4a1d319d92472e4ac069a1d2fea3590be573a` |
| `AntennaDesk-0.16.2-windows-x86_64-setup.exe` | `8a07f50c6ba0a8f106bfedf2905dae638782556d9fd53c8ece53097b1cad43b6` |

- [x] Tag `v0.16.2` and run the release workflow.
- [x] Verify all six checksums and the GitHub release asset count.
- [x] Install the published wheel in a clean venv; it imports and reports
  `0.16.2`.
- [x] Run the published AppImage and extracted Debian launcher: both report
  `0.16.2`; their bundled workers report `MoMWire 0.102.0 accelerator: avx2`
  (`--check-accelerator`).
- [x] Inspect the published Windows zip: `_internal/momwire/` contains the
  `libomp140` and `msvcp140` DLLs beside the `.pyd` files, plus the worker and
  the MoMWire/SciPy licenses.
- [x] The Windows tag job ran the frozen `--version`, `--check-solver`, and
  `--check-momwire` smoke tests, the installed worker's
  `--check-accelerator`, and the installer install/uninstall test.
- [x] Windows desktop functional check: the user confirmed on 2026-12-08 that
  the published 0.16.2 build works correctly with MoMWire.
- [ ] Optional: record timing numbers for a representative solve/optimization
  and confirm the console-hidden worker behavior visually.

The locally built artifacts are pre-tag checks; the workflow rebuild is
authoritative.

## Tag CI (2026-12-08)

The tag CI run
[`48098759551`](https://github.com/fsclavo/antenna-desk/actions/runs/48098759551)
is green: Quality, Coverage, Python 3.11/3.12/3.13, MoMWire Linux/Windows,
solver integration, cross-engine, and benchmarks.
