# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Locate a nec2c executable for development and packaged runs."""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path


def _executable_name() -> str:
    return "nec2c.exe" if os.name == "nt" else "nec2c"


def _momwire_name() -> str:
    return "momwire-nec2c-bs2.exe" if os.name == "nt" else "momwire-nec2c-bs2"


def find_nec2c() -> Path | None:
    configured = os.environ.get("NEC2C")
    if configured:
        candidate = Path(configured).expanduser()
        if candidate.is_file():
            return candidate.resolve()

    name = _executable_name()
    bundled = Path(sys.executable).resolve().parent / name
    if bundled.is_file():
        return bundled

    on_path = shutil.which("nec2c") or shutil.which("nec2c.exe")
    if on_path:
        candidate = Path(on_path)
        if candidate.is_file():
            return candidate.resolve()

    repo_root = Path(__file__).resolve().parents[3]
    candidates = [
        repo_root / "spikes" / "phase0" / "build" / name,
        Path.cwd() / "spikes" / "phase0" / "build" / name,
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate

    return None


def find_momwire() -> Path | None:
    """Locate the optional MoMWire ``bs2`` console script."""

    configured = os.environ.get("ANTENNADESK_MOMWIRE")
    if configured:
        candidate = Path(configured).expanduser()
        if candidate.is_file():
            return candidate.resolve()

    name = _momwire_name()
    # A venv python is often a symlink to the base interpreter. Check the
    # executable's own directory before resolving it, so a worker installed
    # next to the venv python is found even when that directory is not on PATH.
    for executable_directory in (
        Path(sys.executable).parent,
        Path(sys.executable).resolve().parent,
    ):
        for candidate in (
            executable_directory / name,
            executable_directory / "solvers" / name,
            executable_directory.parent / "Scripts" / name,
        ):
            if candidate.is_file():
                return candidate.resolve()

    on_path = shutil.which("momwire-nec2c-bs2") or shutil.which("momwire-nec2c-bs2.exe")
    if on_path:
        candidate = Path(on_path)
        if candidate.is_file():
            return candidate.resolve()

    return None
