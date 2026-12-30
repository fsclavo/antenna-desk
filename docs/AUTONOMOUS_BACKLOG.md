# Autonomous execution backlog

**Date:** 2026-12-22
**Status:** active execution queue after the 0.28.1 release and the 2026-12-14
QA audit. PF3, PF4, UX73,
and UX69–UX72 are closed; no P0 product bugfix is queued. **QG1 is implemented
2026-12-14** (required checks/release preflight, timeouts, Windows quarantine
issue #11 since closed 2026-12-21,
coverage precision/ratchet, docs/meta-guards); **QG2 is done 2026-12-14**
(truthful mutation copy/job/artifact validator, three green CI runs, and the
enforced 100% behavioral threshold; QA3 closed); **QG3 is implemented 2026-12-14**
(solver-required gate, unique-frequency save/load invariant, and real `nec2c`
end-to-end report journey). **AQ1–AQ9 are
implemented 2026-12-11** (AQ4 manual visual smoke and the AQ7 report sample
remain in release QA); AQ9 extracted the hidden sources table and the
folded-dipole reporting builders, and now uses the documented extract-on-touch
pattern for future families. **The owner declared the ADR-0068 freeze closed on
2026-12-12.** The bounded post-freeze catalog wave (CW0–CW6) is complete:
**CW0, CW1 Cobweb, CW2 Quagi, CW3 phased beam, CW4 K9AY/Flag/Pennant, CW5 trapped multiband vertical, and CW6 eggbeater/turnstile are done.** AQ10
recorded the measured touch points and chose bounded per-layer registries.
UX74–UX80 are implemented 2026-12-11; the
contextual-help track's automated closure is green and manual visual QA passed.
UX81 is implemented 2026-12-11 and displays the Currents tab explicitly in
milliamperes. UX82 is done 2026-12-16 as a P2 presentation-only layout item: the Geometry
pane collapses from a chevron, View-menu toggle (`Ctrl+Shift+G`), or slim
always-visible Geometry bar, and visibility plus last expanded height persist.
The six-family wave is bounded and does not reopen open-ended catalog
expansion. GM1–GM6 were
registered 2026-12-11 as a conditional Yagi gamma-match evaluation and are
complete/closed 2026-12-18; the equivalent L/Pi/T network remains the product
path and GM1 did not preempt AQ10. `0.28.1` was published 2026-12-21 with
Windows CI UI batch hardening and the refreshed mutation survivor gate (no
product behavior, schema, container, solver, report-format, dependency, or
numerical-reference change).

This is the only active execution queue. It contains shippable items,
dependencies, blockers, acceptance criteria, and the current test baseline.
Product scope and the antenna expansion order live in
[`ROADMAP.md`](ROADMAP.md); evidence status lives in
[`EVIDENCE_AUDIT.md`](EVIDENCE_AUDIT.md); architecture decisions live in
[`ADR/`](ADR/). Do not create a second backlog: add product scope to the
roadmap and active work here.

This is the ordered queue for continuing without waiting for new product
decisions. Each item is independently shippable and must leave the full gate
green. Items marked **blocked** require a measurement, a traceable source, or an
external service and must not be invented or simulated into existence.

## Rules

- One coherent milestone per change set.
- Run `ruff check`, `ruff format --check`, both `mypy` passes, and the full
  `NEC2C=... uv run pytest` before declaring an item complete.
- Add domain, persistence/container, UI, scene, reporting, optimizer, and
  documentation coverage proportional to the item.
- No new numerical reference without a traceable source.
- Do not commit or push unless explicitly requested.

## Queue

The 2026-11-19 product trust and station wave is the active product sequence.
Wave 0 (TS1–TS7 and DL9) is **done 2026-11-19**; DL1 and DL2 are done, DL5 is
narrowed, DL7 is implemented as a bounded slice, and DL8 remains post-1.2. DL3
is closed, DL6 is partial, and DL4 is canceled. Its rows are in the table;
scope, acceptance, evidence, and risk are in §Product trust and station wave
below.

PF4 was a P0 regression fix opened and closed 2026-12-11: any save that
included a simulation run whose far-field patterns did not occupy every sweep
frequency failed in the writer with a `PatternIndexDocument` validation error.
The writer now numbers pattern ordinals independently of the sweep index. It
needs no schema or container change. See §PF4.

PF1 is a P0 reliability insertion outside the antenna wave; it landed before
any further project-format change. It is closed after manual validation on
2026-11-24. PF2 streaming write is done 2026-11-27. PF3 pattern-level lazy
loading is **implemented and closed 2026-12-09** (ADR-0067): container v2/schema
78 stores patterns in per-run entries, initial reads are pattern-free, and the
Pattern/3D surface or an export loads them on demand.

PIO1–PIO8 are a P1 project-file operation and responsiveness track opened
2026-12-02. A 23.5 MB project (138.7 MB expanded, two runs) blocked the GUI for
10.6 s when opened from Recent Projects: metadata opened in 2 ms, so the 250 ms
progress dialog never appeared, and then two runs were materialized on the GUI
thread (5.2 s + 4.9 s), followed by 0.8 s of result rendering. The track gives
native project reads and writes one coordinator each, keeps run materialization
and multi-megabyte I/O off the GUI thread, and reuses the same task/progress
infrastructure for design switches, undo, autosave, bundles, and explicit
imports. It changes no container, schema, solver, or numerical value. PIO1–PIO5
and PIO8 are P1; PIO6–PIO7 are P2. See
§Project file operation consistency and responsiveness.

VR1 is a vertical-geometry enhancement implemented ahead of the remaining 1.1/1.2
items. It is bounded to one uniform droop, physical radial length, schema 61, and
family-optimizer coverage; the phased vertical is not included.

UX46–UX49 are a presentation-only track for 3D pattern orientation, implemented
2026-11-26. The three layers were delivered in the order UX46 → UX48 → UX49;
UX47 is an additional orientation aid after UX46. UX47 is the plan mini-map,
UX48 includes the large-array outline mode, UX49 links the geometry and pattern
cameras, and the shared antenna color/feed marker is introduced in UX46 and
reused by UX47/UX48. They do not change the solver, domain model, project schema,
pattern storage, or report format, and add no 3D engine or dependency. See §3D
pattern orientation and comparison.

UX56–UX57 are implemented presentation-only follow-ups to that track: UX56
centers the schematic antenna overlay on the beam symmetry plane for families
with an explicit forward axis, fixing the plan-view offset visible on side-fed
quad loops; UX57 draws the same-elevation back ray to the actual rear gain
instead of reusing the forward maximum radius. They change no solver, domain
model, project schema, pattern storage, or report format. See §3D lobe
presentation corrections.

UX50–UX55 are implemented and fix the Yagi dialog's unreachable action area
as the reference implementation. The compact-family migration and the
cross-family automated QA matrix are complete, and the manual desktop
125%/150% check passed on 2026-11-26 including the Large font preset. The
track does not force two columns on every
family and does not change the narrow main-window sidebar. It changes no
solver, domain model, project schema, container, report, or numerical
reference. It is not part of the active 1.2 sequence; see §Antenna generator
dialog layout standard.

UX58–UX61 are a P1 CI and layout-quality track opened and **closed
2026-11-27**. The automated guards, the real Windows CI, and the manual desktop
checklist are green. The README `tests` badge, red since 0.11.0 on Windows
3.12/3.13, is passing again. The track made the offscreen baseline
deterministic, applied single-column and nested `WrapLongRows`, moved dialog
and table sizing to the layout, added the Medium/Large guard, and resolved the
Windows offscreen font. It changes no solver, domain model, project schema,
report, or numerical reference. It is not part of the active 1.2 sequence; see
§Windows layout baseline and cross-platform generator wrapping.

UX62 is an implemented presentation-only follow-up to UX46–UX57, closed
2026-12-01. It adds a radial scale selector to the Pattern tab: the previous
auto min–max mapping or a fixed dB floor relative to the peak, applied to the
2D polar cuts and the 3D lobe. It is P2, independent of the active 1.2 site
track, and changed no solver, domain model, project schema, pattern storage,
report format, or numerical reference. It scopes the "44 dB scale discussion"
deferred by UX56–UX57. See §UX62.

UX63–UX68 are a presentation-only optimizer and tool-dialog track opened
2026-12-08 after a user report on a 1920×965 Windows desktop: after a family
optimization run, the action bar fell behind the taskbar and could not be
clicked. The reported run had 244 evaluations. The measured offscreen minimum
height grew from 809 px (empty dialog) to 931 px after a populated run, while
`scaled_dialog_size()` had only requested 820 px; Qt clamps a top-level window
to its layout minimum, and the window grows downward from its current position.
The same non-scrollable layout pattern exists in the element, length, synthesis,
parameter-sweep, robustness, comparison, and other tool dialogs. The track
first guarantees a reachable action bar, then reorganizes the family optimizer
into Configuration / Results / Diagnostics tabs, consolidates the ranking and
Pareto tables into one result table with an optional Pareto filter, and finally
migrates and guards the remaining tool dialogs. UX63–UX65 are P1; UX66–UX68
are P2. Recommended order: UX63 → UX64 → UX65 → UX66 → UX67 → UX68. It changes
no solver, domain model, project schema, container, report format, or numerical
reference, and adds no dependency. See §Optimizer and tool-dialog layout.

UX69–UX72 are a presentation-only Smith-chart navigation track opened
2026-12-09. The Smith tab has no zoom or pan. Impedance, SWR, and pattern line
charts are pyqtgraph plots with built-in view controls; the geometry view
implements wheel zoom, drag pan, and reset, and the 3D pattern view implements
wheel zoom, drag rotation, and reset. The Smith chart and the 2D polar cut are
custom painters; this track covers Smith only. The Smith projection is
centralized in `SmithChartView._to_screen`, so a gamma-plane viewport can be
added without a domain, solver, schema, report, or dependency change. The track
covers cursor-anchored zoom, render correctness at zoom, export/layout parity,
and bilingual help. Recommended order: UX69 → UX70 → UX71 → UX72. UX69–UX72 are
P2, independent of the active PF3 wave and the 1.2 site track. See §Smith chart
zoom and navigation.

UX73 is a P2 Linux desktop-integration polish item opened 2026-12-09 after a
user report that the running window shows GNOME's generic gear instead of the
AntennaDesk icon. The installed `.deb` already provides the `.desktop` entry
and icons; the frozen app announces `app_id "AntennaDesk"` and source runs
announce `"python3"`, while the desktop ID is `antennadesk.desktop`. The fix
is to set `QGuiApplication.desktopFileName("antennadesk")` before the first
window and to guard the desktop/icon names in packaging tests. It changes no
solver, domain, schema, container, report, or numerical value, and adds no
dependency.
Recommended order: UX73a → UX73b → UX73c; queue after PF3d and ahead of
UX69–UX72, before the next tagged release. See §UX73.

UX74–UX80 are a presentation-only contextual-help track opened 2026-12-11
after a full tooltip audit. UX74 fixed three help calls that silently produced
empty tooltips, hardened the resolver against the same mistake, and restored
the Estimate Dimensions tooltip. UX75 added bilingual help to the simulation
sweep, custom-pattern settings, geometry controls, and toolbar fields. UX76
added per-choice pattern metric definitions, Measurements controls, and
per-row decision-metric help, and aligned the Pattern, Smith, Currents, and
Measurements labels with their controls. UX77 completed help for the 24
generator forms, fixed the nested EndFed/Vertical coil and top-hat controls,
and wired the non-obvious checkboxes and add/remove/set-starting actions.
UX78 completed help for Estimate Dimensions and the four legacy family
dialogs. UX79 completed help for the remaining tool dialogs and secondary
controls, including table headers and enable/disable checkboxes. UX80 added the
runtime help-coverage guard, extended the manifest, documented the rules, and
closed the track; manual visual QA passed. The track changes no solver, domain
model, project schema, container, report format, or numerical reference, and
adds no dependency.

UX81 is a presentation-only follow-up opened 2026-12-11 after a user
report that the Currents tab labels its y-axis `Current (A (x0.001))`. The
fix converts explicitly to mA, labels the unit, and disables PyQtGraph auto-SI
prefixing so tiny currents cannot reintroduce the suffix. It changes no domain
value, schema, solver, container, report, or numerical reference, and adds no
dependency. See §UX81.

UX82 is a presentation-only P2 layout item registered 2026-12-12 after the
owner asked to hide the Geometry pane and use the full editor height for the
Pattern and other result charts. The pane is the first item of the right
vertical splitter and starts at 350 px with a 330 px minimum
(`main_window.py`), so it consumes most of the chart height on a 768 px
display; the splitter can be dragged, but the collapse is not discoverable and
does not persist. The item adds a collapse chevron, a slim always-visible
re-open bar, a checkable View-menu action with a shortcut, and QSettings
persistence for visibility and height. It changes no geometry scene, solver,
domain model, project schema, container, report format, export content, or
numerical reference, and adds no dependency. See §UX82.

FD1–FD5 are a P2 existing-family enhancement track opened 2026-12-11: add a
horizontal/vertical orientation to the folded dipole, keep the domain and
schema default horizontal for compatibility, and model the vertical two-wire
loop so geometry and pattern follow the real installation. FD1–FD5 are done
and the track is closed. It changes no solver, antenna family, or dependency.
See §Folded dipole vertical orientation.

MW1–MW8 are a **post-1.2, owner-approved, gated solver track** opened
2026-12-01. `nec2c` remains the default. MW6–MW8 are implemented; the optional
adapter is experimental and eligible for the next release. MW3 is **waived**
(2026-12-07): no traceable measurement is available, so the optional solver
stays explicitly experimental and no "high accuracy" claim is made. See
§Optional high-fidelity solver track.

GM1–GM6 were a **conditional Yagi gamma-match evaluation** opened 2026-12-11
and completed/closed 2026-12-18.
**GM1 is done 2026-12-17 with decision A:** an experimental MoMWire-only
full-wave gamma option is allowed, while the equivalent L/Pi/T network remains
the product path. **GM2 is done 2026-12-18 at schema 86:** canonical gamma
geometry/feed/load, validation, and additive schema fields are implemented.
**GM4 is done 2026-12-18:** model-level solver capability gating, explicit
`nec2c` rejection, fixed gamma segmentation contract, solver-switch result
invalidation, and solver/basis/experimental result identity are implemented
with no schema or default-solver change. **GM3 is done 2026-12-18:** the
experimental gamma selector/fields, EN/ES help, canonical scene/default view/
summary, `FeedTopology.GAMMA` feed detail/schematic, and summary/construction/
PDF/ZIP/CSV rows are implemented. **GM5 is done 2026-12-18:** the bounded gamma
optimizer descriptor, constraints/collision checks, fixed segmentation, UI
solver-policy gate, and deterministic/solver QA are implemented with no schema
or default-solver change. **GM6 is done 2026-12-18:** gamma evidence is B for
the Cebik published comparator and C for the product geometry/optimizer (no A
and no accuracy claim), the offscreen EN/ES × light/dark × 125%/150% QA matrix
and full gate passed, and the track is closed with the equivalent L/Pi/T
network as the product path. Do not change the default solver. See §Yagi
gamma-match evaluation and ADR-0069.

PW1–PW5 are a **post-1.2 parallel solver execution track** opened
2026-12-08 after the 0.16.2 Windows check. The accelerator fix removed the
pure-Python fallback, but a family optimization still runs one MoMWire worker
on one core. The application already exposes `parallel_workers` and batches
optimizer evaluations through `ThreadPoolExecutor`, and `AnalyzeBands` has the
same pattern. The adapter is the remaining bottleneck: `MoMWireSolver` owns one
resident worker behind one `threading.Lock`, so concurrent calls queue. MW4's
lifecycle spike already measured four workers handling 16 light decks in
0.63 s, but MW6 shipped one worker. The track makes the worker budget real,
bounded, deterministic, and visible; it changes no solver result, default
solver, schema, project format, report, or numerical reference. PW1–PW3 are
P1; PW4–PW5 are P2. Recommended order: PW1 → PW2 → PW3 → PW4 → PW5. PW1 can
run alongside UX63; PW2–PW3 should land before the next optimization-performance
release, after UX63–UX65 so the optimizer dialog layout is stable. See
§Parallel solver workers.

DP1–DP5 are a dual-polarization Yagi track opened 2026-12-01. It is
post-1.2 product work: it starts only after the active site/exploration wave and
the current bounded queue close. DP1 (spike/ADR) is **complete 2026-12-01**; DP2
(first family slice) is **implemented 2026-12-01 with schema 75**; DP3
(two-port/quadrature-hybrid feed) has **ADR-0061 accepted 2026-12-01 and is
implemented 2026-12-02 with schema 76**: branch-line network, two-port
antenna/Y/pattern, schema/UI/reports, and deterministic tolerance corners. A
P1 performance/save-size follow-up, **DP3P**, is queued after a 2 m hybrid run
was found to expand every sweep point into a full pattern. DP3P1–DP3P5 are
implemented 2026-12-02: the hybrid and Wilkinson reconstructions request the
far field only at the planned snapshots, the Y-matrix extraction requests
no far field at all, a post-run audit warns when the actual pattern output
exceeds the plan or the run budget, the measured benchmark is recorded in
[`HYBRID_FEED_PERFORMANCE.md`](HYBRID_FEED_PERFORMANCE.md), and non-pattern
frequencies use the circuit solution without a NEC reconstruction. The track
is complete. DP4 is implemented: the CP-aware optimizer and Apply Best, plus
the axial-ratio-versus-angle view and CP-gain overlay. DP5 is the conductive-boom/validation follow-up and remains blocked
on DL5 and a traceable source or measurement.
DP3 is P2; DP3P is P1; DP4 is P3; DP5 is P3/blocked.
Here P2 means planned post-1.2 work with a committed order, and P3 means optional
or blocked follow-up. The track is a new composed family, not a flag on
`YagiParameters`; DP1 changed no behavior and DP2 adds the family additively.
See §Dual-polarization Yagi.

FP1 is a VHF/portable catalog addition, not part of the active 1.2 sequence.
Its length-representation spike is complete and ADR-0055 is updated;
implementation is the next bounded slice. The 5/8, double 5/8, dual-band
sleeve, and high-gain variants are deliberately excluded.

QA1–QA3 are a cross-cutting test-strength track opened 2026-12-02 and planned
after the active PIO/DP3P slices. The project already has Hypothesis property
tests, a weekly report-only `mutmut` job on four domain files, and targeted
failure-path tests, but it does not have a fault-injection matrix or a mutation
threshold. The track strengthens the existing evidence without changing the
solver, domain, schema, container, report, or UI behavior. Recommended order:
QA1 → QA2 → QA3. QA1 is test-only and can run alongside product work; QA2 adds
deterministic boundary fault injection; QA3 widens mutation coverage and only
then considers a threshold. No runtime dependency is added.

QG1–QG3 are a **P0/P1 quality-gate and trust track registered 2026-12-14** from
the tests/QA audit. QG1 makes CI and the release gate enforceable and removes
the known Windows UI timeout blind spot; QG2 repairs the weekly mutation signal
and closes the false “three stable runs” premise in QA3; QG3 adds a
solver-required gate, the confirmed save/load frequency invariant, and one real
end-to-end run through `nec2c`, persistence, and reporting. Recommended order:
QG1 → QG2 → QG3. QG2 can run in parallel once QG1's per-test timeout and
Windows isolation slice lands; QG3 follows QG1 so its real end-to-end test is
covered by a required check. The track changes no solver, antenna family,
schema, container, report format, or numerical reference unless the QG3 writer
invariant requires an additive validation; no new runtime dependency is added.
See §Quality-gate and trust track.

UX83, PF5, and EV1 are registered 2026-12-14 as the product/robustness/science
follow-up track: visible product correctness (imperial report units, 1366×768
screen fit, bilingual validation errors, and pluralization), data robustness
and recovery (autosave race, pattern-cache release, expanded-limit enforcement,
and bundle case-insensitive duplicates), and scientific evidence/convergence
(Cobweb claims, convergence verdicts, finite-ground directivity, and evidence
taxonomy). **UX83, PF5, and EV1 are done 2026-12-14; the hardware-dependent
measurement slice stays blocked.** They are independent of QG1–QG3. See
§Visible product, data robustness, and scientific evidence track.

AQ1–AQ10 are an architecture-quality track opened 2026-12-10 from
[`archive/reviews/ARCHITECTURE_REVIEW_2026-12-10.md`](archive/reviews/ARCHITECTURE_REVIEW_2026-12-10.md) and
recorded in [`ADR-0068`](ADR/0068-family-surface-completeness-and-catalog-freeze.md).
The track pauses new antenna families for two release cycles (selective catalog
freeze), removes the duplicated family dispatch in the main window, adds a
data-driven family-surface completeness matrix, single-sources the duplicated
engineering formulas, and restores the current-state documentation. It changes
no solver, domain value, schema, container, report format, numerical reference,
or runtime dependency. AQ1–AQ6 were P1 and are done; AQ7–AQ9 are P2/P3 and done;
AQ10 is P3, pilot confirmed (Cobweb), and blocked on the freeze exit.
Implemented order: AQ1 → AQ2 → AQ5 → AQ3 → AQ6 → AQ4 →
AQ7 → AQ8 → AQ9 (Raw, Smith, Measurements, Currents, Diagnostics, Bands,
Pattern, Impedance/SWR, Sources, folded reporting) → AQ10.

Completed rows are archived in [`archive/backlog-completed-2026-11-20.md`](archive/backlog-completed-2026-11-20.md)
and [`archive/backlog-completed-2026-12-10.md`](archive/backlog-completed-2026-12-10.md).

| ID | Task | Size | Depends on | Acceptance |
|---|---|---|---|---|
| PF4 | Container-v2 sparse pattern ordinal save fix | S | none | **Done 2026-12-11; P0.** Sparse patterns save and round-trip with index/manifest ordinals `0..N-1`; single non-zero-frequency, all-frequency, shuffled, pattern-free, and session-save cases covered; no schema/container change. See §PF4. |
| B4 | Fan-dipole coupling calibration | M | measurement | A coupled-fan measurement is reproduced; no scalar correction is invented |
| C7i | HexBeam feed harness and inter-band coupling | L | traceable harness data or measurement | Model the parallel coax feed harness/jumper lengths and inter-band coupling, or keep it explicitly unavailable; no invented values. Blocked until a source or measurement exists. |
| G27 | Optional transformer, common-mode choke, and coaxial loss models | L | G25; measured transformer insertion loss/core data; common-mode current model or measurement; manufacturer coax attenuation data | **Partially delivered.** EF7b added the measured transformer-loss table (`BalunLoss`); EF8 added the bounded feedpoint common-mode choke; ADR-0039 adds frequency-dependent feed-line attenuation with source-backed RG-58A/RG-213 tables, log-frequency interpolation, endpoint clamping, and a preflight range warning. The loss-accounting audit is also done (ADR-0040): the feed-chain sum must match the transducer gain, and NEC conductor/load losses including the feedpoint choke stay in the antenna power budget. Still deferred: analytical ferrite core loss with complex permeability/core geometry/winding/load data; frequency-interpolated `Zcm(f)` and shack-end choke placement; the remaining coax/choke evidence audit. All loss fields stay optional and off/zero by default; no invented loss numbers. |
| DL7 | Native ground screen and cliff ground | M–L | ADR, spike | **Bounded slice implemented 2026-11-24; evidence B/C.** Cliff/second-medium far-field profile, schema 60, Site Ground dialog, and `GN`/`RP 2`/`RP 3` adapter. No external site reference is available; the native radial screen stays unvalidated for SWR and is not exposed. See ADR-0051, `spikes/dl7-ground-gn-spike.md`, and §DL7. |
| DL8 | Full terrain model | XL | DL7, validated model | **Post-1.2.** Only with a validated terrain model or a second engine; otherwise explicitly unavailable. See §DL8. |
| DP5 | Conductive-boom model and crossed-Yagi validation | XL | DL5 boom ADR; DP3; traceable reference or measurement | **Planned 2026-12-01; P3/blocked.** Model the boom and element mounts, or keep the limitation explicit; validate isolation and axial ratio against a measurement or a published crossed Yagi. Do not invent a correction factor. See §DP5. |
| AQ1 | Architecture-quality ADR and catalog-freeze policy | S | none | **Done 2026-12-10; P1.** ADR-0068 records the two-cycle selective freeze, family-surface contract, completeness matrix, `assert_never` policy, layer-specific registries, and descriptor decision rule. The ROADMAP freeze note and docs index are updated. No code. See §AQ1. |
| AQ2 | Exhaustive dispatch with `assert_never` | S | AQ1 | **Done 2026-12-10; P1.** `antenna_type_for`, `antenna_family`, `antenna_template_id`, `_payload_antenna_type`, and `_parameters_from_domain` use `assert_never`; the loop payload fallback is explicit; the 66-case dispatch test and full gate are green. No behavior change. See §AQ2. |
| AQ3 | Family surface matrix: domain, schema, optimizer, estimator | M | AQ1; AQ2 soft | **Done 2026-12-10; P1.** A 104-case domain/optimizer/estimator matrix and a 32-case schema round-trip matrix cover all types and the main variants; a new type without a factory or decision fails. No Qt/solver. See §AQ3. |
| AQ4 | MainWindow form registry and `_apply_fields` extraction | M | AQ1; AQ2; AQ3 soft | **Done 2026-12-10; P1.** `FormBinding` registry replaces the `_select_design` and `_apply_fields` family chains; one `_commit_parameters` tail; the 32-type UI matrix and existing main-window tests are green. Manual visual smoke remains in release QA. See §AQ4. |
| AQ5 | Single-source formulas | S–M | AQ1 | **Done 2026-12-10; P1.** Reflection/SWR delegate to `common.reflection`; the trap dialog, coil Q, and Wilkinson displays use the domain calculators; `StackedYagiFeed`/`StackedYagiParameters` own the ideal branch impedance. Tests and full gate are green; no numerical change. See §AQ5. |
| AQ6 | Documentation truth and CI guard | S | AQ1 | **Done 2026-12-10; P1.** The current-state block matches the release/schema/container constants; `ARCHITECTURE`/`ROADMAP`/`STATUS` are corrected; the old STATUS history is archived; the docs truth guard runs in the suite/CI. See §AQ6. |
| AQ7 | Geometry and reporting surface matrix | M | AQ3; AQ4 | **Done 2026-12-11; P2.** A union-derived geometry matrix covers all 32 types with canonical scenes, feed markers, finite points, and family labels; a reporting matrix covers summary, construction sheet, and primary dimension. No report-format change. See §AQ7. |
| AQ8 | Dead-code cleanup and `EditDipoleLength` decision | S | AQ1 | **Done 2026-12-11; P2.** `EditDipoleLength` removed and its tests migrated to `UpdateDipoleDesign`; `OPTIMIZER_REASON_KEYS` is covered by a bilingual translation test; the custom-antenna radius no-op is simplified. Docs/tests updated. See §AQ8. |
| AQ9 | ResultsView and reporting extract-on-touch | L | AQ4; AQ7; feature touch | **Done 2026-12-11; P3.** All visible result tabs plus the hidden Sources tab are extracted into dedicated widgets; `ResultsView` dropped from 3,439 to 659 lines. The folded-dipole summary/construction builders moved to `reporting/folded_dipole_reporting.py` with shared formatting. Other families use the same extract-on-touch pattern; no standalone reporting rewrite remains. See §AQ9. |
| AQ10 | FamilyDescriptor decision and pilot | M–L | AQ1–AQ9 exit + pilot + release | **Slices 1–8 done 2026-12-14; P3.** Cobweb pilot measured 60 files / ~1,874 insertions and >20 mechanical points; decision GO for bounded per-layer registries. Domain metadata, schema payload, form-panel, and reporting tables are implemented; twenty-eight families are registered and shared families stay extract-on-touch. See §AQ10. |
| QG1 | Enforced release gate and CI reliability | M | none | **Done 2026-12-14; P0.** Required checks plus branch/tag protection configured; `release-preflight` waits for green checks on the tag SHA; `pytest-timeout`/faulthandler with solver/UI overrides; Windows lazy-compaction hang under issue #11 (quarantined, later closed 2026-12-21 with a 60 s timeout and parity test); precision-2 combined coverage floors and always-uploaded XML; docs and meta-guards. Remote 20-run stability window/tag dry-run remain owner CI verification. See §QG1. |
| QG2 | Truthful mutation signal and threshold | S–M | QG1 timeout isolation (soft) | **Done 2026-12-14; P0.** Disabled pytest-qt for the domain-only selection, replaced the hand-maintained `also_copy` with the whole `src/antennadesk` package copy, removed `continue-on-error`/`|| true`, added `scripts/check_mutation_results.py` and `tests/unit/test_mutmut_config.py`, and recorded three fresh local runs (523 total, 429 killed, 94 survived, 0 not checked). Three consecutive repaired CI runs (`49386926880`, `49386939731`, `49386952314`) passed with byte-identical artifacts; the 100% behavioral threshold is enforced against `scripts/mutation_excluded_mutants.txt` and QA3 is closed. See §QG2. |
| QG3 | Core trust guard: solver, persistence, end-to-end | M | QG1 (soft) | **Done 2026-12-14; P0/P1.** `ANTENNADESK_REQUIRE_SOLVER=1` fails on invalid `NEC2C` or deselected/skipped solver tests; duplicate run frequencies with far-field snapshots are rejected before atomic save and on read; real `nec2c` create→save→reopen→HTML-report acceptance passes. No schema/container change. See §QG3. |
| UX83 | Visible product correctness | M | none | **Done 2026-12-14; P1.** Remaining report rows and construction notes follow the display units, as-built/hardware/coil rows and BOM cost basis convert with the report, `MainWindow` supports 880×460 logical and is tested at 1366×768 with 100/125/150% scaling, family and parameter validation errors are Spanish at the UI boundary, and `1 wire`/`1 hilo` plural forms are fixed. No schema/solver/domain change. See §UX83. |
| PF5 | Data robustness and recovery | M | QG3 (soft) | **Done 2026-12-14; P1.** Autosave now quiesces active writes with an epoch/generation before save/close; `release_cached_patterns` drops pattern-bearing summaries and the UI calls it on design switch/close; session open rejects the total expanded limit from the manifest before deferred runs; bundles reject case-insensitive duplicates; atomic project/recovery/bundle replaces best-effort fsync the parent directory. See §PF5. |
| EV1 | Scientific evidence and convergence guard | M | QG1 (soft) | **Done 2026-12-14; P1/P2, measurement blocked by hardware.** Cobweb claims now match the resonance/resistance tests; canonical convergence is a full-ladder gate with relative SWR and a refined high-Q case; finite-ground directivity is defined as structure-corrected total directivity and tested against the power budget; ZS6BKW is B/regression, LPDA impedance is a nec2c baseline; reference types and a claims-to-tests manifest are enforced. See §EV1. |
| CW0 | Validation reference dossier | S–M | G1 | **Active 2026-12-12; P1.** One source-backed package per family: geometry, metric, reference value, tolerance, conditions, and unmodeled parts. Cobweb package is the pilot prerequisite; the other five are required before their families. |
| CW1 | Cobweb | L | CW0; G2 | **Planned 2026-12-12; P1/AQ10 pilot.** G3TXQ 5-band single-wire primary, 4:1 ideal transformer, per-band lengths, height, azimuth, ground; schema, editor, catalog, geometry, reports, estimator, optimizer, tests, and QA. See §CW1. |
| D1 | Live VNA/hardware control | L | hardware | Blocked/deferred; do not start without a device |
| D2 | Other additional full-wave engines | L | engine choice | Deferred; MoMWire has its own gated MW1–MW8 track |
| D3 | GPG/Authenticode signing | M | release credentials | Deferred; requires signing keys and a release decision |
| FD1 | Folded dipole vertical domain geometry | S–M | none | **Done 2026-12-11; P2.** `FoldedDipoleParameters.orientation` builds the vertical-plane two-wire loop with horizontal long conductors and base-height semantics; horizontal output is unchanged. See §FD1. |
| FD2 | Folded dipole orientation schema 79 | S | FD1 | **Done 2026-12-11; P2.** Additive payload field; schema-78 projects load horizontal and save as 79; horizontal and vertical round-trip. See §FD2. |
| FD3 | Folded dipole editor, vertical preset, and frequency-first | M | FD1; FD2 | **Done 2026-12-11; P2.** Orientation is editable for the folded dipole, a vertical catalog route starts at 8 m base height, and the estimator uses base height for vertical. See §FD3. |
| FD4 | Folded dipole geometry, pattern, reports, and optimizer presentation | M | FD1; FD3 | **Done 2026-12-11; P2.** Vertical elevation scene with a vertical spacing inset and orientation/base-height/top-height summary, horizontal wire-axis pattern marker, report/construction rows, and base-height optimizer label. See §FD4. |
| FD5 | Folded dipole orientation solver QA, docs, and closure | S–M | FD1–FD4 | **Done 2026-12-11; P2.** Rotation-invariance and ground sanity solver tests, full gate, docs/status/changelog, and track closure; offscreen light/dark and EN/ES visual QA passed, desktop scaling smoke pending. See §FD5. |
| UX82a | Collapsible geometry panel and View-menu toggle | S | none | **Done 2026-12-16; P2.** Geometry pane collapses to a slim always-visible bar; View action is checked when expanded; `Ctrl+Shift+G`; EN/ES help and manifest; scene and exports untouched. See §UX82. |
| UX82b | Geometry panel visibility and height persistence | S | UX82a | **Done 2026-12-16; P2.** `UiPreferences` round-trips visibility and last height; defaults expanded/350; height clamped; toggle does not dirty the project or add undo history. See §UX82. |
| UX82c | Hidden-state exports, QA, docs, and closure | S | UX82b | **Done 2026-12-16; P2.** PNG/SVG/PDF/DXF and construction-sheet exports remain valid while the pane is hidden or was never shown; offscreen matrix, full gate, user guide, and changelog. See §UX82. |
| GM1 | Yagi gamma-match spike and ADR | S | MW1–MW8; owner approval for evaluation | **Done 2026-12-17; P2.** Product-builder Cebik spike across 18 segmentation/sensitivity cases; all deterministic, no refusals, no case within gamma tolerance; decision A (MoMWire-only experimental full-wave option), equivalent network remains product path; ADR-0069 and ADR-0036 amendment; no production code. See §GM1. |
| GM2 | Gamma domain geometry, feed/load, and schema | M | GM1 decision A; owner approval; ADR-0068 freeze exception | **Done 2026-12-18; P3.** `YagiMatchType.GAMMA`, rod diameter/capacitance fields, canonical split driven element/rod/connectors/series capacitor managed load, feed on connector, validation (including vertical geometry and DP/stacked rejection), schema 86 additive payload/migration, schema round-trip tests, and regenerated example container. No UI/solver/optimizer/report change yet. See §GM2. |
| GM4 | Gamma solver policy, gating, and result identity | S–M | GM2 done; owner approval | **Done 2026-12-18; P3.** Model-level MoMWire-only gamma gate, explicit `nec2c` rejection with no fallback, fixed junction-aligned gamma segmentation preserved through model quality, solver-switch result/comparison invalidation, and solver/basis/experimental metadata in results/reports/CSV. See §GM4. |
| GM3 | Gamma UI, scene, help, reports, and feed connection | M | GM4 done; owner approval | **Done 2026-12-18; P3.** Experimental gamma selector and conditional rod/spacing/diameter/capacitance fields, EN/ES help and manifest, canonical gamma scene/default view/summary, `FeedTopology.GAMMA` constructive detail/schematic and ADR-0036 implementation, design-summary/construction-sheet/PDF/ZIP/CSV rows, scene/report/help tests, and no schema or default-solver change. See §GM3. |
| GM5 | Gamma optimizer descriptor and numerical QA | M | GM2–GM4 | **Done 2026-12-18; P3.** Bounded rod length/spacing/diameter/capacitance variables with length, spacing, positive, and mast/guy collision constraints; fixed gamma segmentation; UI solver-policy gate; deterministic Cebik convergence/sensitivity QA; real `nec2c` rejection and optional MoMWire QA. See §GM5. |
| GM6 | Gamma evidence, docs, QA, and closure | S | GM2–GM5 | **Done 2026-12-18; P3.** Gamma evidence B for the Cebik published comparator and C for product geometry/optimizer (no A/accuracy claim); validation/evidence/user-guide/domain-model/roadmap/ADR/status docs; offscreen EN/ES × light/dark × 125%/150% QA; full gate; track closed with equivalent network as product path. See §GM6. |

The post-freeze six-family catalog wave (CW1-CW6, plus the CW0 reference
dossier) is complete in §Post-freeze catalog wave below. **CW0–CW6 are all
done; the bounded wave is closed.** The main queue table above remains the
active execution queue.

## Architecture quality and family-surface consolidation (AQ1–AQ10, opened 2026-12-10)

**Status:** **AQ1–AQ9 implemented 2026-12-11; AQ10 pilot confirmed, blocked on
the freeze exit.**
**Priority:** AQ10 P3. AQ9 extracted the hidden Sources tab and the folded-dipole
reporting builders; future per-family tabs/builders use the same extract-on-touch
pattern and are not a separate queue item. AQ10 starts only after the freeze exit
criteria and the confirmed pilot family (Cobweb). Do not start AQ10 as a
standalone big-bang refactor.

**Trigger:** the 2026-12-10 architecture review
([`archive/reviews/ARCHITECTURE_REVIEW_2026-12-10.md`](archive/reviews/ARCHITECTURE_REVIEW_2026-12-10.md))
found an ordered monolith with real ports and adapters, but with two large
UI dispatch points, duplicated engineering formulas, and stale current-state
documentation. The review did not run the suite or benchmarks and changed no
code. This track implements the review's recommended improvements with a
selective catalog freeze so the refactors happen against a stable 32-type
union.

**Measured starting point (2026-12-10):**

- `MainWindow` is 8,383 lines and 276 methods. `_select_design` has 29
  `isinstance` branches and 29 `set_parameters` calls. `_apply_fields` has 17
  repetitions of the same commit flow: 15 top-level branches, one nested
  13-type branch, and the fallback; the custom path is separate.
- `ResultsView` is 3,439 lines. `design_summary_rows` spans about 1,298 lines
  and `render_construction_sheet` about 1,898 lines.
- The parameter union has **32** classes: 31 non-custom classes plus
  `CustomAntennaParameters`. The catalog exposes 44 template routes over
  those classes, so a catalog count is not a parameter-type count.
- The duplicated formulas are SWR/reflection, LC resonance, inductive
  reactance, and Wilkinson branch impedance.
- `docs/ARCHITECTURE.md:427` still describes container 1/schema 77;
  `:444` describes the current container 2/schema 78; `:475` says the project
  has not shipped. `docs/ROADMAP.md:3` still says 0.19.0/PF3 planned.
- Current baseline: **5,881 passed, 1 skipped** on 2026-12-11; 5,882 tests
  collected. The review is indexed under `docs/README.md` "Reviews", so the
  docs-index test is green.

**Goal:** make a missing family surface fail fast and visibly, remove the
duplicated family dispatch from the main window, give each duplicated formula
one owner, and make the current-state documentation testable. This is an
architecture-quality track, not a product wave.

**Non-goals:** no DDD, CQRS, or microservices; no big-bang rewrite of
`MainWindow`, `ResultsView`, or reporting; no schema, container, report-format,
solver, or numerical-reference change; no new runtime dependency; no
performance track; no macOS work; no new antenna family during the freeze;
no UI-owned electromagnetic formulas; no new numerical reference without a
traceable source.

**Catalog freeze policy (recorded by AQ1):**

- Freeze new `AntennaDesignParameters` types, editors, geometry builders,
  schema payloads, and catalog routes for two release cycles.
- Allowed during the freeze: bug fixes, evidence/QA for existing families,
  UX, i18n, reporting, documentation, tests, and optimizers for existing
  families.
- A variant that reuses an existing parameter type, editor, and geometry
  without adding a new dispatch branch is allowed case by case.
- An owner-approved exception must pass the AQ3/AQ7 matrix and the existing
  family DoD before merge.
- Exit criteria: AQ1–AQ8 closed; the completeness matrix green for all 32
  types; the docs guard green; one release with no family-surface regression;
  `STATUS` in one screen; formulas single-sourced.
- After exit, AQ10 decides with a measured pilot family whether the
  layer-specific registries or a domain `FamilyDescriptor` are warranted.

**Owner decisions (2026-12-10):**

- **Maintainers:** one today; a second is possible but not planned. Build the
  completeness tests and ADR now; defer the `FamilyDescriptor` until AQ10.
- **Catalog:** the owner asked for a recommendation. This track adopts the
  selective two-cycle freeze above; confirm it in AQ1 before code.
- **`EditDipoleLength`:** recommended removal; the owner may keep it as a
  documented example instead. Record the final decision in AQ1/AQ8.
- **Documentation:** current state and history are separate; do not duplicate
  release history across docs.
- **Performance:** out of scope; measure only if a concrete regression
  appears.
- **macOS:** out of scope; keep Linux and Windows.
- **Schema:** no schema changes for family metadata; layer tables stay outside
  the persisted format.

**Cross-cutting validation for every AQ item:**

- `uv run ruff check .`
- `uv run ruff format --check .`
- `uv run mypy`
- `uv run mypy --config-file mypy_ui.ini`
- `NEC2C=... uv run pytest` (full gate; real `nec2c` integration where the
  item touches solver-adjacent behavior, otherwise the existing fast lane)
- Add tests proportional to the surface: domain, persistence/schema, UI
  offscreen, geometry, reporting, optimizer, estimator, and documentation.
- No new numerical reference, no invented value, no new dependency, no
  weakened CI gate, and no new platform skip.
- Manual QA only for the items that touch UI, geometry, or reports; use
  light/dark, EN/ES, and 125%/150% scaling for the touched surface.

**Track acceptance (exit criteria):**

1. AQ1–AQ8 are closed; AQ9/AQ10 have an explicit start condition or decision.
2. The family-surface matrix is green for all 32 types on domain, schema,
   optimizer, estimator, form binding, geometry, and reporting.
3. A deliberate new parameter type fails the matrix and mypy before it can
   ship.
4. `_select_design` and `_apply_fields` have no per-family copy; one form
   registry and one commit tail remain.
5. SWR/reflection, LC resonance, inductive reactance, and Wilkinson branch
   impedance each have one owner with tests.
6. The current-state docs guard is green; `ARCHITECTURE`, `ROADMAP`, and
   `STATUS` agree with the code constants.
7. The full gate is green and one release ships without a family-surface
   regression.
8. `CHANGELOG`, `STATUS`, and the ADR index are updated; no open follow-up
   remains except the deferred AQ9/AQ10 decisions.

### AQ1 — Architecture-quality ADR and catalog-freeze policy (P1, S)

**Status:** **done 2026-12-10.**
**Depends on:** none.
**Goal:** record the decisions that the rest of the track depends on so they
are not re-litigated per item.

**Scope:**

1. Add `docs/ADR/0068-family-surface-completeness-and-catalog-freeze.md` with:
   - the two-cycle selective freeze, allowed work, exceptions, and exit
     criteria;
   - the canonical family surfaces: parameter type, `antenna_type`,
     `AntennaFamily`, `template_id`, primary dimension, schema payload, form
     binding, geometry scene, reporting rows, estimator decision, and
     optimizer decision;
   - the completeness-matrix contract and the rule that a missing surface is a
     test failure, not a `TypeError`;
   - the `assert_never` rule for exhaustive unions and the documented
     exceptions for families without a single primary dimension;
   - the layer-specific registry rule: a domain manifest may describe domain
     metadata; schema payload classes stay in persistence; Qt widgets stay in
     UI; reporting labels stay in reporting; no cross-layer registry imports
     Qt or Pydantic into the domain;
   - the `FamilyDescriptor` decision rule: only after the AQ10 pilot, based on
     measured touch points, not speculation;
   - the `EditDipoleLength` decision (AQ8 removes it unless the owner records
     an explicit exception);
   - the documentation source-of-truth split: `STATUS` current, `CHANGELOG`
     history, `ROADMAP` direction, `AUTONOMOUS_BACKLOG` active queue,
     `ARCHITECTURE` current structure with historical sections marked.
   If 0068 is taken by the time this starts, use the next free ADR number and
   update the references in this track.
2. Add the ADR to the index and link it from this track and from AQ2/AQ3.
3. Record the freeze in `docs/ROADMAP.md` only as a short note that new family
   work is paused; do not rewrite the product roadmap.
4. Keep the 2026-12-10 review indexed under `docs/README.md` "Reviews" (done
   2026-12-10), or move it to `docs/archive/reviews/` and update the index.
   Link it from the ADR if it moves; keep the date reference if it is not
   committed.

**Tests and validation:**

- ADR numbering, index link, relative links, and the docs-index test pass after
  the review is moved or indexed.
- No code, schema, container, or numerical change; the full gate is not
  required for this slice, but the fast lane must stay green.
- Owner review of the freeze policy and exit criteria before AQ2 starts.

**Acceptance criteria:**

- ADR-0068 is accepted and indexed.
- The track's scope, priority, order, non-goals, and exit criteria are
  explicit.
- No implementation ambiguity remains for AQ2–AQ10.
- The review's recommendations and the owner's decisions on maintainers,
  catalog freeze, `EditDipoleLength`, docs, performance, macOS, and schema are
  recorded.

**Result (2026-12-10):** [`ADR-0068`](ADR/0068-family-surface-completeness-and-catalog-freeze.md)
is accepted and indexed; `ROADMAP.md` records the freeze; the review is indexed
under `docs/README.md` "Reviews"; the docs truth tests pass. No code, schema,
container, or numerical change.

### AQ2 — Exhaustive dispatch with `assert_never` (P1, S)

**Status:** **done 2026-12-10.**
**Depends on:** AQ1.
**Goal:** make a new parameter type fail static analysis at every exhaustive
dispatch instead of falling through to a runtime `TypeError`.

**Scope:**

1. `src/antennadesk/domain/antennas/design.py`:
   - `antenna_type_for` (`:118`) ends with `assert_never(parameters)`.
   - Keep `primary_dimension_m` (`:194`) and `with_primary_dimension` (`:242`)
     as documented unsupported cases: not every family has one primary
     dimension. Use a specific exception or a documented `None` path; do not
     pretend the union is exhaustive there.
2. `src/antennadesk/domain/antennas/family.py`:
   - `antenna_family` (`:87`) and `antenna_template_id` (`:155`) end with
     `assert_never(parameters)`.
3. `src/antennadesk/persistence/schema.py`:
   - `_payload_antenna_type` (`:1303`) ends with `assert_never(value)`.
   - `_parameters_from_domain` (`:1859`) ends with `assert_never(value)`.
   - Audit `_parameters_payload_class` (`:1375`); it is keyed by antenna-type
     string, so keep its explicit unknown-type `None` path and cover it in
     AQ3 instead of forcing `assert_never`.
4. Audit other exhaustive `isinstance` chains in `domain/`, `application/`,
   `persistence/`, and `reporting/`. Convert only when the union is genuinely
   exhaustive and there is no legitimate unsupported case.
5. Add a short comment at each `assert_never` referencing ADR-0068 and the
   surface it guards.

**Tests and validation:**

- New `tests/unit/domain/test_dispatch_exhaustiveness.py`:
  - use the AQ3 factories (or a temporary factory map) to call
    `antenna_type_for`, `antenna_family`, and `antenna_template_id` for all 32
    types and assert no `TypeError`;
  - assert `primary_dimension_m` returns a positive value or raises the
    documented exception for every type;
  - assert `_payload_antenna_type` accepts every supported payload and rejects
    an unknown payload with the documented error;
  - assert `_parameters_from_domain` maps every supported parameter type to
    its payload without falling through.
- Manual mypy proof: temporarily add a dummy member to the
  `AntennaDesignParameters` union on a scratch branch, run `uv run mypy`, and
  confirm every `assert_never` branch fails; revert the dummy. Record the
  result in the task notes.
- Existing domain/schema tests remain unchanged.

**Acceptance criteria:**

- All exhaustive dispatches use `assert_never`; the unsupported-primary-
  dimension path is documented and tested.
- A deliberate union extension fails mypy at each guarded dispatch.
- No runtime behavior change for the current 32 types.
- `uv run mypy` and `uv run mypy --config-file mypy_ui.ini` are clean.

**Result (2026-12-10):** `assert_never` guards added to `antenna_type_for`,
`antenna_family`, `antenna_template_id`, `_payload_antenna_type`, and
`_parameters_from_domain`. `_payload_antenna_type` now has an explicit
`LoopParametersPayload` branch; the old fallback silently returned loop for an
unhandled payload. `tests/support/family_factories.py` covers all 32 types and
`tests/unit/domain/test_dispatch_exhaustiveness.py` has 66 cases. A temporary
probe member added to `AntennaDesignParameters` failed mypy at the
`assert_never` guards in `design.py`, `family.py` (two functions),
`optimization/registry.py`, and `schema.py`; the probe was reverted. Full gate:
5,533 passed, 1 skipped in 562.78 s; both mypy passes are clean. No behavior
change for the current types.

### AQ3 — Family surface matrix: domain, schema, optimizer, estimator (P1, M)

**Status:** **done 2026-12-10.**
**Depends on:** AQ1; AQ2 soft.
**Goal:** one data-driven test that proves every parameter type has a decision
on the non-UI surfaces and that a new type cannot be forgotten.

**Scope:**

1. Add `tests/unit/domain/test_family_surface_matrix.py`. Keep the imports
   domain/persistence-only; if the schema/project fixtures make it too broad,
   split the schema round-trip into a sibling persistence test rather than
   creating a new test layer.
2. Define `PARAMETER_FACTORIES: dict[type[AntennaDesignParameters], Callable[[], AntennaDesignParameters]]`
   covering all 32 types. Assert
   `set(PARAMETER_FACTORIES) == set(get_args(AntennaDesignParameters))`; a new
   type without a factory fails before the surface assertions.
3. For each factory, assert:
   - `antenna_type_for(parameters)` returns a non-empty string;
   - `antenna_family(parameters)` returns a valid `AntennaFamily`;
   - `antenna_template_id(parameters)` returns a non-empty string;
   - `primary_dimension_m(parameters)` returns a finite positive value or the
     documented unsupported exception;
   - a minimal `Project` with the design round-trips through the schema and
     preserves the parameter type, antenna type, and required numeric fields;
   - `optimizer_availability(parameters)` returns exactly one of a descriptor
     or an explicit reason key, and never raises;
   - `supports_estimation(parameters)` returns a bool; when false,
     `estimator_type_for(parameters)` raises `UnsupportedEstimateError` with a
     non-empty reason.
4. Add variant sub-cases where one parameter class maps to multiple antenna
   types or templates: SCV half-square/bobtail, Biquad single/double,
   transmission-line doublet G5RV/ZS6BKW, and the end-fed presets that have
   distinct estimator decisions. Hexbeam per-band descriptor selection stays
   covered by the existing optimizer tests; the matrix uses the default
   availability.
5. Keep the matrix in the fast lane: no Qt, no solver, no network, no large
   pattern arrays. Use the existing project/schema fixtures and keep each
   payload minimal.
6. Fail messages must name the type and the missing surface, e.g.
   `VerticalParameters: missing optimizer decision`.

**Tests and validation:**

- The matrix itself; existing schema, optimizer, and estimator tests.
- Fast lane and full gate; mypy; no numerical reference.
- Confirm the matrix catches a deliberate omission: remove one factory entry
  or one optimizer decision on a scratch branch and verify the failure text;
  revert.

**Acceptance criteria:**

- All 32 types and the listed variants are covered.
- A new type without a factory or decision fails the matrix.
- Schema round-trip is green for every type; unknown payloads are rejected.
- The matrix is deterministic and runs in the fast lane.
- ADR-0068 is linked from the test module docstring.

**Result (2026-12-10):** Added
`tests/unit/domain/test_family_surface_matrix.py` (104 cases) and
`tests/unit/persistence/test_family_schema_matrix.py` (32 cases); the
unsupported-primary-dimension inventory moved to
`tests/support/family_factories.py`. All 32 types and the SCV/Biquad/doublet/
end-fed variants are covered. A deliberate missing factory failed the inventory
and the four per-type matrix cases; the probe was reverted. Full gate: 5,673
passed, 1 skipped in 569.71 s. No production change.

### AQ4 — MainWindow form registry and `_apply_fields` extraction (P1, M)

**Status:** **done 2026-12-10 (automated); manual visual smoke pending release
QA.**
**Depends on:** AQ1; AQ2; AQ3 soft.
**Goal:** remove the two largest per-family dispatch chains in `MainWindow`
without changing behavior or touching the domain, schema, or reporting.

**Scope:**

1. Define a small UI protocol and binding:
   - `ParameterForm` protocol with `set_parameters(parameters)` and
     `parameters()`;
   - `FormBinding(scroll: QWidget, form: ParameterForm)`;
   - `self._form_bindings: dict[type[AntennaDesignParameters], FormBinding]`
     built after all forms are created.
2. Register every type, including the multi-type forms:
   - `DipoleForm` for `DipoleParameters`, `FoldedDipoleParameters`, and
     `LoopParameters`;
   - `ScvForm` for the two SCV kinds;
   - `BiquadForm` for the two Biquad kinds;
   - `TransmissionLineDoubletForm` for G5RV/ZS6BKW;
   - `EndFedForm` for the preset variants;
   - the remaining family forms map one-to-one.
   Keep `CustomAntennaParameters` on the existing custom panel path.
3. Replace `_select_design` (`:2905`, 29 `isinstance` branches and 29
   `set_parameters` calls) with:
   - lookup by `type(design.parameters)`;
   - `self._design_stack.setCurrentWidget(binding.scroll)`;
   - `binding.form.set_parameters(design.parameters)`;
   - custom panel handled before the lookup.
4. Replace `_apply_fields` (`:3226`, 17 repetitions of the commit flow) with:
   - lookup by `type(previous_design.parameters)`;
   - `parameters = binding.form.parameters()`;
   - one `_commit_parameters(...)` helper that owns the invariant tail:
     `UpdateDipoleDesign`, project-name replace, result invalidation, loads
     and transmission-line refresh, `set_design`, geometry model, auto view,
     dirty state, title, actions, and height control.
   Keep the custom path and any genuinely special form behavior explicit.
5. Connect `changed` signals through the registry only if the connection order
   and semantics are identical; otherwise keep the explicit connections and
   use the registry only for selection and update. Do not change signal
   ordering or worker behavior.
6. Do not touch `ResultsView`, reporting, the solver, the schema, or the
   domain. This is a UI-internal refactor.

**Tests and validation:**

- New `tests/ui/test_main_window_form_matrix.py` with `pytest-qt`
  offscreen:
  - parameterized over all 32 types using the AQ3 factories;
  - for each type, create a minimal project/design, select it, and assert the
    expected stack widget is current and the form is populated;
  - call `apply_design()` or `_apply_fields()` and assert the project
    round-trips, no exception is raised, and the result invalidation matches
    the changed/unchanged contract;
  - cover the shared-form variants (Folded/Loop, SCV, Biquad, doublet,
    end-fed presets) and the custom panel;
  - assert a changed parameter invalidates the old result and an unchanged
    apply does not.
- Existing UI tests must pass unchanged.
- Manual smoke: dipole, Yagi, stacked Yagi, magnetic loop, and custom panel;
  light/dark and EN/ES. Scaling QA only if the refactor touches layout (it
  should not).

**Acceptance criteria:**

- `_select_design` and `_apply_fields` contain no per-family `isinstance`
  chain except the custom/special path.
- One form registry and one commit tail remain.
- The 32-type UI matrix is green; existing UI tests pass.
- Behavior is unchanged: project name, loads/TL overrides, invalidation,
  geometry, dirty state, title, actions, and height control.
- `MainWindow` line count drops materially; no new dependency or worker.

**Result (2026-12-10):** Added `ui/design_forms.py` (`ParameterForm`,
`FormBinding`, `form_binding`) and a 31-key registry. Dipole, folded dipole, and
loop share the wire form with its reset-sweep and fallback flags; the custom
panel remains separate. `_select_design` is now a registry lookup, and
`_apply_fields` is one custom branch plus `_commit_parameters`; `MainWindow`
dropped from 8,383 to 7,890 lines and one `UpdateDipoleDesign().execute`
remains. New `tests/ui/test_main_window_form_matrix.py` covers the registry
inventory, the shared wire form, and all 32 types through select/apply. The
main-window suite: 338 passed. Full gate: 5,679 passed, 1 skipped in 526.56 s.
Manual light/dark and EN/ES visual smoke remains in release QA; this refactor
does not change form layouts.

**Risks and mitigations:**

- Signal-order or side-effect regression: extract `_commit_parameters` first
  with the existing branches, verify the suite, then replace the chains.
- Shared forms with variant-specific fields: cover each variant in the matrix;
  keep the existing form tests.
- UI matrix runtime: keep fixtures minimal; if the full `MainWindow` matrix is
  slow, test the registry mapping in isolation and keep a representative
  end-to-end subset.

### AQ5 — Single-source formulas (P1, S–M)

**Status:** **done 2026-12-10.**
**Depends on:** AQ1; independent of AQ2–AQ4.
**Goal:** each duplicated engineering formula has one owner; the UI and
reporting only convert units and format.

**Scope:**

1. SWR and reflection:
   - `src/antennadesk/domain/measurement.py` (`reflection_coefficient`,
     `swr_for_impedance`) delegates to
     `src/antennadesk/domain/common/reflection.py`.
   - Keep the domain-specific function signatures. Decide the denominator-zero
     contract explicitly: `measurement` currently raises on `-Z0`, while
     `common.calculate_swr` returns infinity. Record the chosen contract and
     test the `-Z0`, open, short, and matched cases.
2. LC resonance:
   - `src/antennadesk/ui/dialogs/loads_dialog.py:257` calls
     `capacitance_for_resonance_f` from
     `src/antennadesk/domain/design/component_calculators.py`.
3. Inductive reactance:
   - `src/antennadesk/ui/widgets/vertical_form.py:376` and
     `src/antennadesk/ui/widgets/endfed_form.py:1138` call
     `inductive_reactance_ohm`; make the Hz/H conversion explicit at the UI
     boundary.
4. Wilkinson branch impedance:
   - Add `StackedYagiFeed.branch_impedance_ohm` to
     `src/antennadesk/domain/antennas/stacked_yagi.py:44` as
     `characteristic_impedance_ohm * sqrt(count)`.
   - Use it in `src/antennadesk/ui/widgets/stacked_yagi_form.py:882`,
     `src/antennadesk/reporting/design_summary.py:1436`, and
     `src/antennadesk/reporting/construction_sheet.py:1582,1654`.
   - Document that this is the ideal lossless branch impedance; the existing
     lossy network behavior is unchanged.
5. Add a short "formula ownership" note to `docs/ARCHITECTURE.md` or
   `docs/DOMAIN_MODEL.md`: the domain owns the formula; UI/reporting own units
   and presentation.

**Tests and validation:**

- Unit tests for the owner functions:
  - SWR = 1 at the reference impedance, infinity at open/short, finite and
    reciprocal for representative loads; explicit `-Z0` contract;
  - LC resonance identity and inverse functions;
  - inductive reactance scales linearly with frequency and inductance;
  - Wilkinson branch impedance for N = 2, 3, 4 and a non-50 Ω line.
- Update the UI/reporting tests to assert the displayed value matches the
  owner function, not a duplicated literal.
- Regression: a representative stacked-Yagi splitter report and a trap-load
  dialog case produce the same displayed values as before.
- No solver call is required for the formula tests; no new numerical
  reference.

**Acceptance criteria:**

- No duplicated SWR/reflection, LC, inductive-reactance, or Wilkinson formula
  remains in UI or reporting.
- The owner function is covered by unit tests and the displayed values match.
- The `-Z0` behavior is explicit and tested.
- Report/UI output is unchanged for existing fixtures.
- No numerical reference or solver change.

**Result (2026-12-10):** `measurement` delegates to `common.reflection`;
`calculate_swr` now reuses `calculate_reflection_coefficient` and keeps the
`-Z0` infinity contract, while the reflection coefficient still raises. The
trap dialog, vertical/end-fed coil Q, and Wilkinson displays use the domain
calculators; `StackedYagiFeed.branch_impedance_ohm(count)` and
`StackedYagiParameters.branch_impedance_ohm` replace the four copies. Added a
trap-model parity test and updated the UI/reporting tests to compare against
the owner values. Full gate: 5,537 passed, 1 skipped in 521.23 s.

### AQ6 — Documentation truth and CI guard (P1, S)

**Status:** **done 2026-12-10.**
**Depends on:** AQ1.
**Goal:** current-state documentation matches the code, and future drift is a
test failure instead of a review finding.

**Scope:**

1. Correct `docs/ARCHITECTURE.md`:
   - the paragraph at `:427` (container 1/schema 77) is stale; either mark it
     as historical container v1 or rewrite it to the current container 2/schema
     78 and link `DOMAIN_MODEL.md#schema-policy`;
   - the `:444` paragraph is current; keep it as the single current-format
     statement;
   - remove or rewrite "the project has not shipped to users" at `:475`;
     0.20.0 is published.
2. Correct `docs/ROADMAP.md`: the header still says 0.19.0/PF3 planned; update
   to 0.20.0 and PF3 closed, and state that new family work is paused by the
   selective freeze.
3. Add a current-state contract:
   - `docs/CURRENT_STATE.md` (or one fenced block in `STATUS.md`) with release,
     schema, container, test baseline, and last QA;
   - extend `tests/unit/test_documentation_truth.py` with the current-state
     check (or add a small `scripts/check_docs_state.py` if the test becomes
     unwieldy); it imports `__version__`, `SCHEMA_VERSION`, and
     `CONTAINER_VERSION`, and compares them with the current-state block;
   - do not scan historical sections for old version numbers; target the
     explicit block only;
   - run the guard in CI and add it to the release checklist;
   - index `docs/CURRENT_STATE.md` in `docs/README.md` if it is a new file, or
     keep the block inside the already-indexed `STATUS.md`.
4. Slim `docs/STATUS.md` to one screen: current release, schema, track, next
   action, and links. Move older release notes to `docs/archive/releases/`.
   Keep `CHANGELOG.md` as the canonical release history.
5. Move closed backlog items to `docs/archive/backlog/`; keep only open,
   blocked, and deferred items in the active queue. Do not delete history.
6. When the track closes, move the review to `docs/archive/reviews/`, update
   the "Reviews" entry in `docs/README.md`, and link the archived document from
   ADR-0068. Keep `test_docs_index_lists_every_current_document` green.

**Tests and validation:**

- Extend `tests/unit/test_documentation_truth.py` rather than creating a new
  docs test module; it already checks schema claims and the docs index. Add
  the current-state release/container/schema check there, or add a standalone
  `scripts/check_docs_state.py` only if the test becomes unwieldy.
- The docs guard test/script, plus the existing docs link check.
- Fast lane and full gate; no code/schema behavior change.
- Dry-run the release checklist with the guard enabled.
- Confirm a deliberate version mismatch fails the guard with the expected
  message; revert.

**Acceptance criteria:**

- `ARCHITECTURE`, `ROADMAP`, and `STATUS` agree with the code constants.
- The docs guard is green and fails on a deliberate mismatch.
- `STATUS` is one screen; closed material is archived; `CHANGELOG` remains the
  history.
- The review is archived or explicitly linked, not left as an unowned root
  document.
- No historical version reference is rewritten or lost.

**Result (2026-12-10):** `ARCHITECTURE.md` now has one current-format statement
(container 2/schema 78), the stale container 1/schema 77 paragraph is gone, the
"not shipped" claim is removed, and the v1 read-compatibility/migration note is
explicit. `ROADMAP.md` is 0.20.0/PF3 closed and the PF3 heading is marked
closed. `STATUS.md` is one screen with a guarded current-state block; its
800-line history moved to
[`archive/STATUS_HISTORY_2026-12-10.md`](archive/STATUS_HISTORY_2026-12-10.md),
and 78 completed queue rows moved to
[`archive/backlog-completed-2026-12-10.md`](archive/backlog-completed-2026-12-10.md).
Added the current-state constants guard, the stale-architecture-claims guard,
and the roadmap-header guard, plus a release-checklist step. A deliberate
schema mismatch in the current-state block failed the guard (77 vs 78); the
probe was reverted. Full gate: 5,676 passed, 1 skipped in 583.21 s. No
production change.

### AQ7 — Geometry and reporting surface matrix (P2, M)

**Status:** **done 2026-12-11 (automated); manual report sample pending release
QA.**
**Depends on:** AQ3; AQ4.
**Goal:** extend the completeness matrix to the canonical scene and reporting
surfaces without a big-bang reporting rewrite.

**Scope:**

1. Geometry:
   - for every type, build a minimal valid model and assert
     `ui/geometry/builder.py` produces a non-empty scene, canonical wires, no
     synthetic replacement shape, and a default view;
   - reuse the existing scene-contract and default-view tests/fixtures;
   - use offscreen Qt only where the builder requires it; prefer pure builder
     functions for the matrix.
2. Reporting:
   - for every type, assert `design_summary_rows` returns non-empty rows and
     `render_construction_sheet` produces a non-empty, finite result without
     exceptions or missing labels;
   - use the existing report fixtures; do not add a new report format.
3. Cross-surface invariants:
   - when `primary_dimension_m` is defined, the summary's primary dimension
     matches it;
   - the antenna-type label matches `antenna_type_for`;
   - the family label matches `antenna_family`.
4. Extract per-family row builders only where the matrix exposes duplication or
   when a later change touches the file; do not rewrite the reporting modules
   as part of this item.

**Tests and validation:**

- The expanded matrix; existing scene and report tests; offscreen UI.
- Representative manual smoke: one report per family group; light/dark and
  EN/ES for the touched sample.
- No solver, schema, report-format, or numerical change.

**Acceptance criteria:**

- All 32 types are covered by geometry and reporting assertions, or have an
  explicit unsupported reason recorded in the matrix.
- No type produces an empty scene, a synthetic replacement, or empty report
  rows silently.
- Existing report output is unchanged for the current fixtures.
- The matrix remains deterministic and reasonably fast.

**Result (2026-12-11):** Added
`tests/ui/geometry/test_family_matrix.py` (all 32 types through
`build_scene`: non-empty canonical polylines, feed marker, finite points,
family label in the summary) and
`tests/unit/reporting/test_family_report_matrix.py` (all 32 types through
`design_summary_rows` and `render_construction_sheet`: Type/Frequency rows,
non-empty sheet, and the primary dimension present for supported types). No
production change and no per-family row extraction was needed. Full gate:
5,681 passed, 1 skipped in 579.81 s. The representative report visual smoke
remains in release QA; no report format changed.

### AQ8 — Dead-code cleanup and `EditDipoleLength` decision (P2, S)

**Status:** **done 2026-12-11.**
**Depends on:** AQ1.
**Recommended decision:** remove `EditDipoleLength`; the owner may record an
explicit exception in ADR-0068 instead.

**Scope:**

1. `EditDipoleLength`:
   - remove `src/antennadesk/application/use_cases/edit_dipole_length.py` and
     its export;
   - migrate `tests/acceptance/test_phase1_flow.py` and
     `tests/unit/application/test_use_cases.py` to `UpdateDipoleDesign`;
   - remove it from `docs/ARCHITECTURE.md:21`; do not rewrite ADR-0005 or
     historical CHANGELOG entries;
   - add a "Removed" line to the next `CHANGELOG` release.
   - If the owner keeps it: mark it `legacy/example` in the docstring, state
     that the UI does not use it, and add a contract test. The default
     recommendation is removal.
2. `OPTIMIZER_REASON_KEYS`:
   - it is currently unused; either remove the set and the unused
     `_REASON_PENDING`/`_REASON_UNSUPPORTED` constants, or use the set in a
     test that every user-visible reason key has EN/ES translation. Prefer the
     test if the keys are user-visible.
3. Custom-antenna no-op:
   - replace `max(conductivity_s_per_m * 0.0 + 0.001, 0.001)` in
     `src/antennadesk/ui/dialogs/custom_antenna_dialog.py:338` with `0.001`
     and a comment explaining the minimum radius, or implement the intended
     conductivity-derived minimum. No fake expression.

**Tests and validation:**

- Full application/acceptance tests after the `EditDipoleLength` migration.
- If the reason-key set is kept, an i18n completeness test for the keys.
- No behavior change except the removal; no solver/schema/report change.
- Docs link check.

**Acceptance criteria:**

- No production use case without a consumer remains, or the exception is
  documented and tested.
- No unused public reason-key set remains.
- The custom-antenna radius expression is honest and commented.
- Tests and docs are updated; the next CHANGELOG records the removal.

**Result (2026-12-11):** Removed `EditDipoleLength` and migrated the phase-1
acceptance and unit tests to `UpdateDipoleDesign`; removed it from the
architecture use-case list and added the CHANGELOG `Removed` entry.
`OPTIMIZER_REASON_KEYS` is now used by an EN/ES translation test, including the
formatted frequency-mismatch key. Replaced the custom-antenna
`conductivity * 0.0 + 0.001` no-op with a fixed 0.001 m starting radius and a
comment. Full gate: 5,682 passed, 1 skipped in 568.65 s. No solver, schema,
container, report-format, or numerical change.

### AQ9 — ResultsView and reporting extract-on-touch (P3, L, done)

**Status:** **done 2026-12-11.** Raw, Smith, Measurements, Currents,
Diagnostics, Bands, Pattern, Impedance/SWR, and the hidden Sources tab are
extracted; the folded-dipole summary/construction builders are in a dedicated
reporting module. AQ1–AQ8 are green. Future per-family tabs/builders use the
same extract-on-touch pattern and are not a separate queue item. Do not start a
standalone big-bang refactor.
**Depends on:** AQ4; AQ7; a concrete feature/defect trigger for each further
slice.
**Goal:** reduce the god-widget/god-function risk without a big-bang rewrite.

**Scope:**

1. `src/antennadesk/ui/widgets/results_view.py` (659 lines after AQ9):
   - extract one tab at a time (Impedance, SWR, Smith, Pattern, 3D, Currents,
     Bands, Measurements, Export) into a widget/controller with a narrow
     interface;
   - the parent keeps tab composition and shared result state;
   - start with the tab with the highest churn or the one the triggering
     feature touches; record the slice in the backlog and CHANGELOG.
2. `src/antennadesk/reporting/design_summary.py` and
   `src/antennadesk/reporting/construction_sheet.py`:
   - extract per-family row builders into separate modules;
   - share computed domain facts, not labels or formatting;
   - keep the report format and numeric output unchanged.
3. Add unit tests per extracted tab/builder and offscreen UI tests for the
   touched tab.

**Non-goals:** no full ResultsView rewrite; no new report format; no
solver/domain/schema change; no visual redesign.

**Tests and validation:**

- Unit tests per extracted slice; existing ResultsView/report tests.
- Offscreen UI; manual light/dark, EN/ES, and scaling for the touched tab.
- Full gate.

**Acceptance criteria:**

- Each extracted slice is independently testable and has a narrow interface.
- Parent line/method count drops; existing behavior and report output are
  unchanged.
- No big-bang rewrite; the slice is tied to a real feature/defect.

**Result (2026-12-11, first slice):** Added
`src/antennadesk/ui/widgets/results_raw_tab.py`; `ResultsView` now delegates
raw input/output rendering, fixed-font scaling, labels, tooltips, and
accessibility to `RawTab`. Removed the raw-tab construction, `_make_text_view`,
and the raw-font loops from `ResultsView`. Added
`tests/ui/test_results_raw_tab.py` and updated the help test. Targeted
ResultsView/help/font/units tests: 88 passed. Full gate: 5,684 passed, 1
skipped in 565.13 s. No report-format, domain, schema, or numerical change.

**Result (2026-12-11, second slice):** Added
`src/antennadesk/ui/widgets/results_smith_tab.py`; `SmithTab` owns the Smith
planes, frequency/measurement selectors, feed-line and matching previews,
exports, labels, help, and accessibility. `ResultsView` delegates the Smith
surface while keeping the shared result state and temporary private aliases for
the existing tests. Added `tests/ui/test_results_smith_tab.py`; updated the
dialog monkeypatch to the new module. `ResultsView` dropped from 3,439 to 2,822
lines. Targeted ResultsView/help/font/units tests: 103 passed. Full gate:
5,687 passed, 1 skipped in 584.24 s. No report-format, domain, schema, or
numerical change.

**Result (2026-12-11, third slice):** Added
`src/antennadesk/ui/widgets/results_measurements_tab.py`; `MeasurementsTab` owns
the selector, metric, edit/delete/sessions/compare/tune signals, comparison
table, plot and cursor, resonance readout, and uncertainty card.
`ResultsView` delegates through temporary private aliases and forwards the tab
signals. Added `tests/ui/test_results_measurements_tab.py`; updated the
ResultsView/help tests. `ResultsView` dropped from 2,822 to 2,281 lines.
Targeted ResultsView/help/font/units tests: 93 passed. Full gate: 5,689 passed,
1 skipped in 584.50 s. No report-format, domain, schema, or numerical change.
The remaining tabs wait for a named feature/defect trigger.

**Result (2026-12-11, fourth slice):** Added
`src/antennadesk/ui/widgets/results_currents_tab.py`; `CurrentsTab` owns the
frequency selector, segment-magnitude plot, feed marker, cursor, font/theme,
and help. `ResultsView` delegates through temporary private aliases. Added
`tests/ui/test_results_currents_tab.py`. `ResultsView` dropped from 2,281 to
2,194 lines. Targeted ResultsView/help/font tests: 88 passed. Full gate:
5,691 passed, 1 skipped in 618.48 s. No report-format, domain, schema, or
numerical change.

**Result (2026-12-11, fifth slice):** Added
`src/antennadesk/ui/widgets/results_diagnostics_tab.py`; `DiagnosticsTab` owns
the decision metrics, confidence card, result summary, gain summary, and
diagnostics table, and receives the selected pattern frequency from
`ResultsView` as context. `CONFIDENCE_TOPICS` is re-exported for compatibility.
Added `tests/ui/test_results_diagnostics_tab.py`. `ResultsView` dropped from
2,194 to 1,881 lines. Targeted ResultsView/confidence/help/font tests: 91
passed. Full gate: 5,693 passed, 1 skipped in 580.13 s. No report-format,
domain, schema, or numerical change. The remaining tabs wait for a named
feature/defect trigger.

**Result (2026-12-11, sixth slice):** Added
`src/antennadesk/ui/widgets/results_bands_tab.py`; `BandsTab` owns the summary
table, row selection, double-click activation, headers, and help, while
`BandBar` owns the band label and selector above the tabs. `ResultsView` keeps
tab insertion/removal and result coordination and delegates through temporary
private aliases. Added `tests/ui/test_results_bands_tab.py`.
`ResultsView` dropped from 1,881 to 1,784 lines. Targeted
ResultsView/help/main-window/font tests: 176 passed. Full gate: 5,696 passed,
1 skipped in 602.35 s. No report-format, domain, schema, or numerical change.
The remaining tabs wait for a named feature/defect trigger.

**Result (2026-12-11, seventh slice):** Added
`src/antennadesk/ui/widgets/results_pattern_tab.py`; `PatternTab` owns the
frequency/cut controls, azimuth and elevation cuts, polar views, 3D lobe,
polarization charts, metric summary, radial scale, overlay controls, camera
forwarding, and pattern image rendering. `ResultsView` keeps band/result
coordination and delegates through temporary private aliases. Added
`tests/ui/test_results_pattern_tab.py`. `ResultsView` dropped from 1,784 to
1,040 lines. Targeted ResultsView/pattern/main-window/help/font tests: 249
passed. Full gate: 5,699 passed, 1 skipped in 697.90 s. No report-format,
domain, schema, or numerical change. The remaining tabs wait for a named
feature/defect trigger.

**Result (2026-12-11, eighth slice):** Added
`src/antennadesk/ui/widgets/results_impedance_tab.py`; `ImpedanceTab` owns the
frequency table, impedance and SWR charts, cursors, bounded marker layers,
resonance readout, band-edge guides, and the raw matching-network context
menu. `marker_indices` and `DEFAULT_MARKER_LIMIT` are re-exported for
compatibility. Added `tests/ui/test_results_impedance_tab.py`. `ResultsView`
dropped from 1,040 to 711 lines. Targeted ResultsView/matching/help/theme/font
and main-window tests: 219 passed. Full gate: 5,701 passed, 1 skipped in
667.70 s. No report-format, domain, schema, or numerical change.

**Result (2026-12-11, ninth slice and closure):** Added
`src/antennadesk/ui/widgets/results_sources_tab.py`; `SourcesTab` owns the
hidden table, headers, note, visibility result, accessibility help, and scaled
font handling. `ResultsView` delegates and keeps compatibility aliases for the
existing test. `ResultsView` dropped from 711 to 659 lines. Added
`tests/ui/test_results_sources_tab.py`. Extracted the folded-dipole summary and
construction builders into `reporting/folded_dipole_reporting.py`, with shared
length/note formatting in `reporting/formatting.py`; both shared report
functions delegate to it. Added
`tests/unit/reporting/test_folded_dipole_reporting.py`; the full reporting
matrix and localization tests remain green. Future per-family tabs/builders
use the same extract-on-touch pattern; no standalone reporting rewrite remains.
Targeted ResultsView/reporting tests: 277 passed. Offscreen Sources check:
light/dark, EN/ES, and 125%/150% scaling passed. Full gate: 5,881 passed, 1
skipped in 590.02 s. No report-format, domain, schema, numerical, or
solver change.

### AQ10 — FamilyDescriptor decision and pilot (P3, M–L, pilot done)

**Status:** **slice 8 done 2026-12-14; decision recorded.** AQ1–AQ9 are green,
0.21.0 is published, the freeze is closed, and 0.22.0 ships the Cobweb pilot.
The measured touch points are recorded below; the decision is GO for bounded
per-layer registries, not a cross-layer descriptor. Slice 1 implements the
domain metadata manifest, the schema payload table, and the main-window form
panel registry. Slice 2 adds the reporting builder registry and extracts the
Cobweb builders. Slice 3 registers the SCV, Beverage, Biquad, Ringo, and
J-pole builders. Slice 4 registers the loaded dipole, fan dipole, doublet, and
Zepp builders. Slice 5 registers the vertical, inverted-L, inverted-V, and
Flower Pot builders. Slice 6 registers the dipole, trap dipole, T2FD, OCFD,
magnetic loop, and loop builders. Slice 7 registers the Hexbeam, trap Yagi,
quad beam, and Moxon builders. Slice 8 registers the discone, log-periodic, and
phased-vertical builders; shared families remain extract-on-touch.
**Depends on:** AQ1–AQ9 exit criteria; one release after the freeze (met by
0.21.0); the freeze exit declaration (met 2026-12-12); the CW0 Cobweb reference
package and the CW1 pilot.
**Goal:** decide with measured data whether a central descriptor or
layer-specific registries are worth building.

**Scope:**

1. Add **one** pilot family after the freeze, using the new checklist and the
   AQ3/AQ7 matrix. This is the only allowed new family until the decision is
   recorded.
2. Measure:
   - files changed and lines changed per surface;
   - number of mechanical dispatch points;
   - new tests and fixtures;
   - review time and defects found by the matrix;
   - comparison with the pre-freeze baseline of 7+ mechanical touch points.
3. Decision:
   - if the pilot touches 4 or fewer mechanical points and the matrix catches
     omissions, keep the per-layer tables; do not build a descriptor;
   - if the pilot still touches 5 or more and the work is error-prone,
     implement layer-specific registries:
     - `domain/antennas/family_manifest.py` for domain metadata and variant
       functions;
     - a local payload table in `persistence/schema.py`;
     - a local form binding table in `ui`;
     - per-family reporting builders.
   - do not create a single cross-layer descriptor that imports Qt or
     Pydantic into the domain.
4. Record the decision in ADR-0068 (amendment) or a new ADR, including the
   measured touch points and rejected alternatives.

**Tests and validation:**

- The pilot family's full DoD: scene contract, default view, both catalog
  routes, estimator, optimizer descriptor/availability, schema round-trip,
  reports, EN/ES help, tests, and evidence.
- The AQ3/AQ7 matrix green with the pilot included.
- Full gate and manual QA for the pilot's UI/report surfaces.

**Acceptance criteria:**

- A documented go/no-go decision with measured touch points.
- If go: the layer-specific design is accepted, bounded, and tested.
- If no-go: the rationale and the measured data are recorded; no speculative
  refactor.
- The freeze exits cleanly and the next product decision is explicit.

**Measured pilot result (2026-12-12):** Cobweb touched 60 files and about
1,874 insertions / 86 deletions, with more than 20 mechanical dispatch points
across domain, schema, UI, geometry, reporting, estimator, optimizer, and
evidence. **Decision: GO** for the bounded layer-specific registries. Do not
build a cross-layer descriptor that imports Qt or Pydantic into the domain.
Slice 1 (2026-12-13) implements the domain metadata manifest, schema payload
table, and main-window form panel registry. Slice 2 (2026-12-14) adds the
reporting builder registry and the Cobweb extraction. Slice 3 registers the
SCV, Beverage, Biquad, Ringo, and J-pole builders. Slice 4 registers the loaded
dipole, fan dipole, doublet, and Zepp builders. Slice 5 registers the vertical,
inverted-L, inverted-V, and Flower Pot builders. Slice 6 registers the dipole,
trap dipole, T2FD, OCFD, magnetic loop, and loop builders. Slice 7 registers
the Hexbeam, trap Yagi, quad beam, and Moxon builders. Slice 8 registers the
discone, log-periodic, and phased-vertical builders; the remaining reporting
families stay on the extract-on-touch path.

### Order and effort summary

| Order | ID | Priority | Size | Depends on | Why now |
|---:|---|---|---|---|---|
| 1 | AQ1 | P1 | S | none | Records the freeze and the contract before code changes |
| 2 | AQ2 | P1 | S | AQ1 | Cheapest static guard; unlocks safe union changes |
| 3 | AQ5 | P1 | S–M | AQ1 | Independent correctness win; can run in parallel |
| 4 | AQ3 | P1 | M | AQ1; AQ2 soft | Turns missing surfaces into test failures |
| 5 | AQ6 | P1 | S | AQ1 | Independent docs truth; can run in parallel |
| 6 | AQ4 | P1 | M | AQ1; AQ2; AQ3 soft | Removes the two largest UI dispatch chains |
| 7 | AQ7 | P2 | M | AQ3; AQ4 | Extends the matrix to geometry/reporting |
| 8 | AQ8 | P2 | S | AQ1 | Removes dead surface after the policy is set |
| 9 | AQ9 | P3 | L | AQ4; AQ7; feature touch | **Done 2026-12-11:** all tabs, hidden Sources, and folded reporting extracted |
| 10 | AQ10 | P3 | M–L | AQ1–AQ9 exit; pilot family | **Pilot confirmed:** Cobweb; starts after the freeze |

**Effort:** AQ1–AQ6 are roughly one working week for a solo maintainer with
the tests; AQ7–AQ9 add another 2–3 days; AQ10 is a pilot plus a decision. Do
not compress the P1 wave by skipping the matrix or the manual mypy proof.

### Risks and mitigations

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| `MainWindow` regression from the form registry | Medium | Medium | Extract `_commit_parameters` first, keep behavior identical, run the 32-type UI matrix and existing UI tests; manual smoke |
| Matrix fixtures drift from the union | Medium | Medium | Assert the factory map equals `get_args(AntennaDesignParameters)`; a new type without a fixture fails |
| `assert_never` false positive for a legitimate unsupported case | Low | Low | Apply only to exhaustive unions; keep `primary_dimension_m` and unknown schema strings as documented exceptions |
| Docs guard brittle against historical references | Medium | Low | Guard one explicit current-state block; never scan historical sections; test the mismatch path |
| Formula consolidation changes edge-case behavior | Low | Medium | Decide the `-Z0` contract explicitly; parity/identity tests; no numerical reference change |
| Scope creep into new families during the freeze | Medium | Medium | AQ1 records the freeze and the exception process; AQ10 is the only new-family path |
| UI matrix too slow for the fast lane | Medium | Low | Keep fixtures minimal; test the registry in isolation and keep a small end-to-end subset |
| Solo-maintainer capacity | High | Medium | P1 first; AQ9/AQ10 deferred; each item independently shippable |

### Likely files

- `docs/ADR/0068-family-surface-completeness-and-catalog-freeze.md` (new)
- `docs/ARCHITECTURE.md`, `docs/ROADMAP.md`, `docs/STATUS.md`,
  `CHANGELOG.md`, `docs/README.md`
- `docs/CURRENT_STATE.md` (new) and `scripts/check_docs_state.py` (new)
- `src/antennadesk/domain/antennas/design.py`
- `src/antennadesk/domain/antennas/family.py`
- `src/antennadesk/domain/antennas/stacked_yagi.py`
- `src/antennadesk/domain/measurement.py`
- `src/antennadesk/domain/common/reflection.py`
- `src/antennadesk/domain/design/component_calculators.py`
- `src/antennadesk/persistence/schema.py`
- `src/antennadesk/ui/main_window.py`
- `src/antennadesk/ui/dialogs/loads_dialog.py`
- `src/antennadesk/ui/dialogs/custom_antenna_dialog.py`
- `src/antennadesk/ui/widgets/vertical_form.py`
- `src/antennadesk/ui/widgets/endfed_form.py`
- `src/antennadesk/ui/widgets/stacked_yagi_form.py`
- `src/antennadesk/reporting/design_summary.py`
- `src/antennadesk/reporting/construction_sheet.py`
- `src/antennadesk/application/use_cases/edit_dipole_length.py` (removal)
- `tests/unit/domain/test_dispatch_exhaustiveness.py` (new)
- `tests/unit/domain/test_family_surface_matrix.py` (new)
- `tests/ui/test_main_window_form_matrix.py` (new)
- `tests/unit/test_documentation_truth.py` (extend) or the docs guard script
- `tests/acceptance/test_phase1_flow.py`, `tests/unit/application/test_use_cases.py`

## PF1 — ZIP project container and honest size contract

**Status:** **closed 2026-11-24** after manual validation of the incident-scale
project. Slice 1 landed 2026-11-20; lazy open, save/compact by copying entries,
`PreparedProject`, and design-only recovery/save followed. **Priority:** P0
reliability, independent of the antenna waves.

**Motivation:** On 2026-11-20 a 56.9 MB compressed project (409.1 MB expanded)
was written successfully but could not be reopened. `JsonProjectRepository`
rejected the expanded payload at 256 MiB, while `write_payload()` checked only
the 64 MiB compressed limit. The project held six 68 MB runs: each had five 1°
patterns (47.7 MB) and 20.2 MB of raw NEC output; the design itself was 3.5 KB.
At the observed 7.19:1 compression ratio the effective compressed limit was
about 35.6 MB, so the 64 MB check was not a safe proxy for the expanded limit.
This is a save/load contract violation, not a solver or validation failure.

**Slice 1 landed 2026-11-20:** the gzip envelope is replaced by a deterministic
ZIP container (container 1, schema 59) with separate project, design, run,
raw-text, and optimization entries; per-entry, total, manifest, path, and
entry-count limits are enforced on save and load; CRC32/SHA-256 are verified
through bounded reads; writes are atomic; gzip, plain JSON, and schema < 59 are
rejected; and the example is regenerated. **Slice 2 started:** opening uses a
manifest-indexed `ProjectSession` that loads metadata/designs eagerly and runs
on demand, a failed oversized open offers design-only recovery, and
“Save design only” writes metadata/designs without runs or optimizations.
`PreparedProject` now carries the payload, compressed/expanded sizes, entry
count, and limits. Saving and compaction copy unchanged run entries from the
source container and serialize only new runs; they reopen the session after
writing. PF2 (streaming write) is done 2026-11-27; PF3 (pattern-level lazy
loading) is deferred because it requires a pattern-entry ADR and a
container/schema change. PF1's container and save/load contract stay unchanged.
See [ADR-0050](ADR/0050-zip-project-container.md).

**Scale benchmark (2026-11-21):** `scripts/benchmark_project_io.py` generated
four runs with five 2° patterns and 8 MB of raw text each (118 MB expanded,
1.1 MB container). Each operation ran in its own process:

| Step | Time | Peak RSS |
|---|---:|---:|
| open (lazy) | 0.00 s | 41 MB |
| select one run | 3.75 s | 682 MB |
| save (materialized) | 32.8 s | 1,614 MB |
| save (copy entries) | 1.25 s | 174 MB |
| compact (materialized) | 19.3 s | 1,524 MB |
| compact (copy entries) | 0.33 s | 84 MB |
| save design only | 0.01 s | 40 MB |

The remaining cost is the selected run itself: one 2° run with five patterns
still allocates about 400 MB of domain objects. Pattern-level lazy loading is a
separate future decision; the save/compact path no longer multiplies that cost
by the full history. PF2 later reduced the copy-entry save/compact rows to
45 MB; see §PF2.

**Goal:** replace the single gzip JSON envelope with a versioned ZIP container
whose entries can be validated, loaded, and pruned independently; enforce one
set of limits on both save and load; never write a project the application
cannot reopen; keep one portable `.antennadesk` file and atomic saves.

**Non-goals:** no backward compatibility with the gzip/plain-JSON project
format or schema 59; no solver, antenna-model, or numerical-reference change;
no binary pattern store or sidecar database in this item; PF3 covers splitting
pattern data into separate validated entries if that is still needed after the
container lands.

### Container format (container version 1, schema version 63)

```text
manifest.json
project.json
designs/<design-id>.json
runs/<run-id>.json
runs/<run-id>.raw-input.txt        (optional)
runs/<run-id>.raw-output.txt       (optional)
optimizations/<design-id>.json
```

- `project.json`: project metadata, shared feed/matching/balun settings, band
  plans, measurements, journal, installation profiles, construction/BOM
  records. Small.
- `designs/<id>.json`: one `DesignVariant` payload per design: parameters,
  canonical antenna snapshot, provenance, band plan, and optimization summary.
  This lets the UI open the selected design without touching run payloads.
- `runs/<id>.json`: one `SimulationRunPayload` with normalized
  frequencies/currents/patterns and **no raw solver text**. One entry per
  retained run.
- `runs/<id>.raw-input.txt` and `.raw-output.txt`: optional raw solver text as
  separate entries, so it can be pruned or omitted without rewriting the
  normalized result. Persist raw output only when explicitly requested or for
  the latest run; default it off for older runs.
- `optimizations/<design-id>.json`: optimization summaries/history per design.
- `manifest.json` holds `format: "antennadesk.project"`, `container_version`,
  `schema_version`, `project_id`, `application_version`, timestamps, an entry
  table (`path`, `kind`, `uncompressed_bytes`, `compressed_bytes`, `crc32`,
  `sha256`), and retention metadata (latest single run, latest batch id/runs).
  Use `extra="forbid"`.
- Entry paths are relative POSIX names: no leading slash, no `..`, no
  backslash, no drive/colon, no NUL, maximum 255 bytes. Reject duplicate names
  and case-insensitive collisions. Reject directories not listed in the
  manifest, symlinks, encrypted entries, unsupported compression, and unknown
  entries.
- Write deterministically: sorted entry order, fixed ZIP timestamps, compact
  JSON, `ZIP_DEFLATED` level 6. An entry that is already compressed may use
  `ZIP_STORED`; do not double-compress.

### Limits and validation

Keep one source of truth in `application/project_limits.py`:

```text
MAX_CONTAINER_BYTES              = 64 MiB   # compressed on-disk
PROJECT_SIZE_WARNING_BYTES       = 32 MiB
MAX_PROJECT_UNCOMPRESSED_BYTES   = 256 MiB  # sum of entry payloads
MAX_MANIFEST_BYTES               = 1 MiB
MAX_ENTRY_BYTES                  = 64 MiB   # one JSON entry
MAX_ENTRIES                      = 10_000
MAX_PATH_BYTES                   = 255
```

- `MAX_ENTRY_BYTES` fits the current normalized run (~47.7 MB); raw text is a
  separate ~20.2 MB entry. If a future run exceeds it, split pattern snapshots
  into `runs/<id>/patterns/<n>.json`; never raise the total silently.
- Do not trust the manifest's declared sizes. Read each entry through a bounded
  stream, stop at the limit + 1, and verify the actual uncompressed byte count
  and CRC32/SHA-256. Reject early if the manifest totals exceed the limits.
  This is also the zip-bomb guard.
- A manifest with more than `MAX_ENTRIES`, an entry path outside the
  whitelist, or a manifest/ZIP entry mismatch is invalid.

### Save/load contract

- **Implemented:** immutable `PreparedProject` with `compressed_bytes`,
  `expanded_bytes`, `entry_count`, and `limits`. Production values carry a
  `PreparedSpool`; the small in-memory `payload` compatibility path remains for
  callers that already hold bytes. `ProjectRepository.prepare_payload()`
  returns it; `write_payload(path, prepared)` streams it atomically.
- `prepare_payload()` stages entries in a bounded spool, sums the uncompressed
  bytes, and raises `ProjectTooLargeError` **before** the final replace if any
  compressed, expanded, entry, count, or path limit is exceeded. A successful
  `save()` must always produce a file that `load()` accepts; the round-trip
  invariant test covers the streaming path.
- Write to a temporary file in the destination directory, `fsync`, then
  `os.replace`; never leave a partial `.antennadesk`. Keep the previous file
  intact on failure.
- `load()` reads `manifest.json`, `project.json`, and the latest retained run
  (or the selected design's latest run) for the initial session. Older runs
  and optimizations are loaded on demand through a `ProjectResultStore` or
  application-level `ProjectSession`. The domain `Project` remains immutable;
  the session caches materialized runs by id and releases them when no longer
  needed.
- Opening a project with N large runs must not materialize N far-field arrays.
  Acceptance: peak memory scales with the project plus the selected run, not
  with total history; a generated 6 × 68 MB project opens under the existing
  256 MiB expanded limit after compaction and within a documented memory
  budget.
- Update every `prepare_payload`/`serialized_size` call site together:
  `SaveProject`, `ProjectIO`, bundle export/import, and recovery. No caller may
  write raw bytes that bypass the limit check.
- Legacy input: `load()` rejects gzip/plain JSON and schema < 59 with a clear
  `ProjectFormatError("unsupported legacy project format")`. Do not add a
  58→59 migration. Delete the gzip/plain-JSON branches and their tests. The one
  pre-container file from the incident is recovered out-of-band; it is not a
  supported input.

### Retention, UI, and recovery

- Reuse `Project._retained_simulation_runs()` as the default retention policy:
  latest single run per design plus all runs of the latest batch. If the
  container exceeds a limit on save, offer “Compact history and save”, compact
  to that policy, and retry. If it still does not fit, offer “Save design only”
  (no `runs/` or `optimizations/`) or cancel. Never write an unopenable file.
- Before a simulation or band batch, estimate the existing container plus the
  new run (reuse `pattern_planning.py`/`budget.py`). If over budget, compact or
  coarsen/disable patterns before running. The per-run 24 MiB planner is
  retained but is no longer the only budget.
- `MainWindow._save_to` shows compressed and expanded sizes and the open limit.
  The 32 MiB warning remains a warning; the 64 MiB compressed and 256 MiB
  expanded limits are hard blocks handled by the repository. The save dialog
  needs “Compact and save” and “Save design only” paths.
- On `ProjectTooLargeError` during open, offer “Open design only”: read only
  `project.json`/`designs`, discard run entries, and open a repaired copy.
  Never overwrite the original; keep a hard temporary cap for this recovery
  path.
- Autosave remains a design-only sidecar. `AutosaveRecovery` already excludes
  simulation runs; it should use the new container with no runs and keep the
  existing 2 MiB recovery limit. The recovery metadata file stays JSON.
- Reconcile with `.antennadesk-bundle`: preferred bundle is a ZIP containing
  `manifest.json`, the native project entries under `project/`, and
  `assets/...`; import validates both manifests and reconstructs the native
  container. Do not nest a compressed project inside another ZIP unless the
  implementation cost is prohibitive; if nested, document the double
  compression and update `PROJECT_BUNDLE.md`.

### Tests

- New `tests/integration/persistence/test_project_container.py`:
  - round trip project/design/runs/optimizations; lazy loading; missing or
    extra entries; duplicate and case-colliding names; traversal, absolute, and
    backslash names; symlink, encrypted, and unsupported compression; CRC and
    size mismatch; manifest total over limit; per-entry over limit; max
    entries; atomic replace failure; deterministic output.
  - save/load invariant: for generated projects under and over each limit,
    `save()` either raises `ProjectTooLargeError` or produces a file that
    `load()` accepts. No “saved but unopenable” state.
  - generated large project (no committed 409 MB fixture) exercising
    compaction; manual validation with the reported 40 m loaded dipole
    project.
- UI tests with `pytest-qt` and the offscreen platform: save dialog shows both
  sizes; compact-and-save; design-only save; oversized-open recovery; EN/ES
  strings and help coverage for every new dialog or field.
- Replace `tests/integration/persistence/test_json_repository.py` with the
  container tests and remove gzip/plain-JSON compatibility tests. Keep
  round-trip fixtures for the current schema only.
- Real NEC2C is not required for the container tests; keep the existing full
  gate and solver tests green.

### Documentation and acceptance

- New ADR-0050 “ZIP project container and size contract” supersedes ADR-0021.
  Update `ARCHITECTURE.md`, `DOMAIN_MODEL.md`, `PROJECT_BUNDLE.md`,
  `USER_GUIDE.md`, `STATUS.md` (current schema), and `CHANGELOG.md`.
- Acceptance:
  - Saving the reported six-run project either compacts to a reopenable
    container or refuses with an actionable message; it never writes another
    unopenable file.
  - A container with the latest retained runs opens without materializing all
    patterns; the design is available even if every run entry is absent.
  - Per-entry and total caps are enforced on save and load; crafted ZIP bombs,
    traversal, duplicate entries, and symlinks are rejected.
  - `compact_simulation_history` physically removes entries and reduces both
    compressed and expanded size.
  - Project bundle export/import round-trips the new container and assets
    without a double-compression regression.
  - Full gate: `ruff`, `ruff format --check`, both `mypy` passes, and
    `NEC2C=... uv run pytest`.

**Effort:** L (1–2 weeks). **Release:** 1.1, before the next public release.
**Risk:** medium–high because the repository port and lazy-loading path change;
mitigate with the ADR, atomic writes, the save/load invariant test, and a
manual recovery of the one existing pre-container project.

## PF2 — Streaming container write

**Status:** **Done 2026-11-27.** **Priority:** P3 memory and save-time
performance. **Trigger:** the PF1 benchmark showed the copy-entry save path at
174 MB peak RSS and the materialized path at 1,614 MB for the generated
four-run project; `PreparedProject.payload` still held the whole container in
memory.

**Former cost:** `prepare_payload()` built every entry, `_build_container()`
called `_zip_bytes(entries)` once to learn compressed sizes and a second time
with the manifest to produce the final bytes, and `write_payload()` validated
those bytes through `io.BytesIO` before `_atomic_write()` wrote them. Peak
memory therefore included all entry payloads plus the intermediate and final
containers. Copied run entries were read into `bytes` by `copy_entries()` even
though they were not parsed.

**Goal:** write and compact a container directly to the atomic destination (or
to a bounded temporary spool) one entry at a time, so peak memory scales with
the largest entry and I/O buffers rather than the whole history. The saved file
must remain byte-identical to the current deterministic writer and satisfy the
same limits, manifest hashes, and save/load invariant.

**Design (implemented 2026-11-27):**

1. Keep the manifest-first, sorted-entry, fixed-timestamp, ZIP level-6 format.
   Because the manifest needs each entry's compressed size, CRC32, and SHA-256,
   use a two-phase writer rather than a placeholder manifest:
   - phase 1 compresses each entry into a temporary spool and records its
     metadata;
   - phase 2 writes `manifest.json` first and then streams the spooled entries
     into the destination ZIP.
   A one-pass variant that writes the manifest last would be simpler but
   changes byte order and risks reader/golden churn; do not choose it without a
   format decision.
2. The container writer accepts entries as streams/chunks, not only `bytes`.
   Copied run entries stream from the source ZIP to the spool while the existing
   manifest CRC/SHA is verified, without materializing the full entry.
3. `PreparedProject` carries a prepared spool handle that exposes
   `compressed_bytes`, `expanded_bytes`, `entry_count`, `limits`, a binary
   stream, and a cleanup path. The repository keeps the atomic
   `write_payload(path, prepared)` port and streams the spool into the
   destination temporary file. The in-memory `payload` path remains only for
   small callers and test doubles; both produce the same output format.
4. Enforce per-entry, entry-count, expanded, and container limits while
   streaming. If the compressed container exceeds `MAX_CONTAINER_BYTES`,
   abort, unlink the temporary file, and raise `ProjectTooLargeError` without
   touching the previous project. The save/load invariant test covers this
   path.
5. Keep the save dialog's compressed/expanded sizes honest. Phase 1 computes
   the exact compressed sizes and can still prepare the payload in a worker;
   only the final write becomes streaming. Do not replace exact sizes with
   estimates unless the UI contract is explicitly changed.
6. Benchmark the same four-run generated project and the incident-scale
   6×68 MB shape. Record peak RSS for materialized save, copy-entry save, compact,
   and design-only save. A reasonable target to confirm with the spike is peak
   RSS near the largest entry plus roughly 100 MB of Python/ZIP overhead; do not
   promise a number before measuring.

**Scope (MVP):** the streaming writer, the prepared-spool contract, copied-entry
streaming, limit enforcement, atomic failure behavior, and the benchmark.

**Out of scope:** pattern splitting (PF3); changing the container version,
compression level, timestamps, or entry order; a new thread model (UX45);
changing when the UI prepares or saves; a binary pattern store or sidecar
database.

**Dependencies:** PF1 closed. No schema, solver, or domain dependency.
PF3 builds on this path; its pattern-entry ADR is accepted as
[`ADR-0067`](ADR/0067-pattern-entry-lazy-loading.md) and the track is closed.

**Acceptance:**

- Saving and compacting a generated project with multiple large runs completes
  without holding all entry bytes and both ZIP passes in memory.
- The output is byte-identical to the current writer for a representative
  project, or an explicitly approved format change updates the golden bytes and
  ADR.
- Copied run entries are streamed and their manifest size, CRC32, and SHA-256
  are verified; a corrupted source entry aborts the save.
- A container over the compressed limit aborts before replacing the destination;
  the previous file remains intact.
- `PreparedProject` still reports honest compressed/expanded sizes and entry
  count, or the UI contract is updated with the same information.
- The save/load invariant test and the full gate pass.

**Tests:** byte-for-byte comparison against the current writer; generated large
project with a memory benchmark; source-entry corruption and size mismatch;
fault injection during the final replace; compressed-limit boundary; copied
entries without materialization; compaction and design-only paths; full
`ruff`, both `mypy` passes, and `pytest`.

**Evidence:** `scripts/benchmark_project_io.py` and a new streaming case; peak
RSS and wall time are report-only, with no numerical or solver claim.

**Risk / mitigation:** medium. The writer and `PreparedProject` port change, and
temporary spool cleanup/disk use add failure modes. Mitigate with a short design
note, byte-identical golden output, bounded spooling, fault injection around
`os.replace`, and a temporary in-memory fallback only if it keeps one output
format.

**Effort:** M (1–2 weeks including benchmark and failure tests). **Release:**
unassigned; optional maintenance after PF1.

**Implementation (2026-11-27):**

- `persistence/container_writer.ContainerSpool` stages each entry in a
  temporary ZIP, records the exact compressed size/CRC32/SHA-256, then writes
  the final manifest-first container by streaming the staged entries.
- Production `PreparedProject` values carry a `PreparedSpool` file handle and
  stream it into the atomic destination. The in-memory `payload` path remains
  for small callers and unit-test doubles; both produce the same ZIP format.
- `ContainerRunStore.copied_entry_streams()` opens the source container once
  and yields each unchanged run entry as a bounded stream; the writer verifies
  the manifest size, CRC32, SHA-256, and kind.
- `_iter_project_entries()` converts one run at a time instead of building a
  second `ProjectPayload` with every run.
- Limits are checked while adding each entry; a failure removes the spool and
  the destination is never replaced.
- ADR-0057 records the two-phase decision and the rejected one-pass and
  raw-deflate-copy alternatives.

**Measured benchmark (2026-11-27):** same generated four-run project
(118 MB expanded, 1.1 MB container), one process per operation:

| Step | Time | Peak RSS |
|---|---:|---:|
| open (lazy) | 0.00 s | 41 MB |
| select one run | 5.38 s | 682 MB |
| save (materialized) | 37.99 s | 1,659 MB |
| save (copy entries) | 1.22 s | 45 MB |
| compact (materialized) | 23.82 s | 1,660 MB |
| compact (copy entries) | 0.30 s | 45 MB |
| save design only | 0.01 s | 42 MB |

The copy-entry save and compact paths no longer scale with the full history.
The materialized paths are dominated by `ProjectSession.materialize()` and the
domain run objects, not by the container writer; PF3 (pattern-level lazy
loading) is the next wave, with [`ADR-0067`](ADR/0067-pattern-entry-lazy-loading.md)
accepted.

**Likely files:** `persistence/container.py`, `application/project_payload.py`
(prepared-spool contract), `application/ports/project_repository.py`,
`ui/project_io.py`/save workers if the prepared type changes,
`scripts/benchmark_project_io.py`, and the persistence/container tests.

## PF3 — Pattern-level lazy loading

**Status:** **Implemented and closed 2026-12-09.** The pattern-entry ADR is
accepted as [`ADR-0067`](ADR/0067-pattern-entry-lazy-loading.md); PF3a–PF3e
are implemented, including the benchmark and closure.
**Priority:** P1 memory on open/select and report responsiveness. **Trigger:**
PF1 lazy loading is per run, not per pattern. The benchmark shows a selected 2°
run with five patterns at about 682 MB peak RSS (roughly 400 MB of domain
objects), while impedance, SWR, and currents are much smaller and are usually
needed first.

**Decision (2026-12-09):** resume PF3 as the next product wave. PF2 removed the
writer-side duplication (closed 2026-11-27); the remaining open/select cost is
the selected run itself. PF3a is accepted as
[`ADR-0067`](ADR/0067-pattern-entry-lazy-loading.md); PF3b stores patterns in
container v2, PF3c provides the accessor/state/cache, and PF3d loads them from
the Pattern/3D surface and before reports/exports.

**Current cost before PF3d:** `ProjectSession` loads metadata/designs eagerly
and runs on demand, but `ContainerRunStore.load_run()` reads the complete
`runs/<id>.json` and `_read_runs()` materializes every `FrequencyResult.far_field`
tuple. PF3d changes the initial read to a pattern-free summary; the remaining
cost is the explicit Pattern-tab load.

**Measured result (2026-12-09):** default synthetic project (4 runs, 5 patterns
per run, 2°, 8 MB raw text each; 118 MB expanded). Summary selection:
**0.04 s / 56.5 MB peak RSS** versus the full run at **5.83 s / 593.3 MB**.
Loading the first run's five patterns after the summary: **4.22 s / 401.1 MB**.
Lazy save/compact stay at **1.35 s / 44.1 MB** and **0.35 s / 43.9 MB**. The
full table and command are in
[`VALIDATION_PLAN.md`](VALIDATION_PLAN.md#pf3-lazy-pattern-benchmark-2026-12-09).
No number is a CI gate.

**Goal:** store far-field patterns separately from the normalized
impedance/current run, load them only when a Pattern/3D/report consumer asks,
and make the availability state explicit. Pruning patterns must leave a valid
run with an honest "unavailable" state, never a synthetic empty pattern or
zero gain.

### PF3a — Pattern-entry ADR (P1, S)

**Status:** accepted 2026-12-09. **Deliverable:** [`ADR-0067`](ADR/0067-pattern-entry-lazy-loading.md),
the pattern-entry format and access contract. No container, schema, or code
change is part of this slice.

**The accepted ADR decides:**

1. The pattern-entry layout. The proposed layout is
   `runs/<run-id>/patterns/index.json` plus one immutable
   `runs/<run-id>/patterns/<index>.json` per snapshot; `runs/<run-id>.json`
   keeps metadata, impedance, currents, power, status, and raw-text references.
2. The container-version and backward-compatibility policy. The current reader
   rejects unknown paths and requires container version 1. Decide whether to
   read container v1 by materializing patterns, write v2 only, or require a
   re-save; do not silently accept an unknown entry.
3. The manifest index: frequency, entry path, point count, grid shape, bytes,
   CRC32, and SHA-256 per pattern, with orphan/missing/duplicate/mismatch
   rejection.
4. The explicit state model (`NOT_LOADED`, `AVAILABLE`, `PRUNED`,
   `NO_PATTERN`) and where it lives at the application boundary.
5. Per-entry and total limits, plus how a pruned or missing pattern interacts
   with report and CSV consumers.
6. Save/compaction behavior: copy unchanged pattern entries without
   reserializing; remove entries with their run.
7. The consumer migration order (Pattern tab, 3D view, comparison, reports,
   pattern-bearing CSV) and the fully materialized parity oracle.

**Acceptance:** the ADR is accepted and linked from PF3; it records the
rejected alternatives and the measured target; no production behavior changes
in this slice. **Done 2026-12-09.**

**Likely files:** `docs/ADR/0067-*.md`, this backlog, and
`docs/VALIDATION_PLAN.md` if the memory benchmark contract changes.

**Recommended design:**

1. Write a pattern-entry ADR before changing the container. Decide the entry
   layout, manifest index, container-version policy, and the state model. A
   proposed layout is:
   - `runs/<run-id>.json` keeps run metadata, frequency plan, impedance,
     currents, power, status, and raw-text references, with no pattern arrays;
   - `runs/<run-id>/patterns/index.json` lists frequency, entry path, point
     count, grid shape, and hashes;
   - `runs/<run-id>/patterns/<index>.json` holds one immutable pattern
     snapshot.
   Use the existing relative-POSIX path validation and a new container version
   or a documented extension; current readers reject unknown paths, so a
   version decision is required.
2. Extend the manifest run index with the pattern index metadata (frequency,
   entry path, point count, bytes, CRC32, SHA-256) so opening a project can
   validate and list patterns without reading them. Reject orphan, missing,
   duplicate, and mismatched pattern entries with `ProjectFormatError`.
3. Add an application-level run accessor rather than mutating domain objects:
   - `load_run(run_id)` returns the run summary with an explicit pattern state,
     for example `NOT_LOADED`, `AVAILABLE`, `PRUNED`, or `NO_PATTERN`;
   - `load_patterns(run_id, frequency_hz_or_index)` returns the immutable
     pattern snapshot;
   - cache per selected run and release the cache on design switch or session
     close.
   `SimulationRun`/`SimulationResult` remain immutable. Do not put a lazy proxy
   into the domain model; compose a display result at the application boundary.
4. Migrate consumers one at a time: Pattern tab first, then the 3D view, then
   comparison overlays, then HTML/PDF reports and pattern-bearing CSV. Each
   consumer must show an explicit loading/unavailable state and must request
   patterns explicitly. Do not make a missing pattern look like a flat or zero
   gain pattern.
5. Save and compaction copy unchanged pattern entries without reserializing
   them, just as PF1 copies unchanged runs. Retention/compaction must remove
   pattern entries with their run; a future optional "prune patterns for old
   runs" policy is a separate decision unless the ADR includes it.
6. Keep fingerprints, result status, band/batch ids, and report values
   unchanged when patterns are loaded. The pattern state is presentation and
   storage metadata, not a new electromagnetic result.
7. Measure a selected run before/after. A reasonable target to confirm with the
   spike is that selecting a run without patterns stays well below the current
   ~682 MB peak and that loading one pattern adds only that snapshot; do not
   promise a number before measuring.

**Scope (MVP):** pattern-entry format, manifest/index validation, session
accessor, Pattern-tab and report consumption, save/compact copying, explicit
unavailable state, and the memory benchmark.

**Out of scope:** binary or sidecar pattern storage; per-point lazy loading
inside one pattern; changing pattern resolution or solver output; automatic
pattern pruning without a product decision; changing the 3D rendering or report
layout; a second engine.

**Dependencies:** PF1 closed; pattern-entry ADR; PF2 soft (streaming is useful
when a save writes many pattern entries but is not required). UI consumers and
reports depend on the accessor contract.

**Acceptance:**

- Opening a project and selecting a run without patterns loads metadata,
  impedance, SWR, currents, and status; the UI reports that patterns are not
  loaded or not available, not zeros.
- The Pattern tab, 3D view, comparison, and reports load patterns on demand and
  produce the same values as the current fully materialized path.
- A run whose pattern entries were pruned opens and displays an explicit
  unavailable state; the rest of the run remains usable.
- Saving and compaction copy unchanged pattern entries and remove pruned ones;
  a round trip preserves pattern values, grid shape, frequency, and
  fingerprints.
- Missing, orphan, duplicate, path-traversal, CRC/SHA-mismatched, and
  over-limit pattern entries are rejected.
- Peak memory for a selected run without patterns is materially below the
  current benchmark; the pattern-loading step is measured separately.
- The full gate passes, including real `nec2c` tests; no numerical or
  electromagnetic-model change.

**Tests:** container round trip with patterns; manifest/index mismatch and
corruption; pruned/missing pattern state; lazy accessor and cache release;
Pattern-tab, 3D, comparison, and report output; save/compact entry copying;
per-entry/total limits; memory benchmark; full `ruff`, both `mypy` passes, and
`pytest`.

**Evidence:** `scripts/benchmark_project_io.py` and the PF1 benchmark table;
report-only memory and wall-time measurements. No new numerical reference or
accuracy claim.

**Risk / mitigation:** high. The container format, application accessor, and
multiple consumers change together, and the "not loaded" state can be confused
with "no pattern". Mitigate with an ADR, an explicit state enum, one consumer
per change set, a container-version decision, corruption tests, and a memory
benchmark. Keep the fully materialized path available as a parity oracle until
the last consumer migrates.

**Effort:** L (2–4 weeks including format, accessor, consumers, and tests).
**Release:** target the next release after 0.18.0. PF3a is complete; PF3b is the
next slice. Open/select memory is the trigger, and the pattern-entry ADR is the
gate.

**Likely files:** `persistence/container.py`, `persistence/schema.py` (run and
pattern payloads), `application/project_session.py`,
`application/ports/project_repository.py`, `ui/main_window.py`,
`ui/widgets/results_view.py`, pattern/3D views, `reporting/`, and the
persistence, session, UI, reporting, and benchmark tests.

**Sequence decision (PF2/PF3, 2026-11-27; resumed 2026-12-09):**

1. PF2 is done and closed in ADR-0057. Do not reopen the writer for PF3.
2. PF3 resumed with PF3a: the pattern-entry ADR is accepted as ADR-0067. PF3b
   is implemented (container v2/schema 78 with pattern entries and v1 read
   compatibility), PF3c provides the accessor, state, and cache, and PF3d
   migrates the Pattern/3D surface, reports, and exports.
3. Keep the fully materialized path as a parity oracle. Comparison continues to
   use freshly simulated runs; no stored-pattern accessor is needed there.
4. Benchmark PF3 with `scripts/benchmark_project_io.py`; record peak RSS and
   wall time for open, select one run, and the affected report/pattern paths.
5. Do not change PF1's container version, entry order, compression level, or
   deterministic output without an explicit ADR; keep the save/load invariant
   test green.

## PF4 — Container-v2 sparse pattern ordinal save fix (P0, opened 2026-12-11)

**Status:** done 2026-12-11. **Priority:** P0 persistence regression;
release-blocking for any save that includes simulation runs with far-field
patterns. **Size:** S. **Order:** first in the active queue, before FD2 and
AQ9. It needs no schema, container, solver, or UI change and can ship in a
patch release.

**Trigger (2026-12-11):** saving a project that contains a simulation run with
far-field patterns failed with:

```text
Could not save project: 1 validation error for PatternIndexDocument
Value error, pattern index ordinals must be contiguous and ordered
```

The reported design was a 40 m end-fed at 7.1 MHz with finite ground. The
default generated run uses a 100-point sweep from 6.745 to 7.455 MHz and the
auto pattern budget selects a 1° grid (91 × 361 = 32,851 points, exactly the
point count in the error). The five pattern snapshots land on sweep indices
`[0, 25, 50, 74, 99]`, so the writer produced pattern ordinals
`[0, 25, 50, 74, 99]`. `PatternIndexDocument` requires `[0, 1, 2, 3, 4]`.
"Design only" works because that path drops `simulation_runs` before
serializing.

Reproduction confirmed the condition: patterns at sweep indices `[0, 2]` fail,
a single pattern at index `1` fails, and patterns at `[0, 1]` or `[0, 1, 2]`
save. The failure is independent of the antenna family. It covers plain
single-run simulations, band analysis (100 points per band by default), and the
v1→v2 re-save fallback; only pattern-free runs, design-only saves, and runs
whose patterns occupy a contiguous prefix from frequency 0 succeed. No partial
container is written: the error is raised while preparing the payload.

**Root cause:** in `_iter_project_entries`
(`src/antennadesk/persistence/container.py:823-864`), the writer enumerates all
sweep frequencies, skips frequencies without `far_field`, and reuses the
frequency index as the pattern ordinal for `_pattern_path()`,
`PatternIndexItem(ordinal=...)`, and `PatternDescriptor(ordinal=...)`.
`PatternIndexDocument` (`container.py:242-257`) and `RunIndexEntry`
(`container.py:133-155`) correctly require ordinals `0..N-1`; ADR-0067 defines
the ordinal as a zero-padded, frequency-sorted pattern index, not the sweep
index. The reader already associates a pattern with its frequency through
`frequency_hz` (`container.py:1185-1203`), so the format does not need to
change. The existing integration test missed the regression because its run has
a single pattern on frequency 0, where the sweep index and pattern ordinal
coincide.

**Fix outline:**

1. Keep the sweep index only for stripping embedded `far_field` from the run
   payload: `run_data["result"]["frequencies"][frequency_index].pop(...)`.
2. Add a separate `pattern_ordinal` counter starting at 0. For each frequency
   with `far_field`, use `pattern_ordinal` for `_pattern_path()`,
   `PatternIndexItem.ordinal`, and `PatternDescriptor.ordinal`, then increment.
3. Keep the pattern entries in frequency order. `run.result.frequencies` is a
   sweep in normal runs; if a test uses shuffled frequencies, assign ordinals
   in frequency-sorted order to honor ADR-0067.
4. Do not relax the validators, change the `patterns/000N.json` naming, bump
   the schema/container, or migrate existing v2 files. The on-disk contract is
   already correct; only the writer's numbering is wrong.

**Tests:**

- Add a regression to
  `tests/integration/persistence/test_project_container.py` with a 100-point
  synthetic sweep and one-point patterns at indices `[0, 25, 50, 74, 99]`.
  Save, inspect the container, and assert:
  - `runs/<id>/patterns/index.json` ordinals are `[0, 1, 2, 3, 4]` and paths
    are `0000.json` … `0004.json`;
  - each index entry keeps the correct `frequency_hz` and `point_count`;
  - the manifest `runs[].patterns` list matches the index;
  - `runs/<id>.json` has `pattern_count = 5` and no embedded `far_field`;
  - `repository.load(path) == project`.
- Add a second regression with one pattern at a non-zero sweep index (for
  example index 50): the index has ordinal 0 and path `0000.json`, and reload
  attaches the points to the correct frequency.
- Keep a short all-frequency case (patterns at `[0, 1, 2]`) to prove the
  existing contiguous behavior is unchanged, and a pattern-free case to prove
  no index is written.
- Exercise the session path used by the UI: source v2 project with one stored
  run, add a new sparse-pattern run, save through
  `prepare_session_payload`, reload, and compare the merged project.
- Keep the existing corruption guards green: non-contiguous ordinals, duplicate
  paths, wrong frequency, wrong point count, missing index, and hash mismatch
  must still raise `ProjectFormatError`.
- Run `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy`,
  `uv run mypy --config-file mypy_ui.ini`, `uv run pytest`, and the real
  `nec2c` integration subset (`NEC2C=... uv run pytest`).
- Update `docs/VALIDATION_PLAN.md` pattern-storage section with the sparse
  ordinal case if the new test names are documented there.

**Acceptance:**

- A project with sparse far-field patterns saves and reloads with identical
  patterns, frequencies, point counts, run metadata, and manifest hashes.
- Pattern ordinals in both the index and the manifest are always `0..N-1`.
- A single pattern on a non-zero frequency saves.
- All existing container, v1 migration, pattern-corruption, session, and
  design-only tests remain green.
- No schema, container version, solver, domain, or numerical change.

**Out of scope:** relaxing `PatternIndexDocument`/`RunIndexEntry`, storing
patterns at every sweep frequency, changing pattern planning or budgets,
pruning policies, and a container migration.

**Likely files:** `src/antennadesk/persistence/container.py`,
`tests/integration/persistence/test_project_container.py`, `CHANGELOG.md`
(Unreleased → Fixed), and `docs/VALIDATION_PLAN.md` if the pattern-storage case
list is updated.

**Result (2026-12-11):** `_iter_project_entries()` now strips embedded
`far_field` from every sweep frequency, sorts the pattern-bearing frequencies
by `frequency_hz`, and numbers the pattern entries `0..N-1` independently of
the sweep index. The index, manifest, and `PatternDescriptor` all use the
pattern ordinal; the run payload keeps its original frequency order. Added five
regressions covering sparse `[0, 25, 50, 74, 99]`, a single pattern at sweep
index 50, contiguous `[0, 1, 2]`, shuffled frequencies, and the
`prepare_session_payload` merge path. The existing pattern-free and corruption
guards remain green. Full persistence subset: 149 passed. Full gate: 5,873
passed, 1 skipped in 606.35 s. No schema, container version, solver, domain, or
numerical change.

**Effort:** S (roughly half a day: one writer change plus focused persistence
tests and the full gate). **Release:** included in **0.21.0**. Do not mix this
fix with FD2 or the AQ9 slices.

## Project file operation consistency and responsiveness (PIO1–PIO8, planned 2026-12-02)

**Status:** closed 2026-12-07. **Priority:** PIO1–PIO5 and PIO8 were P1;
PIO6–PIO7 are P2. **Recommended order:** PIO1 → PIO2 → PIO3 → PIO4 → PIO5 →
PIO6 → PIO8. PIO7 is optional after PIO5 and does not block closure. PIO1–PIO5
and PIO8 should land before DP4. They may run before or alongside DP3P because
they touch different code, but must not be mixed into the same change set.

**Trigger (2026-12-02):** a 23.5 MB compressed project (138.7 MB expanded, two
runs, six run entries) opened from Recent Projects froze the window for 10.6 s.
The container had one older single run and one newer one-band batch:

| Stage | Observed | Thread |
|---|---:|---|
| `OpenProjectSession` / `open_session` | 0.002 s | worker |
| `latest_band_analysis()` | 5.2 s | GUI |
| `latest_run()` | 4.9 s | GUI |
| `_set_project` and result rendering | 0.8 s | GUI |
| **Total** | **10.6 s** | |

The 250 ms `QProgressDialog` closed at 4 ms because metadata opened long before
the minimum duration. The two run loads then blocked the Qt event loop; the
Linux window manager showed "not responding". The older single run was
materialized only to compare `created_at`, although that value is already in
`run_index`. Recent Projects, `File → Open`, and startup restore share
`_open_project_path`, so this is not a recent-list bug.

**Why the fix must be broader than one branch:** design switches and undo/redo
also call `_latest_band_analysis_for()` and `_latest_run_for()` on the GUI
thread. Undo/redo currently iterates every design. Save prepares the payload in
a worker but writes and reopens the session on the GUI thread; the measured
write was only 0.02 s, but the split leaves no margin for slow disks, network
mounts, or larger containers. Autosave/recovery prepares and writes entirely on
the GUI thread. Bundles already use a worker but have a separate progress and
error style. VNA/NEC/MMANA imports parse on the GUI thread.

**Goal:** one read path and one write path for native `.antennadesk` files.
Every explicit open/save exposes progress for the whole operation. No GUI
handler materializes a simulation run, parses a multi-megabyte payload, writes
a multi-megabyte container, or reopens a session. Design switches, undo/redo,
autosave, bundles, and explicit imports reuse the same execution and progress
infrastructure without sharing format logic.

**Target contract (working names; ADR-0062 may adjust):**

```text
ProjectReadTask          ProjectWriteTask
  open session            prepare payload
  select design           confirm size (GUI)
  resolve latest result   write payload atomically
  load only the winner    reopen session
  return view DTO         return saved DTO
```

- `ProjectReadRequest`/`ProjectReadResult` carry the path, optional design id,
  session, project, selected design id, band analysis or run, and warnings. No
  Qt object or widget belongs in the DTO; `ProjectSession` is plain Python.
- `ProjectWriteRequest`/`ProjectWriteResult` carry the path, project, session,
  design-only/retained-only options, prepared sizes, and the reopened session.
  The result must distinguish "written but reopen failed" from "not written".
- Both tasks use `ui/workers/task_runner.TaskRunner`; explicit operations may
  keep `run_worker_blocking()` for a modal API. Background operations use the
  same controller without a modal dialog.
- Progress policy is explicit: modal for explicit open/save/bundle/import,
  status-bar for design switch/undo, and silent for autosave unless an error is
  surfaced. Do not use a wait cursor as the only feedback.
- Ownership is single: the write coordinator closes `PreparedProject` exactly
  once on success, cancel, confirmation failure, or exception. The read task
  returns a live `ProjectSession`; no worker keeps a reference after finishing.
- Error mapping is central. Keep structured exceptions such as
  `ProjectPayloadTooLargeError` across the worker boundary; do not convert them
  to strings. Preserve the design-only recovery offer and the existing EN/ES
  messages unless a new phase label is required.

**PIO1 — Project file operation ADR and contract (P1, S)**

**Status:** done 2026-12-02. ADR-0062 is accepted; PIO2 is next.

- Write `docs/ADR/0062-project-file-operation-contract.md` before code changes.
- Decide and document:
  - the read/write request/result field names and ownership;
  - the task protocol (`run`, success signal, `failed(object)`, optional
    `progress(phase, completed, total)`, cancellation);
  - the progress-policy matrix and which presenter owns each dialog;
  - the single-owner `PreparedProject` lifetime and close path;
  - behavior when write succeeds but session reopen fails;
  - generation/stale-result rules for design switches and undo/redo;
  - error mapping and the design-only/oversized fallbacks;
  - the consumer inventory: File > Open, Recent Projects, startup restore,
    design switch, undo/redo, Save, Save As, Save Design Only, compaction,
    autosave/recovery, bundle import/export, VNA/NEC/MMANA imports.
- State explicitly that this track does not change the container, schema,
  solver, numerical results, or report format. PF3 pattern-level lazy loading
  remains separate.
- Tests: documentation/link checks only; no production behavior change.
- **Acceptance:** ADR accepted; every consumer above is assigned to a task and
  a progress policy; PIO2–PIO8 can proceed without reopening the contract.

**Implementation (2026-12-02):**
[`ADR-0062`](ADR/0062-project-file-operation-contract.md) defines
`ProjectReadRequest`/`ProjectReadResult`, `ProjectWriteRequest`/
`ProjectWriteResult`, the `run`/`progress`/`finished`/`failed` task protocol,
the modal/status-bar/silent progress matrix, single-owner `PreparedProject`
lifecycle, written-but-reopen-failed behavior, design-read generations, central
error mapping, and the full consumer inventory. The ADR keeps the container,
schema, solver, numerical results, reports, and PF3 out of scope. No production
code changed in PIO1.

**PIO2 — Latest project result from the run index (P1, S–M)**

**Status:** done 2026-12-02. PIO3 is next.

- Add one application accessor, for example
  `ProjectSession.latest_result(design_id) -> LatestProjectResult`, or an
  equivalent `LoadLatestProjectResult` use case. Do not put this selection in
  `MainWindow`.
- Selection rules, preserving current behavior:
  - `latest_single` is the newest index entry with `batch_id is None`;
  - `latest_batch` is the batch with the newest `created_at` entry;
  - the single run wins only when strictly newer than the batch; a tie keeps
    the batch, matching the current `latest_band_analysis` behavior;
  - load only the winning batch's runs or the winning single run;
  - after loading the winner, apply the existing site-ground compatibility
    check; an incompatible winner returns no result and does not fall back to
    an older run.
- The stale loser must never be read. `run_index.created_at` is enough to
  decide; do not load a run payload to compare timestamps.
- Keep `latest_band_analysis()` and `latest_run()` available for callers that
  need them, but `MainWindow` should stop combining them.
- If a winning band batch has several bands, it may load each run; if the
  benchmark shows repeated ZIP validation dominates, add a bounded
  `load_runs(ids)` accessor to validate the archive once. Do not change the
  container format.
- Tests:
  - a recording fake `ProjectRunStore` with an older single and a newer batch:
    only the batch ids are requested; the older single is never loaded;
  - the reverse case loads only the single;
  - equal timestamps select the batch;
  - a corrupt or unreadable stale loser does not affect the open;
  - a site-ground-incompatible winner returns no result with no extra load;
  - a design with no runs returns no result;
  - result identity, band selection, and status keys match the current UI.
- **Acceptance:** opening or selecting a design no longer materializes a stale
  run solely for timestamp comparison; existing displayed results are
  unchanged; the accessor is reusable by open, design switch, and undo.

**Implementation (2026-12-02):** `application/project_session.py` adds
`LatestProjectResult` and `latest_project_result()` plus
`ProjectSession.latest_result(design_id, in_memory_runs=..., site_ground=...)`.
It merges already-materialized runs with the manifest index, deduplicates by
run id, chooses the newest single by `created_at` (a tie keeps the batch) and
loads only the winner. The site-ground check runs after the winner is loaded;
an incompatible winner returns no result and never falls back. `MainWindow`
now uses one `_latest_project_result_for()` helper for open, design switch, and
snapshot restore; `_open_project_path` calls the accessor once instead of both
old helpers. `latest_run()`/`latest_band_analysis()` remain for reports and
tests. Eight unit tests cover the stale loser, equal timestamps, corrupt loser,
ground mismatch, empty design, in-memory winner, and materialized-only parity.
Gate: **5,152 passed, 1 skipped**; solver-marked integration: **205 passed**.
No container, schema, solver, numerical, or report change.

**PIO3 — `ProjectReadTask` and `ProjectIO.read_project` (P1, M)**

**Status:** done 2026-12-02. PIO4 is next.

- Add a read worker (extend `OpenProjectWorker` or add a sibling) whose `run()`
  performs:
  1. `OpenProjectSession.execute(path)`;
  2. validate the project;
  3. select the initial design;
  4. call the PIO2 accessor to load only the winning result;
  5. emit a `ProjectReadResult` DTO.
- Expose one facade method, for example
  `ProjectIO.read_project(path, *, show_error: bool = True)`. Keep
  `choose_open_path()`; remove `load_session()` from the public call surface.
- `_open_project_path()` must not call `session.latest_band_analysis()` or
  `session.latest_run()`. It binds the DTO into `_set_project` and updates the
  status text. `_set_project` gets a fast path that consumes the DTO's cached
  selection instead of requesting the design again.
- Keep the modal nested event loop (`run_worker_blocking`) for `File → Open`,
  Recent Projects, and startup restore so the current synchronous callers and
  return values stay compatible. The worker does the heavy work. Scope the
  progress presenter around the bind step (a small context manager or a bind
  callback owned by `ProjectIO`) so it closes after `_set_project`, not after
  metadata alone; close it before any error or design-only confirmation dialog
  and reopen only if another read starts.
- Move `open_design_only()` into the same read worker path. If the full read
  fails or exceeds a payload limit, the existing design-only offer remains and
  the recovery read is also off the GUI thread.
- Progress: one dialog with phase labels ("Opening", "Loading results",
  "Preparing recovery") and an indeterminate busy bar initially. A determinate
  byte fraction is optional only if the manifest gives a cheap total; do not
  fake a percentage.
- Tests:
  - a slow fake `ProjectRunStore` (sleep plus thread-id recording) proves run
    loading happens outside the GUI thread;
  - `_open_project_path()` returns the same result/status as today for the
    normal, oversized, corrupt-run, and design-only cases;
  - the progress dialog is visible after 250 ms for a slow read and is closed
    on success, failure, cancel, and exception;
  - Recent Projects and startup restore use the same read path;
  - the existing lazy-open tests still show `session.run_count()` and no
    materialized runs in `project.simulation_runs`.
- **Acceptance:** opening a project with large runs never blocks the GUI for
  the run payload; the progress dialog covers metadata plus result hydration;
  File > Open, Recent Projects, and startup restore are behaviorally identical;
  no container/schema change.

**Implementation (2026-12-02):** `application/use_cases/read_project.py` adds
`ProjectReadRequest`/`ProjectReadResult`, `ReadProject`, and a
`ProjectReadError` that preserves the structured cause and whether the session
opened. `ui/workers/project_read_worker.py` runs it with phase progress;
`ProjectIO.read_project()` owns the modal presenter and keeps it open through
the bind callback. `MainWindow._open_project_path()` binds the DTO,
`_set_project()` consumes the cached winner without a second accessor call, and
design-only recovery runs through the same read worker. A Qt test records the
run-hydration thread and proves it is not the GUI thread; the existing lazy
open, oversized, corrupt, and design-only tests pass. Gate: **5,153 passed, 1
skipped**; solver-marked integration: **205 passed**.

**PIO4 — Read path for design switch and undo/redo (P1, M)**

**Status:** done 2026-12-03. PIO5 is next.

- Add `ProjectIO.read_design(session, design_id)` using the same read worker and
  PIO2 accessor, but without reopening the container. It returns the cached
  band analysis or run for that design.
- Replace the synchronous load block in `_select_design()` with a request:
  - clear or mark the previous result as loading;
  - disable result-dependent actions while the request is in flight;
  - use `TaskRunner` asynchronously (not a nested modal loop) so changing the
    design again remains possible;
  - `TaskRunner` admits one task: if a read is active, cancel it and remember
    only the newest requested design; start the pending read after `finished`
    instead of letting `start()` reject the request;
  - show the status-bar progress after the 250 ms threshold;
  - apply only the newest generation's result; ignore stale completions;
  - show the existing error text on failure and leave the result empty.
- Change `_restore_project_snapshot()` to request only the selected design.
  Do not loop over every design and load every latest result. Other designs
  load lazily when selected. Preserve the current undo/redo semantics and
  status keys.
- Keep the synchronous fast path for the initial open when the
  `ProjectReadResult` already contains the selected design's result.
- Tests:
  - switching to a heavy design does not block the event loop;
  - two rapid switches apply only the last result;
  - a failed load leaves the previous project state usable;
  - undo/redo loads only the selected design and does not request unrelated
    designs;
  - the existing undo/redo, variant, and result-selection tests remain green.
- **Acceptance:** design switch and undo/redo never materialize unrelated runs
  on the GUI thread; stale results cannot overwrite the current design; result
  values and status text are unchanged.

**PIO5 — `ProjectWriteTask` and `ProjectIO.write_project` (P1, M)**

**Status:** done 2026-12-07. PIO6 is next.

- Add one write coordinator/worker that owns this state machine:
  1. validate and prepare the payload in a worker;
  2. return the prepared sizes to the GUI;
  3. run the size/oversized/design-only confirmation on the GUI;
  4. write the payload atomically in a worker;
  5. reopen the session in a worker;
  6. emit a `ProjectWriteResult`.
- Keep `PreparedProject` alive across the confirmation boundary and close it
  exactly once in a `finally` path. On cancel, close it and write nothing.
- Do not block a worker while the GUI confirmation is open. Use one coordinator
  state machine with separate prepare/write/reopen worker invocations (or
  explicit worker slots) through `TaskRunner`; the DTO and `PreparedProject`
  carry state between phases.
- Expose one facade method, for example
  `ProjectIO.write_project(request, *, confirm=...)`. `MainWindow` must not
  call `prepare_payload()`, `prepare_session_payload()`, or `write()` directly.
- Progress: one presenter with "Preparing", "Writing", and "Reopening" phases.
  The write phase can be determinate from `compressed_bytes` only if
  `write_payload()` exposes a real progress callback; otherwise keep it
  indeterminate rather than inventing a timer. Resume or reopen the dialog
  around the modal confirmation instead of leaving only a wait cursor.
- Preserve the existing decisions:
  - Save and Save As use the current project/session and path;
  - Save Design Only strips runs and optimization summaries;
  - compaction sets `retained_only` and reopens the new session;
  - oversized projects still offer compaction, design-only, or cancel.
- Handle the post-write edge case explicitly: if the write succeeds and the
  reopen fails, the file is already written. Return a result that reports the
  written path plus the reopen error; do not report a plain failed save or
  silently keep the old path. The ADR decides whether the window keeps the old
  session or becomes read-only until reopened.
- Tests:
  - a slow fake repository proves prepare, write, and reopen all run outside
    the GUI thread;
  - confirmation cancel writes nothing and closes the spool;
  - prepare failure, write failure, and reopen failure have distinct results;
  - the written container is byte-identical to the current writer for the
    same payload;
  - Save, Save As, Save Design Only, and compaction keep their status keys and
    on-disk results;
  - no temp spool remains after success, cancel, or exception.
- **Acceptance:** explicit saves use one coordinated pipeline; no GUI handler
  prepares or writes a project payload; progress covers prepare through
  reopen; the existing save/load invariant and atomic-write tests pass.

**PIO6 — Background autosave and recovery write (P2, S–M)**

**Status:** done 2026-12-07. PIO8 is next; PIO7 is optional.

- Route `RecoveryController.save()` through the same prepare/write worker steps
  as PIO5, not through the modal `ProjectIO.write_project` facade. Recovery
  keeps its own metadata write and uses a background policy: no modal dialog,
  no `QApplication` wait cursor, and no user-visible interruption.
- Keep the existing cadence: 30 s timer plus the 2 s debounce, the
  `self._simulating` guard, the design-only payload, the 2 MB recovery limit,
  the metadata file, and silent failure behavior.
- Coalesce requests:
  - at most one recovery write in flight;
  - if a newer snapshot arrives during a write, keep only the newest pending
    snapshot and start it after the current write finishes;
  - do not grow an unbounded queue;
  - skip autosave while an explicit save is running and retry after it.
- On window close, stop the timers, cancel or wait with a bounded timeout, and
  let `TaskRunner` detach a stuck write rather than blocking shutdown. Do not
  reintroduce `thread.wait()` without a timeout on the GUI thread.
- Tests:
  - a slow fake recovery repository proves the timer callback returns
    immediately and the GUI loop keeps processing events;
  - two snapshots during one write produce one follow-up write with the newest
    project;
  - explicit save and autosave do not overlap;
  - close during a write is bounded and does not crash;
  - recovery round-trip, corruption handling, and the oversize guard are
    unchanged.
- **Acceptance:** autosave never blocks the GUI thread; recovery files and
  metadata remain identical; failures stay silent as today; no modal dialog is
  introduced.

**PIO7 — Shared progress for bundles and explicit imports (P2, M, optional)**

- Extract the common modal task presenter from `ProjectIO` (dialog creation,
  phase labels, minimum duration, close/failure handling) and reuse it for
  bundle export/import and explicit file imports.
- Standardize the worker failure contract to `failed(object)` and map
  exceptions in one UI helper. Keep the bundle use cases and their DTOs
  unchanged; this is an execution/progress unification, not a format merge.
- Add progress callbacks to bundle import/export only where the use case can
  report real file/byte counts. Do not invent percentages.
- Measure VNA/NEC/MMANA import parsing first. Move an import to a worker only
  when a representative file exceeds the 250 ms threshold; leave trivial
  parses on the simple path. Keep the parser and importer modules independent
  of Qt. If no explicit import exceeds the threshold and bundle progress is
  already adequate, close PIO7 as not needed instead of refactoring for
  symmetry.
- Tests:
  - open, save, bundle export, and bundle import use the same presenter and
    error mapping;
  - a slow bundle or import keeps the GUI responsive and shows progress;
  - failures and cancel paths preserve the current messages;
  - no duplicate `QProgressDialog` implementation remains in `project_io.py`
    and the bundle workers.
- **Acceptance:** shared execution/progress infrastructure is used by all
  explicit file operations that can exceed 250 ms; format-specific use cases
  remain separate; no generic read/write file API is introduced.

**PIO8 — UI responsiveness benchmark, QA, and closure (P1, S)**

**Status:** done 2026-12-07 after the manual desktop pass; the PIO track is
closed.

- Extend the development benchmark with an offscreen UI step: open from a
  path, open from a recent entry, switch design, undo/redo, save, and autosave
  on a synthetic project with at least one large run and one band batch.
  Record wall time, peak RSS, and the maximum GUI event-loop gap measured by a
  heartbeat timer. This is a benchmark, not a CI timing assertion.
- Add deterministic regressions:
  - recording fake stores assert run loading, payload preparation, writing,
    and reopening happen outside the GUI thread;
  - a slow read shows the progress dialog after 250 ms and closes it on all
    outcomes;
  - a stale loser run is never requested (PIO2);
  - design-switch generations discard stale results (PIO4);
  - save confirmation cancel, write failure, and reopen failure are distinct
    (PIO5);
  - autosave coalescing and close are bounded (PIO6).
- Update `docs/ADR/0062-project-file-operation-contract.md`,
  `docs/ARCHITECTURE.md` (project flow and worker boundary), `docs/STATUS.md`,
  `CHANGELOG.md`, and the user guide if progress text or behavior changes.
  Keep EN/ES help in sync for any new phase or dialog label.
- Run the full gate: `ruff check`, `ruff format --check`, both `mypy` passes,
  and the full `pytest` suite, including real `nec2c` tests.
- Manual QA: open the large project from Recent Projects and `File → Open`,
  switch to a heavy design, undo/redo, save, save as, save design only,
  compact, trigger autosave, close during a write, light/dark, EN/ES, and
  font scaling.
- **Acceptance:** the measured 10.6 s open freeze is gone; no GUI handler
  materializes runs or performs multi-megabyte I/O; progress is visible for
  any explicit operation over 250 ms; PIO1–PIO6 are closed; PIO7 is either
  closed or explicitly deferred; the benchmark and QA record are linked; the
  full gate is green.

**Track acceptance:** native project open/save has one read path and one write
path; File > Open, Recent Projects, startup restore, design switch, undo/redo,
Save, Save As, Save Design Only, compaction, and autosave all use the shared
contract; bundle/import operations share progress and error handling where
PIO7 applies. No container, schema, solver, numerical, report, or project-file
format change is included.

**Out of scope:** PF3 pattern-level lazy loading; changing container entries,
manifest, schema, or compression; a generic byte-level read/write service;
a thread pool, async/await framework, or parallel scheduler; changing solver
execution; changing report layouts; relying on OS/network caching for
responsiveness; rewriting unrelated import or export formats.

**Risks and mitigations:**

- Asynchronous design switches can reorder results or act on a deleted design.
  Mitigate with generation checks, disabling result actions while loading, and
  a fast path for the initial open DTO.
- `PreparedProject` temp spools can leak or be closed twice. Mitigate with one
  coordinator owner, `finally`, and explicit success/cancel/failure tests.
- The save confirmation creates a natural state-machine boundary. Keep the
  states small and test cancel at each point; do not hide a second write in a
  worker callback.
- Autosave can race an explicit save or close. Use one writer/queue, coalesce,
  and bound close waits.
- Timing tests are flaky. Use fake slow stores and thread-id assertions for
  CI; keep wall-clock and event-loop-gap measurements in the benchmark record.
- Behavior parity of "latest result" is subtle. Keep the current tie and
  site-ground rules and add a parity test against the old selection logic
  before removing it.

**Effort:** PIO1 S; PIO2 S–M; PIO3 M; PIO4 M; PIO5 M; PIO6 S–M; PIO7 M
(optional); PIO8 S. Estimate 4–6 weeks total, validated after PIO1.

**Likely files:** `docs/ADR/0062-project-file-operation-contract.md`;
`application/project_session.py`; `application/use_cases/open_project.py`;
`application/use_cases/save_project.py`; `application/ports/project_repository.py`
(if a batch accessor is justified); `ui/project_io.py`;
`ui/workers/open_project_worker.py`; `ui/workers/save_project_worker.py`;
new `ui/workers/project_read_worker.py` and `project_write_worker.py` (or
equivalent); `ui/workers/task_runner.py`; `ui/workers/project_bundle_worker.py`;
`ui/main_window.py`; `ui/recovery_actions.py`; `ui/recovery.py`;
`ui/import_actions.py`; `scripts/benchmark_project_io.py` and a new UI
benchmark script; `tests/ui/test_main_window_project.py`,
`tests/ui/test_recent_project_flow.py`, `tests/ui/test_recovery_flow.py`,
`tests/ui/test_workers.py`, `tests/integration/persistence/test_project_container.py`,
and new application/session/fake-store tests.

**Evidence:** the 2026-12-02 reproduction above; the existing PF1/PF2 scale
benchmark (`select` is already 3.75 s for one large run); the current
`scripts/benchmark_project_io.py`; and the new UI benchmark. No new numerical
reference or accuracy claim.

## Product trust and station wave

**Status:** wave 0 (TS1–TS7, DL9) is **done 2026-11-19**; DL1 and DL2 are done,
DL5 is narrowed, and DL7 is implemented as a bounded slice. Wave 2 remains
partial (DL6 first slice); DL3 is closed and DL4 is canceled. Waves 1–2 are the
active product sequence.
**Scope:** product trust, station completeness, and site awareness. **Product
scope:** [`ROADMAP.md`](ROADMAP.md). This wave pauses new antenna families: the
catalog is broad enough, and the next value is answering the questions an
operator asks before building.

This wave is part of the single active queue above. The queue table is
canonical; the subsections below define scope, dependencies, acceptance
criteria, evidence, and risk for each item.

**Priority:** P0 = TS1–TS7 and DL9, **done 2026-11-19**; P1 = DL5, narrowed
2026-11-24; P2 = DL3, DL6, and DL7 (DL3 closed, DL6 partial, DL7 implemented
bounded); P3 = DL8. DL4 is canceled. P0 was the 1.0 gate; P1 and P2 are the 1.1
and 1.2 slices.

**Not in this wave:** the measurement-calibrated model, true multi-band
optimization, parametric custom geometry, CLI/API, a second engine as a
default, macOS packaging, and a large UI refactor. Antenna content work (the
LPDA 7 MHz swept variant and new catalog presets) waits until the
trust/station wave closes. C7h 6 m HexBeam is now an explicit closed
follow-up; remaining content belongs to the later platform or content tracks
and must not be smuggled into 1.0.

### Wave map

| Wave | Release | IDs | Exit criterion |
|---|---|---|---|
| 0 | 1.0 Confidence | TS1–TS7, DL9 | **Done 2026-11-19.** Trust and interoperability green; documentation truthful; no new family work |
| 1 | 1.1 Station | DL1, DL2, DL5 | **Done as narrowed 2026-11-24.** Smith and the bounded tuner check are usable; DL5 mast/guys delivered, boom/tower deferred |
| 2 | 1.2 Site and exploration | DL3, DL6, DL7 | Live preview, stacking, and bounded cliff ground with visible limits |
| 3 | post-1.2 | DL8 | Only after a validated terrain ADR; otherwise explicitly unavailable |

**Wave 0 order (completed 2026-11-19):** TS7 → TS3 → TS6 → TS4 → TS1 → TS2 +
DL9 → TS5. The quick wins made the application feel 1.0; convergence and
metrics followed; VNA import closed the interoperability side.

**Wave 1 order:** DL1 and DL2 are done. DL5 is narrowed to mast and guy wires; no further wave-1 work is planned.

**Wave 2 order:** DL7's bounded cliff slice is implemented; DL4 is canceled by
product decision. The DL6 first slice is implemented (form, schema 71, catalog,
per-port Sources, scene, reports, the splitter/phase-line feed specification,
one shared mast/guy set, the bounded spacing/phase optimizer, per-level
L/Pi/T matching, transformer ratios, branch loss, isolation parasitics, and
the deterministic Wilkinson tolerance check). A measured broadband
splitter/isolation model remains unavailable.

### Wave rules

- Table-stakes items land before delight items. DL1/DL2 are done; do not start
  DL5 while the wave-0 trust gate is open unless the owner explicitly reorders.
- Every item must leave `ruff`, both `mypy` passes, and the full `pytest` gate
  green, including real NEC2C integration where the item touches the solver.
- New UI surfaces require EN/ES strings and help-manifest coverage.
- New persisted fields require an explicit schema migration and a round-trip
  test. Items marked "no schema change" must stay schema-free.
- No new numerical reference, tuner range, terrain correction, or safety claim
  without a traceable source or a visible experimental label.
- Do not add a second backlog. Product scope goes to `ROADMAP.md`; execution
  detail and status stay here.

### TS1 — Convergence study for every wire family

**Status:** **Done 2026-11-19.** The 0.10/0.05/0.025/0.0125 λ ladder is
implemented for any canonical model with the existing segmentation policy,
`resolve_model_quality`, and `validate_segmentation`. The dialog reports R, X,
|Z|, SWR, per-wire Δ/a, gain/takeoff at the ends, invalid densities, and
cancellation; CSV export and the self-consistency thresholds are documented in
[`CONVERGENCE_STUDY.md`](CONVERGENCE_STUDY.md). Real NEC2C covers dipole,
vertical with radials, Yagi, and custom wire. Full gate: 4,147 passed, 1
skipped; NEC2C 165 passed. No schema or solver change.

**Goal:** answer "does this model converge?" without pretending that
self-consistency proves accuracy.

**Scope (MVP):**
- Domain `ConvergenceStudy`: run the same canonical `AntennaModel` at 3–5
  segment densities, for example 0.10λ, 0.05λ, 0.025λ, 0.0125λ, or a documented
  per-wire scale factor.
- Reuse `resolve_model_quality` and `validate_segmentation`; do not add a new
  solver or a new accuracy claim. The family adapter is not required; custom
  and imported wire models participate.
- Report R, X, Z magnitude, and SWR at the design frequency; pattern gain and
  takeoff angle at the coarsest and finest densities only (not every density);
  Δ/a per wire; divergent or invalid points; cancellation.
- Application use case and worker; results tab or dialog; CSV export.
- Label the verdict **self-consistency**, not accuracy.

**Out of scope:** cross-engine comparison (separate later item); adaptive mesh
optimization; automatic geometry repair.

**Dependencies:** existing segmentation policy, `resolve_model_quality`, and
`Nec2cSolver`. A short design note or ADR records the density ladder and the
verdict threshold. No schema change.

**Acceptance:**
- A dipole, a vertical with radials, a Yagi, and a custom wire model can be run
  at 3+ densities.
- The result states converged / marginal / not converged and shows the metric
  spread; the threshold is documented.
- Cancellation keeps completed densities but marks the study partial.
- The UI and report say "self-consistency"; no report claims validated accuracy.
- Unit tests cover the domain study; real NEC2C integration tests cover the
  representative models.

**Evidence:** no new numerical reference. Use reference cases and convergence
invariants; an independent reference is required only if a threshold is
presented as an accuracy limit.

**Risk / mitigation:** medium. The risk is interpreting a flat curve as
correct. Mitigation: the self-consistency label, a documented threshold, and a
one-week spike on representative models (dipole, vertical with radials, Yagi,
custom wire) to calibrate it. A later cross-engine check is the stronger test.

**Effort:** M (2–3 weeks). **Release:** 1.0.

### TS2 — Decision metrics, band-plan overlay, and circular polarization

**Status:** **Done 2026-11-19.** The shared metrics module defines the 2:1
bandwidth (with explicit sweep-edge unbracketing), HPBW, front-to-back,
sidelobe level, takeoff, efficiency, directivity, realized gain, pattern
resolution, and descriptive CP metrics. The Diagnostics card, SWR band-edge
markers, frequency CSV, and HTML/PDF reports expose them; missing pattern data
is explicitly unavailable. Full gate: 4,154 passed, 1 skipped; NEC2C 165
passed. See [`RESULT_METRICS.md`](RESULT_METRICS.md).

**Goal:** turn the result tables into a one-screen answer: does this design
cover the band, how wide is it, where does it point, and what polarization does
it produce?

**Scope (MVP):**
- Domain metric module: 2:1 SWR bandwidth (reuse or relocate
  `measure_bandwidth_hz` from the optimizer into a shared metrics module),
  half-power beamwidth in azimuth and elevation, front-to-back, sidelobe level,
  takeoff angle, efficiency, directivity, and realized gain.
- Amateur-band edges on the SWR chart from the existing band catalog;
  region-specific plans remain a later content item.
- CP: axial ratio, polarization sense, CP gain, and cross-polar discrimination,
  using the existing `axial_ratio`, `tilt_deg`, `polarization`, `e_theta`, and
  `e_phi` values.
- Results card and CSV columns; no solver change.
- Definitions documented in `USER_GUIDE.md` and, if the formulas need a
  normative home, a new `docs/RESULT_METRICS.md`.

**Out of scope:** propagation, coverage maps, legal band privileges.

**Dependencies:** TS1 soft (shared result extraction); band-plan data.

**Acceptance:**
- A multiband design shows 2:1 bandwidth against each selected band edge.
- A 2:1 bandwidth that reaches the sweep edge is reported as unbracketed, not
  as a finite value.
- A Yagi shows HPBW in both planes, F/B, and takeoff; HPBW and F/B report the
  pattern resolution and are not presented as more precise than the sampling.
- A circular test case shows axial ratio, sense, and CP gain.
- Missing far-field data produces an explicit unavailable value, never a silent
  zero.
- CSV and HTML/PDF report rows cover the new metrics.

**Evidence:** standard definitions; compare with a reference case for each
formula. CP requires a traceable circular reference or an explicitly heuristic
test; do not invent a gain value.

**Risk / mitigation:** low–medium. Definition ambiguity (HPBW near nulls, F/B
cut choice, band edges) is the main risk. Mitigation: one normative definition
per metric, a test case per definition, and a visible tooltip.

**Effort:** M (2–3 weeks) plus S–M for CP (1–2 weeks). **Release:** 1.0.

### DL9 — Circular-polarization metrics

**Status:** **Done 2026-11-19 with TS2.** Axial ratio, sense, co-pol CP gain, and
cross-polar discrimination are exposed in the decision card, CSV, and reports.
The formulas and the explicit "descriptive, not validated circular gain" label
are documented in [`RESULT_METRICS.md`](RESULT_METRICS.md). Tests cover
perfect-circular and linear cases. No solver change.

### TS3 — NEC-2 deck export and copy

**Status:** **Implemented 2026-11-19.** The export and copy actions use the
current design/spec, the header records provenance without paths or raw output,
and a real NEC2C round-trip reproduces the simulated impedance. Full gate:
4,107 passed, 1 skipped; NEC2C integration: 161 passed. A third-party NEC GUI
reader is the remaining manual release check.

**Goal:** make the canonical model portable and auditable.

**Scope (MVP):**
- **File → Export → NEC Deck...** and **Copy NEC Deck**.
- Reuse `Nec2InputWriter` and the current `SimulationSpec`; include a comment
  header with project, design, frequency plan, ground, segmentation, and
  application/solver version.
- Do not include raw solver output or private paths.
- Tests: export, parse/run with NEC2C, and compare impedance with the simulation
  within the documented tolerance.

**Out of scope:** EZNEC `.ez` export, NEC-4/5 cards, batch export of every
variant.

**Dependencies:** none.

**Acceptance:**
- The exported deck runs in `nec2c` and reproduces the simulation impedance
  within the documented tolerance.
- The file opens in at least one external NEC reader (manual QA).
- The deck is deterministic for the same project and spec.
- The action is disabled with an explicit reason when no design exists.

**Evidence:** NEC2C round-trip; external reader QA.

**Risk / mitigation:** low. Format drift is the risk; the round-trip test is the
guard.

**Effort:** S (3–5 days). **Release:** 1.0.

### TS4 — Autosave and crash recovery

**Status:** **Done 2026-11-19.** Autosave writes an atomic project recovery
payload and metadata to the application-data folder, never overwriting the
project. Startup offers recover or discard; a missing original path falls back
to **Save As**; normal save/close removes the copy; Preferences can disable it.
A follow-up removed the post-simulation CPU regression: recovery snapshots now
exclude completed runs/raw solver output, are debounced after design edits and
capped at 2 MB, and result-only changes do not trigger autosave. Full gate:
4,170 passed, 1 skipped; NEC2C 165 passed. Schema unchanged.

**Goal:** never lose a design to a crash, power loss, or accidental close.

**Scope (MVP):**
- Atomic autosave to a recovery file in the project directory or a
  platform-appropriate recovery folder; never overwrite the project.
- Detect a recovery file on startup; offer restore/discard; preserve the
  original path and dirty state.
- Opt-out in Preferences; clear the recovery file after a successful save.
- Tests: simulated crash, read-only directory, corrupt recovery file, project
  moved or deleted.

**Out of scope:** cloud sync, version history, auto-commit.

**Dependencies:** none; schema unchanged.

**Acceptance:**
- Killing the process mid-edit leaves a recoverable file.
- Restore produces the same project and design state; discard removes it.
- A missing project path falls back to **Save As**.
- No recovery file is left after a normal save/close.

**Evidence:** n/a (reliability).

**Risk / mitigation:** low. The risk is a confusing restore or a stale recovery
file; explicit prompts and tests mitigate it.

**Effort:** S–M (1 week). **Release:** 1.0.

### TS5 — VNA import 2.0

**Status:** **Done 2026-11-19.** CSV, `.s1p`, and port-selected `.s2p` files
import individually or in batches, including drag-and-drop. Parsing handles
locale numbers, semicolon delimiters, thousands separators, per-row units,
NanoVNA Saver/RigExpert/miniVNA/DG8SAQ detection, and a manual mapping fallback
remembered for the session. Duplicate names prompt replace/numbered copy;
malformed rows and oversized files are rejected. Full gate: 4,166 passed, 1
skipped; NEC2C 165 passed. No schema change.

**Goal:** import the sweeps radio amateurs actually have without manual
spreadsheet surgery.

**Scope (MVP):**
- `.s2p` in addition to `.s1p`; for `.s2p`, use S11 only with an explicit
  port selection and never silently use S21. Keep the existing one-port path
  for S11.
- Analyzer presets or auto-detection for NanoVNA Saver, RigExpert, miniVNA, and
  DG8SAQ; keep a manual column-mapping dialog as the fallback.
- Locale-aware number parsing: decimal comma, semicolon delimiter, thousands
  separators; units in headers (Hz–GHz).
- Drag-and-drop and multi-file import; one measurement per file or one session;
  explicit duplicate handling.
- Untrusted-input tests: huge files, malformed rows, mixed units. No archive
  extraction is involved.

**Out of scope:** live VNA control, calibration math beyond the file's
reference plane, S-parameter de-embedding.

**Dependencies:** none; no domain change.

**Acceptance:**
- A NanoVNA Saver CSV with decimal comma and `;` imports without editing.
- A RigExpert `.s1p` and a `.s2p` import with the correct reference impedance.
- Mapping choices are remembered for the session and shown in the measurement
  metadata.
- Malformed data is rejected with a row/column message; no silent drop.

**Evidence:** n/a (data import); keep sample files anonymized in tests.

**Risk / mitigation:** medium. Format variety is the risk; the manual mapping
dialog is the escape hatch.

**Effort:** M (2–3 weeks). **Release:** 1.0.

### TS6 — Recent projects and start-page examples

**Status:** **Done 2026-11-19.** Recent files persist in QSettings, show only
the file name, remove missing entries, and support an optional startup restore.
The start page creates normal dipole/Yagi/vertical example projects and opens
the reference library. No schema change. Full gate: 4,120 passed, 1 skipped;
ruff and both mypy passes green.

**Goal:** reduce the time from launch to a useful design.

**Scope (MVP):**
- Recent list in QSettings with path, name, and last-opened timestamp;
  missing-file handling and **Remove from list**.
- Start page: New, Open, Help me choose, Open example (dipole, Yagi, vertical),
  and Reference design library.
- Optional **Restore last project** toggle in Preferences.
- Show the file name, not the full path, on the start page.

**Out of scope:** cloud recent list, thumbnails, project templates beyond the
existing catalog.

**Dependencies:** none.

**Acceptance:**
- The recent list persists across restarts and removes missing files with a
  message.
- Opening an example creates a normal project through the existing creation
  path.
- No new persistence schema.

**Evidence:** n/a.

**Risk / mitigation:** low. Path privacy is the only concern; the file-name
display is the mitigation.

**Effort:** S (3–5 days). **Release:** 1.0.

### TS7 — Documentation truth pass and status review

**Status:** **Done 2026-11-19.** The known stale claims are corrected, the
pre-alpha label is now pre-1.0, template limitations point to their single
source, schema 56 is documented, and a documentation test guards the corrected
strings. Full gate: 4,098 passed, 1 skipped; ruff and both mypy passes green.

**Goal:** make the documentation match the shipped behavior before 1.0.

**Scope (MVP):**
- Audit `README.md`, `USER_GUIDE.md`, `SOLVER_ADAPTER.md`, `ARCHITECTURE.md`,
  `DOMAIN_MODEL.md`, and the evidence/limitation text for stale claims.
- Known examples: realized gain/directivity separation, boom/turning-radius
  constraints, feed-line loss in realized gain, persisted results, and progress
  reporting.
- Single-source the limitation list where practical; at minimum, link every
  limitation to its ADR or evidence source.
- Review the "pre-alpha" status after the 1.0 gate.
- Add a documentation test or script that fails on the known stale strings.

**Out of scope:** rewriting the user guide, translating docs, marketing.

**Dependencies:** none.

**Acceptance:**
- No known contradiction remains.
- The README status matches the release state.
- The limitation list is generated or checked from one source.
- The changelog records the documentation correction.

**Evidence:** n/a.

**Risk / mitigation:** low. The risk is missing a contradiction; the test and a
checklist of the known examples mitigate it.

**Effort:** S (2–4 days). **Release:** 1.0.

### DL1 — Smith chart and matching workbench

**Status:** **Done 2026-11-19.** The Smith tab, normalized locus,
reference-plane selector, measured overlay, hover readout, marker, editable
feed-line preview, automatic L/Pi/T matching preview, and PNG/SVG/CSV export
are implemented. Manual matching-preview editing landed 2026-11-29; network
optimization remains a follow-up; the preview is a starting design, not an
optimized network.

**Goal:** make impedance transformation visible and interactive.

**Scope (MVP):**
- Pure domain `smith_chart.py`: Γ from Z, Z from Γ, normalized/denormalized,
  constant-R/X circles, and cursor readout.
- Results view: Smith tab with impedance locus per frequency; measured versus
  simulated overlay; marker at the selected frequency.
- Feed-line transformation preview: length, Z0, velocity factor; before/after.
- Matching network preview: reuse `MatchingNetwork`; L/Pi/T; ideal versus
  lossy; target marker.
- Export PNG/SVG and CSV; no solver change.

**Out of scope:** full circuit editor, arbitrary S2P blocks, network optimizer
(separate).

**Optional follow-up:** a per-part component database with voltage/current
ratings. The project matching dialog and the Smith preview editor already accept
direct L/Pi/T values; the preview is not saved as the project network. Tuner
Matchability shows per-branch estimates and accepts generic operator limits, but
it does not identify a specific part.

**Dependencies:** existing `MatchingNetwork`, `FeedLine`, and
`FrequencyResult`.

**Acceptance:**
- A 50 Ω load maps to the center; a known L network moves the locus to the
  target; the cursor readout matches the table.
- The measured/simulated overlay uses the same reference impedance and reports
  it.
- Large sweeps are decimated for drawing but keep every point in CSV.
- No electromagnetic calculation in the widget.

**Evidence:** Γ/Z identities and network transformations against known values.

**Risk / mitigation:** low–medium. UI performance and network integration are
the risks; a point cap and pure-domain tests mitigate them.

**Effort:** M–L (3–6 weeks). **Release:** 1.1.

### DL2 — Tuner matchability and realizable components

**Status:** **Done 2026-11-20.** **Tools → Tuner Matchability...** designs a
bounded L/Pi/T network at each simulated frequency, or at the worst sampled
point inside each amateur band, snaps components to ideal/E12/E24, applies the
optional Q loss, and reports status, SWR, loss, limiting part, and input/load
voltage/current at the entered power. Out-of-range L/Pi/T designs try a bounded
best-effort search and bypass when they do not improve the raw SWR. Per-branch
L/Pi/T voltage/current detail, the per-band worst-point sweep, and generic
operator branch V/I limits were added 2026-11-30. A per-part component database
remains a follow-up.

**Goal:** answer "will my ATU match this, and what real parts do I need?"

**Scope (MVP):**
- Domain tuner model with C/L ranges, topology (L/Pi/T), best-effort match,
  bypass, loss, voltage, current, and power dissipation.
- Per-band table: matchable / best effort / not matchable, achieved SWR,
  component values, loss, and limiting part.
- Tuner ranges are analysis inputs; persist a selected tuner only if the editor
  needs to remember it, with a schema migration.
- Real component layer: E24/E12 nearest values, Q/ESR, voltage/current ratings,
  ideal versus real comparison; apply to the existing matching network and load
  editors.
- Sources: standard series, manufacturer data, and documented generic ranges
  where a specific unit is unknown; label generic ranges as such.

**Out of scope:** a full ATU database, automatic band switching, thermal model,
price catalog.

**Dependencies:** ADR for the tuner model and component-range policy; DL1 soft
(Smith is the natural front-end); existing `MatchingNetwork`; no solver change.

**Acceptance:**
- A random wire is marked matchable on the bands the selected tuner covers,
  with achieved SWR and loss; unsupported bands are explicit.
- The best-effort state is visible; bypass is never silent.
- Voltage/current warnings appear near ratings.
- The BOM/report shows real values and ratings.

**Evidence:** component series; manufacturer/documented tuner ranges. Do not
claim universal tuner capability without a source.

**Risk / mitigation:** medium. Model fidelity is the risk; keep "generic range"
labels and a visible limitation.

**Effort:** M–L (3–6 weeks). **Release:** 1.1.

### DL3 — Live tuning preview

**Status:** **Done 2026-11-27.** A managed-dimension selector covers the
primary dimension plus family-specific length dimensions such as height,
spacing, radial length, feed height, reflector spacing, the Flower Pot feed and
choke heights, and the trapped-Yagi trap inset. The coarse single-frequency
preview, debounce/cancel, stale-result guard, preview badge, optional coarse
elevation-cut pattern preview, and apply/full-run path are implemented. The
selector also covers managed angles, counts, and transformer/feed ratios.
**Apply and simulate** closes the dialog and starts the full simulation.

**Goal:** make geometry exploration immediate without replacing the full
simulation.

**Scope (MVP):**
- Select and drag a managed length dimension (primary, height, spacing, radial
  length, feed height, reflector spacing, and similar) and run a coarse
  single-frequency solve with pattern disabled; debounce and cancel.
- Preview badge and "preview" label in the status bar; no reports or saved
  results from preview.
- Commit applies the value through the normal adapter and runs the full
  simulation.
- Performance budget: about 200–500 ms for a typical dipole on the development
  machine; large models fall back to "release to update".
- Tests for cancellation, stale responses, and no accidental persistence.

**Out of scope:** continuous full-pattern solving, GPU acceleration, optimizer
replacement. A non-modal tool-window variant was **declined by product decision
on 2026-11-30**; it would only change workflow and would add stale-baseline and
concurrent-simulation lifecycle complexity. Additional family-specific managed
values remain incremental follow-ups.

**Dependencies:** existing worker/cancellation; no solver change.

**Acceptance:**
- Dragging a length updates SWR and impedance in preview; releasing stops the
  worker.
- A stale result never overwrites a newer one.
- Commit produces a normal simulation and undo entry.
- Apply closes the dialog and starts the full simulation.
- Preview values are visibly marked and never exported as final.

**Evidence:** performance benchmark; no accuracy claim.

**Risk / mitigation:** medium. UI latency and stale results; request IDs,
cancellation, and a coarse mode mitigate them.

**Effort:** M–L (3–6 weeks). **Release:** 1.2.

### DL4 — Near-field and RF exposure (canceled)

**Canceled 2026-11-24.** The product owner judged near-field/RF-exposure
compliance modeling not relevant enough to the amateur design workflow to
justify the solver, standards, and safety-claim work. Do not start it.

### DL5 — Support structures

**Status:** **Explicitly narrowed 2026-11-24.** The delivered 1.1 slice is the
optional vertical mast conductor behind the Yagi reflector with editable
diameter and offset, normal wire geometry, optional 2–4 guy wires, scene/BOM
coverage, ADR-0048, and schema 57–58. It is not connected to the elements. The
conductive boom, tower, bonded/insulated attachments, and structural hardware
are deferred pending a dedicated ADR/spike; no further 1.1 work is planned.

**Boom decision (2026-11-20): deferred.** Do not implement a conductive boom
as another mast-like field. It changes the wire graph and feed junction at every
element center, so it needs a dedicated ADR and NEC2C spike before code. A
mechanical/insulated boom is the low-risk fallback if the electromagnetic model
cannot be validated. Tower, attachments, and structural hardware remain open.

**Goal:** include the metal around the antenna in the model.

**Scope (MVP):**
- Domain support objects: boom, mast, tower, and guy wire; material, diameter,
  height, attachment points, insulated/bonded options. This is a model
  extension, not a new catalog antenna family.
- Yagi option **Model boom**; mast/tower object for verticals and beams; guy
  wires as wires.
- Scene, wire schedule, BOM, construction notes, and reports.
- Warnings when a support is visible in the installation profile but not
  modeled.
- ADR for the canonical model extension; schema migration.

**Out of scope:** structural analysis, wind load, concrete, climbing safety.

**Dependencies:** ADR; existing `Wire`/`AntennaModel`; scene/report paths.

**Acceptance:**
- A Yagi with boom and mast simulates and draws both; the wire schedule
  includes them.
- Bonded versus insulated attachment changes the model and is visible.
- The report states what is and is not modeled.
- Existing projects migrate with no support structures.

**Evidence:** structural tests; evidence B/C. No gain/impedance accuracy claim
without a reference.

**Risk / mitigation:** medium. Geometry/attachment complexity; tests and a
narrow MVP (straight cylinders) mitigate it.

**Effort:** M–L (3–6 weeks). **Release:** 1.1.

### DL6 — Stacked Yagi arrays

**First slice implemented (2026-11-25):**
[`ADR-0049`](ADR/0049-stacked-yagi-composed-family.md) composes two to four
identical Yagis with an ideal source progression. The slice delivers the
domain model, schema 71, both catalog routes, the embedded Yagi/stack form,
per-port **Sources** results, front-elevation scene and dimensions, design and
construction reports, a multi-boom BOM, a real `nec2c` two-port test, an
optional splitter + phase-line feed specification, and a bounded spacing/phase
optimizer inside the maximum top-height envelope. A network mode adds a 1 cm
numerical splitter node and co-simulates lossless NEC TL cards to every level,
including the reference line, and reports every network port; a user-entered
matched line loss plus a per-port mismatch correction is applied to realized
gain. One shared mast and optional guy set are modeled across every level, and a
beta/hairpin match or folded driven element is built at every driven element. A
pure-Python N-port
feed-network solver, NEC antenna Y-matrix extraction, and a user-facing
Wilkinson divider mode are implemented and validated against the standard
Wilkinson, scikit-rf, and the existing NEC TL co-simulation. Folded driven
elements are copied to every level as geometry-only, with optional ideal
per-level transformer ratios, matched branch loss, isolation-resistor
series/parallel parasitics, and a deterministic tolerance corner check in
Wilkinson mode. A measured broadband splitter/isolation model remains a
follow-up. Evidence is C and no
stacking gain is claimed. See also
[`spikes/dl6-stacked-yagi-spike.md`](spikes/dl6-stacked-yagi-spike.md).

**Delivered in the first slice:**
- A two-level stack runs with two driven sources; the `Sources` table reports
  R/X/power for each port. In ideal and phase-line mode the primary SWR stays
  on level 1; network mode uses the splitter-node input.
- The scene opens in front elevation, shows the level spacing and the complete
  wire model, and warns that plan view collapses the levels.
- Reports show levels, spacing, top height, phase step, amplitude ratio, and
  the ideal-feed limitation; the BOM uses one boom per level.
- A vertical-polarized stack rejects overlapping levels.
- The base editor can add a folded driven element inside a stack; its mast/guy
  fields are shared by all levels and its beta/hairpin match fields are applied
  to every driven element. Wilkinson mode adds per-level ideal transformer
  ratios and matching networks for the folded geometry.
- Phase-line mode derives the excitation phase from the extra line length per
  level, records the reference length, velocity factor, Z0, and splitter excess
  loss, and applies that loss to realized gain.
- Network mode adds a 1 cm numerical splitter node, co-simulates lossless NEC
  TL cards from that node to every level including the reference line, reports
  every network port, and applies a user-entered matched line loss plus a
  per-port mismatch correction to realized gain while the primary SWR stays the
  lossless node input.
- One shared mast and optional guy set run from ground to the top boom; the
  base Yagi's support fields are interpreted once for the whole stack.
- An N-port feed-network solver and NEC antenna Y-matrix extraction are
  validated; the Wilkinson divider mode exposes them in schema 71, the editor,
  reports, and the construction-sheet feed-network table, with a
  reconstructed pattern, optional per-level L/Pi/T matching networks, optional
  ideal transformer ratios, matched branch loss, isolation-resistor series/parallel
  parasitics, and a deterministic tolerance corner check; the conductor BOM
  remains conductor-only.
- The optimizer searches level spacing and either the ideal phase step or the
  line increment inside the maximum top-height envelope; the level count, base
  Yagi, and amplitude ratio stay context. In Wilkinson mode it rebuilds the
  feed-network spec for each candidate, including the per-level networks.

**Remaining work:** a measured broadband splitter S-parameter/isolation model. The [measured-splitter spike](spikes/dl6-measured-splitter-spike.md) (2026-11-26) concludes that this needs measured S3P/S4P data, multi-port Touchstone support, and an embedded-data/provenance ADR; no measured model is implemented. The earlier [feed-network spike](spikes/dl6-feed-network-spike.md) rejects
scalar isolation post-processing and proposes
[ADR-0054](ADR/0054-bounded-multiport-feed-network.md): an N-port solver and a
bounded equal N-way Wilkinson with star isolation at a declared design
frequency. The per-level L/Pi/T branch and a bounded tolerance corner check are
implemented; a frequency-dependent non-ideal splitter/isolation model and
frequency-dependent component loss remain.

**Goal:** answer "two stacked Yagis or one bigger one?"

**Scope (MVP):**
- Composed family: 2–4 identical Yagis, vertical spacing, phase-line lengths,
  feed split, and optional power-divider loss. This is a composed array
  capability, not a new catalog antenna family; it reuses the Yagi elements.
- Multi-source model and `TransmissionLine` reuse; per-port impedance and
  pattern.
- Optimizer variables for spacing and phase with mechanical constraints.
- Scene, reports, construction notes; ADR.
- Evidence: published stack measurement if available; otherwise B/C and a
  visible limitation.

**Out of scope:** full antenna farm, arbitrary feed networks, tower interaction
(covered by DL5 if enabled).

**Dependencies:** DL5 soft; multi-source model; ADR; schema migration for the
composed stack design.

**Acceptance:**
- **Delivered:** a two-level stack runs with per-port impedance and the
  combined pattern; a three-level stack is covered by the form/domain tests.
- **Delivered:** the report shows the stack dimensions and feed notes.
- **Delivered:** no gain claim beyond the evidence level.
- **Delivered:** spacing/phase optimization respects the maximum top-height
  envelope; spacing cannot overlap vertical-polarized elements.

**Evidence:** traceable stack reference or B/C. Do not invent a stacking gain.

**Risk / mitigation:** medium–high. Feed network and evidence; a one-week spike
with a published stack mitigates it.

**Effort:** L (6–8 weeks). **Release:** 1.2.

### DL7 — Native ground screen and cliff ground

**Decision and implementation (2026-11-24):**
[ADR-0051](ADR/0051-bounded-cliff-site-ground.md) implements only the
cliff/second-medium far-field profile. It adds one optional project-level
`SiteGroundProfile`, applies it at simulation/export time, emits `RP 2`/`RP 3`,
and states that SWR and currents are unchanged. The native radial screen remains
unavailable until a measurement or published reference exists. Schema 60 adds
`site_ground` with a metadata-only 59→60 migration. A real nec2c test confirms
the impedance is unchanged while the far-field pattern differs. No external
site reference is available, so the B/C evidence label stands and no further
validation is planned.

**Goal:** use the ground information the engine already supports before building
a full terrain model.

**Scope (MVP):**
- Extend `GroundModel` with optional radial-screen and second-medium/edge
  fields; emit the extended `GN` card; parse the status.
- UI: ground preset **Radial screen** and **Cliff / second medium**; scene and
  report notes; schema migration.
- Compare with the current dense-wire radial approximation and the NEC-2
  manual examples; label as B/C.
- Do not claim full terrain; this is a straight edge and a radial screen.

**Out of scope:** faceted terrain, diffraction, arbitrary height profiles,
buried conductors.

**Dependencies:** ADR; spike on `GN` semantics; existing input writer.

**Acceptance:**
- A vertical with a radial screen runs with the native card; the result is
  compared with the dense-wire approximation and the difference is documented.
- A two-medium/edge case runs and changes the pattern consistently.
- The UI states the straight-edge limitation.
- Projects without the new fields migrate unchanged.

**Evidence:** NEC-2 manual; dense-wire comparison; reference case if available.
No invented terrain correction.

**Risk / mitigation:** medium–high. `GN` semantics and validation are the risks;
a one-week spike and a strict B/C label mitigate them.

**Effort:** M–L (3–6 weeks). **Release:** 1.2.

### DL8 — Full terrain model

**Goal:** model a real site beyond a straight edge.

**Scope:** only after DL7 and a validated terrain model or a second engine. A
faceted far-field model or an external engine adapter must be selected by an
ADR; the current flat-current solve stays explicit.

**Out of scope until the ADR:** arbitrary terrain, buildings, vegetation,
diffraction, multiple bounces.

**Dependencies:** DL7; ADR; possibly a second engine.

**Acceptance:** the ADR selects a traceable model; the implementation reproduces
the chosen reference; otherwise the feature remains explicitly unavailable. No
fudge factor.

**Evidence:** traceable terrain reference or measurement; B/C at best.

**Risk / mitigation:** high. Do not start before DL7 and the ADR.

**Effort:** XL (8+ weeks). **Release:** post-1.2.

## VR1 — Sloped vertical radials (uniform droop)

**Status:** **implemented 2026-11-24.** **Priority:** bounded vertical geometry
enhancement; see ADR-0052 for the accepted decisions and limitations.

**Motivation:** the vertical and loaded-vertical templates currently generate
all radials in the horizontal plane at `base_height_m`. The existing
`radial_angle_deg` is the azimuth of the first radial, not a droop angle. Sloped
radials are common for elevated quarter-wave verticals and for ground-mounted
radial skirts, and NEC-2 already supports them as ordinary straight wires. The
missing work is parametric modeling, validation, persistence, presentation, and
optimizer coverage, not a solver feature.

**Goal:** add one uniform downward angle to the generated radial set so users
can model a radial skirt without converting to custom wires.

**Implementation (2026-11-24):** schema 61 stores `radial_droop_deg` with a
default of 0. The domain keeps physical radial length, exposes horizontal span
and tip height, rejects tips at or below ground when the base is elevated, and
round-trips droop through custom wires. The editor caps the angle with the
current base/radial length; the scene labels the plan span instead of the
physical length; the design summary and construction sheet add droop and tip
height. Live tuning exposes the angle when the current geometry allows it, and
the locked optimizer variable has a hard tip-clearance constraint. A real
`nec2c` sloped-radial case completes with positive resistance.

**Scope (MVP):**
- Add `radial_droop_deg` to `VerticalParameters`: 0° horizontal, positive tips
  down, bounded below 90°; keep 0° bit-identical to the current geometry.
- Define `radial_length_m` as the physical conductor length. Endpoint:
  `r = L cos(delta)`, `z = base_height - L sin(delta)`; document the horizontal
  footprint and tip height.
- Validate that radial tips stay at or above ground; for ground-backed models,
  decide and document the NEC clearance policy. Do not let a sloped tip bypass
  the current 1 cm clearance silently.
- Reconstruct the droop in `from_custom_parameters()`; today it uses only
  `hypot(x, y)` and would flatten a sloped custom radial.
- Add the editor field, EN/ES label and help, enablement when `radial_count > 0`,
  and preserve it in `_preserve_estimate_context()`.
- Update the scene summary and plan-inset dimension: a physical radial length
  cannot be labelled over a shorter horizontal projection. Use the horizontal
  footprint or a true-length callout; the wire schedule remains authoritative.
- Add design-summary and construction-sheet rows for droop and tip height;
  replace the "in the base plane" construction note.
- Persist with the next schema bump (61 at the time of writing) and a
  no-value-rewrite migration; regenerate the example container and update the
  schema truth tests.
- Add family-optimizer coverage: a bounded variable with a hard tip-clearance
  constraint, or an explicit context classification. Do not leave the field
  uncovered.

**ADR decisions:** `radial_droop_deg`, positive-down convention, range
`0 <= droop < 90`, physical radial length, tips above ground when the base is
elevated, locked optimizer variable with a tip-clearance constraint, and no
`PhasedVerticalParameters` field in this slice.

**Out of scope:** independent angle or length per radial; arbitrary radial
layouts (use custom wires); buried or soil-contact radials; the native NEC `GN`
radial screen; performance claims or an "optimal" droop preset without a
traceable source.

**Likely files:** `domain/antennas/vertical.py`,
`domain/optimization/families/vertical.py`, `persistence/schema.py`,
`persistence/constants.py`, `persistence/container.py`,
`ui/widgets/vertical_form.py`, `ui/widgets/radial_presets.py`, `ui/i18n.py`,
`ui/main_window.py`, `ui/geometry/builder.py`, `reporting/design_summary.py`,
`reporting/construction_sheet.py`, `simulation/assumptions.py`, and the
corresponding domain, persistence, UI, scene, reporting, optimizer, and NEC2C
tests. Include `phased_vertical.py` and its form/payload only if that scope is
accepted.

**Acceptance:**
- A vertical with droop greater than zero has connected radials, exact 3D wire
  lengths, and tips at the declared height; droop = 0 reproduces the current
  canonical wires.
- Invalid tips are rejected with a clear message; a ground-backed simulation
  does not emit a wire endpoint at `z = 0` through the clearance gap.
- `to_custom_parameters()` and `from_custom_parameters()` round-trip the droop.
- Old projects load at 0° with unchanged geometry; the new schema round-trips
  and the previous schema migrates.
- EN/ES help is in the manifest; the estimate-context and preset behavior are
  tested.
- The scene, wire schedule, design summary, and construction sheet agree.
- The optimizer either explores the field with a hard constraint or states why
  it is installation context; field-coverage, determinism, and Apply Best pass.
- A real nec2c sloped-radial case completes with positive input resistance.
- No new numerical reference or performance claim is added.

**Tests:** domain validation and round-trip; schema migration; UI form, help,
and presets; scene contract and plan dimension; reporting; optimizer
registry/constraints; real nec2c integration; documentation truth. Keep the
golden scenes unchanged unless the default scene intentionally changes.

**Evidence:** structural/experimental; the family remains B/C for starting
dimensions. Sloped-radial performance is not independently validated; do not
invent an optimum.

**Risk / mitigation:** medium. The main risks are ground clearance and
presentation semantics, not the geometry formula. An ADR plus one real nec2c
case and explicit tip validation mitigate them.

**Effort:** M (1–2 weeks). **Release:** unassigned; not before the ADR and the
current 1.1/1.2 priorities.

## FP1 — Flower Pot half-wave family

**Status:** **implemented 2026-11-26 (schema 72; feed/choke revision schema
73); QA closed 2026-11-27.** **Priority:** P2 catalog/VHF. The length spike
selected Option A, ADR-0055 is implemented, and the family is in the catalog
with both routes, estimator, optimizer, scene, reports, and real `nec2c`
2 m/6 m coverage. The manual visual pass confirmed the physical feed/choke
split and the pattern overlay anchor; see
[`archive/qa/QA_PASS_2026-11-27_fp1.md`](archive/qa/QA_PASS_2026-11-27_fp1.md).
**Decision:** [ADR-0055](ADR/0055-flower-pot-half-wave-family.md), with the
spike in [`spikes/fp1-flower-pot-length-representation.md`](spikes/fp1-flower-pot-length-representation.md).

**Motivation:** the VK2ZOI Flower Pot is a popular, inexpensive 2 m/6 m portable
vertical. It is a coaxially fed vertical half-wave dipole, not an end-fed wire
and not a vertical with radials. The app can approximate it as a custom vertical
dipole today, but it cannot represent the coax construction, the resonant choke,
the conduit loading, or the physical-versus-electrical cut lengths. The catalog
has J Pole/Slim Jim, Ringo, discone, and vertical templates; a guided Flower Pot
fills a real VHF/portable gap without adding a solver dependency.

**Goal:** add the half-wave Flower Pot as a first-class family with honest
construction guidance and a bounded electromagnetic equivalent. The published
2 m and 6 m dimensions are the starting references; the model must not claim a
validated 50 Ω match, gain, or choke impedance.

**Scope (MVP):**
- Add `FlowerPotParameters` with frequency, physical top and bottom lengths,
  top and bottom radii, a construction shortening factor, a positive feed
  height, a construction-only choke height, material/ground, and construction
  context for the coax/conduit/choke.
- Generate two collinear canonical wires as the radiating arms. The physical
  feed is at the bottom of the choke; the two-wire NEC equivalent source is at
  the arm junction. The lower wire ends at the choke; the feedline below the
  choke is the project `FeedLine`, not antenna geometry.
- Use an ideal common-mode choke in the MVP. The UI, reports, and evidence state
  that the real choke impedance, common-mode current, coax dielectric loss, and
  conduit dielectric body are not modeled.
- Resolve physical versus electrical length in the spike. The selected option
  must keep the canonical solved model and the physical cut list explicit and
  consistent; no hidden simulation-only scale.
- Add the catalog entry and both routes (New Antenna and Change Template), an
  inline editor/dialog, EN/ES labels and help, adaptive length fields, and the
  feed-connection/balance detail for an integrated choke.
- Add the elevation scene with two wires, the physical feed below the choke,
  the choke dimension, the NEC equivalent source at the arm junction,
  top/bottom/total dimensions, a labeled not-to-scale choke detail inset, and a
  conduit note. The feed gap remains an as-built dimension. Do not expose a plan
  view that collapses the vertical wires.
- Add the estimator for the published 2 m/6 m rows: physical total about
  `0.44 λ`, split about `50.5 / 49.5`, shortening factor `0.88`, confidence B
  for the published rows and heuristic outside them. No numeric choke table is
  embedded; the choke stays ideal until measured data exists.
- Add the family optimizer for the top and bottom physical lengths, with
  positive-length, feed/choke-clearance, and construction-envelope constraints;
  target impedance or minimum SWR at the design frequency. The shortening
  factor and choke remain context.
- Persist with the next schema bump and an additive/no-op migration. Existing
  projects load unchanged.
- Add design-summary, construction-sheet, cut-list, BOM, and checklist rows for
  the coax, conduit, choke former, end cap, feedpoint seal, drainage, and
  braided-shield requirement.
- Add a real `nec2c` 2 m/6 m regression with finite impedance and a resonance
  consistent with the selected representation.

**Delivered:** `FlowerPotParameters` with physical top/bottom cuts, both radii,
physical feed height, construction-only choke height, the separate 0.88
construction factor and 1.087 NEC model scale, material, and ground. Two
collinear wires are generated as the radiating arms, with the NEC equivalent
source at their junction and the scaled lower tip validated above ground.
Schema 72 added the payload with an additive 71→72 migration; schema 73 adds
the choke height and the feed-height semantics with an additive 72→73
migration. The catalog, editor/dialog, EN/ES help, estimator, top/bottom family
optimizer, elevation scene with physical feed/choke and a choke inset, design
summary, construction cut list, BOM rows for the coax radiator, conduit,
choke/former, end cap, and feedpoint seal, feed-balance/connection detail for
the integrated choke, and real `nec2c` 2 m/6 m regression are in place. The
conduit and feed gap remain visible construction notes; neither is a synthetic
wire.

**Revision 2026-11-27:** the first implementation used the arm junction as the
reported feed. VK2ZOI and VK4PK place the physical feed at the bottom of the
choke; the junction is the NEC equivalent source. The family now reports the
physical feed and the choke separately, with published construction heights of
45 mm (2 m) and 63 mm (6 m). The solver and the 1.087 scale are unchanged. The
3D pattern overlay is anchored at the physical feed. Manual QA confirmed the
corrected behavior; see
[`archive/qa/QA_PASS_2026-11-27_fp1.md`](archive/qa/QA_PASS_2026-11-27_fp1.md).

**Explicitly out of scope:** single 5/8 (needs a shorted one-port stub), double
5/8 (needs a coax/TL radiator), dual-band sleeve (needs a sleeve/cylinder and
phasing model), experimental high-gain dual-band, 70 cm single-band designs
outside the published choke table, synthesized choke R+jX, common-mode current,
dielectric loss, a 50 Ω/gain/bandwidth claim, and any new solver engine or
dependency. Each deferred variant needs its own spike and ADR.

**Spike (phase 0, complete 2026-11-26):** compared, with the bundled `nec2c`,
the bare physical 904 mm/2518 mm wires, an electrical model scaled by
`1 / 0.88`, an electrical model scaled by `1.087`, an `IS`/`LD 7` coating
model, and a lumped equivalent, with sensitivity to radii, base height,
ground, and segmentation. `nec2c` rejects `IS` and `LD 7`; the naive
`1 / 0.88` scale resonates too low. **Option A with an explicit 1.087 NEC
electrical scale** puts both published bands in range while keeping the
physical cut list separate. See
[`spikes/fp1-flower-pot-length-representation.md`](spikes/fp1-flower-pot-length-representation.md).

**ADR decisions:** half-wave scope only; two-wire canonical model; ideal choke;
feedline below the choke; physical cut list and canonical model both explicit;
positive feed height and construction-only choke height; integrated choke means
no separate current balun; evidence B/C; no 50 Ω or gain claim; schema additive;
estimator and optimizer coverage.

**Likely files:** a new `domain/antennas/flower_pot.py`;
`domain/antennas/design.py`, `family.py`, `feed_connection.py`;
`domain/design/feed_balance.py`, `evidence.py`, `estimators.py`, `formulas.py`;
`domain/optimization/registry.py`,
`domain/optimization/families/typed.py`; `application/simulation_specs.py`;
`persistence/schema.py`; `ui/catalog.py`,
`ui/dialogs/antenna_catalog_dialog.py`, a new form/dialog;
`ui/geometry/builder.py`; `ui/i18n.py`; `ui/help.py`;
`reporting/design_summary.py`, `construction_sheet.py`; and the corresponding
domain, persistence, catalog, scene, reporting, estimator, optimizer, i18n/help,
and real-NEC2C tests.

**Acceptance:**
- The spike compared the four length representations at 2 m and 6 m and
  ADR-0055 recorded Option A; no numerical reference is invented.
- The canonical model, scene, wire schedule, physical cut list, and construction
  sheet keep the 0.88 construction factor and the 1.087 electrical model scale
  distinct and agree on which lengths are electrical and which are physical;
  no build value is hidden or derived only from a display.
- The scaled electrical lower-tip extension is visible and validated against
  the base height.
- The construction view is elevation, preserves both wires and the feed, and
  does not count the choke/conduit overlays as canonical wires; dimensions are
  non-zero and anchored.
- The published 2 m and 6 m starting dimensions are reproduced within the
  documented tolerance; the estimator shows the choke/conduit/feedline
  limitations and does not claim 50 Ω or gain.
- The feed connection says "integrated choke, no separate current balun" and
  does not require the project current-balun record.
- The optimizer covers the top/bottom lengths, passes field-coverage, budget,
  constraint, determinism, Apply Best, and solver QA, and cannot produce an
  unbuildable geometry.
- Old projects load unchanged at the new schema; the new payload round-trips;
  both catalog routes and EN/ES help pass their tests.
- A real `nec2c` 2 m/6 m case completes with finite impedance and a resonance
  consistent with the selected representation.
- No new numerical reference or performance claim is added.

**Tests:** domain validation and `to_antenna()`; physical/electrical round-trip;
schema migration and payload round-trip; catalog routing in both dialogs; scene
contract, construction view, dimensions, layout, and wire schedule; estimator
registry and published-row checks; optimizer registry, field coverage,
constraints, determinism, Apply Best, and solver QA; feed balance/connection;
i18n/help manifest; real `nec2c` 2 m/6 m; report and BOM content.

**Evidence:** B for the published 2 m/6 m starting dimensions; C for the
coax/choke equivalent and for scaled frequencies. The published VSWR curves are
a qualitative band check, not an R+jX reference. No gain or 50 Ω claim.

**Risk / mitigation:** high. The main risk is model fidelity, not UI work. The
spike, explicit evidence level, ideal-choke limitation, and physical cut list
mitigate it. Keep the deferred variants out of the catalog until their
primitives exist. Avoid scope creep into a coax solver or a sleeve model in this
item.

**Effort:** L (about 3–4 weeks including the spike, family, schema, UI, scene,
reports, estimator, optimizer, and tests). **Release:** unassigned; candidate
after the current 1.2 track. The spike alone is 2–4 days.

## UX45 — Shared Qt worker lifecycle

**Status:** **done 2026-11-25.** Implemented through
[ADR-0053](ADR/0053-qt-worker-task-lifecycle.md). **Priority:** maintenance and
reliability, not release-blocking. **Trigger:** the 2026-11-24 QA pass fixed a
stale-result and debounce race inside `LiveTuningDialog`; the same lifecycle
logic existed in other dialogs, so a future fix would not propagate. See
[`archive/qa/QA_PASS_2026-11-24.md`](archive/qa/QA_PASS_2026-11-24.md).

**Delivered:** `ui/workers/task_runner.py` owns one `QThread` and one worker at
a time, queues every worker signal to the GUI thread, carries a generation for
stale-result rejection, emits terminal signals after the thread stops, cancels
cooperatively, closes with a bounded wait, and detaches a stuck worker with a
guard that keeps it alive until it finishes. `run_worker_blocking()` preserves
the modal project-I/O and end-fed behavior on the same controller. All 14 sites
were migrated; `QThread(` and `moveToThread(` are now forbidden outside the
controller by an architecture test. No schema, solver, domain, or
project-format change.

**Follow-ups:** none required. The detach path deliberately lets a stuck solver
outlive its dialog; a future process-exit policy can wait for detached tasks if
the solver ever needs a hard shutdown guarantee.

The migration followed the recommendations below, which are retained as the
record of the original plan; the migration order was convergence, sweep and
tuning dialogs, optimizer dialogs, live tuning, main-window workers, and the
modal project-I/O/end-fed adapters.

**Goal:** replace the copied `QThread`/worker setup with one small, testable
controller that owns thread creation, cancellation, completion, error handling,
cleanup, and close-while-running behavior. Keep the UI responsive and preserve
the current dialog behavior.

**Current duplication:** there are 14 `QThread` construction sites. Ten dialogs
(`convergence`, `element_optimization`, `endfed`, `family_optimization`,
`live_tuning`, `optimization`, `parameter_sweep`, `robustness`, `synthesis`,
`tuning_assistant`), three sites in `ui/main_window.py`, and one in
`ui/project_io.py`. They fall into two styles:

1. **Asynchronous signal/slot workers** used by most dialogs and the main
   window.
2. **Modal `QEventLoop` wrappers** in `endfed_dialog.py` and `project_io.py`
   that block the caller until the worker finishes.

The variants are not cosmetic:

- some call `thread.wait(5_000)`, one calls `thread.wait(100)`, and the modal
  wrappers call `thread.wait()` without a timeout;
- some delete the worker through `thread.finished`, others through a
  `_cleanup`/`_thread_finished` method;
- some keep `self._thread`/`self._worker`, others use local variables;
- double-start protection, cancellation text, progress, and close behavior
  differ per dialog.

**Recommendations:**

1. Write a short ADR for the Qt lifecycle contract before the first migration.
   It should define ownership, cancellation, timeout, deletion, close, and
   error semantics. This is a cross-cutting UI contract, not a drive-by
   refactor.
2. Add one controller in `ui/workers/` (working name `TaskRunner` or
   `WorkerLifecycle`) with a small API:
   - `start(worker, cancel_token=...)`;
   - `is_running`, `cancel()`, `close(timeout_ms=...)`;
   - normalized `started`, `succeeded`, `failed`, `cancelled` signals;
   - one active task at a time, or an explicit rejection with a reason.
   The controller owns the `QThread`, the worker, and the single cleanup path.
3. Delete the worker in its own thread and stop the thread through the same
   path on success, failure, cancellation, timeout, and close. Do not call an
   unbounded `wait()` on the GUI thread. If a bounded wait expires, keep the
   dialog alive and surface a clear close/cancel message instead of destroying
   a running worker.
4. Prevent double starts centrally and let the controller reject a stale
   result by generation/request id. `LiveTuningDialog` already has the
   generation behavior; move it into the shared contract rather than keeping a
   second copy.
5. Keep a thin blocking adapter for `project_io` and the end-fed convergence
   check only if the caller must remain modal. Build it on the same controller;
   do not maintain a parallel `QEventLoop` lifecycle.
6. Add an architecture guard that forbids direct `QThread(`,
   `moveToThread(`, and ad-hoc worker deletion outside the controller, with a
   shrinking allowlist during the migration.
7. Migrate one site per change set, easiest first: `convergence`; then
   `parameter_sweep`/`robustness`/`tuning_assistant`; then the optimizer
   dialogs; then `live_tuning`; then the three main-window workers; finally the
   modal `project_io`/end-fed wrappers. Do not mix this with a feature slice.
8. Keep the existing worker classes; the controller coordinates lifecycle
   only. Do not change solver, progress semantics, or user-visible text.

**Scope (MVP):**

- The shared controller and its tests.
- Migration of every `QThread` site listed above.
- Cancellation, failure, timeout, close-while-running, and double-start
  coverage for each migrated site.
- A successful normal close, a close during work, and a cancellation that
  leaves the window usable.
- Project I/O and end-fed modal behavior preserved, including exceptions and
  progress dialogs.

**Out of scope:**

- A general thread pool, async/await framework, or parallel task scheduler.
- Rewriting worker classes or moving electromagnetic logic.
- Changing dialog layouts, progress wording, or result presentation.
- GPU/solver execution changes.

**Dependencies:** lifecycle ADR (recommended before code); no schema, solver,
or domain dependency. Schedule after the current 1.2 form/schema/UI work or
before a release only if a lifecycle defect appears.

**Acceptance:**

- One shared lifecycle implementation; the migrated call sites no longer
  contain their own thread create/move/cleanup sequences.
- Starting, completing, failing, cancelling, and closing during work are
  deterministic and covered for every migrated site.
- A second start while a task runs is rejected or ignored with a visible
  reason; no worker overlap.
- A stale result cannot overwrite a newer result after cancellation or a
  target change.
- No unbounded GUI-thread wait remains; close-time waits are bounded and
  documented.
- Project open/save/import progress remains modal where it is today and
  returns the same results and errors.
- The architecture guard and the full `ruff`, both `mypy` passes, and
  `pytest` gate are green.
- No schema, solver, domain, or project-format change.

**Tests:** controller unit tests with fake workers (success, failure,
cancellation, timeout, double start, close, generation); UI tests per migrated
dialog for cancel/close/double-start; project I/O tests for the modal adapter;
an offscreen teardown stress test that creates and closes dialogs repeatedly;
the existing full gate and real `nec2c` integration where the site runs the
solver.

**Evidence:** n/a; reliability and maintainability. There is no numerical
reference or performance claim.

**Risk / mitigation:** high. Qt object ownership and teardown are sensitive;
a shared controller can introduce crashes that the current per-dialog code
hides. Mitigate with a short ADR, one-site-per-change-set migration, fake-worker
tests, bounded waits, a temporary dual-path parity check, and manual desktop QA
for close/cancel on light/dark and scaled fonts.

**Effort:** M–L (2–4 weeks including migrations and tests). **Release:**
unassigned; maintenance track.

**Likely files:** a new `ui/workers/task_runner.py` (or similarly named
controller), `ui/dialogs/convergence_dialog.py`,
`ui/dialogs/element_optimization_dialog.py`,
`ui/dialogs/endfed_dialog.py`, `ui/dialogs/family_optimization_dialog.py`,
`ui/dialogs/live_tuning_dialog.py`, `ui/dialogs/optimization_dialog.py`,
`ui/dialogs/parameter_sweep_dialog.py`, `ui/dialogs/robustness_dialog.py`,
`ui/dialogs/synthesis_dialog.py`, `ui/dialogs/tuning_assistant_dialog.py`,
`ui/main_window.py`, `ui/project_io.py`, `tests/unit/ui/`, `tests/ui/`, and an
architecture-boundary guard test.

## 3D pattern orientation and comparison (implemented 2026-11-26)

**Status:** implemented presentation-only track. UX46, UX47, UX48, and UX49
landed in the order **UX46 → UX48 → UX49**, with UX47 as an independent
orientation aid. The full gate is green. **Release:** unassigned; candidate for
the 1.2 visualization track.

**Motivation:** The 3D lobe answers "how strong" but not "where relative to the
antenna". The 2D azimuth polar already draws an antenna line; the 3D view has
only axes, an optional ground ring, and a maximum-gain marker. The user needs a
clear visual front/back and lobe takeoff direction without a numerical-precision
claim. The geometry 3D view and the pattern 3D view already share a right-handed,
Z-up frame and the same orthographic projection; their default camera angles
differed (42°/24° vs 38°/26°), and UX49 unified them at 38°/26°. This track
makes that relationship legible.

**Track non-goals:** no solver, domain-model, schema, container, or pattern
storage change; no new numerical reference; no perspective projection or height
exaggeration in 3D; no inferred front/back from wire count or wire IDs; no
zoom/pan synchronization; no synthetic family shape that replaces the canonical
wires; and no new 3D engine or dependency (OpenGL, Qt3D, VTK, PyVista). Keep the
QPainter renderer and the orthographic projection, as recorded in
[ADR-0012](ADR/0012-geometry-presentation.md). The construction sketch, reports,
and wire schedule keep their current contracts.

**Shared frame and projection:** `GeometryView._project_3d()` in
`ui/widgets/geometry_view.py` and the projection in
`ui/widgets/radiation_pattern_3d_view.py` are identical today; the static report
has a third copy in `reporting/pattern_lobe.py`. UX46 must introduce one pure
shared helper (for example `ui/geometry/orbit_projection.py`) and use it from both
interactive views. If adopting it in the report would change output, keep the
report copy and add an equality test instead. The helper must be Qt-free and
covered by a direction test, not only by pixel smoke tests.

**Evidence:** n/a; presentation-only. There is no new numerical reference or
performance claim. Angular identity is tested against the shared projection,
not against an external reference.

**Risk / mitigation:** low-to-moderate. The main risks are visual clutter, a
false sense of scale or height, overclaiming front/back on omnidirectional
antennas, and camera-link drift. Mitigate with opt-in defaults, explicit
"not to scale" copy, an explicit family registry, reset propagation, projection
equality tests, and minimum-size/theme QA. There is no solver or numerical risk.

**Effort:** UX46 S (about 1–2 days), UX47 S (1–2 days), UX48 M (3–5 days), and
UX49 S (1–2 days), including tests, help, and docs. No external dependency.

**Likely files:** `ui/widgets/radiation_pattern_3d_view.py`,
`ui/widgets/results_view.py`, `ui/widgets/geometry_view.py`, `ui/main_window.py`,
`ui/i18n.py`, `ui/theme.py`, `ui/help.py`, a new Qt-free
`ui/geometry/orbit_projection.py` plus an overlay/footprint helper,
`tests/ui/test_results_view.py`, `tests/ui/test_geometry_view.py`, focused new
UI/projection tests, and the docs listed under the cross-cutting acceptance.

### UX46 — 3D lobe orientation indicators (layer 1)

**Implemented 2026-11-26.** The presentation-only slice adds the shared
projection helper, explicit forward-axis registry, antenna azimuth/vertical
markers, maximum-gain ray, same-elevation back ray with F/B, azimuth reference
ring, compact-label behavior, shared antenna/feed visual tokens, and EN/ES help
and accessibility text. No solver, domain, schema, or report change.

**Scope:** presentation only; `RadiationPattern3DView` and the data that
`ResultsView` already has. No antenna-wire overlay yet. The live-tuning dialog
uses `PolarPatternView`, not this widget, and is out of scope.

- **Projection helper.** Extract `project_world(x, y, z, yaw_deg, pitch_deg)`
  returning the orthographic screen-plane coordinates. Use the same yaw/pitch
  convention, pitch clamp, and screen-Y inversion in both views. Test that a
  set of world vectors projects to the same screen-space direction in the
  geometry and pattern views.
- **Azimuth reference.** Draw a faint horizontal reference ring at pattern
  `z = 0` in both ground and free-space modes. Label it "Ground" when the design
  uses ground and "Azimuth reference" in free space. Add small `φ=0°`, `90°`,
  `180°`, `270°` labels around the ring; hide them at minimum sizes.
- **Antenna azimuth.** Extract `azimuth_deg` and the vertical-orientation flag
  from the design parameters in `ResultsView`, using the same rules as
  `_render_azimuth_cut()`; pass them to the 3D view rather than reading the 2D
  widget. Draw a line or arrow on the horizontal plane at the antenna azimuth.
  For a vertical dipole/vertical orientation, draw a distinct dot/vertical
  marker at the origin instead. For a vertical-polarized beam, keep the azimuth
  line because the boom still defines the front/back axis. Do not label
  "Front/Back" for a dipole, loop, vertical, or custom geometry without an
  explicit forward axis.
- **Explicit forward-axis registry.** Add a presentation helper that returns the
  forward azimuth only for families whose parameters define it. Start with
  Yagi, Moxon, quad beam, hexbeam, log-periodic, and stacked Yagi; add trap Yagi
  only if its typed parameters expose the same convention. Do not hard-code
  wire IDs or infer the family from wire count. All other families return
  `None`.
- **Maximum-gain ray.** Draw a ray from the pattern origin to the existing
  maximum-gain marker, with an arrowhead and a label containing the selected
  metric, gain, and takeoff angle. Add the azimuth when space allows. Reuse and
  extend the existing max-label collision logic.
- **Back ray and F/B.** Draw a dashed ray at the same θ and `φ + 180°`, matching
  `front_to_back_db()` in `domain/simulation/pattern.py`. Label it "Back (same
  elevation)" or the localized equivalent and show the front-to-back value when
  finite. Compute the value once in `ResultsView` from the original
  `FrequencyResult.far_field` and pass it to the view; do not recompute it from
  the decimated or display-filtered mesh. Label it as power-gain F/B. The
  constant power/directivity/realized metric offset cancels, so F/B stays the
  same. Do **not** draw the exact
  antipodal direction and call it "Back": in ground mode the exact antipodal of
  a low-angle lobe falls below the ground plane and is not sampled. If an exact
  antipodal reference is added later, label it "Opposite direction", not
  "Back". **Superseded for back-ray length by UX57 (implemented 2026-11-26):** the
  direction and F/B data path stay; the marker now uses the actual rear gain.
- **Visual identity.** Add one theme-aware antenna color role and one feed-marker
  painter used by both `GeometryView`'s 3D view and `RadiationPattern3DView`.
  The feed marker must have the same color, shape, and radius in both. Do not
  use the green/yellow/red gain ramp for the antenna. UX46 introduces the shared
  painter/token; the pattern view uses it only when UX47/UX48 actually draws the
  feed. Do not draw a feed marker at the pattern origin without the antenna
  overlay or mini-map: the pattern origin is a phase reference, not the feed.
- **Labels and accessibility.** Keep labels inside the safe area and avoid the
  gain legend and max label. At compact sizes, hide secondary labels and keep a
  compact legend. Add EN/ES strings, help entries, the help coverage manifest,
  and an accessible description for the 3D view.

**Acceptance:** with a result, the view shows the maximum-gain direction, the
same-elevation back direction with its F/B value, and the antenna azimuth when
available; a Yagi at azimuth 0 draws its antenna axis along +X and a Yagi at 90°
along +Y; a dipole/loop/vertical gets no front/back claim; the F/B value equals
`front_to_back_db()` for the selected pattern data; the feed marker is visually
identical to the geometry 3D view; labels do not overlap at the minimum size;
light/dark, font scaling, EN/ES, and help tests pass. No solver, domain, schema,
or report change.

### UX47 — Plan mini-map in the 3D lobe

**Implemented 2026-11-26.** The 3D pattern view now receives the canonical
wire footprint and feed point from `ResultsView`, draws a theme-aware top-view
inset, and overlays the shared feed marker plus antenna and maximum-gain azimuth
arrows. The inset is hidden below the compact threshold and when it would
overlap the max-gain label.

**Scope:** an optional top-down reference inset inside the 3D lobe. This is a
parallel orientation aid after UX46, not layer 2; it may land before or after
UX48.

- Draw the canonical wire footprint in the X-Y plane, using the same top-view
  orientation as the geometry plan (X right, Y up). No synthetic family shape.
- Add the shared feed marker, the antenna azimuth arrow, and the maximum-gain
  azimuth arrow. The maximum-gain arrow uses the same φ as the 3D ray; the
  antenna arrow uses the same azimuth as UX46.
- Place the inset in a reserved corner and hide or shrink it automatically when
  it would overlap the max label or the gain legend. Keep it legible at the
  minimum supported size.
- Add a "Show plan" checkbox in the 3D lobe tab, default on. Persisting the
  choice is optional and, if added, belongs in `UiPreferences`, not the project
  schema.
- Use the same antenna color/feed marker as UX46. Theme-aware, EN/ES help, and
  accessible description are required.

**Acceptance:** the inset footprint matches the canonical model's top view for a
Yagi, a dipole, a vertical, and a custom model; the max-gain arrow uses the same
azimuth as the 3D ray; the inset hides or shrinks without covering the lobe at
the minimum size; no synthetic family shape; no new dependency or engine.

### UX48 — Schematic antenna overlay in the 3D lobe (layer 2)

**Implemented 2026-11-26.** The 3D lobe tab now has a default-off **Show
antenna** checkbox and an **Auto / Full / Outline** selector. The overlay uses
the canonical wire snapshot, feed-centers it, applies one uniform scale,
preserves support wires (thinner/dashed), and draws the shared feed marker.
Outline mode is a convex-hull projection of the canonical endpoints. The PNG
export uses the existing `grab()` path and respects the overlay state.
**Superseded for explicit-forward-axis families by UX56 (implemented
2026-11-26):** those families center on the beam symmetry plane; the
feed-centered rule remains the default for non-beam families.

**Scope:** opt-in canonical wireframe inside the 3D lobe.

- Add a "Show antenna" checkbox inside the 3D lobe tab, default off. Do not add a
  project-schema field. Pass the canonical `AntennaModel` (or a small immutable
  presentation snapshot) from `ResultsView.set_design()` to
  `RadiationPattern3DView`; keep `set_points()` as the pattern-data path.
  Showing or hiding the overlay must not trigger a solver run or a new worker;
  it reads the existing design/result snapshot.
- Draw the canonical wires on top of the lobe wireframe with the shared antenna
  color. This is a schematic overlay for legibility, not a depth-sorted scene;
  do not claim occlusion or physical placement. Draw the shared feed marker. Do
  not draw transmission lines as wires. Loads are optional; if drawn, use the
  existing load marker language.
- Translate the wires so the feed is at the pattern origin and apply one uniform
  scale so the largest wire extent occupies about 35 % of the pattern unit
  radius. No non-uniform scale, no height exaggeration, no perspective. Show a
  visible note: "Schematic: orientation exact; size and height are not to
  scale."
- The NEC adapter applies `ground_clearance_offset_m()` (currently 1 cm) to the
  solver geometry. Feed-centering cancels that translation; if a future mode
  uses a world-origin overlay, apply the same offset and document it. Do not mix
  model-space and solver-space z frames.
- Front/back arrows use only the UX46 explicit registry. Do not add front/back
  labels to dipoles, loops, verticals, or custom geometry without a declared
  forward axis.
- Support wires (mast/guy wires) are canonical and must not be silently dropped.
  Full mode draws them; if they dominate, draw them thinner or dashed and say so
  in the legend. Outline mode must state that it is a simplified view and keep
  Full mode available.
- **Outline mode for large arrays.** Add an "Auto / Full / Outline" selector, or
  an "Outline" checkbox with Auto as the default. Auto uses a documented
  wire/segment display budget (a named display constant plus help text), not
  family inference. Outline is a derived
  projection of the canonical endpoints (convex hull or equivalent) plus the
  feed and forward axis; it is not a synthetic family shape and is never used in
  the construction sketch, reports, or wire schedule. Full mode preserves every
  canonical wire; no silent dropping.
- The 3D-lobe PNG export uses `grab()`, so it must respect the checkbox and
  mode. Add a test. No report-format change.

**Acceptance:** a Yagi at azimuth 0 is feed-centered with the boom along +X and
the front arrow toward +X; a dipole shows no front/back claim and its max ray is
perpendicular to the wire; a vertical extends upward with no front/back claim; a
custom model draws its real wires without synthesis; uniform-scale tests
preserve endpoint distance ratios; outline tests derive the envelope from
canonical endpoints; Full mode draws every canonical wire; transmission lines
are absent; support-wire policy is documented and tested; no overlay is drawn
without a design/result; theme, font scaling, minimum size, EN/ES, help, and
accessibility pass. No solver, domain, schema, or report change; no new engine.

### UX49 — Linked geometry/pattern 3D cameras (layer 3)

**Implemented 2026-11-26.** The geometry controls row now has a default-off
**Link 3D** checkbox. Link-on adopts the geometry camera, syncs yaw and
pitch only, and leaves zoom and pan independent. Dragging or double-clicking
either view propagates the camera; a design change resets both cameras and
keeps the geometry view in 3D while linked. Selecting Construction turns the
link off with a status explanation. Both interactive views share the same
precomputed orthographic projection, with an exactness test over +X, +Y, +Z,
and a beam-forward vector. The construction-sheet isometric export uses a fixed
38°/26° camera so the sheet stays reproducible; the live view is unchanged.

**Scope:** opt-in camera synchronization between the geometry 3D view and the
3D lobe.

- Add a "Link 3D" checkable action in the geometry controls row (or a
  shared link control visible to both panels), default off. Persist only as a UI
  preference if desired; no project-schema field.
- Use a single shared camera source of truth (yaw, pitch) or bidirectional
  signals with a guard flag. Sync **yaw and pitch only**; do not sync zoom or
  pan. Keep the existing independent zoom ranges.
- Unify the default angles. Prefer 38°/26° to match the pattern view and the
  report, and update the geometry reset test. If another default is chosen,
  document it and update both views.
- Propagate resets: a double-click in either view resets both when linked;
  `GeometryView.set_model()` resets both when linked. Define the design-change
  reset policy explicitly so the link cannot drift.
- On enabling the link, choose a predictable handoff (for example, the geometry
  camera wins, or the last active view wins) and show the resulting state. Do
  not let the view jump without explanation.
- If the geometry view is in Construction mode, either switch it to 3D with a
  visible state change or disable the link with an explanation. Do not silently
  ignore the request.
- Avoid feedback loops and stale signals. Test a bidirectional drag, reset,
  design change, frequency change, and link off/on sequence.
- Exactness test: with the same yaw/pitch and orthographic projection, a set of
  world vectors projects to the same screen-space direction in both views within
  `1e-9`; include +X, +Y, +Z, and a known beam forward vector.
- **Export decision (resolved).** The construction sheet uses a fixed 38°/26°
  camera for the isometric image and SVG, so the link and the live view cannot
  change exported output. A regression test compares the export with a
  non-default live camera against the fixed-camera export.

**Acceptance:** rotating either linked view updates the other's yaw/pitch
exactly; unlinked views stay independent; reset/model-change propagation keeps
the link synchronized; zoom and pan stay independent; Construction mode is
handled explicitly; exact projection tests pass; EN/ES help, accessible state,
light/dark, font scaling, and docs pass. No solver, domain, schema, or report
change; no new engine.

### Track order and dependencies

1. **UX46 first.** It establishes the shared projection helper, the explicit
   forward-axis registry, the azimuth/F-B data flow, and the shared visual
   tokens. Do not start UX48 or UX49 before UX46 is green.
2. **UX48 after UX46 (layer 2).** It introduces the overlay, the outline mode,
   and the feed-centered schematic scale. UX47 may share drawing helpers, but it
   is not a prerequisite.
3. **UX49 after UX48 (layer 3).** It reuses the overlay's forward-axis helper
   when present; the link must still work with the overlay hidden.
4. **UX47 after UX46, in parallel with UX48/UX49.** It reuses the UX46
   azimuth/max-gain data and visual tokens; it must not block either later
   layer.
5. **UX56–UX57 after UX46, with UX56 also after UX48.** They are implemented
   corrections to the overlay centering and back-ray radius; see §3D lobe
   presentation corrections. They do not change the pattern data or the 3D
   scale. UX56 and UX57 are independent and may land in either order.

If the shared projection helper cannot be extracted without changing output,
keep the existing copies and add a direct equality test before UX48. Do not
"prepare" a later layer by changing the renderer or adding a dependency early.
Each item must leave the full gate green.

### Cross-cutting acceptance for the track

- Update `docs/ARCHITECTURE.md` and `docs/USER_GUIDE.md` with the 3D lobe
  options and the "schematic, not to scale" limitation.
- Add a note to `docs/GEOMETRY_PRESENTATION.md` only if the overlay needs a
  clarification: the pattern overlay is not the construction sketch and does not
  relax canonical-wire preservation. Never use the overlay to replace or hide a
  canonical wire in the sketch, reports, or schedule.
- Every new checkbox, selector, legend, and label has EN/ES strings, help
  entries, the help coverage manifest, and an accessible description through
  `ui/help.py`.
- Theme-aware colors, light/dark, font scaling, and minimum-size layout tests.
- No `pickle`, no new dependency, no schema migration, no solver/domain change.
- Add a short ADR only if the shared camera/overlay helper becomes a
  cross-layer abstraction; otherwise record the decision in
  `docs/ARCHITECTURE.md`.
- Add the user-visible behavior to `CHANGELOG.md` when the slice lands.

## 3D lobe presentation corrections (implemented 2026-11-26)

**Status:** **Implemented 2026-11-26** as UX56–UX57; shipped in 0.11.0.
**Priority:** P2 presentation correctness.
**Dependencies:** UX46 and UX48 (implemented 2026-11-26). UX56 and UX57 landed
together.

**Motivation:** Two orientation aids in the 3D lobe were correct in direction
but misleading in magnitude:

1. The UX48 overlay is translated so the feed is at the pattern origin. A
   side-fed beam such as the quad beam has its feed on one side of the driven
   loop, not on the beam symmetry plane. The overlay's symmetry axis therefore
   appears offset from the lobe axis even though the antenna orientation is
   exact. In a 20 m quad beam regression case at 14.086 MHz, the feed is at
   (5.424, −2.798, 8.113) m, the driven-loop center/symmetry plane is y=0, and
   the overlay scale is 0.0391 m^-1: the symmetry plane lands at +0.109 of the
   pattern unit radius (about 11%) and the boom center at −0.043 of the radius.
   In the plan view the loops sit above the lobe axis while the maximum-gain
   ray starts at the feed.
2. The UX46 back ray uses the same θ and φ+180° as the F/B label but reuses the
   forward maximum gain for its radius. The label says F/B 5.9 dB; the ray
   reaches the forward peak radius, about 14% beyond the actual rear envelope,
   and its label sits at that outer point. The ray visually claims a back lobe
   as strong as the front even though the numeric F/B is correct.

Both are presentation-only. The pattern data, the F/B value, the pattern origin
as a phase reference, and the 3D radial/color scale are correct and stay
unchanged. Do not fold in the 44 dB scale discussion or the plan-envelope
behavior from UX46; they are out of scope.

### UX56 — Center the 3D antenna overlay on the beam symmetry plane

**Implemented 2026-11-26.** `AntennaOverlay` carries a presentation-only
`center` (default: the feed) and `overlay_from_model(..., forward_azimuth=...)`
projects the feed onto the bounding-box symmetry plane of the non-support
wires. `ResultsView.set_design()` supplies the declared forward axis; the view
translates wires by `center`, scales from `center`, and draws the shared feed
marker at its real `(feed - center) * scale` offset. The note and help text
describe the family-aware centering. Pure tests cover azimuth 0/90, the real
cross-boom offset, the 35% extent, a center-fed Yagi, and the non-beam default.

**Goal:** make the schematic overlay's symmetry axis coincide with the lobe
axis in the azimuth/plan projection for families with an explicit forward axis,
while keeping the feed marker at its real transverse position. This corrects
the quad/delta/side-fed-loop case without changing Yagi, vertical, dipole, or
custom placement.

**Previous behavior:** `overlay_from_model()` returned a feed-centered snapshot
(`ui/pattern_overlay.py`); `overlay_scale()` measures the largest wire extent
from the feed; `_draw_overlay()` subtracts `overlay.feed` from every point and
draws the feed marker at the pattern origin. The UX48 note says the overlay is
schematic and not to scale, but the symmetry offset is still visible and is
easy to read as a placement error.

**Implemented behavior:** for a family with a declared forward axis, translate the
wires so the **feed projected onto the beam symmetry plane** is at the pattern
origin. The feed itself is drawn at its real cross-boom offset. For all other
families, keep the current feed-centered behavior.

- Let `p` be the forward azimuth in radians and `v = (−sin p, cos p)` the
  horizontal cross-boom direction.
- Let `c` be the bounding-box center of the non-support overlay wires in the
  x-y plane. It defines the symmetry plane; it is a presentation proxy, not a
  phase-center calculation. If there are no non-support wires, use the feed.
- The feed's cross-boom offset is
  `d = (feed_x − c_x)·v_x + (feed_y − c_y)·v_y`.
- `center = (feed_x − d·v_x, feed_y − d·v_y, feed_z)`. Keep the feed's z so the
  overlay's vertical position does not jump.
- For the 20 m quad beam at φ=0: `v=(0, 1)`, `c_y=0`, `d=−2.798`,
  `center=(5.424, 0, 8.113)`, the driven-loop center. The feed marker moves
  down by `2.798 · scale`.
- For a center-fed Yagi at φ=0: the feed is already on the symmetry plane, so
  `d=0` and `center=feed`; the visual result is unchanged. A Yagi fed off-center
  along the element gets the driven-element centerline, which is the intended
  correction.
- For a beam at φ=90: `v=(−1, 0)`; the symmetry plane is x=c_x and the feed's x
  offset is removed. Test the rotated case, not only φ=0.
- For a vertical, dipole, loop without a declared forward axis, or custom model:
  `forward_azimuth` is `None`, so `center=feed` and the behavior is unchanged.
- Do not infer the family from wire IDs or wire counts in the widget. Use the
  existing `forward_axis_azimuth()` registry in `ui/pattern_orientation.py` and
  pass its result from `ResultsView` to `overlay_from_model()`. The widget only
  consumes the snapshot's `center`.
- Add `forward_azimuth: float | None = None` as a keyword-only parameter to
  `overlay_from_model()`; the default preserves the current feed-centered
  behavior for existing callers and tests.
- Add `center` to `AntennaOverlay`. Preserve the two-argument construction used
  by tests and helpers by defaulting `center` to `feed` (for example,
  `center: tuple[float, float, float] | None = None` plus a frozen-dataclass
  `__post_init__`, or update every constructor). Prefer the default so
  non-beam callers do not change.
- `overlay_scale()` measures from `center`, not `feed`, and still puts the
  largest wire endpoint at 35% of the pattern unit radius. For the quad, the
  scale rises from 0.0391 to 0.0476 m^-1 because the center is closer to the
  far reflector corner; the overlay becomes about 22% larger. This is expected;
  the 35% bound is unchanged.
- Keep the current scale policy that includes support wires in the maximum
  extent; a mast/guy set still fits. Do not add a support-wire exclusion in this
  item.
- `_draw_overlay()` translates by `center`, not `feed`, and draws the feed
  marker at `(feed − center)·scale`. The maximum-gain and back rays continue to
  start at the pattern origin; the translation puts the beam symmetry plane
  through that origin, which is a better visual phase-reference proxy. Do not
  move the pattern origin or the phase reference.
- Do not add a "Center on feed / antenna" toggle in this slice. The
  family-aware default is the intended behavior; a toggle can be a later item
  if feedback requires both views.
- Update the overlay note/help text from "feed-centered" to "centered on the
  beam symmetry plane for families with a forward axis; feed-centered
  otherwise; the feed marker stays at its real offset". Keep the "schematic;
  orientation exact; size and height not to scale" limitation.

**Acceptance:**

- A quad beam with a side-fed driven loop at azimuth 0 has its symmetry plane
  on the pattern axis in plan view; the feed marker is below the axis by the
  true cross-boom offset; the max ray starts on the symmetry plane; the overlay
  stays within 35% of the pattern radius.
- A center-fed Yagi at azimuth 0 and 90 is visually unchanged (`center=feed`).
  A Yagi with an off-center feed moves to the driven-element centerline, not to
  the feed.
- A vertical, a center-fed dipole, a loop without a declared forward axis, and
  a custom model remain feed-centered.
- The overlay scale still puts the largest endpoint at 35% of the unit radius;
  endpoint distance ratios are preserved (uniform scale).
- The feed marker remains the shared UX46 painter and is drawn at its real
  offset; it is not forced to the origin for side-fed beams.
- No change to the solver, domain model, schema, report, pattern data, 3D dB
  scale, back ray (UX57), or mini-map.
- EN/ES help, help coverage, accessible description, light/dark, font scaling,
  minimum-size layout, and PNG export pass.

**Tests:**

- `tests/ui/test_pattern_overlay.py`: construct a quad beam with a side-fed
  driven loop; call `overlay_from_model(model, forward_azimuth=0.0)`; assert
  `center` is on y=0 at the driven-loop x/z; assert `feed − center` is the
  expected cross-boom offset; assert the maximum endpoint distance from
  `center` is `OVERLAY_EXTENT_FRACTION`.
- Repeat at `forward_azimuth=90.0` and assert `(center − c)·v ≈ 0`.
- Assert a center-fed Yagi has `center == feed` and a vertical/dipole with
  `forward_azimuth=None` has `center == feed`.
- `tests/ui/test_pattern_3d_orientation.py` or `test_results_view.py`: pass the
  quad overlay through `ResultsView.set_design()`/`set_points()` with a
  synthetic pattern, show the view, and assert the grab is non-null and the
  overlay note/help mentions the symmetry-plane centering. Do not assert pixel
  positions; assert the snapshot's `center` and the pure scale/offset helpers.

**Docs/help:** `docs/USER_GUIDE.md` (overlay paragraph), `docs/STATUS.md`
(UX48 line), `CHANGELOG.md`, `ui/i18n.py` (`help.pattern.overlay_show` EN/ES).
Update the UX48 section with a "superseded for explicit-forward-axis families
by UX56" note. No new help key or schema field. Add a note to
`docs/AUTONOMOUS_BACKLOG.md` UX48 acceptance so a future reader knows the
feed-centered rule is only the non-beam default.

**Likely files:** `ui/pattern_overlay.py`, `ui/widgets/results_view.py`,
`ui/widgets/radiation_pattern_3d_view.py`, `ui/i18n.py`,
`tests/ui/test_pattern_overlay.py`, `tests/ui/test_pattern_3d_orientation.py`,
`tests/ui/test_results_view.py`, and the docs above.

**Out of scope:** the 3D dB/color scale, the plan-envelope interpretation, the
back ray (UX57), the mini-map, the phase reference, any solver/domain/schema
change, any family inference from wire IDs, and any new dependency.

**Risks:** low. The main risk is a visible size/position change for side-fed
beams; mitigate with the help text, the real feed marker, and unchanged
non-beam behavior. There is no numerical risk.

**Effort:** S–M (1–2 days), including tests, help, and docs.

### UX57 — Draw the 3D back ray at the actual rear gain

**Implemented 2026-11-26.** `back_gain_db()` returns `forward - max(F/B, 0)`,
or `None` for a missing/non-finite F/B. `_shows_back_ray()` requires a declared
forward axis and a finite F/B. The paint path uses the rear gain and hides the
ray/label when the projected marker is below the minimum-distance guard. Pure
tests cover finite, zero, missing, non-finite, and anomalous negative F/B, plus
the normalized radius ratio.

**Goal:** make the dashed back ray's length encode the same F/B that its label
reports. The direction is already correct (same θ, φ+180°); only the radius is
wrong.

**Previous behavior:** `RadiationPattern3DView.paintEvent()` built
`back_marker = screen(max_point[0], (max_point[1] + 180) % 360, max_point[2])`.
`max_point[2]` is the forward maximum gain, so the ray reaches the forward peak
radius regardless of the rear gain. The label uses `_back_label()` and correctly
shows `front_to_back_db()`; the numeric value comes from `ResultsView` and is
computed from the original far field at the same θ.

**Implemented behavior:** use the rear gain for the marker radius:

- If `self._front_to_back_db` is finite, `back_gain = max_point[2] −
  self._front_to_back_db`. Draw the marker at `(max_point[0], (max_point[1] +
  180) % 360, back_gain)`.
- If F/B is `None` or non-finite, do not draw the back ray or its label. Do not
  fall back to the forward radius; a full-length ray without a valid F/B is the
  misleading case this item removes. `_shows_back_ray()` should require both the
  explicit forward axis and a finite F/B.
- The metric offset cancels: power, directivity, and realized gain share the
  same F/B and the same shape. Do not recompute F/B from the decimated or
  display-filtered mesh; use the value already passed from `ResultsView`.
- Keep the same θ and φ+180° rule; do not draw the exact antipodal direction
  (below the ground plane in ground mode). The label remains "Back (same
  elevation) · F/B x dB" (or the localized equivalent).
- Keep the existing minimum-distance/arrowhead guard. If the rear marker is too
  close to the origin to be legible (for example, projected distance < 8 px or
  < 3% of the maximum ray), hide the dashed ray and label rather than drawing a
  degenerate marker at the center. Add a named threshold/help note if this
  policy is user-visible.
- The back label moves inward with the marker; the existing `_place_label()`
  collision logic handles the max label, legend, mini-map, and compact sizes.
  If no free rectangle exists, hide the label as today.

**Acceptance:**

- For a pattern with F/B 6 dB, the dashed back ray ends at the rear gain, not
  the forward gain; the label still says F/B 6.0 dB. For the 20 m quad beam at
  14.086 MHz, the ray ends at about −1.4 dBi at θ=74°, not at 4.53 dBi.
- A 0 dB F/B pattern draws a full-length back ray (correct: front and back are
  equal). A negative F/B cannot occur when `max_point` is the global maximum;
  if it does due to a data anomaly, clamp/hide and document.
- An unavailable F/B hides the back ray and label; no full-length fallback.
- The back ray direction is still same θ, φ+180°; no below-ground antipodal
  point.
- The max ray, antenna azimuth marker, overlay, mini-map, legend, and the 3D
  dB scale are unchanged.
- Labels do not overlap at the minimum size; light/dark, font scaling, EN/ES,
  help, and accessible text pass.

**Tests:**

- Add a pure helper or method for the rear gain, e.g.
  `back_gain_db(forward_gain, front_to_back)` or `_back_gain(max_gain)`, and
  test finite, zero, and None cases.
- Test `_shows_back_ray()` is False when `forward_azimuth` is set but
  `front_to_back_db` is None/non-finite.
- Test the synthetic pattern: max 10 dBi, rear 4 dBi, F/B 6 dB; the marker
  radius ratio is `(4 − min)/(10 − min)`, not 1.0. Use a pure projection helper
  if the pixel path is hard to assert.
- Extend `tests/ui/test_pattern_3d_orientation.py` with a view that has a
  finite F/B and assert the back label metadata/geometry; add a compact-size
  grab test to catch label collisions.

**Docs/help:** `docs/USER_GUIDE.md` (the 3D paragraph at the back-ray sentence),
`CHANGELOG.md`, and `docs/STATUS.md` when implemented. The label text and help
key do not change. Add a "superseded by UX57" note to the UX46 back-ray bullet.

**Likely files:** `ui/widgets/radiation_pattern_3d_view.py`,
`tests/ui/test_pattern_3d_orientation.py`, `docs/USER_GUIDE.md`,
`CHANGELOG.md`, `docs/STATUS.md`.

**Out of scope:** the 3D dB/color scale, the plan-envelope interpretation, the
overlay centering (UX56), the F/B definition, the exact antipodal direction,
and any solver/domain/schema change.

**Risks:** low. The label moves inward and may collide at compact sizes; test
the existing collision logic. A very deep F/B produces a very short ray; hide
it below the legibility threshold. No numerical risk.

**Effort:** S (0.5–1 day), including tests and docs.

**Track order:** UX56 depends on UX46/UX48; UX57 depends on UX46. They are
independent and can land in either order. UX56 changes the UX48 overlay
centering rule for explicit-forward-axis families; UX57 changes the UX46
back-ray radius. Both are presentation-only and leave the solver, domain,
schema, reports, pattern data, and 3D scale unchanged. They may be implemented
in one change set if the combined diff stays small, but the acceptance and
tests above are separate.

**Cross-cutting acceptance:** run the full gate; update EN/ES help and the help
coverage manifest; record light/dark and font-scaling QA; add the user-visible
change to `CHANGELOG.md`; no commit or push unless requested.

## Pattern radial scale selector (implemented 2026-12-01; closed)

**Status:** **done 2026-12-01.** **Priority:** P2 presentation clarity.
**Order:** after UX61 and before the deferred D1–D3 rows; independent of the
active 1.2 site/exploration wave, so it was the next bounded presentation
slice. **Dependencies:** UX46 and UX57 (closed) for the 3D front/back ray; the
2D polar view already existed. No solver, domain, schema, storage, report, or
numerical-reference dependency.

**Motivation:** The 3D lobe and the 2D polar cuts currently map radius and
color linearly between the pattern's own minimum and maximum gain
(`radiation_pattern_3d_view.py:70-75`, `:128-138`, `:987-988`;
`polar_pattern_view.py:105-109`, `:141-143`). The deepest null therefore
becomes the origin (with a 2 % paint floor), and a direction only 20.8 dB below
the peak can be drawn at 60–80 % of the peak radius when the pattern spans
50–85 dB. In the reported case the F/B readout is correct at 20.8 dB, but the
rear lobe looks almost as large as the main lobe because the auto scale
stretches the whole pattern. The "44 dB scale discussion" deferred by
UX56–UX57 is now scoped here.

`front_to_back_db()` compares one same-elevation point 180° away in azimuth
(`domain/simulation/pattern.py:64-88`). The 3D silhouette also contains
sidelobes at other elevations, and the volume of a gain surface is not
radiated power. The UI must not let the apparent lobe size contradict the
numeric F/B without telling the user which radial scale is active.

**Goal:** add two explicitly labeled radial/color scales to the Pattern tab
without changing any electromagnetic data:

1. **Auto (min–max)** — current behavior: radius and color from the pattern's
   own minimum to maximum. Keep it as the default so existing behavior,
   screenshots, and tests do not change. Label it with the actual min/max
   values and state that it is not comparable across runs or frequencies.
2. **Fixed dB** — 0 dB at the selected pattern maximum and a fixed floor
   relative to that maximum. Offer 20, 30, 40, and 60 dB floors; default to
   30 dB when the user first selects the mode. Radius and color use the same
   mapping. Values below the floor clamp to the center/floor and are marked
   "≤ −X dB"; never silently expand or hide them.

**Scientific and display contract:**

- The far-field gain is the data; the radial/color scale is a presentation
  transform. No solver, domain, schema, container, report, or stored-pattern
  change. No new numerical reference or accuracy claim.
- Fixed dB is relative to the pattern peak, not absolute dBi. This keeps the
  shape comparable across frequencies, metric selections, and runs. Absolute
  dBi, true logarithmic power radius, and arbitrary user floors are out of
  scope.
- Auto and fixed modes use one pure mapping function for radius and color. Do
  not normalize color separately from radius.
- The F/B number always comes from the original far field and does not depend
  on the display scale. The same-elevation back ray uses the display mapping;
  if the rear gain is below the floor, draw it at the floor and add
  "≤ −X dB" to the label while keeping the exact F/B value.
- The 2D polar cuts and the 3D lobe use the same selector. Cartesian line cuts
  keep their current y-axis; only polar radius and 3D radius/color change.
- In fixed mode the 3D legend and the 2D polar caption show the peak, the
  floor, and intermediate ticks at 10 dB steps, with the caption "dB relative
  to max" (not absolute dBi); in auto mode they show the actual min and max.
  The scale caption is always visible and localized.
- The help text explains that auto min–max is for null structure and is not
  comparable across patterns, that fixed dB is the engineering-comparison
  mode, and that a 3D gain surface's volume is not radiated power.

### UX62 — Pattern radial scale selector and fixed-dB mode

**Status:** **done and QA-closed 2026-12-01.** The shared helper, selector, both
views, legends, clipping, EN/ES help, tests, ADR-0059, user guide, changelog,
and status are implemented. The manual light/dark, EN/ES, compact-size, and
font-scaling pass also passed; see
[`QA_PASS_2026-12-01_ux62.md`](archive/qa/QA_PASS_2026-12-01_ux62.md). No schema
or solver change.

**Scope:** one presentation slice covering the shared scale helper, the
selector, the 2D polar cuts, the 3D lobe, legends, help, and tests.

**Implementation order:**

1. Add the pure `PatternScale` helper and its unit tests, including auto
   parity and a synthetic 20.8 dB F/B fixed-30 dB case.
2. Refactor the 3D mesh/color path to map at paint time; keep auto output
   unchanged and add view tests.
3. Add the 3D legend and back-ray clipping behavior.
4. Apply the helper to `PolarPatternView` and its caption/rings.
5. Add the selector wiring, EN/ES help, ADR, and manual visual QA.

**Design:**

- Add a Qt-free `ui/pattern_scale.py` (name may change) with:
  - `PatternRadialScale` (`AUTO`, `FIXED_DB`) and a frozen `PatternScale`
    descriptor carrying the mode, floor dB, and the pattern min/max.
  - `fraction(gain_db)` returning the clamped 0..1 display radius, and
    `is_clipped(gain_db)`; the same fraction drives color.
  - `min_display_db`, `max_display_db`, and tick values so the 3D legend and
    the 2D polar caption share one source of truth.
  - Validation: finite max/min; floor > 0 and finite; flat patterns return a
    stable fraction (no division by zero).
- Add a selector to the shared pattern controls row in `ResultsView`, after the
  metric selector, so it applies to both sub-tabs. Options: Auto (min–max),
  −20 dB, −30 dB, −40 dB, −60 dB. Label and help via i18n. Default Auto. Do
  not place it only inside the 3D tab: that would leave the 2D polar
  auto-normalized without a visible comparison mode.
- Refactor `RadiationPattern3DView` so the scale is not baked into
  `_MeshVertex.normalized_gain` and `_segment_bin` at `set_points`. Retain the
  actual gain (or an affine-equivalent value) and compute the radial fraction
  and color bin at paint time. `_interpolated_mesh` must interpolate a
  scale-independent quantity so switching modes does not re-interpolate the
  shape. If a rebuild-on-change approach is chosen instead, preserve the
  current auto output and keep switching responsive; prefer paint-time
  mapping.
- Route the maximum ray, back ray, extent bounds, gain legend, and color ramp
  through the same `PatternScale`. The back-ray gain remains
  `max_gain − F/B`; clipping is presentation-only.
- Refactor `PolarPatternView` to accept the same scale and draw the outer ring
  at `max`, the center at the floor (fixed) or min (auto), and label the
  scale. Do not change the azimuth/elevation line plots.
- Preserve the current behavior exactly in Auto mode: same geometry, colors,
  labels, and existing golden tests. The selector is disabled when there is
  no finite pattern.
- Remember the last selector value for the application session; do not add a
  project field or schema change. A QSettings preference is optional only if
  it reuses the existing preferences store without a new migration.

**Acceptance:**

- With a result, the Pattern tab offers Auto and fixed 20/30/40/60 dB; changing
  it updates the 2D polar cuts and the 3D lobe together and immediately.
- Auto mode keeps the current 3D min–max geometry. The 2D polar view uses the
  same exact bounds instead of the previous 5 dB rounding, so both views agree;
  existing 3D output is unchanged and any screenshot that showed only the
  rounded polar rings needs updating.
- Fixed 30 dB maps the peak to radius 1.0, a sample 20.8 dB below the peak to
  radius 0.307, and the floor to radius 0; color uses the same fractions.
- A rear sample below the floor is drawn at the floor and its label says
  "≤ −X dB"; the numeric F/B readout is unchanged and still comes from
  `front_to_back_db()`.
- The 2D polar caption and the 3D legend name the active mode and show the
  actual peak and floor/min; no unlabeled radial scale remains in fixed mode.
- Light/dark, Medium/Large font, EN/ES, compact sizes, and help/accessibility
  checks pass; no label overlaps or clipping regressions.
- No solver, domain, schema, container, report, or storage change; full gate
  green.

**Tests:**

- New `tests/ui/test_pattern_scale.py`: auto min/max, fixed peak/floor,
  below-floor clip, flat pattern, non-finite input, invalid floor, metric
  offset invariance, and radius/color agreement.
- Extend `tests/ui/test_pattern_3d_orientation.py` or add a focused view test:
  a synthetic pattern with a known F/B at 20.8 dB; assert the auto and fixed
  radii from the pure helper, the clipped back-ray label, the legend values,
  and that the default matches the current output.
- Extend `tests/ui/test_polar_pattern_view.py`: same scale in the polar cut,
  ring/caption values, and auto parity.
- Extend `tests/ui/test_results_view.py`: selector presence/order,
  propagation to both views, disabled empty state, metric/frequency changes
  preserving the selected mode, EN/ES strings, and help coverage.
- Add a scene/grab smoke test for compact-size label collisions if feasible;
  keep light/dark and font-scaling checks in the manual QA checklist.

**Implementation (2026-12-01):**

- `ui/pattern_scale.py` adds the Qt-free `PatternRadialScale` and frozen
  `PatternScale` descriptor with `fraction`, `is_clipped`, `tick_values`, and
  finite/flat-pattern validation.
- `RadiationPattern3DView` stores actual gains in the mesh and maps radius/color
  at paint time, so a scale change does not rebuild or re-interpolate the shape.
  Auto output is unchanged; the fixed-dB legend uses 10 dB ticks, and a
  below-floor back ray is labeled `≤ -X dB` with the exact F/B preserved.
- `PolarPatternView` uses the same mapping, fixed-dB rings, and localized
  captions; `ResultsView` adds the shared **Scale** selector after **Metric**,
  disables it when no finite pattern exists, and keeps the choice for the
  session.
- EN/ES strings and `help.pattern.scale` are covered by the help manifest;
  tests cover Auto parity, fixed 30 dB fractions, clipping, flat patterns,
  invalid floors, metric-offset invariance, selector propagation, and both
  languages.

**Docs/help:** [`ADR-0059`](ADR/0059-pattern-radial-scale.md) records
the two-mode contract, the relative-to-peak decision, the rejected absolute
dBi/log-power/arbitrary-floor alternatives, and the "3D volume is not power"
note. Update `docs/USER_GUIDE.md`, `CHANGELOG.md` (Unreleased), and
`docs/STATUS.md` when implemented; add EN/ES strings and help manifest
entries.

**Out of scope:** absolute dBi radial scale; true logarithmic power radius;
per-frequency comparison overlays; changing pattern resolution or solver
output; report/PDF pattern plots; the geometry 3D view; a new 3D engine or
dependency; changing the F/B definition; storing the scale in the project
schema.

**Risks:** low–moderate. The mesh/color refactor can change the current auto
rendering and label placement, and users can still misread auto mode as a
physical comparison. Mitigate with a pure shared mapping, default Auto,
auto-parity goldens, explicit legends/help, and manual light/dark/font QA. No
electromagnetic risk.

**Effort:** M (3–5 days), including helper, view refactor, selector, tests,
help, ADR, and manual QA.

**Likely files:** a new `ui/pattern_scale.py`;
`ui/widgets/radiation_pattern_3d_view.py`;
`ui/widgets/polar_pattern_view.py`; `ui/widgets/results_view.py`;
`ui/i18n.py`; `ui/help.py` and the help coverage manifest;
`tests/ui/test_pattern_scale.py`, `test_pattern_3d_orientation.py`,
`test_polar_pattern_view.py`, `test_results_view.py`; `docs/ADR/` (new),
`docs/USER_GUIDE.md`, `docs/STATUS.md`, `CHANGELOG.md`.

## Antenna generator dialog layout standard (implemented 2026-11-26; closed)

**Status:** implemented and closed 2026-11-26 by UX50–UX55. **Release:**
unassigned; candidate for the UI quality pass. **Decision:** ADR-0056.
The manual desktop 125%/150% check passed, including the Large font preset.

**Motivation:** The Yagi generator is the only family dialog whose minimum
height exceeds a 1920×1080 screen. `YagiDialog` requests 920×720, but its
single-column form has 23 visible rows and a measured minimum height of
1087 px (form 965 px). Qt clamps the resize to that minimum, so the note block
and the OK/Cancel row fall below the screen. The element table is squeezed to
its 140 px minimum while the form consumes 719 px.

The rest of the family dialogs are not broken at 100% scaling today, but the
set is inconsistent: loaded dipole, biquad, Moxon, magnetic loop, Beverage, SCV,
J-pole, OCFD, fan dipole, Ringo, and inverted V/L have no scroll area; twelve
other generator dialogs already scroll through forms between 493 and 1697 px
tall. Dialog widths range from 560 to 940 px, and the notes/action area moves
between dialogs. The result is not one visual language, and the no-scroll group
has a latent clipping risk at large fonts or high display scaling.

**Measured baseline (2026-11-26, offscreen, default font):**

| Dialog | Visible form rows | Minimum height | Scroll |
|---|---:|---:|---|
| Yagi | 23 | 1087 px | No |
| Loaded dipole | 16 | 616 px | No |
| Biquad | 14 | 610 px | No |
| Moxon | 14 | 591 px | No |
| Magnetic loop | 14 | 584 px | No |
| Beverage | 13 | 579 px | No |
| SCV | 13 | 559 px | No |
| J-pole | 14 | 557 px | No |
| OCFD | 12 | 551 px | No |
| Fan dipole | 9 | 508 px | No |
| Ringo / inverted V / inverted L | 11 | 465–496 px | No |
| End-fed | 30 | 1328 px form | Yes |
| Stacked Yagi | 21 | 1697 px form | Yes |

These are a baseline, not a contract; UX50/UX51 must re-measure with the
actual theme and font presets.

**Track goal:** make the generator dialogs feel and behave like one system
without forcing every family into the same geometry. The common language is the
dialog scaffold, the semantic section order, the field styling and behavior,
and the guarantee that the action area is always reachable. Two columns are a
responsive tool for complex forms, not a brand requirement.

### Layout contract

1. **Dialog scaffold.** Every modal generator dialog uses the same structure:
   window title, optional short intro, a scrollable form area, the limitation
   or evidence notes, and the button box. The button box stays outside the
   scroll area and is always visible. Initial size comes from
   `scaled_dialog_size()` and is capped to the available screen.
2. **Semantic sections.** Fields are grouped in this order where present:
   design/frequency; geometry; installation/site (height, azimuth,
   polarization, material); ground and soil; feed and matching; mechanical
   support. A family may omit a section, but it must not reorder the sections it
   has. Section titles are user-visible strings with EN/ES help coverage.
3. **Responsive columns.** One column is the default. Use two columns only in a
   modal generator dialog when the form has at least 12 visible rows and at
   least 760 px of usable width. Sections are atomic: split whole sections, not
   individual rows. Keep the original top-to-bottom field order: left column
   first, right column second; set an explicit tab order if the widget creation
   order does not match. Do not reflow the form every time a conditional row
   hides.
4. **Height budget.** At Medium font and 100% scaling, a generator dialog's
   `minimumSizeHint().height()` must be at most 640 px; taller content must
   live inside the scroll area. Reference screens are 1366×768 at 100% and
   1920×1080 at 150% (1280×720 logical). At Large font, scrolling is
   acceptable, but the action area must remain outside the scroll and visible.
5. **Width budget.** Two-column generator dialogs target 920 px and must not
   exceed 1000 px without a documented preview/table reason. The content must
   not produce a horizontal scrollbar at the target width in English, Spanish,
   or the Large font preset.
6. **Tables and previews.** A table or preview keeps its own internal
   scrolling. Do not add a horizontal form scrollbar around it. At the default
   size on 1920×1080, the Yagi element table and the action area must be
   visible without scrolling.
7. **Sidebar is not a dialog.** The main-window form panel stays single-column
   at 340–520 px. The same field order and section names are reused, but the
   sidebar never adopts the two-column dialog layout. Do not change
   `_preferred_form_panel_width()` or the sidebar width contract for this track.
8. **No behavior change.** This is layout work only. Parameters, defaults,
   validation, warnings, solver specs, reports, and help keys remain unchanged.

**Track non-goals:** no solver, domain-model, schema, container, pattern, or
report change; no new antenna field or numerical reference; no new dependency;
no forced two-column layout in the sidebar; no redesign of analysis, optimizer,
measurement, construction, or catalog dialogs; and no replacement of canonical
family geometry.

**Task order and dependencies:** UX50 → UX51. UX52, UX53, and UX54 start after
UX51 and may run in parallel. UX55 starts with the compact-family audit after
UX51 and closes the track only after UX52–UX54. Each item must leave the full
gate green and is independently shippable.

### UX50 — Yagi generator two-column reference dialog

**Implemented 2026-11-26.** `YagiDialog` now uses a `YagiForm` wide layout with
two `QFormLayout` columns and a `QScrollArea`; the sidebar form keeps its
single-column path. The dialog opens at 920×860 (capped by
`scaled_dialog_size()`), the form scrolls at 920×640, and the hint, evidence,
boom note, and button box stay outside the scroll area. English and Spanish
fit at the default size without vertical or horizontal scrolling; the table
keeps its 140 px minimum and grows when space is available. No solver,
domain, schema, or report change.

**Goal:** fix the reported off-screen action area and establish the reference
wide-dialog implementation before extracting a general abstraction.

**Scope:**

- Keep `YagiForm`'s default single-column path unchanged for the sidebar. Add
  an explicit wide layout used only by `YagiDialog`; do not make two columns the
  default of the shared widget.
- Split the 24 form rows (23 visible at rest) at the natural midpoint,
  preserving the current top-to-bottom order and tab order:
  - **Left, antenna geometry and support:** frequency, height, azimuth,
    polarization, element radius, tapered tip length, tapered tip radius, mast
    diameter, mast offset, guy count, guy anchor radius, guy wire diameter.
  - **Right, material, site, ground, and feed:** material, ground, soil preset,
    relative permittivity, conductivity, driven element, folded driven, fold
    spacing, transformer ratio (only when folded), feed match, hairpin length,
    hairpin spacing.
- The conditional transformer row stays in its existing reading position and
  hides without reflowing the columns. The folded and match controls keep their
  current enable/disable behavior.
- Put the form in a `QScrollArea`; keep the hint, evidence, boom note, and
  button box outside it. Use an initial size around 920×860, capped by
  `scaled_dialog_size()`. At 1920×1080 the form, element table, notes, and
  actions are visible without scrolling; at 1366×768 or 150% scaling the
  form scrolls and the action area stays visible.
- Keep the element table minimum height at 140 px and let it grow when space is
  available. Avoid nested horizontal scrolling.
- Preserve field order, labels, object names, help keys, validation messages,
  and `parameters()` behavior. Do not change the element table columns or the
  NBS preset.
- If a short private layout helper is needed for the two columns, keep it
  private to the Yagi implementation; UX51 extracts the shared version after
  this slice proves the layout.

**Out of scope:** other families, the shared component, the sidebar, and any
change to the Yagi domain or solver spec.

**Tests:**

- `YagiDialog.minimumSizeHint().height() <= 640` with the scroll area present.
- After showing the dialog at 920×640, the button box is visible and lies
  inside the dialog rectangle; the scroll area provides the missing vertical
  space.
- No horizontal scrollbar at 920 px in English and Spanish.
- With a visible frequency/clearance warning and with ten table rows, the
  action box remains visible at 920×640; overflow stays inside the scroll area.
- Two columns exist and the proposed field groups are in the expected order;
  the folded transformer appears in the right column and disappears cleanly
  when unchecked.
- Existing Yagi dialog tests for the NBS preset, driven mapping, folded driven,
  beta/hairpin, taper, frequency scaling, warnings, and parameter round-trip
  remain green.
- Manual QA at 1920×1080 and 1366×768: table, notes, and OK/Cancel visible or
  reachable; no clipped labels; light/dark.

**Acceptance:** the Yagi dialog never opens with OK/Cancel outside the desktop;
the element table and actions are visible at the default size on 1920×1080; the
sidebar Yagi form remains single-column and unchanged; no solver, domain,
schema, or report change.

**Likely files:** `src/antennadesk/ui/dialogs/yagi_dialog.py`,
`src/antennadesk/ui/widgets/yagi_form.py`, `src/antennadesk/ui/i18n.py` (only if
section titles are added), `tests/ui/test_yagi_dialog.py`, and a new focused
layout test. **Effort:** M (3–5 days including QA).

### UX51 — Shared dialog scaffold, sectioned layout, and height guard

**Implemented 2026-11-26.** Added `FormDialogFrame` and `SectionedForm`, moved
the Yagi dialog onto both with no behavior change, and recorded the standard
in [ADR-0056](ADR/0056-antenna-dialog-layout.md). The layout guard in
`tests/ui/test_dialog_layout.py` covers 25 family dialogs in English and
Spanish; it has no current exceptions. Negative tests prove it rejects a
deliberately tall 1087 px form without a scroll area and the old
single-column Yagi shape. No other family was migrated in this slice.

**Goal:** turn the validated Yagi reference into a small, reusable UI standard
and prevent the same off-screen regression in future dialogs.

**Scope:**

- Write ADR-0056, "Antenna generator dialog layout and height budget". Record
  the measured baseline, the scaffold, the semantic section order, the
  responsive column rule, the 640 px budget, the sidebar exception, the
  rejected alternatives (two columns everywhere; scroll-only as the sole fix;
  tabs or collapsible groups as the default), and the accessibility/tab-order
  contract.
- Extract the common dialog scaffold from the generator dialogs: title, form
  area, notes, button box, `scaled_dialog_size()` use, and the scroll/action
  split. Working name: `AntennaFormDialog` or `FormDialogFrame`. It accepts a
  form widget and the note widgets; it does not know about antenna families.
- Extract the sectioned layout helper used by UX50. Working name:
  `SectionedFormLayout`. It accepts semantic sections with one or more rows,
  chooses one or two columns from an explicit mode plus the width/row
  threshold, keeps sections atomic, and exposes the tab order. It must not
  require duplicating labels or help registration; `FormLabels.bind_form()`
  must keep working for every column.
- Refactor the Yagi dialog to the shared scaffold and helper without changing
  its behavior. If the extraction would require rewriting `YagiForm`'s public
  construction or sidebar path, stop and keep the private UX50 helper; do not
  destabilize the sidebar for consistency.
- Add `tests/ui/test_dialog_layout.py` (or similar) with an explicit registry of
  generator dialogs. The guard must check:
  - a dialog whose form minimum exceeds the 640 px budget contains a
    `QScrollArea` around the form;
  - the button box is outside the scroll area and visible after the dialog is
    resized to the budget;
  - no horizontal scrollbar at 920 px in English and Spanish;
  - the action area stays inside the dialog rectangle at the budget size.
- The guard must be able to fail on a deliberately tall fake form, so it is not
  a no-op. Document any intentional exception next to the registry.
- Document the standard in `docs/ARCHITECTURE.md` and link ADR-0056. Do not add
  a second UI guideline document unless the ADR becomes too large.

**Out of scope:** migrating other families; changing `scaled_dialog_size()`
semantics beyond what the shared scaffold needs; changing the sidebar; adding
new fields.

**Tests:** unit tests for `SectionedFormLayout` (one/two columns, atomic
sections, threshold, tab order, EN/ES width); the generator-dialog guard; the
existing Yagi suite; a fake tall form proving the guard rejects a missing
scroll area; the full gate.

**Acceptance:** Yagi uses the shared scaffold with no behavior change; the
standard is recorded in ADR-0056; the guard catches the original 1087 px Yagi
shape when the scroll area is removed; all currently passing generator dialogs
either pass the guard or are recorded exceptions; no new dependency.

**Likely files:** new
`src/antennadesk/ui/widgets/form_dialog.py` and
`src/antennadesk/ui/widgets/sectioned_form.py` (working names),
`src/antennadesk/ui/dialogs/yagi_dialog.py`,
`src/antennadesk/ui/widgets/yagi_form.py`,
`src/antennadesk/ui/fonts.py` only if the scaffold needs a small API addition,
`docs/ADR/0056-antenna-dialog-layout.md`, `docs/ARCHITECTURE.md`,
`tests/ui/test_dialog_layout.py`, and focused widget tests. **Effort:** M–L
(1–2 weeks).

### UX52 — Complex family dialogs, wave 1

**Implemented 2026-11-26.** Loaded dipole, biquad, Moxon, and magnetic loop
now use the shared scaffold and a two-column semantic split; each has a form
scroll fallback and actions outside it. The four open at 920×640 with no
scrollbar and keep their field order, help, warnings, and parameter
round-trips. The loaded-dipole orientation labels are initialized without
waiting for a language change. No solver, domain, schema, or report change.

**Goal:** apply the standard to the four tallest one-column family dialogs
without scroll areas.

**Dialogs:** loaded dipole (16 rows, 616 px), biquad (14, 610 px), Moxon
(14, 591 px), and magnetic loop (14, 584 px).

**Scope per dialog:**

- Adopt the UX51 scaffold and sectioned layout. Use two columns because each
  form has at least 12 visible rows; keep sections atomic and the original field
  order.
- Add the scroll area and keep the action box outside it. Target 920 px wide;
  do not widen beyond 1000 px without a documented reason.
- Preserve every field, default, validation rule, warning, unit policy, help
  key, and parameter round-trip. Do not change the antenna model.
- Translate any new section title in English and Spanish, add its help entry,
  and update the help coverage manifest.
- Keep family-specific widgets intact (link/coil controls in the loaded dipole,
  loop and capacitor controls in the magnetic loop, and so on).
- Add or update layout tests per dialog: minimum height <= 640, action box
  visible at the budget size, no horizontal scrollbar at 920 px in EN/ES, and
  parameter round-trip unchanged.

**Acceptance:** each of the four dialogs fits the height budget or scrolls with
the action area visible; all fields remain reachable; no horizontal scrollbar;
existing family tests and the full gate are green; manual light/dark and
font-scaling QA is recorded. **Effort:** M (4–6 days).

### UX53 — Complex family dialogs, wave 2

**Implemented 2026-11-26.** Beverage, SCV, J-pole, and OCFD now use the shared
scaffold and a two-column semantic split. The OCFD band-plan selector is a
footer outside the form scroll. All four fit 920×640 with no horizontal
scrollbar in English or Spanish and preserve their parameter round-trips.
Large-font Spanish adds a small vertical scroll for Beverage and SCV while
the actions remain visible. No solver, domain, schema, or report change.

**Goal:** finish the one-column complex-family migration with the same
checklist as UX52.

**Dialogs:** Beverage (13 rows, 579 px), SCV (13, 559 px), J-pole (14, 557 px),
and OCFD (12, 551 px).

**Scope and acceptance:** identical to UX52. Use two columns only if the
semantic split is clear; if a family's form is naturally one continuous
sequence, keep one column, add the scroll safety, and document the decision in
the layout test registry. Preserve every parameter and warning. **Effort:** M
(4–6 days).

### UX54 — Scroll-heavy family dialog audit

**Implemented 2026-11-26.** The audit and per-dialog decisions are recorded in
[ADR-0056](ADR/0056-antenna-dialog-layout.md). All twelve dialogs now use the
shared scaffold and a single column with the action area outside the scroll.
No two-column migration was required. Stacked Yagi now places its stacked
controls above the embedded Yagi editor. Primary controls are visible at the
1920×1080 default and the 1366×768 cap; the guard has no exceptions.

**Goal:** decide, per dialog, whether the existing scroll is sufficient or
whether primary fields should be moved into atomic two-column sections. This is
an audit plus targeted migration, not a blanket rewrite.

**Inventory:** stacked Yagi (form 1697 px), end-fed (1328), vertical (820),
log-periodic (758), HexBeam (732), trap Yagi (653), phased vertical (612), quad
beam (580), trap dipole (570), T2FD (547), discone (493), and basic antenna
(636). These already have a scroll area; their dialog minimum is small, so they
do not block the action area today.

**Per-dialog decision record:** for each family, note the primary rows, the
optional/advanced groups, the current scroll depth at 1920×1080 and 1366×768,
and one of:

- **keep one column + scroll:** the primary fields fit in the first viewport;
  only advanced groups scroll;
- **collapse advanced groups:** optional groups become checkable/collapsible
  (the end-fed form already uses checkable groups); or
- **atomic two-column sections:** scrolling hides primary geometry or feed
  fields, and the form has at least 12 visible rows.

Do not split a `QGroupBox` or a composed-family section across columns. Start
with stacked Yagi and end-fed because they are the tallest composed forms; then
vertical, log-periodic, and HexBeam; the remaining dialogs may need only the
scaffold audit. Each dialog migration is its own change set.

**Acceptance:** every inventory dialog has a written decision; each uses the
shared scaffold and keeps the action area visible; primary fields are visible at
the default 1920×1080 size where the decision says they should be; no horizontal
scrollbar; parameter round-trip and family tests unchanged; no solver or schema
change. **Effort:** M–L (1–2 weeks; much of it is review and QA, not code).

### UX55 — Compact families, cross-family visual QA, and closure

**Implemented 2026-11-26.** Fan dipole, Ringo, inverted V, and inverted L now
use the shared scaffold without a form scroll and keep their compact
single-column layouts. The final guard registry has all 25 family dialogs
with no exceptions. The 400-combination offscreen matrix is recorded in
`archive/qa/QA_PASS_2026-11-26_ux55.md`; the manual desktop 125%/150%
confirmation passed on 2026-11-26, including the Large font preset.

**Goal:** finish the common language for compact generators without widening
them unnecessarily, run the visual QA matrix, and close the track.

**Scope:**

- Audit fan dipole (9 rows, 508 px), Ringo (11, 496 px), and inverted V/L
  (11, 465 px). Keep them single-column and compact. Adopt the shared scaffold;
  add a scroll area only where the height budget fails; do not force a 920 px
  width.
- Verify that field order, section names, spacing, label alignment, warning
  placement, and button placement match the standard.
- Run the cross-family QA matrix: English and Spanish; light and dark; Medium
  and Large font; 1366×768 at 100% and 1920×1080 at 100%, 125%, and 150% where
  the desktop allows. Check that no action button is off-screen, no label is
  clipped, no horizontal scrollbar appears, and the scroll position starts at
  the top.
- Add the final automated registry assertion for every generator dialog and
  remove stale exceptions or document the remaining ones.
- Update `docs/USER_GUIDE.md` if the Yagi dialog's behavior or layout is
  user-visible, and add the layout change to `CHANGELOG.md`.
- Close the track in `docs/STATUS.md` only when all automated checks and the
  manual matrix are recorded.

**Acceptance:** compact families remain compact; all generator dialogs share
the scaffold and always expose their actions; the QA matrix is recorded; the
full gate is green; no solver, domain, schema, report, or numerical change.
**Effort:** S–M (3–5 days including manual QA).

### Cross-cutting acceptance for the track

- The sidebar Yagi form and every other sidebar form remain single-column at
  340–520 px; no sidebar width, form panel, or splitter behavior changes.
- Every generator dialog either fits the 640 px minimum-height budget or wraps
  its form in a scroll area; the button box is never inside the scroll area.
- No horizontal scrollbar at the target width in English, Spanish, or the Large
  font preset.
- Field order, parameter values, defaults, validation, warnings, and help keys
  are unchanged. No antenna model, solver spec, schema, report, or numerical
  reference is modified.
- Any new section title has EN/ES text, help coverage, the manifest entry, and
  an accessible description through `ui/help.py`.
- The layout guard, per-dialog parameter round-trip tests, both mypy passes,
  ruff, and the full pytest gate are green.
- Manual light/dark and font-scaling screenshots are recorded for each changed
  dialog; the offscreen tests are not a substitute for the visual check.
- No new dependency, no `pickle`, and no global current-units singleton.

### Risks and mitigation

- **Tab order and screen-reader order.** Splitting a form can make the visual
  order differ from the widget order. Mitigate with explicit `setTabOrder()`,
  a focus-order test for the Yagi reference, and section construction in
  reading order.
- **Spanish and Large-font width.** Spanish labels are longer than English; a
  two-column form can exceed 920 px. Mitigate by measuring the widest label in
  both languages, keeping the 920 px target, and allowing only a documented
  increase to 1000 px.
- **Conditional rows.** Folded driven, transformer, match, traps, and composed
  groups can unbalance columns. Mitigate by treating sections as atomic and
  keeping conditional rows in their section instead of reflowing the form.
- **Over-wide or sparse dialogs.** Two columns can make a small form feel
  empty. Mitigate with the 12-row threshold and the compact-family exception.
- **Nested scrolling.** A table inside a scrollable form can feel awkward.
  Mitigate by making the default size show the table and actions, keeping the
  table's own scrolling, and treating the form scroll as a small-screen
  fallback.
- **Scope creep across many dialogs.** Mitigate with waves UX52/UX53, a
  per-dialog decision record in UX54, and no forced migration of compact
  families.
- **Qt size hints versus window managers.** Offscreen measurements are a
  guide. Mitigate with layout-based sizing (no fixed pixel heights), the
  `scaled_dialog_size()` cap, and manual QA on the target desktops.

### Effort and likely files

UX50 M (3–5 days); UX51 M–L (1–2 weeks); UX52 M (4–6 days); UX53 M (4–6
days); UX54 M–L (1–2 weeks); UX55 S–M (3–5 days). Total roughly 5–8 weeks
including tests, help, documentation, and manual QA. There is no external
dependency.

Likely files: `src/antennadesk/ui/dialogs/yagi_dialog.py`,
`src/antennadesk/ui/widgets/yagi_form.py`, the other family dialog/form pairs
listed above, new shared widgets under `src/antennadesk/ui/widgets/`,
`src/antennadesk/ui/fonts.py` only if the scaffold needs a small API addition,
`src/antennadesk/ui/i18n.py`, `src/antennadesk/ui/help.py`,
`tests/ui/test_dialog_layout.py`, the existing family UI tests,
`docs/ADR/0056-antenna-dialog-layout.md`, `docs/ARCHITECTURE.md`,
`docs/USER_GUIDE.md`, and `CHANGELOG.md`.

## Windows layout baseline and cross-platform generator wrapping (implemented 2026-11-27)

**Status:** **Done 2026-11-27** as UX58–UX61; shipped in 0.11.2. P1
quality/release track.
**Depends on:** none. **Result:** the README `tests` badge on `main` is passing.
**Decision:** follow-up to ADR-0056; update that ADR with the deterministic
test baseline and the single-column wrapping rule. No new numerical, solver,
domain, schema, or report decision.

**Motivation:** The README `tests` badge points at `ci.yml` on `main` and has
been red since the 0.11.0 publication. The latest run
[#46053347823](https://github.com/fsclavo/antenna-desk/actions/runs/46053347823)
on commit `d342027` fails two of twelve jobs:

- `Tests (windows-latest, Python 3.13)`: 22 failed, 1,181 passed.
- `Tests (windows-latest, Python 3.12)`: the same 22 failures, then the pytest
  batch stalls until the 10-minute step timeout (exit code 124).

Every other job passes, including all three `Tests (ubuntu-latest, Python
3.11/3.12/3.13)` jobs, where the same 1,203 tests pass. The failures are
layout assertions, not domain or solver failures:

| File | Tests | Example failure |
|---|---:|---|
| `tests/ui/test_dialog_layout.py` | 4 | `loaded_dipole`, `scv`, `stacked_yagi`, `endfed` in Spanish: "a scroll area needs a horizontal scrollbar" |
| `tests/ui/test_dialog_layout_ux54.py` | 12 | `endfed`, `vertical`, `phased_vertical`, `quad_beam`, `trap_dipole`, `basic_antenna` at the 691/972 px target heights (560–620 px dialog widths): horizontal bar maxima 4–184 px |
| `tests/ui/test_dialog_layout_wave1.py` | 1 | `loaded_dipole-es`: 32 px |
| `tests/ui/test_dialog_layout_wave2.py` | 1 | `scv-es`: 8 px |
| `tests/ui/test_flower_pot_dialog.py` | 1 | Large Spanish: 324 px |
| `tests/ui/test_yagi_dialog_layout.py` | 3 | default-height vertical scroll 86/142 px; Large Spanish form width 1058 px vs 884 px viewport |

The same Windows UI batch fails in the 0.11.0 and 0.11.1 release runs and in
the main runs since 2026-11-27. CI was green at 0.10.1 on 2026-11-25. The
layout tests and the shared scaffold landed on 2026-11-26 (`229ae79`,
`fa8a019`, `ad93e10`, `68dbea7`), and the Flower Pot dialog was added the same
day (`40436ad`), after the last green Windows run.

**Working hypothesis:** the Windows offscreen platform is reporting wider
font/layout metrics than Linux. A read-only local simulation with the Qt
`Windows` style shows:

- at 1.0–1.5× the intended base font, the 920×640 guard passes for all 26
  registry dialogs;
- at 2×, the six UX54 dialogs overflow by values in the same range as CI, and
  `WrapLongRows` removes the horizontal scrollbar in five of the six;
- Basic Antenna still needs a control-width fix after wrapping.

The exact DPI, font, and style must be confirmed on the runner (UX58) before
pinning a baseline. The track must not turn an environment artefact into a
blanket Windows skip.

**Code gaps already identified:**

- `SectionedForm` sets `QFormLayout.RowWrapPolicy.WrapLongRows` only when
  `column_count == 2`; single-column generator forms have no wrapping, even
  though ADR-0056 says they do.
- Several family forms use plain `QFormLayout` instances without the policy:
  `EndFedForm` (including its nested group forms), `FlowerPotForm`,
  `VerticalForm`, `PhasedVerticalForm`, `QuadBeamForm`, `TrapDipoleForm`,
  `StackedYagiForm`, and `DipoleForm` (Basic Antenna).
- `YagiForm` sets `QAbstractScrollArea.SizeAdjustPolicy.AdjustToContents` on
  the element table in the wide layout, which can let table content drive the
  form width.
- `FormDialogFrame` uses fixed initial widths and does not grow to the form's
  minimum size hint, so a wider platform font can open a dialog with a
  horizontal scrollbar.
- The Windows 3.12 stall is a separate symptom. It must be isolated so it
  cannot hide the layout result; it is not evidence that the layout tests are
  invalid.

**Goals:**

- Make the Windows and Linux layout tests evaluate the same documented 9–10 pt
  / 100% baseline.
- Keep every generator dialog free of horizontal scrolling at 920 px in
  English and Spanish, including `FontSize.LARGE`, with vertical scrolling
  allowed only as ADR-0056 already permits.
- Keep the action box outside the scroll and visible at every tested size.
- Leave a fast, bounded CI signal that cannot hide a 10-minute teardown stall.

**Non-goals:** no solver, domain-model, schema, project-container, report,
help-copy, or numerical-reference change; no forced two-column layout; no
change to the narrow main-window sidebar; no new dependency; no `skip`,
`xfail`, or Windows exclusion to make the badge green.

### UX58 — Deterministic Windows UI layout baseline and batch isolation

**Status:** **Done 2026-11-27; Windows CI verified by UX61.**
**Depends on:** none. **Enabled:** UX59–UX61 verification on Windows.
**Effort:** S (0.5–1 day).

**Scope:**

1. Add a diagnostic that records, in the Windows UI job:
   - `QFontInfo(QApplication.font()).family()`, `pointSizeF()`, and
     `pixelSize()`;
   - `QFontMetrics(QApplication.font()).height()` and the advance of a fixed
     mixed-width string such as `"Frecuencia (MHz)"`;
   - `QGuiApplication.primaryScreen().logicalDotsPerInch()`,
     `devicePixelRatio()`, and `availableGeometry()`;
   - `QApplication.style().name()`.
   Put it in a small test (for example `tests/ui/test_qt_layout_baseline.py`)
   that prints the resolved baseline values, then asserts the pinned font is in
   the documented 9–10 pt range and that DPI, device pixel ratio, and metrics
   are finite and positive. Keep it in the suite so the next environment
   change is visible.
2. Decide and document the baseline. Prefer pinning the UI test environment
   before `QApplication` is created (`QT_FONT_DPI=96`, `QT_SCALE_FACTOR=1`)
   and adding a session or autouse fixture that normalizes the base font to
   9–10 pt and restores the original font, palette, and style. Do not pin the
   production application font or change `scaled_dialog_size()`.
3. Split the layout files into their own pytest batch in
   `.github/workflows/ci.yml`: `test_dialog_layout*.py`,
   `test_yagi_dialog_layout.py`, and `test_flower_pot_dialog.py`, with
   `timeout 180s`. Keep the existing Windows 3.12/3.13 UI jobs; do not exclude
   the batch.
4. Re-run the 22 failing tests on Windows. Classify any remaining failure as
   a production layout defect for UX59/UX60, not as a reason to relax an
   assertion.

**Acceptance:**

- The diagnostic is visible in the Windows log and records the actual font,
  DPI, device pixel ratio, style, and key font metrics.
- At the pinned baseline, the layout batch runs to completion in under 180 s
  on Windows 3.12 and 3.13 and reports the same pass/fail set as Linux.
- If the 22 failures disappear only because of the baseline pin, the track
  records that explicitly and still completes UX59/UX60 against a simulated
  2× font.
- No production behavior, schema, solver, or report change.

**Implementation (2026-11-27):**

- `tests/conftest.py` sets the offscreen platform and the 96 DPI / 1× test
  baseline before `QApplication` is created.
- `tests/ui/conftest.py` normalizes the shared test font to 9–10 pt and restores
  the original font, palette, style, and S/M/L scale after every UI test.
- `tests/ui/test_qt_layout_baseline.py` prints and asserts the resolved family,
  point/pixel size, DPI, device pixel ratio, style, font metrics, and screen.
- `.github/workflows/ci.yml` sets the baseline at job level and runs the dense
  layout files in a separate `-s` batch with a 180 s timeout; the general UI
  batch excludes them.
- Local verification: `182 passed` for the isolated layout batch; the baseline
  prints `Noto Sans 9.00pt / 96 DPI / DPR 1.00 / fusion / 17 px height`.
- Verified: the Windows 3.12/3.13 jobs pass in UX61; remaining layout
  failures were fixed by UX59/UX60 instead of relaxing an assertion.

### UX59 — Wrap long form rows across generator dialogs

**Status:** **Done 2026-11-27; Windows CI verified by UX61.**
**Depends on:** UX58. **Effort:** M (2–4 days).

**Scope:**

1. Add one shared helper, for example `configure_form_layout()` in
   `sectioned_form.py` or a small `form_layout.py`, that sets
   `WrapLongRows`, `AllNonFixedFieldsGrow`, zero content margins, and explicit
   horizontal/vertical spacing. Use it from `SectionedForm` for both
   single-column and two-column modes so Windows, Fusion, and Windows 11
   styles do not silently change the width contract.
2. Apply the helper to every `QFormLayout` in the family forms that can
   overflow: EndFed (main form and the loading-coil, design-network, and
   nested network forms), FlowerPot, Vertical (main, coil, top-hat),
   PhasedVertical, QuadBeam, TrapDipole, StackedYagi, DipoleForm (Basic
   Antenna), Yagi, and the two-column LoadedDipole/SCV forms where a long
   label or combo still exceeds the viewport.
3. Audit long labels and notes for `setWordWrap(True)`. Keep the existing
   `FormLabels` binding and help application; do not rename label keys or
   change field order.
4. Add a regression test with a synthetic single-column form containing a
   very long English and Spanish label: at 560 px and 920 px it must not
   produce a horizontal scrollbar.
5. Extend `tests/ui/test_flower_pot_dialog.py` (or the new baseline test) to
   cover the Large Spanish case at the dialog's initial 600 px width.

**Acceptance:**

- At the UX58 baseline, every registry dialog at 920×640 and at its initial
  560–620 px width has no horizontal scrollbar in English or Spanish.
- At `FontSize.LARGE`, 920 px still has no horizontal scrollbar; vertical
  scrolling is allowed, and the action box remains visible.
- The existing UX54 primary-control checks and the UX52/UX53 budget tests
  pass without weakening their horizontal assertions.
- Parameter round-trips, tab order, help labels, and help coverage are
  unchanged.
- `ruff`, both `mypy` passes, and the full pytest gate are green.

**Implementation (2026-11-27):**

- `ui/widgets/form_layout.py` defines `configure_form_layout()` with
  `WrapLongRows`, `AllNonFixedFieldsGrow`, zero margins, 8 px horizontal
  spacing, and 6 px vertical spacing.
- `SectionedForm` uses the helper for single- and two-column forms. Labels in
  one-column layouts wrap; two-column layouts keep the row-wrap policy without
  forcing label word-wrap, preserving the Yagi height budget.
- `FormLabels.label()` wraps by default for plain family forms; two-column
  `SectionedForm` overrides it. Every `QFormLayout` in `ui/widgets/*_form.py`
  now goes through the helper, including nested EndFed network groups.
- Tests cover the helper contract, long English/Spanish labels at 560/920 px,
  the full 26-dialog guard at 920×640 with Large Spanish, and the twelve
  scroll-heavy initial widths with Large Spanish. Local layout batch:
  **226 passed**; full UI suite: **2,017 passed**.
- Verified: the Windows 3.12/3.13 layout jobs pass in UX61. The remaining
  failures were fixed by UX60's layout-based sizing; the assertions were not
  weakened.

### UX60 — Layout-based dialog sizing and Yagi table width

**Status:** **Done 2026-11-27; Windows CI verified by UX61.**
**Depends on:** UX59. **Effort:** S–M (1–3 days).

**Scope:**

1. In `FormDialogFrame`, choose the initial width from the requested size and
   the form's minimum size hint, capped by the existing
   `scaled_dialog_size()` screen cap. The 920 px target and the 560–940 px
   per-dialog defaults remain the first choice; the frame only grows when the
   content cannot otherwise fit. Re-check the resize/show path so a late
   layout does not immediately add a horizontal bar.
2. In `YagiForm`, remove `AdjustToContents` from the wide element table or
   constrain its minimum width. Keep the 140 px minimum height, stretch the
   four columns, and let the table scroll internally if a cell cannot shrink.
   Verify that the table still grows when extra height is available.
3. In Basic Antenna/DipoleForm, give the template/family control an explicit
   compact policy or elide its text so the 560 px dialog and Large font do not
   force a horizontal bar.
4. If a two-column form still cannot fit at 920 px with Large font, choose one
   of the documented options in ADR-0056: collapse to one column for that
   dialog or use the 1000 px width allowance. Record the decision in the ADR;
   do not add a silent per-platform exception.

**Acceptance:**

- All 26 registry dialogs at 920×640, English and Spanish, baseline and Large
  font: no horizontal scrollbar; action box visible; primary control visible
  at the initial narrow sizes covered by UX54/UX55.
- Yagi opens at its default size without a vertical scrollbar at the baseline
  font; at Large font only vertical scrolling is allowed.
- The Yagi table grows with extra height, headers remain readable, and no
  horizontal form scrollbar appears.
- The Windows 3.12/3.13 layout batch is green.
- No change to solver specs, schema, reports, or parameter defaults.

**Implementation (2026-11-27):**

- `scaled_dialog_size()` accepts an optional `minimum_width`; `FormDialogFrame`
  measures the form, notes, buttons, and scroll chrome after building its
  layout, grows only when that minimum exceeds the requested width, and applies
  the existing 90%-screen cap.
- `YagiForm` sets `AdjustIgnored` on the wide element table, so the table keeps
  its internal horizontal scroll instead of driving the dialog width. The
  140 px minimum height and stretch growth remain.
- `DipoleForm` gives the family and template values an `Ignored` horizontal
  policy, a zero minimum width, and full-text tooltips; the template row is
  compact at 560 px and Large font.
- Two-column `SectionedForm` uses 5 px vertical spacing instead of 6 px to keep
  the Yagi default height free of a vertical scrollbar.
- Local verification: layout batch **247 passed**; full UI **2,024 passed**.
  No 1000 px exception or one-column collapse was needed. Windows 3.12/3.13
  verification passed in UX61.

### UX61 — Large-font layout guard, Windows closure, and docs

**Status:** **Done 2026-11-27.** **Depends on:** UX58–UX60. **Effort:** S–M
(1–2 days).

**Scope:**

1. Extend the layout guard with a compact Medium/Large matrix:
   - all 26 dialogs, English and Spanish;
   - 920×640 and the documented initial narrow sizes;
   - assert no horizontal scrollbar at Medium and Large;
   - assert the action box is visible and outside the scroll at both;
   - allow a vertical scrollbar only at Large, as ADR-0056 states.
   Reuse the existing registry and keep the runtime bounded; do not add a
   full light/dark × size × language Cartesian product to the fast batch.
2. Add the Large-font case to `test_yagi_dialog_layout.py` and the Flower Pot
   dialog test. Remove a now-redundant special-case exception only when the
   assertion is genuinely covered.
3. Update `docs/ADR/0056-antenna-dialog-layout.md` with the deterministic
   test baseline, the single-column and nested `WrapLongRows` rule, the
   layout-based initial width, and the final width decision for Yagi/Large.
4. Update `docs/STATUS.md` and `CHANGELOG.md` with the user-visible fix and
   the CI outcome. Add a short QA record under `docs/archive/qa/` for the
   manual light/dark and 125%/150% check.
5. Run the full gate on Linux and the real Windows CI. Confirm the README
   `tests` badge is green on `main` after merge.

**Acceptance:**

- Windows 3.12/3.13 and Linux 3.11–3.13 are green; the layout batch finishes
  under its timeout; no `skip`, `xfail`, or platform exclusion was added.
- The guard fails if a future change reintroduces a horizontal scrollbar at
  920 px or hides the action box.
- The manual QA record covers English/Spanish, light/dark, Medium/Large, and
  125%/150% scaling on at least one Windows and one Linux desktop.
- ADR-0056, STATUS, CHANGELOG, and the QA record are consistent with the code
  and with the actual CI run.

**Implementation (2026-11-27, automated portion):**

- `test_dialog_layout.py` now runs a compact matrix: 26 dialogs × English/
  Spanish × Medium/Large × (920×640 and the documented initial size). Each
  check asserts no horizontal scrollbar, the action box visible and inside the
  dialog, and the action box outside the form scroll. Scroll-heavy forms may
  scroll vertically; compact forms must fit their minimum width.
- The matrix adds the documented initial sizes for every registry entry and a
  coverage test that keeps the size map complete.
- `test_flower_pot_dialog.py` is parametrized over English/Spanish and
  Medium/Large at the 600 px initial width.
- The Yagi Large-font test now also asserts no horizontal scrollbar; the table
  policy and growth tests remain.
- Local results: layout batch **356 passed**; full gate **4,967 passed, 1
  skipped**; real `nec2c` integration: **186 passed**.
- Windows CI run
  [`46081455154`](https://github.com/fsclavo/antenna-desk/actions/runs/46081455154)
  is green on 3.12 and 3.13. The Windows layout baseline is
  `Segoe UI 9.00pt / 96 DPI / DPR 1.00 / fusion`, and the layout batch reports
  **330 passed** on both jobs. The README `tests` badge is passing.
- [`QA_CHECKLIST_2026-11-27_ux61.md`](archive/qa/QA_CHECKLIST_2026-11-27_ux61.md)
  records the pending Linux/Windows desktop matrix. It is a checklist, not a
  pass record.
- Manual confirmation: the project owner reported the Linux/Windows
  light-dark and 125%/150% checklist passed on 2026-11-27. The record is
  [`QA_CHECKLIST_2026-11-27_ux61.md`](archive/qa/QA_CHECKLIST_2026-11-27_ux61.md).
  No platform exclusion or weakened assertion was added.

**Track order:** UX58 → UX59 → UX60 → UX61, **closed 2026-11-27**. All four
are implemented, the Windows CI signal is green, the badge is passing, and the
manual desktop checklist is recorded. Do not start with a Windows skip or a
test-only width increase: both hide the user-facing issue.

**Cross-cutting acceptance:**

- The full gate passes: `ruff check`, `ruff format --check`, both `mypy`
  passes, and the complete `NEC2C=... uv run pytest`.
- No solver, domain, schema, project-container, report, or numerical
  reference changes.
- No new dependency and no `pickle`.
- The action box remains outside the form scroll at every tested size.
- Light/dark and font-scaling QA is recorded; offscreen tests are not a
  substitute for the manual check.
- No commit or push unless explicitly requested.

**Risks and mitigation:**

- **Pinning DPI hides a real high-DPI defect.** Mitigate with the simulated
  2× guard, the real Windows runner, and the manual 125%/150% check. Keep the
  production font and `scaled_dialog_size()` unchanged.
- **Wrapping increases form height.** Mitigate with the existing form scroll
  and by asserting that the primary control and action box stay visible;
  vertical scrolling at Large is already allowed by ADR-0056.
- **A two-column collapse changes field order or tab order.** Mitigate by
  keeping sections atomic, preserving the documented reading order, and
  testing tab order in both modes.
- **CI runtime or a repeated teardown stall.** Mitigate with the dedicated
  180 s layout batch. If the stall persists after the failures are fixed,
  capture the last test and the Qt teardown state and open a separate blocker;
  do not let it mask the layout result.
- **Cross-platform style drift.** Mitigate with explicit margins and spacing
  in the shared helper instead of relying on style defaults.

**Effort and likely files:** UX58 S, UX59 M, UX60 S–M, UX61 S–M; total roughly
1–2 weeks including Windows iterations and manual QA. Likely files:
`.github/workflows/ci.yml`, `tests/conftest.py`, `tests/ui/conftest.py`, a new
`tests/ui/test_qt_layout_baseline.py`,
`src/antennadesk/ui/widgets/sectioned_form.py`,
`src/antennadesk/ui/widgets/form_dialog.py`,
`src/antennadesk/ui/widgets/yagi_form.py`,
`src/antennadesk/ui/widgets/dipole_form.py`,
`src/antennadesk/ui/widgets/endfed_form.py`,
`src/antennadesk/ui/widgets/flower_pot_form.py`,
`src/antennadesk/ui/widgets/vertical_form.py`,
`src/antennadesk/ui/widgets/phased_vertical_form.py`,
`src/antennadesk/ui/widgets/quad_beam_form.py`,
`src/antennadesk/ui/widgets/trap_dipole_form.py`,
`src/antennadesk/ui/widgets/stacked_yagi_form.py`,
`src/antennadesk/ui/dialogs/yagi_dialog.py`,
`tests/ui/test_dialog_layout.py`,
`tests/ui/test_dialog_layout_ux54.py`,
`tests/ui/test_dialog_layout_wave1.py`,
`tests/ui/test_dialog_layout_wave2.py`,
`tests/ui/test_dialog_layout_ux55.py`,
`tests/ui/test_yagi_dialog_layout.py`,
`tests/ui/test_flower_pot_dialog.py`,
`docs/ADR/0056-antenna-dialog-layout.md`, `docs/STATUS.md`, and
`CHANGELOG.md`.

## Optimizer and tool-dialog layout (UX63–UX68, planned 2026-12-08)

**Status:** UX63–UX68 implemented and QA-closed 2026-12-08. **Priority:**
UX63–UX65 P1; UX66–UX68 P2. **Recommended order:** UX63 → UX64 → UX65 →
UX66 → UX67 → UX68. **Decision:** ADR-0065 accepted for UX63 and ADR-0066 for
UX65.

### Trigger and measured baseline

A 2026-12-08 user report on a 1920×965 Windows desktop showed the family
optimizer's action bar behind the taskbar after a completed run. The buttons
could not be clicked. The run had 244 evaluations and the dialog was opened
from the Slim Jim/J-pole family.

The family dialog uses one `QVBoxLayout` for the form, three tables, several
word-wrapped result labels, the progress row, and the buttons
(`src/antennadesk/ui/dialogs/family_optimization_dialog.py:460-478`). There is
no scroll area. The empty dialog's measured `minimumSizeHint()` is 809 px;
after a populated run with four seeds and Spanish text it is 931 px, while
`scaled_dialog_size()` requested 820 px. Qt clamps a top-level window to its
layout minimum, so the window grows downward from its existing position and the
footer leaves the available screen. `scaled_dialog_size()`
(`src/antennadesk/ui/fonts.py:73-100`) caps the requested size but cannot
override the layout minimum.

The same non-scrollable layout pattern is present in the element, length,
synthesis, parameter-sweep, robustness, comparison, tuning-assistant, guided
experiment, journal, measurement-comparison, and preflight dialogs. The
ADR-0056 scroll/action split covers the antenna generator/family dialogs (plus
a few legacy family dialogs with a local scroll area); the optimizer/analysis
tool dialogs and the generator guard do not cover them.

### Goal

1. Guarantee that the primary action bar of every optimizer/tool dialog stays
   inside the available screen before and after results are populated, at
   100 % and 125 %/150 % scaling and with Medium/Large fonts.
2. Make the family optimizer readable: separate configuration, results, and
   diagnostics; keep advanced settings out of the first view; show one result
   table with an optional Pareto filter instead of two overlapping tables.
3. Apply the same frame and result conventions to all supported optimizer
   families and then to the remaining tool dialogs without adding
   family-specific branches.
4. Keep the solver, domain model, project schema, container, report format,
   and numerical values unchanged. This is a presentation-only track.

### Layout contract (ADR-0065)

`ToolDialogFrame` is a family-agnostic dialog frame that owns:

- the translated window title and the `scaled_dialog_size()` request;
- a body content widget, optionally inside a `QScrollArea`;
- an action footer that is always outside the scroll area and always visible;
- a `content_changed()`/`ensure_on_screen()` path invoked after result
  population, language/font changes, and show;
- a screen clamp against the available geometry of the screen containing the
  dialog, with a small desktop margin. The body scroll absorbs height; the
  footer never does.

`FormDialogFrame` remains the generator-dialog scaffold with its OK/Cancel
contract. `ToolDialogFrame` is separate because optimizer/tool dialogs have
custom action rows (Run, Cancel, Export, Apply, Close), split tabs, and result
tables. It must not duplicate family knowledge.

The family optimizer uses three tabs:

1. **Configuration**
   - compact header: family/template and optional target band;
   - objective, evaluation mode, budget, active constraints;
   - variable table with internal scroll and a usable minimum height;
   - core band-edge/tolerance rows only when the selected mode uses them;
   - collapsed **Advanced** section: seed, seed runs, worker count, geometric
     limits, and manual overrides;
   - one compact solver-estimate line linked to the budget, not a paragraph.

2. **Results**
   - status/summary strip for the current run, including the better-SWR hint
     when the selected best-score candidate is not the best-SWR candidate;
   - one result table with global rank, score, impedance, SWR, and only the
     metrics that are actually available;
   - Pareto as an optional filter/marker, never a second simultaneous table;
   - selected-row detail with variable values, full metrics, and message;
   - Export CSV and the Apply action available from this page.

3. **Diagnostics**
   - last-run summary, seed verification, sensitivity, and recommendations;
   - word-wrapped text inside its own scroll area.

The footer is pinned: Run/Cancel on the left; Apply and Close on the right.
The progress row stays in the footer or directly above it so a tab switch
never hides progress. Results and Diagnostics show an explicit empty state
before the first run; the dialog auto-switches to Results when a run finishes
and selects the best row.

Pareto policy:

- A single-objective run hides Pareto by default; the user already has the
  best scalar score. Do not render a second table.
- A multi-objective run exposes a Pareto filter and a `Pareto` marker column.
  The front uses only the weighted, active metrics (gain, F/B, SWR, efficiency)
  and requires at least two of them. If the front is empty or covers every
  candidate, the filter is disabled with a short explanation.
- The table keeps the global rank. Never renumber a front-local “Ranking” that
  can disagree with the main ranking.
- Full metrics remain available in the selection detail and CSV export even
  when a column is hidden for the current objective.

The visual policy is data-driven by `AntennaOptimizerDescriptor` and
`OptimizeAntennaResult`; no `if family == ...` or wire-count inference is added
to widgets. Moxon quality notes, Hexbeam target-band context, boom/turning
constraints, locked variables, and family objective subsets keep their current
semantics.

### UX63 — Tool-dialog screen-fit contract and family optimizer hotfix (P1, S–M)

**Status:** implemented 2026-12-08; ADR-0065 accepted. **Depends on:** none.
**Effort:** S–M (2–3 days, including the ADR).

**Scope:**

1. Add `src/antennadesk/ui/widgets/tool_dialog.py` with `ToolDialogFrame`:
   - body content and optional `QScrollArea`;
   - footer widget outside the scroll;
   - `ensure_on_screen()` and `content_changed()` hooks;
   - a test seam for available geometry so the 1920×965 case is deterministic
     offscreen.
2. Write and accept ADR-0065. It records the action-bar guarantee, the
   minimum-height budget, why `ToolDialogFrame` is separate from
   `FormDialogFrame`, the tab information architecture, the Pareto policy, and
   the migration order. It cross-links ADR-0056.
3. Migrate `FamilyOptimizationDialog` as the first consumer:
   - put the existing body widgets into a scrollable content widget;
   - keep the current buttons in the pinned footer;
   - bound table heights (minimum around 120–140 px, no content-driven
     growth) and keep internal table scrolling;
   - call `content_changed()` after `_on_finished`, `_on_failed`, and
     `_on_thread_finished`.
4. Do not reorganize controls into tabs in this item; keep the change small
   so the regression can ship independently.
5. Add a CHANGELOG entry only when the implementation lands.

**Tests:**

- New `tests/ui/test_tool_dialog_frame.py`: body scrolls, footer is visible and
  outside the scroll, screen clamp respects available geometry, footer stays
  inside the dialog when content grows.
- Extend `tests/ui/test_family_optimization_dialog.py`: populate a result with
  long Spanish recommendations, then resize to 1100×820, 1100×965, and
  1366×768. Assert the footer is visible and its bottom is inside the dialog
  rectangle; assert no horizontal scrollbar; assert the result-dependent
  minimum height no longer pulls the window below the screen.
- A negative test or assertion must fail if the footer is moved back inside
  the body scroll or the body minimum is allowed to drive the dialog height.
- Keep existing optimizer behavior, worker lifecycle, cancel/close, and Apply
  tests green.

**Acceptance:**

- Before and after a run, the footer is reachable at 1100×820, 1100×965, and
  1366×768 in English and Spanish.
- The body scrolls vertically when needed; no new horizontal scrollbar.
- The dialog opens at the ADR-0056-style budget and never grows beyond the
  available screen because of results.
- No solver, domain, schema, container, report, or numerical change.

**Likely files:** the new tool-dialog widget, `family_optimization_dialog.py`,
`tests/ui/test_tool_dialog_frame.py`,
`tests/ui/test_family_optimization_dialog.py`,
`docs/ADR/0065-tool-dialog-layout.md`.

### UX64 — Family optimizer Configuration tab and progressive disclosure (P1, M)

**Status:** implemented 2026-12-08. **Depends on:** UX63. **Effort:** M
(2–3 days).

**Scope:**

1. Create the `QTabWidget` body inside `ToolDialogFrame`: Configuration,
   Results, Diagnostics. Configuration is the initial page. Preserve the
   existing public/private widget attributes used by tests and callers
   (`_objective`, `_mode`, `_band_edges`, `_robust_tolerance`, `_table`,
   `_evaluations`, `_result`, `selected_parameters`, and action handlers).
2. Build the Configuration page:
   - compact family label and target-band label above the tabs or at the top
     of the page;
   - core rows: objective, mode, budget, active constraint, and variable
     table;
   - band-edge frequencies only when the mode is band-aware/robust;
   - dimensional tolerance only in robust mode;
   - target R/X only for the target-impedance objective;
   - multi-objective weights only for the multi-objective objective;
   - max SWR constraint visible when enabled; keep its enable checkbox;
   - collapsed **Advanced** section: random seed, seed runs, workers, max boom
     length, max turning radius, and any manual override that is not part of
     the core decision.
3. Add the small reusable `CollapsibleSection` widget in
   `src/antennadesk/ui/widgets/collapsible_section.py` only if a simple
   checkable group cannot provide the required accessible toggle. The header
   is a translated label with help; the section remembers its expanded state
   for the dialog lifetime.
4. Replace the standalone scope row with a compact hint attached to the mode
   row. Keep `_scope` as the hint widget if that minimizes churn. Move the
   solver-estimate text to one short line near the budget or footer; keep the
   detailed explanation in help.
5. Convert disabled-but-visible rows to hidden rows. `_objective_changed()`
   and `_mode_changed()` must update visibility and leave no empty form rows
   or stale tab order.
6. Add EN/ES strings and help for the tab labels, Advanced section, and any new
   visible label. Update `HELP_MANIFEST` in `tests/unit/ui/test_i18n.py` and use
   `apply_help`/`apply_row_help`.
7. Keep the implementation descriptor-driven. A family with fewer variables
   simply has a shorter Configuration page; a family with more variables uses
   the table scroll. Do not add per-family conditionals.

**Tests:**

- A parameterized dialog-construction matrix over all 29 supported optimizer
  parameter types plus each published Hexbeam band descriptor. Reuse or extract
  the parameter builders from
  `tests/unit/optimization/test_frequency_family_matrix.py` into a shared test
  helper; the matrix must assert coverage of `SUPPORTED_OPTIMIZER_TYPES` and the
  Hexbeam per-band variants.
- Default Advanced state is collapsed; toggling reveals/hides seed, seed runs,
  workers, and geometric limits; hidden fields do not consume height.
- Objective/mode matrix: target vs multi vs single vs band-aware vs robust
  shows exactly the expected rows; no visible disabled tolerance/band-edge rows
  in the wrong mode.
- `minimumSizeHint()` of the Configuration page is independent of a long
  previous run; the page scrolls at 920/1100 width with Medium/Large Spanish.
- Existing `test_family_optimization_dialog.py`, help tests, and optimizer
  mode tests remain green.

**Acceptance:**

- The first view shows only the decision-relevant controls; advanced settings
  are one click away.
- All supported families open the same tab structure without exceptions or
  family-name branches.
- No horizontal scrollbar at 1100 px and no action outside the footer.
- Help coverage is complete and bilingual.

**Likely files:** `family_optimization_dialog.py`, the new
`collapsible_section.py`, `src/antennadesk/ui/i18n.py`,
`tests/ui/test_family_optimization_dialog.py`, a new
`tests/ui/test_family_optimization_layout.py`,
`tests/unit/optimization/test_frequency_family_matrix.py` (extraction only),
`tests/unit/ui/test_i18n.py`.

### UX65 — Family optimizer Results/Diagnostics tabs and Pareto policy (P1, M–L)

**Status:** implemented 2026-12-08. **Depends on:** UX64. **Effort:** M–L
(3–5 days). **Decision:** [ADR-0066](ADR/0066-family-optimizer-results-pareto.md).

**Scope:**

1. Build the Results page:
   - summary strip with status, best score, and SWR; state that lower score is
     better; show the better-SWR hint when the best-score candidate is not the
     best-SWR candidate;
   - one `QTableWidget` for all evaluations, preserving global rank and the
     iteration index;
   - optional Pareto filter and a `Pareto` marker column; no separate Pareto
     table in the layout or in the visible widget tree;
   - dynamic columns: hide gain, F/B, and efficiency when every value is
     unavailable; hide the message column when every message is empty; always
     keep rank, score, R, X, and SWR;
   - a selection detail panel with the candidate's variable values, full
     metrics, and error; keep full values available even for hidden columns;
   - select the best row after a run and scroll the table to the top.
2. Implement the Pareto policy in the domain/application boundary:
   - extend `pareto_front()` with an explicit active-metric set or add a small
     helper that derives it from the command objective and weights;
   - multi-objective uses only positive weights and at least two metrics;
   - single-objective runs do not expose the Pareto filter; the computed front
     may remain in `OptimizeAntennaResult` for CSV/export compatibility;
   - deterministic ordering by `(score, index)`; no ties are hidden;
   - do not change the score, solver result, or candidate evaluation.
3. Build the Diagnostics page: move `_last_summary_label`, `_verification`,
   `_sensitivity`, and `_recommendations` into a scrollable page. Keep the
   warnings/notes text but stop repeating the same status and count in both the
   summary and the progress row. Keep `_swr_hint` on Results, next to the Apply
   action.
4. Move Export CSV to the Results toolbar. Keep Run/Cancel in the footer;
   keep Apply and Close pinned. Unify “Apply best” and “Apply best SWR” into a
   single primary action with a menu (preferred) or keep two clearly labeled
   buttons if the menu adds accessibility risk. The action label and its help
   must explain the difference.
5. Auto-switch to Results when `_on_finished` succeeds; keep the Configuration
   page state so a rerun is immediate. On failure, switch to Diagnostics and
   keep the error visible without a modal-only dead end.
6. Add EN/ES strings for tab labels, filter, empty states, detail panel, menu
   actions, Pareto explanation, and “lower is better”. Add help for the
   Results table, Pareto filter, detail panel, and Apply menu.

**Tests:**

- Synthetic `OptimizeAntennaResult` with 244 evaluations, two non-dominated
  candidates, and long Spanish recommendations. After `_on_finished`:
  - exactly one visible result table;
  - no Pareto table is visible or in the layout;
  - footer is reachable and no horizontal scrollbar exists at 1100×965 and
    1366×768;
  - Results is the active tab and the best row is selected.
- Single-objective result: Pareto filter hidden; multi-objective result:
  filter visible and only active weighted metrics drive membership.
- Front empty, front equals all candidates, and fewer than two active metrics
  cases are explained and do not show a misleading filter.
- Dynamic columns: no-pattern result hides gain/FB/efficiency; a pattern result
  shows them; the detail panel and CSV still contain all available metrics.
- Selection detail updates; Apply best, Apply selected (if implemented), and
  Apply best SWR still produce the expected parameters.
- Status/count duplication is removed; Diagnostics content is present and
  scrollable; auto-switch does not lose the Configuration state.
- Unit tests for the active-metric helper, deterministic front ordering, and
  no change to existing scores.

**Acceptance:**

- A user can run, understand the best result, inspect alternatives, and apply
  a candidate without leaving the Results page.
- Ranking and Pareto are never two simultaneous tables; the global rank is
  never renumbered by the filter.
- The footer remains visible for a 244-evaluation result at 1920×965.
- No solver, schema, container, report, or numerical value changes.

**Likely files:** `family_optimization_dialog.py`,
`src/antennadesk/domain/optimization/pareto.py`,
`src/antennadesk/application/use_cases/optimize_antenna.py`,
`src/antennadesk/ui/i18n.py`, `tests/unit/optimization/test_summary.py`,
a new or extended `tests/ui/test_family_optimization_results.py`,
`tests/ui/test_family_optimization_dialog.py`, `tests/unit/ui/test_i18n.py`.

### UX66 — Element, length, and synthesis optimizer migration (P2, M–L)

**Status:** implemented 2026-12-08. **Depends on:** UX63; UX65 for the result
pattern. **Effort:** M–L (3–5 days).

**Measured baseline:** the three dialogs opened at 1050×760, 960×820, and
1000×760 with their action row in the body layout. Populated result tables
increased the content minimum without a bounded scroll, so the frame now owns
the body/footer split for all three.

**Scope:**

1. Measure `minimumSizeHint()` and footer position with empty and populated
   results for:
   - `ElementOptimizationDialog`;
   - `OptimizationDialog` (length/primary-dimension search);
   - `SynthesisDialog`.
2. Migrate each to `ToolDialogFrame` with a scrollable body and pinned footer.
   Use tabs only where the content justifies them; the minimum requirement is
   that results never push the action row outside the screen.
3. Apply the Results conventions where applicable:
   - one primary result table;
   - dynamic metric columns;
   - selection detail if the table is selectable;
   - the element optimizer keeps its integrated Pareto column for
     multi-objective runs, rather than adding a second table.
4. Preserve all existing public methods and tests (`selected_dimension_m`,
   `selected_parameters`, cancel/close behavior, Apply paths).
5. Add EN/ES help only for newly introduced labels/tabs.

**Tests:**

- Populate results through the existing fake analytical solvers, then assert
  footer visibility and no horizontal scrollbar at 1100×965, 1366×768, and
  1920×965.
- Verify the element optimizer still renders the Pareto column only for
  multi-objective runs.
- Existing behavior tests for all three dialogs remain green.
- A layout guard test must fail if the footer is placed inside the scroll.

**Acceptance:**

- The three dialogs never hide their action row behind the taskbar after a
  run.
- No family/solver behavior changes; only presentation and layout.
- The migration uses the same frame; it does not create three local copies of
  the scroll/footer logic.

**Likely files:** `element_optimization_dialog.py`,
`optimization_dialog.py`, `synthesis_dialog.py`, their existing UI tests,
and the tool-dialog frame tests.

### UX67 — Remaining tool-dialog audit and migration (P2, M–L)

**Status:** implemented 2026-12-08. **Depends on:** UX63; UX66 for the proven
pattern. **Effort:** M–L (3–5 days, bounded by measured risk).

**Measured result:** 43 dialogs are in the registry. Eleven high-risk surfaces
now use `ToolDialogFrame`; the remaining compact and generator dialogs pass the
action-row/minimum-height guard. No exception or follow-up is needed. See
[`TOOL_DIALOG_LAYOUT.md`](TOOL_DIALOG_LAYOUT.md).

**Scope:**

1. Build a measured inventory of every remaining tool dialog. For each record:
   initial size, empty `minimumSizeHint`, populated `minimumSizeHint` where
   applicable, whether the footer is inside the dialog at 1366×768 and
   1920×965, and whether a horizontal scrollbar appears in EN/ES.
2. Prioritize by measured risk, not by guess:
   - comparison, parameter sweep, robustness;
   - tuning assistant, guided experiments;
   - journal and journal entry, measurement comparison/sessions;
   - preflight, advisor, construction, BOM, reference library, materials;
   - feed chain, transmission lines, matching network, loads, and similar.
3. Migrate the dialogs whose footer can leave the screen to `ToolDialogFrame`
   with a scrollable body. Add tabs only when the dialog has distinct
   configuration/results/diagnostics content; do not force tabs on compact
   dialogs that already fit.
4. Add `tests/ui/test_tool_dialog_layout.py` with a registry. The registry
   must cover every tool dialog the project exposes. Exceptions are allowed
   only with a measured minimum height and a linked follow-up; no silent
   `skip`/`xfail`.
5. Record the inventory in this backlog section or a short
   `docs/TOOL_DIALOG_LAYOUT.md` so the next migration has a stable baseline.

**Tests:**

- Parameterized registry test: construct each dialog with the smallest valid
  fixture, show it, resize to 1366×768 and 1920×965, and assert the action
  row/footer is visible and inside the dialog; no horizontal scrollbar at the
  documented width.
- Populated-content variants for comparison, parameter sweep, robustness,
  tuning assistant, and journal/measurement dialogs.
- A negative test proves the guard fails for a deliberately tall fake body
  without a scroll area.
- EN/ES and Medium/Large font for every migrated dialog.

**Acceptance:**

- No confirmed tool dialog leaves its primary action row behind the taskbar at
  the reference sizes.
- The registry reports zero unmeasured dialogs; any exception is a named,
  measured follow-up, not a generic skip.
- The migration reuses the frame and does not change solver, schema, or data
  behavior.

**Likely files:** the remaining dialog modules, the new
`tests/ui/test_tool_dialog_layout.py`,
`docs/TOOL_DIALOG_LAYOUT.md` (new, if the inventory is not kept in this
backlog), and `ToolDialogFrame`.

### UX68 — Tool-dialog layout QA, CI, and documentation closure (P2, S–M)

**Status:** implemented and QA-closed 2026-12-08. **Depends on:** UX67.
**Effort:** S–M (1–2 days plus manual QA).

**Measured result:** the 29-family + Hexbeam matrix, the 43-dialog registry,
the dark/large-font pass, and the 125%/150% offscreen scaling runs are green.
The dense files are in the bounded CI batch. See
[`QA_PASS_2026-12-08_ux68.md`](archive/qa/QA_PASS_2026-12-08_ux68.md).

**Scope:**

1. Run the full matrix:
   - all supported optimizer families (29 parameter types plus Hexbeam
     per-band descriptors), at least one representative result each, including
     no-pattern, pattern, multi-band target, many-variable, and
     constrained-geometry families;
   - all migrated tool dialogs with empty and populated content;
   - 1366×768 and 1920×965 (or the simulated available area), EN/ES,
     Medium/Large, light/dark where the test harness supports it.
2. Add the dense layout files to the existing 180 s CI batch in
   `.github/workflows/ci.yml`. No `skip`, `xfail`, or platform exclusion. The
   Windows 3.12/3.13 and Linux jobs must run the same assertions.
3. Record the manual Windows/Linux light-dark and 125 %/150 % desktop check in
   `docs/archive/qa/`. Offscreen tests are not a substitute for the manual
   check.
4. Update:
   - ADR-0065 (accepted decision and final guard),
   - ADR-0056 (cross-link; generator scope remains unchanged),
   - `docs/STATUS.md` with the user-visible fix,
   - `CHANGELOG.md` with the optimizer/tool-dialog presentation change,
   - `docs/USER_GUIDE.md` with the new Configuration/Results/Diagnostics
     workflow, one-table results, Pareto filter, and Apply menu.
5. Run the full gate: `ruff check`, `ruff format --check`, both `mypy` passes,
   and the complete test suite with the real solver environment.

**Tests:**

- The full matrix from UX63–UX67; no new flaky test, sleep, or solver
  dependency in the layout assertions.
- The guard fails if a future change moves the footer inside the body scroll or
  reintroduces a result-driven minimum height outside the scroll.
- Documentation checks (help manifest, i18n parity) pass.

**Acceptance:**

- The original 1920×965/244-evaluation case is covered by an automated test
  and the footer is clickable.
- Windows and Linux CI are green; the manual QA record covers light/dark,
  EN/ES, and 125 %/150 % scaling.
- ADR-0065, ADR-0056, STATUS, CHANGELOG, USER_GUIDE, and the QA record agree.
- No solver, domain, schema, container, report, or numerical-reference change.

### Cross-cutting test matrix

Add one shared helper for dialog layout assertions, for example
`assert_footer_visible(dialog, footer, size)`:

- resize and show;
- process events;
- assert the footer is visible and its mapped bottom is inside
  `dialog.rect()`;
- assert the footer is not a descendant of any `QScrollArea`;
- assert no `QScrollArea` has a horizontal scrollbar at the documented width;
- assert the body can scroll vertically instead of increasing the dialog
  minimum beyond the available height.

Reference sizes: **1100×820** (current family-optimizer request),
**1100×965** (reported screen), **1366×768** (smaller laptop reference), and
**1920×1080** (existing desktop reference). For the 1920×965 case, inject an
available geometry through the `ToolDialogFrame` test seam; do not rely on the
offscreen platform's default screen.

Family matrix requirement: all entries from `SUPPORTED_OPTIMIZER_TYPES` plus
each published Hexbeam band descriptor. Reuse the parameter builders in
`tests/unit/optimization/test_frequency_family_matrix.py` by extracting them to
a test helper; do not duplicate the constructors in a UI test. Use synthetic
`CandidateEvaluation`/`OptimizeAntennaResult` objects for the layout matrix so
the dense batch does not call the solver; keep real/fake solver runs for
behavior tests. The matrix must also assert that the dialog does not branch on
family names.

### Risks and mitigation

- **Nested scroll areas** (body plus table): bound table heights, keep tables
  internally scrollable, and use tabs so only one large table is visible at a
  time. Test wheel/keyboard focus behavior manually.
- **Tabs hide progress or Apply**: keep progress and the action footer outside
  the tabs; auto-switch on completion but never remove the footer.
- **A layout minimum still exceeds the screen**: the frame's body must be the
  only place that absorbs overflow; `ensure_on_screen()` only repositions, it
  does not replace the scroll contract.
- **Hidden columns hide useful data**: keep all values in the selection detail
  and CSV; never hide rank, score, R, X, or SWR.
- **Pareto semantics drift**: compute the front from explicit active metrics;
  unit-test empty, all-equal, single-metric, and multi-metric cases. Do not
  change scores or solver outputs.
- **Family-specific regressions**: use the supported-family matrix; Moxon notes,
  Hexbeam target band, boom/turning constraints, and locked variables must
  remain covered.
- **Translation/font growth**: use `WrapLongRows`, test EN/ES and Medium/Large,
  and keep the scroll fallback. Do not reduce font sizes to fit.
- **Accessibility**: new tabs, Advanced toggle, filter, detail panel, and Apply
  menu need EN/ES help, accessible names, and a reading-order tab chain.
- **Test-only false confidence**: populate results before asserting geometry;
  the empty dialog already fits. Include a negative test for a footer inside a
  scroll.

### Effort and order summary

- UX63: S–M (2–3 days), P1, immediate hotfix and frame.
- UX64: M (2–3 days), P1, Configuration tab and Advanced section.
- UX65: M–L (3–5 days), P1, Results/Diagnostics and Pareto policy.
- UX66: M–L (3–5 days), P2, element/length/synthesis.
- UX67: M–L (3–5 days), P2, remaining dialog audit and migration.
- UX68: S–M (1–2 days plus manual QA), P2, CI/docs closure.

Total: roughly **2–3 weeks** including the Windows iteration and manual QA.
Do not start with UX66/UX67 before UX63–UX65: without the frame and the
one-table policy, the later migrations repeat the same layout and duplication
defect.

**Likely files overall:** a new
`src/antennadesk/ui/widgets/tool_dialog.py`, a new
`src/antennadesk/ui/widgets/collapsible_section.py` only if needed,
`src/antennadesk/ui/dialogs/family_optimization_dialog.py`,
`element_optimization_dialog.py`, `optimization_dialog.py`,
`synthesis_dialog.py`, the remaining dialog modules in UX67,
`src/antennadesk/domain/optimization/pareto.py`,
`src/antennadesk/application/use_cases/optimize_antenna.py`,
`src/antennadesk/ui/i18n.py`, `tests/ui/test_tool_dialog_frame.py`,
`tests/ui/test_family_optimization_layout.py`,
`tests/ui/test_family_optimization_results.py`,
`tests/ui/test_family_optimization_dialog.py`,
`tests/ui/test_tool_dialog_layout.py`, existing optimizer/dialog tests,
`tests/unit/ui/test_i18n.py`, `tests/unit/optimization/test_summary.py`,
`.github/workflows/ci.yml`, `docs/ADR/0065-tool-dialog-layout.md`,
`docs/ADR/0056-antenna-dialog-layout.md`, `docs/STATUS.md`, `CHANGELOG.md`,
`docs/USER_GUIDE.md`, and a QA record under `docs/archive/qa/`.

## Smith chart zoom and navigation (UX69–UX72, planned 2026-12-09)

**Status:** **Done 2026-12-10** after the manual matrix. **Priority:** P2,
presentation-only;
independent of the active PF3 wave and the 1.2 site track. **Recommended
order:** UX69 → UX70 → UX71 → UX72. **Dependencies:** none in production;
UX70 depends on UX69, UX71 on UX69, and UX72 on UX69–UX71. **Decision:** no ADR
is required for the viewport because it is a local screen transform. If the
custom painter is replaced by pyqtgraph or `QGraphicsView`, stop and write an
ADR first.

**Motivation:** The Smith tab has no zoom or pan. Impedance and SWR are
pyqtgraph `PlotWidget`s with built-in view controls; the geometry view
implements wheel zoom, drag pan, and double-click reset
(`geometry_view.py:576-647`), and the 3D pattern view implements wheel zoom,
drag rotation, and reset (`radiation_pattern_3d_view.py:638-645`). The Smith
chart is a custom `QWidget` painted with `QPainter`; its projection is
centralized in `SmithChartView._to_screen()` (`smith_chart_view.py:453-458`),
and hover uses the same mapping (`:471-484`). A well-matched locus sits near the
center of the full chart, so the interesting cluster is small and hard to
inspect. The chart also exports a fixed 1200×900 canvas, but `_plot_rect()` uses
`self.rect()` (`:441-447`), so the exported chart is positioned from the widget
size rather than the export canvas. The zoom work should fix that pre-existing
layout defect because the export must follow the same view transform. The 2D
polar cut is a separate custom painter; do not expand this track to it.

**Goal:**

1. Add a viewport in the gamma plane to `SmithChartView`: a zoom factor and a
   view center. The projection remains presentation-only; no electromagnetic
   calculation moves into the widget.
2. Make wheel zoom cursor-anchored, add drag pan, and provide a double-click
   reset. Keep the existing hover, selected marker, preview overlays, and
   reference-plane behavior.
3. Keep the grid, labels, locus, and hover readable at zoom. Clip drawing to
   the plot rect so no line or label spills over the title, legend, or summary.
4. Export the current view with the same transform and a correct 1200×900
   layout; suppress transient hover decorations.
5. Document the interaction and add bilingual help and tests. No solver,
   domain, schema, container, report-format, or numerical-reference change; no
   new dependency.

**Out of scope:** zoom for the 2D polar cut, zoom persistence in the project
JSON or schema, a migration to pyqtgraph or `QGraphicsView`, zoom-to-fit or
automatic marker following, pinch gestures beyond the normal wheel path, and
complex reference impedance. These need separate decisions or are already
excluded by the existing Smith contract.

**View contract:**

- **State:** `zoom` in `[1.0, 16.0]` initially and `view_center` as a complex
  gamma-plane point; default `1.0` and `0j`. Zoom below 1× is not allowed
  because the full chart is the maximum extent. The viewport half-span is
  `1 / zoom`.
- **Mapping:** with `scale = radius * zoom`,
  `screen_x = plot_center.x + (gamma.real - view_center.real) * scale` and
  `screen_y = plot_center.y - (gamma.imag - view_center.imag) * scale`.
  At `zoom=1` and `view_center=0j` this must reproduce the current output.
- **Inverse:** use the same mapping for hover and pointer-anchored zoom. The
  hit-testing radius stays 16 screen pixels.
- **Clamp:** keep the viewport inside the unit square:
  `half = 1 / zoom`; `view_center.real` and `.imag` stay in
  `[-1 + half, 1 - half]`. At `zoom=1` this forces the center to zero.
- **Zoom interaction:** wheel up multiplies zoom by `1.25` per notch and wheel
  down divides it, keeping the gamma point under the pointer fixed. Ignore
  events outside the plot rect or when there is no data. `pixelDelta` handling
  is optional; document if only `angleDelta` is supported.
- **Pan:** left drag moves the view; the chart follows the cursor. Do not run
  hover search while dragging. Use the closed-hand cursor during the drag and
  restore the default cursor on release or leave.
- **Reset:** double-click left and `reset_view()` restore `zoom=1` and
  `view_center=0j`. `clear()` resets the view; `set_data()` preserves it so
  plane, measurement, preview, and marker changes do not jump the view. A new
  result identity resets it in `ResultsView.set_result()`.
- **Persistence:** zoom is a view state only. Do not save it in the project
  JSON or schema, and do not make reports depend on it.
- **Export:** export the current view; reset is available before export if the
  user wants the full chart. `save_image()` must use the destination rect for
  `_plot_rect()` and must not draw the hover tooltip.
- **Rendering:** clip grid, loci, selected marker, and target marker to the
  plot rect. Draw title, legend, summary, and hover after restoring the clip.
  Transform the outer unit circle and the real axis; do not scale fonts or
  line widths.
- **Grid and decimation:** the first slice may keep the current fixed grid and
  a 16× ceiling. UX70 adds viewport label culling, denser minor grid values at
  higher zoom, and visible-subset decimation. Raise the ceiling to 32× only
  after the grid remains readable.

### UX69 — Viewport, wheel zoom, pan, and reset (P2, M)

**Status:** implemented 2026-12-10. **Depends on:** none. **Effort:** M (2–4 days).

**Scope:**

1. Add `_zoom`, `_view_center`, and drag state to `SmithChartView`; add
   `reset_view()` and a validated `set_zoom()` for tests and future controls.
   `_to_screen()` reads the viewport; add an inverse helper for pointer and
   hover mapping.
2. Implement `wheelEvent()` with cursor-anchored zoom and clamping. Ignore
   wheel events outside the plot rect or when `_simulated` is empty. Accept the
   event only when the view changed.
3. Implement `mousePressEvent()`, `mouseMoveEvent()`, `mouseReleaseEvent()`,
   and `mouseDoubleClickEvent()` for left-button pan, double-click reset, and
   cursor changes. Keep `mouseMoveEvent()`'s hover behavior when not dragging.
4. Clip chart content to the plot rect. Transform the outer unit circle; cull
   the target and selected markers when their screen point is outside the
   plot rect. Keep the hover box outside the clip.
5. Change `_plot_rect()` to accept the destination `QRectF`; use it from
   `_paint()` and `save_image()`. Add a flag to suppress hover during export.
6. Make `_nearest()` use the inverse transform and ignore points outside the
   plot rect. Keep the full series for hit testing even if drawing is
   decimated.
7. Reset the view in `clear()`; preserve it in `set_data()`. Do not change
   `domain/design/smith_chart.py`.

**Tests:**

- At 1× and center 0, the projection of `0`, `+1`, and `-1` matches the
  current formula; the rendered widget still grabs a non-null pixmap.
- Wheel zoom keeps the gamma point under the pointer fixed (round-trip through
  the inverse) and clamps at 1× and 16×.
- Left drag changes `_view_center` by the expected gamma delta; the clamp
  keeps the viewport inside the unit square.
- Double-click and `clear()` reset zoom/center; `set_data()` with a new plane
  or measurement preserves them.
- After zoom and pan, moving the mouse over a known visible point sets
  `_hover` to that point; a point outside the viewport is not hoverable.
- `_plot_rect(QRectF(0, 0, 1200, 900))` is square, centered, and inside the
  canvas; `save_image()` uses it and produces a 1200×900 PNG and an SVG with a
  1200×900 viewBox with non-empty content.
- A zoomed render is clipped: a pixel just outside the plot rect, away from
  the title/legend/summary, equals the background color.
- Render smoke test: `grab()` at 2× and 16× is non-null and does not raise
  with an empty, dense, or high-SWR locus.

**Acceptance:**

- Wheel zoom, drag pan, and double-click reset work with data and are no-ops
  without data.
- At 1× the on-screen chart is visually unchanged from the current
  implementation; the export layout is corrected as specified.
- No grid line, locus, label, or marker is painted over the title, legend,
  summary, or outside the plot rect.
- Hover and selected-marker readouts remain accurate at every zoom and pan.
- PNG/SVG export is centered on the 1200×900 canvas and matches the current
  view.
- No solver, domain, schema, container, report, or numerical-reference change.

**Likely files:** `src/antennadesk/ui/widgets/smith_chart_view.py`,
`tests/ui/test_smith_chart_view.py`.

### UX70 — Zoom-aware grid, labels, and visible decimation (P2, M)

**Status:** implemented 2026-12-10. **Depends on:** UX69. **Effort:** M (2–3 days).

**Scope:**

1. Cull grid labels whose anchor is outside the plot rect (with a small
   margin). Keep the standard major values labeled; do not clip label text at
   the plot edge.
2. Add minor resistance/reactance grid lines at zoom thresholds without
   adding labels to every line. The values must remain presentation constants;
   no domain API or electromagnetic calculation is added.
3. Increase arc sampling with zoom, capped to a fixed maximum, or draw the
   constant-resistance and constant-reactance geometry analytically. Avoid
   visible polygonal arcs at high zoom.
4. Filter the drawn locus to visible points before `_decimated()` so a dense
   sweep keeps detail in the zoomed region. Keep the full series for hover and
   CSV.
5. Decide the final maximum zoom. Use 16× if the current grid is the limit;
   enable 32× only when the minor grid and labels remain readable and the
   render cost is acceptable.
6. Add a small pure helper for grid values and visible-point selection so the
   thresholds and limits are unit-testable.

**Tests:**

- Grid helper tests: standard values at 1×, minor values at 2×/4×/8×, no
  duplicate values, and deterministic ordering.
- Visible-point tests: points outside the viewport are excluded, the limit is
  respected, and a dense visible subset keeps the first/last visible points.
- Label culling test: a label anchor outside the plot rect is omitted; an
  anchor inside is kept.
- Render smoke tests at 2×, 8×, and the chosen maximum with a dense sweep and
  with a high-SWR locus; no exception and non-null pixmap.
- Hover still resolves against the full series after visible decimation.
- Existing Smith and results-view tests remain green.

**Acceptance:**

- At 2×, 8×, and the maximum, the grid remains readable and labels do not
  overlap the title, legend, or summary.
- A dense sweep zoomed into a small region shows detail instead of the global
  decimation pattern.
- The zoom ceiling and grid policy are documented in the task closure.
- No domain, solver, schema, report, or numerical-reference change.

**Likely files:** `src/antennadesk/ui/widgets/smith_chart_view.py`,
`tests/ui/test_smith_chart_view.py`.

### UX71 — ResultsView integration, export, and help (P2, S–M)

**Status:** implemented 2026-12-10. **Depends on:** UX69. **Effort:** S–M (1–2 days).

**Scope:**

1. Reset the Smith view in `ResultsView.set_result()` when the
   `SimulationResult` identity changes; preserve it across reference-plane,
   measurement, marker-frequency, and preview changes.
2. Add a **Reset view** action/button next to the Smith controls or exports.
   If the control row cannot fit a text button at 1100×820, use a compact tool
   button; reset must not be mouse-only. Add `smith.reset_view` and
   `help.smith.reset_view` in English and Spanish, add the help key to
   `HELP_MANIFEST`, and apply it with `apply_help()`. Add it to
   `_set_smith_controls_enabled()` so it follows the Smith data state and is
   disabled or hidden when there is no data.
3. Update `help.chart.smith` to mention wheel zoom, drag pan, and double-click
   reset. If a visible footer hint is added, translate it; keep the help text
   under the 240-character manifest limit and use **ROE** in Spanish.
4. Add a keyboard path that does not steal keys from the combo boxes: make
   the chart focusable and support `+`, `-`, and `0` (or `Escape`), or provide
   a focusable reset action. Document the shortcuts in help.
5. Confirm the export contract in `docs/SMITH_CHART.md`: current view, correct
   destination rect, no hover decorations. Do not add a second export mode
   unless the user asks for a full-chart reference export.

**Tests:**

- New result resets zoom; plane/measurement/preview changes preserve it.
- Reset button/action restores `zoom=1` and `view_center=0j`; it is disabled or
  hidden without data.
- `help.chart.smith` and any new help keys are bilingual, non-empty, and
  within the manifest limit; `apply_help()` sets tooltip, What's This, and
  accessible description.
- The Smith controls fit at 1100×820 and 1366×768 in English and Spanish with
  no horizontal scrollbar; the export row remains reachable.
- Keyboard/button test resets the view without stealing keys from the Smith
  combo boxes; a tab-order check confirms the reset control is reachable.
- Existing results-view Smith tests and export tests remain green.

**Acceptance:**

- Changing the result resets the view; changing the plane or overlays does not.
- The interaction is discoverable through help and has at least one
  keyboard-accessible reset path.
- The export behavior is documented and matches the rendered view.
- No layout regression at the documented minimum sizes.
- No solver, domain, schema, container, report, or numerical-reference change.

**Likely files:** `src/antennadesk/ui/widgets/results_view.py`,
`src/antennadesk/ui/i18n.py`, `tests/ui/test_results_view.py`,
`tests/unit/ui/test_i18n.py`, `docs/SMITH_CHART.md`.

### UX72 — QA, documentation, and track closure (P2, S)

**Status:** **Done 2026-12-10**; manual matrix passed and recorded in
[`QA_PASS_2026-12-10_ux69_72.md`](archive/qa/QA_PASS_2026-12-10_ux69_72.md).
**Depends on:** UX69–UX71. **Effort:** S (1 day plus manual QA).

**Scope:**

1. Run the manual matrix: light/dark, English/Spanish, 125 %/150 % scaling,
   1100×820, 1366×768, and 1920×1080; empty, matched, high-SWR, and dense
   sweeps; wheel and touchpad; pan to each clamp edge; double-click and button
   reset; hover near edges; PNG/SVG export at 1× and at the maximum zoom.
2. Run the full gate: `uv run ruff check .`, `uv run ruff format --check .`,
   `uv run mypy`, `uv run mypy --config-file mypy_ui.ini`, and the full
   `uv run pytest` with the real solver environment. No skips or xfails.
3. Update `docs/SMITH_CHART.md` (interaction, zoom range, export, limitations),
   `docs/USER_GUIDE.md` (Smith controls and shortcuts), `CHANGELOG.md`, and
   `docs/STATUS.md` only if the release notes need the presentation change.
4. Record the manual QA pass under `docs/archive/qa/` following the existing
   convention, and mark UX69–UX72 done in this backlog with the final zoom
   ceiling and grid policy.
5. If a defect appears, fix it in the owning slice and keep the track open;
   do not close with a known visual or export regression.

**Tests:**

- Full suite and both mypy passes.
- Help-manifest and i18n parity tests.
- QA record covers the manual matrix above.
- A final regression check confirms the 1× view, hover, selected marker,
  preview overlays, and CSV export are unchanged.

**Acceptance:**

- The full gate is green and the manual QA record is linked.
- Documentation and help describe the actual zoom range, reset behavior, and
  export semantics.
- No solver, domain, schema, container, report, or numerical-reference change.
- The backlog rows and status agree.

**Risks and mitigation:**

- **Sparse grid at high zoom:** keep the initial 16× ceiling; add minor grid
  values in UX70 and evaluate 32× only with evidence.
- **Label clutter and clipping:** cull by anchor, keep major labels, and add
  minor lines without labels.
- **Decimation hides detail:** decimate the visible subset, not the global
  series; keep hover and CSV on the full series.
- **Export mismatch:** parameterize `_plot_rect()` and test the 1200×900
  destination; suppress hover in export.
- **Pointer anchor drift:** round-trip the gamma coordinate through the inverse
  transform in tests.
- **View lost after a new result:** reset in `ResultsView.set_result()`; keep
  the view across preview/plane/measurement changes.
- **Touchpad differences:** handle `pixelDelta` or document wheel-only input;
  manual QA includes a touchpad.
- **Accessibility:** provide help, a reset action or keyboard path, and do not
  rely on the mouse alone.
- **Scope creep:** do not migrate to pyqtgraph or `QGraphicsView` for this
  feature; if that becomes necessary, write an ADR first.

**Effort and order summary:**

- UX69: M (2–4 days), P2, viewport and interaction core.
- UX70: M (2–3 days), P2, grid/labels/visible decimation.
- UX71: S–M (1–2 days), P2, ResultsView, export, help.
- UX72: S (1 day plus manual QA), P2, QA and closure.

Total: roughly **1–1.5 weeks** including manual QA. UX69 is the only
user-visible slice that must land first; UX70–UX72 can be reviewed separately
but the track should not close before all are done.

**Likely files overall:** `src/antennadesk/ui/widgets/smith_chart_view.py`,
`src/antennadesk/ui/widgets/results_view.py`,
`src/antennadesk/ui/i18n.py`, `tests/ui/test_smith_chart_view.py`,
`tests/ui/test_results_view.py`, `tests/unit/ui/test_i18n.py`,
`docs/SMITH_CHART.md`, `docs/USER_GUIDE.md`, `CHANGELOG.md`,
`docs/STATUS.md` only if release-relevant, and a QA record under
`docs/archive/qa/`.

## UX73 — Linux desktop identity and taskbar icon (planned 2026-12-09)

**Status:** **Done 2026-12-09** after the Wayland/X11/AppImage manual matrix.
**Priority:** P2 desktop polish;
independent of PF3, UX69–UX72, and the solver tracks in code; the queue
position is a sequencing choice, not a dependency. It is P2 rather than P1
because it blocks no simulation or project workflow, and P2 rather than P3
because it affects every Linux package and the code change is one line.
**Recommended order:** UX73a → UX73b → UX73c. Queued after the PF3 closure,
ahead of UX69–UX72, and landed in 0.19.0 as its own coherent change set.
**Effort:** S–M (0.5–1.5 days including package rebuild and manual
Wayland/X11 QA). **Dependencies:** none in production; a package rebuild is
required to validate the installed `.deb` and AppImage. At analysis time the
installed `.deb` was 0.13.0 while the repository was 0.18.0, so a source-only
edit does not change the installed binary. **Decision:** no ADR; this is a
platform identity fix, not an architecture change. Record the contract in
`docs/RELEASE.md` and the release notes.

**Motivation (measured 2026-12-09 on Ubuntu 24.04, GNOME 46, Wayland, Qt
6.11.3):** The application icon and desktop entry are already installed:
`/usr/share/applications/antennadesk.desktop`, the scalable SVG and 256×256 PNG
under `/usr/share/icons/hicolor`, a valid `Icon=antennadesk`, and a passing
`desktop-file-validate`. GTK resolves the icon at 16–512 px, so this is not a
missing icon or a stale cache. The window nevertheless shows GNOME's generic
`application-x-executable` gear because the compositor cannot associate it with
the desktop entry:

- The frozen `/usr/bin/antennadesk` announces
  `xdg_toplevel.set_app_id("AntennaDesk")`.
- A source run (`python -m antennadesk` or `.venv/bin/antennadesk`) announces
  `set_app_id("python3")`.
- The installed desktop ID is `antennadesk.desktop` (lowercase).
- `Gio.DesktopAppInfo.new("AntennaDesk.desktop")` returns NULL;
  `antennadesk.desktop` resolves.
- Wayland ignores `QGuiApplication.setWindowIcon()` and `StartupWMClass` for
  dock/taskbar identity; the `app_id` is the key.

On X11/XWayland the window has `WM_CLASS "antennadesk", "AntennaDesk"`,
`StartupWMClass=AntennaDesk` matches, and `_NET_WM_ICON` is present. However,
Qt publishes `_GTK_APPLICATION_ID` and `_KDE_NET_WM_DESKTOP_FILE` as
`"AntennaDesk"` for the frozen app and `"python3"` for source runs, so some
shells can still mis-group it. Setting the desktop file name also fixes those
two properties.

**Goal:** Make the Qt application identity, the desktop ID, the icon name, and
the X11 startup class agree, so the icon is correct in the GNOME/KDE dock, the
X11 taskbar, the app switcher, and the app grid, for both packaged and source
runs, without changing settings paths, project data, solver behavior, reports,
or numerical values.

**Identity contract:**

- Canonical desktop ID: `antennadesk` (the stem of `antennadesk.desktop`).
- Canonical icon name: `antennadesk` (`Icon=antennadesk`).
- `QGuiApplication.setDesktopFileName("antennadesk")` must be called after
  `QApplication(sys.argv)` and before the first window is created.
- Do not pass the `.desktop` suffix; Qt 6.11 strips it and emits a warning.
- Keep `QApplication.setApplicationName("AntennaDesk")`; it drives QSettings
  and QStandardPaths, and changing it would migrate user data without fixing
  the `app_id`.
- Keep `QApplication.setWindowIcon(...)` for X11/Windows.
- Keep `StartupWMClass=AntennaDesk` in the desktop entry; it matches the actual
  X11 `WM_CLASS` class and remains the fallback if a shell ignores the
  `_GTK_APPLICATION_ID`/`_KDE_NET_WM_DESKTOP_FILE` properties.

**Slices and order:**

1. **UX73a — Qt desktop identity (S).** Add a single `DESKTOP_FILE_NAME =
   "antennadesk"` constant (or equivalent) and call
   `app.setDesktopFileName(DESKTOP_FILE_NAME)` in
   `src/antennadesk/ui/app.py` before `MainWindow(...)`. Extract a small
   `_configure_application(app)` helper only if needed to make the identity
   unit-testable; do not otherwise refactor `main()`. Add a test that the
   configured `QGuiApplication.desktopFileName()` is `antennadesk` and that the
   constant equals the stem of `packaging/antennadesk.desktop`.
   **Implemented 2026-12-09.**
2. **UX73b — Packaging consistency and icon coverage (S).** Confirm the `.deb`
   installs `antennadesk.desktop` plus the SVG and 256×256 PNG; confirm the
   AppImage root contains `antennadesk.desktop`, `antennadesk.svg`, and a
   matching icon. Add `antennadesk.png` (256×256) and `.DirIcon` to the AppImage
   AppDir if appimagetool/AppImageLauncher does not already produce them, and
   install the 256×256 PNG under `usr/share/icons/hicolor/256x256/apps/`.
   Optionally add 16/24/32/48/64/128 PNGs generated from the SVG for shells
   that do not render SVG; do not add a runtime dependency or a new icon
   design. Add `StartupNotify=true` to the desktop entry only if the launch
   association is verified to improve; it is not a substitute for the
   `app_id`. **Implemented 2026-12-09**; the optional extra PNG sizes and
   `StartupNotify` were not added.
3. **UX73c — QA, docs, and closure (S).** Run the manual matrix below, record
   the results under `docs/archive/qa/`, update `CHANGELOG.md`, `docs/STATUS.md`
   if release-relevant, and `docs/RELEASE.md` with the desktop identity
   contract. Mark UX73 done in this backlog. No ADR is required; if the work
   grows into a new packaging identity contract or a macOS/Windows launcher
   change, stop and write an ADR. **Implemented 2026-12-09; manual matrix
   passed, see [`QA_PASS_2026-12-09_ux73.md`](archive/qa/QA_PASS_2026-12-09_ux73.md).**

**Tests:**

Automated:

- `tests/ui/test_app_resources.py` (or a focused new test module):
  - `QGuiApplication.desktopFileName() == "antennadesk"` after the application
    configuration helper runs.
  - The constant, desktop file stem, and icon name are all `antennadesk`; the
    `.desktop` file contains `Exec=antennadesk`, `Icon=antennadesk`, and
    `StartupWMClass=AntennaDesk`.
  - `QIcon` loads the SVG, 256×256 PNG, and ICO resources without null icons.
  - The packaging inputs exist: `packaging/antennadesk.desktop`,
    `packaging/antennadesk.png`, `packaging/antennadesk.ico`, the SVG resource,
    and both Linux build scripts.
- Packaging consistency:
  - `build_deb.sh` installs the same `.desktop` and both icons under the
    expected hicolor paths.
  - `build_appimage.sh` emits a root `antennadesk.desktop` with the same
    `Icon=antennadesk`, a root icon, and an `AppRun` that launches the bundle.
  - `desktop-file-validate packaging/antennadesk.desktop` is part of the
    packaging smoke test or a documented manual check if the tool is not
    available in CI.
- No solver, domain, schema, container, report, or numerical-reference test is
  needed; the full gate still runs.
- If `_configure_application()` is extracted, keep its test isolated from the
  event loop and restore `QGuiApplication.desktopFileName()` to its previous
  value after the test to avoid cross-test contamination.

Manual:

- Ubuntu 24.04 GNOME 46 Wayland: launch the rebuilt `.deb` from a terminal and
  from the app grid; confirm the dock, app switcher, and app grid show the
  AntennaDesk icon, not the gear; right-click → Pin to Dash and relaunch.
- `WAYLAND_DEBUG=client antennadesk 2>&1 | grep set_app_id` reports
  `set_app_id("antennadesk")`.
- X11/XWayland: launch with `QT_QPA_PLATFORM=xcb`; `xprop` shows
  `_GTK_APPLICATION_ID = "antennadesk"`,
  `_KDE_NET_WM_DESKTOP_FILE = "antennadesk"`, unchanged
  `WM_CLASS = "antennadesk", "AntennaDesk"`, and `_NET_WM_ICON`.
- KDE Plasma Wayland if available: task manager icon and grouping.
- AppImage: integrate with AppImageLauncher (or install the desktop entry),
  launch, and confirm the icon; document that a non-integrated AppImage has no
  system desktop entry and can still show the generic icon.
- Debian package: rebuild, install, confirm `update-desktop-database` and
  `gtk-update-icon-cache` ran, and that
  `Gio.DesktopAppInfo.new("antennadesk.desktop")` resolves.
- Windows: no code change expected; smoke-test the installed `.exe` icon to
  confirm no regression. macOS is out of scope because there is no package.
- Run the full gate: `uv run ruff check .`, `uv run ruff format --check .`,
  `uv run mypy`, `uv run mypy --config-file mypy_ui.ini`, and the full
  `NEC2C=... uv run pytest`. No skips or xfails.

**Acceptance:**

- On Ubuntu 24.04 Wayland, the rebuilt `.deb` and a source run both announce
  `app_id = "antennadesk"` and show the icon in the dock/taskbar; Pin to Dash
  works.
- On X11/XWayland, the Qt desktop-file properties and `StartupWMClass` agree,
  and the icon is shown.
- The desktop ID, Qt desktop file name, icon name, and package paths are
  consistent and guarded by tests.
- No change to `setApplicationName("AntennaDesk")`, QSettings/QStandardPaths,
  schema, solver, reports, or numerical values; no new dependency.
- The AppImage integration limitation is documented, not hidden.
- No UI string or help-manifest change is expected; the desktop entry strings
  are packaging metadata. If a new user-visible string is added, EN/ES help and
  the help-coverage manifest are required.
- The full gate is green and the QA record is linked.

**Risks and mitigation:**

- **Renaming the app to lowercase:** would move QSettings/QStandardPaths and
  still not fix the `app_id`; keep `AntennaDesk` and set only the desktop file
  name.
- **Passing `antennadesk.desktop`:** Qt warns and strips the suffix; use the
  base name.
- **Case-sensitive desktop IDs:** keep the ID and icon lowercase; test the
  exact match.
- **AppImage without integration:** no desktop entry is installed; document the
  AppImageLauncher requirement and do not claim the fix covers unintegrated
  AppImages.
- **X11 regression:** `setDesktopFileName` did not change `WM_CLASS` on Qt
  6.11.3; re-check after a Qt update and keep `StartupWMClass` as fallback.
- **Scope creep:** do not redesign the icon, add macOS packaging, add Windows
  AppUserModelID work, or migrate the app identity to a new framework in this
  item.

**Effort and order summary:**

- UX73a: S (0.5 day), code and unit test.
- UX73b: S (0.5 day), packaging consistency and tests.
- UX73c: S (0.5 day plus manual QA), docs and closure.
- Total: S–M (0.5–1.5 days). Queue after PF3d and ahead of UX69–UX72; land
  before the next tagged release. It is independent of the solver tracks.

**Likely files:** `src/antennadesk/ui/app.py`,
`tests/ui/test_app_resources.py`, `packaging/antennadesk.desktop`,
`packaging/build_deb.sh`, `packaging/build_appimage.sh`,
`packaging/antennadesk.png` (and optional derived PNG sizes), `CHANGELOG.md`,
`docs/RELEASE.md`, `docs/STATUS.md` only if release-relevant, and a QA record
under `docs/archive/qa/`.

## Contextual help and tooltip coverage (UX74–UX80, planned 2026-12-11)

**Status:** done 2026-12-11; automated gate green and manual visual matrix
passed. **Priority:** closed. **Dependencies:** UX80 depends on UX74–UX79.
**Decision:** no ADR; this is presentation-only and follows
[`UI_HELP_STYLE.md`](UI_HELP_STYLE.md). Do not add numerical claims: reuse the
definitions already recorded in [`RESULT_METRICS.md`](RESULT_METRICS.md),
ADR-0015, and ADR-0060.

**Motivation:** A 2026-12-11 audit instantiated the main window, all antenna
generator forms, the Results view, and every dialog that can be built without
external result data in the offscreen platform, then checked the help resolver
statically. The system is well designed, but coverage is uneven and three calls
fail silently:

- `results_view.py:1516-1518` pass `help.pattern.cp_overlay` and
  `help.chart.axial_ratio` to `apply_help()`. `help.py:37-48` expects the key
  without the `help.` prefix, so the checkbox “CP gain” and both axial-ratio
  charts have empty tooltip, What’s This, and accessible description. The text
  already exists in `i18n.py:2491` and `i18n.py:2382`.
- `main_window.py:2295-2302` assigns `estimate_hint = ""` when the estimator is
  supported and then calls `setToolTip("")`; “Estimate Dimensions…” loses its
  help when enabled. The existing test only covers the disabled case
  (`tests/ui/test_main_window_design_from_frequency.py:386`).
- The Simulation sweep (`main_window.py:1146-1172`) and custom-pattern
  (`main_window.py:1180-1211`) controls have no help even though
  `help.field.sweep_start`, `sweep_stop`, and `sweep_points` already exist.
- Measurements selector, metric, Edit, and Delete (`results_view.py:510-535`)
  have no help; Sessions, Compare, and Tune do (`results_view.py:1479-1481`).
- The Pattern “Metric” tooltip is generic and does not explain power gain,
  directivity, and realized gain (`i18n.py:2539`). The decision-metrics table
  has one group tooltip but no per-row definitions (`results_view.py:3296-3344`).
- 24 generator forms have about 65 field labels without help, including core
  fields such as `yagi.driven`, `hexbeam.feed_gap`, `t2fd.spacing`,
  `trap_yagi.reflector_scale`, and `magnetic_loop.sides`. In `EndFedForm` and
  `VerticalForm`, nested loading-coil and top-hat labels have help while their
  controls do not because the nested `QFormLayout`s are not passed to
  `bind_form()` (`endfed_form.py:208-236`, `728`; `vertical_form.py:221-237`,
  `267-276`, `305`).
- G5RV, ZS6BKW, Zepp, and Doublet have no field help at all (53 form rows), and
  some `help.g5rv.*`/`help.zepp.*` entries are written but never wired.
  `DesignFromFrequencyDialog` has 16 dynamic rows and no field help;
  `ElementOptimizationDialog` has 13 rows and only one tooltip.
- Tests are spot checks. `HELP_MANIFEST` in `tests/unit/ui/test_i18n.py:123`
  verifies selected translations, not that a widget received help.

**Goal:** Give every non-obvious user-visible control a bilingual tooltip,
What’s This text, and accessible description; make label and control help agree;
and add a runtime guard so the same gaps cannot return. The work is
presentation-only and changes no solver, domain model, project schema,
container, report, or numerical reference.

**Out of scope:** a new help browser or user guide, redesigning labels, adding
help to obvious OK/Cancel/Close controls, tooltips for pure status/summary
labels, automated screenshot comparison of tooltips, and any domain or solver
change. Do not expand this into the family-surface or optimizer tracks.

**Coverage contract:**

1. Help keys follow the existing resolution order: explicit key, family
   override `help.<family>.<key>`, shared `help.<key>`, then `<key>_hint`.
   Reuse a shared `help.field.*` key when the semantics match; add a family key
   only when the meaning or assumption differs.
2. `help_text()` must accept both `"pattern.cp_overlay"` and the accidental
   `"help.pattern.cp_overlay"` by stripping one leading `help.`. Update the
   three call sites to the canonical form anyway, and test both spellings.
3. Apply help through `apply_help()`, `apply_row_help()`, or `FormLabels`.
   Labels and their paired controls must carry identical help. A disabled
   control keeps its help.
4. Every new help entry is English and Spanish, has no raw key, and stays under
   240 characters. Add the user-visible ones to `HELP_MANIFEST`.
5. For technical combo choices, add per-item tooltips with
   `Qt.ItemDataRole.ToolTipRole` or update the control tooltip when the
   selection changes. Do not rely on one generic sentence for three metrics.
6. The audit allowlist is explicit: only OK/Cancel/Close, pure status labels,
   and fields demonstrated to be self-evident may be exempt. Every exemption
   names the widget and the reason in the coverage test.
7. Metric definitions must reuse `RESULT_METRICS.md`, ADR-0015, and ADR-0060.
   Do not invent reference values or stronger accuracy claims.

### UX74 — Help resolver hardening and known broken tooltips (P0, S)

**Status:** done 2026-12-11.
**Depends on:** none. **Effort:** S (0.5–1 day). **Scope:**

1. Normalize one leading `help.` in `help_text()`/`apply_help()` so a full key
   resolves exactly like the canonical key. Keep `explicit_key` precedence and
   the existing `_hint` fallback. Add a unit test that both spellings return
   the same text and that a truly missing key still returns `None`.
2. Change `results_view.py:1516-1518` to `pattern.cp_overlay` and
   `chart.axial_ratio`. Add both keys to `HELP_MANIFEST`.
3. Rewrite `help.pattern.cp_overlay` to define CP gain, not only the overlay:
   the gain available to a same-sense circularly polarized wave, derived from
   total gain and axial ratio, with 0 dB axial ratio meaning no CP mismatch
   penalty. Rewrite `help.chart.axial_ratio` to state that 0 dB is circular and
   higher values are more linear. Keep both entries under 240 characters and
   translate them.
4. Fix the Estimate Dimensions action and button so the enabled state carries
   help (add `help.action.design_from_frequency`) and the disabled state shows
   the base help plus `design_from_frequency.unsupported` or the more specific
   reason. Do not leave an empty tooltip.
5. Add regression tests: CP overlay and both AR charts have non-empty
   tooltip/What’s This/accessible description; Estimate Dimensions is non-empty
   when enabled and contains the reason when disabled; both languages.

**Acceptance:** no empty help on these five controls; both key spellings work;
no raw keys; no layout, solver, schema, report, or numerical change.

**Result (2026-12-11):** `help_text()` now normalizes one leading `help.` before
building the family/shared/`_hint` candidates, so full and canonical keys
resolve identically. `PatternTab` passes `pattern.cp_overlay` and
`chart.axial_ratio` to `apply_help`; both keys are in `HELP_MANIFEST`. The CP
overlay and axial-ratio texts now define the metrics in EN/ES. Estimate
Dimensions sets `help.action.design_from_frequency` on the action and button in
both enabled and disabled states, appending the unsupported reason when
applicable, with tooltip/What's This/accessible description kept in sync.
Added resolver, CP/AR, and Estimate Dimensions regression tests. Targeted
help/i18n tests: 39 passed. Full gate: 5,704 passed, 1 skipped in 670.91 s. No
layout, solver, schema, report, or numerical change.

### UX75 — Simulation, pattern settings, and geometry help (P1, S–M)

**Status:** done 2026-12-11.
**Depends on:** UX74. **Effort:** S–M (1–2 days). **Scope:**

1. Add and apply `help.sweep.mode`, then apply the existing
   `help.field.sweep_start`, `sweep_stop`, and `sweep_points` to the mode combo,
   three spin boxes, and their labels in `main_window.py:1146-1172`.
   `sweep.hint` remains the visible inline explanation; the tooltips explain
   each field.
2. Add and apply `help.custom.pattern_resolution` and
   `help.custom.pattern_frequencies` to the two custom-pattern combos and
   labels (`main_window.py:1180-1211`). Explain angular step, runtime/file-size
   trade-off, and that Auto follows the template or bands.
3. Add and apply `help.geometry.view` and `help.geometry.vertical_scale` to the
   view and height combos (`main_window.py:1436-1444`). Expand the zoom help so
   it explains both the selected factor and the wheel/drag/double-click
   interaction; keep `geometry.zoom_hint` as the fallback.
4. Add `help.variant.label` and apply it to the toolbar variant combo and label;
   apply the existing `help.field.project_name` to the project name field.
   Optionally add `help.status.message` as the status-label tooltip while
   preserving its What’s This/accessible text.
5. Apply help to both the label and the control. Use `apply_row_help()` for the
   `QFormLayout` rows rather than hard-coded indices where possible.

**Acceptance:** all Simulation and Geometry controls listed above have EN/ES
help; disabled controls retain it; no layout or behavior change. **Tests:**
extend `tests/ui/test_help.py` and add focused assertions for the sweep, custom
pattern, geometry, and toolbar controls; switch to Spanish and assert the text
changes or remains non-empty.

**Result (2026-12-11):** Added `help.sweep.mode`,
`help.custom.pattern_resolution`, `help.custom.pattern_frequencies`,
`help.geometry.view`, `help.geometry.vertical_scale`, `help.geometry.zoom`, and
`help.variant.label` in EN/ES, and added the new keys to `HELP_MANIFEST`.
Sweep and custom-pattern rows now use `apply_form_help()` with named labels;
geometry, toolbar, and status widgets use `apply_help()`. The zoom help
supersedes the short hint while keeping `geometry.zoom_hint` as the fallback.
Disabled sweep controls retain their help. Added a focused main-window test
covering labels, controls, disabled state, and Spanish. Targeted
help/i18n/main-window tests: 170 passed. Full gate: 5,705 passed, 1 skipped in
585.90 s. No layout, solver, schema, report, or numerical change.

### UX76 — Results Pattern, Measurements, and metric definitions (P1, M)

**Status:** done 2026-12-11.
**Depends on:** UX74. **Effort:** M (1–2 days). **Scope:**

1. Replace the generic `help.pattern.metric` with per-choice help for
   `help.pattern.metric.power`, `help.pattern.metric.directivity`, and
   `help.pattern.metric.realized`, or update one tooltip dynamically when the
   combo changes. Define power gain relative to accepted power, directivity with
   structure losses removed, and realized gain including feed-chain and
   mismatch losses. Reuse ADR-0015 and `RESULT_METRICS.md`.
2. Add `help.measurement.select`, `help.measurement.metric`,
   `help.measurement.edit`, and `help.measurement.delete`; apply them to the
   selector, metric combo, Edit, Delete, and their labels in
   `results_view.py:510-535`.
3. Add per-row decision-metric help keys under `help.results.metric.*` and set
   each `QTableWidgetItem` tooltip in `results_view.py:3296-3344`: bandwidth,
   HPBW azimuth, HPBW elevation, front-to-back, sidelobe, takeoff, efficiency,
   directivity, realized gain, axial ratio, polarization sense, CP gain, XPD,
   and pattern resolution. At minimum explain CP gain, axial ratio, XPD,
   directivity vs realized gain, efficiency, and takeoff.
4. Apply help to the Pattern, Smith, Currents, and Measurements labels that
   currently rely on the control tooltip alone. Keep the existing table-header
   help.
5. Keep the group-level `help.results.decision_metrics` as the summary and use
   the per-row text for definitions.

**Acceptance:** every Pattern control and every Measurements control has
EN/ES help; the three pattern metrics are distinguishable; the decision table
explains each row; no numerical or reporting change. **Tests:**
`tests/ui/test_results_view.py`, `test_pattern_overlay.py`,
`test_pattern_scale.py`, and a new `test_results_help.py`; assert label and
control agree, per-item metric help, per-row table tooltips, and Spanish.

**Result (2026-12-11):** Added per-choice `help.pattern.metric.power`,
`.directivity`, and `.realized` definitions, applied dynamically to the metric
combo and label. Added `help.measurement.select`, `.metric`, `.edit`, and
`.delete`; applied help to the Pattern, Smith, Currents, and Measurements
labels as well as their controls. Added `help.results.metric.*` for all 14
decision rows and set the same definition tooltip on each label and value item;
the group tooltip remains the summary. Added `tests/ui/test_results_help.py`
covering label/control agreement, metric switching, decision-row tooltips, and
Spanish. Targeted results/help tests: 116 passed. Full gate: 5,710 passed, 1
skipped in 519.19 s. No numerical or reporting change.

### UX77 — Antenna form help completion and nested-form binding (P1, M)

**Status:** done 2026-12-11.
**Depends on:** UX74. **Effort:** M (2–3 days). **Scope:**

1. Fill the missing help for the 24 generator forms below. Reuse
   `help.field.height`, `base_height`, `wire_radius`, `diameter`, `length`,
   `azimuth`, `material`, `ground`, `permittivity`, and `conductivity` where
   they match; add family-specific entries only for different semantics.
2. Fix the nested forms so labels and controls agree:
   `endfed_form.py:208-236` and `vertical_form.py:221-237`, `267-276` must call
   `bind_form()` for the coil/top-hat layouts or pass the control into
   `FormLabels.label()`.
3. Add help for the non-obvious checkboxes: Beverage termination, Biquad wire
   reflector, Loaded Dipole links/loading coils, Vertical loading coil/top hat,
   EndFed inverted-L bend/counterpoise, and J-pole folded/Slim Jim.
   `help.endfed.bend_enabled` already exists and must be wired.
4. Add brief tooltips to the Add/Remove element, Add/Remove pair, Add wire,
   Add radials, Load NBS preset, and Set starting dimensions actions. Explain
   side effects: adding a row, replacing geometry with a reference preset, or
   overwriting edited dimensions with a fresh estimate.

| Form | Missing help keys to resolve |
|---|---|
| `biquad_form.py` | `biquad.loop_side` |
| `discone_form.py` | `discone.cone_height`, `discone.disc_radius` |
| `dual_polarization_yagi_form.py` | `yagi.radius`, `yagi.driven` |
| `endfed_form.py` | `endfed.feed_height`, `endfed.end_height`, `endfed.bend_horizontal`, `endfed.wire_radius`; nested coil controls |
| `fan_dipole_form.py` | `fan.apex_height`, `fan.wire_radius` |
| `hexbeam_form.py` | `hexbeam.driver_half`, `hexbeam.reflector_half`, `hexbeam.feed_gap` |
| `inverted_l_form.py` | `inverted_l.horizontal_length`, `inverted_l.wire_radius` |
| `inverted_v_form.py` | `inverted_v.apex_height`, `inverted_v.leg_length`, `inverted_v.wire_radius` |
| `j_pole_form.py` | `j_pole.stub_length`, `j_pole.base_height`, `j_pole.wire_radius` |
| `magnetic_loop_form.py` | `magnetic_loop.diameter`, `magnetic_loop.height`, `magnetic_loop.sides`, `vertical.wire_radius` |
| `moxon_form.py` | `moxon.width`, `moxon.wire_radius` |
| `ocfd_form.py` | `ocfd.wire_radius` |
| `phased_vertical_form.py` | `phased_vertical.element_count` |
| `quad_beam_form.py` | `quad_beam.element_count`, `quad_beam.loop_side` |
| `ringo_form.py` | `ringo.ring_sides`, `ringo.wire_radius` |
| `scv_form.py` | `scv.horizontal_length`, `scv.wire_radius` |
| `stacked_yagi_form.py` | `yagi.radius`, `yagi.driven` |
| `t2fd_form.py` | `t2fd.lowest_frequency`, `t2fd.highest_frequency`, `t2fd.length`, `t2fd.spacing`, `t2fd.wire_radius` |
| `transmission_line_doublet_form.py` | `endfed.feed_height`, `g5rv.wire_radius` |
| `trap_dipole_form.py` | `trap_dipole.low_band`, `trap_dipole.high_band`, `trap_dipole.inner_length`, `trap_dipole.outer_length`, `trap_dipole.wire_radius` |
| `trap_yagi_form.py` | `trap_yagi.element_count`, `trap_yagi.driven_length`, `trap_yagi.reflector_spacing`, `trap_yagi.director_spacing`, `trap_yagi.reflector_scale`, `trap_yagi.director_scale` |
| `vertical_form.py` | `vertical.base_height`, `vertical.wire_radius`; nested coil/top-hat controls |
| `yagi_form.py` | `yagi.radius`, `yagi.driven` |
| `zepp_form.py` | `zepp.radiator_length`, `zepp.base_height`, `g5rv.wire_radius` |

Prioritize the non-obvious rows (`driven`, `feed_gap`, `spacing`,
`reflector_scale`, `sides`, `stub_length`, `horizontal run`, section lengths)
over obvious dimensions. A shared `help.field.wire_radius` or
`help.field.height` is preferable to six near-duplicate texts.

**Acceptance:** every form row has label and control help, or a documented
allowlist entry; nested controls match their labels; all text is bilingual and
within 240 characters. **Tests:** new
`tests/ui/test_form_help_coverage.py` parameterized over the 24 forms; focused
assertions for nested EndFed/Vertical controls; English/Spanish retranslation;
existing form layout tests remain green.

**Result (2026-12-11):** Added the 63 missing family, shared-wire, checkbox,
and action keys in EN/ES, including the nested EndFed/Vertical coil and
top-hat rows. `FormLabels.bind_form()` now pairs the nested coil/top-hat
controls, and the non-obvious checkboxes plus Add/Remove element/pair, Add
wire/radials, Load NBS preset, and Set starting dimensions actions carry help.
The longer EndFed matching hints are preserved after binding. Added
`tests/ui/test_form_help_coverage.py` with 24-form bilingual coverage, nested
EndFed/Vertical assertions, and checkbox/action checks. Targeted form/dialog
tests: 420 passed. Full gate: 5,739 passed, 1 skipped in 586.48 s. No layout,
geometry, solver, schema, report, or numerical change.

### UX78 — Estimate Dimensions and legacy family dialogs (P1, M)

**Status:** done 2026-12-11.
**Depends on:** UX74, UX77 for shared keys. **Effort:** M (1–2 days). **Scope:**

1. `design_from_frequency_dialog.py`: make `_add_row()` apply help for each
   translated label key, or call `apply_row_help()` for all 16 rows. Add or
   reuse help for template, frequency, highest frequency, height, base/end
   height, orientation, polarization, loop shape, vertical type, J-pole
   variant, included angle, fan bands, radial count, Yagi elements, and Quad
   Beam loops. Add help for the “Open the family optimizer after applying”
   checkbox, Estimate, and Apply actions.
2. G5RV, ZS6BKW, Zepp, and Doublet: replace
   `addRow(translator.t(key), widget)` with row help. Reuse `help.field.*` and
   wire the existing unused `help.g5rv.line_impedance`, `line_length`,
   `velocity_factor`, `help.zepp.impedance`, `matching_length`, and `spacing`.
   Add `help.g5rv.feed_height`, `help.g5rv.wire_radius`,
   `help.zs6bkw.variant`, and the Doublet/feed-line keys needed by its rows.
3. Apply help to the “Set starting dimensions from frequency” actions and the
   “Load reference” action; explain that they replace edited dimensions.
4. Keep the existing bottom hint/evidence labels; they are not a substitute for
   field help.

**Acceptance:** all form rows in these five dialogs have EN/ES help; no unused
`help.g5rv.*`/`help.zepp.*` entries remain; no geometry or estimator behavior
change. **Tests:** extend `test_design_from_frequency_dialog.py`,
`test_main_window_design_from_frequency.py`, `test_g5rv_dialog.py`,
`test_zs6bkw_dialog.py`, `test_zepp_dialog.py`, and
`test_doublet_dialog.py` with label/control and bilingual assertions.

**Result (2026-12-11):** Added a shared `add_help_row()` helper and wired all
G5RV, ZS6BKW, Zepp, and Doublet form rows with EN/ES help, including the
matching-line preset, feed height, wire radius, and ZS6BKW variant. Estimate
Dimensions now applies help to every dynamic row, its J-pole variant key, and
the Estimate/Apply/Open-optimizer actions. Added `help.geometry.end_height`,
`help.geometry.elements`, and the missing estimator/preset keys. Added
`tests/ui/test_legacy_dialog_help.py` with five-dialog bilingual coverage and
action assertions. Targeted dialog tests: 58 passed. Full gate: 5,750 passed,
1 skipped in 698.90 s. No geometry or estimator behavior change.

### UX79 — Remaining tool dialogs and secondary controls (P2, M)

**Status:** done 2026-12-11.
**Depends on:** UX74; can run after UX77 in parallel with UX78 if the file sets
do not overlap. **Effort:** M (1–2 days). **Scope:**

1. `element_optimization_dialog.py`: add help to all 13 form rows, including
   objective, band, target R/X, gain/FB/SWR/efficiency weights, bound percent,
   max evaluations, samples, and passes. Reuse `help.optimize.*` and
   `help.synthesis.*` where they already fit.
2. `band_analysis_dialog.py`: add help to the preset combo and the per-band
   points spin boxes; explain that points trade resolution for runtime.
3. `convergence_dialog.py`: add one table/header help entry and column
   definitions for density, segments, R, X, |Z|, SWR, gain, takeoff, status.
4. `antenna_catalog_dialog.py`: add help to search, list, detail, and the
   Built-in/Published/Experimental evidence labels.
5. `construction_dialog.py`: add help to Save HTML, Save PDF, and Save Package.
6. `preferences_dialog.py`: add help to Language and Font Size.
7. `loads_dialog.py` and `transmission_lines_dialog.py`: apply a table-level
   tooltip/accessible description; the field rows already have help.
8. `custom_antenna_dialog.py`: add a coordinate-convention tooltip to the wire
   table header (right-handed, Z up) and help to Add wire, Remove wires, and
   Add radials.
9. `balun_loss_dialog.py`, `feed_line_dialog.py`, and
   `matching_network_dialog.py`: add help to the enable/disable checkbox.

**Acceptance:** every non-obvious control in these dialogs has EN/ES help or a
documented allowlist entry; table headers explain their columns; no layout
change. **Tests:** the existing dialog tests plus focused help assertions;
`test_element_optimization_dialog.py`, `test_band_analysis_dialog.py`,
`test_convergence_dialog.py`, `test_antenna_catalog_dialog.py`,
`test_construction_dialog.py`, `test_preferences.py`, `test_loads_dialog.py`,
`test_transmission_lines_dialog.py`, `test_custom_dialog.py`,
`test_balun_loss_dialog.py`, `test_feed_line_dialog.py`, and
`test_matching_network_dialog.py`.

**Result (2026-12-11):** Added the 35 missing EN/ES keys for the element
optimizer, band-analysis preset/points, convergence table and columns, catalog
search/list/detail, construction save actions, preferences language/font size,
loads/transmission tables, custom wire-coordinate convention, and the three
enable/disable checkboxes. Element optimizer rows and the dynamic band-analysis
preset use label/control help; convergence headers carry per-column definitions.
Added `tests/ui/test_tool_dialog_help.py` plus focused assertions in the
existing convergence test. Targeted dialog tests: 107 passed. Full gate:
5,758 passed, 1 skipped in 689.00 s. No layout or behavior change.

### UX80 — Runtime help-coverage guard, docs, and QA closure (P1, S–M)

**Status:** done 2026-12-11; the contextual-help track is closed.
**Depends on:** UX74–UX79. **Effort:** S–M (1 day plus manual QA). **Scope:**

1. Add `tests/ui/test_help_coverage.py`, parameterized over every generator
   form and the simple dialogs covered by UX75–UX79. For every `QFormLayout`
   row, assert:
   - the label and paired control both have non-empty tooltip;
   - tooltip, What’s This, and accessible description are identical;
   - both languages produce non-empty text;
   - the control keeps help when disabled.
   Use a small explicit allowlist for OK/Cancel/Close and pure status labels;
   each entry needs a reason in the test module.
2. Add a unit test for the leading-`help.` normalization and the existing
   resolution order.
3. Extend `HELP_MANIFEST` with every new user-visible key from UX74–UX79, and
   keep `test_every_help_entry_is_bilingual_and_short` green.
4. Update [`UI_HELP_STYLE.md`](UI_HELP_STYLE.md) with the full-key rule, the
   label-plus-control rule for nested forms, and the per-item combo guidance.
   Update `CHANGELOG.md` and `docs/STATUS.md` when the track lands.
5. Run the manual matrix: 100%/125%/150% font scaling and light/dark on the
   Pattern, Measurements, Estimate Dimensions, one compact form, one complex
   form, and one legacy dialog; check keyboard What’s This (Shift+F1) and
   Spanish; record the result under `docs/archive/qa/`.
6. Run the full gate: `uv run ruff check .`, `uv run ruff format --check .`,
   `uv run mypy`, `uv run mypy --config-file mypy_ui.ini`, and the full
   `NEC2C=... uv run pytest`.

**Acceptance:** the guard fails when a new form row, Pattern control, or legacy
dialog row is added without help; all audit items are closed or explicitly
allowlisted; English and Spanish are complete; the full gate is green; no
solver, domain, schema, container, report, or numerical-reference change.

**Result (2026-12-11):** Added `tests/ui/test_help_coverage.py` over the 24
generator forms, the simple UX75–UX79 dialogs, and the Pattern/Measurements
controls; it checks both languages, all three help channels, and disabled
controls. Added the pure resolver test
`tests/unit/ui/test_help_resolution.py`, extended `HELP_MANIFEST` with the 127
new UX74–UX79 keys, and documented the full-key, nested-form, per-item combo,
and `set_help_text()` rules in `UI_HELP_STYLE.md`. Added the QA record at
`docs/archive/qa/QA_CHECKLIST_2026-12-11_ux80.md`. Automated QA batch: 137
passed. Full gate: 5,837 passed, 1 skipped in 635.41 s. Manual visual QA of
font scaling, light/dark, Shift+F1, and Spanish passed on the desktop session.

**Cross-cutting test matrix:**

| Layer | Tests |
|---|---|
| Resolver | `tests/unit/ui/test_help.py`: full-key normalization, resolution order, missing key returns `None` |
| Application | `tests/ui/test_help.py`: label/control equality, disabled controls, English/Spanish retranslation |
| Antenna forms | `tests/ui/test_form_help_coverage.py` (new) over 24 forms; nested EndFed/Vertical cases |
| Results | `tests/ui/test_results_view.py`, `test_pattern_overlay.py`, `test_pattern_scale.py`, `test_results_help.py` (new) |
| Main window | `tests/ui/test_help.py` plus sweep/custom-pattern/geometry assertions |
| Estimate Dimensions | `test_design_from_frequency_dialog.py`, `test_main_window_design_from_frequency.py` |
| Legacy dialogs | `test_g5rv_dialog.py`, `test_zs6bkw_dialog.py`, `test_zepp_dialog.py`, `test_doublet_dialog.py` |
| Tool dialogs | Existing per-dialog tests listed in UX79 |
| Docs/i18n | `tests/unit/ui/test_i18n.py`: manifest, bilingual, ≤240 characters, no raw keys |

**Risks and mitigation:**

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| 65 fields become a long, low-value text pass | High | Medium | Prioritize non-obvious semantic fields; reuse shared `help.field.*`; allowlist obvious dimensions |
| Duplicate or conflicting family/shared keys | Medium | Low | Follow the documented resolution order; add a family key only when semantics differ |
| Guard becomes brittle as forms evolve | Medium | Medium | Parameterize by class and row, keep a short explicit allowlist, and assert rules rather than exact text |
| Spanish text drifts or is missing | Medium | Medium | Bilingual coverage test; no raw keys; review both languages in the manual matrix |
| Tooltip text exceeds the 240-character limit | Low | Low | The existing i18n test fails; rewrite instead of appending |
| Nested form binding changes layout | Low | Low | Bind help only; do not reparent or change row order; run form layout tests |
| Scope creep into solver or reporting | Low | High | Presentation-only item; metric definitions reuse existing docs and add no numerical claims |

**Order and effort summary:**

| Order | ID | Priority | Size | Depends on | Outcome |
|---:|---|---|---|---|---|
| 1 | UX74 | P0 | S | none | Resolver hardening, CP/AR tooltips, Estimate button (done 2026-12-11) |
| 2 | UX75 | P1 | S–M | UX74 | Simulation, pattern settings, geometry, toolbar help (done 2026-12-11) |
| 3 | UX76 | P1 | M | UX74 | Pattern metrics, Measurements, decision-metric definitions (done 2026-12-11) |
| 4 | UX77 | P1 | M | UX74 | 24 antenna forms, nested forms, checkboxes/actions (done 2026-12-11) |
| 5 | UX78 | P1 | M | UX74, UX77 shared | Estimate Dimensions and four legacy dialogs (done 2026-12-11) |
| 6 | UX79 | P2 | M | UX74 | Remaining tool dialogs and secondary controls (done 2026-12-11) |
| 7 | UX80 | P1 | S–M | UX74–UX79 | Runtime guard, docs, manual QA, closure (done 2026-12-11) |

**Effort:** roughly 2–3 working weeks for a solo maintainer including the
manual matrix. UX74 alone is a same-day fix and should land before any larger
help pass.

**Likely files:** `src/antennadesk/ui/help.py`,
`src/antennadesk/ui/i18n.py`, `src/antennadesk/ui/main_window.py`,
`src/antennadesk/ui/widgets/results_view.py`,
`src/antennadesk/ui/widgets/*_form.py` (24 generator forms),
`src/antennadesk/ui/dialogs/design_from_frequency_dialog.py`,
`g5rv_dialog.py`, `zs6bkw_dialog.py`, `zepp_dialog.py`, `doublet_dialog.py`,
`element_optimization_dialog.py`, `band_analysis_dialog.py`,
`convergence_dialog.py`, `antenna_catalog_dialog.py`, `construction_dialog.py`,
`preferences_dialog.py`, `loads_dialog.py`, `transmission_lines_dialog.py`,
`custom_antenna_dialog.py`, `balun_loss_dialog.py`, `feed_line_dialog.py`,
`matching_network_dialog.py`, the corresponding tests under `tests/ui/` and
`tests/unit/ui/`, `docs/UI_HELP_STYLE.md`, `docs/STATUS.md`, `CHANGELOG.md`,
and a QA record under `docs/archive/qa/`.

## UX81 — Currents tab milliampere display (done 2026-12-11)

**Status:** done 2026-12-11. **Priority:** P2. **Recommended order:** before
FD1; independent. **Effort:** S. **Dependencies:** none. **Decision:** no ADR;
this is a presentation-only unit change that follows the canonical-unit
boundary in [`DISPLAY_UNITS_SPEC.md`](DISPLAY_UNITS_SPEC.md). Keep amperes in
the domain, project files, solver adapter, and machine-readable exports.

**Trigger:** a user screenshot of the Currents tab shows
`Current (A (x0.001))`. The axis range is 0.005–0.020 A; PyQtGraph already
scaled the ticks to 5–20 and appended `(x0.001)` because the unit is embedded
in the label text instead of being passed as the axis unit. The plot is
therefore in mA in practice, but the label is confusing and fragile. The
source is `setLabel("left", "Current (A)")` in
`src/antennadesk/ui/widgets/results_currents_tab.py`.

**Goal:** display segment current magnitude explicitly in mA in the plot,
axis, and cursor, with a regression guard against the `(x0.001)` suffix. The
canonical result remains `CurrentSample.magnitude_a` in amperes; this is a
display conversion only.

**Scope:**

1. Add a pure Qt-free helper `current_ma_from_a(value_a)` (and, if useful,
   `format_current_ma(value_a)`) in `src/antennadesk/ui/units.py`; if a
   human-readable report ever needs segment currents, move the helper to
   `src/antennadesk/presentation/units.py` in that slice. Do not change
   `domain/common/units.py`.
2. In `results_currents_tab.py`, convert the plotted `magnitude_a` values and
   the cursor value to mA; set the left label to `Current (mA)`; disable
   `autoSIPrefix` on that axis; update the `CursorSeries` label/unit. Keep the
   `Segment current` title and the feed marker unchanged.
3. In `ui/i18n.py`, change `currents.magnitude` to `Current (mA)` /
   `Corriente (mA)` and update `help.chart.currents` to state that the plot is
   in milliamperes. Optionally update `help.tab.currents`; keep every help entry
   under 240 characters and in both languages.
4. Use one decimal for the cursor (`19.5 mA`) to preserve the approximate
   0.1 mA resolution of the current four-decimal ampere readout. Do not show
   more precision than the source supports.
5. Update `docs/USER_GUIDE.md` Currents and cursor paragraphs and add an
   Unreleased `CHANGELOG.md` entry. Update `docs/STATUS.md` only if the test
   baseline count changes.

**Tests:**

- `tests/unit/ui/test_display_units.py`: `0.0 A -> 0.0 mA`, `0.0002 A ->
  0.2 mA`, `0.005 A -> 5.0 mA`, `0.0195 A -> 19.5 mA`, `0.2 A -> 200.0 mA`,
  and `1.0 A -> 1000.0 mA`; assert the helper is a pure conversion and does not
  touch the domain.
- `tests/ui/test_results_currents_tab.py`: build the tab with a
  `SimulationResult` whose segment currents are 0.005, 0.020, and 0.010 A;
  assert the plotted y values are 5.0, 20.0, and 10.0; assert the left axis
  label is `Current (mA)`; assert `axis.labelString()` contains no `(x`;
  retranslate to Spanish and assert `Corriente (mA)`.
- `tests/ui/test_results_view.py`: update the cursor assertion from
  `0.2000 A` to `200.0 mA` and assert the readout does not contain
  `(x0.001)`.
- Regression for a sub-mA current: use 0.0002 A and assert the cursor reads
  `0.2 mA` and the axis still has no `(x` suffix. This catches leaving
  `autoSIPrefix` enabled after the conversion.
- Help/i18n: both languages resolve `currents.magnitude` and
  `help.chart.currents`; the help text mentions mA and stays within the
  manifest limit. Add the keys to `HELP_MANIFEST` only if new help keys are
  introduced; reuse the existing keys otherwise.
- Keep the full gate green: `ruff check`, `ruff format --check`, both `mypy`
  passes, and the full `NEC2C=... uv run pytest`.

**Acceptance:**

- The Currents axis reads `Current (mA)` or `Corriente (mA)`, the ticks and
  cursor agree, and no `(x0.001)` suffix appears for normal or sub-mA data.
- The plotted values are milliamperes (0.020 A plots as 20 mA), not an
  unscaled ampere series with a milliampere label.
- `CurrentSample.magnitude_a`, the project schema, parser, normalization,
  CSV exports, reports, and tuner branch-current displays remain unchanged.
- The solver excitation and normalization are unchanged; the help text does
  not imply that the mA values are operating-power currents.
- No new preference, unit selector, adaptive A/mA/µA policy, schema bump,
  solver change, report-format change, or numerical reference.
- The full gate is green and the user guide/changelog are updated.

**Out of scope:** adaptive A/mA/µA selection, a global current-unit
preference, converting the tuner or CSV source currents, changing
`CurrentSample.magnitude_a` or the persisted payload, power-normalizing the
Currents plot, redesigning the chart, and any solver or report work.

**Risks and mitigation:**

- **Label-only change:** would display 0.020 as 0.020 mA and be 1000× wrong;
  test the plotted y values and the cursor, not only the label.
- **Auto-SI prefix returns:** `autoSIPrefix` can append `(x0.001)` again for
  values below 1 mA; disable it explicitly and keep the sub-mA regression.
- **Axis/cursor drift:** both must use the same helper and unit; never format
  the cursor independently.
- **Scope creep:** this is not the adaptive display-units policy; keep it to
  the Currents tab and leave power-level tuner currents in A.

**Effort and order summary:** S (about 0.5 day). Single slice; no internal
sub-order is required. Queue after UX80 and before FD1. It is independent of
the solver, schema, and report tracks, so it can run in parallel with any
non-ResultsView work.

**Likely files:** `src/antennadesk/ui/widgets/results_currents_tab.py`,
`src/antennadesk/ui/i18n.py`, `src/antennadesk/ui/units.py` (or
`src/antennadesk/presentation/units.py`), `tests/unit/ui/test_display_units.py`,
`tests/ui/test_results_currents_tab.py`, `tests/ui/test_results_view.py`,
`docs/USER_GUIDE.md`, `CHANGELOG.md`, and `docs/STATUS.md` only if the test
baseline changes.

**Result (2026-12-11):** Added `current_ma_from_a()` and
`format_current_ma()` to `ui/units.py`; `CurrentsTab` converts the plotted
series and cursor to mA, labels the left axis `Current (mA)` /
`Corriente (mA)`, and disables the left-axis auto-SI prefix. The cursor uses
one decimal. Added unit and tab regressions for normal and sub-mA data, and
updated the ResultsView cursor assertion. Targeted tests: 154 passed. Full
gate: 5,841 passed, 1 skipped in 589.65 s. Canonical amperes, schema, solver,
reports, and exports are unchanged.

## UX82 — Collapsible geometry panel for results focus (registered 2026-12-12)

**Status:** done 2026-12-16; published in `0.27.0` on 2026-12-17 (UX82a–c
implemented; offscreen matrix passed and QA record in
[`archive/qa/QA_PASS_2026-12-16_ux82.md`](archive/qa/QA_PASS_2026-12-16_ux82.md)).
**Priority:** P2 presentation-only usability. It blocks no simulation or project workflow, but it affects the
daily Pattern/Smith workflow and the code is bounded, so it is P2 rather than
P3. **Recommended order:** UX82a → UX82b → UX82c. It can run now, in parallel
with the freeze-blocked AQ10 pilot, after UX81 and FD1–FD5. **Effort:** S–M
(about 1–2 days including the offscreen and manual matrix). **Dependencies:**
none. **Decision:** no ADR; this is a layout control, not an architecture or
geometry-scene change. Do not modify
[`GEOMETRY_PRESENTATION.md`](GEOMETRY_PRESENTATION.md), the scene contract, or
the solver.

**Trigger and measured baseline:** the owner asked to hide the Geometry
section so the Pattern and other result charts can use the full editor height.
The section is the first item of `_right_splitter` in
`src/antennadesk/ui/main_window.py`; the splitter starts at `[350, 650]`, the
`GeometryView` has `setMinimumHeight(300)`, and its container has
`setMinimumHeight(330)`. On a 1366×768 desktop the geometry therefore
consumes more than half of the usable editor height. Dragging the splitter is
possible, but the minimum heights make a clean collapse awkward, and neither
the collapsed state nor the chosen height survives a restart.

**Goal:** make the Geometry pane collapsible in one click or keystroke, keep an
always-visible way to restore it, persist the choice and the last expanded
height, and leave every geometry scene, export, report, solver, and numerical
value unchanged.

**UX contract:**

- Default state is expanded, preserving the current behavior for existing
  users.
- Expanded: a small chevron at the right end of the existing geometry controls
  collapses the pane. The chevron has an accessible name, tooltip, and
  What's This text.
- Collapsed: the geometry body and its controls are hidden; a slim 24–28 px
  **“Geometry”** bar with a down chevron remains at the top of the right pane.
  Clicking the bar expands the pane. The bar is intentionally outside the
  hidden widget so the restore affordance never disappears.
- The View menu gets a checkable **“Show geometry panel”** action, checked when
  the pane is expanded, with the shortcut `Ctrl+Shift+G`. The action, bar, and
  chevron stay in sync.
- The collapsed state and the last expanded height persist per user through
  the existing QSettings preferences store.
- Toggling does not touch the project, undo stack, dirty flag, design
  selection, simulation state, geometry view mode, zoom, height exaggeration,
  or 3D camera. Hiding is not destruction: the same `GeometryView` instance,
  scene, and controls survive and restore.
- The results area receives all reclaimed height; the collapsed bar is the only
  residual cost.
- Do not add the toggle to the Preferences dialog. This is a frequently used
  layout control, not a configuration preference.

**Slices and order:**

1. **UX82a — collapse/expand mechanics and affordances (S).**
   Keep the existing `GeometryView` and controls, but wrap them in a small
   geometry region with a collapsed bar, or extract a dedicated
   `GeometryPanel` widget if that keeps `main_window.py` readable. Add the
   chevron to the controls row, the always-visible collapsed bar, the
   checkable View action, and the shortcut. Route every new user-visible
   string through `ui/i18n.py`, apply help through `ui/help.py`, and extend
   the help-coverage manifest. Hidden widgets keep their last size, but do not
   rely on that for exports (see UX82c). Manual smoke: collapse, expand,
   switch to Pattern/Smith, and confirm the plots fill the reclaimed height.
2. **UX82b — visibility and height persistence (S).**
   Add `geometry_panel_visible: bool = True` and
   `geometry_panel_height: int = 350` to `UiPreferences`. Add
   `ui/geometry_panel_visible` and `ui/geometry_panel_height` to
   `QSettingsPreferencesStore` with a tolerant integer loader and a documented
   clamp (for example 200–2000 px, never more than the available splitter
   height). Apply the saved state before or immediately after the window is
   first shown so a user who hid the pane does not see it flash. Capture the
   expanded height when collapsing and when the splitter is moved, persist on
   collapse/close rather than on every drag pixel, and include both fields in
   `MainWindow._current_preferences()`. Use the same state for every design,
   project, tab, theme, and language; this is a window-layout preference, not
   project data.
3. **UX82c — hidden-state exports, QA, docs, and closure (S).**
   Audit the geometry export paths used from the menu and the construction
   sheet. `construction_image()`, `construction_svg()`, `three_d_image()`, and
   the auxiliary methods take explicit sizes and should already be safe;
   `GeometryView.save_svg()` and `save_pdf()` use `self.width()`/`self.height()`,
   which can be unset if the pane was hidden before its first real layout.
   Add a deterministic fallback size or reuse the last known size, and test
   hidden-before-first-show. Run the QA matrix below, update `CHANGELOG.md`,
   `docs/USER_GUIDE.md`, and `docs/STATUS.md` only if the test baseline
   changes, and mark UX82 done.

**Tests:**

Automated:

- New `tests/ui/test_main_window_geometry_panel.py` using the existing
  `window` fixture:
  - Default: geometry region not hidden, collapsed bar hidden, View action
    checked, results below it.
  - Collapse via the action: action unchecked, geometry body hidden, collapsed
    bar visible, the splitter gives the reclaimed height to results (compare
    `_results.height()` or splitter sizes after `show()` and a layout wait),
    and the bar height stays at or below 40 px.
  - Expand: geometry body visible again, bar hidden, height restored within a
    small tolerance, action checked.
  - The `Ctrl+Shift+G` shortcut and the chevron/bar buttons toggle the same
    state; the action, bar, and controls never disagree.
  - Retranslate to Spanish and assert the action text, tooltip, bar label, and
    accessible names are Spanish and non-empty.
  - While collapsed, `set_model`, `set_active_band`, `set_view_mode`,
    `set_zoom`, `set_height_exaggeration`, and camera updates do not raise;
    expanding restores the previous mode/zoom/camera. Switching to Pattern and
    Smith tabs while collapsed renders without touching the hidden geometry.
  - Toggling the “link 3D views” checkbox and receiving a pattern-camera signal
    while collapsed does not raise and does not change a hidden geometry
    camera unexpectedly.
  - Construct a `MainWindow` with
    `InMemoryPreferencesStore(UiPreferences(geometry_panel_visible=False))`:
    after `show()`, the pane starts collapsed and the results are visible; the
    View action is unchecked. A second window with the default preferences
    starts expanded.
  - Toggling visibility does not set `MainWindow._dirty`, does not add an undo
    entry, and does not change the selected design or project revision.
- `tests/ui/test_preferences.py`: round-trip both new fields through
  `QSettings`; defaults are visible and 350 px; missing keys use defaults;
  negative, zero, non-numeric, and huge heights clamp to the documented range
  and never make the layout invalid.
- Extend `tests/ui/test_main_window_exports.py`: collapse the pane, run every
  geometry export (`export_geometry_png/svg/pdf/dxf`) and the construction
  sheet, and assert non-empty files with valid dimensions. Repeat on a window
  whose geometry pane was hidden before its first show. This is the regression
  that catches `save_svg()`/`save_pdf()` using a zero widget size.
- `tests/unit/ui/test_i18n.py`: add the new action/help/bar keys to
  `HELP_MANIFEST`; assert every help entry is bilingual, non-empty, and at most
  240 characters. `test_i18n_usage` must stay green (no hardcoded strings).
- Keep `tests/ui/test_theme.py`, `tests/ui/test_font_scaling.py`,
  `tests/ui/test_results_view.py`, and the pattern tests green; add the
  collapsed state to the existing light/dark and 125 %/150 % offscreen smoke if
  the layout test already owns that matrix.

Manual QA:

- Offscreen or real desktop, light and dark, English and Spanish, font presets
  100 %/125 %/150 %, at 1366×768, 1920×965 (Windows taskbar), and 1920×1080:
  collapse and expand via menu, shortcut, chevron, and collapsed bar; confirm
  tooltips, What's This, keyboard tab order, and focus.
- Restart with the pane hidden and with a custom expanded height: the state is
  restored, the window does not flash the pane, and the results keep a usable
  minimum height.
- Collapse while a simulation is running, while on Pattern/Smith/Currents, and
  with the 3D camera link enabled; no crash, no result change, no lost camera.
- With the pane hidden, export geometry PNG/SVG/PDF/DXF and open the
  construction sheet and a report; the images are complete and correctly
  sized.
- Drag the splitter while expanded, then collapse and expand; the stored height
  is sane and the geometry minimum does not block the collapse.
- Run the full gate: `uv run ruff check .`, `uv run ruff format --check .`,
  `uv run mypy`, `uv run mypy --config-file mypy_ui.ini`, and the full
  `uv run pytest`. No skips or xfails.

**Acceptance:**

- The Geometry pane can be collapsed and restored from the View menu, the
  `Ctrl+Shift+G` shortcut, the expanded-state chevron, and the always-visible
  collapsed bar; the four affordances stay in sync.
- The results charts gain the reclaimed vertical space and the collapsed bar
  costs no more than about 28 px.
- The chosen visibility and expanded height persist across restart, language
  and theme changes, project loads, and design switches.
- Geometry scene, view mode, zoom, height exaggeration, camera, exports,
  construction sheet, reports, solver, domain model, project schema,
  container, and numerical values are unchanged.
- Hidden-before-first-show exports are valid; no zero-size SVG/PDF.
- No new dependency, no ADR, no Preferences-dialog control, no project/undo
  side effect.
- EN/ES strings, help coverage, and the manifest are complete; the full gate
  is green and the QA record is linked.

**Out of scope:** an F11 “maximize results” mode that also hides the left form
panel; auto-hiding based on the active results tab; dock widgets or
rearrangeable panels; changing the painted geometry header or title; moving
the View/zoom controls; changing the `QSplitter` into a `QDockWidget`; and any
scene, export-format, solver, schema, report, or numerical change.

**Risks and mitigation:**

- **The chevron disappears with the hidden pane:** the restore control must be
  the slim bar outside the hidden widget, plus the View action; never only a
  control inside the collapsed area.
- **Zero-size exports:** `save_svg()`/`save_pdf()` depend on widget size; add a
  fallback and the hidden-before-show regression rather than assuming Qt keeps
  a useful size.
- **Minimum heights block the collapse:** hide the widget instead of only
  zeroing splitter sizes; keep the bar outside the `GeometryView` minimum.
- **Startup flash:** apply the saved state before the first paint or in a
  one-shot after layout, and test the initial-hidden path.
- **Height persistence surprises:** clamp to the available height and keep a
  results minimum; do not restore a 2000 px geometry on a 768 px screen.
- **Preference churn:** update an in-memory height on `splitterMoved` and write
  QSettings on collapse/close, not on every pixel.
- **Scope creep:** do not turn this into a full-screen mode, a second Results
  layout, or a geometry redesign; those are separate items.

**Result (2026-12-16):** UX82a–c are implemented. `_geometry_region` wraps
the existing `GeometryView` controls/body and exposes the chevron, slim
Geometry restore bar, `_show_geometry_panel_action` (`Ctrl+Shift+G`), and
persisted visibility/height in `UiPreferences`/`QSettings`. Collapsing hides the
body and caps the region at 26 px; expanding restores the clamped height while
keeping results usable. `GeometryView.save_svg`, `save_pdf`, and `save_image`
use a deterministic fallback size before first layout, and the pre-existing
explicit-size construction/report paths remain unchanged. `PreferencesDialog`
preserves the layout fields without exposing controls. EN/ES action/help/bar
strings and the help manifest are complete. The UX82 test suite covers default
state, all four affordances, shortcut synchronization, retranslation, collapsed
updates/tabs/camera link, startup hidden state, dirty/undo/design invariants,
preferences round-trip/clamping, hidden-before-show exports/reports/construction
sheet, and close persistence. Offscreen QA ran 36 light/dark × EN/ES ×
S/M/L-font × 1366×768/1920×965/1920×1080 collapse/expand combinations plus the
hidden-state export matrix. Final full gate: 6,777 passed, 1 skipped; 31/31
coverage floors passed at 89.82% total; 245 solver-marked tests passed. Real
desktop interactive visual QA remains optional release QA. See
[`archive/qa/QA_PASS_2026-12-16_ux82.md`](archive/qa/QA_PASS_2026-12-16_ux82.md).

**Effort and order summary:** S–M, about 1–2 days. UX82a is the usable slice;
UX82b makes it stick; UX82c closes the export and QA risk. Queue after UX81
and FD1–FD5, independent of AQ10 and the catalog freeze.

**Likely files:** `src/antennadesk/ui/main_window.py`,
`src/antennadesk/ui/preferences.py`, `src/antennadesk/ui/i18n.py`,
`src/antennadesk/ui/widgets/geometry_view.py` (export fallback only),
optionally a new `src/antennadesk/ui/widgets/geometry_panel.py`,
`tests/ui/test_main_window_geometry_panel.py`,
`tests/ui/test_main_window_exports.py`, `tests/ui/test_preferences.py`,
`tests/unit/ui/test_i18n.py`, `docs/USER_GUIDE.md`, `CHANGELOG.md`, and
`docs/STATUS.md` only if the test baseline changes.

## Folded dipole vertical orientation (FD1–FD5, in progress 2026-12-11)

**Status:** done 2026-12-11; the track is closed. **Priority:** P2.
**Dependencies:** none. Run before AQ9 on-touch work; do not mix it with
new-family work. **Decision:** no ADR. This is an existing-family geometry and
presentation enhancement. It reuses `FoldedDipoleParameters`,
`DipoleOrientation`, the shared `DipoleForm`, and the existing solver path; it
adds no family, solver, dependency, or antenna-type string.

**Trigger:** the folded dipole always builds a horizontal loop. The 2026-12-11
review found that `FoldedDipoleParameters.to_antenna()` sets both long
conductors at `z = height_m`, so the geometry and the NEC pattern are horizontal
by construction. Vertical folded dipoles are common in VHF/UHF FM and broadcast
installations. The presentation layer already understands `orientation`:
`ui/pattern_orientation.py` reads it, `ui/geometry/views.py` chooses elevation
for a vertical plane, and the 3D/polar views draw an orientation marker. T2FD
already exercises the same path with a vertical terminated folded dipole.
The missing surfaces are the canonical vertical geometry and its schema,
editor, report, and optimizer coverage.

**Geometry correction (2026-12-11):** The first FD1 interpretation treated
"vertical" as a vertically polarized loop with vertical long conductors. That
is not the intended template. The vertical folded dipole is the horizontal
folded dipole turned 90 degrees about its long axis: the two long conductors
stay horizontal, one above the other, the end connectors are vertical, the loop
plane is vertical, and the feed is on the lower conductor. The top is
`height_m + spacing_m`, not `height_m + total_length_m`. FD1–FD5 were corrected
before commit; no released schema or project data changed.

**Goal:** add a horizontal/vertical orientation to the folded dipole, with a
vertical-plane two-wire loop that models the real installation and produces the
correct pattern. The pattern must follow the canonical wires; never rotate the
pattern independently in the view.

**Track decisions:**

1. **Compatibility default.** `FoldedDipoleParameters.orientation` and the
   persisted payload default to `HORIZONTAL`. A vertical default for new
   designs, if the owner wants it, is a catalog/editor policy only; it must not
   change the domain or schema default or reinterpret old projects.
2. **Height semantics.** For a horizontal folded dipole, `height_m` is the wire
   height above ground. For a vertical folded dipole, `height_m` is the height
   of the lower long conductor; the top is `height_m + spacing_m`. The editor,
   estimator, geometry summary, reports, and optimizer label must say which one
   applies.
3. **Azimuth semantics.** A vertical folded dipole still has a plane. Unlike a
   single vertical wire, `azimuth_deg` is meaningful: it rotates the long-wire
   axis and the vertical plane around Z. Keep the parameter and the control
   enabled, document the meaning, and do not copy T2FD's hidden-azimuth
   behavior.
4. **Pattern presentation.** `antenna_orientation()` drives only the antenna
   glyph and azimuth reference. The far-field pattern comes from the canonical
   wires. Because a vertical folded dipole keeps its long conductors
   horizontal, its marker follows the horizontal wire axis; do not force the
   vertical-dot path that suits a single vertical radiator. A
   presentation-only rotation is out of scope and would hide a geometry error.
5. **No new reference values.** The horizontal ARRL folded-dipole reference
   remains the absolute check. Vertical solver QA uses free-space rotational
   invariance and a ground sanity check, not an invented gain or impedance
   number.
6. **Do not reuse the T2FD vertical mapping.** T2FD's vertical form also keeps
   its long conductors vertical, so copying it produced the wrong orientation.
   Build the folded vertical by keeping the horizontal mapping's long axis and
   changing the across-the-plane offset to Z. Do not copy the frequency-first
   label ambiguity that calls a vertical base height "Height"; fix the folded
   path correctly and record the T2FD cleanup separately if it is worth doing.

**Out of scope:** a new antenna family, a new parameter type, a new solver, a
new dependency, rotating only the pattern view, changing the horizontal
geometry, and the T2FD height-label cleanup.

### FD1 — Domain vertical geometry and validation (P2, S–M)

**Status:** done 2026-12-11.
**Depends on:** none. **Effort:** S–M (1–2 days). **Scope:**

1. Add `orientation: DipoleOrientation = DipoleOrientation.HORIZONTAL` to
   `FoldedDipoleParameters`; normalize it in `__post_init__`; update the
   docstring and the `height_m` description.
2. Add the vertical branch to `to_antenna()` by turning the horizontal mapping
   90 degrees about its long axis: the two long conductors stay horizontal, the
   driven conductor is the lower one at `z = height_m`, the other is at
   `z = height_m + spacing_m`, and the end connectors are vertical.
   `azimuth_deg` rotates the long-wire axis and the vertical plane. Keep the
   wire IDs, radius, material, ground, feed at the driven midpoint, and
   transformer ratio. Keep `total_conductor_length_m` unchanged.
3. Keep the horizontal branch identical to the current output. Do not change
   the wire IDs or the feed offset.
4. Document that a vertical folded dipole is a folded loop in a vertical plane,
   not a vertically polarized loop, and that the lower conductor is `height_m`
   above ground and the top is `height_m + spacing_m`.

**Acceptance:** vertical geometry is canonical, finite, and buildable;
horizontal geometry and the 4:1 transformer are unchanged; no schema or UI
change in this slice.

**Tests:**

- `tests/unit/domain/test_folded_dipole.py`: default orientation is horizontal;
  vertical returns four wires; the two long wires are horizontal at
  `height_m` and `height_m + spacing_m`; the connectors are vertical and
  `spacing_m` long; the feed is on the lower conductor at
  `total_length_m / 2`; `top_height_m == height_m + spacing_m`; azimuth rotates
  the plane; `total_conductor_length_m` is unchanged; an invalid orientation
  raises.
- Keep the existing horizontal tests green without adding explicit orientation
  values, proving the compatibility default.
- Add a geometry invariant test that every vertical wire is finite and that no
  long wire has zero length.

**Result (2026-12-11, corrected):** Added `orientation` with a horizontal
default and normalization to `FoldedDipoleParameters`; the vertical
`to_antenna()` branch turns the horizontal loop 90 degrees about its long axis,
so the long conductors stay horizontal at `height_m` and
`height_m + spacing_m`, the connectors are vertical, and the feed is on the
lower conductor. Horizontal IDs, feed offset, transformer, ground, and length
bookkeeping are unchanged. Added vertical orientation, azimuth, top-height,
feed-location, finite geometry, non-degenerate long-wire, and
invalid-orientation tests. The first FD1 result described the wrong vertical
mapping and was corrected before commit. Targeted domain/geometry/persistence
tests: 495 passed. Full gate: 5,846 passed, 1 skipped in 626.71 s. No schema or
UI change.

### FD2 — Schema 79 and project compatibility (P2, S)

**Status:** done 2026-12-11.
**Depends on:** FD1. **Effort:** S (0.5–1 day). **Scope:**

1. Add `orientation: DipoleOrientation = HORIZONTAL` to
   `FoldedDipoleParametersPayload`; map it in both schema directions.
2. Bump `SCHEMA_VERSION` by one (currently 78 → 79); add 78 to the container
   migration path; rely on the payload default for a missing orientation and add
   an explicit migration test rather than rewriting data.
3. Update the schema matrix and the current schema references required by the
   implementation: `docs/DOMAIN_MODEL.md`, `docs/STATUS.md`,
   `docs/ARCHITECTURE.md` if it names the version, and `README.md` if it states
   the development schema. Keep the user-facing changelog entry for FD5.

**Acceptance:** schema 79 is additive; schema-78 projects load with horizontal
orientation and save as 79; horizontal and vertical both round-trip; no other
payload changes.

**Tests:**

- `tests/unit/persistence/test_geometry_persistence.py`: horizontal and vertical
  round-trip; the payload orientation is preserved.
- `tests/unit/persistence/test_family_schema_matrix.py`: add both orientation
  cases to the folded-dipole payload matrix.
- `tests/unit/persistence/test_schema_guards.py` or the container migration
  tests: a schema-78 folded payload without `orientation` loads horizontal and
  saves as 79; a schema-79 vertical payload loads vertical; invalid values are
  rejected.
- `tests/unit/test_documentation_truth.py` remains green.

**Result (2026-12-11):** Bumped `SCHEMA_VERSION` to 79, added
`orientation` to `FoldedDipoleParametersPayload` with a horizontal default,
mapped it in both schema directions, and added 78 to the container migration
list. Added horizontal/vertical round-trips, payload orientation preservation,
schema-78-without-orientation-to-horizontal, and invalid-orientation tests.
Updated DOMAIN_MODEL, STATUS, ARCHITECTURE, README, and PROJECT_BUNDLE schema
references to 79, regenerated the example container at schema 79, and added 78
to the manifest acceptance list. Targeted persistence/schema tests: 351
passed. Full gate: 5,853 passed, 1 skipped in 580.77 s. No other payload
change.

### FD3 — Editor, vertical preset, and frequency-first flow (P2, M)

**Status:** done 2026-12-11.
**Depends on:** FD1; FD2. **Effort:** M (2–3 days). **Scope:**

1. `DipoleForm`: show the orientation row for the folded dipole; read and
   return `orientation`; switch the height label to "Base height" for vertical;
   keep azimuth enabled and explain that it rotates the plane; keep the 4:1
   transformer default and make the template-switch behavior explicit.
2. Catalog and `BasicAntennaDialog`: add a "Folded dipole (vertical)"
   preset/route or a documented builder option. Keep the generic "Folded
   dipole" horizontal. If the owner wants new designs vertical by default, set
   that only in the catalog/basic-dialog starting parameters and record the
   decision; do not change the domain or schema default. Use a documented base
   height and the existing 4:1 transformer.
3. `DesignFromFrequencyDialog` and `estimate_folded_dipole`: expose orientation;
   pass `intent.orientation`; for vertical use `intent.base_height_m` and the
   `field.base_height` row; for horizontal use `intent.height_m` and
   `field.height`. Do not leave the T2FD-style mislabeled height path in the
   folded flow.
4. Verify `main_window._preserve_estimated_settings` keeps orientation; add a
   branch only if the generic copy does not cover it.
5. i18n: reuse `help.field.orientation`; add EN/ES text for the vertical catalog
   description and any new row label; add user-visible keys to
   `HELP_MANIFEST`.

**Acceptance:** users can select horizontal or vertical from both entry points;
the vertical preset starts with a documented base height; the estimator and
editor use the correct height semantics; no hidden height behavior.

**Tests:**

- `tests/ui/test_main_window_templates.py`: the orientation row is visible for
  the folded dipole; vertical selection yields
  `FoldedDipoleParameters.orientation == VERTICAL` and the base-height label;
  horizontal selection restores the height label; template switching is
  explicit.
- `tests/ui/test_basic_antenna_dialog.py` and
  `tests/ui/test_catalog_routing.py`: the vertical preset creates vertical
  parameters through both New Antenna and Change Template.
- `tests/unit/domain/design/test_estimators.py`: folded vertical uses
  `base_height_m` and orientation; horizontal is unchanged.
- `tests/ui/test_design_from_frequency_dialog.py` and
  `tests/ui/test_main_window_design_from_frequency.py`: the orientation row,
  base-height label, applied parameters, and preservation on re-estimate.
- `tests/unit/ui/test_i18n.py`: new keys are bilingual, short, and in the help
  manifest.
- `tests/ui/test_main_window_form_matrix.py` remains green for the shared form.

**Result (2026-12-11):** `DipoleForm` now shows the orientation row for the
folded dipole, returns the selected orientation, keeps azimuth enabled, and
switches the height label/help to base height for vertical. Added a vertical
folded-dipole catalog route (`catalog.folded_dipole_vertical`, 8 m base
height) for both New Antenna and Change Template, plus evidence and material
mappings. The estimator and Estimate Dimensions use `base_height_m` for
vertical and `height_m` for horizontal, and the main-window re-estimate
preserves orientation. Added estimator, form, catalog, basic-dialog, and
estimate-dialog tests. Targeted UI/domain tests: 337 passed. Full gate: 5,858
passed, 1 skipped in 621.09 s. No solver or report-format change.

### FD4 — Geometry, pattern, reports, and optimizer presentation (P2, M)

**Status:** done 2026-12-11.
**Depends on:** FD1; FD3. **Effort:** M (2–3 days). **Scope:**

1. Geometry: verify `recommended_view()` selects elevation for the vertical
   plane; keep all four wires; add a vertical spacing detail inset in the
   elevation branch, since the current spacing inset assumes horizontal
   separation; add orientation, base height, top height, and azimuth to the
   folded summary; avoid zero-length dimensions. The horizontal folded scene
   must remain unchanged.
2. Pattern: add a presentation test that `antenna_orientation()` returns the
   folded vertical azimuth with the horizontal wire-axis marker path, because
   the long conductors stay horizontal; confirm that the 3D/polar antenna marker
   is not the vertical-dot path. Do not rotate the pattern mesh.
3. Reports: add an `Orientation` row; label `Height` versus `Base height`; add
   the top height (`base + spacing`) for vertical; show azimuth because it
   rotates the plane; add a construction-sheet installation note that the long
   conductors stay horizontal; keep the computed feed height. Audit the
   comparison and HTML surfaces that print folded rows.
4. Optimizer: make the `height_m` variable label `field.base_height` when
   vertical; rely on `replace()` to preserve orientation; extend the
   field-coverage and budget tests.

**Acceptance:** vertical orientation is visible and dimensioned in the
construction view; the pattern follows the geometry; reports and the optimizer
use the correct labels; horizontal output is unchanged.

**Tests:**

- `tests/ui/geometry/test_scene.py` and `tests/ui/geometry/test_contract.py`:
  the vertical folded scene has four polylines, resolves to elevation, has a
  vertical spacing inset, and reports orientation, base height, top height, and
  azimuth; the horizontal scene is unchanged.
- `tests/ui/test_pattern_orientation.py`: folded vertical returns the azimuth
  with the horizontal marker path; a ResultsView test confirms the marker.
- `tests/unit/reporting/test_design_summary.py`,
  `test_construction_sheet.py`, `test_localization.py`, and
  `test_html_report.py`: vertical rows, base-height and top-height labels, and
  orientation.
- `tests/unit/optimization/test_registry.py` and
  `test_frequency_family_matrix.py`: descriptor label and orientation
  preservation.
- `tests/ui/test_geometry_view.py`: vertical summary and spacing helper.
- Update `tests/ui/geometry/golden_scenes.json` only for intentional scene
  changes and record why.

**Result (2026-12-11, corrected):** The vertical folded scene uses the elevation
view, keeps all four canonical wires, adds a vertical spacing detail inset, and
reports orientation, base height, top height, and azimuth. The
`folded:elevation` golden snapshot was intentionally updated for that inset; no
other scene changed. `antenna_orientation()` returns the folded vertical
azimuth with the horizontal wire-axis marker, and a ResultsView test confirms
the 3D marker. Design summary and construction sheet add Orientation,
Base height/Height, Top height, and Azimuth rows, with a vertical-plane
installation note that states the long conductors stay horizontal. The
optimizer height variable uses `field.base_height` for vertical and preserves
orientation through `replace()`. Added geometry, pattern, reporting, and
optimizer tests. Targeted tests: 901 passed. Full gate: 5,863 passed, 1 skipped
in 559.71 s. No solver or report-format change.

### FD5 — Solver QA, documentation, and track closure (P2, S–M)

**Status:** done 2026-12-11; offscreen light/dark and EN/ES visual QA passed,
desktop font-scaling smoke pending. **Depends on:** FD1–FD4.
**Effort:** S–M (1–2 days plus the full gate). **Scope:**

1. Solver integration: add a free-space rotational-invariance test with the
   same length, spacing, radius, segmentation, and feed transformer. Rotate one
   model from horizontal to vertical about its center, or use equivalent
   centered coordinates, and compare maximum total gain and feed
   resistance/reactance. Document the tolerance and justify it with a
   segmentation check; do not invent a pass threshold. Keep the ARRL horizontal
   reference as the absolute check.
2. Ground sanity: with a ground model, assert that the vertical folded dipole
   solves, has no error diagnostics, has finite gain, and shows the expected
   upper-hemisphere behavior. Use the 8 m default base height, where the finite
   ground model is numerically stable, and keep a low-height perfect-ground
   sanity check. Document the low-height negative-resistance limitation; do not
   assert an invented exact gain.

**Acceptance:** the full gate is green; horizontal behavior is unchanged;
vertical works end-to-end; old projects load; documentation, status, and
changelog are updated.

**Tests:**

- New `tests/integration/simulation/test_folded_dipole_orientation.py` or an
  extension of `test_nec2c_families.py`: the vertical model solves with four
  wires and no error diagnostics; free-space rotation invariance; finite-ground
  sanity at the 8 m default; low-height perfect-ground sanity.
- Full gate: `uv run ruff check .`, `uv run ruff format --check .`,
  `uv run mypy`, `uv run mypy --config-file mypy_ui.ini`, and the full
  `NEC2C=... uv run pytest`.
- `tests/unit/test_documentation_truth.py`, the help coverage guard, and the
  existing horizontal ARRL folded-dipole reference remain green.

**Result (2026-12-11, corrected):** Added
`tests/integration/simulation/test_folded_dipole_orientation.py`. The
free-space rotation test compares horizontal-at-10 m with vertical-at-base-0 m
at 11 and 21 segments per wire; the tolerance is tied to the measured mesh
delta, and the rotation itself is exact in these runs. The corrected vertical
model keeps its long conductors horizontal, so the finite-ground sanity test
uses the 8 m default base height; a separate perfect-ground test covers a low
0.25 m base height. The finite-ground model can report a negative resistance for
this flat loop below about 1 m, which the USER_GUIDE, estimator notes, and QA
checklist record.
Updated DOMAIN_MODEL, USER_GUIDE, ANTENNA_DESIGN_ESTIMATORS,
GEOMETRY_PRESENTATION, STATUS, and CHANGELOG. The QA checklist is at
`docs/archive/qa/QA_CHECKLIST_2026-12-11_fd5.md`; the offscreen light/dark and
EN/ES visual matrix passed, with the desktop font-scaling smoke still pending.
The visual QA found and fixed the clipped spacing-inset dimension and ground
bleed-through, the unreadable construction-sheet preview in dark mode, and the
missing Spanish report labels for the vertical type and simulation rows. Full
gate: 5,876 passed, 1 skipped in 594.31 s. No solver, family, dependency, or
numerical-reference change beyond the vertical geometry itself.

### Order and effort summary

| Order | ID | Priority | Size | Depends on | Outcome |
|---:|---|---|---|---|---|
| 1 | FD1 | P2 | S–M | none | Vertical-plane two-wire geometry and base-height semantics |
| 2 | FD2 | P2 | S | FD1 | Schema 79 and horizontal compatibility |
| 3 | FD3 | P2 | M | FD1, FD2 | Editor, vertical preset, frequency-first |
| 4 | FD4 | P2 | M | FD1, FD3 | Geometry, pattern, reports, optimizer |
| 5 | FD5 | P2 | S–M | FD1–FD4 | Solver QA, docs, manual QA, closure |

**Effort:** roughly 1.5–2.5 working weeks for a solo maintainer including the
schema, visual QA, and solver runs. FD1 and FD2 are the bounded foundation; do
not start FD3 before they are green.

**Risks and mitigation:**

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| Height semantics are confused between wire height and base height | High | Medium | Use distinct labels, estimator rows, report labels, and domain tests |
| A vertical default leaks into the domain or schema | Medium | High | Keep `HORIZONTAL` as the domain/payload default; make vertical a catalog/editor policy only |
| The vertical plan view is edge-on and hides the spacing | Medium | Medium | Resolve construction to elevation and add a vertical spacing detail inset |
| The pattern is rotated in the view instead of the wires | Low | High | Test `antenna_orientation()` and the canonical coordinates; forbid a view-only transform |
| Schema migration reinterprets old projects | Low | High | Payload default horizontal; explicit 78→79 migration and round-trip tests |
| Azimuth is hidden but still affects the model | Medium | Medium | Keep azimuth visible and documented as the plane rotation; do not copy T2FD's hidden behavior |
| Free-space rotation test is numerically brittle | Medium | Low | Document the tolerance, justify it with a segmentation check, and keep the test in free space |
| Catalog-freeze scope creep | Low | High | Existing-family enhancement only; no new type, family, solver, or dependency |

**Likely files:** `src/antennadesk/domain/antennas/folded_dipole.py`,
`src/antennadesk/domain/design/estimators.py`,
`src/antennadesk/domain/optimization/families/typed.py`,
`src/antennadesk/persistence/schema.py`,
`src/antennadesk/persistence/constants.py`,
`src/antennadesk/persistence/container.py`,
`src/antennadesk/ui/widgets/dipole_form.py`,
`src/antennadesk/ui/widgets/geometry_view.py`,
`src/antennadesk/ui/dialogs/basic_antenna_dialog.py`,
`src/antennadesk/ui/dialogs/design_from_frequency_dialog.py`,
`src/antennadesk/ui/catalog.py`, `src/antennadesk/ui/template_identity.py`,
`src/antennadesk/ui/i18n.py`,
`src/antennadesk/ui/geometry/builder.py`,
`src/antennadesk/ui/geometry/views.py`,
`src/antennadesk/ui/pattern_orientation.py` (tests only unless a marker path is
missing), `src/antennadesk/reporting/design_summary.py`,
`src/antennadesk/reporting/construction_sheet.py`, the corresponding tests under
`tests/unit/` and `tests/ui/`, `tests/ui/geometry/golden_scenes.json` only when
a scene change is intentional, `docs/DOMAIN_MODEL.md`, `docs/USER_GUIDE.md`,
`docs/ANTENNA_DESIGN_ESTIMATORS.md`, `docs/GEOMETRY_PRESENTATION.md`,
`docs/STATUS.md`, and `CHANGELOG.md`.

## Adaptive length display units (implemented 2026-11-18; QA closed 2026-11-24)

**Status:** U0–U6 are complete. The manual desktop light/dark and font-scaling
checklist was completed on 2026-11-24 with no blocking findings. The release
plan decides whether the track lands in 0.10.0 or a later release.
**Decision:** [ADR-0044](ADR/0044-adaptive-length-display-units.md).
**Normative spec:** [`DISPLAY_UNITS_SPEC.md`](DISPLAY_UNITS_SPEC.md).

The current metric display uses meters for every length and millimeters for
wire diameters. That is readable for HF but poor for VHF/UHF construction: a
435 MHz Moxon gap shows `0.007 m`, and its 24.8 cm width rounds to `0.25 m`.
Imperial has the same problem with `0.023 ft`. The fix is a presentation-only
automatic policy, never a frequency-based or global-centimeter switch.

The policy is:

- Metric auto: mm below 1 cm, cm from 1 cm to below 1 m, m at 1 m and above.
- Imperial auto: in below 1 ft, ft at 1 ft and above.
- Scalar fields and dimension labels choose by value; editable and report
  tables choose one unit per table from the largest value and show it in the
  header.
- mm/cm use two decimals, m/ft use three, inches use two. Labels trim trailing
  zeros. Spin boxes keep fixed decimals.
- A field or table unit is frozen while editing and re-evaluated on model,
  preset, optimizer, undo/redo, or preference reload.
- Human-readable construction sheets and reports follow the policy. CSV stays
  canonical meters/mm. DXF stays canonical meters with `$INSUNITS=6` and
  meter dimension text.
- The Units preference keeps an escape hatch: metric auto (default), metric
  fixed in meters, imperial auto (default), and imperial fixed in feet.

Non-goals: per-project units, decimal-separator changes, inch fractions,
automatic radius/diameter units, DXF scaling, and any solver, domain, or schema
change.

### U1 acceptance

- `DisplayUnits`/`LengthPolicy` is a pure, Qt-free formatter with automatic and
  fixed metric/imperial policies, boundary tests, zero/negative handling,
  trimming, and table-unit selection.
- The Units preference stores the system and policy, maps existing
  `metric`/`imperial` values to automatic, and has EN/ES help.
- No scene, form, or report changes yet; the full existing gate stays green.

### U2 acceptance

- `build_scene` and `_Factory` accept `DisplayUnits`; dimension labels,
  summaries, scale bar, and insets use it.
- 28.5/144/435 MHz Moxon, 20 m dipole, and 435 MHz hexbeam scenes cover the
  automatic examples in the spec.
- The scale bar uses unit-aware candidate steps; the minimum-size layout and
  hidden-dimension strip still work; the small-dimension anchor tolerance is
  tightened.
- Existing fixed-unit tests and goldens remain stable; new auto tests are
  focused rather than regenerating every golden.

### U3 acceptance

- Every antenna-family editor uses `LengthFieldSpec` for range, step, decimals,
  suffix, and optional scale hint; no small feature inherits the global
  `0.1 m` minimum.
- Editable tables use one unit per table with the unit in the header; radius
  columns stay mm/in.
- Moxon height no longer inherits Qt's `99.99` maximum; 435 MHz hexbeam
  tip/feed gaps and element separation can be represented.
- Metric/imperial and auto/fixed switches preserve every physical value; field
  suffixes do not change mid-edit.

### U4 acceptance

- Optimization, family optimization, synthesis, parameter sweep, robustness,
  tolerance, design-from-frequency, feed-line, and related dialogs use the same
  policy.
- Every `length_bounds` caller is audited; per-field ranges replace global
  small-feature minimums.
- Plot axes, budgets, and table headers remain legible; EN/ES help covers the
  new unit presentation.

### U5 acceptance

- Construction-sheet design summary, wire schedule, BOM, feed/matching rows,
  and report tables use `DisplayUnits`; the title block states
  `Metric auto (mm/cm/m)` or the selected fixed/imperial policy.
- SVG/PNG/PDF figures follow the UI; CSV remains canonical meters/mm; DXF
  remains canonical meters with `$INSUNITS=6` and meter dimension text.
- HTML, native PDF, package, and CSV/DXF tests cover both automatic and fixed
  policies.

### U6 acceptance

- User guide and `CHANGELOG.md` describe the automatic policy, the fixed
  escape hatch, and the CSV/DXF canonical exception.
- EN/ES help coverage includes the Units preference and unit-bearing table
  headers.
- Light/dark and font-scaling QA covers the sketch, forms, and construction
  sheet; the full gate is green.

### Dependencies and order

U1 is the foundation. U2 and U3 may proceed in parallel after U1. U4 depends on
U3 because it shares the form helpers. U5 depends on U2 and U3 because it
embeds scenes and report rows. U6 closes the track after U2–U5.

Do not start any slice by adding a global current-units singleton, a
`UnitSystem.CM` value, frequency-based selection, or a per-cell table unit.
Those alternatives are rejected in ADR-0044.


## Dual-polarization Yagi family (implemented DP1–DP2 2026-12-01)

**Status:** planned; not started. **Priority:** DP1–DP3 P2, DP4 P3, DP5
P3/blocked. **Order:** DP1 → DP2 → DP3 → DP4 → DP5. **Release:** post-1.2; do
not start before the active site/exploration wave and the current bounded queue
close. **Architecture:** a new composed family, not a flag on
`YagiParameters`.

**Why this is a separate track.** The app can already generate a horizontal or
a vertical Yagi, but not both on one boom with two feeds. `YagiParameters`
produces one primary feed; `CustomAntennaParameters` has no additional
`Source`; and the NEC importer ignores extra `EX` cards. Two separate Yagi
designs can be compared, but they do not model the shared boom, mutual
coupling between polarizations, switching, or circular polarization.

The solver side is further along than the UI suggests: `AntennaModel` already
carries additional sources with amplitude and phase, the NEC writer emits one
`EX` per source, `SourceResult` exposes per-source V/I/Z/P, and `FarFieldPoint`
already stores axial ratio, tilt, polarization, and the `e_theta`/`e_phi`
components. `circular_metrics()` already derives axial ratio, sense, CP gain,
and cross-polar discrimination. The N-port antenna Y-matrix extraction and the
feed-network solver also exist. The gaps are a two-port/reference model, the
orthogonal geometry, a hybrid/relay feed, and the conductive boom.

ADR-0023 explicitly deferred dual/circular polarization until a two-port model
exists. DP1 must either satisfy that condition or record exactly which part of
it remains unavailable; it must not add a second ideal source and call it a
two-port model.

### Track decisions

1. **Composed family, not a flag.** Add a new
   `DualPolarizationYagiParameters` (final name may change) that holds one base
   `YagiParameters`, a longitudinal polarization spacing, a feed mode, and the
   ideal phase/amplitude. Do not add `dual_polarization` to `YagiParameters`.
   This follows the ADR-0049 precedent for the stacked Yagi.
2. **One geometry, two orthogonal copies.** Use one element table and copy it
   twice; do not maintain separate H and V element tables. CP balance depends
   on the copies being identical.
3. **Positive longitudinal spacing.** The two copies are separated along the
   boom by a small symmetric offset. Zero spacing is rejected: it would create
   wire crossings and coincident feed points. The offset is a construction
   approximation and must be visible in help and reports.
4. **One shared support.** The mast and optional guy set are built once for the
   whole antenna, behind the rear-most copy. Do not copy a mast per
   polarization.
5. **Modes are topology.** H, V, RHCP, LHCP, and a custom phase/amplitude mode
   are user choices, not optimizer variables. The base Yagi's polarization
   selects the primary copy where possible; the UI must label which port is
   primary.
6. **Ideal sources in DP2.** DP2 models the active antenna terminal or
   terminals with ideal voltage sources. It does not model a hybrid, a relay,
   a terminated inactive port, or a second feed line. CP pattern and axial
   ratio are valid for that forced excitation; the displayed SWR and realized
   gain remain primary-port values and must say so.
7. **No conductive boom in DP2.** The shared boom is a construction axis. The
   boom conductor, element mounts, and bonding are not modeled. This makes
   isolation and axial ratio optimistic, especially with an aluminum boom.
8. **Optimizer unavailable in DP2.** DP2 ships with an explicit unavailable
   reason because the current optimizer has no axial-ratio/CP-gain objective.
   DP4 adds the CP-aware descriptor; do not silently optimize the linear Yagi
   and present it as a CP result.
9. **Evidence C until a source exists.** The base Yagi evidence does not
   transfer to the crossed geometry, the feed, or the CP metrics. No satellite,
   axial-ratio, isolation, or gain guarantee is made.
10. **Schema 75 or the next free version.** The new family is additive. If
    another slice takes the next schema first, renumber DP2 at implementation
    time; do not reserve a version in code before the slice starts.

### DP1 — Spike and ADR (P2, S, 3–5 days)

**Status:** **complete 2026-12-01.** ADR-0060 is accepted. The spike ran 28
NEC2C cases for a 145 MHz NBS five-element crossed Yagi (collocated,
longitudinal 2/5/10 cm, vertical 2/5/10 cm; H, V, CP ±90°, and inactive-port
open/50 Ω). It selected symmetric longitudinal spacing (default 0.025 λ,
minimum 0.01 λ), the open inactive port, primary-port SWR, straight driven
elements, and evidence C. See
[`ADR-0060`](ADR/0060-dual-polarization-yagi.md) and
[`spikes/dp1-crossed-yagi-spike.md`](spikes/dp1-crossed-yagi-spike.md). No
production code or schema change.

**Goal:** settle the model before UI, schema, or production code. Produce an
accepted ADR and a short spike note; no production code.

**Questions the spike must answer:**

- **Port/reference semantics:** in H-only/V-only, is the inactive port open,
  shorted, or terminated in 50 Ω? In CP, is the reported SWR the primary
  antenna port or the hybrid input? What do realized gain and mismatch loss
  mean in each case?
- **Geometry:** symmetric longitudinal spacing, z-offset, or a split element at
  the boom? What is the minimum clearance? How much boom length and turning
  radius does each option add? Where does the shared mast sit?
- **Feed scope:** straight driven elements only in DP2? Are folded and
  beta/hairpin driven elements allowed? One transformer ratio for both ports,
  or per-port ratios? Gamma remains unavailable because NEC-2 is unreliable for
  close-spaced gamma assemblies.
- **CP convention:** which copy is source 1; what phase sign gives RHCP versus
  LHCP for the chosen boom direction; how amplitude/phase errors are exposed.
- **Evidence:** is there a traceable published crossed-Yagi design or
  measurement? If not, record C and define the measurement plan.
- **MVP boundary:** boom, hybrid, relay, second feed line, termination,
  per-port matching, CP optimizer, axial-ratio chart, and dual-band must each
  be explicitly in or out.

**Spike work:**

1. Build hand NEC decks for a 2 m crossed Yagi from the existing NBS/DL6WU base
   geometry.
2. Run at least three geometries: exact collocation, symmetric longitudinal
   offset, and a z-offset; sweep the offset at roughly 0, 2, 5, and 10 cm.
3. For each, run H-only, V-only, CP +90°, and CP −90°.
4. Record per-source Z, total pattern, axial ratio, sense, CP gain, XPD, and
   the change caused by the offset. Do not invent a reference gain or axial
   ratio.
5. Run a free-space symmetry check: H-only should match V-only rotated 90°;
   reversing the CP phase should flip the reported sense.
6. If feasible, compare the primary-port active impedance with a 50 Ω
   terminated inactive port and with a hand-built hybrid input. This is a
   diagnostic, not a reference.
7. Check that the chosen minimum spacing has no wire crossings or coincident
   source points and keeps the vertical copy above ground.

**Deliverables:**

- an accepted ADR (ADR-0060) that supersedes ADR-0023's dual/circular follow-up
  and records the rejected geometry, termination, and feed alternatives;
- a spike note with the decks, results, and chosen offset/clearance;
- an updated implementation boundary in this backlog and a short scope note
  for `docs/DOMAIN_MODEL.md` and `docs/ANTENNA_DESIGN_ESTIMATORS.md`;
- a decision matrix for DP2: geometry, mode set, allowed driven elements,
  transformer policy, and the exact limitation text.

**Acceptance:** ADR accepted; no production code or schema change; the chosen
geometry has no crossings at the declared spacing; the vertical copy clears the
ground; the SWR/realized-gain meaning is written down per mode; the evidence
level and measurement gap are explicit. If the spike shows that the offset
degrades CP unacceptably, stop and choose a different geometry before DP2.

### DP2 — First family slice (P2, L, 3–5 weeks)

**Status:** **done 2026-12-01** with **schema 75**. The family, canonical
geometry, persistence, catalog routes, inline editor, dialog, scene, reports,
optimizer-unavailable reason, and real `nec2c` tests are implemented. Full gate
with `NEC2C`: **5,038 passed, 1 skipped**; solver-marked integration: **199
passed**. Manual desktop QA passed on 2026-12-01; see
`docs/archive/qa/QA_PASS_2026-12-01_dp2.md`. The
hybrid, isolation, per-port powers, and CP system SWR remain DP3; the
conductive boom and measured validation remain DP5. See ADR-0060 and
`docs/spikes/dp1-crossed-yagi-spike.md`.

**Goal:** a usable dual-polarization Yagi family for H/V and CP exploration,
using the existing solver and ideal sources.

**Domain:**

- Add `DualPolarizationYagiParameters` with:
  - `yagi: YagiParameters` as the single base geometry;
  - `polarization_spacing_m` (> 0, default from DP1);
  - `feed_mode`: `horizontal`, `vertical`, `rhcp`, `lhcp`, or `custom`;
  - `phase_deg` (finite; default ±90° for the CP modes);
  - `amplitude_ratio` (> 0; default 1.0);
  - an explicit primary-polarization field only if the base Yagi's
    `polarization` cannot carry that meaning without ambiguity;
  - no new feed-network fields in DP2.
- `to_antenna()`:
  - copy the base Yagi twice with support disabled and
    `replace(..., polarization=...)`;
  - apply the DP1 offset in the family wire builder or an internal Yagi
    builder offset; do not write negative `position_m` into `YagiElement`,
    which rejects it. The symmetric `±polarization_spacing_m / 2` placement is
    allowed only if the offset is applied after element validation;
  - prefix wire IDs `h-` and `v-`; keep every wire ID unique;
  - add one primary feed on the active/primary copy;
  - add one additional `Source` only in CP/custom mode, with the configured
    amplitude and phase;
  - add the shared mast and guy set once, behind the rear-most copy;
  - add no splitter node, no transmission line, and no second feed line.
- Properties: boom length, lowest/highest tip, source phases, source amplitudes,
  turning radius, and a `source_polarizations` label mapping.
- Validation:
  - spacing at or above the DP1 minimum; zero rejected;
  - vertical-copy lowest tip above ground;
  - folded/beta-hairpin only if DP1 proved the clearance and transformer
    semantics; otherwise reject with a clear message;
  - `transformer_ratio` must be 1.0 unless DP1 defines a safe symmetric case;
  - unique wire IDs and source points;
  - supported element count and Yagi gross-frequency checks reused.
- Add the stable `ANTENNA_TYPE_DUAL_POLARIZATION_YAGI`, `antenna_type_for()`,
  family mapping (`AntennaFamily.YAGI`), template ID, and aluminum material
  default.

**Application:**

- Simulation spec: the standard ±5% generated sweep, aligned segmentation, and
  the normal far-field request. No feed network. Apply the base transformer
  ratio only if DP1 allows it for both ports.
- Estimator: reuse the Yagi estimator and preserve the dual-polarization
  fields; document that the crossed/CP version is a starting geometry, not a
  validated CP design. No new numerical reference.
- Comparison: reference height/ground from the base Yagi; feed mode is design
  context, not an optimized dimension.
- Optimizer availability: explicit unavailable reason (`optimize.unavailable.
  dual_polarization_yagi` or similar). The registry, field-coverage, budget,
  and Apply Best tests must see the reason; there is no fallback to the Yagi
  form.
- Band analysis: use the generic path; no family-specific batch code.

**Persistence:**

- New payload and domain mapping; schema 75; a
  metadata-only migration from 74 because existing designs do
  not change.
- Round-trip, schema-guard, container, and example/fixture refresh tests.
- Do not add the derived `AntennaModel` to the file; persist parameters only,
  as the other families do.

**UI:**

- Add a `DualPolarizationYagiForm`/dialog that embeds the existing Yagi editor
  and adds only the dual-polarization controls: mode, spacing, phase/amplitude,
  and primary polarization. Use `FormDialogFrame`/`SectionedForm`; actions stay
  outside the scroll; fit the 920×640 and 1366×768 guards.
- Add the catalog entry and both routes: **New Antenna** and **Change
  Template**. Add the main-window form stack, retranslate, get/set, unit
  conversion, and material-default branches.
- Geometry: draw the canonical H and V wires, distinguish the two sets in the
  legend/style without inventing a replacement shape, add the front view plus
  plan inset, semantic dimensions, default-view assertion, and wire schedule.
- Reports/BOM: design-summary rows for mode/phase/amplitude/spacing, one boom,
  two element sets, two driven elements, two balun/feed notes, and the visible
  limitations. Include the H/V/CP labels in the Sources table help.
- EN/ES help for every new field, section, mode, note, and limitation; update
  the help coverage manifest and run the help tests.

**Tests:**

- Domain: validation, spacing/clearance, ground clearance, duplicate source,
  mode/source count, H/V symmetry, CP phase, and persistence.
- Application: spec mapping, estimator, comparison, optimizer unavailable, and
  band analysis.
- Solver: real `nec2c` H-only, V-only, CP +90°, and CP −90°; two sources in CP;
  per-source results; axial ratio/sense; free-space H/V symmetry; no invented
  reference.
- UI: form/dialog, both catalog routes, main window, help coverage, layout,
  retranslate, units, scene contract/default/dimensions, and reports/BOM.
- Acceptance: full gate green; both catalog routes work; mode switching changes
  the sources and the displayed pattern; H/V show one source and CP shows two;
  the report states the primary-port/CP limitations; the schema round-trip
  passes.

**Out of scope for DP2 (must remain explicit):** conductive boom, hybrid,
relay, terminated inactive port, second feed line, per-port matching or
transformers, CP optimizer, axial-ratio chart, dual-band, gamma match, and
measurement validation.

**Visible limitations in DP2:**

- the boom is not modeled; isolation and axial ratio are optimistic, especially
  with an aluminum boom;
- the inactive port is open in H/V mode; a 50 Ω receiver/relay termination is
  not modeled;
- in CP mode, SWR is the primary antenna port under dual drive, not the hybrid
  input;
- realized gain is primary-port-based, not the system CP gain;
- the CP metrics are descriptive (DL9), not a validated circular reference;
- no satellite performance guarantee; evidence C.

**Risks:** the offset/clearance trade-off, UI surface, misleading SWR if the
labels are weak, and folded/hairpin scope creep. Mitigate with the DP1 decision
matrix, the out-of-scope list, and a visible limitations card.

**Implementation (2026-12-01):**

- `domain/antennas/dual_polarization_yagi.py` adds the composed family,
  canonical H/V builders, inactive-port split, CP/custom sources, spacing and
  ground-clearance validation.
- Schema 75 adds the payload, additive 74→75 migration, manifest/version
  support, and domain/payload round-trips.
- Catalog, inline editor, dialog, main-window stack, scene dimensions, design
  summary, construction sheet/BOM, evidence registry, and the explicit
  `optimize.unavailable.dual_polarization_yagi` reason are wired.
- Real `nec2c` coverage checks H mode (one source) and LHCP (two sources,
  finite per-port powers, axial ratio, CP gain, sense).
- Tests cover domain validation/symmetry/schema round-trip, 74→75 container
  migration, catalog routes, dialog/form, layout, units, retranslate, scene,
  reports/BOM, optimizer availability, and the real solver.

### DP3 — Two-port/quadrature-hybrid feed (P2, L, 2–4 weeks)

**Status:** **Done 2026-12-02; ADR-0061 accepted 2026-12-01; schema 76.** All
four phases are implemented: branch-line network, two-port antenna/Y/pattern,
schema/UI/reports, and deterministic branch-length/impedance tolerance corners.
The decision is a branch-line quadrature hybrid solved by the existing N-port
solver, with a two-port antenna model, internal isolated termination, two
internal feed lines, per-port matching/transformers, and explicit hybrid
isolation. No measured hybrid or relay S-parameters are modeled. Full gate
after phase 4: **5,099 passed, 1 skipped**; solver-marked integration: **202
passed**. See [`ADR-0061`](ADR/0061-quadrature-hybrid-feed.md).

**Goal:** make the CP system metrics meaningful: input SWR, isolation, per-port
powers, and feed losses.

**Work items:**

- Add a feed-network kind for the dual-polarization feed (for example
  `DUAL_POLARIZATION` or `QUADRATURE_HYBRID`), or generalize the existing
  feed-network abstraction if that is cleaner.
- **ADR-0061 chooses the branch-line quadrature hybrid**: four quarter-wave
  arms, an internal isolated-port termination, and a narrowband design
  frequency. The ideal black-box hybrid with direct phase/amplitude/isolation
  sliders is rejected for DP3.
- Extend the feed specification with two feed-line lengths, Z0, velocity
  factor, matched loss, per-port matching networks, per-port transformer
  ratios, hybrid design frequency, branch matched loss, and deterministic
  branch-length/impedance error corners. Do not add a scalar isolation loss or
  direct phase/amplitude correction sliders; isolation and imbalance are solved
  network results. Keep the existing project-level feed line as the primary
  input reference, not as a hidden second-port model.
- Ensure both antenna port locations are available to the Y-matrix extractor
  independent of the active display mode. Add a two-port builder with both
  driven elements continuous; do not use a single-source model for the
  two-port solve, and do not interchange it silently with the DP2 H/V
  split-open model.
- Extract the 2×2 antenna Y, solve the hybrid network, reconstruct the pattern
  with the solved port voltages, and report:
  - hybrid input impedance and SWR;
  - hybrid input-to-isolated-termination isolation;
  - H/V per-port powers, impedances, and coupling;
  - network loss, branch loss, and feed-line loss;
  - primary reference port.
- Add schema **76** (or next free), UI controls, EN/ES help, design summary,
  construction-sheet rows, and a limitation note for the branch-line hybrid.
- Tests: the hybrid S-matrix against the standard branch-line equations and a
  development-only scikit-rf cross-check; a NEC co-simulation cross-check; power
  balance including the isolated termination; input SWR/isolation; CP axial
  ratio/sense under an ideal lossless hybrid; branch-length/impedance error
  effects; real `nec2c` coverage.

**Acceptance:** CP system SWR and isolation are no longer reported as the
primary-port active values; H/V independent mode still works unchanged; the
reference port is visible in results and reports; the branch-line/narrowband
limitation is explicit; no measured hybrid or relay data is invented. The
hybrid input-to-isolated-port isolation and the H/V output coupling are named
separately; they are not the same quantity. The design-frequency/narrowband
limitation is shown like the Wilkinson mode.

**Out of scope:** measured hybrid/relay S-parameters, broadband coupled-line
hybrids, direct phase/amplitude/isolation sliders, a general arbitrary
S-parameter block, and satellite link-budget analysis.

### DP3P — Hybrid feed simulation performance and save-size follow-up (P1, S–M)

**Status:** DP3P1–DP3P5 implemented 2026-12-02; the track is complete.
**Priority:** P1/P3 as marked. **Order:** DP3P1 → DP3P2 → DP3P3 → DP3P4 → DP3P5.

**Diagnosis (2026-12-02):** reproduced with the 2 m crossed-Yagi design
(LHCP, branch-line hybrid, 145 MHz, 100-point 95–105% sweep, five planned
pattern snapshots). The hybrid wrapper currently reconstructs a full far field
at every sweep frequency. The pattern planner expected five snapshot patterns,
so the run and save payload are about twenty times larger than planned.

| Pattern step | Far-field points | Wall time | Peak RSS | Run JSON |
|---|---:|---:|---:|---:|
| 5° | 270,100 | 6.6 s | 290 MB | 111 MB (measured) |
| 2° | 1,647,100 | 30 s | 1.5 GB | ~680 MB (estimated) |
| 1° | 6,534,100 | ~1.5–2 min | several GB | ~2.7 GB (estimated) |

The attached project contained only the design, no saved run; the table comes
from reproducing that design with the same five-snapshot plan. The main causes:

- `HybridFeedSolver._solve_frequency()` clears `pattern_frequencies_hz` and
  leaves `far_field.enabled` on, so every single-frequency reconstruction
  computes a pattern instead of only the planned snapshots.
- `extract_antenna_y_matrices()` receives the original spec and also computes
  patterns for both Y-extraction runs, although only currents are needed.
- The project budget planner estimates five patterns, not 100, so it cannot
  warn before the oversized run is saved.
- Saving materializes the domain result, payload, JSON, and raw solver text;
  the oversized pattern list multiplies every stage.

**DP3P1 — Snapshot-aware hybrid/Wilkinson reconstruction (P1, S)**

- Add one shared helper for the reconstruction far-field decision:
  - pattern requested when `far_field.enabled` and the frequency is in
    `pattern_frequencies_hz`, or when the snapshot list is empty (legacy
    "pattern at every frequency" behavior);
  - use a 1e-6 Hz membership tolerance;
  - set the reconstruction `far_field.enabled` from that decision, clear
    `pattern_frequencies_hz`, and keep the single-frequency plan.
- Use it in `application/hybrid_feed.py` and `application/wilkinson_feed.py`.
- Tests:
  - `tests/unit/application/test_hybrid_feed.py`: 100-point fake sweep with
    five snapshots returns exactly five non-empty `far_field` results at those
    snapshots and 95 empty ones; no pattern-frequency validation error.
  - a new `tests/unit/application/test_wilkinson_feed.py` (or a direct helper
    truth-table test) covers the same rule for the stacked-Yagi wrapper;
  - empty snapshot list keeps the legacy all-frequency pattern behavior;
  - `far_field.enabled = False` yields no patterns;
  - `tests/integration/simulation/test_nec2c_hybrid_feed.py`: a small real
    three-frequency sweep with two snapshots has exactly two non-empty patterns.
- **Acceptance:** only planned snapshots carry far field; single-frequency and
  no-snapshot behavior is unchanged; result point count equals snapshots ×
  pattern counts.

**Implementation (2026-12-02):** `application/pattern_snapshots.py` adds
`reconstruction_far_field()`: far field is requested only when
`far_field.enabled` and the frequency is in `pattern_frequencies_hz` (1e-6 Hz
tolerance), or when the snapshot list is empty. The solver-reported frequency
is first mapped to the nearest plan-grid point, because `nec2c` prints five
significant digits (141.375 MHz comes back as 141.370 MHz). Both wrappers pass
it into the single-frequency reconstruction and keep the list cleared. A
100-point sweep with five snapshots now yields five pattern-bearing results and
95 impedance/
current-only results; non-snapshot points report no realized gain or
directivity. Unit coverage: the helper truth table, a 100-point hybrid fake
sweep, the Wilkinson fake sweep, disabled far field, and the legacy empty list;
a real `nec2c` three-frequency/two-snapshot regression covers the hybrid.
Gate: **5,109 passed, 1 skipped**; solver-marked integration: **203 passed**.
No container, schema, solver, or numerical-reference change.

**DP3P2 — Disable far field for Y-matrix extraction (P1, S)**

- In `application/feed_network_y.py`, run the driven extractions with
  `far_field=FarFieldRequest(enabled=False)` and
  `pattern_frequencies_hz=()`; the extractor only needs port currents.
- Tests:
  - a new fake-solver unit test captures the extraction specs and asserts
    `far_field.enabled is False` and an empty snapshot list for every run;
  - the extracted Y matrix, currents, and integration results are unchanged.
- **Acceptance:** no pattern cards or pattern parsing in Y extraction; identical
  matrices and no regression in the hybrid/Wilkinson solves.

**Implementation (2026-12-02):** `extract_antenna_y_matrices()` now replaces
the caller specification with `far_field=FarFieldRequest(enabled=False)` and
`pattern_frequencies_hz=()` for every driven run; only port currents are
consumed. A recording fake asserts the driven specs, the absence of far field
in the results, and the unchanged Y matrix. The real NEC hybrid, Wilkinson, and
network Y-matrix regressions pass unchanged. Gate: **5,112 passed, 1 skipped**;
solver-marked integration: **203 passed**. No solver, domain, schema, pattern,
or numerical-reference change.

**DP3P3 — Post-run pattern-size audit and warning (P2, S)**

- After the run, compare actual far-field points and raw-text bytes with the
  planned snapshot count and the project budget. Emit a structured
  `solver.pattern_budget_exceeded` warning (with actual/planned counts and
  estimated bytes) instead of silently producing a multi-GB run.
- Tests:
  - a synthetic result with 100 patterns against a five-snapshot plan warns;
  - a five-snapshot result does not warn;
  - a disabled-pattern result does not warn;
  - the diagnostic is translated in EN/ES.
- **Acceptance:** oversized pattern runs are visible in Diagnostics and the
  pre-save flow before the user writes the project.

**Implementation (2026-12-02):** `application/pattern_audit.py` returns a
`PatternRunAudit` with the planned and actual pattern counts, actual far-field
points, the calibrated project-size estimate, the compressed estimate, and the
raw solver-text bytes. The warning fires when the actual pattern count exceeds
the plan, the compressed estimate exceeds the 24 MiB per-run budget, or the
estimated run entry exceeds the 64 MiB entry limit. The
message carries the actual/planned counts, estimated size, and raw-text size;
the UI translates it through `diagnostic.solver.pattern_budget_exceeded` in
EN/ES. `RunSimulation` appends the diagnostic to the returned result, so it
reaches Diagnostics and the persisted run before the save flow. Tests cover an
oversized 100-pattern/five-snapshot result, a planned five-snapshot result, a
disabled pattern, an empty result, the budget-only case, the use-case
integration, and both translations. Gate: **5,120 passed, 1 skipped**;
solver-marked integration: **203 passed**. No solver, domain, schema, or
numerical-reference change.

**DP3P4 — Performance and save-size benchmark record (P2, S)**

- Add a development-only benchmark (not a timing assertion) over this design at
  1°/2°/5° and 21/51/100 points. Record elapsed time, peak RSS, run JSON size,
  and saved container size; include the five-snapshot count.
- Add the results to a short spike/QA note and index it in `docs/README.md`.
- Tests: reuse the small unit/integration regressions; no wall-clock threshold
  in CI.
- **Acceptance:** a documented before/after table proves the snapshot fix,
  identifies whether 5°/100 points fits the existing container budget, and
  gives the recommended pattern-step warning for fine-resolution hybrids.

**Implementation (2026-12-02):** `scripts/benchmark_hybrid_feed.py` runs each
case in a separate process and records elapsed time, peak RSS, the exact run
entry size, the written one-run container size, raw solver text, pattern
counts, and far-field points. `snapshot` mode uses the five planned snapshots;
`every-frequency` mode keeps the legacy empty snapshot list as a lower-bound
before case. At DP3P4 time: 5°/100 fits (1.30 MB container, 5.6 MB run entry,
2.0 s, 156 MB); 2°/100 fits but is heavy (5.64 MB, 24.8 MB, 3.1 s, 493 MB);
1°/five snapshots is unsaveable because the run entry is 92.8–97.3 MB, over
the 64 MiB entry limit. DP3P5 later reduced those to 0.92 MB/4.0 MB/1.0 s/
116 MB, 5.25 MB/23.1 MB/1.9 s/452 MB, and 91.0–91.1 MB. The legacy 5°/100 case
produces 100 patterns, 270,100 points, 6.0 s, 1.44 GB, and a 77.0 MB run
entry. The same measurements exposed two follow-up defects: `nec2c` reports
five significant digits, so snapshot matching now maps the reported frequency
to the plan grid, and the pattern audit now also warns when the estimated run
entry exceeds the 64 MiB limit. The full table and recommendation are in
[`HYBRID_FEED_PERFORMANCE.md`](HYBRID_FEED_PERFORMANCE.md). No timing
assertion is added to CI. Gate: **5,121 passed, 1 skipped**; solver-marked
integration: **203 passed**.

**DP3P5 — Evaluate circuit-only results at non-pattern frequencies (P3, M, optional)**

- For frequencies with no pattern request, build impedance/SWR/source powers
  and loss fields from the extracted Y and `FeedNetworkSolution` without a NEC
  reconstruction. Keep NEC reconstruction for pattern snapshots and for any
  frequency where wire currents are explicitly required.
- Tests:
  - compare the circuit-only `FrequencyResult` with the current NEC result at
    three frequencies for impedance, SWR, source powers, and losses;
  - pattern frequencies still reconstruct the pattern from NEC;
  - the UI clearly states when wire currents are unavailable.
- **Acceptance:** measured speedup with no change to pattern-bearing results;
  reject the optimization if currents or result semantics regress.

**Implementation (2026-12-02):** `AntennaYMatrix` now carries the port
tag/segment metadata from the driven extraction. When a frequency has no
pattern request, both wrappers build the `FrequencyResult` from the extracted Y
and the feed-network solution with the same power scale as the reconstruction
path, without a NEC run. The result keeps impedance, SWR, source powers, and
loss fields; wire currents and gain are empty, and the Currents tab states that
these frequencies use the circuit solution. The contract has no explicit
wire-current consumer beyond the UI plot, so no reconstruction is retained for
currents. Measurements: 5°/100 fell from 2.0 s/156 MB/5.6 MB to 1.0 s/116 MB/
4.0 MB; 2°/100 from 3.1 s/493 MB/24.8 MB to 1.9 s/452 MB/23.1 MB. Tests compare
the circuit-only points with the legacy reconstruction on the same mesh:
impedance, SWR, and losses within 1e-6, normalized source powers within 1%,
and pattern-bearing points unchanged. Gate: **5,125 passed, 1 skipped**;
solver-marked integration: **204 passed**. See
[`HYBRID_FEED_PERFORMANCE.md`](HYBRID_FEED_PERFORMANCE.md).

**Track acceptance:** the 2 m hybrid design at 5°/100 points completes and saves
without the multi-GB spike; only the planned snapshots carry patterns; H/V
ideal modes, single-frequency simulations, and existing Wilkinson behavior are
unchanged. **Out of scope:** changing the default pattern resolution, PF3 lazy
loading, raising container limits, or inventing measured hybrid data.

### DP4 — CP-aware optimizer and axial-ratio presentation (P3, M, 2–3 weeks)

**Status:** done 2026-12-02.

**Goal:** optimize the crossed Yagi for circular polarization rather than only
linear SWR/gain.

**Work items:**

- Add a family descriptor with the base-Yagi geometry variables plus spacing,
  phase, and amplitude. The feed mode is topology and stays fixed.
- Add objectives/constraints for CP gain, axial ratio at the beam
  center/peak, SWR at the hybrid input (from DP3), and front-to-back. Keep
  ground clearance and minimum spacing as hard constraints.
- Implement Apply Best through the dual-polarization adapter, determinism,
  field coverage, budget, constraint, and solver-QA tests.
- Add an axial-ratio-versus-angle view and a CP-gain overlay using the existing
  stored far-field data; do not add a second solver path.
- State that the objective is model-relative and the CP metrics are
  descriptive; do not claim a validated satellite gain.
- Tests: synthetic perfect-circular and linear cases, phase/amplitude
  imbalance, offset sensitivity, determinism, Apply Best, and one real `nec2c`
  case.

**Out of scope:** conductive boom, measured hybrid, satellite link budget, and
absolute CP-gain validation.

**Implementation (2026-12-02):** the dual-polarization
descriptor reuses the base-Yagi length/gap/height/taper validation and adds the
H/V spacing plus custom amplitude/phase variables. `MAX_CP_GAIN` and
`MIN_AXIAL_RATIO` are objectives; the scoring extracts axial ratio and CP gain
from the stored far field with the existing `circular_metrics`. The registry,
the family dialog objective list, and the Apply Best adapter include the
family; the feed mode and hybrid network stay fixed. Tests cover perfect and
linear synthetic patterns, spacing-driven CP optimization with determinism and
Apply Best, field coverage, the registry, and one real `nec2c` run.
Gate: **5,144 passed, 1 skipped**; solver-marked integration: **205 passed**.
The Pattern tab adds a Polarization view with azimuth/elevation axial-ratio
cuts and a 3 dB reference, plus a CP-gain overlay on the 2D gain cuts; both
use the stored far field. No boom or measured-hybrid claim.

### DP5 — Conductive boom and crossed-Yagi validation (P3/blocked, XL)

**Goal:** close the main physical gap or keep it explicitly unavailable.

**Work items:**

- Depend on the DL5 boom ADR/spike and on a traceable measurement or published
  crossed-Yagi reference.
- Model the boom tube, element mounts, and bonding as conductors, or document
  why the bounded wire model cannot represent them. This is a geometry and
  electromagnetic change, not a scalar "boom correction".
- Validate isolation and axial ratio against the reference. If no source or
  measurement exists, keep the item blocked and keep the DP2 limitation
  visible; do not invent a correction factor.
- Consider a non-conductive-boom guidance path for users who need better
  polarization purity before DP5 exists.

**Acceptance:** a traceable reference or measurement is reproduced within its
stated tolerance, or the item remains blocked with the limitation visible. No
satellite-ready claim before this closes.

### Track acceptance and documentation

Each slice must leave the full gate green and update the documents that its
behavior changes:

- `docs/DOMAIN_MODEL.md`, `docs/ANTENNA_DESIGN_ESTIMATORS.md`,
  `docs/EVIDENCE_AUDIT.md`, `docs/VALIDATION_PLAN.md`,
  `docs/GEOMETRY_PRESENTATION.md`, `docs/USER_GUIDE.md`, `docs/STATUS.md`,
  `docs/ROADMAP.md` (product scope), and `CHANGELOG.md`.
- The DP2 family must satisfy the `docs/GEOMETRY_PRESENTATION.md` Definition of
  Done for a new family, including the scene contract, default view, catalog
  routes in both New Antenna and Change Template, wire schedule, and layout
  guard.
- The DP2 family must satisfy the `docs/ANTENNA_DESIGN_ESTIMATORS.md`
  Definition of Done for a new estimator entry, even when it reuses the Yagi
  estimator.
- The DP2 optimizer entry must satisfy ADR-0026: either a descriptor with
  field coverage, budget, constraints, determinism, Apply Best, and solver QA,
  or an explicit unavailable reason with a visible explanation. DP2 chooses the
  explicit reason; DP4 replaces it with the CP-aware descriptor.
- ADR-0023's dual/circular restriction must be explicitly superseded or
  narrowed by DP1's ADR. Do not leave two contradictory decisions.

### Risks and mitigations

| Risk | Mitigation |
|---|---|
| The CP SWR is mistaken for the hybrid input SWR | Label it in DP2; make DP3 the release gate for a trustworthy CP system SWR |
| The unmodeled boom makes isolation/axial ratio optimistic | Visible limitation; prefer a non-conductive boom; DP5 for a conductor model |
| The longitudinal offset is mistaken for exact collocation | Expose the spacing; reject zero; document the construction approximation; DP1 spike compares options |
| The CP metrics are treated as validated gain | Evidence C; descriptive CP label; no satellite performance claim; DP5/measurement for validation |
| Scope creep into hybrid, relay, boom, dual-band, and optimizer | DP2 out-of-scope list; DP3/DP4/DP5 are separate slices |
| The family surface breaks an exhaustive registry | Add domain/UI/optimizer/simulation-spec/registry tests at DP2; no fallback to the Yagi form |
| Folded/hairpin driven elements and per-port transformers are under-specified | DP1 decides; otherwise DP2 allows straight driven elements only |
| The second port's feed line is silently ignored | Keep the project feed line on the primary input; state the second port is ideal until DP3 |

### Effort and order summary

| Slice | Priority | Size | Depends on | Outcome |
|---|---|---|---|---|
| DP1 | P2 | S (3–5 days) | post-1.2 decision | Accepted ADR, spike evidence, MVP boundary |
| DP2 | P2 | L (3–5 weeks) | DP1; schema | Usable H/V/CP family, scene, reports, schema; ideal sources only |
| DP3 | P2 | L (2–4 weeks) | DP2; ADR-0054 | Done: hybrid input SWR, isolation, per-port powers, feed lines, tolerance corners |
| DP4 | P3 | M (2–3 weeks) | DP3 | CP-aware optimizer and axial-ratio view |
| DP5 | P3/blocked | XL | DL5; DP3; reference | Conductive boom or explicit permanent limitation; validation |

The P2 path (DP1–DP3) is roughly **6–10 weeks** of focused work for one
developer familiar with the codebase. DP4 adds **2–3 weeks**. DP5 is a separate
XL effort and should not be promised as part of the initial family.

### Likely files

- New domain module: `src/antennadesk/domain/antennas/dual_polarization_yagi.py`.
- Domain registration and helpers: `design.py`, `family.py`, `footprint.py`,
  `dimensions.py`, `design/estimators.py`, `design/evidence.py`,
  `design/comparison.py`, `design/feed_balance.py`,
  `design/feed_connection.py`.
- Optimizer: `domain/optimization/registry.py` and a new family descriptor.
- Application: `application/simulation_specs.py`; a new dual-polarization feed
  solver or a generalization of `application/wilkinson_feed.py`; reuse
  `application/feed_network_y.py`.
- Persistence: `persistence/schema.py` and `persistence/constants.py`.
- UI: `ui/catalog.py`, a new dialog/form pair, `ui/main_window.py`,
  `ui/geometry/builder.py`, `ui/geometry/views.py`, `ui/pattern_orientation.py`,
  `ui/optimization_adapters.py`, `ui/i18n.py`, `ui/help.py`.
- Reporting: `reporting/design_summary.py`, `construction_sheet.py`,
  `construction_package.py`, `csv_export.py`.
- Tests: new domain, persistence, application, integration/`nec2c`, UI,
  geometry, reporting, and help tests, plus the existing exhaustive registry
  and catalog-routing guards.
- Docs: the ADR, spike note, user guide, domain model, estimator guide,
  evidence/validation, geometry presentation, status, roadmap, and changelog.

## Optional high-fidelity solver track (MW1–MW8, planned 2026-12-01)

**Status:** implemented 2026-12-07; MoMWire is experimental, optional, and
eligible for the next release. MW3 is waived, so there is no accuracy claim.
**Priorities:** P1 for the ADR and spikes, P2 for the experimental MVP, P3 for
maintenance. **Owner approval:** given 2026-12-01 for a gated evaluation, not
for a wholesale migration.

**Motivation:** the 2026-12-01 evaluation found that MoMWire 0.100.0 with the
Galerkin `bs2`/`sg` bases is numerically consistent with a published
corrected-MININEC gamma model, agrees with `nec2c` on free-space and
finite-ground gain within about 0.1 dB, parses the project's NEC-2 decks
(including `LD`, `TL`, `EK`, and multiport), and can feed the existing parser
and normalizer. The NEC-2-compatible `sinusoidal` basis reproduces `nec2c`, so
the basis choice is part of the solver contract. See
[`spikes/momwire-solver-evaluation.md`](spikes/momwire-solver-evaluation.md).

**Evidence:** B for the published model/reference comparisons; no A-level
measurement is recorded. The finite-ground cross-engine agreement is
consistency, not an independent measurement. MW3 is **waived** (no traceable
measurement is available), so the solver stays evidence B and experimental;
any "high accuracy" claim remains prohibited.

**Scope:** an optional, application-level experimental solver that reuses the
existing NEC deck writer, parser, and normalizer. `nec2c` remains the default.
The track does not replace `nec2c`, does not add a per-antenna solver
preference, and does not change the gamma work: the gamma equivalent network is
a separate product path. A full-wave gamma option may be evaluated after MW6,
but it is not part of this track.

**Non-goals:** no default solver switch; no solver mixing inside one
optimization, comparison, or result; no silent fallback; no per-family or
per-antenna solver preference; no "high accuracy" label while MW3 is waived;
no promotion without a measured reference; no new canonical model translation
beyond the existing NEC deck path.

**Naming and claims:** while MW3 is waived, the UI and reports say
**"MoMWire (experimental)"** and record the basis and version. MW7 may ship the
experimental option but cannot remove the label or claim high accuracy. The
solver choice is an application-level preference (`nec2c` default, MoMWire
experimental) with capability gating per model/spec; an unsupported feature
disables the option or returns an explicit diagnostic.

### MW1 — Solver strategy ADR and evidence contract

**Status:** done 2026-12-07. **Priority:** P1. **Depends on:** owner approval
(given). **Size:** S. See [`ADR-0063`](ADR/0063-solver-strategy-and-evidence.md).

Write an ADR that fixes the policy before any adapter code:

- `nec2c` remains the default; MoMWire is an opt-in experimental solver.
- The preference is application-level, not per antenna. Record solver name,
  version, basis, and engine in the simulation result and report.
- Capability gating is per canonical model/spec, not per family. If a model or
  spec uses an unsupported feature, the solver is unavailable or the run fails
  visibly; never fall back silently.
- No solver mixing: an optimization, comparison, or report uses one solver.
  Switching solvers invalidates saved comparisons and must be explicit.
- Evidence levels and naming: B while MW3 is waived; A requires a measured
  reference. No promotion or accuracy claim without a reopened MW3.
- Kill criteria: if MW2/MW4/MW5 fail, close the track as a dev-only
  cross-engine and keep MoMWire out of production.

**Acceptance:** ADR accepted, backlog and roadmap cross-linked, no production
code, no dependency change.

### MW2 — Cross-engine regression benchmark

**Priority:** P1. **Depends on:** MW1. **Size:** M.

Build a dev-only harness that generates decks with `write_nec2_input` and runs
`nec2c` and MoMWire on identical input. Cover at least:

- dipole, folded dipole, NBS Yagi, Moxon, full-wave loop, log-periodic,
  trap dipole, and a finite-ground dipole/vertical;
- stacked-Yagi ideal multiport and network/`TL` modes;
- `LD 5` conductor losses and `EK`;
- the Cebik gamma benchmark and the published Moxon/NBS references.

Record Z, upper-hemisphere maximum gain and takeoff angle, AGT (free space),
runtime, and any refusal. Define metric-specific tolerances in the ADR or the
harness; do not hide a difference behind an average. The harness must skip
cleanly when MoMWire is absent and must not become a production dependency.

**Acceptance:** deterministic results; published references within the agreed
tolerance; known differences (for example folded/loop impedance and the
Galerkin/NEC basis split) recorded; no production code path uses the harness.

### MW3 — Measured validation gate

**Priority:** P1, **waived 2026-12-07**. **Depends on:** MW1.
**Size:** M.

**Status 2026-12-07:** no traceable measurement is available and none is
planned. MoMWire stays experimental and no "high accuracy" claim is made. This
does not block MW6 or the experimental MW7 review; the requirements below
remain the template if a measurement appears later.

Obtain at least one measured ground case (dipole or vertical over known soil)
and one measured gamma/close-spaced case. Compare impedance, gain, takeoff
angle, and SWR with the measurement conditions and uncertainty; record the
reference plane, soil data, and instrument. If no measurement is available,
the solver remains experimental and no "high accuracy" claim is made. A
published model is not a substitute for this gate.

**Acceptance:** measurement record with source, conditions, uncertainty, and
tolerance; pass/fail decision in the ADR/evidence audit. If it fails or stays
waived, MW7 does not promote the solver.

### MW4 — Process lifecycle and concurrency spike

**Priority:** P1. **Depends on:** MW1. **Size:** M.

Compare four designs on the same decks:

1. subprocess per run (safe, simple, about 0.5 s startup);
2. resident MoMWire process per worker (fast, cancellable, timeout by process
   termination);
3. in-process drop-in with a global lock and one pinned basis;
4. direct solver API with an explicit cancellation/timeout design.

The spike must reproduce the known mixed-basis race (2/160 wrong results in the
current in-process drop-in), prove cancellation and timeout, exercise the
parallel optimizer path, and check Windows console/no-console behavior and
process crash recovery. It must not rely on the drop-in's process-global engine
for mixed bases.

**Acceptance:** a chosen architecture with measured startup/solve/cancel
behavior, a written failure record for the rejected options, and an ADR
amendment if the chosen design differs from the existing `nec2c` subprocess
model.

### MW5 — Packaging, licensing, and CI spike

**Priority:** P1. **Depends on:** MW1. **Size:** M.

Evaluate the cost of an optional dependency:

- PyPI/wheel availability and C++ accelerator variants on Linux, Windows, and
  macOS; `libomp`/runtime requirements;
- PyInstaller/desktop bundling, NumPy/SciPy size, and startup impact;
- MIT compatibility and third-party license notices for the wheel and
  accelerators;
- an optional dependency group (`solvers` or equivalent) that does not force
  MoMWire on every install;
- CI matrix and a Dependabot/Renovate proposal.

**Acceptance:** a buildable optional extra on the supported platforms, measured
size delta, license audit, and a documented update-automation recommendation.
If the packaging cost is unacceptable, the track stops before MW6.

### MW6 — Optional MoMWire solver MVP (experimental)

**Priority:** P2. **Depends on:** MW2, MW4, MW5. **Size:** L.

**Status 2026-12-08:** delivered on Linux and Windows (0.16.2; see
[`MOMWIRE_ADAPTER.md`](MOMWIRE_ADAPTER.md) and
[`MOMWIRE_BUNDLE.md`](MOMWIRE_BUNDLE.md)). The adapter and application
preference are documented in [`MOMWIRE_ADAPTER.md`](MOMWIRE_ADAPTER.md).

Implement the optional solver behind an explicit application-level setting:

- adapter implementing the existing solver port; reuse `write_nec2_input`,
  `parse_nec2_output`, and `normalize_nec2_result`;
- fixed `bs2` basis in the first slice; no basis selector;
- the process lifecycle chosen in MW4, with cancellation, timeout, and
  diagnostic handling;
- capability gating per model/spec and a visible "experimental" label;
- solver/basis/version metadata in results, reports, and exports;
- no default change, no silent fallback, no per-antenna preference;
- UI/i18n/help coverage and tests for unsupported models, solver switching,
  comparisons, and optimizer behavior.

**Acceptance:** default `nec2c` path unchanged; optional path works on the MW2
matrix; unsupported features fail visibly; cancellation and timeout pass;
parallel optimizer tests pass with one basis; full project gate green. Evidence
B; no "high accuracy" claim.

### MW7 — Experimental release gate and evidence closure

**Priority:** P2. **Depends on:** MW6. MW3 is required only for the promotion
branch, which is unavailable while the measurement is waived. **Size:** M.

**Status 2026-12-07:** complete. The decision is to keep the solver
experimental and make the optional adapter eligible for the next release; see
[`MW7_EXPERIMENTAL_REVIEW.md`](MW7_EXPERIMENTAL_REVIEW.md).

Review the optional experimental adapter, the cross-engine matrix, optimizer
performance, reports/UX, and maintenance cost. Decide one of:

- keep the solver experimental (the expected outcome);
- keep it as a cross-engine/validation tool only;
- close the track.

Promotion to an optional "high fidelity" mode (still not the default) requires
a reopened MW3 with measured evidence and a documented performance budget. It
is not part of the experimental release and cannot be claimed while MW3 is
waived.

**Acceptance:** evidence audit updated with the MW3 waiver; release/QA notes;
explicit keep-experimental, tool-only, or close decision; no accuracy claim;
no promotion without MW3.

### MW8 — Dependency maintenance and update automation

**Priority:** P3. **Depends on:** MW6. **Size:** S.

**Status 2026-12-07:** complete. The version range, Python 3.12+ gate,
Dependabot group, advisory CI jobs, 0.102.0 verification, and rollback policy
are recorded in [`MW8_DEPENDENCY_POLICY.md`](MW8_DEPENDENCY_POLICY.md).

Define the version policy and update workflow:

- pin a compatible MoMWire range; keep the optional extra separate from core;
- Dependabot (pip ecosystem) and/or Renovate for the optional/dev dependency;
  verify `uv.lock` support before relying on it;
- require cross-engine tests and packaging checks on every update; no
  auto-merge;
- watch upstream API, wheel, accelerator, and license changes;
- document the fallback to `nec2c` if an update is incompatible.

**Acceptance:** an update PR changes the lockfile, passes the cross-engine
matrix, rebuilds the optional package, and leaves the default `nec2c` path
green. Dependabot/Renovate configuration is recorded; no automatic merge.

### Gate, ADRs, tests, and decision rules

**Gate after MW1–MW5:** only if the reference matrix, measured gate decision
(MW3 or the documented waiver), process lifecycle, packaging, and CI are
acceptable does MW6 start. If any of those fail, the track closes as a dev-only
cross-engine; MoMWire stays in the dev/test environment and the gamma equivalent
network remains the product path.

**ADRs to write or amend:**

- MW1: optional solver strategy, application-level preference, capability
  gating, evidence/claims, kill criteria.
- MW4: process lifecycle, cancellation/timeout, and concurrency policy if it
  differs from the existing subprocess adapter.
- MW6: adapter/result metadata and capability matrix if the implementation
  departs from the existing NEC adapter contract.

**Tests and spikes to register:**

- cross-engine regression harness and published-reference tests (MW2);
- measured ground/gamma record (MW3; deferred by the 2026-12-07 waiver);
- cancellation, timeout, mixed-basis, parallel-optimizer, Windows, and crash
  recovery tests (MW4);
- optional-extra packaging and license checks (MW5);
- adapter/parser/normalizer, capability gating, solver switching, reports, and
  UI/help tests (MW6);
- dependency-update CI and packaging rebuild (MW8).

**Dependabot:** MoMWire is MIT and available on PyPI. If MW6 adds it as an
optional extra, Dependabot's pip ecosystem can update it when the manifest is
supported; `uv.lock` support must be verified, with Renovate as the fallback.
Updates must run the cross-engine matrix and packaging checks and must not
auto-merge. Dependabot does not cover C++ wheel/platform or PyInstaller risk.

## Parallel solver workers (PW1–PW5, planned 2026-12-08)

**Status:** PW1–PW5 implemented, CI-verified, and published in 0.17.0
(2026-12-08); desktop timing is not planned. **Priority:** PW1–PW3 P1;
PW4–PW5 P2. PW1 can run
alongside UX63; PW2–PW3 should land before the next optimization-performance
release, after UX63–UX65 so the optimizer dialog layout is stable.

**Trigger:** the 0.16.2 Windows check confirmed the accelerator fix, but a
family optimization still runs one MoMWire worker on one core. The family
optimizer already exposes `parallel_workers` and `OptimizeAntenna` batches
candidate evaluations through `ThreadPoolExecutor`; `AnalyzeBands` has the
same pattern. The adapter is the remaining bottleneck: `MoMWireSolver` owns one
resident worker behind one `threading.Lock`, so concurrent calls serialize.
MW4's lifecycle spike already measured four workers handling 16 light decks in
0.63 s, but MW6 shipped one worker. The UI control therefore exists but cannot
produce parallel MoMWire solves today.

**Goal:** make the worker budget real, bounded, deterministic, and visible for
every solver that can run independent evaluations. Do not change a solver
result, the default solver, schema, project format, report, or numerical
reference.

**Non-goals:** no network/distributed execution; no GPU; no parallelizing one
MoMWire solve across processes (that would change the solver algorithm); no
per-antenna worker preference; no silent auto-tuning; no new runtime dependency;
no accuracy claim.

| Order | ID | Priority | Depends on | Deliverable |
|---|---|---|---|---|
| 1 | PW1 | P1 | none | Worker-budget contract, engine capabilities, and ADR-0064 |
| 2 | PW2 | P1 | PW1 | Bounded MoMWire resident-worker pool |
| 3 | PW3 | P1 | PW1; PW2 soft | Shared deterministic evaluation scheduler |
| 4 | PW4 | P2 | PW2, PW3; UX64 | Engine-aware UI and diagnostics |
| 5 | PW5 | P2 | PW2–PW4 | Benchmark, cross-platform QA, and closure |

### PW1 — Parallel solver execution contract and ADR (P1, S–M)

**Status:** implemented 2026-12-08; ADR-0064 accepted. **Depends on:** none.
**Effort:** S–M (2–3 days, including the ADR).

**Scope:**

1. Inventory the current parallel paths and write it into the ADR:
   - `OptimizeAntennaCommand.parallel_workers` and `AnalyzeBandsCommand`
     (1–8, `ThreadPoolExecutor`);
   - `ui/parallelism.py` (default `min(4, CPU−1)`, UI range 1–4);
   - `Nec2cSolver` (one process per run, no shared mutable state);
   - `MoMWireSolver` (one resident worker behind `_lock`, serialized);
   - `TaskRunner` (one Qt worker thread per top-level task).
2. Define the contract:
   - **What the number means:** simultaneous independent solver runs, not
     threads, cores, or OpenMP threads.
   - **Engine capability:** a narrow `SolverParallelism` value (for example
     `max_parallel_runs`, `kind`, `threads_per_worker_hint`) exposed by an
     adapter; keep `AntennaSolver.run` unchanged. The adapter must report
     whether the requested count is effective.
   - **Bounds:** keep the internal 1–8 cap and the UI 1–4 cap; default remains
     `min(4, CPU−1)`. No unbounded process creation.
   - **MoMWire:** N independent resident workers; **nec2c:** N independent
     processes; no `ProcessPoolExecutor` over domain models and no pickling.
   - **Thread budget:** for N > 1, set `MOMWIRE_THREADS=1` for each worker in
     the first slice (and keep `OMP_NUM_THREADS`/`OPENBLAS_NUM_THREADS`
     consistent); document that Windows OpenBLAS cannot shrink after start.
     Benchmark 1/2/4 before considering a larger per-worker count.
   - **Determinism:** results, progress, candidate indices, and the optimizer
     seed are independent of N; batches are collected in submission order.
   - **Cancellation:** shared `CancelToken`; stop scheduling, cancel queued
     futures, terminate in-flight workers/processes, and never promote a
     partial result to best.
   - **Lifecycle:** `close()` closes every worker, is idempotent, wakes
     waiters, and uses bounded waits; no orphan process; Windows
     `creation_flags()` on every spawn.
   - **Failure isolation:** one crashed worker/candidate does not poison the
     pool or the other candidates; the failure is visible as a structured
     diagnostic.
   - **Memory:** document the per-worker RSS and add a visible limit/warning
     rather than letting N scale without bound.
3. Write and accept ADR-0064. UX63 reserves ADR-0065; allocate the
   final number at implementation if that changes. Record the rejected
   alternatives: one process relying only on OpenMP threads, a generic
   `ProcessPoolExecutor`, unbounded lazy workers, and silently clamping the
   user's request.
4. This item changes no solver call path beyond capability metadata and
   validation; implementation starts in PW2/PW3.

**Tests:**

- Unit tests for the capability contract: valid counts 1–8, UI clamp 1–4,
  default `min(4, CPU−1)`, and a serial adapter reporting `max_parallel_runs=1`.
- Contract tests that `parallel_workers=1` is sequential and >1 is bounded;
  extend the existing optimizer/band tests rather than duplicating them.
- An architecture guard/test that the only eval executor is the shared
  scheduler and that `QThread`/`moveToThread` stay behind `TaskRunner`.
- Documentation-truth/help checks for the ADR and the worker-count text.

**Acceptance:** the ADR is accepted, the inventory is complete, and every
engine's effective parallelism can be queried without running a solve. No
schema, project, report, or numerical change.

**Likely files:** `docs/ADR/0064-*.md`,
`src/antennadesk/application/ports/antenna_solver.py`,
`src/antennadesk/domain/simulation/solver.py`,
`src/antennadesk/ui/parallelism.py`, and the existing optimizer/band tests.

**Risk:** low; the main risk is inventing a second abstraction over the solver
port. Keep the seam optional and small.

### PW2 — MoMWire resident worker pool (P1, L)

**Status:** implemented 2026-12-08. **Depends on:** PW1. **Effort:** L
(4–6 days).

**Scope:**

1. Replace `MoMWireSolver._worker` + `_lock` with a bounded
   `_WorkerPool`/queue of `_ResidentWorker` instances:
   - lazy start up to the configured maximum; warm reuse after the first deck;
   - one deck per worker at a time; fair checkout/checkin with a timeout and
     cancellation;
   - per-worker stderr ring; version/basis consistency across workers;
   - discard and replace a dead/crashed worker; the next run gets a fresh one;
   - `close()` closes every worker, wakes queued callers, and is idempotent.
2. Keep the default pool size **1**, so the current adapter semantics and all
   existing tests remain valid. Add the configuration seam chosen in PW1.
3. Pass a per-worker thread budget before `Popen` (`MOMWIRE_THREADS`,
   `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` as decided in PW1) and keep
   `creation_flags()` so Windows never flashes a console.
4. Failure behavior:
   - a deck that times out/cancels kills only its worker; the pool remains
     usable;
   - a worker that exits between decks is replaced on the next checkout;
   - a startup/version failure is a structured `SolverNotAvailable` or
     execution diagnostic, not a silent retry loop.
5. Do not change `_resident_body`, `NX` framing, parser, normalization,
   timeout semantics, or the pinned `bs2` basis.

**Tests:**

Extend `tests/unit/simulation/test_momwire_solver.py` with a fake
`_ResidentWorker` that records start/active/close and blocks on
`threading.Event`:

- two concurrent runs with max 2 overlap; `max_active == 2`;
- max 1 preserves strict serialization;
- eight submitted runs never start more than the configured workers;
- cancelling a queued run does not start a worker;
- closing with queued/in-flight runs wakes waiters, closes all workers, and
  leaves no live fake process;
- a crashed worker is replaced and the next run succeeds;
- every `Popen` receives the thread-budget env and `creation_flags()`;
- version/basis mismatch fails visibly;
- a real-worker integration test (Linux and the Windows MoMWire CI job) runs
  two independent decks, asserts both complete, and asserts no child process
  remains after `close()`.

**Acceptance:** with max 2, two independent decks execute concurrently and
return the same normalized values as serial runs; the process count never
exceeds the configured max; cancel/close leave no orphan; default 1 is
byte-for-byte compatible with the current adapter behavior.

**Likely files:** `src/antennadesk/simulation/momwire/solver.py`,
`tests/unit/simulation/test_momwire_solver.py`,
`tests/integration/test_parallel_solver_workers.py` (new),
`docs/MOMWIRE_ADAPTER.md`.

**Risk:** memory (each worker imports NumPy/SciPy), worker startup latency,
Windows OpenBLAS/OpenMP behavior, and crashes during checkout. The pool must
fail closed, not spawn unbounded replacements.

### PW3 — Bounded deterministic evaluation scheduler (P1, M)

**Status:** implemented 2026-12-08. **Depends on:** PW1; PW2 soft (NEC2C
exposes the same scheduler). **Effort:** M (3–5 days).

**Scope:**

1. Extract the duplicated optimizer/band batch logic into one small
   application helper, for example
   `application/use_cases/parallel_evaluation.py`:
   - bounded `ThreadPoolExecutor`/worker queue;
   - submission-order result collection;
   - progress callbacks in request order;
   - cancellation of queued futures plus cooperative in-flight cancellation;
   - exception-to-diagnostic/candidate-error mapping;
   - `shutdown(wait=True, cancel_futures=True)` and no thread leak.
2. Propagate the requested count to the adapter (PW1 seam), clamp to
   `max_parallel_runs`, and emit one visible diagnostic when the effective
   count is lower. A serial adapter must not silently accept `workers=4`.
3. Use the helper from `OptimizeAntenna` and `AnalyzeBands`; keep the
   `parallel_workers=1` path executor-free and behaviorally identical.
4. Forbid nested pools: one top-level scheduler per run; if a parallel flow
   invokes another, serialize the inner one or share the budget. Document the
   rule.
5. Preserve the optimizer cache key, candidate indices, seed merging, Pareto
   ordering, and progress semantics.

**Tests:**

Extend `tests/unit/application/test_optimize_antenna.py`,
`tests/unit/application/test_analyze_bands.py`, and add
`tests/unit/application/test_parallel_evaluation.py`:

- same seed/budget with 1, 2, and 4 workers yields identical evaluation
  values, scores, best candidate, and summary;
- a fake solver with a barrier shows `max_active == requested` and no more;
- queued cancellation stops new submissions; in-flight cancellation returns a
  cancelled result; thread count before/after is unchanged;
- one candidate raising an exception becomes an error evaluation; the other
  candidates still complete and rank deterministically;
- an adapter with `max_parallel_runs=1` receives `workers=4`, runs serially,
  and emits the clamp diagnostic;
- `parallel_workers=1` creates no executor;
- parallel band analysis matches sequential order/progress and keeps partial
  results after an error (existing tests extended);
- a no-nested-pool guard test.

**Acceptance:** one scheduler owns all evaluation concurrency; the user's
worker count is honored or visibly clamped; 1 vs N is numerically identical;
cancellation and failure paths leave no thread/process behind. No solver,
schema, report, or UI behavior change in this item.

**Likely files:**
`src/antennadesk/application/use_cases/optimize_antenna.py`,
`src/antennadesk/application/use_cases/analyze_bands.py`, the new helper, and
the three test modules above.

**Risk:** cancellation races and deadlocks between the optimizer engine and
in-flight solver calls. The helper must own shutdown, not the callers.

### PW4 — Engine-aware worker controls and diagnostics (P2, S–M)

**Status:** implemented 2026-12-08. **Depends on:** PW2, PW3; coordinate with
UX64. **Effort:** S–M (2–3 days).

**Scope:**

1. Query the active adapter's parallelism capability before a run:
   - show the effective count (for example "2 resident MoMWire workers" or
     "2 nec2c processes");
   - clamp the spin box to the adapter maximum and disable it when the
     maximum is 1;
   - explain why a request was reduced and what memory/CPU tradeoff applies.
2. Keep the workers row in UX64's collapsed Advanced section; do not create a
   second control or move it back to the main form.
3. Add English/Spanish strings, tooltips, What's This/accessible descriptions,
   and the help coverage manifest entries. No user-visible claim of speedup
   without a measurement.
4. Apply the same capability contract to the family optimizer and band
   analysis dialogs; the element/length/synthesis dialogs keep their current
   single-run behavior unless they explicitly adopt the scheduler.
5. Optional, only if low-risk: persist the last worker choice; otherwise keep
   the per-run default. Do not add a schema/project field.

**Tests:**

Extend `tests/ui/test_family_optimization_dialog.py`,
`tests/ui/test_band_analysis_dialog.py`, and the i18n/help tests:

- a capability of 1 disables the control and shows the serial explanation;
- capabilities 2 and 4 set the range/default and the effective-count text;
- a request above the cap is clamped before the command is built;
- EN/ES strings exist, the help manifest is complete, and accessible
  descriptions name the engine and the tradeoff;
- the main window passes the selected count to the command (fake worker);
- existing UX63/UX64 layout and footer-visibility tests remain green.

**Acceptance:** the UI never presents a worker control that the active engine
ignores; the effective value is visible before the run; EN/ES help is complete;
no layout regression. No solver/schema/report change.

**Likely files:** `src/antennadesk/ui/dialogs/family_optimization_dialog.py`,
`src/antennadesk/ui/dialogs/band_analysis_dialog.py`,
`src/antennadesk/ui/parallelism.py`, `src/antennadesk/ui/i18n.py`,
`src/antennadesk/ui/help.py`, and the two dialog test modules.

**Risk:** UX64 is changing the same dialog; land PW4 after the workers row is
in its final Advanced location, or keep the patch text-only until then.

### PW5 — Parallel worker benchmark, cross-platform QA, and closure (P2, S)

**Status:** implemented 2026-12-08. **Depends on:** PW2–PW4. **Effort:** S
(1–2 days plus the benchmark run).

**Scope:**

1. Add `scripts/benchmark_parallel_optimization.py`:
   - one representative family optimization and a fixed budget/seed;
   - runs 1, 2, and 4 workers in separate processes for isolation;
   - records wall time, evaluations, CPU utilization, peak RSS, and observed
     child-process count;
   - supports `--engine nec2c|momwire` and `--workers`;
   - report-only: no pass/fail performance gate on shared CI.
2. Add a deterministic CI smoke (fake solver/worker) for concurrency,
   determinism, cancellation, and process cleanup; keep real-engine
   multi-worker runs in the advisory MoMWire/solver jobs or a manual run.
3. Verify no numerical change: same seed/budget, compare 1 vs N evaluation
   values/scores and normalized results; no schema/report change.
4. Windows installed-bundle QA: two workers, no console, no orphan process, no
   firewall prompt, and the expected worker count; Linux AppImage/deb smoke.
5. Close the track: ADR-0064, ARCHITECTURE, `MOMWIRE_ADAPTER.md`,
   `MOMWIRE_BUNDLE.md`, USER_GUIDE/help, CHANGELOG, STATUS, and a QA record
   with measured speedup and limitations (worker startup, memory, diminishing
   returns, Windows OpenBLAS).

**Tests:**

- `benchmarks/test_benchmarks.py` smoke for the new script's argument
  validation and a one-worker small-budget run;
- the deterministic concurrency tests from PW2/PW3 run in normal CI;
- a solver-integration test that starts two real workers, completes two decks,
  and asserts no child remains (skip cleanly when the optional worker is
  absent);
- release-workflow Windows smoke runs two installed workers and checks the
  process list is clean afterward;
- documentation-truth and help-manifest tests.

**Acceptance:** the benchmark records a measured speedup (or the measured
reason there is none) for 1/2/4 workers; two workers show real overlap and
leave no orphan; results are numerically identical to serial; the installed
Windows/Linux bundles pass; the track is closed with docs and CI green.

**Likely files:** `scripts/benchmark_parallel_optimization.py` (new),
`benchmarks/test_benchmarks.py`,
`tests/integration/test_parallel_solver_workers.py`,
`.github/workflows/ci.yml`, `.github/workflows/release.yml`,
`docs/MOMWIRE_BUNDLE.md`, `docs/MOMWIRE_ADAPTER.md`, `docs/ARCHITECTURE.md`,
`docs/STATUS.md`, `CHANGELOG.md`.

**Risk:** noisy shared-runner timings and high per-worker memory. Keep
wall-time assertions out of CI; gate only correctness, concurrency bounds,
and cleanup.

## Test-strength track (QA1–QA3, QA1–QA2 implemented and QA3 closed 2026-12-14)

**Status:** QA1–QA2 implemented 2026-12-08. QA3 is **closed 2026-12-14**:
QG2 repaired the mutation job configuration, package copy, and artifact
validator, three consecutive repaired CI runs passed (523 total, 429 killed,
94 survived, 0 not checked), and the 100% behavioral mutation-score threshold
is enforced against the documented non-behavioral survivor allowlist.
**Priority:** QA1–QA2 P2; QA3 closed. **Recommended order:**
QA1 → QA2 → QA3, with QG2 as the prerequisite for QA3's threshold.
The track is test-only and does not block product work.

**Trigger:** a 2026-12-02 review found three different maturity levels in the
current test strategy. Property-based testing is already part of the normal
suite and has found real defects. Mutation testing runs weekly but is narrow and
report-only. Fault injection exists only as isolated failure-path tests, not as
a repeatable boundary matrix.

**Current state (2026-12-02):**

- **Property-based:** `hypothesis>=6.170,<7` is a dev dependency. Twelve
  `@given` tests live in
  `tests/unit/domain/test_units_properties.py`,
  `tests/unit/domain/test_geometry_properties.py`,
  `tests/unit/persistence/test_persistence_properties.py`,
  `tests/unit/persistence/test_schema_migration_properties.py`,
  `tests/unit/domain/test_segmentation_properties.py`,
  `tests/unit/domain/test_two_port_properties.py`,
  `tests/unit/optimization/test_engine_properties.py`, and
  `tests/unit/importers/test_importer_robustness.py`. The
  [historical QA strategy](archive/qa/QA_STRATEGY_2026-11-04.md) records real
  defects found by these tests, including an `IndexError` on
  `parse_nec2_deck(",")` and a `normalize_azimuth_degrees` boundary case.
- **Mutation:** `mutmut>=3.8,<4` is configured in `[tool.mutmut]` for
  `domain/design/formulas.py`, `domain/design/intent.py`,
  `domain/design/frequency_scale.py`, and `domain/antennas/dipole.py`.
  `.github/workflows/mutation.yml` runs weekly on Linux. QG2 (2026-12-14)
  disabled the pytest-qt plugin for the domain-only selection, replaced the
  hand-maintained `also_copy` list with the whole `src/antennadesk` package
  copy, removed `continue-on-error`/`|| true`, and added
  `scripts/check_mutation_results.py` plus `tests/unit/test_mutmut_config.py`.
  The fresh 2026-12-14 local baseline is **523 mutants, 429 killed, 94
  survived, 0 not checked** in 25-28 s across three consecutive identical runs;
  every survivor is classified in
  [`VALIDATION_PLAN.md`](VALIDATION_PLAN.md#mutation-testing). No behavioral
  survivor remains. `scripts/check_mutation_results.py` enforces a 100%
  behavioral mutation-score floor against the exact 94-entry allowlist in
  `scripts/mutation_excluded_mutants.txt`; three consecutive CI runs
  (`49386926880`, `49386939731`, `49386952314`) produced byte-identical
  523/429/94/0 artifacts. It is not a pull-request gate; QA3 is closed.
- **Fault injection:** there is no reusable fault-injection helper or matrix.
  Targeted tests already simulate an atomic-save `os.replace` failure
  (`tests/integration/persistence/test_project_container.py`), a `nec2c`
  timeout/cancel (`tests/unit/simulation/test_nec2c_process_wait.py`), failing
  solvers in application/UI tests, and bundle-import rollback. These are
  valuable but ad hoc.

**Goal:** make property testing a deliberate, deterministic gate; add a small,
repeatable fault-injection matrix at the filesystem, subprocess, importer, and
UI-worker boundaries; and turn mutation testing into a stable weekly signal
with a documented behavioral threshold. Keep the fast lane fast.

**Non-goals:** no production fault-injection hooks, feature flags, or chaos
framework; no network/distributed testing (not applicable to a local desktop
application); no solver calls inside Hypothesis loops; no new numerical
reference or accuracy claim; no mutation testing on `ui/`; no exact-message
assertions added only to kill equivalent mutants; no schema, container, solver,
report, or UI behavior change; no new runtime dependency.

### QA1 — Property-based coverage expansion (P2, S–M)

**Status:** implemented 2026-12-08. **Goal:** close the highest-value gaps in
the existing property suite without turning it into a slow or flaky integration
suite.

**Measured result:** 33 deterministic property tests were added, covering
container determinism and malformed entries, schemas 59–76, segmentation bounds
and feed alignment, optimizer determinism/bounds/rejection, and two-port/link
invariants. The CI Hypothesis profile sets `max_examples=50`, `deadline=None`,
and no database. Fast lane: 2,736 passed, 1 skipped in 21.7 s (2,672
deselected); full suite: 5,408 passed, 1 skipped. The optimizer determinism
property now filters generated bounds below the ADR-0046 non-degeneracy floor
so it checks only inputs the public contract accepts. No production module
changed.

**Scope:**

1. **Persistence and container invariants.** For generated valid projects,
   designs, runs, and optimizations within small limits, assert save/load round
   trips preserve IDs, schema version, fingerprints, and required numeric
   fields; deterministic saves produce identical bytes; invalid generated
   payloads raise the documented format/validation error, never an unexpected
   `KeyError`, `TypeError`, or `OverflowError`.
2. **Schema migrations.** For every supported migration step, generate
   representative older payloads, assert the migration is total, reaches the
   documented version, preserves required fields, and is idempotent where the
   contract says so. Keep fixtures small; do not generate full pattern arrays.
3. **Geometry, units, and segmentation.** For every estimator family with a
   valid intent, assert finite positive dimensions where required, ground
   clearance where the family requires it, azimuth normalization in `[0, 360)`
   and idempotent, unit round-trip within the documented tolerance, and
   segmentation counts/feed placement inside the domain bounds.
4. **Optimization contracts.** Same seed produces the same result; bounds and
   locks are respected; an invalid candidate is rejected rather than clamped;
   Apply Best never returns an out-of-bounds design.
5. **Two-port/link math.** Assert passive-network invariants, cascade
   associativity, reciprocity for reciprocal constructs, and finite
   impedance/SWR over the supported parameter ranges. Keep the existing
   scikit-rf comparisons as deterministic oracles; do not duplicate them as
   random tests.
6. **Harness.** Register one CI Hypothesis profile with explicit
   `max_examples`, `deadline`, and health-check policy in `tests/conftest.py`;
   do not rely on a local `.hypothesis` database in CI. Add an explicit
   `@example` regression for every defect found in this item. Mark genuinely
   slow properties so the `fast` lane stays fast.

**Out of scope:** real `nec2c` runs; full 1°/2° pattern payloads; UI event
loops; performance assertions.

**Acceptance:**

- At least one property test per area above, with documented strategies and
  bounds.
- All new properties are deterministic and pass in the normal CI pytest
  invocation; no new flaky test, sleep, or solver dependency.
- Every new failure becomes a deterministic `@example` regression; the fast
  lane runtime is recorded before and after and does not grow materially.
- Full gate green: `ruff check`, `ruff format --check`, both `mypy` passes, and
  `pytest`.

**Likely files:** the four existing property-test modules, new
`tests/unit/optimization/test_*_properties.py` and
`tests/unit/persistence/test_*_properties.py` files, and
`tests/conftest.py`. Test-only; no production module should change.

**Effort:** S–M (2–4 days). **Risk:** low; the main risk is slow or flaky
strategies, mitigated by small bounds and explicit CI settings.

### QA2 — Boundary fault-injection matrix (P2, M)

**Status:** implemented 2026-12-08. **Goal:** make failure behavior at the
application's real boundaries repeatable and explicit, without adding
production hooks or a chaos framework.

**Measured result:** `tests/support/faults.py` provides reusable
`fail_os_replace`, `fail_fsync`, `fail_process_spawn`, and `truncate_file`
helpers. `tests/integration/test_fault_matrix.py` covers save ENOSPC/fsync,
truncated load, nec2c spawn failure, and corrupt VNA/Touchstone input. Existing
integration/unit/UI tests cover the remaining matrix cells: atomic replace,
missing/extra/CRC/SHA/oversized entries, timeout/cancel/output-too-large,
importer robustness, and worker failure/stale completion. Full suite:
**5,414 passed, 1 skipped**. No production hook or dependency was added.

**Scope:** add a small test-only helper, for example
`tests/support/faults.py`, with context managers/fakes for the matrix below.
Reuse and extend the existing failure tests rather than replacing them.

| Boundary | Injected fault | Required behavior |
|---|---|---|
| Project save | `os.replace`, `fsync`, or a streamed write raises `OSError`, `ENOSPC`, or `PermissionError`; partial write | Previous project remains intact; temporary/spool files are removed; a structured `ProjectFormatError`/size error reaches the caller |
| Project load | Truncated ZIP, missing/extra entry, duplicate or traversal path, CRC/SHA mismatch, oversized entry | `ProjectFormatError`; no partial project; bounded reads; no path escape |
| `nec2c` process | Spawn failure, timeout, cancellation, non-zero exit, empty/truncated/invalid-UTF-8/oversized output | `SimulationStatus.FAILED` or `CANCELLED`; specific diagnostic code; no partial run persisted; child terminated/killed |
| Imports | Truncated/corrupt VNA, NEC, MMANA, or Touchstone input; bad bundle asset or manifest | Documented `ValueError`/format error with a useful message; no unexpected exception; no partial state |
| UI/application worker | Exception in `run`, cancellation, stale completion after a newer request | Error surfaced once; controls restored; newest generation wins; no modal hang or crash |

**Assertions:** the matrix must assert the contract, not the mock: no silent
success, no partial file/run, cleanup of temporary paths, structured
diagnostics, unchanged state after failure, and no GUI-thread blocking. Use
`monkeypatch`, fakes, and `tmp_path`; keep at least one real-filesystem test per
boundary so the fakes do not become the only evidence.

**Out of scope:** network faults, latency injection, random chaos, production
fault hooks, retry policy changes, and solver-output numerical changes.

**Acceptance:**

- Every row in the matrix has at least one deterministic test, with the
  expected exception/diagnostic and cleanup asserted.
- Existing real-`nec2c` integration tests remain the end-to-end oracle; the
  injected process tests stay unit-level.
- No new dependency; no sleep-based synchronization in UI tests.
- Full gate green.

**Likely files:** new `tests/support/faults.py`;
`tests/integration/persistence/test_project_container.py`;
`tests/unit/simulation/test_nec2c_*`;
`tests/unit/importers/*`; `tests/unit/application/*`;
`tests/ui/test_workers.py`; `tests/conftest.py`.

**Effort:** M (1–2 weeks). **Risk:** medium; over-mocking can hide real
behavior. Mitigate with one real-filesystem and one real-process regression per
boundary where practical.

### QA3 — Mutation scope and behavioral threshold (P3, S–M)

**Status:** **closed 2026-12-14.** Baseline and survivor classification
implemented 2026-12-08; QG2 repaired the job, package copy, and artifact
validator; three consecutive repaired CI runs passed with 523/429/94 and zero
`not checked`, and the 100% behavioral mutation-score threshold is enforced
with the documented non-behavioral survivor allowlist.

**Goal:** turn the weekly mutation run from a narrow report into a stable,
documented signal that protects high-value pure logic without slowing pull
requests.

**Measured result (2026-12-08):** 523 mutants, **429 killed**, **94 survived**,
about 27 s with `--max-children 4` on Linux. `source_paths` now covers
`design/formulas.py`, `design/intent.py`, `design/frequency_scale.py`, and
`antennas/dipole.py`. The working copy copies antenna modules individually so
the mutated `dipole.py` is not overwritten. Survivors: 89
message/name/typing-only, 2 equivalent, and 3 defensive guards whose rejection
behavior is unchanged at the documented contract level. New deterministic tests
cover shallow/low sag paths, sag material/ground/azimuth preservation, the
HexBeam band edges, sub-hertz targets, and nonzero HexBeam element separation.
No behavioral survivor remains and no production module changed.

**Scope:**

1. Re-run the current `[tool.mutmut]` subset and record total, killed, survived,
   and runtime. Classify every survivor as equivalent/message-only, missing
   assertion, or untested branch. Do not add exact-message assertions only to
   kill equivalent mutants.
2. Add deterministic tests for the real gaps. Prefer behavioral assertions and
   public contracts over implementation details.
3. Expand `source_paths` one module or one small group at a time, measuring
   runtime after each step. Candidate pure/high-value modules:
   `domain/design/estimate.py`, `estimators.py`, `band_plan.py`,
   `frequency_scale.py`, `component_calculators.py`, `tuner.py`, `smith_chart.py`;
   `domain/simulation/bands.py`, `budget.py`, `link.py`, `metrics.py`,
   `pattern.py`, `resonance.py`, `segmentation.py`;
   `domain/optimization/constraints.py`, `variables.py`, `pareto.py`,
   `recommendations.py`. Add `persistence/schema.py` only after the smaller
   modules are stable; migrations are slow and deserve their own slice.
4. Update `pytest_add_cli_args_test_selection` and the `also_copy` list with each
   expansion. Keep the weekly Linux job; `mutmut` is Unix-only.
5. Define a **behavioral mutation score** that excludes documented
   equivalent/message-only mutants. Set a threshold only after at least three
   consecutive weekly runs are stable; then remove `continue-on-error` for the
   threshold check while keeping the job weekly and out of the pull-request
   gate. If a threshold is not yet defensible, keep the job report-only and
   record the reason.

**Out of scope:** mutation testing on `ui/`, `application/` orchestration, or
the whole package; per-PR mutation runs; asserting exact exception messages
solely to raise the score; changing runtime behavior for testability.

**Acceptance:**

- Baseline and survivor classification are recorded in this backlog or
  `docs/VALIDATION_PLAN.md`.
- `source_paths` covers the agreed high-value modules, with matching test
  selection and `also_copy` entries; runtime stays within the weekly job's
  30-minute budget or the job is split into documented groups.
- A behavioral threshold is documented and enforced only after the stability
  period; the weekly job is green on the agreed baseline.
- No production code change; full gate green.

**Likely files:** `pyproject.toml` (`[tool.mutmut]`),
`.github/workflows/mutation.yml`, tests for the newly covered modules, and
`docs/VALIDATION_PLAN.md`.

**Effort:** S–M (3–5 days, spread over weekly runs). **Risk:** medium;
equivalent mutants and runtime can grow quickly. Mitigate by widening one
module at a time, documenting equivalents, and keeping the job weekly.

**2026-12-14 correction and closure:** the original “three stable weekly runs”
premise was false. The CI job failed internally in every available run (Qt
import failure, then `mutmut` stats collection failure), and the artifact was
401 `not checked`. The 523/429/94 baseline was produced locally, not in CI.
QG2 fixed the Qt plugin selection, whole-package copy, false-green flags,
artifact validator, and config meta-guard, and recorded three fresh local
runs with 523/429/94 and zero `not checked` (25-28 s). Three repaired CI
workflow runs (`49386926880`, `49386939731`, `49386952314`) then all passed
with the same counts and byte-identical artifacts. The 100% behavioral
mutation-score threshold is enforced by `scripts/check_mutation_results.py`
with `scripts/mutation_excluded_mutants.txt`; QA3 is closed.

### Track order and acceptance

| Item | Priority | Size | Depends on | Outcome |
|---|---|---|---|---|
| QA1 | P2 | S–M | none | Deterministic property coverage for persistence/migrations, geometry/units, optimization, and link math |
| QA2 | P2 | M | QA1 (soft) | Repeatable fault matrix for save/load, `nec2c`, imports, and UI workers |
| QA3 | P3 | S–M | QA1; QA2 (soft) | **Closed 2026-12-14.** 523 mutants, 429 killed, 94 documented non-behavioral survivors, 0 not checked across three consecutive CI runs; 100% behavioral threshold enforced. |

The recommended order is **QA1 → QA2 → QA3**. QA1 is test-only and can run
alongside product work. QA2 is independent of product code and follows QA1.
QA3 comes last because a stronger property/fault suite makes mutation survivors
more meaningful and reduces the risk of chasing equivalent mutants.

**Cross-cutting acceptance:** each item leaves the full gate green; no solver,
schema, container, report, or UI behavior changes; no new runtime dependency;
the fast lane remains fast; every discovered defect gets a deterministic
regression test; and Windows/Linux behavior is not weakened with platform
skips.

## Quality-gate and trust track (QG1–QG3, registered 2026-12-14)

**Status:** registered, not started.
**Priority:** QG1 P0, QG2 P0, QG3 P0/P1.
**Recommended order:** QG1 → QG2 → QG3. QG2 can run in parallel after the
per-test timeout and Windows isolation slice of QG1 lands. QG3 follows QG1 so
its real end-to-end test runs inside a required check.

**Trigger:** the 2026-12-14 tests/QA audit found that the suite is broad and
largely well designed, but the quality system is not yet self-correcting. The
highest-value problems are: the release can publish with a red CI; the weekly
mutation job reports success while testing zero mutants; `NEC2C` can be missing
or invalid while 202 tests silently skip; the Windows UI suite can consume its
whole batch timeout; and the audited commit would fail the persistence coverage
gate outside CI.

**Goal:** make the existing quality signals truthful, required, and ratcheted,
and guard the two core trust paths that the current suite cannot fully protect:
the real solver and the persisted project snapshot.

**Non-goals:** no new antenna family; no solver default or numerical-reference
change; no UI redesign; no schema/container change beyond additive validation
if QG3 requires it; no weakening of the Windows 3.11 non-UI policy; no new
runtime dependency. QG1 may add a dev-only timeout plugin; it must be justified
as test-only, permissive-licensed, and absent from the runtime dependency set.

**Audit evidence this track closes:**

- Mutation: six weekly/dispatch runs show `BadTestExecutionCommandsException`
  or a Qt import failure; the last artifact has 401 `not checked`, 0 killed,
  and 0 survived. The local 523/429/94 baseline is not a CI baseline.
- Release: 18 of 33 tags had red CI and all published; `v0.22.0` published
  before CI finished. Branch protection, rulesets, tag protection, and
  required checks are absent.
- Solver: a full run with an invalid `NEC2C` path produced
  `5,757 passed, 204 skipped`, including 202 solver tests; the suite stayed
  green.
- Timeout: Windows 3.13 run `48859455978` hung for ~8 minutes in
  `test_compaction_with_a_lazy_session_does_not_materialize`; Windows 3.12 run
  `48906730167` exhausted a 600-second batch.
- Coverage: the audited snapshot is `91.39%` combined in `persistence` against
  a `93` gate; the release artifact passed only because `precision=0` rounded
  `92.61` to 93. The coverage XML is uploaded only when the gate passes.
- Persistence: a run with duplicate `frequency_hz` and far-field data can save
  successfully and then fail to load, or move the far-field to another
  frequency. The writer/reader contract has no uniqueness guard.
- End-to-end: the acceptance layer has 8 tests and no real solver/report/save
  journey; UI simulation tests use `FakeSolver`, while solver tests bypass the
  UI.

**Cross-cutting acceptance:** the full gate is green; no runtime behavior
changes except the QG3 save validation; no new numerical reference; every new
guard has a failure test or a documented manual acceptance; documentation and
the release checklist are updated; no commit or push without owner approval.

### QG1 — Enforced release gate and CI reliability (P0, M)

**Status:** **done 2026-12-14** (local/remote configuration; the 20-run CI
stability window and a throwaway-tag dry run remain owner CI verification).
**Depends on:** none. This is the first item because every other gate is
advisory until it lands.

**Scope:**

1. **Per-test timeout and stack dump.** Add a dev-only `pytest-timeout` (or an
   equivalent, owner-approved mechanism) with a bounded default and explicit
   overrides for solver/UI tests. Enable pytest's `faulthandler_timeout` so a
   hung test prints a Python stack. Keep the existing shell timeouts as a
   backstop; do not remove them.
2. **Windows UI hang.** Reproduce or isolate
   `test_compaction_with_a_lazy_session_does_not_materialize` on Windows. Fix
   the worker/modal interaction if the cause is clear; otherwise quarantine the
   test on Windows with a tracked issue and a visible skip reason, and replace
   it with a smaller non-hanging parity test. Do not hide the whole Windows UI
   suite.
3. **Required checks.** Configure branch protection or a repository ruleset and
   tag protection for `v*`. Required checks must include at least: Quality,
   the Linux/Windows Python matrix, Coverage, Solver Linux, and Solver Windows.
   Keep MoMWire jobs advisory only while the adapter is experimental; label
   that explicitly.
4. **Release preflight.** Add a `release-preflight` job or workflow that
   resolves the tag SHA and fails unless every required check is `success`.
   Make `release.yml`'s publish job depend on it. The release must not be able
   to publish from a SHA whose CI is red, pending, or missing.
5. **Coverage gate calibration.** Regenerate the baseline on the implementing
   commit. Use `precision=2`; add an explicit branch/combined threshold; keep
   per-package floors near the measured baseline; add per-file floors for
   critical modules (`main_window.py`, `persistence/container.py`,
   `ui/workers/*`). Do not lower the persistence `93` floor to hide the current
   `91.39` regression: add the missing tests or record an owner-approved,
   time-bounded exception. Upload `coverage.xml` with `if: always()`.
6. **Gate documentation and local parity.** Add `docs/QUALITY_GATES.md` as the
   source of truth for required checks, local gate commands, skip policy,
   coverage thresholds, and the release preflight. Update `AGENTS.md`,
   `docs/RELEASE.md`, `docs/STATUS.md`, and the docs index. The local gate must
   include coverage and the solver requirement, not only ruff/mypy/pytest.
7. **Meta-guards.** Add a test-only workflow contract test (text/AST) that
   fails if `release.yml` loses the preflight dependency, if required job names
   drift, if `continue-on-error` reappears on a non-advisory job, or if the
   documented required checks do not match the workflow. The test must not
   require network or GitHub credentials.

**Tests and validation:**

- `tests/unit/test_quality_gates.py` (new): parse the workflows and
  `docs/QUALITY_GATES.md`; assert the release preflight, required check names,
  timeout configuration, and advisory-job allowlist.
- A deliberately hanging temporary test in a scratch branch proves the
  per-test timeout emits a stack and fails the run; do not commit the hanging
  test.
- A synthetic coverage fixture or a small script verifies that
  `--precision=2` and the branch threshold reject a 0.1-point regression.
- A throwaway tag in a fork or a dry-run preflight with a deliberately failed
  job proves the release does not publish.
- 20 consecutive CI runs (or the documented stability window) without a UI
  timeout before the required check is made blocking.
- `NEC2C=... uv run pytest`, `ruff`, both `mypy` passes, and the new docs guard.

**Acceptance:**

- A tag with a deliberately failing required job cannot publish.
- A red branch cannot be merged or tagged without an explicit owner override.
- A hung UI test fails in bounded time with a stack, not at the batch timeout.
- Coverage uses exact precision and an explicit branch floor; the XML is
  available even when the gate fails.
- Required checks and the release preflight are documented and match the
  workflows.

**Likely files:** `.github/workflows/ci.yml`, `.github/workflows/release.yml`,
`pyproject.toml`, `AGENTS.md`, `docs/RELEASE.md`, `docs/STATUS.md`,
`docs/QUALITY_GATES.md` (new), `docs/README.md`,
`tests/unit/test_quality_gates.py` (new), and the Windows hang test.

**Effort:** M (3–5 days, plus a stability window). **Risk:** medium; a required
check is only useful if the suite is stable. Do not make a known-flaky job
blocking before the timeout/isolation work lands.

**Result (2026-12-14):** Added dev-only `pytest-timeout` 2.4.0. `pyproject.toml`
sets a 120 s bounded default with `timeout_method = "thread"` and a 90 s
`faulthandler_timeout`; `tests/conftest.py` applies 300 s solver and 180 s UI
overrides while preserving explicit per-test timeout markers. A temporary
hanging test failed at the timeout and printed a Python stack (scratch probe,
not committed). `test_compaction_with_a_lazy_session_does_not_materialize` was
quarantined on Windows with the visible reason linked to issue #11, and the
new `test_lazy_compaction_parity_without_project_io_workers` covered the
lazy-session state transition and retained-run save without project-I/O
workers. The quarantine was removed 2026-12-21 after the unquarantined test
passed Windows CI with an explicit 60 s per-test timeout (see ADR-0025 and
`QUALITY_GATES.md`). Configured `main` branch protection (required checks from
`.github/required_checks.json`, PR required with zero approvals, no force
push/deletion, `enforce_admins: false` owner override) and the `Protect
release tags` ruleset for `refs/tags/v*` (deletion/non-fast-forward/update,
owner bypass actor). Added `.github/required_checks.json`,
`scripts/check_required_checks.py`, the `release-preflight` job and publish
dependency in `release.yml`. Added `scripts/check_coverage_gates.py` for
combined line+branch coverage at `--precision=2` with package and critical-file
floors (persistence raised to 94.50; never below 93.00), `if: always()`
coverage XML upload, and new persistence validator/error-path tests
(persistence 91.39% -> 95.71%). Added `docs/QUALITY_GATES.md`, updated
`AGENTS.md`, `docs/RELEASE.md`, `docs/README.md`, and `docs/STATUS.md`, and
added `tests/unit/test_quality_gates.py` meta-guards plus a synthetic
precision-regression fixture (9 tests) and 38 persistence edge tests. Final
full gate: **6,048 passed, 1 skipped** in 850.91 s; ruff/format/both mypy
passes clean; all 31 coverage floors passed (total 89.62%, persistence
95.71%). No solver, schema, container, report-format, or numerical-reference
change.

### QG2 — Truthful mutation signal and threshold (P0, S–M)

**Status:** **done 2026-12-14.** Three consecutive repaired CI workflow runs
(`49386926880`, `49386939731`, `49386952314`) passed with identical
523/429/94/0 artifacts; the 100% behavioral mutation-score threshold is
enforced against `scripts/mutation_excluded_mutants.txt`; QA3 is closed.
**Depends on:** QG1's timeout isolation (soft); the mutation job itself is
independent.

**Scope:**

1. **Fix the job environment.** The current job does not install the Qt system
   libraries; `pytest-qt` imports PySide6 and fails with `libEGL.so.1`. Either
   install the same Qt runtime libraries as the test jobs, or disable the
   pytest-qt plugin for the domain-only mutation selection. Prefer the
   smallest, fastest option and document it.
2. **Fix the mutation copy.** Replace the hand-maintained `also_copy` list with
   a maintainable package copy (whole `src/antennadesk` except the mutated
   files, or a generated list). The current list omits `cobweb.py`,
   `family_manifest.py`, and `transformer.py`; even with Qt, stats collection
   fails with `ModuleNotFoundError`.
3. **Remove false green.** Remove `continue-on-error` from the mutation step and
   the `|| true` from result collection. Add a post-run validator that fails
   unless the artifact contains killed/survived counts and zero
   `not checked` entries.
4. **Run and record the baseline.** Run the current four-file subset three times
   on the same environment. Record total, killed, survived, runtime, and every
   survivor classification. The local 523/429/94 baseline may change after the
   copy fix; record the new truth instead of forcing the old number.
5. **Set the threshold.** Only after three consecutive runs (weekly or manual
   dispatch) with zero `not checked`, stable totals, and no unexplained
   survivor set, set a behavioral mutation threshold that excludes documented
   equivalent/message mutants. Keep the weekly monitor and keep the job out of
   the pull-request gate; it is a trend/gate signal, not a per-PR cost.
6. **Do not expand yet.** Keep the four-file scope until the signal is stable.
   Expansion to persistence/application/optimizer modules is a later slice
   after the threshold is enforced and the runtime/score are understood.
7. **Documentation and closure.** Update `docs/VALIDATION_PLAN.md` with the CI
   baseline, `docs/AUTONOMOUS_BACKLOG.md` QA3 status, `docs/QUALITY_GATES.md`,
   and `docs/STATUS.md`. Mark QA3 as genuinely closed only after QG2's
   three-run window passes.

**Tests and validation:**

- `tests/unit/test_mutmut_config.py` (new): walk `src/antennadesk` and assert
  every module is either a mutated source or reachable through `also_copy`;
  assert the workflow has no `continue-on-error` for mutation; assert the
  artifact validator rejects an empty/`not checked` file.
- `scripts/check_mutation_results.py` (new): parse the result artifact, fail on
  `not checked`, print killed/survived/total, and be exercised by the workflow
  and a unit test with sample artifacts.
- Three consecutive workflow runs with the new configuration (weekly or
  manual dispatch); record run IDs in `docs/VALIDATION_PLAN.md`.
- A local `uv run mutmut run --max-children 4` smoke, using the documented
  environment; no production code change.
- Full gate green; the mutation job is green because it ran, not because it
  was allowed to fail.

**Acceptance:**

- The weekly job completes stats, scores mutants, and uploads a non-empty
  artifact.
- The artifact has zero `not checked`; a deliberately broken copy or missing
  module fails the job.
- Three consecutive runs (weekly or manual dispatch) are stable; the threshold
  is documented and enforced only after that window, with the weekly monitor
  continuing afterward.
- QA3's status no longer claims a stable CI baseline that does not exist.

**Likely files:** `.github/workflows/mutation.yml`, `pyproject.toml`
(`[tool.mutmut]`), `scripts/check_mutation_results.py` (new),
`tests/unit/test_mutmut_config.py` (new),
`docs/VALIDATION_PLAN.md`, `docs/QUALITY_GATES.md`, `docs/STATUS.md`.

**Effort:** S–M (1–3 days plus three validation runs). **Risk:** low–medium;
equivalent mutants and runtime growth are the main risks. Keep the scope
narrow until the signal is stable.

**Result (2026-12-14):** Kept the four-file mutation scope. Disabled the
pytest-qt plugin for the domain-only selection with `pytest_add_cli_args =
["--ignore=tests/unit/domain/design/test_evidence.py", "-p",
"no:pytest-qt"]`, so the mutation job needs no Qt runtime libraries. Replaced
the hand-maintained `also_copy` list with `also_copy = ["src/antennadesk"]`;
mutmut's package copy runs before mutant generation and the four targets are
regenerated afterwards, so no new module is omitted. Removed
`continue-on-error` and `|| true`; the workflow now collects
`mutmut results --all 1 > mutation-results.txt`, runs
`scripts/check_mutation_results.py mutation-results.txt`, and uploads the
artifact with `if-no-files-found: error`. The validator fails on empty,
malformed, `not checked`, or zero-killed artifacts and prints
total/killed/survived/not-checked counts. Added
`tests/unit/test_mutmut_config.py` (9 tests) covering every package module,
the pytest-qt disable, workflow false-green guards, validator accept/reject
samples, and the documented baseline. Three fresh local runs
(`rm -rf mutants .mutmut-cache`, `uv run mutmut run --max-children 4`) each
reported **523 total, 429 killed, 94 survived, 0 not checked** in 25 s, 27 s,
and 28 s; the three `mutmut results --all 1` artifacts were byte-identical.
Updated `docs/VALIDATION_PLAN.md`, `docs/QUALITY_GATES.md`, `docs/STATUS.md`,
and the QA3 status. No production code changed. Final full gate: **6,054
passed, 1 skipped**; ruff/format/both mypy clean; all 31 coverage floors
passed (total 89.61%, persistence 95.71%). A temporary `also_copy` reduction
failed the new module-coverage guard as expected (probe reverted). After the
change was pushed, three consecutive manual-dispatch CI runs
(`49386926880`, `49386939731`, `49386952314`) all passed with 523/429/94 and
zero `not checked`, and their downloaded artifacts were byte-identical. The
94 documented non-behavioral survivors are enumerated by exact mutmut
identifier in `scripts/mutation_excluded_mutants.txt` (89
message/name/typing-only, 2 equivalent, 3 defensive guards).
`scripts/check_mutation_results.py` now enforces a 100% behavioral
mutation-score floor and rejects unexplained survivors or stale allowlist
entries; the updated tests cover acceptance, unexpected survivors, stale
entries, and the allowlist classification. QA3 is closed.

### QG3 — Core trust guard: solver, persistence, and end-to-end (P0/P1, M)

**Status:** **done 2026-12-14.** This is the smallest set of changes that
protects the two core trust paths found by the audit.
**Depends on:** QG1 (soft) so the real end-to-end test runs in a required gate.

**Scope:**

1. **Solver-required gate.** Change the solver test helpers so that a defined
   but invalid `NEC2C` path is a failure, not a skip. Keep skipping only when
   the variable is genuinely unset and the test is running outside the
   solver-required gate. Add an explicit `ANTENNADESK_REQUIRE_SOLVER=1` (or an
   equivalent documented flag) that fails if any solver-marked test is
   deselected or skipped. Use it in `docs/RELEASE.md`, `AGENTS.md`, and the
   release preflight. Preserve the Windows-only console-hiding skip with an
   explicit reason.
2. **Save/load frequency invariant.** Add an additive validation before writing
   a run: `frequency_hz` must be unique within a run when far-field snapshots
   are present, or patterns must be mapped by frequency index rather than
   first-value match. Prefer rejecting the save with a structured
   `ProjectFormatError` before the destination is replaced. A duplicate
   frequency must never produce an unreadable file or silently move far-field
   data. Do not add a schema or container version change unless the
   implementation proves it is unavoidable; document the decision.
3. **End-to-end acceptance.** Add one real journey: create a dipole project,
   run `RunSimulation` through `Nec2cSolver` with a small one-frequency spec,
   save and reopen through the repository, and render an HTML and/or PDF
   report. Assert the solver status, finite impedance, project reload
   equality, report fingerprint/design name/impedance, and no raw-key or
   placeholder output. Keep the test small and deterministic; mark it
   `solver`, `science`, and `slow` if needed. Run it in the solver-required
   gate.
4. **Documentation.** Update `docs/ARCHITECTURE.md` (writer invariant),
   `docs/DOMAIN_MODEL.md` (frequency uniqueness or the chosen mapping),
   `docs/VALIDATION_PLAN.md` (solver-required gate and the new end-to-end
   case), `docs/RELEASE.md`/`AGENTS.md` (gate command), `docs/STATUS.md`, and
   `CHANGELOG.md` if the save behavior changes. `docs/QUALITY_GATES.md` must
   name the solver-required check.
5. **Out of scope for this item.** The broader audit findings — report
   imperial units, main-window 1366x768, bilingual error messages, autosave
   race, `release_cached_patterns`, open-session expanded limit, bundle
   case-insensitive duplicates, Cobweb evidence, and convergence — are
   recorded in §Remaining audit follow-ups below, not folded into QG3. Keep
   this slice bounded to solver trust, save/load integrity, and one end-to-end
   journey.

**Tests and validation:**

- `tests/unit/test_solver_gate.py` (new) or an extension of the test-support
  guard: unset `NEC2C` skips with a reason; set-but-invalid `NEC2C` fails;
  `ANTENNADESK_REQUIRE_SOLVER=1` fails when solver tests are skipped.
- `tests/integration/persistence/test_project_container.py`: duplicate
  frequencies with far-field in both and only in the second; save fails before
  replacing the destination, or the chosen mapping round-trips exactly.
- `tests/unit/persistence/test_persistence_properties.py`: a property or
  deterministic regression asserting `load(save(x)) == x` for valid unique
  frequency runs, and a documented rejection for duplicates.
- `tests/acceptance/test_end_to_end.py` (new): the real `nec2c` journey above,
  with no `FakeSolver`.
- Full gate with `NEC2C=...`; the solver-required check must run 202+ tests,
  not skip them.
- Docs truth, help/i18n guards, and `tests/unit/test_documentation_truth.py`.

**Acceptance:**

- A missing or invalid `NEC2C` cannot produce a green solver-required gate.
- The solver-marked suite (currently 202 tests) is required in the release
  gate.
- A duplicate-frequency run cannot silently corrupt the project; the behavior
  is documented and tested.
- The real end-to-end create→simulate→save→reopen→report test is in CI and
  asserts report content, not just file existence.
- No schema/container change unless explicitly justified and migrated.

**Likely files:** `tests/integration/simulation/test_nec2c_reference.py` and
siblings, `tests/conftest.py`, `tests/integration/persistence/test_project_container.py`,
`tests/unit/persistence/test_persistence_properties.py`,
`src/antennadesk/persistence/container.py` (validation only),
`tests/acceptance/test_end_to_end.py` (new), `AGENTS.md`,
`docs/ARCHITECTURE.md`, `docs/DOMAIN_MODEL.md`, `docs/RELEASE.md`,
`docs/VALIDATION_PLAN.md`, `docs/STATUS.md`, `CHANGELOG.md`.

**Effort:** M (3–6 days). **Risk:** medium; the save invariant touches the
persistence boundary, so preserve atomic-save and backward-read behavior.
Do not add a schema version unless the implementation proves it is necessary.

**Result (2026-12-14):** Added `tests/support/solver_gate.py` and centralized
the solver mark/skip/require behavior in `tests/conftest.py`. A genuinely unset
`NEC2C` skips with `NEC2C is not set; point it at a real nec2c executable to
run solver tests`; a defined-but-invalid path is a session configuration error;
`ANTENNADESK_REQUIRE_SOLVER=1` fails on any deselected or skipped solver-marked
test (and on an empty solver selection). All 32 solver test modules now use the
central marker, and the Windows-only console-hiding skip keeps its explicit
reason and remains non-solver. The Coverage and Solver integration CI jobs set
the flag, and the release preflight verifies the flag and required solver/
coverage checks remain configured. The local strict solver run passed **215
solver-marked tests with zero skips**. Added the additivity-only frequency
invariant in `persistence/container.py`: `prepare_payload()` and
`prepare_session_payload()` reject duplicate `frequency_hz` values when
far-field snapshots are present before atomic replacement, and the reader
rejects a duplicate match instead of moving a pattern. No schema or container
version change. Added duplicate-frequency rejection (both frequencies and
second-only) and a unique-frequency far-field round-trip regression. Added
`tests/acceptance/test_end_to_end.py`, a real `Nec2cSolver` create→simulate→
record→save→reopen→HTML-report journey asserting completed status, finite
positive impedance, exact reload equality, project/design names, fingerprint,
R/X output, and no raw keys/placeholders. Final full gate with
`ANTENNADESK_REQUIRE_SOLVER=1`: **6,065 passed, 1 skipped**; ruff/format/both
mypy clean; all 31 coverage floors passed (total 89.62%, persistence 95.69%);
the solver-required run executed 215 solver-marked tests. No solver result,
schema, container, report-format, or numerical-reference change.

### Track order and acceptance

| Item | Priority | Size | Depends on | Outcome |
|---|---|---|---|---|
| QG1 | P0 | M | none | CI/release gate required; per-test timeout; Windows hang fixed or isolated; coverage precision/ratchet; docs and meta-guards |
| QG2 | P0 | S–M | QG1 timeout isolation (soft) | Mutation job runs, 0 `not checked`, three stable runs, threshold documented |
| QG3 | P0/P1 | M | QG1 (soft) | Solver-required gate, save/load frequency invariant, real end-to-end acceptance |

The recommended order is **QG1 → QG2 → QG3**. QG2 can run in parallel once QG1
has removed the known timeout flake. QG3 must land after QG1 so the real
`nec2c` end-to-end test is covered by a required check, not another advisory
job.

**Track acceptance:** a deliberately red tag cannot publish; a missing solver
cannot produce a green gate; a duplicate-frequency run cannot silently corrupt
a project; the mutation artifact is non-empty and stable for three runs; the
required checks and the release preflight are documented and match the
workflows; the full gate is green; and no runtime dependency, solver default,
schema, container, report format, or numerical reference changes except the
additive QG3 validation (or a separately owner-approved migration).

## Visible product, data robustness, and scientific evidence track (UX83, PF5, EV1, registered 2026-12-14)

**Status:** UX83, PF5, and EV1 done 2026-12-14; the EV1 measurement slice
remains explicitly blocked by hardware.
**Priority:** UX83 P1 (done), PF5 P1 (done), EV1 P1/P2 (done; measurement P2
blocked).
**Trigger:** the 2026-12-14 audit found that, after the QG1–QG3 quality gates,
the next highest-value work is not another broad refactor. It is three bounded
packs: fix confirmed visible product defects, harden the remaining data-loss
paths, and correct the scientific claims that currently exceed their tests.

**Goal:** close the user-visible correctness gaps, make recovery/cache/limits
behave as documented, and make the evidence table and convergence checks
truthful enough to trust the product claims.

**Non-goals:** no new antenna family; no solver default or numerical-reference
change; no broad UI redesign; no schema/container migration expected; no new
runtime dependency; no measurement invented to fill an evidence gap.

**Cross-cutting acceptance:** every fix has a regression test that fails before
the change; no canonical unit or domain value changes; no solver result changes;
the full gate is green; docs and release notes are updated; the user-visible
claims match the tested behavior.

### UX83 — Visible product correctness (P1, M)

**Status:** done 2026-12-14. **Depends on:** none.
**Goal:** fix the confirmed user-visible defects that the current suite does
not catch.

**Scope:**

1. **Report units.** Convert every remaining hard-coded metre value in
   `reporting/design_summary.py` and `reporting/construction_sheet.py` through
   the presentation units policy: trap sections/positions, OCFD feed offset,
   loaded-dipole coil position, Yagi tapered tips, vertical coil offset,
   end-fed return, counterpoise, top-hat radius, radial tips, and any other
   row found by an audit. Keep canonical metres in the domain and exports.
   Imperial/auto must be internally consistent; fixed units remain fixed.
2. **Main-window screen fit.** Measure `MainWindow` against
   `availableGeometry` at 1366×720/768 and 125/150% scaling. Choose one
   explicit product behavior: lower the minimum plus internal scroll, or
   document and test a 1080p minimum. Do not leave a window whose bottom
   controls are unreachable on a common laptop.
3. **Bilingual validation errors.** Replace raw English domain messages shown
   by `_show_error`/`QMessageBox` with translatable diagnostic codes or a
   boundary message map. Cover the family-dialog validation paths first; do not
   attempt to translate arbitrary solver stderr. The Spanish body must not
   contain English domain phrases or raw `error.*`/`help.*` keys.
4. **Pluralization and Spanish quality.** Add a small plural API (`t_plural` or
   explicit singular keys) and fix `1 wires` / `1 hilos` in the 3D and custom
   summaries. Add an allowlist for legitimate EN==ES entries, a decimal
   separator decision, and a lightweight Spanish style guard; do not attempt a
   full linguistic rewrite in this slice.
5. **Documentation.** Update `DISPLAY_UNITS_SPEC.md`, `USER_GUIDE.md`,
   `UI_HELP_STYLE.md` if help text changes, `STATUS.md`, and `CHANGELOG.md`.
   Record the chosen 1366×768 policy in the user guide.

**Tests and validation:**

- Reporting matrix in imperial and auto for TrapDipole, OCFD, LoadedDipole,
  Yagi, end-fed, vertical, loop, and construction-sheet notes; assert no
  unexpected `" m"` remains and that ft/in formatting is consistent.
- `MainWindow` screen-fit at 1366×720/768, 100/125/150%, with a deterministic
  available-geometry override; assert the bottom controls are reachable or the
  documented scroll is present.
- Parametrized invalid-input tests for family dialogs in Spanish; capture
  `QMessageBox` text and reject English domain fragments and raw keys.
- Plural tests with `count=1/2/0`; translation-allowlist test; Spanish decimal
  and voseo/tuteo style checks limited to the changed strings.
- Full help/i18n and docs-truth guards.

**Acceptance:**

- No imperial report mixes metres and feet; the affected rows use the selected
  unit policy.
- `MainWindow` is usable at 1366×768 or the minimum is explicitly documented
  and enforced by a test.
- A validation error in Spanish is fully Spanish and never shows a raw key.
- `1 wire` / `1 hilo` and plural forms are correct in both languages.
- Docs and help match the new behavior.

**Likely files:** `src/antennadesk/reporting/design_summary.py`,
`src/antennadesk/reporting/construction_sheet.py`,
`src/antennadesk/presentation/units.py`, `src/antennadesk/ui/main_window.py`,
family dialogs, `src/antennadesk/ui/i18n.py`, tests under
`tests/unit/reporting`, `tests/ui`, and `tests/unit/ui`.

**Effort:** M (3–5 days). **Risk:** medium; the bilingual error path can expand
if it tries to translate arbitrary exception text. Keep it to structured
validation messages.

**Implementation record (2026-12-14):**

- `reporting/formatting.py` now has list formatting and a placeholder-targeted
  `render_note`; it converts raw or preformatted numeric values and leaves
  unrelated references such as `dB/100 m` alone.
- Trap, OCFD, loaded-dipole, Yagi, end-fed, vertical, loop, fan-dipole,
  as-built, hardware-BOM, and coil/trap rows follow `DisplayUnits`. BOM unit
  costs are converted to the displayed length unit in HTML/PDF while stored
  per-metre costs and line totals stay canonical.
- `MainWindow` minimum is 880×460 logical pixels with shrinkable splitters and
  a collapsible 100 px geometry pane. Screen-fit tests cover 1366×768 at
  100/125/150% scaling (1366×728, 1093×582, 911×485 logical).
- `ui/validation_i18n.py` maps common domain messages and uses a field-aware
  Spanish fallback; family and parameter-editor dialogs plus `_show_error`
  invalid-design paths call it. No raw `error.*`/`help.*` keys.
- `Translator.t_plural` and one/other catalog entries fix `1 wire`/`1 hilo` in
  the custom, 3D, plan, elevation, and conductor summaries. The i18n tests now
  have an identical-EN/ES allowlist and a lightweight Spanish fragment guard.
- No schema, container, solver, numerical-reference, or domain-value change.

### PF5 — Data robustness and recovery (P1, M)

**Status:** done 2026-12-14. **Depends on:** QG3 (soft) because QG3 touches the
save/load frequency invariant.
**Goal:** close the remaining paths that can lose work, retain memory, or
accept a project/bundle beyond its documented limits.

**Scope:**

1. **Autosave race.** Before an explicit save or close clears recovery, quiesce
   the active write, discard any pending write, and invalidate late completions
   with a generation/epoch. Add a test with a deliberately slow recovery write
   followed by save and by close; no recovery file may be recreated after the
   clear. Consider per-window/per-project recovery or a lock if two instances
   can write the same path.
2. **Pattern-cache release.** Make `release_cached_patterns` clear the summary
   cache (or replace the summary with a pattern-free one), and call it on
   design switch/close. Test that `load_run_without_patterns` returns no
   far-field after release and that memory does not grow across design switches.
3. **Expanded limit at session open.** Sum the manifest entry sizes and pattern
   sizes before creating a `ProjectSession`; reject a container whose total
   expanded size exceeds the documented limit even when runs are deferred. Test
   with a small monkeypatched limit and two deferred runs.
4. **Bundle case-insensitive duplicates.** Reject asset paths that collide after
   `casefold`, matching the native container’s behavior. Test `assets/Foo.jpg`
   and `assets/foo.jpg`; skip only on a platform where the filesystem is
   genuinely case-sensitive and document why.
5. **Bounded durability.** Add parent-directory `fsync` after atomic project,
   recovery, and bundle replace where practical, and a crash/truncation test
   that does not require a real power loss. Keep this bounded; do not turn PF5
   into a general fault-injection rewrite.
6. **Documentation.** Update `ARCHITECTURE.md` (persistence/session),
   `DOMAIN_MODEL.md` (recovery/cache/limits), `PROJECT_BUNDLE.md`
   (case-insensitive rule), `STATUS.md`, and `CHANGELOG.md` if behavior
   changes.

**Tests and validation:**

- Slow-recovery autosave against explicit save and close; no recovery file
  remains and no late worker result is applied.
- `load_run` → `release_cached_patterns` → `load_run_without_patterns` has no
  far-field; repeated design switches do not grow retained summaries.
- `open_session` rejects a container over the total expanded limit without
  reading the deferred runs.
- Bundle duplicate-acceptance test; native container parity test.
- Atomic-save/truncation/durability test with the existing fault helpers.
- Full gate and docs truth.

**Acceptance:**

- A pending/in-flight autosave cannot resurrect an obsolete recovery after
  save or close.
- Pattern summaries are actually released and the UI calls the release path.
- A session cannot open beyond the documented expanded limit.
- Case-insensitive bundle duplicates are rejected or explicitly documented.
- Durability behavior is documented and tested within the bounded scope.

**Likely files:** `src/antennadesk/ui/main_window.py`,
`src/antennadesk/ui/recovery_actions.py`,
`src/antennadesk/application/project_session.py`,
`src/antennadesk/persistence/container.py`,
`src/antennadesk/application/use_cases/project_bundle.py`,
`src/antennadesk/ui/app.py`, tests under `tests/ui`,
`tests/unit/persistence`, `tests/unit/application`, and
`tests/integration/persistence`.

**Effort:** M (3–5 days). **Risk:** medium; the autosave change touches a
worker lifecycle and must preserve the no-hang/no-data-loss behavior under a
slow filesystem.

**Implementation record (2026-12-14):**

- `AutosaveRecovery` serializes save/load/clear with a lock and epoch;
  `RecoveryWriteWorker` skips a stale epoch. `RecoveryController.clear()`
  discards pending work, increments a generation to ignore late callbacks, and
  waits for the active worker before unlinking recovery files; `close()`
  invalidates callbacks and bounds the wait. Slow-write tests cover explicit
  save, close, pending discard, and late callbacks.
- `ProjectSession.release_cached_patterns()` now also removes
  pattern-bearing summary entries; `MainWindow` calls it on design switches,
  project replacement, and close. The integration test verifies
  `load_run_without_patterns()` returns no far-field after release.
- `ProjectContainerRepository.open_session()` sums manifest entry sizes and
  pattern sizes and rejects an over-limit container before reading deferred
  run payloads; a small-limit test uses two deferred runs and a read guard.
- Bundles reject case-insensitive duplicate ZIP entries and manifest asset
  paths (`assets/Foo.jpg`/`assets/foo.jpg`) instead of relying on filesystem
  behavior.
- Atomic project, recovery, and bundle replaces call best-effort
  `fsync_directory()` after `os.replace`; integration tests verify the call
  and a truncated-bundle test checks the failure path. Limited to bounded
  durability checks, not a general fault-injection rewrite.
- No schema, container-version, solver, or numerical-reference change.

### EV1 — Scientific evidence and convergence guard (P1/P2, M)

**Status:** not started. **Depends on:** QG1 (soft) for the solver-required
gate; the evidence work itself is independent.
**Goal:** make the scientific claims match the tests and make convergence,
directivity, and provenance explicit.

**Scope:**

1. **Cobweb evidence.** The validation table declares ±5% 2:1/3:1 bandwidth
   and ±1 dB modelled 20 m gain, but the test only checks frequency/R/SWR and
   the 0.22.0 release QA says the model does not reproduce the gain. Remove the
   untested tolerances, degrade the row to C, or add an equivalent-condition
   test; do not keep a claim the product cannot verify. Update
   `VALIDATION_PLAN.md`, `EVIDENCE_AUDIT.md`, and the CW1 release notes.
2. **Convergence gate.** Make the convergence test require a meaningful verdict
   for canonical dipole/vertical/Yagi cases, not just membership in the enum.
   Run the full ladder, document any accepted exception, and review the 0.05λ
   default; consider 0.025λ or automatic refinement for impedance/SWR. Add
   Moxon/folded/Cobweb only after the canonical gate is stable.
3. **Finite-ground directivity.** Define whether the displayed directivity is
   structure-corrected or total; add a finite-ground power-budget/pattern test
   over the hemisphere, or relabel the metric honestly. Align ADR-0015,
   `RESULT_METRICS.md`, reports, and help text.
4. **ZS6BKW and LPDA provenance.** Justify the ZS6BKW 0.3 SWR tolerance per
   band and clean the segmentation warnings, or lower the evidence level. Rename
   the LPDA impedance assertion as a `nec2c` regression baseline; keep gain/F/B
   as the published Cebik/NEC-4 oracle. Add the commercial 450 Ω ZS6BKW variant
   if it is cheap.
5. **Evidence taxonomy and guard.** Add a `reference_type`
   (`measurement` / `published_model` / `analytical`) to the evidence registry
   and show it in the confidence card/report. Add a claims-to-tests manifest:
   every A/B tolerance must have a test or an explicit “not verified” marker;
   a row cannot claim a tolerance without one.
6. **Measurement (P2, blocked by hardware).** Start the existing
   experimental-validation protocol for one dipole (VNA S11 and, if possible,
   gain). Do not invent a reference number; if no hardware exists, keep the
   protocol ready and mark the item blocked.

**Tests and validation:**

- Evidence manifest test: every A/B row has a test reference or an explicit
  unverified flag; the Cobweb row matches the actual assertions.
- Convergence test that expects `converged` for the canonical cases or records
  a documented exception; a non-converged canonical case fails.
- Finite-ground budget/directivity test with a published invariant or an
  integrated pattern; the label matches the computation.
- ZS6BKW test with justified tolerance/segmentation and optional 450 Ω variant;
  LPDA impedance test renamed as regression.
- Evidence taxonomy test in the confidence card/report; docs truth.
- Measurement record, if hardware becomes available; otherwise the blocked
  status is explicit.

**Acceptance:**

- Cobweb no longer claims an untested bandwidth/gain tolerance.
- Canonical convergence is a gate, not a free-form enum membership check.
- Finite-ground directivity is defined and tested or relabelled.
- ZS6BKW/LPDA evidence levels match their actual oracles.
- Every A/B tolerance has a test or an explicit unverified marker.
- Measurement remains explicitly blocked until data exists.

**Likely files:** `src/antennadesk/domain/design/evidence.py`,
`src/antennadesk/domain/design/estimators.py` if a reference type is added,
`src/antennadesk/reporting/design_summary.py`,
`src/antennadesk/ui/dialogs/design_from_frequency_dialog.py`,
`tests/integration/simulation/*`, `tests/unit/domain/design/test_evidence.py`,
`docs/VALIDATION_PLAN.md`, `docs/EVIDENCE_AUDIT.md`,
`docs/CONVERGENCE_STUDY.md`, `docs/RESULT_METRICS.md`, `docs/STATUS.md`.

**Effort:** M (4–6 days, excluding measurement). **Risk:** medium; convergence
and directivity may expose genuine model limitations. Record them honestly
rather than tuning tolerances to keep the current claims.

**Implementation record (2026-12-14):**

- Cobweb tolerance now states only the tested claims: matched band-center
  resonance ±2%, 20 m pre-balun resistance 12 ±2 Ω, and a SWR ≤1.5 regression
  gate. The untested ±5% bandwidth and ±1 dB gain tolerances are removed; the
  ARRL/MFJ comparison is background only. EVIDENCE_AUDIT/VALIDATION_PLAN and
  both language catalogs were updated.
- Convergence now uses a relative SWR change (2% converged, 5% marginal) rather
  than an absolute 0.05 delta. The solver gate runs the full four-density
  default ladder: dipole converges; radial vertical and Yagi are accepted
  marginal exceptions at the two finest default points, and the refined
  `0.025/0.0125/0.00625 λ` ladder converges all canonical cases.
- Finite-ground directivity is defined and labelled as structure-corrected
  total directivity: NEC power gain minus the structure-efficiency term,
  excluding feed-chain/mismatch losses. NEC ground patterns are upper
  hemisphere only; a power-budget/pattern test checks the budget, the formula,
  and the hemisphere without renormalizing the truncated pattern.
- ZS6BKW moved from A to B; its 0.3 SWR band is documented as a nec2c
  regression gate, and the low-band source-stub warning is explicit. LPDA gain,
  front-to-back, currents, and dimensions remain the published Cebik/NEC-4
  oracle; impedance is a renamed nec2c regression baseline.
- Added `ReferenceType` (`measurement`/`published_model`/`analytical`) to the
  evidence registry and confidence/report rows, plus `evidence_claims.py` with
  a test-reference manifest. A guard verifies every A/B row has a claim and
  every referenced test function exists.
- Measurement remains blocked: the protocol in
  `EXPERIMENTAL_VALIDATION_PROTOCOL.md` is ready, but no hardware measurement
  exists and no value was invented.

### Track order and acceptance

| Item | Priority | Size | Depends on | Outcome |
|---|---|---|---|---|
| UX83 | P1 | M | none | Report units, 1366×768 screen fit, bilingual validation errors, plurals |
| PF5 | P1 | M | QG3 (soft) | Autosave race, pattern-cache release, expanded limit, bundle casefold, bounded durability |
| EV1 | P1/P2 | M | QG1 (soft) | Cobweb evidence correction, convergence gate, finite-ground directivity, provenance, claims guard; measurement blocked by hardware |

UX83, PF5, and EV1 are done. The only remaining EV1 slice is the hardware
measurement, which stays blocked until a VNA/range and a documented installation
exist.

**Track acceptance:** no imperial report mixes units; `MainWindow` is usable at
1366×768 or the minimum is documented and tested; Spanish validation errors are
fully translated; plural forms are correct; autosave/cache/limits/bundles match
their documented contracts; Cobweb/convergence/directivity claims match their
tests; every A/B tolerance has a test or an explicit unverified marker; the
full gate is green; no solver result, canonical unit, schema, container, or
numerical reference changes without an explicit owner decision.

### Remaining audit follow-ups (not in QG1–QG3 or UX83/PF5/EV1)

These are recorded so they are not lost; schedule them after the three packs or
fold one into a product slice when it becomes urgent.

- **P2 UI/reporting:** real modal end-to-end interaction (partial 2026-12-14:
  the catalog dialog and the construction-sheet dialog run a real `exec()`
  with timer-driven mouse clicks; partial 2026-12-30: preferences
  accept/cancel, feed-line, site-ground, loads, and balun-loss workflows now
  also run real modal loops; the rest of the modal matrix is open); visual
  regression lane; PDF/HTML content beyond magic bytes (partial 2026-12-22:
  exporter HTML/construction-sheet content and ZIP entries are asserted;
  partial 2026-12-30: rendered Qt PDF text is decoded and
  report/construction/export sections, patterns, diagnostics, records,
  preflight, BOM, captions, and wire schedules are asserted); 1366×768/DPI
  visual QA record.
- **P2 process/supply chain:** native AppImage/deb/Windows build before the
  tag; benchmark trend thresholds; SBOM/signing/secret scanning; remaining
  error-path coverage outside the ratcheted worker/UI/domain/reporting files.
  Test-suite duration/flaky ledger implemented 2026-12-30
  (`scripts/test_ledger.py`, `docs/TEST_LEDGER.md`, CI `test-ledger` artifact).

**2026-12-22 owner-approved floor ratchet:** direct worker/entrypoint tests and
the full gate (`6,914 passed, 1 skipped`; 246 solver-marked tests; total
coverage 90.01%) raised the nine covered critical worker floors in
`scripts/check_coverage_gates.py` from 53.50–67.40 to 95.80–99.00
(`docs/QUALITY_GATES.md`). A same-day UI/export pass added 99.00 floors for
`ui/app.py`, `ui/exporters.py`, `ui/dialogs/construction_dialog.py`,
`ui/dialogs/flower_pot_dialog.py`, and `ui/dialogs/endfed_dialog.py` (all
100.00%); full gate then `6,957 passed, 1 skipped`, 36 floors, total coverage
90.29%. A domain/reporting/DXF pass added 96.20 for
`domain/design/comparison.py` (measured 97.24%) and 99.00 for
`domain/antennas/dimensions.py`, `domain/antennas/feed_connection.py`,
`domain/design/evidence_claims.py`, `reporting/html_report.py`, and
`ui/geometry/dxf_export.py` (all 100.00%); full gate then `6,991 passed,
1 skipped`, 42 floors, total coverage 90.45%. A residual domain/UI pass added
99.00 floors for `ui/dialogs/ocfd_dialog.py`, `ui/recent_actions.py`,
`domain/optimization/constraints.py`, `domain/simulation/run.py`,
`domain/design/yagi_reference.py`, and `reporting/localization.py` (all
100.00%), plus 91.00 for `domain/antennas/inverted_l.py` (measured 92.00%) and
92.10 for `domain/antennas/two_port.py` (measured 93.18%); final full gate:
`7,012 passed, 1 skipped`, 50 floors, total coverage 90.56%. An optimizer-core
pass added 99.00 floors for `domain/optimization/descriptor.py` and
`application/use_cases/optimize_dipole_length.py` (both 100.00%), 97.80 for
`domain/optimization/multi_variable.py` (measured 98.88%), and 94.30 for
`application/feed_network_y.py` (measured 95.35%); final full gate:
`7,030 passed, 1 skipped`, 54 floors, total coverage 90.68%. A length-optimizer
pass added 96.90 for `domain/optimization/length.py` (measured 97.98%); final
full gate: `7,040 passed, 1 skipped`, 55 floors, total coverage 90.83%. An
RF-domain coverage pass added 98.80 for `domain/antennas/feed_network.py`
(measured 99.86%), 97.70 for `domain/design/sweep.py` (measured 98.74%), and
99.00 floors for `domain/antennas/feed.py`, `domain/design/tuner.py`,
`domain/simulation/band_result.py`, `domain/simulation/budget.py`,
`reporting/terminated_loop_reporting.py`, and `ui/construction_package.py`
(all 100.00%); final full gate: `7,070 passed, 1 skipped`, 63 floors, total
coverage 91.17% (domain 94.45%, reporting 95.73%, UI 88.97%). No product code
changed.

**2026-12-22 help/accessibility pass (UI help only):** added bilingual help for
all menus, submenus, and previously uncovered menu actions, StartPage example
actions and the empty recent-projects state, plus accessible names and help on
polar pattern views with language refresh; final full gate: `7,074 passed,
1 skipped`, 246 solver-marked tests, 63 floors, total coverage 91.18% (domain
94.45%, reporting 95.73%, UI 88.98%). No solver, schema, container,
numerical-reference, or report-format change.

**2026-12-22 dynamic-button help pass (UI help only):** added help for EndFed
preset, Moxon reference, custom panel, Loads, transmission-line, component
calculator, convergence, live-tuning, tuner, and preferences buttons; fixed the
dipole family-row tooltip; synced toolbar action accessibility; and added a
generic app-button help guard with every concrete form in the matrices. Final
full gate: `7,090 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total
coverage 91.18% (domain 94.45%, reporting 95.73%, UI 88.98%). No solver, schema,
container, numerical-reference, or report-format change.

**2026-12-22 Apply Best adapter pass (tests only):** exercised every supported
family's UI adapter (spec build, perturbed parameter application, form and
project commit) for all 34 supported optimizer types. Final full gate:
`7,091 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total coverage
91.18% (domain 94.45%, reporting 95.73%, UI 88.98%). No product code changed.

**2026-12-22 registry-derived matrix and docs-drift pass:** discovered form
classes and dialog base classes from source, added the missing `CobwebDialog`
layout route and widened its initial size to 820×860 for Spanish/large text,
validated every parameter type against the catalog entry and label registry,
and guarded the schema migration range and coverage-floor counts from the
actual reader/script/docs. Final full gate: `7,140 passed, 1 skipped`, 246
solver-marked tests, 63 floors, total coverage 91.18% (domain 94.45%, reporting
95.73%, UI 88.99%). UI layout adjustment and test/doc changes only; no solver,
schema, container, report-format, dependency, or numerical-reference change.

**2026-12-23 construction-sheet refactor:** extracted the 1,140-line
`render_construction_sheet` body into `reporting/construction_sheet_sections.py`
(context plus focused section/family helpers) behind the unchanged public
facade. Rendered HTML was verified byte-for-byte identical across all 38
parameter types in English and Spanish and rich result/preflight/figure/imperial
scenarios. Final full gate: `7,140 passed, 1 skipped`, 246 solver-marked tests,
63 floors, total coverage 91.20% (domain 94.45%, reporting 95.95%, UI 88.99%).
No behavior, schema, container, solver, report-format, dependency, or
numerical-reference change. Next technical-debt target: `ui/geometry/builder.py`
`_summary`.

**2026-12-23 geometry summary refactor:** extracted the 1,331-line
`ui/geometry/builder.py:_summary` body into
`ui/geometry/summary_sections.py` with a shared `SummaryContext`, per-family
helpers, generic fallback, and finalizer; the `_summary` wrapper keeps the
existing signature and behavior. Summary strings and note mutations were
verified byte-for-byte identical across 7,612 scenarios (all 38 parameter types
in English/Spanish, legacy and adaptive formatters, plan/elevation/3D modes,
multi-band active bands, contract cases, legacy/custom fallbacks, and
`build_scene` integration). Final full gate: `7,140 passed, 1 skipped`, 246
solver-marked tests, 63 floors, total coverage 91.23% (domain 94.45%, reporting
95.95%, UI 89.06%). No behavior, schema, container, solver, report-format,
dependency, or numerical-reference change. Remaining large-file candidates:
`ui/i18n.py` translation tables and `ui/main_window.py` (higher risk).

**2026-12-23 i18n table split:** moved `Language` to `ui/language.py` and split
the 4,465-entry translation literal into nine domain modules under
`ui/i18n_tables/`; `ui/i18n.py` now holds only the merge, `Translator`, and
re-exports. The full mapping was verified key-for-key identical and the
duplicate-key AST guard now scans all table modules. Final full gate:
`7,140 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total coverage
91.23% (domain 94.45%, reporting 95.95%, UI 89.07%). No behavior, UI text,
schema, container, solver, report-format, dependency, or numerical-reference
change. Remaining large-file candidate: `ui/main_window.py`.

**2026-12-23 main-window planning extraction:** moved the pure
`MainWindow._preserve_estimate_context` and `_replanned_spec` implementations
to `ui/estimate_context.py` and `ui/segmentation_planning.py`; `MainWindow`
keeps thin wrappers with unchanged private signatures and behavior. Its line
count drops from 8,563 to 8,334 and it sheds now-unused domain/application
imports. Results and errors were verified identical across 1,980
estimate-context pairs and 432 replanned-spec scenarios over all 38 families
and custom conversions. Final full gate: `7,140 passed, 1 skipped`, 246
solver-marked tests, 63 floors, total coverage 91.23% (domain 94.45%, reporting
95.95%, UI 89.08%, critical `main_window.py` 78.11% against the 76.20% floor).
Next main-window slice candidates: `_build_actions`, `_build_ui`, and
`retranslate` (large UI construction/translation methods; higher risk, so
preserve private method facades and snapshot widget/menu/action state).

**2026-12-23 main-window retranslation extraction:** moved the 404-line
`MainWindow.retranslate` body to `ui/main_window_translation.py` as
`retranslate_window(window)`; `MainWindow.retranslate()` remains a thin wrapper
and the now-unused help imports were removed from `main_window.py`, which drops
from 8,334 to 7,932 lines. The complete UI snapshot was verified identical
across 4,368–4,377 widgets and 122 actions per scenario for empty, dipole, and
custom windows in English and Spanish. Final full gate: `7,140 passed,
1 skipped`, 246 solver-marked tests, 63 floors, total coverage 91.24% (domain
94.45%, reporting 95.95%, UI 89.08%, critical `main_window.py` 77.14% against
the 76.20% floor). Next main-window slice candidates: `_build_actions` (needs
reviewed host typing/action ownership for mypy) and `_build_ui` (largest
remaining method, 1,054 lines, requiring explicit attribute ownership or
same-class decomposition).

**2026-12-23 main-window action-builder extraction:** moved `_build_actions`
to `ui/main_window_actions.py` as `build_main_window_actions(window)`,
returning a typed `MainWindowActions` dataclass of all 78 action-related
attributes; `MainWindow._build_actions()` remains a thin wrapper assigning the
existing private attributes so mypy keeps checking all consumers. The explicit
`QWhatsThis` re-export remains in `main_window.py` for existing monkeypatch
tests. `main_window.py` drops from 7,932 to 7,795 lines. The UI snapshot was
verified identical across 4,368–4,377 widgets and 122 actions per scenario for
empty, dipole, and custom windows in English and Spanish. Final full gate:
`7,140 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total coverage
91.26% (domain 94.45%, reporting 95.95%, UI 89.11%, critical `main_window.py`
76.76% against the 76.20% floor). Next main-window candidate: `_build_ui`
(largest remaining method, 1,054 lines, needing explicit widget ownership or
same-class sectioning).

**2026-12-23 main-window UI-builder extraction:** moved the 1,054-line
`_build_ui` body to `ui/main_window_ui.py` as `build_main_window_ui(window)`,
declaring all 172 widget attributes on `MainWindow` while keeping the thin
`_build_ui()` wrapper and identical construction order. `main_window.py` drops
from 7,795 to 6,903 lines. The UI snapshot was verified identical across
4,368–4,377 widgets and 122 actions per scenario for empty, dipole, and custom
windows in English and Spanish. Added `tests/ui/test_main_window_internal_dispatch.py`
(10 tests) covering every next-step action kind, starting-dimension pristine
dispatch for all 14 families, and all generator-editing dialog/error/no-project
branches; this raised critical `main_window.py` coverage from 74.54% to 76.57%.
Final full gate: `7,150 passed, 1 skipped`, 246 solver-marked tests, 63 floors,
total coverage 91.42% (domain 94.45%, reporting 95.95%, UI 89.39%, critical
`main_window.py` 76.57% against the 76.20% floor). Next main-window debt
candidates: project open/save/bundle/session workflows and remaining
dialog-action handlers, to be grouped into collaborators by workflow.

**2026-12-23 main-window save/bundle workflow extraction:** moved 15 save,
design-only save, bundle, oversized-project, confirmation, and save-changes
methods to `ui/project_save_workflow.py` (458 lines); `MainWindow` keeps thin
wrappers, the export `history_action` decorator, and wrapper-supplied
`ExportProjectBundle`/`ImportProjectBundle` services for monkeypatch
compatibility. `main_window.py` drops from 6,903 to 6,614 lines. All 130
project/bundle/recovery tests pass and the UI snapshot remains identical.
Final full gate: `7,150 passed, 1 skipped`, 246 solver-marked tests, 63 floors,
total coverage 91.41% (domain 94.45%, reporting 95.95%, UI 89.40%, critical
`main_window.py` 76.77% against the 76.20% floor). Next main-window candidates:
open/read/lazy-design-load workflow (`_open_project_path`, `_bind_project_read`,
`_start_design_read`, and callbacks), recovery/recent actions, and remaining
dialog-action groups; add error-path tests for the extracted save workflow.

**2026-12-23 main-window project-open workflow extraction:** moved
`_open_project_path`, `_bind_project_read`, `_start_design_read`,
`_on_design_read_succeeded/failed/finished`, `_offer_design_only_open`, and
`open_project` to `ui/project_open_workflow.py` (156 lines); `MainWindow` keeps
thin wrappers and lazy-worker callbacks. `main_window.py` drops from 6,614 to
6,513 lines. The 74 project/pattern/bundle/recent tests pass and the UI
snapshot stays identical. Final full gate: `7,150 passed, 1 skipped`, 246
solver-marked tests, 63 floors, total coverage 91.41% (domain 94.45%,
reporting 95.95%, UI 89.39%, critical `main_window.py` 77.57% against the
76.20% floor). The new module is at 41.03% coverage; next add direct tests for
design-read generation/stale-result handling, design-only open reject/error,
and bind-without-design paths, then extract autosave/recovery/recent actions.

**2026-12-23 project workflow error-path tests:** added
`tests/ui/test_project_workflows.py` (14 tests) covering open/read errors with
`show_error` on/off, design-only recovery reject/error, bind-without-design,
design-read worker start/cancel and stale/band/run callbacks, save overwrite
errors, bundle cancellation/missing assets/empty-project/no-project
paths, oversized-project prompt choices, and compacting-session handling.
Branch coverage reached 99.15% for `project_open_workflow.py` and 99.35% for
`project_save_workflow.py`. Final full gate: `7,164 passed, 1 skipped`, 246
solver-marked tests, 63 floors, total coverage 91.58% (domain 94.45%,
reporting 95.95%, UI 89.69%, critical `main_window.py` 77.70% against the
76.20% floor). Test-only change. Next main-window slice: extract
autosave/recovery/recent actions.

**2026-12-28 main-window recovery/recent workflow extraction:** moved
`open_recent_project`, `remove_recent_project`, `_restore_last_project`,
`_autosave_now`, `_on_autosave_finished`, and `_startup_recovery` to
`ui/project_recovery_workflow.py` (86 lines); `MainWindow` keeps thin wrappers
and callbacks. `main_window.py` drops from 6,513 to 6,466 lines. The 119
recovery/recent/project/preferences tests pass. Final full gate: `7,164 passed,
1 skipped`, 246 solver-marked tests, 63 floors, total coverage 91.59% (domain
94.45%, reporting 95.95%, UI 89.69%, critical `main_window.py` 77.81% against
the 76.20% floor). The new module is at 74.29% coverage; next add tests for its
recent-open cancel branch, restore-missing status branch, and autosave
finished/error paths, then continue with variant/template and remaining
dialog-action groups.

**2026-12-28 project recovery workflow tests:** added three tests to
`tests/ui/test_project_workflows.py` covering cancel-before-open recent
actions, restore-missing status updates, autosave form/save failures and
finished retry state, disabled-recovery clearing, and fallback-to-last-recent
startup preference. `project_recovery_workflow.py` reached 100% branch
coverage; `project_open_workflow.py` is 99.15% and `project_save_workflow.py`
99.35%. Final full gate: `7,167 passed, 1 skipped`, 246 solver-marked tests,
63 floors, total coverage 91.61% (domain 94.45%, reporting 95.95%, UI 89.72%,
critical `main_window.py` 77.81% against the 76.20% floor). Test-only change.
Next main-window slice: extract variant/template handlers (`new_variant`,
`rename_variant`, `delete_variant`, `change_template`, `new_antenna_from_key`,
and `new_antenna`).

**2026-12-28 main-window variant/template workflow extraction:** moved
`change_template`, `_catalog_context`, `new_antenna_from_key`, `new_antenna`,
`new_variant`, `rename_variant`, and `delete_variant` to
`ui/project_variants_workflow.py` (298 lines); wrappers retain history
decorators and inject `AntennaCatalogDialog` for monkeypatch compatibility.
`main_window.py` drops from 6,466 to 6,232 lines. All 210
template/preset/material/project/undo/advisor tests pass. Final full gate:
`7,167 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total coverage
91.61% (domain 94.45%, reporting 95.95%, UI 89.73%, critical `main_window.py`
78.26% against the 76.20% floor). The new module was at 69.00% coverage; the
next slice added error/cancel tests and reached 100%.

**2026-12-28 project variant/template workflow coverage:** added 13 tests in
`tests/ui/test_project_variants_workflow.py` covering missing-project, save
prompt, catalog cancel/empty/unknown selection, selection and apply failures,
declined confirmation, stacked/dual Yagi material preservation, and variant
create/rename/delete validation and cancel paths. `project_variants_workflow.py`
reached 100% branch coverage. Final full gate: `7,180 passed, 1 skipped`, 246
solver-marked tests, 63 floors, total coverage 91.69% (domain 94.45%,
reporting 95.95%, UI 89.86%, critical `main_window.py` 78.26% against the
76.20% floor). Test-only change.

**2026-12-28 main-window import/export workflow extraction and coverage:**
moved `import_vna_data`, `import_vna_paths`, `import_nec_deck`, and
`import_mmana_file` into `ui/project_import_workflow.py` (134 lines), and moved
`_current_export_data`, `_design_export_context`, `_result_export_context`,
`_run_export`, the result/design/geometry/report/NEC export handlers,
`_current_nec_deck`, and `copy_nec_deck` into
`ui/project_export_workflow.py` (240 lines); `main_window.py` drops from 6,232
to 6,017 lines. Added 18 tests in
`tests/ui/test_project_import_export_workflow.py` covering missing-project and
cancel paths, import failures and warnings, export failures, and NEC-deck
solver/exporter errors; both new modules reached 100% branch coverage. Final
full gate: `7,198 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total
coverage 91.77% (domain 94.45%, reporting 95.95%, UI 89.99%, critical
`main_window.py` 78.71% against the 76.20% floor). Internal UI refactor plus
test-only coverage.

**2026-12-28 main-window analysis-tools workflow extraction and coverage:**
moved measurement sessions, project journal, measurement comparison, tolerance
robustness, parameter sweep, guided experiments, tuning, measurement edit/delete,
and support helpers into `ui/analysis_tools_workflow.py` (473 lines); wrappers
retain history decorators and inject dialog classes for monkeypatch
compatibility. `main_window.py` drops from 6,017 to 5,698 lines. Added 11 tests
in `tests/ui/test_analysis_tools_workflow.py` covering validation, cancel,
empty-selection, apply-failure, and comparison-selection branches;
`analysis_tools_workflow.py` reached 100% branch coverage. Final full gate:
`7,209 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total coverage
91.91% (domain 94.45%, reporting 95.95%, UI 90.23%, critical `main_window.py`
79.77% against the 76.20% floor). Internal UI refactor plus test-only coverage.

**2026-12-28 main-window design-editing workflow extraction and coverage:**
moved `convert_to_custom_wires`, `edit_generator`, `edit_custom_wires`,
`show_reference_library`, and `show_antenna_advisor` into
`ui/design_editing_workflow.py` (255 lines); wrappers retain history decorators
and inject dialog services so existing monkeypatches keep working.
`main_window.py` drops from 5,698 to 5,524 lines. Added 4 tests in
`tests/ui/test_design_editing_workflow.py` covering missing-project,
custom-conversion failure, custom edit cancel/error/success, reference library
cancel/no-selection/band-plan failure/create failure, and advisor
cancel/rejected/no-selection branches; `design_editing_workflow.py` reached
100% branch coverage. Final full gate: `7,213 passed, 1 skipped`, 246
solver-marked tests, 63 floors, total coverage 91.98% (domain 94.45%,
reporting 95.95%, UI 90.34%, critical `main_window.py` 80.21% against the
76.20% floor). Internal UI refactor plus test-only coverage. Next main-window
slice: configuration/construction dialog handlers or simulation/result actions.

**2026-12-28 main-window configuration workflow extraction and coverage:**
moved component calculators, materials reference, feed-chain budget,
feed-connection detail, feed-matching summary refresh, installation-profile
editor, site-ground dialog, and installation-summary refresh into
`ui/configuration_workflow.py` (237 lines); wrappers retain history decorators
and inject dialog classes for monkeypatch compatibility. `main_window.py` drops
from 5,524 to 5,386 lines. Added 7 tests in
`tests/ui/test_configuration_workflow.py` covering calculator seeding,
materials acceptance without feed line/project, feed-chain errors and success,
feed-connection/installation/site-ground missing-project paths, cancel/unchanged
branches, and missing installation widgets; `configuration_workflow.py` reached
100% branch coverage. Final full gate: `7,220 passed, 1 skipped`, 246
solver-marked tests, 63 floors, total coverage 92.02% (domain 94.45%,
reporting 95.95%, UI 90.41%, critical `main_window.py` 80.50% against the
76.20% floor). Internal UI refactor plus test-only coverage. Next main-window
slice: construction/preflight dialog handlers or simulation/result actions.

**2026-12-28 main-window construction workflow extraction and coverage:**
moved loads and transmission-line editors, preflight report/dialog/action
dispatch, as-built construction record, BOM costs, and construction sheet into
`ui/construction_workflow.py` (297 lines); wrappers retain history decorators
and inject dialog classes for monkeypatch compatibility (including the preflight
custom-parameters type). `main_window.py` drops from 5,386 to 5,190 lines. Added
5 tests in `tests/ui/test_construction_workflow.py` covering loads/lines
missing-project/form-dirty/cancel paths, preflight report/dialog errors,
preflight action NONE/unknown/current-widget fallback, construction/BOM cancel
paths, and geometry OSError fallbacks; `construction_workflow.py` reached 100%
branch coverage. Final full gate: `7,225 passed, 1 skipped`, 246 solver-marked
tests, 63 floors, total coverage 92.10% (domain 94.45%, reporting 95.95%, UI
90.56%, critical `main_window.py` 81.32% against the 76.20% floor). Internal UI
refactor plus test-only coverage. Next main-window slice: simulation/result
actions or comparison/optimization dialog handlers.

**2026-12-28 main-window comparison workflow extraction and coverage:**
moved `compare_variants`, `_default_comparison_basis`,
`_build_comparison_runs`, `_start_comparison`, `_on_comparison_progress`,
`_on_comparison_finished`, `_on_comparison_failed`, and
`_cancel_comparison_if_running` into `ui/comparison_workflow.py` (241 lines);
wrappers retain dialog-service injection. `main_window.py` drops from 5,190 to
5,028 lines. Added 6 tests in `tests/ui/test_comparison_workflow.py` covering
two-design gating/signal wiring, missing-project basis/runs errors, frequency
fallback, start-comparison guards/worker start, progress/finish/failure
callbacks, and cancel-if-running paths; `comparison_workflow.py` reached 100%
branch coverage. Final full gate: `7,231 passed, 1 skipped`, 246 solver-marked
tests, 63 floors, total coverage 92.20% (domain 94.45%, reporting 95.95%, UI
90.73%, critical `main_window.py` 82.79% against the 76.20% floor). Internal UI
refactor plus test-only coverage. Next main-window slice: simulation/result
actions or optimization dialog handlers.

**2026-12-28 main-window optimization workflow extraction and coverage:**
moved optimization preparation, family/length/synthesis dialogs, band edges,
and all element optimizers into `ui/optimization_workflow.py` (580 lines);
wrappers retain history decorators and inject optimization services for
monkeypatch compatibility. `main_window.py` drops from 5,028 to 4,614 lines.
Added 14 tests in `tests/ui/test_optimization_workflow.py` covering preparation
validation, current-design adapter/hexbeam fallbacks, length/synthesis errors
and cancellation, element-family guards, fan success/apply failures, and
zs6bkw non-generator/missing-project paths; `optimization_workflow.py` reached
100% branch coverage. Final full gate: `7,245 passed, 1 skipped`, 246
solver-marked tests, 63 floors, total coverage 92.34% (domain 94.45%,
reporting 95.95%, UI 90.97%, critical `main_window.py` 84.23% against the
76.20% floor). Internal UI refactor plus test-only coverage. Next main-window
slice: simulation/result actions (worker callbacks, band analysis, live tuning)
or preferences/solver actions.

**2026-12-28 main-window preferences/solver workflow extraction and coverage:**
moved result invalidation on solver change, solver preference/status switching,
solver location, current/save/show/apply preferences into
`ui/preferences_workflow.py` (216 lines); wrappers retain dialog-service
injection. `main_window.py` drops from 4,614 to 4,465 lines. Added 7 tests in
`tests/ui/test_preferences_workflow.py` covering optional-result invalidation,
provider/error/close/unchanged solver switches, solver-status failures,
locate-solver cancel/missing-factory/close/same-solver paths, rejected
preferences, geometry visibility/height branches, and autosave enabled/disabled
transitions; `preferences_workflow.py` reached 100% branch coverage. Final full
gate: `7,252 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total
coverage 92.39% (domain 94.45%, reporting 95.95%, UI 91.05%, critical
`main_window.py` 84.62% against the 76.20% floor). Internal UI refactor plus
test-only coverage. Next main-window slice: simulation/result actions (worker
callbacks, band analysis, live tuning).

**2026-12-29 main-window simulation-results workflow extraction and coverage:**
moved band-analysis progress/finished callbacks, band selection, simulation
finished/failed callbacks, worker success/failure/thread-finished dispatch, and
`cancel_simulation` into `ui/simulation_results_workflow.py` (207 lines);
`main_window.py` drops from 4,465 to 4,320 lines. Added 6 tests in
`tests/ui/test_simulation_results_workflow.py` covering empty-band and
missing-project analysis, incomplete-band skipping/recording, pending
diagnostics, error-result diagnostics/fallback, band-selection guards, worker
dispatch, and cancel guards; `simulation_results_workflow.py` reached 100%
branch coverage. Final full gate: `7,258 passed, 1 skipped`, 246 solver-marked
tests, 63 floors, total coverage 92.42% (domain 94.45%, reporting 95.95%, UI
91.11%, critical `main_window.py` 84.92% against the 76.20% floor). Internal UI
refactor plus test-only coverage. Next main-window slice: simulation launch
(`simulate`, `analyze_bands`, `_start_band_analysis`, convergence, progress) and
live tuning/tuner/about actions.

**2026-12-29 main-window simulation-launch workflow extraction and coverage:**
moved simulation phase, launch, convergence study, band-analysis dialog/launch,
band worker start, and `project_size_action` into `ui/simulation_workflow.py`
(356 lines); wrappers inject workers/dialogs and preserve `project_size_action`
via `main_window`. `main_window.py` drops from 4,320 to 4,043 lines. Added 10
tests in `tests/ui/test_simulation_workflow.py` covering phase updates,
simulation guards/solver/apply errors, Yagi mismatch decline/accept, single-band
fan simulation, convergence/analyze guards, empty-plan dialogs, band-analysis
project/same-plan branches, typed family specs, and budget none/warning-
accepted worker starts; `simulation_workflow.py` reached 100% branch coverage.
Final full gate: `7,268 passed, 1 skipped`, 246 solver-marked tests, 63 floors,
total coverage 92.49% (domain 94.45%, reporting 95.95%, UI 91.23%, critical
`main_window.py` 85.70% against the 76.20% floor). Internal UI refactor plus
test-only coverage. Next main-window slice: live tuning/tuner/about actions,
remaining geometry/canvas handlers, and design-from-frequency/scale actions.

**2026-12-29 main-window frequency-design workflow extraction and coverage:**
moved `design_from_frequency` and `scale_geometry_to_frequency` into
`ui/frequency_design_workflow.py` (136 lines); wrappers retain history
decorators and dialog-service injection. `main_window.py` drops from 4,043 to
3,959 lines. Added 2 tests in `tests/ui/test_frequency_design_workflow.py`
covering missing-project, form-validation, unsupported estimator/scaling,
dialog-cancel, and scale-failure paths; `frequency_design_workflow.py` reached
100% branch coverage. Final full gate: `7,270 passed, 1 skipped`, 246
solver-marked tests, 63 floors, total coverage 92.53% (domain 94.45%,
reporting 95.95%, UI 91.29%, critical `main_window.py` 86.33% against the
76.20% floor). Internal UI refactor plus test-only coverage. Next main-window
slice: live tuning/tuner/about actions and remaining geometry/canvas handlers.

**2026-12-29 main-window live-tuning/About workflow extraction and coverage:**
moved live tuning dialog/apply, tuner matchability, and About into
`ui/live_tuning_workflow.py` (98 lines); wrappers retain dialog-service
injection. `main_window.py` drops from 3,959 to 3,915 lines. Added 4 tests in
`tests/ui/test_live_tuning_workflow.py` covering missing-project/solver/form
validation, unsupported dimensions, dialog callback/apply, simulation guard,
tuner-match missing-result/dialog paths, and About version/translation output;
`live_tuning_workflow.py` reached 100% branch coverage. Final full gate:
`7,274 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total coverage
92.59% (domain 94.45%, reporting 95.95%, UI 91.39%, critical `main_window.py`
87.84% against the 76.20% floor). Internal UI refactor plus test-only coverage.
Next main-window slice: geometry panel/canvas handlers and remaining
view/utility actions.

**2026-12-29 main-window geometry-view/panel workflow extraction and coverage:**
moved geometry panel visibility/height, view/camera linking, hidden-dimension
labels, auto-view selection, and height/zoom controls into
`ui/geometry_view_workflow.py` (300 lines); wrappers preserve behavior.
`main_window.py` drops from 3,915 to 3,779 lines. Added 7 tests in
`tests/ui/test_geometry_view_workflow.py` covering panel-height edge cases,
zero-size collapse, same-state visibility, view/camera guards, hidden-dimension
non-sequences, auto-view selection, and non-numeric zoom/height data;
`geometry_view_workflow.py` reached 100% branch coverage. Final full gate:
`7,281 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total coverage
92.64% (domain 94.45%, reporting 95.95%, UI 91.47%, critical `main_window.py`
88.24% against the 76.20% floor). Internal UI refactor plus test-only coverage.
Next main-window slice: remaining view/utility actions (language/font/unit,
history compaction, events).

**2026-12-29 main-window window-utility workflow extraction and coverage:**
moved history compaction, form-panel width calculation/update, language/font/
unit setters, unit-system form application, form-change dirtying, and
project-name dirtying into `ui/window_utility_workflow.py` (143 lines);
`main_window.py` drops from 3,779 to 3,706 lines. Added 4 tests in
`tests/ui/test_window_utility_workflow.py` covering compact-history missing
project/not-compactable/cancel paths, splitter expansion, form-change guards,
and project-name dirty flows; `window_utility_workflow.py` reached 100% branch
coverage. Final full gate: `7,285 passed, 1 skipped`, 246 solver-marked tests,
63 floors, total coverage 92.65% (domain 94.45%, reporting 95.95%, UI 91.49%,
critical `main_window.py` 88.28% against the 76.20% floor). Internal UI refactor
plus test-only coverage. Next main-window slice: event handlers (drag/drop,
show/close) and remaining core state/actions.

**2026-12-29 main-window event-handler workflow extraction and coverage:**
moved drag-enter/move/drop handlers, layout-on-show initialization, closeEvent,
and `VNA_SUFFIXES` into `ui/window_events_workflow.py` (88 lines); wrappers
preserve `super().showEvent` behavior. `main_window.py` drops from 3,706 to
3,653 lines. Added 4 tests in `tests/ui/test_window_events_workflow.py`
covering local/non-local drag/drop paths, one-time show layout, simulating
close refusal, solver/runner/capture/save/recovery/undo cleanup, hidden-panel
close, and ignored save prompts; `window_events_workflow.py` reached 100%
branch coverage. Final full gate: `7,289 passed, 1 skipped`, 246 solver-marked
tests, 63 floors, total coverage 92.68% (domain 94.45%, reporting 95.95%, UI
91.55%, critical `main_window.py` 89.09% against the 76.20% floor). Internal UI
refactor plus test-only coverage. Next main-window slice: remaining core state/
actions (project/design selection and apply/update flows).

**2026-12-29 main-window feed-matching workflow extraction and coverage:** moved
feed-line configuration, matching-network dialog/design-point/removal flows,
balun-loss configuration, and the current-balun flag into
`ui/feed_matching_workflow.py` (308 lines); `MainWindow` keeps history
decorators and injects dialog services for existing monkeypatches.
`main_window.py` drops from 3,653 to 3,444 lines. Added 8 tests in
`tests/ui/test_feed_matching_workflow.py` covering feed-line and balun-loss
accept/reject/projectless paths, matching-network defaults and cancel review
marking, point-creation and removal guards, current-balun no-op/projectless
paths, and T-network endfed design population; `feed_matching_workflow.py`
reached 100% branch coverage. Final full gate: `7,297 passed, 1 skipped`, 246
solver-marked tests, 63 floors, total coverage 92.75% (domain 94.46%, reporting
95.95%, UI 91.66%, critical `main_window.py` 90.23% against the 76.20% floor).
Internal UI refactor plus test-only coverage. Next main-window slice: remaining
core state/actions (project/design selection and apply/update flows).

**2026-12-29 main-window design-apply workflow extraction and coverage:** moved
`_commit_parameters`, `_apply_fields`, and `apply_design` into
`ui/design_apply_workflow.py` (139 lines); `MainWindow` keeps the
`history.apply_design` decorator and thin wrappers. `main_window.py` drops from
3,444 to 3,357 lines. Added 4 tests in `tests/ui/test_design_apply_workflow.py`
covering missing project/design guards, empty project name, missing form
binding, custom-design attachment updates with result invalidation, and
validation-error reporting; `design_apply_workflow.py` reached 100% branch
coverage. Final full gate: `7,301 passed, 1 skipped`, 246 solver-marked tests,
63 floors, total coverage 92.77% (domain 94.46%, reporting 95.95%, UI 91.69%,
critical `main_window.py` 90.59% against the 76.20% floor). Internal UI refactor
plus test-only coverage. Next main-window slice: project/design selection and
loading state flows.

**2026-12-29 main-window project-state workflow extraction and coverage:** moved
`_restore_project_snapshot`, `_populate_variants`, `_set_variant_combo`,
`_update_custom_panel`, `_select_design`, `_on_variant_changed`,
`_show_empty_state`, and `_set_project` into `ui/project_state_workflow.py`
(424 lines); `MainWindow` keeps wrappers and the `history.apply_design`
decorator on variant changes. `main_window.py` drops from 3,357 to 3,008 lines.
Added 12 tests in `tests/ui/test_project_state_workflow.py` covering snapshot
guards and design fallbacks, variant combo population/index guards,
custom-panel branch paths, missing form bindings, lazy design reads and result
lookup errors/fallbacks, variant dirty-switch/error paths, and project loading
with session release, read results, latest project results, recent paths, and
autosave scheduling; `project_state_workflow.py` reached 100% branch coverage.
Final full gate: `7,313 passed, 1 skipped`, 246 solver-marked tests, 63 floors,
total coverage 92.84% (domain 94.46%, reporting 95.95%, UI 91.82%, critical
`main_window.py` 91.76% against the 76.20% floor). Internal UI refactor plus
test-only coverage. Next main-window slice: remaining project/actions state
helpers and action enablement.

**2026-12-29 main-window action-state workflow extraction and coverage:** moved
`_update_actions`, `_workflow_context`, `_update_workflow_ui`,
`_set_workflow_mode`, `_sync_workflow_controls`, `_on_workflow_combo_changed`,
`_apply_workflow_mode`, `_on_next_step_action`, and
`_on_results_tab_changed` into `ui/action_state_workflow.py` (345 lines);
`MainWindow` keeps wrappers and injects the domain availability helpers so
monkeypatches on `main_window` keep working. `main_window.py` drops from 3,008
to 2,739 lines. Added 5 tests in `tests/ui/test_action_state_workflow.py`
covering missing workflow panels, combo/control guards, invalid workflow
modes, review paths without a selected design, and results-tab marking paths;
`action_state_workflow.py` reached 100% branch coverage. Final full gate:
`7,318 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total coverage
92.87% (domain 94.46%, reporting 95.95%, UI 91.85%, critical `main_window.py`
91.42% against the 76.20% floor). Internal UI refactor plus test-only coverage.
Next main-window slice: result/progress and history/pattern helper state.

**2026-12-29 main-window runtime-state workflow extraction and coverage:** moved
auto-sweep/title/provenance updates, latest-result/session lookup and
materialization, history compaction checks, run-error reporting, band-plan
helpers, result invalidation, status text, progress helpers, solver short
name/metadata, and result status keys into `ui/runtime_state_workflow.py`
(300 lines); `MainWindow` keeps thin wrappers. `main_window.py` drops from
2,739 to 2,605 lines. Added 8 tests in
`tests/ui/test_runtime_state_workflow.py` covering sweep/provenance guards,
session-backed lookups, session materialization and invalid-design filtering,
deduplicated run errors, empty band plans and label fallbacks, result
invalidation guards, status/progress guards, and solver helper failures;
`runtime_state_workflow.py` reached 100% branch coverage. Final full gate:
`7,326 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total coverage
92.91% (domain 94.46%, reporting 95.95%, UI 91.93%, critical `main_window.py`
93.05% against the 76.20% floor). Internal UI refactor plus test-only coverage.
Next main-window slice: history/pattern cache and undo/redo helper state.

**2026-12-29 main-window history-pattern workflow extraction and coverage:**
moved pattern-cache release, target detection, lazy/export loading, pattern
result/failure/finished callbacks, form-change discard prompts, undo/redo,
history action refresh, snapshots/signatures/run IDs, dirty derivation, and
history recording into `ui/history_pattern_workflow.py` (238 lines);
`MainWindow` keeps wrappers and injects `PatternLoadWorker` into pattern
loading. `main_window.py` drops from 2,605 to 2,487 lines. Added 7 tests in
`tests/ui/test_history_pattern_workflow.py` covering running-runner cache
release, pattern target/current/export guards, runner rejection, loaded result
guards and other-design updates, failure and pending-finished paths,
undo/redo guards and discard prompts, broken-stack exceptions, projectless run
IDs, and history-recording guards; `history_pattern_workflow.py` reached 100%
branch coverage. Final full gate: `7,333 passed, 1 skipped`, 246 solver-marked
tests, 63 floors, total coverage 92.98% (domain 94.46%, reporting 95.95%, UI
92.05%, critical `main_window.py` 95.97% against the 76.20% floor). Internal UI
refactor plus test-only coverage. Next main-window slice: simulation spec
builders and custom sweep/pattern controls.

**2026-12-30 main-window simulation-spec workflow extraction and coverage:**
moved base/family/typed simulation-spec assembly, model-quality and project
chain wiring, candidate spec capture, custom sweep options/override and
replanning, single/band budget fitting, custom pattern-resolution/frequency
controls, status text, and budget display into
`ui/simulation_spec_workflow.py` (370 lines); `MainWindow` keeps wrappers.
`main_window.py` drops from 2,487 to 2,278 lines. Added 5 tests in
`tests/ui/test_simulation_spec_workflow.py` covering solver capability guards,
invalid sweep ranges, invalid-model and disabled-pattern budget paths, custom
sweep/pattern status branches, and budget display/reduction paths;
`simulation_spec_workflow.py` reached 100% branch coverage. Final full gate:
`7,338 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total coverage
93.01% (domain 94.46%, reporting 95.95%, UI 92.11%, critical `main_window.py`
97.58% against the 76.20% floor). Internal UI refactor plus test-only coverage.
Next main-window slice: project creation/name helpers, geometry-model helpers,
and remaining small UI helpers.

**2026-12-30 main-window project-creation workflow extraction and coverage:**
moved suggested/asked project naming, project creation from parameters,
starting-dimension pristine marking, example opening, and unique variant
naming into `ui/project_creation_workflow.py` (191 lines); `MainWindow` keeps
wrappers and injects the input dialog and project creator services.
`main_window.py` drops from 2,278 to 2,161 lines. Added 2 tests in
`tests/ui/test_project_creation_workflow.py` covering cancelled examples,
dipole/vertical/unknown examples, and missing-project/duplicate suffix variant
naming; `project_creation_workflow.py` reached 100% branch coverage. Final
full gate: `7,340 passed, 1 skipped`, 246 solver-marked tests, 63 floors, total
coverage 93.04% (domain 94.46%, reporting 95.95%, UI 92.15%, critical
`main_window.py` 99.03% against the 76.20% floor). Internal UI refactor plus
test-only coverage. Next main-window slice: geometry-model/active-band
callbacks, estimate messaging, sweep controls, and small validation helpers.

**2026-12-30 main-window helper workflow extraction and coverage:** moved
sweep-mode/control initialization, estimate-unavailable messages,
HexBeam/Cobweb active-band callbacks, HexBeam optimizer band selection,
geometry-model updates, form binding construction, project dirty marking,
solver-policy error reporting, validation text, and error dialogs into
`ui/window_helpers_workflow.py` (174 lines); `MainWindow` keeps wrappers and
injects `QMessageBox` for error display. `main_window.py` drops from 2,161 to
2,089 lines. Added 5 tests in `tests/ui/test_window_helpers_workflow.py`
covering auto sweep controls, random-wire estimate messages, active-band
callbacks with real/fake geometry, HexBeam fallback/filtered bands, and
autosave-disabled dirty marking; `window_helpers_workflow.py` reached 100%
branch coverage. Final full gate: `7,345 passed, 1 skipped`, 246 solver-marked
tests, 63 floors, total coverage 93.05% (domain 94.46%, reporting 95.95%, UI
92.17%, critical `main_window.py` 99.91% against the 76.20% floor). Internal UI
refactor plus test-only coverage. Next main-window slice: final
action-builder/UI wiring and main-window shell cleanup.

**2026-12-30 main-window action-binding cleanup and full coverage:** added
`MainWindowActionHost` (typed action-attribute mixin) and
`bind_main_window_actions` in `ui/main_window_actions.py`; replaced the 78
explicit action assignments in `MainWindow._build_actions` with one binding
call. `main_window.py` drops from 2,089 to 2,011 lines. Added 2 tests in
`tests/ui/test_window_actions_binding.py` covering typed field binding and the
workflow-combo wrapper; both `main_window.py` and `main_window_actions.py`
reached 100% branch coverage. Final full gate: `7,347 passed, 1 skipped`, 246
solver-marked tests, 63 floors, total coverage 93.05% (domain 94.46%, reporting
95.95%, UI 92.18%, critical `main_window.py` 100.00% against the 76.20%
floor). Internal UI refactor plus test-only coverage. Next main-window slice:
optional initialization/controller setup grouping, then remaining backlog QA
tracks.

**2026-12-30 real-modal interaction matrix expansion:** added timer-driven real
`QDialog.exec()` tests in `tests/ui/test_modal_interaction.py` for
preferences (accept/cancel), feed-line, site-ground, loads, and balun-loss
`MainWindow` workflows, with shared modal-runner and OK/cancel click helpers;
feed-line enables its checkbox and verifies the project feed line, and the
other flows verify accepted modal results/state. Added 6 tests (8 total in
that module). Final full gate: `7,353 passed, 1 skipped`, 246 solver-marked
tests, 63 floors, total coverage 93.06% (domain 94.46%, reporting 95.95%, UI
92.19%, critical `main_window.py` 100.00% against the 76.20% floor). Test-only
QA change; no product behavior, schema, container, solver, report-format,
dependency, or numerical-reference change.

**2026-12-30 PDF/HTML content assertions:** added
`tests/ui/pdf_text_support.py` to extract rendered Qt `QPdfWriter` text via
embedded ToUnicode CMaps/content operators and strengthened report PDF,
construction PDF, exporter HTML/PDF, and construction-dialog assertions for
section headings, solver/status/fingerprint, pattern content,
diagnostics, Spanish localization, construction records/checklists, preflight
findings, BOM totals/currency, multi-view captions, and wire schedules. Added
1 new test and expanded existing assertions. Final full gate: `7,354 passed, 1
skipped`, 246 solver-marked tests, 63 floors, total coverage 93.06% (domain
94.46%, reporting 95.95%, UI 92.19%, critical `main_window.py` 100.00% against
the 76.20% floor). Test-only QA change; no product behavior, schema, container,
solver, report-format, dependency, or numerical-reference change.

**2026-12-30 test duration and flaky ledger:** added
`scripts/test_ledger.py` (JUnit XML parser, deterministic Markdown summary of
run counts/durations, slowest tests, and flaky candidates across runs),
`docs/TEST_LEDGER.md` (baseline snapshot, generation workflow, flaky/quarantine
policy, and duration review guidance), and coverage-job JUnit XML plus
`test-ledger` artifact upload; added `docs`/quality-gate references and 4 unit
tests. Final full gate with real `nec2c`: `7,358 passed, 1 skipped` in 29:31
(1,771.23 s), 246 solver-marked tests, 63 floors, total coverage 93.06%
(domain 94.46%, reporting 95.95%, UI 92.19%, critical `main_window.py` 100.00%
against the 76.20% floor). Process/QA-only change; no product behavior, schema,
container, solver, report-format, dependency, or numerical-reference change.

## Yagi gamma-match evaluation (GM1–GM6, planned 2026-12-11)

**Status:** **GM1 is done 2026-12-17 with decision A (MoMWire-only
experimental full-wave option; the equivalent L/Pi/T network remains the
product path). GM2 is done 2026-12-18 at schema 86 (canonical gamma
geometry/feed/load, validation, and additive schema fields). GM4 is done
2026-12-18 (solver policy, capability gating, fixed segmentation contract, and
result identity). GM3 is done 2026-12-18 (gamma UI/help/scene, feed detail/
schematic, and reports). GM5 is done 2026-12-18 (bounded gamma optimizer
descriptor and numerical/solver QA). GM6 is done 2026-12-18: evidence B/C,
documentation, offscreen QA matrix, and track closure are complete.** The
gamma-match track is closed. Do not change the default solver. **Release:**
closed in development and released as `0.28.0` on 2026-12-18; GM6 itself
created no release/tag and release preparation/publication followed separately.

**Trigger:** the 2026-12-11 review found that MoMWire `bs2` already moves the
Cebik gamma benchmark from the NEC branch to the corrected-MININEC branch
([`SOLVER_CROSS_ENGINE.md`](SOLVER_CROSS_ENGINE.md)): `nec2c` 55.56 − 4.75j /
5.79 dBi / AGT 0.9336; MoMWire 49.48 − 2.39j / 6.23 dBi / AGT 1.0278; published
NEC-4 55.30 − 0.06j / 5.80 dBi / AGT 0.902 and corrected MININEC
50.04 + 0.07j / 6.25 dBi / AGT 1.0005. This weakens the original "NEC-2 is
unreliable" blocker, but it is a published method comparison, not a
measurement. MW1–MW8 are implemented; MW3 is waived, so MoMWire stays
experimental.

**Goal:** decide whether a first-class full-wave gamma match is viable and, if
so, add it as an explicitly experimental option without changing the default
solver, the recorded equivalent-network path, or any existing model result.

**Non-goals:** no default-solver change; no per-antenna solver preference; no
solver mixing inside one run/optimization/comparison; no silent fallback; no
"high accuracy" or "validated" claim; no gamma in dual-polarization, stacked,
or trap Yagi in this track; no conductive boom, coax shield, balun, capacitor
ESR, or shorting-bar/connector-plate geometry; no new dependency; no numerical
reference invented.

**Track decisions:**

1. **The product path stays the equivalent network.** The matching-network
   dialog remains the default answer for `nec2c` users. A full-wave gamma is an
   additional experimental option, not a replacement.
2. **Full-wave gamma is an evaluation first.** GM1 decides between MoMWire-only,
   both solvers with a visible warning, and equivalent-only. Do not add
   production code before that decision.
3. **Evidence stays B/C.** The Cebik case is a published method comparison (B);
   the product geometry, optimizer, and segmentation are C until a measured
   reference exists. ADR-0063 and the MW3 waiver apply.
4. **No silent gate.** If gamma requires MoMWire, the model/spec capability
   check returns an explicit diagnostic before a solver runs; the UI explains
   the choice and offers the equivalent network. Never infer gamma from wire
   IDs.
5. **Geometry is canonical.** The builder emits the driven element split at the
   feed and at the rod tap, the gamma rod, the center connector with the source,
   the far connector short, and a series capacitor load. The scene draws those
   wires; no synthesized replacement shape.
6. **Segmentation is part of the contract.** Gamma uses explicit,
   junction-aligned segment overrides (at least the connector/source and rod);
   the generic Yagi heuristic is not allowed to choose the gamma wires' counts
   silently. The spike records the convergence table.
7. **Scope is single Yagi only.** Dual-polarization, stacked, and trap Yagi
   remain out; ADR-0060 stays in force for DP. A later decision may extend the
   model, but not by copy-paste.
8. **Schema is additive.** Reuse the generic `match_length_m`/`match_spacing_m`
   semantics for the rod length/spacing, add rod diameter and capacitance
   fields, and migrate from the next free schema. Do not reserve a version in
   code before the slice.
9. **Optimizer is optional and bounded.** Add gamma variables only if the
   descriptor can enforce spacing/length/capacitance bounds and a fixed
   segmentation policy; otherwise ship an explicit unavailable reason.
10. **Documentation changes with the decision.** ADR-0036 is amended for the
    feed-connection topology; ADR-0060 remains unchanged; `VALIDATION_PLAN`,
    `EVIDENCE_AUDIT`, `USER_GUIDE`, `DOMAIN_MODEL`, `ROADMAP`, and `STATUS`
    record the final scope and evidence.

### GM1 — Spike, ADR, and decision gate (P2, S, 3–5 days)

**Status:** **done 2026-12-17; decision A (MoMWire-only experimental
full-wave option; equivalent network remains the product path).** **Depends
on:** MW1–MW8; owner approval for the evaluation (approved 2026-12-17).
**No production code.** See
[`spikes/gamma-match-evaluation.md`](spikes/gamma-match-evaluation.md) and
[ADR-0069](ADR/0069-yagi-gamma-match-evaluation.md).

**Work:**

1. Build the Cebik 28 MHz gamma case through the real
   `YagiParameters.to_antenna()` path (or a spike-only builder that mirrors it),
   not only the hand-built benchmark deck. Record canonical wire IDs, feed wire
   and offset, load wire/offset, source segment, and segmentation overrides.
2. Run `nec2c` and MoMWire `bs2` with the connector at 1/3/5 segments and the
   driver/rod at 10/40 and finer. Align junctions and put the source on the
   middle segment. Repeat at 2–3 rod lengths/capacitances around Cebik.
3. Record Z, gain, AGT, pattern, runtime, and any refusal. Use the existing
   gamma cross-engine tolerance (5 Ω / 0.3 dB / 0.05 AGT) and do not average
   the methods or hide the split.
4. Check the product path: `SimulationSpec` segmentation, parser/normalizer,
   `LD` load, feed on a non-element wire, reports, and optimizer availability.
5. Decide one of: **A** full-wave gamma with MoMWire only; **B** full-wave gamma
   with both solvers and a visible `nec2c` warning; **C** equivalent network
   only. Record the rejected options and the reason.
6. Write the ADR: geometry, feed/capacitor topology, segmentation contract,
   solver gate, evidence level, UI wording, DP/stacked/trap exclusion,
   ADR-0036 amendment, and ADR-0060 unchanged.

**Acceptance:** deterministic results; a convergence table; the ADR accepted;
no production code; no new numerical reference; if the decision is **C**, close
GM2–GM6 and update the deferred note; full gate green.

**Result (2026-12-17):** GM1 is complete. The spike built the Cebik base
through `YagiParameters.to_antenna()`, derived the spike-only gamma topology,
and ran 18 segmentation/sensitivity cases on `nec2c` and MoMWire `bs2`. All
18 were deterministic on repeat runs with no refusals; no case met the gamma
cross-engine tolerance (5 Ω / 0.3 dB / 0.05 AGT). Baseline reproduced both
published method branches (`nec2c` 55.56 − 4.75j Ω / 5.79 dBi / AGT 0.9336;
MoMWire 49.48 − 2.39j Ω / 6.23 dBi / AGT 1.0278). MoMWire was materially
more stable across connector/driver/rod sweeps and close to the corrected
MININEC comparator. Product-path checks confirmed `SimulationSpec`
segmentation, parser/normalizer, `LD` series capacitor, and non-element feed
work, while exposing that `resolve_model_quality` rewrites explicit gamma
overrides, family reports/optimizer need GM3/GM5 work, and
`NEC2C_CAPABILITIES.supports_loads` is inconsistent. ADR-0069 records
decision **A** (MoMWire-only experimental full-wave option); ADR-0036 gains
the deferred gamma constructive topology amendment; ADR-0060 is unchanged.
No production code, schema, solver default, dependency, or numerical
reference changed. GM2–GM6 completed; the track closed 2026-12-18.

**Likely files:** `docs/spikes/gamma-match-evaluation.md` (new), the ADR,
`scripts/benchmark_solver_engines.py` (only if a reusable case is added), and
the backlog/roadmap cross-links. GM1 actually used
`spikes/gamma-match/run_spike.py` plus generated `results.json`/`results.md`;
the existing benchmark script was not changed.

### GM2 — Gamma domain geometry, feed/load, and schema (P3/conditional, M)

**Status:** **done 2026-12-18 at schema 86.** **Depends on:** GM1 decision
A/B; owner approval and ADR-0068 freeze exception (approved 2026-12-18).

**Scope:**

- Add `YagiMatchType.GAMMA`; keep `NONE`/`BETA_HAIRPIN` unchanged.
- Reuse `match_length_m` and `match_spacing_m` as the gamma rod length and
  center-to-center spacing; document the gamma semantics in the field help.
  Add `match_rod_diameter_m` and `match_capacitance_f` (positive; the initial
  value is a heuristic, not a reference).
- Build the driven element split at the feed and at the rod tap; add the gamma
  rod, center connector, far connector short, and a `SeriesLoad` capacitor on
  the center connector at the feed offset. The primary feed is on the center
  connector, not the driven element.
- Validate: straight driven element only; mutually exclusive with folded and
  beta/hairpin; rod length shorter than the driven half-element; spacing
  greater than the sum of the element and rod radii plus a clearance; rod
  diameter positive; capacitance positive; tapered tips rejected; vertical
  polarization either supported with the rotated geometry or rejected with an
  explicit diagnostic; mast/guy wires do not collide with the gamma assembly.
- Add the additive schema fields and migration from the next free schema;
  round-trip and next-schema tests.

**Tests:** domain builder wire IDs/topology, feed and load placement, validation
matrix, schema migration/round-trip, geometry counts, and no regression for
`none`, folded, and beta/hairpin.

**Acceptance:** the canonical model contains the gamma wires, source, and
series capacitor; the feed is on the connector; beta/folded/none are unchanged;
full gate green.

**Result (2026-12-18):** GM2 is complete at schema 86.
`YagiMatchType.GAMMA` and positive `match_rod_diameter_m` /
`match_capacitance_f` fields (heuristic defaults) were added; `match_length_m`
and `match_spacing_m` carry the gamma rod length and center-to-center spacing.
The canonical builder emits the split driven element
(`element-N-left`, `element-N-gamma-inner`, `element-N-gamma-outer`), the gamma
rod, center and far connectors, a feed on `gamma-connector-center` at
`match_spacing_m / 2`, and a managed `gamma-capacitor` series `SeriesLoad` on
the same wire/offset. Validation rejects folded/tapered matches, rod length at
or beyond half the driven element, spacing at or below the driven-plus-rod
radius sum, non-positive rod/capacitance fields, and gamma inside stacked or
dual-polarization Yagis; horizontal and vertical polarization are supported
with rotated geometry, and the gamma assembly is checked against modeled mast/
guy wires. `YagiParameters.managed_load_ids` protects the capacitor during
parameter edits and schema reloads. Schema 86 adds the two additive fields,
loads schema 85 Yagi payloads with their defaults, round-trips gamma projects,
and regenerates `examples/dipole_40m.antennadesk` at schema 86. New tests cover
the domain topology/vertical rotation/validation matrix/custom round-trip/managed
load, schema 85->86 compatibility and gamma round-trip/user-load preservation,
gamma payload constraints, stacked/dual rejection, and the updated schema
version. No UI, scene, help, solver policy, optimizer, report, or evidence
change is included; GM4 is next conditional (later completed below). Full gate: 6,795 passed, 1
skipped; all 31 coverage floors passed at 89.81% total; 245 solver-marked tests
passed.

### GM4 — Solver policy, capability gating, and result identity (P3/conditional, S–M)

**Status:** **done 2026-12-18.** **Depends on:** GM1; GM2 soft.

**Scope:** implement the GM1 decision at the model/spec layer, not by family
name or wire-ID sniffing.

- **MoMWire-only:** `nec2c.validate` returns an explicit error before solve;
  the UI disables the gamma run or explains the solver switch; the equivalent
  network is offered. No auto-switch, no silent fallback.
- **Both solvers:** `nec2c` returns a warning with the published method bias;
  MoMWire returns the experimental/basis note. Each result records solver,
  version, basis, and experimental status. No mixing inside one run,
  comparison, or optimization.
- Add/record a capability or spec requirement rather than inspecting gamma wire
  IDs. Keep the default `nec2c` path unchanged for non-gamma models.

**Tests:** `nec2c` gamma error/warning; MoMWire success; missing worker/extra;
solver switching and comparison invalidation; optimizer behavior; metadata and
report identity; no silent fallback; non-gamma regression.

**Acceptance:** the policy is explicit and visible; no default-solver change for
existing models; no solver mixing or fallback; full gate green.

**Result (2026-12-18):** GM4 is complete with no schema bump (schema remains
86) and no default-solver change. Added `SolverRequirement.FULL_WAVE_GAMMA_MATCH`
on `AntennaModel` and `SolverCapabilities.supports_full_wave_gamma_match`
(MoMWire true, `nec2c` false), plus `application/solver_policy.py`; fixed
`NEC2C_CAPABILITIES.supports_loads=True`. `nec2c` validation returns the
explicit `solver.full_wave_gamma_requires_momwire` error before solving and the
run path never invokes the executable or falls back; MoMWire records the
experimental `bs2` warning and solver metadata. Policy gates run in the
adapters, `RunSimulation`, band analysis, comparison, optimization, and the
MainWindow simulation/band/comparison prechecks with EN/ES diagnostics. The
Yagi gamma spec emits fixed junction-aligned overrides (driven 50/10/40, rod
10, equal odd connectors 3/3, reflector 100); model-quality resolution
preserves explicit gamma overrides, missing/even/unequal/misaligned overrides
are rejected, and the extended thin-wire kernel choice is surfaced as a
warning. Gamma optimization initially returned an explicit
`optimize.unavailable.yagi_gamma` reason until its descriptor slice (superseded
by GM5 below); switching the application solver clears cached results and
preserves persisted run identity; result cache keys, HTML, construction sheet,
PDF views, comparison views, and CSV exports include solver name, version,
basis, engine, and experimental status. New tests cover domain/policy, adapters
(fake MoMWire success, missing worker, `nec2c` no-run), comparison/band/
optimizer gating, UI invalidation and gamma errors, fingerprint compatibility,
metadata/report/CSV identity, and non-gamma regression. Full gate: 6,824
passed, 1 skipped; all 31 coverage floors passed; 245 solver-marked tests
passed.

### GM3 — Gamma UI, scene, help, reports, and feed connection (P3/conditional, M)

**Status:** **done 2026-12-18.** **Depends on:** GM2; GM4 (done).

**Scope:**

- Add the gamma choice to the Yagi match selector and the conditional rod
  length, spacing, diameter, and capacitance fields; keep units and validation
  consistent with the domain.
- Replace the "gamma not modeled" note with an experimental explanation, the
  solver policy, and the equivalent-network fallback. Add English and Spanish
  help, update the help manifest, and pass the help coverage tests.
- Draw the canonical gamma wires in the geometry scene; include them in the
  default view and the scene summary. Add the scene contract/default-view tests.
- Add `FeedTopology.GAMMA` and the constructive terminals (center conductor to
  the rod through the capacitor; shield to the driven-element center); amend
  ADR-0036. Add the feed-connection dialog and construction-sheet coverage.
- Add design-summary, construction-sheet, PDF/ZIP, and CSV rows for the gamma
  rod, spacing, diameter, capacitance, feed topology, solver limitation, and
  "experimental / no measured reference".
- No catalog route; this is a Yagi variant.

**Tests:** form/retranslate/units, help coverage, scene contract/default,
feed-connection detail, design-summary/construction/PDF/CSV, and the geometry
and reporting matrices.

**Acceptance:** every visible surface shows the gamma assembly and its limits;
EN/ES help is complete; no untranslated strings; full gate green.

**Result (2026-12-18):** Added the Yagi gamma selector and conditional
rod-length, spacing, rod-diameter, and series-capacitance fields with units,
validation, and EN/ES labels/help/manifest entries; replaced the old "gamma
not modeled" note with the experimental MoMWire-only policy and equivalent
L/Pi/T fallback. The geometry scene renders the canonical gamma wires with
gamma-aware spans/centers, rod/spacing dimensions, default-view contract
cases, summary fields, and the experimental/no-measured-reference note.
`FeedTopology.GAMMA` resolves the constructive terminals/connections and
schematic labels, with the ADR-0036 amendment marked implemented. Design
summary, construction sheet, HTML/PDF report, ZIP package, and wire-schedule/
BOM CSV outputs show the gamma rod, spacing, diameter, capacitance, feed
topology, solver limitation, and experimental/no-measured-reference status.
No schema, container, solver-default, catalog-route, or numerical-reference
change; the full gate is green.

### GM5 — Gamma optimizer descriptor and numerical QA (P3/conditional, M)

**Status:** **done 2026-12-18; no schema or default-solver change.**
**Depends on:** GM2–GM4.

**Scope:**

- Extend the Yagi family optimizer descriptor with bounded gamma variables:
  rod length, spacing, capacitance, and optionally rod diameter. Add spacing,
  length, capacitance, and collision constraints; keep the fixed segmentation
  policy so the optimizer does not chase segmentation noise.
- Keep the budget, determinism, field-coverage, and Apply Best contracts. If a
  trustworthy descriptor is not possible, return an explicit unavailable reason
  and do not silently optimize the beta/hairpin variables.
- Add a deterministic convergence/sensitivity QA case for the Cebik geometry
  and a solver QA case on `nec2c`/MoMWire according to the GM1 policy.

**Tests:** registry/field coverage, bounds/constraints, budget, determinism,
Apply Best, solver QA, and the gamma convergence case.

**Acceptance:** the descriptor is complete or explicitly unavailable; no invalid
candidates; no numerical-noise chasing; full gate green.

**Result (2026-12-18):** GM5 is complete. `yagi_descriptor` now exposes bounded
gamma variables (`match_length_m` rod length, `match_spacing_m` spacing,
`match_rod_diameter_m` diameter, and `match_capacitance_f` capacitance in
farads) while keeping the ordinary Yagi geometry variables. Constraints reject
rod lengths at/beyond half the driven element, spacing at/below the driven-plus-
rod radius sum, non-positive diameter/capacitance, and mast/guy collisions;
invalid candidates are rejected before any solver call. The gamma optimizer
uses the fixed junction-aligned segmentation contract (driven 50 left plus
50 split inner/outer, rod 10, odd equal connectors 3/3, reflector 100) and
preserves it through model quality. Added EN/ES gamma constraint/context
messages, removed the obsolete unavailable reason, gated the main-window family
optimizer and legacy Yagi element optimizer on solver policy before opening a
dialog, and added registry/field-coverage/matrix, bounds/collision, fixed-
segmentation, deterministic convergence/sensitivity, Apply Best dialog/UI,
real `nec2c` rejection, and optional real MoMWire deterministic solver QA.
No schema, container, default solver, catalog route, numerical reference, or
accuracy claim changed. Full gate recorded in `STATUS.md`.

### GM6 — Evidence, documentation, QA, and closure (P3/conditional, S)

**Status:** **done 2026-12-18; the gamma-match track is closed.**
**Depends on:** GM2–GM5.

**Scope:**

- Add/update the gamma evidence entry: B for the Cebik published comparator,
  C for the product geometry/optimizer, no A and no accuracy claim. Record the
  method split and the lack of measurement.
- Update `VALIDATION_PLAN`, `EVIDENCE_AUDIT`, `USER_GUIDE`, `DOMAIN_MODEL`,
  `ROADMAP` item 6, the deferred table, ADR-0036 (amendment), ADR-0060
  (cross-link only), `GEOMETRY_PRESENTATION` if the scene changes, `CHANGELOG`,
  and `STATUS`.
- Run the full gate and the offscreen visual QA matrix: light/dark, EN/ES,
  125%/150%; real desktop scaling optional. Run the solver matrix and the
  release QA note if the feature ships.
- Close the track or record the no-go decision and keep the equivalent network
  as the product path.

**Acceptance:** docs are consistent; no stale "gamma not modeled" text remains;
the evidence level is explicit; full gate green; the track is closed or
explicitly deferred.

**Result (2026-12-18):** GM6 is complete and closes the Yagi gamma-match
track. Evidence is recorded as **B** for the Cebik 28 MHz published comparator
and **C** for the product gamma geometry/optimizer/feed/UI/segmentation, with
no measured gamma reference, no level A, and no accuracy claim; the NEC-4/
corrected-MININEC method split and 18-case GM1 sweep are recorded in
`EVIDENCE_AUDIT.md`, `VALIDATION_PLAN.md`, and the `yagi` evidence entry (and
Spanish localization). Updated `DOMAIN_MODEL`, `USER_GUIDE`, `ROADMAP` item 6,
the deferred table, ADR-0036/0060/0069 cross-links, `GEOMETRY_PRESENTATION`,
`CHANGELOG`, and `STATUS`. Ran the offscreen EN/ES × light/dark × 125%/150%
matrix and the full solver-required gate; the equivalent L/Pi/T network remains
the product path and `nec2c` continues to reject gamma with no fallback. No
schema, container, default-solver, or numerical-reference change; no release
or tag was created by GM6.

### Cross-cutting acceptance

- Full gate: `uv run ruff check .`, `uv run ruff format --check .`,
  `uv run mypy`, `uv run mypy --config-file mypy_ui.ini`, `uv run pytest`.
- No default-solver change, no solver mixing, no silent fallback, no per-antenna
  solver preference.
- No gamma in DP/stacked/trap; ADR-0060 remains in force for DP.
- No new runtime dependency; no numeric reference invented; no promotion or
  "high accuracy" label while MW3 is waived.
- Every new field, scene, report row, and primary action has EN/ES help and
  help-coverage coverage.
- Existing model results and non-gamma tests remain unchanged.

### Risks and mitigations

- **Segmentation sensitivity:** GM1 recorded the convergence table and the
  `resolve_model_quality` override-rewrite gap; gamma wires must use explicit
  aligned overrides; no optimizer without a fixed policy.
- **Solver-policy friction:** GM1 decided A (MoMWire-only experimental); the
  UI offers the equivalent network; no silent switch.
- **Evidence overclaim:** B/C labels; no A; visible limitations.
- **Scope creep:** single Yagi only; DP/stacked/trap are separate decisions.
- **Schema churn:** additive fields and the next free version; no reserved
  version.
- **Freeze conflict:** the ADR-0068 owner exception was recorded for GM2 on
  2026-12-18; GM1–GM6 are complete and the track closed 2026-12-18.

### Order and effort summary

| Item | Priority | Size | Depends on | Outcome |
|---|---|---|---|---|
| GM1 | P2 | S | MW1–MW8; owner approval | **Done 2026-12-17:** decision A (MoMWire-only experimental full-wave option) |
| GM2 | P3/conditional | M | GM1 A/B; owner approval | **Done 2026-12-18:** gamma domain geometry, feed/load, schema 86 |
| GM4 | P3/conditional | S–M | GM2 done; owner approval | **Done 2026-12-18:** solver policy, gating, segmentation contract, and identity |
| GM3 | P3/conditional | M | GM4 done; owner approval | **Done 2026-12-18:** gamma UI, scene, help, feed connection, and reports |
| GM5 | P3/conditional | M | GM2–GM4 | **Done 2026-12-18:** bounded gamma optimizer descriptor, constraints, fixed segmentation, and deterministic/solver QA |
| GM6 | P3/conditional | S | GM2–GM5 | **Done 2026-12-18:** B/C evidence, docs, offscreen QA matrix, and track closure |

Indicative effort: GM1 3–5 days; GM2 5–8 days; GM4 2–4 days; GM3 5–8 days;
GM5 4–6 days; GM6 2–3 days. The total is about 3–4 weeks at the project's
quality bar; it is not a one-day change.

### Likely files

- Domain: `src/antennadesk/domain/antennas/yagi.py`,
  `domain/design/feed_connection.py`, `domain/design/evidence.py`,
  `domain/optimization/families/yagi.py`.
- Application/simulation: `application/simulation_specs.py`,
  `application/discretization.py` (only if segmentation hooks are needed),
  `simulation/nec2/input_writer.py` (only if the existing `LD`/`EX` path needs a
  fix), `simulation/nec2/solver.py`, `simulation/momwire/solver.py`.
- Persistence: `persistence/schema.py`, `persistence/constants.py`.
- UI/reporting: `ui/widgets/yagi_form.py`, `ui/geometry/builder.py`,
  `ui/geometry/views.py`, `ui/i18n.py`, `ui/help.py`, `ui/report_i18n.py`,
  `ui/evidence_i18n.py`, `reporting/design_summary.py`,
  `reporting/construction_sheet.py`, `reporting/construction_package.py`,
  `reporting/csv_export.py`.
- Tests: domain, persistence, application, simulation/`nec2c`/MoMWire, UI,
  geometry, reporting, and help-coverage suites.
- Docs: the ADR, `docs/spikes/gamma-match-evaluation.md`, `VALIDATION_PLAN`,
  `EVIDENCE_AUDIT`, `USER_GUIDE`, `DOMAIN_MODEL`, `ROADMAP`, `STATUS`,
  `CHANGELOG`, and this backlog.

## Post-freeze catalog wave (CW0-CW6, registered 2026-12-11)

**Status:** **Complete 2026-12-15.** The owner declared the ADR-0068 freeze
closed after 0.21.0 and AQ1–AQ9. The bounded six-family catalog wave
(CW1-CW6) plus the CW0 reference dossier is complete; CW1 Cobweb served as the
AQ10 pilot and all six families are implemented. This was a bounded
owner-approved exception to the "pause new antenna families" product rule; it
does not reopen open-ended catalog expansion.

**Priority:** Owner-directed product wave. CW0-CW2 are P1, CW3-CW4 are P2, and
CW5-CW6 are P3. One family per milestone and release; do not bundle families in
one change set.

**Why these six:** they are mainstream, non-experimental families that close
recognizable gaps and can be modeled with the existing canonical wire, load,
ideal-transformer, and transmission-line primitives. The selection follows the
2026-12-11 validation research: prefer families with published geometry and at
least one numeric reference; reject exotic or unverifiable families. The wave
does not change the solver, container format, or numerical-reference policy.

**Gates:**

1. **G1 freeze exit. Met 2026-12-12.** The owner declared the ADR-0068 freeze
   closed. AQ1–AQ9 are green as of 0.21.0.
2. **G2 AQ10 pilot. In progress 2026-12-12.** CW0 reference dossier first, then
   **CW1 Cobweb**. The pilot passes the full DoD and the AQ3/AQ7 matrix. Record
   the measured touch points and the descriptor decision (keep per-layer tables
   or build registries) before the next family. CW2 Quagi follows as the second
   family; the lower-risk alternative is recorded but not selected. If the
   decision is "build registries", land them before CW3.
3. **G3 evidence review.** CW0 accepts the family's geometry, references,
   metrics, tolerances, and unmodeled parts. No new numerical reference
   without a traceable source.
4. **G4 release gate.** Each family lands in its own release with the full
   gate, evidence, help, reports, and QA. The next family starts only after
   the previous release is green.

**Wave order:**

| ID | Family | Variants | Size | Priority | Depends on | Evidence ceiling |
|---|---|---|---|---|---|---|
| CW0 | Validation reference dossier | six reference packages | S-M | P1 | G1 | n/a |
| CW1 | Cobweb | G3TXQ 5-band primary; G3TPW twin-lead deferred; optional 6 m later | L | P1 | CW0; G2 | B for dimensions/SWR/pattern; C for absolute gain and inter-band coupling |
| CW2 | Quagi | 2 m 7/8-element; 432 MHz 15-element | M | P1 | CW0; CW1 | A/B for measured gain; B for F/B/SWR/pattern |
| CW3 | Phased 2-element beam | ZL Special primary; HB9CV variant with feed limitation | M-L | P2 | CW2; G2 | B for ZL Special; C for HB9CV feed |
| CW4 | K9AY / Flag / Pennant | K9AY primary; Flag/Pennant variants | M | P2 | CW3 | B/A for pattern/RDF/null; C for absolute gain | done 2026-12-15 |
| CW5 | Trapped multiband vertical | generic 2-4 band; ideal traps; radial screen | L-XL | P3 | CW4 | B/C for SWR/R/X; C for gain/pattern/trap loss | done 2026-12-15 |
| CW6 | Eggbeater / Turnstile | Eggbeater primary; Turnstile optional | M-L | P3 | CW5 | B/A for CP/AR/gain; C for harness | done 2026-12-15 |

**Common family DoD.** Every CW1-CW6 family must include:

- Domain parameter class, `antenna_type`, factory, and `assert_never`
  dispatchers.
- Family/template IDs and every declared variant.
- Additive schema payload, migration from the previous schema, round-trip,
  old-project load, and container compatibility.
- Form binding, New Antenna and Change Template catalog routes, retranslate,
  units, and layout tests.
- Canonical geometry, scene contract, default view, dimension anchors, feed/
  source/load markers, and wire schedule.
- Design summary, construction sheet, BOM/wire schedule, PDF/HTML/CSV output,
  and evidence/limitation rows.
- Estimator with source, assumptions, confidence, tolerance, and warnings, or
  an explicit unsupported reason.
- Optimizer descriptor with registry entry, field coverage, budget,
  constraints, determinism, Apply Best, and solver QA, or an explicit
  unavailable reason.
- EN/ES strings, help entries, help coverage manifest, tooltips, What's This,
  and accessible descriptions.
- Evidence entry and `EVIDENCE_AUDIT.md`/`VALIDATION_PLAN.md` updates. No A
  claim without an independent numeric reference and a stated tolerance.
- Tests: domain, schema, estimator, optimizer, geometry/scene, catalog routes,
  form/retranslate/units, help coverage, reporting, solver integration/
  regression, and docs truth.
- QA: real `nec2c` reference cases, offscreen light/dark, EN/ES, 125%/150%
  scaling, report sample, construction sheet, full gate, and release QA.
- Docs: estimator, evidence audit, validation plan, user guide, domain model,
  geometry presentation (when the scene pattern is new), roadmap, status, and
  changelog.
- A short ADR or design note if the family adds a new geometry convention,
  variant semantics, or evidence limitation.

### CW0 - Validation reference dossier (P1, S-M, no code)

- Assemble one reference package per family: exact geometry table, source URL,
  metric, reference value, tolerance, ground/height/feed conditions, and the
  parts that are not modeled.
- Record the intended evidence ceiling before implementation; do not add the
  families to `evidence.py` until they land.
- Use the package as the input for estimator constants, solver regression
  cases, and report limitation text.
- Acceptance: the owner accepts the dossier; every numeric value has a source
  and a tolerance; no family starts without it.
- Confirmed: CW0 starts after G1 and does not run during the freeze.

**Status:** active 2026-12-12, updated 2026-12-15. The Cobweb and Quagi
packages are complete and accepted in
[`CW0_REFERENCE_DOSSIER.md`](CW0_REFERENCE_DOSSIER.md); the CW3 ZL Special /
HB9CV package is accepted 2026-12-15; the CW4 K9AY/Flag/Pennant package is
accepted and implemented 2026-12-15 (schema 83); the CW5 trapped multiband
vertical package is accepted and implemented 2026-12-15 (schema 84); the CW6
eggbeater/turnstile package is accepted 2026-12-15 and implemented 2026-12-15
(schema 85).

**Result (CW6 package, 2026-12-15, accepted 2026-12-15):**
Recorded the M2 EB-432/RK70CM 70 cm eggbeater manual geometry (two #10
Copperweld 29-1/8 in full-wave loops in orthogonal vertical planes, derived
9.2708 in circular diameter, #10 radius 1.294 mm, 50 ohm N connector,
400–470 MHz, VSWR 1.5:1 at 420–450 MHz, overhead 90° 5.5 dBic typical,
5.62 dBi peak annotation, RK-70CM 8 × 9 in radial reflector at 1/8-wave
3.5 in spacing), the M2 EB-144/RK2M 2 m manual envelope (34 H × 28 W,
#10 Copperweld loops, RK-2M 8 × 20 in radial reflector, 6 in standoff,
1/8-wave ~10 in spacing, 144–148 MHz VSWR 1.2:1, overhead 5.5 dBic typical,
peak 5.62 dBi annotation) with the omitted EB-144 loop cut length flagged and
derived from 28 in width as 87.9646 in circumference (1.4 % above the 70 cm
frequency-ratio cross-check), and the M2 balun service note (DC continuity
only; no harness schematic/loss). Recorded the independent Antenna Test Lab
70 cm measured 3D vector-gain workbook for M2 EB-432/RK70CM with RK-70CM
reflector (400–470 MHz, 1 MHz steps, 10° spherical resolution): 420–450 MHz
peak 3.03–4.51 dBi, skyward +Z 1.15–2.04 dBi, skyward AR 4.20–6.36 dB,
horizon cardinal X −1.59 to +0.83, Y 1.13–3.18, −X −1.61 to +0.87,
−Y 0.78–3.05 dBi; 432 MHz peak 3.53, skyward 1.46, AR 4.31, X −0.52,
Y +2.31, −X −0.63, −Y +2.06; full-band AR reaches 10.43 dB at 470 MHz.
Recorded Cebik W4RNL 50.5 MHz turnstile model (two 111.6 in / 0.4775 λ
horizontal crossed dipoles, 0.44 in effective aluminum diameter, 0.005 λ
vertical crossing offset, 70 Ω 0.25 λ phase line, 1 λ above good ground;
feedpoint 35.07 − j0.03 Ω, currents 0.489 at −0.07° and 0.501 at −90.05°,
ratio 0.976/phase 89.98°, max gain 4.7 dBi at 14°, ripple 1.03 dB), QEX
frequency/phase-line/Z0 sensitivity tables, and AntenneX 0.25–1.5 λ height
table. Recorded manufacturer/measurement discrepancies (5.5 dBic/5.62 dBi
manufacturer vs ATL skyward 1–2 dBi/peak 3–5 dBi; 500 W table vs narrative
kilowatt; EB-144 omitted loop length), estimator plan (M2 70 cm
reference-scaled anchor, 2 m derived envelope and other frequencies heuristic,
Cebik 50.5 MHz turnstile anchor and other frequencies heuristic), ideal
90-degree feed/model plan, tolerances (±2 % loop dimensions, ±5 %
spacing/envelope, ±1 dB gain/±2 dB AR only under matched 70 cm ATL
conditions, Cebik ±0.5 dB model gain/ripple and ±5 % feedpoint R), evidence
ceiling B/A for CP/gain/AR measured trends with C for harness/absolute
claims, and schema 85 additive plan. Implementation followed on 2026-12-15
(schema 85).

**Result (CW5 package, 2026-12-15, accepted 2026-12-15):**
Recorded the I3RKE two-band 40/20 m constructed/tuned vertical (lower 5.1 m,
upper 2.0 m, 10.3 µH / 12 pF trap ~14.2 MHz, 2 x 5.1 m + 2 x 10.4 m radials
elevated at least 2 m, expected 1.31/0.75 dBi and SWR ~1.3/1.2), the
Antentop #006 4B-W3DZZ four-band 40/20/15/10 m one-trap vertical (A 5.1 m,
B 3.2 m, 5.1 µH / 25 pF trap tuned 14.2 MHz, 4 x 10.5 m counterpoises at 45°,
MMANA R/X tables for all four bands with 15/10 m poor-match warnings),
auxiliary WA1LNQ 10/15 m geometry/tables, UL7GCC 5-band context, W0XI 2-band
trap cross-check, and the Butternut HF6V, Hustler 6BTV, and Cushcraft R8
commercial manuals as non-clone context. Recorded source discrepancies
(WA1LNQ 62.9 vs 62.2 cm, UL7GCC text 10.1/16.47 m vs figure 10.16/6.37 m,
I3RKE drawing stack vs tuned sections, 4B-W3DZZ printed L/C 14.10 MHz vs
14.2 MHz tuning), unstated condition gaps, trap-Q/loss limitations, and
Cebik trap-model context. Tolerances: ±5 % section/radial/trap-frequency,
exact printed L/C presets, ±10 % R/X only under matched documented
conditions, ±2 dB absolute-gain report-only sanity band (C), no gain/pattern
or trap-loss accuracy claim; no implementation started.

**Result (CW4 package, 2026-12-15, accepted 2026-12-15):**
Recorded the K9AY QST 1997 quasi-delta geometry (25 ft apex, ±15 ft side
supports at 5 ft, 81.6228 ft corner path with 85 ft printed wire, 9:1
transformer, 390/560/470 Ω termination, 3–4 ft ground rod), the K6SE/WA1ION
Flag 29 ft × 14 ft and Pennant 14 ft feed side / 29 ft 10 in sloping sides /
29 ft apex distance, the 16:1 feed transformer and ~900 Ω termination, K4IQJ
and PA3A modeled K9AY RDF/pattern baselines, W8JI comparison/current data, and
WA1ION measured Flag/Pennant null baselines with their conditions called out.
Recorded the QST ~1/4 λ vs FAQ ~0.3 λ loop-size wording and the fact that
85 ft is 0.3029 λ at 3.505 MHz (so the provisional `<1/4 λ` optimizer
constraint must be reconciled without rejecting the published 80 m geometry).
Tolerances: ±5% loop dimensions, ±1 dB K9AY RDF when conditions match, ±2 dB
Flag/Pennant patterned RDF trend, ±5–10° null angle, C and report-only for
absolute gain/field null depths; no implementation started.

**Result (CW3 package, 2026-12-15, accepted 2026-12-15):** Recorded the Cebik
28.5 MHz ZL Special geometry (0.465 λ forward, 0.506 λ rear, 0.125 λ spacing,
0.5 in aluminium, 35 Ω VF 0.66 0.13 λ RG-83 phase line), 2-source and
transmission-line model values, sweep/ground baselines, the folded-dipole
measured test antenna, Cebik/Rothammels 10 m HB9CV element geometry and
ideal-source limits, and the DK7ZB 2 m/6 m/10 m HB9CV construction tables with
the printed frequency/RS/SS/capacitor discrepancies called out. Evidence
ceiling B for ZL Special geometry/model/trends and C for HB9CV feed/matching
and absolute measurements; no implementation started.

**Result (Cobweb, 2026-12-12):** Recorded the G3TXQ per-side wire lengths and
center-to-corner dimensions for 20/17/15/12/10 m, the 2:1 and 3:1 bandwidths,
the 12 Ω pre-transformer resistance, the 4:1 Guanella reference, the 25 ft SWR
height, the insulated-wire specification, and the ~4 dB free-space azimuth
eccentricity. Added the ARRL/MFJ 14.15 MHz medium-ground EZNEC comparator
(7.21 dBi at 28°, 1.6 dB below a straight dipole) with a model-only limitation.
Tolerances: ±2% length, ±5% bandwidth, ±2 Ω resistance, ±1 dB modeled gain.
Evidence ceiling B for dimensions/SWR/modeled pattern and C for absolute gain
and inter-band coupling. No runtime, solver, schema, or numerical change.

### CW1 - Cobweb (P1, L) — **Done 2026-12-12**

- **Design note:** [`spikes/cobweb-geometry.md`](spikes/cobweb-geometry.md) —
  square-loop topology, feed-harness Option A/B, 10 m length adjustment, and
  proposed schema. The final active-band solver and electrical scale are
  recorded in the CW1a resolution section.
- **Goal/gap:** compact 20/17/15/12/10 m HF multiband; no trap family; popular
  in Europe/UK for small spaces and portable use.
- **Scope/variants:** G3TXQ single-wire 5-band primary with an ideal 1:4
  transformer; per-band wire lengths and center-to-corner dimensions; height,
  azimuth, ground, electrical length scale. The G3TPW twin-lead folded-dipole
  variant is deferred because the twin-lead velocity factor is not modeled.
  Confirmed: the 5-band G3TXQ design is first; 6 m is a later follow-up, with
  MFJ-1836H as the candidate when that follow-up opens.
- **Out of scope:** balun/choke loss, common-mode current, exact inter-band
  coupling, absolute gain measurement, commercial frame, and the twin-lead
  velocity factor.
- **References:** G3TXQ Cobweb dimensions and SWR table (20 m 201"/72.25",
  17 m 157.5"/56.75", 15 m 135"/48.25", 12 m 114"/40.25", 10 m
  100.5"/34.75"; measured 1:1 minima, 1.2:1 on 10 m; 2:1 bandwidths
  208/170/167/156/184 kHz; 3:1 bandwidths 362/299/293/271/337 kHz; 12 ohm
  modeled feedpoint; 1:4 balun loss 0.1-0.14 dB); ARRL/MFJ EZNEC 20 m model
  (7.21 dBi at 28 degrees, 1.6 dB below a straight dipole broadside); Cross
  Country Wireless NEC at 14.1 MHz/9 m; SP3L 4NEC2 models and Gmin/SWR
  simulations.
- **Estimator:** reference-scaled from the G3TXQ table; not a universal
  formula. Per-band wire length and center-to-corner; confidence
  `reference_scaled` inside 14-29.7 MHz, heuristic outside with a warning.
  Tolerance: +/-2% wire length, +/-5% SWR bandwidth, 12 ohm +/-2 ohm before
  the ideal 1:4.
- **Optimizer:** `optimize.unavailable.cobweb_multiband` is explicit. A
  single-band target cannot optimize all five elements without detuning the
  others; the published table is tuned with the solver instead. This satisfies
  the ADR-0068 explicit-unavailable rule.
- **Schema:** schema 80 adds `CobwebParameters` with `bands`, height, azimuth,
  wire radius/material, ground, impedance `transformer_ratio` (0.25 = 1:4),
  electrical length scale, feed offset, harness spread, and minimum tip gap.
  Additive payload; 79->80 migration, round-trip, and example container.
- **UI/help:** band table with per-band frequency, wire length, corner radius,
  tip gap, height, transformer, electrical scale, wire/material, ground,
  active-band selector; catalog entry and Change Template route; EN/ES help.
- **Geometry/reporting:** vertical nested squares with a common feed harness;
  elevation scene; per-band summary; construction rows; transformer and
  limitation notes.
- **Tests:** domain construction; estimator; schema round-trip/migration; scene
  contract/default; catalog routes; form/units/retranslate/help; reporting;
  `nec2c` single-band resonance and pre-balun resistance against G3TXQ. The
  ARRL/MFJ gain comparison is documented but not a pass/fail target.
- **QA:** real `nec2c` at five bands; SWR minimum <=1.5 and pre-balun
  resistance 10-14 ohm; offscreen light/dark, EN/ES, 125%/150%; report sample;
  evidence review.
- **Risks/mitigations:** inter-band coupling (active-band solver and band
  analysis, no full-stack claim); balun/choke (ideal transformer, limitation);
  insulation/velocity factor (documented 1.04 electrical scale); height/ground
  (state the reference height); gain (label modeled, do not assert the MFJ
  value).

### CW2 - Quagi (P1, M) — done 2026-12-14

- **Implementation:** schema 81 adds the additive `QuagiParameters` payload;
  six published presets, catalog/Change Template routes, inline editor with
  director table, reference-scaled estimator, available family optimizer,
  plan/elevation scene with driven-loop detail, report builders, bilingual
  help/validation, evidence row/claims, and real `nec2c` QA are implemented.
  No solver default or existing-family numerical reference changed.
- **Reference package:** [`CW0_REFERENCE_DOSSIER.md`](CW0_REFERENCE_DOSSIER.md)
  §CW2 — Quagi (accepted and implemented 2026-12-14). It records the exact
  Cebik WB4WEN 7/8-element 2 m geometry,
  the ARRL 432 MHz 15-element Table 19 geometry, the N6NB original 8-element
  measured-gain geometry, and the source-attribution correction below.
- **Goal/gap:** classic VHF/UHF hybrid loop/Yagi; common in the VHF community;
  no hybrid family.
- **Scope/variants:** 2 m 7/8-element (Cebik/WB4WEN/ARRL) and 432 MHz
  15-element (ARRL); quad-loop driver and reflector plus linear directors;
  nonconductive boom; horizontal/vertical polarization; height; ground;
  direct 50 ohm feed.
- **Out of scope:** gamma match, boom-mounting correction, stacking,
  commercial hardware, and absolute impedance measurement.
- **References:** N6NB measured gain 12-13 dBd (8-element) and 14-15 dBd
  (15-element); ARRL Antenna Book 432 MHz 15-element dimensions (R 28", DE
  26-5/8", directors 11-3/4" to 11-1/16", boom 12 ft, 52 ohm printed); Cebik
  exact 2 m EZNEC models (7-element 11.58 ft boom, loop 21.54"/21.2", 1/4"
  WB4WEN 7/8-element variants with <1.9:1 SWR and 8-element F/B >20 dB).
  Attribution correction: the 13.56 dBd at 144.1 MHz figure is the W5UN
  Quagi 97 free-space model presented by KA2LIM, never built or verified, and
  is excluded from the canonical package; see the dossier.
- **Estimator:** reference-scaled from the published 2 m/432 MHz designs;
  element lengths, loop side, director lengths/spacings, boom. Tolerance:
  +/-1% dimensions, +/-1 dB gain, +/-3 dB F/B; confidence `reference_scaled`
  inside the published bands, heuristic outside.
- **Optimizer:** variables loop side, reflector spacing, director lengths/
  spacings, and height; constraints boom length, element diameter, non-overlap,
  and 50 ohm SWR; objectives gain, F/B, SWR. Descriptor with field coverage,
  budget, determinism, Apply Best, and solver QA.
- **Schema:** `QuagiParameters` with frequency, elements (loop driver, loop
  reflector, directors), boom, element radii, polarization, height, ground,
  and feed. Additive payload; migration and round-trip.
- **UI/help:** element table, polarization, height, boom, feed; catalog routes
  and Change Template; EN/ES help.
- **Geometry/reporting:** loops plus straight directors; plan/elevation scene;
  element schedule; construction sheet.
- **Tests:** domain; estimator; schema; scene; catalog; form/units/retranslate/
  help; reporting; `nec2c` gain/F/B/SWR vs Cebik/ARRL; measured-gain
  regression with +/-1 dB tolerance.
- **QA:** 2 m and 432 MHz real `nec2c`; pattern/gain; offscreen QA; report.
- **Risks/mitigations:** boom/insulators and element diameter (use published
  1/4" designs, document limits); construction tolerance (state the tolerance);
  pattern measurement absent (label modeled).

### CW3 - Phased 2-element beam (P2, M-L) — done 2026-12-15

- **Implementation:** schema 82 adds the additive `PhasedBeamParameters`
  payload with 81->82 migration and round-trip; five published presets (Cebik
  10 m ZL Special, Cebik/Rothammels 10 m HB9CV, DK7ZB 10 m/6 m/2 m HB9CV),
  catalog/Change Template routes for ZL Special and HB9CV, inline editor with
  variant/preset/phase-line/ideal-source fields, reference-scaled estimator,
  available ZL Special family optimizer with HB9CV explicitly unavailable,
  plan/elevation scene with dashed phase-line overlay, report/construction
  builders, bilingual help/validation, evidence/claims, and real `nec2c`
  reference QA are implemented. No solver default or existing-family numerical
  reference changed.
- **Reference package:** [`CW0_REFERENCE_DOSSIER.md`](CW0_REFERENCE_DOSSIER.md)
  §CW3 — accepted and implemented 2026-12-15.
- **Result (2026-12-15):** full gate 6,365 passed, 1 skipped; all 31 coverage
  floors passed at 89.74% total; 230 solver-marked tests passed, including the
  two real `nec2c` Cebik ZL Special two-source/transmission-line and HB9CV
  ideal-source reference tests.
- **Goal/gap:** compact two-element phased beam, common in Europe (HB9CV) and
  the ZL Special tradition; no phased horizontal beam family.
- **Scope/variants:** ZL Special primary (single phase line); confirmed HB9CV
  variant with ideal sources/phase line and an explicit "gamma/Tee match not
  modeled" limitation; 10 m/6 m/2 m presets; element lengths, spacing,
  phase-line Z0/VF/length, feed, polarization, height, and ground.
- **Out of scope:** gamma/Tee/capacitor match validation, exact HB9CV input
  impedance, boom/hardware, and commercial balun.
- **References:** Cebik ZL Special (6.1 dBi free space, F/B >15 dB, R/X,
  2-source and transmission-line models, measured test antenna); Cebik HB9CV
  (6.2-6.54 dBi practical, F/B 19.5-26.1 dB, 0.46 lambda/0.50 lambda elements,
  0.125 lambda spacing); DK7ZB (4.15 dBd, F/B >20 dB, 69.2/141.8 degree
  beamwidths); Rothammels (4.2 dBd, 20 dB, 50 ohm).
- **Estimator:** reference-scaled from the Cebik 10 m and DK7ZB 2 m designs;
  element lengths/spacing/phase-line VF; tolerance +/-2% element length,
  +/-1 dB gain, +/-3 dB F/B; confidence `reference_scaled` in the published
  ranges, heuristic outside.
- **Optimizer:** variables element lengths, spacing, phase-line Z0/VF/length,
  and height; constraints phase-line consistency and 50 ohm via the matching
  network; objectives gain, F/B, SWR. HB9CV gamma optimization is explicitly
  unavailable; the ZL Special optimizer is the supported path.
- **Schema:** schema 82 adds `PhasedBeamParameters` with variant, element
  lengths, spacing, phase-line Z0/VF/length, ideal HB9CV source ratio/phase,
  feed, polarization, height, material, and ground. Additive payload;
  81->82 migration and round-trip; example container regenerated at schema 82.
- **UI/help:** variant selector, element table, phase-line fields, feed;
  catalog routes "ZL Special" and "HB9CV"; EN/ES help; HB9CV limitation note.
- **Geometry/reporting:** two elements plus phase line as geometry; source/
  feed markers; scene; construction sheet; limitation row.
- **Tests:** domain; estimator; schema; scene; catalog; form/units/retranslate/
  help; reporting; `nec2c` 2-source and transmission-line reference vs Cebik;
  HB9CV ideal-source pattern/gain only; no gamma/Tee accuracy claim.
- **QA:** 10 m and 2 m real `nec2c`; pattern/gain; offscreen QA; report.
- **Risks/mitigations:** phase-line VF (editable, reference-scaled); gamma/Tee
  (ZL Special primary, HB9CV limitation); ground effect on F/B (state height
  and ground); no exact match claim.

### CW4 - K9AY / Flag / Pennant (P2, M) — done 2026-12-15

- **Implementation:** schema 83 adds the additive `TerminatedLoopParameters`
  payload with an 82->83 migration, round-trip, and regenerated example
  container. The K9AY, Flag, and Pennant variants use the accepted QST 1997
  and K6SE/WA1ION presets with exact published 390/560/470 Ω and 900 Ω
  termination values and 9:1/16:1 ideal transformer ratios; the catalog and
  Change Template routes, inline editor/dialog, elevation scene with canonical
  loop/ground-return wires and semantic dimensions, report/construction
  builders, BOM termination-resistor/ground-rod rows, reference-scaled
  estimator, family optimizer with RDF/rear-null objectives and documented
  0.31 λ wire-size constraint, EN/ES help/validation, evidence rows/claims,
  and real `nec2c` K9AY 160/80 m RDF and termination-sweep plus Flag/Pennant
  RDF QA are implemented. The K9AY base node sits about 1 ft above ground per
  the QST construction text with a short ground-return wire, and the GN 0
  finite-ground reflection approximation is documented as a limitation versus
  the EZNEC/QST Sommerfeld reference; no absolute gain or exact null-depth
  claim is made. No solver default or existing-family numerical reference
  changed. See
  [`spikes/terminated-loop-geometry.md`](spikes/terminated-loop-geometry.md).
- **Goal/gap:** compact terminated receiving loop for 160/80 m; a 40 m
  variant is allowed only with a scaled loop and an accepted reference. No
  terminated-loop RX family; complements Beverage.
- **Scope/variants:** K9AY primary; Flag/Pennant variants; quasi-delta loop,
  termination R/X, 9:1 transformer, ground rod, height, orientation; receive
  pattern/RDF/null.
- **Out of scope:** absolute gain, preamp/noise figure, transformer/choke
  parasitics, on-air pattern, and control/relay box.
- **References:** K9AY QST 1997 (85 ft wire, 25 ft apex, about 30 ft loop, 9:1
  transformer, Rterm 390 ohm/160 m, 560 ohm/80 m, 470 ohm compromise; modeled
  patterns; on-air F/B up to 40 dB; null 30-40 degrees); W8JI EZNEC
  file/currents; K4IQJ RDF 7.5 dB, forward -25.4 dBi, average -32.9 dBi,
  167 degree beamwidth, W/C F/B 9.5 dB; PA3A RDF 7.5/7.3 dB; termination sweep
  420 ohm, 500 ohm + 9 uH, 350 ohm + 1000 pF, and 350 ohm + 750 pF with nulls
  50/60/35/15 degrees.
- **Estimator:** reference-scaled from the published K9AY/Flag/Pennant
  dimensions; termination values per band; confidence `reference_scaled`;
  tolerance +/-5% dimensions, +/-1-2 dB RDF, +/-5-10 degrees null angle.
- **Optimizer:** loop size, height, termination R/X, and transformer ratio;
  constraints loop circumference <1/4 lambda at the highest frequency and
  termination power; objectives RDF, null depth, F/B. RX metrics in the
  descriptor.
- **Schema:** `TerminatedLoopParameters` with variant, loop geometry, height,
  orientation, termination R/X, transformer ratio, and ground. Additive
  payload; migration and round-trip.
- **UI/help:** variant, loop dimensions, termination, transformer, ground;
  catalog routes; EN/ES help; RX note.
- **Geometry/reporting:** loop plus ground rod and feed/termination markers;
  scene; RDF/null report; limitation rows.
- **Tests:** domain; estimator; schema; scene; catalog; form/units/retranslate/
  help; reporting; `nec2c` pattern/RDF/null vs QST/W8JI; termination sweep;
  absolute gain not claimed.
- **QA:** 160/80 m real `nec2c`; pattern/RDF; offscreen QA; report.
- **Risks/mitigations:** ground sensitivity (state the ground model and
  reference height); transformer/choke (ideal transformer, limitation);
  noise/preamp (out of scope); absolute gain (C).

### CW5 - Trapped multiband vertical (P3, L-XL) — done 2026-12-15

- **Implementation:** schema 84 adds the additive `TrappedVerticalParameters`
  payload with an 83->84 migration, round-trip, and regenerated example
  container. The generic 2–4 band model stores one radiator, ordered ideal
  parallel RLC traps, radial groups, optional top hat and series loading coil,
  base height, ground, radius, and material, with generic presets
  `two_band_40_20` (I3RKE 5.1 + 2.0 m, 10.3 µH / 12 pF, elevated radials) and
  `four_band_40_20_15_10` (Antentop/K2GU 4B-W3DZZ 5.1 + 3.2 m, 5.1 µH / 25 pF,
  4 × 10.5 m 45° counterpoises with derived base height). The catalog and
  Change Template routes, inline editor/dialog with band, trap, and radial
  tables plus top-hat/coil controls, trap-aligned multiband simulation spec and
  band-analysis replanning, elevation/plan scene with radial-span inset,
  report/construction builders and BOM trap/coil rows, reference-scaled
  heuristic estimator with exact printed L/C, family optimizer with
  band-center/operating SWR and efficiency objectives (gain/F/B/RDF/pattern
  objectives unavailable), EN/ES help/validation, evidence rows/claims, and
  real `nec2c` two/four-band QA are implemented. Trap Q/loss, commercial base
  matching networks, and brand geometry are not modeled; source-condition
  delta and ideal-trap segmentation QA are recorded in
  [`spikes/trapped-vertical-geometry.md`](spikes/trapped-vertical-geometry.md).
  No solver default or existing-family numerical reference changed.
- **Status:** done 2026-12-15 at schema 84; 0.25.0 remains the published
  release.
- **Goal/gap:** common commercial multiband vertical category; no trap
  vertical family.
- **Scope/variants:** confirmed generic 2-4 band vertical with ideal parallel
  LC traps, radial screen, optional top hat/loading coil, base height/ground.
  **Not a clone** of Butternut/Hustler/Cushcraft; no commercial base matching
  network.
- **Out of scope:** commercial base matching, trap core/dielectric loss,
  coax/mast, gain/pattern claim, and exact commercial dimensions.
- **References:** Butternut HF6V manual (26 ft, LC circuits 80/40/30, 1/4
  lambda stub 15 m, 3/4 lambda 10 m, 50 ohm nominal, VSWR <=1.5); Hustler
  6BTV (25 ft, four traps, 52 ohm nominal); Cushcraft R8 (28.5 ft, 3 dBi
  manufacturer, 16 degrees); Antentop W3DZZ/W1LNQ modeled R/X/SWR; no
  independent gain/pattern.
- **Estimator:** reference-scaled from published commercial rows or a
  documented heuristic; trap frequencies/positions; no universal formula.
  Tolerance +/-5% dimensions, +/-5% trap frequency, +/-10% R/X; confidence
  `heuristic`/`reference_scaled`; explicit warning that the base match is not
  modeled.
- **Optimizer:** trap positions/L/C, radiator length, radial count/length, and
  top hat; constraints per-band resonance, trap ratings, radial geometry, and
  base height; objectives band-center SWR and an efficiency proxy; gain/
  pattern objectives explicitly unavailable.
- **Schema:** `TrappedVerticalParameters` with radiator height, trap list
  (position, L, C, R), radials, top hat, base height, ground, and feed.
  Additive payload; migration and round-trip.
- **UI/help:** trap table, radials, top hat, base height, ground; catalog
  "Trapped vertical"; EN/ES help; evidence note.
- **Geometry/reporting:** vertical, trap markers, radials; scene; trap table,
  radial schedule, per-band SWR; limitation rows.
- **Tests:** domain; estimator; schema; scene; catalog; form/units/retranslate/
  help; reporting; `nec2c` R/X/SWR vs the published generic trap designs; trap
  frequency; radial trends; no gain/pattern claim.
- **QA:** 2-4 bands real `nec2c`; SWR/resonance; offscreen QA; report.
- **Risks/mitigations:** commercial base matching (generic scope, limitation);
  trap loss (ideal traps, C); ground/radials (state the radial model);
  commercial clone claim (do not use brand names as presets).

### CW6 - Eggbeater / Turnstile (P3, M-L) — done 2026-12-15

- **Implementation:** schema 85 adds the additive `EggbeaterParameters`
  payload with an 84->85 migration, round-trip, and regenerated example
  container. The model stores variant (`eggbeater`/`turnstile`), frequency,
  height/azimuth, loop circumference, reflector controls, dipole length,
  phase-line impedance/VF/electrical length, crossing separation, ideal source
  ratio/phase, radius, material, and ground, with generic presets
  `eggbeater_70cm_m2`, `eggbeater_2m_m2` (derived 28 in loop circumference),
  and `turnstile_6m_cebik`. The canonical geometry emits two
  orthogonal 16-segment vertical loop polygons preserving the published wire
  length and an optional 8-radial reflector, or two crossed horizontal dipoles
  with a lossless 70 Ω quarter-wave transmission line. The catalog and Change
  Template routes, inline editor/dialog with variant/preset switching and
  conditional controls, aligned-segmentation band simulation spec,
  elevation/plan scene with dashed phase-line overlay and radial inset
  (eggbeater elevation default; turnstile plan default), report/construction
  builders and BOM rows, variant-aware reference-scaled/heuristic estimator,
  family optimizer (geometry/crossing/reflector/ideal-source or phase-line/
  radius; common objectives plus `MAX_CP_GAIN` default and
  `MIN_AXIAL_RATIO`, with the whole-pattern skyward/horizon limitation in the
  context note), EN/ES help/validation, evidence row/claims, and real `nec2c`
  70 cm/2 m eggbeater and Cebik turnstile QA are implemented. The ideal 90°
  feed produces skyward RHCP with `ideal_source_phase_deg = -90.0`; the
  proprietary M2 harness/hub, matching sections, and feed-line loss are not
  modeled and no absolute gain/AR or satellite-link claim is made. Solver QA
  conditions and recorded deltas are in
  [`spikes/eggbeater-geometry.md`](spikes/eggbeater-geometry.md). No solver
  default or existing-family numerical reference changed.
- **Status:** done 2026-12-15 at schema 85; 0.25.0 remains the published
  release and the bounded post-freeze wave is closed.
- **Goal/gap:** satellite circular-polarization family; no CP wire family
  beyond the dual-polarization Yagi.
- **Scope/variants:** Eggbeater primary (two full-wave loops, 90 degree ideal
  feed, optional reflector/ground plane); Turnstile variant (crossed dipoles);
  2 m/70 cm presets; height, orientation, reflector spacing; CP/AR reporting.
- **Out of scope:** proprietary phasing harness/balun, exact commercial gain,
  satellite link guarantee, and mounting/reflector hardware.
- **References:** M2 EB-432/RK70CM manual (29-1/8" loops, 13.5" x 9.5",
  50 ohm, 5.5 dBic overhead, 5.62 dBi peak, VSWR <2:1); Antenna Test Lab
  anechoic (peak 3-5 dBi, skyward 1-2 dBi, AR 4-6 dB, horizon -1 to +3 dBi,
  3D dataset); Cebik turnstile (4.7 dBi, phase-line/current data).
- **Estimator:** reference-scaled from the M2 70 cm loop geometry; loop
  length/circumference, spacing, height, reflector; confidence
  `reference_scaled` at 70 cm, heuristic at 2 m/other bands; tolerance +/-2%
  loop length, +/-1 dB gain, +/-1-2 dB AR.
- **Optimizer:** loop size, spacing, height, reflector spacing, and phase/
  amplitude (90 degree target); constraints AR and 50 ohm; objectives CP gain,
  AR, horizon gain.
- **Schema:** `EggbeaterParameters` with variant, loop geometry, phasing,
  reflector, height, and ground. Additive payload; migration and round-trip.
- **UI/help:** variant, loop dimensions, phasing, reflector, height; catalog
  routes; EN/ES help; CP note.
- **Geometry/reporting:** loops/crossed dipoles, feed/phase markers, reflector;
  scene; CP/AR report; limitation rows.
- **Tests:** domain; estimator; schema; scene; catalog; form/units/retranslate/
  help; reporting; `nec2c` CP/AR/gain vs Antenna Test Lab/M2; ideal 90 degree
  feed; no harness claim.
- **QA:** 70 cm/2 m real `nec2c`; pattern/AR; offscreen QA; report.
- **Risks/mitigations:** proprietary harness (ideal feed, C); mounting/
  reflector (state configuration); absolute gain variance (use the measured
  range, no exact claim); satellite performance (no guarantee).

### Reference data and tolerances

| Family | Primary references | Key metrics | Proposed tolerance | Evidence ceiling |
|---|---|---|---|---|
| Cobweb | G3TXQ; ARRL/MFJ; CCW; SP3L | SWR, bandwidth, 12 ohm, 4:1, pattern | +/-2% length; +/-5% BW; +/-1 dB modeled gain | B/C |
| Quagi | N6NB; ARRL; Cebik; KA2LIM | gain, F/B, SWR | +/-1 dB gain; +/-3 dB F/B | A/B |
| ZL Special/HB9CV | Cebik; DK7ZB; Rothammels | gain, F/B, R/X | +/-1 dB; +/-3 dB; +/-5% R/X (ZL) | B/C |
| K9AY/Flag/Pennant | QST; W8JI; K4IQJ; PA3A | RDF, null, F/B | +/-1 dB RDF; +/-5-10 degrees null | B/A |
| Trapped vertical | manuals; Antentop | R/X, SWR, trap frequency | +/-10% R/X; +/-5% trap f | B/C |
| Eggbeater/Turnstile | M2; Antenna Test Lab; Cebik | CP gain, AR, pattern | +/-1 dB; +/-1-2 dB AR | B/A |

The tolerances are regression targets, not accuracy claims. A solver
difference inside the tolerance is acceptable only when the reference ground,
height, feed, and segmentation are matched. For deep nulls, verify the null
angle and trend first; do not demand the exact dB depth.

### Cross-cutting tests and QA

- Extend `tests/unit/domain/test_family_surface_matrix.py`,
  `tests/unit/domain/test_dispatch_exhaustiveness.py`,
  `tests/ui/test_catalog_routing.py`, `tests/ui/test_help_coverage.py`, the
  geometry contract, the reporting matrix, and the optimizer registry for each
  family.
- Schema: round-trip, migration, container, old-project load, and example
  container regeneration.
- Solver: `NEC2C=...` integration, convergence/segmentation, reference cases,
  and no solver change.
- UI: offscreen layout, retranslate, units, help, catalog, and Change Template.
- Reports: summary, construction sheet, PDF/HTML/CSV, BOM, and evidence rows.
- Docs: estimator, evidence audit, validation plan, user guide, domain model,
  geometry presentation, roadmap, status, and changelog.
- Release: one family per release; full gate; release QA.

### Risks and mitigations

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| The six-family wave sprawls into open-ended catalog expansion | Medium | High | Bound it to CW1-CW6 plus the CW0 dossier, one family per release, and close it after CW6 |
| Evidence overreach on modeled gain/pattern | Medium | High | Record the ceiling, use B/C labels, and state the unmodeled parts |
| AQ10 descriptor decision blocks the wave | Medium | High | Gate CW3 behind the recorded decision; land registries first if needed |
| Trapped vertical has weak independent performance data | High | Medium | Keep it generic, ideal traps, no commercial clone, C for gain/pattern |
| HB9CV gamma/Tee is not reliable in NEC-2 | High | Medium | ZL Special is the verified path; HB9CV is a variant with a limitation |
| Eggbeater harness is proprietary | High | Medium | Model an ideal 90 degree feed and label the harness C |
| Schema churn across six families | Medium | Medium | One additive bump per family, migration and round-trip tests |
| Help/i18n burden | Medium | Medium | Include EN/ES help and the manifest in every family DoD |
| Optimizer cost on five-band/loop geometries | Medium | Medium | Bounded variables, per-band passes, explicit unavailable reasons |
| Loop/close-spacing segmentation errors | Medium | High | Convergence ladders and reference-case regressions |

### Owner decisions (confirmed 2026-12-12)

| Decision | Confirmed choice | Consequence |
|---|---|---|
| AQ10 pilot | CW1 Cobweb | Cobweb is the first family; Quagi follows as CW2. |
| CW5 scope | Generic trapped vertical with ideal traps | No commercial clone, no base-matching network; C for gain/pattern. |
| CW3 HB9CV | Include as a variant with the feed limitation | ZL Special is the verified path; HB9CV gamma/Tee is not claimed. |
| CW1 6 m | 5-band G3TXQ first | 6 m is a later follow-up, not part of CW1. |
| CW0 timing | After G1 | CW0 does not run during the freeze. |

### Wave acceptance

- Owner decisions confirmed 2026-12-12 and recorded in §Owner decisions.
- CW0-CW6 completed in order (CW0 dossier plus CW1-CW6 families), each with
  the full DoD, evidence, tests, QA, docs, and release notes.
- G1-G4 passed; the AQ10 decision is recorded with measured touch points.
- No family is merged without its evidence package and visible limitations.
- The catalog wave is closed after CW6; no open-ended expansion follows.
- The full gate is green after each family and release QA is green.

## Historical design notes

Completed design notes, research, and historical sequencing are archived:

- [`archive/backlog/optimizer-and-high-frequency.md`](archive/backlog/optimizer-and-high-frequency.md)
  — high-frequency optimizer bounds and shortened-EFHW optimizer notes.
- [`archive/backlog/antennas-and-feed.md`](archive/backlog/antennas-and-feed.md)
  — HexBeam follow-ups, matching-network precedence, and phased-vertical notes.
- [`archive/backlog/ux-queue-notes.md`](archive/backlog/ux-queue-notes.md)
  — UX queue and design notes.
- [`archive/backlog/workflow-and-sequencing.md`](archive/backlog/workflow-and-sequencing.md)
  — progress feedback and historical sequencing.
- [`archive/backlog/solver-and-technical-debt.md`](archive/backlog/solver-and-technical-debt.md)
  — solver runtime measurements and technical-debt notes.


## Deferred product work

The 2026-11-04 phase plan is archived. Its open items were reviewed during the
2026-11-09 consolidation. The following are intentionally not in the active
queue because they need a different model, a traceable source, or a product
decision:

| Item | Why it is not active | Tracked in |
|---|---|---|
| Post-freeze six-family catalog wave (CW1–CW6; CW0 dossier) | Deferred behind the ADR-0068 freeze and the AQ10 pilot (Cobweb); bounded owner-approved exception, not open-ended expansion | §Post-freeze catalog wave, [`ROADMAP.md`](ROADMAP.md) |
| Near-field and RF exposure (DL4) | Canceled 2026-11-24; not relevant enough to the amateur design workflow for the required safety-claim work | [`ROADMAP.md`](ROADMAP.md) |
| Fan-dipole angle optimization and an explicit per-element feed model | Needs a different antenna model, not another scalar correction | [`ROADMAP.md`](ROADMAP.md), [`FAN_DIPOLE_CALIBRATION.md`](FAN_DIPOLE_CALIBRATION.md) |
| Measured or optimized 20/10 m fan-dipole preset | Needs a traceable source or measurement | [`ROADMAP.md`](ROADMAP.md) |
| Gamma match for the Yagi | GM1–GM6 are complete and the track closed 2026-12-18. The equivalent L/Pi/T network remains the product path; the experimental full-wave option is MoMWire-only, evidence B/C (Cebik published comparator B; product geometry/optimizer C), with no measured gamma reference or accuracy claim and no A claim. | [`ROADMAP.md`](ROADMAP.md) item 6, §Yagi gamma-match evaluation (GM1–GM6), [`ADR-0063`](ADR/0063-solver-strategy-and-evidence.md), [`ADR-0069`](ADR/0069-yagi-gamma-match-evaluation.md) |
| Boom-mounting correction | No universal published model. DL5 models the boom, mast, tower, and guy wires as conductors; an empirical correction factor remains deferred. | [`ROADMAP.md`](ROADMAP.md) item 14 and §DL5, [`EVIDENCE_AUDIT.md`](EVIDENCE_AUDIT.md) |
| Conductive crossed-Yagi boom and polarization validation (DP5) | Needs the DL5 boom ADR/spike and a traceable crossed-Yagi reference or measurement; DP5 is blocked and must not invent a correction factor | §DP5, [`ROADMAP.md`](ROADMAP.md), [`EVIDENCE_AUDIT.md`](EVIDENCE_AUDIT.md) |
| Report-specific metric selection for power, directivity, and realized gain | The UI selector exists; export-specific selection is optional | [`ROADMAP.md`](ROADMAP.md) |
| General radial-screen and transmission-line geometry beyond the current subset | DL7 covers the native NEC-2 radial screen and the bounded cliff/second-medium case; arbitrary radial screens and general transmission-line geometry remain deferred | [`ROADMAP.md`](ROADMAP.md), §DL7, [`founding-decisions.md`](archive/founding-decisions.md) |
| Custom/imported geometry optimization | Deliberately unavailable because arbitrary geometry has no parameterized topology | [`ADR/0026-family-optimizer-architecture.md`](ADR/0026-family-optimizer-architecture.md) |
| Physical antenna validation | Blocked on measurements; tracked as B4 in the active queue table | [`EVIDENCE_AUDIT.md`](EVIDENCE_AUDIT.md) |
| Segmented frequency plan in one NEC deck | Closed by ADR-0042; per-band batching retained | [`MULTIBAND_PERFORMANCE.md`](MULTIBAND_PERFORMANCE.md), [ADR-0042](ADR/0042-per-band-frequency-plan.md) |
| True per-frequency simulation progress | Needs an ADR and benchmark to choose between chunked execution and incremental parsing; not justified until simulations are long enough | [`archive/backlog/workflow-and-sequencing.md`](archive/backlog/workflow-and-sequencing.md), [ADR-0042](ADR/0042-per-band-frequency-plan.md) |
| Additional full-wave engines (MoMWire) | Optional experimental adapter delivered and eligible for release (MW6/MW7); maintenance policy MW8; no "high accuracy" claim while MW3 is waived (2026-12-07) | MW1–MW8 in the active queue table, [`ROADMAP.md`](ROADMAP.md), [`spikes/momwire-solver-evaluation.md`](spikes/momwire-solver-evaluation.md) |
| Live VNA control and release signing | Need hardware or release credentials | D1 and D3 in the active queue table, [`ROADMAP.md`](ROADMAP.md) |

## Current baseline

- Schema: **86**; container version 2 (container v1 is read-compatible).
- Full gate: **6,857 passed, 1 skipped** on 2026-12-18 after GM3 Yagi
  gamma-match UI, scene, help, feed connection, and reports (experimental gamma
  selector and conditional rod/spacing/diameter/capacitance fields with
  units/validation and EN/ES labels/help/manifest, canonical gamma
  scene/default view/summary and golden snapshots, `FeedTopology.GAMMA`
  constructive detail/schematic/dialog and ADR-0036 implementation, design
  summary/construction sheet/HTML/PDF/ZIP/wire-schedule/BOM CSV gamma rows,
  and main-window gamma preservation; no schema, container, solver-default,
  catalog-route, or numerical-reference change; all 31 coverage floors passed
  with total 89.87%, domain 91.67%, simulation 91.06%, persistence 95.88%,
  application 91.96%, importers 92.93%, reporting 94.76%, ui 88.10%,
  main_window 77.74%, and container 92.30%), GM4 Yagi gamma-match solver
  policy (model-level MoMWire-only capability gate, explicit
  `nec2c` error before solve, experimental `bs2` warning, fixed junction-aligned
  gamma segmentation contract, solver-switch result/comparison invalidation,
  solver identity in results/reports/CSV, and `supports_loads` correction),
  GM2 Yagi gamma-match domain geometry/feed/load and schema 86 additive fields
  (`YagiMatchType.GAMMA`, rod diameter/capacitance, canonical gamma assembly
  and managed series capacitor, validation and DP/stacked rejection, schema
  85->86 compatibility, regenerated example container), published release
  `0.27.0` with UX82 collapsible geometry panel, GM1 gamma-match spike/ADR
  (decision A MoMWire-only experimental; no production code), and the
  published `0.26.0` CW4–CW6 wave at schema 85 (additive `EggbeaterParameters`
  and 84->85 migration, trapped-vertical 83->84 schema, terminated-loop 82->83
  schema, catalog/editor/dialog/scene/reports/EN-ES help, reference/heuristic
  estimators, family optimizers, evidence/claims, and real `nec2c`
  K9AY/Flag/Pennant, trapped-vertical, and eggbeater/turnstile QA), plus the
  accumulated QG1–QG3, UX83, PF5, EV1, AQ1–AQ10, CW1 Cobweb, CW2 Quagi, CW3
  phased beam, UX74–UX81, FD1–FD5, PF4, and earlier family work. The
  Windows-only console check is skipped; all 31 coverage floors passed (total
  89.81%, domain 91.61%, simulation 90.61%, persistence 95.88%, application
  91.84%, importers 93.17%, reporting 94.71%, ui 88.05%, main_window 77.50%,
  container 92.30%); the strict solver run executed 245 solver-marked tests.

## Historical baseline (2026-12-02)

- Schema at that time: **76**; container version 1.
- Full gate: **5,099 passed, 1 skipped** on 2026-12-02 after DP3 phase 4
  (deterministic branch-length/impedance tolerance corners), DP3 phase 3
  (dual-polarization hybrid feed, schema 76, editor/help/reports, isolation and
  loss separation), DP3 phase 2 (two-port antenna, 2×2 Y extraction, branch-line
  hybrid pattern reconstruction, and real `nec2c` cross-checks), DP3 phase 1
  (branch-line quadrature hybrid network), DP2 (dual-polarization Yagi and schema
  75), DP1,
  UX62, the Smith preview, tuner branch detail, per-band worst-point sweep, and
  operator branch V/I limits, C7h, PF2 streaming write, the DL3 managed-value
  closure, and the UX58–UX61 layout work. The 0.11.1 release covers the
  optimizer close/cancel lifecycle fix.
  Real `nec2c` integration: **202 passed** (solver-marked integration). The suite
  also covers the QA and technical-debt closure,
  main-window extractions, the save/load size invariant fix, PF1 container,
  lazy open/save/compact, PreparedProject, DL7 site ground, and VR1 radial
  droop (typed simulation specs, pattern presets, and
  pattern-budget planning in the application layer, plus
  catalog/template routing in `ui/catalog.py`, export dialogs/writers in
  `ui/exporters.py`, VNA/NEC/MMANA import parsing in `ui/import_actions.py`,
  project open/save workers in `ui/project_io.py`, autosave/recovery in
  `ui/recovery_actions.py`, element-optimizer dialogs in
  `ui/element_optimization_actions.py`, family/length/synthesis dialogs in
  `ui/optimization_actions.py`, and recent-list behavior in
  `ui/recent_actions.py`), with `NEC2C` auto-detected by the test
  configuration; the skip is the Windows-only console-hiding test on Linux.
  See [`archive/qa/QA_PASS_2026-11-24.md`](archive/qa/QA_PASS_2026-11-24.md)
  and the earlier
  [`archive/qa/QA_PASS_2026-11-20.md`](archive/qa/QA_PASS_2026-11-20.md).
- Main-window decomposition: **closed 2026-11-20** after the high-value
  extractions. `_build_ui`, `_build_actions`, and `retranslate` stay in the
  window deliberately; future work extracts a component only when a feature or
  defect touches it. The duplicated `QThread` lifecycles and `results_view.py`
  are likewise feature-driven, not an active standalone refactor.
- Release: **0.10.0** published on 2026-11-24 with adaptive length units
  U1–U6, live tuning (DL3), uniform radial droop (VR1), cliff site ground
  (DL7), the PF1 ZIP container, and the 1.1 station tools. The tag-triggered CI
  run [`45508172449`](https://github.com/fsclavo/antenna-desk/actions/runs/45508172449)
  completed the wheel/sdist, Linux, Windows, and publish jobs; all six published
  assets and checksums were verified. The tag CI Windows jobs did not go
  green: two failed on a Unix-only `os.geteuid()` guard in a test added by the
  U6 QA pass, and Python 3.12 was canceled after a UI stall. The Release
  workflow still built and smoke-tested the Windows artifacts; the guard was
  fixed on main and the rerun
  [`45512002095`](https://github.com/fsclavo/antenna-desk/actions/runs/45512002095)
  passed all jobs. See
  [`RELEASE_QA_0.10.0.md`](archive/releases/RELEASE_QA_0.10.0.md). **0.9.0**
  remains the previous release (2026-11-17, Touchstone/UX31/UX30). See
  [`RELEASE_QA_0.9.0.md`](archive/releases/RELEASE_QA_0.9.0.md).
- Release: **0.10.1** published on 2026-11-24 with the refreshed application
  icon and the live-tuning GUI-thread worker fix. Windows 3.11/3.12/3.13 and
  Linux CI pass; the Release workflow built and checksum-verified every
  artifact. See [`RELEASE_QA_0.10.1.md`](archive/releases/RELEASE_QA_0.10.1.md).
- Release: **0.13.0** published on 2026-11-30 with the manual Smith
  matching-preview editor, per-branch tuner detail, per-band worst-point sweep,
  and operator branch V/I limits. Full gate: 4,990 passed, 1 skipped; real
  `nec2c` integration: 186 passed. The tag workflow
  [`46472826790`](https://github.com/fsclavo/antenna-desk/actions/runs/46472826790)
  built and published 12 assets; all six checksums verify. See
  [`RELEASE_QA_0.13.0.md`](archive/releases/RELEASE_QA_0.13.0.md).
- Release: **0.12.0** published on 2026-11-29 with the optional 6 m HexBeam
  band and schema 74. Full gate: 4,975 passed, 1 skipped; real `nec2c`
  integration: 186 passed. The tag workflow
  [`46334164187`](https://github.com/fsclavo/antenna-desk/actions/runs/46334164187)
  built and published 12 assets; all six checksums verify. See
  [`RELEASE_QA_0.12.0.md`](archive/releases/RELEASE_QA_0.12.0.md).
- Release: **0.11.2** published on 2026-11-27 with UX58–UX61 layout/CI
  closure, PF2 streaming container writes, and the DL3 managed-value
  follow-up. Full gate: 4,967 passed, 1 skipped; real `nec2c` integration: 186
  passed. The tag workflow
  [`46085721824`](https://github.com/fsclavo/antenna-desk/actions/runs/46085721824)
  built and published 12 assets; all six checksums verify. See
  [`RELEASE_QA_0.11.2.md`](archive/releases/RELEASE_QA_0.11.2.md).
- Release: **0.11.1** published on 2026-11-27 with the optimizer dialog
  close/cancel lifecycle fix. Full gate: 4,790 passed, 1 skipped; real `nec2c`
  integration: 186 passed. The tag workflow
  [`46052575256`](https://github.com/fsclavo/antenna-desk/actions/runs/46052575256)
  built and published the wheel/sdist, Linux packages, Windows packages, and
  checksums. See
  [`RELEASE_QA_0.11.1.md`](archive/releases/RELEASE_QA_0.11.1.md).
- Release: **0.11.0** published on 2026-11-27 with the UX46–UX57 3D/pattern
  and dialog-layout work, the extended DL6 stacked-Yagi feed network, and FP1
  with schema 73. Full gate: 4,787 passed, 1 skipped; real `nec2c` integration:
  186 passed. The tag workflow
  [`46033456924`](https://github.com/fsclavo/antenna-desk/actions/runs/46033456924)
  built and published the wheel/sdist, AppImage, Debian package, Windows
  installer, portable zip, and all checksums. See
  [`RELEASE_QA_0.11.0.md`](archive/releases/RELEASE_QA_0.11.0.md).
- Known CI residue: Windows Python 3.11 runs acceptance, integration, and unit
  tests only. Its UI suite is excluded because PySide6/pyqtgraph can corrupt
  the native heap during view teardown; Windows 3.12/3.13 and Linux
  3.11–3.13 run the full UI suite. See
  [`ADR/0025`](ADR/0025-pyside6-version-pin.md). Do not weaken the remaining
  gates.
- Resolved CI residue (2026-11-27): the Windows 3.12/3.13 generator-dialog
  layout failures and the 3.12 batch stall are fixed by UX58–UX61. Windows and
  Linux are green and the README `tests` badge is passing. Keep the Windows
  jobs and assertions intact; do not replace them with a platform skip.
- Recent work: use `git log --oneline`; do not maintain a commit list in this document.