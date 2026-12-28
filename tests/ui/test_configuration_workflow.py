# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error, cancel, and validation paths for configuration workflows."""

from __future__ import annotations

import pytest
from PySide6.QtWidgets import QDialog

from antennadesk.domain.antennas.feed_line import FeedLine
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui.main_window import MainWindow


def test_component_calculators_seed_without_project_and_without_loads(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    captured: list[object] = []

    class FakeCalculatorDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args
            captured.append(kwargs["seed"])

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(
        main_window_module,
        "ComponentCalculatorDialog",
        FakeCalculatorDialog,
    )
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.show_component_calculators()
    assert captured[-1].frequency_hz is None  # type: ignore[attr-defined]

    window.show_component_calculators()
    seed = captured[-1]
    assert seed.tab == "coil"  # type: ignore[attr-defined]
    assert seed.frequency_hz is None  # type: ignore[attr-defined]


def test_materials_reference_accepted_without_feed_line_and_without_project(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class FakeMaterialsDialog:
        decision = QDialog.DialogCode.Accepted
        feed_line: FeedLine | None = None

        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return type(self).decision

        def result_feed_line(self) -> FeedLine | None:
            return type(self).feed_line

    monkeypatch.setattr(
        main_window_module,
        "MaterialsReferenceDialog",
        FakeMaterialsDialog,
    )
    original_feed_line = window._feed_line
    try:
        window.show_materials_reference()
        assert window._feed_line == original_feed_line

        refresh_calls: list[bool] = []
        monkeypatch.setattr(
            window,
            "_refresh_feed_matching_summary",
            lambda: refresh_calls.append(True),
        )
        applied = FeedLine(length_m=12.0)
        FakeMaterialsDialog.feed_line = applied
        with monkeypatch.context() as patch:
            patch.setattr(window, "_project", None)
            window.show_materials_reference()
        assert window._feed_line == applied
        assert refresh_calls == [True]
    finally:
        window._feed_line = original_feed_line


def test_feed_chain_budget_missing_project_result_and_dialog_success(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.show_feed_chain_budget()
    assert errors == ["No project is open."]

    window.show_feed_chain_budget()
    assert errors == [
        "No project is open.",
        "Simulate the current design before exporting.",
    ]

    captured: list[tuple[object, ...]] = []

    class FakeFeedChainDialog:
        def __init__(self, *args: object) -> None:
            captured.append(args)

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

    monkeypatch.setattr(main_window_module, "FeedChainDialog", FakeFeedChainDialog)
    assert window._project is not None
    assert window._design_id is not None
    with monkeypatch.context() as patch:
        patch.setitem(window._simulation_results, window._design_id, object())
        window.show_feed_chain_budget()
    assert len(captured) == 1


def test_feed_connection_missing_project_reports_no_project(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.show_feed_connection()
    assert errors == ["No project is open."]


def test_installation_profile_missing_project_and_cancel(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.edit_installation_profile()
    assert errors == ["No project is open."]

    class RejectDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Rejected

    monkeypatch.setattr(main_window_module, "InstallationProfileDialog", RejectDialog)
    window.edit_installation_profile()
    assert errors == ["No project is open."]
    assert window._dirty is False


def test_site_ground_missing_project_cancel_and_unchanged(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.show_site_ground()
    assert errors == ["No project is open."]

    class SiteGroundStub:
        decision = QDialog.DialogCode.Rejected
        result_profile: object | None = None

        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return type(self).decision

        def profile(self) -> object | None:
            return type(self).result_profile

    monkeypatch.setattr(main_window_module, "SiteGroundDialog", SiteGroundStub)
    window.show_site_ground()
    assert errors == ["No project is open."]
    assert window._dirty is False

    SiteGroundStub.decision = QDialog.DialogCode.Accepted
    assert window._project is not None
    SiteGroundStub.result_profile = window._project.site_ground
    window.show_site_ground()
    assert errors == ["No project is open."]
    assert window._dirty is False


def test_installation_summary_returns_without_widgets(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with monkeypatch.context() as patch:
        patch.setattr(window, "_installation_label", None)
        window._refresh_installation_summary()
    assert window._dirty is False
