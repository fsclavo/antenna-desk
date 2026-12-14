# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Pluralization, identical-entry allowlist, and Spanish style guards."""

from __future__ import annotations

import re

import pytest
from i18n_allowlist import SAME_TRANSLATION_ALLOWLIST

from antennadesk.ui.i18n import _TRANSLATIONS, Language, Translator
from antennadesk.ui.report_i18n import REPORT_SPANISH
from antennadesk.ui.validation_i18n import EXACT_SPANISH

PLURAL_KEYS = (
    "custom.summary",
    "geometry.3d_summary",
    "geometry.plan_summary_multi",
    "geometry.multi_wire_elevation",
    "geometry.wires",
    "construction.conductor_row",
)


@pytest.mark.parametrize("language", list(Language))
def test_plural_api_returns_singular_for_one_and_plural_for_zero_and_many(
    language: Language,
) -> None:
    translator = Translator(language)
    singular = translator.t_plural(
        "geometry.3d_summary",
        1,
        type="Dipole",
        height="10 m",
    )
    zero = translator.t_plural(
        "geometry.3d_summary",
        0,
        type="Dipole",
        height="10 m",
    )
    many = translator.t_plural(
        "geometry.3d_summary",
        2,
        type="Dipole",
        height="10 m",
    )

    assert "1 wire" in singular if language is Language.ENGLISH else "1 hilo" in singular
    assert "1 wires" not in singular
    assert "1 hilos" not in singular
    assert "0 wires" in zero if language is Language.ENGLISH else "0 hilos" in zero
    assert "2 wires" in many if language is Language.ENGLISH else "2 hilos" in many


@pytest.mark.parametrize(
    ("language", "singular", "plural"),
    [
        (Language.ENGLISH, "wire", "wires"),
        (Language.SPANISH, "hilo", "hilos"),
    ],
)
def test_wire_noun_pluralization(
    language: Language,
    singular: str,
    plural: str,
) -> None:
    translator = Translator(language)

    assert translator.t_plural("geometry.wires", 1) == singular
    assert translator.t_plural("geometry.wires", 0) == plural
    assert translator.t_plural("geometry.wires", 2) == plural


def test_custom_summary_singular_and_plural_in_both_languages() -> None:
    english = Translator(Language.ENGLISH)
    spanish = Translator(Language.SPANISH)

    assert english.t_plural("custom.summary", 1, length="10 m") == ("1 wire · 10 m total conductor")
    assert english.t_plural("custom.summary", 2, length="10 m") == (
        "2 wires · 10 m total conductor"
    )
    assert spanish.t_plural("custom.summary", 1, length="10 m") == (
        "1 hilo · 10 m de conductor total"
    )
    assert spanish.t_plural("custom.summary", 2, length="10 m") == (
        "2 hilos · 10 m de conductor total"
    )


def test_every_plural_key_has_one_and_other_entries() -> None:
    for key in PLURAL_KEYS:
        assert f"{key}.one" in _TRANSLATIONS, key
        assert f"{key}.other" in _TRANSLATIONS, key


def test_identical_english_spanish_entries_are_allowlisted() -> None:
    unexpected = sorted(
        {
            translations[Language.ENGLISH]
            for key, translations in _TRANSLATIONS.items()
            if translations.get(Language.ENGLISH) == translations.get(Language.SPANISH)
            and translations.get(Language.ENGLISH) not in SAME_TRANSLATION_ALLOWLIST
        }
    )

    assert not unexpected, unexpected


ENGLISH_FRAGMENTS = re.compile(
    r"\b(must|the|from|with|wire|wires|feed|source|ground|missing|shorter|"
    r"longer|greater|between|which|cannot)\b",
    re.IGNORECASE,
)


def test_changed_spanish_strings_do_not_contain_english_domain_fragments() -> None:
    changed_keys = (
        "custom.summary.one",
        "custom.summary.other",
        "geometry.3d_summary.one",
        "geometry.3d_summary.other",
        "geometry.plan_summary_multi.one",
        "geometry.plan_summary_multi.other",
        "geometry.multi_wire_elevation.one",
        "geometry.multi_wire_elevation.other",
        "geometry.wires.one",
        "geometry.wires.other",
        "construction.conductor_row.one",
        "construction.conductor_row.other",
        "error.validation_field",
        "error.validation_generic",
        "error.not_custom",
    )
    texts = [_TRANSLATIONS[key][Language.SPANISH] for key in changed_keys]
    texts.extend(EXACT_SPANISH.values())
    texts.extend(
        REPORT_SPANISH[key]
        for key in (
            "{length} each",
            "{offset} from feed",
            "{left}, {right} from wire start",
            "{spacing} behind",
            " Add {count} horizontal top-hat wires of {radius} at the radiator top.",
            " Slope them {droop}° downward; the tips are {tip} above ground.",
            " The director loop is {side} per side at {spacing} in front of the driven loop.",
            (
                " The driven element is folded with {spacing} spacing and two end "
                "connectors. Feed one conductor at its center; the second conductor "
                "remains passive."
            ),
            (
                " A beta/hairpin stub is connected across the {spacing} "
                "driven-element gap and shorted {length} along the boom."
            ),
            (
                "Fit two {inductance:.3f} µH loading coils at {offset} either side of "
                "the feed; each coil has {resistance:.3f} Ω series resistance."
            ),
            "A wire reflector sits {spacing} behind the driven plane.",
            "Cut two vertical wires of {height} and one top wire of {horizontal}.",
            "Cut three vertical wires of {height} and two top wires of {segment} each.",
        )
    )

    for text in texts:
        assert not text.startswith(("error.", "help.")), text
        match = ENGLISH_FRAGMENTS.search(text)
        assert match is None, f"{match.group(0)!r} in {text!r}"
