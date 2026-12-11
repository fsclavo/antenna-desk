# UX80 contextual-help closure QA — 2026-12-11

- **Scope:** UX74–UX80 contextual-help and tooltip track
- **Status:** automated closure green and manual visual confirmation passed on
  2026-12-11 (owner report)
- **Environment:** Linux offscreen pytest (`QT_QPA_PLATFORM=offscreen`)

## Automated

- [x] Help-coverage guard over the 24 generator forms, simple tool dialogs, and
      Pattern/Measurements controls: `tests/ui/test_help_coverage.py`
- [x] Full-key resolver unit test: `tests/unit/ui/test_help_resolution.py`
- [x] Manifest, bilingual, and 240-character checks:
      `tests/unit/ui/test_i18n.py`
- [x] Focused form, legacy-dialog, results-help, and tool-dialog tests:
      `test_form_help_coverage.py`, `test_legacy_dialog_help.py`,
      `test_results_help.py`, `test_tool_dialog_help.py`, `test_help.py`
- [x] Font-scaling and light/dark offscreen batches:
      `test_font_scaling.py`, `test_theme.py`
- [x] Combined automated QA batch: **137 passed**.
- [x] Full gate: **5,837 passed, 1 skipped** in 635.41 s; the skip is the
      Windows-only console-hiding test.
- [x] `uv run ruff check .`
- [x] `uv run ruff format --check .`
- [x] `uv run mypy`
- [x] `uv run mypy --config-file mypy_ui.ini`

## Manual checks (passed 2026-12-11)

Confirmed on the desktop build:

- [x] 100% font scaling: Pattern, Measurements, Estimate Dimensions, one
      compact form (fan dipole), one complex form (Yagi), and one legacy dialog
      (G5RV).
- [x] 125% font scaling: same six surfaces.
- [x] 150% font scaling: same six surfaces.
- [x] Light theme: same six surfaces.
- [x] Dark theme: same six surfaces.
- [x] Keyboard What's This (Shift+F1) on a representative field, chart control,
      and table header.
- [x] English and Spanish text on the same surfaces; no clipped or empty
      tooltip/What's This/accessible text.

The automated offscreen matrix and the desktop checklist above are both green.

## Closure

The code, automated guard, and manual matrix are complete. UX80 and the
contextual-help track are closed.
