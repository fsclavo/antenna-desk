# AntennaDesk 0.15.0 release QA

- **Version:** `0.15.0`
- **Date prepared:** 2026-12-07
- **Tag:** `v0.15.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.15.0>
- **Status:** published 2026-12-07
- **Schema:** 76
- **Previous release:** `0.14.0` (2026-12-01)

## Scope

- **DP3 branch-line hybrid feed (schema 76):** quadrature hybrid, two-port
  antenna/Y/pattern, feed lines, per-port matching, isolation, branch/line
  losses, and deterministic tolerance corners.
- **DP4 CP-aware optimizer and presentation:** base-Yagi geometry, H/V spacing,
  custom amplitude/phase, `MAX_CP_GAIN`/`MIN_AXIAL_RATIO`, Apply Best, the
  Polarization view, and the CP-gain overlay.
- **DP3P performance:** snapshot-only pattern reconstruction, no far field in
  Y extraction, pattern-budget warning, circuit-only non-pattern results, and
  the measured hybrid benchmark.
- **PIO project I/O:** one read path, one write coordinator, asynchronous
  design switches, background autosave, and the offscreen responsiveness
  benchmark.
- **MW1:** ADR-0063 solver strategy and evidence contract (documentation only).
- **UI fixes:** localized project progress phases, a non-clipped progress
  dialog, and the written-but-reopen-failed dirty state.

No container/schema migration beyond the current schema 76; 0.14.0 projects
open and are rewritten as 76 on save.

## Validation

- **Full gate with `NEC2C`:** **5,157 passed, 1 skipped** (Windows-only console
  check skipped on Linux).
- **Solver-marked integration:** **205 passed**.
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- PIO8 manual desktop checklist passed on 2026-12-07; see
  [`QA_PASS_2026-12-07_pio8.md`](../qa/QA_PASS_2026-12-07_pio8.md).
- PIO7 closed as not needed after the import timing measurement.

## Local packaging (pending)

- [x] `uv build --out-dir dist` produced the wheel and sdist:
  - `antennadesk-0.15.0-py3-none-any.whl`
    (`24c74dfe30a76957dd709bb5819291e2b2920e056793d94c338bf228c7e390ad`);
  - `antennadesk-0.15.0.tar.gz`
    (`a57c6fb16561cf978a369bce93f487c4ae27bd0ec42775007b7b29ab5e8aee81`).
- [x] Wheel `METADATA` reports `Version: 0.15.0`.
- [x] AppImage built:
  - `AntennaDesk-0.15.0-x86_64.AppImage`
    (`cb42065c527f0d1c53762a0261295c17fa934099675bcc31e732b16e069b9a26`);
  - `--version` reports `0.15.0`; `--check-solver` resolves the bundled
    `nec2c`; checksum verifies; offscreen launch exits by `timeout` (124).
- [x] Debian package built:
  - `antennadesk_0.15.0_amd64.deb`
    (`70b19d87ed379af9da38a41c1c2c75a42b5925c22ef626473fab8b23fb90dd96`);
  - extracted launcher reports `0.15.0`; `--check-solver` resolves the bundled
    `nec2c`; checksum verifies.
- [x] Windows installer and portable zip built by the tag workflow.

## Publication verification (2026-12-07)

- [x] Pushed `v0.15.0`; tag workflow
  [`47905354428`](https://github.com/fsclavo/antenna-desk/actions/runs/47905354428)
  completed successfully (CI, Package, Phase 0 solver spike, and Release).
- [x] The GitHub release contains **12 assets** (six packages and six checksum
  files).
- [x] All six published checksums verify with `sha256sum -c` after downloading
  the release assets.
- [x] The workflow smoke-tested the wheel and Debian package; the Windows
  bundle, portable zip, and installer jobs completed successfully.
- [ ] Optional: smoke-test the Windows installer/portable zip on a Windows
  desktop.
