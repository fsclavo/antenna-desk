#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""MoMWire process lifecycle and concurrency probe (MW4).

Compares four designs on the same decks:

1. a fresh ``momwire-nec2c-bs2`` process per run;
2. a resident process per worker, using MoMWire's ``NX`` deck framing;
3. the in-process drop-in with one pinned basis and a global lock;
4. the direct solver API with a ``CancelToken``.

It also reproduces the mixed-basis race, measures process-level timeout and
crash recovery, and exercises a small parallel worker pool. This is a
development-only spike: it never imports MoMWire in the project environment
and does not change the production solver path.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import statistics
import subprocess
import sys
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.environment.ground import FREE_SPACE
from antennadesk.domain.simulation.far_field import FarFieldRequest
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.nec2.input_writer import write_nec2_input

MOMWIRE_PYTHON = os.environ.get("MOMWIRE_PYTHON")
VERSION_MARKER = "VERSION:nec2c.ae6ty.momwire.9.1"
INPROCESS_HELPER = Path(__file__).with_name("momwire_inprocess_probe.py")
DIRECT_HELPER = Path(__file__).with_name("momwire_direct_probe.py")


def _executable() -> Path | None:
    if not MOMWIRE_PYTHON:
        return None
    python = Path(MOMWIRE_PYTHON)
    if not python.is_file():
        return None
    executable = python.with_name("momwire-nec2c-bs2")
    return executable if executable.is_file() else None


def _momwire_available() -> bool:
    if not MOMWIRE_PYTHON or not Path(MOMWIRE_PYTHON).is_file():
        return False
    completed = subprocess.run(  # noqa: S603 - configured interpreter
        [MOMWIRE_PYTHON, "-c", "import momwire"],
        capture_output=True,
        text=True,
        check=False,
    )
    return completed.returncode == 0


def _deck(
    *,
    frequency_hz: float = 14_100_000.0,
    length_m: float = 10.1,
    height_m: float = 10.0,
    radius_m: float = 0.001,
    segments: int = 9,
    far_field: bool = True,
    theta_count: int = 19,
    phi_count: int = 9,
) -> str:
    parameters = DipoleParameters(
        frequency_hz=frequency_hz,
        total_length_m=length_m,
        height_m=height_m,
        wire_radius_m=radius_m,
        ground=FREE_SPACE,
    )
    model = parameters.to_antenna()
    request = (
        FarFieldRequest(
            enabled=True,
            theta_stop_deg=90.0,
            theta_count=theta_count,
            phi_stop_deg=360.0,
            phi_count=phi_count,
        )
        if far_field
        else FarFieldRequest(enabled=False)
    )
    spec = SimulationSpec(
        frequency_plan=FrequencyPlan.single(frequency_hz),
        segmentation=SegmentationPolicy(segments_per_wire=segments),
        far_field=request,
        include_conductor_losses=True,
    )
    return write_nec2_input(model, spec).text


def _impedance(text: str) -> complex | None:
    from antennadesk.simulation.nec2.parser import parse_nec2_output

    parsed = parse_nec2_output(text)
    if not parsed.frequencies:
        return None
    parameters = parsed.frequencies[0].input_parameters
    if not parameters:
        return None
    return parameters[0].impedance_ohm


def _resident_body(deck: str) -> str:
    lines = deck.rstrip().splitlines()
    while lines and lines[-1].strip().upper() in {"EN", "NX"}:
        lines.pop()
    return "\n".join(lines)


@dataclass
class ResidentWorker:
    executable: Path
    process: subprocess.Popen[str]
    startup_s: float

    @classmethod
    def start(cls, executable: Path) -> ResidentWorker:
        process = subprocess.Popen(  # noqa: S603 - configured executable
            [str(executable)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            bufsize=1,
        )
        if process.stdin is None or process.stdout is None:
            raise RuntimeError("MoMWire worker pipes are unavailable")
        # The stock daemon reads the first line before it prints its banner, so
        # a warm-up frame is needed to bring the resident loop to the banner
        # state. The first version line is the greeting; the second closes the
        # discarded warm-up frame.
        process.stdin.write("CM MW4 warmup\nNX\n")
        process.stdin.flush()
        began = time.perf_counter()
        version_count = 0
        startup_s = 0.0
        while version_count < 2:
            line = process.stdout.readline()
            if not line:
                raise RuntimeError("MoMWire worker exited during startup")
            if VERSION_MARKER in line:
                version_count += 1
                if version_count == 1:
                    startup_s = time.perf_counter() - began
        return cls(executable, process, startup_s)

    def run(self, deck: str) -> tuple[str, float]:
        if self.process.stdin is None or self.process.stdout is None:
            raise RuntimeError("MoMWire worker pipes are unavailable")
        began = time.perf_counter()
        self.process.stdin.write(_resident_body(deck) + "\nNX\n")
        self.process.stdin.flush()
        lines: list[str] = []
        while True:
            line = self.process.stdout.readline()
            if not line:
                raise RuntimeError("MoMWire worker exited during a deck")
            lines.append(line)
            if VERSION_MARKER in line:
                break
        return "".join(lines), time.perf_counter() - began

    def terminate(self) -> float:
        began = time.perf_counter()
        self.process.terminate()
        try:
            self.process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait(timeout=10)
        return time.perf_counter() - began

    def kill(self) -> float:
        began = time.perf_counter()
        self.process.kill()
        self.process.wait(timeout=10)
        return time.perf_counter() - began

    def close(self) -> None:
        if self.process.stdin is not None:
            with contextlib.suppress(OSError):
                self.process.stdin.close()
        try:
            self.process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.terminate()


def _percentile(values: list[float], fraction: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, round((len(ordered) - 1) * fraction)))
    return ordered[index]


def _stats(times: list[float]) -> dict[str, float]:
    return {
        "count": len(times),
        "median_s": statistics.median(times) if times else 0.0,
        "p95_s": _percentile(times, 0.95),
        "min_s": min(times) if times else 0.0,
        "max_s": max(times) if times else 0.0,
        "total_s": sum(times),
    }


def _subprocess_run(executable: Path, deck: str) -> tuple[complex | None, float, str]:
    began = time.perf_counter()
    completed = subprocess.run(  # noqa: S603 - configured executable
        [str(executable)],
        input=deck,
        capture_output=True,
        text=True,
        check=False,
    )
    elapsed = time.perf_counter() - began
    if completed.returncode != 0:
        return None, elapsed, completed.stderr.strip()[:400]
    return _impedance(completed.stdout), elapsed, completed.stderr.strip()[:400]


def _measure_subprocess(
    executable: Path, decks: list[str], baseline: complex | None
) -> dict[str, Any]:
    times: list[float] = []
    values: list[complex | None] = []
    errors: list[str] = []
    for deck in decks:
        value, elapsed, error = _subprocess_run(executable, deck)
        times.append(elapsed)
        values.append(value)
        if error:
            errors.append(error)
    wrong = 0
    if baseline is not None:
        wrong = sum(
            1
            for value in values
            if value is None
            or max(abs(value.real - baseline.real), abs(value.imag - baseline.imag)) > 0.05
        )
    return {
        "startup_s": None,
        "times": _stats(times),
        "wrong": wrong,
        "errors": errors[:3],
    }


def _measure_resident(
    executable: Path, decks: list[str], baseline: complex | None
) -> dict[str, Any]:
    worker = ResidentWorker.start(executable)
    times: list[float] = []
    values: list[complex | None] = []
    errors: list[str] = []
    try:
        for deck in decks:
            try:
                frame, elapsed = worker.run(deck)
                times.append(elapsed)
                values.append(_impedance(frame))
            except Exception as exc:
                errors.append(f"{type(exc).__name__}: {exc}")
                break
    finally:
        worker.close()
    wrong = 0
    if baseline is not None:
        wrong = sum(
            1
            for value in values
            if value is None
            or max(abs(value.real - baseline.real), abs(value.imag - baseline.imag)) > 0.05
        )
    return {
        "startup_s": worker.startup_s,
        "times": _stats(times),
        "wrong": wrong,
        "errors": errors[:3],
    }


def _measure_parallel(
    executable: Path, decks: list[str], worker_count: int, baseline: complex | None
) -> dict[str, Any]:
    results: list[tuple[complex | None, float]] = []
    results_lock = threading.Lock()
    subsets = [decks[index::worker_count] for index in range(worker_count)]

    def run_worker(subset: list[str]) -> None:
        worker = ResidentWorker.start(executable)
        try:
            for deck in subset:
                frame, elapsed = worker.run(deck)
                with results_lock:
                    results.append((_impedance(frame), elapsed))
        finally:
            worker.close()

    began = time.perf_counter()
    threads = [threading.Thread(target=run_worker, args=(subset,)) for subset in subsets]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    wall_s = time.perf_counter() - began
    values = [value for value, _elapsed in results]
    times = [elapsed for _value, elapsed in results]
    wrong = 0
    if baseline is not None:
        wrong = sum(
            1
            for value in values
            if value is None
            or max(abs(value.real - baseline.real), abs(value.imag - baseline.imag)) > 0.05
        )
    return {
        "workers": worker_count,
        "decks": len(decks),
        "wall_s": wall_s,
        "times": _stats(times),
        "wrong": wrong,
    }


def _measure_timeout(
    executable: Path, deck: str, baseline: complex | None, timeout_s: float
) -> dict[str, Any]:
    worker = ResidentWorker.start(executable)
    outcome: dict[str, Any] = {}
    timed_out = False
    kill_s = 0.0

    def run() -> None:
        try:
            frame, elapsed = worker.run(deck)
            outcome["impedance"] = _impedance(frame)
            outcome["seconds"] = elapsed
        except Exception as exc:
            outcome["error"] = f"{type(exc).__name__}: {exc}"

    thread = threading.Thread(target=run)
    thread.start()
    thread.join(timeout=timeout_s)
    if thread.is_alive():
        timed_out = True
        kill_s = worker.kill()
        thread.join(timeout=10)
    else:
        worker.close()
    value = outcome.get("impedance")
    wrong = 0
    if isinstance(value, complex) and baseline is not None:
        wrong = int(max(abs(value.real - baseline.real), abs(value.imag - baseline.imag)) > 0.05)
    return {
        "timeout_s": timeout_s,
        "timed_out": timed_out,
        "kill_s": kill_s,
        "outcome": outcome,
        "wrong": wrong,
    }


def _measure_crash(
    executable: Path, healthy_deck: str, heavy_deck: str, baseline: complex | None
) -> dict[str, Any]:
    worker = ResidentWorker.start(executable)
    first_frame, _first_s = worker.run(healthy_deck)
    if worker.process.stdin is not None:
        worker.process.stdin.write(_resident_body(heavy_deck) + "\nNX\n")
        worker.process.stdin.flush()
    time.sleep(0.1)
    kill_s = worker.kill()
    restarted = ResidentWorker.start(executable)
    try:
        second_frame, second_s = restarted.run(healthy_deck)
    finally:
        restarted.close()
    first = _impedance(first_frame)
    second = _impedance(second_frame)
    wrong = 0
    if baseline is not None:
        for value in (first, second):
            if (
                value is None
                or max(abs(value.real - baseline.real), abs(value.imag - baseline.imag)) > 0.05
            ):
                wrong += 1
    return {
        "kill_s": kill_s,
        "restart_s": restarted.startup_s,
        "second_deck_s": second_s,
        "wrong": wrong,
    }


def _run_helper(helper: Path, mode: str, payload: dict[str, Any], timeout: float) -> Any:
    if not MOMWIRE_PYTHON:
        return {"error": "MOMWIRE_PYTHON is not set"}
    completed = subprocess.run(  # noqa: S603 - configured interpreter
        [MOMWIRE_PYTHON, str(helper), "--mode", mode],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
    )
    if completed.returncode != 0:
        return {
            "error": f"helper exited {completed.returncode}",
            "stderr": completed.stderr.strip()[:800],
        }
    try:
        return json.loads(completed.stdout)
    except json.JSONDecodeError as exc:
        return {"error": f"invalid helper JSON: {exc}", "stdout": completed.stdout[:800]}


def _run_direct(payload: dict[str, Any], timeout: float) -> Any:
    if not MOMWIRE_PYTHON:
        return {"error": "MOMWIRE_PYTHON is not set"}
    completed = subprocess.run(  # noqa: S603 - configured interpreter
        [MOMWIRE_PYTHON, str(DIRECT_HELPER)],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
    )
    if completed.returncode != 0:
        return {
            "error": f"helper exited {completed.returncode}",
            "stderr": completed.stderr.strip()[:800],
        }
    try:
        return json.loads(completed.stdout)
    except json.JSONDecodeError as exc:
        return {"error": f"invalid helper JSON: {exc}", "stdout": completed.stdout[:800]}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json-output", type=Path)
    parser.add_argument("--decks", type=int, default=8)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--mixed-tasks", type=int, default=320)
    parser.add_argument("--mixed-threads", type=int, default=16)
    parser.add_argument("--timeout-s", type=float, default=0.2)
    args = parser.parse_args(argv)
    executable = _executable()
    if executable is None or not _momwire_available():
        print("MoMWire skipped: set MOMWIRE_PYTHON to an environment with MoMWire.")
        return 0
    if not INPROCESS_HELPER.is_file() or not DIRECT_HELPER.is_file():
        print("MoMWire skipped: lifecycle helper scripts are missing.", file=sys.stderr)
        return 2

    light = _deck()
    basis_sensitive = _deck(
        frequency_hz=14_100_000.0,
        length_m=10.1,
        height_m=10.0,
        radius_m=0.05,
        segments=100,
    )
    heavy = _deck(
        frequency_hz=14_100_000.0,
        length_m=10.1,
        height_m=10.0,
        segments=1000,
        far_field=False,
    )
    decks = [light] * args.decks
    baseline = _subprocess_run(executable, light)[0]

    report: dict[str, Any] = {
        "momwire": MOMWIRE_PYTHON,
        "momwire_executable": str(executable),
        "decks": args.decks,
        "baseline_impedance": [baseline.real, baseline.imag] if baseline is not None else None,
    }
    print("MW4 MoMWire lifecycle probe")
    print(f"baseline Z: {baseline}")

    subprocess_result = _measure_subprocess(executable, decks, baseline)
    report["subprocess_per_run"] = subprocess_result
    print(
        "subprocess per run: "
        f"median {subprocess_result['times']['median_s']:.3f} s, "
        f"p95 {subprocess_result['times']['p95_s']:.3f} s, "
        f"wrong {subprocess_result['wrong']}"
    )

    resident_result = _measure_resident(executable, decks, baseline)
    report["resident_per_worker"] = resident_result
    print(
        "resident per worker: "
        f"startup {resident_result['startup_s']:.3f} s, "
        f"median {resident_result['times']['median_s']:.3f} s, "
        f"p95 {resident_result['times']['p95_s']:.3f} s, "
        f"wrong {resident_result['wrong']}"
    )

    locked_result = _run_helper(
        INPROCESS_HELPER,
        "locked",
        {
            "basis": "bs2",
            "decks": decks,
            "threads": args.workers,
            "baseline": [baseline.real, baseline.imag] if baseline is not None else None,
        },
        timeout=300.0,
    )
    report["inprocess_locked"] = locked_result
    if "times_s" in locked_result:
        print(
            "in-process locked: "
            f"startup {locked_result['startup_s']:.3f} s, "
            f"median {statistics.median(locked_result['times_s']):.3f} s, "
            f"wrong {locked_result['wrong']}, errors {len(locked_result['errors'])}"
        )

    mixed_result = _run_helper(
        INPROCESS_HELPER,
        "mixed",
        {
            "deck": basis_sensitive,
            "tasks": args.mixed_tasks,
            "threads": args.mixed_threads,
            "bases": ["bs2", "sg"],
        },
        timeout=600.0,
    )
    report["mixed_basis"] = mixed_result
    if "wrong" in mixed_result:
        print(
            "mixed basis: "
            f"{mixed_result['wrong']} wrong / {mixed_result['completed']} tasks, "
            f"errors {mixed_result['errors']}, wall {mixed_result['wall_s']:.2f} s"
        )

    parallel_result = _measure_parallel(
        executable, [light] * (args.decks * 2), args.workers, baseline
    )
    report["parallel_workers"] = parallel_result
    print(
        "parallel workers: "
        f"{parallel_result['workers']} workers, {parallel_result['decks']} decks, "
        f"wall {parallel_result['wall_s']:.3f} s, wrong {parallel_result['wrong']}"
    )

    timeout_result = _measure_timeout(executable, heavy, baseline, args.timeout_s)
    report["timeout"] = timeout_result
    print(
        f"timeout: timed_out={timeout_result['timed_out']}, kill {timeout_result['kill_s']:.3f} s"
    )

    crash_result = _measure_crash(executable, light, heavy, baseline)
    report["crash_recovery"] = crash_result
    print(
        "crash recovery: "
        f"kill {crash_result['kill_s']:.3f} s, "
        f"restart {crash_result['restart_s']:.3f} s, "
        f"wrong {crash_result['wrong']}"
    )

    direct_complete = _run_direct(
        {"deck": heavy, "basis": "bs2", "cancel_after_s": None},
        timeout=120.0,
    )
    direct_cancel = _run_direct(
        {"deck": heavy, "basis": "bs2", "cancel_after_s": 0.05},
        timeout=120.0,
    )
    report["direct_api"] = {
        "completed": direct_complete,
        "cancelled": direct_cancel,
    }
    print(
        "direct API: "
        f"complete {direct_complete.get('seconds', 'n/a')} s, "
        f"cancel {direct_cancel.get('outcome', 'n/a')} "
        f"in {direct_cancel.get('seconds', 'n/a')} s"
    )

    if args.json_output is not None:
        args.json_output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
