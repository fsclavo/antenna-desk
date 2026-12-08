# AntennaDesk 0.16.2 release QA

- **Version:** `0.16.2`
- **Date prepared:** 2026-12-08
- **Tag:** `v0.16.2` (planned)
- **Status:** prepared; not yet tagged or published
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

## Publication checklist (pending)

- [ ] Tag `v0.16.2` and run the release workflow.
- [ ] Verify the six published checksums and the release asset count.
- [ ] Verify the published Windows installer/portable zip on a Windows desktop,
  including `--check-accelerator` and a timed solve.
- [ ] Re-run the Windows console-hidden visual check.

The tag workflow rebuilds the native packages; its checksums are authoritative.
