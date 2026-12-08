# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Solver identity display rules."""

from __future__ import annotations

from antennadesk.domain.simulation.solver import SolverMetadata


def test_nec2c_display_name_is_unchanged() -> None:
    metadata = SolverMetadata(name="nec2c", version="1.3.3")

    assert metadata.short_name == "nec2c"
    assert metadata.display_name == "nec2c 1.3.3"
    assert metadata.export_name == "nec2c"


def test_momwire_display_name_records_experimental_basis_and_engine() -> None:
    metadata = SolverMetadata(
        name="MoMWire",
        version="0.100.0",
        basis="bs2",
        engine="momwire-nec2c-bs2 [sb]",
        experimental=True,
    )

    assert metadata.short_name == "MoMWire (experimental)"
    assert metadata.display_name == (
        "MoMWire (experimental) 0.100.0 · bs2 · momwire-nec2c-bs2 [sb]"
    )
    assert metadata.export_name == "MoMWire (experimental) [bs2]"
