# Bundled MoMWire worker (spike B)

**Date:** 2026-12-08

**Status:** Linux and Windows bundles verified; the 0.16.1 accelerator fallback
is fixed in 0.16.2; no-console confirmation recorded for 0.16.2
**Related:** [`MOMWIRE_ADAPTER.md`](MOMWIRE_ADAPTER.md),
[`MW5_PACKAGING.md`](MW5_PACKAGING.md),
[`MW8_DEPENDENCY_POLICY.md`](MW8_DEPENDENCY_POLICY.md)

This spike makes the optional MoMWire solver selectable in the frozen desktop
application, not only in a `uv` source install. `nec2c` remains the default and
MoMWire remains **experimental**; MW3 is waived and no accuracy claim is made.

## Design

The onedir bundle now contains a second executable:

- `AntennaDesk` / `AntennaDesk.exe`: the existing windowed application;
- `momwire-nec2c-bs2` / `momwire-nec2c-bs2.exe`: a console worker built from
  [`packaging/momwire_worker_entry.py`](../packaging/momwire_worker_entry.py),
  calling MoMWire's stock NEC-2 `main()`.

Both executables live in the same `COLLECT` and share `_internal`, so Python,
Qt, NumPy, and SciPy are not duplicated. The worker stays a console process so
its stdin/stdout `NX` protocol works; the application launches it with the
shared Windows `CREATE_NO_WINDOW` flag. `find_momwire()` finds the sibling
executable; `antennadesk --check-momwire` reports the resolved path.

`packaging/antennadesk.spec` imports `collect_all("momwire")` for the worker
analysis. The build scripts require Python 3.12+ and the `solvers` extra; on
3.11 MoMWire cannot be imported and the build fails with an explicit message.

## Linux verification

Built with `NEC2C=spikes/phase0/build/nec2c packaging/build_frozen_bundle.sh`:

| Check | Result |
|---|---|
| Bundle size | **388 MB** (was 339 MB; **+49 MB**) |
| Worker size | 15 MB |
| Worker `-version` | `NEC2 momwire-nec2c-bs2 [sb] 0.102.0` |
| Frozen `--check-momwire` | resolved the sibling worker |
| Adapter smoke through the frozen worker | passed, `Z = 68.544 − 30.450j` |
| License audit | passed; `licenses/momwire-LICENSE` and `scipy-LICENSE*` present |
| Default `AntennaDesk --version` | `0.16.0` (release build) |
| Release gate | 5,185 passed, 1 skipped (Windows-only skip) |

The bundle now includes `_internal/momwire`, `_internal/scipy`, the MoMWire
dist-info, and the license files. The app's main executable is unchanged apart
from the new `--check-momwire` diagnostic and the sibling locator.

## Windows

`packaging/build_windows.ps1` now:

- installs the `solvers` extra for the packaging build;
- builds both executables with the same spec;
- checks `momwire-nec2c-bs2.exe` and runs `-version`;
- runs the adapter smoke through the frozen worker;
- signs the app, worker, and `nec2c.exe` when signing is configured;
- leaves the worker in the bundle root so `find_momwire()` finds it; the NSIS
  installer already includes the whole bundle recursively.

The 0.16.0 tag workflow built the Windows bundle and ran the frozen
`--version`, `--check-solver`, `--check-momwire`, install, and uninstall smoke
tests successfully. The 0.16.2 build fixed the accelerator DLL placement; the
owner confirmed no console window appears, and the release workflow smoke-tests
the installed worker's `--check-accelerator`. The advisory `MoMWire experimental
(Windows)` CI job exercises the source/console-script path, including the
parallel worker pool; it does not replace the frozen-bundle smoke test. A
manual visual desktop check remains optional.

## Windows accelerator fallback (0.16.2)

The 0.16.0/0.16.1 Windows worker ran, but every solve took the pure-Python
path: a single worker process at one core with long runtimes. The worker's
stderr carried the MoMWire warning:

```text
momwire: a compiled accelerator is installed but no variant imported
(tried: avx2, sse2, legacy); falling back to the slower pure-Python path.
```

PyInstaller collected the wheel's vendored `libomp140` and `msvcp140` DLLs into
`_internal/momwire.libs`. The delvewheel `__init__` patch adds that directory
with `os.add_dll_directory`, but the frozen process still did not resolve the
extension's dependencies from it. MoMWire's own frozen-engine recipe avoids
the problem by placing the OpenMP runtime beside the collected `.pyd` files,
where the Windows loader looks first.

The fix:

- `packaging/antennadesk.spec` calls
  `collect_delvewheel_libs_directory("momwire")` and adds the same DLLs with
  destination `momwire`, so `_internal/momwire/` contains `libomp140…dll` and
  `msvcp140…dll` next to `_accelerators_*.pyd`.
- `packaging/momwire_worker_entry.py` exposes `--check-accelerator`, which
  prints the loaded variant and fails on the pure-Python fallback (including
  the per-variant import error when it fails).
- `packaging/build_windows.ps1` and `packaging/build_frozen_bundle.sh` run that
  gate before packaging; the release workflow also runs it from the installed
  Windows bundle. A build can no longer ship a silent pure-Python worker.

The accelerator is still single-threaded per solve. Optimization runs its
solve calls serially in the one resident worker, so the fix removes the
pure-Python penalty but does not parallelize a sweep across cores.

## Decision

B is feasible and is the recommended delivery for the next release:

- include the worker in the desktop bundle on Linux, verified here;
- include it on Windows as well: 0.16.2 fixes accelerator loading and the owner
  confirmed no console window appears;
- keep `nec2c` as the default, the experimental label, and the no-fallback
  rule.

If the Windows bundle fails or the size is unacceptable, fall back to A (the
`uv`-only delivery) without changing the solver policy.

## Reproduce

```bash
NEC2C=spikes/phase0/build/nec2c packaging/build_frozen_bundle.sh
build/pyinstaller-dist/AntennaDesk/AntennaDesk --check-momwire
build/pyinstaller-dist/AntennaDesk/momwire-nec2c-bs2 -version
```

The build requires Python 3.12+ and the `solvers` extra. It is not a runtime
dependency of the main application; it is only a packaging input.
