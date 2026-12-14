# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Best-effort parent-directory durability helper."""

from __future__ import annotations

from pathlib import Path

import pytest

from antennadesk import durability


def test_fsync_directory_flushes_and_closes_the_handle(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    calls: list[tuple[str, object]] = []
    monkeypatch.setattr(durability.os, "open", lambda path, flags: 123)
    monkeypatch.setattr(
        durability.os, "fsync", lambda descriptor: calls.append(("fsync", descriptor))
    )
    monkeypatch.setattr(
        durability.os, "close", lambda descriptor: calls.append(("close", descriptor))
    )

    durability.fsync_directory(tmp_path)

    assert calls == [("fsync", 123), ("close", 123)]


def test_fsync_directory_is_best_effort(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    monkeypatch.setattr(durability.os, "open", lambda path, flags: 123)
    monkeypatch.setattr(
        durability.os,
        "fsync",
        lambda descriptor: (_ for _ in ()).throw(OSError("unsupported")),
    )
    closed: list[int] = []
    monkeypatch.setattr(durability.os, "close", closed.append)

    durability.fsync_directory(tmp_path)

    assert closed == [123]
