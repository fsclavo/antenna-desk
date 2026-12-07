# Import and bundle progress measurement (PIO7)

**Date:** 2026-12-07

**Status:** PIO7 closed as not needed for representative files
**Method:** in-process parse timing of synthetic but format-valid imports.

## Results

| Import | Rows | Time |
|---|---:|---:|
| VNA CSV (`frequency_hz,r_ohm,x_ohm`) | 1,000 | 4.8 ms |
| VNA CSV | 10,000 | 42.1 ms |
| VNA CSV | 50,000 | 230.5 ms |
| VNA CSV | 99,000 | 463.5 ms |
| Touchstone `.s1p` | 1,000 | 2.9 ms |
| Touchstone `.s1p` | 10,000 | 30.8 ms |
| Touchstone `.s1p` | 50,000 | 148.2 ms |
| Touchstone `.s1p` | 100,000 | 300.5 ms |
| NEC-2 deck, 5,000 wires | — | 25.2 ms |

Typical VNA exports (1k–10k points) stay well below the 250 ms threshold.
Only synthetic 50k–100k-point files approach or exceed it. The VNA row limit is
100,000, so the largest allowed CSV is the 99k case.

## Bundle progress

Bundle export/import already run through `ProjectIO.run_bundle_worker`, which
uses the same `QProgressDialog` presenter as project open/save. There is no
duplicate progress-dialog implementation in the bundle workers. The remaining
`QProgressDialog` outside `ProjectIO` belongs to the end-fed convergence tool,
a different long-running operation.

## Decision

PIO7 is **closed as not needed**:

- representative imports (≤10k points) are below 250 ms;
- bundles already share the project progress presenter and worker/error style;
- no format or parser change is required.

The 50k–100k VNA outlier is documented. If a user reports a visible freeze on a
very fine sweep, move only the VNA parse to a worker with the shared presenter;
do not refactor all imports for symmetry.
