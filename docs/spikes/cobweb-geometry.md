# CW1 Cobweb geometry and feed convention

- **Status:** design note for CW1a, 2026-12-12.
- **Purpose:** fix the canonical wire topology and feed representation before
  adding `CobwebParameters`, the schema payload, and solver tests.
- **Sources:** G3TXQ Cobweb page (<http://karinya.net/g3txq/cobweb>), AutoEZ
  G3TXQ Cobweb model (<https://ac6la.com/aecollection9.html>), ARRL/MFJ-1836H
  EZNEC comparison
  (<https://static.dxengineering.com/global/images/technicalarticles/mfj-1836h_nj.pdf>).

## Published geometry

Five nested, axis-aligned square dipoles. Each band is open at the left side
center, fed at the right side center, and routed around the top or bottom half
of the square to the left side:

```text
              top side
       TL ─────────────── TR
        │                  │
 left   │                  │  right
 side   │       center     │  side
        │                  │
       BL ─────────────── BR
              bottom side
              feed at right side center
```

The G3TXQ table gives the wire length on each side of the feedpoint and the
center-to-corner distance. The square side is `center_to_corner * sqrt(2)`.
For the 20 m band this gives a half-perimeter of 204.4 in and a published
half-length of 201 in, leaving a 3.4 in gap at each side of the left center
(6.8 in between tips). The 10 m published half-length is 100.5 in, slightly
longer than the strict half-perimeter (98.3 in); the wire length is
authoritative, so the 10 m square is enlarged to `side = half_length / 2`
(a 2.2% deviation from the published center-to-corner, inside the documented
±2% installation tolerance).

## Proposed canonical convention

For each band:

1. `side = max(center_to_corner * sqrt(2), half_length / 2)`.
2. Feed point at the right side center `(side/2, 0)`.
3. Upper half: right center → top-right → top-left → down the left side to the
   tip. Lower half: mirror through the X axis. Each half has three straight
   segments and total length `half_length`.
4. The tip gap is `4*side - 2*half_length`; it is zero when the 10 m square is
   enlarged.
5. All bands sit at `height_m` and rotate by `azimuth_deg` around Z.

The feedpoints of the five nested squares are at different X positions. The
real balun box is 36 in from the center; AutoEZ joins the separate feedpoints
with near-zero transmission lines. Our canonical wire model has no zero-length
TL node join, so CW1a needs one of these feed conventions:

### Option A — short physical harness + common feed bus (recommended)

- Add a short feed bus at the balun offset (36 in from center) and one short
  harness wire from each band feedpoint to a bus tap.
- The harness is compact, in the antenna plane, and included in the wire
  schedule; it is not in the G3TXQ element-length table.
- Put the source at the bus center. The ideal 1:4 transformer is applied by the
  simulation link budget, as for the folded dipole.
- Advantage: one source, one common feed, directly modelable with the current
  `Wire`/`FeedPoint` primitives.
- Risk: the harness and bus add short conductors not in the reference; solver
  QA must show the 20 m and five-band SWR stay inside tolerance. If they do
  not, the harness approximation is too strong and CW1 should move to Option B.

### Option B — separate feedpoints with ideal zero-length TLs

- Reproduce the AutoEZ model: five separate feedpoints, each connected to the
  common balun by a near-zero lossless transmission line.
- More faithful to the reference model, but requires an explicit feed-network
  representation for a family (not just a matching network).
- Defer until the feed-network primitive is designed; do not fake it with
  overlapping wires.

### Rejected

- **Single source on the 20 m element with the others passive.** The real
  antenna feeds all five dipoles; this would not model the product.
- **Physically overlapping collinear harness wires.** NEC junctions and
  segment alignment become unreliable.

## Proposed parameters and schema

`CobwebBand`:

- `band`: `20m`, `17m`, `15m`, `12m`, `10m`;
- `frequency_hz`;
- `half_length_m` (published wire length on each side of the feedpoint);
- `center_to_corner_m`.

`CobwebParameters`:

- `bands: tuple[CobwebBand, ...]`;
- `height_m` (reference height 25 ft = 7.62 m);
- `azimuth_deg`;
- `wire_radius_m`, `material`, `ground`;
- `transformer_ratio` (1:4 default, stored as impedance ratio `0.25`);
- `feed_offset_m` (balun offset, 36 in = 0.9144 m);
- `feed_bus_half_height_m` (small, for the harness taps).

The domain builder generates three wires per half-element, the feed bus, and
one harness wire per band. Wire IDs are stable and family-scoped. The schema
payload is additive at schema 80; no old project is reinterpreted.

## CW1a resolution

The implementation keeps the G3TXQ physical table and resolves the open
decisions as follows:

- **Plane:** the nested squares lie in a vertical plane. The square coordinate
  is horizontal along the plane, the second coordinate is vertical from the
  feed height, and the azimuth rotates the plane around Z. The feed height is
  the square center, not the bottom.
- **Feed:** the common feed harness (Option A) remains in the construction and
  display model. The solver uses a single active band with its six canonical
  element wires, because joining all five feedpoints at one NEC node shorts the
  dipole mode. The editor exposes an active-band selector; **Analyze Bands**
  runs every selected band with its own six-wire model.
- **Electrical length:** the bare-wire model resonates high because the
  published dimensions assume PVC-insulated wire. `electrical_length_scale`
  defaults to `1.04`, calibrated to the published 20 m SWR minimum, and is
  visible in the editor and reports. The physical cuts remain the table values.
- **Transformer:** the ideal 1:4 Guanella balun is stored as the impedance
  ratio `0.25` (the solver divides by it) and displayed as `1:4`.
- **10 m square:** the published wire length is authoritative; the square is
  enlarged slightly to keep a 2 cm tip gap, as proposed above.
- **Default height:** the G3TXQ 25 ft (7.62 m) reference for the SWR table. The
  ARRL/MFJ gain comparison uses its own half-wave-above-ground condition and is
  not asserted by the regression test.

## Open decisions before coding

1. **Feed convention:** Option A for CW1a, with Option B as the fallback if
   solver QA misses the reference. Recommended: A.
2. **Default height:** use the G3TXQ 25 ft (7.62 m) reference height, not 10 m.
3. **10 m square:** enlarge to the wire length and document the 2.2% deviation;
   do not silently trim the wire.
4. **Band ordering:** 20/17/15/12/10 m in the catalog and schema; preserve the
   order on load.

Once these are accepted, CW1a adds the domain class, schema 80, geometry tests,
and the schema round-trip. UI, scene, reports, estimator, and optimizer follow
in CW1b–CW1e; the family is not shippable until the full DoD is green.
