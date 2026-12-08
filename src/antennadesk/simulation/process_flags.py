# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Platform process flags shared by solver adapters."""

from __future__ import annotations

import subprocess
import sys


def creation_flags(platform: str | None = None) -> int:
    """Return Windows flags that suppress a new console window.

    Solver executables are console programs. A GUI launch has no console, so
    each subprocess would otherwise create and destroy its own console window.
    Returning zero keeps POSIX behavior unchanged.
    """

    if (platform or sys.platform) != "win32":
        return 0
    return int(getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000))


__all__ = ["creation_flags"]
