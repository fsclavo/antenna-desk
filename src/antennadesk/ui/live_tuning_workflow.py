# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Live tuning, tuner-matchability, and About-dialog workflows."""

from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtWidgets import QMessageBox

from .. import __version__
from ..domain.antennas.design import AntennaDesignParameters
from ..domain.antennas.dimensions import managed_dimensions
from ..domain.common.time import utc_now
from ..domain.projects.project import DesignVariant
from .dialogs.live_tuning_dialog import LiveTuningDialog
from .dialogs.tuner_match_dialog import TunerMatchDialog
from .units import DisplayUnits

if TYPE_CHECKING:
    from .main_window import MainWindow


def show_live_tuning(
    window: MainWindow,
    *,
    dialog_service: type[LiveTuningDialog],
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
    dimensions = managed_dimensions(design.parameters)
    if not dimensions:
        window._show_error(window._translator.t("live.unsupported"))
        return
    dialog = dialog_service(
        window._translator,
        design.parameters,
        window._base_simulation_spec(design),
        window._solver,
        lambda parameters: window._apply_live_tuning(design, parameters),
        dimensions=dimensions,
        display_units=DisplayUnits(window._unit_system, window._length_policy),
        parent=window,
    )
    dialog.exec()


def _apply_live_tuning(
    window: MainWindow,
    design: DesignVariant,
    parameters: AntennaDesignParameters,
) -> None:
    if window._project is None or window._design_id is None:
        raise ValueError(window._translator.t("error.no_project"))
    if window._simulating:
        raise ValueError(window._translator.t("live.wait_simulation"))
    updated = design.with_parameters(parameters)
    window._project = window._project.with_design(updated, updated_at=utc_now())
    window._invalidate_design_result(window._design_id)
    window._mark_project_dirty()
    window._select_design(window._design_id)
    window._last_status_key = "status.design_changed"
    window._update_title()
    window._update_actions()
    window.simulate()


def show_tuner_matchability(
    window: MainWindow,
    *,
    dialog_service: type[TunerMatchDialog],
) -> None:
    if window._last_result is None:
        window._show_error(window._translator.t("error.no_result"))
        return
    dialog = dialog_service(window._translator, window._last_result, window)
    dialog.exec()


def show_about(window: MainWindow) -> None:
    QMessageBox.about(
        window,
        window._translator.t("app.title"),
        window._translator.t("app.about", version=__version__),
    )
