# ADR-0068 — Family surface completeness and selective catalog freeze

- **Status:** accepted 2026-12-10; AQ1–AQ9 implemented 2026-12-11;
  **freeze exit declared 2026-12-12**
- **Date:** 2026-12-10
- **Supersedes:** none
- **Related:** [`ARCHITECTURE_REVIEW_2026-12-10.md`](../archive/reviews/ARCHITECTURE_REVIEW_2026-12-10.md),
  [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §AQ1–AQ10,
  [`ARCHITECTURE.md`](../ARCHITECTURE.md), [`DOMAIN_MODEL.md`](../DOMAIN_MODEL.md),
  ADR-0012, ADR-0013, ADR-0026
- **Implements:** AQ1–AQ2; AQ3–AQ10 remain separate implementation milestones
- **Amendment 2026-12-12:** AQ10 pilot approved: CW1 Cobweb. The bounded
  post-freeze six-family catalog wave is registered in
  [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §Post-freeze catalog wave;
  it does not change this ADR's freeze or descriptor rules.
- **Amendment 2026-12-12 (freeze exit):** the owner declared the freeze closed
  after 0.21.0 and AQ1–AQ9. The post-freeze wave is active: CW0 reference
  dossier first, then CW1 Cobweb as the AQ10 pilot. AQ10 still records the
  measured touch points before deciding descriptor vs. per-layer registries.

## Context

The 2026-12-10 architecture review found an ordered monolith with real
ports-and-adapters boundaries, immutable domain values, atomic persistence, and
a well-isolated solver. It also found two concentrated change costs:

- **Family metadata is repeated across layers.** The parameter union has 32
  classes and the catalog exposes 44 template routes. The same knowledge is
  represented by `isinstance` chains in the domain, schema, UI, geometry, and
  reporting. `MainWindow._select_design` has 29 family branches and
  `_apply_fields` repeats the same commit flow 17 times.
- **Some engineering formulas live outside their owner.** SWR/reflection, LC
  resonance, inductive reactance, and Wilkinson branch impedance have
  equivalent copies in UI or reporting code. They agree today, but a future
  correction can diverge.

The review also found current-state documentation drift. `ARCHITECTURE.md`
still contains a container 1/schema 77 paragraph next to the current container
2/schema 78 text, and says the project has not shipped; 0.20.0 is published.
`ROADMAP.md` still says 0.19.0 and PF3 planned.

The project is maintained by one person today. A second maintainer is possible
but not planned. The catalog already covers 31 non-custom parameter classes and
44 template routes; the marginal value of another family is lower than the cost
of the current duplication. The application is a design and experimentation
tool, not a catalog of reference-approved antennas, so trust and evidence are
more valuable than breadth.

## Decision

1. **Selective catalog freeze for two release cycles.** Do not add new
   `AntennaDesignParameters` classes, editors, geometry builders, schema
   payloads, or catalog routes during the freeze. Allow bug fixes, evidence and
   QA for existing families, UX, i18n, reporting, documentation, tests, and
   optimizers for existing families. A variant that reuses an existing
   parameter type, editor, and geometry without adding a new dispatch branch is
   allowed case by case. An owner-approved exception must pass the family
   completeness matrix and the existing family DoD before merge. The freeze is
   not indefinite: it exits when AQ1–AQ8 are closed, the matrix is green for all
   32 types, the documentation guard is green, and one release ships without a
   family-surface regression.

2. **Canonical family surfaces.** Every parameter type has a decision on these
   surfaces:

   - domain parameter class and `antenna_type`;
   - `AntennaFamily` and `template_id`;
   - optional primary dimension (some families have no single canonical one);
   - schema payload class and antenna-type string;
   - UI form binding;
   - geometry scene and default view;
   - reporting summary and construction-sheet rows;
   - estimator decision (estimate or explicit unsupported reason);
   - optimizer decision (descriptor or explicit unavailable reason).

   A missing surface is a test failure, not a runtime `TypeError` or an empty
   report.

3. **Exhaustive dispatch uses `assert_never`.** Exhaustive unions end with
   `typing.assert_never` in the domain and persistence dispatchers. A new union
   member must fail mypy until every dispatcher is updated. Functions that
   legitimately do not support every family, such as
   `primary_dimension_m` and `with_primary_dimension`, keep a documented
   exception and a tested unsupported set instead of pretending the union is
   exhaustive.

4. **The family completeness matrix is the gate.** A union-derived test covers
   all 32 types and the variant templates (SCV half-square/bobtail, Biquad
   single/double, doublet G5RV/ZS6BKW, and the preset variants). The test
   asserts the factory inventory equals `get_args(AntennaDesignParameters)`, so
   a new type without a fixture fails before any surface assertion. The matrix
   is extended to UI, geometry, and reporting in later slices. It stays in the
   fast lane: no Qt, solver, or network calls in the domain/schema slice.

5. **Layer-specific registries, not a cross-layer descriptor.** The domain may
   own a family manifest for domain metadata and variant functions. The
   persistence layer owns its payload table. The UI owns its form-binding table.
   Reporting owns its row builders. No registry may import Qt or Pydantic into
   the domain, and no single descriptor may span all layers. The immediate
   implementation is a UI form registry plus one commit tail, not a new
   abstraction layer.

6. **`FamilyDescriptor` is conditional.** Do not build it speculatively. After
   the freeze exit, add one owner-approved pilot family and measure the touch
   points. If the mechanical work is still five or more surfaces and error-prone,
   build the layer-specific registries. If the matrix and the per-layer tables
   keep the work at four or fewer mechanical points, keep the tables and skip the
   descriptor. Record the decision with the measured data.

7. **`EditDipoleLength` is removed unless the owner records an exception.** It
   has no production consumer; `UpdateDipoleDesign` covers the same operation
   for every family. If it is kept as a teaching example, it must be marked
   legacy, documented as not used by the UI, and covered by a contract test. It
   must not remain an ambiguous production API.

8. **Current state and history are separate.** `STATUS.md` is the current
   release, schema, track, and next action. `CHANGELOG.md` is the release
   history. `ROADMAP.md` is product direction. `AUTONOMOUS_BACKLOG.md` is the
   active execution queue. `ARCHITECTURE.md` describes the current structure and
   must mark historical sections explicitly. A CI guard compares the current
   release, schema, and container constants with one explicit current-state
   block; it does not scan historical references.

9. **No format, solver, or numerical change.** This decision does not change the
   project container, schema, report format, solver behavior, numerical
   reference, or runtime dependencies. Layer tables live outside the persisted
   format. The existing full gate, real `nec2c` integration, coverage thresholds,
   and platform jobs remain in force.

## Alternatives considered

- **One cross-layer `FamilyDescriptor`.** It would have to know Pydantic payload
  classes and Qt widgets, or expose a form key that the domain cannot interpret.
  Either it becomes a god object or it does not remove the layer-specific
  mappings. Rejected in favor of a domain manifest plus local tables.
- **Rewrite `MainWindow` or `ResultsView` as a standalone refactor.** Both are
  large and heavily used; a big-bang rewrite would add risk without reducing the
  existing feature work. Rejected in favor of extract-on-touch and the form
  registry.
- **Freeze the catalog indefinitely.** This protects maintenance but blocks a
  product direction that may be valid after the debt is paid. Rejected in favor
  of two release cycles with explicit exit criteria.
- **Keep adding families during the refactor.** A moving union makes
  `assert_never`, the matrix, and the form registry chase a target. Rejected;
  exceptions require owner approval and the full matrix.
- **Keep the `isinstance` chains without a matrix.** The chains are exhaustive
  today and fail with a `TypeError`, but a missing surface is not visible until
  a user reaches it. Rejected; the matrix and mypy guard are the point.
- **Treat `EditDipoleLength` as dead code without a decision.** It is listed in
  `ARCHITECTURE.md` and ADR-0005, so removal is a documented product decision,
  not a silent cleanup. The recommended decision is removal; keeping it as a
  legacy example is the explicit alternative.

## AQ10 pilot measurement (2026-12-12)

Cobweb was the pilot family. The implementation touched **60 files** with
about **1,874 insertions and 86 deletions**, including nine new source/test
files and the example container regeneration. The mechanical dispatch points
were well above the pre-freeze baseline of seven:

- domain union, type map, family, template identity, material default, band
  plan, estimator map, optimizer availability, feed balance, and feed
  connection;
- schema payload, `ParameterPayload`, payload type, payload class, domain
  conversion both ways, migration list, and schema constant;
- catalog constant, entry, New and Change routes, dialog, form, main-window
  panel/stack/binding/retranslate/unit lists, and template identity;
- geometry type key, summary, dimensions, and active-band width;
- reporting summary and construction sheet;
- evidence, EN/ES strings/help, solver spec, and the integration test.

The matrix and `assert_never` guards caught the missing surfaces early; the
remaining work was still repetitive and spread across layers.

**Decision:** **GO** for layer-specific registries, not a single cross-layer
descriptor. The follow-up should add bounded local tables for domain metadata,
schema payloads, UI form bindings, and reporting builders, preserving the
domain/persistence/UI boundaries. CW1 itself is complete; the registry work is
a separate AQ10 slice.

**Slice 1 (2026-12-13):** implemented the domain metadata manifest
(`family_manifest.py`), the schema parameter/payload registration table, and the
main-window `FormPanel` registry. The new guards cover union coverage, unique
payload and antenna IDs, round-trip identity, and the existing 30 form panels.

**Slice 2 (2026-12-14):** implemented the bounded reporting builder registry
(`reporting/family_reporting.py`) and extracted the Cobweb summary/construction
builders into `reporting/cobweb_reporting.py`. The folded dipole uses the same
registry. Families not yet extracted keep the shared report path and its
output; no speculative bulk rewrite. The shared `ground_text` formatter moved
to `reporting/formatting.py`.

**Slice 3 (2026-12-14):** extracted the SCV, Beverage, Biquad, Ringo, and
J-pole summary/construction builders into
`reporting/compact_family_reporting.py` and registered them. Seven families now
use the bounded reporting table; the remaining families stay on the shared
path until their report surface is touched. The registry coverage test locks
the registered set and verifies every builder produces rows and a construction
section.

**Slice 4 (2026-12-14):** extracted the loaded/linked dipole, fan dipole,
transmission-line doublet, and Zepp builders into
`reporting/matched_wire_reporting.py` and registered them. Eleven families now
use the bounded reporting table.

**Slice 5 (2026-12-14):** extracted the vertical, inverted-L, inverted-V, and
Flower Pot builders into `reporting/vertical_family_reporting.py` and
registered them. Fifteen families now use the bounded reporting table.

**Slice 6 (2026-12-14):** extracted the wire dipole, trap dipole, T2FD, OCFD,
magnetic loop, and loop builders into `reporting/wire_loop_reporting.py` and
registered them. Twenty-one families now use the bounded reporting table and
the first shared `if/elif` summary chain is gone.

**Slice 7 (2026-12-14):** extracted the Hexbeam, trap Yagi, quad beam, and
Moxon builders into `reporting/beam_reporting.py` and registered them.
Twenty-five families now use the bounded reporting table.

**Slice 8 (2026-12-14):** extracted the discone, log-periodic, and
phased-vertical builders into `reporting/array_family_reporting.py` and
registered them. Twenty-eight families now use the bounded reporting table.
The remaining EndFed and Yagi variants, plus custom geometry, keep the shared
report path until touched.

## Consequences

**Positive:**

- A new family fails fast at mypy or the completeness matrix instead of
  surfacing as a runtime error or an empty report.
- The two largest UI dispatch chains shrink to one form registry and one commit
  tail; adding a form becomes a table entry, not a copied block.
- Each duplicated formula has one owner; UI and reporting only convert units and
  format.
- Current-state documentation becomes testable instead of relying on a manual
  release checklist.
- Future maintainers get a single ADR, a union-derived matrix, and a documented
  policy instead of tribal knowledge.

**Negative and limits:**

- The freeze pauses new-family breadth for two release cycles. This is a
  deliberate trade: the existing 31 non-custom classes and 44 routes are
  broad enough that quality work has higher marginal value.
- The matrix adds fixtures and maintenance. The factory inventory assertion
  turns that maintenance into a visible failure, not silent drift.
- The form-registry refactor touches a high-churn window. It is sequenced after
  the matrix and guarded by the 32-type UI test plus existing UI tests.
- `assert_never` only protects exhaustive unions. Families without a primary
  dimension and unknown schema antenna-type strings keep explicit, tested
  unsupported paths.
- The `FamilyDescriptor` may still be needed if the pilot shows the mechanical
  work remains painful. The decision is deferred with data, not rejected
  forever.

## Implementation plan

The active queue is [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md)
§AQ1–AQ10:

1. AQ1 — this ADR and the freeze policy.
2. AQ2 — `assert_never` and the dispatch test.
3. AQ5 — single-source formulas.
4. AQ3 — domain/schema/optimizer/estimator completeness matrix.
5. AQ6 — documentation truth and CI guard.
6. AQ4 — UI form registry and one commit tail.
7. AQ7 — geometry and reporting matrix.
8. AQ8 — `EditDipoleLength` and dead-code cleanup.
9. AQ9 — `ResultsView`/reporting extract-on-touch, only when touched.
10. AQ10 — pilot family and `FamilyDescriptor` decision.

Each item must leave the full gate green and must not change the solver,
schema, container, report format, or numerical references. AQ1–AQ6 are P1;
AQ7–AQ8 are P2; AQ9–AQ10 are P3 and deferred/on-touch.

## Compliance

- No new numerical reference or performance claim.
- No new runtime dependency.
- No schema, container, solver, or report-format change.
- No commit or push without the owner's explicit request.
- The 2026-12-10 review is historical evidence; it is not a second source of
  truth for current behavior.
