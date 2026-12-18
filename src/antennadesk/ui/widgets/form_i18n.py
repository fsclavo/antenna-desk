# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Registry for retranslating form-row labels."""

from __future__ import annotations

from collections.abc import Sequence

from PySide6.QtWidgets import QComboBox, QFormLayout, QLabel, QWidget

from ..help import apply_help, apply_row_help
from ..i18n import Translator


def add_help_row(
    form: QFormLayout,
    translator: Translator,
    key: str,
    widget: QWidget,
    *,
    help_key: str | None = None,
    parent: QWidget | None = None,
) -> QLabel:
    """Append a translated label/control row with shared help."""

    label = QLabel(translator.t(key), parent)
    resolved = help_key or key
    label.setObjectName(resolved)
    form.addRow(label, widget)
    apply_row_help(form, form.rowCount() - 1, translator, resolved)
    return label


def retranslate_combo(
    combo: QComboBox,
    translator: Translator,
    keys: Sequence[str],
) -> None:
    for index, key in enumerate(keys):
        combo.setItemText(index, translator.t(key))


class FormLabels:
    def __init__(
        self,
        translator: Translator,
        parent: QWidget,
        *,
        family: str | None = None,
    ) -> None:
        self._translator = translator
        self._parent = parent
        self._family = family
        self._labels: dict[QLabel, str] = {}
        self._controls: dict[QLabel, QWidget] = {}

    def label(self, key: str, control: QWidget | None = None) -> QLabel:
        label = QLabel(self._translator.t(key), self._parent)
        label.setObjectName(key)
        # Single-column generator forms wrap long labels. Two-column
        # SectionedForm layouts override this to keep the row budget.
        label.setWordWrap(True)
        self._labels[label] = key
        if control is not None:
            self._controls[label] = control
        self._apply_help(label, key, control)
        return label

    def retranslate(self) -> None:
        for label, key in self._labels.items():
            label.setText(self._translator.t(key))
            self._apply_help(label, key, self._controls.get(label))

    def set_key(self, label: QLabel, key: str) -> None:
        """Switch one registered label to another translation/help key."""

        if label not in self._labels:
            raise KeyError("label is not registered with this FormLabels")
        self._labels[label] = key
        label.setObjectName(key)
        label.setText(self._translator.t(key))
        self._apply_help(label, key, self._controls.get(label))

    def bind_form(self, form: QFormLayout) -> None:
        """Pair registered labels with their controls in a form layout."""

        for row in range(form.rowCount()):
            label_item = form.itemAt(row, QFormLayout.ItemRole.LabelRole)
            field_item = form.itemAt(row, QFormLayout.ItemRole.FieldRole)
            label = label_item.widget() if label_item is not None else None
            if label not in self._labels:
                continue
            control = field_item.widget() if field_item is not None else None
            if control is not None:
                self._controls[label] = control
            self._apply_help(label, self._labels[label], control)

    def _apply_help(
        self,
        label: QLabel,
        key: str,
        control: QWidget | None,
    ) -> None:
        apply_help(
            label,
            self._translator,
            key,
            family=self._family,
        )
        if control is not None:
            apply_help(
                control,
                self._translator,
                key,
                family=self._family,
            )
