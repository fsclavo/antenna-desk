# AntennaDesk 0.18.0 release QA

- **Version:** `0.18.0`
- **Date prepared:** 2026-12-09
- **Tag:** `v0.18.0`
- **Release:** TBD
- **Workflow:** TBD
- **Status:** prepared 2026-12-09
- **Schema:** 77
- **Previous release:** `0.17.0` (2026-12-08)

## Scope

- **UX63–UX68 tool-dialog layout:** `ToolDialogFrame` with a scrollable body,
  pinned footer, and screen clamp; family optimizer Configuration / Results /
  Diagnostics; one consolidated result table with dynamic columns, selection
  detail, and an optional Pareto filter; element, length, and synthesis
  optimizers on the shared frame; eleven additional high-risk tool dialogs
  migrated; a 43-dialog registry and 29-family plus HexBeam-band matrix.
- **Evaluation scope overlay fix:** the `Evaluation scope` label is a normal
  form row under the evaluation mode and stays inside the Configuration page.
- **QA1 property expansion:** container determinism and malformed entries,
  schemas 59–76, segmentation, optimizer determinism/bounds, and two-port/link
  invariants. The optimizer determinism property filters bounds below the
  ADR-0046 non-degeneracy floor.
- **QA2 boundary fault matrix:** reusable save/fsync/spawn fault helpers and
  deterministic coverage for ENOSPC/fsync save failures, truncated containers,
  nec2c spawn failure, and corrupt VNA/Touchstone input.
- **QA3 mutation baseline:** `frequency_scale.py` added to the mutation scope,
  antenna modules copied individually to avoid overwriting the mutated
  `dipole.py`, 523 mutants / 429 killed / 94 survived, and every survivor
  classified as message/name/typing-only, equivalent, or a defensive guard.
  The weekly job remains report-only until three stable runs.
- No schema, project-format, solver, report-format, default-solver, or
  numerical-reference change. `nec2c` remains the default and MoMWire remains
  experimental.

## Validation

- Full suite: **5,420 passed, 1 skipped** (the Windows-only console-hiding
  check) in 540.44 s.
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- Main CI run
  [`48209467561`](https://github.com/fsclavo/antenna-desk/actions/runs/48209467561)
  is fully green.
- Package run
  [`48209467396`](https://github.com/fsclavo/antenna-desk/actions/runs/48209467396)
  is green.

## Limitations

- QA3 has no enforced mutation threshold yet; it needs three consecutive stable
  weekly runs.
- The mutation score excludes documented message-only/name-only, typing-only,
  equivalent, and defensive survivors.
- No new numerical reference, accuracy claim, schema, or solver behavior is
  included in this release.
- Tool-dialog light/dark and 125%/150% visual checks remain the recorded manual
  QA evidence; no new manual desktop sweep was performed for this tag.

## Local pre-tag packaging

- [x] `antennadesk-0.18.0-py3-none-any.whl`
  (`91b5dbef656ccaa20a11879a71f3f964e925d31ec40792732c8cbb7e847b5f83`);
  clean-venv import reports `0.18.0`.
- [x] `antennadesk-0.18.0.tar.gz`
  (`669b8e4f57b2c2696426738bf252e60f4952ecd7fdff705c1bcd1e68280c8745`).
- [x] `AntennaDesk-0.18.0-x86_64.AppImage`
  (`622ae8a778402670307b456fb5553be3e7a3c2ebc8ffccb1737e9d9ce5db296f`);
  `--version` reports `0.18.0`; `--check-solver` and `--check-momwire` resolve
  the bundled binaries; the extracted worker reports
  `MoMWire 0.102.0 accelerator: avx2`.
- [x] `antennadesk_0.18.0_amd64.deb`
  (`ecab31dbdb0b009a499e6b3d7a8b009ecbe3f24ed52e7779e5fb0cf9323cba7f`);
  extracted launcher reports `0.18.0`; both bundled binaries resolve; the
  worker reports avx2.
- [ ] Windows installer and portable zip: the tag workflow builds them and runs
  the frozen and installed smoke tests.

The locally built artifacts are pre-tag checks; the tag workflow rebuilds the
native packages and its checksums are authoritative.

## Publication verification (2026-12-09)

TBD.

## Tag CI (2026-12-09)

TBD.
