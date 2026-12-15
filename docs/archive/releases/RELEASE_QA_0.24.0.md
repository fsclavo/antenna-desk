# AntennaDesk 0.24.0 release QA

- **Version:** `0.24.0`
- **Date prepared:** 2026-12-15
- **Date published:** 2026-12-15
- **Tag:** `v0.24.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.24.0>
- **Workflow:** <https://github.com/fsclavo/antenna-desk/actions/runs/49545314704>
- **Status:** published 2026-12-15
- **Schema:** 81
- **Container:** 2
- **Previous release:** `0.23.0` (2026-12-14)

## Scope

- **CW2 Quagi family:** square-loop reflector and driven elements followed by
  linear directors on a nonconductive boom; six published presets covering the
  2 m WB4WEN/Cebik 7/8-element models, the ARRL Handbook 7-element model, the
  N6NB original 8-element 144.5/147 MHz tables, and the 70 cm ARRL Table 19
  15-element design.
- **Schema 81:** additive `QuagiParameters` payload, 80->81 migration, schema
  round-trip and old-project load tests, and the example container regenerated
  at schema 81.
- **Product surfaces:** direct delta-gap feed at the driven-loop bottom or side
  midpoint, vertical-polarization rotation, catalog and Change Template routes,
  inline editor with director table and pristine frequency scaling, plan and
  elevation scenes with a driven-loop front inset, design summary, construction
  sheet, wire schedule, evidence/claims row, and EN/ES help/validation.
- **Estimator:** `quagi.published_reference_scaled` for 144-148 MHz and
  420-450 MHz (WB4WEN/Cebik 7-element and ARRL 15-element references),
  heuristic warning outside those anchors, published conductor radii retained,
  and automatic height clearance.
- **Optimizer:** available family descriptor for loop sides, driven spacing,
  director lengths and gaps, height, loop/director radii, conductor spacing,
  ground clearance, and boom constraint; Apply Best, determinism, budget, and
  real `nec2c` QA covered.
- **Solver QA:** Cebik 2 m WB4WEN 7/8-element direct-50 Ω SWR ≤2.0:1 and
  8-element F/B ≥17 dB across 144-148 MHz, N6NB 8-element measured-gain window
  of 11-14 dBd, and ARRL 70 cm Table 19 solved as an `nec2c` regression
  baseline only (no numeric accuracy target invented).
- No solver default, existing-family numerical reference, or container-version
  change.

## Validation

- Full suite with `ANTENNADESK_REQUIRE_SOLVER=1` and coverage: **6,251
  passed, 1 skipped** (the Windows-only console-hiding check); four follow-up
  targeted Quagi optimizer Apply Best/determinism and reporting tests also
  passed (**6,255 passed, 1 skipped** collected).
- Coverage: **31/31 floors**, total **89.71%**, domain **91.65%**,
  persistence **95.73%**, reporting **95.11%**, UI **87.89%**,
  `main_window.py` **77.38%**, application **91.73%**, simulation **90.61%**,
  importers **92.68%**, container **92.30%**.
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- Real `nec2c` Quagi solver module: 3 reference tests passed; estimated-family
  and optimizer-family smoke checks passed (225 solver-marked tests collected).
- Domain geometry/presets, estimator scaling and out-of-range warning, schema
  81 round-trip and 80->81 migration, polymorphism/form/unit/retranslate/help
  matrices, scene/golden snapshots, catalog routes, reports/display units, and
  docs/evidence/changelog guards passed.

## Limitations

- The EV1 hardware measurement remains blocked: no VNA/range measurement has
  been recorded, and no reference value was invented.
- The QG1 20-run stability window remains owner CI observation; the tag
  workflow's release preflight still enforces every required check.
- CW3-CW6 require their accepted CW0 reference packages before implementation.
- Quagi out of scope: gamma/Tee matches, balun/choke, feed line, metal-boom
  correction, spreaders, TW/THHN insulation shift, stacking/phasing, commercial
  hardware, and absolute impedance measurement; edited or scaled geometry is a
  starting point.
- `v0.24.0` was tagged on release commit `d1b1346` after main CI run
  `49543113400` completed green (14/14 jobs) and Package run `49543113446`
  succeeded; the tag workflow's release preflight passed.

## Local pre-tag packaging

- [x] `antennadesk-0.24.0-py3-none-any.whl`
  (`60f5d5c473d2c90f31365b70965d7abb34b94ae2a655c47a83228b368b074e33`);
  a clean-venv import and `--version` report `0.24.0`.
- [x] `antennadesk-0.24.0.tar.gz`
  (`3be112c19e288f963a50c36bad764e32b05bf91b31da05e3681d9c5777176ea4`).
- [x] Native AppImage, Debian, and Windows packages built by the tag workflow;
  its frozen/installed and installer smoke tests passed.
- [x] Tag `v0.24.0` and verify published assets/checksums after CI is green.

## Publication verification (2026-12-15)

The release workflow
[`49545314704`](https://github.com/fsclavo/antenna-desk/actions/runs/49545314704)
completed green for tag `v0.24.0` on commit `d1b1346` and published 12 assets
(six packages plus six `.sha256` files); the release is public
(`isDraft=false`, `isPrerelease=false`). The release preflight passed for
`d1b1346`, all six published package checksums verified locally, and a clean
virtual environment installed from the published wheel reported `0.24.0` for
both the import and `python -m antennadesk --version`.

| Asset | SHA-256 |
|---|---|
| `antennadesk-0.24.0-py3-none-any.whl` | `3dfb6811193096310a78c2248abde815c12c596f6d86446e2dbe693e3bce24f2` |
| `antennadesk-0.24.0.tar.gz` | `c92bb1b509d1667982fecf9f6be7612449347b9a5b5d11d1a738fdc117abf405` |
| `AntennaDesk-0.24.0-x86_64.AppImage` | `c8bd9f7cbbfa22ba46c7209ece6fe9c550ff4e2309a3a7c2c6f266d013c967c6` |
| `antennadesk_0.24.0_amd64.deb` | `bce01b88e862f69c59b9b0c7bb8f1787c40571e527dabddd89eb79e6af57dadd` |
| `AntennaDesk-0.24.0-windows-x86_64.zip` | `4c8b46d6a38d54fa2a71db0853a8a91a0f9b8bd2d20d79d839e9c14baa675f82` |
| `AntennaDesk-0.24.0-windows-x86_64-setup.exe` | `26e61ee44c0480868eb10f120b9801a93a638401bdcd43de9b7f6a2c09b068f1` |

- [x] Tag `v0.24.0` and run the release workflow.
- [x] Release is public (`isDraft=false`, `isPrerelease=false`) with 12 assets.
- [x] Download and verify the published wheel/sdist and package checksums.
- [x] Install the published wheel in a clean venv; import and `--version`
  report `0.24.0`.
- [x] The workflow's AppImage, Debian, and Windows frozen/installer smoke tests
  passed.
- [x] Record the published asset checksums in this file.
