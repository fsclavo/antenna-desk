# FD5 folded-dipole vertical orientation QA — 2026-12-11

- **Scope:** FD1–FD5 folded-dipole horizontal/vertical orientation
- **Status:** automated checks, offscreen light/dark + EN/ES visual QA, and an
  offscreen 125%/150% font-scaling smoke completed 2026-12-11; a real desktop
  scaling smoke remains optional
- **Environment:** Linux offscreen Qt (Fusion) at 1200×700 / 1400×900, with the
  local `nec2c` build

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
- [x] Full gate: **5,876 passed, 1 skipped** in 594.31 s; the skip is the
      Windows-only console-hiding test
- [x] `uv run ruff check .`
- [x] `uv run ruff format --check .`
- [x] `uv run mypy`
- [x] `uv run mypy --config-file mypy_ui.ini`

## Visual QA matrix (offscreen)

- [x] Horizontal folded dipole: light/dark and EN/ES geometry (plan), summary,
      polar cuts, 3D pattern, and construction sheet. Geometry is unchanged:
      20 m elements, 0.84 m spacing, 8 m height.
- [x] Vertical folded dipole: light/dark and EN/ES geometry (elevation), summary,
      polar cuts, 3D pattern, and construction sheet. The two long conductors
      are horizontal at 8.00/8.85 m, the end connectors are vertical, and the
      feed is on the lower conductor. The spacing inset shows `0.84 m`.
- [x] Catalog/Change Template: the **Folded dipole (vertical)** editor opens
      with an 8 m base height, the vertical description, and the
      `Base height` / `Altura de base` label.
- [x] Estimate Dimensions: vertical shows the `Base height` / `Altura de base`
      row at 8.000 m, preserves orientation, and keeps the element/spacing rows.
- [x] Low base height: the default 8 m preset is solver-stable; a 0.25 m base
      with the default 0.84 m spacing also completes. The documented
      negative-resistance caution remains for very flat loops (for example the
      earlier 0.2 m spacing case) and points to a higher base or perfect ground.
- [x] 3D overlay: enabling and hiding the schematic antenna overlay leaves the
      solved lobe and camera unchanged; the overlay is presentation-only.
- [x] Offscreen 125%/150% font scaling: geometry, pattern 3D, editor,
      estimate, and construction-sheet preview remain usable. At 150% and
      1200 px, the geometry header elides the final azimuth value; the full
      value remains in the reports. The 3D axis labels crowd slightly but stay
      readable.
- [x] Light/dark: geometry, pattern cuts, 3D lobe, editor, estimator, and
      construction-sheet preview are readable. The sheet keeps its print-light
      background in dark mode.
- [x] EN/ES: the geometry summary, pattern controls and antenna marker, editor,
      estimator, construction-sheet labels, and design-summary report are
      translated.

## Findings fixed during QA

1. The vertical spacing inset drew the two conductors but clipped the `0.84 m`
   dimension and let the main ground line show through. The dimension is now
   centered inside the inset and the inset has an opaque theme background.
2. The construction-sheet preview was unreadable in dark mode because the
   `QTextBrowser` inherited the dark palette. It now uses a light print palette
   and stylesheet, and report geometry figures render with a temporary light
   export theme.
3. `folded dipole (vertical)` and the simulation labels (`Simulated frequency`,
   `Solver`, `Fingerprint`) were untranslated in the Spanish construction sheet.
   The report labels now go through `report_i18n` with Spanish translations.

## Remaining observations

- The construction sheet repeats `Orientation`, `Feed transformer`, `Base
  height`, `Top height`, and `Azimuth` in both the design-summary and feed rows.
  It is redundant but readable; no format change was made during QA.
- The offscreen QA used one construction figure. The interactive app also
  supplies the isometric sheet figure, so the preview grid is more balanced in
  normal use.
- Desktop font scaling (125%/150%) now has an offscreen smoke; a real desktop
  pass remains optional release QA.
- The offscreen QA used one construction figure. The interactive app also
  supplies the isometric sheet figure, so the preview grid is more balanced in
  normal use.

## Closure

The code, automated solver checks, schema migration, documentation, and the
offscreen light/dark + EN/ES + 125%/150% visual matrix are complete. The real
desktop scaling pass remains optional release QA.
