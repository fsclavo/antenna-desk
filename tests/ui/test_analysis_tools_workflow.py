# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error, cancel, and validation paths for analysis-tool workflows."""

from __future__ import annotations

from dataclasses import replace
from datetime import UTC, datetime
from uuid import uuid4

import pytest
from PySide6.QtWidgets import QDialog, QMessageBox

from antennadesk.domain.measurement import Measurement, MeasurementPoint
from antennadesk.ui import analysis_tools_workflow
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui.main_window import MainWindow


def _measurement(name: str, created_at: datetime) -> Measurement:
    return Measurement(
        id=uuid4(),
        name=name,
        created_at=created_at,
        reference_impedance_ohm=50.0,
        points=(MeasurementPoint(7_100_000.0, complex(50.0, 0.0)),),
    )


def test_sessions_and_journal_missing_project_cancel_and_unchanged(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.edit_measurement_sessions()
    assert errors == ["No project is open."]

    class RejectSessionsDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(
        main_window_module,
        "MeasurementSessionsDialog",
        RejectSessionsDialog,
    )
    window.edit_measurement_sessions()
    assert errors == ["No project is open."]

    assert window._project is not None
    current_project = window._project

    class UnchangedSessionsDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def result_project(self) -> object:
            return current_project

    monkeypatch.setattr(
        main_window_module,
        "MeasurementSessionsDialog",
        UnchangedSessionsDialog,
    )
    window.edit_measurement_sessions()
    assert errors == ["No project is open."]
    assert window._dirty is False

    class UnchangedJournalDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def result_project(self) -> object:
            return current_project

    monkeypatch.setattr(main_window_module, "JournalDialog", UnchangedJournalDialog)
    window.edit_project_journal()
    assert errors == ["No project is open."]
    assert window._dirty is False


def test_compare_measurements_missing_project_and_selection_branches(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    messages: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    monkeypatch.setattr(
        QMessageBox,
        "information",
        lambda *args, **kwargs: messages.append(args[2]),
    )
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.compare_measurements()
    assert errors == ["No project is open."]

    window.compare_measurements()
    assert messages == [window._translator.t("measurement.comparison_need_two")]

    assert window._project is not None
    first = _measurement("Before", datetime(2026, 11, 12, 14, 0, tzinfo=UTC))
    second = _measurement("After", datetime(2026, 11, 12, 16, 0, tzinfo=UTC))
    foreign = _measurement("Foreign", datetime(2026, 11, 12, 17, 0, tzinfo=UTC))
    project = window._project.with_measurement(
        first,
        updated_at=window._project.updated_at,
    ).with_measurement(
        second,
        updated_at=window._project.updated_at,
    )
    captured: list[dict[str, object]] = []

    class FakeComparisonDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args
            captured.append(kwargs)

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

    monkeypatch.setattr(
        main_window_module,
        "MeasurementComparisonDialog",
        FakeComparisonDialog,
    )
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", project)
        window.compare_measurements(foreign)
        assert captured[-1]["initial_before_id"] == first.id
        assert captured[-1]["initial_after_id"] == second.id

    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", project)
        patch.setattr(window, "_design_id", None)
        window.compare_measurements(first)
        assert captured[-1]["initial_before_id"] == first.id
        assert captured[-1]["initial_after_id"] == second.id
    assert window._dirty is False


@pytest.mark.parametrize(
    "method_name",
    ["tolerance_robustness", "parameter_sweep", "guided_experiments"],
)
def test_analysis_tools_require_project_solver_and_valid_form(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    method_name: str,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        getattr(window, method_name)()
    assert errors == [window._translator.t("error.no_project")]

    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", None)
        getattr(window, method_name)()
    assert errors == [
        window._translator.t("error.no_project"),
        window._translator.t("error.solver"),
    ]

    def fail_apply() -> object:
        raise ValueError("invalid form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        getattr(window, method_name)()
    assert errors[-1] == "Invalid design: invalid form"
    assert window._dirty is False


def test_tune_measurement_validation_errors(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    measurement = _measurement("Field", datetime(2026, 11, 12, 15, 0, tzinfo=UTC))
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.tune_measurement(measurement)
    assert errors == [window._translator.t("error.no_project")]

    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", None)
        window.tune_measurement(measurement)
    assert errors == [
        window._translator.t("error.no_project"),
        window._translator.t("error.solver"),
    ]

    def fail_apply() -> object:
        raise ValueError("invalid form")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_dirty", True)
        patch.setattr(window, "_apply_fields", fail_apply)
        window.tune_measurement(measurement)
    assert errors[-1] == "Invalid design: invalid form"
    assert window._dirty is False


def test_tune_measurement_auto_selection_cancel_none_and_apply_failure(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    measurement = _measurement("Field", datetime(2026, 11, 12, 15, 0, tzinfo=UTC))
    project = window._project.with_measurement(
        measurement,
        updated_at=window._project.updated_at,
    )
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    captured: list[object] = []

    class RejectDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del kwargs
            captured.append(args[4])

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(main_window_module, "TuningAssistantDialog", RejectDialog)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", project)
        window.tune_measurement()
    assert captured[-1] == measurement
    assert errors == []

    class NoneDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def result_parameters(self) -> object:
            return None

    monkeypatch.setattr(main_window_module, "TuningAssistantDialog", NoneDialog)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", project)
        window.tune_measurement(measurement)
    assert errors == []

    proposed = replace(project.designs[0].parameters, total_length_m=19.95)

    class AcceptedDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def result_parameters(self) -> object:
            return proposed

    monkeypatch.setattr(main_window_module, "TuningAssistantDialog", AcceptedDialog)

    def fail_apply() -> object:
        raise ValueError("bad apply")

    monkeypatch.setattr(window, "_apply_fields", fail_apply)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", project)
        window.tune_measurement(measurement)
    assert errors == ["Invalid design: bad apply"]
    window._form_dirty = False
    window._dirty = False


@pytest.mark.parametrize(
    ("method_name", "dialog_name"),
    [
        ("parameter_sweep", "ParameterSweepDialog"),
        ("guided_experiments", "GuidedExperimentsDialog"),
    ],
)
def test_sweep_and_guided_dialog_cancel_none_and_apply_failure(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
    method_name: str,
    dialog_name: str,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)

    class RejectDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(main_window_module, dialog_name, RejectDialog)
    getattr(window, method_name)()
    assert errors == []

    class NoneDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def selected_parameters(self) -> object:
            return None

    monkeypatch.setattr(main_window_module, dialog_name, NoneDialog)
    getattr(window, method_name)()
    assert errors == []

    assert window._project is not None
    proposed = replace(window._project.designs[0].parameters, total_length_m=10.5)

    class AcceptedDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def selected_parameters(self) -> object:
            return proposed

    monkeypatch.setattr(main_window_module, dialog_name, AcceptedDialog)

    def fail_apply() -> object:
        raise ValueError("bad apply")

    monkeypatch.setattr(window, "_apply_fields", fail_apply)
    getattr(window, method_name)()
    assert errors == ["Invalid design: bad apply"]
    window._form_dirty = False
    window._dirty = False


def test_measurement_edit_and_delete_error_and_cancel_paths(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    measurement = _measurement("Field", datetime(2026, 11, 12, 15, 0, tzinfo=UTC))
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.edit_measurement(measurement)
        window.delete_measurement(measurement)
    assert errors == ["No project is open.", "No project is open."]

    class RejectDetailsDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(
        main_window_module,
        "MeasurementDetailsDialog",
        RejectDetailsDialog,
    )
    window.edit_measurement(measurement)
    assert len(errors) == 2

    class AcceptedDetailsDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def name(self) -> str:
            return "Updated"

        def calibration(self) -> str:
            return ""

        def reference_plane(self) -> str:
            return ""

        def feed_line(self) -> str:
            return ""

        def notes(self) -> str:
            return ""

        def session_id(self) -> None:
            return None

    monkeypatch.setattr(
        main_window_module,
        "MeasurementDetailsDialog",
        AcceptedDetailsDialog,
    )
    window.edit_measurement(measurement)
    assert len(errors) == 3
    assert "unknown measurement id" in errors[-1]

    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.No,
    )
    window.delete_measurement(measurement)
    assert len(errors) == 3

    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )
    window.delete_measurement(measurement)
    assert len(errors) == 4
    assert "unknown measurement id" in errors[-1]


def test_analysis_helpers_for_missing_project_and_supported_families(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._tuning_supported(None) is False
    assert window._sweep_supported(None) is False
    assert window._robustness_supported(None) is False
    assert window._project is not None
    parameters = window._project.designs[0].parameters
    assert window._tuning_supported(parameters) is True

    def fail_primary_dimension(parameters: object) -> object:
        del parameters
        raise TypeError("no primary dimension")

    monkeypatch.setattr(
        analysis_tools_workflow,
        "primary_dimension_m",
        fail_primary_dimension,
    )
    assert window._tuning_supported(parameters) is False

    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        assert window._measurement_session_names() == {}
        window._refresh_measurements()
    assert window._dirty is False
