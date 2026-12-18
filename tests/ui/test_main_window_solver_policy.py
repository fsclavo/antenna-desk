# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Solver switching, gamma gating, and stale-result invalidation in the UI."""

from __future__ import annotations

from dataclasses import replace
from uuid import uuid4

import pytest
from helpers import make_completed_result
from main_window_support import FakeSolver, use_parameters
from PySide6.QtWidgets import QWidget

from antennadesk.domain.antennas.yagi import YagiMatchType, nbs_five_element
from antennadesk.domain.design.band_plan import BandPlan, BandSelection
from antennadesk.domain.projects.project import DesignVariant
from antennadesk.domain.simulation.bands import amateur_band_by_id
from antennadesk.domain.simulation.solver import SolverMetadata
from antennadesk.ui.main_window import MainWindow
from antennadesk.ui.preferences import SolverPreference


class _MomwireLikeSolver(FakeSolver):
    def version(self) -> SolverMetadata:
        return SolverMetadata(
            name="MoMWire",
            version="0.102.0",
            basis="bs2",
            engine="momwire-nec2c-bs2 [sb]",
            experimental=True,
        )


def _gamma_design(name: str = "Gamma") -> DesignVariant:
    parameters = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        match_type=YagiMatchType.GAMMA,
        match_length_m=0.2,
        match_spacing_m=0.1,
    )
    return DesignVariant(
        id=uuid4(),
        name=name,
        antenna_type="yagi",
        parameters=parameters,
        antenna=parameters.to_antenna(name=name),
    )


def test_switching_solver_clears_cached_results_and_comparison_state(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    assert window._design_id is not None
    design_id = window._design_id
    result = make_completed_result()
    window._simulation_results[design_id] = result
    window._band_analysis_results[design_id] = result  # type: ignore[assignment]
    window._selected_band_ids[design_id] = "40m"
    window._last_result = result
    window._workflow_reviewed_swr.add(design_id)
    dialog = _ComparisonDialogStub()
    window._comparison_dialog = dialog  # type: ignore[assignment]
    monkeypatch.setattr(window, "_solver_provider", lambda _pref: _MomwireLikeSolver())

    window._set_solver_preference(SolverPreference.MOMWIRE)

    assert window._simulation_results == {}
    assert window._band_analysis_results == {}
    assert window._selected_band_ids == {}
    assert window._last_result is None
    assert window._comparison_basis is None
    assert window._comparison_height_mapping == {}
    assert dialog.results == [{}]
    assert design_id not in window._workflow_reviewed_swr
    assert window._status_label.text() == window._translator.t(
        "status.solver_changed_results_cleared"
    )
    assert window._solver_preference is SolverPreference.MOMWIRE
    assert isinstance(window._solver, _MomwireLikeSolver)
    window._dirty = False


def test_selecting_unavailable_momwire_clears_results_and_disables_simulation(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._design_id is not None
    window._simulation_results[window._design_id] = make_completed_result()
    window._last_result = make_completed_result()
    monkeypatch.setattr(window, "_solver_provider", lambda _pref: None)

    window._set_solver_preference(SolverPreference.MOMWIRE)

    assert window._solver is None
    assert window._solver_preference is SolverPreference.MOMWIRE
    assert window._simulation_results == {}
    assert window._last_result is None
    assert window._simulate_action.isEnabled() is False
    window._dirty = False


def test_gamma_simulation_shows_explicit_policy_error_without_starting_a_worker(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    design = _gamma_design()
    project = replace(window._project, designs=(design,), simulation_runs=())
    window._project = project
    window._design_id = design.id
    errors: list[str] = []
    monkeypatch.setattr(window, "_apply_fields", lambda: project)
    monkeypatch.setattr(window, "_show_error", errors.append)
    window._solver = FakeSolver()

    window.simulate()

    assert not window._runner.is_running
    assert window._simulating is False
    assert errors
    assert "MoMWire" in errors[0]
    assert "equivalent" in errors[0]
    window._dirty = False


def test_gamma_optimizer_is_gated_with_explicit_policy_error(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from antennadesk.ui import main_window as main_window_module

    parameters = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        match_type=YagiMatchType.GAMMA,
        match_length_m=0.2,
        match_spacing_m=0.1,
    )
    use_parameters(window, parameters)
    errors: list[str] = []
    opened: list[bool] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    monkeypatch.setattr(
        main_window_module,
        "run_family_optimization_dialog",
        lambda *args, **kwargs: opened.append(True),
    )
    window._solver = FakeSolver()

    assert window._optimize_action.isEnabled() is True
    window.optimize_current_design()

    assert opened == []
    assert errors
    assert "MoMWire" in errors[0]
    assert "equivalent" in errors[0]
    assert not window._runner.is_running
    window._dirty = False


def test_gamma_yagi_element_optimizer_is_gated_with_explicit_policy_error(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from antennadesk.ui import main_window as main_window_module

    parameters = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        match_type=YagiMatchType.GAMMA,
        match_length_m=0.2,
        match_spacing_m=0.1,
    )
    use_parameters(window, parameters)
    errors: list[str] = []
    opened: list[bool] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    monkeypatch.setattr(
        main_window_module,
        "optimize_yagi_elements",
        lambda *args, **kwargs: opened.append(True),
    )
    window._solver = FakeSolver()

    window.optimize_yagi_elements()

    assert opened == []
    assert errors
    assert "MoMWire" in errors[0]
    assert "equivalent" in errors[0]
    assert not window._runner.is_running
    window._dirty = False


def test_gamma_band_analysis_is_gated_before_starting_the_worker(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    design = _gamma_design()
    window._project = replace(window._project, designs=(design,), simulation_runs=())
    window._design_id = design.id
    band = amateur_band_by_id("10m")
    assert band is not None
    plan = BandPlan((BandSelection(band, points=5),))
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    window._solver = FakeSolver()

    window._start_band_analysis(design, plan)

    assert not window._runner.is_running
    assert window._simulating is False
    assert errors
    assert "MoMWire" in errors[0]
    window._dirty = False


class _ComparisonDialogStub(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.errors: list[str] = []
        self.results: list[object] = []

    def set_results(self, results: object, **kwargs: object) -> None:
        del kwargs
        self.results.append(results)

    def set_error(self, message: str) -> None:
        self.errors.append(message)

    def set_recomputing(self, recomputing: bool) -> None:
        del recomputing


def test_gamma_comparison_is_gated_with_the_explicit_policy_error(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    gamma = _gamma_design()
    dipole = window._project.designs[0]
    window._project = replace(
        window._project,
        designs=(dipole, gamma),
        simulation_runs=(),
    )
    window._design_id = dipole.id
    dialog = _ComparisonDialogStub()
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    window._solver = FakeSolver()
    basis = window._default_comparison_basis()

    window._start_comparison(dialog, basis, (dipole.id, gamma.id))

    assert dialog.errors
    assert "MoMWire" in dialog.errors[0]
    assert not window._runner.is_running
    assert window._simulating is False
    window._dirty = False
