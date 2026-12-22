# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest
from PySide6.QtWidgets import QDialog, QMessageBox
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.ocfd import OCFDParameters
from antennadesk.ui.dialogs.ocfd_dialog import OCFDDialog
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem


def test_ocfd_dialog_builds_an_offset_feed(qtbot: QtBot) -> None:
    dialog = OCFDDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    parameters = dialog.parameters()

    assert parameters.total_length_m == pytest.approx(20.0)
    assert parameters.feed_offset_m == pytest.approx(20.0 / 3.0, abs=0.01)
    assert parameters.feed_ratio == pytest.approx(1.0 / 3.0, abs=0.001)
    assert parameters.transformer_ratio == pytest.approx(4.0)
    assert dialog._ground.currentText() == "Finite ground"


def test_ocfd_dialog_defaults_to_harmonic_analysis_bands(qtbot: QtBot) -> None:
    dialog = OCFDDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    plan = dialog._default_band_plan()
    assert [selection.band.name for selection in plan.selections] == [
        "40m",
        "20m",
        "10m",
    ]


def test_ocfd_dialog_can_select_analysis_bands(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from antennadesk.domain.design.band_plan import BandPlan, BandSelection
    from antennadesk.domain.simulation.bands import amateur_band_by_id

    dialog = OCFDDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    band = amateur_band_by_id("15m")
    assert band is not None
    plan = BandPlan((BandSelection(band, points=21),))

    class FakeBandDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            pass

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def plan(self) -> BandPlan:
            return plan

    monkeypatch.setattr(
        "antennadesk.ui.dialogs.ocfd_dialog.BandAnalysisDialog",
        FakeBandDialog,
    )
    dialog._choose_band_plan()

    assert dialog.result_band_plan() == plan


def test_ocfd_dialog_restores_existing_geometry(qtbot: QtBot) -> None:
    original = OCFDParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        feed_ratio=0.3,
        height_m=10.0,
        azimuth_deg=30.0,
    )
    dialog = OCFDDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        parameters=original,
    )
    qtbot.addWidget(dialog)

    restored = dialog.parameters()
    assert restored.feed_ratio == pytest.approx(0.3)
    assert restored.azimuth_deg == pytest.approx(30.0)
    assert restored.transformer_ratio == pytest.approx(1.0)


def test_ocfd_form_uses_per_field_units_when_auto(qtbot: QtBot) -> None:
    from antennadesk.ui.units import DisplayUnits, LengthPolicy
    from antennadesk.ui.widgets.ocfd_form import OCFDForm

    form = OCFDForm(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        display_units=DisplayUnits(UnitSystem.METRIC, LengthPolicy.AUTO),
    )
    qtbot.addWidget(form)
    form.set_parameters(
        OCFDParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            height_m=0.25,
        )
    )

    assert form._length_field.unit == "m"
    assert form._height_field.unit == "cm"


def test_ocfd_dialog_prefills_frequency_and_result_accessors(qtbot: QtBot) -> None:
    dialog = OCFDDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        frequency_hz=14_100_000.0,
    )
    qtbot.addWidget(dialog)

    assert dialog.parameters().frequency_hz == pytest.approx(14_100_000.0)
    with pytest.raises(ValueError, match="has not produced parameters"):
        dialog.result_parameters()
    with pytest.raises(ValueError, match="has not produced a band plan"):
        dialog.result_band_plan()


def test_ocfd_dialog_accept_validation_and_default_plan(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    critical: list[tuple[object, ...]] = []
    monkeypatch.setattr(QMessageBox, "critical", lambda *args: critical.append(args))

    broken = OCFDDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(broken)

    def fail() -> OCFDParameters:
        raise ValueError("bad geometry")

    monkeypatch.setattr(broken, "parameters", fail)
    broken._accept()
    assert len(critical) == 1
    assert "bad geometry" in str(critical[0][-1])

    valid = OCFDDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(valid)
    valid._accept()
    assert valid.result() == QDialog.DialogCode.Accepted
    assert isinstance(valid.result_parameters(), OCFDParameters)
    assert [selection.band.name for selection in valid.result_band_plan().selections] == [
        "40m",
        "20m",
        "10m",
    ]

    edited = OCFDDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(edited)
    plan = edited._default_band_plan()
    edited._band_plan = plan
    edited._band_plan_edited = True
    edited._accept()
    assert edited.result_band_plan() is plan


def test_ocfd_dialog_band_label_validation_and_clear(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    dialog = OCFDDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)
    dialog._band_plan = None
    dialog._band_plan_edited = True
    dialog._update_band_plan_label()
    assert dialog._band_plan_label.text() == ""
    assert dialog._band_plan_button.isEnabled() is False

    broken = OCFDDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(broken)

    def fail() -> OCFDParameters:
        raise ValueError("bad label")

    monkeypatch.setattr(broken, "parameters", fail)
    broken._band_plan_edited = False
    broken._update_band_plan_label()
    assert broken._band_plan_label.text() == ""
    assert broken._band_plan_button.isEnabled() is False


def test_ocfd_dialog_band_picker_validation_reject_and_empty(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    warnings: list[tuple[object, ...]] = []
    monkeypatch.setattr(QMessageBox, "warning", lambda *args: warnings.append(args))

    broken = OCFDDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(broken)

    def fail() -> OCFDParameters:
        raise ValueError("bad plan")

    monkeypatch.setattr(broken, "parameters", fail)
    broken._choose_band_plan()
    assert len(warnings) == 1
    assert "bad plan" in str(warnings[0][-1])

    created: list[tuple[object, ...]] = []

    class FakeBandDialog:
        mode = QDialog.DialogCode.Rejected
        plan_value: object | None = None

        def __init__(self, *args: object, **kwargs: object) -> None:
            created.append((args, kwargs))

        def exec(self) -> QDialog.DialogCode:
            return FakeBandDialog.mode

        def plan(self) -> object | None:
            return FakeBandDialog.plan_value

    monkeypatch.setattr(
        "antennadesk.ui.dialogs.ocfd_dialog.BandAnalysisDialog",
        FakeBandDialog,
    )
    picker = OCFDDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(picker)
    FakeBandDialog.mode = QDialog.DialogCode.Rejected
    picker._choose_band_plan()
    assert len(created) == 1
    assert picker._band_plan is None
    assert picker._band_plan_edited is False

    FakeBandDialog.mode = QDialog.DialogCode.Accepted
    FakeBandDialog.plan_value = None
    picker._choose_band_plan()
    assert len(warnings) == 2
    assert picker._band_plan is None
