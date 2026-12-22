# Optional MoMWire solver adapter (MW6)

**Date:** 2026-12-07

**Status:** delivered on Linux x86_64 and Windows (0.16.2); parallel pool implemented 2026-12-08
**ADR:** [`ADR-0063`](ADR/0063-solver-strategy-and-evidence.md), MW4 and MW3
amendments

MoMWire is an **optional, experimental** solver. `nec2c` remains the default;
the application never falls back silently and never mixes solvers inside one
run, comparison, or optimization. Evidence remains **B** and MW3 is waived, so
there is no "high accuracy" or "validated" claim.

## Enabling the adapter

```bash
uv sync --extra solvers   # Python 3.12+
```

The optional extra is installed on **Python 3.12+**; MoMWire 0.100.0 and
0.102.0 currently fail to import on Python 3.11. A 3.11 application can still
use an external 3.12 worker by setting `ANTENNADESK_MOMWIRE` to that
environment's `momwire-nec2c-bs2`.

Then open **Edit → Preferences → Solver** and choose **MoMWire
(experimental)**. The option is disabled when the optional console script is
not installed. The application-level value is stored in QSettings
(`ui/solver`), not in the project or per antenna.

For development, `ANTENNADESK_MOMWIRE` may point at the
`momwire-nec2c-bs2` executable. The normal locator also checks next to the
Python executable, a `solvers/` subdirectory, the Windows `Scripts/`
directory, and `PATH`.

## Architecture

- The adapter implements the existing `AntennaSolver` port.
- It reuses `write_nec2_input`, `parse_nec2_output`, and
  `normalize_nec2_result`; the numerical path is the same as MW2.
- The basis is fixed to **`bs2`**. There is no basis selector in this slice.
- A bounded pool of resident `momwire-nec2c-bs2` processes is started lazily
  and kept warm. The current size defaults to one and supports up to eight;
  the application scheduler sizes it per optimization or band batch. Decks
  are framed with `NX`; the adapter never imports the optional `momwire`
  package.
- When the pool has more than one worker, each worker starts with
  `MOMWIRE_THREADS=1`, `OMP_NUM_THREADS=1`, and `OPENBLAS_NUM_THREADS=1` so
  independent runs do not oversubscribe the CPU. A single worker keeps the
  deck-sized thread rule.
- A timeout or cancellation kills the worker and discards the partial frame;
  the next run starts a fresh worker. A worker crash is contained and visible.
- Capability gating reuses `validate_segmentation` and
  `validate_nec2_assumptions` per model/spec. Unsupported or invalid models
  return an error diagnostic before a worker is launched.
- The full MW2 matrix was run through the adapter: dipole, thick-wire `EK`,
  folded dipole, NBS Yagi, Moxon, loop, log-periodic, trap dipole, finite
  ground, stacked ideal/network, `LD`/`TL`, and the Cebik gamma case.

## Metadata and schema 77

`SolverMetadata` now records:

- `name` and `version`;
- `executable`;
- `basis` (`bs2` for MoMWire);
- `engine` (for example `momwire-nec2c-bs2 [sb]`);
- `experimental`.

Schema **77** adds the optional `basis`, `engine`, and `experimental` fields to
the persisted solver payload. A schema 76 container loads unchanged because
the fields default; saving rewrites it as 77. Reports, comparison views, the
status bar, and NEC deck comments use the display/export identity, for example
`MoMWire (experimental) 0.102.0 · bs2 · momwire-nec2c-bs2 [sb]`.

## Tests

- `tests/unit/simulation/test_momwire_solver.py`: fake resident worker,
  version/metadata, normalization, timeout, cancellation, restart,
  concurrency, below-ground refusal, missing executable, fixed basis, and
  closed solver.
- `tests/unit/domain/test_solver_metadata.py`: display and export identity.
- `tests/unit/persistence/test_solver_metadata_persistence.py`: schema fields
  and older-payload defaults.
- `tests/ui/test_preferences.py`: application-level solver preference,
  MoMWire-disabled state, and live solver switching.
- `tests/ui/test_solver_locator.py`: optional executable locator.
- The full project gate covers the rest of the UI, reports, and persistence.

## Desktop bundle

The frozen onedir bundle includes a second `momwire-nec2c-bs2` executable next
to `AntennaDesk`, built from the same spec and sharing `_internal`. The
application finds it with `find_momwire()`; `antennadesk --check-momwire`
prints the resolved path for QA. The Linux and Windows bundles are verified:
0.16.0 smoke-tested the Windows bundle and installer, and 0.16.2 fixed the
Windows accelerator loading and was confirmed by the owner to show no console
window. A manual visual desktop check remains optional. See
[`MOMWIRE_BUNDLE.md`](MOMWIRE_BUNDLE.md).

## Windows

The worker launch uses the shared `creation_flags()` helper, which returns
`CREATE_NO_WINDOW` on Windows. The 0.16.2 Windows bundle loads the accelerator
and the user confirmed that no console window appears; the adapter stays
experimental.

## Limitations

- The pool supports independent optimizer candidates/bands. A feed-network
  wrapper still serializes its own reconstruction branch; delegated runs can
  overlap.
- No basis selector; `bs2` is the only supported basis.
- The direct solver API was rejected for MW6 (private and impedance-only).
- MW3 is waived, so no measured accuracy claim is possible. Promotion to a
  validated/high-fidelity mode remains unavailable until a traceable
  measurement reopens MW3.
