# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""MoMWire resident-process adapter.

The first experimental slice pins the Galerkin ``bs2`` basis and keeps one
resident ``momwire-nec2c-bs2`` worker per solver instance. Decks are framed
with ``NX`` and the NEC-style printout is parsed and normalized by the same
code path as ``nec2c``. A timeout or cancellation kills the worker; the next
run starts a fresh one. This module never imports the optional ``momwire``
package: the project environment only launches the console script.
"""

from __future__ import annotations

import contextlib
import queue
import subprocess
import threading
import time
from collections import deque
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from ...application.discretization import validate_segmentation
from ...application.fingerprint import model_fingerprint
from ...application.ports.antenna_solver import ProgressCallback
from ...application.ports.cancellation import CancelToken
from ...domain.antennas.antenna import AntennaModel
from ...domain.common.time import utc_now
from ...domain.common.validation import Diagnostic, Severity, has_errors
from ...domain.simulation.result import SimulationResult, SimulationStatus
from ...domain.simulation.solver import SolverCapabilities, SolverMetadata
from ...domain.simulation.spec import SimulationSpec
from ..assumptions import validate_nec2_assumptions
from ..nec2.errors import SolverExecutionError, SolverNotAvailable, SolverOutputTooLarge
from ..nec2.input_writer import write_nec2_input
from ..nec2.normalization import normalize_nec2_result
from ..nec2.parser import Nec2ParseError, parse_nec2_output
from ..process_flags import creation_flags
from .capabilities import MOMWIRE_CAPABILITIES

DEFAULT_MAX_OUTPUT_BYTES = 50 * 1024 * 1024
DEFAULT_VERSION_TIMEOUT_S = 10.0
DEFAULT_STARTUP_TIMEOUT_S = 10.0
PROCESS_POLL_INTERVAL_S = 0.05
BASIS = "bs2"
_VERSION_PREFIX = "VERSION:"
_WARMUP_DECK = "CM AntennaDesk warmup\nNX\n"


def _resident_body(deck: str) -> str:
    lines = deck.rstrip().splitlines()
    while lines and lines[-1].strip().upper() in {"EN", "NX"}:
        lines.pop()
    return "\n".join(lines)


@dataclass(frozen=True, slots=True)
class _WorkerResult:
    status: str
    frame: str = ""
    error: str = ""


class _ResidentWorker:
    """One pinned-basis MoMWire daemon and its ``NX`` framing."""

    def __init__(
        self,
        executable: Path,
        *,
        startup_timeout_s: float,
        max_output_bytes: int,
    ) -> None:
        self._max_output_bytes = max_output_bytes
        self._process = subprocess.Popen(  # noqa: S603 - configured executable
            [str(executable)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            creationflags=creation_flags(),
        )
        self._stderr: deque[str] = deque(maxlen=200)
        self._stderr_thread = threading.Thread(target=self._drain_stderr, daemon=True)
        self._stderr_thread.start()
        self._warmup(startup_timeout_s)

    def _drain_stderr(self) -> None:
        if self._process.stderr is None:
            return
        for line in self._process.stderr:
            self._stderr.append(line)

    def _warmup(self, timeout_s: float) -> None:
        if self._process.stdin is None:
            raise SolverNotAvailable("MoMWire worker has no stdin")
        self._process.stdin.write(_WARMUP_DECK)
        self._process.stdin.flush()
        # The stock daemon reads the first line before printing its banner.
        # The first version line is the greeting; the second closes the
        # discarded warm-up frame.
        greeting = self._read_frame(timeout_s, None)
        if greeting.status != "completed":
            detail = greeting.error or greeting.status
            raise SolverNotAvailable(f"MoMWire worker failed to start: {detail}")
        warmup = self._read_frame(timeout_s, None)
        if warmup.status != "completed":
            detail = warmup.error or warmup.status
            raise SolverNotAvailable(f"MoMWire worker failed to start: {detail}")

    def _read_frame(
        self,
        timeout_s: float,
        cancel_token: CancelToken | None,
        *,
        write_body: str | None = None,
    ) -> _WorkerResult:
        if self._process.stdin is None or self._process.stdout is None:
            return _WorkerResult("error", error="MoMWire worker pipes are unavailable")
        if write_body is not None:
            try:
                self._process.stdin.write(write_body)
                self._process.stdin.flush()
            except OSError as exc:
                return _WorkerResult("error", error=str(exc))

        result_queue: queue.Queue[tuple[str, object]] = queue.Queue()

        def read() -> None:
            lines: list[str] = []
            size = 0
            try:
                while True:
                    line = self._process.stdout.readline() if self._process.stdout else ""
                    if not line:
                        raise SolverExecutionError("MoMWire worker exited during a deck")
                    size += len(line)
                    if size > self._max_output_bytes:
                        raise SolverOutputTooLarge(
                            "MoMWire output is too large "
                            f"({size} bytes; limit is {self._max_output_bytes})"
                        )
                    lines.append(line)
                    if line.startswith(_VERSION_PREFIX):
                        result_queue.put(("ok", "".join(lines)))
                        return
            except Exception as exc:
                result_queue.put(("error", exc))

        reader = threading.Thread(target=read, daemon=True)
        reader.start()
        deadline = time.monotonic() + timeout_s
        while True:
            if cancel_token is not None and cancel_token.is_cancelled():
                self.kill()
                reader.join(timeout=2.0)
                return _WorkerResult("cancelled")
            remaining_s = deadline - time.monotonic()
            if remaining_s <= 0.0:
                self.kill()
                reader.join(timeout=2.0)
                return _WorkerResult("timeout")
            try:
                kind, value = result_queue.get(timeout=min(PROCESS_POLL_INTERVAL_S, remaining_s))
            except queue.Empty:
                continue
            if kind == "ok":
                return _WorkerResult("completed", frame=str(value))
            self.kill()
            reader.join(timeout=2.0)
            return _WorkerResult("error", error=str(value))

    def run(
        self,
        body: str,
        *,
        timeout_s: float,
        cancel_token: CancelToken | None,
    ) -> _WorkerResult:
        return self._read_frame(
            timeout_s,
            cancel_token,
            write_body=_resident_body(body) + "\nNX\n",
        )

    def stderr_text(self) -> str:
        return "".join(self._stderr)

    def alive(self) -> bool:
        return self._process.poll() is None

    def kill(self) -> None:
        if self._process.poll() is None:
            with contextlib.suppress(OSError):
                self._process.kill()
        with contextlib.suppress(subprocess.TimeoutExpired):
            self._process.wait(timeout=5.0)

    def close(self) -> None:
        if self._process.poll() is None:
            with contextlib.suppress(OSError):
                self._process.terminate()
            try:
                self._process.wait(timeout=5.0)
            except subprocess.TimeoutExpired:
                self.kill()
                return
        with contextlib.suppress(OSError):
            if self._process.stdin is not None:
                self._process.stdin.close()


class MoMWireSolver:
    """Run MoMWire through one resident ``bs2`` worker."""

    def __init__(
        self,
        executable: Path,
        *,
        basis: str = BASIS,
        max_output_bytes: int = DEFAULT_MAX_OUTPUT_BYTES,
        version_timeout_s: float = DEFAULT_VERSION_TIMEOUT_S,
        startup_timeout_s: float = DEFAULT_STARTUP_TIMEOUT_S,
    ) -> None:
        if basis != BASIS:
            raise ValueError(f"the MoMWire MVP supports only the {BASIS} basis")
        if max_output_bytes <= 0:
            raise ValueError("max_output_bytes must be positive")
        if version_timeout_s <= 0 or startup_timeout_s <= 0:
            raise ValueError("solver timeouts must be positive")
        self._executable = Path(executable).expanduser().resolve()
        self._basis = basis
        self._max_output_bytes = max_output_bytes
        self._version_timeout_s = version_timeout_s
        self._startup_timeout_s = startup_timeout_s
        self._metadata: SolverMetadata | None = None
        self._worker: _ResidentWorker | None = None
        self._lock = threading.Lock()
        self._closed = False

    def capabilities(self) -> SolverCapabilities:
        return MOMWIRE_CAPABILITIES

    def version(self) -> SolverMetadata:
        if self._metadata is not None:
            return self._metadata
        if not self._executable.is_file():
            raise SolverNotAvailable(f"MoMWire executable not found: {self._executable}")
        try:
            completed = subprocess.run(  # noqa: S603 - configured executable
                [str(self._executable), "-version"],
                capture_output=True,
                text=True,
                timeout=self._version_timeout_s,
                check=False,
                creationflags=creation_flags(),
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise SolverNotAvailable(f"could not run MoMWire: {exc}") from exc
        output = (completed.stdout or completed.stderr or "").strip()
        if completed.returncode != 0 or not output:
            raise SolverNotAvailable(
                f"MoMWire -version failed with exit code {completed.returncode}"
            )
        parts = output.split()
        version = parts[-1] if parts else "unknown"
        engine = " ".join(parts[1:-1]) if len(parts) > 2 else self._executable.name
        self._metadata = SolverMetadata(
            name="MoMWire",
            version=version,
            executable=str(self._executable),
            basis=self._basis,
            engine=engine,
            experimental=True,
        )
        return self._metadata

    def validate(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
    ) -> tuple[Diagnostic, ...]:
        return (
            *validate_segmentation(model, spec),
            *validate_nec2_assumptions(model, spec),
        )

    def close(self) -> None:
        self._closed = True
        with self._lock:
            if self._worker is not None:
                self._worker.close()
                self._worker = None

    def run(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        *,
        progress_callback: ProgressCallback | None = None,
        cancel_token: CancelToken | None = None,
    ) -> SimulationResult:
        del progress_callback
        started_at = utc_now()
        diagnostics = list(self.validate(model, spec))
        if has_errors(diagnostics):
            return self._empty_result(
                model=model,
                spec=spec,
                solver=self._unavailable_metadata(),
                status=SimulationStatus.ERROR,
                diagnostics=diagnostics,
                started_at=started_at,
            )
        if self._closed:
            return self._empty_result(
                model=model,
                spec=spec,
                solver=self._unavailable_metadata(),
                status=SimulationStatus.ERROR,
                diagnostics=[
                    Diagnostic(
                        code="solver.closed",
                        severity=Severity.ERROR,
                        message="the MoMWire solver has been closed",
                        field="solver",
                    )
                ],
                started_at=started_at,
            )
        if cancel_token is not None and cancel_token.is_cancelled():
            return self._cancelled_result(model, spec, started_at)

        try:
            metadata = self.version()
        except SolverNotAvailable as exc:
            return self._empty_result(
                model=model,
                spec=spec,
                solver=self._unavailable_metadata(),
                status=SimulationStatus.ERROR,
                diagnostics=[
                    Diagnostic(
                        code="solver.not_available",
                        severity=Severity.ERROR,
                        message=str(exc),
                        field="solver",
                    )
                ],
                started_at=started_at,
            )

        try:
            deck = write_nec2_input(model, spec)
        except ValueError as exc:
            return self._empty_result(
                model=model,
                spec=spec,
                solver=metadata,
                status=SimulationStatus.ERROR,
                diagnostics=[
                    Diagnostic(
                        code="solver.input_error",
                        severity=Severity.ERROR,
                        message=str(exc),
                        field="solver",
                    )
                ],
                started_at=started_at,
            )

        deadline = time.monotonic() + spec.timeout_s
        while True:
            if cancel_token is not None and cancel_token.is_cancelled():
                return self._cancelled_result(model, spec, started_at)
            remaining_s = deadline - time.monotonic()
            if remaining_s <= 0.0:
                return self._timeout_result(model, spec, metadata, started_at, spec.timeout_s)
            if self._lock.acquire(timeout=min(PROCESS_POLL_INTERVAL_S, remaining_s)):
                break

        try:
            try:
                worker = self._ensure_worker()
            except (OSError, SolverExecutionError, SolverNotAvailable) as exc:
                return self._empty_result(
                    model=model,
                    spec=spec,
                    solver=metadata,
                    status=SimulationStatus.ERROR,
                    diagnostics=[
                        Diagnostic(
                            code="solver.not_available",
                            severity=Severity.ERROR,
                            message=str(exc),
                            field="solver",
                        )
                    ],
                    started_at=started_at,
                )
            remaining_s = max(0.0, deadline - time.monotonic())
            result = worker.run(
                deck.text,
                timeout_s=remaining_s,
                cancel_token=cancel_token,
            )
            stderr = worker.stderr_text()
            if result.status == "cancelled":
                return self._cancelled_result(model, spec, started_at, stderr=stderr)
            if result.status == "timeout":
                return self._timeout_result(
                    model, spec, metadata, started_at, spec.timeout_s, stderr=stderr
                )
            if result.status == "error":
                return self._empty_result(
                    model=model,
                    spec=spec,
                    solver=metadata,
                    status=SimulationStatus.ERROR,
                    diagnostics=[
                        Diagnostic(
                            code="solver.execution_error",
                            severity=Severity.ERROR,
                            message=result.error,
                            field="solver",
                        )
                    ],
                    started_at=started_at,
                    raw_input=deck.text,
                    stderr=stderr,
                )
            output_text = result.frame
            parsed = parse_nec2_output(output_text)
            finished_at = utc_now()
            return normalize_nec2_result(
                model=model,
                spec=spec,
                deck=deck,
                parsed=parsed,
                solver=metadata,
                diagnostics=diagnostics,
                raw_input=deck.text,
                raw_output=output_text,
                stderr=stderr,
                started_at=started_at,
                finished_at=finished_at,
            )
        except (Nec2ParseError, SolverExecutionError, ValueError) as exc:
            return self._empty_result(
                model=model,
                spec=spec,
                solver=metadata,
                status=SimulationStatus.ERROR,
                diagnostics=[
                    Diagnostic(
                        code="solver.execution_error",
                        severity=Severity.ERROR,
                        message=str(exc),
                        field="solver",
                    )
                ],
                started_at=started_at,
                raw_input=deck.text,
                stderr=self._worker.stderr_text() if self._worker is not None else "",
            )
        finally:
            self._lock.release()

    def _ensure_worker(self) -> _ResidentWorker:
        if self._worker is not None and self._worker.alive():
            return self._worker
        if self._worker is not None:
            self._worker.close()
        self._worker = _ResidentWorker(
            self._executable,
            startup_timeout_s=self._startup_timeout_s,
            max_output_bytes=self._max_output_bytes,
        )
        return self._worker

    def _unavailable_metadata(self) -> SolverMetadata:
        return SolverMetadata(
            name="MoMWire",
            version="unavailable",
            executable=str(self._executable),
            basis=self._basis,
            experimental=True,
        )

    def _cancelled_result(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        started_at: datetime,
        *,
        stderr: str = "",
    ) -> SimulationResult:
        return self._empty_result(
            model=model,
            spec=spec,
            solver=self._metadata or self._unavailable_metadata(),
            status=SimulationStatus.CANCELLED,
            diagnostics=[
                Diagnostic(
                    code="solver.cancelled",
                    severity=Severity.WARNING,
                    message="simulation cancelled",
                )
            ],
            started_at=started_at,
            stderr=stderr,
        )

    def _timeout_result(
        self,
        model: AntennaModel,
        spec: SimulationSpec,
        solver: SolverMetadata,
        started_at: datetime,
        timeout_s: float,
        *,
        stderr: str = "",
    ) -> SimulationResult:
        return self._empty_result(
            model=model,
            spec=spec,
            solver=solver,
            status=SimulationStatus.ERROR,
            diagnostics=[
                Diagnostic(
                    code="solver.timeout",
                    severity=Severity.ERROR,
                    message=f"MoMWire did not finish within {timeout_s:g} seconds",
                )
            ],
            started_at=started_at,
            stderr=stderr,
        )

    def _empty_result(
        self,
        *,
        model: AntennaModel,
        spec: SimulationSpec,
        solver: SolverMetadata,
        status: SimulationStatus,
        diagnostics: list[Diagnostic],
        started_at: datetime,
        raw_input: str = "",
        raw_output: str = "",
        stderr: str = "",
    ) -> SimulationResult:
        finished_at = utc_now()
        return SimulationResult(
            status=status,
            spec=spec,
            model_fingerprint=model_fingerprint(model, spec),
            solver=solver,
            frequencies=(),
            diagnostics=tuple(diagnostics),
            raw_input=raw_input,
            raw_output=raw_output,
            stderr=stderr,
            duration_s=(finished_at - started_at).total_seconds(),
            started_at=started_at,
            finished_at=finished_at,
        )
