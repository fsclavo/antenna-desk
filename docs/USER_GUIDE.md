# User guide

## Before you start

The Linux AppImage, Debian package, Windows installer, and Windows zip include
`nec2c` and their own Python runtime. The instructions below build and run from
source.

AntennaDesk uses the external `nec2c` engine. Build it once from the
repository:

```bash
bash spikes/phase0/scripts/build_nec2c.sh
```

On Windows, use the MSYS2/UCRT64 build script:

```bash
bash spikes/phase0/scripts/build_nec2c_windows.sh
```

Then install the Python environment and launch the GUI:

```bash
uv sync
uv run python -m antennadesk
```

If the engine is not found automatically, use **Tools → Locate NEC2C...** or set
the `NEC2C` environment variable.

## Help me choose an antenna

Use **File → Help me choose...** or the **Help me choose...** button on the
start page when you do not yet know which antenna family you need. The advisor
asks for:

- the bands you want to cover;
- the available height and horizontal space (or **Not specified**);
- whether the installation is permanent or portable;
- the main use: NVIS/local, regional, DX, or receive only;
- whether you have an antenna tuner;
- the maximum construction effort;
- whether you prefer an omnidirectional antenna, a directional beam, or have
  no preference;
- whether one antenna must cover all selected bands.

Press **Find antennas** to get up to three catalog families. The table shows
the typical space, minimum height, feed arrangement, build effort, and fit
level. Select a row to see the description, evidence, typical gain/takeoff/
bandwidth class, reasons, warnings, and limitations.

The advisor applies hard constraints and transparent preferences. It does not
simulate every candidate, does not call a language model, and does not produce
a single magic score. Suitability values are planning heuristics, not
validated construction dimensions. If a project has an active installation
profile, its available height, space, and portable flag prefill the form.

**Open selected design** opens the normal editor for the chosen family. Set the
final frequency there and use **Estimate Dimensions...** to refine the starting
dimensions; the advisor only chooses the family. This first slice covers HF
bands. VHF/UHF family templates remain available through the catalog.

## First simulation

The application starts with no project. The start page offers **New Antenna...**
to create a project from a template, **Open Project...** to load an existing
`.antennadesk` file, **Help me choose...** for the antenna advisor, and **Open
example** for a 40 m wire dipole, a 20 m five-element Yagi, or a 20 m
ground-plane vertical. Examples create normal editable projects through the
same creation path; they do not open a locked preset. The
**Reference design library** button opens the source-backed reference catalog.
The **Recent projects** list stores up to ten files and shows only each file
name, never the full path. Double-click an entry to open it; **Remove from
list** forgets it. A missing file is shown as `(missing)`, and trying to open
it reports the error and removes it from the list. Recent projects are stored
in the local application settings and do not change the project schema. The
edit toolbar and the design actions appear only after a project is open.

Create a design from the catalog, review the generated template, and press
**Simulate** (or F5). After a successful creation, AntennaDesk selects the
**Design** tab, even if Advanced mode had opened the Simulation tab; a cancelled
or failed creation leaves the current tab unchanged. New designs preselect the
conductor material normally used for the template: aluminum for beam, Yagi,
vertical, and wire-beam families,
stainless 304 for the loaded vertical, and copper for dipoles, loops, end-fed
wires, and traps. The selector remains editable, and existing projects keep their
stored material. The design panel on the left shows antenna type, frequency,
geometry, height, wire diameter, material, ground, reference impedance, and the
frequency sweep. A single action bar above the panel has **Apply design**,
**Estimate Dimensions...**, and **Optimize...**. **Apply design** saves the
current form values without simulating; **Simulate** saves them and runs the
solver. Where available, hover a field label or its control for a short
explanation of the model assumption, unit, or starting point. **Help → What's
This?** (Shift+F1) enters the same help mode for keyboard use. The tooltip is
optional and does not replace this guide. While a simulation runs, the status bar shows an indeterminate progress
bar with elapsed time and the current phase (preparing model, running NEC-2,
processing results). A multi-band analysis, including the automatic fan-dipole
path, uses a determinate counter for the selected bands. **Simulation →
Cancel** or the toolbar cancel action stops the run; the bar reports the
cancelling state until the worker stops. The side panel separates **Design** and
**Simulation** tabs. The **Simulation** tab contains **Solver**,
**Simulation sweep**, **Simulation pattern**, and **Band analysis**, and scrolls
independently when the window is short. The sweep field shows the template's
effective range and is read-only until **Custom** is selected.

For a frequency-first start, select a template first and then press **Estimate
Dimensions...** above the design panel. The dialog refines only the template
already loaded in the editor. It preloads the current family, frequency, height,
orientation, and template-specific fields, so it cannot silently replace a
Ringo with a Wire Dipole. Apply the estimate, review the resulting dimensions,
and simulate or optimize. Templates without a frequency-first estimator show
the action disabled with an explanation; use their own starting-dimension
controls or change the template explicitly.

The frequency field is the **design frequency**. It seeds the starting
dimensions and defines the default simulation band; it is not an
analysis-frequency override. To evaluate the same geometry at another
frequency, use **Simulation sweep** or **Band analysis**. For the quad beam,
Quagi, phased beam, terminated receiving loop, trapped vertical, eggbeater/turnstile, hexbeam, discone, trapped Yagi,
phased vertical, Moxon, and Yagi,
changing the design frequency regenerates the starting dimensions only while
the managed geometry is still the generated default. After a managed dimension is edited,
the geometry is preserved and the editor shows a message; use the family's
starting-dimension action to rebuild it. The Yagi table scales its element
positions and lengths with the wavelength ratio only while the table is
pristine; once an element or spacing is edited, the table is preserved and a
warning asks for the NBS preset or **Estimate Dimensions...**. The Moxon uses
**Load 20 m reference scaled to current frequency** for the same explicit
rebuild. In a modal generator the update is local; in the project editor it is
a normal unsaved form edit. See ADR-0043.

To move an already tuned design to another frequency, use **Design → Scale
Geometry to Frequency...**. It scales the primary electrical geometry by the
old/new frequency ratio and preserves installation, conductor, ground, feed
line, and matching values. It is an approximation, not an optimizer; verify the
result with the simulator. The action is available for the wire dipole, folded
dipole, loop, quad beam, biquad, discone, and hexbeam, and is disabled with an
explanation for loaded, trapped, multiband, Yagi/Moxon, and fan-dipole designs.

The current template is shown read-only in the design panel. Use **Change...**
next to it or **Design → Change Template...** (Ctrl+Shift+T) to replace it;
AntennaDesk preselects the current catalog entry and asks for confirmation.
**Apply design** and **Simulate** only save the current template's parameters;
they never switch the template.

The basic templates are:

- **Wire dipole**: one straight wire; choose horizontal or vertical. For a
  vertical dipole the height is the base height and the azimuth is disabled.
  A horizontal dipole can also set a **Wire sag**: the span is replaced by a
  sampled parabolic path, the feed moves to the center segment, and the report
  adds the sag and conductor length. Sag is a geometry setting and is not
  optimized.
- **Folded dipole**: two parallel elements and two end connectors; set the
  element length and spacing. Choose horizontal or vertical orientation. In the
  vertical orientation the loop plane is vertical but the two long conductors
  stay horizontal, one above the other, with vertical end connectors; the lower
  conductor is the **base height**, the top is base plus spacing, and azimuth
  rotates the plane. New vertical folded designs start at an **8 m base
  height**, matching the horizontal folded default. Very low base heights over
  finite ground can make the solver report a negative resistance; raise the
  base height to about 1 m or use perfect ground for a sanity check. The feed
  transformer ratio defaults to **4:1** and remains editable to **6:1** or
  **1:1**. It is an ideal transformer; balun loss and common-mode current are
  not modeled. A 4:1 on a ~267 Ω folded dipole leaves about 67 Ω, so the
  residual SWR is about 1.3 unless you add a matching network.
- **Loop**: a regular polygon in a vertical or horizontal plane; set the
  circumference, the number of sides, the orientation, and the height above
  ground. A horizontal loop is the sky-loop configuration. The feed transformer
  ratio defaults to **2:1** and remains editable to **1:1** or **4:1** for a
  full-wave loop.

Changing the template converts the current design only after the explicit
confirmation. The center shows a dimensioned sketch with a ground line and
scale bar. The sketch draws the actual wire model, so loops keep their polygon
shape and arrays keep every element. Use the **View** selector to switch
between:

- **Construction**: the single dimensioned construction view. The application
  chooses the projection that shows the principal plane instead of asking you
  to pick an arbitrary projection:
  - vertical-plane antennas (J-Pole, Slim Jim, vertical loops, vertical
    Yagi/Moxon, vertical folded dipole, half-square, bobtail, biquad, Ringo,
    Flower Pot) use the front elevation;
  - horizontal planar antennas and beams (Yagi, Moxon, log-periodic, hexbeam,
    trapped Yagi, T2FD, horizontal folded dipole, horizontal loop) use the top
    view;
  - a cubical quad uses the top boom layout;
  - non-planar antennas (vertical with radials, discone, phased vertical) use
    the front elevation with a top inset;
  - a stacked Yagi uses the front elevation so the level spacing is visible;
    plan view collapses the levels onto each other;
  - an eggbeater uses the front elevation (with a top-view radial inset) and
    notes that one crossed loop plane is edge-on; a turnstile uses the top view
    so both crossed horizontal dipoles stay full length (elevation notes one
    dipole is end-on).
  A projection that would collapse the antenna to a line is not offered. A
  Slim Jim therefore shows its folded front elevation, stub spacing, gap
  detail, and feed offset; a Yagi shows its element layout, boom, and element
  lengths.
  Beam families use detail insets for crowded values: the Yagi labels every
  element and inter-element spacing, the Moxon shows a tip detail with both tip
  lengths and the gap, the hexbeam shows the spreader angle and a half-detail
  with the four segment lengths, the trapped Yagi shows a symmetric trap inset,
  the log-periodic labels the longest and shortest elements, the boom, and the
  first spacing while the editor table lists every element, and the quad beam
  labels each loop and the director spacing. Single-wire
  families dimension the feed offset and every load position; verticals add the
  loading-coil height and top-hat radius; fan dipoles label each leg and the
  construction sheet lists the included angles and end heights. The discone
  shows the cone angle and radial step, phased verticals label each source's
  phase and amplitude, the biquad shows the loop-side stack, and the quad beam
  has a driven-loop front detail inset.
- **3D**: isometric wireframe colored by gain (green low, yellow intermediate, red high), with a dBi legend, ground grid, feed marker, axes, and scale.

The construction view is selected automatically. Press **Apply design** or
**Simulate** and the view resets to fit the new model; changing antennas also
resets zoom, pan, and vertical exaggeration. Collapse the **Geometry** pane
with the chevron at the right end of its controls, **View → Show geometry
panel**, or **Ctrl+Shift+G** to give the Pattern, Smith, and other result
charts the editor height; a slim **Geometry** bar remains at the top of the
right pane and restores it when clicked. The View action is checked while the
pane is expanded. Visibility and the last expanded height persist per user
across restarts and are bounded to the available splitter height; collapsing
does not change the project, undo history, design selection, scene, zoom,
vertical exaggeration, camera, or simulation results. Geometry exports
(PNG/SVG/PDF/DXF), the construction sheet, and HTML/PDF reports remain valid
while the pane is collapsed or was never shown. Dimensions are placed around the
geometry with collision avoidance; the header reports how many low-priority
dimensions were hidden for space. Very small features such as the Slim Jim gap
use a detail inset marked *not to scale*. The **Zoom** selector scales the
sketch (0.5x, 1x, 2x, 4x, 8x); the mouse wheel steps through those values,
dragging pans, and double-click resets zoom and pan. The **Vertical scale**
selector can exaggerate the height (1x, 1.5x, 2x, 3x) for low horizontal
antennas. In a small pane the sketch switches to a compact layout with smaller
labels and margins; detail insets are hidden when there is not enough room, and
the header reports how many dimensions were hidden, and a compact strip below
the sketch lists their values. The wire schedule and construction sheet carry
the same data. Every linear dimension is anchored to
the model: its value matches the distance between its endpoints within 1% or
5 mm.

The construction sheet includes the rendered construction view and a **wire
schedule**: every canonical wire with its start and end coordinates, length,
diameter, and material, plus the primary feed point. When the construction view
is a top view, the sheet also includes an **Installation view (front)** with
height, ground line, and feed height; for front-view families whose horizontal
layout adds information, it includes a **Top layout** view instead. The sheet
also includes an **Isometric view** for the 3D relationship, so a family with a
complementary projection gets three views. The HTML page uses a responsive
two-column grid; the native PDF draws the additional views side by side with
captions. The sheet also includes a title block and
a bill of materials that totals conductor length by material and diameter,
plus load, transmission-line, and source counts. The construction sheet, HTML
report, and native PDF exports follow the UI language; technical identifiers,
wire IDs, and project names remain canonical, while displayed lengths follow
the selected unit policy. The native PDF keeps the
construction and auxiliary views as vector figures when the SVG source is
available and falls back to the raster preview otherwise; the simulation
report charts are also drawn as vectors. Use **File → Export → Export
wire schedule CSV...** to save the per-wire schedule as a spreadsheet file, or
**Export bill of materials CSV...** for the grouped conductor totals.
The sheet also carries an **Evidence and limitations** section with the
template's evidence level, source, tolerance, and unmodeled items. Use the schedule when a
dimension is too small to read or is hidden by the layout; it is the
authoritative construction data.

## Workflow modes and the next-step coach

AntennaDesk has three progressive workflow modes. Choose one from **View →
Workflow mode** or from the **Mode** selector in the toolbar. The choice is
saved with the other UI preferences and applies to the next window.

- **Guided** hides advanced actions and shows only the **Design** tab with a
  compact **Next step** panel above the design actions. The panel changes with
  the project state: simulate, review diagnostics, inspect a high-SWR match,
  open the construction sheet, import a VNA measurement, or compare measured and
  simulated results. Use **Show advanced options** to reveal the full
  **Advanced** mode; no feature is removed permanently.
- **Standard** shows the full design editor and both sidebar tabs, with
  **Design** selected. This is the default.
- **Advanced** shows the full editor and opens the **Simulation** tab with the
  solver, sweep, pattern, and band-analysis controls. You can switch back to
  **Design** at any time.

The next-step panel is a recommendation, not a lock. You can always use the
menus, switch designs, or open another result tab. In Guided mode the panel is
the quickest path through the design loop; in Standard and Advanced it remains
available as a lightweight reminder.

## Installation profiles

Use **Design → Installation profile...** to record the physical conditions of a
site. A project can store several named profiles, and the selected one is the
**active** profile. Use **Add**, **Duplicate**, and **Remove** to manage them.

Each profile records:

- the available height and horizontal space (leave them at **Not specified** if
  they are unknown);
- the preferred orientation;
- the support type: mast, tree, building, fence, portable, or other;
- a recommended ground preset;
- free notes about access, restrictions, or site conditions;
- an optional local image reference.

The profile is metadata. It does not change the antenna geometry or apply its
ground preset automatically; use the antenna editor for the model itself. The
active profile appears below the feed and matching summary and in the design
summary, construction sheet, HTML report, and native PDF reports. The height and
space values are upper bounds for the future advisor and comparison features,
not the design's actual dimensions. The image is referenced by path and is not
embedded in the project file.

## Undo and redo

Use **Edit → Undo** and **Edit → Redo**, or the standard Ctrl+Z / Ctrl+Shift+Z
shortcuts, to move through applied project changes: design edits, template
changes, new designs, loads, feed line, matching network, measurements, and
dimension estimates. Undo/Redo does not remove completed simulation runs or compact the
solver history. If a form has unapplied changes, AntennaDesk asks before
discarding them for a project-level undo. Text editors keep their own Ctrl+Z
while they have focus.

## Estimate dimensions for the current template

Use the **Estimate Dimensions...** button above the design panel or
**Design → Estimate Dimensions...** to refine the template already loaded in the
editor. The dialog supports wire and folded dipoles, loops (generic, quad,
delta), verticals in 1/4λ, 1/2λ, and 5/8λ, inverted-V, fan dipoles, end-fed
wires, OCFD, J Pole, Slim Jim, Ringo, Flower Pot, Yagi, Moxon, and T2FD. The half-square
and bobtail-curtain templates have no frequency-first estimator; set their
dimensions from a published design or tune them with the solver. The
log-periodic editor starts from the published Cebik 10 m reference and scales
its geometry with the low frequency. The estimator
does not offer a family selector and never changes the antenna type. The T2FD
path asks for the highest design frequency and applies the Cebik wide-long
broadband rule.

The result is a **starting point**, not a verified construction measurement.
The dialog shows assumptions, warnings, confidence, and dimension values. Apply
the estimate to the current design, then use **Optimize...** to refine it with
NEC. The checkbox **Open the family optimizer after applying** does this in one
step when a solver is configured and the family has an optimizer. For Yagi, the frequency
estimator supports 2 to 32 elements from the DL6WU trimming reference; the
NBS five-element preset remains available in the Yagi editor. For Yagi and
Moxon, **Estimate Dimensions...** keeps the polarization selected in the
dialog and uses the current boom height. For loops, it preserves the current
vertical or horizontal orientation and applies the estimated circumference.

## Analyze multiple bands

Use **Simulation → Analyze Bands...** or open the **Simulation** tab in the
sidebar and use its **Band analysis** group to run the current design over
several amateur bands. The dialog starts from the family
default and lets you select any catalog band from 160 m to 23 cm, with a sweep
point count for each band (100 by default).

Band ranges are generic IARU ranges; local allocations differ and the user is
responsible for operating within them. Family defaults are starting points, not
resonance guarantees:

- **G5RV**: 80/40/20/15/10 m; WARC bands are available for manual selection.
- **OCFD**: harmonically related bands, for example 40/20/10 m for a 40 m
  design and 80/40/20/10 m for an 80 m design.
- **End-fed**: the design band and its documented harmonics; **random wire**
  defaults to 80-10 m and requires an external tuner.
- **Sloper**: a conservative end-fed subset.
- **Fan dipole**: one band per element length.
- **Trap dipole**: the low and high design frequencies.
- **T2FD**: the broadband HF range.
- **Doublet**: 80-10 m when the project uses a high-impedance/open-wire feed
  line; otherwise select bands manually.

The analysis runs the solver once per band and builds a **Bands** results tab,
shown first. Each row shows the best SWR, its frequency, the sampled power gain,
takeoff angle, efficiency, and status. Selecting a row reuses the existing
impedance, pattern, currents, diagnostics, and raw-data views for that band;
double-clicking a row opens the impedance/SWR charts directly. A **Band**
selector above the result tabs switches bands from any view, and the active band
name appears in the impedance and SWR chart titles. Completed bands are kept if
another band fails or the analysis is cancelled.

Before a run, AntennaDesk estimates the compressed project size after fitting
the pattern resolution to the storage budget. An estimate above the 32 MB
warning threshold asks for confirmation; an estimate above the 64 MB project
limit blocks the run and asks you to reduce the points per band or the number
of bands. The pattern resolution may be coarsened, or the far-field pattern
disabled, to keep the result within the pattern budget; the effective choice is
reported. Larger point counts do not improve the accuracy at each frequency;
they only resolve the curve more finely, at the cost of solver time and file
size.

The dialog also sets **Parallel workers** (1–4, default
`min(4, max(1, CPU count - 1))`). Only independent bands are parallelized; the
frequency points and pattern snapshots inside one band still run in order. Each
worker launches its own solver process, so more workers reduce wall time but use
more CPU and transient memory. The band order and the **Bands** table remain in
the selected order. Cancellation is propagated to every running band and keeps
the results that completed. Set the value to 1 for large models or a
memory-limited machine.

The global **Simulation pattern** group in the **Simulation** tab controls the
angular resolution and the pattern-frequency policy. Band analysis applies that
policy inside every selected band, so **Auto (bands)** uses the band snapshots
and a fixed count uses that many snapshots per band. The **Pattern** frequency
selector lists the snapshots from every analyzed band; selecting one switches
the impedance, currents, and pattern views to that band. Selecting a row in the
**Bands** tab does the same. CSV, HTML, and PDF exports include a band column or
summary when a band analysis is active; the source results CSV adds a band
column as well.

Defaults are evidence-labelled in the dialog. Transformer, tuner, counterpoise,
ground, and installation effects are not modeled as ideal guarantees; verify
the selected bands with a simulation and, when possible, a measurement.

## Check segmentation convergence

Use **Simulation → Convergence study...** to run the same model at four segment
densities: `0.10 λ`, `0.05 λ`, `0.025 λ`, and `0.0125 λ`. The dialog reports
resistance, reactance, impedance magnitude, SWR, maximum power gain, takeoff
angle, total segments, and the segment/radius ratio for every wire. Gain and
takeoff are evaluated only at the coarsest and finest densities.

The verdict is **self-consistency: converged, marginal, or not converged**, not
an accuracy guarantee. It compares the two finest valid densities using the
thresholds documented in
[`CONVERGENCE_STUDY.md`](CONVERGENCE_STUDY.md). A flat curve can still be wrong;
use a measurement or a cross-engine check for stronger validation. Cancelling
keeps completed densities and marks the study partial. **Export CSV...** writes
one row per density with the verdict, error, and per-wire metrics. Invalid
densities remain visible and prevent a converged verdict.

## Decision metrics

The **Diagnostics** tab includes a **Decision metrics** card for the selected
pattern frequency. It reports:

- 2:1 SWR bandwidth around that frequency; a band that reaches a sweep edge is
  marked **unbracketed** instead of showing a finite width;
- half-power beamwidth in azimuth and elevation through the sampled
  maximum-gain direction;
- front-to-back ratio, largest sidelobe level, takeoff angle, efficiency,
  directivity, realized gain, and pattern resolution;
- axial ratio, polarization sense, co-pol CP gain, and cross-polar
  discrimination from the stored axial-ratio and field values.

The SWR chart marks catalog amateur-band edges inside the visible sweep. These
are generic IARU ranges; local band plans differ. HPBW, front-to-back, sidelobe
level, and CP values are limited by the stored angular sampling and the
axial-ratio approximation. They are descriptive, not an accuracy guarantee.
Missing far-field data shows **unavailable**, never a silent zero. The frequency
CSV and HTML/PDF reports include the same decision metrics. Formulas are
documented in [`RESULT_METRICS.md`](RESULT_METRICS.md).

## Result confidence and explanations

The **Diagnostics** tab now begins with a **Result confidence** card for the
current design. It shows:

- the template evidence level, reference type (`measurement`,
  `published_model`, or `analytical`), source, tolerance, and limitation;
- what the model includes: canonical wires, feed, ground, loads, and the
  feed-line/matching post-processing chain;
- the dominant uncertainties: ground model, installation height, feed-line
  routing, common-mode current, and construction tolerances;
- a reminder that the model is an estimate and that critical dimensions and the
  installed match should be verified with measurements.

Use **What does this mean?** to switch between short explanations of impedance,
SWR, efficiency, gain/directivity/realized gain, takeoff angle, bandwidth,
ground model, and feed-line/matching losses. The explanations are contextual and
practical; they do not replace the solver results or the template limitations.
The same card is available without a completed simulation, because the evidence
and limitations belong to the design, not only to the last run.

## Create an antenna

Use **File → New Antenna...** to open the antenna catalog. Search or filter by
**Antenna Type** and choose the desired generator. The catalog is grouped by
antenna family: Dipole, Yagi, Log-periodic, Loop, Vertical, and Custom. The
Dipole family contains the straight dipole, folded dipole, trap dipole, T2FD,
end-fed wire, sloper, random wire, doublet, inverted-V, inverted-L,
off-center-fed dipole, and fan dipole. The Yagi family includes the parametric
Yagi, the Moxon rectangle, and the stacked-Yagi composed array. The Log-periodic family contains the
straight-element LPDA with its transposed phase line. The Loop family includes the generic vertical/horizontal loop plus
delta-loop, quad-loop, and magnetic-loop presets; the loop editor switches the
plane with the **Orientation** field. The Vertical family includes the generic vertical radiator,
the inverted-L, the half square, the bobtail curtain, and the loaded
vertical / mobile whip preset. The catalog lists each type by name and shows
its family, description, and evidence level in the detail pane. For every
template, choose the type first, complete its single editor dialog, and then
confirm the project name with a suggested name such as “40m Ringo”. The basic
dipole, folded dipole, and loop templates open the same variable editor used
after creation; there is no multi-page wizard.

### Basic templates

For a wire dipole, folded dipole, or loop, the editor opens directly with
frequency-aware starting dimensions:

1. Frequency, then the geometry for the selected type: wire dipole
   length/orientation, folded dipole element length/spacing, or loop
   circumference, side count, and orientation. The suggested length is a
   heuristic, not a universal final dimension.
2. Wire material and diameter.
3. Ground model. Finite ground asks for relative permittivity and conductivity.
   A **Soil preset** list provides typical starting values for average soil /
   clay, rich soil / loam, dry sand, rocky soil, fresh water, and salt water.
   The two numeric fields remain editable; changing either one switches the
   preset to **Custom / measured**.
4. Optional frequency sweep start/stop/points and reference impedance.

Confirm the editor with **OK**, then confirm the project name. The modal hides
the Family and Template rows because the template was already selected in the
catalog, and it fits the full editor without a scrollbar at the default size.
The full design panel remains available after creation for later changes.
Reports translate diagnostic messages and evidence source, tolerance, and
limitation text when a translation exists.

The soil presets are broad HF starting points adapted from the ARRL/Terman
ground table. Moisture, frequency, and local geology change the real values, so
use them as a first approximation, not as a measurement of the installation.

After creation, adjust the design panel and press **Apply design** or
**Simulate**. The design panel separates **Family** from **Template**; generated
templates now have their own inline editors. The Template field is read-only;
use **Change...** next to it or **Design → Change Template...** (or Ctrl+Shift+T)
to open the catalog and replace the current design with another template.

A full-wave loop normally presents roughly 100-150 Ω at resonance. New loops
start with an ideal **2:1** feed transformer, editable to **1:1** or **4:1**;
the 2:1 leaves about 50-75 Ω, so use the Matching Network dialog for an exact
50 Ω match. The loop optimizer keeps the selected loop shape, orientation, and
side count fixed and searches circumference, height, conductor radius, and the
optional transformer ratio jointly. The
suggested circumference includes a polygon correction calibrated for the
AntennaDesk loop model; it is still a starting point, so verify it with a
simulation.

## Create a trap dipole

Choose **File → New Antenna... → Trap dipole** to generate a center-fed dipole
with one parallel LC trap on each side. Set the low-band and high-band
frequencies, the center-section length, the outer-section length, the trap
frequency, the trap inductance, the wire height, orientation, azimuth, radius,
material, and ground. The trap capacitance is calculated from the trap
frequency and inductance.

**Set starting dimensions from bands** uses the half-wave factor for the
high band as the center section and the half-wave factor for the low band as
the total length. The traps load the outer sections on the low band, so the
real total length is usually shorter; tune it with the solver. The trap
frequency should normally be at or above the high band; the editor warns when
it is below. The template is experimental: the geometry and parallel LC traps
are tested, but there is no independent numerical reference for this
configuration. The loads editor protects the two trap loads; edit them through
the trap-dipole fields.

## Create a T2FD

Choose **File → New Antenna... → T2FD** for a terminated folded dipole. Set the
lowest and highest design frequencies, the element length, the conductor
spacing, the termination resistance, the feed transformer ratio, the height,
orientation, azimuth, radius, material, and ground.

**Estimate Dimensions...** applies Cebik's wide-long rule and requires both the
lowest and highest design frequencies. **Set starting dimensions from frequency**
in the editor applies the same rule: about `300/F(MHz)` feet of span and
`10/F(MHz)` feet of conductor spacing at the lowest design frequency. The default 3.5-30 MHz design starts with an 800 Ω
non-inductive resistor and a 16:1 transformer, following the commercial
B&W AC3-30 design. A 390-480 Ω resistor with a 4:1 transformer to 75 Ω is the
other common arrangement; both fields are editable.

The termination is modeled as a series load at the midpoint of the non-driven
conductor. The transformer is an ideal post-processing two-port: it scales the
antenna impedance for the transmitter-side SWR and realized gain, but it is not
part of the NEC geometry. The resistor dissipates a large part of the applied
power, especially near the lowest frequency; check the efficiency and realized
gain, not only the SWR. The model supports flat horizontal and vertical
installations. It does not model a tilted installation, balun loss, resistor
temperature rise, or a feed line as part of the antenna.

The design panel starts with a 100-point sweep from the lowest to the highest
design frequency. The pattern is computed at amateur-band snapshots with the
finest resolution that fits the project storage budget; the effective value is
reported after a run. **Optimize...** searches element length, conductor
spacing, height, termination resistance, ideal transformer ratio, and conductor
radius together. The termination resistor and transformer remain ideal models,
and the span and spacing are construction starting points, not verified cut
lengths.

## Create a Yagi

Choose **File → New Antenna... → Yagi** to generate a Yagi as a first-class
template. The table contains each element's boom position, total length, and
radius. Add or remove elements, edit the values, and select the driven element.
**Mast diameter** and **Mast offset** add an optional vertical mast conductor
behind the reflector. Zero diameter disables it. **Guy wires** adds 0, 2, 3, or
4 wires from the mast top to ground anchors, with an anchor radius and wire
diameter. The mast and guys use the element material, are drawn and included in
the BOM, and are not connected to the elements; boom mounting, towers, and
structural hardware are not modeled.

The generator dialog uses a wide two-column form: geometry and support controls
on the left, material, site, ground, and feed controls on the right. The form
scrolls inside the dialog when the screen is short or the font is large; the
hint, evidence, boom note, and OK/Cancel stay outside the scroll area. The
inline editor in the main window remains single-column.

**Polarization** selects horizontal or vertical elements. In both cases the
boom stays horizontal; vertical polarization rotates each element around the
boom. Height is the boom centerline, so a vertical Yagi needs enough clearance
for the longest element to stay above ground. The form rejects a geometry whose
lowest tip would reach the ground. Enable **Folded driven element** to replace
the driven element with two parallel conductors and two end connectors; set
**Fold spacing** to control the feed impedance and matching. Enabling the folded
element also sets the ideal **Feed transformer ratio** to **4:1**; edit it to
**1:1** or **6:1** as needed. Alternatively, select **Feed match → Beta /
hairpin** to split the straight driven element and add a shorted stub along the
boom; set its length and spacing. A folded driven element and a beta/hairpin
match cannot be combined, and the transformer is forced to 1.0 with a
beta/hairpin match. Hairpin length and spacing
must exceed twice the driven-element radius, otherwise the conductors overlap and
NEC-2 can report negative resistance. Matching hardware is not rescaled when the
frequency changes; tune it separately. Projects saved with undersized matching
hardware are repaired on load by schema 15. Select **Feed match → Gamma
(experimental)** to split the driven element at its center and rod tap and add
the canonical gamma rod, center/far connectors, and series capacitor. Set
**Gamma rod length**, **Gamma spacing**, **Gamma rod diameter**, and **Series
capacitor**; the rod must be shorter than half the driven element and the
spacing must exceed the driven-element and rod radii sum. Gamma is an
experimental MoMWire-only path with no measured gamma reference; `nec2c`
rejects a gamma design (with no automatic switch or fallback), so the
equivalent L/Pi/T **Matching Network** remains the recommended default path.
A gamma match cannot be combined with a folded driven element or tapered tips.
When the active solver is the experimental MoMWire adapter, **Optimize...**
searches bounded gamma rod length, spacing, rod diameter, and series
capacitance along with the normal Yagi dimensions, enforces rod-length,
spacing, positivity, and mast/guy collision constraints, and keeps the fixed
gamma segmentation; invalid candidates are rejected before solving. With
`nec2c`, **Optimize...** shows the explicit MoMWire-only policy error before
opening the optimizer dialog (no automatic switch or fallback). Gamma remains experimental with no measured reference; verify the result
against the equivalent L/Pi/T matching network. Evidence is **B** for the
published Cebik 28 MHz comparator and **C** for the product geometry and
optimizer (no level A and no accuracy claim); the GM1 18-case sweep found a
persistent NEC-4/corrected-MININEC method split with no case inside the gamma
cross-engine tolerance.
**Load NBS 5-element preset** fills
the NBS TN-688 0.8λ starting geometry scaled to the selected frequency. A new
Yagi editor starts at **145.000 MHz** with that preset scaled from its published
**50.1 MHz** reference; the scaled default is a starting point, not the
published 50.1 MHz design. Changing the frequency in the form rescales the
current element positions and lengths by the wavelength ratio only while the
table is still pristine. After you edit an element, position, or radius, or add
or remove an element, a frequency change preserves the geometry and shows a
message; use **Load NBS 5-element preset** or **Design → Estimate
Dimensions...** to rebuild a starting design. If the element dimensions do not
look consistent with the current frequency, the form shows a warning. A
grossly inconsistent Yagi is rejected by the optimizer with
`optimize.unavailable.frequency_mismatch` instead of starting a search on the
wrong antenna. **Optimize...** derives element, gap, and
height ranges from the current normalized geometry and the actual element
radius; there is no fixed 0.05 m element floor, and the step scales with the
search span. The DL6WU length and gap taper are preserved during the search.

Set **Tapered tip length** and **Tapered tip radius** to add a smaller-radius
tip section to both ends of every element. A zero tip length keeps straight
elements. Tapering is not supported together with a folded driven element or a
beta/hairpin match, because those driven-element wires already have a separate
matching topology. The model uses physical tip-to-tip element lengths and does
not apply a boom-mounting correction; use published or measured lengths when
the boom diameter and clamps matter.

The NBS preset is reference-backed for gain: the published design has 9.2 dBd
gain over a half-wave dipole. The published design uses a folded driven
element; enable the folded option to model it with a **4:1** starting
transformer. The feed impedance is not the reference impedance in the straight,
folded, or beta/hairpin case, so tune the matching with the solver, the
transformer ratio, or the matching network. A 4:1 transformer alone does not
cancel a reactive feed; use the beta/hairpin match or retune the geometry when
needed. Once you edit positions or lengths, the result is an
experimental geometry with no external reference; simulate it and judge it on
its own modeled performance. The design panel keeps the element table editable;
use **Edit Custom Wires...** only when you want raw coordinates.

## Create a Moxon

Choose **File → New Antenna... → Moxon rectangle** to generate a two-element
Moxon with a reflector and driven element with bent tips. Set the element
width, spacing, tip lengths, height, azimuth, polarization, radius, material,
and ground. Horizontal polarization places the rectangle in a horizontal
plane. Vertical polarization places the complete rectangle in a vertical plane
while the boom stays horizontal. Height is the boom centerline, so a vertical
Moxon needs `height > width / 2` to keep the rectangle above ground. The dialog
reports the remaining tip gap. A new Moxon editor starts at **28.500 MHz** with
the published Cebik 20 m dimensions scaled to that frequency. Use **Load 20 m
reference scaled to current frequency** to scale the published Cebik 20 m
dimensions to the frequency in the editor; it preserves the current height,
ground, wire radius, polarization, and material. The exact 14.17 MHz dimensions
are reference-backed for impedance, gain, and front-to-back ratio; the 28.500
MHz default and any scaled or edited geometry are heuristic starting points
with no independent reference.

The editor warns when the gap or tip proportions leave the Moxon geometry
envelope: gap/λ, gap/depth, gap/width, width/depth, tip/depth, and tip-sum/depth
must stay within the documented construction limits, and the gap must clear the
conductor diameter. The same check runs in the domain model and the family
optimizer. A scaled reference whose gap cannot clear a thick wire is reported
as unsupported rather than silently changing the conductor.

Changing the design frequency rescales the rectangle only while its width,
depth, and tip fields are still the generated default. After a managed
dimension is edited, the geometry is preserved and the form shows a message;
use **Load 20 m reference scaled to current frequency** to rebuild the starting
dimensions. If the rectangle width is grossly inconsistent with the design
frequency, the form warns that geometry and frequency disagree. The optimizer
uses the same construction envelope and will not start from a mismatched
Moxon.

**Design → Estimate Dimensions...** is reference-scaled only inside the 20 m
band (14.0–14.35 MHz); the exact 14.17 MHz dimensions are preserved. Outside
that band the estimate is heuristic, with a wider tolerance and a warning that
the wire radius is not scaled. The scaled gap must clear two conductor
diameters; if it does not, the estimate is rejected. Reduce the wire radius or
use a higher frequency, and verify the high-frequency Moxon with simulation or
measurement.

At VHF/UHF the family may be marked **experimental** or the optimizer may be
unavailable: the published reference is a 20 m design, and a scaled gap can be
comparable to the conductor. To rebuild a valid starting design, open the
intended frequency, use **Load 20 m reference scaled to current frequency**,
and reduce the wire radius until the dialog no longer reports a conductor
conflict. A frequency change never silently resizes tuned geometry. The
optimizer uses bounds relative to the current dimensions; before solving, the
app may reduce segments on a short wire or select the extended thin-wire
kernel when the solver supports it. A segment/radius ratio below 2, or a long
wire over-segmented below `1e-3 λ`, blocks the run with
`optimize.constraint.model_quality`. These checks establish a resolvable
model, not measured accuracy.

## Create a log-periodic array

Choose **File → New Antenna... → Log-periodic (LPDA)** to generate a
straight-element log-periodic dipole array. The editor starts from the
published Cebik 10 m reference: 28-30 MHz, four elements, 1.0 in diameter,
a 75 Ω transposed phase line, and a direct 1:1 feed. The **Load Cebik 10 m
reference** button restores those values at the current low frequency while
keeping the height, azimuth, ground, and material controls.

The main controls are the low and high design frequencies, the longest element
length, τ and σ, the element count, the phase-line characteristic impedance and
velocity factor, and the feed transformer ratio. The read-only element table
shows the generated length, spacing, and position of every element. Changing the
low frequency scales the longest element and the band ratio; the reference
preset is the recommended starting point for a new band. The feed is at the
front (shortest) element center. The rear element center short-terminates the
phase line, and each line section is crossed relative to the previous one.

The model is a normal wire and transmission-line model. The phase line is an
ideal lossless two-port; the balun, feed-line loss, rear stub, boom, mast, and
construction tolerances are not modeled. The family evidence is **B**: the
straight-element Cebik geometry reproduces the published NEC-4 gain and
front-to-back ratio at 29 MHz, but that is a published-model comparison, not a
measurement. The ARRL/Cebik 7 MHz wire design sweeps its elements forward 60°
and is not reproduced by this straight-element family. There is no full τ/σ
optimizer; use the design table or a solver sweep.

## Create an inverted-V

Choose **File → New Antenna... → Inverted-V** to generate a first-class
two-leg inverted-V. Set the apex height, leg length, included angle,
azimuth, wire radius, material, and ground. The dialog shows the resulting
horizontal span and end height. The default ground is finite ground; choose
**Free space** only if you deliberately want a free-space model. The feed is at
the apex.

If the requested apex height would put the leg ends below ground, the
frequency-first estimator widens the included angle (and raises the apex if
needed) and reports a warning. Manual entries must keep the ends above ground;
the form rejects a geometry that would cross the ground plane. This is an
experimental generator: its geometry and frequency scaling are tested, but it
has no independent numerical reference for gain or impedance.
Simulate it and judge the modeled performance; the design panel keeps the
generator fields editable. Use **Edit Custom Wires...** for raw coordinates. The
construction view is the front elevation, so the included angle is visible.

## Create an inverted-L

Choose **File → New Antenna... → Inverted L** to generate a bent end-fed wire
with a vertical section and a horizontal top run. Set the vertical length, the
horizontal length, the base height, azimuth, wire radius, material, and ground.
The feed is at the base of the vertical section; the azimuth is the direction
of the horizontal run. Base height keeps the feedpoint and the top corner above
ground.

The generator is experimental: the bent-wire geometry is tested, but there is
no independent numerical reference for gain, impedance, or the matching
network. **Estimate Dimensions...** is disabled until a source-backed estimator
exists; **Optimize...** searches the vertical length, horizontal run, base
height, and conductor radius jointly. The construction view is the front
elevation, which shows the vertical section and the horizontal top run.

## Create a Ringo

Choose **File → New Antenna... → Ringo** to generate a half-wave vertical with
a horizontal matching ring at its base. Set radiator length, ring diameter,
ring height, ring side count, radius, material, and ground. The ring height
must be positive when using a ground model; the default is 0.25 m. Ringo is a
first-class experimental template with an inline editor.

## Create a half square or bobtail curtain

Choose **File → New Antenna... → Half square** or **Bobtail curtain** to generate
a self-contained vertical array. Both variants are monoband, broadside, and
vertically polarized:

- The **half square** has two quarter-wave verticals joined by one half-wave top
  wire. It is fed at the top corner of one outer vertical.
- The **bobtail curtain** has three quarter-wave verticals joined by two
  half-wave top wires. It is fed at the top junction of the center vertical.

The shared editor selects the array type and sets the overall horizontal span,
vertical length, base height, feed offset, azimuth, wire radius, material, and
ground. The **feed offset below top junction** moves the feed down the fed
vertical as a matching adjustment; zero is the published current-feed point.
Do not feed either array at a bottom corner: that is a high-voltage point and
produces a very high impedance. The **Load Cebik reference scaled to current
frequency** button scales the published 62.4 x 39 ft half-square or 125 x 38 ft
bobtail dimensions from 7.15 MHz to the current frequency, preserving the base
height, feed offset, radius, material, and ground. Those are free-space,
maximum-gain starting dimensions; scaled geometry is not independently
validated for gain, impedance, or a specific site.
The construction sheet lists the individual vertical and top-wire cuts. The
construction view is the front elevation. Neither template has a
frequency-first estimator; **Optimize...**
searches the horizontal span, vertical length, base height, feed offset, and
conductor radius jointly.

## Create a J Pole or Slim Jim

Choose **File → New Antenna... → J Pole** or **Slim Jim** to generate a vertical
radiator with a parallel matching stub. Set radiator length, stub length,
spacing, feed offset, base height, radius, material, and ground. The base
height must be positive when using a ground model; the default is 0.25 m to keep
the base connector out of the NEC ground plane. Slim Jim adds the top connector
and is also available by enabling **Folded** in the J Pole editor. Both are
first-class experimental templates. The construction view is the front
elevation; it dimensions the radiator or upper section, the stub or lower
section, the left leg, the gap, the stub spacing, the feed offset, and the base
height.

## Create a Flower Pot

Choose **File → New Antenna... → Flower Pot** to generate the half-wave VK2ZOI
coax vertical. The physical feed connector is at the bottom of the choke; the
choke isolates the feedline below it from the radiating structure. Above the
choke are the full-coax lower arm (the outside of the shield radiates) and the
center-only upper arm. The two arms meet at the shield end. The solver uses a
center-fed two-wire **equivalent** with its source at that junction, not at the
physical feed.

The editor separates these quantities:

- **feed height**: the physical connector at the bottom of the choke;
- **choke height**: construction-only, 45 mm for the published 2 m row and
  63 mm for 6 m; the lower cut starts above it;
- the **physical cut lengths**: 0.457 m top and 0.447 m bottom at 146 MHz, or
  1.273 m and 1.245 m at 52.7 MHz;
- the **NEC electrical model scale**, fixed at 1.087 and applied centered on the
  junction/source only to obtain the solved equivalent. The lower electrical
  tip extends below the physical lower cut, so the feed plus choke must keep
  that scaled tip above ground.

The 0.88 construction shortening factor is a separate published construction
factor, not a velocity factor and not interchangeable with 1.087. The
**Load 2 m** and **Load 6 m** buttons restore the published rows, including the
choke height. The choke is ideal in the model; its impedance, self-resonance,
common-mode current, coax dielectric loss, and the PVC conduit loading are not
modeled. The template does not claim 50 Ω, gain, or bandwidth. The construction
view is the front elevation, showing the physical feed, the choke, the lower
and upper cuts, the junction/NEC source, the electrical tail, and a
not-to-scale choke inset.

## Create an end-fed half-wave (EFHW)

Choose **File → New Antenna... → End-fed wire / EFHW** to generate a wire fed at
one end, optionally sloping between feed and far-end heights. Set the physical
wire length, feed height, end height, azimuth, radius, material, and ground; the
horizontal run is derived from the height difference. The **EFHW band preset**
buttons load the published ARRL 40/20/10 m lengths (66/33/16 ft), a 49:1
transformer, and a 0.05λ counterpoise starting point. Enable **Use counterpoise**
to model it as a drop from the feed plus a horizontal wire; disable it to remove
the counterpoise while keeping its last values for later. The transformer ratio
is an ideal feed-point transformation: `49` means a 49:1 unun, so the
antenna-side impedance is divided by 49 for the reported impedance and SWR. If
the requested end height is outside the wire's vertical reach, the frequency-
first estimator clamps it to the nearest reachable height and reports a warning.
EFHW is a first-class experimental template with an inline editor.

The **Fixed feed section** is a modeling partition at the start of the same
wire, not an extra conductor; it stabilizes the NEC end-fed source. When the
real counterpoise is disabled, a short **installation return** (0.10 m by
default) models the unavoidable coax/mast/earth path. It is a model proxy, not
a physical radial, and is modeled for the solver but not drawn or included in
the wire schedule/BOM. The return terminates at the ground plane; when the feed
is at ground level it is a 0.10 m wire on the ground plane. The real coax
routing dominates the SWR. The **Return path** selector makes the model explicit:
**Automatic (legacy)** keeps the previous counterpoise-or-proxy behavior,
**Installation proxy** forces the 0.10 m model proxy, **Counterpoise** forces the
physical counterpoise, and **Coax shield** models the shield as a straight wire
return. The coax-shield option is an approximation: it does not model
common-mode choking, shield transfer impedance, or the real cable route, so its
absolute SWR is informational. When the coax-shield path is selected, an
optional **Feedpoint common-mode choke** section accepts measured series R and
X at the measurement frequency plus a source description. The choke is placed
at the feedpoint in series with the shield. Positive X becomes a series
inductance and negative X a series capacitance; R is held constant. This is a
bounded feedpoint model, not a shack-end choke or a shield-transfer-impedance
model. The editor warns if the measurement frequency differs from the design
frequency or if the choke is predominantly reactive. See
[ADR-0037](ADR/0037-common-mode-return-model.md). The editor warns when either
the fixed feed section or the return/counterpoise is missing. **Check
convergence** runs the same
design with 10, 21, and 51 radiator segments and reports the R, X, and SWR
spread. For the shortened presets the verdict uses **R and X only** (absolute R
spread up to 1 Ω and X spread up to 10 Ω); the SWR is informational because the
matching unit is not fully modeled. The 80-10 preset is impedance-converged
with the current model; the 40-20-10 preset remains R/X-sensitive. Verify the
installed SWR with a VNA.

The **Design-specific matching network** section adds an optional primary-side
matching network owned by the design. It supports **L**, **Pi**, and **T**
topologies with editable L/C values and, for the L network, an
input/antenna-side shunt choice. When active, it replaces the fixed internal
unit and the family optimizer can tune its active components. A project-level
matching network still takes precedence: the design network is retained but not
applied, and the two are never cascaded. Disable the section to return to the
fixed internal unit. **Design network from current result** synthesizes a
lossless L, Pi, or T network from the current simulated primary-side impedance
and fills the fields for review; it does not apply the design automatically.
For Pi and T, **Design Q (0 = auto)** controls the loaded Q; zero selects a
value above the physical minimum, and a Q below that minimum reports no
solution. The component-Q field remains a separate loss model. See
[ADR-0038](ADR/0038-design-specific-matching-network.md).

The design panel's **Feed & matching** summary shows the internal EFHW matching
state, the project matching network, the feed line, and the balun loss as
separate rows. When both an active project network and an active internal EFHW
matching unit exist, the project network overrides the internal unit; it is
never cascaded. The internal values are retained but disabled until the project
network is removed. See
[ADR-0028](ADR/0028-matching-network-precedence.md).

### Shortened EFHW with a loading coil

The catalog also has **Shortened EFHW 80-10 m** and **Shortened EFHW
40-20-10 m** entries. They extend the End-fed family with a series loading
coil:

- **80-10 m:** 20.35 m from the feed to a 110 µH coil, then 2.39 m of top
  wire; 49:1 transformer and a 100 pF matching capacitor. The reference is
  G0KYA, also documented by EA7EER and G4WIF.
- **40-20-10 m:** 10.01 m from the feed to a 23 µH coil, then 1.85 m of top
  wire; 49:1 transformer and a 100 pF matching capacitor. The reference is
  the radioaficion.com / PA0EJH schematic.

Both presets open horizontally at 10 m by default. Change the feed and end
heights for a sloper or vertical installation. The coil position, inductance,
and optional series resistance are editable; the Q is reported when a resistance
is entered.
The shortened presets also use the fixed feed section and the installation-
return proxy when no real counterpoise is enabled. The loading coil is modeled
at a fixed node: the radiator is partitioned at the published coil offset, and
the coil section keeps three segments, so changing the radiator segmentation
does not move the coil. The wire schedule and bill of materials merge the
modeling partitions into one physical conductor for straight designs; a bent
design lists the vertical and horizontal sections separately.
The 100 pF capacitor is modeled as an ideal **primary shunt** across the 49:1
transformer; the transformer leakage is an editable starting value (0.198 µH)
from Squash Practice's measured 49:1 transformer, not this exact build. The
**Transformer model** selector can switch from the ideal ratio to a measured
49:1 reference (2xFT114-43, 5T/30T) that adds 2.7 pF of secondary winding
capacitance and 25.8 µH of magnetizing inductance, both referred to the primary.
That preset is a reference build, not a measurement of your transformer. The
**Transformer loss** selector can add the same reference build's measured loss
table: 0.43/0.33/0.30/0.32 dB at the 80/40/20/10 m band centers. The values are
interpolated in log frequency between 3.75 and 28.5 MHz and clamped outside
that range. The model is off by default, requires a 49:1 ratio, and is reported
separately from mismatch loss and from the project balun/unun loss. It is not a
universal loss model, and the source measured one build at 50 W FT8, not your
transformer. The common-mode choke, ground, support geometry, capacitor ESR,
and coax-shield loss are not modeled. The 40-20-10 preset follows the
23 µH/100 pF schematic; CA4EMT documents a different 34 µH/150 pF variant.
When a project matching network is active, it replaces this internal unit
instead of cascading with it; the internal 100 pF/leakage values stay in the
design and are marked retained, not applied.
The results also warn when this fixed input-shunt network cannot match a load
resistance above the source reference. The warning reports the theoretical SWR
floor and points to the transformer ratio or the antenna return path; it is not
a request to change the published geometry. The check applies only to the
internal end-fed network, not to project networks or other families.
The shortened presets also show a **Model confidence** row in the Diagnostics
confidence card and in reports. It states that absolute SWR is informational and
that the 0.10 m installation return is a model proxy, not a physical
counterpoise; the real coax, mast, or earth path dominates the measured SWR.
Use **Check convergence** and the R/X spread, then verify the installed antenna
with a VNA. The 40-20-10 m preset carries an additional editor warning because
its standard 10/21/51-segment convergence check remains R/X-sensitive; a
segmentation spike found no single coil-section length that improves both
shortened presets without degrading the other, so the model is unchanged and
absolute SWR stays informational.
Enable **Inverted-L bend** to model the published installation: the
**Vertical section** is measured from the feed, the horizontal run is the
remaining wire length, and the form shows the resulting top height. The G0KYA
starting installation is about 8 m vertical and 15 m horizontal; the model
uses a sharp 90° corner and has not been independently validated. The default
is the straight horizontal installation, so existing designs are unchanged.
Edited or frequency-scaled geometry is experimental. Automatic frequency-first
estimation is disabled for these loaded presets. The matching capacitor and
transformer leakage remain context values in the family optimizer; they are not
optimized until a measured transformer model is available.

The frequency is the **design frequency** for the half-wave radiator; the
matching transformer and counterpoise remain installation-specific. Use
**Choose analysis bands...** to select the harmonic plan. The default for a
40 m design is 40/20/10 m, and the chosen plan is stored with the design.
Random wire is treated as tuner-assisted instead: its default analysis plan is
80–10 m, but changing that plan does not change the non-resonant wire length.

## Create a sloper

Choose **File → New Antenna... → Sloper** for an end-fed half-wave wire sloping
from a high feed point to a lower far end. The preset starts with a 10 m feed
height, a 49:1 transformer, and a 0.05λ counterpoise. The end height is chosen
so the height difference fits inside the wire length. These are application
starting points; tune the length, slope, transformer, and counterpoise with the
solver. The design is an `EndFedParameters` design with the `sloper` preset, so
the inline end-fed editor remains available and the reports label it as a
sloper.

## Create a random wire

Choose **File → New Antenna... → Random wire** for a non-resonant end-fed wire
with a 9:1 transformer and a 0.05λ counterpoise. The preset starts with a 17 m
wire at 10 m height. The length is intentionally non-resonant and is an
application starting point; tune it for the bands and the matching you use.
The design is an `EndFedParameters` design with the `random_wire` preset. Its
80–10 m default is an analysis band plan, not a continuous low/high geometry
input; use **Choose analysis bands...** in the generator to customize it.

## Create a G5RV

Choose **File → New Antenna... → G5RV** for the published 102 ft dipole with a
symmetric matching line. The preset uses a 31.1 m dipole and either:

- 300 Ω, 8.84 m (29 ft), or
- 450 Ω, 10.36 m (34 ft).

The dipole height, feed height, azimuth, radius, material, and ground are
editable. The matching line is modeled as a lossless geometry transmission line
between the dipole center and a short source wire. Set the line velocity factor
for your actual ladder line; the default `1.0` treats the published length as
the electrical length. The transmitter coax is not part of the antenna model;
add it with **Simulation → Feed Line...** if you want its loss and impedance
transformation.

The preset is multiband: the design panel starts with a **41-point
3.5–30 MHz sweep** so you can inspect the G5RV bands. The pattern resolution is
**Auto (max)** by default: AntennaDesk estimates the saved project size and
uses the finest pattern step that fits. The 41-point default uses a 1° pattern
at nine band snapshot frequencies. If even the coarsest pattern would be too
large,
it disables the far-field pattern and leaves the impedance/SWR sweep intact.
The panel shows the requested and effective resolution after a run.

The published dimensions are reference-backed (Carr, *Practical Antenna
Handbook*, via the Wikipedia G5RV article); the lossless TL model and the
installation are simplified. **Optimize...** searches dipole length, height,
feed height, line impedance, line length, velocity factor, and conductor radius
jointly. Tune the final line length, velocity factor, and feed line for your
installation.

## Create a ZS6BKW

Choose **File → New Antenna... → ZS6BKW** for a multiband doublet with a
matching section. The preset offers two documented variants:

- **Cebik/W4RNL reference:** 28.4 m wire with a 13.6 m, 400 Ω matching section.
- **Commercial variant:** 27.5 m wire with a 12.2 m, 450 Ω matching section.

The dipole height, feed height, azimuth, radius, material, ground, and line
velocity factor are editable. The matching section is a lossless geometry
transmission line between the dipole center and a short source wire; add the
transmitter coax with **Simulation → Feed Line...** when needed.

The Cebik reference gives usable no-ATU matches on **40, 20, 17, 12, and 10 m**;
80, 30, and 15 m are poor matches without a tuner. The design panel starts with
a **100-point 7.0–29.7 MHz sweep**, and **Band analysis** preselects
the five no-ATU bands. **Optimize...** searches the wire length, height, feed
height, line impedance, line length, velocity factor, and conductor radius
jointly. Dimensions are starting points: height, ground, line velocity factor,
and installation change the match. See L. B. Cebik, W4RNL, “The G5RV
Antenna System Re-Visited, Part 3: The Almost-No-ATU ZS6BKW”, and PA0FRI’s
commercial variant notes.

## Create a Zepp

Choose **File → New Antenna... → Zepp** for a classic 3/4-wave end-fed Zepp.
The preset starts with:

- radiator = practical half-wave length at the design frequency;
- matching stub = practical quarter-wave length at the design frequency;
- conductor spacing = 0.05 m, about 469 Ω with a 1 mm radius;
- feed/base height = 1 m; the radiator sits one stub length above the base.

The matching section is real geometry: one conductor connects to the radiator,
the second is open at the antenna end, and both join at the base connector. The
feed is the midpoint of that connector. The radiator length, stub length,
spacing, base height, azimuth, radius, material, and ground are editable. The
estimated impedance is shown for the current spacing and radius. **Set starting
dimensions from frequency** resets the radiator and stub to the half/quarter-wave
starting values.

The 1:1 common-mode choke at the transmitter end is required but not modeled;
NEC-2 has no choke or ferrite element. The coax and common-mode current are also
outside the model. Band analysis starts with odd harmonics (40/15 m for a 7.1
MHz design); even harmonics have severe stub imbalance. **Optimize...** searches
radiator length, stub length, conductor spacing, base height, and conductor
radius jointly. Tune the radiator and stub for the installed height, ground,
and hardware.

## Create a biquad or double biquad

Choose **File → New Antenna... → Biquad** for two stacked square loops, or
**Double biquad** for four. Both variants share horizontal rails. The feed is
at the midpoint of the central rail and an optional rectangular wire reflector
sits behind the driven plane.

The editor sets the design frequency, loop side, base height, reflector
enabled state and spacing, azimuth, radius, material, and ground. **Load
quarter-wave starting dimensions** sets the loop side to a quarter wave and the
reflector to half that side (an eighth wave). The feed height is derived from
the base, loop side, and loop count. The biquad is a broadband starting point,
not a validated multiband design. **Optimize...** searches loop side, base
height, reflector spacing when enabled, and conductor radius jointly. The
reflector can be disabled in the editor; the spacing is then excluded from the
optimizer.

The biquad's quarter-wave loop side and eighth-wave reflector spacing are
**published starting dimensions** (level B). The model uses a wire-rectangle
reflector and shared rails rather than the published solid reflector, so gain,
feedpoint impedance, and bandwidth are not independently validated. Simulate or
measure the installed antenna before relying on the result. The **double
biquad** remains experimental because its four-loop vertical stack differs from
the published side-by-side double-biquad topology.

## Create a loaded / linked dipole

Choose **File → New Antenna... → Loaded / linked dipole** for a portable
center-fed dipole. Set the frequency, orientation, full wire length, height,
link/coil offset from the feed, and either symmetric loading coils or open
links.

- **Loaded**: the full wire is active and a series R-L coil sits at each link
  position. The editor exposes inductance in µH and series resistance in Ω;
  the reported Q is `2πfL / R`. The model is an ideal series R-L load, not a
  core-loss calculation.
- **Linked**: the outer sections are disconnected and only the center section
  of length `2 × offset` remains active. Link contact resistance and physical
  link hardware are not modeled.
- **No coils**: with coils disabled, the closed-link state is a plain dipole.

**Optimize...** searches the active/full length, link offset, height, coil
inductance and resistance when enabled, and conductor radius jointly. The
family is classified **experimental**; tune the final geometry and coil with the
solver or a measurement.

## Create a hexbeam

Choose **File → New Antenna... → Hexbeam** for a single-band broadband beam
with an M-shaped driven element and a U-shaped reflector around the rear of a
six-spreader frame. The editor sets the frequency, driver and reflector
half-lengths, turning radius, tip gap, height, center feed gap, reflector
fore-aft trim, azimuth, conductor radius, material, and ground.

The defaults are the published G3TXQ 20 m reference at 14.184 MHz: 218 in
driver half, 412 in reflector total, 24 in tip gap, and 130 in turning radius.
The generator scales that reference to the requested frequency; **Load starting
dimensions** reapplies the scaling after a frequency edit and keeps the
installation height, conductor, ground, and azimuth.

The driver knees lie on the 30° front spreaders, the reflector wraps the rear
three sides, and 24 in tip spacers connect the driver tips to the reflector
ends. The modeled span is the frame diameter, about 6.60 m at 20 m, and every
wire point stays inside the turning radius.

Use the **Bands** checkboxes to seed a nested 20/17/15/12/10 m stack from the
published G3TXQ rows, or add the optional 6 m row from the K4KIO G3TXQ guide
(58.5/112.5/6.5 in at 53.0 MHz, 4 in below 10 m). The 6 m row is an opt-in
starting dimension; its interaction with the crowded 10 m stack is not
validated. The band table is editable: double-click a cell to change
the label, frequency, driver/reflector halves, tip gap, feed gap, or vertical
offset. **Add band** appends an empty row (up to six) and **Remove band**
deletes the selected row; removing down to one row returns to a single-band
design. Rows must stay ordered from lowest to highest frequency, and the first
row is the largest band that defines the shared turning radius. Unchanged cells
keep their exact values; custom rows are marked in the editor and in reports,
and switching to a published preset asks before discarding them. The reference
height is the lowest selected band, and the other bands are stacked by their
vertical offsets. Use **Active band** to choose which band's
dimensions and feed marker are shown and emphasized in the scene; the other
bands stay visible and the selection is not saved with the design. The 20 m row used by the family is
218 in driver half, 412 in reflector total, 24 in tip gap, and 130 in turning
radius. **Analyze Bands** defaults to the bands selected in the design and
drives one band at a time while the other bands remain passive; this avoids
driving several separated ideal sources at once. **Estimate Dimensions...**
creates a single-band reference-scaled start and warns that the remaining
bands must be added in the editor. In multi-band mode, changing the primary
frequency uniformly scales the selected published stack only while the target
stays inside the primary band; the result is marked reference-scaled, labels
are nominal, and out-of-band targets are rejected. Full multi-band optimization
is not available; the real coax harness, inter-band coupling, and balun are not
modeled. **Optimize...** searches the driver and reflector halves, turning
radius, tip gap, height, and conductor radius jointly for a single-band design.
For a multi-band design it targets the **Active band**: it searches only that
band's driver and reflector halves, tip gap, and height, while the shared
turning radius, conductor, and the other bands stay fixed. The dialog shows the
target band, and each candidate excites only that band. The shared frame fit,
conductor spacing, and adjacent-band clearance are validated. Optimizing each
band independently is not the same as optimizing the complete stack. Gain,
front-to-back ratio, and impedance are not independently validated.

## Create a trapped Yagi

Choose **File → New Antenna... → Trapped Yagi** for a two-band Yagi with one
parallel LC trap pair on every element. The editor sets the low- and high-band
frequencies, element count, driven element length, reflector and director
spacing, length factors, trap inset, trap frequency and inductance, height,
azimuth, conductor radius, material, and ground.

The traps are resonant on the high band, so the outer tips are effectively
isolated there; on the low band they load and shorten the elements. The
generator seeds the geometry at the requested low/high band; **Load starting
dimensions** sets the driven element to a half wave at the low band, the trap
inset to a quarter wave at the high band, and the spacing to a fifth wave,
while keeping the trap inductance, element count, scales, height, conductor,
ground, and azimuth. **Optimize...** searches the driven length, reflector and director
factors and spacing, trap inset, trap inductance, height, and conductor radius
jointly. The element count, band frequencies, azimuth, ground, and material
remain user context.

The trapped Yagi is classified **experimental**. The traps are ideal parallel
LC loads with no core or dielectric loss; boom mounting, trap hardware, feed
line, and matching network are not modeled. Gain, front-to-back ratio, and
impedance on either band are not independently validated.

## Create a discone

Choose **File → New Antenna... → Discone** for a broadband vertical antenna
with a radial-wire cone and a larger top disc. The editor sets the frequency,
cone height and base radius, disc radius, base height, feed gap, radial wire
count, azimuth, conductor radius, material, and ground.

The generator seeds the cone at the requested frequency; **Load starting
dimensions** sets the cone to a quarter-wave slant with a 30° half-angle and a
disc radius of 0.7 times that slant. It keeps the base height, feed gap, wire
count, conductor, ground, and azimuth. **Optimize...** searches cone height,
cone radius, disc radius, base height, and conductor radius jointly. The wire
count, feed gap, azimuth, ground, and material remain user context.

The discone is classified **experimental**. The cone and disc are radial wire
approximations, not solid surfaces; the coax, mast, and feed transition are not
modeled. Impedance, bandwidth, and pattern are not independently validated.
The default band analysis is a heuristic broadband range from 0.5x to 1.5x the
design frequency. Use it as a starting point and verify with the solver or a
measurement.

## Create a quad beam

Choose **File → New Antenna... → Quad beam** for a two- or three-element beam
built from square loops. The reflector sits behind the driven loop and the
optional director in front. The feed is the midpoint of the left vertical side
of the driven loop.

The editor sets the frequency, loop count, driven loop side, reflector and
director spacing, bottom height, reflector and director length factors, boom
azimuth, radius, material, and ground. The frequency seeds the starting
geometry: a new or changed-template design sets the driven loop side to a
quarter wave and the spacing to a fifth wave at that frequency. **Load starting
dimensions** recalculates those electrical dimensions after a frequency edit
and preserves the current bottom height, conductor, ground, length factors, and
transformer; the bottom height is an installation value and is not reset to a
quarter wave. **Estimate Dimensions...** uses the same starting heuristic,
asks for the two- or three-element variant, and preserves the reflector/director
factors and transformer when applying. **Optimize...** searches the loop side,
spacings, height, reflector factor, director factor when enabled, and conductor
radius jointly. The loop count, azimuth, ground, and material remain user
context.

The quad beam is classified **experimental**. The loops are ideal thin-wire
squares; the boom, spreaders, mast, feed line, and matching network are not
modeled. Gain, front-to-back ratio, and feedpoint impedance are not
independently validated. Verify the pattern and match with the solver or a
measurement.

## Create a Quagi

Choose **File → New Antenna... → Quagi** for a VHF/UHF hybrid beam with a
square loop reflector, a square driven loop, and linear directors on a
nonconductive boom. The reference selector offers the published 2 m WB4WEN
7/8-element and ARRL Handbook 7-element models, the N6NB original 8-element
144.5/147 MHz tables, and the 70 cm ARRL Table 19 15-element design. Selecting
a reference loads its geometry at the anchor frequency; **Load reference
geometry** reloads it at the current frequency while keeping installation
fields. The editor exposes the loop sides, driven spacing, director table,
boom/loop-center height, azimuth, polarization, loop/director radii, material,
and ground. Horizontal polarization feeds the bottom-side midpoint of the
driven loop; vertical polarization feeds the side midpoint and rotates the
directors vertical.

**Estimate Dimensions...** uses the WB4WEN/Cebik 7-element 2 m reference in
144–148 MHz and the ARRL 15-element 70 cm reference in 420–450 MHz, scaling
longitudinal dimensions while retaining the published conductor radii. Outside
those ranges the estimate is heuristic with a visible warning. **Optimize...**
searches the loop sides, driven spacing, every director length/gap, height,
and both radii, with a boom constraint and ground-clearance validation.

The direct 50 Ω feed is a delta-gap source on the driven loop. Gamma/Tee
matches, balun/choke loss, feed line, metal-boom correction, spreaders, and
TW/THHN insulation are not modeled. The N6NB measured-gain window applies only
to the N6NB geometries; the ARRL 70 cm Table 19 F/B and SWR values are
`nec2c` baselines, not published accuracy targets.

## Create a ZL Special or HB9CV phased beam

Choose **File → New Antenna... → ZL Special** or **HB9CV** for a compact
two-element phased beam. The reference selector offers the Cebik 10 m ZL
Special (28.5 MHz), the Cebik/Rothammels 10 m HB9CV, and the DK7ZB 10 m, 6 m,
and 2 m HB9CV construction tables. **Load reference geometry** reloads the
selected reference at the current frequency while keeping installation fields.
The editor exposes the forward and rear element lengths, spacing, height,
azimuth, polarization, wire radius, material, and ground.

For the ZL Special, the phase-line fields set the characteristic impedance,
velocity factor, and physical length; the line must be at least as long as the
element spacing. The half twist is modeled as an ideal lossless transmission
line with a 180° polarity reversal between the rear and forward element
centers, and the feed is at the forward center. The published 0.13 λ, 35 Ω,
VF 0.66 RG-83 matching section is shown as an analysis reference only; add a
project matching network if you need a 50 Ω feed in the model.

For the HB9CV, the phase-line fields are disabled because the gamma/Tee bars,
crossed phase lines, and series capacitor are not modeled. The model uses an
ideal source pair at the element centers for pattern and gain study only; do
not treat its input impedance or 50 Ω match as a construction result. The
editor shows the ideal source ratio and phase. The 2 m DK7ZB table's printed
1020/945 mm dimensions correspond to about 147 MHz and its 2 m SS value is
180 mm; the printed table is retained.

**Estimate Dimensions...** selects the ZL Special anchor in 28–29.7 MHz and the
DK7ZB 6 m/2 m HB9CV anchors in 50–54 and 144–148 MHz, scaling longitudinal
dimensions and preserving the published radius; outside those ranges it gives
a heuristic ZL Special with a warning. **Optimize...** is available for the ZL
Special (element lengths, spacing, phase-line Z0/VF/length, height, and radius
with phase-line consistency and ground-clearance constraints). It is
unavailable for HB9CV with a visible gamma/Tee limitation. Cebik's modeled
28.5 MHz ZL Special is 6.34 dBi free space with 30.15 dB F/B; edited or scaled
designs are starting points. Boom, supports, balun/choke, feed line, and
absolute measurements are not modeled.

## Create a K9AY, Flag, or Pennant receiving loop

Choose **File → New Antenna... → K9AY**, **Flag**, or **Pennant** for a compact
vertical-plane terminated receiving loop for the low bands. The reference
selector offers the QST 1997 K9AY 160 m (1.825 MHz, 390 Ω) and 80 m (3.505 MHz,
560 Ω) geometries and the K6SE/WA1ION Flag 29 × 14 ft and Pennant 14 ft /
29 ft 10 in / 29 ft geometries with a 16:1 transformer and 900 Ω termination.
**Load reference geometry** reloads the selected reference at the current
frequency while keeping installation fields. The editor exposes the variant,
preset, loop width/apex distance, bottom and top heights, K9AY side-support
height, termination resistance and optional series reactance, feed transformer,
azimuth, wire radius, material, and ground.

K9AY is grounded at the base through a 9:1 ideal transformer and a modeled
short ground-return wire; the base node is placed about 1 ft above ground per
the QST construction text, while the 25 ft apex and 5 ft side supports keep
their published ground-referenced heights. Flag is fed at the midpoint of one
vertical side and terminated at the opposite side midpoint; Pennant is fed at
the midpoint of its vertical side and terminated at the apex. The termination is
an ideal series R/X load, the transformer is ideal, and ground rod, supports,
relay switching, chokes, feed line, and preamplifier are not modeled. The loop
fires toward the feedpoint side (+x at 0° azimuth), opposite the termination.

**Estimate Dimensions...** keeps the published broadband geometry fixed across
1.8–4.0 MHz (K9AY selects the 160 m/80 m termination preset by band) and scales
it around the anchor outside that range with a visible heuristic warning. The
loop-size guideline is about 0.31 λ of wire at the highest frequency. **Optimize...**
searches width, heights, optional K9AY side-support height, termination R/X,
transformer ratio, and wire radius with the documented 0.31 λ size constraint;
the default objective is receiving directivity (RDF) and null depth is also
available. Absolute gain, field null depths, ground conductivity, and the
Sommerfeld-versus-GN 0 finite-ground difference are explicit limitations; the
K9AY RDF regression targets the modeled 7.5/7.3 dB windows within ±1 dB, and
Flag/Pennant RDF targets the secondary 7.39 dB ±2 dB comparison only.

## Create an eggbeater or turnstile

Choose **File → New Antenna... → Eggbeater / Turnstile** for two crossed
full-wave vertical loops (Eggbeater) or two crossed horizontal dipoles with a
90° phase line (Turnstile), fed by an ideal quadrature feed with an optional
radial reflector on the eggbeater. The variant selector switches between the
two geometries. The reference selector loads the generic published presets:
M2 EB-432/RK70CM 70 cm (2 × 29-1/8 in #10 Copperweld loops, 8 × 9 in radials,
3.5 in printed reflector spacing), M2 EB-144/RK2M 2 m (28 in overall loop width
derived to circumference, 8 × 20 in radials, 10 in printed spacing), and the
Cebik 50.5 MHz turnstile (111.6 in dipoles, 0.44 in effective aluminum
diameter, 0.005 λ crossing offset, 70 Ω 0.25 λ lossless phase line, 1 λ height).
The editor exposes variant, preset, frequency, height, loop wire length,
reflector controls, crossing separation, ideal source amplitude/phase (or
dipole length and phase-line impedance/velocity factor/electrical length),
azimuth, wire radius, material (copper default), and ground. **Load reference
geometry** reloads the selected preset geometry while preserving installation
fields such as material, radius, ground, and azimuth.

The canonical model uses an ideal 90° quadrature feed: two ideal sources for
the crossed loops (the presets use −90° for RHCP on the skyward +Z axis) or a
lossless phase line for crossed dipoles. The proprietary M2 balun/phasing
harness, hub plate, mast, matching section, feed-line loss, and satellite-link
performance are not modeled. **Estimate Dimensions...** uses the published M2
70 cm anchor (`reference_scaled` in 420–450 MHz), the derived 2 m envelope
(`heuristic`), the exact Cebik 50.5 MHz turnstile model (`reference_scaled` in
49.5–51.5 MHz), and documented frequency-scaled heuristics elsewhere with
visible warnings; it does not claim absolute gain, axial ratio, harness loss,
or satellite-link accuracy. **Optimize...** searches loop circumference or
dipole length, height, crossing separation, reflector radial length/spacing,
ideal source amplitude/phase or phase-line impedance/electrical length, and
wire radius, using the common objectives plus maximum CP gain (default) and
minimum axial ratio. The optimizer uses the existing peak-pattern CP/AR
metrics; dedicated skyward-axis and low-angle-horizon objectives are not
implemented, and the context note records that limitation plus the lossless
ideal feed. The scene draws every canonical wire, the dashed phase-line overlay
for the turnstile, feed/source markers, semantic dimensions, and a top-view
reflector radial inset; the 70 cm and 2 m QA conditions and recorded deltas are
in [`spikes/eggbeater-geometry.md`](spikes/eggbeater-geometry.md).

## Create a generic trapped multiband vertical

Choose **File → New Antenna... → Trapped vertical** for a generic 2–4 band
vertical with ideal parallel LC traps, a radial screen, and optional top-hat or
loading-coil fields. The reference selector loads the two published generic
anchors: I3RKE 40/20 m (5.1 + 2.0 m radiator, 10.3 µH / 12 pF trap, 2 × 5.1 m
+ 2 × 10.4 m elevated radials, 2.0 m base) or Antentop/K2GU 4B-W3DZZ
40/20/15/10 m (5.1 + 3.2 m radiator, 5.1 µH / 25 pF trap, 4 × 10.5 m
counterpoises at 45°, base height derived as 7.4246 m so the tips reach ground).
Preset IDs are generic, not commercial brand names. The editor exposes the band
frequency line (2–4 comma-separated MHz values), preset selector, radiator and
base heights, trap table (position, L, C, R), radial-group table (count,
length, angle, droop, optional band), top-hat/loading-coil controls, wire
radius, material, and ground. **Load reference geometry** reloads the selected
anchor geometry while keeping material, ground, and radius.

Traps are ideal parallel RLC `ParallelLoad` values with R = 0 in the presets; no
trap Q, core/dielectric loss, thermal rating, commercial base matching network,
or brand geometry is modeled. A positive trap R is preserved as an explicit
loss input. The feed is a direct 50 Ω delta-gap source at the base; any
matching network belongs in the project feed chain. **Estimate Dimensions...**
shows the band-frequency field: exact 40/20 m and 40/20/15/10 m band sets keep
the published anchor sections and exact printed L/C (with a warning that base
matching and trap loss are not modeled, plus the 4B-W3DZZ 15/10 m poor-match
warning); other 2–4 band combinations use a heuristic quarter-wave base
section/trap with anchor L/C ratio and quarter-wave per-band radials and say so
visibly. **Optimize...** searches radiator/base heights, trap positions/L/C
(and R only when non-zero), radial group count/length, wire radius, and optional
top-hat/coil fields; objectives are band-center SWR (including operating-band
SWR) and an efficiency proxy. Gain, F/B, RDF, and pattern objectives are not
offered, and trap thermal ratings are not modeled. **Analyze Bands** sweeps
each declared band with trap-aligned radiator segmentation.

The published I3RKE expected gain (1.31/0.75 dBi) and SWR ~1.3/1.2 are
report-only context at evidence ceiling C; modeled insights at the documented
QA conditions are recorded in
[`spikes/trapped-vertical-geometry.md`](spikes/trapped-vertical-geometry.md).
In brief, the ideal 20 m resonance is within the ±5% frequency window around
14.24 MHz and the 30–40 Ω trend, while the 1 mm-wire 40 m resonance sits near
7.78 MHz (thicker 15 mm lower-tube radius moves it to ~7.08 MHz). For the
four-band anchor, the explicit 10.5 m radial screen gives a 40 m SWR near 2.0
and strongly warns on 15/10 m (ATU-needed in the source); an ideal-ground
reference without explicit radials gives 37 Ω at 20 m but does not match every
MMANA X value because the source installation conditions are unstated. Absolute
gain, pattern, trap loss/Q, and commercial-clone accuracy are not claimed.

## Create a stacked Yagi

Choose **File → New Antenna... → Stacked Yagi** to compose two to four
identical Yagis on one vertical stack. The editor contains the complete base
Yagi table and installation fields plus **Levels**, **Level spacing**,
**Maximum top height**, **Phase step per level**, and **Additional-level
voltage ratio**. **Load starting dimensions** rebuilds the base Yagi from the
NBS five-element preset at the current frequency and sets a half-wave level
spacing while keeping the level count, phase step, amplitude ratio, conductor,
ground, and top-height envelope.

Level 1 is the primary feed in ideal and phase-line mode. Levels 2–4 are ideal
voltage sources with `(level-1) × phase step` and the configured voltage ratio.
The **Sources** results table reports each driven level separately; a negative
source power means that ideal source is absorbing power. In ideal and
phase-line mode the feed split is not a coupled network; the feed specification
sets the phase and splitter excess loss. Network mode co-simulates the
transmission lines; Wilkinson mode solves a real N-way divider and feed lines.
The co-simulated network mode does not model per-level matching. In Wilkinson
mode each level can have its own optional L/Pi/T network between its feed line
and the level; the primary SWR is the splitter input and the pattern is
reconstructed from the solved port voltages.
The stack uses one shared mast and one guy set for every level. A beta/hairpin
match or a folded driven element can be applied to every driven element.
Folded elements are geometry-only. In Wilkinson mode, set a per-level ideal
transformer ratio or matching network to transform the impedance; the other
feed modes use the feed network.

The **Mast diameter**, **Mast offset**, **Guy count**, **Guy anchor**, and
**Guy diameter** fields describe one shared support: the mast runs from ground
through every level and the guys attach to its top. Zero disables the support.
Copying a separate mast per level is not allowed. The **Match type**,
**Match length**, and **Match spacing** fields build the same beta/hairpin
match at every driven element.

**Feed network** selects **Ideal phase step**, **Splitter + phase lines**,
**Co-simulated TL network**, or **Wilkinson divider**. The ideal mode uses the
phase-step field directly. The line modes record a physical line from the
splitter to level 1 (**Level-1 line length**), an **Additional line per level**,
**Line velocity factor**, **Line characteristic impedance**, and **Splitter
excess loss**. Network and Wilkinson modes also record **Matched line loss** in
dB per 100 m. Wilkinson mode adds a **Divider design frequency**; zero uses the
Yagi design frequency. The phase step is derived from the additional length and
velocity factor in phase-line/network mode and is shown below the fields; in
Wilkinson mode the feed network determines the excitation. **Per-level
matching** shows one row per level; each row opens the matching-network editor
for that level and can use a different L, Pi, or T network. **Per-level
transformer** sets an ideal impedance ratio at each Wilkinson level; 1:1 means
no transformer. **Branch matched loss** applies matched attenuation to every
quarter-wave branch. **Branch impedance tolerance** and **Isolation resistor
tolerance** run a deterministic design-frequency corner check. **Isolation
resistor inductance** and **Isolation resistor capacitance** add series and
parallel parasitics to every star resistor, so return loss and isolation vary
with frequency. Branch loss and resistor
inductance are included in the network loss and S-parameters. The summary
reports worst input return loss, output isolation, and output imbalance for the
divider plus feed lines; matching networks and transformers are excluded.

In **Splitter + phase lines** the solver still uses ideal voltage sources: the
line lengths only set the phase, which is computed at the design frequency and
held fixed across a sweep. In **Co-simulated TL network** the app adds a 1 cm
numerical splitter-node wire above the stack and lossless NEC transmission-line
cards from that node to every level, including the reference line to level 1.
NEC solves the network, the primary SWR is the splitter-node input, and the
**Sources** table comes from the network connection points. The TL cards use the
physical line length at every solver frequency, so the electrical phase changes
with frequency. The splitter is an ideal N-way divider; its excess loss reduces
realized gain. **Matched line loss** is entered in dB per 100 m. Network mode
applies the matched loss plus a load-mismatch correction estimated from each
port impedance to realized gain, using each level's physical line length. The
primary SWR remains the lossless network input; the loss-induced
input-impedance shift, splitter internal mismatch, and per-level matching are
not modeled.

In **Wilkinson divider** the app builds an equal N-way divider at the declared
design frequency: each branch is a quarter-wave line of `Z0 × sqrt(count)`, the
isolation network is a star of `count` resistors of `Z0`, and each output runs
through the feed line to its level. Each level can have its own optional
**Per-level matching** L/Pi/T network between its feed line and the level, plus
an optional **Per-level transformer** ideal impedance ratio. The N-port solver
combines the divider with the antenna port admittance and applies each
transformer at its antenna boundary. The primary SWR is the splitter input, the
**Sources** table is the solved port distribution, and the pattern is
reconstructed with ideal sources at the solved port voltages. Branches,
resistors, feed lines, matching networks, and transformers are ideal unless a
matching network specifies component Q or the branch loss is nonzero;
broadband component-tolerance guarantees are not modeled. The isolation
resistor model is a first-order series R-L with parallel C; measured component
S-parameters and a broadband splitter data block are not modeled. The divider is narrowband. Use the line lengths for
the construction harness and verify the match with the solver or a measurement.

Set **Maximum top height** to the highest conductor your support allows. It is
an optional mechanical envelope: zero leaves it unset and disables the stack
optimizer. **Optimize...** searches **Level spacing** and **Phase step per
level** inside that envelope; the level count, base Yagi geometry, and
amplitude ratio stay context. In phase-line mode the search moves the additional
line length instead of the phase-step field. The search rejects a spacing that
would overlap vertical-polarized levels or raise the top above the envelope.
The splitter remains ideal in the co-simulated and phase-line modes; the
Wilkinson mode adds a real divider with ideal components. The optimizer also
works in Wilkinson mode: each candidate rebuilds the divider and feed-line
specification, so the search evaluates spacing and line increment against the
actual network. Each level can carry its own matching network; treat the result
as a solver-verified starting point, not a validated feed-network design.

For vertical polarization, the level spacing must be longer than the longest
element or adjacent copies overlap on the same axis. The form shows a warning
and rejects the design in that case. The family is classified **experimental**:
mutual coupling is included by the wire solver, but no stacking gain is
claimed. Ideal and phase-line mode are a specification layer; network mode
co-simulates the lossless lines and applies a mismatch-corrected line loss to
realized gain; Wilkinson mode solves an ideal-component N-way divider with
optional per-level L/Pi/T matching networks and reconstructs the pattern. The
optional mast and guy wires are modeled once for the whole stack, not once per
level, and a beta/hairpin match is built at each driven element. The
loss-induced input-impedance shift and a measured broadband splitter/isolation
model are not modeled. Verify the pattern,
per-port impedance, and match with the solver or a measurement.

## Create a dual-polarization Yagi

Choose **File → New Antenna... → Dual-polarization Yagi** to copy one Yagi
horizontally and vertically on a shared boom and mast. The editor contains the
base Yagi table and installation fields plus **Polarization mode**,
**Polarization spacing**, and, in **Custom** mode, the vertical amplitude and
phase. The base Yagi must remain horizontal, straight-driven, untapered, and
1:1; folded driven elements, the beta/hairpin match, per-port transformers,
gamma matches, and a conductive boom are not modeled.

**Polarization mode** selects:

- **Horizontal** or **Vertical**: one copy is driven and the other port is
  left open. The active port is the SWR reference; the inactive copy remains
  as an open parasitic element.
- **RHCP** or **LHCP**: both copies are driven by ideal sources with equal
  amplitude and a ±90° phase. The horizontal copy is source 1 and the vertical
  copy is source 2. The sense is tied to the declared forward axis; reversing
  the boom flips it.
- **Custom**: the vertical source uses the entered ideal amplitude and phase.

**Polarization spacing** is the center-to-center longitudinal separation along
the boom. The default is 0.025 wavelength; the allowed range is 0.01 to 0.10
wavelength. Zero or coincident feeds are rejected. The boom envelope in the
summary includes the spacing. One shared mast and guy set, if configured, are
built once behind the rear-most copy.

The reported SWR is the **primary antenna port**, not a hybrid input. In CP
modes the horizontal port is primary. The pattern, axial ratio, sense, CP gain,
and XPD are available in the existing Pattern results, but the hybrid input,
isolation, per-port powers, feed lines, and CP system SWR require DP3 and are
not modeled. Realized gain uses only the primary-port mismatch. The family is
**evidence C**: the crossed geometry and 0.025-wavelength default come from the
DP1 starting study, not a published crossed-Yagi measurement. The boom, element
mounts, mast interaction, and feed network remain unmodeled. Verify CP gain,
axial ratio, and impedance with a measurement before claiming them. The family
optimizer is unavailable until a CP-aware objective exists.

## Create a phased vertical array

Choose **File → New Antenna... → Phased vertical array** for two to four
vertical radiators spaced along one line. The editor sets the frequency,
element count, spacing, element length, base height, phase step, amplitude taper,
radial screen, array azimuth, radius, material, and ground.

The first vertical is the primary feed with unit amplitude and zero phase.
Later verticals use `index × phase step` and a linear amplitude taper from 1 to
`1 - taper`. The generator seeds the array at the requested frequency;
**Load starting dimensions** sets the element length, spacing, and radial
length to a quarter wave at the current frequency while keeping the base
height, phase, taper, radial count, conductor, ground, and azimuth.
**Optimize...** searches element length, spacing, base height, phase step,
amplitude taper, radial length when radials are enabled, and conductor radius
jointly.
The element count, radial count, azimuth, ground, and material remain user
context.

The array is classified **experimental**. Mutual coupling is included by the
wire solver, but the combining network is ideal, per-element matching and
feed-line loss are not modeled, and the reported impedance and SWR refer only to
the primary feed. Verify the pattern and match with the solver or a measurement.

Keep the radial screens from overlapping. If twice the radial length exceeds the
element spacing, adjacent radials can cross or touch. The editor shows a warning
in that case because intersecting screens can produce unstable impedance or a
negative primary resistance in NEC. Shorten the radials, increase the spacing,
or model a bonded screen explicitly. With ideal phase and amplitude sources, an
individual port can also absorb power even without overlapping screens; check
the **Sources** results and the feed-network assumptions before tuning the
geometry.

## Create a Beverage

Choose **File → New Antenna... → Beverage** for a long horizontal receiving
wire fed at the near end. The editor sets the design frequency, length, height,
azimuth, radius, material, and ground, plus an optional resistive termination
to ground at the far end.

The model adds a short vertical feed stub at the near end, a short vertical
termination wire at the far end, and a series resistor. **Load one-wavelength
starting length** sets the wire length to one wavelength at the current
frequency; the default termination is 500 Ω. Both are starting heuristics. The
feed transformer field applies an ideal ratio to the reported SWR; the default
is 9:1 because a Beverage presents a few hundred ohms at the feedpoint, not
50 Ω. Set 1.0 to inspect the raw antenna impedance. **Optimize...** searches
length, height, termination resistance when enabled, transformer ratio, and
conductor radius jointly. Disabling the termination removes the resistor and
produces a bidirectional receiving pattern.

The one-wavelength starting length, 500 Ω nominal termination, and 6–10 ft
height guidance are **published starting dimensions** (level B). The 9:1
transformer is a practical matching assumption, not a published value; the
ideal transformer has no loss, and the feed and termination stubs are not a
complete ground system. The Beverage is a low-gain receiving antenna, and the
gain, pattern, received signal, and termination efficiency are not
independently validated. Use relative simulations for direction and termination
studies, then verify with a measurement.

## Create a doublet

Choose **File → New Antenna... → Doublet** for a center-fed dipole intended for
open-wire feed line and a tuner. Set the dipole length, height, orientation,
azimuth, radius, material, and ground, plus the feed-line characteristic
impedance, length, velocity factor, and loss. The preset starts with a half-wave
dipole and a 450 Ω, 10 m line. The feed line is project-level, so later changes
are made in **Design → Feed Line**. The line is post-processed at the feedpoint
and transforms the impedance seen at the transmitter; a tuner is not modeled as
a matching network. The antenna itself is a normal `DipoleParameters` design,
so the inline dipole editor remains available.

## Create a fan dipole

Choose **File → New Antenna... → Fan dipole** to generate multiple center-fed
dipole pairs sharing a common apex feed. Each row sets the element length and
included angle; add or remove pairs as needed. Set the apex height, azimuth,
radius, material, and ground. Elements must use different included angles: two elements with the same angle
would overlap, so the model rejects them. The form defaults to 120°/90° and its
**Add element** button chooses a narrower angle that is not already in use. The
frequency-first estimator fans the elements at progressively narrower angles and
raises the apex if needed to keep all ends above ground. The fan dipole is a
first-class experimental template with an inline editor. The design frequency
is the lowest element band. When the elements map to distinct amateur bands,
**Simulate** automatically runs a band analysis over all of them and opens the
**Bands** tab.

Estimated element lengths are straight half-wave starting points. The V angle
and the coupling between elements shift the actual resonance, especially on the
highest band. Use the Bands tab to tune each element with all bands visible;
changing a short element while looking only at the lowest band will show almost
no effect.

## Create an off-center-fed dipole

Choose **File → New Antenna... → Off-center-fed dipole** to generate a single
horizontal wire with an offset feed. Set the total length, feed offset as a
percentage of the wire, height, azimuth, radius, material, ground, and
transformer ratio. The dialog shows the resulting feed distance. New designs
start with an ideal **4:1** transformer, the common OCFD balun; set **1.0** to
see the raw antenna impedance. The transformer changes impedance, SWR, and
realized gain, not the NEC pattern. Actual balun loss and common-mode current
are not modeled. OCFD is a first-class template: after creation its parameters
stay in the left design panel and can be edited inline. The generator is
experimental.

The frequency is the **fundamental design frequency**; the geometry is not
optimized across a continuous Low–High range. Use **Choose analysis bands...**
in the generator to select the harmonic band plan. The default for a 40 m
design is 40/20/10 m, which are the 1x, 2x, and 4x harmonics. The selected plan
is stored with the design and restored when the project is reopened. Bands
outside that harmonic set, such as 15 m (3x), can be selected, but they will
usually dominate a worst-case or RMS score unless the feed ratio and
transformer are included in the optimization.

## Create a magnetic loop

Choose **File → New Antenna... → Magnetic loop** to generate a small vertical
loop with a gap at the top and a series tuning capacitor. Set the loop diameter,
bottom height, polygon side count, gap length, tuning capacitance, capacitor
ESR, azimuth, wire radius, material, and ground. The feed is at the midpoint of
the bottom side.

The capacitor is an ideal series RLC element. Conductor loss comes from the
material and wire radius; the capacitor ESR is the entered series resistance.
A coupling loop, capacitor voltage rating, and detailed capacitor loss model
are not included. The default capacitance is only a starting point: tune it
with a fine SWR sweep or a measurement, and use the existing matching-network
dialog when a direct 50 Ω feed is not practical.

The generator is experimental. It has no frequency-first estimator and no
family optimizer; **Estimate Dimensions...** and **Optimize...** are disabled
for this template because the ideal capacitor and loss model are not accurate
enough for optimization. The construction sheet reports the loop dimensions, gap,
capacitance, ESR, efficiency, and the simulated SWR bandwidth when a sweep is
available.

## Create a vertical

Ground-mounted radials are approximated **1 cm above the ground plane** so
NEC-2 can evaluate them. The canonical design keeps the base height you enter;
the small clearance is applied only to the solver deck and is reported as an
informational diagnostic. Without it, `nec2c` rejects radials lying exactly on
the ground with exit code 255.

That clearance is a numerical workaround, not a buried-wire or soil-contact
model. On finite ground the solver adds a warning when a conductor is at or
near ground level: impedance and gain can be numerically unreliable, and a
positive input resistance does not prove that the result is converged. Use
on-ground results for relative trends, run a sensitivity study over radial
count, radial length, and soil parameters, and validate the final design with a
feedpoint measurement. Do not tune a loading coil around a single on-ground
run.

Choose **File → New Antenna... → Vertical + radials** to generate a first-class
vertical radiator with an optional radial plane. Set the radiator length, base
height, radial count, radial length, first radial angle, wire radius, material,
and ground. The base height is also the radial-plane height. The default is
0.25 m. For a numerically stable model over finite ground, raise the radial
plane to about 0.75–1 m for 40 m. A 0.25 m plane can still produce invalid
negative resistance depending on radial length and automatic segmentation; the
solver reports that case as an error.

The **Radial system** list provides starting presets: **No radials**, **Ground
radials** (16 radial wires at 0.25λ), **Elevated radials** (four wires at
0.25λ with a 2 m radial plane), and **Ground screen** (a dense 32-wire,
0.10λ radial approximation). The presets write the base/radial-plane height,
radial count, and radial length; they do not replace the numeric fields. Editing
any of those fields switches the selector to **Custom / measured**. The
ground-screen preset is a dense radial approximation, not a bonded mesh or a
buried-wire model.

**Radial droop** lowers every radial by the same angle. Zero keeps them
horizontal. **Radial length** is the physical conductor length, not its
horizontal projection: at a 20° droop a 5 m radial still uses 5 m of wire but
spans only 4.70 m. The editor limits the angle so the tips stay above ground
when the base is elevated; a base at ground level cannot use a positive droop.
The scene shows the horizontal span in the top view and reports the physical
length, droop, and tip height in the summary; the wire schedule remains the
authoritative cut list. The droop is a modeling choice, not a performance
recommendation.

The **Loading coil** group adds a series coil at a selected height above the
radiator base. The model is an ideal series inductor with optional series
resistance; enter a measured or estimated coil resistance when you need a more
realistic efficiency estimate. **Coil Q** is shown as a derived value and can
also be entered: leaving Q at 0 means a lossless coil, while a positive Q sets
the series resistance from `Q = 2πfL / R`. Editing the resistance updates Q.
The coil is part of the vertical template, so the design panel updates it when
you apply the vertical fields, and the loads list and reports show it as a
series load on the radiator. Disable **Use loading coil** to remove it.

The **Capacitive top hat** group adds horizontal wires at the top of the
radiator. Set the hat radius and wire count; the wires are part of the generated
geometry and survive the round trip through **Edit Custom Wires...**. The hat
improves the short-radiator current distribution, but the model still uses an
ideal coil and does not include coil Q, a vehicle body, or a mast.

The generator is experimental: geometry and radial topology are tested, but it
has no independent numerical performance reference beyond the published
loaded-vertical example. The feed is at the base of the radiator, so the usual
delta-gap warning can appear. The design panel keeps the height, base, radial,
and coil fields editable; use **Edit Custom Wires...** for raw coordinates.

If a simulation reports **negative input resistance**, the passive model is
numerically invalid and the far-field gains are discarded. Raise the base and
radial plane (about 0.75–1 m for 40 m is a safer starting point), or use a
ground model that matches the installation, then simulate again. Do not tune the
coil around a negative resistance: the result has no physical meaning.

## Create a loaded vertical / mobile whip

Choose **File → New Antenna... → Loaded vertical / mobile whip** for a short
vertical with a series loading coil. The mobile preset starts with a 2.0 m
radiator, a 0.25 m base height, four 1.0 m radials, and a 10 µH coil at 1.0 m.
These are application starting points, not calculated resonance values: tune
the height, coil position, and inductance with the solver for your band and
installation. **Load 102 in example** sets the published K7MEM/ARRL starting
dimensions for 14.1 MHz: a 2.5908 m whip and a 4.511 µH base coil.

The radial plane is a simplified counterpoise. It does not model a vehicle
body, roof, or chassis, so treat mobile performance as qualitative until you
have measurements or a more detailed model. The same **Radial system** presets
are available in the loaded-vertical editor; choose **Custom / measured** to
keep the mobile-specific radial dimensions. The loaded vertical uses the same
first-class `VerticalParameters` as the generic vertical; the coil is stored as
a series load on the radiator and appears in the loads editor, reports, and
construction sheet. A capacitive top hat is also available for short verticals
with a large top load.

## Read the results

- **Bands**: appears first after a band analysis. One row per selected band with
  best SWR, frequency at best SWR, sampled power gain, takeoff angle, efficiency,
  and status. Selecting a row switches the other tabs to that band's result;
  double-clicking a row opens the impedance/SWR charts, whose titles show the
  active band. The **Band** selector above the result tabs is available from
  every view.
- **Impedance / SWR**: table of frequency, resistance, reactance, magnitude,
  and SWR, plus impedance and SWR charts side by side over the sweep. Resonance points
  where the reactance crosses zero are marked and listed above the table.
- **Smith**: normalized impedance locus with a reference-plane selector, a
  frequency marker, an optional measured overlay, and PNG/SVG/CSV export. See
  **Smith chart** below.
- **Sources**: for multi-source designs, one row per frequency and driven
  source with the source number, wire, amplitude, phase, resistance,
  reactance, and ideal input power. Negative power marks a source that absorbs
  power; the simulation also adds a diagnostic warning, and the primary feed
  still sets the reported impedance and SWR.
- **Pattern**: the **Cuts** tab shows azimuth and elevation side by side.
  Each plane has its own line chart and polar lobe diagram: the azimuth pane
  selects an elevation angle **θ** and sweeps azimuth **φ**; the elevation pane
  selects an azimuth plane **φ** and sweeps elevation **θ**. Both default to the
  maximum-gain direction and keep their selections when the frequency or band
  changes. A shared **Metric** selector offers **Power gain**, **Directivity**,
  or **Realized gain**, and a compact summary lists all three values for the
  selected frequency. A shared **Scale** selector controls the radial and color
  mapping of the polar cuts and the 3D lobe. **Auto** keeps the pattern's own
  minimum and maximum and is useful for null structure, but it is not
  comparable across runs or frequencies. **−20 dB**, **−30 dB**, **−40 dB**, and
  **−60 dB** put 0 dB at the pattern peak and use a fixed floor relative to that
  peak, which makes lobe sizes comparable between patterns; directions below
  the floor are clamped to the center and labeled **≤ -X dB**. The scale is a
  presentation transform only: the numeric gain, directivity, realized gain, and
  F/B values still come from the original far field. A 3D gain surface's volume
  is not radiated power. The azimuth diagram includes a dashed line showing the
  antenna orientation. Above-ground elevation cuts are drawn as open arcs rather
  than closed lobes. A **CP gain** checkbox overlays the per-point
  circular-polarization gain on the 2D gain cuts. The **Polarization** tab plots
  axial ratio in dB versus angle for the same azimuth and elevation cuts, with a
  dashed 3 dB reference. Both use the stored far field and are descriptive; they
  do not change the solver, gain, or reports. The pattern PNG export saves the
  whole 2×2 Cuts view; the **3D lobe** tab saves the 3D view. The **3D lobe** tab shows a projected
  wireframe of the complete pattern, with each line colored by gain (green low,
  yellow intermediate, red high) and a scale-aware legend: min/max dBi in Auto,
  or 0 dB at the peak with ticks down to the selected floor. The interior stays
  transparent because only lines are drawn. The angular resolution comes from
  **Pattern resolution** in the global **Simulation pattern** group in the
  **Simulation** tab; higher resolution samples the same NEC solution more
  finely.
  While you rotate or zoom the 3D lobe, AntennaDesk draws a coarser interactive
  mesh. When the movement stops it redraws the high-resolution display mesh,
  capped to **60% of the stored angular resolution** (40% coarser) for large
  patterns; this only affects the 3D paint. The stored pattern, the cuts, and
  the exports keep the full simulated resolution. The
  pattern frequency selector lists the pattern snapshot frequencies, not every
  impedance-sweep point. During a band analysis it lists all analyzed bands and
  switches the active band when you choose an entry. The 3D lobe draws a ground plane when the model has
  ground and only the
  upper-hemisphere pattern is requested. Its maximum-gain marker reports the
  gain and the takeoff angle above the ground plane; for free-space models it
  reports elevation above the horizontal plane instead. The marker is the
  highest sampled direction, so the reported angle is quantized to the selected
  pattern resolution. Drag the 3D lobe to rotate
  it, use the mouse wheel to zoom, and double-click to reset the view. Both 3D
  views start at yaw 38° and pitch 26°. Above the 3D lobe, **Show antenna**
  overlays a schematic canonical wireframe centered on the feed at one uniform
  scale; its orientation is exact, but its size and height are not to scale, and
  support wires are thinner and dashed. **Auto** draws every wire below the
  display budget and a derived outline above it; **Full** always draws every
  wire; **Outline** is a simplified convex-hull projection for large arrays.
  The 3D lobe also shows a maximum-gain ray and a dashed same-elevation back ray
  ending at the actual rear gain when the family has an explicit forward axis
  and a finite F/B; the label carries the project F/B value. In a fixed-dB
  scale, a rear gain below the floor is drawn at the floor and the label adds
  **≤ -X dB**; the numeric F/B value is unchanged. An antenna azimuth
  marker and a top-view plan inset with the feed and azimuth arrows complete the
  orientation aids. The **Metric** selector changes the cut titles, axis labels, polar
  footers, 3D label, and cursor readout. The **Scale** selector changes only the
  radial and color mapping of the polar cuts and the 3D lobe; line-chart axes and
  cursor readouts keep the selected metric in dBi.
  The geometry panel has a **Link 3D** checkbox, off by default. Enabling
  it switches Construction to 3D, if needed, and adopts the geometry camera;
  after that, dragging or double-clicking either view rotates both. Only yaw and
  pitch are linked: zoom, pan, and vertical scale stay independent. A design
  change resets both cameras to 38°/26° and keeps the geometry view in 3D while
  the link is on. Returning to Construction turns the link off and says so in
  the status bar. The link is a session preference, not a project field.
  Directivity and realized gain are derived by shifting the power-gain pattern
  to the corresponding value at its maximum direction. Power gain is not
  realized gain; see the gain summary below.
- **Currents**: segment current magnitude in milliamperes for the selected
  frequency, with the feed segment marked.
- **Measurements**: imported VNA sweeps with measured and simulated SWR,
  resistance, reactance, or |Z|, plus measured/simulated resonance and their
  frequency difference.
- **Diagnostics**: solver version, status, duration, fingerprint, and warnings
  or errors.
- **Raw data**: the generated NEC input deck and the raw solver output.

### Gain, directivity, and realized gain

The Diagnostics tab summary and the reports show three different metrics:

- **Power gain (NEC)**: radiated power density relative to the power accepted by
  the antenna. It includes conductor and ground losses when those are enabled,
  but not the feed line, matching network, transformer, or transmitter
  mismatch.
- **Directivity**: structure-corrected total directivity, computed as power
  gain divided by the structure radiation efficiency. It describes the pattern
  alone and requires a power budget; if conductor losses are disabled, the
  reported directivity is only meaningful for the modeled lossless structure.
  For a grounded model NEC returns only the upper-hemisphere pattern; the
  metric follows the NEC power budget and is not renormalized by integrating
  that truncated pattern. Feed-chain and mismatch losses are excluded.
- **Realized gain**: power gain plus the transducer gain of the feed line,
  matching network, and ideal transformer cascade. It includes transmitter
  mismatch, line loss, network loss, and residual load mismatch.

The summary also reports the mismatch, matched feed-line, and network loss at
the frequency with the highest realized gain. These components are evaluated at
their nominal reference planes and need not add exactly to the difference
between power gain and realized gain. The pattern charts can display any of the
three metrics; the pattern CSV still contains the NEC power-gain columns, while
the per-frequency CSV includes the new metrics.

Hover the mouse over the Impedance, SWR, Pattern, Currents, or Measurements
charts to show a cursor at the nearest data point. The floating readout shows
the frequency, resistance/reactance, SWR, gain, current in mA, segment, or
measured and simulated values as appropriate. The cursor hides when the pointer
leaves the chart and does not change the chart auto-range.

Diagrams and charts follow the application's light or dark Qt palette. The
geometry sketch, chart backgrounds, axes, labels, and series colors update when
the palette changes.

SWR is computed with the reference impedance in the design panel (default
50 Ω). A low SWR does not prove high efficiency or a useful pattern.

The **Solver** group sets the **analysis timeout** for one solver run, in
seconds. The default is 180 s and the accepted range is 10–3600 s. The value
applies to single simulations, band analysis, and family optimizations. Raise it
for large arrays or dense sweeps; lower it when you want a faster failure on a
stuck solver. A timeout does not fix invalid geometry or a negative-resistance
result, so check the diagnostics after a large run. The cancel action remains
available while the solver is running.

The **Simulation sweep** group in the **Simulation** tab controls the
impedance/SWR frequency plan. In
**Auto (template)** mode the fields show the effective template range and use
the generator's default: a 100-point ±5% sweep for most generated templates,
the wide 100-point G5RV/ZS6BKW ranges, and the family-specific bands for trap,
T2FD, and fan designs. Select **Custom** to
override Start, Stop, and Points for the next single-design simulation. Band
analysis ignores this override and uses the per-band point count from its own
dialog. **Pattern resolution** controls the angular sampling of the radiation
pattern: 30°, 20°, 15°, 10° (normal), 5° (fine, default), 2° (very fine), or 1°
(maximum).

The selected pattern resolution is a **maximum**: before a run, AntennaDesk
estimates the saved project size and may coarsen the pattern to the finest step
that fits. This prevents oversized solver output and projects that cannot be
saved. A diagnostic reports when the resolution was reduced. If even the
coarsest pattern does not fit, the far-field pattern is disabled and the
impedance/SWR sweep still runs. Custom designs also expose **Auto (max)**,
which always chooses the finest fitting step; the custom panel shows the
requested and effective resolution and the estimated project size.

For sweeps longer than five points, the pattern is computed at up to **five
evenly spaced snapshot frequencies**, always including the first and last
frequency. When the design frequency falls inside the sweep, the nearest sweep
point to it is included as well. The impedance/SWR sweep keeps every point. The pattern tab lists the
snapshot frequencies, so the 3D lobe resolution no longer degrades when you use
a dense impedance sweep. A 200-point G5RV sweep, for example, can use a 5°
pattern at five frequencies instead of a 30° pattern at every frequency.
The form shows the estimated number of pattern points. More points produce
smoother cuts and a smoother 3D lobe, but increase solver time and project
size; use high resolution for final runs rather than routine exploration.
Custom designs keep their own template sweep controls; **Auto (template)** uses
them, while **Custom** in **Simulation sweep** overrides them for one run.
Generated templates use a 100-point sweep around the design frequency. The
impedance/SWR line, table, cursor, CSV, and reports keep every computed point;
only the visible chart symbols are thinned above 20 points so a dense sweep
stays legible. Default segmentation targets 0.05 wavelength per segment; this
is a standard accuracy/performance compromise. Very large models can still be
slow, so reduce the **Points** value, radial count/length, or pattern
resolution for routine exploration. A larger point count does not improve the
accuracy at each frequency; it only resolves the curve more finely.

### Smith chart

The **Smith** tab plots the normalized impedance locus in the reflection-
coefficient plane. The grid shows constant normalized resistance circles and
constant normalized reactance arcs. The center of the chart is the reference
impedance (`Z0`, normally 50 Ω). The **Reference plane** selector changes what
the locus represents:

- **As simulated** is the post-chain impedance stored in the result table. It
  includes the project feed line, matching network, balun loss model, and ideal
  feed transformer when they are configured.
- **Antenna feedpoint** is the raw primary-source impedance before the ideal
  feed transformer. It does not apply the feed line or matching network.
- **Feed line only** applies the project feed line to the antenna-side load and
  deliberately excludes the matching network. It is a preview, not a second
  simulation.

The **Marker frequency** selector highlights one point and reports its
frequency, resistance, reactance, reflection magnitude, and SWR when you hover
over the locus. **Measured overlay** adds an imported measurement. Measured
points are normalized to the display `Z0`; when the measurement's reference
impedance differs, the tab states both values. The drawing is decimated for
large sweeps, but the CSV export keeps every computed point.

Use the mouse wheel to zoom (1×–16×) around the pointer, drag with the left
button to pan, and double-click or press **0** to reset the view. The **Reset
view** button and the **+**/**-** keys also zoom/reset without the mouse. A new
result resets the view; changing the reference plane, marker, measurement, or
preview preserves it. Zoom is a view-only state and is not saved in the
project.

**Feed-line preview** is a lossless what-if overlay. Set its length,
characteristic impedance, and velocity factor; it is applied to the antenna
feedpoint and does not change the project feed line. **Matching preview**
designs an L, Pi, or T network from the marker point to the display `Z0` and
shows the component values. For Pi and T, zero design Q lets AntennaDesk choose
a practical value; a positive Q adds the component-loss model to the preview.
Only one preview overlay is active at a time. **Edit components...** opens a
preview-only L/Pi/T editor; manual values move the overlay immediately, but
they are not saved as the project matching network. The matching preview is a
starting design, not an optimized or validated construction; network
optimization remains a follow-up.

**PNG...**, **SVG...**, and **CSV...** export the current chart and the
simulated, measured, and preview points. PNG/SVG use the current view (zoom and
pan) on a 1200 × 900 canvas; **Reset view** returns to the full chart before
export if needed. The Smith chart is a presentation of the stored impedance and
the preview transforms; it does not add electromagnetic accuracy or replace a
full simulation.

### Tuner matchability

Use **Tools → Tuner Matchability...** to check whether a bounded L, Pi, or T
tuner can match the simulated frequencies. The check is read-only: it does not
run a new solver pass or change the project.

- **Topology** selects L, Pi, or T.
- **Component series** keeps ideal values or snaps every active L/C branch to
  E12 or E24 before the range check.
- **Design Q** applies to Pi and T; zero lets the domain choose a practical
  value. A positive Q adds the component-loss model.
- **Minimum/maximum capacitance and inductance** describe the operator's tuner.
  They are generic inputs, not a specific commercial ATU model.
- **Max branch voltage/current** applies a generic peak limit to every L/Pi/T
  branch; zero disables each check. The selected row's branch detail marks the
  branches that exceed a limit. The limits are operator input, not a component
  database; use the lower rating when your parts differ.
- The table shows frequency, band, load R/X, status, SWR, loss, the limiting
  part, and port voltage/current estimates for the entered input power. Select
  a row to see the per-branch L/Pi/T voltage and current detail below the
  table. These are circuit estimates, not component ratings.
- **Table rows** selects one row per simulated frequency, or one row per amateur
  band with its worst matching point. Band rows use only simulated points
  inside the band, keep up to 25 evenly spaced points, and report the point with
  the highest achieved SWR; a no-solution point takes precedence. Bands with no
  simulated point inside are omitted. The load is the raw primary-source
  impedance when available; otherwise it is the post-chain result impedance.

When the exact design exceeds the entered ranges, AntennaDesk tries a bounded
search for the selected topology and reports **Best effort** if it improves the
raw SWR; if it does not, it reports **Bypass**. The Pi/T search is coarser than
the L search because it explores three branches. An out-of-range result does
not mean the antenna is unusable; it means the designed network needs a part
outside the entered ranges.

The check runs at the simulated frequencies, not at every point of a full band
sweep, and it does not interpolate impedance between points. Use **Analyze
Bands** for denser coverage; with the default 100-point band plan, a band row
samples 25 of those points.

### Live tuning

Use **Tools → Live Tuning...** to explore a managed design dimension without
waiting for a full sweep. Pick a dimension in the selector when the family
exposes more than one (for example, total length, height, spacing, radial
length, or feed height). Drag the slider; after a short debounce,
AntennaDesk runs a coarse single-frequency solve with the pattern disabled and
shows SWR, R, X, and |Z|. If the solver supports far-field patterns, a coarse
elevation-cut preview is shown as well; uncheck the pattern option to keep the
preview faster. The preview badge and note make clear that this is not a saved
simulation.

**Apply and simulate** applies the dimension through the normal design path,
enters undo history, closes the dialog, and starts the full simulation. Closing
without applying cancels only the preview. The selector covers length
dimensions, managed angles, counts, transformer/feed ratios, and a coarse
pattern preview.

## Import VNA measurements

Use **File → Import → VNA Data...** to add measured sweeps. The file dialog
accepts multiple CSV, `.s1p`, and `.s2p` files; you can also drop them onto the
main window. CSV data may contain frequency/R/X columns, S11 real/imaginary
columns, or magnitude/phase columns. Decimal commas, semicolon delimiters,
thousands separators, and per-row Hz/kHz/MHz/GHz frequency units are accepted;
NanoVNA Saver, RigExpert, miniVNA, and DG8SAQ exports are recognized
automatically. If the columns are ambiguous, a mapping dialog lets you choose
the frequency column, R/X or S11/magnitude mode, value columns, and reference
impedance. The mapping is remembered for the session and shown in the
measurement source metadata.

Touchstone `.s1p` supports RI, MA, and DB data. `.s2p` uses only the port you
explicitly select: **Port 1 (S11)** or **Port 2 (S22)**; S21 is never silently
substituted. Touchstone frequency units from Hz to GHz and the file's reference
impedance are honored. Duplicate measurement names ask whether to replace the
existing measurement or create a numbered copy.

Before importing each file, a details dialog asks for the measurement name,
calibration, reference plane, feed line/accessories, and optional notes. The
measurements are stored in the project and appear in the **Measurements** tab.
Use the **Plot** selector to compare measured and simulated SWR, R, X, or |Z|.
The tab also reports the measured and simulated series resonances and their
frequency difference. **Edit...** changes the measurement name, calibration,
reference plane, feed line, and notes without touching the imported points.
**Delete** removes the measurement after confirmation. Imported data is treated
as untrusted input; malformed rows are rejected with row context, oversized
files are rejected, and reflection coefficients at or above one are skipped
with warnings.

Use **File → Export → Export Touchstone (.s1p)...** to write the current
simulated sweep as a one-port RI file. The exported S11 is derived from the
impedance shown in the results table, so it includes the configured feed line,
matching network, and transformer. The file keeps the simulation reference
impedance and can be opened in external VNA or RF tools for comparison. To
export the antenna-terminal impedance instead, disable the feed line and
matching network before simulating.

## Measurement sessions and before/after comparison

Measurements can be grouped into **sessions** that record when and where a
sweep was taken. A session has a name, date and time, optional design, location,
conditions, and notes. Use the **Sessions...** button in the **Measurements**
tab, or **Tools → Measurement Sessions...**, to open the timeline.

The timeline lists sessions newest first. Select one to see its measurements
and conditions. **New session...** creates a session, **Edit session...**
changes it, and **Delete session** removes the session while keeping its
measurements (they become unassigned). The **Unassigned measurements** row
shows imported measurements that are not in a session. **Edit measurement...**
changes a measurement's conditions or assigns it to a session; the session
selector is also available while importing or editing a VNA file.

**Compare measurements...** compares two measurements across any sessions. It
aligns the frequencies in their overlapping range, interpolates only inside
that overlap, and never extrapolates. The dialog shows R, X, SWR, `Δ|Z|`, and
`ΔSWR` for each aligned point, plus mean/max impedance change, mean SWR before
and after, and the measured resonance before/after when each sweep has exactly
one. SWR uses the comparison reference impedance you choose; R and X do not
depend on it. If calibration, reference plane, or feed-line conditions differ,
the dialog warns that the comparison is only indicative. A lower SWR is not
proof of a better antenna; verify gain, pattern, and construction limits with
the solver and field checks.

## Sensitivity tuning assistant

Use **Measurements → Tune...** or **Tools → Tuning Assistant...** to estimate a
bounded change to the current family's primary dimension from a measured
sweep. The assistant needs a family with an editable primary dimension and an
installed solver.

Choose the **Target frequency** (normally the operating frequency) and a
**Maximum adjustment**. The assistant finds the measured resonance nearest the
target, or the minimum-SWR frequency when the sweep has no resonance. It then
probes the solver at the current dimension and at slightly lower and higher
dimensions, estimates the local resonance slope, and proposes a dimension
change that is clipped to the maximum adjustment. A fourth probe verifies the
proposed dimension and reports the model resonance and SWR at the target.

The result table shows every probe, dimension, modeled resonance, and SWR at
the target. **Apply proposed change** applies the new primary dimension to the
design and runs the normal simulation so the result is not left stale. Nothing
is applied until you press the button.

The estimate is local and model-based. It assumes the current feed chain,
ground model, segmentation, and family geometry, and it does not model
construction tolerances, nearby objects, or the measurement calibration. Ground
and height changes can shift the real resonance. Change the antenna in small
steps, cut less than the full prediction when trimming, and re-measure. The
assistant does not claim that the physical antenna will move by the predicted
amount.

## Measurement uncertainty card

The **Measurements** tab shows a **Measurement uncertainty** card for the
selected sweep. It summarizes what is documented and what is missing:

- calibration method;
- reference plane;
- feed line and accessories;
- session conditions (ground, height, weather, and nearby objects);
- number of points, frequency span, and maximum spacing;
- measurement reference impedance;
- resonance count;
- how many measured points fall inside the simulated frequency range, plus
  the simulated spacing when a result exists.

The card classifies the record as **Documented**, **Partially documented**, or
**Limited documentation** from those fields. This is a documentation-quality
indicator, not a numerical uncertainty budget. The card deliberately does not
assign ±Ω or ±dB values: doing so would require a calibrated uncertainty model,
instrument specifications, connector and fixture data, and repeatability
measurements.

Warnings explain missing calibration, an unrecognized calibration method, an
unspecified reference plane or feed line, missing session conditions, no or
multiple resonances, and no/partial simulated coverage. Use a calibrated VNA, a
known reference plane, and repeat measurements where possible. A low error
against one simulation does not prove that the antenna or the simulation is
correct.

## Reference design library

Use **File → Reference Design Library...** to start from one of twelve
source-backed designs. The library includes the ARRL 40 m half-wave dipole, the
Cebik 20 m Moxon, the NBS 6 m five-element Yagi, the W3DZZ trap dipole, the
G3TXQ 20 m hexbeam, the G5RV and ZS6BKW doublets, the Cebik half square and
bobtail curtain, the ARRL 40 m EFHW, the Chameleon LEFS sloper, and the ARRL
120° inverted V.

Search by name, band, family, or source term. The details panel shows:

- the **published reference**: dimensions or performance reported by the
  source;
- the **modeled here** scope: what this application actually represents;
- the **evidence level**, source, published tolerance, and limits.

**Open design** creates a new project from the selected parameters. Leave
**Run a normal simulation after opening** checked to run the usual solver and
populate Results; clear it if you only want to inspect or edit the geometry
first. A prompt asks for the new project name.

The library does not pre-run simulations and does not claim that a published
value has been reproduced. Published and simulated values may differ because
the source used different ground, feed line, matching, hardware, or measurement
conditions. Compare them explicitly and read the limits before trusting a
match. The entries are starting points, not calibrated copies of commercial
products.

## Guided experiments

Use **Tools → Guided Experiments...** to start from one of three curated
sweeps. The chooser explains the question, the steps, the variable range, what
to look for, and the limits before anything runs. The three experiments are:

- **Resonance and match** sweeps the primary length dimension. Reactance near
  zero indicates resonance; SWR also depends on resistance, so the lowest SWR
  may not be exactly at resonance.
- **Height above ground** sweeps the height dimension. Ground coupling changes
  the feedpoint impedance, but a better match does not automatically mean a
  better radiator.
- **Two dimensions at once** sweeps the primary dimension and height together.
  It shows whether the low-SWR region moves when height changes, something a
  one-dimensional sweep can hide.

Each experiment only presets the normal **Parameter Sweep** controls; you can
change the ranges, point count, metric, and target frequency before running.
The result uses the same plot, table, invalid-point handling, and **Apply
selected** / **Apply best SWR** behavior as a manual sweep. The guide banner
stays visible while the sweep runs.

Unavailable experiments state why the current family cannot run them, for
example because it has no separate continuous height dimension. The experiments
evaluate one target frequency. They do not establish bandwidth, efficiency,
pattern, construction tolerance, or an optimum between grid points.

## Parameter sweeps (what-if)

Use **Tools → Parameter Sweep...** to see how a family's primary design
variables affect impedance and SWR at one target frequency. The sweep uses the
same bounded variables as the family optimizer; the current design supplies
the starting values for every variable that is not swept.

Choose a **X variable** and, optionally, a **Y variable** for a 2D sweep. Set
the range and number of points for each axis. The **Budget** label shows the
total number of solver runs; the sweep is limited to 400 points and warns when
more than 100 runs are requested. Every point runs the solver with the current
feed chain, segmentation, ground, and all non-swept variables unchanged.

**Metric** selects what the table and the 2D color grid show: SWR, resistance,
reactance, or impedance magnitude at the **Target frequency**. A 1D sweep plots
the selected metric; choosing resistance, reactance, or impedance magnitude
also overlays R, X, and |Z| with a dashed line at the current design value. A
2D sweep shows a colored grid (rows are Y values, columns are X values) that
supports selecting a cell. The table shows every completed point, including
invalid points and solver errors.

**Apply selected** applies the variable values of the selected row or cell to
the design; **Apply best SWR** applies the point with the lowest modeled SWR.
Applying goes through the normal family editor, enters undo history, and runs a
normal simulation.

The sweep is a bounded what-if evaluation, not an optimization: it does not
search between points, does not change variables that were not selected, and
does not persist the grid. Invalid or failed points remain visible instead of
being hidden. A low SWR at one frequency does not prove efficiency, bandwidth,
pattern, or buildability; verify with a full simulation and measurement.

## Project journal

Use **Tools → Project Journal...** to keep a manual, local record of the
project. Entries are listed newest first and store a UTC date, a title, a kind
(note, decision, as-built, measurement, tuning, photo, or other), free notes, an
optional linked design, and up to twelve local image references. Images are
referenced by path; they are not copied into the project file. Keep those files
with the project backup if the journal references them.

The journal also records design snapshots for version comparison. When you link
a design while creating an entry, **Capture a design snapshot** stores the
current design summary and the canonical model wire/load/line/source counts.
Use **Compare versions...** to compare two stored snapshots or a stored snapshot
with the current design. The comparison reports changed, added, and removed
fields in text; it does not judge which version is better.

Snapshots are historical: editing the entry text or linking a different design
does not recapture or overwrite the stored snapshot. Delete the entry and create
a new one to capture a later version. Deleting a design detaches it from journal
entries but keeps their snapshots. Automatic history is never inferred; every
record is written by the operator. Journal edits are part of project undo and
mark the project dirty until saved.

## Tolerance and robustness

Use **Tools → Tolerance & Robustness...** to study how construction tolerances
affect the match at one target frequency. The analysis uses the current
family's continuous length and radius variables; select at least one and at
most five. The **Tolerance** is a single fractional band around each current
value; it is not a measured manufacturing distribution.

The analysis always evaluates the **Nominal** design. With **Include corner
cases**, it evaluates every combination of the selected dimensions at the low
and high tolerance endpoints. With **Monte Carlo samples**, it evaluates a
seeded uniform sample inside the same band. The **Budget** shows the number of
solver runs and warns above 100. All dimensions are perturbed independently;
the analysis does not model correlations between dimensions.

Results show the nominal SWR, the worst corner SWR and its dimensions, and the
Monte Carlo median, P90, P95, and the fraction at or below the **SWR limit**.
The histogram shows the sampled SWR distribution with the limit marked. The
table lists every scenario, including invalid points and solver errors.

This is a bounded sensitivity study, not a calibrated tolerance budget. A
uniform Monte Carlo is a transparent what-if assumption, not evidence about a
real workshop, and the results are not persisted. Verify critical dimensions
with measurements and repeat the analysis after changing the design.

## Feed line

Use **Simulation → Feed Line...** to configure a uniform transmission line between
the transmitter and the antenna feed. Set its characteristic impedance, length,
velocity factor, and matched loss in dB per 100 m. The **Catalog** selector fills
impedance, velocity factor, and matched loss from the same 16 cables as the
materials reference; the length stays editable, and manual edits to impedance,
velocity factor, or loss switch the selector back to **Custom**. The selected
catalog key is not persisted: on reopen, a unique electrical match is
preselected and ambiguous matches show **Custom**. RG-58A/U and RG-213/U also
include source-backed frequency-dependent attenuation tables. Their values are
interpolated in log frequency; outside the documented range the endpoint values
are used and preflight warns. The hint shows the datasheet source, range, or
reference frequency. When enabled, the Impedance / SWR tab
reports the impedance and SWR at the **transmitter end**; the Pattern tab still
reports antenna power gain, because the line does not change the radiation
pattern. Realized gain in the results summary includes the line loss and
mismatch. A diagnostics row confirms that the line was applied.

Disable the feed line to return to antenna-terminal impedance. The feed-line
configuration is saved with the project and with each simulation run; it is
not part of the antenna geometry.

## Balun/unun loss

Use **Simulation → Balun/Unun Loss...** to add a matched insertion loss for a
balun or unun. The model uses a reference loss at a reference frequency and a
power-law exponent:

```text
loss(f) = Lref x (f / fref)^n
```

The preview shows the resulting loss at 1.8, 7, 14, and 28 MHz. The loss
reduces realized gain, but it does not change geometry, impedance, or SWR.
This is an application fit, not a core-loss calculation; use measured
insertion-loss data when available. The setting is project-level and saved
with the project and simulation runs.

## Feed-chain position and loss budget

The project matching network can sit in two places. Open **Simulation →
Matching Network...** and choose **Position**:

- **At the antenna feedpoint**: transmitter → feed line → matching network →
  antenna. This is the legacy behavior.
- **In the shack, before the feed line**: transmitter → matching network → feed
  line → antenna. The line carries the antenna mismatch, so its loss can be
  much higher even though the transmitter sees a good SWR.

Use **Simulation → Feed-Chain Loss Budget...** after a simulation to inspect the
selected chain. The dialog shows the path, lets you set the transmitter power,
and lists per frequency: SWR, mismatch loss, actual line loss, matching-network
loss, balun loss, power delivered at the antenna, radiated power, and the
dominant loss stage. The line loss is the dissipative loss under the modeled
impedance, not the matched-line value. Component values may not add exactly
when mismatch changes between stages. Change the position or line and simulate
again to refresh the budget.

The ideal family transformer remains at the antenna. The current balun/unun
model is a matched insertion loss and is not assigned a shack/antenna position;
a measured frequency-dependent balun model would be needed for that. See
[ADR-0030](ADR/0030-feed-chain-topology.md).

## Component calculators

Use **Tools → Component Calculators...** for construction helpers:

- **Coil**: Wheeler air-core approximation; calculate inductance from turns or
  turns for a target inductance.
- **Trap / LC**: solve the missing capacitance, inductance, or resonant
  frequency and show the inductive and capacitive reactance at resonance.
- **Balun / unun**: ideal turns-ratio and impedance-ratio conversion. It does
  not model core loss, winding capacitance, power rating, or bandwidth.
- **Conductor**: compare DC resistance, an approximate high-frequency
  resistance, and skin depth for copper or aluminum.
- **Common-mode choke**: reference notes. AntennaDesk does not model a
  common-mode choke; use measured `Zcm(f)` data.

The **Loads** editor has a **Calculator...** button. It opens the coil or trap
tab with the current load values and **Use result** copies the calculated
inductance/capacitance back into the load form. Coil and trap results are
starting values; verify them with the solver and a measurement. The calculators
are construction aids, not antenna models.

## Materials reference

Use **Tools → Materials Reference...** for a read-only, source-backed selection
table:

- **Wire**: nominal conductivity and relative permeability for copper,
  aluminum, and stainless steel 304. Stainless 304 is a higher-loss,
  corrosion-resistant option for whips and portable/marine elements, not for
  coils, traps, or small loops. The solver uses the same homogeneous
  conductivity values and rounds 304 permeability to 1.0; plating, stranding,
  connections, and temperature are not modeled.
- **Coax**: 16 source-backed cables with impedance, velocity factor, and
  matched loss at a stated datasheet frequency, from RG-58A/U and RG-213/U to
  LMR-240/400/600, Belden 9913, LDF4-50A, RG-6/RG-11, and Ultraflex 7. Select a
  row and use **Apply to feed line** to initialize the project feed line; the
  current length is preserved and a new line starts at 10 m. The simulation uses
  a constant matched loss and does not interpolate by frequency.
- **Ferrite**: Fair-Rite 31, 43, and 61 suppression ranges and initial
  permeability. This is reference data; AntennaDesk does not model a ferrite
  core or common-mode impedance.
- **Insulators**: PTFE, Delrin, and 96% alumina dielectric strength and weather
  resistance. Dielectric strength depends on thickness and test method; the
  table is not a creepage/clearance or mechanical design.

Select a row to read its note, limitation, and source link. Values are nominal
datasheet or standards data, not measurements of a specific part. See
[`MATERIALS_REFERENCE.md`](MATERIALS_REFERENCE.md) for the full tables, sources,
assumptions, and limitations.

## Transmission lines as geometry

Use **Design → Transmission Lines...** to add a lossless two-port between two
points of the structure. Select the start and end wire and offsets, the
characteristic impedance, the physical length, and the velocity factor. **Use
straight-line distance** fills the length from the current endpoints. The line
is emitted as a NEC `TL` card; the adapter converts physical length to the
free-space-equivalent length using the velocity factor.

A geometry line is different from the transmitter feed line:

- it connects two points of the structure and participates in the current
  solution;
- it is mathematical, so it does not radiate;
- NEC-2 models it without loss;
- its endpoints are attached to segments, so place them near segment centers
  (the solver warns when they are not).

Geometry lines are drawn as dashed construction lines in the sketch. They are
saved in the project, appear in construction sheets and reports, and can be
edited or removed without changing the antenna wires. A project can have both
geometry lines and a transmitter feed line.


## Matching network and traps

Use **Simulation → Matching Network...** to add a lossless matching network at
the antenna feed. The dialog separates the **Design target** from the
**Components**.

The design target stores the design frequency, load R, load X, source
impedance, and where the target came from. **Use current simulation point**
copies the frequency and the raw primary-side feed impedance from the current
simulation result; it divides the solver's antenna-side source impedance by the
ideal transformer ratio, so it does not copy the post-chain impedance shown in
the Impedance tab. The target is saved with the project, preloaded the next time
the dialog opens, and cleared when the project network is removed.

Choose **L**, **Pi**, or **T** topology and set the reactive elements in µH/pF.
Only the component fields used by the selected topology are shown. For an L
network, choose whether the shunt element is on the transmitter side. Use
**Auto-design network** to calculate one valid L, Pi, or T network from the
target and source impedance. For Pi and T, **Design Q (0 = auto)** sets the
total loaded Q; zero selects a value above the physical minimum, and a Q below
that minimum reports no solution. The dialog reports when the selected
topology cannot match the load. Set a component Q to include loss in the input
impedance (0 means lossless); it is independent of the design Q.

The project network is global: it applies to every design in the project. Its
**Position** selects the chain order. **At the antenna feedpoint** evaluates
transmitter → feed line → matching network → antenna; **In the shack** evaluates
transmitter → matching network → feed line → antenna. The default is feedpoint
for compatibility with older projects. Impedance and SWR include the network;
pattern and power gain remain antenna-side. Network loss is included in realized
gain and reported separately, and the actual line loss changes with the selected
position.

In the Impedance/SWR table, right-click a frequency row and choose **Create
Project Matching Network...** to start from that simulation point. The action
uses the raw primary-side feed impedance from the solver source result, divided
by the ideal transformer ratio, rather than the post-chain impedance shown in
the table. The dialog opens with the frequency, load R/X, and reference
impedance filled in. If raw source impedance is unavailable, the action is
disabled and the menu explains why. Replacing an existing project network asks
for confirmation, and an EFHW design with active internal matching shows the
override warning before the dialog opens.

### Project network on an EFHW design

For an end-fed design with active internal matching, an active project matching
network **replaces** the internal EFHW matching capacitor and transformer
leakage. The project network is not cascaded with the internal unit. The ideal
transformer ratio still applies. The internal values stay in the design but are
disabled and marked **retained, not applied** in the End-fed editor and in the
**Feed & matching** summary.

To restore the internal EFHW network, use **Remove project network** in the
summary or the End-fed editor. The project network is then cleared and the
internal model becomes effective again. The same rule applies to every
`EndFedParameters` preset. See
[ADR-0028](ADR/0028-matching-network-precedence.md) for the full policy and the
no-cascade limitation.

### Current balun / balanced feed

The **Feed & matching** summary shows a **Feed balance** note and a **Current
balun/choke installed** checkbox. Balanced families (dipoles, loops, Yagis,
Moxons, quads, hexbeams, biquads, fan/trap/loaded dipoles, inverted Vs, T2FDs,
OCFDs, SCV arrays, Zepps, and doublets) normally need a current balun or choke.
The note states that requirement when the project has not recorded one, and
states that the balun is recorded when the checkbox is enabled. Unbalanced
families such as verticals, inverted Ls, end-fed wires, J Poles, Ringos, and
discones show that the family does not require one.

This is a **construction record**, not a common-mode model. It does not change
geometry, impedance, SWR, gain, or the ideal feed transformer. Use **Simulation
→ Balun/Unun Loss...** for a matched insertion-loss estimate. The record is
project-wide, like the feed line and matching network, and appears in the
construction sheet, HTML report, and native PDF reports.

### Feed connection detail

The **Feed & matching** summary adds a **Connection** row and a **View feed
connection...** button. **Design → Feed Connection Detail...** opens the same
read-only dialog. It shows a schematic, an ordered connection table, and four
separate states: **Modeled**, **Recorded**, **Recommended**, and **Not
modeled**.

For a Yagi with a straight driven element and no recorded balun, the dialog
shows a direct coax connection: one half to the center conductor and the other
to the shield, with a current balun/choke recommended. The coax is drawn as a
cable with a center conductor and an outer shield, plus a cross-section inset;
it is not drawn as a middle device box or as two parallel wires. A recommended
but unrecorded choke is dashed and labeled **Recommended, not recorded**. With a
recorded 1:1 current balun, it shows the balanced output and the coax input. A
folded driven element shows the transformer/balun secondary across the gap in
one conductor; the second conductor is continuous, joined at both ends, and is
not a parasitic. A beta/hairpin is labeled as a matching stub, not a balun. A
gamma match shows the constructive topology: center conductor to the gamma rod
through the series capacitor, shield/return to the driven-element center, and
the far connector shorting the rod to the driven element. It is labeled
experimental and MoMWire-only with no measured gamma reference, plus the
equivalent L/Pi/T fallback for `nec2c`. Ground and counterpoise returns use
their own labels instead of a generic terminal B.

The same content is included in the construction sheet, native PDF, and ZIP
package. It is a construction aid, not a solver result: the app does not model
common-mode current, real balun balance, coax shield radiation, connector loss,
or a physical feed gap. Record a measured feed gap as an as-built dimension.
See [ADR-0036](ADR/0036-constructive-feed-connection.md).

In the load editor, **Add parallel trap** calculates the capacitance for a
parallel LC trap from the entered inductance and resonant frequency. The trap is
stored as a normal parallel RLC load and emitted as a NEC `LD 1` load.

## Designs and comparison

Use **Design → Designs → New Design in Project...** to duplicate the current
design inside the same project, **Rename Design...** to change its name, and
**Delete Design** to remove it. The design selector in the toolbar switches
between designs. Completed runs are stored in the project; the latest run for
each design is shown when you switch or reopen the project.

Use **Design → Designs → Compare Designs...** to compare **two to four**
designs. The dialog no longer treats stored results from different conditions as
directly comparable. It shows a **Common comparison basis** with a shared
frequency sweep, ground model, optional reference height, and reference
frequency. Press **Recompute comparison** to run every selected design with that
basis. The project's feed line, matching network, and balun loss remain part of
the common chain.

The reference height maps the family's own height field: horizontal wire
families use their wire or apex height; Yagi, Moxon, and beams use the boom
height; verticals shift their base so the radiator top reaches the reference.
Ambiguous families keep their native height and show a warning. Choose **Native
heights** to disable height mapping explicitly; the ground is still normalized.
The basis and warnings stay visible, so a comparison never silently claims
equivalent conditions.

The metric table has one column per design and includes impedance, SWR, gain,
directivity, realized gain, efficiency, footprint, maximum height, conductor
length, wire/load/line counts, and build effort. When band analyses exist, a
band-summary table shows the best SWR per design and band. The SWR and gain
pattern charts overlay every selected design, and missing results are reported.
The comparison is based on the same solver results, not a new electromagnetic
model; see [ADR-0029](ADR/0029-comparison-basis.md).

## Optimize the current design

Use **Optimize...** in the design panel or the **Design** menu. The dialog is
driven by an explicit optimizer descriptor for the current family. There is no
generic dipole fallback: a family either has its own descriptor or the action is
disabled with an explanation.

Optimization starts from the exact current design. Search ranges are relative
to the current dimensions, so a VHF or UHF design is not forced into a fixed
0.1 m or 0.5 m box. A genuine physical-floor violation (for example conductor
clearance, the fixed end-fed feed section, or the biquad small-feature
minimum) disables the action and names the family, variable, current value, and
bounds. Unlocking a default-locked variable with the same problem is blocked
before the solver starts. The app never silently clamps the current design to a
different antenna.

Before a solver run, the app also checks the segment length against the wire
radius. Short high-frequency wires may use fewer segments to keep the
segment/radius ratio at 8 or more; if that is not possible, the extended
thin-wire kernel is selected automatically when the solver supports it. The
optimizer rejects candidates with a ratio below 2 or with a long wire that is
over-segmented below `1e-3 λ`; tiny feed gaps, loading-coil sections, and return
stubs keep their structural segmentation. These are model-quality guards, not
accuracy claims.

While a run is active, the dialog shows a determinate progress bar with the
completed evaluations and the estimated total. The estimate is an upper bound:
the optimizer may converge early and the bar completes when the run stops. The
family dialog also shows the best score seen so far; updates are throttled so
large budgets stay responsive. The element and synthesis dialogs use the same
progress pattern with their own maximum-evaluation budget, and their action row
stays pinned while the result body scrolls.

### Variables and topology

The dialog lists every optimizer variable, grouped into **Geometry**, **Feed**,
**Family loads**, and **Conductor**. Typical tuning dimensions are enabled by
default. Installation context is available but **unchecked by default**:
installation height (including apex, base, feed, counterpoise, and ring
heights), feed-point placement, conductor radius/diameter, and
transformer/balun ratios. Check a box to include a context variable; clear it
to lock it. Any excluded variable marks the run as a partial optimization.
Material and ground remain installation context outside the optimizer. The
table's **Current** column is the exact starting value; Minimum and Maximum are
the search bounds, displayed with adaptive units. A hint states that the app
never silently clamps the starting design. When the best candidate is within 1%
of a continuous unlocked bound, the summary names the limiting variable(s) for
every family.

A Moxon optimization starts with **Target impedance**, matching the published
50Ω reference; gain and front-to-back remain selectable. The dialog shows the
initial gap/λ and gap/radius. **Apply Best** and **Apply Best SWR** revalidate
the selected Moxon and ask for confirmation when it is within 5% of a geometry
envelope edge or has less than two conductor diameters of gap.

The topology is chosen in the family editor and stays fixed during a run:
orientation, polarization, loop sides, Yagi element count, folded elements,
matching type, SCV variant, EndFed preset, and whether the top hat, loading
coil, radial system, or counterpoise exists. Change the topology in the editor
first, then optimize. To compare topologies, duplicate the design variant and
optimize each one separately.

The optimizer searches all enabled geometry, feed, and family-load dimensions
jointly with a deterministic hybrid of differential evolution and a bounded
local pattern search. It is not a one-dimensional sweep and not a
coordinate-only search. Frequency, band plan, ground model, material, and
pointing azimuth remain design context; they are not silently optimized.
For the shortened EFHW presets, the optimizer keeps the fixed three-segment feed
section and loading-coil section so the series coil stays on the same part of
the wire as the applied design; the radiator segments still follow the target
frequency. Other families use the normal target-based segmentation.
Those presets also report when the best candidate is within 1 % of a search
bound and name the limiting variables. Widen the range only if the resulting
geometry is physically buildable; the app never expands bounds automatically.

### Objectives and constraints

Choose the objective supported by the current descriptor:

- **Target impedance** with selectable `R + jX`;
- **Minimum SWR** at the band edges (worst case);
- **Minimum SWR at operating frequencies**: balances the RMS SWR at the
  family operating frequencies. For an OCFD it uses the harmonics that fall
  inside each selected band (for example 7.1, 14.2, and 28.4 MHz); other
  families use the band centers;
- **Maximum power gain**;
- **Maximum front-to-back ratio**;
- **Maximum efficiency**;
- **Maximum SWR bandwidth**;
- **Balanced** weighted gain/front-to-back/SWR/efficiency. The weighted terms
  are normalized (3 dB of gain, 10 dB of front-to-back, `SWR - 1`, and
  efficiency as a fraction) so the weights are comparable.

Gain and front-to-back require a far-field request. Bandwidth requires a
frequency sweep. The optional **Maximum SWR** field adds a soft constraint; the
hard constraints are the family geometry rules, minimum conductor spacing,
element ordering, feed limits, and positive dimensions.
The shortened EFHW presets start with **Minimum SWR**; other families keep their
previous default. If the selected objective is not SWR, the dialog warns when
another feasible candidate has a lower SWR and offers **Apply Best SWR**. Target
impedance minimizes `|Z−Z0|`, not SWR, so use the SWR objective when return loss
is the goal.

### Evaluation modes

The **Evaluation mode** selector controls how many operating points each
candidate is evaluated at:

- **Single frequency** is the default and uses the design frequency once.
- **Band-edge sweep** evaluates the scoring frequencies and reports the worst
  SWR, impedance error, gain, front-to-back ratio, and efficiency. With the
  **Minimum SWR at operating frequencies** objective, the scoring points are
  the family operating frequencies (OCFD harmonics or band centers); otherwise
  they are the listed band-edge frequencies. The list defaults to the current
  band plan (start, center, and stop of each selected band) and can be edited as
  comma-separated MHz values. **Analyze Bands** is not a prerequisite: the
  default plan already provides three points for a monoband design. Analyze
  Bands only replaces the stored plan with the bands you select for a later
  simulation or report.
- **Robust (dimensional tolerance)** evaluates the same scoring frequencies at
  the nominal geometry and at two deterministic dimensional-tolerance corners
  (± the selected percentage of every active length and radius). Variables left
  unchecked are not perturbed. It is independent of the number of bands and is
  useful for a monoband design. The score adds a variance penalty, so a design
  that only performs well at the nominal dimensions ranks lower.

The **Evaluation scope** line shows the resolved source and size, for example
`Current band plan · 1 band · 3 scoring frequencies`, `Manual edges · 3 scoring
frequencies`, or `Design-frequency fallback · 3 scoring frequencies`. Editing
the frequency list switches the source to manual; invalid text reports an
invalid manual scope without pretending to come from the plan. The line and
the budget hint use the same resolved frequencies.

Band-edge and robust modes multiply the solver runs by the number of scoring
frequencies and tolerance scenarios. The budget hint shows the resulting
estimate. A monoband design is not a multiband model merely because the
band-edge sweep is selected. Bandwidth optimization is only available in
single-frequency mode because it already requires a frequency sweep. The
maximum-SWR soft constraint uses the worst evaluated scoring point in these
modes. The band analysis after Apply Best still shows every band edge, including
the ones that were not part of the score.

### Budget and results

Choose a search budget:

- **Fast** for a quick exploratory run;
- **Balanced** as the recommended default;
- **Thorough** for a final design; it runs at least 1,500 global and 1,000
  local candidate evaluations before the frequency/scenario multiplier.

The budget hint is counted in **solver runs**, not candidate designs: each
candidate can use several frequencies and tolerance scenarios. The progress row
reports the winning seed's candidate evaluation count; the
`seed_evaluations_total` metric records the total across all seeds. If the best
score is still improving near the end of the budget, the run extends
automatically up to twice the initial candidate budget. The random seed is
exposed for reproducibility.

**Seed runs** executes the same search with consecutive seeds (`seed`,
`seed + 1`, ...) and compares the resulting designs. **Thorough** defaults to
three runs; the other profiles default to one, and the control accepts 1–4.
The runs are evaluated sequentially, so each run keeps its own parallel
candidate workers, and cancellation stops the current run without starting the
next one. The best-scoring result is applied and its seed is stored in the
summary. Two tolerances decide whether the runs converged: the score spread
must be at most the larger of 2% of the best score or 0.05, and every active
continuous parameter must stay within 2% of its search span. Integer and choice
variables must match exactly. When the designs diverge, the dialog reports the
spread and the recommendation block warns that the selected design should be
reviewed. To inspect an individual run, set **Seed runs** to 1 and enter that
seed. With one seed run the result keeps the single-run shape and no
verification metrics are added.

**Apply Best** applies the best nominal parameters and keeps the optimization
summary with the design. In **Single frequency** mode it then runs the normal
single simulation. In **Band-edge sweep** and **Robust** modes it runs a full
band analysis with the current band plan, so the **Bands** tab, impedance/SWR
charts, and patterns show every analyzed band for the applied geometry. Robust mode
analyzes the nominal geometry; the ± tolerance corners are used only for
scoring. The optimizer result table remains an aggregate summary (for example,
the worst SWR across the scoring frequencies); per-band values are in the band
analysis.

**Parallel workers** controls how many independent candidate evaluations run at
once. The value is capped at four in the dialog and defaults to
`min(4, max(1, CPU count - 1))`; set it to 1 to keep the sequential path. Only
whole candidates are parallelized: the scoring frequencies and pattern points
inside one candidate are still evaluated in order. Each worker launches its own solver
process, so more workers reduce wall time but increase CPU and memory use; the
analysis timeout applies independently to each worker's solver run. For a fixed
search configuration the candidate order and the reported results are
deterministic. The one-worker and multi-worker paths use different deterministic
search trajectories, so compare runs at the same worker setting. Cancellation is
propagated to every in-flight solver process and queued evaluations are
discarded.

**Maximum turning radius** rejects candidates whose horizontal footprint from
the mast exceeds the limit. The mast is the boom midpoint for Yagi and Moxon
arrays and the feed's horizontal projection for every other family. **Maximum
boom length** is available for Yagi and Moxon arrays. A zero value means no
limit. These are hard mechanical constraints: an out-of-limit candidate is
reported and never offered as Apply Best, and the limit is stored with the
optimization summary.

The **Results** tab has one table ranked from best to worst. It reports the
global rank, iteration index, score, R, X, SWR, gain, front-to-back, efficiency,
and any error. Gain, front-to-back, efficiency, and the message column are
hidden when every candidate lacks that value; the detail panel below the table
still shows every available variable and metric for the selected candidate.
The summary reports the status, best score, and SWR and states that a lower
score is better; the progress row carries the evaluation count. When another
feasible candidate has a lower SWR than the winner, the dialog shows the
better-SWR hint.

For a multi-objective run, the **Show Pareto front only** filter keeps the
candidates that are not dominated on the metrics with a positive weight. A
Pareto marker identifies those candidates, and filtering never renumbers the
global rank. At least two active metrics are required. Single-objective runs
hide the filter and marker; an empty front, a front that covers every
candidate, or too few active metrics is explained instead of showing a
misleading filter. Pareto membership is informational; **Apply Best...** still
uses the ranked best score, while **Apply Best SWR...** applies the feasible
candidate with the lowest modeled SWR.

The **Diagnostics** tab keeps the last persisted summary, the seed verification,
the sensitivity line that ranks the variables most affecting the score, and
deterministic **Recommendations** that point out a failed search, an exhausted
budget, locked variables, high SWR, strong band-edge variation, tolerance
sensitivity, or the single dimension that most affects the score. They describe
the modeled search, not a guaranteed physical outcome.

**Export CSV...** writes the ranked evaluation log, metrics, errors, Pareto
flags, and every design variable to a UTF-8 CSV file. The export is independent
of the project file and is useful for external analysis.

**Apply Best...** writes the result to the correct family editor and starts the
normal full sweep/pattern simulation. The run summary (mode, objective, status,
seed, evaluation count, band edges, tolerance, winning vector, metrics, and
recommendation keys) is stored with the design in schema version 18 and shown
the next time the optimizer dialog opens. Verify the applied design with the
full simulation and, where possible, a measurement.

### Families with a family optimizer

The following typed families have a complete joint optimizer:

- wire dipole and folded dipole;
- loop;
- vertical, including radial system, loading coil, and top hat;
- inverted-V and inverted-L;
- J Pole and Slim Jim;
- Ringo;
- Flower Pot;
- half square and bobtail curtain;
- biquad and double biquad;
- Beverage receiving wire;
- loaded / linked dipole;
- phased vertical array;
- quad beam;
- Quagi;
- ZL Special (HB9CV optimizer is explicitly unavailable);
- K9AY, Flag, and Pennant terminated loops (RDF/null-depth objectives);
- trapped multiband verticals (SWR/efficiency objectives; no gain/pattern
  objectives);
- eggbeater/turnstile antennas (common objectives plus maximum CP gain and
  minimum axial ratio; whole-pattern peak metrics, with the skyward/horizon
  limitation in the context note);
- discone;
- trapped Yagi;
- hexbeam;
- OCFD, EndFed/EFHW, and sloper;
- typed G5RV, ZS6BKW, and Zepp;
- the doublet radiator as a dipole, with its feed line in the matching stage;
- fan dipole, trap dipole, and T2FD;
- Yagi and Moxon.

For a Yagi, the element count is fixed; the optimizer varies every element
length, every inter-element gap, height, folded-driven spacing when enabled, and
beta/hairpin length and spacing when selected. The optimizer preserves the
starting director-length taper and inter-director gap trend: adjacent directors
or gaps cannot invert the initial shape. A DL6WU start stays DL6WU-like, while
the NBS preset keeps its published small non-monotonicity. To change the shape,
edit the Yagi or start from a different reference before optimizing.
Polarization and match type remain editor choices. For a fan dipole, both
lengths and included angles are optimized together, with a constraint that keeps
the wires distinct. For a Moxon, width, depth, both tip lengths, height, and
radius are searched jointly.

The family optimizer also sets **Parallel workers** (1–4, default
`min(4, max(1, CPU count - 1))`). Each worker is one independent solver run;
`nec2c` launches a process per run, and MoMWire keeps a warm resident worker
pool. The same seed and budget produce the same evaluations and best design for
any worker count. More workers reduce wall time on heavy candidate sets but use
more CPU and memory; very small decks can be dominated by worker startup, so
reduce the count when the run is short. Feed-network reconstruction is
serialized inside its wrapper; normal family candidates can overlap.

### Families without an optimizer

The Optimize action is disabled, with a tooltip explaining the reason, for:

- **Magnetic loop**: the ideal tuning capacitor and ESR model are not accurate
  enough to optimize efficiency or bandwidth without false precision.
- **Random wire**: deliberately non-resonant and tuner-assisted.
- **Custom geometry and imported designs**: the topology is not parameterized.

G5RV, ZS6BKW, Zepp, and the doublet are typed families and have a family
optimizer. The doublet remains a dipole plus a project-level feed line, so its
radiator is optimized with the dipole descriptor and its feed line belongs to
the separate matching stage.

The old one-dimensional length search and OCFD/J-Pole synthesis dialog have been
superseded by the family optimizer for the affected typed families. Bounded
impedance synthesis remains an internal application capability, not a separate
menu action.

## Construction pre-flight

Use **Design → Construction Pre-flight...** before cutting wire. It is a
read-only check of the current design and project; it does not run the solver or
change the model. Findings are grouped into errors, warnings, and information:

- **Geometry:** wires below ground, ground clearance, ground-mounted
  conductors, short wires, and non-endpoint wire crossings or overlaps.
- **Feedpoint and connections:** feed, load, source, and transmission-line
  positions; feed-at-wire-end; and feed/line points that are not centered on a
  simulated segment.
- **Segmentation:** too few segments, segments that are too long or too short,
  thin-wire radius ratios, and the delta-gap approximation.
- **Site and supports:** active installation profile, available height and
  width, the profile's ground recommendation, and the largest horizontal span.
- **Simulation:** missing, cancelled, partial, failed, or stale results. A
  result is stale when the antenna model changed after it ran.
- **Construction data:** missing as-built record, measured dimensions, or
  checklist progress.

The status is **Ready to build** only when there are no errors. Warnings still
allow a ready result, but they are listed for review. **Go to problem** closes
the report and opens the editor that can resolve the selected finding: the
geometry editor, loads, transmission lines, installation profile, as-built
record, or the simulation action. The construction sheet, native PDF, and ZIP
package include the same pre-flight section; the package also adds
`preflight.txt`.

Pre-flight checks the canonical model and the assumptions the NEC-2 adapter
can represent. It cannot prove mechanical strength, clearance from people or
power lines, weather sealing, or that the installation matches the model.
Those remain field checks.

## Construction sheet

Use **Design → Construction Sheet...** for a printable sheet with target
frequency, type-aware dimensions, feed position, height, wire, ground,
simulated impedance/SWR, resonance, and construction notes. Dipoles show first
and second leg lengths; folded dipoles show element and connector lengths;
loops show orientation, side length, circumference, side count, height, and
feed side.
The sheet's isometric view uses a fixed 38°/26° camera, regardless of the live
geometry or pattern camera, so the exported sheet is reproducible.
**Save HTML...** writes the sheet and **Save PDF...** writes a native PDF.
**Save Package...** writes one ZIP with the HTML sheet, the native PDF, the
wire-schedule CSV, the conductor BOM CSV, and a plain-text build-notes file.
When BOM costs are entered, the sheet and PDF include unit-cost and line-total
columns plus a BOM total; the conductor BOM CSV includes currency, unit-cost,
and line-total columns; and the package's build notes include the BOM total.

In a report, lengths in the design rows, construction notes, as-built record,
hardware BOM, coil/trap table, and simulation report follow the selected display
units. Construction notes choose one unit from their largest length so a single
sentence does not mix metres and feet. Hardware BOM quantities share one unit in
their Unit column. The conductor and hardware BOM unit-cost columns follow the
same displayed length unit (for example, cost per metre becomes cost per foot in
imperial reports); line totals and the stored per-metre cost are unchanged.
Wire radius and diameter stay in mm/in. Reference units such as `dB/100 m` keep
their canonical attenuation basis.

Use **Design → BOM Costs...** to enter manual unit costs for the current design's
conductor and hardware rows. Conductor rows are costed per metre; hardware rows
use their displayed unit (pieces, wires, or set). Set a free-form currency label,
enter a unit cost, and the dialog shows each line total and the BOM total. A
blank/zero cost means no cost. The record is saved with the project and enters
undo/redo. AntennaDesk does not fetch prices, convert currencies, or include tax,
shipping, or labor. The hardware `Antenna conductor` row is not costed separately
because the conductor BOM already covers the material and diameter.

Use **Design → As-Built / Checklist...** to record what was actually built:
measured dimensions with their design values and differences, free notes, and
a construction checklist. The record is saved in the project and appears in the
construction sheet and PDF. The sheet also includes a starting hardware BOM
(insulators, supports, connectors, balun/unun, radial wire, ground rod, traps,
loading coils, and guy line) and target values for every loading coil and trap.
Hardware quantities are starting estimates; adjust them for your actual
installation.

## Export results

Use **File → Export → CSV...** for the frequency sweep table, **File → Export
→ Source results CSV...** for one row per frequency and driven source when the
design has multiple sources, **File → Export
→ Pattern CSV...** for the far-field grid (frequency, θ, φ, gains,
polarization, and E-field components), **File → Export → Pattern PNG...** for
the current cut/3D pattern image using the selected metric, or one image per
band when a band analysis is active. **File → Export → Geometry PNG...**,
**Geometry SVG...**, **Geometry PDF...**, or **Geometry DXF...** for the
current geometry view, **File → Export → HTML Report...** for a self-contained
HTML report, or **File → Export → PDF Report...** for a native PDF with design
parameters, configuration, solver metadata, fingerprint, diagnostics,
impedance, resonance, charts, one canonical geometry figure, azimuth plus
elevation pattern cuts, and one static 3D total-gain wireframe in the primary
far-field section. The wireframe uses the stored angular grid and adds a
numeric dBi legend, maximum-gain marker and direction, X/Y/Z cues, and a ground
ring for grounded models. It is a fixed vector figure, not an interactive view.
Band analysis adds one pattern section per band with its 2D cuts; if the
per-band 3D preference is enabled, each section also gets one 3D wireframe.
Otherwise the report contains at most one 3D figure. When far-field data is disabled or
unavailable, the report states that explicitly instead of leaving an empty
chart. A single-cut result has no 2D grid, so the report says that the 3D
figure is unavailable rather than inventing a surface.
Use **File → Export → NEC Deck...** to save the current model as a portable
NEC-2 deck, or **Copy NEC Deck** to put the same text on the clipboard. The
deck is deterministic and uses the current frequency plan, ground,
segmentation, reference impedance, and feed/transformer context. Its provenance
header contains project, design, antenna type, application, and solver
versions; it never contains raw solver output or local executable paths. A
project-level feed line or matching network is listed as post-processed and is
not inserted into the NEC deck.
Simulation runs are stored when you save the project, including raw solver
text. A `.antennadesk` file is a versioned ZIP container: project metadata,
designs, normalized runs, raw solver text, and optimization summaries are
separate validated entries. The container is limited to 64 MB, the total
expanded entries to 256 MB, and each entry to 64 MB. The reader verifies each
entry's size, CRC32, and SHA-256 before using it; gzip, plain JSON, and older
schemas are rejected. Saving a container above 32 MB shows a warning with the
compressed and expanded sizes, and **Tools → Compact Simulation History...**
keeps only the latest run per design. If a save would exceed a limit, the
application offers to compact the history and retry instead of writing an
unopenable file.

## Cancel and errors

While a simulation runs, the interface stays responsive. Press **Cancel** to
terminate the solver. The status bar and diagnostics tab explain failures.
Invalid designs are rejected before the solver runs. Parameter-validation
messages are shown in the selected language; in Spanish they never show a raw
`error.*` or `help.*` key or an English domain phrase. Solver stderr is kept as
reported by the engine because it is not a structured validation message.

## Site ground

Use **Tools → Site Ground...** to add an optional second-medium/cliff profile
to the project. The dialog sets the second-medium permittivity and conductivity,
the edge shape (straight or circular), the edge distance, and the height
difference. It uses the design's existing ground as the first medium.

This is a **far-field-only** model: it can change the radiation pattern, but it
does not change antenna impedance, currents, or SWR. The report and NEC export
state this limitation. It is one straight or circular edge, not full terrain.
The native NEC radial-screen approximation is not exposed; the ordinary
dense-wire radial model remains the current screen model.

## Save and open

Use **File → Save** / **Save As...** to write a versioned `.antennadesk`
container, and **File → Open Project...** to reopen it. The application prompts
before discarding unsaved changes. **File → Save Design Only...** writes the
metadata and designs without simulation runs or optimization summaries; use it
when the full history is too large, accepting that the saved file loses that
history.

Container serialization and compression run in a worker thread. For a large
project, a modal **Preparing project...** progress dialog appears while the
payload is prepared; the window remains responsive and the operating system
does not report the application as unresponsive. The container is written
atomically; the 32 MB warning, the 64 MB container limit, the 64 MB per-entry
limit, and the 256 MB total expanded limit apply. A project that would exceed a
limit is rejected before the destination file is touched.

Opening a project validates the manifest, metadata, and designs in a worker
thread. A modal **Opening project...** dialog appears for large files. Saved
simulation runs stay on disk and load only when the selected design or a report
needs them, so a long history does not make opening slow. Saving and compaction
also reuse the stored run entries instead of loading every run into memory;
only new runs are serialized. If a saved run cannot be read or a size limit
blocks the normal open, the application offers a design-only recovery that
discards the saved runs. Gzip, plain JSON, and schema
58 and older files are rejected with an explicit unsupported-format message.

## Portable project bundles

Use **File → Export Project Bundle...** to save the project and its referenced
images as one `.antennadesk-bundle` ZIP. Use **File → Import Project Bundle...**
to validate and extract a bundle into a new local folder. Export runs in a
worker thread; the live project is not modified. Missing images are recorded in
the bundle manifest and reported after export or import.

Import rejects unsafe ZIP paths, symlinks, encrypted entries, duplicate or
unknown entries, unlisted assets, and size or checksum mismatches. The imported
project opens automatically. Image references point to the extracted local
files; move the folder only by exporting a new bundle. See
[`PROJECT_BUNDLE.md`](PROJECT_BUNDLE.md) for the format, limits, and validation
rules.

## Language, units, font size, and theme

Use **Edit → Preferences...** (`Ctrl+,`) to set the language (**System**,
English, or Español), the display units (**Metric — Auto**, **Metric —
Meters**, **Imperial — Auto**, or **Imperial — Feet**), the theme (**System**,
**Light**, or **Dark**), and the font size (Small, Normal, or Large).
**Include static 3D far-field figure** controls the optional 3D wireframe in
HTML and PDF reports; it is enabled by default and does not affect the Pattern
tab. **Include 3D figure in each analyzed band** adds one 3D wireframe per band
after its 2D cuts; it is off by default because it makes reports longer and
larger, and it is available only while the main 3D figure is enabled.
**Restore the last project on startup** reopens the most recent project if its
file still exists; a missing file is removed from the recent list. It is off by
default. **Autosave a recovery file while editing** is enabled by default: a
design-only atomic recovery copy is written to the application-data folder after
a short edit debounce. Completed simulation runs and raw solver output are not
part of the recovery copy, so Simulate does not keep rewriting a large file. A
normal save or close removes it; a crash leaves it for the next launch, which
offers to recover or discard it. Recovery restores the design, measurements,
and journal, not completed results. The recovery file never overwrites the
project and is skipped above 2 MB. If the original project file moved or was
deleted, the recovered project opens as untitled and **Save** falls back to
**Save As**.
**Restore Defaults** returns to System language, metric automatic units, System
theme, Normal font size, the primary 3D report figure enabled, the per-band 3D
figures disabled, automatic restore disabled, and autosave enabled.

Automatic length units follow each value: mm below 1 cm, cm below 1 m, and m at
1 m or above in metric; inches below 1 ft and feet above in imperial. Fixed
meters or feet apply one length unit everywhere. Scalar fields choose their unit
from the value; editable and report tables choose one unit per table and show it
in the header; construction notes choose one unit from their largest length.
Wire radius and diameter stay in mm/in. The policy applies to every family
editor, generator dialog, optimization/synthesis/auxiliary dialog, geometry
scene, construction sheet, and HTML/PDF report, including trap positions,
off-center feed offsets, coil positions, tapered tips, installation returns,
counterpoises, top-hat radius, radiation tips, as-built rows, hardware BOM
quantities, and coil/trap positions. CSV and project files stay in canonical
meters/mm, and DXF keeps meter coordinates with `$INSUNITS=6`.

Reports and form fields keep the dot as the decimal separator in both languages;
localized prose may use the Spanish comma convention. Spanish singular/plural
summaries use explicit one/other forms (`1 hilo`, `2 hilos`, `1 wire`,
`2 wires`). Validation errors from the antenna families, loads, matching
networks, feed lines, sweeps, and local calculators are translated in Spanish
at the UI boundary; arbitrary solver stderr is shown unchanged.

The editor window supports a minimum of 880×460 logical pixels and is tested at
1366×768 with 100%, 125%, and 150% display scaling (about 1366×728, 1093×582,
and 911×485 logical pixels after display chrome). The design and simulation
side panels scroll internally, the main splitters shrink, and the geometry pane
can be collapsed with its chevron, the always-visible Geometry bar, or **View →
Show geometry panel** (`Ctrl+Shift+G`) when vertical space is tight, so the
toolbar, Apply/provenance controls, and status bar remain reachable without a
1080p display.

Preferences are saved and applied at startup. **System** follows the
operating-system palette detected at startup; **Light** and **Dark** apply a
fixed application palette immediately, including the antenna sketch, charts,
and pattern views. The application always uses the Fusion widget style, so
switching themes only changes colors and does not disturb popup geometry or
layout metrics. **Normal** restores the system font. The font preset scales
the standard widgets, the antenna sketch, the pattern views, the chart axes and
legends, the start-page headline, and dialog initial sizes. Changing the
language updates every antenna-family editor, and changing the units converts
every editor and generator dialog without losing the physical dimensions.
Exported reports keep their own fixed typography. The domain and project files
always store canonical meters and hertz.

## Current limitations

Per-template limitations and evidence levels are single-sourced in
`domain/design/evidence.py` and published in
[EVIDENCE_AUDIT.md](EVIDENCE_AUDIT.md). Modeling decisions behind the remaining
limitations are recorded in [ADR](ADR/).

- Native packages include `nec2c` but are unsigned by default; verify the
  published SHA-256 checksums before installing them.
- All catalog families are implemented, but some remain experimental or
  heuristic. Folded dipoles still lack an independent impedance reference;
  loops have the ARRL quad-loop resistance check. Multi-file VNA CSV, `.s1p`,
  and port-selected `.s2p` import, simulated Touchstone export, and measurement
  comparison are implemented; S21/S12 are not used, calibration math beyond the
  file's reference plane is not modeled, and live instrument control is not
  included.
- Series and parallel RLC loads are supported on one wire segment. L/Pi/T
  matching networks are post-processed at the feedpoint, and the vertical
  generator supports a radial screen. Transmission-line two-ports between wire
  points are modeled as NEC `TL` geometry; physical parallel-line coupling and
  arbitrary radial screens are not modeled.
- NEC import supports a practical subset (GW, EX, FR, GE/GN, LD 0/1), not the
  full language; unsupported cards are reported. MMANA import covers basic wire
  geometry and source only; ground and loads are not imported.
- Optimization covers every geometry, feed, and family-load variable of the
  supported typed families with a joint hybrid search, including G5RV, ZS6BKW,
  and Zepp. Custom/imported designs, magnetic loops, and random wires are
  excluded. Optional maximum turning-radius constraints apply to every family;
  maximum boom length applies to Yagi and Moxon arrays. Band-edge, robust,
  Pareto, persisted-summary, and recommendation support is implemented; the
  Pareto front is descriptive and is not itself optimized.
- Project files store normalized results and raw solver text; many long runs
  can reach the 64 MB container limit.
- The feed line is a uniform-line post-processing model. It reports impedance
  and SWR at the transmitter and its loss is included in the transmitter-side
  realized gain and mismatch budget. It does not change the antenna pattern or
  NEC power gain.
- Far-field samples are NEC power gains. The pattern view can shift them to
  directivity or realized gain at the maximum direction, but the pattern CSV
  keeps the original power-gain columns. Relative permeability is not emitted to
  NEC; conductor conductivity is.
- Multiband defaults are starting points. The doublet default is inferred from
  a high-impedance project feed line; the tuner is not modeled as an automatic
  matching network. Design comparison shows a band summary when analyses are
  available, but the main comparison values still use the selected band result.
- Pattern resolution is angular sampling, not additional electromagnetic
  accuracy. Fine patterns and long frequency sweeps increase runtime and
  project size.
- Simulation reports and construction sheets have native PDF export; HTML
  versions remain available for browser printing.
- Known diagnostic codes are localized; the raw solver detail remains in
  English in the tooltip and raw-output tab.
- A simulation is a prediction conditioned by the model. Unmodeled buildings,
  trees, masts, feed lines, and real ground can change measured performance.
