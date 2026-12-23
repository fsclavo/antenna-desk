# UI help style guide

Help text explains what a control means when the short label is not enough. It
is not a second user guide.

- Write one or two plain-text sentences, normally 80–180 characters.
- Prioritize model semantics, units, assumptions, and values the user cannot
  infer from the label. Say when a value is a starting point rather than a
  verified measurement.
- Do not use formulas, tables, marketing claims, performance promises, or
  numerical references that are not already documented elsewhere.
- Do not repeat the label. Prefer “Height above the selected ground model; it is
  installation context.” over “This field sets the height.”
- Put shared field help under `help.<key>`, for example
  `help.field.frequency`.
- Put a family-specific override under `help.<family>.<key>`, for example
  `help.wire_dipole.field.height`.
- Prefer the canonical key in new calls. `help_text()` and `apply_help()` accept
  either the canonical key (`field.height`) or one leading `help.`
  (`help.field.height`); the full spelling resolves the same text and is kept
  for compatibility.
- Keep the existing `<key>_hint` text as the final fallback. Do not rename an
  existing hint just to add a tooltip.
- Keep English and Spanish in sync. A missing translation omits the tooltip;
  never show the raw help key.
- Apply help to both the label and its paired control when the form provides a
  control. Label help must remain available when the control is disabled.
- Forms call `FormLabels.bind_form()` after assembling a `QFormLayout`.
  Dialogs that create their labels inline can call `apply_row_help()` after
  each row instead of renaming their labels. Nested `QFormLayout`s (for
  example loading-coil or top-hat groups) must also be passed to `bind_form()`
  or have the control passed to `FormLabels.label()`; otherwise the label has
  help and the control does not.
- When a combo changes meaning per item (pattern metric, optimization
  objective), update both the combo and its label from the selected item's help
  key in the change handler and again in `retranslate()`.
- If a widget needs a longer custom hint instead of a `help.*` key, set it with
  `set_help_text()` so the tooltip, What's This text, and accessible
  description stay identical.

## Accessibility

- Apply help through `apply_help()`, `apply_row_help()`, or `set_help_text()`;
  all set the tooltip, the What's This text, and the accessible description.
- Add accessible descriptions to result tables, chart controls, tabs, status
  indicators, and secondary actions, not just to field labels.
- **Help → What's This?** (Shift+F1) is the keyboard-accessible path to the same
  text. A tooltip must never be the only way to read an explanation.
- Keep help text under 240 characters; the bilingual coverage manifest enforces
  this limit and rejects raw keys.
- `tests/ui/test_help_coverage.py` discovers the form widget modules and
  checks every named `QFormLayout` row in the generator forms and the simple
  dialogs, both languages, and that a disabled control keeps its help. Add new
  rows to that guard when a form or dialog is added. The shared
  `assert_app_buttons_have_help()` guard checks app-created buttons across the
  forms, tool dialogs, and Results view.
