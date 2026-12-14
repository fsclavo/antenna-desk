# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Spanish family dialogs must not show English domain validation text."""

from __future__ import annotations

from collections.abc import Callable

import pytest
from PySide6.QtWidgets import QMessageBox, QWidget
from pytestqt.qtbot import QtBot

from antennadesk.ui.dialogs.inverted_v_dialog import InvertedVDialog
from antennadesk.ui.dialogs.j_pole_dialog import JPoleDialog
from antennadesk.ui.dialogs.loaded_dipole_dialog import LoadedDipoleDialog
from antennadesk.ui.dialogs.trap_dipole_dialog import TrapDipoleDialog
from antennadesk.ui.dialogs.vertical_dialog import VerticalDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem


def _trap_invalid(dialog: QWidget) -> None:
    assert isinstance(dialog, TrapDipoleDialog)
    dialog._high_band.setValue(7.0)
    dialog._frequency.setValue(7.1)


def _vertical_invalid(dialog: QWidget) -> None:
    assert isinstance(dialog, VerticalDialog)
    form = dialog._vertical_form
    form._coil_enabled.setChecked(True)
    form._coil_offset_field.configure(20.0)


def _inverted_v_invalid(dialog: QWidget) -> None:
    assert isinstance(dialog, InvertedVDialog)
    form = dialog._inverted_v_form
    form._apex_height_field.configure(1.0)
    form._leg_length_field.configure(10.0)
    form._included_angle.setValue(90.0)


def _j_pole_invalid(dialog: QWidget) -> None:
    assert isinstance(dialog, JPoleDialog)
    form = dialog._j_pole_form
    form._stub_length_field.configure(0.5)
    form._feed_offset_field.configure(0.8)


def _loaded_dipole_invalid(dialog: QWidget) -> None:
    assert isinstance(dialog, LoadedDipoleDialog)
    form = dialog._loaded_form
    form._total_length_field.configure(20.0)
    form._link_offset_field.configure(15.0)


@pytest.mark.parametrize(
    ("dialog_type", "mutate", "expected"),
    [
        (TrapDipoleDialog, _trap_invalid, "frecuencia"),
        (VerticalDialog, _vertical_invalid, "bobina"),
        (InvertedVDialog, _inverted_v_invalid, "V invertida"),
        (JPoleDialog, _j_pole_invalid, "alimentación"),
        (LoadedDipoleDialog, _loaded_dipole_invalid, "uniones"),
    ],
)
def test_spanish_family_dialog_validation_error_is_translated(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    dialog_type: type[QWidget],
    mutate: Callable[[QWidget], None],
    expected: str,
) -> None:
    captured: list[str] = []

    def fake_critical(*args: object, **kwargs: object) -> QMessageBox.StandardButton:
        captured.append(str(args[2]))
        return QMessageBox.StandardButton.Ok

    monkeypatch.setattr(QMessageBox, "critical", staticmethod(fake_critical))
    dialog = dialog_type(Translator(Language.SPANISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    mutate(dialog)

    dialog._accept()

    assert captured, "validation did not raise"
    body = captured[0]
    assert expected.lower() in body.lower()
    assert "error." not in body
    assert "help." not in body
    for fragment in (" must ", " the ", " from ", " with ", " wires", " feed "):
        assert fragment not in body.lower(), body
    assert getattr(dialog, "_parameters", None) is None
