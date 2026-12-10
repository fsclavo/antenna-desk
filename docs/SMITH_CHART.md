# Smith chart

The Smith tab is a presentation of the impedance values already stored in a
simulation result. It does not add a solver run, a new electromagnetic model, or
an accuracy claim.

## Normalization

For a load impedance `Z` and a real reference impedance `Z0`:

```
gamma = (Z - Z0) / (Z + Z0)
Z = Z0 * (1 + gamma) / (1 - gamma)
```

The chart is normalized: the center is `Z0`, the unit circle is `|gamma| = 1`,
constant-resistance circles are normalized to `Z0`, and constant-reactance arcs
are normalized to `Z0`. A 50 Ω load with `Z0 = 50 Ω` maps to the center. A short
maps to `-1`; an ideal open approaches `+1`. The SWR is
`(1 + |gamma|) / (1 - |gamma|)` and is infinite at the boundary.

`SmithPoint` stores the frequency, impedance, reference impedance, reflection
coefficient, and SWR. The domain module
`src/antennadesk/domain/design/smith_chart.py` owns the projection and the
reference-plane selection; the widget only draws the points.

## Reference planes

- **As simulated** uses `FrequencyResult.impedance_ohm`, which is the
  post-chain impedance stored by the normalizer. It includes the project feed
  line, matching network, balun loss model, and ideal feed transformer when they
  are active.
- **Antenna feedpoint** uses the primary `SourceResult.impedance_ohm`. This is
  the raw NEC source impedance before the ideal feed transformer; the feed line
  and matching network are not applied.
- **Feed line only** applies `SimulationSpec.feed_line` to
  `SourceResult.impedance_ohm / feed_transformer_ratio`. It deliberately
  excludes the matching network. It is a preview, not a claim that the preview
  is the full station chain.

The plane selector is disabled for a plane with no data. Multi-source designs
show the primary feed only; per-source values remain in the **Sources** tab.

## Preview overlays

The Smith tab has two mutually exclusive previews:

- **Feed-line preview** builds a lossless `FeedLine` from the entered length,
  characteristic impedance, and velocity factor, applies it to the antenna
  feedpoint locus, and draws the result as a dashed-dot overlay. It does not
  modify the project feed line.
- **Matching preview** designs an L, Pi, or T network from the point at the
  marker frequency to the display `Z0` using the domain design functions. A
  positive design Q applies the component-loss model; zero lets the domain pick
  a practical value for Pi and T. The component values are shown as a summary.
  The network is a starting design, not an optimized or validated construction.

The preview is a presentation overlay: it does not run a new solver pass and it
does not replace the as-simulated result. When matching is previewed from the
as-simulated plane, the load already includes the project chain; it is a
what-if view, not a second station model.

## Measured overlay

Imported measurement points are normalized to the display `Z0`, not to the
measurement's own reference impedance. If the measurement records a different
reference impedance, the tab reports both values. This is a display conversion;
the measurement record is unchanged.

## Viewport and interaction

The chart supports a presentation-only viewport in the reflection-coefficient
plane:

- The mouse wheel zooms from 1× to 16× around the pointer. The gamma point
  under the pointer stays fixed until the viewport reaches the unit-square
  clamp.
- Left-button drag pans the view; the chart follows the cursor. The viewport
  is clamped so it never extends outside the unit square.
- Double-click, **0**, **Esc**, or the **Reset view** button restores 1× and a
  centered view. **+** and **-** zoom without the mouse when the chart has
  focus.
- A new result resets the view. Changing the reference plane, marker,
  measurement, or preview overlay preserves it. Zoom is not stored in the
  project.
- Hover and the selected marker use the same inverse transform as the drawing;
  points outside the visible viewport are not hoverable.

At 1× the projection is the full chart. The interactive viewport fills the
full width of the Smith section; the unit circle stays circular, inscribed in
the available height and centred, with the legend and summary in the side
margins. The grid adds minor resistance and reactance lines at 2×/4×/8×, keeps
major labels, culls labels outside the plot rect, and draws only the visible
subset of a dense locus. The visible locus is split into contiguous runs at the
viewport boundary, so an off-screen excursion does not become a false chord
between two visible points. The full locus stays in memory for hover and CSV.
Feed-line and matching previews sit side by side; their inactive control rows
collapse so the chart keeps the available height.

## Drawing and export

The widget limits the number of drawn symbols for large sweeps. The full locus
is retained in memory and the CSV export writes every simulated, measured, and
preview point. PNG and SVG export use the current viewport on a fixed
1200 × 900 canvas and the current theme; transient hover decorations are
suppressed. The CSV columns are:

```
series,frequency_hz,resistance_ohm,reactance_ohm,gamma_real,gamma_imag,swr,reference_impedance_ohm
```

## Limitations

- The chart is normalized to a real `Z0`. It does not provide a complex
  reference-impedance chart.
- **Feed line only** excludes the matching network and is not a substitute for
  a full simulation.
- **Matching preview** designs an automatic starting network from the marker
  point. **Edit components...** opens a preview-only editor for the L/Pi/T
  values; the edited network moves the overlay but is not saved as the project
  network. Network optimization remains a follow-up. Edit the project matching
  network and run the normal simulation to evaluate a built or optimized
  network.
- The preview overlays are presentation transforms of the stored locus; they do
  not run a new solver pass or change the saved result.
- The chart is a presentation of the stored result; it does not improve the
  accuracy of the segmentation, ground, or solver model.
