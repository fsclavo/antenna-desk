# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Small filesystem durability helpers shared by atomic writers."""

from __future__ import annotations

import contextlib
import os
from pathlib import Path


def fsync_directory(path: Path) -> None:
    """Best-effort flush of a directory entry after ``os.replace``.

    POSIX needs the parent directory flushed for a rename to survive a power
    loss. Windows does not expose directory handles through ``os.open``, and
    some filesystems reject directory ``fsync``; those cases are deliberately
    ignored so a successful file replace is not reported as a failed save.
    """

    descriptor: int | None = None
    try:
        flags = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0)
        descriptor = os.open(path, flags)
        os.fsync(descriptor)
    except OSError:
        return
    finally:
        if descriptor is not None:
            with contextlib.suppress(OSError):
                os.close(descriptor)
