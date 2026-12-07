# Project UI responsiveness benchmark

**Date:** 2026-12-07

**Status:** closed 2026-12-07; manual desktop QA passed
**Script:** [`scripts/benchmark_ui_responsiveness.py`](../scripts/benchmark_ui_responsiveness.py)

This note records the PIO8 check for the 2026-12-02 project-open freeze. It is
a development benchmark, not a CI timing assertion.

## Method

- Offscreen Qt (`QT_QPA_PLATFORM=offscreen`).
- Synthetic project with two designs. Each design carries one 100-pattern
  single run (1,000 far-field points, 8 MB raw text) and one 30-pattern band
  run (1,000 points, 2 MB raw text) in a shared batch.
- A 10 ms heartbeat timer records the largest GUI event-loop gap.
- Actions: open by path, switch to the heavy second design, undo, redo, save,
  and autosave.
- Peak RSS is not reported here; the script is intended for wall time and
  event-loop gaps. Reproduce with:

```bash
uv run python scripts/benchmark_ui_responsiveness.py
```

## Results

| Action | Seconds | Max event-loop gap |
|---|---:|---:|
| Open by path | 1.77 | 659 ms |
| Switch design | 1.77 | 686 ms |
| Undo (no op) | 0.00 | 0 ms |
| Redo (no op) | 0.00 | 0 ms |
| Save | 1.00 | 58 ms |
| Autosave | 0.01 | 5 ms |

The 10.6 s freeze is gone. Opening and switching no longer materialize unrelated
runs on the GUI thread: the read worker hydrates only the selected winner. The
remaining ~0.66 s gap is binding and rendering the selected synthetic run, not
opening or parsing the container. Save and autosave are off the GUI thread; the
save gap is the confirmation/bind boundary.

## Manual QA checklist

Passed on 2026-12-07 (owner report; see
[`QA_PASS_2026-12-07_pio8.md`](archive/qa/QA_PASS_2026-12-07_pio8.md)):

- [x] open the large project from Recent Projects and File → Open;
- [x] switch to a heavy design and back; undo/redo;
- [x] Save, Save As, Save Design Only, and compaction;
- [x] wait for autosave; close during a recovery write;
- [x] light/dark, EN/ES, and 125%/150% font scaling.

PIO7 is explicitly left optional: no explicit import was measured above the
250 ms threshold, and bundle/import formats stay unchanged.
