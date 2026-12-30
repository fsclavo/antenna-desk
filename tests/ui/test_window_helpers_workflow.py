# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guard and callback paths for window geometry, sweep, and error helpers."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from antennadesk.domain.antennas.endfed import EndFedParameters, EndFedPreset
from antennadesk.domain.antennas.hexbeam import published_hexbeam_multiband_parameters
from antennadesk.ui import window_helpers_workflow
from antennadesk.ui.main_window import MainWindow


def test_sweep_mode_changed_auto_updates_controls(window: MainWindow) -> None:
    window._sweep_mode.blockSignals(True)
    window._sweep_mode.setCurrentIndex(0)
    window._sweep_mode.blockSignals(False)
    window._on_sweep_mode_changed(0)
    assert window._sweep_start.isEnabled() is False
    assert window._sweep_stop.isEnabled() is False
    assert window._sweep_points.isEnabled() is False


def test_estimate_unavailable_message_random_wire(window: MainWindow) -> None:
    parameters = EndFedParameters(
        frequency_hz=7_100_000.0,
        length_m=17.0,
        preset=EndFedPreset.RANDOM_WIRE,
    )
    assert window._estimate_unavailable_message(parameters) == window._translator.t(
        "design_from_frequency.unsupported_random_wire"
    )


def test_active_band_callbacks_update_geometry_and_actions(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    updates: list[bool] = []
    with monkeypatch.context() as patch:
        patch.setattr(window, "_update_actions", lambda: updates.append(True))
        window._on_cobweb_active_band_changed("40m")
        assert window._geometry.active_band == "40m"
        patch.setattr(window, "_geometry", SimpleNamespace())
        window._on_hexbeam_active_band_changed("20m")
        window._on_cobweb_active_band_changed("20m")
    assert updates == [True, True, True]


def test_optimizer_hexbeam_band_falls_back_to_first_band() -> None:
    parameters = published_hexbeam_multiband_parameters(labels=("20m", "15m"))
    fake = SimpleNamespace(
        _hexbeam_form=SimpleNamespace(active_band=lambda: None),
    )
    assert window_helpers_workflow._optimizer_hexbeam_band(fake, parameters) == "20m"  # type: ignore[arg-type]

    fake_missing = SimpleNamespace(
        _hexbeam_form=SimpleNamespace(active_band=lambda: "missing"),
    )
    assert window_helpers_workflow._optimizer_hexbeam_band(fake_missing, parameters) == "20m"


def test_mark_project_dirty_without_autosave(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with monkeypatch.context() as patch:
        patch.setattr(window, "_autosave_enabled", False)
        patch.setattr(window, "_dirty", False)
        patch.setattr(window, "_design_dirty", False)
        patch.setattr(window, "_autosave_pending", False)
        window._mark_project_dirty()
        assert window._dirty is True
        assert window._design_dirty is True
        assert window._autosave_pending is True
    window._dirty = False
