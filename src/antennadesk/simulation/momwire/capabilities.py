# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Static capabilities of the MoMWire adapter."""

from __future__ import annotations

from ...domain.simulation.solver import SolverCapabilities

MOMWIRE_CAPABILITIES = SolverCapabilities(
    name="MoMWire",
    supports_frequency_sweep=True,
    supports_currents=True,
    supports_far_field=True,
    supports_perfect_ground=True,
    supports_finite_ground=True,
    supports_extended_thin_wire_kernel=True,
    supports_loads=True,
    supports_networks=True,
    # The adapter can own up to eight resident workers; an individual solver
    # narrows this to its configured pool size.
    max_parallel_runs=8,
    supports_full_wave_gamma_match=True,
)
