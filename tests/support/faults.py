# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Reusable test-only boundary faults.

These helpers inject failure at real process/filesystem boundaries without
adding production hooks. They are intentionally small and deterministic.
"""

from __future__ import annotations

import errno
from pathlib import Path

import pytest

from antennadesk.persistence import container as container_module
from antennadesk.simulation.nec2 import solver as solver_module


def fail_os_replace(
    monkeypatch: pytest.MonkeyPatch,
    error: OSError | None = None,
) -> None:
    """Make the container's atomic replace fail after the temporary write."""

    failure = error or OSError(errno.ENOSPC, "No space left on device")

    def failing_replace(source: object, destination: object) -> None:
        del source, destination
        raise failure

    monkeypatch.setattr(container_module.os, "replace", failing_replace)


def fail_fsync(
    monkeypatch: pytest.MonkeyPatch,
    error: OSError | None = None,
) -> None:
    """Make the container's fsync fail while the temporary file is open."""

    failure = error or OSError(errno.EIO, "simulated fsync failure")

    def failing_fsync(fd: int) -> None:
        del fd
        raise failure

    monkeypatch.setattr(container_module.os, "fsync", failing_fsync)


def fail_process_spawn(
    monkeypatch: pytest.MonkeyPatch,
    error: OSError | None = None,
) -> None:
    """Make the nec2c process spawn fail before any child exists."""

    failure = error or OSError("simulated spawn failure")

    def failing_popen(*args: object, **kwargs: object) -> None:
        del args, kwargs
        raise failure

    monkeypatch.setattr(solver_module.subprocess, "Popen", failing_popen)


def truncate_file(path: Path, *, keep_bytes: int = 64) -> None:
    """Leave a bounded, non-empty prefix of a previously valid file."""

    data = path.read_bytes()
    path.write_bytes(data[: max(1, min(keep_bytes, len(data)))])
