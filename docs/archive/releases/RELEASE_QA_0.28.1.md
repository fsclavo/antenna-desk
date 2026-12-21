# AntennaDesk 0.28.1 release QA

- **Version:** `0.28.1`
- **Date prepared:** 2026-12-21
- **Date published:** 2026-12-21
- **Tag:** `v0.28.1`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.28.1>
- **Workflow:** <https://github.com/fsclavo/antenna-desk/actions/runs/50871262958>
- **Status:** published 2026-12-21
- **Schema:** 86
- **Container:** 2
- **Previous release:** `0.28.0` (2026-12-18)

## Scope

- **Windows CI UI test batch hardening:** isolated
  `tests/ui/test_recovery_flow.py` in its own 180 s CI batch, ran each
  `tests/ui/test_main_window_*.py` file in its own 180 s process, and split the
  remaining general UI files into bounded batches of at most 8 files per 240 s
  process after repeated Windows 3.12 offscreen stalls during the 0.28.0
  release-preparation and follow-up CI runs. Added quality-gate meta-guards in
  `tests/unit/test_quality_gates.py` and documented the batches in
  `docs/QUALITY_GATES.md`. Tests still run on every platform.
- **Mutation survivor refresh:** added `DesignIntent` tests for
  `trapped_vertical_bands_hz` 1/5-band rejection, non-positive/duplicate-band
  rejection, and sorted-float normalization. Re-audited the allowlist after
  CW4–CW6 added `DesignIntent` fields and shifted positional mutant ids: the
  current 109 documented non-behavioral survivors are 104
  message/name/typing-only, 2 equivalent, and 3 defensive guards.
  `scripts/check_mutation_results.py` now also rejects allowlist entries that
  are not survivors in the artifact. Fresh local mutation baseline: 562 total,
  453 killed, 109 survived, 0 `not checked`, 100.00% behavioral score; CI
  Mutation run `50828306044` passed with the same counts.
- **Unchanged contracts:** no product/UI/solver behavior, schema, container,
  report-format, dependency, or numerical-reference change; `nec2c` remains the
  default solver, schema remains 86, and container version remains 2.

## Validation

- Full gate with `NEC2C=... ANTENNADESK_REQUIRE_SOLVER=1` and branch coverage:
  **6,890 passed, 1 skipped** (the skip is the Windows-only console-hiding
  check); **246 solver-marked tests** collected and executed under the strict
  gate.
- Coverage: **31/31 floors** — total **89.90%**, domain **91.75%**,
  simulation **91.18%**, persistence **95.88%**, application **92.00%**,
  importers **92.80%**, reporting **94.76%**, UI **88.10%**,
  `main_window.py` **77.78%**, and container **92.30%**.
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- `uv lock --check` — pass.
- Documentation truth, changelog, quality-gate meta-guards, evidence registry,
  and mutation tests — pass.
- Mutation artifact validator accepts the fresh 562/453/109/0 artifact with
  100.00% behavioral score and 109 documented exclusions; the CI Mutation run
  `50828306044` on commit `657bbe22` passed.
- Clean Python 3.12 virtual environment installed from the built wheel:
  import, `python -m antennadesk --version`, and
  `python -m antennadesk.ui.app --version` report `0.28.1`; `--check-solver`
  reports the local `nec2c`; the offscreen GUI launch runs until the expected
  timeout (`124`).
- Example container remains at schema 86; package metadata reports `0.28.1`.

## Limitations

- Real desktop interactive visual QA remains optional; this release changes no
  UI behavior, and the offscreen UI suite plus CI batches cover the regression
  surface.
- EV1 hardware measurement remains blocked on a VNA/range and documented
  installation; gamma evidence remains B/C with no measured gamma reference.
- GPG/Authenticode signing remains optional and deferred; published artifacts
  are unsigned with SHA-256 checksums.
- The QG1 20-run stability window remains owner CI observation; Windows
  offscreen recovery-flow tests can still sporadically stall during main-window
  construction, now bounded to their own 180 s batch, and the tag workflow's
  release preflight still enforces every required check.
- Required CI run `50866087831` on release commit `e91d36b5` failed once in
  `Tests (windows-latest, Python 3.13)` with an offscreen timeout in
  `tests/ui/test_recovery_flow.py`; the failed job was rerun and passed without
  code changes, and the Package run `50866087819` passed.

## Local pre-tag packaging

- [x] `antennadesk-0.28.1-py3-none-any.whl`
  (`39360ea8eaf68053b5e27865eeff589b82663d9358d3973268d6ae97e049618f`);
  clean Python 3.12 venv import, `python -m antennadesk --version`, and
  `python -m antennadesk.ui.app --version` report `0.28.1`; `--check-solver`
  reports the local `nec2c`; the offscreen GUI launch runs until the expected
  timeout (`124`).
- [x] `antennadesk-0.28.1.tar.gz`
  (`49007f49888fa6a27f30209265ed01b3429731276d103cf84def84dd86ee244c`).
- [x] Native AppImage, Debian, and Windows packages from the tag workflow.
- [x] Tag `v0.28.1` and verify published assets/checksums after CI is green.

## Publication verification (2026-12-21)

The release workflow
[`50871262958`](https://github.com/fsclavo/antenna-desk/actions/runs/50871262958)
completed green for tag `v0.28.1` on commit `e91d36b5` and published 12 assets
(six packages plus six `.sha256` files); the release is public
(`isDraft=false`, `isPrerelease=false`). The release preflight passed for
`e91d36b5`, all six published package checksums verified locally, and a clean
Python 3.12 virtual environment installed from the published wheel reported
`0.28.1` for the import, `python -m antennadesk --version`, and
`python -m antennadesk.ui.app --version`; `--check-solver` reported the local
`nec2c`, and the offscreen GUI launch timed out as expected (`124`). The
workflow's AppImage, Debian, and Windows frozen/installer smoke tests passed.

| Asset | SHA-256 |
|---|---|
| `antennadesk-0.28.1-py3-none-any.whl` | `39360ea8eaf68053b5e27865eeff589b82663d9358d3973268d6ae97e049618f` |
| `antennadesk-0.28.1.tar.gz` | `70cbfaad226150f76bde40c1581f8986d6f6b4d69d535b80262ce8f4c3180ab7` |
| `AntennaDesk-0.28.1-x86_64.AppImage` | `cc44da6ddd56e7c01886198e0453119443c2ae2ce0448fd47b401a1612a44550` |
| `antennadesk_0.28.1_amd64.deb` | `2076930e4d1bcd84d024df7ed09f26d438f437f1ddfe50e3e7d6478126ad5f2b` |
| `AntennaDesk-0.28.1-windows-x86_64.zip` | `0403ed4b27eac0ec3d54216a472248b6d6d4c709e2433114ca6ee566a50047b2` |
| `AntennaDesk-0.28.1-windows-x86_64-setup.exe` | `94051bf82668e44594ec8039046b5e951af26b155464079ef801aae4e569d746` |

- [x] Tag `v0.28.1` and run the release workflow.
- [x] Release is public (`isDraft=false`, `isPrerelease=false`) with 12 assets.
- [x] Download and verify the published wheel/sdist and package checksums.
- [x] Install the published wheel in a clean venv; import and `--version`
  report `0.28.1`.
- [x] The workflow's AppImage, Debian, and Windows frozen/installer smoke tests
  passed.
- [x] Record the published asset checksums in this file.
