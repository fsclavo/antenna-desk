# CW4 terminated receiving-loop geometry note

**Date:** 2026-12-15
**Scope:** K9AY, Flag, and Pennant implementation at schema 83.
**Reference package:** [`../CW0_REFERENCE_DOSSIER.md`](../CW0_REFERENCE_DOSSIER.md)
§CW4 (accepted 2026-12-15).

## Canonical model

`TerminatedLoopParameters` stores one vertical-plane wire loop in canonical
metres with variant, frequency, width, top height, bottom height, optional K9AY
side-corner height, azimuth, termination resistance and series reactance, ideal
transformer ratio, wire radius, material, and ground. `to_antenna()` builds:

- **K9AY:** four loop wires from the base node through the right side corner
  and apex to the left side corner and back to the base, plus a short
  `terminated-loop-ground` wire to z=0 when the bottom height is positive. Feed
  is on the lower feed leg at the base; the series termination load is on the
  lower termination leg at the base. The ideal 9:1 transformer ratio is carried
  by the simulation spec.
- **Flag:** four wires for the 29 x 14 ft rectangle; feed at the midpoint of
  one vertical side and load at the midpoint of the opposite vertical side.
- **Pennant:** three wires for the 14 ft vertical feed side and two 29 ft 10 in
  sloping sides meeting at the 29 ft apex; feed at the vertical-side midpoint
  and load at the apex.

The modeled loop is the canonical wire set; the scene draws every wire and the
feed/load markers. The construction sheet wire schedule is authoritative.

## K9AY base height decision

The accepted QST Figure 2 geometry has the base at ground level and a
ground-level corner path of 81.6228 ft. The QST construction text places the
base/relay attachment about a foot above earth ("leaving a foot or so above
ground"). The implementation keeps the published ground-referenced apex (25 ft)
and side-supports (5 ft) but places the base node 1 ft (0.3048 m) above ground
and adds a short ground-return wire to z=0. This keeps the canonical topology
explicit, gives an 81.048 ft modeled corner path, and avoids the negative
finite-ground resistance observed at 1.825 MHz with the current GN 0
reflection-coefficient ground approximation. The printed 85 ft wire is retained
as the construction allowance note; it is 0.3029 λ at 3.505 MHz.

## Forward direction and azimuth

Local +x is the feedpoint side and the forward direction; the termination is on
the opposite side (or apex). `azimuth_deg` rotates the vertical loop plane
around +z so the forward axis points along the azimuth. Exchanging feed and
termination reverses the pattern; the canonical presets keep the published
feed/termination convention. Pattern orientation reports the explicit forward
axis azimuth for the 3D pattern view.

## Finite ground limitation

The solver uses its established `GN 0` finite-ground reflection-coefficient
approximation (example average ground epsilon_r 13, sigma 0.005 S/m for QA).
The QST/EZNEC reference uses a Sommerfeld ground. For this near-ground loop the
RDF matches the published K4IQJ/PA3A ~7.5/7.3 dB windows within ±1 dB and the
Flag/Pennant secondary 7.39 dB ±2 dB comparison, but high-angle null elevation
and depth differ; null depths and absolute gain are report-only, never hard
accuracy claims. Transformer/choke/relay loss, preamplifiers, field null
measurements, and ground-conductivity sensitivity remain documented
limitations.

## Schema 83 and integration

Schema 83 adds the additive `TerminatedLoopParametersPayload` (variant,
frequency, width/top/bottom heights, optional side-corner height, azimuth,
termination R/X, transformer ratio, radius, material, ground) with an 82->83
migration and round-trip. The catalog exposes `k9ay`, `flag`, and `pennant`
routes for New Antenna and Change Template; the inline editor and modal
generator preserve installation fields and reload reference geometry; the
family optimizer exposes width, heights, optional K9AY side height, termination
R/X, transformer ratio, and radius with height/side/size validation and
RDF/rear-null/F-B objectives. The size constraint uses the documented 0.31 λ
wire-length limit because the published 80 m K9AY is 0.303 λ printed wire and
would fail a provisional `<1/4 λ` bound.

## DoD checklist

- [x] Domain parameters, validation, `to_antenna()`, `antenna_type_for()`,
  family template IDs, managed-load ownership, and feed balance/connection.
- [x] Schema 83 additive payload, 82->83 migration, round-trip, and regenerated
  example container.
- [x] Catalog constants, New Antenna and Change Template routes, inline editor,
  modal generator, form binding, retranslate, units, help coverage, and layout
  guards.
- [x] Simulation spec with band sweep, aligned segmentation, single-segment
  ground return, and feed transformer ratio.
- [x] Reporting summary/construction rows and localizations, BOM termination
  resistor and ground-rod rows, evidence entry/claims, and Spanish
  report/evidence/validation translations.
- [x] Geometry scene contract, plan edge-on note, default view, semantic
  dimensions with anchor checks, feed/load markers, scene snapshots, and
  construction-view policy.
- [x] Reference-scaled estimator with sources, assumptions, confidence,
  tolerance, published-band anchoring, and out-of-range heuristic warning.
- [x] Family optimizer descriptor with registry, field coverage, bounds,
  budget/determinism tests, RDF/rear-null objectives, size constraint, UI
  adapter/Apply Best, and real `nec2c` smoke QA.
- [x] Real `nec2c` K9AY 160/80 m RDF and termination-sweep plus Flag/Pennant
  RDF tests against the accepted CW4 package, documenting the GN 0 limitation.
- [x] Docs: estimator, domain model, evidence audit/validation plan, user guide,
  roadmap, status, backlog, changelog, and this geometry note.
- [ ] Manual light/dark desktop visual QA at 125%/150% scaling remains a
  release-QA checklist item (offscreen EN/ES and medium/large font layout
  guards pass).
