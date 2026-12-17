# AntennaDesk 0.27.0 release QA

- **Version:** `0.27.0`
- **Date prepared:** 2026-12-17
- **Date published:** 2026-12-17
- **Tag:** `v0.27.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.27.0>
- **Workflow:** <https://github.com/fsclavo/antenna-desk/actions/runs/50164775356>
- **Status:** published 2026-12-17
- **Schema:** 85
- **Container:** 2
- **Previous release:** `0.26.0` (2026-12-16)

## Scope

- **UX82 collapsible geometry panel:** the Geometry pane collapses from a
  chevron in the geometry controls to a slim always-visible Geometry restore
  bar and expands from the bar or **View → Show geometry panel**
  (`Ctrl+Shift+G`); the action, chevron, and bar stay synchronized. Visibility
  and last expanded height persist per user in `UiPreferences` /
  `QSettings` (defaults expanded and 350 px; height clamped to 200–2000 px and
  to the available splitter height while keeping results usable). Toggling
  leaves the project, undo history, dirty flag, design selection, simulation
  state, geometry mode, zoom, exaggeration, and 3D camera untouched.
- **Hidden-state exports:** geometry PNG/SVG/PDF/DXF exports, HTML/PDF
  reports, and the construction sheet remain valid when the pane is collapsed
  or was hidden before first show.
- **Help and documentation:** EN/ES strings and `HELP_MANIFEST` entries cover
  the View action and collapse affordance; user guide, changelog, status, and
  backlog are updated.
- **Unchanged contracts:** no schema, container, solver, geometry-scene,
  report-format, dependency, or numerical-reference change; schema remains 85
  and container version remains 2. No Preferences-dialog control is added.

## Validation

- Full gate with `NEC2C=... ANTENNADESK_REQUIRE_SOLVER=1` and branch coverage:
  **6,777 passed, 1 skipped** (the Windows-only console-hiding check);
  **245 solver-marked tests** collected and executed under the strict gate.
- Coverage: **31/31 floors** — total **89.82%**, domain **91.68%**,
  simulation **90.61%**, persistence **95.86%**, application **91.84%**,
  importers **92.80%**, reporting **94.71%**, UI **88.05%**,
  `main_window.py` **77.50%**, and container **92.30%**.
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- UX82 behavior/preferences/export/help tests, including hidden-before-first-show
  geometry exports, reports, construction-sheet figure images/SVG, `QSettings`
  round-trip/clamp cases, Spanish retranslation, and shortcut synchronization
  passed.
- Offscreen UX82 matrix: 36 combinations (light/dark × English/Spanish ×
  Small/Medium/Large font presets × 1366×768, 1920×965, and 1920×1080) passed
  collapse/expand, restore-bar visibility/size, reclaimed results height, and
  hidden-state export checks.
- Documentation truth, package metadata, and evidence guards passed; the example
  container remains at schema 85.

## Limitations

- Real desktop interactive mouse/hover/touchpad visual QA at 1366×768,
  1920×965, and 1920×1080 remains optional release QA; the offscreen suite
  covers layout invariants, focus/shortcut toggles, exports, and rendering.
- The EV1 hardware measurement remains blocked: no VNA/range measurement has
  been recorded, and no reference value was invented.
- The QG1 20-run stability window remains owner CI observation; the tag
  workflow's release preflight still enforces every required check.
- `v0.27.0` was tagged on release commit `64fb1a52` after main CI run
  `50160883505` completed green (14/14 jobs) and Package run `50160883501`
  succeeded; the tag workflow's release preflight passed.

## Local pre-tag packaging

- [x] `antennadesk-0.27.0-py3-none-any.whl`
  (`58f513f8e6a2da8d67a5a1ddfbff7055aacbfc0dbc70a46c2c6280b274f67738`);
  clean Python 3.12 venv import, `python -m antennadesk --version`, and
  `python -m antennadesk.ui.app --version` report `0.27.0`; `--check-solver`
  reports the local `nec2c`, and the offscreen GUI launch runs until the
  expected timeout (`124`).
- [x] `antennadesk-0.27.0.tar.gz`
  (`93946e7f25922a05df844529e3c85e082fad0db82140486ab41a7811ce6454ed`).
- [x] Native AppImage, Debian, and Windows packages from the tag workflow.
- [x] Tag `v0.27.0` and verify published assets/checksums after CI is green.

## Publication verification (2026-12-17)

The release workflow
[`50164775356`](https://github.com/fsclavo/antenna-desk/actions/runs/50164775356)
completed green for tag `v0.27.0` on commit `64fb1a52` and published 12 assets
(six packages plus six `.sha256` files); the release is public
(`isDraft=false`, `isPrerelease=false`). The release preflight passed for
`64fb1a52`, all six published package checksums verified locally, and a clean
Python 3.12 virtual environment installed from the published wheel reported
`0.27.0` for the import, `python -m antennadesk --version`, and
`python -m antennadesk.ui.app --version`.

| Asset | SHA-256 |
|---|---|
| `antennadesk-0.27.0-py3-none-any.whl` | `58f513f8e6a2da8d67a5a1ddfbff7055aacbfc0dbc70a46c2c6280b274f67738` |
| `antennadesk-0.27.0.tar.gz` | `87ee81f140b03af547c8a9aa4534c76c52020a7ce83c9387aea361fb2155c982` |
| `AntennaDesk-0.27.0-x86_64.AppImage` | `6fc1fc283a139428bd7c589d1c2f66e7b7f902890b06d9aed47f129efb1def10` |
| `antennadesk_0.27.0_amd64.deb` | `6d90124312a88786023bdc358ed26da2552a577b364e46ac994f416ed6e09fcd` |
| `AntennaDesk-0.27.0-windows-x86_64.zip` | `e7ea882a37108de8a64474934095307350d6d3b7d11664c832f24bde6943315b` |
| `AntennaDesk-0.27.0-windows-x86_64-setup.exe` | `7aa52623c2cf32ad3a1c6b8cc74f9422748660b904a269ab52d3b1a49e50975a` |

- [x] Tag `v0.27.0` and run the release workflow.
- [x] Release is public (`isDraft=false`, `isPrerelease=false`) with 12 assets.
- [x] Download and verify the published wheel/sdist and package checksums.
- [x] Install the published wheel in a clean venv; import and `--version`
  report `0.27.0`.
- [x] The workflow's AppImage, Debian, and Windows frozen/installer smoke tests
  passed.
- [x] Record the published asset checksums in this file.
