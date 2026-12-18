# Cross-engine solver benchmark (MW2)

**Date:** 2026-12-07

**Status:** complete; two known cross-engine differences; evidence B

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
  test (AGT) on free-space cases with sine-weighted solid angle. Finite-ground
  cases do not report AGT.
- Tolerances: **6 Ω** per impedance component, **0.3 dB** gain, **8°**
  takeoff, **0.05** AGT, **0.8 dB** against a published gain reference.
- The gamma stress case uses a per-reference tolerance of **5 Ω**, **0.8 dB**,
  and **0.05** AGT; Cebik reports roughly 10% impedance error for NEC gamma
  models, so 5 Ω is already tighter than that published spread.
- `--check-determinism` repeats both engines on every deck and compares the
  parsed metrics (1e-6 Ω/dB, 1e-9° / AGT). The current environment is
  deterministic for all covered cases.

Reproduce with:

```bash
MOMWIRE_PYTHON=/path/to/momwire-env/bin/python \
  NEC2C=spikes/phase0/build/nec2c \
  uv run python scripts/benchmark_solver_engines.py --check-determinism
```

## Coverage

The deck set covers the dipole, a thick-wire `EK` dipole, folded dipole, NBS
Yagi, Moxon, full-wave loop, Cebik log-periodic, trap dipole, finite-ground
dipole, stacked-Yagi ideal multiport and network/`TL` modes, and the Cebik gamma
benchmark. Generated family specs request `LD 5` conductor losses; the gamma
model uses a series `LD` capacitor. The published NBS (11.35 dBi) and Moxon
(5.8 dBi) gain references are checked against both engines.

## Results

| Case | nec2c Z (Ω) | MoMWire Z (Ω) | Gain nec/MoM (dBi) | Takeoff | AGT Δ | Result |
|---|---|---|---:|---:|---:|---|
| Cebik gamma, 28 MHz | 55.56 − 4.75j | 49.48 − 2.39j | 5.79 / 6.23 | 87 / 88 | 0.094 | **known** (NEC-4 vs MININEC split) |
| 20 m dipole | 68.75 − 31.39j | 68.54 − 30.45j | 2.05 / 1.97 | 0 / 0 | 0.020 | pass |
| Thick 50 MHz dipole, `EK` | 84.56 + 30.44j | 83.25 + 25.37j | 2.16 / 2.07 | 0 / 0 | 0.020 | pass |
| Folded dipole | 284.45 + 7.78j | 287.49 + 4.01j | 2.03 / 2.05 | 70 / 64 | 0.003 | pass |
| NBS 5-el Yagi, 50.1 MHz | 21.60 + 83.92j | 21.62 + 80.38j | 11.18 / 11.12 | 90 / 89 | 0.021 | pass (ref 11.35) |
| Moxon 20 m | 56.70 + 2.08j | 56.54 + 2.00j | 5.87 / 5.81 | 86 / 87 | 0.014 | pass (ref 5.8) |
| Full-wave loop | 127.97 − 92.80j | 127.52 − 92.74j | 3.40 / 3.39 | 88 / 89 | 0.002 | pass |
| Cebik 10 m log-periodic | 52.77 − 2.42j | 52.55 − 2.51j | 7.33 / 7.25 | 88 / 88 | 0.019 | pass |
| Trap dipole | 212.33 + 1276.80j | 230.34 + 1352.90j | 2.14 / 2.11 | 0 / 0 | 0.006 | **known** (high-Q) |
| 20 m dipole, finite ground | 68.35 − 41.83j | 68.09 − 40.85j | 6.98 / 6.90 | 60 / 60 | n/a | pass |
| Stacked Yagi, ideal | 30.79 + 90.92j | 30.18 + 87.16j | 12.99 / 12.91 | 90 / 89 | 0.023 | pass |
| Stacked Yagi, network/TL | 11.86 + 29.95j | 11.99 + 27.27j | 10.83 / 10.83 | 68 / 68 | 0.021 | pass |

`nec2c` deck runtime is 0.02–0.13 s. MoMWire is 0.49–0.67 s including the
isolated process startup; the solver itself is faster once resident, but this
harness deliberately keeps one process per deck for basis isolation.

## Known cross-engine differences

- **Cebik gamma stress case.** The engine split is the published NEC vs
  MININEC/Antenna Model disagreement for gamma structures, not a hidden average.
  `nec2c` matches the NEC-4 resistance and gain within 0.3 Ω and 0.01 dB
  (55.56 − 4.75j, 5.79 dBi, AGT 0.9336 vs 55.30 − 0.06j, 5.80 dBi, AGT 0.902;
  X and AGT are inside the gamma reference tolerance). MoMWire falls near the
  MININEC/Antenna Model result (50.04 + 0.07j, 6.25 dBi, AGT 1.0005):
  49.48 − 2.39j, 6.23 dBi, AGT 1.0278. The deck is the NEC-4 variant
  (3-segment connecting wires, 37.15 pF); the MININEC reference is the
  2-segment/38.32 pF variant and is used as the published method-range check,
  not as an identical deck. The 6 Ω / 0.3 dB / 0.05 AGT cross-engine tolerance
  is intentionally not widened. Cebik documents that NEC gamma models
  typically score AGT ≈ 0.9 and carry about 10% impedance error. The GM1
  product-builder convergence and geometry-sensitivity evaluation is in
  [`spikes/gamma-match-evaluation.md`](spikes/gamma-match-evaluation.md);
  [ADR-0069](ADR/0069-yagi-gamma-match-evaluation.md) records decision A
  (MoMWire-only experimental full-wave option, equivalent network remains the
  product path).
- **Trap dipole.** This is a high-Q case: the MoMWire impedance differs by
  about 18 Ω in R and 76 Ω in X, outside the 6 Ω tolerance, while gain,
  takeoff, and AGT agree within 0.03 dB and 0.006. It is recorded as a known
  difference, not hidden in an average.
- **Folded dipole.** The takeoff differs by about 6°, inside the 8° tolerance.

## Update verification (MW8)

On 2026-12-07 the optional extra was updated from `0.100.0` to `0.102.0` on
Python 3.12+ (the lock pins 0.102.0; Python 3.11 is excluded because both
versions fail to import there). The 12-case matrix re-ran with **10 pass, 2
known** and the same impedance, gain, takeoff, and AGT values as the table
above. The MW6 adapter also completed the same 12 cases. See
[`MW8_DEPENDENCY_POLICY.md`](MW8_DEPENDENCY_POLICY.md).

## Decision

MW2 is complete as a development-only harness. It covers every agreed family
and feature, checks the published NBS/Moxon references, adds the Cebik gamma
stress case, and records the two known cross-engine differences above. Ten
cases pass the cross-engine tolerances and two are classified as known. The
harness does not
justify a production solver integration on its own: evidence remains **B**,
MW3 is waived (2026-12-07), and MoMWire remains experimental. A future
traceable measurement would reopen the validation gate. No production code path
imports the harness, and MoMWire remains an optional experimental extra.
