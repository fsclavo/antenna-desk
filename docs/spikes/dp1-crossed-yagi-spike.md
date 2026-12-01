# DP1 — Crossed-Yagi geometry and port-semantics spike

- **Date:** 2026-12-01
- **Status:** complete; ADR-0060 accepted for DP2
- **Question:** can the existing NEC-2 model produce a usable crossed Yagi, and
  which geometry, port semantics, and CP convention should DP2 implement?

This note records a bounded numerical experiment. It is not a validation of a
crossed Yagi: no published crossed-Yagi measurement or independent reference was
used. Evidence is **C** for the crossed geometry, spacing, feed, and CP metrics.

## Method

- Base antenna: the existing NBS TN-688 five-element Yagi at **145.0 MHz**,
  scaled from the published 50.1 MHz design, straight driven element, free
  space, copper, radius 4.34 mm.
- Two identical copies: one horizontal (elements along y) and one vertical
  (elements along z), shared boom axis along x.
- Solver: `nec2c 1.3.3`, built by `spikes/phase0/scripts/build_nec2c.sh`.
- Pattern: 5° theta/phi grid (37 × 73 points); the selected 2 cm and 5 cm CP
  cases were repeated at 2° with identical peak AR and gain.
- Script: `spikes/dp1-crossed-yagi/run_spike.py`; full table in
  `spikes/dp1-crossed-yagi/results.md`, raw values in `results.json`, and
  representative decks in `spikes/dp1-crossed-yagi/decks/`.
- Inactive driven element: split at the center with a 20 mm gap. `open` leaves
  the gap open; `terminated` bridges it with a 50 Ω series load. The bridge is
  0.5 mm radius and four segments. This is a diagnostic termination, not a
  production feed model.
- Runs: exact collocation (H, V, CP ±90°); symmetric longitudinal offsets of
  2, 5, and 10 cm (H, V, CP ±90°, plus H with a 50 Ω inactive port); vertical
  offsets of 2, 5, and 10 cm (H, CP ±90°).

## Results

Longitudinal offsets are the candidate geometry. The primary Z is the H-port
impedance; CP ±90° uses equal ideal sources with the V source advanced/lagged by
90°.

| Geometry | Δ | Drive | Primary Z Ω | SWR | Gain dBi | AR dB | Sense | CP gain dBi | XPD dB |
|---|---:|---|---|---:|---:|---:|---|---:|---:|
| colocated | 0 | H | 22.2+85.2j | 9.12 | 11.17 | — | linear | — | — |
| colocated | 0 | CP +90 | 26.5-0.4j | 1.89 | 4.47 | 1.76 | LHCP | 4.43 | 19.92 |
| colocated | 0 | CP -90 | -13.7-37.0j | inf | 4.47 | 1.14 | RHCP | 4.45 | 23.67 |
| longitudinal | 2 cm | H | 22.4+85.5j | 9.10 | 11.16 | — | linear | — | — |
| longitudinal | 2 cm | V | 22.4+85.5j | 9.10 | 11.16 | — | linear | — | — |
| longitudinal | 2 cm | CP +90 | 23.5+85.0j | 8.62 | 11.16 | 0.53 | LHCP | 11.16 | 30.34 |
| longitudinal | 5 cm | H | 22.3+85.3j | 9.11 | 11.17 | — | linear | — | — |
| longitudinal | 5 cm | V | 22.3+85.3j | 9.11 | 11.17 | — | linear | — | — |
| longitudinal | 5 cm | CP +90 | 22.8+85.0j | 8.86 | 11.17 | 1.33 | LHCP | 11.14 | 22.37 |
| longitudinal | 10 cm | CP +90 | 22.4+85.1j | 9.02 | 11.17 | 2.68 | LHCP | 11.07 | 16.30 |
| vertical | 2 cm | CP +90 | 23.7+85.4j | 8.64 | 20.81 | 4.45 | LHCP | 20.55 | 12.01 |
| vertical | 5 cm | CP +90 | 7.0+89.5j | 29.97 | 22.85 | 18.06 | LHCP | 20.80 | 2.18 |

The full table includes both CP phase signs, the 50 Ω inactive-port case, and
all vertical-offset diagnostics.

## Findings

### Symmetry and sense

- At every longitudinal offset, H-only and V-only are identical in impedance
  and gain to the printed precision: the free-space 90° rotation is preserved.
- CP +90° and CP -90° have identical gain, AR, and XPD at each offset; the
  reported sense flips between LHCP and RHCP. This is the expected consistency
  check, not an independent validation.
- For the tested +x boom direction, H as source 1 and V as source 2 with +90°
  reports LHCP; -90° reports RHCP. Reversing the boom flips the observed sense.
  DP2 must tie the UI sense to the declared forward axis.

### Longitudinal spacing

- 2 cm: AR 0.53 dB, XPD 30.34 dB, gain 11.16 dBi, CP gain 11.16 dBi. Best CP
  balance, but only about 1.6 cm of surface clearance between the 4.34 mm
  element wires at each boom station.
- 5 cm: AR 1.33 dB, XPD 22.37 dB, gain 11.17 dBi, CP gain 11.14 dBi. A practical
  clearance with still-good CP balance.
- 10 cm: AR 2.68 dB, XPD 16.30 dB. More boom length and turning radius; the CP
  balance is worse.
- The 5° and 2° runs give the same peak AR because the peak is on the sampled
  main-beam direction. Off-axis AR versus angle is not resolved here; DP4 owns
  the axial-ratio presentation.

### Exact collocation and vertical offset

- Exact collocation is not a candidate. The CP +90° run has one source absorbing
  power and the CP -90° run has a negative input resistance and infinite SWR:
  the coincident feeds and crossing element centers are invalid.
- A vertical z-offset does not remove the crossing for 2–10 cm because each
  vertical element still passes through the horizontal element plane. It also
  turns the pair into an unintended vertically displaced array: the CP runs
  reach 20–26 dBi, with high and unstable port impedance. Reject this geometry.

### Inactive port and CP port semantics

- With the inactive driven element open versus terminated in 50 Ω, the active
  H-port impedance changes by less than 0.05 Ω at 2, 5, and 10 cm. The open
  inactive port is the simpler DP2 default; a terminated-port option is not
  justified by this spike.
- The primary H-port SWR is about 9:1 because the base Yagi is not matched.
  This is **not** a CP system SWR. The CP run reports the primary antenna port;
  the hybrid input SWR, isolation, and per-port powers require the DP3 feed
  network and are explicitly unavailable in DP2.
- The CP gain in the table is the peak pattern metric from the forced two-source
  excitation. It is not a system gain and does not include a hybrid, feed line,
  relay, or matching loss.

## Decision proposed to DP2

- Geometry: two identical copies with a symmetric longitudinal offset of
  ±Δ/2. Default **Δ = 0.025 λ** (5.1 cm at 2 m); minimum **0.01 λ** (2.0 cm at
  2 m). Reject zero. The spacing is a construction approximation; the boom is
  not modeled.
- Shared boom axis and one shared mast behind the rear-most copy. The mast is
  modeled once; a conductive boom is DP5.
- Modes: H, V, RHCP, LHCP, and a custom ideal amplitude/phase mode. The
  inactive port is open by default. H/V report the active port SWR; CP reports
  the primary antenna port and labels the hybrid input as unavailable.
- Feed: straight driven elements only in DP2. Folded, beta/hairpin, gamma,
  per-port transformer, relay, terminated port, second feed line, and per-port
  matching are out. Gamma remains unavailable because NEC-2 is not reliable for
  close-spaced gamma assemblies.
- Optimizer: unavailable in DP2. DP4 adds CP-aware objectives; do not optimize
  the linear Yagi and present it as CP.
- Evidence: C. The base NBS/DL6WU Yagi evidence does not transfer to the crossed
  geometry, the spacing, the feed, or the CP metrics.

## Measurement plan

Until a traceable crossed-Yagi measurement or published reference is available:

1. Build a 2 m prototype at the chosen spacing with insulated element mounts.
2. Measure both port impedances and isolation with a two-port VNA.
3. Measure axial ratio and CP gain in an anechoic or far-field range, or compare
   against a published crossed-Yagi design with its measurement conditions.
4. Record the boom material, mount details, feed hybrid, and measurement
   uncertainty; compare the model only within those conditions.
5. Keep the CP labels descriptive until the comparison closes.

## Limitations

- Free space, no boom, no mast, no feed network, ideal sources.
- The inactive-port termination is a diagnostic bridge, not a product feed.
- The base Yagi is a 50.1 MHz NBS design scaled to 145 MHz; it is not a
  published 2 m CP design.
- Only the peak AR is reported; off-axis AR and the full polarization ellipse
  versus angle are DP4 work.
- No isolation or hybrid input SWR was computed; DP3 owns the feed network.
- No gain, axial-ratio, or SWR accuracy claim is made.

## References

- [ADR-0060](../ADR/0060-dual-polarization-yagi.md)
- [ADR-0023](../ADR/0023-yagi-moxon-polarization.md)
- [ADR-0049](../ADR/0049-stacked-yagi-composed-family.md)
- [ADR-0054](../ADR/0054-bounded-multiport-feed-network.md)
- [DP1 backlog](../AUTONOMOUS_BACKLOG.md#dp1--spike-and-adr-p2-s-35-days)
- `spikes/dp1-crossed-yagi/run_spike.py`
- `spikes/dp1-crossed-yagi/decks/` (representative NEC-2 decks)
- `spikes/dp1-crossed-yagi/results.md`
- `spikes/dp1-crossed-yagi/results.json`
