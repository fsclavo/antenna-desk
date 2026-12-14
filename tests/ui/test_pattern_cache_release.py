# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Design switches and close release loaded pattern caches."""

from __future__ import annotations

from dataclasses import replace
from uuid import uuid4

from helpers import make_completed_result

from antennadesk.ui.main_window import MainWindow


class _FakeSession:
    def __init__(self) -> None:
        self.released = 0

    def release_cached_patterns(self) -> None:
        self.released += 1

    def has_compactable_history(self) -> bool:
        return False


def test_switching_design_releases_pattern_caches(window: MainWindow) -> None:
    assert window._project is not None
    first = window._project.designs[0]
    second = replace(first, id=uuid4(), name="Second variant")
    window._project = window._project.with_design(
        second,
        updated_at=window._project.updated_at,
    )
    window._design_id = first.id
    session = _FakeSession()
    window._session = session  # type: ignore[assignment]
    window._simulation_results[second.id] = make_completed_result()
    window._latest_band_analysis_for = lambda *args, **kwargs: None  # type: ignore[method-assign]

    window._select_design(second.id)

    assert session.released == 1


def test_close_releases_pattern_caches(window: MainWindow) -> None:
    session = _FakeSession()
    window._session = session  # type: ignore[assignment]
    window._dirty = False
    window._design_dirty = False
    window._autosave_pending = False

    window.close()

    assert session.released == 1
