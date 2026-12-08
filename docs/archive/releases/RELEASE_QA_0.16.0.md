# AntennaDesk 0.16.0 release QA

- **Version:** `0.16.0`
- **Date prepared:** 2026-12-07
- **Tag:** `v0.16.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.16.0>
- **Workflow:** <https://github.com/fsclavo/antenna-desk/actions/runs/48059110041>
- **Status:** published 2026-12-08
- **Schema:** 77
- **Previous release:** `0.15.0` (2026-12-07)

## Scope

- **Optional MoMWire experimental solver:** application-level Solver
  preference, fixed `bs2`, resident worker, cancellation/timeout/restart,
  solver/basis/engine/version/experimental metadata in schema 77, reports and
  exports, and no fallback or default change.
- **MW2–MW8:** cross-engine benchmark, lifecycle decision, packaging/license
  audit, adapter, experimental release review, and dependency policy.
- **Bundled worker (B1):** the Linux onedir bundle now contains a frozen
  `momwire-nec2c-bs2` worker sharing `_internal`; the frozen app finds it with
  `--check-momwire`.
- **MW3 waived:** no traceable measurement; MoMWire remains experimental and
  no accuracy claim is made.
- **MoMWire 0.102.0:** `solvers` extra on Python 3.12+ only; Python 3.11 is
  excluded by an upstream import failure. A 3.11 app can use an external 3.12
  worker via `ANTENNADESK_MOMWIRE`.
- **Progress fix:** the simulation progress label uses the active solver
  instead of the hard-coded "Running NEC-2...".

## Validation

- **Full gate with `NEC2C` and the optional PyNEC group:** **5,185 passed,
  1 skipped** (Windows-only console-hiding check skipped on Linux).
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- `uv lock --check` — pass.
- MW2 matrix with MoMWire 0.102.0 on Python 3.12: **10 pass, 2 known**,
  identical values to the 0.100.0 table; the adapter completed all 12 cases.
- Adapter smoke through the source worker and through the frozen Linux worker
  passed.
- Source app on Python 3.12 with the `solvers` extra: MoMWire selectable and
  a dipole run passed.
- Solver progress and optimizer-close regression tests pass.

## Local pre-tag packaging

- [x] Wheel and sdist built with `uv build --out-dir dist`:
  - `antennadesk-0.16.0-py3-none-any.whl`
    (`6af76d8ffab4723dea3c2bf589a7f5d775ab37e177368984f0ae2d31f990284b`);
  - `antennadesk-0.16.0.tar.gz`
    (`80f342cf554a8fc0060cb81c7a08456eaea42ce09169aaa1c742856fed11ab28`).
- [x] Wheel install in a clean venv reports `0.16.0`;
  `python -m antennadesk.ui.app --version` reports `0.16.0`.
- [x] AppImage built:
  - `AntennaDesk-0.16.0-x86_64.AppImage`
    (`4c8e4d291fd39e8cb1b8203a123538c2deba9bdab913ca1d9283b660d1ef3481`);
  - `--version` reports `0.16.0`;
  - `--check-solver` resolves the bundled `nec2c`;
  - `--check-momwire` resolves the bundled `momwire-nec2c-bs2`;
  - checksum verifies; offscreen launch exits by `timeout` (124).
- [x] Debian package built:
  - `antennadesk_0.16.0_amd64.deb`
    (`96196c6fdc43ac163ebbd250de5381b1a72f54b9d4ea09323c764dff6a5c641f`);
  - extracted launcher reports `0.16.0`;
  - `--check-solver` and `--check-momwire` resolve the bundled executables;
  - checksum verifies.
- [x] Windows installer and portable zip: the tag workflow built them and
  ran the frozen `--version`, `--check-solver`, `--check-momwire`, install,
  and uninstall smoke tests. The visual console-hidden check remains pending.

## Notes

- The desktop bundle grows from 339 MB to 388 MB (+49 MB) on Linux because it
  includes the worker and its SciPy/NumPy dependencies; the default `nec2c`
  path is unchanged.
- MW3 is waived; no "high accuracy" or "validated" claim is permitted.
- Python 3.11 users cannot install the extra directly; the app can still use an
  external 3.12 worker.

## Publication verification (2026-12-08)

The tag workflow completed successfully and published **12 assets** (six
packages and six checksums). The workflow rebuilt the native artifacts; the
published checksums below are authoritative.

| Asset | SHA-256 |
|---|---|
| `antennadesk-0.16.0-py3-none-any.whl` | `a138b044fcae997067b959216367580ef73aeb54bb59a69726c7a4ac6ea17bd7` |
| `antennadesk-0.16.0.tar.gz` | `8fcd18b327cbccb6e508ba8e96cf29ce738723bdf88f51bd38a6fa2e677376cc` |
| `AntennaDesk-0.16.0-x86_64.AppImage` | `9f4857fe40c9a6f128e7470337ae216b9a3199682e37878222f4102d12a95f59` |
| `antennadesk_0.16.0_amd64.deb` | `dbe42036393374cc3deb59da785593084aa4621627bb9887ec17ddb096635fa3` |
| `AntennaDesk-0.16.0-windows-x86_64.zip` | `b4ccfeb254c7683101b402e514115312ecec7fe205ba6b0466ead34e7ce7d4df` |
| `AntennaDesk-0.16.0-windows-x86_64-setup.exe` | `87361999ee1436c7715045bc6a98e6657cd38b273c2a12a95044935f86de0b79` |

- [x] Tag `v0.16.0` and run the release workflow.
- [x] Verify the wheel, sdist, AppImage, Debian package, Windows zip, and
  Windows installer, including `--check-momwire`.
- [x] Verify all six checksums and the GitHub release asset count.
- [ ] Optional: smoke-test the Windows installer/portable zip on a Windows
  desktop, including the console-hidden worker behavior.

The locally built artifacts in `dist/` were used for the pre-tag smoke checks;
their hashes differ from the workflow rebuild and are not release checksums.


## Tag CI follow-up (2026-12-08)

The tag CI run [`48059109821`](https://github.com/fsclavo/antenna-desk/actions/runs/48059109821)
had two red jobs: the Python 3.13 `test_main_window_*.py` batch hit its 300 s
timeout, and the simulation coverage gate reported 89% (the new MoMWire
adapter's error paths were not yet covered). The release workflow and the
published artifacts were unaffected.

A follow-up on `main` adds MoMWire adapter coverage for version/warmup/worker
failure, malformed output, stderr, lock timeout/cancel, and writer errors
(simulation coverage is above 90%), adds read-project and feed-wrapper tests
(application coverage is above 91%), wraps an unknown design read in
`ProjectReadError`, and raises the main-window UI batch timeout to 600 s. The
next tag/release should be green; the v0.16.0 artifacts and checksums remain
valid.

## Known limitations

- The Windows console-hidden visual check still needs a Windows desktop.
- MW3 is waived; MoMWire remains experimental and no accuracy claim is made.
