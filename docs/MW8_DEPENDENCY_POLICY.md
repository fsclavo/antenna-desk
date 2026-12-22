# MoMWire dependency maintenance and update policy (MW8)

**Date:** 2026-12-07

**Status:** complete; 0.102.0 update verified
**Related:** [`ADR-0063`](ADR/0063-solver-strategy-and-evidence.md), amendment 13;
[`MW5_PACKAGING.md`](MW5_PACKAGING.md), [`MOMWIRE_ADAPTER.md`](MOMWIRE_ADAPTER.md)

MoMWire remains an optional experimental solver. This policy keeps the default
`nec2c` path stable while allowing reviewed MoMWire updates.

## Version policy

```toml
[project.optional-dependencies]
solvers = [
    "momwire>=0.100.0,<0.200; python_version >= '3.12'",
]
```

- The compatible range is **`>=0.100.0,<0.200`** on **Python 3.12+**.
- `uv.lock` pins the exact selected version; currently **0.102.0** on 3.12+.
- **Python 3.11 is excluded from the extra.** Both 0.100.0 and 0.102.0 fail to
  import on 3.11 with
  `ValueError: mutable default <class 'mappingproxy'> ... wire_conductivity`
  in `momwire/deck/_nec5.py`. This is upstream and not patched here.
- A 3.11 application can still use an external 3.12 worker by setting
  `ANTENNADESK_MOMWIRE` to a 3.12 environment's `momwire-nec2c-bs2`. The app
  itself stays on 3.11; only the worker runs on 3.12.
- A major update (1.0+) is ignored by Dependabot and requires a deliberate
  range review. Minor/patch updates are proposed but never auto-merged.

## Update workflow

1. Dependabot opens a `momwire` group update (weekly, no auto-merge).
2. Review the upstream release notes for the console script name, `-version`
   output, `NX` framing, wheels, accelerators, license, and Python support.
3. Update the lock explicitly:
   ```bash
   uv lock --upgrade-package momwire
   uv sync --extra solvers --python 3.12
   ```
4. Run the cross-engine matrix and the adapter smoke on a 3.12 environment:
   ```bash
   MOMWIRE_PYTHON=.venv/bin/python \
   NEC2C=spikes/phase0/build/nec2c \
     uv run python scripts/benchmark_solver_engines.py \
       --check-determinism --fail-on-failures
   ANTENNADESK_MOMWIRE=.venv/bin/momwire-nec2c-bs2 \
     uv run python scripts/momwire_adapter_smoke.py
   ```
5. Run the full project gate and the packaging/license checks. A size or
   license change updates `MW5_PACKAGING.md`/`THIRD_PARTY_NOTICES.md`.
6. Merge only with the `MoMWire experimental (Linux)` and
   `MoMWire experimental (Windows)` jobs green. Those jobs are advisory for
   ordinary PRs; they are **mandatory review evidence** for a MoMWire update.

## CI

`.github/workflows/ci.yml` adds two `continue-on-error: true` jobs:

- **MoMWire experimental (Linux)** on Python 3.12: builds `nec2c`, syncs the
  `solvers` extra, runs the MW2 matrix with `--check-determinism
  --fail-on-failures`, and runs the adapter smoke.
- **MoMWire experimental (Windows)** on Python 3.12: the same with the Windows
  `nec2c` build and `.venv\Scripts` paths. This exercises the Windows console
  flags, adapter smoke, and resident worker pool; the visual no-console check
  was confirmed by the owner for 0.16.2 (see `MOMWIRE_ADAPTER.md`).

The base `quality`, `tests`, and solver jobs remain the required default path.

## Dependabot

`.github/dependabot.yml` keeps `momwire` out of the general `python` group and
adds a separate `momwire` group for minor/patch updates. Major updates are
ignored. No automatic merge is enabled anywhere.

## 0.102.0 update verification

On 2026-12-07 the extra was changed from `==0.100.0` to the range above and the
lock was upgraded from 0.100.0 to 0.102.0 for Python 3.12+:

- the 12-case MW2 matrix on 0.102.0 returned **10 pass, 2 known** with the same
  impedance, gain, takeoff, and AGT values as the 0.100.0 table;
- the MW6 adapter completed the same 12 cases on 0.102.0 with the same
  impedances;
- 0.102.0 is MIT; the Linux cp312 wheel is 18.4 MB, Windows 13.2 MB, macOS
  arm64 9.0 MB; the installed `momwire` tree is about 53 MB, so the extra is
  about **54 MB download / 170 MB installed** (the MW5 estimate was 53 MB /
  160 MB);
- 0.100.0 and 0.102.0 both fail on Python 3.11, so the extra is gated to 3.12+.

No newer 0.103+ release was available, so the update path was exercised with
the current latest version rather than a synthetic PR.

## Rollback

If an update fails the matrix, the adapter smoke, packaging, or license
checks:

1. pin the last known-good version in `pyproject.toml`/`uv.lock`;
2. keep `nec2c` as the default; do not fall back inside a run;
3. if the worker is unavailable, disable the application-level option with an
   explicit reason;
4. record the failure in this document and the changelog.

## Acceptance

- The optional extra is a reviewed range, not a floating dependency.
- A real update changed the lockfile and passed the MW2 matrix and adapter
  smoke.
- Dependabot/Renovate configuration is recorded; no auto-merge.
- The default `nec2c` path and the no-fallback rule are unchanged.
- Windows console verification is complete for 0.16.2 and remains a release
  smoke gate when packaging changes; it is not an accuracy claim.
