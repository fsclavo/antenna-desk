# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import json
from dataclasses import replace

import pytest

from antennadesk.application.use_cases.create_dipole_project import (
    CreateDipoleProject,
    CreateDipoleProjectCommand,
)
from antennadesk.domain.antennas.biquad import BiquadKind, biquad_parameters
from antennadesk.domain.antennas.cobweb import CobwebBand, CobwebParameters
from antennadesk.domain.antennas.design import AntennaDesignParameters
from antennadesk.domain.antennas.dipole import DipoleOrientation, DipoleParameters
from antennadesk.domain.antennas.eggbeater import (
    EggbeaterParameters,
    EggbeaterPreset,
    EggbeaterVariant,
    eggbeater_parameters,
)
from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters
from antennadesk.domain.antennas.loop import LoopOrientation, LoopParameters
from antennadesk.domain.antennas.magnetic_loop import MagneticLoopParameters
from antennadesk.domain.antennas.phased_beam import (
    PhasedBeamParameters,
    PhasedBeamPreset,
    phased_beam_parameters,
)
from antennadesk.domain.antennas.quagi import QuagiParameters, quagi_parameters
from antennadesk.domain.antennas.terminated_loop import (
    TerminatedLoopParameters,
    TerminatedLoopPreset,
    terminated_loop_parameters,
)
from antennadesk.domain.antennas.trapped_vertical import (
    TrappedVerticalParameters,
    TrappedVerticalPreset,
    trapped_vertical_parameters,
)
from antennadesk.domain.projects.project import Project
from antennadesk.persistence.constants import SCHEMA_VERSION
from antennadesk.persistence.container import ProjectContainerRepository
from antennadesk.persistence.schema import (
    BiquadParametersPayload,
    CobwebParametersPayload,
    EggbeaterParametersPayload,
    FoldedDipoleParametersPayload,
    LoopParametersPayload,
    MagneticLoopParametersPayload,
    PhasedBeamParametersPayload,
    ProjectDocument,
    QuadBeamParametersPayload,
    QuagiParametersPayload,
    TerminatedLoopParametersPayload,
    TrappedVerticalParametersPayload,
    document_from_project,
    project_from_document,
)


def _project(parameters: AntennaDesignParameters, name: str) -> Project:
    return CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name=f"{name} project",
            variant_name=name,
            parameters=parameters,
        )
    )


@pytest.mark.parametrize(
    ("parameters", "payload_type"),
    [
        (
            FoldedDipoleParameters(
                frequency_hz=7_100_000.0,
                total_length_m=20.0,
                height_m=8.0,
                spacing_m=0.2,
            ),
            FoldedDipoleParametersPayload,
        ),
        (
            LoopParameters(
                frequency_hz=7_100_000.0,
                circumference_m=40.0,
                height_m=8.0,
                sides=8,
            ),
            LoopParametersPayload,
        ),
    ],
)
def test_new_geometry_round_trips_through_the_schema(
    parameters: AntennaDesignParameters,
    payload_type: type[object],
) -> None:
    original = _project(parameters, "Geometry")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert isinstance(document.project.designs[0].parameters, payload_type)
    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert restored.designs[0].antenna_type == original.designs[0].antenna_type


def test_folded_dipole_transformer_ratio_round_trips() -> None:
    parameters = FoldedDipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        spacing_m=0.2,
        transformer_ratio=6.0,
    )
    original = _project(parameters, "Folded 6:1")

    document = document_from_project(original)
    restored = project_from_document(document)

    payload = document.project.designs[0].parameters
    assert isinstance(payload, FoldedDipoleParametersPayload)
    assert payload.transformer_ratio == pytest.approx(6.0)
    assert restored.designs[0].parameters == parameters


def test_loop_transformer_ratio_round_trips() -> None:
    parameters = LoopParameters(
        frequency_hz=7_100_000.0,
        circumference_m=40.0,
        height_m=8.0,
        sides=4,
        transformer_ratio=4.0,
    )
    original = _project(parameters, "Loop 4:1")

    document = document_from_project(original)
    restored = project_from_document(document)

    payload = document.project.designs[0].parameters
    assert isinstance(payload, LoopParametersPayload)
    assert payload.transformer_ratio == pytest.approx(4.0)
    assert restored.designs[0].parameters == parameters


def test_biquad_transformer_ratio_round_trips() -> None:
    parameters = biquad_parameters(BiquadKind.DOUBLE, transformer_ratio=6.0)
    original = _project(parameters, "Biquad 6:1")

    document = document_from_project(original)
    restored = project_from_document(document)

    payload = document.project.designs[0].parameters
    assert isinstance(payload, BiquadParametersPayload)
    assert payload.transformer_ratio == pytest.approx(6.0)
    assert restored.designs[0].parameters == parameters


def test_quad_beam_transformer_ratio_round_trips() -> None:
    from antennadesk.domain.antennas.quad_beam import quad_beam_parameters

    parameters = quad_beam_parameters(
        element_count=3,
        transformer_ratio=6.0,
    )
    original = _project(parameters, "Quad beam 6:1")

    document = document_from_project(original)
    restored = project_from_document(document)

    payload = document.project.designs[0].parameters
    assert isinstance(payload, QuadBeamParametersPayload)
    assert payload.transformer_ratio == pytest.approx(6.0)
    assert restored.designs[0].parameters == parameters


def test_schema_rejects_payload_shape_for_the_declared_type() -> None:
    project = _project(
        LoopParameters(
            frequency_hz=7_100_000.0,
            circumference_m=40.0,
            height_m=8.0,
        ),
        "Mismatch",
    )
    document = document_from_project(project).model_dump(mode="json")
    document["project"]["designs"][0]["antenna_type"] = "folded_dipole"

    with pytest.raises(ValueError):
        ProjectDocument.model_validate(document)


def test_schema_rejects_an_unknown_antenna_type() -> None:
    project = _project(
        LoopParameters(
            frequency_hz=7_100_000.0,
            circumference_m=40.0,
            height_m=8.0,
        ),
        "Unknown",
    )
    document = document_from_project(project).model_dump(mode="json")
    document["project"]["designs"][0]["antenna_type"] = "unsupported_type"

    with pytest.raises(ValueError, match="unsupported antenna type"):
        ProjectDocument.model_validate(document)


def test_series_loads_round_trip_through_the_schema() -> None:
    from antennadesk.domain.antennas.load import SeriesLoad

    load = SeriesLoad(
        id="load-1",
        wire_id="radiator",
        offset_m=10.0,
        resistance_ohm=25.0,
        inductance_h=12e-6,
        capacitance_f=30e-12,
    )
    original = _project(
        DipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            height_m=8.0,
        ),
        "Loaded",
    )
    design = original.designs[0].with_loads((load,))
    project = original.with_design(design, updated_at=original.updated_at)

    document = document_from_project(project)
    restored = project_from_document(document)

    assert document.project.designs[0].antenna.loads[0].capacitance_f == pytest.approx(30e-12)
    assert restored.designs[0].antenna.loads == (load,)
    assert restored == project


def test_parallel_load_round_trips_with_kind() -> None:
    from antennadesk.domain.antennas.load import ParallelLoad

    load = ParallelLoad(
        id="trap-1",
        wire_id="radiator",
        offset_m=10.0,
        inductance_h=12e-6,
        capacitance_f=30e-12,
    )
    original = _project(
        DipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            height_m=8.0,
        ),
        "Trap",
    )
    project = original.with_design(
        original.designs[0].with_loads((load,)),
        updated_at=original.updated_at,
    )

    document = document_from_project(project)
    restored = project_from_document(document)

    assert document.project.designs[0].antenna.loads[0].kind.value == "parallel"
    assert restored.designs[0].antenna.loads == (load,)


def test_stainless_steel_304_round_trip() -> None:
    from antennadesk.domain.antennas.dipole import DipoleParameters
    from antennadesk.domain.antennas.materials import STAINLESS_STEEL_304

    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        material=STAINLESS_STEEL_304,
    )
    original = _project(parameters, "Stainless 304")

    restored = project_from_document(document_from_project(original))

    assert restored.designs[0].parameters.material == STAINLESS_STEEL_304


def test_custom_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.custom import CustomAntennaParameters
    from antennadesk.domain.antennas.feed import FeedPoint
    from antennadesk.domain.antennas.geometry import Point3D
    from antennadesk.domain.antennas.materials import COPPER
    from antennadesk.domain.antennas.wire import Wire

    wire = Wire(
        id="wire-1",
        start=Point3D(-5.0, 0.0, 8.0),
        end=Point3D(5.0, 0.0, 8.0),
        radius_m=0.001,
        material=COPPER,
    )
    parameters = CustomAntennaParameters(
        frequency_hz=7_100_000.0,
        wires=(wire,),
        feed=FeedPoint("wire-1", 5.0),
        generator_id="yagi",
        generator_name="Yagi",
        feed_transformer_ratio=4.0,
    )
    original = _project(parameters, "Custom")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "custom"


def test_ocfd_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.ocfd import OCFDParameters

    parameters = OCFDParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        feed_ratio=1.0 / 3.0,
        height_m=10.0,
        azimuth_deg=30.0,
        transformer_ratio=4.0,
    )
    original = _project(parameters, "OCFD")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "ocfd"


def test_vertical_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.vertical import VerticalParameters

    parameters = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=10.0,
        base_height_m=0.25,
        radial_count=16,
        radial_length_m=5.0,
    )
    original = _project(parameters, "Vertical")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "vertical"


def test_horizontal_loop_parameters_round_trip() -> None:
    parameters = LoopParameters(
        frequency_hz=7_100_000.0,
        circumference_m=40.0,
        height_m=8.0,
        sides=4,
        orientation=LoopOrientation.HORIZONTAL,
        azimuth_deg=35.0,
    )
    original = _project(parameters, "Horizontal loop")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert isinstance(document.project.designs[0].parameters, LoopParametersPayload)
    assert document.project.designs[0].parameters.orientation == LoopOrientation.HORIZONTAL
    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna


def test_magnetic_loop_parameters_round_trip() -> None:
    parameters = MagneticLoopParameters(
        frequency_hz=7_100_000.0,
        diameter_m=1.0,
        tuning_capacitance_f=180e-12,
        height_m=1.5,
        sides=36,
        gap_length_m=0.04,
        capacitor_esr_ohm=0.2,
        azimuth_deg=35.0,
        wire_radius_m=0.005,
    )
    original = _project(parameters, "Magnetic loop")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert isinstance(document.project.designs[0].parameters, MagneticLoopParametersPayload)
    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert restored.designs[0].antenna_type == "magnetic_loop"


def test_inverted_l_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.inverted_l import InvertedLParameters

    parameters = InvertedLParameters(
        frequency_hz=7_100_000.0,
        vertical_height_m=10.0,
        horizontal_length_m=20.0,
        base_height_m=1.0,
        azimuth_deg=35.0,
    )
    original = _project(parameters, "Inverted L")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "inverted_l"


def test_inverted_v_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.inverted_v import InvertedVParameters

    parameters = InvertedVParameters(
        frequency_hz=7_100_000.0,
        leg_length_m=10.6,
        apex_height_m=12.0,
        included_angle_deg=120.0,
    )
    original = _project(parameters, "Inverted V")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "inverted_v"


def test_yagi_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.yagi import nbs_five_element

    parameters = nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0)
    original = _project(parameters, "Yagi")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "yagi"


def test_yagi_support_structure_fields_round_trip() -> None:
    from antennadesk.domain.antennas.yagi import nbs_five_element

    parameters = replace(
        nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0),
        mast_diameter_m=0.05,
        mast_offset_m=1.5,
        guy_count=3,
        guy_anchor_radius_m=2.0,
        guy_diameter_m=0.003,
    )
    original = _project(parameters, "Yagi support")

    document = document_from_project(original)
    restored = project_from_document(document)

    restored_parameters = restored.designs[0].parameters
    assert restored_parameters == parameters
    assert restored_parameters.mast_diameter_m == pytest.approx(0.05)
    assert restored_parameters.mast_offset_m == pytest.approx(1.5)
    assert restored_parameters.guy_count == 3
    assert restored_parameters.guy_anchor_radius_m == pytest.approx(2.0)
    assert restored_parameters.guy_diameter_m == pytest.approx(0.003)
    assert any(wire.id == "mast" for wire in restored.designs[0].antenna.wires)
    assert sum(wire.id.startswith("guy-") for wire in restored.designs[0].antenna.wires) == 3


def test_folded_yagi_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.yagi import nbs_five_element

    parameters = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        folded_driven=True,
        folded_spacing_m=0.1,
    )
    original = _project(parameters, "Folded Yagi")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].parameters.driven_folded is True
    assert restored.designs[0].parameters.driven_fold_spacing_m == pytest.approx(0.1)
    assert restored.designs[0].parameters.transformer_ratio == pytest.approx(4.0)


def test_beta_hairpin_yagi_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.yagi import YagiMatchType, nbs_five_element

    parameters = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        match_type=YagiMatchType.BETA_HAIRPIN,
        match_length_m=0.2,
        match_spacing_m=0.1,
    )
    original = _project(parameters, "Hairpin Yagi")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].parameters.match_type is YagiMatchType.BETA_HAIRPIN


def test_vertical_yagi_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.polarization import Polarization
    from antennadesk.domain.antennas.yagi import nbs_five_element

    parameters = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        azimuth_deg=35.0,
        polarization=Polarization.VERTICAL,
    )
    original = _project(parameters, "Vertical Yagi")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].parameters.polarization is Polarization.VERTICAL
    assert restored.designs[0].antenna_type == "yagi"


def test_moxon_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.moxon import MoxonParameters

    parameters = MoxonParameters(
        frequency_hz=14_100_000.0,
        width_m=10.6,
        depth_m=2.5,
        reflector_tip_m=1.0,
        driven_tip_m=1.0,
        height_m=10.0,
    )
    original = _project(parameters, "Moxon")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "moxon"


def test_vertical_moxon_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.moxon import MoxonParameters
    from antennadesk.domain.antennas.polarization import Polarization

    parameters = MoxonParameters(
        frequency_hz=14_100_000.0,
        width_m=10.6,
        depth_m=2.5,
        reflector_tip_m=1.0,
        driven_tip_m=1.0,
        height_m=10.0,
        polarization=Polarization.VERTICAL,
    )
    original = _project(parameters, "Vertical Moxon")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].parameters.polarization is Polarization.VERTICAL
    assert restored.designs[0].antenna_type == "moxon"


def test_fan_dipole_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.fan_dipole import FanDipoleParameters, FanElement

    parameters = FanDipoleParameters(
        frequency_hz=7_100_000.0,
        elements=(
            FanElement(length_m=20.0, included_angle_deg=120.0),
            FanElement(length_m=10.0, included_angle_deg=90.0),
        ),
        apex_height_m=12.0,
    )
    original = _project(parameters, "Fan dipole")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "fan_dipole"


def test_measurement_round_trip() -> None:
    from dataclasses import replace
    from datetime import UTC, datetime
    from uuid import UUID

    from antennadesk.domain.measurement import Measurement, MeasurementPoint

    measurement = Measurement(
        id=UUID("00000000-0000-0000-0000-000000000003"),
        name="Field sweep",
        created_at=datetime(2026, 10, 30, tzinfo=UTC),
        reference_impedance_ohm=50.0,
        points=(MeasurementPoint(7_100_000.0, complex(70.0, 5.0)),),
        source="field.csv",
        calibration="SOL",
        reference_plane="antenna terminals",
        feed_line="10 m RG-58",
        notes="Dry ground",
    )
    original = replace(
        _project(DipoleParameters(7_100_000.0, 20.0, 8.0), "Dipole"), measurements=(measurement,)
    )

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.measurements == (measurement,)


def test_endfed_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.endfed import EndFedParameters

    parameters = EndFedParameters(
        frequency_hz=7_100_000.0,
        length_m=20.0,
        feed_height_m=10.0,
        end_height_m=5.0,
        transformer_ratio=49.0,
        counterpoise_length_m=2.5,
        counterpoise_height_m=0.2,
        counterpoise_azimuth_deg=210.0,
    )
    original = _project(parameters, "End-fed")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "endfed"


def test_j_pole_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.j_pole import JPoleParameters

    parameters = JPoleParameters(
        frequency_hz=145_000_000.0,
        radiator_height_m=1.0,
        stub_length_m=0.5,
        spacing_m=0.05,
        feed_offset_m=0.1,
        folded=True,
    )
    original = _project(parameters, "Slim Jim")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "j_pole"


def test_ringo_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.ringo import RingoParameters

    parameters = RingoParameters(
        frequency_hz=50_100_000.0,
        radiator_height_m=3.0,
        ring_diameter_m=0.33,
        ring_height_m=0.1,
        ring_sides=8,
    )
    original = _project(parameters, "Ringo")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "ringo"


def test_flower_pot_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.flower_pot import FlowerPotParameters

    parameters = FlowerPotParameters(
        frequency_hz=146_000_000.0,
        top_length_m=0.457,
        bottom_length_m=0.447,
        top_radius_m=0.0005,
        bottom_radius_m=0.0015,
        base_height_m=1.2,
        choke_height_m=0.045,
    )
    original = _project(parameters, "Flower Pot")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "flower_pot"


def test_half_square_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.scv import ScvKind, scv_parameters

    parameters = scv_parameters(
        ScvKind.HALF_SQUARE,
        7_150_000.0,
        base_height_m=1.5,
        feed_offset_m=0.25,
        azimuth_deg=35.0,
    )
    original = _project(parameters, "Half square")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "half_square"


def test_bobtail_curtain_parameters_round_trip() -> None:
    from antennadesk.domain.antennas.scv import ScvKind, scv_parameters

    parameters = scv_parameters(
        ScvKind.BOBTAIL_CURTAIN,
        7_050_000.0,
        base_height_m=2.0,
        feed_offset_m=1.0,
        azimuth_deg=270.0,
    )
    original = _project(parameters, "Bobtail curtain")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "bobtail_curtain"


def test_typed_transmission_line_doublet_round_trip() -> None:
    from antennadesk.domain.antennas.transmission_line_doublet import (
        DoubletPreset,
        doublet_starting_parameters,
    )

    parameters = doublet_starting_parameters(
        DoubletPreset.ZS6BKW,
        frequency_hz=7_100_000.0,
        line_impedance_ohm=450.0,
        line_length_m=12.2,
        line_velocity_factor=0.9,
    )
    original = _project(parameters, "ZS6BKW")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "zs6bkw"


def test_typed_zepp_round_trip() -> None:
    from antennadesk.domain.antennas.zepp import zepp_starting_parameters

    parameters = zepp_starting_parameters(
        frequency_hz=7_100_000.0,
        spacing_m=0.08,
        base_height_m=1.5,
    )
    original = _project(parameters, "Zepp")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "zepp"


def test_design_provenance_round_trips_through_the_schema() -> None:
    from antennadesk.domain.projects.project import DesignProvenance

    project = _project(
        DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0),
        "Dipole",
    )
    design = project.designs[0]
    provenance = DesignProvenance(
        method_id="dipole.half_wave_end_effect",
        confidence="empirical",
        assumptions=("estimator.assumption.height_and_ground",),
        warnings=("estimator.warning.starting_point",),
        tolerance_m=0.3,
        source_ids=("arrl.antenna_book.dipole.end_effect",),
    )
    project = project.with_design(
        design.with_parameters(design.parameters, provenance=provenance),
        updated_at=project.updated_at,
    )

    restored = project_from_document(document_from_project(project))

    assert restored.designs[0].provenance == provenance


def test_biquad_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.biquad import BiquadKind, biquad_parameters

    for kind in BiquadKind:
        parameters = biquad_parameters(
            kind,
            frequency_hz=14_100_000.0,
            base_height_m=2.0,
            reflector_enabled=kind is BiquadKind.SINGLE,
        )
        original = _project(parameters, parameters.template_name)

        document = document_from_project(original)
        restored = project_from_document(document)

        assert restored.designs[0].parameters == parameters
        assert restored.designs[0].antenna == original.designs[0].antenna
        assert restored.designs[0].antenna_type == parameters.kind.antenna_type


def test_beverage_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.beverage import beverage_parameters

    parameters = beverage_parameters(
        frequency_hz=3_500_000.0,
        length_m=80.0,
        height_m=3.5,
        termination_resistance_ohm=470.0,
        transformer_ratio=16.0,
    )
    original = _project(parameters, "Beverage")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert restored.designs[0].antenna_type == "beverage"


def test_loaded_dipole_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.loaded_dipole import loaded_dipole_parameters

    parameters = loaded_dipole_parameters(
        frequency_hz=7_100_000.0,
        total_length_m=18.0,
        link_offset_m=2.5,
        loading_coil_inductance_h=12e-6,
    )
    original = _project(parameters, "Loaded dipole")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert restored.designs[0].antenna_type == "loaded_dipole"


def test_phased_vertical_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.phased_vertical import phased_vertical_parameters

    parameters = phased_vertical_parameters(
        frequency_hz=14_100_000.0,
        element_count=3,
        height_m=5.1,
        spacing_m=5.4,
        phase_step_deg=120.0,
        amplitude_taper=0.25,
        radial_count=8,
        radial_length_m=5.0,
        azimuth_deg=45.0,
    )
    original = _project(parameters, "Phased vertical array")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert restored.designs[0].antenna_type == "phased_vertical"
    assert restored.designs[0].antenna.sources == original.designs[0].antenna.sources


def test_hexbeam_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.hexbeam import published_hexbeam_parameters

    parameters = published_hexbeam_parameters(
        frequency_hz=14_184_000.0,
        height_m=12.0,
        azimuth_deg=25.0,
    )
    original = _project(parameters, "Hexbeam")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert restored.designs[0].antenna_type == "hexbeam"


def test_multiband_hexbeam_round_trips_through_the_schema() -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.hexbeam import (
        HexbeamBand,
        published_hexbeam_parameters,
    )

    primary = published_hexbeam_parameters(
        frequency_hz=14_184_000.0,
        height_m=12.0,
        azimuth_deg=25.0,
    )
    secondary = published_hexbeam_parameters(frequency_hz=21_200_000.0)
    parameters = replace(
        primary,
        bands=(
            HexbeamBand(
                label="20m",
                frequency_hz=primary.frequency_hz,
                driver_half_length_m=primary.driver_half_length_m,
                reflector_half_length_m=primary.reflector_half_length_m,
                tip_gap_m=primary.tip_gap_m,
                feed_gap_m=primary.feed_gap_m,
                vertical_offset_m=0.0,
            ),
            HexbeamBand(
                label="15m",
                frequency_hz=secondary.frequency_hz,
                driver_half_length_m=secondary.driver_half_length_m,
                reflector_half_length_m=secondary.reflector_half_length_m,
                tip_gap_m=secondary.tip_gap_m,
                feed_gap_m=secondary.feed_gap_m,
                vertical_offset_m=0.2286,
            ),
        ),
    )
    original = _project(parameters, "Hexbeam")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert restored.designs[0].antenna_type == "hexbeam"
    assert len(restored.designs[0].antenna.wires) == 20
    assert len(restored.designs[0].antenna.sources) == 0


def test_six_band_hexbeam_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.hexbeam import (
        HEXBEAM_BAND_LABELS,
        published_hexbeam_multiband_parameters,
    )

    parameters = published_hexbeam_multiband_parameters(
        labels=HEXBEAM_BAND_LABELS,
        height_m=12.0,
    )
    original = _project(parameters, "Hexbeam")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert len(restored.designs[0].parameters.bands) == 6
    assert len(restored.designs[0].antenna.wires) == 60


def test_trap_yagi_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.trap_yagi import trap_yagi_parameters

    parameters = trap_yagi_parameters(
        frequency_hz=7_100_000.0,
        high_band_frequency_hz=14_100_000.0,
        element_count=3,
        driven_length_m=20.1,
        reflector_spacing_m=4.1,
        director_spacing_m=3.9,
        trap_inset_m=3.1,
        trap_frequency_hz=14_100_000.0,
        trap_inductance_h=5.2e-6,
        height_m=10.0,
        azimuth_deg=10.0,
    )
    original = _project(parameters, "Trapped Yagi")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert restored.designs[0].antenna_type == "trap_yagi"
    assert restored.designs[0].antenna.loads == original.designs[0].antenna.loads


def test_discone_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.discone import discone_parameters

    parameters = discone_parameters(
        frequency_hz=145_000_000.0,
        cone_height_m=0.52,
        cone_radius_m=0.31,
        disc_radius_m=0.61,
        base_height_m=0.5,
        disc_gap_m=0.015,
        wire_count=10,
        azimuth_deg=15.0,
    )
    original = _project(parameters, "Discone")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert restored.designs[0].antenna_type == "discone"


def test_quad_beam_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.quad_beam import quad_beam_parameters

    parameters = quad_beam_parameters(
        frequency_hz=14_100_000.0,
        element_count=3,
        loop_side_m=5.1,
        reflector_spacing_m=4.0,
        director_spacing_m=3.2,
        height_m=2.5,
        reflector_scale=1.06,
        director_scale=0.94,
        azimuth_deg=30.0,
    )
    original = _project(parameters, "Quad beam")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert restored.designs[0].antenna_type == "quad_beam"


def test_tapered_yagi_round_trips_through_the_schema() -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.yagi import nbs_five_element

    parameters = replace(
        nbs_five_element(frequency_hz=50_100_000.0, height_m=8.0),
        taper_tip_length_m=0.3,
        taper_tip_radius_m=0.002,
    )
    original = _project(parameters, "Tapered Yagi")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna


def test_additional_sources_round_trip_through_the_schema() -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.feed import Source

    project = _project(
        DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0),
        "Two sources",
    )
    design = project.designs[0]
    design = replace(
        design,
        antenna=design.antenna.with_sources(
            (Source("radiator", 2.0, amplitude=0.5, phase_deg=90.0),)
        ),
    )
    project = project.with_design(design, updated_at=project.updated_at)

    restored = project_from_document(document_from_project(project))

    assert restored.designs[0].antenna.sources == design.antenna.sources


def test_sagged_dipole_round_trips_through_the_schema() -> None:
    parameters = DipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        sag_m=1.2,
    )
    original = _project(parameters, "Sagged dipole")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna


def test_optimization_summary_round_trips_through_the_schema() -> None:
    from datetime import UTC, datetime

    from antennadesk.domain.optimization.summary import (
        OptimizationMode,
        OptimizationRecommendation,
        OptimizationSummary,
        RecommendationSeverity,
    )

    project = _project(
        DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0),
        "Dipole",
    )
    design = project.designs[0]
    summary = OptimizationSummary(
        mode=OptimizationMode.ROBUST,
        objective="multi_objective",
        status="converged",
        budget_profile="balanced",
        evaluations=240,
        seed=11,
        best_values={"total_length_m": 20.2, "height_m": 8.4},
        best_metrics={"swr": 1.1, "max_gain_db": 2.2},
        completed_at=datetime(2026, 11, 7, 12, 30, tzinfo=UTC),
        band_edges_hz=(7_000_000.0, 7_100_000.0, 7_200_000.0),
        tolerance=0.01,
        weights={"gain": 1.0, "front_to_back": 1.0, "swr": 1.0},
        constraints=("swr<=2",),
        recommendations=(
            OptimizationRecommendation(
                "optimize.recommend.sensitive",
                RecommendationSeverity.WARNING,
                variables=("height_m",),
            ),
        ),
    )
    project = project.with_design(
        design.with_optimization_summary(summary),
        updated_at=project.updated_at,
    )

    restored = project_from_document(document_from_project(project))

    assert restored.designs[0].optimization_summary == summary


def test_matching_network_round_trips_through_the_project_schema() -> None:
    from antennadesk.domain.antennas.matching_network import LNetwork

    project = _project(
        DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0),
        "Dipole",
    )
    network = LNetwork(
        series_inductance_h=1e-6,
        shunt_capacitance_f=100e-12,
        shunt_at_input=True,
    )
    project = project.with_matching_network(network, updated_at=project.updated_at)

    restored = project_from_document(document_from_project(project))

    assert restored.matching_network == network


def test_matching_network_design_round_trips_through_the_project_schema() -> None:
    from antennadesk.domain.antennas.matching_network import LNetwork
    from antennadesk.domain.design.matching_design import MatchingNetworkDesign

    project = _project(
        DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0),
        "Dipole",
    )
    network = LNetwork(series_inductance_h=1e-6, shunt_capacitance_f=100e-12)
    design = MatchingNetworkDesign(
        frequency_hz=7_100_000.0,
        load_resistance_ohm=120.0,
        load_reactance_ohm=-35.0,
        source_impedance_ohm=50.0,
        origin="simulation",
    )
    project = project.with_matching_network(network, updated_at=project.updated_at)
    project = project.with_matching_network_design(design, updated_at=project.updated_at)

    restored = project_from_document(document_from_project(project))

    assert restored.matching_network_design == design


def test_balun_loss_round_trips_through_the_project_schema() -> None:
    from antennadesk.domain.antennas.balun import BalunLoss

    project = _project(
        DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0),
        "Dipole",
    )
    balun = BalunLoss(
        reference_frequency_hz=14_000_000.0,
        reference_loss_db=0.8,
        exponent=0.4,
    )
    project = project.with_balun_loss(balun, updated_at=project.updated_at)

    restored = project_from_document(document_from_project(project))

    assert restored.balun_loss == balun


def test_current_balun_round_trips_through_the_project_schema() -> None:
    project = _project(
        DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0),
        "Dipole",
    )
    project = project.with_current_balun(True, updated_at=project.updated_at)

    restored = project_from_document(document_from_project(project))

    assert restored.current_balun is True


def test_pi_matching_network_round_trips_through_the_project_schema() -> None:
    from antennadesk.domain.antennas.matching_network import PiNetwork

    project = _project(
        DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0),
        "Dipole",
    )
    network = PiNetwork(
        input_shunt_capacitance_f=100e-12,
        series_inductance_h=1e-6,
        output_shunt_capacitance_f=120e-12,
        q_factor=200.0,
    )
    project = project.with_matching_network(network, updated_at=project.updated_at)

    restored = project_from_document(document_from_project(project))

    assert restored.matching_network == network


def test_t_matching_network_round_trips_through_the_project_schema() -> None:
    from antennadesk.domain.antennas.matching_network import TNetwork

    project = _project(
        DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0),
        "Dipole",
    )
    network = TNetwork(
        input_series_inductance_h=1e-6,
        shunt_capacitance_f=100e-12,
        output_series_inductance_h=1e-6,
    )
    project = project.with_matching_network(network, updated_at=project.updated_at)

    restored = project_from_document(document_from_project(project))

    assert restored.matching_network == network


def test_loaded_vertical_parameters_and_coil_round_trip() -> None:
    from antennadesk.domain.antennas.vertical import VerticalParameters

    parameters = VerticalParameters(
        frequency_hz=7_100_000.0,
        height_m=2.0,
        base_height_m=0.25,
        radial_count=4,
        radial_length_m=1.0,
        loading_coil_enabled=True,
        loading_coil_offset_m=1.0,
        loading_coil_inductance_h=12e-6,
        loading_coil_resistance_ohm=0.5,
    )
    original = _project(parameters, "Loaded vertical")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna.loads == original.designs[0].antenna.loads
    assert restored.designs[0].antenna.loads[0].id == "loading-coil"
    assert restored.designs[0].antenna_type == "vertical"


def test_trap_dipole_parameters_and_traps_round_trip() -> None:
    from antennadesk.domain.antennas.trap_dipole import TrapDipoleParameters

    parameters = TrapDipoleParameters(
        frequency_hz=7_100_000.0,
        high_band_frequency_hz=14_100_000.0,
        inner_length_m=10.0,
        outer_length_m=5.0,
        trap_frequency_hz=14_100_000.0,
        trap_inductance_h=10e-6,
        height_m=12.0,
    )
    original = _project(parameters, "Trap dipole")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "trap_dipole"
    assert [load.id for load in restored.designs[0].antenna.loads] == [
        "trap-left",
        "trap-right",
    ]
    assert restored == original


def test_t2fd_parameters_and_termination_round_trip() -> None:
    from antennadesk.domain.antennas.dipole import DipoleOrientation
    from antennadesk.domain.antennas.t2fd import T2FDParameters

    parameters = T2FDParameters(
        frequency_hz=3_500_000.0,
        highest_frequency_hz=30_000_000.0,
        length_m=26.0,
        spacing_m=0.9,
        height_m=12.0,
        orientation=DipoleOrientation.VERTICAL,
        termination_resistance_ohm=820.0,
        transformer_ratio=16.0,
        azimuth_deg=45.0,
    )
    original = _project(parameters, "T2FD")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna_type == "t2fd"
    assert [load.id for load in restored.designs[0].antenna.loads] == [
        "t2fd-termination",
    ]
    assert restored.designs[0].antenna.loads[0].resistance_ohm == 820.0
    assert restored == original


def test_endfed_preset_round_trips() -> None:
    from antennadesk.domain.antennas.endfed import EndFedParameters, EndFedPreset

    parameters = EndFedParameters(
        frequency_hz=7_100_000.0,
        length_m=20.0,
        feed_height_m=10.0,
        end_height_m=2.0,
        transformer_ratio=49.0,
        counterpoise_length_m=2.0,
        preset=EndFedPreset.SLOPER,
    )
    original = _project(parameters, "Sloper")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].parameters.preset is EndFedPreset.SLOPER
    assert restored.designs[0].antenna_type == "endfed"


def test_loaded_endfed_round_trips_with_the_coil_load() -> None:
    from antennadesk.domain.antennas.endfed import shortened_efhw_80_10_parameters

    parameters = shortened_efhw_80_10_parameters()
    original = _project(parameters, "Shortened EFHW")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].parameters.matching_capacitance_f == pytest.approx(100e-12)
    assert restored.designs[0].parameters.transformer_leakage_inductance_h == pytest.approx(198e-9)
    assert restored.designs[0].parameters.preset.value == "shortened_80_10"
    assert restored.designs[0].antenna_type == "endfed"
    assert [load.id for load in restored.designs[0].antenna.loads] == [
        "endfed-loading-coil",
    ]
    assert restored.designs[0].antenna.loads[0].inductance_h == pytest.approx(110e-6)
    assert restored.designs[0].antenna.loads[0].wire_id == "endfed-loading-coil-section"
    assert restored.designs[0].antenna.loads[0].offset_m == pytest.approx(0.05)


def test_endfed_measured_transformer_model_round_trips() -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.endfed import (
        EndFedTransformerModel,
        shortened_efhw_40_10_parameters,
    )

    parameters = replace(
        shortened_efhw_40_10_parameters(),
        transformer_model=EndFedTransformerModel.SQUASH_PRACTICE_49_1,
    )
    original = _project(parameters, "Measured transformer")

    restored = project_from_document(document_from_project(original))

    assert (
        restored.designs[0].parameters.transformer_model
        is EndFedTransformerModel.SQUASH_PRACTICE_49_1
    )


def test_endfed_transformer_loss_model_round_trips() -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.endfed import (
        EndFedTransformerLossModel,
        shortened_efhw_40_10_parameters,
    )

    parameters = replace(
        shortened_efhw_40_10_parameters(),
        transformer_loss_model=EndFedTransformerLossModel.SQUASH_PRACTICE_49_1,
    )
    original = _project(parameters, "Measured transformer loss")

    restored = project_from_document(document_from_project(original))

    restored_parameters = restored.designs[0].parameters
    assert (
        restored_parameters.transformer_loss_model
        is EndFedTransformerLossModel.SQUASH_PRACTICE_49_1
    )
    assert restored_parameters.transformer_loss is not None
    assert restored_parameters.transformer_loss.loss_db(14_175_000.0) == pytest.approx(0.30)


def test_endfed_design_matching_network_round_trips() -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.endfed import shortened_efhw_40_10_parameters
    from antennadesk.domain.antennas.matching_network import LNetwork

    network = LNetwork(
        series_inductance_h=1.2e-6,
        shunt_capacitance_f=82e-12,
        shunt_at_input=True,
    )
    parameters = replace(
        shortened_efhw_40_10_parameters(),
        design_matching_network=network,
    )
    original = _project(parameters, "Design L network")

    restored = project_from_document(document_from_project(original))

    restored_network = restored.designs[0].parameters.design_matching_network
    assert restored_network == network


def test_endfed_pi_design_matching_network_round_trips() -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.endfed import shortened_efhw_40_10_parameters
    from antennadesk.domain.antennas.matching_network import PiNetwork

    network = PiNetwork(
        input_shunt_capacitance_f=120e-12,
        series_inductance_h=1.1e-6,
        output_shunt_capacitance_f=68e-12,
    )
    parameters = replace(
        shortened_efhw_40_10_parameters(),
        design_matching_network=network,
    )
    original = _project(parameters, "Design Pi network")

    restored = project_from_document(document_from_project(original))

    assert restored.designs[0].parameters.design_matching_network == network


def test_endfed_common_mode_choke_round_trips() -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.common_mode import CommonModeChoke
    from antennadesk.domain.antennas.endfed import (
        EndFedReturnPath,
        shortened_efhw_40_10_parameters,
    )

    parameters = replace(
        shortened_efhw_40_10_parameters(),
        return_path=EndFedReturnPath.COAX_SHIELD,
        counterpoise_length_m=5.0,
        common_mode_choke=CommonModeChoke(
            enabled=True,
            measurement_frequency_hz=7_100_000.0,
            resistance_ohm=120.0,
            reactance_ohm=300.0,
            source="VNA measurement",
        ),
    )
    original = _project(parameters, "Feedpoint choke")

    restored = project_from_document(document_from_project(original))

    restored_parameters = restored.designs[0].parameters
    assert restored_parameters.common_mode_choke is not None
    assert restored_parameters.common_mode_choke.resistance_ohm == pytest.approx(120.0)
    assert restored_parameters.common_mode_choke.reactance_ohm == pytest.approx(300.0)
    assert restored_parameters.common_mode_choke.source == "VNA measurement"


def test_endfed_coax_shield_return_path_round_trips() -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.endfed import (
        EndFedReturnPath,
        shortened_efhw_40_10_parameters,
    )

    parameters = replace(
        shortened_efhw_40_10_parameters(),
        return_path=EndFedReturnPath.COAX_SHIELD,
        counterpoise_length_m=5.0,
        counterpoise_height_m=0.0,
    )
    original = _project(parameters, "Coax return")

    restored = project_from_document(document_from_project(original))

    restored_parameters = restored.designs[0].parameters
    assert restored_parameters.return_path is EndFedReturnPath.COAX_SHIELD
    assert restored_parameters.counterpoise_length_m == pytest.approx(5.0)
    assert restored_parameters.effective_return_length_m == pytest.approx(5.0)


def test_endfed_feed_section_and_installation_return_round_trip() -> None:
    from antennadesk.domain.antennas.endfed import EndFedParameters

    parameters = EndFedParameters(
        frequency_hz=7_100_000.0,
        length_m=20.0,
        feed_section_length_m=0.5,
        installation_return_length_m=0.1,
        feed_height_m=10.0,
        end_height_m=10.0,
        transformer_ratio=49.0,
    )
    original = _project(parameters, "EFHW feed section")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna.wire_by_id("endfed-feed-section").length_m == pytest.approx(
        0.5
    )
    assert restored.designs[0].antenna.feed.wire_id == "endfed-feed-section"
    assert restored.designs[0].antenna.wire_by_id("endfed-installation-return").length_m == (
        pytest.approx(0.1)
    )


def test_endfed_bend_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.endfed import EndFedParameters

    parameters = EndFedParameters(
        frequency_hz=7_100_000.0,
        length_m=20.0,
        feed_section_length_m=0.5,
        bend_enabled=True,
        bend_vertical_length_m=8.0,
        feed_height_m=2.0,
        transformer_ratio=49.0,
    )
    original = _project(parameters, "EFHW inverted L")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].parameters.bend_active is True
    assert restored.designs[0].parameters.bend_horizontal_length_m == pytest.approx(12.0)
    assert restored.designs[0].antenna.wire_by_id("endfed-radiator-bend").length_m == (
        pytest.approx(12.0)
    )


def test_transmission_lines_round_trip_through_the_schema() -> None:
    from antennadesk.domain.antennas.transmission_line import TransmissionLine

    line = TransmissionLine(
        id="line-1",
        start_wire_id="radiator",
        start_offset_m=0.0,
        end_wire_id="radiator",
        end_offset_m=20.0,
        characteristic_impedance_ohm=300.0,
        length_m=10.0,
        velocity_factor=0.9,
    )
    original = _project(
        DipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            height_m=8.0,
        ),
        "Transmission line",
    )
    design = original.designs[0].with_transmission_lines((line,))
    project = original.with_design(design, updated_at=original.updated_at)

    document = document_from_project(project)
    restored = project_from_document(document)

    assert restored.designs[0].antenna.transmission_lines == (line,)
    assert restored == project


def test_stacked_yagi_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.stacked_yagi import (
        StackedYagiFeed,
        StackedYagiFeedMode,
        stacked_yagi_parameters,
    )
    from antennadesk.domain.antennas.yagi import YagiMatchType

    parameters = stacked_yagi_parameters(
        frequency_hz=14_100_000.0,
        count=2,
        height_m=12.0,
        spacing_m=10.6,
        phase_step_deg=180.0,
        max_top_height_m=25.0,
        feed=StackedYagiFeed(
            mode=StackedYagiFeedMode.PHASE_LINES,
            reference_length_m=2.0,
            line_increment_m=2.65,
            velocity_factor=0.8,
            characteristic_impedance_ohm=75.0,
            splitter_loss_db=0.4,
            line_loss_db_per_100m=1.5,
        ),
    )
    parameters = replace(
        parameters,
        yagi=replace(
            parameters.yagi,
            mast_diameter_m=0.05,
            mast_offset_m=1.5,
            guy_count=3,
            guy_anchor_radius_m=4.0,
            guy_diameter_m=0.004,
            match_type=YagiMatchType.BETA_HAIRPIN,
            match_length_m=0.3,
            match_spacing_m=0.12,
        ),
    )
    original = _project(parameters, "Stacked Yagi")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert restored.designs[0].antenna_type == "stacked_yagi"
    assert restored.designs[0].antenna.sources == original.designs[0].antenna.sources


def test_stacked_yagi_wilkinson_feed_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.matching_network import design_l_network
    from antennadesk.domain.antennas.stacked_yagi import (
        StackedYagiFeed,
        StackedYagiFeedMode,
        stacked_yagi_parameters,
    )

    matching = design_l_network(100.0 + 0.0j, 14_100_000.0, source_impedance_ohm=50.0)
    matching_25 = design_l_network(25.0 + 0.0j, 14_100_000.0, source_impedance_ohm=50.0)
    assert matching is not None
    assert matching_25 is not None

    parameters = stacked_yagi_parameters(
        frequency_hz=14_100_000.0,
        count=2,
        height_m=12.0,
        spacing_m=10.6,
        feed=StackedYagiFeed(
            mode=StackedYagiFeedMode.WILKINSON,
            reference_length_m=2.0,
            line_increment_m=0.0,
            velocity_factor=0.8,
            characteristic_impedance_ohm=50.0,
            splitter_loss_db=0.2,
            line_loss_db_per_100m=1.5,
            splitter_design_frequency_hz=14_100_000.0,
            level_matching_networks=(matching, matching_25),
            level_transformer_ratios=(4.0, 1.5),
            branch_impedance_tolerance_pct=5.0,
            isolation_resistor_tolerance_pct=2.0,
            branch_loss_db_per_100m=10.0,
            isolation_resistor_inductance_h=120e-9,
            isolation_resistor_capacitance_f=2e-12,
        ),
    )
    original = _project(parameters, "Stacked Yagi Wilkinson")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].parameters.feed.mode is StackedYagiFeedMode.WILKINSON
    assert restored.designs[0].parameters.feed.splitter_design_frequency_hz == pytest.approx(
        14_100_000.0
    )
    assert restored.designs[0].parameters.feed.level_matching_networks == (
        matching,
        matching_25,
    )
    assert restored.designs[0].parameters.feed.level_transformer_ratios == (4.0, 1.5)
    assert restored.designs[0].parameters.feed.branch_impedance_tolerance_pct == pytest.approx(5.0)
    assert restored.designs[0].parameters.feed.isolation_resistor_tolerance_pct == pytest.approx(
        2.0
    )
    assert restored.designs[0].parameters.feed.branch_loss_db_per_100m == pytest.approx(10.0)
    assert restored.designs[0].parameters.feed.isolation_resistor_inductance_h == pytest.approx(
        120e-9
    )
    assert restored.designs[0].parameters.feed.isolation_resistor_capacitance_f == pytest.approx(
        2e-12
    )


def test_dual_polarization_yagi_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.dual_polarization_yagi import (
        DualPolarizationMode,
        dual_polarization_yagi_parameters,
    )

    parameters = dual_polarization_yagi_parameters(
        frequency_hz=145_000_000.0,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
        custom_amplitude=1.0,
        custom_phase_deg=0.0,
    )
    original = _project(parameters, "Crossed Yagi")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].parameters.mode is DualPolarizationMode.LHCP
    assert restored.designs[0].parameters.spacing_m == pytest.approx(parameters.spacing_m)
    assert "H-element-2" in {wire.id for wire in restored.designs[0].antenna.wires}
    assert "V-element-2" in {wire.id for wire in restored.designs[0].antenna.wires}


def test_dual_polarization_hybrid_feed_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.dual_polarization_yagi import (
        DualPolarizationFeed,
        DualPolarizationFeedMode,
        DualPolarizationMode,
        dual_polarization_yagi_parameters,
    )
    from antennadesk.domain.antennas.matching_network import PiNetwork

    feed = DualPolarizationFeed(
        mode=DualPolarizationFeedMode.BRANCH_LINE_HYBRID,
        design_frequency_hz=146_000_000.0,
        characteristic_impedance_ohm=50.0,
        branch_loss_db_per_100m=0.2,
        branch_velocity_factor=0.95,
        branch_length_tolerance_pct=1.5,
        branch_impedance_tolerance_pct=2.5,
        feed_line_lengths_m=(0.4, 0.6),
        feed_line_velocity_factor=0.8,
        feed_line_loss_db_per_100m=1.5,
        level_matching_networks=(PiNetwork(series_inductance_h=1e-6), None),
        level_transformer_ratios=(1.0, 1.5),
        isolated_load_ohm=75.0,
    )
    parameters = dual_polarization_yagi_parameters(
        frequency_hz=145_000_000.0,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
        feed=feed,
    )
    original = _project(parameters, "Hybrid crossed Yagi")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    restored_feed = restored.designs[0].parameters.feed
    assert restored_feed.mode is DualPolarizationFeedMode.BRANCH_LINE_HYBRID
    assert restored_feed.feed_line_lengths_m == pytest.approx((0.4, 0.6))
    assert restored_feed.branch_length_tolerance_pct == pytest.approx(1.5)
    assert restored_feed.branch_impedance_tolerance_pct == pytest.approx(2.5)
    assert restored_feed.level_matching_networks[0] == feed.level_matching_networks[0]
    assert restored_feed.level_matching_networks[1] is None
    assert restored_feed.level_transformer_ratios == pytest.approx((1.0, 1.5))
    assert "H-element-2" in {wire.id for wire in restored.designs[0].antenna.wires}
    assert "V-element-2" in {wire.id for wire in restored.designs[0].antenna.wires}


def test_schema_75_dual_polarization_payload_defaults_to_the_ideal_feed() -> None:
    from antennadesk.domain.antennas.dual_polarization_yagi import (
        DualPolarizationFeedMode,
        DualPolarizationMode,
        dual_polarization_yagi_parameters,
    )

    parameters = dual_polarization_yagi_parameters(
        frequency_hz=145_000_000.0,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
    )
    original = _project(parameters, "Legacy crossed Yagi")
    document = document_from_project(original)
    data = document.model_dump(mode="json")
    data["project"]["designs"][0]["parameters"].pop("feed", None)

    restored = project_from_document(ProjectDocument.model_validate(data))

    assert restored.designs[0].parameters.feed.mode is DualPolarizationFeedMode.IDEAL
    assert restored == original


def test_stacked_yagi_folded_driven_element_round_trips_through_the_schema() -> None:
    from antennadesk.domain.antennas.stacked_yagi import (
        StackedYagiFeed,
        StackedYagiFeedMode,
        StackedYagiParameters,
    )
    from antennadesk.domain.antennas.yagi import nbs_five_element

    yagi = replace(
        nbs_five_element(frequency_hz=14_100_000.0, height_m=10.0),
        driven_folded=True,
        driven_fold_spacing_m=0.1,
        transformer_ratio=1.0,
    )
    parameters = StackedYagiParameters(
        yagi=yagi,
        count=2,
        spacing_m=10.6,
        feed=StackedYagiFeed(
            mode=StackedYagiFeedMode.WILKINSON,
            reference_length_m=2.0,
            velocity_factor=0.8,
        ),
    )
    original = _project(parameters, "Folded Stacked Yagi")

    document = document_from_project(original)
    restored = project_from_document(document)

    assert restored.designs[0].parameters == parameters
    restored_yagi = restored.designs[0].parameters.yagi
    assert restored_yagi.driven_folded is True
    assert restored_yagi.driven_fold_spacing_m == pytest.approx(0.1)
    assert restored_yagi.transformer_ratio == pytest.approx(1.0)
    assert "level-1-element-2-a" in {wire.id for wire in restored.designs[0].antenna.wires}


@pytest.mark.parametrize(
    "orientation",
    [DipoleOrientation.HORIZONTAL, DipoleOrientation.VERTICAL],
)
def test_folded_dipole_orientation_round_trips(
    orientation: DipoleOrientation,
) -> None:
    parameters = FoldedDipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        spacing_m=0.2,
        orientation=orientation,
    )
    original = _project(parameters, f"Folded {orientation.value}")

    document = document_from_project(original)
    restored = project_from_document(document)

    payload = document.project.designs[0].parameters
    assert isinstance(payload, FoldedDipoleParametersPayload)
    assert payload.orientation is orientation
    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna


def test_schema_78_folded_payload_without_orientation_loads_horizontal() -> None:
    parameters = FoldedDipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        spacing_m=0.2,
    )
    document = document_from_project(_project(parameters, "Schema 78"))
    data = document.model_dump(mode="json")
    data["schema_version"] = 78
    payload = data["project"]["designs"][0]["parameters"]
    assert isinstance(payload, dict)
    payload.pop("orientation")

    migrated = ProjectContainerRepository._migrate_payload(
        json.dumps(data, separators=(",", ":")).encode("utf-8")
    )
    restored = ProjectDocument.model_validate_json(migrated)

    restored_payload = restored.project.designs[0].parameters
    assert isinstance(restored_payload, FoldedDipoleParametersPayload)
    assert restored.schema_version == SCHEMA_VERSION == 86
    assert restored_payload.orientation is DipoleOrientation.HORIZONTAL
    assert project_from_document(restored).designs[0].parameters == parameters


def test_cobweb_round_trips_with_the_five_published_bands() -> None:
    parameters = CobwebParameters()
    original = _project(parameters, "Cobweb")

    document = document_from_project(original)
    restored = project_from_document(document)

    payload = document.project.designs[0].parameters
    assert isinstance(payload, CobwebParametersPayload)
    assert [band.name for band in payload.bands] == ["20m", "17m", "15m", "12m", "10m"]
    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna


def test_cobweb_payload_rejects_an_empty_band_list() -> None:
    with pytest.raises(ValueError):
        CobwebParametersPayload.model_validate(
            {
                "bands": [],
                "material": {
                    "name": "copper",
                    "conductivity_s_per_m": 58_000_000.0,
                    "relative_permeability": 1.0,
                },
                "ground": {
                    "kind": "free_space",
                    "relative_permittivity": None,
                    "conductivity_s_per_m": None,
                },
            }
        )


def test_quagi_round_trips_with_presets_and_directors() -> None:
    parameters = quagi_parameters(height_m=12.0)
    original = _project(parameters, "Quagi")

    document = document_from_project(original)
    restored = project_from_document(document)

    payload = document.project.designs[0].parameters
    assert isinstance(payload, QuagiParametersPayload)
    assert payload.directors
    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert restored.designs[0].antenna_type == "quagi"
    assert isinstance(restored.designs[0].parameters, QuagiParameters)


def test_phased_beam_round_trips_with_both_variants() -> None:
    for preset in (
        PhasedBeamPreset.ZL_SPECIAL_10M,
        PhasedBeamPreset.HB9CV_10M,
        PhasedBeamPreset.HB9CV_10M_DK7ZB,
        PhasedBeamPreset.HB9CV_6M,
        PhasedBeamPreset.HB9CV_2M,
    ):
        parameters = phased_beam_parameters(preset, height_m=12.0)
        original = _project(parameters, "Phased beam")

        document = document_from_project(original)
        restored = project_from_document(document)

        payload = document.project.designs[0].parameters
        assert isinstance(payload, PhasedBeamParametersPayload)
        assert restored.designs[0].parameters == parameters
        assert restored.designs[0].antenna == original.designs[0].antenna
        assert restored.designs[0].antenna_type == "phased_beam"
        assert isinstance(restored.designs[0].parameters, PhasedBeamParameters)


def test_schema_81_project_loads_at_current_schema() -> None:
    parameters = phased_beam_parameters(
        PhasedBeamPreset.HB9CV_2M,
        height_m=8.0,
    )
    document = document_from_project(_project(parameters, "Schema 81"))
    data = document.model_dump(mode="json")
    data["schema_version"] = 81

    migrated = ProjectContainerRepository._migrate_payload(
        json.dumps(data, separators=(",", ":")).encode("utf-8")
    )
    restored = ProjectDocument.model_validate_json(migrated)

    assert restored.schema_version == SCHEMA_VERSION == 86
    assert project_from_document(restored).designs[0].parameters == parameters


def test_terminated_loop_round_trips_all_variants() -> None:
    for preset in TerminatedLoopPreset:
        parameters = terminated_loop_parameters(preset)
        original = _project(parameters, "Terminated loop")

        document = document_from_project(original)
        restored = project_from_document(document)

        payload = document.project.designs[0].parameters
        assert isinstance(payload, TerminatedLoopParametersPayload)
        assert restored.designs[0].parameters == parameters
        assert restored.designs[0].antenna == original.designs[0].antenna
        assert restored.designs[0].antenna_type == "terminated_loop"
        assert isinstance(restored.designs[0].parameters, TerminatedLoopParameters)


def test_schema_82_project_loads_at_current_schema() -> None:
    parameters = terminated_loop_parameters(TerminatedLoopPreset.K9AY_80M)
    document = document_from_project(_project(parameters, "Schema 82"))
    data = document.model_dump(mode="json")
    data["schema_version"] = 82

    migrated = ProjectContainerRepository._migrate_payload(
        json.dumps(data, separators=(",", ":")).encode("utf-8")
    )
    restored = ProjectDocument.model_validate_json(migrated)

    assert restored.schema_version == SCHEMA_VERSION == 86
    assert project_from_document(restored).designs[0].parameters == parameters


def test_schema_80_project_loads_at_current_schema() -> None:
    parameters = quagi_parameters(frequency_hz=432_000_000.0, height_m=8.0)
    document = document_from_project(_project(parameters, "Schema 80"))
    data = document.model_dump(mode="json")
    data["schema_version"] = 80

    migrated = ProjectContainerRepository._migrate_payload(
        json.dumps(data, separators=(",", ":")).encode("utf-8")
    )
    restored = ProjectDocument.model_validate_json(migrated)

    assert restored.schema_version == SCHEMA_VERSION == 86
    assert project_from_document(restored).designs[0].parameters == parameters


def test_schema_79_project_loads_at_current_schema() -> None:
    parameters = CobwebParameters(
        bands=(
            CobwebBand(
                name="20m",
                frequency_hz=14_150_000.0,
                half_length_m=5.1054,
                center_to_corner_m=1.83515,
            ),
        ),
    )
    document = document_from_project(_project(parameters, "Schema 79"))
    data = document.model_dump(mode="json")
    data["schema_version"] = 79

    migrated = ProjectContainerRepository._migrate_payload(
        json.dumps(data, separators=(",", ":")).encode("utf-8")
    )
    restored = ProjectDocument.model_validate_json(migrated)

    assert restored.schema_version == SCHEMA_VERSION == 86
    assert project_from_document(restored).designs[0].parameters == parameters


def test_trapped_vertical_round_trips_both_presets() -> None:
    for preset in TrappedVerticalPreset:
        parameters = trapped_vertical_parameters(preset)
        original = _project(parameters, "Trapped vertical")

        document = document_from_project(original)
        restored = project_from_document(document)

        payload = document.project.designs[0].parameters
        assert isinstance(payload, TrappedVerticalParametersPayload)
        assert payload.traps
        assert payload.radial_groups
        assert restored.designs[0].parameters == parameters
        assert restored.designs[0].antenna == original.designs[0].antenna
        assert restored.designs[0].antenna_type == "trapped_vertical"
        assert isinstance(restored.designs[0].parameters, TrappedVerticalParameters)


def test_schema_83_project_loads_at_current_schema() -> None:
    parameters = trapped_vertical_parameters(TrappedVerticalPreset.TWO_BAND_40_20)
    document = document_from_project(_project(parameters, "Schema 83"))
    data = document.model_dump(mode="json")
    data["schema_version"] = 83

    migrated = ProjectContainerRepository._migrate_payload(
        json.dumps(data, separators=(",", ":")).encode("utf-8")
    )
    restored = ProjectDocument.model_validate_json(migrated)

    assert restored.schema_version == SCHEMA_VERSION == 86
    assert project_from_document(restored).designs[0].parameters == parameters


def test_trapped_vertical_payload_rejects_invalid_nested_values() -> None:
    with pytest.raises(ValueError):
        TrappedVerticalParametersPayload.model_validate(
            {
                "band_frequencies_hz": [7_100_000.0],
                "radiator_height_m": 7.1,
                "traps": [],
                "material": {
                    "name": "copper",
                    "conductivity_s_per_m": 58_000_000.0,
                    "relative_permeability": 1.0,
                },
                "ground": {
                    "kind": "free_space",
                    "relative_permittivity": None,
                    "conductivity_s_per_m": None,
                },
            }
        )


def test_folded_payload_rejects_invalid_orientation() -> None:
    with pytest.raises(ValueError):
        FoldedDipoleParametersPayload.model_validate(
            {
                "frequency_hz": 7_100_000.0,
                "total_length_m": 20.0,
                "height_m": 8.0,
                "spacing_m": 0.2,
                "material": {
                    "name": "copper",
                    "conductivity_s_per_m": 58_000_000.0,
                    "relative_permeability": 1.0,
                },
                "ground": {
                    "kind": "free_space",
                    "relative_permittivity": None,
                    "conductivity_s_per_m": None,
                },
                "orientation": "diagonal",
            }
        )


def test_eggbeater_round_trips_every_preset() -> None:
    for preset in EggbeaterPreset:
        parameters = eggbeater_parameters(preset)
        original = _project(parameters, "Eggbeater")

        document = document_from_project(original)
        restored = project_from_document(document)

        payload = document.project.designs[0].parameters
        assert isinstance(payload, EggbeaterParametersPayload)
        assert payload.variant is parameters.variant
        assert restored.designs[0].parameters == parameters
        assert restored.designs[0].antenna == original.designs[0].antenna
        assert restored.designs[0].antenna_type == "eggbeater"
        assert isinstance(restored.designs[0].parameters, EggbeaterParameters)
        assert restored.designs[0].parameters.ideal_source_phase_deg == pytest.approx(-90.0)


def test_schema_84_project_loads_at_current_schema() -> None:
    parameters = eggbeater_parameters(EggbeaterPreset.TURNSTILE_6M_CEBIK)
    document = document_from_project(_project(parameters, "Schema 84"))
    data = document.model_dump(mode="json")
    data["schema_version"] = 84

    migrated = ProjectContainerRepository._migrate_payload(
        json.dumps(data, separators=(",", ":")).encode("utf-8")
    )
    restored = ProjectDocument.model_validate_json(migrated)

    assert restored.schema_version == SCHEMA_VERSION == 86
    restored_parameters = project_from_document(restored).designs[0].parameters
    assert isinstance(restored_parameters, EggbeaterParameters)
    assert restored_parameters.variant is EggbeaterVariant.TURNSTILE
    assert restored_parameters.dipole_length_m == pytest.approx(parameters.dipole_length_m)


def test_schema_84_trapped_vertical_project_still_loads() -> None:
    parameters = trapped_vertical_parameters(TrappedVerticalPreset.TWO_BAND_40_20)
    document = document_from_project(_project(parameters, "Schema 84 trapped"))
    data = document.model_dump(mode="json")
    data["schema_version"] = 84

    migrated = ProjectContainerRepository._migrate_payload(
        json.dumps(data, separators=(",", ":")).encode("utf-8")
    )
    restored = ProjectDocument.model_validate_json(migrated)

    assert restored.schema_version == SCHEMA_VERSION == 86
    assert project_from_document(restored).designs[0].parameters == parameters


def test_eggbeater_payload_rejects_invalid_values() -> None:
    with pytest.raises(ValueError):
        EggbeaterParametersPayload.model_validate(
            {
                "variant": "turnstile",
                "frequency_hz": 50_500_000.0,
                "reflector_enabled": True,
                "phase_line_velocity_factor": 1.2,
                "material": {
                    "name": "copper",
                    "conductivity_s_per_m": 58_000_000.0,
                    "relative_permeability": 1.0,
                },
                "ground": {
                    "kind": "free_space",
                    "relative_permittivity": None,
                    "conductivity_s_per_m": None,
                },
            }
        )


def test_gamma_yagi_parameters_round_trip_through_schema_86() -> None:
    from antennadesk.domain.antennas.yagi import (
        YAGI_GAMMA_CAPACITOR_LOAD_ID,
        YagiMatchType,
        nbs_five_element,
    )

    parameters = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        match_type=YagiMatchType.GAMMA,
        match_length_m=0.2,
        match_spacing_m=0.1,
        match_rod_diameter_m=0.01,
        match_capacitance_f=37.15e-12,
    )
    original = _project(parameters, "Gamma Yagi")

    document = document_from_project(original)
    restored = project_from_document(document)

    payload = document.project.designs[0].parameters
    assert document.schema_version == SCHEMA_VERSION == 86
    assert payload.match_type is YagiMatchType.GAMMA
    assert payload.match_rod_diameter_m == pytest.approx(0.01)
    assert payload.match_capacitance_f == pytest.approx(37.15e-12)
    assert restored.designs[0].parameters == parameters
    assert restored.designs[0].parameters.match_type is YagiMatchType.GAMMA
    assert restored.designs[0].parameters.match_rod_diameter_m == pytest.approx(0.01)
    assert restored.designs[0].parameters.match_capacitance_f == pytest.approx(37.15e-12)
    assert restored.designs[0].antenna == original.designs[0].antenna
    assert {load.id for load in restored.designs[0].antenna.loads} == {YAGI_GAMMA_CAPACITOR_LOAD_ID}
    assert restored.designs[0].antenna.feed.wire_id == "gamma-connector-center"


def test_schema_85_yagi_payload_loads_with_default_gamma_fields() -> None:
    from antennadesk.domain.antennas.yagi import (
        YAGI_DEFAULT_MATCH_CAPACITANCE_F,
        YAGI_DEFAULT_MATCH_ROD_DIAMETER_M,
        YagiMatchType,
        nbs_five_element,
    )

    parameters = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        match_type=YagiMatchType.BETA_HAIRPIN,
        match_length_m=0.2,
        match_spacing_m=0.1,
    )
    document = document_from_project(_project(parameters, "Schema 85 Yagi"))
    data = document.model_dump(mode="json")
    data["schema_version"] = 85
    payload = data["project"]["designs"][0]["parameters"]
    assert isinstance(payload, dict)
    payload.pop("match_rod_diameter_m")
    payload.pop("match_capacitance_f")

    migrated = ProjectContainerRepository._migrate_payload(
        json.dumps(data, separators=(",", ":")).encode("utf-8")
    )
    restored = ProjectDocument.model_validate_json(migrated)

    assert restored.schema_version == SCHEMA_VERSION == 86
    restored_parameters = project_from_document(restored).designs[0].parameters
    assert restored_parameters == parameters
    assert restored_parameters.match_rod_diameter_m == pytest.approx(
        YAGI_DEFAULT_MATCH_ROD_DIAMETER_M
    )
    assert restored_parameters.match_capacitance_f == pytest.approx(
        YAGI_DEFAULT_MATCH_CAPACITANCE_F
    )


def test_gamma_yagi_preserves_user_loads_in_schema() -> None:
    from antennadesk.domain.antennas.load import SeriesLoad
    from antennadesk.domain.antennas.yagi import YagiMatchType, nbs_five_element

    parameters = nbs_five_element(
        frequency_hz=50_100_000.0,
        height_m=8.0,
        match_type=YagiMatchType.GAMMA,
    )
    project = _project(parameters, "Gamma with user load")
    design = project.designs[0]
    user_load = SeriesLoad(
        id="user-load",
        wire_id="element-1",
        offset_m=0.5,
        resistance_ohm=10.0,
    )
    project = project.with_design(
        design.with_loads((*design.antenna.loads, user_load)),
        updated_at=project.updated_at,
    )

    restored = project_from_document(document_from_project(project))

    restored_ids = {load.id for load in restored.designs[0].antenna.loads}
    assert restored_ids == {"gamma-capacitor", "user-load"}
    assert any(
        load.id == "user-load" and load.resistance_ohm == pytest.approx(10.0)
        for load in restored.designs[0].antenna.loads
    )
