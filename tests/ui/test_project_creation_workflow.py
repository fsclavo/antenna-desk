# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Example, cancellation, and unique-naming paths for project creation."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.vertical import VerticalParameters
from antennadesk.ui.main_window import MainWindow


def test_open_example_cancel_dipole_vertical_and_unknown(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with monkeypatch.context() as patch:
        patch.setattr(window, "_maybe_save_changes", lambda: False)
        patch.setattr(
            window,
            "_create_project_from_parameters",
            lambda *_args, **_kwargs: pytest.fail("cancelled example must not create"),
        )
        window.open_example("dipole")

    created: list[tuple[object, dict[str, object]]] = []
    with monkeypatch.context() as patch:
        patch.setattr(window, "_maybe_save_changes", lambda: True)
        patch.setattr(
            window,
            "_create_project_from_parameters",
            lambda parameters, **kwargs: created.append((parameters, kwargs)),
        )
        window.open_example("dipole")
        window.open_example("vertical")
        with pytest.raises(ValueError, match="unknown example"):
            window.open_example("unknown")

    assert len(created) == 2
    dipole, dipole_kwargs = created[0]
    vertical, vertical_kwargs = created[1]
    assert isinstance(dipole, DipoleParameters)
    assert dipole_kwargs == {"default_name": "Wire dipole", "ask_name": False}
    assert isinstance(vertical, VerticalParameters)
    assert vertical_kwargs == {"default_name": "Vertical", "ask_name": False}
    window._dirty = False


def test_unique_variant_name_missing_project_and_suffix_loop(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        with pytest.raises(ValueError, match=r"No project is open\."):
            window._unique_variant_name("Base")

    fake_project = SimpleNamespace(
        designs=(
            SimpleNamespace(name="Base"),
            SimpleNamespace(name="Base 2"),
            SimpleNamespace(name="Base 3"),
        )
    )
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", fake_project)
        assert window._unique_variant_name("Fresh") == "Fresh"
        assert window._unique_variant_name("Base") == "Base 4"
