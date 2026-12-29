# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Family, length, synthesis, and element optimization workflows."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import replace
from typing import TYPE_CHECKING, Any

from ..application.ports.antenna_solver import AntennaSolver
from ..application.solver_policy import solver_policy_errors
from ..domain.antennas.custom import CustomAntennaParameters
from ..domain.antennas.design import with_primary_dimension
from ..domain.antennas.dipole import DipoleParameters
from ..domain.antennas.fan_dipole import FanDipoleParameters
from ..domain.antennas.folded_dipole import FoldedDipoleParameters
from ..domain.antennas.hexbeam import HexbeamParameters
from ..domain.antennas.inverted_v import InvertedVParameters
from ..domain.antennas.j_pole import JPoleParameters
from ..domain.antennas.loop import LoopParameters
from ..domain.antennas.moxon import MoxonParameters
from ..domain.antennas.ocfd import OCFDParameters
from ..domain.antennas.ringo import RingoParameters
from ..domain.antennas.stacked_yagi import (
    StackedYagiFeedMode,
    StackedYagiParameters,
)
from ..domain.antennas.vertical import VerticalParameters
from ..domain.antennas.yagi import YagiParameters
from ..domain.common.time import utc_now
from ..domain.design.band_plan import operating_frequencies_for
from ..domain.optimization.registry import optimizer_availability
from ..domain.optimization.summary import OptimizationMode
from ..domain.projects.project import DesignVariant
from .dialogs.family_optimization_dialog import BandPlanSource
from .optimization_adapters import adapter_for
from .template_identity import label_key_for

if TYPE_CHECKING:
    from .main_window import MainWindow


def _prepare_optimization(
    window: MainWindow,
    *,
    apply_form: bool = True,
) -> tuple[DesignVariant, AntennaSolver] | None:
    if window._project is None or window._design_id is None:
        window._show_error(window._translator.t("error.no_project"))
        return None
    if window._solver is None:
        window._show_error(window._translator.t("error.solver"))
        return None
    if apply_form and window._form_dirty:
        try:
            window._apply_fields()
        except Exception as exc:
            window._show_error(
                window._translator.t("error.invalid_design", message=window._validation_text(exc))
            )
            return None
    return window._project.design_by_id(window._design_id), window._solver


def optimize_current_design(
    window: MainWindow,
    *,
    run_dialog_service: Callable[..., Any],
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
    band_plan = window._current_band_plan(design)
    operating_frequencies = operating_frequencies_for(design.parameters, band_plan)
    hexbeam_band = window._optimizer_hexbeam_band(design.parameters)
    availability = optimizer_availability(design.parameters, hexbeam_band=hexbeam_band)
    if availability.descriptor is None:
        window._show_error(
            window._translator.t(
                availability.reason_key or "optimize.unavailable.unsupported",
                **availability.reason_values,
            )
        )
        return
    adapter = adapter_for(design.parameters)
    if adapter is None:
        window._show_error(window._translator.t("optimize.unavailable.unsupported"))
        return
    target_band_label: str | None = None
    band_edges_hz = window._optimizer_band_edges(design)
    band_plan_source = BandPlanSource.CURRENT_PLAN if band_edges_hz else BandPlanSource.FALLBACK
    band_plan_bands = len(band_plan.selections)
    target_model = design.antenna
    if isinstance(design.parameters, HexbeamParameters) and hexbeam_band is not None:
        target = next(
            (
                band
                for band in design.parameters.bands
                if band.label.casefold() == hexbeam_band.casefold()
            ),
            None,
        )
        if target is not None:
            base_spec = window._typed_simulation_spec(
                design.parameters,
                active_hexbeam_band=hexbeam_band,
            )
            target_model = design.parameters.to_antenna(active_band=hexbeam_band)
            operating_frequencies = (target.frequency_hz,)
            band_edges_hz = ()
            band_plan_source = BandPlanSource.FALLBACK
            band_plan_bands = 0
            target_band_label = window._translator.t(f"hexbeam.band.{hexbeam_band}")
        else:
            base_spec = adapter.simulation_spec(window, design.parameters)
    else:
        base_spec = adapter.simulation_spec(window, design.parameters)
    base_spec = replace(
        base_spec,
        timeout_s=float(window._solver_timeout.value()),
    )
    base_spec = window._with_model_quality(target_model, base_spec)
    base_spec = window._with_project_chain(design.parameters, base_spec)
    policy_errors = solver_policy_errors(target_model, base_spec, window._solver)
    if policy_errors:
        window._show_solver_policy_errors(policy_errors)
        return
    choice = run_dialog_service(
        window,
        window._translator,
        window._unit_system,
        window._solver,
        availability.descriptor,
        base_spec,
        topology_label=window._translator.t(label_key_for(design.parameters)),
        target_band_label=target_band_label,
        band_edges_hz=band_edges_hz,
        band_plan_source=band_plan_source,
        band_plan_bands=band_plan_bands,
        operating_frequencies_hz=operating_frequencies,
        last_summary=design.optimization_summary,
        candidate_spec_builder=(
            window._candidate_spec_builder()
            if isinstance(design.parameters, StackedYagiParameters)
            and design.parameters.feed.mode is StackedYagiFeedMode.WILKINSON
            else None
        ),
    )
    if choice is None:
        return
    selected, result = choice
    try:
        adapter.apply_parameters(window, selected)
        window._form_dirty = True
        window._apply_fields()
        if result is not None and result.summary is not None:
            current = window._project.design_by_id(window._design_id)
            window._project = window._project.with_design(
                current.with_optimization_summary(result.summary),
                updated_at=utc_now(),
            )
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    updated_design = window._project.design_by_id(window._design_id)
    summary = result.summary if result is not None else None
    if (
        summary is not None
        and summary.mode in {OptimizationMode.BAND_AWARE, OptimizationMode.ROBUST}
        and band_plan
    ):
        window._start_band_analysis(updated_design, band_plan)
    else:
        window.simulate()


def _optimizer_band_edges(
    window: MainWindow,
    design: DesignVariant,
) -> tuple[float, ...]:
    plan = window._current_band_plan(design)
    edges: list[float] = []
    for selection in plan.selections:
        edges.extend(
            (
                selection.band.start_hz,
                selection.band.center_hz,
                selection.band.stop_hz,
            )
        )
    return tuple(dict.fromkeys(edges))


def optimize_length(
    window: MainWindow,
    *,
    run_service: Callable[..., Any],
) -> None:
    prepared = window._prepare_optimization()
    if prepared is None:
        return
    design, solver = prepared
    if isinstance(
        design.parameters,
        (DipoleParameters, FoldedDipoleParameters, LoopParameters),
    ):
        base_spec = window._form.simulation_spec()
    else:
        base_spec = window._typed_simulation_spec(design.parameters)
    base_spec = replace(
        base_spec,
        timeout_s=float(window._solver_timeout.value()),
    )
    base_spec = window._with_project_chain(design.parameters, base_spec)
    dimension = run_service(
        window,
        window._translator,
        window._unit_system,
        solver,
        design.parameters,
        base_spec,
    )
    if dimension is None:
        return
    try:
        parameters = with_primary_dimension(design.parameters, dimension)
        adapter = adapter_for(parameters)
        if adapter is not None:
            adapter.apply_parameters(window, parameters)
        else:
            window._form.set_parameters(parameters, reset_sweep=False)
        window._form_dirty = True
        window._apply_fields()
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window.simulate()


def synthesize_dimensions(
    window: MainWindow,
    *,
    run_service: Callable[..., Any],
) -> None:
    prepared = window._prepare_optimization()
    if prepared is None:
        return
    design, solver = prepared
    if not isinstance(design.parameters, (OCFDParameters, JPoleParameters)):
        return
    synthesis_spec = replace(
        window._typed_simulation_spec(design.parameters),
        timeout_s=float(window._solver_timeout.value()),
    )
    synthesis_spec = window._with_project_chain(design.parameters, synthesis_spec)
    selected = run_service(
        window,
        window._translator,
        window._unit_system,
        solver,
        design.parameters,
        synthesis_spec,
    )
    if selected is None:
        return
    adapter = adapter_for(selected)
    if adapter is None:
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
    window.simulate()


def optimize_yagi_elements(
    window: MainWindow,
    *,
    optimize_service: Callable[..., Any],
) -> None:
    prepared = window._prepare_optimization()
    if prepared is None:
        return
    design, solver = prepared
    if not isinstance(design.parameters, YagiParameters):
        return
    base_spec = window._with_project_chain(
        design.parameters,
        window._typed_simulation_spec(design.parameters),
    )
    policy_errors = solver_policy_errors(design.antenna, base_spec, solver)
    if policy_errors:
        window._show_solver_policy_errors(policy_errors)
        return
    selected = optimize_service(
        window,
        window._translator,
        window._unit_system,
        solver,
        design.parameters,
        base_spec,
    )
    if selected is None:
        return
    try:
        window._yagi_form.set_parameters(selected)
        window._form_dirty = True
        window._apply_fields()
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window.simulate()


def optimize_fan_dipole_elements(
    window: MainWindow,
    *,
    optimize_service: Callable[..., Any],
) -> None:
    prepared = window._prepare_optimization()
    if prepared is None:
        return
    design, solver = prepared
    if not isinstance(design.parameters, FanDipoleParameters):
        return
    base_spec = window._with_project_chain(
        design.parameters,
        window._typed_simulation_spec(design.parameters),
    )
    selected = optimize_service(
        window,
        window._translator,
        window._unit_system,
        solver,
        design.parameters,
        base_spec,
        selected_band_id=window._selected_band_ids.get(design.id),
    )
    if selected is None:
        return
    try:
        window._fan_dipole_form.set_parameters(selected)
        window._form_dirty = True
        window._apply_fields()
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window.simulate()


def optimize_moxon_elements(
    window: MainWindow,
    *,
    optimize_service: Callable[..., Any],
) -> None:
    prepared = window._prepare_optimization()
    if prepared is None:
        return
    design, solver = prepared
    if not isinstance(design.parameters, MoxonParameters):
        return
    base_spec = window._with_project_chain(
        design.parameters,
        window._typed_simulation_spec(design.parameters),
    )
    selected = optimize_service(
        window,
        window._translator,
        window._unit_system,
        solver,
        design.parameters,
        base_spec,
    )
    if selected is None:
        return
    try:
        window._moxon_form.set_parameters(selected)
        window._form_dirty = True
        window._apply_fields()
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return
    window.simulate()


def optimize_loop_elements(
    window: MainWindow,
    *,
    optimize_service: Callable[..., Any],
) -> None:
    prepared = window._prepare_optimization(apply_form=False)
    if prepared is None:
        return
    design, solver = prepared
    if not isinstance(design.parameters, LoopParameters):
        return
    base_spec = window._with_project_chain(
        design.parameters,
        window._form.simulation_spec(),
    )
    selected = optimize_service(
        window,
        window._translator,
        window._unit_system,
        solver,
        design.parameters,
        base_spec,
    )
    if selected is None:
        return
    window._form.set_parameters(selected, reset_sweep=False)
    window._form_dirty = True
    window._apply_fields()
    window.simulate()


def optimize_vertical_elements(
    window: MainWindow,
    *,
    optimize_service: Callable[..., Any],
) -> None:
    prepared = window._prepare_optimization(apply_form=False)
    if prepared is None:
        return
    design, solver = prepared
    if not isinstance(design.parameters, VerticalParameters):
        return
    base_spec = window._with_project_chain(
        design.parameters,
        window._typed_simulation_spec(design.parameters),
    )
    selected = optimize_service(
        window,
        window._translator,
        window._unit_system,
        solver,
        design.parameters,
        base_spec,
    )
    if selected is None:
        return
    window._vertical_form.set_parameters(selected)
    window._form_dirty = True
    window._apply_fields()
    window.simulate()


def optimize_inverted_v_elements(
    window: MainWindow,
    *,
    optimize_service: Callable[..., Any],
) -> None:
    prepared = window._prepare_optimization(apply_form=False)
    if prepared is None:
        return
    design, solver = prepared
    if not isinstance(design.parameters, InvertedVParameters):
        return
    base_spec = window._with_project_chain(
        design.parameters,
        window._typed_simulation_spec(design.parameters),
    )
    selected = optimize_service(
        window,
        window._translator,
        window._unit_system,
        solver,
        design.parameters,
        base_spec,
    )
    if selected is None:
        return
    window._inverted_v_form.set_parameters(selected)
    window._form_dirty = True
    window._apply_fields()
    window.simulate()


def optimize_ringo_elements(
    window: MainWindow,
    *,
    optimize_service: Callable[..., Any],
) -> None:
    prepared = window._prepare_optimization(apply_form=False)
    if prepared is None:
        return
    design, solver = prepared
    if not isinstance(design.parameters, RingoParameters):
        return
    base_spec = window._with_project_chain(
        design.parameters,
        window._typed_simulation_spec(design.parameters),
    )
    selected = optimize_service(
        window,
        window._translator,
        window._unit_system,
        solver,
        design.parameters,
        base_spec,
    )
    if selected is None:
        return
    window._ringo_form.set_parameters(selected)
    window._form_dirty = True
    window._apply_fields()
    window.simulate()


def optimize_zs6bkw_elements(
    window: MainWindow,
    *,
    optimize_service: Callable[..., Any],
) -> None:
    prepared = window._prepare_optimization(apply_form=False)
    if prepared is None:
        return
    design, solver = prepared
    parameters = design.parameters
    if not isinstance(parameters, CustomAntennaParameters) or parameters.generator_id != "zs6bkw":
        return
    base_spec = window._with_project_chain(
        parameters,
        window._typed_simulation_spec(parameters),
    )
    selected = optimize_service(
        window,
        window._translator,
        window._unit_system,
        solver,
        parameters,
        base_spec,
    )
    if selected is None:
        return
    if window._project is None:
        return
    updated = design.with_parameters(selected)
    window._project = window._project.with_design(updated, updated_at=utc_now())
    window._loads = updated.antenna.loads
    window._form_dirty = False
    window._mark_project_dirty()
    window._invalidate_design_result(window._design_id)
    window._results.set_result(None)
    window._results.set_design(updated)
    window._set_geometry_model(updated)
    window._design_stack.setCurrentWidget(window._custom_panel)
    window._update_custom_panel(updated)
    window._auto_select_view(updated)
    window._update_title()
    window._update_actions()
    window.simulate()
