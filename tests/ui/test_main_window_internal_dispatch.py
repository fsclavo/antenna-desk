# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Internal main-window dispatch paths and generator editing."""

from __future__ import annotations

import pytest
from main_window_support import use_parameters
from PySide6.QtWidgets import QDialog

from antennadesk.domain.antennas.custom import CustomAntennaParameters
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.discone import DisconeParameters
from antennadesk.domain.antennas.dual_polarization_yagi import (
    DualPolarizationYagiParameters,
)
from antennadesk.domain.antennas.eggbeater import EggbeaterParameters
from antennadesk.domain.antennas.hexbeam import HexbeamParameters
from antennadesk.domain.antennas.inverted_l import InvertedLParameters
from antennadesk.domain.antennas.inverted_v import InvertedVParameters
from antennadesk.domain.antennas.magnetic_loop import MagneticLoopParameters
from antennadesk.domain.antennas.moxon import MoxonParameters
from antennadesk.domain.antennas.ocfd import OCFDParameters
from antennadesk.domain.antennas.phased_beam import PhasedBeamParameters
from antennadesk.domain.antennas.phased_vertical import PhasedVerticalParameters
from antennadesk.domain.antennas.quad_beam import QuadBeamParameters
from antennadesk.domain.antennas.quagi import QuagiParameters
from antennadesk.domain.antennas.scv import ScvParameters
from antennadesk.domain.antennas.stacked_yagi import StackedYagiParameters
from antennadesk.domain.antennas.terminated_loop import TerminatedLoopParameters
from antennadesk.domain.antennas.trap_yagi import TrapYagiParameters
from antennadesk.domain.antennas.trapped_vertical import TrappedVerticalParameters
from antennadesk.domain.antennas.vertical import VerticalParameters
from antennadesk.domain.antennas.yagi import YagiParameters
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui.main_window import MainWindow
from antennadesk.ui.workflow import NextStepKind
from support.family_factories import PARAMETER_FACTORIES


def test_next_step_action_dispatches_every_kind(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[str] = []

    def record(name: str):
        def handler(*args: object, **kwargs: object) -> None:
            del args, kwargs
            calls.append(name)

        return handler

    for name in (
        "new_antenna",
        "locate_solver",
        "simulate",
        "show_construction_sheet",
        "import_vna_data",
        "export_pdf_report",
        "_update_workflow_ui",
    ):
        monkeypatch.setattr(window, name, record(name))
    for name in ("show_diagnostics", "show_impedance", "show_measurements"):
        monkeypatch.setattr(window._results, name, record(name))

    cases = (
        (NextStepKind.CREATE_PROJECT, ["new_antenna"]),
        (NextStepKind.CONFIGURE_SOLVER, ["locate_solver"]),
        (NextStepKind.SIMULATE, ["simulate"]),
        (NextStepKind.REVIEW_DIAGNOSTICS, ["show_diagnostics"]),
        (NextStepKind.REVIEW_SWR, ["show_impedance", "_update_workflow_ui"]),
        (NextStepKind.BUILD_SHEET, ["show_construction_sheet"]),
        (NextStepKind.MEASURE, ["import_vna_data"]),
        (
            NextStepKind.COMPARE_MEASUREMENT,
            ["show_measurements", "_update_workflow_ui"],
        ),
        (NextStepKind.COMPLETE, ["export_pdf_report"]),
    )
    assert {kind for kind, _ in cases} == set(NextStepKind)

    for kind, expected in cases:
        calls.clear()
        window._on_next_step_action(kind)
        assert calls == expected, kind

    calls.clear()
    window._on_next_step_action("not-a-step")
    assert calls == []


def test_mark_starting_dimensions_pristine_dispatches_every_family(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    cases = (
        (QuadBeamParameters, "_quad_beam_form"),
        (QuagiParameters, "_quagi_form"),
        (PhasedBeamParameters, "_phased_beam_form"),
        (TerminatedLoopParameters, "_terminated_loop_form"),
        (TrappedVerticalParameters, "_trapped_vertical_form"),
        (EggbeaterParameters, "_eggbeater_form"),
        (HexbeamParameters, "_hexbeam_form"),
        (DisconeParameters, "_discone_form"),
        (TrapYagiParameters, "_trap_yagi_form"),
        (PhasedVerticalParameters, "_phased_vertical_form"),
        (YagiParameters, "_yagi_form"),
        (StackedYagiParameters, "_stacked_yagi_form"),
        (DualPolarizationYagiParameters, "_dual_polarization_yagi_form"),
        (MoxonParameters, "_moxon_form"),
    )

    for parameter_type, form_attr in cases:
        parameters = PARAMETER_FACTORIES[parameter_type]()
        calls: list[bool] = []
        monkeypatch.setattr(
            getattr(window, form_attr),
            "mark_starting_dimensions_pristine",
            lambda calls=calls: calls.append(True),
        )
        window._mark_starting_dimensions_pristine(parameters)
        assert calls == [True], parameter_type.__name__

    window._mark_starting_dimensions_pristine(PARAMETER_FACTORIES[DipoleParameters]())


GENERATOR_CASES = (
    (InvertedVParameters, "InvertedVDialog"),
    (InvertedLParameters, "InvertedLDialog"),
    (MagneticLoopParameters, "MagneticLoopDialog"),
    (OCFDParameters, "OCFDDialog"),
    (YagiParameters, "YagiDialog"),
    (VerticalParameters, "VerticalDialog"),
    (ScvParameters, "ScvDialog"),
)


@pytest.mark.parametrize(("parameter_type", "dialog_name"), GENERATOR_CASES)
def test_edit_generator_updates_each_supported_generator(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    parameter_type: type[object],
    dialog_name: str,
) -> None:
    custom = PARAMETER_FACTORIES[parameter_type]().to_custom_parameters()  # type: ignore[attr-defined]
    use_parameters(window, custom)
    dialogs: list[object] = []

    class FakeDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args
            self.parameters = kwargs["parameters"]
            dialogs.append(self)

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def result_parameters(self) -> object:
            return self.parameters

    monkeypatch.setattr(main_window_module, dialog_name, FakeDialog)
    window._dirty = False

    window.edit_generator()

    assert len(dialogs) == 1
    assert window._project is not None
    assert window._design_id is not None
    design = window._project.design_by_id(window._design_id)
    assert isinstance(design.parameters, parameter_type)
    assert window._last_status_key == "status.design_changed"
    assert window._dirty is True
    window._dirty = False


def test_edit_generator_ignores_other_templates_and_cancel_or_errors(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    original = window._project
    window.edit_generator()
    assert window._project is original

    custom = PARAMETER_FACTORIES[ScvParameters]().to_custom_parameters()
    use_parameters(window, custom)
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)

    class RejectDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(main_window_module, "ScvDialog", RejectDialog)
    window.edit_generator()
    assert errors == []

    class ErrorDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def result_parameters(self) -> object:
            raise ValueError("invalid generator parameters")

    monkeypatch.setattr(main_window_module, "ScvDialog", ErrorDialog)
    window.edit_generator()
    assert len(errors) == 1
    assert "invalid generator parameters" in errors[0]

    unknown = PARAMETER_FACTORIES[CustomAntennaParameters]()
    use_parameters(window, unknown)
    window.edit_generator()
    assert errors == [errors[0]]

    project = window._project
    window._project = None
    window.edit_generator()
    assert len(errors) == 2
    window._project = project
    window._dirty = False
