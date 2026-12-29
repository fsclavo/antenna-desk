# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guard, cancel, and edge paths for feed-line and matching workflows."""

from __future__ import annotations

import pytest
from main_window_support import use_parameters
from PySide6.QtWidgets import QDialog, QMessageBox

from antennadesk.domain.antennas.balun import BalunLoss
from antennadesk.domain.antennas.endfed import shortened_efhw_40_10_parameters
from antennadesk.domain.antennas.feed_line import FeedLine
from antennadesk.domain.antennas.matching_network import (
    LNetwork,
    MatchingNetworkPosition,
    TNetwork,
)
from antennadesk.domain.design.matching_design import MatchingNetworkDesign
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import (
    FrequencyResult,
    SimulationResult,
    SimulationStatus,
    SourceResult,
)
from antennadesk.domain.simulation.solver import SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui.main_window import MainWindow


def _target() -> MatchingNetworkDesign:
    return MatchingNetworkDesign(
        frequency_hz=7_100_000.0,
        load_resistance_ohm=120.0,
        load_reactance_ohm=-35.0,
        source_impedance_ohm=50.0,
        origin="manual",
    )


def test_configure_feed_line_accept_reject_and_without_project(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    state: dict[str, object] = {
        "accepted": False,
        "result": FeedLine(
            characteristic_impedance_ohm=50.0,
            length_m=12.0,
            velocity_factor=0.66,
            matched_loss_db_per_100m=0.4,
        ),
    }
    calls: list[tuple[object, ...]] = []

    class FakeDialog:
        def __init__(self, *args: object) -> None:
            calls.append(args)

        def exec(self) -> QDialog.DialogCode:
            if state["accepted"]:
                return QDialog.DialogCode.Accepted
            return QDialog.DialogCode.Rejected

        def result_feed_line(self) -> FeedLine:
            result = state["result"]
            assert isinstance(result, FeedLine)
            return result

    monkeypatch.setattr(main_window_module, "FeedLineDialog", FakeDialog)

    window.configure_feed_line()
    assert window._feed_line is None
    assert window._dirty is False

    state["accepted"] = True
    window.configure_feed_line()
    feed_line = state["result"]
    assert isinstance(feed_line, FeedLine)
    assert window._feed_line == feed_line
    assert window._project is not None
    assert window._project.feed_line == feed_line
    assert window._dirty is True
    window._dirty = False

    replacement = FeedLine(
        characteristic_impedance_ohm=75.0,
        length_m=3.0,
        velocity_factor=0.8,
        matched_loss_db_per_100m=0.2,
    )
    state["result"] = replacement
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.configure_feed_line()
    assert window._feed_line == replacement
    assert window._dirty is False


def test_configure_balun_loss_accept_reject_and_without_project(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    first = BalunLoss(
        enabled=True,
        reference_frequency_hz=7_000_000.0,
        reference_loss_db=0.8,
        exponent=0.5,
    )
    second = BalunLoss(
        enabled=True,
        reference_frequency_hz=14_000_000.0,
        reference_loss_db=0.4,
        exponent=0.3,
    )
    state: dict[str, object] = {"accepted": False, "result": first}
    calls: list[object] = []

    class FakeDialog:
        def __init__(
            self,
            translator: object,
            parent: object,
            *,
            balun_loss: object,
        ) -> None:
            calls.append(balun_loss)

        def exec(self) -> QDialog.DialogCode:
            if state["accepted"]:
                return QDialog.DialogCode.Accepted
            return QDialog.DialogCode.Rejected

        def result_balun_loss(self) -> object:
            return state["result"]

    monkeypatch.setattr(main_window_module, "BalunLossDialog", FakeDialog)

    window.configure_balun_loss()
    assert window._balun_loss is None
    assert window._dirty is False

    state["accepted"] = True
    window.configure_balun_loss()
    assert window._balun_loss == first
    assert window._project is not None
    assert window._project.balun_loss == first
    assert window._dirty is True
    assert calls[-1] is None
    window._dirty = False

    state["result"] = second
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.configure_balun_loss()
    assert window._balun_loss == second
    assert window._dirty is False
    assert calls[-1] == first


def test_configure_matching_network_without_project_uses_defaults(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[dict[str, object]] = []

    class FakeDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            calls.append(kwargs)

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def result_network(self) -> None:
            return None

        def result_design(self) -> None:
            return None

    monkeypatch.setattr(main_window_module, "MatchingNetworkDialog", FakeDialog)
    reviewed = set(window._workflow_reviewed_swr)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        patch.setattr(window, "_design_id", None)
        window.configure_matching_network()

    assert calls
    assert calls[0]["frequency_hz"] == pytest.approx(14_100_000.0)
    assert calls[0]["internal_matching_active"] is False
    assert calls[0]["current_point"] is None
    assert calls[0]["position"] is MatchingNetworkPosition.FEEDPOINT
    assert window._matching_network is None
    assert window._workflow_reviewed_swr == reviewed


def test_configure_matching_network_cancel_marks_design_reviewed(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class FakeDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            pass

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(main_window_module, "MatchingNetworkDialog", FakeDialog)
    assert window._design_id is not None
    window.configure_matching_network()
    assert window._design_id in window._workflow_reviewed_swr
    assert window._matching_network is None
    assert window._dirty is False


def test_create_matching_network_from_point_guards_and_without_project(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[dict[str, object]] = []

    class FakeDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            calls.append(kwargs)

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def result_network(self) -> None:
            return None

        def result_design(self) -> None:
            return None

    monkeypatch.setattr(main_window_module, "MatchingNetworkDialog", FakeDialog)

    window.create_matching_network_from_point(object())
    assert calls == []

    reviewed = set(window._workflow_reviewed_swr)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        patch.setattr(window, "_design_id", None)
        window.create_matching_network_from_point(_target())

    assert len(calls) == 1
    assert calls[0]["frequency_hz"] == pytest.approx(7_100_000.0)
    assert calls[0]["internal_matching_active"] is False
    assert calls[0]["design"] == _target()
    assert window._workflow_reviewed_swr == reviewed


def test_remove_matching_network_guards(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    window.remove_matching_network()
    assert window._matching_network is None

    existing = LNetwork(series_inductance_h=2e-6, shunt_capacitance_f=50e-12)
    window._matching_network = existing
    monkeypatch.setattr(
        main_window_module.QMessageBox,
        "question",
        lambda *_args, **_kwargs: QMessageBox.StandardButton.No,
    )
    window.remove_matching_network()
    assert window._matching_network is existing


def test_set_current_balun_same_state_and_without_project(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    refreshed: list[bool] = []
    monkeypatch.setattr(
        window,
        "_refresh_feed_matching_summary",
        lambda: refreshed.append(True),
    )

    window.set_current_balun(False)
    assert window._current_balun is False
    assert refreshed == []
    assert window._dirty is False

    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.set_current_balun(True)
    assert window._current_balun is True
    assert refreshed == [True]
    assert window._dirty is False


def test_design_endfed_matching_network_populates_a_t_network(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    use_parameters(window, shortened_efhw_40_10_parameters())
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(7_100_000.0),
        feed_transformer_ratio=49.0,
        reference_impedance_ohm=50.0,
    )
    frequency = FrequencyResult(
        frequency_hz=7_100_000.0,
        feed_tag=1,
        feed_segment=11,
        impedance_ohm=complex(50.0, 0.0),
        swr=1.0,
        input_power_w=0.001,
        source_results=(
            SourceResult(
                wire_id="radiator",
                offset_m=0.0,
                tag=1,
                segment=11,
                amplitude=1.0,
                phase_deg=0.0,
                voltage_v=complex(1.0, 0.0),
                current_a=complex(0.005, 0.0),
                impedance_ohm=complex(2450.0, 200.0),
                power_w=0.001,
            ),
        ),
    )
    window._last_result = SimulationResult(
        status=SimulationStatus.COMPLETED,
        spec=spec,
        model_fingerprint="a" * 64,
        solver=SolverMetadata(name="fake", version="1.0"),
        frequencies=(frequency,),
    )
    messages: list[str] = []
    monkeypatch.setattr(
        QMessageBox,
        "information",
        lambda *_args: messages.append("shown"),
    )
    index = window._endfed_form._design_topology.findData("t")
    assert index >= 0
    window._endfed_form._design_topology.setCurrentIndex(index)
    window._endfed_form._design_loaded_q.setValue(10.0)

    window._design_endfed_matching_network()

    network = window._endfed_form.parameters().design_matching_network
    assert isinstance(network, TNetwork)
    assert messages == ["shown"]
    window._last_result = None
    window._dirty = False
    window._form_dirty = False
