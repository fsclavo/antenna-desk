# ADR-0065 — Tool-dialog screen-fit contract

- **Status:** Accepted
- **Date:** 2026-12-08
- **Deciders:** Fernando Sclavo, development
- **Phase:** UX63 (optimizer and tool-dialog layout track)
- **Related:** [ADR-0056](0056-antenna-dialog-layout.md),
  [ADR-0064](0064-parallel-solver-runs.md),
  [`AUTONOMOUS_BACKLOG.md`](../AUTONOMOUS_BACKLOG.md) §UX63

## Context

A 2026-12-08 Windows report showed the family optimizer's action bar behind the
taskbar after a populated run. The dialog's layout minimum grew from 809 px
empty to 931 px after a run with long Spanish recommendations; the requested
820 px was clamped upward by Qt, so the footer moved below the available
screen. The same single-`QVBoxLayout` pattern exists in several optimizer and
tool dialogs.

`FormDialogFrame` already provides a scroll/action split for antenna generator
dialogs, but optimizer/tool dialogs have custom action rows, progress, result
tables, and soon tabs. They need a separate frame rather than family-specific
layout code.

## Decision

### 1. `ToolDialogFrame`

Introduce `antennadesk.ui.widgets.tool_dialog.ToolDialogFrame`:

- a scrollable body widget (`content_layout`), with vertical scrolling when
  results grow and no requirement for horizontal scrolling;
- a pinned footer (`footer_layout`) outside the scroll area, containing the
  progress row and the action buttons;
- `content_changed()` after result population, failure, and thread teardown;
- `ensure_on_screen()` clamps size and position to the available screen with a
  small margin;
- a deterministic available-geometry override for offscreen tests;
- `showEvent` applies the clamp before the user sees the dialog.

`FormDialogFrame` remains the generator-dialog scaffold. It is not generalized
to own tool-specific actions, tabs, or result tables.

### 2. Family optimizer first consumer

`FamilyOptimizationDialog` uses the frame, keeps Run/Cancel/Export/Apply/Close
in the pinned footer, and bounds the variable, evaluation, and Pareto tables
(minimum 120 px, maximum 180 px) with internal scrolling. Tabs and the
consolidated result table are UX64/UX65, not this ADR's first slice.

### 3. Guarantee

The footer is reachable before and after a populated result at 1100×820,
1100×965, and 1366×768 in English and Spanish. The body absorbs height; the
footer never scrolls. The dialog must not grow below the available screen
because of result text.

### 4. Rejected alternatives

- **Force a larger minimum window.** It reproduces the bug on smaller screens
  and ignores the taskbar.
- **Put the footer inside the existing body scroll.** The action bar can still
  be scrolled away, which is the failure being fixed.
- **Family-specific height calculations.** They duplicate layout logic and do
  not cover the other tool dialogs.
- **Rely on `scaled_dialog_size()` alone.** It caps the request but cannot
  override Qt's content-driven minimum; the scroll area is required.

## Consequences

- The family optimizer hotfix is independently shippable before the tab
  redesign.
- The frame is reusable by the remaining optimizer and analysis dialogs.
- Result text and tables no longer drive the window below the screen.
- No solver, domain, schema, container, report, or numerical-reference change.

## Amendment 2026-12-08 — UX66 optimizer migrations

`ElementOptimizationDialog`, `OptimizationDialog`, and `SynthesisDialog` now
subclass `ToolDialogFrame` with the same scrollable body and pinned footer. The
frame API did not change. Optional result columns hide when no candidate reports
them, and the element optimizer shows its integrated Pareto column only for
multi-objective runs. Layout tests populate results and cover 1100×965,
1366×768, and 1920×965 in English and Spanish.

## Amendment 2026-12-08 — UX67 registry

The remaining tool dialogs were measured through
`tests/ui/test_tool_dialog_layout.py`. The registry covers 43 dialogs, including
the five generator dialogs that keep their manual form scroll. Eleven high-risk
surfaces now use `ToolDialogFrame`; every other dialog passes the action-row,
minimum-height, and no-nested-scroll guard at 1366×768 and 1920×965 in English
and Spanish. The measured inventory is in
[`TOOL_DIALOG_LAYOUT.md`](../TOOL_DIALOG_LAYOUT.md).

## Closure 2026-12-08 — UX68

The layout track is closed. The 43-dialog registry, the 29-family plus Hexbeam
matrix, the dark/large-font tool-dialog pass, and the 125%/150% offscreen
scaling runs are green. The dense files run in the bounded CI batch. The
evidence is recorded in
[`QA_PASS_2026-12-08_ux68.md`](../archive/qa/QA_PASS_2026-12-08_ux68.md). No
solver, domain, schema, container, report, or numerical-reference change was
introduced by the layout track.
