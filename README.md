# AntennaDesk

[![Tests](https://img.shields.io/github/actions/workflow/status/fsclavo/antenna-desk/ci.yml?branch=main&label=tests)](https://github.com/fsclavo/antenna-desk/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/fsclavo/antenna-desk?label=release&sort=semver)](https://github.com/fsclavo/antenna-desk/releases/latest)

**Developed by Fernando Sclavo (LU2EFI).**

Desktop application for designing, simulating, and building antennas for
amateur radio. Local-first, Linux and Windows, powered by a NEC-2
electromagnetic engine.

**Status:** pre-1.0. Latest published release: `0.28.1` (2026-12-21, schema
86) with Windows CI UI batch hardening and the refreshed mutation survivor
gate (no product behavior, schema, solver, or numerical-reference change). It
follows `0.28.0` (2026-12-18, schema 86) with the experimental Yagi
gamma-match track (MoMWire-only full-wave option, bounded optimizer, canonical
scene/help/feed detail/reports, evidence B/C, no measured gamma reference) on
top of `0.27.0`'s UX82 collapsible geometry panel (chevron, restore bar, View
action and `Ctrl+Shift+G`, persisted visibility and height, and hidden-state
exports), and 0.26.0's complete CW4–CW6 post-freeze wave:
terminated receiving loops, trapped multiband vertical, and
eggbeater/turnstile, 0.25.0's CW3 phased two-element beam, 0.24.0's CW2
Quagi, and the quality gates QG1–QG3, report/units and screen-fit fixes UX83,
recovery hardening PF5, and evidence/convergence alignment EV1. The current
development schema is `86`; release status is tracked in
[`docs/STATUS.md`](docs/STATUS.md). The antenna catalog, estimators, simulation,
measurements, optimization, matching, and reporting flows are implemented.
Native AppImage, Debian, and Windows packages include `nec2c` and the optional
experimental MoMWire worker. `nec2c` remains the default. Signing is optional
and deferred for later releases. Center-fed
dipoles, folded dipoles, Cobwebs, trap dipoles, T2FDs, vertical and horizontal loops,
magnetic loops, custom wires, Yagis, Moxon, Quagis, ZL Special/HB9CV phased beams, K9AY/Flag/Pennant terminated receiving loops, generic trapped multiband verticals, eggbeaters/turnstiles, log-periodic arrays, fan dipoles,
inverted-Vs, inverted-Ls, OCFDs, end-fed wires, slopers, random wires, doublets,
J Poles, Slim Jims, Ringos, Flower Pots, half squares, bobtail curtains,
biquads, double biquads, Beverage receiving wires, loaded/linked dipoles,
verticals, and loaded verticals are supported.
Yagi and Moxon arrays support horizontal or vertical polarization with a
horizontal boom, plus optional folded driven elements and beta/hairpin
matching stubs. The log-periodic array uses a straight-element τ/σ geometry and
a transposed phase-line feed; its starting design is the published Cebik 10 m
reference. Projects use a versioned ZIP container with schema 86, per-entry
validation, deterministic writes, explicit supported-schema migrations, and no
gzip/plain-JSON reader. VNA CSV import
and measured/simulated comparison are available. A source-backed materials
reference covers wire, coax, ferrite, and insulators, and coax presets can
initialize the project feed line. Portable project bundles move a project and
its referenced images between machines as one ZIP file. Manual BOM costs and
totals can be stored with the project.

## Launch the GUI

The GUI uses `nec2c` for simulation. Build it once:

```bash
bash spikes/phase0/scripts/build_nec2c.sh
```

On Windows, build it with the MSYS2/UCRT64 script:

```bash
bash spikes/phase0/scripts/build_nec2c_windows.sh
```

Install the Python environment and launch the application:

```bash
uv sync
uv run python -m antennadesk
```

The application looks for `nec2c` in `NEC2C`, on `PATH`, and in
`spikes/phase0/build/`. If it is not found, use **Tools → Locate NEC2C...** to
select the executable.

AntennaDesk opens on the **Start an antenna project** page. Choose
**New Antenna...** to open the antenna catalog, **Open Project...** to load an
existing `.antennadesk` file, **Open example** for a dipole, Yagi, or vertical
starting project, or **Reference design library** for the source-backed
catalog. The recent-projects list shows file names only and remembers up to ten
files in the local settings. After a project exists, the template is shown
read-only in the design panel; use **Change...** next to it or **Design →
Change Template...** to replace the current design with another catalog
template.

## Installation and release

Native packages:

- Linux AppImage: `AntennaDesk-<version>-x86_64.AppImage`, built with
  `packaging/build_appimage.sh`.
- Debian/Ubuntu: `antennadesk_<version>_amd64.deb`, built with
  `packaging/build_deb.sh`.
- Windows installer:
  `AntennaDesk-<version>-windows-x86_64-setup.exe`, built with
  `packaging/build_windows.ps1` and NSIS.
- Windows portable: `AntennaDesk-<version>-windows-x86_64.zip`, built by the
  same script.

The Windows installer creates Start Menu and Desktop shortcuts and registers an
uninstaller in Add/Remove Programs. The portable zip remains available for
users who do not want a system installation.

All native packages include `nec2c`. Install from a wheel when you manage the
solver yourself:

```bash
python -m pip install dist/antennadesk-*.whl
```

See [Release checklist](docs/RELEASE.md) for build, smoke-test, checksum, and
optional signing steps.

## Documentation

Start with the [documentation index](docs/README.md). It lists the source of
truth for each topic, every ADR, and the archived plans.

- [Project status](docs/STATUS.md)
- [User guide](docs/USER_GUIDE.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Domain model](docs/DOMAIN_MODEL.md)
- [Solver adapter](docs/SOLVER_ADAPTER.md)
- [Validation plan](docs/VALIDATION_PLAN.md)
- [Evidence audit](docs/EVIDENCE_AUDIT.md)
- [Roadmap and antenna backlog](docs/ROADMAP.md)
- [Active execution backlog](docs/AUTONOMOUS_BACKLOG.md)
- [Release checklist](docs/RELEASE.md)
- [Historical archive](docs/archive/README.md)
- [Changelog](CHANGELOG.md)

## What exists today

- Frequency-first dimension estimates for the families with a documented
  estimator, with assumptions, confidence, and optional numerical refinement.
- A composed two-to-four-level stacked Yagi with schema 71, per-port
  impedance/power, front-elevation scene, reports, an optional splitter +
  phase-line feed specification with a co-simulated TL network,
  mismatch-corrected line loss, per-port network results, one shared mast/guy
  set, a beta/hairpin match or folded driven element at every driven element,
  optional ideal per-level transformers, matched branch loss, isolation-resistor
  series/parallel parasitics, a deterministic component-tolerance corner check,
  and a Wilkinson N-port
  divider mode with a reconstructed pattern, plus a bounded spacing/phase
  optimizer inside a user-set top-height envelope that rebuilds the feed spec
  for every candidate; no stacking gain is claimed.
- Project-level Undo/Redo and hover cursors on the result charts.
- Multi-file VNA CSV, `.s1p`, and port-selected `.s2p` import with locale-aware
  numbers, analyzer detection, drag-and-drop, and a manual column-mapping
  fallback.
- A segmentation convergence study that reports self-consistency across four
  segment densities, never a validated-accuracy claim.
- Decision metrics for 2:1 bandwidth, HPBW, front-to-back, sidelobes, takeoff,
  efficiency, gain, and descriptive circular-polarization values, with amateur
  band edges on the SWR chart.
- Atomic autosave to a recovery file while editing, with startup
  recover/discard and an opt-out in Preferences; the project file is never
  overwritten by the recovery copy.
- Antenna catalog with direct per-template editors and a main window with a
  design panel, a shape-aware construction sketch with a collision-aware
  dimension layout, front/plan orthographic views, detail insets, an isometric
  3D view, and results tabs.
- Live tuning preview for the primary dimension, with a coarse
  single-frequency solve and an explicit apply/full-run path.
- Optional Yagi mast conductor and 2–4 guy wires, modeled as ordinary wires and
  included in the sketch, wire schedule, BOM, and reports.
- Asynchronous simulation with cancellation, timeouts, and diagnostics.
- Multiband analysis with family defaults, per-band solver runs, a **Bands**
  results tab, and band-aware CSV/HTML/PDF summaries.
- Optional ideal OCFD feed transformer, defaulting to 4:1 for new designs, with
  raw-impedance and transformed SWR/realized-gain views.
- Impedance, SWR, frequency-sweep, and far-field pattern charts, including
  selectable azimuth/elevation cuts, polar lobe diagrams, and an isometric 3D
  radiation-pattern wireframe colored by gain with a dBi legend and a takeoff
  angle at the maximum-gain marker. Sweeps use 100
  points by default, and pattern resolution defaults to 5° and can be set to
  10°, 5°, 2°, or 1°.
- Save/open of versioned `.antennadesk` ZIP containers with multiple design
  variants, lazy run loading, design-only recovery, and a save-design-only
  action. The current development schema is `86`; gzip, plain JSON, and older
  schemas are rejected. The format and its limits are in
  [`docs/DOMAIN_MODEL.md`](docs/DOMAIN_MODEL.md#schema-policy).
- A/B variant comparison with metrics, SWR charts, and pattern overlays.
- VNA CSV import with measured impedance/SWR records and a measured/simulated
  SWR, R, X, or |Z| comparison tab, including resonance differences.
- Currents tab and resonance markers on impedance/SWR sweeps.
- Family-driven antenna optimization with one explicit descriptor per typed
  family, no generic fallback, and a joint deterministic differential-evolution
  plus local-search engine. Every geometry, feed, and family-load variable is
  searched together; topology remains a user choice. Supported families include
  dipoles, loops, verticals, inverted-V/L, J Pole, Ringo, Flower Pot, SCV, biquad,
  Beverage,
  loaded/linked dipole, OCFD, EndFed, fan/trap/T2FD, Yagi, and Moxon, plus
  the post-freeze Cobweb, Quagi, phased beam, terminated loop, trapped
  vertical, and eggbeater/turnstile families, with
  target impedance, minimum SWR, maximum gain, maximum front-to-back, maximum
  efficiency, maximum bandwidth, and weighted multi-objective scores.
- Balanced, thorough, and fast optimizer budgets with automatic extension,
  evaluation counting, deterministic seeds, ranked result tables, sensitivity
  reports, and Apply Best routed through an exhaustive editor adapter.
- **CSV export** of the ranked optimizer evaluation log, including metrics,
  errors, Pareto flags, and design variables.
- Optional **maximum turning radius** for every family and **maximum boom
  length** for Yagi/Moxon arrays. Candidates outside the mechanical limits are
  rejected and reported, and the limits are saved with the optimization
  summary.
- Band-aware and robust optimization modes, a descriptive Pareto front,
  deterministic post-run recommendations, and a compact run summary persisted
  with the design so the result can be audited without storing every
  evaluation.
- Optional **tapered Yagi element tips**: a shared tip length and smaller tip
  radius add two outer segments to every element. The model does not include a
  boom-mounting correction; use published or measured element lengths.
- Optional **wire sag** on horizontal wire dipoles: the straight span is
  replaced by a sampled parabolic path with the feed at the center segment, a
  sag dimension in the scene, and a conductor-length report. Other families
  remain straight until their sag model is added.
- First-class **Loaded / linked dipole** with symmetric series loading coils
  or open links that leave only the center section active. It includes a
  portable starting geometry, inline editing, reports, and a family optimizer;
  coil Q is derived from an explicit series resistance.
- First-class **Beverage** receiving wire with a one-wavelength starting
  length, optional resistive termination to ground, inline editor, reports, and
  a family optimizer. It is an experimental low-gain receiving model, not a
  validated pattern or gain reference.
- First-class **Biquad** and **Double biquad** presets with two or four stacked
  square loops, an optional wire reflector, quarter-wave starting dimensions,
  inline editing, reports, and a family optimizer. The geometry is an
  experimental starting point, not a validated gain or impedance claim.
- First-class typed **G5RV**, **ZS6BKW**, and **Zepp** presets with their own
  editors, matching-line geometry, reports, and family optimizers. The doublet
  remains a dipole plus a project-level feed line.
- Explicit optimizer unavailability for magnetic loops, random wires, arbitrary
  custom geometry, and imports.
- Custom straight-wire antennas with a coordinate editor, template-to-custom
  conversion, a parametric Yagi generator with an editable element table and
  NBS starting preset, Moxon, fan dipole, end-fed with optional counterpoise
  and transformer, J Pole, Slim Jim, Ringo, Flower Pot, inverted-V, inverted-L,
  off-center-fed dipole, and vertical generators, experimental ground radial
  generator, practical NEC-2 deck import, and basic MMANA-GAL `.maa` geometry
  import, plus series/parallel RLC loads, load markers, and report rows.
- Optional transmitter-side feed line with characteristic impedance, length,
  velocity factor, matched loss, and transformed impedance/SWR.
- Optional L/Pi/T matching networks at the feedpoint, with automatic L/Pi/T
  design from a load R/X and a visible design Q, optional component Q/loss,
  evaluation before the feed line, and a parallel-trap helper in the load
  editor.
- Vertical radial-system presets for ground radials, elevated radials, and a
  dense ground-screen approximation, with editable numeric fields.
- Top-loaded vertical geometry with a capacitive hat and loading coil, including
  report and scene dimensions.
- Half-square and bobtail-curtain self-contained vertical arrays with
  top-junction feeds, adjustable feed offset, geometry dimensions, reports, and
  construction sheets.
- Explicit EFHW labeling and published 40/20/10 m preset buttons for the
  end-fed template.
- Project-level balun/unun insertion-loss model with a frequency-dependent
  power-law fit and per-frequency reporting.
- Magnetic-loop generator with a top gap, ideal series tuning capacitor and
  ESR, conductor-loss simulation, and efficiency/SWR-bandwidth reporting.
- Printable/HTML construction sheet with type-aware dimensions, feed position,
  loads, and simulated result.
- CSV, PNG, SVG, PDF, and layered DXF export for results, patterns, and
  geometry, plus self-contained HTML/PDF reports.
- English and Spanish UI, plus adaptive metric and imperial presentation units
  with automatic or fixed policy.
- Immutable domain model for units, geometry, conductors, feed points, ground
  models, environments, wire dipoles, folded dipoles, and regular-polygon
  loops.
- Versioned ZIP project container with atomic saves, per-entry validation, and
  explicit schema migrations.
- A `nec2c` solver adapter with input generation, output parsing, SWR
  normalization, currents, power budget, and far-field patterns.
- Numerical validation against NEC-2 User's Guide examples and selected ARRL
  Antenna Book properties.
- Unit, integration, UI, and acceptance tests.

## Development

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest -m "fast and not slow"   # quick unit-test lane, about 8 s
uv run pytest                          # full suite
uv run --group cross-engine pytest tests/integration/simulation/test_necpp_cross_engine.py -q  # optional PyNEC check (Linux)
uv run pytest benchmarks --benchmark-only -p no:pytest-qt   # report-only performance benchmarks
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run mypy --config-file mypy_ui.ini
```

`mypy_ui.ini` is a permissive ratchet for the Qt layer: files without existing
errors are checked in CI, and the remaining UI files are removed from the
exclusion list as they are fixed. The UI tests run offscreen through
`pytest-qt`; no display is required.

To run the real solver integration tests, build `nec2c` and point `NEC2C` at
the executable:

```bash
bash spikes/phase0/scripts/build_nec2c.sh
NEC2C=spikes/phase0/build/nec2c uv run pytest tests/integration/simulation
```

To run the reference dipole through the production adapter:

```bash
uv run python scripts/run_reference_simulation.py \
  --nec2c spikes/phase0/build/nec2c
```

## Known limitations

Per-template limitations and evidence levels are single-sourced in
`domain/design/evidence.py` and published in
[EVIDENCE_AUDIT.md](docs/EVIDENCE_AUDIT.md). Modeling decisions are recorded in
[docs/ADR](docs/ADR/).

- All catalog families are implemented, but some remain experimental or
  heuristic. Folded dipoles still lack an independent impedance reference;
  loops have the ARRL quad-loop resistance check. The stacked-Yagi Wilkinson
  mode uses ideal divider components and is narrowband; per-level L/Pi/T
  matching networks and a bounded tolerance corner check are available, while
  broadband component-tolerance guarantees are not modeled. VNA CSV import and
  measurement comparison are implemented; live
  instrument control is not.
- Series and parallel RLC loads are supported on one wire segment. L/Pi/T
  matching networks are post-processed at the feedpoint, and the vertical
  generator supports a dense-wire radial-screen approximation. Transmission-line
  two-ports are supported, including the log-periodic transposed phase line and
  generic phase reversal; physical feed-line geometry and arbitrary radial
  screens are not modeled. The
  feed line is a uniform post-processing model; its loss is included in the
  transmitter-side realized gain and mismatch budget, but it does not change the
  antenna pattern or power gain.
- Optimization covers every first-class typed family through explicit
  descriptors and a joint hybrid search over geometry, feed, and family-load
  variables, including typed G5RV, ZS6BKW, Zepp, biquad, Beverage, and
  loaded/linked dipole presets. Magnetic loops, random wires, and
  custom/imported geometry are explicitly unavailable; the
  doublet is a dipole plus a project-level feed line. Band-aware and robust
  modes evaluate several operating points, the Pareto front is descriptive, and
  run summaries persist with the design. Synthesis remains a bounded starting
  point, not a global inverse solver.
- Far-field samples are NEC power gains. Directivity and realized gain are
  derived per frequency and stored with each result; the pattern charts can
  display power gain, directivity, or realized gain. See
  [ADR-0015](docs/ADR/0015-realized-gain-and-directivity.md). Relative
  permeability is not emitted to NEC. Conductor conductivity is emitted when
  `SimulationSpec.include_conductor_losses` is true.
- The end-fed feed transformer is an ideal impedance ratio, not a physical
  unun model. Its counterpoise is geometry, not an ideal ground plane.
- Native packages include `nec2c`. The initial release is unsigned; verify the
  published SHA-256 checksums. Optional GPG and Windows Authenticode signing
  hooks are available for later releases. The wheel/sdist remains available for
  users who manage the solver themselves.
- Simulation runs are stored in the project, including raw solver text. Project
  files are deterministic ZIP containers; the 64 MB limit applies to the
  container, with a warning above 32 MB. Saving also rejects a project whose
  entries would expand above 256 MB before writing, and loading verifies each
  entry's declared size, CRC32, and SHA-256 through a bounded stream. Use
  **Tools → Compact Simulation History** to keep only the latest run per
  variant; the save flow offers compaction and retry when a project exceeds a
  limit. High-resolution patterns and long sweeps multiply runtime and stored
  points.
- The segmentation policy is a documented heuristic; explicit counts are used
  for reference cases. The UI derives per-wire counts and aligns the feed wire
  to a segment center.
- Known diagnostic codes are localized in the UI; the raw solver detail remains
  available in English in the tooltip and raw-output tab.
- PySide6 is pinned below 6.12 because 6.12 triggered a shutdown refcount crash
  with pyqtgraph in this environment. 6.11.3 was evaluated in ADR-0025.

## Author

AntennaDesk is developed by Fernando Sclavo (LU2EFI), an amateur radio
operator. See [AUTHORS.md](AUTHORS.md) for attribution.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
