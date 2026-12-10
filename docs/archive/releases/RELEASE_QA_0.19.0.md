# AntennaDesk 0.19.0 release QA

- **Version:** `0.19.0`
- **Date prepared:** 2026-12-09
- **Date published:** 2026-12-10 (expected)
- **Tag:** `v0.19.0`
- **Release:** TBD
- **Workflow:** TBD
- **Status:** prepared 2026-12-09
- **Schema:** 78
- **Container:** 2
- **Previous release:** `0.18.0` (2026-12-09)

## Scope

- **PF3 pattern-level lazy loading:** container version 2 / schema 78 stores
  far-field patterns in immutable per-run entries with a manifest index and
  `pattern_count`; container version 1 remains readable and is rewritten as
  version 2 on save. Initial project/design reads hydrate a pattern-free
  single-run summary; the Pattern/3D surface loads patterns in a worker; reports
  and pattern-bearing exports hydrate them before use. The benchmark records
  0.04 s / 56.5 MB summary selection versus 5.83 s / 593.3 MB for the full run,
  and 4.22 s / 401.1 MB for the first run's five patterns.
- **UX73 Linux desktop identity:** `QGuiApplication.setDesktopFileName`
  (`antennadesk`) runs before the first window; the AppImage carries the root
  desktop entry, SVG, 256×256 PNG, and `.DirIcon`; the Debian package keeps the
  same entry and icon paths. The Wayland/X11/AppImage manual matrix passed.
- **Project-format note:** this is a schema/container bump. Version 1 projects
  open and are rewritten as version 2 on save; there is no version 1 writer.
- No solver, numerical-reference, default-solver, report-format, or settings
  path change. `nec2c` remains the default and MoMWire remains experimental.

## Validation

- Full suite: **5,454 passed, 1 skipped** (the Windows-only console-hiding
  check).
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- Main CI run
  [`48455252335`](https://github.com/fsclavo/antenna-desk/actions/runs/48455252335)
  is green.
- `desktop-file-validate packaging/antennadesk.desktop` — pass.
- The rebuilt AppImage was extracted and contains the desktop entry, SVG,
  PNG, `.DirIcon`, and the 256×256 hicolor icon.

## Limitations

- Container version 1 is read-only; saving converts the project to version 2.
- PF3 does not add per-point lazy loading inside one pattern or automatic
  pattern pruning; `PRUNED` is reserved.
- QA3 has no enforced mutation threshold yet; it needs three consecutive stable
  weekly runs.
- No new numerical reference or accuracy claim is included.

## Local pre-tag packaging

- [x] `antennadesk-0.19.0-py3-none-any.whl`
  (`10ff1d6b361425cc00cb4c9cd3d1090433d61a4feb7abc715fb3af08c0d8aa75`);
  clean-venv import reports `0.19.0`.
- [x] `antennadesk-0.19.0.tar.gz`
  (`dc64a34de6955dd68c2f58fc6d8d08c3e219e29fd17f03c59e7f9a215f012a40`).
- [x] `AntennaDesk-0.19.0-x86_64.AppImage`
  (`1e068bfc14e8e3053d370f602ab081fae6639eb8edab1414ee1e0d9ee0a77d81`);
  `--version` reports `0.19.0`; bundled `nec2c` and MoMWire resolve; worker
  reports `MoMWire 0.102.0 accelerator: avx2`; the extracted AppDir contains
  the root desktop entry, SVG, PNG, `.DirIcon`, and 256×256 hicolor icon.
- [x] `antennadesk_0.19.0_amd64.deb`
  (`f5b5517e265239f0666341d8943f8898ba4a1b92198ea66b181e6687266a4aa6`);
  extracted launcher reports `0.19.0`; the desktop entry, SVG, and 256×256 PNG
  are installed; both bundled binaries resolve and the worker reports avx2.
- [ ] Windows installer and portable zip: the tag workflow builds them and runs
  the frozen and installed smoke tests.

The locally built artifacts are pre-tag checks; the tag workflow rebuilds the
native packages and its checksums are authoritative.

## Publication verification (2026-12-09)

TBD.

## Tag CI (2026-12-09)

TBD.
