# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Run a simulation through the solver port."""

from __future__ import annotations

from dataclasses import dataclass, replace

from ...domain.antennas.antenna import AntennaModel
from ...domain.common.validation import DomainValidationError, raise_if_errors
from ...domain.simulation.result import SimulationResult
from ...domain.simulation.spec import SimulationSpec
from ..pattern_audit import audit_pattern_output
from ..ports.antenna_solver import AntennaSolver
from ..ports.cancellation import CancelToken
from ..solver_policy import solver_policy_errors


@dataclass(frozen=True, slots=True)
class RunSimulationCommand:
    model: AntennaModel
    spec: SimulationSpec
    cancel_token: CancelToken | None = None


@dataclass(frozen=True, slots=True)
class RunSimulation:
    solver: AntennaSolver

    def execute(self, command: RunSimulationCommand) -> SimulationResult:
        policy_errors = solver_policy_errors(command.model, command.spec, self.solver)
        if policy_errors:
            raise DomainValidationError(policy_errors)
        diagnostics = self.solver.validate(command.model, command.spec)
        raise_if_errors(diagnostics)
        result = self.solver.run(
            command.model,
            command.spec,
            cancel_token=command.cancel_token,
        )
        audit = audit_pattern_output(result)
        if audit.diagnostic is None:
            return result
        return replace(
            result,
            diagnostics=(*result.diagnostics, audit.diagnostic),
        )
