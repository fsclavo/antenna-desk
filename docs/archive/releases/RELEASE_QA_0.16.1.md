# AntennaDesk 0.16.1 release QA

- **Version:** `0.16.1`
- **Date prepared:** 2026-12-08
- **Tag:** `v0.16.1`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.16.1>
- **Workflow:** <https://github.com/fsclavo/antenna-desk/actions/runs/48076569103>
- **Status:** published 2026-12-08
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

## Local pre-tag packaging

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

## Publication verification (2026-12-08)

The tag workflow completed successfully and published **12 assets** (six
packages and six checksums). The workflow rebuilt the native artifacts; the
published checksums below are authoritative.

| Asset | SHA-256 |
|---|---|
| `antennadesk-0.16.1-py3-none-any.whl` | `0a0d5deaf094268e65d989c290a34e4338b5bf21283e4dc80b0bff11cc018552` |
| `antennadesk-0.16.1.tar.gz` | `42e8fb87dfca900c1364e6383e23d7c609ceef5aeff3b9cc527fe2c2858b0b47` |
| `AntennaDesk-0.16.1-x86_64.AppImage` | `0fb8096027e7f2618f6c28d0a7a6fb35b6a6a5a0f153e9b24b87924c335dabd7` |
| `antennadesk_0.16.1_amd64.deb` | `727014d54a2747ad8780390681126fe43a3e39824b1545ddd7278aaf18041321` |
| `AntennaDesk-0.16.1-windows-x86_64.zip` | `d7b480369aae49d9a1f919a4ec6ea18d8a7d9c59fb952a7c1dd778338b185dbc` |
| `AntennaDesk-0.16.1-windows-x86_64-setup.exe` | `adc423a67b0444eb6904003501a921afb6dd381ce9e95ed14e852e6eef7ff7b6` |

- [x] Tag `v0.16.1` and run the release workflow.
- [x] Verify all six checksums and the GitHub release asset count.
- [x] Install the published wheel in a clean venv; it imports and reports
  `0.16.1`.
- [x] Run the published AppImage and extracted Debian launcher: both report
  `0.16.1` and `--check-momwire` resolves the bundled worker.
- [x] Inspect the published Windows zip: it contains
  `momwire-nec2c-bs2.exe`, `licenses/momwire-LICENSE`, and the SciPy license
  files.
- [x] The Windows tag job ran the frozen `--version`, `--check-solver`, and
  `--check-momwire` smoke tests plus the installer install/uninstall test.
- [ ] On a Windows desktop, verify the installer/portable zip and the
  console-hidden worker behavior.

The locally built artifacts in `dist/` were used for the pre-tag smoke checks;
their hashes differ from the workflow rebuild and are not release checksums.

## Tag CI (2026-12-08)

The tag CI run
[`48076569211`](https://github.com/fsclavo/antenna-desk/actions/runs/48076569211)
is green: Quality, Coverage (**5,182 passed, 3 skipped**), Python
3.11/3.12/3.13, MoMWire Linux/Windows, solver integration, cross-engine, and
benchmarks.

## Notes

- The Windows build smoke logged the MoMWire accelerator fallback warning
  while running the frozen worker; the smoke still passed, and the zip bundles
  `libomp140.x86_64` under `_internal/momwire.libs`. The Windows desktop
  performance/console check remains pending.
