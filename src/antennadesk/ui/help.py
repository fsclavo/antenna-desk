# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Resolve optional UI help text and apply it to widgets.

Help is intentionally separate from the visible label. A field may keep its
short label while the tooltip explains a model assumption, a unit convention,
or a value the user cannot infer from the label alone.
"""

from __future__ import annotations

from PySide6.QtGui import QAction
from PySide6.QtWidgets import QFormLayout, QLabel, QMenu, QWidget

from .i18n import Translator


def help_text(
    translator: Translator,
    key: str,
    *,
    family: str | None = None,
    explicit_key: str | None = None,
) -> str | None:
    """Return the best available help for ``key``.

    Resolution order:

    1. an explicit key supplied by the caller;
    2. a family-specific override, ``help.<family>.<key>``;
    3. the shared key, ``help.<key>``;
    4. the existing ``<key>_hint`` convention.

    A single leading ``help.`` on ``key`` is normalized so callers may pass
    either the canonical key or the full translation key. Missing translations
    return ``None`` so callers never render a raw key.
    """

    normalized = key.removeprefix("help.")
    candidates: list[str] = []
    if explicit_key:
        candidates.append(explicit_key)
    if family:
        candidates.append(f"help.{family}.{normalized}")
    candidates.append(f"help.{normalized}")
    candidates.append(f"{normalized}_hint")
    for candidate in candidates:
        text = translator.optional(candidate)
        if text is not None and text.strip():
            return text
    return None


def _set_widget_help(widget: QWidget, text: str | None) -> None:
    value = text or ""
    widget.setToolTip(value)
    widget.setWhatsThis(value)
    widget.setAccessibleDescription(value)


def apply_help(
    widget: QWidget,
    translator: Translator,
    key: str,
    *,
    family: str | None = None,
    explicit_key: str | None = None,
) -> None:
    """Set the tooltip, What's This text, and accessible description."""

    text = help_text(
        translator,
        key,
        family=family,
        explicit_key=explicit_key,
    )
    _set_widget_help(widget, text)


def apply_action_help(
    action: QAction,
    translator: Translator,
    key: str,
    *,
    explicit_key: str | None = None,
) -> None:
    """Set action tooltip and What's This text from the shared help keys."""

    text = help_text(translator, key, explicit_key=explicit_key) or ""
    action.setToolTip(text)
    action.setWhatsThis(text)


def apply_menu_help(
    menu: QMenu,
    translator: Translator,
    key: str,
    *,
    explicit_key: str | None = None,
) -> None:
    """Set help and accessible text on a menu and its menu-bar action."""

    text = help_text(translator, key, explicit_key=explicit_key) or ""
    _set_widget_help(menu, text)
    menu.setAccessibleName(menu.title())
    menu.menuAction().setToolTip(text)
    menu.menuAction().setWhatsThis(text)


def apply_form_help(
    form: QFormLayout,
    translator: Translator,
    *,
    family: str | None = None,
) -> None:
    """Apply help to every labelled row in a form.

    The label's ``objectName`` is the help key. This lets forms keep their
    existing construction code and opt into help by naming their labels.
    """

    for row in range(form.rowCount()):
        label_item = form.itemAt(row, QFormLayout.ItemRole.LabelRole)
        label_widget = label_item.widget() if label_item is not None else None
        key = label_widget.objectName() if isinstance(label_widget, QLabel) else ""
        if not key:
            continue
        apply_row_help(form, row, translator, key, family=family)


def apply_row_help(
    form: QFormLayout,
    row: int,
    translator: Translator,
    key: str,
    *,
    family: str | None = None,
) -> None:
    """Apply help to one label/control row without naming the label."""

    label_item = form.itemAt(row, QFormLayout.ItemRole.LabelRole)
    field_item = form.itemAt(row, QFormLayout.ItemRole.FieldRole)
    label = label_item.widget() if label_item is not None else None
    text = help_text(translator, key, family=family)
    if isinstance(label, QLabel):
        if not label.objectName():
            label.setObjectName(key)
        _set_widget_help(label, text)
    field = field_item.widget() if field_item is not None else None
    if field is not None:
        _set_widget_help(field, text)


def set_help_text(widget: QWidget, text: str | None) -> None:
    """Set tooltip, What's This, and accessible text from one string."""

    _set_widget_help(widget, text)
