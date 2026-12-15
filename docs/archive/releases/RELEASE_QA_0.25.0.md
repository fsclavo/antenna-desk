# AntennaDesk 0.25.0 release QA

- **Version:** `0.25.0`
- **Date prepared:** 2026-12-15
- **Date published:** pending
- **Tag:** `v0.25.0`
- **Release:** pending
- **Workflow:** pending
- **Status:** prepared 2026-12-15; remote CI/preflight pending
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
- `0.25.0` is prepared but not tagged until the pushed release commit has green
  required checks.

## Local pre-tag packaging

- [x] `antennadesk-0.25.0-py3-none-any.whl`
  (`756e4c2e4cb74bb33fdc5c636eaa3c69221443e5fee5251a1e51f3e636337f5c`);
  a clean-venv import and `--version` report `0.25.0`.
- [x] `antennadesk-0.25.0.tar.gz`
  (`a418cdf2ea345d57a821408b4c320c5f09047abe6a8d56139ac5d258487e3f2e`).
- [ ] Native AppImage, Debian, and Windows packages from the tag workflow.
- [ ] Tag `v0.25.0` and verify published assets/checksums after CI is green.
