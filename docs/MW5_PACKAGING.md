# MoMWire packaging, licensing, and CI spike (MW5)

**Date:** 2026-12-07

**Status:** spike complete; optional experimental extra accepted
**ADR:** [`ADR-0063`](ADR/0063-solver-strategy-and-evidence.md)

This spike evaluates the cost of shipping MoMWire as an optional dependency.
It does not make MoMWire the default, does not add a production adapter, and
does not change the numerical path.

## Optional extra

```toml
[project.optional-dependencies]
solvers = ["momwire==0.100.0"]
```

`uv sync --extra solvers` installs MoMWire 0.100.0. The base install is
unchanged, and no production module imports MoMWire.

> **MW8 update (2026-12-07):** the extra now allows `>=0.100.0,<0.200` on
> Python 3.12+ and locks 0.102.0. Python 3.11 is excluded because both 0.100.0
> and 0.102.0 fail to import there. The 0.102.0 Linux wheel is 18.4 MB, so the
> size estimates below are essentially unchanged. See
> [`MW8_DEPENDENCY_POLICY.md`](MW8_DEPENDENCY_POLICY.md).
>
> **B1 update (2026-12-07):** the desktop onedir now includes a frozen
> `momwire-nec2c-bs2` worker sharing `_internal`. The Linux bundle grew from
> 339 MB to **388 MB (+49 MB)**; the worker reports 0.102.0, the frozen app
> finds it with `--check-momwire`, and the adapter smoke and license audit
> pass. See [`MOMWIRE_BUNDLE.md`](MOMWIRE_BUNDLE.md).

## Platform and wheel coverage

MoMWire 0.100.0 publishes compiled wheels for Python 3.10–3.15:

| Platform | Wheel | Size |
|---|---|---:|
| Linux x86_64 (`manylinux_2_27/2_28`) | `cp3xx-manylinux…x86_64` | 17.8 MB |
| Windows amd64 | `cp3xx-win_amd64` | 12.8 MB |
| macOS arm64 | `cp3xx-macosx_14_0_arm64` | 8.7 MB |

There is no macOS x86_64 and no Linux aarch64 wheel in this release; those
platforms would fall back to the source distribution and need a compiler. The
project supports Linux and Windows, so the published wheel matrix covers the
supported desktop targets.

## Dependencies and size

MoMWire requires `numpy`, `scipy`, and `threadpoolctl`. NumPy is already present
through pyqtgraph; SciPy is new for a base wheel install.

- Extra download delta: about **53 MB** (MoMWire 17.8 MB + SciPy 35.3 MB +
  threadpoolctl);
- Installed extra: about **160 MB** (MoMWire 44 MB + SciPy ~115 MB +
  threadpoolctl);
- Frozen onedir probe with `collect_all("momwire")`: **339 MB → 387 MB**
  (+48 MB) on Linux. SciPy/NumPy were already part of the probe environment and
  the bundle.

The current production bundle does not import MoMWire, so the released 0.15.0
bundle is unchanged. A future solver integration must add `collect_all` or
equivalent hidden imports and rebuild the license notices.

## Licensing

MoMWire is **MIT** (Copyright (c) 2026 Steven Burns), compatible with this
GPL-3.0-or-later project. SciPy is BSD-3-Clause and its license file also
carries OpenBLAS/LAPACK/GCC runtime notices; threadpoolctl is BSD-3-Clause.
`packaging/collect_bundle_licenses.py` now includes `momwire`, `scipy`, and
`threadpoolctl`, and the third-party notice documents the optional solver.

## CI and update automation

Proposal, not yet enabled as a required gate:

- Add an optional `solvers` CI job on Linux x86_64, Windows amd64, and macOS
  arm64 that runs `uv sync --extra solvers` and the MW2 harness;
- Keep the job non-blocking until MW6; a packaging or wheel regression is then
  visible without slowing the main matrix;
- The existing Dependabot `uv` group already covers the optional extra. Keep
  `momwire` in the group, but require manual review for major versions,
  accelerator changes, and platform-wheel changes;
- Rebuild the frozen bundle with `collect_all("momwire")` only when the
  experimental adapter is enabled; keep the default bundle unchanged.

## Decision

Packaging is feasible and the license is compatible. The cost is a **+48 MB**
frozen bundle and roughly **53 MB** of extra download, which is acceptable for
an opt-in experimental solver. MW5 passes; MW4 (process lifecycle) and the MW2
gamma gap remain before MW6.
