# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Frequency-first estimation and explicit geometry-scaling workflows."""

from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtWidgets import QDialog

from ..domain.common.time import utc_now
from ..domain.design.estimators import supports_estimation
from ..domain.design.frequency_scale import (
    UnsupportedFrequencyScaleError,
    scaled_to_frequency,
    supports_frequency_scaling,
)
from ..domain.optimization.registry import optimizer_availability
from ..domain.projects.project import DesignProvenance
from .dialogs.design_from_frequency_dialog import DesignFromFrequencyDialog
from .dialogs.scale_frequency_dialog import ScaleFrequencyDialog

if TYPE_CHECKING:
    from .main_window import MainWindow


def design_from_frequency(
    window: MainWindow,
    *,
    dialog_service: type[DesignFromFrequencyDialog],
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
    if not supports_estimation(design.parameters):
        window._show_error(window._estimate_unavailable_message(design.parameters))
        return
    optimizer_available = optimizer_availability(design.parameters).available
    dialog = dialog_service(
        window._translator,
        window._unit_system,
        initial_parameters=design.parameters,
        can_refine=window._solver is not None and optimizer_available,
        parent=window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    try:
        estimate = dialog.estimated_estimate()
        parameters = window._preserve_estimate_context(
            design.parameters,
            estimate.parameters,
        )
        provenance = DesignProvenance(
            method_id=estimate.method_id,
            confidence=estimate.confidence.value,
            assumptions=estimate.assumptions,
            warnings=estimate.warnings,
            tolerance_m=estimate.tolerance_m,
            source_ids=estimate.source_ids,
        )
        updated_design = design.with_parameters(parameters, provenance=provenance)
        window._project = window._project.with_design(updated_design, updated_at=utc_now())
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window._invalidate_design_result(window._design_id)
    window._mark_project_dirty()
    window._select_design(window._design_id)
    window._mark_starting_dimensions_pristine(parameters)
    window._last_status_key = "status.design_estimated"
    window._update_title()
    window._update_actions()
    window._update_status_text()
    refine_requested = getattr(dialog, "refine_requested", lambda: False)()
    if refine_requested and window._solver is not None and optimizer_available:
        window._open_refinement_for_current_design()


def scale_geometry_to_frequency(
    window: MainWindow,
    *,
    dialog_service: type[ScaleFrequencyDialog],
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
    if not supports_frequency_scaling(design.parameters):
        window._show_error(window._translator.t("scale_frequency.unsupported"))
        return
    dialog = dialog_service(
        window._translator,
        design.parameters.frequency_hz,
        window,
    )
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    try:
        parameters = scaled_to_frequency(
            design.parameters,
            dialog.target_frequency_hz(),
        )
        updated_design = design.with_parameters(parameters)
        window._project = window._project.with_design(updated_design, updated_at=utc_now())
    except (UnsupportedFrequencyScaleError, ValueError, TypeError) as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window._invalidate_design_result(window._design_id)
    window._mark_project_dirty()
    window._select_design(window._design_id)
    window._last_status_key = "status.frequency_scaled"
    window._update_title()
    window._update_actions()
    window._update_status_text()
