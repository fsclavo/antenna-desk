# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Gamma-match solver policy, segmentation contract, and model quality."""

from __future__ import annotations

from dataclasses import replace
from uuid import uuid4

import pytest

from antennadesk.application.discretization import (
    apply_model_segmentation_contract,
    build_segment_layout,
    resolve_model_quality,
    validate_segmentation,
)
from antennadesk.application.simulation_specs import build_typed_family_simulation_spec
from antennadesk.application.solver_policy import (
    GAMMA_EXPERIMENTAL_CODE,
    GAMMA_KERNEL_POLICY_CODE,
    GAMMA_REQUIRES_MOMWIRE_CODE,
    solver_policy_errors,
    validate_solver_policy,
)
from antennadesk.application.use_cases.analyze_bands import (
    AnalyzeBands,
    AnalyzeBandsCommand,
    BandSimulationRequest,
)
from antennadesk.application.use_cases.compare_designs import (
    CompareDesigns,
    CompareDesignsCommand,
    ComparisonRun,
)
from antennadesk.application.use_cases.optimize_antenna import (
    OptimizeAntenna,
    OptimizeAntennaCommand,
)
from antennadesk.domain.antennas.antenna import AntennaModel
from antennadesk.domain.antennas.feed import FeedPoint
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.yagi import (
    YAGI_GAMMA_CAPACITOR_LOAD_ID,
    YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID,
    YagiElement,
    YagiMatchType,
    YagiParameters,
    validate_yagi_gamma_segmentation,
    yagi_gamma_segmentation_overrides,
)
from antennadesk.domain.common.validation import DomainValidationError, Severity
from antennadesk.domain.environment.ground import FREE_SPACE
from antennadesk.domain.optimization.descriptor import FamilyOptimizationObjective
from antennadesk.domain.optimization.engine import OptimizationBudget, OptimizationStatus
from antennadesk.domain.optimization.families.yagi import yagi_descriptor
from antennadesk.domain.simulation.bands import amateur_band_by_id
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.segmentation import SegmentationPolicy
from antennadesk.domain.simulation.solver import (
    SolverCapabilities,
    SolverMetadata,
    SolverRequirement,
)
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.simulation.momwire.capabilities import MOMWIRE_CAPABILITIES
from antennadesk.simulation.nec2.capabilities import NEC2C_CAPABILITIES

INCH_M = 0.0254


def _cebik_parameters() -> YagiParameters:
    return YagiParameters(
        frequency_hz=28_000_000.0,
        elements=(
            YagiElement(position_m=0.0, length_m=211.9 * INCH_M, radius_m=0.25 * INCH_M),
            YagiElement(position_m=50.58 * INCH_M, length_m=190.7 * INCH_M, radius_m=0.25 * INCH_M),
        ),
        height_m=0.0,
        driven_index=1,
        match_type=YagiMatchType.GAMMA,
        match_length_m=18.47 * INCH_M,
        match_spacing_m=4.0 * INCH_M,
        match_rod_diameter_m=0.375 * INCH_M,
        match_capacitance_f=37.15e-12,
        material=COPPER,
        ground=FREE_SPACE,
    )


def _gamma_model() -> tuple[YagiParameters, AntennaModel, SimulationSpec]:
    parameters = _cebik_parameters()
    model = parameters.to_antenna(name="Cebik gamma")
    spec = build_typed_family_simulation_spec(parameters)
    return parameters, model, spec


def test_yagi_gamma_spec_emits_the_fixed_junction_aligned_segmentation() -> None:
    parameters, model, spec = _gamma_model()

    overrides = dict(spec.segmentation.wire_segments)

    assert parameters.solver_requirements == frozenset({SolverRequirement.FULL_WAVE_GAMMA_MATCH})
    assert model.solver_requirements == parameters.solver_requirements
    assert overrides == {
        "element-1": 100,
        "element-2-left": 50,
        "element-2-gamma-inner": 10,
        "element-2-gamma-outer": 40,
        "gamma-rod": 10,
        "gamma-connector-center": 3,
        "gamma-connector-far": 3,
    }
    layout = build_segment_layout(model, spec)
    assert layout.feed_wire_id == YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID
    assert layout.feed_local_segment == 2
    assert layout.feed_segment == 212
    assert model.loads[0].id == YAGI_GAMMA_CAPACITOR_LOAD_ID
    assert model.loads[0].offset_m == pytest.approx(model.feed.offset_m)


def test_non_gamma_yagi_has_no_solver_requirement() -> None:
    parameters = replace(_cebik_parameters(), match_type=YagiMatchType.NONE)

    assert parameters.solver_requirements == frozenset()
    assert parameters.to_antenna(name="plain").solver_requirements == frozenset()


def test_gamma_segmentation_overrides_handle_other_and_incomplete_models() -> None:
    plain = replace(_cebik_parameters(), match_type=YagiMatchType.NONE).to_antenna(name="plain")
    assert yagi_gamma_segmentation_overrides(plain) == ()
    _, model, _spec = _gamma_model()
    stripped = replace(
        model,
        wires=tuple(wire for wire in model.wires if wire.id != "element-2-gamma-inner"),
    )
    assert yagi_gamma_segmentation_overrides(stripped) == ()
    no_left = replace(
        model,
        wires=tuple(wire for wire in model.wires if wire.id != "element-2-left"),
    )
    assert yagi_gamma_segmentation_overrides(no_left) == ()
    no_outer = replace(
        model,
        wires=tuple(wire for wire in model.wires if wire.id != "element-2-gamma-outer"),
    )
    assert yagi_gamma_segmentation_overrides(no_outer) == ()


def test_gamma_segmentation_contract_validates_missing_and_invalid_overrides() -> None:
    _parameters, model, spec = _gamma_model()
    assert validate_yagi_gamma_segmentation(model, spec) == ()

    sparse = replace(spec, segmentation=SegmentationPolicy(segments_per_wire=10))
    missing = validate_yagi_gamma_segmentation(model, sparse)
    assert {diagnostic.code for diagnostic in missing} == {"segmentation.gamma_override_missing"}
    assert all(diagnostic.severity is Severity.ERROR for diagnostic in missing)

    counts = dict(spec.segmentation.wire_segments)
    counts["gamma-connector-center"] = 2
    even = replace(
        spec,
        segmentation=replace(spec.segmentation, wire_segments=tuple(counts.items())),
    )
    assert "segmentation.gamma_connector_invalid" in {
        diagnostic.code for diagnostic in validate_yagi_gamma_segmentation(model, even)
    }

    counts["gamma-connector-center"] = 5
    counts["gamma-connector-far"] = 3
    unequal = replace(
        spec,
        segmentation=replace(spec.segmentation, wire_segments=tuple(counts.items())),
    )
    assert "segmentation.gamma_connector_invalid" in {
        diagnostic.code for diagnostic in validate_yagi_gamma_segmentation(model, unequal)
    }


def test_gamma_feed_and_capacitor_must_share_the_middle_segment() -> None:
    _parameters, model, spec = _gamma_model()

    wrong_wire = replace(model, feed=FeedPoint("gamma-rod", 0.05))
    assert "segmentation.gamma_feed_alignment" in {
        diagnostic.code for diagnostic in validate_yagi_gamma_segmentation(wrong_wire, spec)
    }

    off_center = replace(model, feed=FeedPoint(YAGI_GAMMA_CONNECTOR_CENTER_WIRE_ID, 0.01))
    assert "segmentation.gamma_feed_alignment" in {
        diagnostic.code for diagnostic in validate_yagi_gamma_segmentation(off_center, spec)
    }

    no_capacitor = replace(model, loads=())
    assert "segmentation.gamma_feed_alignment" in {
        diagnostic.code for diagnostic in validate_yagi_gamma_segmentation(no_capacitor, spec)
    }

    moved_lead = replace(
        model,
        loads=(
            replace(
                model.loads[0],
                wire_id="gamma-connector-far",
            ),
        ),
    )
    assert "segmentation.gamma_feed_alignment" in {
        diagnostic.code for diagnostic in validate_yagi_gamma_segmentation(moved_lead, spec)
    }

    moved_offset = replace(
        model,
        loads=(replace(model.loads[0], offset_m=0.02),),
    )
    assert "segmentation.gamma_feed_alignment" in {
        diagnostic.code for diagnostic in validate_yagi_gamma_segmentation(moved_offset, spec)
    }


def test_gamma_segmentation_reports_incomplete_assembly_wires() -> None:
    _parameters, model, spec = _gamma_model()
    no_driven = replace(
        model,
        wires=tuple(wire for wire in model.wires if wire.id != "element-2-gamma-inner"),
    )
    assert validate_yagi_gamma_segmentation(no_driven, spec)[0].code == (
        "segmentation.gamma_override_missing"
    )
    no_left = replace(
        model,
        wires=tuple(wire for wire in model.wires if wire.id != "element-2-left"),
    )
    assert validate_yagi_gamma_segmentation(no_left, spec)[0].code == (
        "segmentation.gamma_override_missing"
    )


def test_resolve_model_quality_preserves_the_gamma_segmentation_contract() -> None:
    _parameters, model, spec = _gamma_model()
    before = {diagnostic.code for diagnostic in validate_segmentation(model, spec)}
    assert "segmentation.radius_ratio_low" in before

    standard = resolve_model_quality(model, spec, supports_extended_kernel=False)
    assert standard.blocking_codes == ("segmentation.radius_ratio_low",)
    assert standard.adjusted_wire_ids == ()
    assert dict(standard.spec.segmentation.wire_segments) == dict(spec.segmentation.wire_segments)

    extended = resolve_model_quality(model, spec, supports_extended_kernel=True)
    assert extended.extended_kernel_enabled is True
    assert extended.adjusted_wire_ids == ()
    assert extended.blocking_codes == ()
    assert dict(extended.spec.segmentation.wire_segments) == dict(spec.segmentation.wire_segments)
    assert "segmentation.radius_ratio_low" not in {
        diagnostic.code for diagnostic in validate_segmentation(model, extended.spec)
    }
    policy_codes = {
        diagnostic.code
        for diagnostic in validate_solver_policy(model, extended.spec, MOMWIRE_CAPABILITIES)
    }
    assert GAMMA_KERNEL_POLICY_CODE in policy_codes


def test_apply_model_segmentation_contract_merges_into_a_sparse_policy() -> None:
    _parameters, model, _spec = _gamma_model()
    policy = SegmentationPolicy(min_segments_per_wire=1, segments_per_wire=5)

    merged = apply_model_segmentation_contract(model, policy)

    counts = dict(merged.wire_segments)
    assert counts["element-2-left"] == 50
    assert counts["gamma-connector-center"] == 3
    assert merged.segments_per_wire == 5
    assert (
        apply_model_segmentation_contract(
            replace(model, solver_requirements=frozenset()),
            policy,
        )
        == policy
    )
    stripped = replace(
        model,
        wires=tuple(wire for wire in model.wires if wire.id != "element-2-gamma-inner"),
    )
    assert apply_model_segmentation_contract(stripped, policy) == policy


def test_solver_policy_requires_momwire_for_gamma_and_warns_for_experimental_path() -> None:
    _parameters, model, spec = _gamma_model()

    nec2c = validate_solver_policy(model, spec, NEC2C_CAPABILITIES)
    gamma_error = next(
        diagnostic for diagnostic in nec2c if diagnostic.code == GAMMA_REQUIRES_MOMWIRE_CODE
    )
    assert gamma_error.severity is Severity.ERROR
    assert "MoMWire" in gamma_error.message
    assert "equivalent" in gamma_error.message
    assert all(diagnostic.code != GAMMA_EXPERIMENTAL_CODE for diagnostic in nec2c)

    momwire = validate_solver_policy(model, spec, MOMWIRE_CAPABILITIES)
    gamma_warning = next(
        diagnostic for diagnostic in momwire if diagnostic.code == GAMMA_EXPERIMENTAL_CODE
    )
    assert gamma_warning.severity is Severity.WARNING
    assert "bs2" in gamma_warning.message
    assert "no measured gamma reference" in gamma_warning.message
    assert all(diagnostic.severity is not Severity.ERROR for diagnostic in momwire)


def test_non_gamma_models_get_no_gamma_policy_or_warnings() -> None:
    plain = replace(_cebik_parameters(), match_type=YagiMatchType.NONE)
    model = plain.to_antenna(name="plain")
    spec = build_typed_family_simulation_spec(plain)

    assert validate_solver_policy(model, spec, NEC2C_CAPABILITIES) == ()
    assert validate_solver_policy(model, spec, MOMWIRE_CAPABILITIES) == ()


def test_solver_policy_errors_returns_only_blocking_errors_and_is_defensive() -> None:
    _parameters, model, spec = _gamma_model()

    class _Capabilities:
        def __init__(self, capabilities: SolverCapabilities) -> None:
            self._capabilities = capabilities

        def capabilities(self) -> SolverCapabilities:
            return self._capabilities

    class _Raising:
        def capabilities(self) -> SolverCapabilities:
            raise RuntimeError("cannot inspect")

    class _BadCapabilities:
        def capabilities(self) -> object:
            return object()

    class _RequirementsOnly:
        solver_requirements = frozenset({SolverRequirement.FULL_WAVE_GAMMA_MATCH})

    assert solver_policy_errors(model, spec, _Capabilities(NEC2C_CAPABILITIES))
    assert solver_policy_errors(model, spec, _Capabilities(MOMWIRE_CAPABILITIES)) == ()
    assert solver_policy_errors(object(), object(), object()) == ()
    assert solver_policy_errors(model, spec, object()) == ()
    assert solver_policy_errors(model, spec, _Raising()) == ()
    assert solver_policy_errors(model, spec, _BadCapabilities()) == ()
    assert solver_policy_errors(_RequirementsOnly(), spec, _Capabilities(NEC2C_CAPABILITIES)) == ()
    assert solver_policy_errors(model, object(), _Capabilities(NEC2C_CAPABILITIES)) == ()


def test_capability_supports_only_known_requirements() -> None:
    assert NEC2C_CAPABILITIES.supports_full_wave_gamma_match is False
    assert MOMWIRE_CAPABILITIES.supports_full_wave_gamma_match is True
    assert MOMWIRE_CAPABILITIES.supports(SolverRequirement.FULL_WAVE_GAMMA_MATCH) is True
    assert NEC2C_CAPABILITIES.supports(SolverRequirement.FULL_WAVE_GAMMA_MATCH) is False
    # Both engines accept LD loads; that flag must not gate gamma by accident.
    assert NEC2C_CAPABILITIES.supports_loads is True
    assert MOMWIRE_CAPABILITIES.supports_loads is True


def test_solver_metadata_identity_includes_basis_engine_and_experimental_status() -> None:
    nec2c = SolverMetadata(name="nec2c", version="1.3.3")
    momwire = SolverMetadata(
        name="MoMWire",
        version="0.102.0",
        basis="bs2",
        engine="momwire-nec2c-bs2 [sb]",
        experimental=True,
    )
    assert nec2c.identity != momwire.identity
    assert momwire.identity[3:] == ("bs2", "momwire-nec2c-bs2 [sb]", True)


class _GammaBlockedSolver:
    def capabilities(self) -> SolverCapabilities:
        return NEC2C_CAPABILITIES

    def validate(self, model: object, spec: object) -> tuple[()]:
        del model, spec
        return ()

    def version(self) -> SolverMetadata:
        return SolverMetadata(name="nec2c", version="1.3.3")

    def run(self, model: object, spec: object, **kwargs: object) -> object:
        del model, spec, kwargs
        raise AssertionError("the solver must not run before the policy gate")


def test_gamma_optimizer_gate_rejects_nec2c_before_any_solver_call() -> None:
    parameters, _model, spec = _gamma_model()
    descriptor = yagi_descriptor(parameters)
    solver = _GammaBlockedSolver()

    result = OptimizeAntenna(solver).execute(
        OptimizeAntennaCommand(
            descriptor=descriptor,
            base_spec=spec,
            objective=FamilyOptimizationObjective.TARGET_IMPEDANCE,
            budget=OptimizationBudget(4, 4, patience=2),
        )
    )

    assert result.status is OptimizationStatus.ERROR
    assert "MoMWire" in result.message
    assert "equivalent" in result.message


def test_compare_and_band_analysis_gate_gamma_before_any_solver_call() -> None:
    _parameters, model, spec = _gamma_model()
    solver = _GammaBlockedSolver()

    with pytest.raises(DomainValidationError) as compare_error:
        CompareDesigns(solver).execute(
            CompareDesignsCommand(
                runs=(
                    ComparisonRun(
                        design_id=uuid4(),
                        name="Gamma",
                        model=model,
                        spec=spec,
                    ),
                )
            )
        )
    assert any(
        diagnostic.code == GAMMA_REQUIRES_MOMWIRE_CODE
        for diagnostic in compare_error.value.diagnostics
    )

    band = amateur_band_by_id("10m")
    assert band is not None
    with pytest.raises(DomainValidationError) as band_error:
        AnalyzeBands(solver).execute(
            AnalyzeBandsCommand(
                design_id=uuid4(),
                model=model,
                requests=(
                    BandSimulationRequest(
                        band=band,
                        spec=replace(
                            spec,
                            frequency_plan=FrequencyPlan.single(29_000_000.0),
                        ),
                    ),
                ),
            )
        )
    assert any(
        diagnostic.code == GAMMA_REQUIRES_MOMWIRE_CODE
        for diagnostic in band_error.value.diagnostics
    )
