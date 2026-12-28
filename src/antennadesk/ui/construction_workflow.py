# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Loads, transmission-line, preflight, as-built, BOM, and construction-sheet workflows."""

from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtWidgets import QDialog

from ..domain.antennas.design import template_load_ids
from ..domain.common.time import utc_now
from ..domain.design.preflight import PreflightAction, PreflightReport
from .dialogs.bom_costs_dialog import BomCostsDialog
from .dialogs.construction_dialog import ConstructionDialog
from .dialogs.construction_record_dialog import ConstructionRecordDialog
from .dialogs.loads_dialog import LoadsDialog
from .dialogs.preflight_dialog import PreflightDialog
from .dialogs.transmission_lines_dialog import TransmissionLinesDialog
from .units import DisplayUnits

if TYPE_CHECKING:
    from ..domain.antennas.custom import CustomAntennaParameters
    from .main_window import MainWindow


def edit_loads(
    window: MainWindow,
    *,
    dialog_service: type[LoadsDialog],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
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
    dialog = dialog_service(
        window._translator,
        window._unit_system,
        {wire.id: wire.length_m for wire in design.antenna.wires},
        design.antenna.loads,
        window,
        protected_load_ids=template_load_ids(design.parameters),
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    window._loads = dialog.loads()
    window._form_dirty = True
    window._mark_project_dirty()
    window.apply_design()
    window._last_status_key = "status.design_changed"
    window._update_status_text()


def edit_transmission_lines(
    window: MainWindow,
    *,
    dialog_service: type[TransmissionLinesDialog],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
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
    dialog = dialog_service(
        window._translator,
        window._unit_system,
        {wire.id: wire for wire in design.antenna.wires},
        design.antenna.transmission_lines,
        window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    window._transmission_lines = dialog.transmission_lines()
    window._form_dirty = True
    window._mark_project_dirty()
    window.apply_design()
    window._last_status_key = "status.design_changed"
    window._update_status_text()


def _preflight_report_for_current_design(window: MainWindow) -> PreflightReport | None:
    if window._preflight_runner is None:
        return None
    if window._project is None or window._design_id is None:
        return None
    design = window._project.design_by_id(window._design_id)
    spec = window._with_project_chain(
        design.parameters,
        window._base_simulation_spec(design),
    )
    return window._preflight_runner(
        window._project,
        design,
        spec,
        result=window._simulation_results.get(window._design_id),
    )


def show_preflight(
    window: MainWindow,
    *,
    dialog_service: type[PreflightDialog],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    if window._form_dirty:
        try:
            window._apply_fields()
        except Exception as exc:
            window._show_error(
                window._translator.t("error.invalid_design", message=window._validation_text(exc))
            )
            return
    report = window._preflight_report_for_current_design()
    if report is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    dialog = dialog_service(window._translator, report, window)
    dialog.exec()
    action = dialog.selected_action
    if action is not None:
        window._handle_preflight_action(action)


def _handle_preflight_action(
    window: MainWindow,
    action: PreflightAction,
    *,
    custom_parameters_type: type[CustomAntennaParameters],
) -> None:
    if action is PreflightAction.EDIT_LOADS:
        window.edit_loads()
        return
    if action is PreflightAction.EDIT_LINES:
        window.edit_transmission_lines()
        return
    if action is PreflightAction.EDIT_SUPPORTS:
        window.edit_installation_profile()
        return
    if action is PreflightAction.EDIT_CONSTRUCTION:
        window.edit_construction_record()
        return
    if action is PreflightAction.RUN_SIMULATION:
        window.simulate()
        return
    if action is PreflightAction.NONE:
        return
    if action is PreflightAction.EDIT_GEOMETRY:
        design = (
            window._project.design_by_id(window._design_id)
            if window._project is not None and window._design_id is not None
            else None
        )
        if design is not None and isinstance(design.parameters, custom_parameters_type):
            window.edit_custom_wires()
            return
    window._design_panel.setFocus()
    current = window._design_stack.currentWidget()
    if current is not None:
        current.setFocus()


def edit_construction_record(
    window: MainWindow,
    *,
    dialog_service: type[ConstructionRecordDialog],
) -> None:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    dialog = dialog_service(
        window._translator,
        window._unit_system,
        window._project.construction_record,
        window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    window._project = window._project.with_construction_record(
        dialog.record(),
        updated_at=utc_now(),
    )
    window._mark_project_dirty()
    window._last_status_key = "status.construction_record"
    window._update_title()
    window._update_actions()
    window._update_status_text()


def edit_bom_costs(
    window: MainWindow,
    *,
    dialog_service: type[BomCostsDialog],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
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
    dialog = dialog_service(
        window._translator,
        window._project,
        design,
        window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    record = dialog.result_bom_costs()
    if record == window._project.bom_costs:
        return
    window._project = window._project.with_bom_costs(
        record,
        updated_at=utc_now(),
    )
    window._mark_project_dirty()
    window._last_status_key = "status.bom_costs_saved"
    window._update_title()
    window._update_actions()
    window._update_status_text()


def show_construction_sheet(
    window: MainWindow,
    *,
    dialog_service: type[ConstructionDialog],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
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
    result = window._simulation_results.get(window._design_id)
    try:
        figure_image = window._geometry.construction_image()
        auxiliary_image = window._geometry.auxiliary_image()
        isometric_image = window._geometry.three_d_image()
        auxiliary_kind = window._geometry.auxiliary_view_kind()
    except OSError:
        figure_image = None
        auxiliary_image = None
        isometric_image = None
        auxiliary_kind = None
    try:
        figure_svg = window._geometry.construction_svg()
        auxiliary_svg = window._geometry.auxiliary_svg()
        isometric_svg = window._geometry.three_d_svg()
    except OSError:
        figure_svg = None
        auxiliary_svg = None
        isometric_svg = None
    dialog = dialog_service(
        window._translator,
        window._project,
        design,
        result,
        window,
        figure_image=figure_image,
        auxiliary_image=auxiliary_image,
        isometric_image=isometric_image,
        figure_svg=figure_svg,
        auxiliary_svg=auxiliary_svg,
        isometric_svg=isometric_svg,
        auxiliary_kind=auxiliary_kind,
        preflight=window._preflight_report_for_current_design(),
        display_units=DisplayUnits(window._unit_system, window._length_policy),
    )
    dialog.exec()
    window._workflow_construction_viewed.add(window._design_id)
    window._update_workflow_ui()
