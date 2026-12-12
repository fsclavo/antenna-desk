# AntennaDesk 0.21.0 release QA

- **Version:** `0.21.0`
- **Date prepared:** 2026-12-11
- **Date published:** 2026-12-11
- **Tag:** `v0.21.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.21.0>
- **Workflow:** <https://github.com/fsclavo/antenna-desk/actions/runs/48912180194>
- **Status:** published 2026-12-11
- **Schema:** 79
- **Container:** 2
- **Previous release:** `0.20.0` (2026-12-10)

## Scope

- **PF4 sparse pattern save:** the container-v2 writer numbers pattern
  ordinals `0..N-1` independently of the sweep index, so non-contiguous
  far-field snapshots save and reload. Single non-zero-frequency, contiguous,
  shuffled, pattern-free, and `prepare_session_payload` cases are covered. No
  schema or container change.
- **Folded dipole vertical-plane orientation (FD1–FD5):** the folded dipole can
  be turned onto a vertical plane while its two long conductors stay horizontal
  and the end connectors stay vertical. Adds schema 79 persistence, an 8 m base
  height default, estimator/form/report rows, elevation geometry with a vertical
  spacing inset, a horizontal wire-axis pattern marker, and a base-height
  optimizer label. Free-space rotation, finite-ground at the 8 m default, and a
  low-height perfect-ground sanity check pass.
- **Currents in mA (UX81):** the segment-current plot, axis label, and cursor use
  milliamperes with auto-SI prefixing disabled; canonical amperes and exports
  are unchanged.
- **Architecture quality AQ1–AQ9:** exhaustive dispatch, family-surface and
  schema matrices, single-source formulas, a main-window form registry, the
  geometry/reporting matrix, dead-code cleanup, and all visible ResultsView tabs
  extracted into dedicated widgets. AQ9's hidden sources table and reporting
  builders remain on-trigger.
- **Contextual help UX74–UX80:** complete EN/ES help coverage for forms, tool
  dialogs, results controls, geometry, and the runtime coverage guard. Manual
  visual QA passed.
- **FD5 visual/localization fixes:** the vertical spacing inset now shows its
  dimension with an opaque background; the construction-sheet preview stays
  print-light in dark mode; report figures use the light export theme; Spanish
  reports translate the vertical folded type and simulation rows.
- No solver, numerical-reference, default-solver, or settings-path change.
  `nec2c` remains the default and MoMWire remains experimental.

## Validation

- Full suite: **5,876 passed, 1 skipped** (the Windows-only console-hiding
  check) in 594.31 s.
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- PF4 persistence subset: 149 passed.
- FD5 solver integration: free-space rotation invariance, finite-ground at the
  8 m default, and a low-height perfect-ground check; 3 passed.
- FD5 offscreen visual QA: horizontal and vertical folded, light/dark, EN/ES,
  geometry, summary, polar cuts, 3D pattern, overlay, editor, Estimate
  Dimensions, construction sheet, and HTML report. A 125%/150% offscreen font
  scaling smoke also passed; at 150% and 1200 px the geometry header elides the
  final azimuth value, while the full value remains in reports.
- Schema 79 and container 2 are documented in `STATUS`, `DOMAIN_MODEL`, and the
  docs truth guard.

## Limitations

- A real desktop font-scaling pass remains optional release QA; the offscreen
  125%/150% matrix passed.
- AQ9's hidden sources table and reporting builders still wait for a named
  feature/defect trigger.
- AQ10 remains blocked on one release after the freeze plus an owner-approved
  pilot family.
- QA3's mutation threshold needs three consecutive stable weekly runs.
- The finite-ground model can report a negative resistance for the vertical
  folded loop at very low base heights and very flat spacing; the user guide
  recommends raising the base height or using perfect ground for a sanity check.
- The native AppImage, Debian, and Windows packages are rebuilt by the tag
  workflow; the workflow's frozen and installed smoke tests passed.

## Local pre-tag packaging

- [x] `antennadesk-0.21.0-py3-none-any.whl`
  (`41dea56a20f624665a026858e311e3ae1c36a865d2c9cbef95104785c67ab2bf`);
  the local build matches the published wheel, and a clean-venv import reports
  `0.21.0`; the offscreen module entry point reports `0.21.0`.
- [x] `antennadesk-0.21.0.tar.gz` local build
  (`c9a5093212952df9fcdf4764045d280b20db08f81da3e1b191ea40b9cec53bff`);
  the tag workflow rebuilt the authoritative sdist below.
- [x] Native AppImage, Debian, and Windows packages: the tag workflow built
  them and ran the frozen, installed, and checksum smoke tests.

The locally built wheel and sdist were pre-tag checks; the published assets
below are authoritative.

## Publication verification (2026-12-11)

The release workflow
[`48912180194`](https://github.com/fsclavo/antenna-desk/actions/runs/48912180194)
completed green and published 12 assets (six packages plus six `.sha256`
files). The wheel and sdist checksums were re-verified from the downloaded
release assets; the native package checksums below are recorded from the
published `.sha256` assets after the workflow's frozen/installer smoke tests.

| Asset | SHA-256 |
|---|---|
| `antennadesk-0.21.0-py3-none-any.whl` | `41dea56a20f624665a026858e311e3ae1c36a865d2c9cbef95104785c67ab2bf` |
| `antennadesk-0.21.0.tar.gz` | `319a7e6775739a070234299479d3ebc57e8d7f0624fd14536780b28a1c754712` |
| `AntennaDesk-0.21.0-x86_64.AppImage` | `81af51664e677a96e4ca265e8bc3e4bc8c9c2d58296e589ad58ca0575ccfc898` |
| `antennadesk_0.21.0_amd64.deb` | `6537377bbb77c4e0062531a860f24e4249ee2b6eeb75d1cbb3c9dc242091874f` |
| `AntennaDesk-0.21.0-windows-x86_64.zip` | `0064f634e3600e5554f7787c95db40ad78a07e99d84fd8f6a506452016313812` |
| `AntennaDesk-0.21.0-windows-x86_64-setup.exe` | `64e010287d8ace78600d5df33a44e08d28e7e275950491e745457af0b1b09fc1` |

- [x] Tag `v0.21.0` and run the release workflow.
- [x] Release is public (`isDraft=false`, `isPrerelease=false`) with 12 assets.
- [x] Download and verify the published wheel and sdist checksums.
- [x] Install the published wheel in a clean venv; import and `--version`
  report `0.21.0`.
- [x] The workflow's AppImage and Debian launcher smoke tests identify
  `0.21.0` and resolve the bundled `nec2c` and MoMWire worker.
- [x] The workflow's Windows frozen executable, installed app, and uninstaller
  smoke tests passed.
