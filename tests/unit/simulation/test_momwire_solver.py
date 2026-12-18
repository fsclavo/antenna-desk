# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""MoMWire resident-process adapter, without the optional package."""

from __future__ import annotations

import os
import sys
import threading
import time
from dataclasses import replace
from pathlib import Path

import pytest

import antennadesk.simulation.momwire.solver as solver_module
from antennadesk.application.simulation_specs import build_typed_family_simulation_spec
from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.feed import FeedPoint
from antennadesk.domain.antennas.geometry import Point3D
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.wire import Wire
from antennadesk.domain.antennas.yagi import YagiMatchType, nbs_five_element
from antennadesk.domain.common.validation import Severity
from antennadesk.domain.environment.environment import Environment
from antennadesk.domain.environment.ground import FREE_SPACE, GroundModel
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import SimulationResult, SimulationStatus
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.momwire.solver import MoMWireSolver
from antennadesk.simulation.nec2.errors import SolverNotAvailable

pytestmark = pytest.mark.skipif(
    os.name == "nt",
    reason="the fake worker uses a POSIX shell wrapper",
)

_FAKE_SOURCE = r"""\
import os
import sys
import time

_VERSION = "VERSION:nec2c.ae6ty.momwire.9.1"
_OUTPUT = "\n".join(
    [
        "                               --------- FREQUENCY --------",
        "                                FREQUENCY : 1.4100E+01 MHz",
        "                                WAVELENGTH: 2.1262E+01 Mtr",
        "",
        "                        --------- ANTENNA INPUT PARAMETERS ---------",
        "  TAG   SEG       VOLTAGE (VOLTS)         CURRENT (AMPS)         IMPEDANCE (OHMS)",
        "  No:   No:     REAL      IMAGINARY     REAL      IMAGINARY     REAL      IMAGINARY",
        "    1     5  1.0000E+00  0.0000E+00  1.2185E-02  5.4129E-03  "
        "6.8544E+01 -3.0450E+01  1.2185E-02  5.4129E-03  6.0923E-03",
        "",
        "                           -------- CURRENTS AND LOCATION --------",
        "                                  DISTANCES IN WAVELENGTHS",
        "",
        "   SEG  TAG    COORDINATES OF SEGM CENTER     SEGM    CURRENT (AMPS)",
        "   No:  No:       X         Y         Z      LENGTH    REAL     IMAGINARY   PHASE",
        "     1    1   -0.2143    0.0000    0.0000   0.07143  2.3592E-03 -1.6881E-03  "
        "2.9010E-03  -35.584",
        "     2    1   -0.1429    0.0000    0.0000   0.07143  5.9998E-03 -4.0463E-03  "
        "7.2367E-03  -33.996",
        "",
        "                               ---------- POWER BUDGET ---------",
        "                               INPUT POWER   =  6.0923E-03 Watts",
        "                               RADIATED POWER=  6.0923E-03 Watts",
        "                               STRUCTURE LOSS=  0.0000E+00 Watts",
        "                               NETWORK LOSS  =  0.0000E+00 Watts",
        "                               EFFICIENCY    =  100.00 Percent",
        "",
        "                             ---------- RADIATION PATTERNS -----------",
        "",
        " ---- ANGLES -----     ----- POWER GAINS -----       ---- POLARIZATION ----",
        "  THETA      PHI       VERTC    HORIZ    TOTAL       AXIAL      TILT  SENSE",
        " DEGREES   DEGREES        DB       DB       DB       RATIO   DEGREES",
        "    0.00      0.00      2.14  -999.99     2.14      0.0000     -0.00 LINEAR  "
        "6.7245E-01   -122.28  0.0000E+00      0.00",
        "   90.00      0.00   -999.99  -999.99  -999.99      0.0000      0.00  "
        "2.6497E-12     58.27  0.0000E+00      0.00",
    ]
) + "\n"

if "-version" in sys.argv:
    if os.environ.get("FAKE_MOMWIRE_VERSION_FAIL"):
        raise SystemExit(1)
    print("NEC2 momwire-nec2c-bs2 [sb] 0.100.0")
    raise SystemExit(0)

first = sys.stdin.readline()
if not first or os.environ.get("FAKE_MOMWIRE_NO_RESIDENT"):
    raise SystemExit(0)
print("")
print(_VERSION)
sys.stdout.flush()
if os.environ.get("FAKE_MOMWIRE_STDERR"):
    sys.stderr.write("fake stderr\n")
    sys.stderr.flush()
    time.sleep(0.05)
frames = 0
body = [first.rstrip("\n")]
for line in sys.stdin:
    if line.strip().upper() == "NX":
        if any(item.strip() for item in body):
            frames += 1
            if frames > 1 and os.environ.get("FAKE_MOMWIRE_DIE_ON_DECK"):
                raise SystemExit(0)
            if frames > 1 and os.environ.get("FAKE_MOMWIRE_BAD_OUTPUT"):
                print(_VERSION)
                sys.stdout.flush()
                body = []
                continue
            if frames > 1:
                trace_path = os.environ.get("FAKE_MOMWIRE_TRACE")
                if trace_path:
                    with open(trace_path, "a", encoding="utf-8") as trace:
                        trace.write(f"start {os.getpid()} {time.time()}\n")
                time.sleep(float(os.environ.get("FAKE_MOMWIRE_DELAY", "0")))
                if trace_path:
                    with open(trace_path, "a", encoding="utf-8") as trace:
                        trace.write(f"end {os.getpid()} {time.time()}\n")
            sys.stdout.write(_OUTPUT)
            print(_VERSION)
            sys.stdout.flush()
        body = []
        continue
    body.append(line.rstrip("\n"))
"""

_OUTPUT = ""


def _fake_executable(tmp_path: Path) -> Path:
    script = tmp_path / "fake_momwire.py"
    script.write_text(_FAKE_SOURCE, encoding="utf-8")
    wrapper = tmp_path / "momwire-nec2c-bs2"
    wrapper.write_text(
        f'#!/bin/sh\nexec "{sys.executable}" "{script}" "$@"\n',
        encoding="utf-8",
    )
    wrapper.chmod(0o755)
    return wrapper


def _model() -> AntennaModel:
    return DipoleParameters(
        frequency_hz=14_100_000.0,
        total_length_m=10.1,
        height_m=10.0,
        ground=FREE_SPACE,
    ).to_antenna(name="Dipole")


def _spec(*, timeout_s: float = 10.0) -> SimulationSpec:
    return SimulationSpec(
        frequency_plan=FrequencyPlan.single(14_100_000.0),
        segmentation=SegmentationPolicy(segments_per_wire=9),
        far_field=FarFieldRequest(enabled=False),
        include_conductor_losses=True,
        timeout_s=timeout_s,
    )


class _Token:
    def __init__(self) -> None:
        self._cancelled = False

    def is_cancelled(self) -> bool:
        return self._cancelled

    def cancel(self) -> None:
        self._cancelled = True


def test_version_exposes_the_experimental_bs2_identity(tmp_path: Path) -> None:
    solver = MoMWireSolver(_fake_executable(tmp_path))

    metadata = solver.version()

    assert metadata.name == "MoMWire"
    assert metadata.version == "0.100.0"
    assert metadata.basis == "bs2"
    assert metadata.engine == "momwire-nec2c-bs2 [sb]"
    assert metadata.experimental is True
    assert metadata.display_name.startswith("MoMWire (experimental)")
    solver.close()


def test_run_normalizes_the_resident_frame(tmp_path: Path) -> None:
    solver = MoMWireSolver(_fake_executable(tmp_path))

    result = solver.run(_model(), _spec())

    assert result.status is SimulationStatus.COMPLETED
    assert result.frequencies
    assert result.frequencies[0].impedance_ohm == pytest.approx(complex(68.544, -30.45))
    assert result.solver.experimental is True
    assert result.solver.basis == "bs2"
    assert "FREQUENCY" in result.raw_output
    solver.close()


def _gamma_parameters():
    return nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        match_type=YagiMatchType.GAMMA,
        match_length_m=0.2,
        match_spacing_m=0.1,
    )


def test_gamma_run_records_the_experimental_bs2_identity_and_policy_note(
    tmp_path: Path,
) -> None:
    parameters = _gamma_parameters()
    model = parameters.to_antenna(name="Gamma")
    spec = replace(
        build_typed_family_simulation_spec(parameters),
        frequency_plan=FrequencyPlan.single(50_100_000.0),
        far_field=FarFieldRequest(enabled=False),
        pattern_frequencies_hz=(),
    )
    solver = MoMWireSolver(_fake_executable(tmp_path))

    result = solver.run(model, spec)

    assert result.status is SimulationStatus.COMPLETED
    assert result.solver.name == "MoMWire"
    assert result.solver.experimental is True
    assert result.solver.basis == "bs2"
    assert result.solver.engine == "momwire-nec2c-bs2 [sb]"
    codes = {diagnostic.code for diagnostic in result.diagnostics}
    assert "solver.full_wave_gamma_experimental" in codes
    assert "solver.full_wave_gamma_requires_momwire" not in codes
    solver.close()


def test_gamma_run_with_a_missing_worker_fails_explicitly_without_fallback(
    tmp_path: Path,
) -> None:
    parameters = _gamma_parameters()
    model = parameters.to_antenna(name="Gamma")
    spec = build_typed_family_simulation_spec(parameters)
    solver = MoMWireSolver(tmp_path / "missing-momwire")

    result = solver.run(model, spec)

    assert result.status is SimulationStatus.ERROR
    assert "solver.not_available" in {diagnostic.code for diagnostic in result.diagnostics}
    solver.close()


def test_timeout_kills_the_worker_and_the_next_run_restarts(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("FAKE_MOMWIRE_DELAY", "5")
    solver = MoMWireSolver(_fake_executable(tmp_path))

    timed_out = solver.run(_model(), _spec(timeout_s=0.2))

    assert timed_out.status is SimulationStatus.ERROR
    assert [diagnostic.code for diagnostic in timed_out.diagnostics] == ["solver.timeout"]

    monkeypatch.delenv("FAKE_MOMWIRE_DELAY")
    recovered = solver.run(_model(), _spec(timeout_s=10.0))

    assert recovered.status is SimulationStatus.COMPLETED
    solver.close()


def test_cancel_kills_the_worker_and_the_next_run_restarts(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("FAKE_MOMWIRE_DELAY", "5")
    solver = MoMWireSolver(_fake_executable(tmp_path))
    token = _Token()
    outcome: dict[str, object] = {}

    def run() -> None:
        outcome["result"] = solver.run(_model(), _spec(timeout_s=10.0), cancel_token=token)

    thread = threading.Thread(target=run)
    thread.start()
    time.sleep(0.1)
    token.cancel()
    thread.join(timeout=10.0)

    assert not thread.is_alive()
    result = outcome["result"]
    assert isinstance(result, SimulationResult)
    assert result.status is SimulationStatus.CANCELLED
    assert [diagnostic.code for diagnostic in result.diagnostics] == ["solver.cancelled"]

    monkeypatch.delenv("FAKE_MOMWIRE_DELAY")
    recovered = solver.run(_model(), _spec(timeout_s=10.0))

    assert recovered.status is SimulationStatus.COMPLETED
    solver.close()


def test_missing_executable_is_visible(tmp_path: Path) -> None:
    solver = MoMWireSolver(tmp_path / "missing-momwire")

    with pytest.raises(SolverNotAvailable):
        solver.version()

    result = solver.run(_model(), _spec())

    assert result.status is SimulationStatus.ERROR
    assert [diagnostic.code for diagnostic in result.diagnostics] == ["solver.not_available"]
    solver.close()


def test_only_the_pinned_bs2_basis_is_accepted(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="bs2"):
        MoMWireSolver(_fake_executable(tmp_path), basis="sg")


def test_closed_solver_reports_a_visible_error(tmp_path: Path) -> None:
    solver = MoMWireSolver(_fake_executable(tmp_path))
    solver.close()

    result = solver.run(_model(), _spec())

    assert result.status is SimulationStatus.ERROR
    assert [diagnostic.code for diagnostic in result.diagnostics] == ["solver.closed"]


def test_concurrent_runs_are_serialized_and_correct(tmp_path: Path) -> None:
    solver = MoMWireSolver(_fake_executable(tmp_path))
    results: list[object] = []
    results_lock = threading.Lock()

    def run() -> None:
        result = solver.run(_model(), _spec())
        with results_lock:
            results.append(result)

    threads = [threading.Thread(target=run) for _ in range(4)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=20.0)

    assert all(not thread.is_alive() for thread in threads)
    assert len(results) == 4
    assert all(
        isinstance(result, SimulationResult)
        and result.status is SimulationStatus.COMPLETED
        and result.frequencies
        and result.frequencies[0].impedance_ohm == pytest.approx(complex(68.544, -30.45))
        for result in results
    )
    solver.close()


def test_a_model_below_ground_fails_visibly_before_the_worker(
    tmp_path: Path,
) -> None:
    model = AntennaModel(
        name="below-ground",
        design_frequency_hz=14_100_000.0,
        wires=(
            Wire(
                "radiator",
                Point3D(-5.0, 0.0, -1.0),
                Point3D(5.0, 0.0, -1.0),
                0.001,
                COPPER,
            ),
        ),
        feed=FeedPoint("radiator", 5.0),
        environment=Environment(ground=GroundModel.perfect()),
    )
    solver = MoMWireSolver(_fake_executable(tmp_path))

    diagnostics = solver.validate(model, _spec())

    assert any(
        diagnostic.code == "geometry.below_ground" and diagnostic.severity is Severity.ERROR
        for diagnostic in diagnostics
    )
    result = solver.run(model, _spec())
    assert result.status is SimulationStatus.ERROR
    assert "geometry.below_ground" in [diagnostic.code for diagnostic in result.diagnostics]
    solver.close()


class _LateToken:
    def __init__(self, after: int = 1) -> None:
        self._calls = 0
        self._after = after

    def is_cancelled(self) -> bool:
        self._calls += 1
        return self._calls > self._after


def test_constructor_rejects_invalid_limits(tmp_path: Path) -> None:
    executable = _fake_executable(tmp_path)

    with pytest.raises(ValueError):
        MoMWireSolver(executable, max_output_bytes=0)
    with pytest.raises(ValueError):
        MoMWireSolver(executable, version_timeout_s=0)
    with pytest.raises(ValueError):
        MoMWireSolver(executable, startup_timeout_s=0)


def test_version_reports_a_launch_failure(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    solver = MoMWireSolver(_fake_executable(tmp_path))

    def fail(*args: object, **kwargs: object) -> object:
        raise OSError("boom")

    monkeypatch.setattr(solver_module.subprocess, "run", fail)

    with pytest.raises(SolverNotAvailable, match="could not run MoMWire"):
        solver.version()


def test_version_rejects_a_failed_command(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("FAKE_MOMWIRE_VERSION_FAIL", "1")
    solver = MoMWireSolver(_fake_executable(tmp_path))

    with pytest.raises(SolverNotAvailable, match="failed with exit code"):
        solver.version()


def test_cancel_before_start_does_not_launch_a_worker(tmp_path: Path) -> None:
    solver = MoMWireSolver(_fake_executable(tmp_path))
    token = _Token()
    token.cancel()

    result = solver.run(_model(), _spec(), cancel_token=token)

    assert result.status is SimulationStatus.CANCELLED
    assert solver.worker_count == 0
    solver.close()


def test_pool_checkout_timeout_is_visible(tmp_path: Path) -> None:
    solver = MoMWireSolver(_fake_executable(tmp_path), max_parallel_workers=1)
    worker = solver._checkout(time.monotonic() + 1.0, None)
    assert worker is not None
    try:
        result = solver.run(_model(), _spec(timeout_s=0.01))
    finally:
        solver._release(worker)

    assert result.status is SimulationStatus.ERROR
    assert [diagnostic.code for diagnostic in result.diagnostics] == ["solver.timeout"]
    solver.close()


def test_cancel_while_waiting_for_a_worker_is_visible(tmp_path: Path) -> None:
    solver = MoMWireSolver(_fake_executable(tmp_path), max_parallel_workers=1)
    worker = solver._checkout(time.monotonic() + 1.0, None)
    assert worker is not None
    try:
        result = solver.run(
            _model(),
            _spec(timeout_s=10.0),
            cancel_token=_LateToken(),
        )
    finally:
        solver._release(worker)

    assert result.status is SimulationStatus.CANCELLED
    solver.close()


def test_worker_startup_failure_is_visible(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("FAKE_MOMWIRE_NO_RESIDENT", "1")
    solver = MoMWireSolver(_fake_executable(tmp_path))

    result = solver.run(_model(), _spec())

    assert result.status is SimulationStatus.ERROR
    assert [diagnostic.code for diagnostic in result.diagnostics] == ["solver.not_available"]
    solver.close()


def test_worker_death_during_a_deck_is_visible(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("FAKE_MOMWIRE_DIE_ON_DECK", "1")
    solver = MoMWireSolver(_fake_executable(tmp_path))

    result = solver.run(_model(), _spec())

    assert result.status is SimulationStatus.ERROR
    assert [diagnostic.code for diagnostic in result.diagnostics] == ["solver.execution_error"]
    solver.close()


def test_malformed_frame_is_a_visible_error(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("FAKE_MOMWIRE_BAD_OUTPUT", "1")
    solver = MoMWireSolver(_fake_executable(tmp_path))

    result = solver.run(_model(), _spec())

    assert result.status is SimulationStatus.ERROR
    assert [diagnostic.code for diagnostic in result.diagnostics] == ["solver.execution_error"]
    solver.close()


def test_worker_stderr_is_captured(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("FAKE_MOMWIRE_STDERR", "1")
    solver = MoMWireSolver(_fake_executable(tmp_path))

    result = solver.run(_model(), _spec())

    assert result.status is SimulationStatus.COMPLETED
    assert "fake stderr" in result.stderr
    solver.close()


def test_writer_failure_is_a_visible_input_error(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    solver = MoMWireSolver(_fake_executable(tmp_path))

    def fail(*args: object, **kwargs: object) -> object:
        raise ValueError("bad deck")

    monkeypatch.setattr(solver_module, "write_nec2_input", fail)

    result = solver.run(_model(), _spec())

    assert result.status is SimulationStatus.ERROR
    assert [diagnostic.code for diagnostic in result.diagnostics] == ["solver.input_error"]
    solver.close()


class _FakeResidentWorker:
    """In-process worker used to exercise the pool without subprocesses."""

    started = 0
    active = 0
    max_active = 0
    closed = 0

    @classmethod
    def reset(cls) -> None:
        cls.started = 0
        cls.active = 0
        cls.max_active = 0
        cls.closed = 0

    def __init__(
        self,
        executable: Path,
        *,
        startup_timeout_s: float,
        max_output_bytes: int,
        env: object = None,
    ) -> None:
        del executable, startup_timeout_s, max_output_bytes, env
        type(self).started += 1
        self._alive = True

    def run(
        self,
        body: str,
        *,
        timeout_s: float,
        cancel_token: object = None,
    ) -> object:
        del body, timeout_s, cancel_token
        type(self).active += 1
        type(self).max_active = max(type(self).max_active, type(self).active)
        type(self).active -= 1
        return solver_module._WorkerResult("completed", frame="")

    def stderr_text(self) -> str:
        return ""

    def alive(self) -> bool:
        return self._alive

    def close(self) -> None:
        if self._alive:
            type(self).closed += 1
            self._alive = False


def test_pool_starts_bounded_workers_and_reuses_them(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _FakeResidentWorker.reset()
    monkeypatch.setattr(solver_module, "_ResidentWorker", _FakeResidentWorker)
    solver = MoMWireSolver(tmp_path / "fake", max_parallel_workers=2)

    first = solver._checkout(time.monotonic() + 1.0, None)
    second = solver._checkout(time.monotonic() + 1.0, None)
    assert first is not None
    assert second is not None
    assert first is not second
    assert solver.worker_count == 2
    assert _FakeResidentWorker.max_active == 0
    assert solver._checkout(time.monotonic() + 0.01, None) is None

    solver._release(first)
    reused = solver._checkout(time.monotonic() + 1.0, None)
    assert reused is first
    solver._release(reused)
    solver._release(second)
    solver.close()

    assert solver.worker_count == 0
    assert _FakeResidentWorker.closed == 2


def test_pool_replaces_a_dead_worker(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _FakeResidentWorker.reset()
    monkeypatch.setattr(solver_module, "_ResidentWorker", _FakeResidentWorker)
    solver = MoMWireSolver(tmp_path / "fake", max_parallel_workers=1)

    first = solver._checkout(time.monotonic() + 1.0, None)
    assert first is not None
    first._alive = False
    solver._release(first)
    replacement = solver._checkout(time.monotonic() + 1.0, None)

    assert replacement is not None
    assert replacement is not first
    assert _FakeResidentWorker.started == 2
    solver._release(replacement)
    solver.close()


def test_pool_close_closes_idle_workers(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _FakeResidentWorker.reset()
    monkeypatch.setattr(solver_module, "_ResidentWorker", _FakeResidentWorker)
    solver = MoMWireSolver(tmp_path / "fake", max_parallel_workers=2)
    first = solver._checkout(time.monotonic() + 1.0, None)
    second = solver._checkout(time.monotonic() + 1.0, None)
    assert first is not None
    assert second is not None
    solver._release(first)
    solver._release(second)

    solver.close()

    assert solver.worker_count == 0
    assert _FakeResidentWorker.closed == 2
    solver.close()
    assert _FakeResidentWorker.closed == 2


def test_set_parallel_workers_resizes_the_pool(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _FakeResidentWorker.reset()
    monkeypatch.setattr(solver_module, "_ResidentWorker", _FakeResidentWorker)
    solver = MoMWireSolver(tmp_path / "fake", max_parallel_workers=8)
    assert solver.capabilities().max_parallel_runs == 8
    assert solver.parallel_workers == 8

    first = solver._checkout(time.monotonic() + 1.0, None)
    second = solver._checkout(time.monotonic() + 1.0, None)
    assert first is not None
    assert second is not None
    solver._release(first)
    solver._release(second)

    assert solver.set_parallel_workers(1) == 1
    assert solver.worker_count == 1
    assert solver.parallel_workers == 1
    assert solver.set_parallel_workers(3) == 3
    assert solver.parallel_workers == 3
    solver.close()


def test_set_parallel_workers_rejects_invalid_counts_and_closed_solver(
    tmp_path: Path,
) -> None:
    solver = MoMWireSolver(_fake_executable(tmp_path))

    with pytest.raises(ValueError):
        solver.set_parallel_workers(0)
    with pytest.raises(ValueError):
        solver.set_parallel_workers(9)

    solver.close()
    with pytest.raises(RuntimeError, match="closed"):
        solver.set_parallel_workers(2)


def test_two_real_workers_overlap(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    trace = tmp_path / "trace.txt"
    monkeypatch.setenv("FAKE_MOMWIRE_TRACE", str(trace))
    monkeypatch.setenv("FAKE_MOMWIRE_DELAY", "0.2")
    solver = MoMWireSolver(_fake_executable(tmp_path), max_parallel_workers=2)
    results: list[object] = []
    lock = threading.Lock()

    def run() -> None:
        result = solver.run(_model(), _spec())
        with lock:
            results.append(result)

    threads = [threading.Thread(target=run) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=20.0)

    assert all(not thread.is_alive() for thread in threads)
    assert len(results) == 2
    assert all(
        isinstance(result, SimulationResult) and result.status is SimulationStatus.COMPLETED
        for result in results
    )

    events: list[tuple[float, int]] = []
    for line in trace.read_text(encoding="utf-8").splitlines():
        kind, _pid, timestamp = line.split()
        events.append((float(timestamp), 1 if kind == "start" else -1))
    active = 0
    max_active = 0
    for _, delta in sorted(events):
        active += delta
        max_active = max(max_active, active)
    assert max_active >= 2
    solver.close()


def test_pool_applies_a_one_thread_budget_when_parallel(
    tmp_path: Path,
) -> None:
    solver = MoMWireSolver(_fake_executable(tmp_path), max_parallel_workers=2)

    assert solver._worker_env() == {
        "MOMWIRE_THREADS": "1",
        "OMP_NUM_THREADS": "1",
        "OPENBLAS_NUM_THREADS": "1",
    }
    solver.set_parallel_workers(1)
    assert solver._worker_env() is None
    solver.close()


def test_supported_pool_can_start_single_run_by_default(tmp_path: Path) -> None:
    solver = MoMWireSolver(
        _fake_executable(tmp_path),
        max_parallel_workers=8,
        initial_parallel_workers=1,
    )

    assert solver.capabilities().max_parallel_runs == 8
    assert solver.parallel_workers == 1
    assert solver._worker_env() is None
    assert solver.set_parallel_workers(3) == 3
    assert solver.parallel_workers == 3
    solver.close()
