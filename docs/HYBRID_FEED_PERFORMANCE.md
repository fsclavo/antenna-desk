# Hybrid feed performance measurement

**Date:** 2026-12-02

**Status:** measured; snapshot-aware reconstruction retained
**Script:** [`scripts/benchmark_hybrid_feed.py`](../scripts/benchmark_hybrid_feed.py)

This note records the DP3P1–DP3P4 follow-up to the 2 m crossed-Yagi hybrid
incident, where every sweep point expanded into a full pattern. It measures the
real `nec2c` adapter with the branch-line hybrid feed. It is not a correctness
or gain claim.

## Environment and method

- Linux, AMD Ryzen 7 5825U, 16 threads.
- `nec2c 1.3.3`.
- 2 m NBS five-element crossed Yagi, LHCP, branch-line hybrid, 12 m height,
  free space, 145 MHz, 95–105% sweep.
- Five planned pattern snapshots unless noted.
- Each case runs in its own process, so peak RSS is that process's
  `ru_maxrss`.
- Run JSON is the exact container run entry (compact JSON, no raw solver
  text); the container is a one-run project written with the normal repository.
- `every-frequency` mode uses the legacy empty snapshot list and therefore
  computes a pattern at every reconstruction. The Y extraction still skips
  patterns since DP3P2, so it is a lower bound of the original DP3P1 incident
  cost.

Reproduce with:

```bash
uv run python scripts/benchmark_hybrid_feed.py --modes snapshot
uv run python scripts/benchmark_hybrid_feed.py \
  --modes every-frequency --steps 5 --points 100
```

## Results

| Step | Points | Mode | Patterns | Far-field points | Seconds | Peak RSS MiB | Run JSON MiB | Container MiB | Raw text MiB |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 5° | 21 | snapshot | 5 | 13,505 | 0.45 | 113 | 3.9 | 0.89 | 1.7 |
| 5° | 51 | snapshot | 5 | 13,505 | 0.65 | 113 | 3.9 | 0.90 | 1.7 |
| 5° | 100 | snapshot | 5 | 13,505 | 1.02 | 116 | 4.0 | 0.92 | 1.7 |
| 2° | 21 | snapshot | 5 | 82,355 | 1.27 | 451 | 23.0 | 5.23 | 9.6 |
| 2° | 51 | snapshot | 5 | 82,355 | 1.52 | 451 | 23.1 | 5.24 | 9.6 |
| 2° | 100 | snapshot | 5 | 82,355 | 1.92 | 452 | 23.1 | 5.25 | 9.6 |
| 1° | 21 | snapshot | 5 | 326,705 | 4.78 | 1,654 | 91.0 | over limit | 37.5 |
| 1° | 51 | snapshot | 5 | 326,705 | 4.99 | 1,654 | 91.0 | over limit | 37.5 |
| 1° | 100 | snapshot | 5 | 326,705 | 5.49 | 1,654 | 91.1 | over limit | 37.5 |
| 5° | 100 | every-frequency | 100 | 270,100 | 6.00 | 1,436 | 77.0 | over limit | 33.8 |

The 1° rows and the every-frequency row exceed the 64 MiB per-entry limit; the
repository rejects that run entry before a container can be written. All runs
completed in the solver.

## Before and after

| Case | Before DP3P1 (2026-12-02 diagnosis) | After DP3P5 (snapshot mode) |
|---|---|---|
| 5° / 100 | 6.6 s, 290 MB, 111 MB run JSON | 1.0 s, 116 MB, 4.0 MB run JSON, 0.92 MB container |
| 2° / 100 | ~30 s, ~1.5 GB, ~680 MB run JSON (estimated) | 1.9 s, 452 MB, 23.1 MB run JSON, 5.25 MB container |
| 1° / 100 | ~1.5–2 min, several GB, ~2.7 GB run JSON (estimated) | 5.5 s, 1.65 GB, 91.1 MB run JSON, over the 64 MiB entry limit |

The original diagnosis included patterns in both Y-extraction runs and every
reconstruction. The current legacy-mode measurement at 5°/100 is 6.0 s,
1.44 GB, and 77.0 MB of run JSON, already lower than the original incident
because DP3P2 skips extraction patterns.

## DP3P5 circuit-only amendment (2026-12-02)

Frequencies without a pattern snapshot now skip the NEC reconstruction and use
the N-port solution directly. Across a 100-point sweep that removes 95
single-frequency reconstructions; only the five snapshots still run NEC. The
5°/100 case fell from 2.0 s / 156 MB / 5.6 MB run JSON to 1.0 s / 116 MB /
4.0 MB, and 2°/100 from 3.1 s / 493 MB / 24.8 MB to 1.9 s / 452 MB / 23.1 MB.

Non-pattern points report impedance, SWR, source powers, and losses from the
circuit solution but no wire currents; the Currents tab explains that these
frequencies use the circuit solution. Pattern-bearing results are unchanged.
The unit and real NEC regressions compare the circuit-only points with the
reconstruction result on the same mesh: impedance, SWR, and losses match within
1e-6, and the normalized source powers within 1% (the reconstruction applies
NEC's own power normalization).

## Findings and recommendation

- **5° / 100 points fits comfortably.** It produces five patterns, a 4.0 MB run
  entry, a 0.92 MB container, 1.0 s, and 116 MB peak RSS. This remains the safe
  default for hybrid runs.
- **2° / 100 points is usable but heavy.** It stays under the entry limit and
  the 24 MiB compressed run budget (5.25 MB container), but the run entry is
  23.1 MB and peak RSS is 452 MB.
- **1° with five snapshots is not saveable.** The run entry is 91.0–91.1 MB,
  over the 64 MiB per-entry limit, even though the compressed estimate stays
  under the 24 MiB run budget. The pattern audit now also warns when the
  estimated run entry exceeds the entry limit.
- **Snapshot matching must use the plan grid.** `nec2c` prints five significant
  digits, so 141.375 MHz is reported as 141.370 MHz. A raw 1e-6 Hz membership
  check silently dropped two of five snapshots in a 21-point sweep. The
  reconstruction helper now maps the reported frequency to the nearest plan
  point before comparing it with the snapshot list; the real NEC integration
  test covers the 21-point/five-snapshot case.
- **The snapshot fix removes the incident cost.** Against the legacy 5°/100
  run, five snapshots use 20× fewer far-field points, about 6× less wall
  time, about 12× less peak RSS, and a 19× smaller run JSON.

Recommendation: keep five snapshots and 5° as the default for hybrids, allow
2° with the existing compressed budget, and steer 1° designs to 2° or coarser
until the pattern data is split into separate bounded entries (PF3). No
numerical or bandwidth claim is made.
