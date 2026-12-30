# Documentation index

AntennaDesk documentation is split by purpose. Use this page to find the source
of truth before adding another planning document.

## Source of truth

| Question | Document |
|---|---|
| What are we building, and in what product order? | [`ROADMAP.md`](ROADMAP.md) |
| What is the current status? | [`STATUS.md`](STATUS.md) |
| What are we working on now? | [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) |
| Is this antenna template validated? | [`EVIDENCE_AUDIT.md`](EVIDENCE_AUDIT.md), [`VALIDATION_PLAN.md`](VALIDATION_PLAN.md) |
| Why was a technical decision made? | [`ADR/`](ADR/); historical founding context in [`archive/founding-decisions.md`](archive/founding-decisions.md) |
| How is the system structured? | [`ARCHITECTURE.md`](ARCHITECTURE.md), [`DOMAIN_MODEL.md`](DOMAIN_MODEL.md) |
| How do I use the application? | [`USER_GUIDE.md`](USER_GUIDE.md) |
| How do I build and release it? | [`RELEASE.md`](RELEASE.md) |
| What are the required checks, timeouts, and coverage floors? | [`QUALITY_GATES.md`](QUALITY_GATES.md) |
| How do I track test durations and flaky tests? | [`TEST_LEDGER.md`](TEST_LEDGER.md) |
| How do I move a project and its images between machines? | [`PROJECT_BUNDLE.md`](PROJECT_BUNDLE.md) |
| How is the solver integrated? | [`SOLVER_ADAPTER.md`](SOLVER_ADAPTER.md) |
| How is the construction sketch generated? | [`GEOMETRY_PRESENTATION.md`](GEOMETRY_PRESENTATION.md) |
| How are lengths displayed in the UI and reports? | [`DISPLAY_UNITS_SPEC.md`](DISPLAY_UNITS_SPEC.md) |
| Where do the starting dimensions come from? | [`ANTENNA_DESIGN_ESTIMATORS.md`](ANTENNA_DESIGN_ESTIMATORS.md) |
| Where do material properties come from? | [`MATERIALS_REFERENCE.md`](MATERIALS_REFERENCE.md) |

## Planning

- [`STATUS.md`](STATUS.md) — current release, schema, track, and next action.
- [`ROADMAP.md`](ROADMAP.md) — product direction, milestones, product backlog,
  the ordered antenna expansion backlog, and the 1.0 trust/1.1 station/1.2 site
  tracks.
- [`AUTONOMOUS_BACKLOG.md`](AUTONOMOUS_BACKLOG.md) — the only active execution
  queue: dependencies, blockers, acceptance criteria, and the current test
  baseline.
- [`EVIDENCE_AUDIT.md`](EVIDENCE_AUDIT.md) — evidence level, promotion history,
  and remaining experimental templates.
- [`CW0_REFERENCE_DOSSIER.md`](CW0_REFERENCE_DOSSIER.md) — post-freeze
  family reference packages; Cobweb, Quagi, the CW3 phased beam, the CW4
  K9AY/Flag/Pennant loops, the CW5 generic trapped vertical, and the CW6
  eggbeater/turnstile family are accepted and implemented.
- [`CONVERGENCE_STUDY.md`](CONVERGENCE_STUDY.md) — segmentation-density ladder,
  self-consistency verdict thresholds, and CSV fields.
- [`TOOL_DIALOG_LAYOUT.md`](TOOL_DIALOG_LAYOUT.md) — measured registry for every
  tool dialog, its initial size, action row, and screen-fit guard.
- [`RESULT_METRICS.md`](RESULT_METRICS.md) — SWR bandwidth, pattern, and
  circular-polarization definitions used by the results card and reports.
- [`VALIDATION_PLAN.md`](VALIDATION_PLAN.md) — validation workflow and the
  generated evidence table.
- [`QUALITY_GATES.md`](QUALITY_GATES.md) — required CI checks, advisory jobs,
  timeouts, local gate, coverage floors, skip policy, and release preflight.
- [`TEST_LEDGER.md`](TEST_LEDGER.md) — duration and flaky-test ledger policy,
  JUnit XML workflow, and `scripts/test_ledger.py` reporting.
- [`../CHANGELOG.md`](../CHANGELOG.md) — released and unreleased behavior
  changes.

## Reviews

Completed architecture reviews are in
[`archive/reviews/ARCHITECTURE_REVIEW_2026-12-10.md`](archive/reviews/ARCHITECTURE_REVIEW_2026-12-10.md);
the AQ1–AQ10 quality track is closed.

## Engineering

- [`ARCHITECTURE.md`](ARCHITECTURE.md) — layer boundaries and data flow.
- [`DOMAIN_MODEL.md`](DOMAIN_MODEL.md) — canonical antenna, simulation, and
  project values.
- [`SOLVER_ADAPTER.md`](SOLVER_ADAPTER.md) — NEC process adapter contract.
- [`MOMWIRE_ADAPTER.md`](MOMWIRE_ADAPTER.md) — optional experimental MoMWire
  adapter, application preference, fixed `bs2`, and schema 77 metadata.
- [`GEOMETRY_PRESENTATION.md`](GEOMETRY_PRESENTATION.md) — sketch and dimension
  contract.
- [`DISPLAY_UNITS_SPEC.md`](DISPLAY_UNITS_SPEC.md) — adaptive length display
  units, formatting, form/table/drawing rules, and report/export policy.
- [`SMITH_CHART.md`](SMITH_CHART.md) — Smith-chart normalization, reference
  planes, measured overlay, and export contract.
- [`UI_HELP_STYLE.md`](UI_HELP_STYLE.md) — tooltip, What's This, and accessible
  help style rules.
- [`spikes/c3-log-periodic-spike.md`](spikes/c3-log-periodic-spike.md) —
  log-periodic transposed-feed validation against the published Cebik 10 m
  NEC-4 reference.
- [`spikes/c6-hexbeam-geometry.md`](spikes/c6-hexbeam-geometry.md) — HexBeam
  single-band frame reconstruction, source reconciliation, and C6 test matrix.
- [`spikes/dl7-ground-gn-spike.md`](spikes/dl7-ground-gn-spike.md) —
  exploratory NEC-2 radial-screen and cliff ground spike; decision and limits.
- [`spikes/dl6-stacked-yagi-spike.md`](spikes/dl6-stacked-yagi-spike.md) —
  stacked-Yagi composition, feed-network, and first-slice architecture.
- [`spikes/dl6-feed-network-spike.md`](spikes/dl6-feed-network-spike.md) —
  splitter isolation, explicit network ports, and per-level matching options.
- [`spikes/dl6-measured-splitter-spike.md`](spikes/dl6-measured-splitter-spike.md)
  — measured/broadband splitter S-parameter options, data requirements, and the
  blocked S3P/S4P decision.
- [`spikes/fp1-flower-pot-length-representation.md`](spikes/fp1-flower-pot-length-representation.md)
  — FP1 physical-versus-electrical length spike, Option A selection, and the
  explicit 1.087 NEC electrical model scale.
- [`spikes/cobweb-geometry.md`](spikes/cobweb-geometry.md) — CW1 Cobweb
  square-loop topology, feed-harness Option A/B, 10 m length adjustment, and
  proposed schema.
- [`spikes/phased-beam-geometry.md`](spikes/phased-beam-geometry.md) — CW3
  phased two-element beam phase-reversal, ideal-source variant, matching-line
  reference, and schema 82 design note.
- [`spikes/terminated-loop-geometry.md`](spikes/terminated-loop-geometry.md) —
  CW4 K9AY/Flag/Pennant geometry, ground-return/base-height decision, forward
  azimuth convention, finite-ground GN 0 limitation, and schema 83 note.
- [`spikes/trapped-vertical-geometry.md`](spikes/trapped-vertical-geometry.md)
  — CW5 trapped multiband vertical geometry, ideal-trap conditioning and loss
  policy, canonical solver QA conditions/deltas, and schema 84 note.
- [`spikes/eggbeater-geometry.md`](spikes/eggbeater-geometry.md) — CW6
  eggbeater/turnstile geometry, ideal quadrature feed phase convention,
  harness/AR/segmentation limits, canonical solver QA conditions/deltas, and
  schema 85 note.
- [`spikes/dp1-crossed-yagi-spike.md`](spikes/dp1-crossed-yagi-spike.md) — DP1
  crossed-Yagi geometry, port-semantics, and CP-spacing spike.
- [`spikes/momwire-solver-evaluation.md`](spikes/momwire-solver-evaluation.md) —
  MoMWire cross-engine, gamma, ground, feature-parity, and integration
  evaluation for the gated MW1–MW8 solver track.
- [`spikes/gamma-match-evaluation.md`](spikes/gamma-match-evaluation.md) — GM1
  Yagi gamma-match product-builder convergence/sensitivity spike and decision A
  (MoMWire-only experimental full-wave option); GM6 closed the track with
  B/C evidence and no measured gamma reference.
- [`ANTENNA_DESIGN_ESTIMATORS.md`](ANTENNA_DESIGN_ESTIMATORS.md) — estimator
  sources, assumptions, confidence, and tolerances.
- [`MATERIALS_REFERENCE.md`](MATERIALS_REFERENCE.md) — source-backed wire,
  coax, ferrite, and insulator reference data.
- [`PROJECT_BUNDLE.md`](PROJECT_BUNDLE.md) — portable project bundle format,
  limits, and import validation.
- [`EXPERIMENTAL_VALIDATION_PROTOCOL.md`](EXPERIMENTAL_VALIDATION_PROTOCOL.md) —
  how experimental templates are validated.
- [`RELEASE.md`](RELEASE.md) — packaging, signing, and release checklist.
- [`../AGENTS.md`](../AGENTS.md) — repository instructions for contributors and
  agents.

## Measurements

- [`SOLVER_CROSS_ENGINE.md`](SOLVER_CROSS_ENGINE.md) — dev-only
  `nec2c`/MoMWire cross-engine benchmark for MW2.
- [`MW4_LIFECYCLE.md`](MW4_LIFECYCLE.md) — MoMWire resident-worker lifecycle,
  cancellation, timeout, crash recovery, and mixed-basis race.
- [`MW7_EXPERIMENTAL_REVIEW.md`](MW7_EXPERIMENTAL_REVIEW.md) — MoMWire
  experimental release decision, evidence audit, and QA notes.
- [`MW8_DEPENDENCY_POLICY.md`](MW8_DEPENDENCY_POLICY.md) — MoMWire version
  range, Python 3.12+ gate, Dependabot group, CI jobs, and update/rollback
  policy.
- [`MOMWIRE_BUNDLE.md`](MOMWIRE_BUNDLE.md) — frozen MoMWire worker bundled in
  the desktop onedir, Linux and Windows verification, and accelerator loading.
- [`MW5_PACKAGING.md`](MW5_PACKAGING.md) — MoMWire optional-extra packaging,
  licensing, size, and CI spike.
- [`PIO_RESPONSIVENESS.md`](PIO_RESPONSIVENESS.md) — offscreen project-open,
  design-switch, save, and autosave event-loop benchmark.
- [`PIO_IMPORT_PERFORMANCE.md`](PIO_IMPORT_PERFORMANCE.md) — VNA/NEC import
  parse timing and the PIO7 closure decision.
- [`HYBRID_FEED_PERFORMANCE.md`](HYBRID_FEED_PERFORMANCE.md) — crossed-Yagi
  branch-line hybrid snapshot, memory, run-size, and container-size benchmark.
- [`MULTIBAND_PERFORMANCE.md`](MULTIBAND_PERFORMANCE.md) — per-band benchmark,
  parallel worker measurement, and architecture decision.
- [`FAN_DIPOLE_CALIBRATION.md`](FAN_DIPOLE_CALIBRATION.md) — fan-dipole
  investigation and the deferred angle work.

Completed plans and release/QA records are in [`archive/`](archive/).

## Architecture decisions

- [ADR-0001 — MVP electromagnetic engine](ADR/0001-solver-selection.md)
- [ADR-0002 — Report and data export formats](ADR/0002-report-formats.md)
- [ADR-0003 — Project schema v2 and dipole orientation](ADR/0003-project-schema-v2.md)
- [ADR-0004 — Persist simulation runs in project schema v3](ADR/0004-simulation-run-persistence.md)
- [ADR-0005 — Folded dipole and loop templates](ADR/0005-new-wire-geometries.md)
- [ADR-0006 — Series and parallel RLC loads on wires](ADR/0006-series-loads.md)
- [ADR-0007 — Custom straight-wire designs](ADR/0007-custom-wire-designs.md)
- [ADR-0008 — Feed line as post-processing](ADR/0008-feed-line-post-processing.md)
- [ADR-0009 — Catalog generators and experimental templates](ADR/0009-catalog-and-experimental-templates.md)
- [ADR-0010 — First-class generator templates](ADR/0010-first-class-generator-templates.md)
- [ADR-0011 — Bounded feed-point impedance synthesis](ADR/0011-bounded-impedance-synthesis.md)
- [ADR-0012 — Geometry presentation scene and dimension layout](ADR/0012-geometry-presentation.md)
- [ADR-0013 — Frequency-first dimension estimation](ADR/0013-frequency-first-dimension-estimation.md)
- [ADR-0014 — L-network post-processing and trap preset](ADR/0014-l-network-post-processing.md)
- [ADR-0015 — Realized gain and directivity](ADR/0015-realized-gain-and-directivity.md)
- [ADR-0016 — Transmission line as geometry](ADR/0016-transmission-line-as-geometry.md)
- [ADR-0017 — Simulation storage budget and automatic pattern resolution](ADR/0017-simulation-storage-budget.md)
- [ADR-0018 — T2FD termination and transformer model](ADR/0018-t2fd-termination-and-transformer.md)
- [ADR-0019 — Far-field pattern snapshots decoupled from the impedance sweep](ADR/0019-pattern-snapshots.md)
- [ADR-0020 — Higher project storage budget for pattern-rich runs](ADR/0020-higher-pattern-storage-budget.md)
- [ADR-0021 — Lossless compressed project files](ADR/0021-compressed-project-files.md)
- [ADR-0022 — Multiband analysis by per-band batches](ADR/0022-multiband-analysis-by-band-batches.md)
- [ADR-0023 — Yagi and Moxon horizontal/vertical polarization](ADR/0023-yagi-moxon-polarization.md)
- [ADR-0024 — Project Undo/Redo and chart cursors](ADR/0024-undo-redo-and-chart-cursors.md)
- [ADR-0025 — PySide6 version pin and Qt upgrade policy](ADR/0025-pyside6-version-pin.md)
- [ADR-0026 — Family optimizer descriptors on a shared hybrid engine](ADR/0026-family-optimizer-architecture.md)
- [ADR-0027 — Construction view policy and wire schedule](ADR/0027-construction-view-policy.md)
- [ADR-0028 — Matching-network precedence for end-fed designs](ADR/0028-matching-network-precedence.md)
- [ADR-0029 — Comparison basis](ADR/0029-comparison-basis.md)
- [ADR-0030 — Feed-chain topology and loss budget](ADR/0030-feed-chain-topology.md)
- [ADR-0031 — Folded-dipole feed transformer](ADR/0031-folded-dipole-feed-transformer.md)
- [ADR-0032 — Full-wave loop feed transformer](ADR/0032-loop-feed-transformer.md)
- [ADR-0033 — Yagi folded-driven feed transformer](ADR/0033-yagi-folded-driven-transformer.md)
- [ADR-0034 — Project current-balun record and balanced-feed note](ADR/0034-current-balun-record.md)
- [ADR-0035 — Project BOM cost record](ADR/0035-bom-cost-record.md)
- [ADR-0036 — Constructive feed-connection detail](ADR/0036-constructive-feed-connection.md)
- [ADR-0037 — Bounded feedpoint common-mode choke for end-fed antennas](ADR/0037-common-mode-return-model.md)
- [ADR-0038 — Design-specific matching network for end-fed antennas](ADR/0038-design-specific-matching-network.md)
- [ADR-0039 — Frequency-dependent coaxial attenuation](ADR/0039-frequency-dependent-coax-attenuation.md)
- [ADR-0040 — Feed-chain loss accounting and double-counting policy](ADR/0040-loss-accounting.md)
- [ADR-0041 — Log-periodic family with a transposed phase line](ADR/0041-log-periodic-transposed-feed.md)
- [ADR-0042 — Keep per-band frequency-plan execution](ADR/0042-per-band-frequency-plan.md)
- [ADR-0043 — Design frequency versus analysis frequency](ADR/0043-design-versus-analysis-frequency.md)
- [ADR-0044 — Adaptive length display units](ADR/0044-adaptive-length-display-units.md)
- [ADR-0045 — Multi-band HexBeam model](ADR/0045-multiband-hexbeam.md)
- [ADR-0046 — Frequency-aware optimizer bounds and high-frequency family validity](ADR/0046-frequency-aware-optimizer-bounds.md)
- [ADR-0047 — Beverage feed transformer and grounded stubs](ADR/0047-beverage-feed-transformer-and-grounded-stubs.md)
- [ADR-0048 — Yagi mast conductor](ADR/0048-yagi-mast-conductor.md)
- [ADR-0049 — Stacked Yagi as a composed family](ADR/0049-stacked-yagi-composed-family.md)
- [ADR-0050 — ZIP project container and honest size contract](ADR/0050-zip-project-container.md)
- [ADR-0051 — Bounded cliff/second-medium site ground](ADR/0051-bounded-cliff-site-ground.md)
- [ADR-0052 — Uniform radial droop for verticals](ADR/0052-uniform-radial-droop.md)
- [ADR-0053 — One lifecycle owner for Qt worker tasks](ADR/0053-qt-worker-task-lifecycle.md)
- [ADR-0054 — N-port feed-network solver for splitter isolation and matching](ADR/0054-bounded-multiport-feed-network.md)
- [ADR-0055 — Flower Pot half-wave family and electrical-length representation](ADR/0055-flower-pot-half-wave-family.md)
- [ADR-0056 — Antenna generator dialog layout and height budget](ADR/0056-antenna-dialog-layout.md)
- [ADR-0057 — Streaming project-container write](ADR/0057-streaming-container-write.md)
- [ADR-0058 — Optional 6 m HexBeam band](ADR/0058-six-band-hexbeam.md)
- [ADR-0059 — Pattern radial scale and fixed-dB display mode](ADR/0059-pattern-radial-scale.md)
- [ADR-0060 — Dual-polarization Yagi as a composed family](ADR/0060-dual-polarization-yagi.md)
- [ADR-0061 — Quadrature hybrid feed for the dual-polarization Yagi](ADR/0061-quadrature-hybrid-feed.md)
- [ADR-0062 — Project file operation contract](ADR/0062-project-file-operation-contract.md)
- [ADR-0063 — Optional high-fidelity solver strategy and evidence contract](ADR/0063-solver-strategy-and-evidence.md)
- [ADR-0064 — Parallel solver runs and resident worker pools](ADR/0064-parallel-solver-runs.md)
- [ADR-0065 — Tool-dialog screen-fit contract](ADR/0065-tool-dialog-layout.md)
- [ADR-0066 — Family optimizer Results and Pareto policy](ADR/0066-family-optimizer-results-pareto.md)
- [ADR-0067 — Pattern entries and lazy pattern loading](ADR/0067-pattern-entry-lazy-loading.md)
- [ADR-0068 — Family surface completeness and selective catalog freeze](ADR/0068-family-surface-completeness-and-catalog-freeze.md)
- [ADR-0069 — Yagi gamma-match evaluation and experimental scope](ADR/0069-yagi-gamma-match-evaluation.md)

## Archive

- [`archive/README.md`](archive/README.md) — index of historical releases, QA
  records, completed plans, and founding documents.
- [`archive/backlog/`](archive/backlog/) — historical backlog design notes.
- [`archive/PENDING_WORK_PLAN_2026-11-04.md`](archive/PENDING_WORK_PLAN_2026-11-04.md)
  — superseded phase plan, kept for decision history.
- [`spikes/phase0-solver-evaluation.md`](spikes/phase0-solver-evaluation.md) —
  NEC engine evaluation.
- [`../spikes/phase0/README.md`](../spikes/phase0/README.md) — reproducible
  solver spike.

## Rules for new documents

- Do not create another backlog. Active work belongs in
  `AUTONOMOUS_BACKLOG.md`; product scope belongs in `ROADMAP.md`.
- Evidence changes belong in `EVIDENCE_AUDIT.md` and the machine-readable
  registry, not in a separate plan.
- Once a plan is superseded or a release is closed, move it to `docs/archive/`
  and link it from `archive/README.md`.
- Keep one source of truth per question. Cross-link instead of copying status.
  Current state belongs in `STATUS.md`; execution status belongs in
  `AUTONOMOUS_BACKLOG.md`; product scope belongs in `ROADMAP.md`.

## Authorship

AntennaDesk is developed by Fernando Sclavo (LU2EFI). See
[`../AUTHORS.md`](../AUTHORS.md) for attribution and [`../LICENSE`](../LICENSE)
for the license terms.
