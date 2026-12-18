# AntennaDesk 0.28.0 release QA

- **Version:** `0.28.0`
- **Date prepared:** 2026-12-18
- **Date published:** 2026-12-18
- **Tag:** `v0.28.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.28.0>
- **Workflow:** <https://github.com/fsclavo/antenna-desk/actions/runs/50411550140>
- **Status:** published 2026-12-18
- **Schema:** 86
- **Container:** 2
- **Previous release:** `0.27.0` (2026-12-17)

## Scope

- **Yagi gamma-match evaluation and experimental scope (GM1–GM6):**
  decision A keeps the equivalent L/Pi/T matching network as the product path
  and adds the full-wave gamma match only as an explicitly experimental,
  MoMWire-only option. Evidence is **B** for the Cebik 28 MHz published-model
  comparator and **C** for the product geometry/optimizer/feed/segmentation/UI;
  there is no measured gamma reference, no level A claim, and no accuracy
  claim. The 18-case GM1 sweep was deterministic with no refusals and no case
  within the gamma cross-engine tolerance (5 Ω / 0.3 dB / 0.05 AGT), with the
  persistent NEC-4/corrected-MININEC method split documented.
- **Gamma domain geometry and schema 86 (GM2):** `YagiMatchType.GAMMA`,
  positive `match_rod_diameter_m`/`match_capacitance_f` heuristic defaults,
  canonical split driven element, gamma rod, center/far connectors, feed on
  `gamma-connector-center`, and a managed series capacitor load; additive
  schema-86 fields, 85->86 migration, round-trip, validation, vertical rotation,
  mast/guy clearance, and regenerated example container.
- **Gamma UI, scene, help, feed connection, and reports (GM3):** experimental
  gamma selector and conditional fields with units/validation and EN/ES labels,
  help, and manifest; canonical scene wires/default view/summary; constructive
  `FeedTopology.GAMMA` detail/schematic; design-summary, construction-sheet,
  HTML/PDF, ZIP, wire-schedule, and BOM CSV rows with the experimental/
  MoMWire-only/no-measured-reference limitation.
- **Gamma solver policy, gating, segmentation, and identity (GM4):**
  `FULL_WAVE_GAMMA_MATCH` model requirement, MoMWire capability, explicit
  `nec2c` rejection before solving with no switch or fallback, MoMWire
  experimental `bs2` warning, fixed junction-aligned gamma segmentation
  preserved through model quality, solver-switch cache/comparison invalidation,
  and solver name/version/basis/engine/experimental identity in results,
  reports, and CSV.
- **Gamma optimizer and numerical QA (GM5):** bounded rod length, spacing, rod
  diameter, and series capacitance with length, spacing, positivity, and
  mast/guy collision constraints; fixed segmentation; deterministic Cebik
  convergence/sensitivity and invalid-candidate rejection; UI solver-policy
  gates; Apply Best; real `nec2c` pre-solve rejection; and optional real
  MoMWire deterministic QA.
- **Evidence, documentation, QA, and closure (GM6):** B/C evidence recorded in
  the registry and EN/ES text; validation plan, evidence audit, user guide,
  domain model, roadmap, backlog, ADR-0036/0060/0069, geometry presentation,
  changelog, and status updated; offscreen EN/ES × light/dark × 125%/150%
  gamma QA matrix (32 valid screenshots) passed; gamma-match track closed.
- **Unchanged contracts:** `nec2c` remains the default solver; no per-antenna
  solver preference, silent fallback, solver mixing, catalog route, new runtime
  dependency, or numerical reference was added. Container version remains 2;
  schema is 86.

## Validation

- Full gate with `NEC2C=... ANTENNADESK_REQUIRE_SOLVER=1` and branch coverage:
  **6,883 passed, 1 skipped** (the Windows-only console-hiding check);
  **246 solver-marked tests** collected and executed under the strict gate.
- Coverage: **31/31 floors** — total **89.89%**, domain **91.73%**,
  simulation **91.18%**, persistence **95.88%**, application **92.00%**,
  importers **92.68%**, reporting **94.76%**, UI **88.10%**,
  `main_window.py` **77.78%**, and container **92.30%**.
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- `uv lock --check` — pass.
- Documentation truth, changelog, quality-gate meta-guards, evidence registry,
  and generated evidence-table idempotence — pass.
- Offscreen QA matrix: 8 combinations (light/dark × EN/ES at 125% and 150%),
  covering the Yagi gamma editor, feed-connection detail, family optimizer
  dialog, and main-window gamma form/scene; 32 valid screenshots and all
  localized/format/rendering assertions passed.
- Clean Python 3.12 virtual environment installed from the built wheel:
  import, `python -m antennadesk --version`, and
  `python -m antennadesk.ui.app --version` report `0.28.0`; `--check-solver`
  reports the local `nec2c`; the offscreen GUI launch runs until the expected
  timeout (`124`).
- Example container remains at schema 86; package metadata reports `0.28.0`.

## Limitations

- Real desktop interactive visual QA at 125%/150% remains optional release QA;
  the offscreen matrix covers layout, localization, rendering, and core
  assertions.
- Gamma evidence remains B/C: a measured gamma reference is required before any
  level A or accuracy claim. Connector plates, capacitor ESR, shorting-bar
  geometry, balun/common-mode behavior, and coax shield radiation are not
  modeled.
- EV1 hardware measurement remains blocked on a VNA/range and documented
  installation; DP5, DL8, the measured broadband splitter, and FP1 variants
  remain blocked/deferred.
- GPG/Authenticode signing remains optional and deferred; published artifacts
  are unsigned with SHA-256 checksums.
- CI run `50407794122` on release commit `3558cc7d` completed green after a
  one-off Windows 3.12 offscreen timeout in `tests/ui/test_recovery_flow.py`;
  the failed job was rerun and passed without code changes. The Package run
  `50407794096` also completed green.

## Local pre-tag packaging

- [x] `antennadesk-0.28.0-py3-none-any.whl`
  (`3ffe912528c694198f3fc931dd8b3e3adf12d2a44845a72a27d054d01cc542a1`);
  clean Python 3.12 venv import, `python -m antennadesk --version`, and
  `python -m antennadesk.ui.app --version` report `0.28.0`; `--check-solver`
  reports the local `nec2c`; the offscreen GUI launch runs until the expected
  timeout (`124`).
- [x] `antennadesk-0.28.0.tar.gz`
  (`c30251601cace215dce14da72d19f8084e333df57677a4085dc3cb8316d6070b`).
- [x] Native AppImage, Debian, and Windows packages from the tag workflow.
- [x] Tag `v0.28.0` and verify published assets/checksums after CI is green.

## Publication verification (2026-12-18)

The release workflow
[`50411550140`](https://github.com/fsclavo/antenna-desk/actions/runs/50411550140)
completed green for tag `v0.28.0` on commit `3558cc7d` and published 12 assets
(six packages plus six `.sha256` files); the release is public
(`isDraft=false`, `isPrerelease=false`). The release preflight passed for
`3558cc7d`, all six published package checksums verified locally, and a clean
Python 3.12 virtual environment installed from the published wheel reported
`0.28.0` for the import, `python -m antennadesk --version`, and
`python -m antennadesk.ui.app --version`; `--check-solver` reported the local
`nec2c`, and the offscreen GUI launch timed out as expected (`124`). The
workflow's AppImage, Debian, and Windows frozen/installer smoke tests passed.

| Asset | SHA-256 |
|---|---|
| `antennadesk-0.28.0-py3-none-any.whl` | `3ffe912528c694198f3fc931dd8b3e3adf12d2a44845a72a27d054d01cc542a1` |
| `antennadesk-0.28.0.tar.gz` | `5a82f35ac5df58c7e5e5fc791006e9d95438900fec50afcff016523956326a28` |
| `AntennaDesk-0.28.0-x86_64.AppImage` | `05b8bc9e64c7a567ffc283d34864790ca800741c8454c8d63dd5b425408e77f2` |
| `antennadesk_0.28.0_amd64.deb` | `b7717710b17560d85d45d1d6758eec156c355638c9088722da14f9a65df6f8dc` |
| `AntennaDesk-0.28.0-windows-x86_64.zip` | `00219a8b46ad91a9c2026c988ac9c86904317e851a88aa5c469729cd277f4c75` |
| `AntennaDesk-0.28.0-windows-x86_64-setup.exe` | `1ae2611d9bc6c64bbaaf9bd70b03fabf5a1d6ca66b56025b0957784f0ef1fff8` |

- [x] Tag `v0.28.0` and run the release workflow.
- [x] Release is public (`isDraft=false`, `isPrerelease=false`) with 12 assets.
- [x] Download and verify the published wheel/sdist and package checksums.
- [x] Install the published wheel in a clean venv; import and `--version`
  report `0.28.0`.
- [x] The workflow's AppImage, Debian, and Windows frozen/installer smoke tests
  passed.
- [x] Record the published asset checksums in this file.
