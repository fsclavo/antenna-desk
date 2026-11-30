# AntennaDesk 0.13.0 release QA

- **Version:** `0.13.0`
- **Date:** 2026-11-30
- **Tag:** `v0.13.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.13.0>
- **Status:** published 2026-11-30
- **Schema:** 74
- **Previous release:** `0.12.0` (2026-11-29)

## Scope

This release packages the matching and tuner workbench polish:

- manual **Edit components...** editing in the Smith matching preview, with a
  preview-only L/Pi/T editor that is not saved as the project matching network;
- per-branch L/Pi/T peak voltage and current for the selected Tuner Matchability
  row;
- per-band worst-point tuner rows over in-band simulated points, with up to 25
  evenly spaced samples and no impedance interpolation;
- generic operator branch voltage/current limits, with each branch flagged when
  it exceeds a limit and zero disabling the check.

No schema, solver, container-format, or numerical-reference change is included.
Existing schema-74 projects load unchanged.

## Validation

- **Full gate:** **4,990 passed, 1 skipped** (Windows-only console check
  skipped on Linux).
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- `NEC2C=spikes/phase0/build/nec2c uv run pytest tests/integration/simulation`
  — **186 passed**.
- CI run
  [`46472822033`](https://github.com/fsclavo/antenna-desk/actions/runs/46472822033)
  — all jobs green.
- Tag CI run
  [`46472826785`](https://github.com/fsclavo/antenna-desk/actions/runs/46472826785)
  — all jobs green.
- One earlier local full-suite run stalled in an offscreen UI worker test; an
  immediate clean rerun passed the full gate, and both main and tag CI passed.
  The stall was not reproducible.

## Packaging

- `uv build` produced `antennadesk-0.13.0-py3-none-any.whl` and
  `antennadesk-0.13.0.tar.gz`; wheel metadata reports `0.13.0`.
- The AppImage and the extracted Debian launcher report `0.13.0`;
  `--check-solver` resolves the bundled `nec2c`; Debian control metadata
  reports `0.13.0` and `amd64`.
- The Windows portable zip contains `AntennaDesk.exe` and the bundled
  `nec2c.exe`.

## Publication verification (2026-11-30)

- Tag workflow
  [`46472826790`](https://github.com/fsclavo/antenna-desk/actions/runs/46472826790)
  completed successfully; all build and publish jobs passed.
- The GitHub release is public and contains **12 assets** (six packages and six
  checksum files).
- All six published checksums verify with `sha256sum -c`.
- The wheel, sdist, Debian package, AppImage, and Windows packages carry the
  `0.13.0` version or filename.

## Known limitations

- The manual matching preview edits are preview-only and are not persisted as
  the project matching network.
- Branch voltage/current values are circuit estimates, not component ratings.
  The operator limits are generic and apply to every L/Pi/T branch; they are not
  a component database.
- Band rows evaluate only simulated points inside the band, sample up to 25 of
  them, and do not interpolate impedance. Bands without an in-band simulated
  point are omitted.
- No new manual RF validation was performed for the matching or tuner work.
- Native packages are unsigned; verify the published checksums.
- The Windows installer was built and checksum-verified by the release
  workflow; it was not installed on a separate Windows desktop in this
  verification pass.
