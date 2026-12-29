# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Feed-line, matching-network, balun-loss, and current-balun workflows."""

from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtWidgets import QDialog, QMessageBox

from ..domain.antennas.matching_network import (
    MatchingNetwork,
    MatchingNetworkPosition,
    design_l_network,
    design_pi_network,
    design_t_network,
)
from ..domain.common.time import utc_now
from ..domain.design.matching_design import (
    MatchingNetworkDesign,
    matching_network_design_from_frequency,
)
from ..domain.design.matching_resolution import resolve_matching_network
from .dialogs.balun_loss_dialog import BalunLossDialog
from .dialogs.feed_line_dialog import FeedLineDialog
from .dialogs.matching_network_dialog import MatchingNetworkDialog

if TYPE_CHECKING:
    from .main_window import MainWindow


def configure_feed_line(
    window: MainWindow,
    *,
    dialog_service: type[FeedLineDialog],
) -> None:
    dialog = dialog_service(
        window._translator,
        window._unit_system,
        window._feed_line,
        window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    window._feed_line = dialog.result_feed_line()
    if window._project is not None:
        window._project = window._project.with_feed_line(
            window._feed_line,
            updated_at=utc_now(),
        )
        window._mark_project_dirty()
        window._update_title()
    window._refresh_feed_matching_summary()


def _current_matching_network_point(window: MainWindow) -> MatchingNetworkDesign | None:
    result = window._last_result
    if (
        result is None
        or window._project is None
        or window._design_id is None
        or not result.frequencies
    ):
        return None
    design = window._project.design_by_id(window._design_id)
    target_hz = design.parameters.frequency_hz
    frequency = min(
        result.frequencies,
        key=lambda item: abs(item.frequency_hz - target_hz),
    )
    return matching_network_design_from_frequency(frequency, result.spec)


def _design_endfed_matching_network(window: MainWindow) -> None:
    point = window._current_matching_network_point()
    if point is None:
        QMessageBox.information(
            window,
            window._translator.t("app.title"),
            window._translator.t("endfed.design_matching_no_result"),
        )
        return
    topology = window._endfed_form.design_matching_topology()
    loaded_q = window._endfed_form.design_matching_loaded_q() or None
    network: MatchingNetwork | None
    if topology == "pi":
        network = design_pi_network(
            point.load_impedance_ohm,
            point.frequency_hz,
            source_impedance_ohm=point.source_impedance_ohm,
            loaded_q=loaded_q,
        )
    elif topology == "t":
        network = design_t_network(
            point.load_impedance_ohm,
            point.frequency_hz,
            source_impedance_ohm=point.source_impedance_ohm,
            loaded_q=loaded_q,
        )
    else:
        network = design_l_network(
            point.load_impedance_ohm,
            point.frequency_hz,
            source_impedance_ohm=point.source_impedance_ohm,
        )
    if network is None:
        QMessageBox.information(
            window,
            window._translator.t("app.title"),
            window._translator.t("endfed.design_matching_no_solution"),
        )
        return
    window._endfed_form.set_design_matching_network(network)
    QMessageBox.information(
        window,
        window._translator.t("app.title"),
        window._translator.t("endfed.design_matching_populated"),
    )


def configure_matching_network(
    window: MainWindow,
    *,
    dialog_service: type[MatchingNetworkDialog],
) -> None:
    frequency_hz = 14_100_000.0
    parameters = None
    if window._project is not None and window._design_id is not None:
        parameters = window._project.design_by_id(window._design_id).parameters
        frequency_hz = parameters.frequency_hz
    internal_matching_active = False
    if parameters is not None:
        internal_matching_active = (
            resolve_matching_network(parameters, window._matching_network).internal is not None
        )
    dialog = dialog_service(
        window._translator,
        window._matching_network,
        window,
        frequency_hz=frequency_hz,
        internal_matching_active=internal_matching_active,
        design=window._matching_network_design,
        current_point=window._current_matching_network_point(),
        position=window._matching_network_position,
    )
    result = dialog.exec()
    if window._design_id is not None:
        window._workflow_reviewed_swr.add(window._design_id)
        window._update_workflow_ui()
    if result != QDialog.DialogCode.Accepted:
        return
    network = dialog.result_network()
    position = getattr(
        dialog,
        "position",
        lambda: window._matching_network_position,
    )()
    window._set_matching_network(
        network,
        dialog.result_design() if network is not None else None,
        position,
    )


def create_matching_network_from_point(
    window: MainWindow,
    point: object,
    *,
    dialog_service: type[MatchingNetworkDialog],
) -> None:
    if not isinstance(point, MatchingNetworkDesign):
        return
    if window._matching_network is not None:
        answer = QMessageBox.question(
            window,
            window._translator.t("matching_network.replace_title"),
            window._translator.t("matching_network.replace_question"),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
    parameters = None
    if window._project is not None and window._design_id is not None:
        parameters = window._project.design_by_id(window._design_id).parameters
    internal_matching_active = False
    if parameters is not None:
        internal_matching_active = (
            resolve_matching_network(parameters, window._matching_network).internal is not None
        )
    if internal_matching_active:
        answer = QMessageBox.question(
            window,
            window._translator.t("matching_network.efhw_override_title"),
            window._translator.t("matching_network.efhw_override_question"),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
    dialog = dialog_service(
        window._translator,
        window._matching_network,
        window,
        frequency_hz=point.frequency_hz,
        internal_matching_active=internal_matching_active,
        design=point,
        current_point=point,
        position=window._matching_network_position,
    )
    result = dialog.exec()
    if window._design_id is not None:
        window._workflow_reviewed_swr.add(window._design_id)
        window._update_workflow_ui()
    if result != QDialog.DialogCode.Accepted:
        return
    network = dialog.result_network()
    position = getattr(
        dialog,
        "position",
        lambda: window._matching_network_position,
    )()
    window._set_matching_network(
        network,
        dialog.result_design() if network is not None else None,
        position,
    )


def remove_matching_network(window: MainWindow) -> None:
    if window._matching_network is None:
        return
    answer = QMessageBox.question(
        window,
        window._translator.t("feed_matching.remove_title"),
        window._translator.t("feed_matching.remove_question"),
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        QMessageBox.StandardButton.No,
    )
    if answer != QMessageBox.StandardButton.Yes:
        return
    window._set_matching_network(None, None)


def _set_matching_network(
    window: MainWindow,
    network: MatchingNetwork | None,
    design: MatchingNetworkDesign | None,
    position: MatchingNetworkPosition | None = None,
) -> None:
    window._matching_network = network
    if position is not None:
        window._matching_network_position = MatchingNetworkPosition(position)
    window._matching_network_design = design if network is not None else None
    if window._project is not None:
        timestamp = utc_now()
        window._project = window._project.with_matching_network(
            network,
            position=window._matching_network_position,
            updated_at=timestamp,
        ).with_matching_network_design(
            window._matching_network_design,
            updated_at=timestamp,
        )
        window._mark_project_dirty()
        window._update_title()
    window._refresh_feed_matching_summary()


def configure_balun_loss(
    window: MainWindow,
    *,
    dialog_service: type[BalunLossDialog],
) -> None:
    dialog = dialog_service(
        window._translator,
        window,
        balun_loss=window._balun_loss,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    window._balun_loss = dialog.result_balun_loss()
    if window._project is not None:
        window._project = window._project.with_balun_loss(
            window._balun_loss,
            updated_at=utc_now(),
        )
        window._mark_project_dirty()
        window._update_title()
    window._refresh_feed_matching_summary()


def set_current_balun(
    window: MainWindow,
    installed: bool,
) -> None:
    installed = bool(installed)
    if installed == window._current_balun:
        return
    window._current_balun = installed
    if window._project is not None:
        window._project = window._project.with_current_balun(
            installed,
            updated_at=utc_now(),
        )
        window._mark_project_dirty()
        window._update_title()
    window._refresh_feed_matching_summary()
