# AntennaDesk 0.16.1 release QA

- **Version:** `0.16.1`
- **Date prepared:** 2026-12-08
- **Tag:** `v0.16.1` (planned)
- **Status:** prepared; not yet tagged or published
- **Schema:** 77
- **Previous release:** `0.16.0` (2026-12-08)

## Scope

- **Unknown-design read fix:** `ReadProject` wraps the `KeyError` from
  `Project.design_by_id()` in `ProjectReadError`, matching the existing
  `ValueError` path.
- **Test/CI follow-up:** MoMWire adapter and read-project coverage, feed-wrapper
  coverage, and a 600 s bound for the main-window UI batches.
- No solver, schema, project-format, or UI behavior changes. The optional
  experimental MoMWire worker and the schema 77 metadata are the same as
  0.16.0.

## Validation

- **Main CI run
  [`48068897693`](https://github.com/fsclavo/antenna-desk/actions/runs/48068897693)
  is green:** Quality, Coverage, Python 3.11/3.12/3.13, MoMWire Linux/Windows,
  solver integration, cross-engine, and benchmarks.
- Coverage gate: **5,182 passed, 3 skipped**; domain 91%, simulation 91%,
  persistence 93%, application 91%, importers 93%, reporting 93%, UI 87%.
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- The new read-project tests cover the success, design-only, load-failure, and
  unknown-design paths.
- MoMWire adapter coverage includes version/warmup/worker failure, malformed
  output, stderr, lock timeout/cancel, and writer errors.

## Local packaging

- [x] `antennadesk-0.16.1-py3-none-any.whl`
  (`af038c758602054ce4c256049450d4396c86096306cc4b64683b14a09a65c78a`).
- [x] `antennadesk-0.16.1.tar.gz`
  (`33babc0928124f4d53faf0defceab085bac3c07ac9335be6908a2319eae74095`).
- [x] `AntennaDesk-0.16.1-x86_64.AppImage`
  (`08a232818b11f2d9df8504e215df1893261ba26b359f0873ded2b191618fbf90`);
  `--version`/`--check-momwire` pass; offscreen launch exits by `timeout`
  (124); checksum verifies.
- [x] `antennadesk_0.16.1_amd64.deb`
  (`3df4fae59473c27dda410aca39ffcf9ba803dd4492fdb72ca7dd48574e594bef`);
  extracted launcher reports `0.16.1`; `--check-momwire` passes; checksum
  verifies.
- [ ] Windows installer and portable zip: the tag workflow builds them and runs
  the frozen `--version`, `--check-solver`, `--check-momwire`, install, and
  uninstall smoke tests. The visual console-hidden check remains pending.

## Publication checklist (pending)

- [ ] Tag `v0.16.1` and run the release workflow.
- [ ] Verify the six published checksums and the release asset count.
- [ ] Smoke-test the Windows installer/portable zip on a Windows desktop,
  including the console-hidden worker behavior.

The locally built artifacts are pre-tag checks; the tag workflow rebuilds the
native packages and its checksums are authoritative.
