# DP2 dual-polarization Yagi QA checklist — 2026-12-01

- **Date:** 2026-12-01
- **Scope:** DP2 first family slice, schema 75
- **Status:** automated checks complete; manual desktop checklist not yet
  recorded

## Automated

- Full gate with `NEC2C`: **5,038 passed, 1 skipped** (Windows-only console
  check).
- Solver-marked integration: **199 passed**.
- [x] `uv run ruff check .`
- [x] `uv run ruff format --check .`
- [x] `uv run mypy`
- [x] `uv run mypy --config-file mypy_ui.ini`
- [x] `NEC2C=spikes/phase0/build/nec2c uv run pytest`
- [x] real `nec2c` H mode reports one source
- [x] real `nec2c` LHCP reports two sources, finite per-port powers, axial
      ratio, CP gain, and sense
- [x] schema 74→75 container migration loads and rewrites as 75
- [x] dual-polarization schema round-trip
- [x] catalog has New Antenna and Change Template routes
- [x] form/dialog layout passes the 920×640 and Large-font guard
- [x] the embedded Yagi editor hides folded/match/transformer controls that
      are outside the dual-polarization row set
- [x] form retranslate and unit conversion
- [x] scene preserves both copies, dimensions, summary, and evidence note
- [x] design summary, construction sheet, and BOM
- [x] optimizer unavailable reason is explicit

## Manual

- [ ] New Antenna → Dual-polarization Yagi opens and fits the screen.
- [ ] Change Template → Dual-polarization Yagi opens with the existing base
      Yagi and preserves material.
- [ ] H mode drives the horizontal copy; the vertical driven element is split
      open in the scene and only one source is reported.
- [ ] V mode drives the vertical copy; the horizontal driven element is split
      open.
- [ ] RHCP and LHCP modes report two sources and flip the reported sense.
- [ ] Custom mode enables amplitude and phase; the pattern changes accordingly.
- [ ] Spacing below the minimum, above the maximum, or zero is rejected with a
      clear message.
- [ ] Changing frequency preserves the mode and rescales/refreshes the base
      Yagi through the normal editor path.
- [ ] Pattern tab shows the primary-port SWR and the CP metrics with the
      primary-port/hybrid limitation visible.
- [ ] Scene shows both element sets, the shared mast, the spacing dimension,
      and the evidence-C note.
- [ ] Design summary and construction sheet show mode, spacing, boom envelope,
      two copies, and the limitation text.
- [ ] Light/dark, EN/ES, Medium/Large, compact size, and 125%/150% scaling.
- [ ] Save and reopen a schema-75 dual-polarization project.
- [ ] Open a saved schema-74 project and confirm it migrates without changing
      existing family content.

## Remaining limitations

- No hybrid, isolation, per-port powers, feed lines, or CP system SWR (DP3).
- No conductive boom, mounts, or measured validation (DP5).
- No CP-aware optimizer (DP4).
- Evidence C; CP gain and axial ratio are descriptive until measured.
