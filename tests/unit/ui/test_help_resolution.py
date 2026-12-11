# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Pure help-resolution rules for the UX80 guard."""

from __future__ import annotations

from antennadesk.ui.help import help_text
from antennadesk.ui.i18n import Language, Translator


def test_full_and_canonical_help_keys_resolve_identically() -> None:
    translator = Translator(Language.ENGLISH)

    assert help_text(translator, "help.field.height") == help_text(
        translator,
        "field.height",
    )
    assert help_text(translator, "help.field.height", family="wire_dipole") == help_text(
        translator,
        "field.height",
        family="wire_dipole",
    )


def test_explicit_key_precedence_survives_full_key_normalization() -> None:
    translator = Translator(Language.ENGLISH)

    explicit = help_text(
        translator,
        "help.field.height",
        explicit_key="help.wire_dipole.field.height",
    )

    assert explicit == help_text(translator, "field.height", family="wire_dipole")
    assert "horizontal wire" in (explicit or "")


def test_missing_full_key_and_hint_fallback() -> None:
    translator = Translator(Language.ENGLISH)

    assert help_text(translator, "help.field.unknown") is None
    assert "polarization" in (help_text(translator, "help.yagi.polarization") or "").lower()
