# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Measurement, journal, tuning, sweep, robustness, and guided-experiment workflows."""

from __future__ import annotations

from dataclasses import replace
from typing import TYPE_CHECKING
from uuid import UUID

from PySide6.QtWidgets import QDialog, QMessageBox

from ..domain.antennas.design import AntennaDesignParameters, primary_dimension_m
from ..domain.common.time import utc_now
from ..domain.measurement import Measurement
from ..domain.optimization.registry import optimizer_availability
from .dialogs.guided_experiments_dialog import GuidedExperimentsDialog
from .dialogs.journal_dialog import JournalDialog
from .dialogs.measurement_comparison_dialog import MeasurementComparisonDialog
from .dialogs.measurement_details_dialog import MeasurementDetailsDialog
from .dialogs.measurement_sessions_dialog import MeasurementSessionsDialog
from .dialogs.parameter_sweep_dialog import ParameterSweepDialog
from .dialogs.robustness_dialog import RobustnessDialog
from .dialogs.tuning_assistant_dialog import TuningAssistantDialog
from .optimization_adapters import adapter_for

if TYPE_CHECKING:
    from .main_window import MainWindow


def edit_measurement_sessions(
    window: MainWindow,
    *,
    dialog_service: type[MeasurementSessionsDialog],
) -> None:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    dialog = dialog_service(
        window._translator,
        window._project,
        window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    updated = dialog.result_project()
    if updated == window._project:
        return
    window._project = updated
    window._mark_project_dirty()
    window._refresh_measurements()
    window._tabs_select_measurements()
    window._last_status_key = "status.measurement_sessions"
    window._update_title()
    window._update_actions()
    window._update_status_text()


def edit_project_journal(
    window: MainWindow,
    *,
    dialog_service: type[JournalDialog],
) -> None:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    dialog = dialog_service(
        window._translator,
        window._project,
        window,
        default_design_id=window._design_id,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    updated = dialog.result_project()
    if updated == window._project:
        return
    window._project = updated
    window._mark_project_dirty()
    window._last_status_key = "status.project_journal"
    window._update_title()
    window._update_actions()
    window._update_status_text()


def compare_measurements(
    window: MainWindow,
    measurement: Measurement | None = None,
    *,
    dialog_service: type[MeasurementComparisonDialog],
) -> None:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    if len(window._project.measurements) < 2:
        QMessageBox.information(
            window,
            window._translator.t("measurement.before_after_title"),
            window._translator.t("measurement.comparison_need_two"),
        )
        return
    measurements = tuple(sorted(window._project.measurements, key=lambda item: item.created_at))
    before_id = measurements[-2].id
    after_id = measurements[-1].id
    if measurement is not None and any(item.id == measurement.id for item in measurements):
        index = next(index for index, item in enumerate(measurements) if item.id == measurement.id)
        if index == 0:
            before_id = measurements[0].id
            after_id = measurements[1].id
        else:
            before_id = measurements[index - 1].id
            after_id = measurements[index].id
    dialog = dialog_service(
        window._translator,
        measurements,
        window,
        session_names=window._measurement_session_names(),
        initial_before_id=before_id,
        initial_after_id=after_id,
    )
    dialog.exec()
    if window._design_id is not None:
        window._workflow_measurement_compared.add(window._design_id)
    window._update_workflow_ui()


def tolerance_robustness(
    window: MainWindow,
    *,
    dialog_service: type[RobustnessDialog],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    if window._solver is None:
        window._show_error(window._translator.t("error.solver"))
        return
    if window._form_dirty:
        try:
            window._apply_fields()
        except Exception as exc:
            window._show_error(
                window._translator.t("error.invalid_design", message=window._validation_text(exc))
            )
            return
    design = window._project.design_by_id(window._design_id)
    availability = optimizer_availability(design.parameters)
    descriptor = availability.descriptor
    if descriptor is None:
        window._show_error(window._translator.t("robustness.unavailable_family"))
        return
    base_spec = window._with_project_chain(
        design.parameters,
        window._base_simulation_spec(design),
    )
    dialog = dialog_service(
        window._translator,
        window._unit_system,
        window._solver,
        descriptor,
        design,
        base_spec,
        window,
    )
    dialog.exec()


def parameter_sweep(
    window: MainWindow,
    *,
    dialog_service: type[ParameterSweepDialog],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    if window._solver is None:
        window._show_error(window._translator.t("error.solver"))
        return
    if window._form_dirty:
        try:
            window._apply_fields()
        except Exception as exc:
            window._show_error(
                window._translator.t("error.invalid_design", message=window._validation_text(exc))
            )
            return
    design = window._project.design_by_id(window._design_id)
    availability = optimizer_availability(design.parameters)
    descriptor = availability.descriptor
    adapter = adapter_for(design.parameters)
    if descriptor is None or adapter is None:
        window._show_error(window._translator.t("sweep.unavailable_family"))
        return
    base_spec = window._with_project_chain(
        design.parameters,
        window._base_simulation_spec(design),
    )
    dialog = dialog_service(
        window._translator,
        window._unit_system,
        window._solver,
        descriptor,
        design,
        base_spec,
        window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    selected = dialog.selected_parameters()
    if selected is None:
        return
    try:
        adapter.apply_parameters(window, selected)
        window._form_dirty = True
        window._apply_fields()
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window._last_status_key = "status.parameter_sweep_applied"
    window._update_status_text()
    window.simulate()


def guided_experiments(
    window: MainWindow,
    *,
    dialog_service: type[GuidedExperimentsDialog],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    if window._solver is None:
        window._show_error(window._translator.t("error.solver"))
        return
    if window._form_dirty:
        try:
            window._apply_fields()
        except Exception as exc:
            window._show_error(
                window._translator.t("error.invalid_design", message=window._validation_text(exc))
            )
            return
    design = window._project.design_by_id(window._design_id)
    availability = optimizer_availability(design.parameters)
    descriptor = availability.descriptor
    adapter = adapter_for(design.parameters)
    if descriptor is None or adapter is None:
        window._show_error(window._translator.t("guided.unavailable_family"))
        return
    base_spec = window._with_project_chain(
        design.parameters,
        window._base_simulation_spec(design),
    )
    dialog = dialog_service(
        window._translator,
        window._unit_system,
        window._solver,
        descriptor,
        design,
        base_spec,
        window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    selected = dialog.selected_parameters()
    if selected is None:
        return
    try:
        adapter.apply_parameters(window, selected)
        window._form_dirty = True
        window._apply_fields()
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window._last_status_key = "status.guided_experiment_applied"
    window._update_status_text()
    window.simulate()


def tune_measurement(
    window: MainWindow,
    measurement: Measurement | None = None,
    *,
    dialog_service: type[TuningAssistantDialog],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    if window._solver is None:
        window._show_error(window._translator.t("error.solver"))
        return
    if measurement is None:
        if not window._project.measurements:
            QMessageBox.information(
                window,
                window._translator.t("tuning.title"),
                window._translator.t("tuning.need_measurement"),
            )
            return
        measurement = max(
            window._project.measurements,
            key=lambda item: item.created_at,
        )
    if window._form_dirty:
        try:
            window._apply_fields()
        except Exception as exc:
            window._show_error(
                window._translator.t("error.invalid_design", message=window._validation_text(exc))
            )
            return
    design = window._project.design_by_id(window._design_id)
    adapter = adapter_for(design.parameters)
    if not window._tuning_supported(design.parameters) or adapter is None:
        window._show_error(window._translator.t("tuning.unavailable_family"))
        return
    base_spec = window._with_project_chain(
        design.parameters,
        window._base_simulation_spec(design),
    )
    dialog = dialog_service(
        window._translator,
        window._unit_system,
        window._solver,
        design,
        measurement,
        base_spec,
        window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    selected = dialog.result_parameters()
    if selected is None:
        return
    try:
        adapter.apply_parameters(window, selected)
        window._form_dirty = True
        window._apply_fields()
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window._last_status_key = "status.tuning_applied"
    window._update_status_text()
    window.simulate()


def edit_measurement(
    window: MainWindow,
    measurement: Measurement,
    *,
    dialog_service: type[MeasurementDetailsDialog],
) -> None:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    dialog = dialog_service(
        window._translator,
        measurement.name,
        window,
        measurement=measurement,
        sessions=window._project.measurement_sessions,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    try:
        updated = replace(
            measurement,
            name=dialog.name() or measurement.name,
            calibration=dialog.calibration(),
            reference_plane=dialog.reference_plane(),
            feed_line=dialog.feed_line(),
            notes=dialog.notes(),
            session_id=dialog.session_id(),
        )
        window._project = window._project.with_updated_measurement(
            updated,
            updated_at=utc_now(),
        )
    except Exception as exc:
        window._show_error(window._translator.t("error.measurement", message=str(exc)))
        return
    window._mark_project_dirty()
    window._refresh_measurements()
    window._tabs_select_measurements()
    window._last_status_key = "status.measurement_updated"
    window._update_title()
    window._update_actions()
    window._update_status_text()


def delete_measurement(window: MainWindow, measurement: Measurement) -> None:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    answer = QMessageBox.question(
        window,
        window._translator.t("measurement.delete_title"),
        window._translator.t("measurement.delete_confirm", name=measurement.name),
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        QMessageBox.StandardButton.No,
    )
    if answer != QMessageBox.StandardButton.Yes:
        return
    try:
        window._project = window._project.without_measurement(
            measurement.id,
            updated_at=utc_now(),
        )
    except Exception as exc:
        window._show_error(window._translator.t("error.measurement", message=str(exc)))
        return
    window._mark_project_dirty()
    window._refresh_measurements()
    window._tabs_select_measurements()
    window._last_status_key = "status.measurement_deleted"
    window._update_title()
    window._update_actions()
    window._update_status_text()


def _tuning_supported(
    parameters: AntennaDesignParameters | None,
) -> bool:
    if parameters is None or adapter_for(parameters) is None:
        return False
    try:
        primary_dimension_m(parameters)
    except TypeError:
        return False
    return True


def _sweep_supported(
    parameters: AntennaDesignParameters | None,
) -> bool:
    if parameters is None or adapter_for(parameters) is None:
        return False
    return optimizer_availability(parameters).descriptor is not None


def _robustness_supported(
    parameters: AntennaDesignParameters | None,
) -> bool:
    if parameters is None:
        return False
    return optimizer_availability(parameters).descriptor is not None


def _measurement_session_names(window: MainWindow) -> dict[UUID, str]:
    if window._project is None:
        return {}
    return {session.id: session.name for session in window._project.measurement_sessions}


def _refresh_measurements(window: MainWindow) -> None:
    if window._project is None:
        window._results.set_measurements(())
        return
    window._results.set_measurements(
        window._project.measurements,
        window._measurement_session_names(),
        window._project.measurement_sessions,
    )


def _tabs_select_measurements(window: MainWindow) -> None:
    window._results.show_measurements()
