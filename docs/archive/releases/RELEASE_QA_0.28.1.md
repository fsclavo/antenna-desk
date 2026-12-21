# AntennaDesk 0.28.1 release QA

- **Version:** `0.28.1`
- **Date prepared:** 2026-12-21
- **Date published:** pending
- **Tag:** `v0.28.1` (pending)
- **Release:** pending
- **Workflow:** pending
- **Status:** prepared 2026-12-21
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
- The QG1 20-run stability window remains owner CI observation; the tag
  workflow's release preflight still enforces every required check.
- `0.28.1` is prepared but not tagged until the pushed release commit has green
  required checks and the release preflight passes.

## Local pre-tag packaging

- [x] `antennadesk-0.28.1-py3-none-any.whl`
  (`39360ea8eaf68053b5e27865eeff589b82663d9358d3973268d6ae97e049618f`);
  clean Python 3.12 venv import, `python -m antennadesk --version`, and
  `python -m antennadesk.ui.app --version` report `0.28.1`; `--check-solver`
  reports the local `nec2c`; the offscreen GUI launch runs until the expected
  timeout (`124`).
- [x] `antennadesk-0.28.1.tar.gz`
  (`49007f49888fa6a27f30209265ed01b3429731276d103cf84def84dd86ee244c`).
- [ ] Native AppImage, Debian, and Windows packages from the tag workflow.
- [ ] Tag `v0.28.1` and verify published assets/checksums after CI is green.

## Publication verification

Pending tag, release workflow, published asset checksums, and clean-venv
installation from the published wheel.
