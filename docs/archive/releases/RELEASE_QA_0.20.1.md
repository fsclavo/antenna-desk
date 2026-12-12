# AntennaDesk 0.20.1 release QA

- **Version:** `0.20.1`
- **Date prepared:** 2026-12-11
- **Tag:** `v0.20.1` (pending)
- **Release:** pending
- **Workflow:** pending
- **Status:** prepared, not tagged or published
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
  check) in 609.92 s.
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
  workflow; this prepared commit checks the wheel and sdist only.

## Local pre-tag packaging

- [x] `antennadesk-0.20.1-py3-none-any.whl`
  (`7d5b9f6391264245fcff0c97af047b01c80e96d93f1b72b8fc35d59e987a044c`);
  clean-venv import reports `0.20.1`; the offscreen module entry point reports
  `0.20.1`.
- [x] `antennadesk-0.20.1.tar.gz`
  (`e228deb40827e424be7cfd2c8d5ce12781ccb16901cf9a482db304969596695f`).
- [ ] Native AppImage, Debian, and Windows packages: the tag workflow builds
  them and runs the frozen and installed smoke tests.

The locally built wheel and sdist are pre-tag checks; the tag workflow rebuilds
the authoritative artifacts and checksums.

## Publication checklist (pending)

- [ ] Tag `v0.20.1` and run the release workflow.
- [ ] Verify all published assets and SHA-256 checksums.
- [ ] Install the published wheel in a clean venv and import `0.20.1`.
- [ ] Verify the AppImage and Debian launchers report `0.20.1` and resolve the
  bundled `nec2c` and MoMWire worker.
- [ ] Verify the Windows installer, portable zip, frozen executable, and
  installed-app smoke tests.
