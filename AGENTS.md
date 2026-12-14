# Project instructions

AntennaDesk is a local-first antenna design and simulation application for
amateur radio. The project is GPL-3.0-or-later.

## Read first

- `docs/STATUS.md` for the current release, schema, and next action
- `docs/ARCHITECTURE.md` and `docs/DOMAIN_MODEL.md` for the current system
- Relevant files in `docs/ADR/`
- `docs/ROADMAP.md` for product scope and priorities
- `docs/AUTONOMOUS_BACKLOG.md` for the active execution queue

Historical context in `docs/archive/` is not current guidance. When a document
says "historical" or lives under `docs/archive/`, do not treat it as the
source of truth.

## Architecture

- Preserve the boundaries between domain, application, solver adapters,
  persistence, and UI.
- Domain code must not import PySide6, SciPy, or concrete solver libraries.
- Never put electromagnetic calculations in widgets or view models.
- The application depends on ports, not concrete adapters.
- The solver adapter translates the canonical model to the engine format and
  normalizes the output.
- A simulation is an immutable snapshot, never a live reference to a mutable
  model.

## UI

- Use PySide6 for the desktop UI and PyQtGraph for charts.
- Route user-visible strings through `ui/i18n.py`; keep English and Spanish in
  sync. UI strings are English by default, with Spanish translations.
- Every new field, section, tab, chart, or primary action must have English and
  Spanish help in `ui/i18n.py`, pass the help coverage manifest, and apply help
  through `ui/help.py` so tooltips, What's This, and accessible descriptions
  stay in sync. Run the help tests; visual light/dark and scaling QA remains
  manual.
- Keep metric/imperial conversion at the presentation boundary. Domain and
  project files use canonical meters.
- Run simulations in a worker thread; never block the Qt event loop.
- UI tests use `pytest-qt` with the offscreen platform.
- PySide6 is pinned below 6.12 because 6.12 triggered a shutdown refcount crash
  with pyqtgraph. 6.11.3 was evaluated on 2026-11-05 (ADR-0025); re-evaluate
  6.12 deliberately before widening the range.

## Geometry presentation

- Follow `docs/GEOMETRY_PRESENTATION.md`; it is the contract for the sketch.
- Draw the canonical wires. Never synthesize a replacement shape for a family.
- Every new antenna family needs a scene contract test, a default-view test,
  catalog routes in both New Antenna and Change Template, and a DoD checklist.
- Do not infer the family from the wire count or hard-code wire IDs outside the
  family builder/domain module.
- Frequency-first estimators must declare a source, assumptions, confidence,
  and tolerance in `docs/ANTENNA_DESIGN_ESTIMATORS.md`.
- Every new antenna family must include a family optimizer descriptor and its
  registry, field-coverage, budget, constraint, determinism, Apply Best, and
  solver QA, or an explicit unavailable reason when a trustworthy optimizer is
  not possible. See `docs/ADR/0026-family-optimizer-architecture.md` and, for
  historical context, `docs/archive/plans/OPTIMIZER_PHASE_A_PLAN.md`.

## Correctness and science

- Do not invent numerical reference values.
- Reference values must come from a traceable independent source.
- New domain rules require unit tests.
- Solver behavior changes require integration and regression tests.
- Keep units and result conventions explicit.
- Distinguish gain, realized gain, and directivity.
- Do not silently discard unsupported imported elements.
- Approximations and limitations must be visible to the user.

## Implementation discipline

- Implement one coherent milestone at a time; do not scaffold the whole
  roadmap.
- Do not add a dependency without justifying its cost, license, and benefit.
- Do not use `pickle` for project files.
- Project files are versioned JSON with explicit migrations and atomic saves.
- Keep the UI responsive during long operations.
- Do not run shell commands built by concatenating untrusted input.
- Treat imported files as untrusted data.
- Documentation and README are in English. Code identifiers are in English.
  The UI supports Spanish and English.
- Add short SPDX headers to source files.

## Tooling

Use `uv` for the environment and dependency management.

Before declaring a task complete, run the local quality gate documented in
[`docs/QUALITY_GATES.md`](docs/QUALITY_GATES.md):

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run mypy --config-file mypy_ui.ini
NEC2C=/path/to/nec2c ANTENNADESK_REQUIRE_SOLVER=1 uv run pytest
```

`ANTENNADESK_REQUIRE_SOLVER=1` makes a skipped or deselected solver-marked test
fail the gate; omit it only when deliberately running a non-solver subset.
The full local gate also runs the coverage gate from `docs/QUALITY_GATES.md`
(with branch coverage and `--precision=2`). A real `nec2c` path is required for
the solver tests; do not report a task complete from a run that skipped them.
`docs/QUALITY_GATES.md` is the source of truth for the required CI checks,
advisory jobs, timeouts, skip policy, coverage floors, and the release
preflight.

Add tests for every new domain rule and every persistence or adapter behavior.

## Workflow

1. Read the blueprint and existing code.
2. Identify affected domains and dependencies.
3. Propose a short plan and the files to modify.
4. Implement the minimum scope.
5. Add tests.
6. Run the checks above.
7. Review architectural boundaries.
8. Update documentation and `CHANGELOG.md` when behavior or schema changes.
9. Report changes, decisions, tests, and remaining limitations.

Do not commit or push unless the user explicitly asks.
