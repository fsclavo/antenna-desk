# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Simulation-spec assembly, budget fitting, and custom sweep/pattern controls."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import replace
from typing import TYPE_CHECKING

from ..application.discretization import resolve_model_quality
from ..application.pattern_planning import (
    fit_band_specs_to_budget,
    fit_spec_to_budget,
    snapshot_frequencies,
)
from ..application.pattern_resolution import DEFAULT_PATTERN_SNAPSHOT_COUNT
from ..application.simulation_specs import (
    CustomSweepOptions,
    build_typed_family_simulation_spec,
)
from ..domain.antennas.antenna import AntennaModel
from ..domain.antennas.cobweb import CobwebParameters
from ..domain.antennas.custom import CustomAntennaParameters
from ..domain.antennas.design import AntennaDesignParameters
from ..domain.antennas.dipole import DipoleParameters
from ..domain.antennas.folded_dipole import FoldedDipoleParameters
from ..domain.antennas.loop import LoopParameters
from ..domain.design.matching_resolution import resolve_matching_network
from ..domain.projects.project import DesignVariant
from ..domain.simulation.budget import PatternBudget
from ..domain.simulation.frequency import FrequencyPlan
from ..domain.simulation.spec import SimulationSpec
from .segmentation_planning import replanned_spec

if TYPE_CHECKING:
    from .main_window import MainWindow


def _base_simulation_spec(
    window: MainWindow,
    design: DesignVariant,
) -> SimulationSpec:
    model = window._simulation_model(design)
    spec = replace(
        window._family_simulation_spec(design),
        timeout_s=float(window._solver_timeout.value()),
    )
    return window._with_model_quality(model, spec)


def _simulation_model(
    window: MainWindow,
    design: DesignVariant,
) -> AntennaModel:
    """Return the model the solver should use for the current UI state."""

    if isinstance(design.parameters, CobwebParameters):
        return design.parameters.to_antenna(
            active_band=window._cobweb_form.active_band(),
        )
    return design.antenna


def _supports_extended_thin_wire_kernel(window: MainWindow) -> bool:
    if window._solver is None:
        return False
    try:
        return bool(window._solver.capabilities().supports_extended_thin_wire_kernel)
    except Exception:
        return False


def _with_model_quality(
    window: MainWindow,
    model: AntennaModel,
    spec: SimulationSpec,
) -> SimulationSpec:
    return resolve_model_quality(
        model,
        spec,
        supports_extended_kernel=window._supports_extended_thin_wire_kernel(),
    ).spec


def _with_project_chain(
    window: MainWindow,
    parameters: AntennaDesignParameters,
    spec: SimulationSpec,
) -> SimulationSpec:
    resolution = resolve_matching_network(parameters, window._matching_network)
    return replace(
        spec,
        feed_line=window._feed_line,
        matching_network=resolution.effective,
        matching_network_position=window._matching_network_position,
        matching_network_override=resolution.override_active,
        matching_network_origin=resolution.origin,
        balun_loss=window._balun_loss,
        site_ground=(
            window._project.site_ground if window._project is not None else spec.site_ground
        ),
    )


def _family_simulation_spec(
    window: MainWindow,
    design: DesignVariant,
) -> SimulationSpec:
    parameters = design.parameters
    if isinstance(parameters, (DipoleParameters, FoldedDipoleParameters, LoopParameters)):
        return window._form.simulation_spec()
    return window._typed_simulation_spec(
        parameters,
        active_cobweb_band=(
            window._cobweb_form.active_band() if isinstance(parameters, CobwebParameters) else None
        ),
    )


def _typed_simulation_spec(
    window: MainWindow,
    parameters: AntennaDesignParameters,
    *,
    active_hexbeam_band: str | None = None,
    active_cobweb_band: str | None = None,
) -> SimulationSpec:
    return build_typed_family_simulation_spec(
        parameters,
        pattern_step_deg=window._custom_pattern_step_deg,
        custom_sweep=window._custom_sweep_options(),
        active_hexbeam_band=active_hexbeam_band,
        active_cobweb_band=active_cobweb_band,
    )


def _candidate_spec_builder(
    window: MainWindow,
) -> Callable[[AntennaDesignParameters], SimulationSpec]:
    """Capture the current spec context for a worker-thread-safe builder."""

    pattern_step_deg = window._custom_pattern_step_deg
    custom_sweep = window._custom_sweep_options()
    timeout_s = float(window._solver_timeout.value())
    feed_line = window._feed_line
    project_matching = window._matching_network
    matching_position = window._matching_network_position
    balun_loss = window._balun_loss
    site_ground = window._project.site_ground if window._project is not None else None

    def build(parameters: AntennaDesignParameters) -> SimulationSpec:
        spec = build_typed_family_simulation_spec(
            parameters,
            pattern_step_deg=pattern_step_deg,
            custom_sweep=custom_sweep,
        )
        resolution = resolve_matching_network(parameters, project_matching)
        return replace(
            spec,
            timeout_s=timeout_s,
            feed_line=feed_line,
            matching_network=resolution.effective,
            matching_network_position=matching_position,
            matching_network_override=resolution.override_active,
            matching_network_origin=resolution.origin,
            balun_loss=balun_loss,
            site_ground=site_ground,
        )

    return build


def _custom_sweep_options(
    window: MainWindow,
) -> CustomSweepOptions:
    return CustomSweepOptions(
        enabled=window._custom_sweep.isChecked(),
        start_hz=window._custom_sweep_start.value() * 1_000_000.0,
        stop_hz=window._custom_sweep_stop.value() * 1_000_000.0,
        points=window._custom_sweep_points.value(),
    )


def _apply_sweep_override(
    window: MainWindow,
    design: DesignVariant,
    spec: SimulationSpec,
) -> SimulationSpec:
    if window._sweep_mode.currentData() != "custom":
        return spec
    start_hz = window._sweep_start.value() * 1_000_000.0
    stop_hz = window._sweep_stop.value() * 1_000_000.0
    if start_hz >= stop_hz:
        raise ValueError(window._translator.t("error.invalid_sweep"))
    plan = FrequencyPlan.sweep(start_hz, stop_hz, window._sweep_points.value())
    return window._replanned_spec(design, spec, plan)


def _replanned_spec(
    window: MainWindow,
    design: DesignVariant,
    spec: SimulationSpec,
    frequency_plan: FrequencyPlan,
) -> SimulationSpec:
    """Rebuild segmentation for a different band plan."""

    return replanned_spec(design, spec, frequency_plan)


def _fit_spec_to_budget(
    window: MainWindow,
    model: object,
    spec: SimulationSpec,
) -> SimulationSpec:
    """Choose pattern snapshots and the finest pattern step that fits."""

    from ..domain.antennas.antenna import AntennaModel

    if not isinstance(model, AntennaModel):
        window._pending_pattern_diagnostic = None
        return replace(spec, pattern_frequencies_hz=())
    plan = fit_spec_to_budget(
        model,
        spec,
        requested_step_deg=window._custom_run_pattern_step_deg,
        pattern_frequency_count=window._custom_pattern_frequency_count,
    )
    if plan.budget is not None:
        window._custom_last_budget = plan.budget
        window._show_custom_pattern_budget(plan.budget)
    window._pending_pattern_diagnostic = plan.diagnostic
    return plan.spec


def _fit_band_specs_to_budget(
    window: MainWindow,
    model: object,
    specs: tuple[SimulationSpec, ...],
) -> tuple[tuple[SimulationSpec, ...], PatternBudget | None]:
    from ..domain.antennas.antenna import AntennaModel

    if not isinstance(model, AntennaModel):
        return specs, None
    fitted, budget = fit_band_specs_to_budget(
        model,
        specs,
        requested_step_deg=window._custom_run_pattern_step_deg,
    )
    if budget is not None:
        window._custom_last_budget = budget
        window._show_custom_pattern_budget(budget)
    return fitted, budget


def _update_custom_sweep_controls(window: MainWindow) -> None:
    enabled = window._custom_sweep.isChecked()
    window._custom_sweep_start.setEnabled(enabled)
    window._custom_sweep_stop.setEnabled(enabled)
    window._custom_sweep_points.setEnabled(enabled)
    window._update_custom_pattern_status()


def _custom_pattern_changed(
    window: MainWindow,
    _index: int,
) -> None:
    value = window._custom_pattern_resolution.currentData()
    window._custom_run_pattern_step_deg = float(value) if isinstance(value, (int, float)) else None
    window._update_custom_pattern_status()


def _custom_pattern_frequency_changed(
    window: MainWindow,
    _index: int,
) -> None:
    value = window._custom_pattern_frequency_mode.currentData()
    window._custom_pattern_frequency_count = int(value) if isinstance(value, int) else None
    window._update_custom_pattern_status()


def _custom_pattern_frequencies(
    window: MainWindow,
    frequency_plan: FrequencyPlan,
    preferred_frequency_hz: float,
) -> tuple[float, ...]:
    return snapshot_frequencies(
        frequency_plan,
        preferred_frequency_hz=preferred_frequency_hz,
        count=window._custom_pattern_frequency_count,
    )


def _update_custom_pattern_status(window: MainWindow) -> None:
    if window._project is None or window._design_id is None:
        window._custom_pattern_status.setText("")
        return
    design = window._project.design_by_id(window._design_id)
    requested = (
        window._translator.t("custom.pattern_auto")
        if window._custom_run_pattern_step_deg is None
        else f"{window._custom_run_pattern_step_deg:g}°"
    )
    if not isinstance(design.parameters, CustomAntennaParameters):
        window._custom_pattern_status.setText("")
        return
    sweep_count = window._custom_sweep_points.value() if window._custom_sweep.isChecked() else 1
    pattern_count = 1
    if (
        window._custom_sweep.isChecked()
        and window._custom_sweep_start.value() < window._custom_sweep_stop.value()
        and sweep_count >= 2
    ):
        try:
            plan = FrequencyPlan.sweep(
                window._custom_sweep_start.value() * 1_000_000.0,
                window._custom_sweep_stop.value() * 1_000_000.0,
                sweep_count,
            )
            pattern_count = len(
                window._custom_pattern_frequencies(
                    plan,
                    design.parameters.frequency_hz,
                )
            )
        except ValueError:
            pattern_count = min(DEFAULT_PATTERN_SNAPSHOT_COUNT, sweep_count)
    window._custom_pattern_status.setText(
        window._translator.t(
            "custom.pattern_requested",
            value=requested,
            count=pattern_count,
            sweep=sweep_count,
        )
    )


def _show_custom_pattern_budget(
    window: MainWindow,
    budget: object,
) -> None:
    from ..domain.simulation.budget import PatternBudget

    if not isinstance(budget, PatternBudget):
        return
    size = budget.estimated_project_bytes / (1024.0 * 1024.0)
    if not budget.far_field_enabled:
        window._custom_pattern_status.setText(window._translator.t("custom.pattern_disabled"))
        return
    value = f"{budget.pattern_step_deg:g}°"
    if budget.reduced:
        requested = (
            window._translator.t("custom.pattern_auto")
            if window._custom_run_pattern_step_deg is None
            else f"{budget.requested_step_deg:g}°"
        )
        text = window._translator.t(
            "custom.pattern_reduced",
            value=value,
            requested=requested,
            patterns=budget.pattern_frequency_count,
            size=size,
        )
    else:
        text = window._translator.t(
            "custom.pattern_effective",
            value=value,
            patterns=budget.pattern_frequency_count,
            size=size,
        )
    window._custom_pattern_status.setText(text)
