# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Model/spec solver capability policy and gamma-match gating."""

from __future__ import annotations

from ..domain.antennas.antenna import AntennaModel
from ..domain.antennas.yagi import validate_yagi_gamma_segmentation
from ..domain.common.validation import Diagnostic, Severity
from ..domain.simulation.solver import SolverCapabilities, SolverRequirement
from ..domain.simulation.spec import SimulationSpec

GAMMA_REQUIRES_MOMWIRE_CODE = "solver.full_wave_gamma_requires_momwire"
GAMMA_EXPERIMENTAL_CODE = "solver.full_wave_gamma_experimental"
GAMMA_KERNEL_POLICY_CODE = "segmentation.gamma_kernel_policy"


def validate_solver_policy(
    model: AntennaModel,
    spec: SimulationSpec,
    capabilities: SolverCapabilities,
) -> tuple[Diagnostic, ...]:
    """Return diagnostics for model requirements and gamma segmentation policy.

    Capabilities are checked from the canonical model's declared requirements,
    never from family names or wire-ID sniffing. The gamma segmentation
    contract is a topology check owned by the Yagi domain module.
    """

    diagnostics: list[Diagnostic] = []
    for requirement in sorted(model.solver_requirements, key=lambda item: item.value):
        if capabilities.supports(requirement):
            continue
        if requirement is SolverRequirement.FULL_WAVE_GAMMA_MATCH:
            diagnostics.append(
                Diagnostic(
                    code=GAMMA_REQUIRES_MOMWIRE_CODE,
                    severity=Severity.ERROR,
                    message=(
                        "full-wave gamma match is experimental and requires MoMWire; "
                        f"{capabilities.name} does not support it. Use the equivalent "
                        f"L/Pi/T matching network for {capabilities.name}, or select "
                        "MoMWire (experimental)."
                    ),
                    field="solver",
                )
            )

    if SolverRequirement.FULL_WAVE_GAMMA_MATCH in model.solver_requirements:
        if capabilities.supports(SolverRequirement.FULL_WAVE_GAMMA_MATCH):
            diagnostics.append(
                Diagnostic(
                    code=GAMMA_EXPERIMENTAL_CODE,
                    severity=Severity.WARNING,
                    message=(
                        "full-wave gamma match is experimental; MoMWire uses the bs2 "
                        "basis. There is no measured gamma reference; the equivalent "
                        "L/Pi/T matching network is recommended for NEC-2/default use."
                    ),
                    field="solver",
                )
            )
        diagnostics.extend(validate_yagi_gamma_segmentation(model, spec))
        if spec.extended_thin_wire_kernel:
            diagnostics.append(
                Diagnostic(
                    code=GAMMA_KERNEL_POLICY_CODE,
                    severity=Severity.WARNING,
                    message=(
                        "full-wave gamma segmentation keeps explicit junction-aligned "
                        "overrides and uses the extended thin-wire kernel; the "
                        "segment/radius ratio is below 8 without it."
                    ),
                    field="segmentation",
                )
            )
    return tuple(diagnostics)


def solver_policy_errors(
    model: object,
    spec: object,
    solver: object,
) -> tuple[Diagnostic, ...]:
    """Return blocking solver-policy errors for a model/spec/solver triple."""

    requirements = getattr(model, "solver_requirements", ())
    if not requirements:
        return ()
    capabilities_method = getattr(solver, "capabilities", None)
    if not callable(capabilities_method):
        return ()
    try:
        capabilities = capabilities_method()
    except Exception:
        return ()
    if not isinstance(model, AntennaModel) or not isinstance(spec, SimulationSpec):
        return ()
    if not isinstance(capabilities, SolverCapabilities):
        return ()
    return tuple(
        diagnostic
        for diagnostic in validate_solver_policy(model, spec, capabilities)
        if diagnostic.severity is Severity.ERROR
    )
