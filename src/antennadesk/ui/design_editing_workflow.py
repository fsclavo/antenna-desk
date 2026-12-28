# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Custom-wire conversion, generator editing, reference library, and antenna advisor workflows."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from typing import TYPE_CHECKING, Any

from PySide6.QtWidgets import QDialog

from ..domain.antennas.custom import CustomAntennaParameters
from ..domain.antennas.inverted_l import InvertedLParameters
from ..domain.antennas.inverted_v import InvertedVParameters
from ..domain.antennas.magnetic_loop import MagneticLoopParameters
from ..domain.antennas.ocfd import OCFDParameters
from ..domain.antennas.scv import ScvParameters
from ..domain.antennas.vertical import VerticalParameters
from ..domain.antennas.yagi import YagiParameters
from ..domain.common.time import utc_now
from ..domain.design.band_plan import default_band_plan
from ..domain.projects.installation import InstallationSupport
from .dialogs.antenna_advisor_dialog import AntennaAdvisorDialog
from .dialogs.custom_antenna_dialog import CustomAntennaDialog
from .dialogs.reference_library_dialog import ReferenceLibraryDialog

if TYPE_CHECKING:
    from .main_window import MainWindow


def convert_to_custom_wires(window: MainWindow) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    design = window._project.design_by_id(window._design_id)
    if isinstance(design.parameters, CustomAntennaParameters):
        return
    try:
        parameters = CustomAntennaParameters(
            frequency_hz=design.parameters.frequency_hz,
            wires=design.antenna.wires,
            feed=design.antenna.feed,
            ground=design.antenna.environment.ground,
            loads=design.antenna.loads,
            transmission_lines=design.antenna.transmission_lines,
        )
        updated_design = design.with_parameters(parameters)
        window._project = window._project.with_design(updated_design, updated_at=utc_now())
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window._loads = updated_design.antenna.loads
    window._form_dirty = False
    window._mark_project_dirty()
    window._invalidate_design_result(window._design_id)
    window._results.set_result(None)
    window._results.set_design(updated_design)
    window._set_geometry_model(updated_design)
    window._design_stack.setCurrentWidget(window._custom_panel)
    window._update_custom_panel(updated_design)
    window._last_status_key = "status.design_changed"
    window._update_title()
    window._update_actions()
    window._update_status_text()


def edit_generator(
    window: MainWindow,
    *,
    dialog_services: Mapping[str, Callable[..., Any]],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    design = window._project.design_by_id(window._design_id)
    parameters = design.parameters
    if not isinstance(parameters, CustomAntennaParameters):
        return
    if parameters.generator_id == "inverted_v":
        dialog: Any = dialog_services["inverted_v"](
            window._translator,
            window._unit_system,
            window,
            parameters=InvertedVParameters.from_custom_parameters(parameters),
        )
    elif parameters.generator_id == "inverted_l":
        dialog = dialog_services["inverted_l"](
            window._translator,
            window._unit_system,
            window,
            parameters=InvertedLParameters.from_custom_parameters(parameters),
        )
    elif parameters.generator_id == "magnetic_loop":
        dialog = dialog_services["magnetic_loop"](
            window._translator,
            window._unit_system,
            window,
            parameters=MagneticLoopParameters.from_custom_parameters(parameters),
        )
    elif parameters.generator_id == "ocfd":
        dialog = dialog_services["ocfd"](
            window._translator,
            window._unit_system,
            window,
            parameters=OCFDParameters.from_custom_parameters(parameters),
        )
    elif parameters.generator_id == "yagi":
        dialog = dialog_services["yagi"](
            window._translator,
            window._unit_system,
            window,
            parameters=YagiParameters.from_custom_parameters(parameters),
        )
    elif parameters.generator_id == "vertical":
        dialog = dialog_services["vertical"](
            window._translator,
            window._unit_system,
            window,
            parameters=VerticalParameters.from_custom_parameters(parameters),
        )
    elif parameters.generator_id in {"half_square", "bobtail_curtain"}:
        dialog = dialog_services["scv"](
            window._translator,
            window._unit_system,
            window,
            parameters=ScvParameters.from_custom_parameters(parameters),
        )
    else:
        return
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    try:
        updated_design = design.with_parameters(dialog.result_parameters())
        window._project = window._project.with_design(updated_design, updated_at=utc_now())
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window._loads = updated_design.antenna.loads
    window._form_dirty = False
    window._mark_project_dirty()
    window._invalidate_design_result(window._design_id)
    window._results.set_result(None)
    window._results.set_design(updated_design)
    window._set_geometry_model(updated_design)
    window._design_stack.setCurrentWidget(window._custom_panel)
    window._update_custom_panel(updated_design)
    window._auto_select_view(updated_design)
    window._last_status_key = "status.design_changed"
    window._update_title()
    window._update_actions()
    window._update_status_text()


def edit_custom_wires(
    window: MainWindow,
    *,
    dialog_service: type[CustomAntennaDialog],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    design = window._project.design_by_id(window._design_id)
    if not isinstance(design.parameters, CustomAntennaParameters):
        window._show_error(window._translator.t("error.not_custom"))
        return
    dialog = dialog_service(
        window._translator,
        window._unit_system,
        design.parameters,
        window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    try:
        updated_design = design.with_parameters(dialog.result_parameters())
        window._project = window._project.with_design(updated_design, updated_at=utc_now())
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window._loads = updated_design.antenna.loads
    window._form_dirty = False
    window._mark_project_dirty()
    window._invalidate_design_result(window._design_id)
    window._results.set_result(None)
    window._results.set_design(updated_design)
    window._set_geometry_model(updated_design)
    window._update_custom_panel(updated_design)
    window._update_title()
    window._update_actions()


def show_reference_library(
    window: MainWindow,
    *,
    dialog_service: type[ReferenceLibraryDialog],
) -> None:
    if not window._maybe_save_changes():
        return
    dialog = dialog_service(window._translator, window)
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    reference = dialog.selected_reference()
    if reference is None:
        return
    try:
        band_default = default_band_plan(reference.parameters)
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    created = window._create_project_from_parameters(
        reference.parameters,
        default_name=window._translator.t(reference.project_name_key),
        band_plan=band_default.plan,
        description=window._translator.t(
            "reference.library.project_description",
            published=window._translator.t(reference.published_key),
        ),
    )
    if not created:
        return
    window._last_status_key = "status.reference_opened"
    window._update_status_text()
    if dialog.simulate_after_open() and window._solver is not None:
        window.simulate()


def show_antenna_advisor(
    window: MainWindow,
    *,
    dialog_service: type[AntennaAdvisorDialog],
) -> None:
    if not window._maybe_save_changes():
        return
    profile = window._project.active_installation_profile if window._project is not None else None
    dialog = dialog_service(
        window._translator,
        window._unit_system,
        initial_height_m=(profile.available_height_m if profile is not None else None),
        initial_width_m=(profile.available_width_m if profile is not None else None),
        portable=(profile is not None and profile.support is InstallationSupport.PORTABLE),
        parent=window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    selected = dialog.selected_catalog_key()
    if selected is not None:
        window.new_antenna_from_key(selected)
