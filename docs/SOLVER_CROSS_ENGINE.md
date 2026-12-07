# Cross-engine solver benchmark (MW2)

**Date:** 2026-12-07

**Status:** harness implemented; one known high-Q difference; gamma reference still
to be covered
**Script:** [`scripts/benchmark_solver_engines.py`](../scripts/benchmark_solver_engines.py)

This is a development-only comparison. It is not imported by production code
and does not make MoMWire a project dependency.

## Method

- `nec2c` 1.3.3 from `spikes/phase0/build/nec2c`.
- MoMWire 0.100.0 in an isolated Python 3.12 environment, Galerkin `bs2`
  basis, one process per deck.
- Identical decks from `write_nec2_input`; both outputs pass through the same
  parser and normalizer.
- 1° spherical grid, upper-hemisphere maximum gain and takeoff; average gain
  test (AGT) on free-space cases with sine-weighted solid angle.
- Tolerances: **6 Ω** per impedance component, **0.3 dB** gain, **8°**
  takeoff, **0.05** AGT, **0.8 dB** against a published gain reference.

Reproduce with:

```bash
MOMWIRE_PYTHON=/path/to/momwire-env/bin/python \
  NEC2C=spikes/phase0/build/nec2c \
  uv run python scripts/benchmark_solver_engines.py
```

## Results

| Case | nec2c Z (Ω) | MoMWire Z (Ω) | Gain nec/MoM (dBi) | Takeoff | AGT Δ | Result |
|---|---|---|---:|---:|---:|---|
| 20 m dipole | 68.75 − 31.39j | 68.54 − 30.45j | 2.05 / 1.97 | 0 / 0 | 0.020 | pass |
| Folded dipole | 284.45 + 7.78j | 287.49 + 4.01j | 2.03 / 2.05 | 70 / 64 | 0.003 | pass |
| NBS 5-el Yagi, 50.1 MHz | 21.60 + 83.92j | 21.62 + 80.38j | 11.18 / 11.12 | 90 / 89 | 0.021 | pass (ref 11.35) |
| Moxon 20 m | 56.70 + 2.08j | 56.54 + 2.00j | 5.87 / 5.81 | 86 / 87 | 0.014 | pass (ref 5.8) |
| Full-wave loop | 127.97 − 92.80j | 127.52 − 92.74j | 3.40 / 3.39 | 88 / 89 | 0.002 | pass |
| Cebik 10 m log-periodic | 52.77 − 2.42j | 52.55 − 2.51j | 7.33 / 7.25 | 88 / 88 | 0.019 | pass |
| Trap dipole | 212.33 + 1276.80j | 230.34 + 1352.90j | 2.14 / 2.11 | 0 / 0 | 0.006 | **DIFF** |
| 20 m dipole, finite ground | 68.35 − 41.83j | 68.09 − 40.85j | 6.98 / 6.90 | 60 / 60 | n/a | pass |
| Stacked Yagi, ideal | 30.79 + 90.92j | 30.18 + 87.16j | 12.99 / 12.91 | 90 / 89 | 0.023 | pass |
| Stacked Yagi, network/TL | 11.86 + 29.95j | 11.99 + 27.27j | 10.83 / 10.83 | 68 / 68 | 0.021 | pass |

`nec2c` deck runtime is 0.02–0.09 s. MoMWire is 0.44–0.62 s including the
isolated process startup; the solver itself is faster once resident, but this
harness deliberately keeps one process per deck for basis isolation.

## Known differences and gaps

- The **trap dipole** is a high-Q case: the MoMWire impedance differs by about
  18 Ω in R and 76 Ω in X, outside the 6 Ω tolerance, while gain, takeoff, and
  AGT agree. It is recorded as a known difference, not hidden in an average.
- The folded-dipole takeoff differs by about 6°, inside the 8° tolerance.
- The Cebik **gamma** benchmark is **not covered yet**. The project has no
  parameterized gamma family, and the spike's custom geometry is not
  reproduced here. This is the remaining MW2 gap; it should use a traceable
  geometry/deck, not an invented equivalent.
- Evidence remains **B**. MW3 is still the measured validation gate.

## Decision

The harness is usable and deterministic for the covered cases. It does not
justify a production solver integration on its own: the gamma gap, the
high-Q trap difference, and MW3/MW4/MW5 remain.
