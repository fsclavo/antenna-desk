# AntennaDesk 0.20.0 release QA

- **Version:** `0.20.0`
- **Date prepared:** 2026-12-10
- **Tag:** `v0.20.0`
- **Release:** <https://github.com/fsclavo/antenna-desk/releases/tag/v0.20.0>
- **Workflow:** <https://github.com/fsclavo/antenna-desk/actions/runs/48599444803>
- **Status:** published 2026-12-10
- **Schema:** 78
- **Container:** 2
- **Previous release:** `0.19.0` (2026-12-10)

## Scope

- **Smith chart zoom and navigation (UX69–UX72):** cursor-anchored 1×–16×
  wheel zoom, left-drag pan, double-click/keyboard/button reset, a **Reset
  view** action, zoom-aware minor grid values at 2×/4×/8×, label culling,
  contiguous visible-run segmentation, clipped rendering, and current-view
  PNG/SVG export on a centered 1200×900 canvas.
- **Viewport:** the Smith viewport fills the section width while the unit
  circle stays circular, inscribed, and centered. Inactive feed-line/matching
  preview rows collapse and the previews sit side by side. The legend/summary
  use the side margins.
- **Locus continuity:** visible points are split into contiguous runs at the
  viewport boundary, so an off-screen excursion is not rendered as a false
  chord. Hover and CSV keep the full series.
- **Manual QA:** light/dark, EN/ES, 125%/150%, 1100×820/1366×768/1920×1080,
  wheel/touchpad, pan clamps, reset, hover, previews, and export passed. The
  16× ceiling and 2×/4×/8× minor-grid policy are recorded in the QA record.
- No solver, numerical-reference, schema, container, report-format, settings,
  or default-solver change. `nec2c` remains the default and MoMWire remains
  experimental.

## Validation

- Full suite: **5,467 passed, 1 skipped** (the Windows-only console-hiding
  check).
- `uv run ruff check .` — pass.
- `uv run ruff format --check .` — pass.
- `uv run mypy` — pass.
- `uv run mypy --config-file mypy_ui.ini` — pass.
- Latest main CI before release prep: `48584830146` (green for `b40cfd8`).
- UI tests cover projection, pointer anchoring, clamping, pan, reset,
  preserved view, hover, full-width viewport, clipping, export, grid helpers,
  visible runs, inactive-preview collapse, and help.

## Limitations

- The circle cannot fill the full rectangle at 1× without distortion; the
  viewport is full width but the circular chart is inscribed in the available
  height.
- The zoom ceiling is 16×; 32× remains disabled until the grid remains readable.
- Zoom is view-only and is not stored in the project.
- No new numerical reference or accuracy claim is included.

## Local pre-tag packaging

- [x] `antennadesk-0.20.0-py3-none-any.whl`
  (`86502dfd65c089b60aa6a6d4e8a70fc35a03fd995a5636d815cbbe504c399109`);
  clean-venv import reports `0.20.0`.
- [x] `antennadesk-0.20.0.tar.gz`
  (`8842ceba8c8c301bac4e64929ffd4a3d71c8729e4c3c28ed784690d63c298cf0`).
- [x] `AntennaDesk-0.20.0-x86_64.AppImage`
  (`c75270fd4ae45969577b102256f13b16b199cf7cba8fea7fe21192bff7dbda5f`);
  `--version` reports `0.20.0`; bundled `nec2c` and MoMWire resolve; worker
  reports `MoMWire 0.102.0 accelerator: avx2`; the extracted AppDir contains
  the root desktop entry, SVG, PNG, and `.DirIcon`.
- [x] `antennadesk_0.20.0_amd64.deb`
  (`8c2126e78ebcabaa6648fb6bf21fe5389840589d9390a25f231ca2276ceee596`);
  extracted launcher reports `0.20.0`; the desktop entry, SVG, and 256×256 PNG
  are installed; both bundled binaries resolve and the worker reports avx2.
- [ ] Windows installer and portable zip: the tag workflow builds them and runs
  the frozen and installed smoke tests.

The locally built artifacts are pre-tag checks; the tag workflow rebuilds the
native packages and its checksums are authoritative.

## Publication verification (2026-12-10)

The release workflow built all packages; its final GitHub release-creation step
hit a transient GitHub API HTTP 500, so the already-built artifacts were
uploaded to `v0.20.0` manually. The published checksums below are
authoritative.

| Asset | SHA-256 |
|---|---|
| `antennadesk-0.20.0-py3-none-any.whl` | `86502dfd65c089b60aa6a6d4e8a70fc35a03fd995a5636d815cbbe504c399109` |
| `antennadesk-0.20.0.tar.gz` | `d70453beaa7a03efebf94c4b2d61f14e0f4689187a3a54e66965b48813264eec` |
| `AntennaDesk-0.20.0-x86_64.AppImage` | `03d72e55c609f0e2a071afdff180c3d0960f0b213657ec0975b8967bf7270de8` |
| `antennadesk_0.20.0_amd64.deb` | `089b899393ec4a3718f878439a24ec2c21789d3ee479d517a713bb71494727c3` |
| `AntennaDesk-0.20.0-windows-x86_64.zip` | `2fedb1b27f21d8aab53739adf65106626d660d53c62191f8b5c2a66257578e95` |
| `AntennaDesk-0.20.0-windows-x86_64-setup.exe` | `e3951d487dec538dc6f6eba06611fd0b49c09181aef3eb8c13b3e7fed686a0fe` |

- [x] Tag `v0.20.0` and run the release workflow.
- [x] Verify all six checksums and the GitHub release asset count.
- [x] The published wheel installs in a clean venv and imports as `0.20.0`.
- [x] Published AppImage and extracted Debian launcher report `0.20.0`; the
  Debian worker reports `MoMWire 0.102.0 accelerator: avx2`.
- [x] The tag workflow ran the frozen and installed Windows smoke tests.

## Tag CI (2026-12-10)

The tag CI run
[`48599444030`](https://github.com/fsclavo/antenna-desk/actions/runs/48599444030)
and the main CI run
[`48596905792`](https://github.com/fsclavo/antenna-desk/actions/runs/48596905792)
are green. The release workflow
[`48599444803`](https://github.com/fsclavo/antenna-desk/actions/runs/48599444803)
built the wheel/sdist, Linux packages, and Windows bundle; after the API 500 on
release creation, the built assets were uploaded manually and all six checksums
verified.
