# Yagi gamma-match GM6 QA and track closure — 2026-12-18

- **Scope:** GM6 evidence, documentation, offscreen QA, solver matrix, and
  closure of the conditional Yagi gamma-match track (GM1–GM6).
- **Status:** done 2026-12-18; automated checks, offscreen matrix, and track
  closure passed.
- **Owner confirmation:** offscreen matrix recorded here; real desktop visual
  confirmation remains optional release QA.
- **Evidence:** **B** for the Cebik 28 MHz published comparator and **C** for
  the product gamma geometry/optimizer; no measured gamma reference, no level
  A claim, and no accuracy claim. The equivalent L/Pi/T network remains the
  default product path and `nec2c` rejects gamma with no switch or fallback.

## Automated evidence

- `tests/unit/domain/design/test_evidence.py`: the `yagi` evidence row keeps
  level A only for the published NBS TN-688 preset and declares the gamma
  comparator B and product geometry/optimizer C, with the no-A/no-accuracy
  limitation and the method split recorded.
- `tests/unit/ui/test_i18n.py` and `tests/unit/reporting/test_localization.py`:
  English and Spanish gamma evidence text, parity with the evidence registry,
  and localization coverage.
- `tests/unit/domain/test_yagi.py`: canonical gamma geometry/load, validation,
  vertical rotation, round-trip, managed capacitor, and mast/guy clearance.
- `tests/unit/application/test_gamma_solver_policy.py`: gamma solver
  requirement, fixed junction-aligned segmentation contract, explicit `nec2c`
  pre-solve rejection with no fallback, MoMWire experimental warning, and
  solver-switch/result identity.
- `tests/unit/application/test_optimize_yagi_gamma.py`: bounded optimizer
  convergence/sensitivity on the Cebik geometry, fixed segmentation on every
  candidate, invalid-candidate rejection before solver calls, and MoMWire-only
  policy behavior.
- `tests/integration/simulation/test_yagi_gamma_optimizer.py`: real `nec2c`
  pre-solve rejection and optional real MoMWire deterministic optimization QA.
- `tests/unit/optimization/test_registry.py`,
  `tests/unit/optimization/test_yagi_descriptor.py`, and
  `tests/unit/optimization/test_frequency_family_matrix.py`: gamma field
  coverage, bounds/collision constraints, frequency/scale matrix, and
  availability.
- `tests/ui/test_yagi_dialog.py`, `tests/ui/test_feed_connection_dialog.py`,
  `tests/ui/test_family_optimization_dialog.py`,
  `tests/ui/test_main_window_optimization.py`, and
  `tests/ui/test_main_window_solver_policy.py`: gamma selector/fields,
  units/validation, EN/ES help/retranslation, feed detail, optimizer Apply
  Best, main-window gamma preservation, and solver-policy gates.
- `tests/ui/geometry/test_contract.py` and `tests/unit/reporting/`: canonical
  gamma scene/default view/summary, wire schedule/BOM, design summary,
  construction sheet, HTML/PDF/ZIP rows, and Spanish report output.
- `tests/unit/test_documentation_truth.py`, `tests/unit/test_changelog.py`,
  and `tests/unit/test_quality_gates.py`: documentation links, claim/status
  guards, changelog structure, and quality-gate metadata.

## Offscreen visual QA matrix

Executed 2026-12-18 with `QT_QPA_PLATFORM=offscreen`, `QT_FONT_DPI=96`, and
`QT_SCALE_FACTOR=1.25` and `1.50` in separate processes. Each process covered
**light/dark × English/Spanish** (8 combinations total):

| Scale | Device pixel ratio | Combinations | Surfaces per combination | Result |
|---|---:|---:|---|---|
| 125% | 1.25 | 4 | Yagi gamma editor, feed-connection detail, gamma family optimizer dialog, main-window gamma form/scene | 16/16 surface captures passed |
| 150% | 1.50 | 4 | same four surfaces | 16/16 surface captures passed |

Checks per combination:

- Palette matches light/dark (`is_dark_palette()`).
- Yagi dialog shows conditional gamma rod length, spacing, rod diameter, and
  series capacitance controls; evidence text is localized and mentions the
  Cebik comparator, B/C evidence, and no measured gamma reference.
- Feed-connection dialog shows the constructive gamma path and localized
  experimental MoMWire-only limitation; SVG renderer is valid.
- Family optimizer dialog lists all gamma variables (including farad-scale
  capacitance display in pF), localized context note, and MoMWire policy.
- Main window displays the gamma form and canonical geometry scene (gamma rod
  and managed series capacitor), with non-null window grab.
- All grabs were non-null valid images (32 screenshots across two scales,
  covering every dialog and main-window grab). Real desktop visual
  confirmation at 125%/150% remains optional release QA.

## Solver matrix

- `nec2c` default adapter: gamma model/spec is rejected before solving with
  the explicit `solver.full_wave_gamma_requires_momwire` error; no fallback,
  no auto-switch, and no solver invocation. Verified by unit policy tests and
  the real `nec2c` integration test.
- Real `nec2c`: all 246 solver-marked tests passed under
  `ANTENNADESK_REQUIRE_SOLVER=1`.
- Optional real MoMWire (`bs2`): the Cebik geometry optimization QA passed
  deterministically on the locally installed optional worker; non-gamma
  models and the equivalent L/Pi/T network remain the default `nec2c` path.
  The optional MoMWire QA test is skipped only when the worker is unavailable
  and is not part of the required solver-marked set.
- No numerical gamma reference is invented and no accuracy/level A claim is
  made; the recorded Cebik comparator is a published-model comparison only.

## Full gate (2026-12-18)

- `NEC2C=... ANTENNADESK_REQUIRE_SOLVER=1 uv run pytest -q --cov=antennadesk --cov-branch --cov-report=term`:
  **6,883 passed, 1 skipped** (the Windows-only console-hiding check).
- **246 solver-marked tests** collected and executed under the strict solver
  gate.
- **31/31 coverage floors passed**: total **89.89%**, domain **91.73%**,
  simulation **91.06%**, persistence **95.88%**, application **92.00%**,
  importers **93.17%**, reporting **94.76%**, UI **88.10%**, `main_window.py`
  **77.78%**, container **92.30%**.
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.

## Limitations and closure

- Connector plates, series-capacitor ESR, shorting-bar geometry, balun/common
  mode behavior, coax shield radiation, structural hardware, and a measured
  gamma reference remain unmodeled. `nec2c` remains the default solver and
  the equivalent matching network remains the product path.
- The gamma-match track is closed with evidence B/C; any future promotion of
  gamma to level A would require a traceable measurement and a new decision.
- No schema, container, default-solver, catalog-route, or numerical-reference
  change was made; no release or tag was created by GM6.
