# AntennaDesk 0.23.0 release QA

- **Version:** `0.23.0`
- **Date prepared:** 2026-12-14
- **Date published:** 2026-12-14
- **Tag:** `v0.23.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.23.0>
- **Workflow:** <https://github.com/fsclavo/antenna-desk/actions/runs/49395255541>
- **Status:** published 2026-12-14
- **Schema:** 80
- **Container:** 2
- **Previous release:** `0.22.0` (2026-12-13)

## Scope

- **QG1–QG3 quality gates:** required-check release preflight, branch/tag
  protection manifest, per-test timeout/faulthandler, combined precision-2
  coverage floors, solver-required gate, duplicate-frequency container
  invariant, a real `nec2c` create→save→reopen→HTML-report acceptance test,
  and the repaired weekly mutation signal with three green CI runs
  (`49386926880`, `49386939731`, `49386952314`) and an enforced 100%
  behavioral threshold over the documented non-behavioral survivor allowlist
  (QA3 closed).
- **UX83 visible product correctness:** report display units for the remaining
  rows and construction notes, as-built/hardware/coil and BOM cost-unit
  conversion, 880×460 minimum window with 1366×768 100/125/150% fit tests,
  Spanish boundary validation messages, and one/other plural forms.
- **PF5 data robustness:** autosave epoch/generation quiescence, pattern-cache
  release on design switch/close, expanded session limit checked from the
  manifest, case-insensitive bundle duplicate rejection, and best-effort
  parent-directory `fsync`.
- **EV1 evidence/convergence:** Cobweb claims reduced to tested resonance,
  resistance, and SWR regression; relative-SWR convergence gate with a refined
  high-Q ladder; structure-corrected finite-ground directivity; ZS6BKW B and
  LPDA provenance split; evidence reference types and claims-to-tests manifest.
- No schema, container-version, solver default, or numerical-reference change.

## Validation

- Full suite with `ANTENNADESK_REQUIRE_SOLVER=1`: **6,141 passed, 1 skipped**
  (the Windows-only console-hiding check).
- Coverage: **31/31 floors**, total **89.67%**, persistence **95.71%**,
  reporting **95.13%**, UI **87.86%**, `main_window.py` **77.32%**.
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- Canonical convergence gate: dipole converged; radial vertical and Yagi
  accepted marginal at the default ladder and converged on the refined ladder.
- Finite-ground power-budget/directivity, Cobweb, ZS6BKW, LPDA, and physical
  invariant solver tests pass.
- Catalog and construction-sheet real modal `exec()` smoke tests pass.
- Docs truth, help/i18n coverage, evidence claims, and quality-gate guards
  pass.
- Release preflight script exercised live: green commit `a0a3273` passed
  10/10 required checks (full CI run `49386719087`: 14/14 jobs green); red
  commit `fafadbf` failed the required Windows 3.12 check.
- Mutation: three consecutive repaired CI runs (`49386926880`, `49386939731`,
  `49386952314`) completed green with 523 total, 429 killed, 94 documented
  non-behavioral survivors, 0 `not checked`, byte-identical artifacts, and a
  100.00% enforced behavioral score; unexplained-survivor and stale-allowlist
  rejection paths are covered by tests.

## Limitations

- The EV1 hardware measurement remains blocked: no VNA/range measurement has
  been recorded, and no reference value was invented.
- The QG1 20-run CI stability window is still accumulating; the tag workflow's
  `release-preflight` enforced the required checks for the release commit
  `b45ee70` in 8 s, and the post-QG1 main CI run `49392425982` passed all 14
  jobs.

## Local pre-tag packaging

- [x] `antennadesk-0.23.0-py3-none-any.whl`
  (`7983759b06d78c65cdff04ac0f4b8f23489a2f14c329fc4a147fda139729b33f`);
  a clean-venv import and `--version` report `0.23.0`.
- [x] `antennadesk-0.23.0.tar.gz`
  (`24779f1bec84fe91a1cae974aeb31bf35915186bb83ce7516cf759aefde235e8`);
  the tag workflow rebuilt the authoritative sdist below.
- [x] Native AppImage, Debian, and Windows packages: the tag workflow built
  them and ran the frozen, installed, and checksum smoke tests.

## Publication verification (2026-12-14)

The release workflow [`49395255541`](https://github.com/fsclavo/antenna-desk/actions/runs/49395255541)
completed green and published 12 assets (six packages plus six `.sha256`
files). The release preflight passed for `b45ee70`, the wheel/sdist and all
package checksums verified locally, and a clean-venv install reports `0.23.0`
for both the import and the module entry point.

| Asset | SHA-256 |
|---|---|
| `antennadesk-0.23.0-py3-none-any.whl` | `7983759b06d78c65cdff04ac0f4b8f23489a2f14c329fc4a147fda139729b33f` |
| `antennadesk-0.23.0.tar.gz` | `94e712014d70c9ff16d1897b219bbe3e0014687cbcb60e277122ab8a71b84a71` |
| `AntennaDesk-0.23.0-x86_64.AppImage` | `5ee68b14e7b8334d7f7f2662cc4e93250bbc16fd037e8de0bc0f3684fdd2ca77` |
| `antennadesk_0.23.0_amd64.deb` | `0ef4ecbae26b40364d65de330f700d757a9b40a7c568872140e151bd13f5370f` |
| `AntennaDesk-0.23.0-windows-x86_64.zip` | `2dbcb5b2f6c1b9841cf7a0424ed9ef8fedba7ce484a6d30c1b3b1f9189d4dd0c` |
| `AntennaDesk-0.23.0-windows-x86_64-setup.exe` | `8037f9103f0bd5c03ff918188a6dd224d7b1df2dca5741bbbf69d3bc20a8f248` |

- [x] Tag `v0.23.0` and run the release workflow.
- [x] Release is public (`isDraft=false`, `isPrerelease=false`) with 12 assets.
- [x] Download and verify the published wheel/sdist and package checksums.
- [x] Install the published wheel in a clean venv; import and `--version`
  report `0.23.0`.
- [x] The workflow's AppImage, Debian, and Windows frozen/installer smoke tests
  passed.
- [x] Record the published asset checksums in this file.
