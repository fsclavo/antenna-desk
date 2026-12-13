# AntennaDesk 0.22.0 release QA

- **Version:** `0.22.0`
- **Date prepared:** 2026-12-13
- **Date published:** pending
- **Tag:** `v0.22.0`
- **Release:** pending
- **Workflow:** pending
- **Status:** prepared 2026-12-13
- **Schema:** 80
- **Container:** 2
- **Previous release:** `0.21.0` (2026-12-11)

## Scope

- **CW1 Cobweb family:** adds the G3TXQ 20/17/15/12/10 m single-wire Cobweb
  with five nested square dipoles, a common feed harness, an ideal 1:4
  impedance transformer, and a documented 1.04 solver electrical scale.
  Schema 80 stores the additive payload with 79->80 migration.
- **Catalog and editor:** New Antenna and Change Template routes, per-band
  frequency/wire-length table, active-band selector, height, azimuth, feed
  offset, transformer, electrical scale, wire radius, material, and ground;
  EN/ES help in both languages.
- **Solver and analysis:** one active band per numerical run with its six
  canonical element wires; the construction drawing keeps all five bands and
  the common harness. Analyze Bands runs each selected band with its own
  model.
- **Reports and evidence:** design summary, construction sheet, feed
  schematic, estimator, evidence B entry, validation-plan row, and explicit
  optimizer unavailable reason for the fixed multiband table.
- **AQ10 decision:** the Cobweb pilot measured 60 files / ~1,874 insertions and
  more than 20 mechanical dispatch points; decision GO for bounded per-layer
  registries. No cross-layer descriptor is introduced.
- No solver default or numerical-reference change. `nec2c` remains the default
  and MoMWire remains experimental.

## Validation

- Full suite: **5,932 passed, 1 skipped** (the Windows-only console-hiding
  check).
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- Cobweb `nec2c` QA: single-band resonance inside 2% of each G3TXQ row,
  minimum SWR <= 1.5, and 20 m pre-balun resistance inside 12 Ω ± 2 Ω.
- Schema 80 and container 2 are documented in `STATUS`, `DOMAIN_MODEL`,
  `PROJECT_BUNDLE`, and the docs truth guard; the example container is
  regenerated at schema 80.
- Scene contract, default view, catalog routes, form matrix, help coverage,
  reporting, localization, and evidence matrices are green.

## Limitations

- The ARRL/MFJ 1836H 20 m gain comparison is documented but not asserted: its
  model geometry and ground conditions differ from the implemented G3TXQ
  geometry. The model also does not reproduce that gain value.
- Balun loss, common-mode current, inter-band coupling, insulation velocity
  factor beyond the documented 1.04 scale, and commercial frame/hardware are
  not modeled.
- The G3TPW twin-lead folded variant and the 6 m follow-up are deferred.
- The family optimizer is explicitly unavailable for the fixed multiband
  table; use Analyze Bands and the solver to tune the published rows.
- A real desktop font-scaling pass remains optional release QA; the offscreen
  125%/150% matrix passed for the shared surfaces.

## Local pre-tag packaging

- [x] `antennadesk-0.22.0-py3-none-any.whl`
  (`303f0be9b1c4f817d689269d1f45a21cb0bfc4047df976c1a7df36018df0d043`);
  a clean-venv import and `--version` report `0.22.0`.
- [x] `antennadesk-0.22.0.tar.gz`
  (`74cf48458847d68f6907c341ab7c2fc9fbd6abac6c677ea265d60e792c2854bb`).
- [ ] Native AppImage, Debian, and Windows packages: built by the tag workflow
  with frozen/installer smoke tests. The local wheel/sdist are pre-tag checks;
  the published assets are authoritative.

## Publication verification (pending)

- [ ] Tag `v0.22.0` and run the release workflow.
- [ ] Release is public with all expected assets.
- [ ] Download and verify the published wheel and sdist checksums.
- [ ] Install the published wheel in a clean venv; import and `--version`
  report `0.22.0`.
- [ ] Workflow native launcher checks pass.
- [ ] Record the published asset checksums in this file.
