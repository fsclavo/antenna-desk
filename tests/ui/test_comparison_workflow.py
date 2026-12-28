# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error, cancellation, and callback paths for comparison workflows."""

from __future__ import annotations

from dataclasses import replace

import pytest

from antennadesk.application.use_cases.add_design_variant import (
    AddDesignVariant,
    AddDesignVariantCommand,
)
from antennadesk.application.use_cases.compare_designs import ComparisonOutcome
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.ui import comparison_workflow
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui.main_window import MainWindow


def test_compare_variants_requires_two_designs_and_wires_dialog_signals(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class FakeSignal:
        def __init__(self) -> None:
            self.slots: list[object] = []

        def connect(self, slot: object) -> None:
            self.slots.append(slot)

    constructed: list[object] = []

    class FakeDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            self.args = args
            self.kwargs = kwargs
            self.recompute_requested = FakeSignal()
            self.rejected = FakeSignal()
            self.executed = False
            constructed.append(self)

        def exec(self) -> None:
            self.executed = True

    monkeypatch.setattr(main_window_module, "ComparisonDialog", FakeDialog)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.compare_variants()
    assert constructed == []

    window.compare_variants()
    assert constructed == []

    assert window._project is not None
    second = AddDesignVariant().execute(
        AddDesignVariantCommand(
            project=window._project,
            source_design_id=window._project.designs[0].id,
            name="Second",
        )
    )
    monkeypatch.setattr(window, "_project", second)
    recompute_calls: list[tuple[object, object, object]] = []
    cancel_calls: list[bool] = []
    monkeypatch.setattr(
        window,
        "_start_comparison",
        lambda dialog, basis, ids: recompute_calls.append((dialog, basis, ids)),
    )
    monkeypatch.setattr(
        window,
        "_cancel_comparison_if_running",
        lambda: cancel_calls.append(True),
    )

    window.compare_variants()

    assert len(constructed) == 1
    dialog = constructed[0]
    assert isinstance(dialog, FakeDialog)
    assert dialog.executed is True
    assert dialog.kwargs["initial_design_ids"] == [
        window._design_id,
        second.designs[-1].id,
    ]
    assert window._comparison_dialog is None
    assert window._comparison_basis is None
    assert window._comparison_height_mapping == {}
    basis = object()
    dialog.recompute_requested.slots[0](basis, (1, 2))  # type: ignore[operator]
    assert recompute_calls
    assert recompute_calls[0][1] is basis
    dialog.rejected.slots[0]()  # type: ignore[operator]
    assert cancel_calls == [True]


def test_default_comparison_basis_errors_and_frequency_fallback(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        with pytest.raises(ValueError, match=r"No project is open\."):
            window._default_comparison_basis()

    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", None)
        basis = window._default_comparison_basis()
    assert basis.reference_height_m == pytest.approx(8.0)

    plan = FrequencyPlan.sweep(20_000_000.0, 30_000_000.0, 11)
    monkeypatch.setattr(
        window,
        "_apply_sweep_override",
        lambda design, spec: replace(spec, frequency_plan=plan),
    )
    basis = window._default_comparison_basis()
    assert basis.reference_frequency_hz == pytest.approx(25_000_000.0)


def test_build_comparison_runs_errors_non_sequence_and_skips_non_uuid(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    basis = window._default_comparison_basis()
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        with pytest.raises(ValueError, match=r"No project is open\."):
            window._build_comparison_runs(basis, ())

    assert window._build_comparison_runs(basis, {"not": "a-sequence"}) == ((), {})
    assert window._project is not None
    design_id = window._project.designs[0].id
    runs, mapping = window._build_comparison_runs(
        basis,
        (design_id, "not-a-uuid"),
    )
    assert len(runs) == 1
    assert list(mapping) == [design_id]


def test_start_comparison_guards_and_worker_start(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    second = AddDesignVariant().execute(
        AddDesignVariantCommand(
            project=window._project,
            source_design_id=window._project.designs[0].id,
            name="Second",
        )
    )
    monkeypatch.setattr(window, "_project", second)
    monkeypatch.setattr(window, "_simulating", False)
    monkeypatch.setattr(window, "_active_task", None)
    basis = window._default_comparison_basis()
    first_id = second.designs[0].id
    second_id = second.designs[1].id

    class FakeDialog:
        def __init__(self) -> None:
            self.errors: list[str] = []
            self.recomputing: list[bool] = []
            self.results: list[object] = []

        def set_error(self, message: str) -> None:
            self.errors.append(message)

        def set_recomputing(self, recomputing: bool) -> None:
            self.recomputing.append(recomputing)

        def set_results(self, results: object, **kwargs: object) -> None:
            del kwargs
            self.results.append(results)

    dialog = FakeDialog()
    with monkeypatch.context() as patch:
        patch.setattr(window, "_solver", None)
        window._start_comparison(dialog, basis, (first_id, second_id))
    assert dialog.errors == [window._translator.t("error.solver")]

    with monkeypatch.context() as patch:
        patch.setattr(window, "_simulating", True)
        window._start_comparison(dialog, basis, (first_id, second_id))
    assert len(dialog.errors) == 1

    window._start_comparison(dialog, basis, (first_id,))
    assert len(dialog.errors) == 1

    def fail_build(*args: object, **kwargs: object) -> object:
        del args, kwargs
        raise RuntimeError("build failed")

    with monkeypatch.context() as patch:
        patch.setattr(window, "_build_comparison_runs", fail_build)
        window._start_comparison(dialog, basis, (first_id, second_id))
    assert dialog.errors[-1] == "build failed"

    window._start_comparison(dialog, basis, (first_id, "not-a-uuid"))
    assert len(dialog.errors) == 2

    class FakeProgress:
        def __init__(self) -> None:
            self.slot: object | None = None

        def connect(self, slot: object) -> None:
            self.slot = slot

    class FakeWorker:
        def __init__(self, solver: object, command: object) -> None:
            self.solver = solver
            self.command = command
            self.progress = FakeProgress()

    class FakeRunner:
        is_running = False

        def __init__(self) -> None:
            self.started: list[tuple[object, object]] = []

        def start(self, worker: object, *, cancel: object = None) -> None:
            self.started.append((worker, cancel))

        def close(self, timeout_ms: int = 0) -> None:
            del timeout_ms

    runner = FakeRunner()
    monkeypatch.setattr(comparison_workflow, "ComparisonWorker", FakeWorker)
    monkeypatch.setattr(window, "_runner", runner)
    window._start_comparison(dialog, basis, (first_id, second_id))

    assert dialog.recomputing == [True]
    assert window._simulating is True
    assert window._last_status_key == "status.comparing"
    assert len(runner.started) == 1
    worker, cancel_token = runner.started[0]
    assert isinstance(worker, FakeWorker)
    assert cancel_token is window._cancel_token
    assert len(worker.command.runs) == 2
    window._on_comparison_finished(ComparisonOutcome(results=()))
    assert window._simulating is False
    assert window._active_task == "comparison"
    window._active_task = None
    window._comparison_dialog = None
    window._comparison_basis = None
    window._comparison_height_mapping = {}


def test_comparison_progress_finished_and_failed_callbacks(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    window._on_comparison_progress(1, 2, "Design")
    assert window._status_label.text() == window._translator.t(
        "status.comparing_progress",
        index=1,
        total=2,
        name="Design",
    )

    window._simulating = True
    window._cancel_token = object()  # type: ignore[assignment]
    window._on_comparison_finished("not-an-outcome")
    assert window._simulating is False
    assert window._cancel_token is None

    window._comparison_dialog = None
    window._comparison_basis = None
    window._comparison_height_mapping = {}
    window._on_comparison_finished(ComparisonOutcome(results=(), cancelled=True))
    assert window._last_status_key == "status.comparison_cancelled"

    class FakeDialog:
        def __init__(self) -> None:
            self.errors: list[str] = []

        def set_error(self, message: str) -> None:
            self.errors.append(message)

    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    dialog = FakeDialog()
    window._comparison_dialog = dialog  # type: ignore[assignment]
    window._simulating = True
    window._on_comparison_failed("failed comparison")
    assert dialog.errors == ["failed comparison"]
    assert window._last_status_key == "status.error"
    assert window._status_label.text() == window._translator.t("status.error")
    assert errors == [
        window._translator.t("error.simulation", message="failed comparison"),
    ]

    window._comparison_dialog = None
    window._on_comparison_failed("no dialog")
    assert errors[-1] == window._translator.t("error.simulation", message="no dialog")


def test_cancel_comparison_if_running(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[bool] = []
    monkeypatch.setattr(window, "cancel_simulation", lambda: calls.append(True))
    window._simulating = False
    window._active_task = "comparison"
    window._cancel_comparison_if_running()
    assert calls == []

    window._simulating = True
    window._active_task = "simulation"
    window._cancel_comparison_if_running()
    assert calls == []

    window._active_task = "comparison"
    window._cancel_comparison_if_running()
    assert calls == [True]
    window._simulating = False
    window._active_task = None
