# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Component, feed, installation-profile, and site-ground configuration workflows."""

from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtWidgets import QDialog

from ..domain.antennas.load import ParallelLoad
from ..domain.common.time import utc_now
from ..domain.design.feed_connection import feed_connection_detail
from ..reporting.design_summary import installation_profile_rows
from .dialogs.component_calculator_dialog import (
    CalculatorSeed,
    ComponentCalculatorDialog,
)
from .dialogs.feed_chain_dialog import FeedChainDialog
from .dialogs.feed_connection_dialog import FeedConnectionDialog
from .dialogs.installation_profile_dialog import InstallationProfileDialog
from .dialogs.materials_reference_dialog import MaterialsReferenceDialog
from .dialogs.site_ground_dialog import SiteGroundDialog
from .units import DisplayUnits

if TYPE_CHECKING:
    from .main_window import MainWindow


def show_component_calculators(
    window: MainWindow,
    *,
    dialog_service: type[ComponentCalculatorDialog],
) -> None:
    seed = CalculatorSeed()
    if window._project is not None and window._design_id is not None:
        design = window._project.design_by_id(window._design_id)
        loads = design.antenna.loads
        if loads:
            load = loads[0]
            seed = CalculatorSeed(
                tab=("trap" if isinstance(load, ParallelLoad) else "coil"),
                inductance_h=load.inductance_h or None,
                capacitance_f=load.capacitance_f or None,
                frequency_hz=design.parameters.frequency_hz,
            )
    dialog = dialog_service(
        window._translator,
        window._unit_system,
        seed=seed,
        parent=window,
    )
    dialog.exec()


def show_materials_reference(
    window: MainWindow,
    *,
    dialog_service: type[MaterialsReferenceDialog],
) -> None:
    dialog = dialog_service(
        window._translator,
        feed_line=window._feed_line,
        can_apply=window._project is not None,
        parent=window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    feed_line = dialog.result_feed_line()
    if feed_line is None:
        return
    window._feed_line = feed_line
    if window._project is not None:
        window._project = window._project.with_feed_line(
            feed_line,
            updated_at=utc_now(),
        )
        window._mark_project_dirty()
        window._update_title()
    window._refresh_feed_matching_summary()


def show_feed_chain_budget(
    window: MainWindow,
    *,
    dialog_service: type[FeedChainDialog],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    design = window._project.design_by_id(window._design_id)
    result = window._simulation_results.get(window._design_id)
    if result is None:
        window._show_error(window._translator.t("error.no_result"))
        return
    dialog = dialog_service(
        window._translator,
        window._project,
        design,
        result,
        window._unit_system,
        window,
    )
    dialog.exec()


def show_feed_connection(
    window: MainWindow,
    *,
    dialog_service: type[FeedConnectionDialog],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    design = window._project.design_by_id(window._design_id)
    detail = feed_connection_detail(
        design.parameters,
        design.antenna,
        current_balun=window._current_balun,
        feed_line=window._feed_line,
        balun_loss=window._balun_loss,
    )
    dialog_service(window._translator, detail, window).exec()


def _refresh_feed_matching_summary(window: MainWindow) -> None:
    parameters = None
    detail = None
    if window._project is not None and window._design_id is not None:
        design = window._project.design_by_id(window._design_id)
        parameters = design.parameters
        detail = feed_connection_detail(
            parameters,
            design.antenna,
            current_balun=window._current_balun,
            feed_line=window._feed_line,
            balun_loss=window._balun_loss,
        )
    window._endfed_form.set_project_matching_network(window._matching_network)
    window._feed_matching_summary.set_state(
        parameters,
        window._matching_network,
        window._feed_line,
        window._balun_loss,
        position=window._matching_network_position,
        current_balun=window._current_balun,
        feed_detail=detail,
    )


def edit_installation_profile(
    window: MainWindow,
    *,
    dialog_service: type[InstallationProfileDialog],
) -> None:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    dialog = dialog_service(
        window._translator,
        window._unit_system,
        window._project.installation_profiles,
        window._project.active_installation_profile_id,
        window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    window._project = window._project.with_installation_state(
        dialog.profiles(),
        dialog.active_profile_id(),
        updated_at=utc_now(),
    )
    window._mark_project_dirty()
    window._refresh_installation_summary()
    window._update_title()
    window._update_actions()
    window._last_status_key = "status.installation_profile"
    window._update_status_text()


def show_site_ground(
    window: MainWindow,
    *,
    dialog_service: type[SiteGroundDialog],
) -> None:
    if window._project is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    dialog = dialog_service(
        window._translator,
        DisplayUnits(window._unit_system, window._length_policy),
        window._project.site_ground,
        window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    profile = dialog.profile()
    if profile == window._project.site_ground:
        return
    window._project = window._project.with_site_ground(
        profile,
        updated_at=utc_now(),
    )
    window._simulation_results = {}
    window._band_analysis_results = {}
    window._selected_band_ids = {}
    window._last_result = None
    window._results.set_band_analysis(None)
    window._results.set_result(None)
    window._mark_project_dirty()
    window._update_title()
    window._update_actions()
    window._last_status_key = "status.site_ground_updated"
    window._update_status_text()


def _refresh_installation_summary(window: MainWindow) -> None:
    label = getattr(window, "_installation_label", None)
    button = getattr(window, "_installation_edit", None)
    if label is None or button is None:
        return
    profile = window._project.active_installation_profile if window._project is not None else None
    button.setText(
        window._translator.t("installation.edit" if profile is not None else "installation.add")
    )
    if profile is None:
        label.setText(window._translator.t("installation.none"))
        label.setToolTip(window._translator.t("installation.none_hint"))
        return
    rows = [
        row
        for row in installation_profile_rows(profile, labeler=window._translator.report)
        if row[0] != "Profile notes"
    ]
    text = " · ".join(f"{name}: {value}" for name, value in rows)
    label.setText(text)
    label.setToolTip(f"{text}\n\n{window._translator.t('help.section.installation')}")
