# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Template switching, new-antenna creation, and design-variant actions."""

from __future__ import annotations

from dataclasses import replace
from typing import TYPE_CHECKING, Any, cast

from PySide6.QtWidgets import QDialog, QInputDialog, QMessageBox

from ..application.use_cases.add_design_variant import (
    AddDesignVariant,
    AddDesignVariantCommand,
)
from ..application.use_cases.delete_design_variant import (
    DeleteDesignVariant,
    DeleteDesignVariantCommand,
)
from ..application.use_cases.rename_design_variant import (
    RenameDesignVariant,
    RenameDesignVariantCommand,
)
from ..domain.antennas.dual_polarization_yagi import DualPolarizationYagiParameters
from ..domain.antennas.material_defaults import default_material_for_template
from ..domain.antennas.stacked_yagi import StackedYagiParameters
from ..domain.common.time import utc_now
from ..domain.design.band_plan import default_band_plan
from .catalog import CatalogContext, change_template_selection, new_antenna_selection
from .dialogs.antenna_catalog_dialog import AntennaCatalogDialog
from .template_identity import catalog_key_for

if TYPE_CHECKING:
    from .main_window import MainWindow


def change_template(
    window: MainWindow,
    *,
    catalog_service: type[AntennaCatalogDialog],
) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    if not window._maybe_save_changes():
        return
    design = window._project.design_by_id(window._design_id)
    catalog = catalog_service(
        window._translator,
        window,
        initial_key=catalog_key_for(design.parameters),
    )
    if catalog.exec() != QDialog.DialogCode.Accepted:
        return
    selected = catalog.selected_key()
    if selected is None:
        return
    try:
        change = change_template_selection(window._catalog_context(), selected)
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    if change is None:
        return
    parameters = change.parameters
    feed_line = change.feed_line
    if (
        selected == catalog_key_for(design.parameters)
        and type(parameters) is type(design.parameters)
        and hasattr(parameters, "material")
        and cast(Any, parameters).material == default_material_for_template(selected)
    ):
        if (
            isinstance(parameters, StackedYagiParameters)
            and isinstance(design.parameters, StackedYagiParameters)
        ) or (
            isinstance(parameters, DualPolarizationYagiParameters)
            and isinstance(design.parameters, DualPolarizationYagiParameters)
        ):
            parameters = replace(
                parameters,
                yagi=replace(
                    parameters.yagi,
                    material=design.parameters.yagi.material,
                ),
            )
        else:
            parameters = replace(
                parameters,
                material=cast(Any, design.parameters).material,
            )
    answer = QMessageBox.question(
        window,
        window._translator.t("dialog.change_template_title"),
        window._translator.t("dialog.change_template_message"),
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        QMessageBox.StandardButton.No,
    )
    if answer != QMessageBox.StandardButton.Yes:
        return
    try:
        band_line = feed_line if feed_line is not None else window._feed_line
        band_default = default_band_plan(
            parameters,
            high_impedance_feed_line=(
                band_line is not None and band_line.characteristic_impedance_ohm >= 300.0
            ),
        )
        updated_design = design.with_parameters(parameters).with_band_plan(band_default.plan)
        timestamp = utc_now()
        window._project = window._project.with_design(updated_design, updated_at=timestamp)
        if feed_line is not None:
            window._project = window._project.with_feed_line(
                feed_line,
                updated_at=timestamp,
            )
            window._feed_line = feed_line
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window._invalidate_design_result(window._design_id)
    window._mark_project_dirty()
    window._select_design(window._design_id)
    window._mark_starting_dimensions_pristine(parameters)
    window._last_status_key = "status.design_changed"
    window._update_title()
    window._update_actions()
    window._update_status_text()


def _catalog_context(window: MainWindow) -> CatalogContext:
    frequency_hz = None
    if window._project is not None and window._design_id is not None:
        frequency_hz = window._project.design_by_id(window._design_id).parameters.frequency_hz
    return CatalogContext(
        parent=window,
        translator=window._translator,
        unit_system=window._unit_system,
        solver=window._solver,
        matching_network=window._matching_network,
        current_frequency_hz=frequency_hz,
        current_feed_line=window._feed_line,
    )


def new_antenna_from_key(window: MainWindow, key: str) -> None:
    if not window._maybe_save_changes():
        return
    try:
        selection = new_antenna_selection(window._catalog_context(), key)
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    if selection is None:
        return
    window._create_project_from_parameters(
        selection.parameters,
        default_name=selection.default_name,
        feed_line=selection.feed_line,
        band_plan=selection.band_plan,
    )


def new_antenna(
    window: MainWindow,
    *,
    catalog_service: type[AntennaCatalogDialog],
) -> None:
    dialog = catalog_service(window._translator, window)
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return
    selected = dialog.selected_key()
    if selected is not None:
        window.new_antenna_from_key(selected)


def new_variant(window: MainWindow) -> None:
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
    source = window._project.design_by_id(window._design_id)
    default_name = window._unique_variant_name(
        window._translator.t("variant.copy_name", name=source.name)
    )
    name, accepted = QInputDialog.getText(
        window,
        window._translator.t("variant.new_title"),
        window._translator.t("variant.name"),
        text=default_name,
    )
    if not accepted:
        return
    try:
        updated = AddDesignVariant().execute(
            AddDesignVariantCommand(
                project=window._project,
                source_design_id=source.id,
                name=name,
            )
        )
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    new_id = updated.designs[-1].id
    window._project = updated
    window._mark_project_dirty()
    window._populate_variants(new_id)
    window._select_design(new_id)
    window._update_title()
    window._update_actions()


def rename_variant(window: MainWindow) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    design = window._project.design_by_id(window._design_id)
    name, accepted = QInputDialog.getText(
        window,
        window._translator.t("variant.rename_title"),
        window._translator.t("variant.name"),
        text=design.name,
    )
    if not accepted:
        return
    try:
        updated = RenameDesignVariant().execute(
            RenameDesignVariantCommand(
                project=window._project,
                design_id=design.id,
                name=name,
            )
        )
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window._project = updated
    window._mark_project_dirty()
    window._populate_variants(window._design_id)
    window._update_title()
    window._update_actions()


def delete_variant(window: MainWindow) -> None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return
    if len(window._project.designs) <= 1:
        window._show_error(window._translator.t("variant.last_cannot_delete"))
        return
    design = window._project.design_by_id(window._design_id)
    answer = QMessageBox.question(
        window,
        window._translator.t("variant.delete_title"),
        window._translator.t("variant.delete_confirm", name=design.name),
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        QMessageBox.StandardButton.No,
    )
    if answer != QMessageBox.StandardButton.Yes:
        return
    try:
        updated = DeleteDesignVariant().execute(
            DeleteDesignVariantCommand(
                project=window._project,
                design_id=design.id,
            )
        )
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window._invalidate_design_result(design.id)
    window._project = updated
    window._mark_project_dirty()
    new_id = updated.designs[0].id
    window._populate_variants(new_id)
    window._select_design(new_id)
    window._update_title()
    window._update_actions()
