# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Direct tests for the thin Qt worker adapters."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from types import ModuleType, SimpleNamespace
from uuid import uuid4

import pytest
from pytestqt.qtbot import QtBot

from antennadesk.application.use_cases.compare_designs import CompareDesignsCommand
from antennadesk.ui.workers import (
    band_analysis_worker,
    comparison_worker,
    convergence_worker,
    element_optimization_worker,
    endfed_convergence_worker,
    family_optimization_worker,
    open_project_worker,
    optimization_worker,
    parameter_sweep_worker,
    pattern_load_worker,
    project_bundle_worker,
    project_read_worker,
    project_write_worker,
    robustness_worker,
    save_project_worker,
    simulation_worker,
    synthesis_worker,
    tuning_worker,
)

SENTINEL = object()


def _fake_use_case(
    *,
    result: object = SENTINEL,
    error: Exception | None = None,
) -> type:
    class FakeUseCase:
        def __init__(self, solver: object) -> None:
            self.solver = solver

        def execute(self, command: object) -> object:
            del command
            if error is not None:
                raise error
            return result

    return FakeUseCase


@dataclass(frozen=True, slots=True)
class WorkerCase:
    module: ModuleType
    worker_type: type
    use_case_name: str
    args: tuple[object, ...]


WORKER_CASES = (
    WorkerCase(
        simulation_worker,
        simulation_worker.SimulationWorker,
        "RunSimulation",
        (object(), object(), object(), object()),
    ),
    WorkerCase(
        band_analysis_worker,
        band_analysis_worker.BandAnalysisWorker,
        "AnalyzeBands",
        (object(), uuid4(), object(), (object(),), object()),
    ),
    WorkerCase(
        family_optimization_worker,
        family_optimization_worker.FamilyOptimizationWorker,
        "OptimizeAntenna",
        (object(), object()),
    ),
    WorkerCase(
        element_optimization_worker,
        element_optimization_worker.ElementOptimizationWorker,
        "OptimizeElements",
        (object(), object()),
    ),
    WorkerCase(
        optimization_worker,
        optimization_worker.OptimizationWorker,
        "OptimizeAntennaDimension",
        (object(), object()),
    ),
    WorkerCase(
        synthesis_worker,
        synthesis_worker.SynthesisWorker,
        "SynthesizeAntenna",
        (object(), object()),
    ),
)


@pytest.mark.parametrize("case", WORKER_CASES, ids=lambda case: case.worker_type.__name__)
def test_worker_emits_finished(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    case: WorkerCase,
) -> None:
    del qtbot
    monkeypatch.setattr(case.module, case.use_case_name, _fake_use_case(result=SENTINEL))
    worker = case.worker_type(*case.args)
    finished: list[object] = []
    failed: list[str] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert finished == [SENTINEL]
    assert failed == []


@pytest.mark.parametrize("case", WORKER_CASES, ids=lambda case: case.worker_type.__name__)
def test_worker_emits_failure(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    case: WorkerCase,
) -> None:
    del qtbot
    monkeypatch.setattr(
        case.module,
        case.use_case_name,
        _fake_use_case(error=RuntimeError("boom")),
    )
    worker = case.worker_type(*case.args)
    finished: list[object] = []
    failed: list[str] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert finished == []
    assert failed == ["boom"]


def test_simulation_worker_reports_phases(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    del qtbot
    monkeypatch.setattr(simulation_worker, "RunSimulation", _fake_use_case(result=SENTINEL))
    worker = simulation_worker.SimulationWorker(
        object(),
        object(),
        object(),
        object(),
    )
    phases: list[str] = []
    worker.phase.connect(phases.append)

    worker.run()

    assert phases == ["running", "processing"]


@dataclass
class _FamilyProgressCommand:
    progress: object = None


@dataclass
class _LengthProgressCommand:
    progress: object = None


def test_family_optimization_worker_forwards_progress(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    del qtbot

    class FakeUseCase:
        def __init__(self, solver: object) -> None:
            self.solver = solver

        def execute(self, command: object) -> object:
            command.progress(2, 1.25)  # type: ignore[attr-defined]
            return SENTINEL

    monkeypatch.setattr(family_optimization_worker, "OptimizeAntenna", FakeUseCase)
    external: list[tuple[int, object]] = []
    worker = family_optimization_worker.FamilyOptimizationWorker(
        object(),
        _FamilyProgressCommand(
            progress=lambda completed, score: external.append((completed, score))
        ),  # type: ignore[arg-type]
    )
    progress: list[tuple[int, object]] = []
    worker.progress.connect(lambda completed, score: progress.append((completed, score)))

    worker.run()

    assert external == [(2, 1.25)]
    assert progress == [(2, 1.25)]


def test_optimization_worker_forwards_progress(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    del qtbot

    class FakeUseCase:
        def __init__(self, solver: object) -> None:
            self.solver = solver

        def execute(self, command: object) -> object:
            command.progress(3)  # type: ignore[attr-defined]
            return SENTINEL

    monkeypatch.setattr(optimization_worker, "OptimizeAntennaDimension", FakeUseCase)
    external: list[int] = []
    worker = optimization_worker.OptimizationWorker(
        object(),
        _LengthProgressCommand(progress=external.append),  # type: ignore[arg-type]
    )
    progress: list[int] = []
    worker.progress.connect(progress.append)

    worker.run()

    assert external == [3]
    assert progress == [3]


@dataclass
class _ElementProgressCommand:
    progress: object = None


@dataclass
class _SynthesisProgressCommand:
    progress: object = None


def test_element_optimization_worker_forwards_progress(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    del qtbot

    class FakeUseCase:
        def __init__(self, solver: object) -> None:
            self.solver = solver

        def execute(self, command: object) -> object:
            command.progress(4)  # type: ignore[attr-defined]
            return SENTINEL

    monkeypatch.setattr(element_optimization_worker, "OptimizeElements", FakeUseCase)
    external: list[int] = []
    worker = element_optimization_worker.ElementOptimizationWorker(
        object(),
        _ElementProgressCommand(progress=external.append),  # type: ignore[arg-type]
    )
    progress: list[int] = []
    worker.progress.connect(progress.append)

    worker.run()

    assert external == [4]
    assert progress == [4]


def test_synthesis_worker_forwards_progress(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    del qtbot

    class FakeUseCase:
        def __init__(self, solver: object) -> None:
            self.solver = solver

        def execute(self, command: object) -> object:
            command.progress(5)  # type: ignore[attr-defined]
            return SENTINEL

    monkeypatch.setattr(synthesis_worker, "SynthesizeAntenna", FakeUseCase)
    external: list[int] = []
    worker = synthesis_worker.SynthesisWorker(
        object(),
        _SynthesisProgressCommand(progress=external.append),  # type: ignore[arg-type]
    )
    progress: list[int] = []
    worker.progress.connect(progress.append)

    worker.run()

    assert external == [5]
    assert progress == [5]


def test_band_analysis_worker_reports_progress(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    del qtbot

    class FakeBand:
        name = "40m"

    class FakeUseCase:
        def __init__(self, solver: object) -> None:
            self.solver = solver

        def execute(self, command: object) -> object:
            command.progress_callback(1, 2, FakeBand())  # type: ignore[attr-defined]
            return SENTINEL

    monkeypatch.setattr(band_analysis_worker, "AnalyzeBands", FakeUseCase)
    worker = band_analysis_worker.BandAnalysisWorker(
        object(),
        uuid4(),
        object(),
        (object(),),
        object(),
        parallel_workers=2,
    )
    progress: list[tuple[int, int, str]] = []
    finished: list[object] = []
    worker.progress.connect(lambda index, total, band: progress.append((index, total, band)))
    worker.finished.connect(finished.append)

    worker.run()

    assert progress == [(1, 2, "40m")]
    assert finished == [SENTINEL]


def test_save_project_worker_emits_prepared(qtbot: QtBot) -> None:
    del qtbot

    class FakeSaveProject:
        def prepare(self, project: object) -> object:
            del project
            return SENTINEL

    worker = save_project_worker.SaveProjectWorker(FakeSaveProject(), object())
    prepared: list[object] = []
    failed: list[str] = []
    worker.prepared.connect(prepared.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert prepared == [SENTINEL]
    assert failed == []


def test_save_project_worker_emits_failure(qtbot: QtBot) -> None:
    del qtbot

    class FailingSaveProject:
        def prepare(self, project: object) -> object:
            del project
            raise RuntimeError("boom")

    worker = save_project_worker.SaveProjectWorker(FailingSaveProject(), object())
    prepared: list[object] = []
    failed: list[BaseException] = []
    worker.prepared.connect(prepared.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert prepared == []
    assert len(failed) == 1
    assert isinstance(failed[0], RuntimeError)
    assert str(failed[0]) == "boom"


def test_open_project_worker_emits_project(qtbot: QtBot) -> None:
    del qtbot

    class FakeOpenProject:
        def execute(self, path: object) -> object:
            del path
            return SENTINEL

    worker = open_project_worker.OpenProjectWorker(FakeOpenProject(), object())
    finished: list[object] = []
    failed: list[str] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert finished == [SENTINEL]
    assert failed == []


def test_open_project_worker_emits_failure(qtbot: QtBot) -> None:
    del qtbot

    class FailingOpenProject:
        def execute(self, path: object) -> object:
            del path
            raise RuntimeError("boom")

    worker = open_project_worker.OpenProjectWorker(FailingOpenProject(), object())
    finished: list[object] = []
    failed: list[BaseException] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert finished == []
    assert len(failed) == 1
    assert isinstance(failed[0], RuntimeError)
    assert str(failed[0]) == "boom"


def test_endfed_convergence_worker_emits_result(qtbot: QtBot) -> None:
    del qtbot

    class FakeCheck:
        def execute(self, command: object) -> object:
            del command
            return SENTINEL

    worker = endfed_convergence_worker.EndFedConvergenceWorker(FakeCheck(), object())
    finished: list[object] = []
    failed: list[str] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert finished == [SENTINEL]
    assert failed == []


def test_endfed_convergence_worker_emits_failure(qtbot: QtBot) -> None:
    del qtbot

    class FailingCheck:
        def execute(self, command: object) -> object:
            del command
            raise RuntimeError("boom")

    worker = endfed_convergence_worker.EndFedConvergenceWorker(FailingCheck(), object())
    finished: list[object] = []
    failed: list[str] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert finished == []
    assert failed == ["boom"]


@dataclass
class _ProgressCallbackCommand:
    progress: object = None


PROGRESS_WORKERS = (
    (parameter_sweep_worker, "RunParameterSweep", parameter_sweep_worker.ParameterSweepWorker),
    (robustness_worker, "RunRobustness", robustness_worker.RobustnessWorker),
    (tuning_worker, "TuneMeasurement", tuning_worker.TuningWorker),
)


@pytest.mark.parametrize(
    ("module", "use_case_name", "worker_type"),
    PROGRESS_WORKERS,
    ids=lambda value: getattr(value, "__name__", str(value)),
)
def test_progress_workers_forward_progress_and_finish(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    module: ModuleType,
    use_case_name: str,
    worker_type: type,
) -> None:
    del qtbot

    class FakeUseCase:
        def __init__(self, solver: object) -> None:
            self.solver = solver

        def execute(self, command: object) -> object:
            command.progress(1, 2)  # type: ignore[attr-defined]
            return SENTINEL

    monkeypatch.setattr(module, use_case_name, FakeUseCase)
    external: list[tuple[int, int]] = []
    worker = worker_type(
        object(),
        _ProgressCallbackCommand(
            progress=lambda completed, total: external.append((completed, total))
        ),
    )
    progress: list[tuple[int, int]] = []
    finished: list[object] = []
    failed: list[str] = []
    worker.progress.connect(lambda completed, total: progress.append((completed, total)))
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert external == [(1, 2)]
    assert progress == [(1, 2)]
    assert finished == [SENTINEL]
    assert failed == []

    worker_without_callback = worker_type(object(), _ProgressCallbackCommand())
    callback_free_progress: list[tuple[int, int]] = []
    worker_without_callback.progress.connect(
        lambda completed, total: callback_free_progress.append((completed, total))
    )
    worker_without_callback.run()

    assert callback_free_progress == [(1, 2)]


@pytest.mark.parametrize(
    ("module", "use_case_name", "worker_type"),
    PROGRESS_WORKERS,
    ids=lambda value: getattr(value, "__name__", str(value)),
)
def test_progress_workers_emit_failure(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
    module: ModuleType,
    use_case_name: str,
    worker_type: type,
) -> None:
    del qtbot

    class FailingUseCase:
        def __init__(self, solver: object) -> None:
            self.solver = solver

        def execute(self, command: object) -> object:
            del command
            raise RuntimeError("boom")

    monkeypatch.setattr(module, use_case_name, FailingUseCase)
    worker = worker_type(object(), _ProgressCallbackCommand())
    finished: list[object] = []
    failed: list[str] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert finished == []
    assert failed == ["boom"]


def test_comparison_worker_forwards_progress(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    del qtbot

    class FakeCompareDesigns:
        def __init__(self, solver: object) -> None:
            self.solver = solver

        def execute(self, command: CompareDesignsCommand) -> object:
            assert command.runs == ()
            assert command.progress_callback is not None
            command.progress_callback(1, 2, "40m")
            return SENTINEL

    monkeypatch.setattr(comparison_worker, "CompareDesigns", FakeCompareDesigns)
    worker = comparison_worker.ComparisonWorker(
        object(),
        CompareDesignsCommand(runs=()),
    )
    progress: list[tuple[int, int, str]] = []
    finished: list[object] = []
    failed: list[str] = []
    worker.progress.connect(lambda index, total, name: progress.append((index, total, name)))
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert progress == [(1, 2, "40m")]
    assert finished == [SENTINEL]
    assert failed == []


def test_comparison_worker_emits_failure(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    del qtbot

    class FailingCompareDesigns:
        def __init__(self, solver: object) -> None:
            self.solver = solver

        def execute(self, command: CompareDesignsCommand) -> object:
            del command
            raise RuntimeError("boom")

    monkeypatch.setattr(comparison_worker, "CompareDesigns", FailingCompareDesigns)
    worker = comparison_worker.ComparisonWorker(
        object(),
        CompareDesignsCommand(runs=()),
    )
    finished: list[object] = []
    failed: list[str] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert finished == []
    assert failed == ["boom"]


def test_convergence_worker_emits_result_and_failure(qtbot: QtBot) -> None:
    del qtbot

    class FakeStudy:
        def execute(self, command: object) -> object:
            del command
            return SENTINEL

    worker = convergence_worker.ConvergenceWorker(FakeStudy(), object())
    finished: list[object] = []
    failed: list[str] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert finished == [SENTINEL]
    assert failed == []

    class FailingStudy:
        def execute(self, command: object) -> object:
            del command
            raise RuntimeError("boom")

    failing_worker = convergence_worker.ConvergenceWorker(FailingStudy(), object())
    failing_finished: list[object] = []
    failing_failed: list[str] = []
    failing_worker.finished.connect(failing_finished.append)
    failing_worker.failed.connect(failing_failed.append)

    failing_worker.run()

    assert failing_finished == []
    assert failing_failed == ["boom"]


def test_pattern_load_worker_emits_run_and_failure(qtbot: QtBot) -> None:
    del qtbot

    class FakeStore:
        def load_run(self, run_id: object) -> object:
            del run_id
            return SENTINEL

    worker = pattern_load_worker.PatternLoadWorker(FakeStore(), uuid4())
    finished: list[object] = []
    failed: list[BaseException] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert finished == [SENTINEL]
    assert failed == []

    class FailingStore:
        def load_run(self, run_id: object) -> object:
            del run_id
            raise RuntimeError("boom")

    failing_worker = pattern_load_worker.PatternLoadWorker(FailingStore(), uuid4())
    failing_finished: list[object] = []
    failing_failed: list[BaseException] = []
    failing_worker.finished.connect(failing_finished.append)
    failing_worker.failed.connect(failing_failed.append)

    failing_worker.run()

    assert failing_finished == []
    assert len(failing_failed) == 1
    assert isinstance(failing_failed[0], RuntimeError)
    assert str(failing_failed[0]) == "boom"


def test_project_bundle_export_worker_forwards_arguments_and_fails(
    qtbot: QtBot,
) -> None:
    del qtbot

    class FakeExport:
        def __init__(self) -> None:
            self.calls: list[tuple[object, Path, Path | None]] = []

        def execute(
            self,
            project: object,
            bundle_path: Path,
            *,
            base_dir: Path | None = None,
        ) -> object:
            self.calls.append((project, bundle_path, base_dir))
            return SENTINEL

    use_case = FakeExport()
    project = object()
    bundle_path = Path("bundle.zip")
    base_dir = Path("base")
    worker = project_bundle_worker.ProjectBundleExportWorker(
        use_case, project, bundle_path, base_dir=base_dir
    )
    finished: list[object] = []
    failed: list[str] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert use_case.calls == [(project, bundle_path, base_dir)]
    assert finished == [SENTINEL]
    assert failed == []

    class FailingExport:
        def execute(
            self,
            project: object,
            bundle_path: Path,
            *,
            base_dir: Path | None = None,
        ) -> object:
            del project, bundle_path, base_dir
            raise RuntimeError("boom")

    failing_worker = project_bundle_worker.ProjectBundleExportWorker(
        FailingExport(), object(), Path("bundle.zip")
    )
    failing_finished: list[object] = []
    failing_failed: list[str] = []
    failing_worker.finished.connect(failing_finished.append)
    failing_worker.failed.connect(failing_failed.append)

    failing_worker.run()

    assert failing_finished == []
    assert failing_failed == ["boom"]


def test_project_bundle_import_worker_forwards_arguments_and_fails(
    qtbot: QtBot,
) -> None:
    del qtbot

    class FakeImport:
        def __init__(self) -> None:
            self.calls: list[tuple[Path, Path]] = []

        def execute(self, bundle_path: Path, destination_parent: Path) -> object:
            self.calls.append((bundle_path, destination_parent))
            return SENTINEL

    use_case = FakeImport()
    bundle_path = Path("bundle.zip")
    destination = Path("destination")
    worker = project_bundle_worker.ProjectBundleImportWorker(use_case, bundle_path, destination)
    finished: list[object] = []
    failed: list[str] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert use_case.calls == [(bundle_path, destination)]
    assert finished == [SENTINEL]
    assert failed == []

    class FailingImport:
        def execute(self, bundle_path: Path, destination_parent: Path) -> object:
            del bundle_path, destination_parent
            raise RuntimeError("boom")

    failing_worker = project_bundle_worker.ProjectBundleImportWorker(
        FailingImport(), Path("bundle.zip"), Path("destination")
    )
    failing_finished: list[object] = []
    failing_failed: list[str] = []
    failing_worker.finished.connect(failing_finished.append)
    failing_worker.failed.connect(failing_failed.append)

    failing_worker.run()

    assert failing_finished == []
    assert failing_failed == ["boom"]


def test_project_read_worker_reports_progress_and_failure(qtbot: QtBot) -> None:
    del qtbot

    class FakeRead:
        def execute(
            self,
            request: object,
            *,
            progress: object = None,
        ) -> object:
            assert request == "request"
            progress("status.opening")  # type: ignore[operator]
            return SENTINEL

    worker = project_read_worker.ProjectReadWorker(FakeRead(), "request")
    progress: list[tuple[str, int, int]] = []
    finished: list[object] = []
    failed: list[BaseException] = []
    worker.progress.connect(lambda phase, done, total: progress.append((phase, done, total)))
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert progress == [("status.opening", 0, 0)]
    assert finished == [SENTINEL]
    assert failed == []

    class FailingRead:
        def execute(
            self,
            request: object,
            *,
            progress: object = None,
        ) -> object:
            del request, progress
            raise RuntimeError("boom")

    failing_worker = project_read_worker.ProjectReadWorker(FailingRead(), "request")
    failing_finished: list[object] = []
    failing_failed: list[BaseException] = []
    failing_worker.finished.connect(failing_finished.append)
    failing_worker.failed.connect(failing_failed.append)

    failing_worker.run()

    assert failing_finished == []
    assert len(failing_failed) == 1
    assert isinstance(failing_failed[0], RuntimeError)
    assert str(failing_failed[0]) == "boom"


def test_project_design_read_worker_emits_result_and_failure(qtbot: QtBot) -> None:
    del qtbot

    class FakeRead:
        def execute(self, request: object) -> object:
            assert request == "request"
            return SENTINEL

    worker = project_read_worker.ProjectDesignReadWorker(FakeRead(), "request")
    finished: list[object] = []
    failed: list[BaseException] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert finished == [SENTINEL]
    assert failed == []

    class FailingRead:
        def execute(self, request: object) -> object:
            del request
            raise RuntimeError("boom")

    failing_worker = project_read_worker.ProjectDesignReadWorker(FailingRead(), "request")
    failing_finished: list[object] = []
    failing_failed: list[BaseException] = []
    failing_worker.finished.connect(failing_finished.append)
    failing_worker.failed.connect(failing_failed.append)

    failing_worker.run()

    assert failing_finished == []
    assert len(failing_failed) == 1
    assert isinstance(failing_failed[0], RuntimeError)
    assert str(failing_failed[0]) == "boom"


def test_project_write_worker_reopens_and_reports_sizes(qtbot: QtBot) -> None:
    del qtbot
    path = Path("project.antennadesk")
    prepared = SimpleNamespace(compressed_bytes=123, expanded_bytes=456)
    session = object()
    writes: list[tuple[Path, object]] = []

    class FakeSaveProject:
        def write(self, target: Path, payload: object) -> None:
            writes.append((target, payload))

    class FakeRepository:
        def open_session(self, target: Path) -> object:
            assert target == path
            return session

    worker = project_write_worker.ProjectWriteWorker(
        FakeSaveProject(), path, prepared, FakeRepository()
    )
    progress: list[tuple[str, int, int]] = []
    finished: list[object] = []
    failed: list[BaseException] = []
    worker.progress.connect(lambda phase, done, total: progress.append((phase, done, total)))
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert writes == [(path, prepared)]
    assert progress == [("status.writing", 0, 0), ("status.reopening", 0, 0)]
    assert failed == []
    assert len(finished) == 1
    result = finished[0]
    assert result.path == path  # type: ignore[attr-defined]
    assert result.session is session  # type: ignore[attr-defined]
    assert result.reopen_error is None  # type: ignore[attr-defined]
    assert result.compressed_bytes == 123  # type: ignore[attr-defined]
    assert result.expanded_bytes == 456  # type: ignore[attr-defined]
    assert result.status == "written"  # type: ignore[attr-defined]


def test_project_write_worker_reports_reopen_failure(qtbot: QtBot) -> None:
    del qtbot
    path = Path("project.antennadesk")
    prepared = SimpleNamespace(compressed_bytes=1, expanded_bytes=2)

    class FakeSaveProject:
        def write(self, target: Path, payload: object) -> None:
            del target, payload

    class FailingRepository:
        def open_session(self, target: Path) -> object:
            del target
            raise RuntimeError("reopen failed")

    worker = project_write_worker.ProjectWriteWorker(
        FakeSaveProject(), path, prepared, FailingRepository()
    )
    finished: list[object] = []
    failed: list[BaseException] = []
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert failed == []
    assert len(finished) == 1
    result = finished[0]
    assert result.session is None  # type: ignore[attr-defined]
    assert isinstance(result.reopen_error, RuntimeError)  # type: ignore[attr-defined]
    assert str(result.reopen_error) == "reopen failed"  # type: ignore[attr-defined]
    assert result.status == "written_reopen_failed"  # type: ignore[attr-defined]


def test_project_write_worker_reports_write_failure(qtbot: QtBot) -> None:
    del qtbot
    path = Path("project.antennadesk")
    prepared = SimpleNamespace(compressed_bytes=1, expanded_bytes=2)
    opened: list[Path] = []

    class FailingSaveProject:
        def write(self, target: Path, payload: object) -> None:
            del target, payload
            raise RuntimeError("write failed")

    class FakeRepository:
        def open_session(self, target: Path) -> object:
            opened.append(target)
            return object()

    worker = project_write_worker.ProjectWriteWorker(
        FailingSaveProject(), path, prepared, FakeRepository()
    )
    progress: list[tuple[str, int, int]] = []
    finished: list[object] = []
    failed: list[BaseException] = []
    worker.progress.connect(lambda phase, done, total: progress.append((phase, done, total)))
    worker.finished.connect(finished.append)
    worker.failed.connect(failed.append)

    worker.run()

    assert opened == []
    assert progress == [("status.writing", 0, 0)]
    assert finished == []
    assert len(failed) == 1
    assert isinstance(failed[0], RuntimeError)
    assert str(failed[0]) == "write failed"
