# Antenna dimension estimators

This document defines the frequency-first dimension estimators. They produce
**starting dimensions**, not verified construction values. Final dimensions
depend on height, ground, conductor diameter, insulation, nearby objects, and
the matching network.

## Workflow

```text
DesignIntent
  frequency, family, subtype, orientation/polarization, environment, constraints
        ↓
DimensionEstimate
  parameters, method, confidence, assumptions, warnings, tolerance, sources
        ↓
Apply to a design
        ↓
Optional refinement with the existing optimizer or synthesis
```

The estimator layer is pure domain code. The UI calls it through
`EstimateAntennaDimensions`; no estimator imports Qt, the solver, or the project
repository.

## Confidence levels

- **physical**: directly derived from a wavelength fraction.
- **empirical**: a documented practical factor is applied.
- **reference_scaled**: a published design is scaled by frequency.
- **heuristic**: an application starting point with no universal formula.

Every estimate carries its confidence, source identifiers, assumptions,
warnings, and a dimension tolerance.

## Formulas and sources

### Common factors

- Wavelength: `λ = c / f`.
- Half-wave practical factor: `0.5λ × 0.95`. The 0.95 end-effect factor is
  documented in the ARRL Antenna Book discussion used by this project.
- Quarter-wave practical factor: `0.25λ × 0.95`.
- Half-wave vertical: `0.5λ × 0.95`, using the same end-effect factor as a
  dipole. The feed impedance is high, so matching is required.
- Five-eighth-wave vertical: `0.625λ × 0.95`, matching the ARRL 585/f
  practical formula.
- Resonant full-wave loop: circumference `1.0λ` for an ideal thin circular
  loop, with the polygon correction described below.
- Folded-dipole starting spacing: `0.02λ`.
- Radial starting length: `0.25λ`.

### Families

| Family | Starting estimate | Confidence | Notes |
|---|---|---|---|
| Wire dipole | `0.5λ × 0.95` total length | empirical | Height and ground affect resonance |
| Folded dipole | same element length; `0.02λ` spacing; 4:1 ideal feed transformer | empirical | Spacing controls step-up impedance; the 4:1 default is editable to 6:1 or 1:1; vertical keeps the long conductors horizontal and the loop plane vertical, uses the selected base height, and keeps the plane azimuth |
| Loop / quad / delta | circumference `λ × (1.02895 + 0.05028/N + 0.09665/N²)`; 2:1 ideal feed transformer | empirical | `N` sides; quad=4, delta=3; calibrated polygon preset; the delta case falls in ON4UN's published 1.05–1.06λ range; vertical and horizontal loops share the same circumference rule; the 2:1 default is editable to 1:1 or 4:1 |
| Vertical 1/4 | `0.25λ × 0.95`; radial `0.25λ` | empirical | ARRL 234/f length rule; radial count/length are starting values |
| Vertical 1/2 | `0.5λ × 0.95`; radial `0.25λ` | empirical | High feed impedance; matching required |
| Vertical 5/8 | `0.625λ × 0.95`; radial `0.25λ` | empirical | ARRL 585/f length rule; high feed impedance; matching required |
| Inverted-V | half-wave dipole total, split in two legs | empirical | Included angle affects feed impedance; the 120° case matches the ARRL 465.6/f rule within 1% |
| Fan dipole | one half-wave element per band | empirical | Elements interact; the V angle shifts resonance, especially on the highest band |
| End-fed / EFHW | published EFHW wire: 66 ft on 40 m, 33 ft on 20 m, 16 ft on 10 m; `0.05λ` counterpoise; 49:1 transformer | heuristic | ARRL kit and PA9X rule; the editor exposes explicit 40/20/10 m preset buttons; transformer and counterpoise remain starting points |
| OCFD | half-wave total, feed at 1/3, 4:1 ideal transformer | heuristic | Existing synthesis can refine length/feed; actual balun ratio depends on height and feed offset |
| J Pole / Slim Jim | J Pole: 0.75λ overall, 0.5λ radiator, 0.25λ stub; Slim Jim: 0.5λ radiator above a 0.25λ folded stub and gap | empirical | M0UKD published rule and G2BCX 2 m length; feed offset and stub still need tuning |
| Flower Pot (half-wave) | published physical rows: 457+447 mm at 146 MHz and 1273+1245 mm at 52.7 MHz; otherwise `0.44λ` total split 50.5/49.5 | reference scaled at the two published rows; heuristic elsewhere | physical feed at the bottom of the choke; construction-only choke height 45 mm (2 m) / 63 mm (6 m); 0.88 construction factor and 1.087 NEC model scale are separate; choke ideal |
| Zepp | 0.5λ radiator above a 0.25λ two-wire stub; spacing and radius set the stub impedance | empirical | Published 3/4-wave topology; the real second conductor is modeled, but the 1:1 choke and common-mode current are not |
| Ringo | 0.725-wave vertical with a small horizontal matching ring, calibrated for the simplified AntennaDesk geometry | heuristic | Not a universal commercial Ringo formula |
| Yagi | DL6WU 2–32 element trimming reference scaled by frequency | reference scaled | No unique Yagi design; the editor starts at 145 MHz with the NBS five-element preset scaled from its 50.1 MHz reference; optimize for the target; horizontal or vertical polarization; a folded driven element starts with an ideal 4:1 transformer |
| Stacked Yagi | — | n/a | Composed from an existing Yagi design; there is no validated stacking estimator or gain claim. Optimize the base Yagi first, then verify spacing and phase with the solver. |
| Moxon | Cebik 20 m wire reference scaled by frequency | reference scaled only in the 20 m band; heuristic outside | The 14.17 MHz dimensions are exact and the 14.0–14.35 MHz band is reference-scaled. Outside it the estimate is heuristic with tolerance `max(5% width, gap)` and a high-frequency warning; the wire radius is not scaled. A scaled gap below two conductor diameters is unsupported. The 28.5 MHz editor default is heuristic; horizontal or vertical polarization is kept. |
| Quad beam | quarter-wave side, fifth-wave spacing; 4:1 ideal transformer for 2 elements and 2:1 for 3 | heuristic | Starting geometry; tune the loop side to resonance; feedpoint impedance is not independently validated |
| Quagi | published WB4WEN/Cebik 7-element 2 m reference scaled by `146/f` in 144–148 MHz; ARRL Table 19 15-element 70 cm reference scaled by `432/f` in 420–450 MHz | reference scaled inside those anchors; heuristic outside | Longitudinal dimensions scale and published conductor radii stay fixed; outside 2 m/70 cm the estimate carries the visible heuristic warning. The model uses a direct 50 Ω delta-gap feed; gamma/Tee match, balun, boom, spreaders, and insulation are not modeled. |
| Phased 2-element beam | Cebik ZL Special 10 m reference in 28–29.7 MHz; DK7ZB HB9CV 6 m and 2 m construction tables in 50–54 and 144–148 MHz | reference scaled inside those anchors; heuristic outside | Longitudinal dimensions, spacing, and ZL Special phase-line length scale with frequency; published radius stays fixed. HB9CV estimates carry the gamma/Tee match limitation; outside the anchors the ZL Special is scaled heuristically. |
| K9AY / Flag / Pennant | published K9AY QST 1997 30 × 25 ft quasi-delta; K6SE/WA1ION Flag 29 × 14 ft and Pennant 14 ft / 29 ft 10 in / 29 ft; 390/560 Ω K9AY, 900 Ω Flag/Pennant, 9:1/16:1 transformers | reference scaled inside 1.8–4.0 MHz with fixed published geometry; heuristic outside | Receiving loops are broadband: layout dimensions do not rescale between 160/80 m. Outside 1.8–4.0 MHz geometry scales around the preset anchor with a heuristic warning. The K9AY modeled base node is about 1 ft above ground for the ground-return stub; transformer, termination, ground, and null depth are ideal/documented limitations. |
| Trapped multiband vertical | exact I3RKE 40/20 m (5.1 + 2.0 m, 10.3 µH / 12 pF, 2 × 5.1 m + 2 × 10.4 m radials) and Antentop/K2GU 4B-W3DZZ 40/20/15/10 m (5.1 + 3.2 m, 5.1 µH / 25 pF, 4 × 10.5 m 45° counterpoises) anchors; generic 2–4 band heuristic uses a quarter-wave base section at the highest band, trap at the highest-band transition, anchor L/C ratio, and quarter-wave per-band radials | reference scaled for exact anchor band sets; heuristic for other 2–4 band combinations | Published section/radial/trap values are retained for exact anchor combinations; L/C presets stay exact; source base height/ground/radii are not printed (4B-W3DZZ base height derived as 10.5 sin 45°), traps are ideal without Q/loss, and the base match is not modeled. 15/10 m 4B-W3DZZ is explicitly poorly matched/ATU-needed. |
| Biquad / double biquad | loop side `0.25λ × 0.95`; reflector `0.5 × side` | heuristic | No independent numerical reference; the wire reflector and shared-rail current distribution are experimental |
| Beverage | length `1.0λ`; height, termination, and 9:1 feed transformer from the editor | heuristic | Receiving antenna; the termination, matching transformer, and low gain are not independently validated |
| T2FD | span `300/F(MHz)` ft, spacing `10/F(MHz)` ft | heuristic | Broadband starting geometry; highest design frequency is required; not a resonance calculation |
| Cobweb | G3TXQ 20 m per-side wire scaled by `14.15/f`; corner-to-half-length ratio `72.25/201` | reference scaled within 14–29.7 MHz; heuristic outside | One scaled band only; the catalog preset has the published five-band table. The physical cuts are the authority. |

Ground-mounted radials are placed 1 cm above the ground plane in the NEC deck.
The estimator and project keep the requested base height; the clearance is a
solver constraint, not a design dimension. NEC-2 rejects horizontal radials
lying exactly on a ground plane. A vertical wire that intentionally ends on
the ground plane, such as a Beverage feed or termination stub, keeps its
endpoint at `z = 0` and is not raised.

### Folded dipole feed transformer

An equal-conductor folded dipole is an approximately 4:1 impedance
transformation. New designs start with an ideal 4:1 feed transformer, stored in
`FoldedDipoleParameters.transformer_ratio` and applied by
`SimulationSpec.feed_transformer_ratio`. The ratio does not change the NEC
geometry. It is editable because 6:1 is a common alternative for a 300 Ω feed,
and 1:1 shows the raw antenna impedance.

A 4:1 transformer on a ~267 Ω resonant folded dipole leaves about 67 Ω, so the
displayed SWR is about 1.3, not 1.0. Use the project matching network for an
exact 50 Ω match. The transformer is ideal: balun loss, common-mode current, and
balance are not modeled. The estimator warning and the construction sheet state
the modeled ratio.

For a vertical folded dipole, `height_m` is the height of the lower long
conductor and the top is `height_m + spacing_m`; the long conductors remain
horizontal and the loop plane is vertical. The catalog preset starts at an 8 m
base height, matching the horizontal folded default. The estimator uses
`base_height_m` for the vertical row and leaves the horizontal `height_m` path
unchanged. The azimuth rotates the vertical plane; it is not hidden. The
finite-ground solver can report a negative resistance for this flat loop at very
low base heights; raise the base height to about 1 m or use a perfect ground for
a numerical sanity check. This is the same low-height limitation documented for
radial planes.

### Quagi electrical model and feed

The Quagi estimator chooses the 2 m WB4WEN/Cebik 7-element reference in
144–148 MHz and the ARRL Table 19 15-element reference in 420–450 MHz. It
scales every longitudinal dimension by `f_reference / f_target`, keeps the
published loop and director radii, and carries a 1% dimension tolerance.
Outside those anchors it falls back to the nearer 2 m or 70 cm reference with
the `estimator.warning.quagi_out_of_range` warning, heuristic confidence, and a
5% tolerance.

The canonical model is a square loop reflector, a square driven loop, and
linear directors on a nonconductive boom. `height_m` is the boom and loop-center
height; horizontal polarization feeds the driven-loop bottom-side midpoint and
vertical polarization feeds the right-side midpoint while rotating the
directors vertical. The feed is a direct 50 Ω delta-gap source. Gamma/Tee
matching, balun/choke loss, feed line, metal-boom correction, spreaders, and
TW/THHN insulation shift are not modeled. The geometry is backed by published
construction tables; the measured-gain solver window applies only to the N6NB
8-element 2 m geometry, and the 70 cm Table 19 F/B and SWR values are engine
baselines only.

### Phased two-element beam estimator

The phased-beam estimator chooses the Cebik 28.5 MHz ZL Special anchor in
28–29.7 MHz, the DK7ZB 6 m HB9CV table in 50–54 MHz, and the DK7ZB 2 m HB9CV
table in 144–148 MHz. It scales longitudinal dimensions (element lengths,
spacing, and the ZL Special phase-line length) by `f_reference / f_target`,
keeps the published conductor radius, and reports the source ids
`cebik.zl_special.phase3` or `dk7zb.hb9cv.fa_12_97`. HB9CV estimates carry the
`estimator.warning.hb9cv_match_not_modeled` warning. Outside those anchors it
falls back to the scaled ZL Special geometry with heuristic confidence and the
`estimator.warning.phased_beam_out_of_range` warning. Tolerances are ±2% on
element/spacing/phase-line dimensions, ±1 dB on gain, and ±3 dB on F/B; these
are regression windows, not measurement uncertainties. The DK7ZB 2 m table's
printed 1020/945 mm dimensions correspond to about 147 MHz despite the
144–146 MHz label, and the 2 m SS value is 180 mm.

### Terminated receiving-loop estimator

`estimate_terminated_loop` selects the K9AY preset by band (K9AY 160 m at
1.825 MHz and 390 Ω, K9AY 80 m at 3.505 MHz and 560 Ω) or the Flag/Pennant
preset by variant (900 Ω termination, 16:1 transformer), and keeps the
published geometry fixed across the accepted 1.8–4.0 MHz receiving-loop range.
The published 30 × 25 ft K9AY and 29 × 14 ft Flag/Pennant dimensions are not
rescaled between the 160 m and 80 m anchors. Outside 1.8–4.0 MHz the loop
dimensions scale around the selected preset anchor frequency, confidence drops
to `heuristic`, and `estimator.warning.terminated_loop_out_of_range` is added;
the loop-size limit is about 0.31 λ of wire at the highest frequency (the
printed QST 85 ft wire is 0.3029 λ at 3.505 MHz). The estimator carries the
published preset wire radius, material, ground, and azimuth, and declares the
source ids `k9ay.terminated_loop.qst_1997`/`pa3a.k9ay.eznec` for K9AY and
`k6se.flag_pennant.qst_2000` for Flag/Pennant. Tolerance is ±5% on published
loop dimensions inside the range and 10% on scaled heuristic geometry; the
estimator does not claim absolute gain or exact null depth. The K9AY model
treats the base node as about 1 ft above ground per the QST construction text
and adds a short ground return; the accepted QST Figure 2 ground-level corner
path is 81.6228 ft versus 81.048 ft at the modeled base height.

### Trapped multiband vertical estimator

`estimate_trapped_vertical` reads the requested `trapped_vertical_bands_hz`
(2–4 distinct frequencies; when omitted, 15/10 m starts use the four-band
anchor and other frequencies use the two-band 40/20 m anchor). When the
requested amateur-band set matches the I3RKE 40/20 m or Antentop/K2GU
40/20/15/10 m anchor, it returns the exact published sections, trap L/C,
radial groups, and local coordinates (using a minimum 2.0 m base for the
two-band elevated-radial safety default and the derived 7.4246 m base for the
4B-W3DZZ 45° counterpoises). Confidence is `reference_scaled`, tolerance is
±5% of radiator height, source IDs are
`i3rke.trapped_vertical.arivv_2020` or `k2gu.w3dzz.antentop_006_2004`, and the
estimator warns that base matching and trap loss are not modeled; the
four-band anchor adds the visible 15/10 m mismatch warning.

Other 2–4 band combinations use a documented heuristic: the nearest anchor
(two-band for 2 bands, four-band for 3–4), a quarter-wave base section at the
highest requested band, one trap at that transition frequency with the anchor
L/C ratio, upper radiator scaled by the anchor's radiator/quarter-wave ratio,
and two quarter-wave radials per band. Confidence is `heuristic`, tolerance is
±10% of radiator height, source IDs still point at the nearest anchor, and the
warnings state that no exact anchor exists, the base match is not modeled, and
trap loss is not modeled. Requested frequencies are preserved in the output;
printed L/C presets are never rescaled. The estimator never claims gain,
pattern, or trap-Q accuracy.

### Eggbeater / turnstile estimator

`estimate_eggbeater` is variant-aware (`eggbeater_variant`, default
`eggbeater`) and preserves the requested frequency:

- **Eggbeater 70 cm anchor (420–450 MHz):** returns the published M2
  EB-432/RK70CM geometry: a 29-1/8 in (0.739775 m) loop wire length, derived
  circular diameter, #10 Copperweld radius 1.294 mm, RK-70CM 8 × 9 in radials
  at the printed 3.5 in spacing, and copper default material. Confidence is
  `reference_scaled`; method `eggbeater.published_reference_scaled`; source IDs
  `m2.eb432_rk70cm.manual_2015` and
  `antenna_test_lab.eb432_rk70cm.2018`; assumptions are
  `estimator.assumption.eggbeater_published_anchor` and
  `estimator.assumption.eggbeater_ideal_feed`; warnings include
  `estimator.warning.eggbeater_ideal_harness`; tolerance is ±2% of loop
  circumference. The 29-1/8 in loop length stays exact at 432 MHz.
- **Eggbeater 2 m anchor (144–148 MHz):** returns the M2 EB-144/RK2M envelope
  with exact printed 28 in (0.7112 m) overall width, derived loop circumference
  `π × 28 in = 2.23430 m` (the manual omits the wire cut length), 8 × 20 in
  radials at 10 in spacing, #10 radius, and 2.0 m base height. Confidence is
  `heuristic`; method `eggbeater.derived_2m_starting_point`; source ID
  `m2.eb144_rk2m.manual_2018`; assumptions
  `estimator.assumption.eggbeater_2m_derived` and
  `estimator.assumption.eggbeater_ideal_feed`; warnings add
  `estimator.warning.eggbeater_2m_derived`; tolerance is ±5% of loop
  circumference. No 2 m gain or AR accuracy is claimed.
- **Other eggbeater frequencies:** select the nearest M2 anchor and scale loop
  circumference, diameter, reflector radial length/spacing, and height by
  `anchor_frequency_hz / target_frequency_hz`; wire radius stays fixed and the
  requested frequency is preserved. Confidence is `heuristic`; method
  `eggbeater.heuristic_starting_point`; source ID is the nearest manual; the
  assumptions declare a heuristic and ideal feed; warnings add
  `estimator.warning.eggbeater_no_exact_anchor`; tolerance is ±5% of loop
  circumference. The printed geometry is never rescaled at the exact 432 MHz
  anchor.
- **Turnstile 6 m anchor (49.5–51.5 MHz):** returns the exact Cebik 50.5 MHz
  model: two 111.6 in (0.4775 λ) crossed horizontal dipoles, 0.44 in effective
  aluminum diameter, 0.005 λ crossing separation, 70 Ω 0.25 λ lossless phase
  line with VF 1.0, and 1 λ height. Confidence is `reference_scaled`; method
  `eggbeater.cebik_published_reference`; source ID
  `cebik.turnstile.qex_2002`; assumptions
  `estimator.assumption.eggbeater_turnstile_published` and
  `estimator.assumption.eggbeater_ideal_feed`; tolerance is ±2% of dipole
  length. This is a horizontal omni model reference, not an AR claim.
- **Other turnstile frequencies:** derive starting dimensions from Cebik
  electrical fractions: dipole length `0.4775 λ`, 70 Ω lossless phase line at
  `0.25 λ` electrical with VF 1.0, height `λ` (or the user-supplied base
  height when positive), and crossing separation `0.005 λ` with a floor above
  the conductor diameter (`2 × radius + 1 mm`) so a preserved thick wire
  cannot short the crossing. Confidence is `heuristic`; method
  `eggbeater.turnstile_heuristic`; source ID `cebik.turnstile.qex_2002`;
  assumptions `estimator.assumption.eggbeater_turnstile_heuristic` and
  `estimator.assumption.eggbeater_ideal_feed`; warnings add
  `estimator.warning.eggbeater_no_exact_anchor`; tolerance is ±5% of dipole
  length. No published 2 m/70 cm turnstile cut table is claimed.

Both variants declare `estimator.warning.eggbeater_ideal_harness` because the
proprietary M2 balun/phasing harness and matching sections are modeled as an
ideal 90° feed (or lossless phase line). Source details and matched-condition
solver QA are in [`spikes/eggbeater-geometry.md`](spikes/eggbeater-geometry.md)
and [`CW0_REFERENCE_DOSSIER.md`](CW0_REFERENCE_DOSSIER.md).

### Cobweb electrical model and feed

The published G3TXQ table is the physical construction authority: five nested
square dipoles, each open at the left center and fed at the right center. The
estimator creates one scaled band at the requested frequency; the catalog
preset carries all five rows.

The solver applies `electrical_length_scale = 1.04` to the square side and tip
path. This is a documented calibration to the published 20 m SWR minimum for
the stated PVC-insulated wire, not a claim about a bare conductor. The 1:4
Guanella balun is stored as the impedance ratio `0.25` (the solver divides the
antenna impedance by it) and is displayed as `1:4`. The common harness is kept
for construction/display only; each numerical run uses one active band with its
six element wires, and **Analyze Bands** runs every selected band separately.
The 20 m ARRL/MFJ gain comparison is not a pass/fail target because its model
conditions differ.

### Loop feed transformer

A resonant full-wave loop normally presents 100–150 Ω. New designs start with an
ideal 2:1 feed transformer, stored in `LoopParameters.transformer_ratio` and
applied by `SimulationSpec.feed_transformer_ratio`. The ratio does not change
the NEC geometry. It is editable because a 150 Ω loop leaves about 75 Ω after a
2:1, so some installations use 1:1 with a tuner or a matching network instead.
The estimator warning, family optimizer, element optimizer, reports, and
construction sheet state the modeled ratio.

The transformer is ideal: balun loss, common-mode current, and balance are not
modeled. A full-wave loop is a balanced antenna, so a real installation still
needs a current balun or choke.

### Biquad feed transformer

New biquad and double-biquad designs start with an ideal 4:1 feed transformer,
stored in `BiquadParameters.transformer_ratio` and applied by
`SimulationSpec.feed_transformer_ratio`. The ratio does not change the NEC
geometry. It is editable because 4:1 is a practical starting point for the
roughly 200 Ω feedpoint of the modeled double biquad, not an independently
published impedance value; set 1.0 to see the raw antenna impedance, or use the
project matching network for a different match. The single biquad has a lower
feedpoint resistance, and the ratio can be optimized or changed explicitly.

The transformer is ideal: balun loss, common-mode current, balance, and power
handling are not modeled. The biquad remains an experimental family; the
starting ratio is a convenience, not a validated design claim.

### Quad beam feed transformer

New quad beams start with an ideal feed transformer: 4:1 for the two-element
beam and 2:1 for the three-element beam, stored in
`QuadBeamParameters.transformer_ratio` and applied by
`SimulationSpec.feed_transformer_ratio`. The ratio does not change the NEC
geometry. It is editable because the driven-loop impedance depends on the loop
side, reflector/director spacing, height, and ground; set 1.0 to see the raw
antenna impedance, or use the project matching network for a different match.

With the starting quarter-wave side the beam is short and highly reactive at
the design frequency; tune the loop side to resonance before judging the
transformer. In the 14.1 MHz model, a resonant two-element beam is around
150 Ω and a three-element beam around 85 Ω, so the two variants do not share
one fixed ratio.

The transformer is ideal: balun loss, common-mode current, balance, and power
handling are not modeled. The quad beam remains an experimental family; the
starting ratio is a convenience, not a validated design claim.

### Quad beam starting estimate

The frequency-first estimator supports two- and three-element quad beams. It
uses the same documented heuristic as the editor: a quarter-wave driven-loop
side and fifth-wave reflector/director spacing at the requested frequency. The
estimate preserves the requested height, conductor radius, material, ground,
and azimuth, and starts with the family transformer ratio (4:1 for two
elements, 2:1 for three). The element count is a required dialog field.

The tolerance is 5% of the driven-loop side. Applying the estimate preserves
the current element count, reflector/director scales, transformer ratio, and
height when they differ from the generated defaults. At 144 MHz the starting
side is about 0.494 m and the spacing about 0.416 m.

This is a starting geometry, not a validated gain, front-to-back-ratio, or
feedpoint-impedance claim. The quarter-wave side is usually short and reactive
at the design frequency; tune it with the solver before judging the match.

### HexBeam starting estimate

The frequency-first estimator supports a single-band HexBeam. It scales the
published G3TXQ 20 m reference (218 in driver half, 412 in reflector total,
24 in tip gap, 130 in turning radius at 14.184 MHz) linearly to the requested
frequency, preserving the requested height, conductor radius, material, ground,
and azimuth. The tolerance is 2% of the driver half-length.

This creates one scaled band. The result carries a warning that the remaining
published bands must be added in the HexBeam editor; it does not invent a
frequency-first multi-band layout. Because the tip gap scales with frequency,
a conductor radius that would leave less than one diameter of clearance is
rejected by `HexbeamParameters` instead of being silently clamped. The
estimator does not claim validated gain, front-to-back ratio, impedance, feed
harness, or coupling between bands.

A general multi-band estimator is not provided. The G3TXQ rows are
band-specific and a single frequency-first input does not define which bands
are wanted or how each row should be re-optimized. The honest path is the
band-set preset. C7g adds a starting-set scaler in the editor: changing the
primary frequency uniformly scales the selected published rows only while the
target remains inside the primary band, with a reference-scaled warning and
nominal labels. That is not a new optimized design.

### J Pole and Slim Jim starting point

M0UKD's published calculator defines the J pole as 0.75 λ overall, split into a
0.5 λ radiator and a 0.25 λ matching stub. The Slim Jim keeps the same
quarter-wave stub, adds a small gap, and folds the half-wave radiator alongside
it. The estimator applies the project's 0.95 end-effect factor to both
sections. F. Judd, G2BCX, “Slim Jim - 2 metre aerial”, *Practical Wireless*,
1978, gives about 60 in overall for 2 m.

The 50 Ω feed position is a tuning starting point, not a validated impedance.
Ground, mast, and feed-line coupling are not modeled.


### Flower Pot half-wave starting point

The published VK2ZOI 2 m row is a 0.457 m top cut and a 0.447 m bottom cut at
about 146 MHz; the VK4PK 6 m row is 1.273 m and 1.245 m at 52.7 MHz. These are
physical coax lengths, not a velocity-factor calculation. Away from the two
published rows the estimator uses a `0.44λ` physical total split 50.5/49.5,
which reproduces both rows within about 1%.

The estimator sets `construction_shortening_factor = 0.88` and
`electrical_length_scale = 1.087` as two distinct parameters. The 0.88 value is
the published construction factor; the 1.087 value is the NEC calibration
selected by the FP1 spike and is applied by `to_antenna()` centered on the
junction/NEC equivalent source. Neither is a velocity factor, and the two are
never interchangeable. `base_height_m` is the physical feed at the bottom of
the choke; `choke_height_m` is construction-only: 45 mm at 146 MHz and 63 mm at
52.7 MHz, with a 45 mm starting value elsewhere. The lower cut starts at feed
plus choke. The estimate raises the feed height when necessary so the scaled
electrical lower tip stays above ground, and it warns that the cut list assumes
the published coax/PVC construction, that the choke is ideal, and that the
physical cuts remain the construction authority.

Confidence is reference-scaled within 1% of the two published frequencies and
heuristic elsewhere. The tolerance is 5% of the physical total length. The
estimate does not claim 50 Ω, gain, bandwidth, or a validated choke.

## Ground and fan constraints

The vertical, inverted-V, fan-dipole, and end-fed estimators keep the starting
geometry above the ground plane:

- A ground-mounted vertical is modeled 1 cm above the ground in the NEC deck.
- An inverted-V estimate widens the included angle, and raises the apex if
  needed, when the requested apex would put the ends below ground. The estimate
  carries `estimator.warning.inverted_v_angle_increased`.
- OCFD and horizontal Yagi/Moxon estimates raise a zero height to 0.01 m.
  Vertical Yagi/Moxon estimates require a height above half the longest
  element or rectangle width; the estimator rejects a lower height with a
  clear error instead of emitting invalid geometry.
- Fan-dipole elements use progressively narrower included angles so their wires
  do not overlap. The apex is raised if a longer element needs it, and the
  estimate carries `estimator.warning.fan_angle_increased` when adjusted. The
  design frequency is the lowest selected fan band. Element lengths are straight
  half-wave starting points; the V angle and coupling shift the final resonance,
  especially on the highest band. Use the Bands tab or the element optimizer to
  tune the final lengths.
- An end-fed end height outside the wire's vertical reach is clamped to the
  reachable range and the estimate carries
  `estimator.warning.endfed_end_height_clamped`.

## End-fed starting point

The ARRL End-Fed Half-Wave Antenna Kit publishes 66 ft for 40 m, 33 ft for
20 m, and 16 ft for 10 m, with a 49:1 transformer and a counterpoise
connection. PA9X documents the `0.05λ` counterpoise rule of thumb. The
estimator matches those wire lengths within 5%.

The transformer is applied as an ideal feed-point impedance transformation for
the reported impedance and SWR; it is not a physical unun model. The
counterpoise is geometry, not an ideal ground. Height, ground, feed-line
routing, and the common-mode choke are not modeled, so verify the final
installation with simulation or measurement.

The EFHW model uses a **fixed feed section** at the start of the same physical
wire (0.5 m by default, three segments) so the NEC delta-gap source does not
depend on the radiator segmentation. When no real counterpoise is enabled, a
short **installation return** (0.10 m by default) is modeled as a proxy for the
unavoidable coax/mast/earth path; it is not a physical radial. These are
modeling boundary conditions, not extra construction dimensions. The proxy
terminates at the ground plane; for a ground-level feed it is a 0.10 m wire on
the ground plane. The proxy is excluded from the drawn geometry, wire schedule,
and bill of materials. The EFHW editor can run a segmentation convergence check
over 10, 21, and 51 radiator segments. For the shortened presets the verdict
uses **R and X only** (absolute R spread up to 1 Ω and X spread up to 10 Ω)
because the absolute SWR depends on the unmodeled transformer/core/installation
details; SWR is shown as informational. The 80-10 preset is impedance-converged
with the current model; the 40-20-10 preset remains R/X-sensitive. Use the model
for trends and verify SWR with a VNA.

The shortened loaded EFHW presets (80-10 m and 40-20-10 m) have no
frequency-first estimator. A loading coil changes the electrical length
nonlinearly: the 80-10 m reference uses 20.35 m + 110 µH + 2.39 m, and the
40-20-10 m reference uses 10.01 m + 23 µH + 1.85 m. The loading coil is modeled
at a fixed node: the radiator is partitioned at the published coil offset, and
the coil section keeps three segments so segmentation changes do not move the
coil. The 100 pF capacitor is an ideal primary shunt; the 0.198 µH leakage is
an editable starting estimate from Squash Practice's measured 49:1
transformer, not this exact build. An optional measured 49:1 loss table is
available from Squash Practice/AF7NX (0.43/0.33/0.30/0.32 dB at the 80/40/20/10 m
band centers, log-frequency interpolation between 3.75 and 28.5 MHz, clamped
outside); it is a reference build, not a universal loss model. Capacitor ESR,
winding capacitance and ground are not modeled. An optional feedpoint
common-mode choke accepts measured series R/X at one frequency and models it as
a NEC series load on the coax shield; it is not a shack-end choke or a
shield-transfer-impedance model. An optional design-specific L/Pi/T network can
replace the fixed internal unit when the published match is not adequate; a
project network still takes precedence. Automatic synthesis supports L, Pi, and
T networks with a visible design Q. An
optional inverted-L bend is
available: the vertical section is measured from the feed, and the horizontal
run is the remaining wire length. The G0KYA starting installation is about 8 m
vertical and 15 m horizontal, but the bend is modeled as a sharp 90° corner and
has not been independently validated. The default installation is horizontal
at 10 m; change the feed and end heights for a sloper, or enable the bend for
an inverted-L installation. Start from the published preset and edit the coil
and wire values; scaling those dimensions to another frequency is a heuristic,
not a published rule.

## Loop polygon correction

A closed thin-wire polygon resonates at a slightly longer conductor than the
ideal `1.0λ` circular loop. AntennaDesk applies

```text
C = λ × (1.02895 + 0.05028 / N + 0.09665 / N²)
```

where `N` is the number of sides. The coefficients are an application preset
calibrated with NEC-2 using the AntennaDesk loop model in free space for
`N = 3..32`; the residual in that calibration set is below `0.001λ`. This is
not a universal loop formula. Height above ground, ground model, wire diameter,
insulation, and nearby objects shift resonance, so the result remains a
starting point.

The loop estimator is orientation-agnostic. Applying a frequency estimate keeps
the loop editor's current `vertical` or `horizontal` orientation and only
changes the starting circumference, side count, and height intent.

At resonance a full-wave loop normally presents roughly `100-150 Ω` at the
feed point. Changing only its circumference cannot bring that to `50 Ω`; use a
`2:1` balun or the Matching Network dialog for a `50 Ω` system.

## Families without an estimator

The inverted-L, magnetic-loop, half-square, and bobtail-curtain templates have
no frequency-first estimator. They are generated from explicit geometry, and
the UI disables **Estimate Dimensions...** for them. The magnetic loop also
requires a user-supplied tuning capacitance; its default is a starting point,
not a calculated resonance value.

## Beverage starting dimensions

The Beverage editor's **Load one-wavelength starting length** action sets the
horizontal wire to `λ = c / f` at the current frequency. The height, azimuth,
radius, termination resistance, and feed transformer ratio are preserved from
the current editor values; the default termination is 500 Ω and the default
transformer is 9:1.

A Beverage is a traveling-wave receiving antenna. Its feedpoint impedance is
typically a few hundred ohms, so the 500 Ω termination is a far-end load, not a
50 Ω feedpoint match. The model applies an ideal feed transformer and reports
SWR on the transformed side. A 9:1 ratio is a practical starting assumption for
a 50 Ω system; it is not an independently published value. Tune the ratio with
the optimizer or a measurement. The feed and termination are short vertical
stubs to ground, not a complete ground system.

Confidence is **heuristic**. The gain is low and the pattern, termination
efficiency, ground, transformer loss, and feed line are not independently
validated. The starting action is a convenience, not a design claim.

## Biquad starting dimensions

The biquad editor's **Load quarter-wave starting dimensions** action uses:

- loop side = `0.25λ × 0.95` (the same practical quarter-wave factor as the
  other families);
- reflector spacing = half the loop side, i.e. `0.125λ × 0.95`;
- base height from the current editor value.

Confidence is **heuristic**. There is no independent numerical reference for
this generated geometry, so no gain, feedpoint-impedance, or bandwidth
tolerance is claimed. The biquad is classified experimental in
`evidence.py`; the starting action is a convenience, not a validated design.

## Half-square and bobtail-curtain starting dimensions

The **Load Cebik 7.15 MHz reference** button in the shared array editor scales
the published free-space dimensions by frequency:

- Half square: `62.4 ft` horizontal by `39 ft` vertical at `7.15 MHz`.
- Bobtail curtain: `125 ft` horizontal by `38 ft` vertical at `7.15 MHz`.

The half square is fed at a top corner and the bobtail at the top junction of
the center vertical. Cebik's Table 1 reports about `4.6 dBi` and `65 Ω` for the
half square and about `6.3 dBi` and `40 Ω` at the center/top junction for the
bobtail. Those values are not AntennaDesk validation targets: the model uses
the published starting geometry only, and ground, support height, feed line,
and matching remain installation-specific. The generic **Optimize...** action
can sweep the overall horizontal span, but it does not optimize the vertical
height or the feed offset.

## Radial-system presets

The vertical and loaded-vertical editors offer UI-only radial starting points.
They are not persisted; only the numeric base height, radial count, radial
length, and radial angle are saved with the design. Selecting a preset and then
editing a numeric radial field switches the selector to **Custom / measured**.

| Preset | Base/radial plane | Radial count | Radial length | Status |
|---|---|---|---|---|
| Ground radials | 0.25 m | 16 | `0.25λ` | Empirical quarter-wave starting length |
| Elevated radials | 2.0 m | 4 | `0.25λ` | Application starting point; height is installation-specific |
| Ground screen | 0.25 m | 32 | `0.10λ` | Dense radial approximation, not a bonded mesh |

The quarter-wave radial is the ARRL practical starting rule already used by the
vertical estimator. The elevated-plane height and the compact screen length are
application starting points, not published universal rules. The screen is a
dense radial field; it does not model a bonded wire mesh, a buried conductor,
or a solid ground plane. Verify radial count, length, height, and soil with a
sensitivity sweep and a feedpoint measurement. Confidence: heuristic. Tolerance:
not applicable to these presets.

## Loaded vertical preset

The loaded vertical / mobile whip catalog preset is not a frequency-first
estimator. It supplies a 2.0 m radiator, a 0.25 m base height, four 1.0 m
radials, and a 10 µH series coil at 1.0 m as application starting points. The
coil is an ideal series load with zero capacitance; its resistance is a
user-supplied loss estimate. Tune the height, coil position, and inductance with
the solver. The radial plane is a simplified counterpoise, not a vehicle body,
and no independent numerical reference is claimed for a mobile installation.

## Trap dipole starting dimensions

The trap dipole template is not a frequency-first estimator and is not eligible
for **Estimate Dimensions...**. The **Set starting dimensions from bands**
button inside its editor is an application helper:

- center section = half-wave factor at the high band;
- total length = half-wave factor at the low band;
- each outer section = `(total - center) / 2`;
- trap frequency = high band frequency;
- trap capacitance = `1 / ((2 * pi * f_trap)^2 * L)` for the entered
  inductance.

The helper ignores the loading effect of the traps on the low band, so the
calculated total is usually too long. Treat it as a starting point and tune the
length, trap position, inductance, and trap frequency with the solver. There is
no independent numerical reference for this trap-dipole configuration.

## Sloper, random wire, and doublet presets

These catalog presets are not frequency-first estimators:

- **Sloper** uses the end-fed half-wave factor for its wire length, a 10 m feed
  height, a 49:1 transformer, and a 0.05λ counterpoise. The end height is
  selected so the slope fits inside the wire. Tune the length, slope, and
  matching with the solver.
- **Random wire** uses a 17 m non-resonant wire, a 9:1 transformer, and a 0.05λ
  counterpoise. The length is an application starting point, not a resonance
  calculation.
- **Doublet** starts with a half-wave dipole and a 450 Ω, 10 m open-wire line.
  The feed line is project-level post-processing; the tuner is not modeled as a
  matching network. Tune the dipole length and line for the bands you use.

No independent numerical reference is claimed for these presets.

## Zepp preset

The Zepp preset follows the classic 3/4-wave end-fed topology: a 0.5 λ
radiator connects to the top of one conductor of a 0.25 λ parallel-wire stub.
The second conductor is open at the antenna end; a short base connector joins
both conductors, and the feed point is its midpoint. The stub is real geometry,
so its current and radiation are part of the result.

The parallel-wire characteristic impedance is estimated with

```text
Z0 = 276 log10(D / r)
```

where `D` is the center-to-center spacing and `r` is the conductor radius. The
default 0.05 m spacing with a 1 mm radius is about 469 Ω. The formula ignores
insulation, nearby conductors, and the finite stub length, so it is a geometric
starting value.

The 1:1 common-mode choke at the transmitter end is a construction requirement,
not a solver element. NEC-2 has no ferrite or common-mode choke model. The coax,
common-mode current, and installation effects are not modeled. Use odd
harmonics of the design frequency for analysis; even harmonics have severe
current imbalance in the stub. Tune the radiator and stub for the installed
height, ground, and hardware.

## G5RV preset

The G5RV preset is not a frequency-first estimator. It uses the published
102 ft dipole with a 29 ft 300 Ω or 34 ft 450 Ω matching section. The line is
modeled as a lossless geometry `TL` two-port. The published dimensions come from
Carr, *Practical Antenna Handbook* (via the Wikipedia G5RV article). The line
velocity factor is installation-specific; the default `1.0` treats the published
length as the electrical length. No independent numerical reference is claimed
for the complete lossless model or for a specific installation.

## T2FD preset

The T2FD uses a **reference-backed broadband starting estimate**, not a
resonance estimate. **Estimate Dimensions...** requires both the lowest and
highest design frequencies; it preserves the current termination resistance and
transformer ratio. The editor's starting-dimension helper uses the same
"wide-long" construction rule documented by L. B. Cebik, W4RNL:

- span (each parallel conductor): `300 / F(MHz)` feet;
- conductor spacing: `10 / F(MHz)` feet.

For the default 3.5 MHz lower band edge, that is a 26.13 m span and 0.87 m
spacing. The 800 Ω non-inductive termination and 16:1 feed transformer follow
the commercial B&W AC3-30 3-30 MHz design described in the Wikipedia T2FD
article (90 ft span, 18 in spacing, 800 Ω resistor, 16:1 balun). Other published
T2FDs use 390-480 Ω terminations with a 4:1 balun to 75 Ω; both values remain
editable.

The model places the resistor at the midpoint of the non-driven conductor and
the feed at the midpoint of the driven conductor. The resistor is a series
`LD 0` load. The transformer is an ideal post-processing two-port: it divides the
antenna impedance by the selected ratio for the transmitter-side SWR and
realized-gain calculations, but it is not part of the NEC geometry.

Assumptions and limitations:

- The resistor is ideal and has no temperature rise or power rating.
- The transformer and balun are ideal; balun loss, leakage, and common-mode
  current are not modeled.
- The model supports horizontal and vertical flat installations. The
  "tilted" installation is not modeled; the name is retained for the family.
- The antenna is non-resonant, so no resonance tolerance is claimed. The span
  and spacing are construction starting points, not verified cut lengths.
- A significant part of the applied power is dissipated in the termination,
  especially near the lower band edge. Realized gain and efficiency show this
  loss.
- Above roughly 1.25 wavelengths the main lobe moves away from broadside; the
  pattern view shows the resulting high-angle lobes.
- There is no independent numerical reference for the complete ideal-resistor,
  ideal-transformer model or for a specific installation.

## Yagi scope

The frequency-only estimator supports **2 to 32 elements** using the first
elements of the published DL6WU 32-element reference (Cebik, derived from the
RSGB VHF/UHF DX Book). Shorter Yagis use the DL6WU trimming principle: keep the
reflector, driven element, and the first directors. The driven element is
always index 1. The estimate itself is a straight driven element; applying it
in the UI preserves the current folded-driven option, spacing, and transformer
ratio. A folded driven element starts with an ideal 4:1 transformer; use 1.0
with a beta/hairpin match.

The DL6WU reference dimensions assume 4 mm elements at 432 MHz. Element
diameter correction and boom-mounting correction are not applied; this is a
starting design for NEC refinement. The existing Yagi editor and optimizer
remain the path for other published designs or diameter corrections.

The estimator carries the requested `polarization` into the generated
parameters. Both polarizations keep the boom horizontal. Vertical geometry
uses `height_m` as the boom centerline and fails when the longest element would
reach the ground, so the user must raise the boom before applying the estimate.
The Moxon estimator applies the same rule with `height_m - width_m / 2`.

The Moxon estimate is reference-scaled only inside the 20 m amateur band
(14.0–14.35 MHz); the 14.17 MHz dimensions remain exact. Outside that band it
is a labelled heuristic extrapolation: the tolerance is
`max(5% width, gap)`, a high-frequency warning states that the wire radius is
not scaled and that the gap may be comparable to the conductor diameter, and
the 28.5 MHz editor default is heuristic. The scaled gap must clear two
conductor diameters; otherwise the estimate is explicitly unsupported rather
than returning an unbuildable tip gap. No high-frequency published reference is
implied.

### High-frequency optimizer contract

Estimator outputs feed the family optimizers, so the starting dimensions must
also anchor a bounded search. Search bounds are derived from the current
geometry and frequency; there are no fixed metre floors that can exclude a
valid VHF/UHF design. The regression matrix covers 1.8, 3.5, 7, 14, 28, 50,
144, 435, 1296, 2400, and 5800 MHz across every supported optimizer family. It
asserts that every initial value is inside its bounds, every span is
non-degenerate, rebuilding the initial vector reproduces the design, and the
geometry validator accepts the starting parameters.

The Moxon construction envelope is:

- `0.004 λ ≤ gap ≤ 0.10 λ`;
- `0.03 ≤ gap/depth ≤ 0.40`;
- `0.01 ≤ gap/width ≤ 0.15`;
- `1.5 ≤ width/depth ≤ 4.5`;
- tip/depth and tip-sum/depth inside the documented limits;
- gap greater than four conductor radii (two conductor diameters).

A 2.4 GHz scaled reference is a construction-valid starting point only with a
thin enough conductor. The old `0.67 λ` gap failure mode is rejected by the
descriptor and by the geometry validator. The optimizer's default Moxon
objective is target impedance, not maximum gain.

Before a solver run, a shared model-quality policy checks segment length against
the wire radius. A short wire may use fewer segments when the resulting segment
is still at most `0.1 λ`. If that is not possible and the solver supports the
extended thin-wire kernel, the kernel is selected automatically. A
segment/radius ratio below 2 is always blocking; a wire at least `0.01 λ` long
with segments shorter than `1e-3 λ` is also blocking. Tiny feed gaps,
loading-coil sections, and return stubs keep their structural segmentation. The
optimizer treats these as infeasible candidates with
`optimize.constraint.model_quality`.

A design-frequency change follows ADR-0043. While the managed geometry is
pristine, the Moxon regenerates its scaled 20 m reference and the Yagi scales
its element positions and lengths by the wavelength ratio. After a manual edit,
add/remove, loaded project, or optimizer result, the geometry is preserved and
the form shows a stale warning; the explicit Moxon reference button, Yagi NBS
preset, or **Estimate Dimensions...** rebuilds it. The Moxon form warns when the
rectangle width is outside the gross `0.15–0.60 λ` guard. A Yagi outside the
gross `0.20–0.80 λ` element guard is rejected by the optimizer with
`optimize.unavailable.frequency_mismatch`; the editor's narrower
`0.35–0.65 λ` warning remains advisory. The guards compare the starting design
with its frequency; they are not performance criteria.

To rebuild a high-frequency Moxon or Yagi that is rejected or marked
experimental, use the explicit starting-dimension action at the intended design
frequency, reduce the wire radius until the gap clears two conductor diameters,
and verify the result with simulation or measurement. A frequency change never
silently rescales tuned geometry. These are model-quality and invariant checks;
they do not promote the estimate's confidence or establish measured accuracy.

### Dual-polarization Yagi scope (implemented, DP2)

There is no frequency-first estimator for the crossed Yagi. DP2 starts from a
base `YagiParameters` and copies it twice with the accepted longitudinal spacing
(default 0.025 λ, minimum 0.01 λ). That spacing is a construction default from
the DP1 spike, not an optimized or validated CP design. Do not predict axial
ratio, CP gain, isolation, or a CP system SWR from the frequency-only Yagi
estimator; use NEC and keep the evidence at C. DP2 allows straight driven
elements only; folded, beta/hairpin, gamma, per-port transformer, terminated
port, hybrid, and per-port matching are out. See ADR-0060 and
`spikes/dp1-crossed-yagi-spike.md`.

## Source policy

Each estimator declares source identifiers. Add a source only when the formula
or published design is traceable. If no source exists, the estimator is
`heuristic` and must say so.

Reference sources currently used:

- ARRL Antenna Book: dipole end-effect, resonant loop, and vertical length
  factors (quarter-wave, half-wave, five-eighth-wave).
- ARRL, “Wire Antennas for the Beginner”: 120° inverted-V total length
  `465.6/f` feet.
- ON4UN, *Low-Band DXing*, Ch. 10: resonant delta-loop circumference of
  approximately 1.05–1.06 λ.
- NBS TN-688: five-element Yagi preset in the editor.
- W. Overbeck, K6YNB/N6NB, “The VHF Quagi” (QST April 1977) and “The Long-Boom
  Quagi” (QST February 1978): N6NB measured-gain reference.
- L. B. Cebik, W4RNL, “Quagi and Yagi on 2 Meters” (2001): published 2 m
  WB4WEN 7/8-element and ARRL Handbook 7-element geometry and modeled trends.
- ARRL Antenna Book, 18th ed., Table 19: 432 MHz 15-element Quagi dimensions.
- L. B. Cebik, W4RNL, “Some Notes on Two-Element Horizontal Phased Arrays”
  Parts 3/4 (2002) and “The HB9CV Phased Array and Gain Comparisons”: ZL
  Special and HB9CV reference geometry and model limits.
- M. Steyer, DK7ZB, “HB9CV-Antennen für 2 m, 6 m und 10 m,” *Funkamateur*
  12/97, pp. 1446–1447: 2 m/6 m/10 m construction tables.
- G. Breed, K9AY, “The K9AY Terminated Loop—A Compact, Directional Receiving
  Antenna,” *QST* 81(9), September 1997: K9AY geometry, 9:1 transformer, and
  390/560/470 Ω termination; AY Technologies K9AY construction/FAQ.
- E. W. Cunningham, K6SE, “Flags, Pennants, and Other Ground-Independent Low
  Band Receiving Antennas,” *QST* July 2000, as reproduced by WA1ION: Flag and
  Pennant geometry, 16:1 transformer, and ~900 Ω termination.
- L. I3RKE/AC2OG, “Antenna verticale bi-banda (20/40m) trappolata”, ARI
  Vittorio Veneto (2020): 5.1 + 2.0 m sections, 10.3 µH / 12 pF trap, and
  2 × 5.1 m + 2 × 10.4 m elevated radials.
- I. Grigorov, RK3ZK, “Multirange Trap Antennas: history and fundamentals”,
  *Antentop* #006 (2004), Figure 5 / 4B-W3DZZ after K2GU/ARRL Handbook 1970:
  5.1 + 3.2 m sections, 5.1 µH / 25 pF trap, 4 × 10.5 m 45° counterpoises,
  and MMANA R/X trend tables.
- DL6WU/Cebik: 2–32 element trimming Yagi starting design.
- L. B. Cebik, W4RNL, “The Moxon Rectangle: A Review”, Table 1: 20 m wire Moxon.
- Carr, *Practical Antenna Handbook* (via the Wikipedia G5RV article): 102 ft
  G5RV dipole and 29 ft 300 Ω / 34 ft 450 Ω matching sections.
- L. B. Cebik, W4RNL, "Modeling the T2FD": wide-long span and spacing rule for
  the T2FD. The Wikipedia T2FD article and the B&W AC3-30 product review
  document the 800 Ω termination and 16:1 commercial transformer.
- Application preset: Ringo proportions, the loop polygon correction, the
  end-fed transformer/counterpoise starting point, the loaded-vertical mobile
  preset, the trap-dipole starting dimensions, the quad-beam quarter-wave
  side/fifth-wave spacing heuristic, and the sloper, random-wire, and doublet
  presets. They are not universal formulas.

## Tests

- Formula and unit tests for every estimator.
- A parameterized NEC smoke test that estimates every supported family and
  confirms the resulting model solves and returns finite impedance.
- NEC-2 resonance checks for the loop polygon preset and the Ringo near-match
  estimate.
- Registry coverage for every current `ANTENNA_TYPE_*`.
- Explicit unsupported result for custom geometry and non-reference Yagi
  element counts.
- Reference-scaling tests for Yagi and Moxon.
- A frequency/family matrix from 1.8 to 5800 MHz covering every supported
  optimizer family, with bound, rebuild, and geometry invariants.
- A 2.4 GHz Moxon regression that rejects the old `0.67 λ` gap without a
  performance reference.
- NEC2C completion checks for high-frequency Moxon, Yagi, quad beam, biquad,
  discone, dipole, and vertical designs.
- Quad beam element-count preload, heuristic geometry, and apply-preservation
  tests.
- Quagi estimator reference scaling, out-of-range warning, domain geometry,
  schema round-trip, and real `nec2c` SWR/F/B/measured-gain QA.
- Terminated-loop estimator reference anchors, language-variant propagation,
  out-of-range heuristic warning, and real `nec2c` K9AY/Flag/Pennant RDF and
  termination-sweep QA.
- Trapped-vertical estimator exact anchors, 2–4 band heuristics, band selector,
  source/assumption/warning declarations, and real `nec2c` two/four-band QA.
- Eggbeater/turnstile estimator variant selection, exact M2 70 cm and Cebik
  50.5 MHz anchors, derived 2 m heuristic, out-of-range scaling, thick-wire
  crossing-floor guard, source/assumption/warning declarations, dialog
  preload/switch tests, and real `nec2c` 70 cm/2 m/turnstile QA.
- UI tests for estimate, invalidation, and apply.
- Snapshot tests for estimator outputs.

## Definition of Done for a new estimator

1. Add the intent fields it needs.
2. Register the estimator by antenna type.
3. Document the formula, source, assumptions, tolerance, and limitations.
4. Return a valid `AntennaDesignParameters` and `DimensionEstimate`.
5. Add domain, application, UI, and registry tests.
6. Make the current-template **Estimate Dimensions** dialog recognize the new
   template without adding a free family selector.
7. Update the user guide and changelog.

## Planned post-freeze estimators

The registered post-freeze catalog wave (CW1–CW6, with the CW0 reference
dossier) has shipped estimators for Cobweb (CW1), Quagi (CW2), the phased
2-element beam (CW3), the K9AY/Flag/Pennant terminated receiving loops (CW4),
the generic trapped multiband vertical (CW5), and the eggbeater/turnstile
family (CW6). The proposed estimator sources, scaling rules, assumptions, and
tolerances remain recorded in
[`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md#post-freeze-catalog-wave-cw0-cw6-registered-2026-12-11);
the shipped formulas are the sections above. Add a row here only when an
estimator lands; do not treat planned values as shipped formulas.

## Current limitations

- Height and ground are not solved analytically; use simulation refinement.
- Custom geometry has no frequency-only estimator.
- Yagi supports the DL6WU 2–32 element trimming reference; element-diameter
  and boom-mounting corrections are not applied.
- Moxon and Ringo are scaled presets, not universal synthesis.
- Quad beam dimensions are starting heuristics; gain, front-to-back ratio, and
  feedpoint impedance are not independently validated.
- Quagi reference scaling keeps the published conductor radii and is validated
  only at the published 2 m and 70 cm anchors; gamma/Tee match, balun, boom
  coupling, insulation, and absolute impedance are not modeled.
- Terminated receiving-loop presets keep published broadband dimensions; the
  K9AY base is modeled about 1 ft above ground for the ground-return stub, the
  finite-ground GN 0 approximation differs from EZNEC/QST Sommerfeld for null
  elevation/depth, and transformer, choke, relay, preamplifier, absolute gain,
  and field null depths are not modeled.
- Trapped multiband vertical anchors keep published geometry and exact L/C;
  traps are ideal without Q/loss, commercial base matching is absent, and the
  unstated source ground/base/radial conditions produce documented model deltas
  rather than universal R/X or gain accuracy.
- Eggbeater 70 cm/2 m anchors are published geometry only; the M2 balun/
  phasing harness, hub plate, and radial azimuth are unpublished and modeled
  as an ideal 90° feed with an explicit 22.5° radial assumption. The EB-144
  loop cut length is derived from the 28 in width, and turnstile models use a
  lossless 70 Ω quarter-wave line and chosen ground constants; no absolute
  gain, AR, harness-loss, or satellite-link claim is made for derived or
  heuristic cases.
- End-fed matching, counterpoise, and feed-line effects are installation
  specific.
- Loaded-vertical coil values are starting points; a mobile vehicle body is not
  modeled.
- OCFD dimensions and the 4:1 transformer are starting points. The actual
  feed-point impedance depends on height, ground, and feed offset; the balun is
  an ideal impedance transformation with no loss or common-mode model.
- Trap-dipole dimensions are starting points; trap loading, component losses,
  and installation effects are not solved analytically.
- T2FD span, spacing, termination, and transformer are starting points; the
  resistor and transformer are ideal, and the tilted installation is not
  modeled. The estimator is a broadband sizing rule, not a resonance claim.
- Sloper, random-wire, and doublet presets are application starting points; the
  doublet tuner is not modeled as a matching network.
- The G5RV uses a lossless geometry line and a user-supplied velocity factor;
  the transmitter coax and tuner are separate.
- Estimator provenance is shown in the dialog and persisted as optional design
  metadata. Editing the design clears it.
