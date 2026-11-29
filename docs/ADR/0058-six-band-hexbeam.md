# ADR-0058 — Optional 6 m HexBeam band

- **Status:** accepted and implemented 2026-11-28
- **Date:** 2026-11-28
- **Related:** ADR-0045, `docs/AUTONOMOUS_BACKLOG.md` §C7h,
  [`../VALIDATION_PLAN.md`](../VALIDATION_PLAN.md), [`../EVIDENCE_AUDIT.md`](../EVIDENCE_AUDIT.md)

## Context

The HexBeam supports one to five nested driver/reflector pairs from the
published G3TXQ 20/17/15/12/10 m table. C7h proposed an optional sixth 6 m row,
but the repository had no stored 6 m dimensions or vertical placement, and
inventing either would violate the evidence policy.

Two independent published construction sources resolve the missing row:

- K4KIO's G3TXQ Broadband Hexbeam guide, bare-wire table:
  - 6 m driver half: **58.5 in**;
  - 6 m reflector total: **112.5 in**;
  - 6 m tip spacer: **6.5 in**.
- K4KIO's center-post diagram places the 6 m terminal **4 in below** the 10 m
  terminal (10 m at 8 in, 6 m at 4 in above the base).
- The 4S7AB 6 m portable build of the same K4KIO PVC-insulated row reports a
  **53.000 MHz** design and 57.3/110.25/6.5 in. That establishes the tuning
  frequency for the published row; the K4KIO table itself does not print a
  frequency.

The application's existing presets use the bare-wire rows, so the 6 m preset
uses the K4KIO bare-wire lengths. The 53.0 MHz frequency is shared by the
insulated and bare rows (the bare-wire table is the same design with a
different wire/insulation correction).

## Decision

Add the 6 m row as an optional sixth band:

- preset: `("6m", 53.0 MHz, 58.5 in driver half, 112.5 in reflector total,
  6.5 in tip gap, -4 in offset relative to 10 m)`;
- keep the G3TXQ five-band set as the default; 6 m is opt-in;
- allow up to six bands in `HexbeamParameters` and the editor;
- normalize vertical offsets so the lowest selected band sits on `height_m`;
  a six-band stack therefore raises the five-band rows by 4 in relative to a
  five-band design;
- bump the project schema to **74** so a six-band project is not silently
  accepted by an older build. The payload shape is unchanged; the 73 → 74
  migration is additive and leaves five-band projects unchanged;
- add the 6 m checkbox, label/help in English and Spanish, editor row,
  optimizer band selector, per-band reports, and construction-sheet rows;
- keep the frame-fit validation: the 6 m row is checked against its own nested
  effective radius.

Evidence is **B** for the published starting dimensions. There is no
performance claim: gain, SWR, F/B, inter-band coupling, the coax harness,
spreader sag, balun, and frame hardware remain unmodeled or unvalidated.

## Alternatives considered

- **Scale the 20 m row to 50.15 MHz.** It produces about 61.7 in for the driver
  half, not the published 58.5 in row. Rejected because the published 6 m row
  is not a linear 20 m scale.
- **Use the CyberDevSpace 6 m calculator value (50.15 MHz).** That calculator
  explicitly scales the 20 m reference; it does not publish the K4KIO 6 m row.
  Rejected.
- **Place 6 m on the 10 m plane.** The K4KIO construction diagram places it
  4 in below 10 m. Rejected.
- **Add data without a schema bump.** A six-band project saved at schema 73
  would fail in an older build at domain validation. Rejected; schema 74 makes
  the incompatibility explicit.
- **Include 6 m by default.** It changes every existing default stack and
  scene. Rejected; the published five-band default is preserved.

## Consequences

Positive:

- A user can build a six-band 20–6 m HexBeam from a published row.
- Five-band projects, scenes, reports, and defaults are unchanged.
- The 6 m source and construction placement are traceable.

Costs and limitations:

- Schema 74 is a breaking schema for older builds, as intended.
- The 6 m row joins a crowded stack; the K4KIO/G3TXQ sources warn about
  10 m/6 m spacing and inter-band interaction. The model keeps the published
  placement but does not validate the interaction.
- No performance, impedance, or harness claim is added.

## Implementation status

Implemented 2026-11-28:

- domain preset and six-band limit in `domain/antennas/hexbeam.py`;
- schema 74 with the additive 73 → 74 path;
- editor checkbox, table row, EN/ES help, active-band selector, optimizer
  descriptor route, design summary, and construction sheet;
- tests cover the published row, vertical normalization, frame fit, 60-wire
  model, six-band schema round-trip, UI selection, optimizer, reports, and the
  73 → 74 migration.
