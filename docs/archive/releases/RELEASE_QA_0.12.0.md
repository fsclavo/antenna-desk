# AntennaDesk 0.12.0 release QA

- **Version:** `0.12.0`
- **Date:** 2026-11-29 (published 2026-11-30 UTC)
- **Tag:** `v0.12.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.12.0>
- **Status:** published 2026-11-29
- **Schema:** 74
- **Previous release:** `0.11.2` (2026-11-27)

## Scope

This release adds the optional 6 m HexBeam band and schema 74:

- published K4KIO/G3TXQ 6 m row: 58.5 in driver half, 112.5 in reflector
  total, 6.5 in tip gap, 53.0 MHz, 4 in below the 10 m element;
- optional sixth band in the editor, help, active-band selector, optimizer,
  scene, reports, and construction sheet;
- five-band default remains unchanged;
- additive 73 → 74 schema path for existing five-band projects;
- the CI quality non-UI batch timeout was raised to 600 s to cover the larger
  test suite.

No solver, electromagnetic model, or container-format change is included.

## Validation

- **Full gate:** **4,975 passed, 1 skipped** (Windows-only console check
  skipped on Linux).
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- `NEC2C=spikes/phase0/build/nec2c uv run pytest tests/integration/simulation`
  — **186 passed**.
- CI run
  [`46331650819`](https://github.com/fsclavo/antenna-desk/actions/runs/46331650819)
  — all jobs green after one retry of an isolated Ubuntu 3.11 timeout.
- Six-band coverage: domain frame fit, 60-wire model, schema round-trip,
  73 → 74 migration, editor selection, 6 m optimizer, design summary,
  construction sheet, and scene.

## Packaging

- `uv build` produced `antennadesk-0.12.0-py3-none-any.whl` and
  `antennadesk-0.12.0.tar.gz`; wheel metadata reports `0.12.0`.
- The AppImage and the extracted Debian launcher report `0.12.0`; Debian
  control metadata reports `0.12.0`.
- The Windows portable zip contains `AntennaDesk.exe` and the bundled
  `nec2c.exe`.

## Publication verification (2026-11-29)

- Tag workflow
  [`46334164187`](https://github.com/fsclavo/antenna-desk/actions/runs/46334164187)
  completed successfully; all build and publish jobs passed.
- The GitHub release is public and contains **12 assets** (six packages and six
  checksum files).
- All six published checksums verify with `sha256sum -c`.
- The wheel, sdist, Debian package, AppImage, and Windows packages carry the
  `0.12.0` version or filename.

## Known limitations

- The 6 m row is a published starting dimension (evidence B); its interaction
  with the crowded 10 m stack, the coax harness, balun, spreader sag, and frame
  hardware are not validated. No gain, SWR, F/B, or impedance claim is made.
- Five-band projects load unchanged. Six-band projects require schema 74 and
  are rejected by older builds as an unsupported schema.
- Native packages are unsigned; verify the published checksums.
- The Windows installer was built and checksum-verified by the release
  workflow; it was not installed on a separate Windows desktop in this
  verification pass.
- No new manual RF validation was performed for the 6 m row; the existing
  layout QA and the automated six-band coverage are the release evidence.
