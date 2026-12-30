# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Geometry model, active-band, sweep, validation, and error helpers."""

from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtWidgets import QMessageBox

from ..domain.antennas.cobweb import CobwebParameters
from ..domain.antennas.design import AntennaDesignParameters
from ..domain.antennas.endfed import EndFedParameters, EndFedPreset
from ..domain.antennas.hexbeam import HexbeamParameters
from ..domain.antennas.j_pole import JPoleParameters
from ..domain.antennas.vertical import VerticalParameters
from ..domain.common.validation import Diagnostic, DomainValidationError
from ..domain.projects.project import DesignVariant
from .design_forms import FormBinding
from .widgets.geometry_view import GeometryView

if TYPE_CHECKING:
    from .main_window import MainWindow


def _on_sweep_mode_changed(
    window: MainWindow,
    _index: int,
) -> None:
    custom = window._sweep_mode.currentData() == "custom"
    if custom and not window._sweep_custom_initialized:
        window._initialize_sweep_from_template()
        window._sweep_custom_initialized = True
    window._update_sweep_controls()


def _update_sweep_controls(window: MainWindow) -> None:
    custom = window._sweep_mode.currentData() == "custom"
    for widget in (window._sweep_start, window._sweep_stop, window._sweep_points):
        widget.setEnabled(custom)


def _initialize_sweep_from_template(window: MainWindow) -> None:
    window._refresh_auto_sweep_display(force=True)


def _estimate_unavailable_message(
    window: MainWindow,
    parameters: AntennaDesignParameters,
) -> str:
    if isinstance(parameters, VerticalParameters) and parameters.loading_coil_enabled:
        return window._translator.t("design_from_frequency.unsupported_loaded_vertical")
    if isinstance(parameters, EndFedParameters) and parameters.preset is EndFedPreset.RANDOM_WIRE:
        return window._translator.t("design_from_frequency.unsupported_random_wire")
    if isinstance(parameters, EndFedParameters) and parameters.preset in {
        EndFedPreset.SHORTENED_80_10,
        EndFedPreset.SHORTENED_40_10,
    }:
        return window._translator.t("design_from_frequency.unsupported_loaded_endfed")
    return window._translator.t("design_from_frequency.unsupported")


def _on_hexbeam_active_band_changed(
    window: MainWindow,
    band: str,
) -> None:
    if isinstance(window._geometry, GeometryView):
        window._geometry.set_active_band(band)
    window._update_actions()


def _on_cobweb_active_band_changed(
    window: MainWindow,
    band: str,
) -> None:
    if isinstance(window._geometry, GeometryView):
        window._geometry.set_active_band(band)
    window._update_actions()


def _optimizer_hexbeam_band(
    window: MainWindow,
    parameters: AntennaDesignParameters | None,
) -> str | None:
    """Return the band a multi-band HexBeam optimizer should target."""

    if not isinstance(parameters, HexbeamParameters) or len(parameters.bands) <= 1:
        return None
    active = window._hexbeam_form.active_band()
    labels = {band.label.casefold(): band.label for band in parameters.bands}
    if active is not None and active.casefold() in labels:
        return labels[active.casefold()]
    return parameters.bands[0].label


def _set_geometry_model(
    window: MainWindow,
    design: DesignVariant,
) -> None:
    display_name = (
        design.parameters.template_name if isinstance(design.parameters, JPoleParameters) else None
    )
    active_band = (
        window._hexbeam_form.active_band()
        if isinstance(design.parameters, HexbeamParameters)
        else window._cobweb_form.active_band()
        if isinstance(design.parameters, CobwebParameters)
        else None
    )
    window._geometry.set_model(
        design.antenna,
        antenna_type=design.antenna_type,
        display_name=display_name,
        parameters=design.parameters,
        active_band=active_band,
    )
    window._height_combo.blockSignals(True)
    window._height_combo.setCurrentIndex(0)
    window._height_combo.blockSignals(False)


def _build_form_bindings(
    window: MainWindow,
) -> dict[type[AntennaDesignParameters], FormBinding]:
    """Return the parameter-type to editor binding from the form registry."""

    return {
        parameter_type: panel.binding for parameter_type, panel in window._form_registry.items()
    }


def _mark_project_dirty(
    window: MainWindow,
    *,
    design: bool = True,
) -> None:
    window._dirty = True
    if design:
        window._design_dirty = True
        window._autosave_pending = True
        if window._autosave_enabled:
            window._recovery_controller.schedule()


def _show_solver_policy_errors(
    window: MainWindow,
    errors: tuple[Diagnostic, ...],
) -> None:
    error = DomainValidationError(errors)
    window._show_error(
        window._translator.t("error.simulation", message=window._validation_text(error))
    )


def _validation_text(
    window: MainWindow,
    error: BaseException,
) -> str:
    from .validation_i18n import translate_validation_error

    return translate_validation_error(error, window._translator)


def _show_error(
    window: MainWindow,
    message: str,
    *,
    message_box: type[QMessageBox],
) -> None:
    message_box.critical(
        window,
        window._translator.t("app.title"),
        message,
    )
