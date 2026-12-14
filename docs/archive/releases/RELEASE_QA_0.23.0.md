# AntennaDesk 0.23.0 release QA

- **Version:** `0.23.0`
- **Date prepared:** 2026-12-14
- **Date published:** pending
- **Tag:** `v0.23.0`
- **Release:** pending
- **Workflow:** pending
- **Status:** prepared 2026-12-14; remote CI/preflight pending
- **Schema:** 80
- **Container:** 2
- **Previous release:** `0.22.0` (2026-12-13)

## Scope

- **QG1–QG3 quality gates:** required-check release preflight, branch/tag
  protection manifest, per-test timeout/faulthandler, combined precision-2
  coverage floors, solver-required gate, duplicate-frequency container
  invariant, and a real `nec2c` create→save→reopen→HTML-report acceptance test.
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

- Full suite with `ANTENNADESK_REQUIRE_SOLVER=1`: **6,138 passed, 1 skipped**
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

## Limitations

- The EV1 hardware measurement remains blocked: no VNA/range measurement has
  been recorded, and no reference value was invented.
- The QG1 20-run stability window and tag dry-run and the QG2 three-run CI
  mutation threshold are still owner CI verification.
- `0.23.0` is prepared but not tagged until the pushed release commit has green
  required checks.

## Local pre-tag packaging

- [x] `antennadesk-0.23.0-py3-none-any.whl`
  (`7983759b06d78c65cdff04ac0f4b8f23489a2f14c329fc4a147fda139729b33f`);
  a clean-venv import and `--version` report `0.23.0`.
- [x] `antennadesk-0.23.0.tar.gz`
  (`24779f1bec84fe91a1cae974aeb31bf35915186bb83ce7516cf759aefde235e8`).
- [ ] Native AppImage, Debian, and Windows packages from the tag workflow.
