# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guard, budget, and custom pattern-control paths for simulation specs."""

from __future__ import annotations

from dataclasses import replace

import pytest
from main_window_support import use_parameters

from antennadesk.domain.antennas.custom import CustomAntennaParameters
from antennadesk.domain.simulation.budget import PatternBudget
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.ui.main_window import MainWindow
from support.family_factories import PARAMETER_FACTORIES


def _budget(
    *,
    far_field_enabled: bool,
    reduced: bool,
    step: float | None,
    requested: float | None,
    patterns: int = 5,
    estimated: int = 10 * 1024 * 1024,
) -> PatternBudget:
    return PatternBudget(
        pattern_step_deg=step,
        estimated_project_bytes=estimated,
        estimated_json_bytes=estimated,
        far_field_points_per_frequency=0,
        pattern_frequency_count=patterns,
        requested_step_deg=requested,
        far_field_enabled=far_field_enabled,
        reduced=reduced,
    )


def test_supports_extended_thin_wire_kernel_guards(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", None)
        assert window._supports_extended_thin_wire_kernel() is False

    class BrokenSolver:
        def capabilities(self) -> object:
            raise RuntimeError("broken")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", BrokenSolver())
        assert window._supports_extended_thin_wire_kernel() is False


def test_apply_sweep_override_rejects_invalid_range(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    design = window._project.designs[0]
    spec = window._base_simulation_spec(design)
    index = window._sweep_mode.findData("custom")
    assert index >= 0
    window._sweep_mode.setCurrentIndex(index)
    window._sweep_start.setValue(7.5)
    window._sweep_stop.setValue(7.0)
    with pytest.raises(ValueError) as exc:
        window._apply_sweep_override(design, spec)
    assert str(exc.value) == window._translator.t("error.invalid_sweep")
    window._dirty = False


def test_fit_spec_and_band_specs_guard_paths(window: MainWindow) -> None:
    assert window._project is not None
    design = window._project.designs[0]
    model = design.antenna
    spec = window._base_simulation_spec(design)

    window._pending_pattern_diagnostic = object()
    cleared = window._fit_spec_to_budget(object(), spec)
    assert cleared.pattern_frequencies_hz == ()
    assert window._pending_pattern_diagnostic is None

    disabled_spec = replace(spec, far_field=FarFieldRequest(enabled=False))
    fitted = window._fit_spec_to_budget(model, disabled_spec)
    assert fitted.far_field.enabled is False
    assert fitted.pattern_frequencies_hz == ()

    fitted_specs, budget = window._fit_band_specs_to_budget(object(), (spec,))
    assert fitted_specs == (spec,)
    assert budget is None

    fitted_specs, budget = window._fit_band_specs_to_budget(model, ())
    assert fitted_specs == ()
    assert budget is None


def test_custom_sweep_controls_and_pattern_status_branches(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    custom = PARAMETER_FACTORIES[CustomAntennaParameters]()
    use_parameters(window, custom)
    window._custom_sweep.setChecked(True)
    window._update_custom_sweep_controls()
    assert window._custom_sweep_start.isEnabled() is True
    assert window._custom_sweep_stop.isEnabled() is True
    assert window._custom_sweep_points.isEnabled() is True

    window._custom_sweep.setChecked(False)
    window._update_custom_sweep_controls()
    assert window._custom_sweep_start.isEnabled() is False
    assert window._custom_sweep_stop.isEnabled() is False
    assert window._custom_sweep_points.isEnabled() is False

    window._custom_run_pattern_step_deg = None
    window._custom_sweep.setChecked(True)
    window._custom_sweep_start.setValue(7.0)
    window._custom_sweep_stop.setValue(7.0)
    window._custom_sweep_points.setValue(2)
    window._update_custom_pattern_status()
    expected = window._translator.t(
        "custom.pattern_requested",
        value=window._translator.t("custom.pattern_auto"),
        count=1,
        sweep=2,
    )
    assert window._custom_pattern_status.text() == expected

    window._custom_sweep_start.setValue(7.0)
    window._custom_sweep_stop.setValue(30.0)

    def fail_frequencies(*_args: object) -> object:
        raise ValueError("bad sweep")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_custom_pattern_frequencies", fail_frequencies)
        window._update_custom_pattern_status()
    expected = window._translator.t(
        "custom.pattern_requested",
        value=window._translator.t("custom.pattern_auto"),
        count=2,
        sweep=2,
    )
    assert window._custom_pattern_status.text() == expected
    window._dirty = False


def test_show_custom_pattern_budget_branches(window: MainWindow) -> None:
    window._custom_pattern_status.setText("sentinel")
    window._show_custom_pattern_budget(object())
    assert window._custom_pattern_status.text() == "sentinel"

    disabled = _budget(
        far_field_enabled=False,
        reduced=True,
        step=None,
        requested=None,
    )
    window._show_custom_pattern_budget(disabled)
    assert window._custom_pattern_status.text() == window._translator.t("custom.pattern_disabled")

    reduced = _budget(
        far_field_enabled=True,
        reduced=True,
        step=5.0,
        requested=1.0,
    )
    window._custom_run_pattern_step_deg = None
    window._show_custom_pattern_budget(reduced)
    expected = window._translator.t(
        "custom.pattern_reduced",
        value="5°",
        requested=window._translator.t("custom.pattern_auto"),
        patterns=5,
        size=10.0,
    )
    assert window._custom_pattern_status.text() == expected

    window._custom_run_pattern_step_deg = 1.0
    window._show_custom_pattern_budget(reduced)
    expected = window._translator.t(
        "custom.pattern_reduced",
        value="5°",
        requested="1°",
        patterns=5,
        size=10.0,
    )
    assert window._custom_pattern_status.text() == expected
    window._custom_run_pattern_step_deg = None
