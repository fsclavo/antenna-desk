# FD5 folded-dipole vertical orientation QA — 2026-12-11

- **Scope:** FD1–FD5 folded-dipole horizontal/vertical orientation
- **Status:** automated solver and full gate green; manual visual confirmation
  pending on a desktop session
- **Environment:** Linux offscreen pytest with the local `nec2c` build

## Automated

- [x] Free-space rotation invariance:
      `tests/integration/simulation/test_folded_dipole_orientation.py`
- [x] Finite-ground solve at the 8 m default, no error diagnostics, finite gain,
      upper-hemisphere maximum
- [x] Low-height perfect-ground check at 0.25 m, positive resistance
- [x] Horizontal ARRL folded-dipole reference remains green
- [x] Schema 78→79 migration, horizontal default, vertical round-trip
- [x] Estimator, form, catalog, Change Template, and Estimate Dimensions tests
- [x] Geometry elevation scene with a vertical spacing inset and
      orientation/base-height/top-height summary; `folded:elevation` golden
      remains intentional for the horizontal edge-on inset
- [x] Pattern horizontal wire-axis marker and antenna-orientation tests
- [x] Design summary, construction sheet, report localization, and optimizer
      label tests
- [x] Full gate: **5,868 passed, 1 skipped** in 605.95 s; the skip is the
      Windows-only console-hiding test
- [x] `uv run ruff check .`
- [x] `uv run ruff format --check .`
- [x] `uv run mypy`
- [x] `uv run mypy --config-file mypy_ui.ini`

## Pending manual checks

Run on a desktop build with `nec2c`:

- [ ] Horizontal folded dipole: light/dark and English/Spanish geometry,
      summary, 3D pattern, polar cuts, and construction sheet.
- [ ] Vertical folded dipole: the same six surfaces, including the base-height
      and top-height labels, the vertical spacing inset, azimuth plane rotation,
      and the horizontal wire-axis pattern marker. The two long conductors must
      stay horizontal, one above the other, with vertical end connectors.
- [ ] Catalog/Change Template: the **Folded dipole (vertical)** preset opens
      with an 8 m base height, matching the horizontal folded default.
- [ ] Estimate Dimensions: vertical uses the **Base height** row and preserves
      orientation on re-estimate.
- [ ] Low base height: confirm the documented negative-resistance warning and
      the guidance to raise the base height or use perfect ground are clear.
- [ ] Enable/hide the 3D overlay and confirm no view-only pattern rotation.

## Closure

The code, automated solver checks, schema migration, and documentation are
complete. The manual visual matrix must be recorded before release QA sign-off.
