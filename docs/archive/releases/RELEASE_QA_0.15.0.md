# AntennaDesk 0.15.0 release QA

- **Version:** `0.15.0`
- **Date prepared:** 2026-12-07
- **Tag:** `v0.15.0` (not created)
- **Status:** prepared; packaging and publication pending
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
- [ ] AppImage build, `--version`, `--check-solver`, and checksum.
- [ ] Debian package build, launcher `--version`, `--check-solver`, checksum.
- [ ] Windows installer and portable zip via the tag workflow.

## Publication (pending)

- [ ] Push `v0.15.0` and confirm the tag workflow succeeds.
- [ ] Verify the 12 published assets and all six checksums.
- [ ] Smoke-test the Windows installer/portable zip.
- [ ] Record the workflow URL and publication verification here.
