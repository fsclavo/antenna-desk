# ADR-0059 — Pattern radial scale and fixed-dB display mode

- **Status:** accepted and implemented 2026-12-01
- **Date:** 2026-12-01
- **Related:** ADR-0023, ADR-0049, `docs/AUTONOMOUS_BACKLOG.md` §UX62,
  [`../USER_GUIDE.md`](../USER_GUIDE.md)

## Context

The 2D polar cuts and the 3D lobe mapped radius and color between the pattern's
own minimum and maximum gain. That auto scale is good for showing null
structure, but it makes lobe sizes depend on the pattern's dynamic range: a
direction only 20.8 dB below the peak can be drawn at roughly 60–80 % of the
peak radius when the pattern spans 50–85 dB. The numeric F/B readout is correct
and the picture appears to contradict it.

The previous behavior also used two slightly different normalizations: the 3D
view used the exact min/max (with a midpoint for a flat pattern), while the
polar view rounded the bounds to 5 dB steps and labeled only the outer ring.
Neither view stated which scale was active, and the 3D legend showed absolute
dBi only. The "44 dB scale discussion" deferred by UX56–UX57 is the trigger for
this decision.

The far-field gain is the data. Radius and color are a presentation transform;
changing them must not change any stored pattern, reported metric, F/B value, or
solver result.

## Decision

Add one shared, Qt-free `PatternScale` mapping and one **Scale** selector in
the Pattern tab, after the existing **Metric** selector. The selector applies to
both the 2D polar cuts and the 3D lobe.

### Modes

1. **Auto (min–max)** is the default. The pattern minimum maps to the center and
   the maximum to the outer radius. The caption shows the actual minimum and
   maximum in dBi and states that the scale is not comparable across runs or
   frequencies. A flat pattern maps to the midpoint with a stable caption.
2. **Fixed dB** puts 0 dB at the selected pattern peak. The user chooses a
   −20, −30, −40, or −60 dB floor; −30 dB is the initial fixed choice. Radius
   and color use the same fraction. Values below the floor clamp to the
   center/floor and are labeled **≤ -X dB**, never expanded or hidden silently.

Fixed dB is relative to the pattern peak, not absolute dBi. This keeps the
shape comparable across frequencies, metric selections, and runs. The metric
offset applied by the Directivity and Realized-gain views is presentation-only
and cancels out of the fixed mapping.

### Display contract

- One `fraction(gain_db)` function drives both radius and color. Auto and fixed
  modes do not normalize color separately from radius.
- The 2D polar caption and the 3D legend name the active mode and show the peak
  and floor. Fixed mode adds ticks at 10 dB steps and the caption
  **dB rel. max**; Auto shows the actual min and max in dBi.
- The F/B number always comes from the original far field. The same-elevation
  back ray uses the display mapping; when the rear gain is below the fixed
  floor it is drawn at the floor and the label adds **≤ -X dB** while keeping
  the exact F/B value.
- Cartesian line cuts keep their current y-axis. Only polar radius, 3D radius,
  and 3D color change.
- The selector is disabled when there is no finite pattern. The selected mode is
  kept for the application session; it is not a project field and does not
  change the schema or container.
- A 3D gain surface's volume is not radiated power; the help text says so.

## Alternatives considered

- **Absolute dBi radial scale.** Rejected: it makes the picture depend on the
  antenna's absolute gain and obscures the lobe structure that the Pattern tab
  is asked to show.
- **True logarithmic power radius.** Rejected: it implies a physical power
  interpretation for the 3D surface and is harder to explain than a fixed dB
  floor relative to the peak.
- **Per-view normalization (3D exact min/max, 2D rounded 5 dB).** Rejected:
  the same pattern would not map the same way in the two views.
- **Arbitrary user-entered floor.** Deferred; the four bounded choices cover
  the comparison use case and keep the UI and tests deterministic.
- **Store the scale in the project schema.** Rejected: it is a viewing
  preference, not design data, and would force a migration for no
  electromagnetic value.
- **Draw every value below the floor at a synthetic expanded radius.**
  Rejected: it would contradict the F/B number and hide clipping.

## Consequences

Positive:

- Lobe sizes are comparable between patterns in fixed mode.
- Auto remains the default and keeps null structure readable.
- Both views share one tested mapping, caption source, and clipping rule.
- No solver, domain, schema, container, report, or stored-pattern change.

Costs and limitations:

- Auto mode still requires the user to read the caption before comparing
  patterns.
- The 3D legend and polar caption add text at compact sizes; manual light/dark,
  font-scaling, and EN/ES checks are still required.
- The mapping is a display aid. It does not validate the antenna, change the
  F/B definition, or add any numerical reference.

## Implementation status

Implemented 2026-12-01:

- `ui/pattern_scale.py` with `PatternRadialScale`, `PatternScale`, the shared
  fraction/clipping/tick logic, and unit tests;
- `RadiationPattern3DView` computes radius and color at paint time from actual
  gains, so switching modes does not rebuild or re-interpolate the mesh;
- `PolarPatternView` uses the same mapping, fixed-dB rings, and localized
  captions;
- the shared **Scale** selector in `ResultsView` with EN/ES labels and help;
- 3D fixed-dB legend, back-ray clipping label, and localized scale captions;
- tests for Auto parity, fixed 30 dB fractions, below-floor clipping, flat
  patterns, invalid floors, metric-offset invariance, selector propagation, and
  EN/ES help coverage.
