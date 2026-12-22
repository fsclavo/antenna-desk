# Tool-dialog layout inventory (UX67)

- **Measured:** 2026-12-08
- **Guard:** `tests/ui/test_tool_dialog_layout.py`
- **Frame contract:** [ADR-0065](ADR/0065-tool-dialog-layout.md)

## Method

The registry constructs 43 tool and generator dialogs with their smallest
valid fixtures, shows them, and audits them at `1366×768` and
`1920×965` in English and Spanish. Framework dialogs use
`assert_tool_dialog_layout()`: the pinned footer must stay inside the dialog,
the body must own the scroll, and the outer scroll area must not need a
horizontal scrollbar. Compact dialogs use `assert_dialog_action_row()`: the
dialog must not grow past the target height, the action row must be visible
inside the dialog, and no `QScrollArea` may own the action row. Every migrated
`ToolDialogFrame` dialog is also checked with the large font in Spanish.

The registry also includes a negative case: a deliberately tall body without a
scroll area must fail the guard.

## Migrated to `ToolDialogFrame`

| Dialog | Initial size | Action row |
| --- | --- | --- |
| `ComparisonDialog` | 1080×840 | Close |
| `ParameterSweepDialog` | 1020×820 | Run, Cancel, progress, Apply Selected, Apply Best, Close |
| `RobustnessDialog` | 1020×820 | Run, Cancel, progress, Close |
| `TuningAssistantDialog` | 920×760 | Analyze, Cancel, Apply, Close |
| `GuidedExperimentsDialog` | 860×640 | Start, Close |
| `JournalDialog` | 1020×720 | New, Edit, Delete, Compare, OK, Cancel |
| `JournalEntryDialog` | 680×720 | OK, Cancel |
| `MeasurementComparisonDialog` | 980×720 | Close |
| `MeasurementSessionsDialog` | 980×680 | New, Edit, Delete, Edit measurement, Compare, OK, Cancel |
| `MatchingNetworkDialog` | 540×680 | OK, Cancel |
| `ConstructionDialog` | 820×720 | Save, Save PDF, Save Package, Close |

## Measured compact dialogs

These dialogs keep their existing action row; the guard proves they fit at both
reference sizes. Their generator dialogs keep the manual form-scroll pattern
from UX52–UX61.

| Dialog | Initial size | Action row |
| --- | --- | --- |
| `AntennaAdvisorDialog` | 1000×700 | Open, Cancel |
| `AntennaCatalogDialog` | 680×500 | OK, Cancel |
| `BalunLossDialog` | 520×420 | OK, Cancel |
| `BandAnalysisDialog` | 560×620 | OK, Cancel |
| `BomCostsDialog` | 860×560 | OK, Cancel |
| `ComponentCalculatorDialog` | 760×620 | Close, Use |
| `ConstructionRecordDialog` | 760×620 | OK, Cancel |
| `ConvergenceDialog` | 980×520 | Cancel, Export CSV, Close |
| `CustomAntennaDialog` | 980×620 | OK, Cancel |
| `DesignFromFrequencyDialog` | 760×680 | Estimate, Apply, Close |
| `DoubletDialog` | 620×760 | OK, Cancel |
| `FeedChainDialog` | 980×640 | Close |
| `FeedConnectionDialog` | 920×720 | Close |
| `FeedLineDialog` | 520×340 | OK, Cancel |
| `G5RVDialog` | 620×700 | OK, Cancel |
| `InstallationProfileDialog` | 760×560 | OK, Cancel |
| `JournalComparisonDialog` | 900×660 | Close |
| `LiveTuningDialog` | 640×620 | Apply, Close |
| `LoadsDialog` | 720×480 | OK, Cancel |
| `MaterialsReferenceDialog` | 980×640 | Close |
| `MeasurementDetailsDialog` | 540×430 | OK, Cancel |
| `MeasurementSessionDialog` | 560×520 | OK, Cancel |
| `PreferencesDialog` | 460×500 | OK, Cancel, Restore defaults |
| `PreflightDialog` | 900×640 | Go to, Close |
| `ReferenceLibraryDialog` | 980×680 | Simulate, Open, Close |
| `ScaleFrequencyDialog` | 520×280 | OK, Cancel |
| `SiteGroundDialog` | 560×470 | OK, Cancel |
| `TransmissionLinesDialog` | 900×560 | OK, Cancel |
| `TunerMatchDialog` | 900×520 | Close |
| `VnaMappingDialog` | 520×300 | OK, Cancel |
| `ZeppDialog` | 640×760 | OK, Cancel |
| `ZS6BKWDialog` | 620×700 | OK, Cancel |

## Exceptions and follow-ups

None. Every dialog in the registry is measured. The five generator dialogs
(`CustomAntennaDialog`, `DoubletDialog`, `G5RVDialog`, `ZeppDialog`,
`ZS6BKWDialog`) are included in the same measured registry but keep their
existing manual body scroll rather than `ToolDialogFrame`; they are not
optimizer/tool result surfaces. No solver, schema, report, or numerical change
is involved.

## UX68 closure

The dense registry and the UX68 matrix run in a bounded CI batch. The matrix
covers every supported optimizer family plus each published Hexbeam band at
1366×768 and 1920×965, English and Spanish, Medium and Large fonts, and
light/dark palettes. Offscreen scaling at 125% and 150% passes the registry and
matrix.
The QA record is
[`QA_PASS_2026-12-08_ux68.md`](archive/qa/QA_PASS_2026-12-08_ux68.md).
