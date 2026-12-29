# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Apply edited form and custom-design fields into the current project."""

from __future__ import annotations

from dataclasses import replace
from typing import TYPE_CHECKING

from ..application.use_cases.update_dipole_design import (
    UpdateDipoleDesign,
    UpdateDipoleDesignCommand,
)
from ..domain.antennas.custom import CustomAntennaParameters
from ..domain.antennas.design import AntennaDesignParameters
from ..domain.antennas.load import LumpedLoad
from ..domain.antennas.transmission_line import TransmissionLine
from ..domain.common.time import utc_now
from ..domain.projects.project import DesignVariant, Project

if TYPE_CHECKING:
    from .main_window import MainWindow


def _commit_parameters(
    window: MainWindow,
    *,
    previous_design: DesignVariant,
    parameters: AntennaDesignParameters,
    project_name: str,
    loads_override: tuple[LumpedLoad, ...] | None,
    transmission_lines_override: tuple[TransmissionLine, ...] | None,
    attachments_changed: bool,
    refresh_attachments: bool,
    clear_last_result: bool,
) -> Project:
    """Apply one parameter edit and run the invariant post-edit updates."""

    project = window._project
    design_id = window._design_id
    if project is None or design_id is None:
        raise ValueError(window._translator.t("error.no_project"))
    updated = UpdateDipoleDesign().execute(
        UpdateDipoleDesignCommand(
            project=project,
            design_id=design_id,
            parameters=parameters,
            loads=loads_override,
            transmission_lines=transmission_lines_override,
        )
    )
    updated = replace(updated, name=project_name)
    window._project = updated
    design = updated.design_by_id(design_id)
    if parameters != previous_design.parameters or attachments_changed:
        window._invalidate_design_result(design_id)
        if clear_last_result:
            window._last_result = None
        window._results.set_result(None)
    if refresh_attachments:
        window._loads = design.antenna.loads
        window._transmission_lines = design.antenna.transmission_lines
    window._results.set_design(design)
    window._set_geometry_model(design)
    window._auto_select_view(design)
    window._project_name_updating = True
    window._project_name.setText(project_name)
    window._project_name_updating = False
    window._form_dirty = False
    window._mark_project_dirty()
    window._update_title()
    window._update_actions()
    window._update_height_control()
    return updated


def _apply_fields(window: MainWindow) -> Project:
    if window._project is None or window._design_id is None:
        raise ValueError(window._translator.t("error.no_project"))
    project_name = window._project_name.text().strip()
    if not project_name:
        raise ValueError("project name must not be empty")
    previous_design = window._project.design_by_id(window._design_id)
    loads_override = window._loads if window._loads != previous_design.antenna.loads else None
    transmission_lines_override = (
        window._transmission_lines
        if window._transmission_lines != previous_design.antenna.transmission_lines
        else None
    )
    attachments_changed = loads_override is not None or transmission_lines_override is not None
    if isinstance(previous_design.parameters, CustomAntennaParameters):
        design = previous_design
        if (
            design.antenna.loads != window._loads
            or design.antenna.transmission_lines != window._transmission_lines
        ):
            design = design.with_loads(window._loads).with_transmission_lines(
                window._transmission_lines
            )
            window._project = window._project.with_design(design, updated_at=utc_now())
        window._project = replace(window._project, name=project_name)
        if attachments_changed:
            window._invalidate_design_result(window._design_id)
            window._results.set_result(None)
        window._results.set_design(design)
        window._set_geometry_model(design)
        window._auto_select_view(design)
        window._form_dirty = False
        window._mark_project_dirty()
        window._update_title()
        window._update_actions()
        window._update_height_control()
        return window._project
    binding = window._form_bindings.get(type(previous_design.parameters))
    if binding is None:
        raise TypeError(f"no form binding for {type(previous_design.parameters).__name__}")
    parameters = binding.form.parameters()
    return window._commit_parameters(
        previous_design=previous_design,
        parameters=parameters,
        project_name=project_name,
        loads_override=loads_override,
        transmission_lines_override=transmission_lines_override,
        attachments_changed=attachments_changed,
        refresh_attachments=binding.refresh_attachments_on_apply,
        clear_last_result=binding.clear_last_result_on_apply,
    )


def apply_design(window: MainWindow) -> None:
    try:
        window._apply_fields()
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window._last_status_key = "status.design_changed"
    window._update_status_text()
