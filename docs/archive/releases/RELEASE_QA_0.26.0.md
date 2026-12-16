# AntennaDesk 0.26.0 release QA

- **Version:** `0.26.0`
- **Date prepared:** 2026-12-16
- **Date published:** 2026-12-16
- **Tag:** `v0.26.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.26.0>
- **Workflow:** <https://github.com/fsclavo/antenna-desk/actions/runs/49811209376>
- **Status:** published 2026-12-16
- **Schema:** 85
- **Container:** 2
- **Previous release:** `0.25.0` (2026-12-15)

## Scope

- **CW4 K9AY/Flag/Pennant terminated receiving loops (schema 83):**
  grounded K9AY quasi-delta, ground-independent Flag rectangle, and Pennant
  triangle with published QST 1997 and K6SE/WA1ION presets, reference-scaled
  estimator, RDF/rear-null optimizer objectives with the 0.31 λ size
  constraint, elevation scene/ground-return geometry, reports/BOM rows,
  EN/ES help/validation, and real `nec2c` 160/80 m RDF and termination-sweep
  QA. The finite-ground GN 0 approximation and ideal termination/transformer
  are documented limitations.
- **CW5 generic trapped multiband vertical (schema 84):** 2–4 band vertical
  with ordered ideal parallel RLC traps, radial groups, optional top hat and
  loading coil, published I3RKE 40/20 m and Antentop/K2GU 4B-W3DZZ
  40/20/15/10 m presets (exact printed L/C; derived 4B-W3DZZ base height),
  reference-scaled/heuristic estimator, SWR/efficiency family optimizer,
  trap-aligned band sweep, elevation/plan scene with radial inset, reports/BOM
  rows, EN/ES help/validation, and real `nec2c` two/four-band QA including
  20/40/80-segment stability and finite trap-resistance checks. Trap Q/loss,
  commercial base matching, and brand geometry are not modeled.
- **CW6 eggbeater/turnstile (schema 85):** two orthogonal vertical 16-segment
  full-wave loops with an ideal quadrature source pair and optional 8-radial
  reflector (eggbeater), or two crossed horizontal dipoles with a lossless
  70 Ω quarter-wave phase line (turnstile); published generic M2
  EB-432/RK70CM 70 cm, derived M2 EB-144/RK2M 2 m, and Cebik 50.5 MHz
  presets; variant-aware reference-scaled/heuristic estimator; family
  optimizer with common objectives plus maximum CP gain and minimum axial
  ratio (whole-pattern peak metric limitation recorded in the context note);
  elevation/plan scene with dashed phase-line overlay and reflector radial
  inset; reports/BOM rows; EN/ES help/validation; and real `nec2c` 70 cm/2 m
  eggbeater and Cebik turnstile QA with RHCP phase-sign checks and recorded
  matched-condition deltas. Proprietary M2 harness/hub, matching sections,
  feed-line loss, absolute gain/AR claims, and satellite-link guarantees are
  explicitly out of scope.
- **Schema and packaging:** additive payloads for schemas 83, 84, and 85 with
  82->83, 83->84, and 84->85 migrations, round-trip/old-project loading, and
  the example container regenerated at schema 85. Container version remains 2;
  no solver default or existing-family numerical reference changed.
- **Documentation and evidence:** updated domain/architecture/estimator/
  evidence/validation/user-guide/status/backlog/roadmap/changelog/QA records;
  CW4–CW6 evidence rows and claim-to-test links; `VALIDATION_PLAN.md` table
  regenerated from the registry.

## Validation

- Full gate with `NEC2C=... ANTENNADESK_REQUIRE_SOLVER=1` and branch coverage:
  **6,745 passed, 1 skipped** (the Windows-only console-hiding check);
  **245 solver-marked tests** collected and executed under the strict gate.
- Coverage: **31/31 floors** — total **89.79%**, domain **91.68%**,
  simulation **90.73%**, persistence **95.86%**, application **91.84%**,
  importers **92.44%**, reporting **94.71%**, UI **87.99%**, and
  `main_window.py` **77.10%**.
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- Real `nec2c` CW4 K9AY 160/80 m RDF/termination-sweep and Flag/Pennant RDF
  tests, CW5 I3RKE/Antentop two/four-band and ideal-trap stability/
  resistance tests, and CW6 70 cm/2 m eggbeater and Cebik turnstile tests
  passed.
- Domain geometry/presets, schema 83–85 round-trip and migration tests,
  estimator scaling/warning tests, optimizer registry/bounds/field-coverage/
  budget/determinism/Apply Best tests, catalog/editor/dialog/form-unit/
  retranslate/help matrices, geometry scene/golden/layout tests,
  reporting/BOM/wire-schedule tests, and docs/evidence/changelog guards passed.
- UI offscreen automated matrices cover EN/ES labels, help channels, layout
  guards at standard and minimum sizes, and report/export smoke paths.

## Limitations

- The EV1 hardware measurement remains blocked: no VNA/range measurement has
  been recorded, and no reference value was invented.
- The QG1 20-run stability window remains owner CI observation; the tag
  workflow's release preflight still enforces every required check.
- CW4 finite-ground GN 0 approximation differs from EZNEC/QST Sommerfeld for
  near-ground null depth/elevation; transformer, choke, relay, and preamp are
  ideal/not modeled.
- CW5 traps are ideal parallel RLC loads without Q/core/dielectric loss;
  commercial base matching networks, 75 Ω matching lines, and brand geometry
  are not modeled; the four-band 15/10 m case is explicitly poorly matched.
- CW6 uses an ideal 90° feed or lossless phase line; M2 balun/phasing harness,
  hub plate, radial azimuth, matching sections, and feed-line loss are
  unpublished/not modeled; the EB-144 loop cut length is derived, 2 m/70 cm
  turnstile dimensions are heuristic, and no absolute gain, AR, harness-loss,
  or satellite-link accuracy is claimed.
- `v0.26.0` was tagged on release commit `ca7a216` after main CI run
  `49807780226` completed green (14/14 jobs) and Package run `49807780353`
  succeeded; the tag workflow's release preflight passed.

## Local pre-tag packaging

- [x] `antennadesk-0.26.0-py3-none-any.whl`
  (`ab1d884c15a8bdd7605312843829237502a749c1fd806bb8855b791434d3b7c3`);
  clean Python 3.12 venv import, `python -m antennadesk --version`, and
  `python -m antennadesk.ui.app --version` report `0.26.0`; the estimator
  import smoke passes, `--check-solver` reports the local `nec2c`, and the
  offscreen GUI launch runs until the expected timeout (`124`).
- [x] `antennadesk-0.26.0.tar.gz`
  (`d310dee3bfd7d447b0ac74f00a9539811fb3f21d6de597bf02e2a2e042911a92`).
- [x] Native AppImage, Debian, and Windows packages from the tag workflow.
- [x] Tag `v0.26.0` and verify published assets/checksums after CI is green.


## Publication verification (2026-12-16)

The release workflow
[`49811209376`](https://github.com/fsclavo/antenna-desk/actions/runs/49811209376)
completed green for tag `v0.26.0` on commit `ca7a216` and published 12 assets
(six packages plus six `.sha256` files); the release is public
(`isDraft=false`, `isPrerelease=false`). The release preflight passed for
`ca7a216`, all six published package checksums verified locally, and a clean
Python 3.12 virtual environment installed from the published wheel reported
`0.26.0` for the import, `python -m antennadesk --version`, and
`python -m antennadesk.ui.app --version`.

| Asset | SHA-256 |
|---|---|
| `antennadesk-0.26.0-py3-none-any.whl` | `ab1d884c15a8bdd7605312843829237502a749c1fd806bb8855b791434d3b7c3` |
| `antennadesk-0.26.0.tar.gz` | `84ccc697a02d14980582870dd2c8d0497c76ee5a5e6f57866715c3305301158d` |
| `AntennaDesk-0.26.0-x86_64.AppImage` | `20963152ed426bde9f9323cc56e8ca5db8a97be4afc51dd00971e9d4444fd38d` |
| `antennadesk_0.26.0_amd64.deb` | `b33671e6894bc66e3e19dd40e289c526307e497b3d174b08654eb6ac670feb18` |
| `AntennaDesk-0.26.0-windows-x86_64.zip` | `809d81ccdf103c76abd15d537bc7ce6806251b67da41aa905402daa0c5e08ca9` |
| `AntennaDesk-0.26.0-windows-x86_64-setup.exe` | `077b036625d49a63b172a567a665f370863b41d18a9893c4fe080b0841251929` |

- [x] Tag `v0.26.0` and run the release workflow.
- [x] Release is public (`isDraft=false`, `isPrerelease=false`) with 12 assets.
- [x] Download and verify the published wheel/sdist and package checksums.
- [x] Install the published wheel in a clean venv; import and `--version`
  report `0.26.0`.
- [x] The workflow's AppImage, Debian, and Windows frozen/installer smoke tests
  passed.
- [x] Record the published asset checksums in this file.
