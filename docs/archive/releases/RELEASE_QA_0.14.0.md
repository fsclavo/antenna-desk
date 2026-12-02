# AntennaDesk 0.14.0 release QA

- **Version:** `0.14.0`
- **Date:** 2026-12-01
- **Tag:** `v0.14.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.14.0>
- **Status:** published 2026-12-01
- **Schema:** 75 (74 opens and migrates on save)
- **Previous release:** `0.13.0` (2026-11-30)

## Scope

This release packages the Pattern radial-scale work and the first
dual-polarization Yagi slice:

- **UX62 pattern radial scale:** shared Auto and fixed −20/−30/−40/−60 dB
  radial/color scales for the 2D polar cuts and the 3D lobe, explicit clipping,
  10 dB 3D legend ticks, and an unchanged F/B readout.
- **DP2 dual-polarization Yagi:** composed H/V family, schema 75, symmetric
  longitudinal spacing (default 0.025 λ, range 0.01–0.10 λ), H/V/RHCP/LHCP/
  custom ideal modes, open inactive port, shared mast, both catalog routes,
  inline editor/dialog, scene, reports/BOM, EN/ES help, and the explicit
  unavailable-optimizer reason.
- **GUI fix:** the embedded Yagi editor hides folded/match/transformer controls
  that the dual-polarization scope does not place in a row, so they no longer
  paint over the Frequency label.

Schema 74 projects load and are rewritten as 75 on save. Existing families and
their payloads are unchanged.

## Validation

- **Full gate with `NEC2C`:** **5,038 passed, 1 skipped** (Windows-only console
  check skipped on Linux).
- **Solver-marked integration:** **199 passed**.
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- Manual UX62 visual QA passed on 2026-12-01.
- Manual DP2 desktop QA passed on 2026-12-01; see
  [`QA_PASS_2026-12-01_dp2.md`](../qa/QA_PASS_2026-12-01_dp2.md).

## Local packaging

- `uv build` produced:
  - `antennadesk-0.14.0-py3-none-any.whl`
    (`27cde231d72cb4c458d7d4603300648992d08e775638b398a8cdacb90ca9d837`);
  - `antennadesk-0.14.0.tar.gz`
    (`6877afc2c17e6015d4a6d8aa22562f48659656bac4479bde29069f314941b288`).
- Wheel smoke test in a clean Python 3.12 environment: `antennadesk.__version__`
  and `python -m antennadesk.ui.app --version` report `0.14.0`.
- AppImage built with the bundled `nec2c`:
  - `AntennaDesk-0.14.0-x86_64.AppImage`
    (`b97fc60b8b13ff85349bf0ffab08789e37eea87ccf9593424e83b6c5f98f5fe9`);
  - `--version` reports `0.14.0`; `--check-solver` resolves the bundled
    `nec2c`; checksum verifies.
- Debian package built:
  - `antennadesk_0.14.0_amd64.deb`
    (`7a6c660391e6297cd7b53a1c7b641040bad56d470a68a436a9a633f614d0bf1f`);
  - extracted launcher reports `0.14.0`; `--check-solver` resolves the bundled
    `nec2c`; checksum verifies.
- Windows installer and portable zip are built by the tag workflow; local
  Windows packaging was not available in this environment.

## Publication verification (2026-12-01)

- Tag workflow
  [`46786038967`](https://github.com/fsclavo/antenna-desk/actions/runs/46786038967)
  completed successfully; the build, Windows bundle, and publish jobs passed.
- The GitHub release is public and contains **12 assets** (six packages and six
  checksum files).
- All six published checksums verify with `sha256sum -c` after downloading the
  release assets.
- The published wheel reports `0.14.0` in a clean Python 3.12 environment.
- The published AppImage and extracted Debian launcher report `0.14.0`;
  `--check-solver` resolves the bundled `nec2c`.
- The release workflow smoke-tested the Windows frozen executable and installer
  before publishing.

## Publication checklist

- [x] Tag `v0.14.0` and push.
- [x] Verify the tag workflow builds and publishes all 12 assets.
- [x] Verify all six checksums.
- [x] Smoke-test the Windows installer/portable zip (release workflow).
- [x] Update `STATUS.md`, `README.md`, and this document with the publication
      date and workflow links.

## Known limitations

- DP2 has no hybrid input, isolated-port termination, feed lines, per-port
  powers, isolation, or CP system SWR; these remain DP3.
- DP2 has no conductive boom, element mounts, mast interaction, or measured
  crossed-Yagi validation; these remain DP5.
- DP2 has no CP-aware optimizer or axial-ratio-versus-angle view; these remain
  DP4.
- DP2 CP gain and axial ratio are evidence C and descriptive until measured.
- UX62 Auto mode is not comparable across runs or frequencies; fixed dB is
  relative to the pattern peak, not absolute dBi.
- Native packages are unsigned; verify the SHA-256 checksums.
