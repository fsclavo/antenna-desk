# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Exhaustive Apply Best UI adapter behavior for every supported family."""

from __future__ import annotations

from dataclasses import replace

import pytest
from main_window_support import use_parameters

from antennadesk.domain.antennas.design import AntennaDesignParameters
from antennadesk.domain.antennas.dual_polarization_yagi import (
    DualPolarizationYagiParameters,
)
from antennadesk.domain.antennas.stacked_yagi import StackedYagiParameters
from antennadesk.domain.antennas.trapped_vertical import TrappedVerticalParameters
from antennadesk.domain.optimization.registry import SUPPORTED_OPTIMIZER_TYPES
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.ui.main_window import MainWindow
from antennadesk.ui.optimization_adapters import adapter_for
from support.family_factories import PARAMETER_FACTORIES


def _perturbed(parameters: AntennaDesignParameters) -> tuple[AntennaDesignParameters, str]:
    if isinstance(parameters, DualPolarizationYagiParameters):
        return replace(parameters, spacing_m=parameters.spacing_m + 0.02), "spacing_m"
    if isinstance(parameters, StackedYagiParameters):
        return replace(parameters, spacing_m=parameters.spacing_m + 0.2), "spacing_m"
    if isinstance(parameters, TrappedVerticalParameters):
        return (
            replace(parameters, radiator_height_m=parameters.radiator_height_m + 0.2),
            "radiator_height_m",
        )
    return replace(parameters, frequency_hz=parameters.frequency_hz + 100_000.0), "frequency_hz"


def test_every_supported_adapter_builds_spec_and_applies_perturbed_parameters(
    window: MainWindow,
) -> None:
    assert set(SUPPORTED_OPTIMIZER_TYPES) <= set(PARAMETER_FACTORIES)

    for parameter_type in sorted(SUPPORTED_OPTIMIZER_TYPES, key=lambda item: item.__name__):
        parameters = PARAMETER_FACTORIES[parameter_type]()
        use_parameters(window, parameters)
        adapter = adapter_for(parameters)
        assert adapter is not None, parameter_type.__name__

        spec = adapter.simulation_spec(window, parameters)
        assert isinstance(spec, SimulationSpec), parameter_type.__name__
        assert spec.frequency_plan.frequencies_hz, parameter_type.__name__

        perturbed, field = _perturbed(parameters)
        adapter.apply_parameters(window, perturbed)
        window._form_dirty = True
        window._apply_fields()

        binding = window._form_bindings[parameter_type]
        applied = binding.form.parameters()
        assert type(applied) is parameter_type
        assert getattr(applied, field) == pytest.approx(
            getattr(perturbed, field),
            rel=1e-4,
            abs=1e-3,
        ), parameter_type.__name__
        assert window._project is not None
        assert window._design_id is not None
        stored = window._project.design_by_id(window._design_id).parameters
        assert type(stored) is parameter_type
        assert getattr(stored, field) == pytest.approx(
            getattr(perturbed, field),
            rel=1e-4,
            abs=1e-3,
        ), parameter_type.__name__
        window._dirty = False
