# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Fixtures shared by the nec2c integration modules."""

from __future__ import annotations

from pathlib import Path

import pytest

from antennadesk.simulation.nec2.solver import Nec2cSolver
from support.solver_gate import SOLVER_SKIP_REASON, solver_value


@pytest.fixture
def solver() -> Nec2cSolver:
    nec2c = solver_value()
    if nec2c is None:
        pytest.skip(SOLVER_SKIP_REASON)
    path = Path(nec2c)
    assert path.is_file()
    return Nec2cSolver(path)
