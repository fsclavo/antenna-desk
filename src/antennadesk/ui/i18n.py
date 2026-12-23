# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Small English/Spanish translation layer for the Phase 3 UI."""

from __future__ import annotations

from .evidence_i18n import EVIDENCE_SPANISH
from .i18n_tables.analysis import TRANSLATIONS as ANALYSIS_TRANSLATIONS
from .i18n_tables.core import TRANSLATIONS as CORE_TRANSLATIONS
from .i18n_tables.design import TRANSLATIONS as DESIGN_TRANSLATIONS
from .i18n_tables.diagnostics import TRANSLATIONS as DIAGNOSTICS_TRANSLATIONS
from .i18n_tables.families import TRANSLATIONS as FAMILIES_TRANSLATIONS
from .i18n_tables.help_families import TRANSLATIONS as HELP_FAMILIES_TRANSLATIONS
from .i18n_tables.help_ui import TRANSLATIONS as HELP_UI_TRANSLATIONS
from .i18n_tables.help_workflows import TRANSLATIONS as HELP_WORKFLOWS_TRANSLATIONS
from .i18n_tables.optimization import TRANSLATIONS as OPTIMIZATION_TRANSLATIONS
from .language import Language
from .report_i18n import REPORT_SPANISH

_TRANSLATIONS: dict[str, dict[Language, str]] = {
    **CORE_TRANSLATIONS,
    **DESIGN_TRANSLATIONS,
    **ANALYSIS_TRANSLATIONS,
    **OPTIMIZATION_TRANSLATIONS,
    **DIAGNOSTICS_TRANSLATIONS,
    **FAMILIES_TRANSLATIONS,
    **HELP_FAMILIES_TRANSLATIONS,
    **HELP_UI_TRANSLATIONS,
    **HELP_WORKFLOWS_TRANSLATIONS,
}


class Translator:
    def __init__(self, language: Language = Language.ENGLISH) -> None:
        self._language = language

    @property
    def language(self) -> Language:
        return self._language

    def set_language(self, language: Language) -> None:
        self._language = language

    def t(self, key: str, **values: object) -> str:
        template = _TRANSLATIONS.get(key, {}).get(self._language)
        if template is None:
            return key
        return template.format(**values)

    def t_plural(self, key: str, count: int, **values: object) -> str:
        """Translate a count-bearing string with singular/plural variants.

        The catalog stores ``<key>.one`` for exactly one item and
        ``<key>.other`` for zero or many. A missing variant falls back to the
        unsuffixed key so an older catalog entry never becomes a raw key.
        """

        suffix = "one" if count == 1 else "other"
        lookup = f"{key}.{suffix}"
        template = _TRANSLATIONS.get(lookup, {}).get(self._language)
        if template is None:
            template = _TRANSLATIONS.get(key, {}).get(self._language)
        if template is None:
            return key
        return template.format(count=count, **values)

    def optional(self, key: str) -> str | None:
        """Return the translated text for ``key``, or ``None`` when absent.

        Unlike :meth:`t`, this never returns the raw key. It is used by
        optional UI help, where a missing translation must leave the widget
        without a tooltip instead of showing an internal identifier.
        """

        return _TRANSLATIONS.get(key, {}).get(self._language)

    def report(self, text: str, /, **values: object) -> str:
        """Translate an English report label, template, or value.

        Reporting modules stay Qt-free and English-first.  They call this
        callback only when the UI asks for another language.  Unknown strings
        fall back to the English source, and named placeholders are formatted
        after translation so each language can reorder them.
        """

        if self._language is Language.SPANISH and text.startswith("diagnostic."):
            diagnostic = _TRANSLATIONS.get(text, {}).get(self._language)
            if diagnostic is not None:
                return diagnostic.format(**values) if values else diagnostic
        if self._language is Language.SPANISH and text.startswith("evidence."):
            parts = text.split(".", 2)
            if len(parts) == 3:
                translated = EVIDENCE_SPANISH.get(parts[1], {}).get(parts[2])
                if translated is not None:
                    return translated.format(**values) if values else translated
        template = text if self._language is Language.ENGLISH else REPORT_SPANISH.get(text, text)
        return template.format(**values) if values else template
