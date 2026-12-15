# AntennaDesk 0.25.0 release QA

- **Version:** `0.25.0`
- **Date prepared:** 2026-12-15
- **Date published:** 2026-12-15
- **Tag:** `v0.25.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.25.0>
- **Workflow:** <https://github.com/fsclavo/antenna-desk/actions/runs/49583246225>
- **Status:** published 2026-12-15
- **Schema:** 82
- **Container:** 2
- **Previous release:** `0.24.0` (2026-12-15)

## Scope

- **CW3 phased two-element beam family:** the ZL Special and HB9CV variants
  with five published presets covering Cebik 10 m ZL Special,
  Cebik/Rothammels 10 m HB9CV, and DK7ZB 10 m/6 m/2 m HB9CV geometry.
- **Schema 82:** additive `PhasedBeamParameters` payload, 81->82 migration,
  round-trip and old-project load tests, and the example container regenerated
  at schema 82.
- **Product surfaces:** forward/rear element lengths, spacing, phase-line
  Z0/VF/length, ideal HB9CV source ratio/phase, polarization, height, azimuth,
  material, and ground; catalog and Change Template routes for ZL Special and
  HB9CV; inline editor and dialog; plan/elevation scene with dashed phase-line
  overlay; design summary, construction sheet, wire schedule, evidence/claims
  rows, and EN/ES help/validation.
- **Model limits:** the ZL Special uses one feed at the forward element center
  and an ideal lossless phase line to the rear center. The HB9CV uses reversed
  rear geometry and one ideal source ratio/phase; its gamma/Tee/capacitor match
  and exact input impedance are explicitly not modeled. The Cebik reference
  matching line (0.13 lambda, 35 ohm, VF 0.66 RG-83) is an analysis helper and
  is not emitted in the solver deck.
- **Estimator:** reference-scaled from the Cebik 10 m ZL Special and DK7ZB 2 m
  HB9CV designs with element lengths/spacing/phase-line VF, source/assumption
  records, and a heuristic warning outside the published ranges.
- **Optimizer:** available ZL Special family descriptor for element lengths,
  spacing, phase-line Z0/VF/length, height, radius, ground clearance, and boom
  constraint; HB9CV reports the explicit unavailable reason
  `optimize.unavailable.hb9cv_match`.
- **Solver QA:** real `nec2c` Cebik ZL Special two-source/transmission-line
  reference and HB9CV ideal-source pattern-limit tests passed, with the
  current-ratio calibration and published limits documented in the accepted
  CW0 package.
- No solver default, existing-family numerical reference, or container-version
  change.

## Validation

- Full suite with `ANTENNADESK_REQUIRE_SOLVER=1` and coverage: **6,365
  passed, 1 skipped** (the Windows-only console-hiding check).
- Coverage: **31/31 floors**, total **89.74%**, domain **91.70%**,
  persistence **95.76%**, reporting **95.09%**, UI **87.92%**,
  `main_window.py` **77.28%**, application **91.74%**, simulation **90.61%**,
  importers **92.44%**, container **92.30%**.
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- Real `nec2c` phased-beam solver module: 2 reference tests passed; 230
  solver-marked tests collected and executed under the strict solver gate.
- Domain geometry/presets, estimator scaling and out-of-range warning, schema
  82 round-trip and 81->82 migration, polymorphism/form/unit/retranslate/help
  matrices, scene/golden snapshots, catalog routes, reports/display units,
  optimizer availability/Apply Best/determinism, and docs/evidence/changelog
  guards passed.

## Limitations

- The EV1 hardware measurement remains blocked: no VNA/range measurement has
  been recorded, and no reference value was invented.
- The QG1 20-run stability window remains owner CI observation; the tag
  workflow's release preflight still enforces every required check.
- CW4-CW6 require their accepted CW0 reference packages before implementation.
- HB9CV gamma/Tee/capacitor matching, exact HB9CV input impedance, boom/hardware
  details, and commercial baluns are not modeled. The DK7ZB printed
  frequency/spacing/source discrepancies are documented rather than corrected.
- `v0.25.0` was tagged on release commit `774c631` after main CI run
  `49579515034` completed green (14/14 jobs) and Package run `49579515053`
  succeeded; the tag workflow's release preflight passed.

## Local pre-tag packaging

- [x] `antennadesk-0.25.0-py3-none-any.whl`
  (`756e4c2e4cb74bb33fdc5c636eaa3c69221443e5fee5251a1e51f3e636337f5c`);
  a clean-venv import and `--version` report `0.25.0`.
- [x] `antennadesk-0.25.0.tar.gz`
  (`a418cdf2ea345d57a821408b4c320c5f09047abe6a8d56139ac5d258487e3f2e`).
- [x] Native AppImage, Debian, and Windows packages from the tag workflow.
- [x] Tag `v0.25.0` and verify published assets/checksums after CI is green.

## Publication verification (2026-12-15)

The release workflow
[`49583246225`](https://github.com/fsclavo/antenna-desk/actions/runs/49583246225)
completed green for tag `v0.25.0` on commit `774c631` and published 12 assets
(six packages plus six `.sha256` files); the release is public
(`isDraft=false`, `isPrerelease=false`). The release preflight passed for
`774c631`, all six published package checksums verified locally, and a clean
virtual environment installed from the published wheel reported `0.25.0` for
both the import and `python -m antennadesk --version` and the app module entry
point.

| Asset | SHA-256 |
|---|---|
| `antennadesk-0.25.0-py3-none-any.whl` | `756e4c2e4cb74bb33fdc5c636eaa3c69221443e5fee5251a1e51f3e636337f5c` |
| `antennadesk-0.25.0.tar.gz` | `fb9d53d9c6c784a08c4688a0be2e2d2064aad0fd65fc5cb0ffb2ad32d9e9f366` |
| `AntennaDesk-0.25.0-x86_64.AppImage` | `72c3ff544518566893766edae483424a52bb48b268e3cce8bcfd2c1145a24821` |
| `antennadesk_0.25.0_amd64.deb` | `ac5423183836dc809e7afba3d8ba1d997adac447e8885bc49e4a1e0729402238` |
| `AntennaDesk-0.25.0-windows-x86_64.zip` | `f779ef1cebd155ecf2fe16de7e1535abd184c8ae211548a059d4b62a95d8e225` |
| `AntennaDesk-0.25.0-windows-x86_64-setup.exe` | `e6f179769880fa818da197c4c87c31af491ef9bc0dea1b5d44054b5268e77887` |

- [x] Tag `v0.25.0` and run the release workflow.
- [x] Release is public (`isDraft=false`, `isPrerelease=false`) with 12 assets.
- [x] Download and verify the published wheel/sdist and package checksums.
- [x] Install the published wheel in a clean venv; import and `--version`
  report `0.25.0`.
- [x] The workflow's AppImage, Debian, and Windows frozen/installer smoke tests
  passed.
- [x] Record the published asset checksums in this file.
