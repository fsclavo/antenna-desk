# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from dataclasses import replace
from datetime import UTC, datetime

from antennadesk.domain.projects.project import Project
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import (
    FrequencyResult,
    PowerBudget,
    SimulationResult,
    SimulationStatus,
)
from antennadesk.domain.simulation.solver import SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.reporting.construction_sheet import render_construction_sheet
from antennadesk.ui.i18n import Language, Translator


def _make_result() -> SimulationResult:
    spec = SimulationSpec(frequency_plan=FrequencyPlan.single(7_100_000.0))
    frequency = FrequencyResult(
        frequency_hz=7_100_000.0,
        feed_tag=1,
        feed_segment=11,
        impedance_ohm=complex(50.0, 0.0),
        swr=1.0,
        input_power_w=0.001,
        power_budget=PowerBudget(0.001, 0.0009, 0.0001, 0.0, 90.0),
    )
    return SimulationResult(
        status=SimulationStatus.COMPLETED,
        spec=spec,
        model_fingerprint="a" * 64,
        solver=SolverMetadata(name="nec2c", version="1.3.3"),
        frequencies=(frequency,),
        duration_s=0.1,
        started_at=datetime(2026, 10, 29, tzinfo=UTC),
        finished_at=datetime(2026, 10, 29, tzinfo=UTC),
    )


def test_construction_sheet_contains_dimensions_and_result(sample_project: Project) -> None:
    design = sample_project.designs[0]
    sheet = render_construction_sheet(sample_project, design, _make_result())

    assert "construction sheet" in sheet
    assert "Total wire length" in sheet
    assert "10.0000 m" in sheet
    assert "Feed height above ground" in sheet
    assert "Wire schedule" in sheet
    assert design.antenna.wires[0].id in sheet
    assert "Bill of materials" in sheet
    assert "Total conductor" in sheet
    assert "Feed wire" in sheet
    assert "SWR" in sheet
    assert "1.000" in sheet
    assert "90.00 %" in sheet
    assert "a" * 64 in sheet
    assert "Construction notes" in sheet


def test_construction_sheet_shows_the_experimental_solver_identity(
    sample_project: Project,
) -> None:
    result = replace(
        _make_result(),
        solver=SolverMetadata(
            name="MoMWire",
            version="0.102.0",
            basis="bs2",
            engine="momwire-nec2c-bs2 [sb]",
            experimental=True,
        ),
    )

    sheet = render_construction_sheet(sample_project, sample_project.designs[0], result)

    assert "MoMWire (experimental) 0.102.0 · bs2 · momwire-nec2c-bs2 [sb]" in sheet


def test_construction_sheet_includes_as_built_hardware_coils_and_checklist(
    sample_project: Project,
) -> None:
    from uuid import uuid4

    from antennadesk.domain.antennas.load import ParallelLoad, SeriesLoad
    from antennadesk.domain.projects.construction import (
        AsBuiltDimension,
        ConstructionChecklistItem,
        ConstructionRecord,
    )

    design = sample_project.designs[0].with_loads(
        (
            SeriesLoad(
                id="coil",
                wire_id="radiator",
                offset_m=5.0,
                inductance_h=10e-6,
            ),
            ParallelLoad(
                id="trap",
                wire_id="radiator",
                offset_m=7.5,
                inductance_h=5e-6,
                capacitance_f=100e-12,
            ),
        )
    )
    record = ConstructionRecord(
        as_built_notes="Built in the back yard",
        dimensions=(
            AsBuiltDimension(
                id=uuid4(),
                label="Radiator length",
                design_value_m=20.0,
                actual_value_m=19.9,
            ),
        ),
        checklist=(ConstructionChecklistItem("measure_swr", checked=True),),
    )
    project = replace(
        sample_project,
        designs=(design,),
        construction_record=record,
    )

    sheet = render_construction_sheet(project, design, None)

    assert "As-built record" in sheet
    assert "Radiator length" in sheet
    assert "Hardware BOM" in sheet
    assert "Coils and traps" in sheet
    assert "Loading coil" in sheet
    assert "Construction checklist" in sheet
    assert "&#9745;" in sheet
    assert "Built in the back yard" in sheet


def test_construction_sheet_embeds_a_figure(sample_project: Project) -> None:
    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0],
        None,
        figure_png_data_uri="data:image/png;base64,AAAA",
    )

    assert 'src="data:image/png;base64,AAAA"' in sheet
    assert "construction-figure" in sheet


def test_construction_sheet_embeds_an_installation_view(sample_project: Project) -> None:
    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0],
        None,
        figure_png_data_uri="data:image/png;base64,AAAA",
        auxiliary_png_data_uri="data:image/png;base64,BBBB",
    )

    assert "installation-figure" in sheet
    assert 'src="data:image/png;base64,BBBB"' in sheet
    assert "Installation view (front)" in sheet


def test_construction_sheet_can_label_the_auxiliary_view_as_top_layout(
    sample_project: Project,
) -> None:
    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0],
        None,
        figure_png_data_uri="data:image/png;base64,AAAA",
        auxiliary_png_data_uri="data:image/png;base64,BBBB",
        auxiliary_kind="top",
    )

    assert "Top layout" in sheet
    assert "Installation view (front)" not in sheet


def test_construction_sheet_builds_a_multi_view_grid(sample_project: Project) -> None:
    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0],
        None,
        figure_png_data_uri="data:image/png;base64,AAAA",
        auxiliary_png_data_uri="data:image/png;base64,BBBB",
        isometric_png_data_uri="data:image/png;base64,CCCC",
        auxiliary_kind="top",
    )

    assert '<div class="views">' in sheet
    assert "view-main" in sheet
    assert sheet.count("view-secondary") == 2
    assert "isometric-figure" in sheet
    assert "Isometric view" in sheet
    assert "Top layout" in sheet
    assert 'src="data:image/png;base64,CCCC"' in sheet


def test_construction_sheet_widens_a_single_secondary_view(
    sample_project: Project,
) -> None:
    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0],
        None,
        figure_png_data_uri="data:image/png;base64,AAAA",
        isometric_png_data_uri="data:image/png;base64,CCCC",
    )

    assert "view-wide" in sheet
    assert "Isometric view" in sheet


def test_construction_sheet_works_without_a_result(sample_project: Project) -> None:
    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0],
        None,
    )
    assert "No result yet." in sheet


def test_construction_sheet_escapes_user_text(sample_project: Project) -> None:
    project = replace(sample_project, name="<script>alert(1)</script>")
    sheet = render_construction_sheet(project, project.designs[0], None)

    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in sheet
    assert "<script>alert(1)</script>" not in sheet


def test_vertical_construction_sheet_uses_feed_height(sample_project: Project) -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.dipole import DipoleOrientation

    design = sample_project.designs[0]
    parameters = replace(
        design.parameters,
        orientation=DipoleOrientation.VERTICAL,
        total_length_m=5.0,
        height_m=2.0,
        wire_radius_m=0.3,
        frequency_hz=30_000_000.0,
    )
    vertical_design = design.with_parameters(parameters)
    sheet = render_construction_sheet(sample_project, vertical_design, None)

    assert "<td>vertical</td>" in sheet
    assert "First leg (from wire start)" in sheet
    assert "2.5000 m" in sheet
    assert "Wire height at start" in sheet
    assert "Feed height above ground" in sheet
    assert "4.5000 m" in sheet
    assert "Azimuth" in sheet


def test_t2fd_construction_sheet_lists_the_resistor_and_transformer() -> None:
    from antennadesk.application.use_cases.create_dipole_project import (
        CreateDipoleProject,
        CreateDipoleProjectCommand,
    )
    from antennadesk.domain.antennas.t2fd import T2FDParameters

    parameters = T2FDParameters(
        frequency_hz=3_500_000.0,
        highest_frequency_hz=30_000_000.0,
        length_m=26.0,
        spacing_m=0.9,
        height_m=12.0,
        termination_resistance_ohm=800.0,
        transformer_ratio=16.0,
    )
    project = CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="Broadband",
            variant_name="T2FD",
            parameters=parameters,
        )
    )

    sheet = render_construction_sheet(project, project.designs[0], None)

    assert "terminated folded dipole (T2FD)" in sheet
    assert "26.0000 m each" in sheet
    assert "800 Ω non-inductive" in sheet
    assert "16:1" in sheet
    assert "Load 1 (series)" in sheet


def test_folded_dipole_construction_sheet(sample_project: Project) -> None:
    from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters

    design = sample_project.designs[0]
    parameters = FoldedDipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        spacing_m=0.2,
    )
    folded = design.with_parameters(parameters)
    sheet = render_construction_sheet(sample_project, folded, None)

    assert "Element length" in sheet
    assert "Spacing" in sheet
    assert "Total conductor length" in sheet
    assert "End connector length" in sheet
    assert "Feed transformer" in sheet
    assert "4:1" in sheet
    assert "through a 4:1 transformer" in sheet
    assert "40.4000 m" in sheet


def test_folded_dipole_construction_sheet_can_show_a_1_to_1_feed(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters

    design = sample_project.designs[0]
    parameters = FoldedDipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        spacing_m=0.2,
        transformer_ratio=1.0,
    )
    folded = design.with_parameters(parameters)
    sheet = render_construction_sheet(sample_project, folded, None)

    assert "Feed transformer" in sheet
    assert "1:1" in sheet
    assert "through a 1:1 transformer" not in sheet


def test_inverted_l_construction_sheet(sample_project: Project) -> None:
    from antennadesk.domain.antennas.inverted_l import InvertedLParameters

    design = sample_project.designs[0]
    parameters = InvertedLParameters(
        frequency_hz=7_100_000.0,
        vertical_height_m=10.0,
        horizontal_length_m=20.0,
        base_height_m=1.0,
        azimuth_deg=35.0,
    )
    inverted_l = design.with_parameters(parameters)
    sheet = render_construction_sheet(sample_project, inverted_l, None)

    assert "Vertical section" in sheet
    assert "Vertical length" in sheet
    assert "Horizontal top run" in sheet
    assert "Total wire length" in sheet
    assert "30.0000 m" in sheet
    assert "11.0000 m" in sheet
    assert "Feed the base of the vertical section" in sheet


def test_loop_construction_sheet(sample_project: Project) -> None:
    from antennadesk.domain.antennas.loop import LoopParameters

    design = sample_project.designs[0]
    parameters = LoopParameters(
        frequency_hz=7_100_000.0,
        circumference_m=40.0,
        height_m=8.0,
        sides=8,
    )
    loop = design.with_parameters(parameters)
    sheet = render_construction_sheet(sample_project, loop, None)

    assert "Circumference" in sheet
    assert "Side length" in sheet
    assert "Feed side" in sheet
    assert "Feed transformer" in sheet
    assert "2:1" in sheet
    assert "through a 2:1 transformer" in sheet
    assert "5.0000 m" in sheet
    assert "8 equal sides" in sheet


def test_loop_construction_sheet_can_show_a_1_to_1_feed(sample_project: Project) -> None:
    from antennadesk.domain.antennas.loop import LoopParameters

    design = sample_project.designs[0]
    parameters = LoopParameters(
        frequency_hz=7_100_000.0,
        circumference_m=40.0,
        height_m=8.0,
        sides=4,
        transformer_ratio=1.0,
    )
    loop = design.with_parameters(parameters)
    sheet = render_construction_sheet(sample_project, loop, None)

    assert "Feed transformer" in sheet
    assert "1:1" in sheet
    assert "through a 1:1 transformer" not in sheet


def test_horizontal_loop_construction_sheet(sample_project: Project) -> None:
    from antennadesk.domain.antennas.loop import LoopOrientation, LoopParameters

    design = sample_project.designs[0]
    parameters = LoopParameters(
        frequency_hz=7_100_000.0,
        circumference_m=40.0,
        height_m=8.0,
        sides=4,
        orientation=LoopOrientation.HORIZONTAL,
    )
    loop = design.with_parameters(parameters)
    sheet = render_construction_sheet(sample_project, loop, None)

    assert "<td>horizontal</td>" in sheet
    assert "Plane height" in sheet
    assert "8.0000 m" in sheet
    assert "in a horizontal plane" in sheet


def test_folded_yagi_construction_sheet_lists_the_fold(sample_project: Project) -> None:
    from antennadesk.domain.antennas.yagi import nbs_five_element

    design = sample_project.designs[0]
    yagi = design.with_parameters(
        nbs_five_element(
            frequency_hz=50_100_000.0,
            height_m=8.0,
            folded_driven=True,
            folded_spacing_m=0.1,
        )
    )
    sheet = render_construction_sheet(sample_project, yagi, None)

    assert "Folded driven element" in sheet
    assert "Fold spacing" in sheet
    assert "Feed transformer" in sheet
    assert "4:1" in sheet
    assert "0.1000 m" in sheet
    assert "second conductor remains passive" in sheet
    assert "through a 4:1 transformer" in sheet


def test_balanced_construction_sheet_notes_the_current_balun(
    sample_project: Project,
) -> None:
    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0],
        None,
    )

    assert "current balun/choke" in sheet
    assert "install a current balun/choke" in sheet

    recorded = sample_project.with_current_balun(
        True,
        updated_at=sample_project.updated_at,
    )
    recorded_sheet = render_construction_sheet(
        recorded,
        recorded.designs[0],
        None,
    )

    assert "is recorded in the project" in recorded_sheet


def test_top_loaded_vertical_construction_sheet_lists_the_hat(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.vertical import VerticalParameters

    design = sample_project.designs[0]
    vertical = design.with_parameters(
        VerticalParameters(
            frequency_hz=7_100_000.0,
            height_m=5.0,
            base_height_m=0.25,
            radial_count=4,
            radial_length_m=2.5,
            top_hat_enabled=True,
            top_hat_radius_m=0.75,
            top_hat_wire_count=4,
        )
    )
    sheet = render_construction_sheet(sample_project, vertical, None)

    assert "Top hat wires" in sheet
    assert "Top hat radius" in sheet
    assert "Radial droop" in sheet
    assert "Radial tip height" in sheet
    assert "0.7500 m" in sheet
    assert "top-hat wires of 0.7500 m" in sheet


def test_drooped_vertical_construction_sheet_lists_the_slope(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.vertical import VerticalParameters

    design = sample_project.designs[0]
    vertical = design.with_parameters(
        VerticalParameters(
            frequency_hz=7_100_000.0,
            height_m=10.0,
            base_height_m=3.0,
            radial_count=4,
            radial_length_m=5.0,
            radial_droop_deg=20.0,
        )
    )
    sheet = render_construction_sheet(sample_project, vertical, None)

    assert "Radial droop" in sheet
    assert "20.0°" in sheet
    assert "Radial tip height" in sheet
    assert "1.2899 m" in sheet
    assert "Slope them 20.0° downward" in sheet


def test_flower_pot_construction_sheet_lists_physical_cuts_and_choke(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.flower_pot import flower_pot_2m

    design = sample_project.designs[0]
    flower_pot = design.with_parameters(flower_pot_2m())
    sheet = render_construction_sheet(sample_project, flower_pot, None)

    assert "Physical feed height" in sheet
    assert "1.0000 m" in sheet
    assert "Choke height" in sheet
    assert "0.0450 m" in sheet
    assert "Lower cut height" in sheet
    assert "1.0450 m" in sheet
    assert "Physical top cut" in sheet
    assert "0.4570 m" in sheet
    assert "Physical bottom cut" in sheet
    assert "0.4470 m" in sheet
    assert "Physical total" in sheet
    assert "0.9040 m" in sheet
    assert "Junction / NEC source height" in sheet
    assert "1.4920 m" in sheet
    assert "NEC source wire" in sheet
    assert "NEC source height above ground" in sheet
    assert "Electrical model total" in sheet
    assert "0.9826 m" in sheet
    assert "Electrical lower tip" in sheet
    assert "1.0061 m" in sheet
    assert "The physical feed is at the bottom of the 0.0450 m choke" in sheet
    assert "scaled electrical model; use the cut list above" in sheet
    assert "Choke" in sheet
    assert "ideal, not modeled" in sheet
    assert "Common-mode choke" in sheet
    assert "Use the published coax and a non-conductive conduit" in sheet


def test_scv_construction_sheet_lists_the_array_wires(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.scv import ScvKind, scv_parameters

    design = sample_project.designs[0]
    scv = design.with_parameters(scv_parameters(ScvKind.BOBTAIL_CURTAIN, 7_150_000.0))
    sheet = render_construction_sheet(sample_project, scv, None)

    assert "Bobtail curtain" in sheet
    assert "Horizontal segment" in sheet
    assert "19.0500 m each" in sheet
    assert "three vertical wires of 11.5824 m" in sheet
    assert "two top wires of 19.0500 m each" in sheet
    assert "top junction of the center vertical" in sheet


def test_typed_transmission_line_doublet_construction_sheet(
    sample_project: Project,
) -> None:
    from datetime import UTC, datetime

    from antennadesk.domain.antennas.transmission_line_doublet import (
        DoubletPreset,
        doublet_starting_parameters,
    )
    from antennadesk.domain.optimization.summary import (
        OptimizationMode,
        OptimizationSummary,
    )

    design = sample_project.designs[0]
    doublet = design.with_parameters(doublet_starting_parameters(DoubletPreset.G5RV))
    doublet = doublet.with_optimization_summary(
        OptimizationSummary(
            mode=OptimizationMode.BAND_AWARE,
            objective="min_swr",
            status="converged",
            budget_profile="balanced",
            evaluations=180,
            seed=3,
            best_values={"dipole_total_length_m": 31.1},
            best_metrics={"swr": 1.2},
            completed_at=datetime(2026, 11, 7, 12, 0, tzinfo=UTC),
        )
    )
    sheet = render_construction_sheet(sample_project, doublet, None)

    assert "G5RV" in sheet
    assert "Matching line" in sheet
    assert "matching line" in sheet
    assert "31.1000 m" in sheet
    assert "Last optimization" in sheet
    assert "band_aware" in sheet


def test_sagged_dipole_construction_sheet_reports_the_sag(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.dipole import DipoleParameters

    design = sample_project.designs[0]
    sagged = design.with_parameters(
        DipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            height_m=8.0,
            sag_m=1.2,
        )
    )
    sheet = render_construction_sheet(sample_project, sagged, None)

    assert "Center sag" in sheet
    assert "1.2000 m" in sheet
    assert "let the center sag" in sheet


def test_loaded_dipole_construction_sheet_lists_the_coils(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.loaded_dipole import loaded_dipole_parameters

    design = sample_project.designs[0]
    dipole = design.with_parameters(loaded_dipole_parameters(total_length_m=18.0))
    sheet = render_construction_sheet(sample_project, dipole, None)

    assert "Loaded dipole" in sheet
    assert "Link offset" in sheet
    assert "loading coils" in sheet.lower()


def test_hexbeam_construction_sheet_lists_the_bent_elements(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.hexbeam import published_hexbeam_parameters

    design = sample_project.designs[0]
    hexbeam = design.with_parameters(published_hexbeam_parameters())
    sheet = render_construction_sheet(sample_project, hexbeam, None)

    assert "Hexbeam" in sheet
    assert "Driver half-length" in sheet
    assert "Build an M-shaped driver" in sheet
    assert "six-spreader" in sheet
    assert "Evidence and limitations" in sheet
    assert "B (published)" in sheet
    assert "frame" in sheet


def test_hexbeam_multiband_construction_sheet_lists_the_bands(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.hexbeam import published_hexbeam_multiband_parameters

    design = sample_project.designs[0]
    hexbeam = design.with_parameters(published_hexbeam_multiband_parameters())
    sheet = render_construction_sheet(sample_project, hexbeam, None)

    assert "Band set" in sheet
    assert "published G3TXQ" in sheet
    assert "Bands" in sheet
    assert "Band" in sheet
    assert "20m:" in sheet
    assert "10m:" in sheet
    assert "one driven band" in sheet
    assert sheet.count("Band</th>") >= 5


def test_hexbeam_six_band_construction_sheet_lists_the_6m_row(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.hexbeam import (
        HEXBEAM_BAND_LABELS,
        published_hexbeam_multiband_parameters,
    )

    design = sample_project.designs[0]
    hexbeam = design.with_parameters(
        published_hexbeam_multiband_parameters(labels=HEXBEAM_BAND_LABELS)
    )
    sheet = render_construction_sheet(sample_project, hexbeam, None)

    assert "6m:" in sheet
    assert sheet.count("Band</th>") >= 6


def test_hexbeam_custom_band_set_construction_sheet_is_marked_custom(
    sample_project: Project,
) -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.hexbeam import published_hexbeam_multiband_parameters

    design = sample_project.designs[0]
    parameters = published_hexbeam_multiband_parameters(labels=("20m", "15m"))
    custom_band = replace(
        parameters.bands[1],
        driver_half_length_m=parameters.bands[1].driver_half_length_m + 0.01,
    )
    custom = replace(parameters, bands=(parameters.bands[0], custom_band))
    sheet = render_construction_sheet(sample_project, design.with_parameters(custom), None)

    assert "Band set" in sheet
    assert "custom" in sheet


def test_trap_yagi_construction_sheet_lists_the_traps(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.trap_yagi import trap_yagi_parameters

    design = sample_project.designs[0]
    trap_yagi = design.with_parameters(
        trap_yagi_parameters(
            driven_length_m=20.0,
            trap_inset_m=3.0,
            trap_frequency_hz=14_100_000.0,
        )
    )
    sheet = render_construction_sheet(sample_project, trap_yagi, None)

    assert "Trapped Yagi" in sheet
    assert "Trap inset" in sheet
    assert "Build 3 Yagi" in sheet
    assert "parallel LC trap" in sheet


def test_discone_construction_sheet_lists_the_cone_and_disc(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.discone import discone_parameters

    design = sample_project.designs[0]
    discone = design.with_parameters(
        discone_parameters(
            cone_height_m=0.5,
            cone_radius_m=0.3,
            disc_radius_m=0.6,
            wire_count=8,
        )
    )
    sheet = render_construction_sheet(sample_project, discone, None)

    assert "Discone" in sheet
    assert "Cone base radius" in sheet
    assert "Build 8 cone wires" in sheet
    assert "wire approximations" in sheet


def test_quad_beam_construction_sheet_lists_the_loops(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.quad_beam import quad_beam_parameters

    design = sample_project.designs[0]
    quad = design.with_parameters(
        quad_beam_parameters(
            element_count=3,
            loop_side_m=5.0,
            reflector_spacing_m=4.0,
            director_spacing_m=3.0,
        )
    )
    sheet = render_construction_sheet(sample_project, quad, None)

    assert "Quad beam" in sheet
    assert "Reflector spacing" in sheet
    assert "Build 3 square loops" in sheet
    assert "Feed transformer" in sheet
    assert "2:1" in sheet
    assert "driven loop's left vertical" in sheet


def test_quagi_construction_sheet_lists_the_loops_directors_and_feed(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.quagi import QuagiPreset, quagi_parameters

    design = sample_project.designs[0]
    quagi = design.with_parameters(
        quagi_parameters(QuagiPreset.ARRL_15_70CM, frequency_hz=432_000_000.0, height_m=5.0)
    )
    sheet = render_construction_sheet(sample_project, quagi, None)

    assert "Quagi" in sheet
    assert "Reflector loop side" in sheet
    assert "Driven loop side" in sheet
    assert "Driven spacing" in sheet
    assert "Director 1" in sheet
    assert "Director 13" in sheet
    assert "Build a square reflector loop" in sheet
    assert "0.2810" in sheet
    assert "gamma/Tee match" in sheet
    assert "not modeled" in sheet


def test_spanish_quagi_construction_sheet_translates_the_note_and_feed(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.quagi import quagi_parameters
    from antennadesk.ui.i18n import Language, Translator

    design = sample_project.designs[0]
    quagi = design.with_parameters(quagi_parameters())
    sheet = render_construction_sheet(
        sample_project,
        quagi,
        None,
        labeler=Translator(Language.SPANISH).report,
        language="es",
    )

    assert "Armá un lazo reflector cuadrado" in sheet
    assert "punto medio inferior del lazo excitado" in sheet
    assert "posición 0.9238 m · largo 0.8922 m" in sheet
    assert "No se modelan el montaje en el boom" in sheet


def test_phased_vertical_construction_sheet_lists_the_array(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.phased_vertical import phased_vertical_parameters

    design = sample_project.designs[0]
    phased = design.with_parameters(
        phased_vertical_parameters(
            element_count=3,
            height_m=5.0,
            spacing_m=5.5,
            phase_step_deg=120.0,
            radial_count=8,
            radial_length_m=5.0,
        )
    )
    sheet = render_construction_sheet(sample_project, phased, None)

    assert "Phased vertical array" in sheet
    assert "Vertical element length" in sheet
    assert "Phase step" in sheet
    assert "120.0°" in sheet
    assert "Build 3 vertical" in sheet
    assert "combining network is ideal" in sheet


def test_beverage_construction_sheet_lists_the_termination(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.beverage import beverage_parameters

    design = sample_project.designs[0]
    beverage = design.with_parameters(beverage_parameters(frequency_hz=3_500_000.0, length_m=80.0))
    sheet = render_construction_sheet(sample_project, beverage, None)

    assert "Beverage" in sheet
    assert "Termination" in sheet
    assert "Feed transformer" in sheet
    assert "9.0:1" in sheet
    assert "ground rod" in sheet
    assert "80.0000 m" in sheet


def test_biquad_construction_sheet_lists_the_loop_stack(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.biquad import BiquadKind, biquad_parameters

    design = sample_project.designs[0]
    biquad = design.with_parameters(biquad_parameters(BiquadKind.DOUBLE))
    sheet = render_construction_sheet(sample_project, biquad, None)

    assert "Double biquad" in sheet
    assert "Loops" in sheet
    assert "Reflector" in sheet
    assert "square loops" in sheet
    assert "Feed transformer" in sheet
    assert "4:1" in sheet


def test_typed_zepp_construction_sheet_lists_the_stub(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.zepp import zepp_starting_parameters

    design = sample_project.designs[0]
    zepp = design.with_parameters(zepp_starting_parameters())
    sheet = render_construction_sheet(sample_project, zepp, None)

    assert "Matching section" in sheet
    assert "Estimated stub impedance" in sheet
    assert "two matching-stub conductors" in sheet


def test_beta_hairpin_yagi_construction_sheet_lists_the_stub(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.yagi import YagiMatchType, nbs_five_element

    design = sample_project.designs[0]
    yagi = design.with_parameters(
        nbs_five_element(
            frequency_hz=50_100_000.0,
            height_m=8.0,
            match_type=YagiMatchType.BETA_HAIRPIN,
            match_length_m=0.2,
            match_spacing_m=0.1,
        )
    )
    sheet = render_construction_sheet(sample_project, yagi, None)

    assert "Feed match" in sheet
    assert "beta / hairpin" in sheet
    assert "Hairpin length" in sheet
    assert "0.2000 m" in sheet
    assert "0.1000 m" in sheet


def test_gamma_yagi_construction_sheet_lists_the_match_and_feed_detail(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.yagi import (
        YagiElement,
        YagiMatchType,
        YagiParameters,
    )

    parameters = YagiParameters(
        frequency_hz=14_100_000.0,
        elements=(
            YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
            YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
        ),
        height_m=10.0,
        match_type=YagiMatchType.GAMMA,
        match_length_m=0.2,
        match_spacing_m=0.1,
        match_rod_diameter_m=0.01,
        match_capacitance_f=50e-12,
    )
    design = sample_project.designs[0].with_parameters(parameters)
    sheet = render_construction_sheet(sample_project, design, None)

    assert "Feed match" in sheet
    assert "gamma" in sheet
    assert "Gamma rod length" in sheet
    assert "0.2000 m" in sheet
    assert "Gamma spacing" in sheet
    assert "0.1000 m" in sheet
    assert "Gamma rod diameter" in sheet
    assert "0.0100 m" in sheet
    assert "Gamma capacitance" in sheet
    assert "50.000 pF" in sheet
    assert "Feed topology" in sheet
    assert "gamma match: coax center -&gt; series capacitor -&gt; gamma rod" in sheet
    assert "Solver limitation" in sheet
    assert "experimental MoMWire-only; nec2c rejects gamma" in sheet
    assert "Reference status" in sheet
    assert "experimental / no measured reference" in sheet
    assert "Gamma match: coax center -> series capacitor -> gamma rod" in sheet
    assert "Experimental and MoMWire-only; no measured gamma reference" in sheet
    assert "Feed connection" in sheet
    assert 'id="gamma-match"' in sheet
    assert "Center conductor to gamma rod through series capacitor" in sheet
    assert "Shield/return to driven-element center" in sheet
    assert "Gamma connector plates" in sheet
    assert "gamma-rod" in sheet
    assert "gamma-connector-center" in sheet


def test_spanish_gamma_construction_sheet_translates_rows_and_feed_detail(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.yagi import (
        YagiElement,
        YagiMatchType,
        YagiParameters,
    )
    from antennadesk.ui.i18n import Language, Translator

    parameters = YagiParameters(
        frequency_hz=14_100_000.0,
        elements=(
            YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
            YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
        ),
        height_m=10.0,
        match_type=YagiMatchType.GAMMA,
        match_length_m=0.2,
        match_spacing_m=0.1,
        match_rod_diameter_m=0.01,
        match_capacitance_f=50e-12,
    )
    design = sample_project.designs[0].with_parameters(parameters)
    sheet = render_construction_sheet(
        sample_project,
        design,
        None,
        labeler=Translator(Language.SPANISH).report,
        language="es",
    )

    assert "Longitud de la varilla gamma" in sheet
    assert "Separación de la varilla gamma" in sheet
    assert "Diámetro de la varilla gamma" in sheet
    assert "Capacitancia gamma" in sheet
    assert "Topología de alimentación" in sheet
    assert "Limitación del solver" in sheet
    assert "Estado de referencia" in sheet
    assert "experimental / sin referencia medida" in sheet
    assert "nec2c rechaza gamma" in sheet
    assert "Adaptación gamma: centro del coaxil" in sheet
    assert "Conexión de alimentación" in sheet
    assert "Varilla gamma (mediante capacitor serie)" in sheet
    assert "Centro del elemento alimentado" in sheet
    assert "Conductor central a la varilla gamma mediante el capacitor serie" in sheet
    assert "Gamma rod length" not in sheet
    assert "Solver limitation" not in sheet
    assert "Experimental and MoMWire-only" not in sheet


def test_magnetic_loop_construction_sheet_lists_gap_and_capacitor(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.magnetic_loop import MagneticLoopParameters

    design = sample_project.designs[0]
    parameters = MagneticLoopParameters(
        frequency_hz=7_100_000.0,
        diameter_m=1.0,
        tuning_capacitance_f=180e-12,
        gap_length_m=0.04,
        capacitor_esr_ohm=0.2,
    )
    loop = design.with_parameters(parameters)
    sheet = render_construction_sheet(sample_project, loop, None)

    assert "Loop diameter" in sheet
    assert "Tuning gap" in sheet
    assert "Tuning capacitance" in sheet
    assert "180.000 pF" in sheet
    assert "Capacitor ESR" in sheet
    assert "0.200 Ω" in sheet
    assert "Feed the midpoint of the bottom" in sheet


def test_construction_sheet_reports_swr_bandwidth(sample_project: Project) -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.magnetic_loop import MagneticLoopParameters

    base = _make_result()
    frequency = base.frequencies[0]
    result = replace(
        base,
        frequencies=tuple(
            replace(
                frequency,
                frequency_hz=hz,
                impedance_ohm=complex(50.0, 0.0),
                swr=swr,
            )
            for hz, swr in (
                (7_000_000.0, 1.5),
                (7_050_000.0, 1.2),
                (7_100_000.0, 1.1),
                (7_150_000.0, 1.3),
                (7_200_000.0, 1.8),
            )
        ),
    )
    design = sample_project.designs[0]
    loop = design.with_parameters(
        MagneticLoopParameters(
            frequency_hz=7_100_000.0,
            diameter_m=1.0,
        )
    )
    sheet = render_construction_sheet(sample_project, loop, result)

    assert "SWR ≤ 2 bandwidth" in sheet
    assert "unbracketed (sweep edge)" in sheet

    spanish = render_construction_sheet(
        sample_project,
        loop,
        result,
        labeler=Translator(Language.SPANISH).report,
        language="es",
    )
    assert "Ancho de banda ROE ≤ 2" in spanish
    assert "SWR ≤ 2 bandwidth" not in spanish


def test_construction_sheet_includes_the_feed_connection(sample_project: Project) -> None:
    from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters

    design = sample_project.designs[0].with_parameters(
        YagiParameters(
            frequency_hz=14_100_000.0,
            elements=(
                YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
                YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
            ),
            height_m=10.0,
        )
    )
    project = sample_project.with_design(design, updated_at=sample_project.updated_at)

    sheet = render_construction_sheet(project, design, None)

    assert "Feed connection" in sheet
    assert "Connection table" in sheet
    assert "Direct coax" in sheet
    assert 'id="coax"' in sheet
    assert 'id="coax-cross-section"' in sheet
    assert 'id="interface-device"' not in sheet
    assert "1:1 current balun" in sheet
    assert "<svg" in sheet

    spanish = render_construction_sheet(
        project,
        design,
        None,
        labeler=Translator(Language.SPANISH).report,
        language="es",
    )
    assert "Conexión de alimentación" in spanish
    assert "Coaxil directo" in spanish


def test_construction_sheet_lists_series_loads(sample_project: Project) -> None:
    from antennadesk.domain.antennas.load import SeriesLoad

    load = SeriesLoad("load-1", "radiator", 10.0, resistance_ohm=50.0)
    design = sample_project.designs[0].with_loads((load,))
    sheet = render_construction_sheet(sample_project, design, None)

    assert "Load 1" in sheet
    assert "radiator @ 10.000 m" in sheet
    assert "R=50 Ω" in sheet


def test_construction_sheet_includes_estimator_provenance(sample_project: Project) -> None:
    from antennadesk.domain.projects.project import DesignProvenance

    design = replace(
        sample_project.designs[0],
        provenance=DesignProvenance(
            method_id="dipole.half_wave_end_effect",
            confidence="empirical",
            tolerance_m=0.6,
            source_ids=("arrl.antenna_book.dipole.end_effect",),
        ),
    )
    sheet = render_construction_sheet(sample_project, design, _make_result())

    assert "Dimension source" in sheet
    assert "dipole.half_wave_end_effect" in sheet
    assert "Estimate confidence" in sheet
    assert "arrl.antenna_book.dipole.end_effect" in sheet


def test_fan_dipole_construction_sheet_lists_angles_and_end_heights(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.fan_dipole import FanDipoleParameters, FanElement

    parameters = FanDipoleParameters(
        frequency_hz=7_100_000.0,
        elements=(FanElement(20.0, 120.0), FanElement(10.0, 90.0)),
        apex_height_m=12.0,
    )
    design = sample_project.designs[0].with_parameters(parameters)
    sheet = render_construction_sheet(sample_project, design, None)

    assert "Included angles" in sheet
    assert "120.0°, 90.0°" in sheet
    assert "End heights" in sheet
    assert "7.0000 m, 8.4645 m" in sheet


def test_loaded_vertical_construction_sheet_lists_the_loading_coil() -> None:
    from antennadesk.application.use_cases.create_dipole_project import (
        CreateDipoleProject,
        CreateDipoleProjectCommand,
    )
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
    project = CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="Mobile",
            variant_name="Loaded vertical",
            parameters=parameters,
        )
    )

    sheet = render_construction_sheet(project, project.designs[0], None)

    assert "loaded vertical" in sheet
    assert "Loading coil" in sheet
    assert "12.0000 µH" in sheet
    assert "Load 1 (series)" in sheet
    assert "radiator @ 1.000 m" in sheet


def test_trap_dipole_construction_sheet_lists_both_traps() -> None:
    from antennadesk.application.use_cases.create_dipole_project import (
        CreateDipoleProject,
        CreateDipoleProjectCommand,
    )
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
    project = CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="Two bands",
            variant_name="Trap dipole",
            parameters=parameters,
        )
    )

    sheet = render_construction_sheet(project, project.designs[0], None)

    assert "trap dipole" in sheet
    assert "5.0000 m, 15.0000 m from wire start" in sheet
    assert "14.100000 MHz" in sheet
    assert "Load 1 (parallel)" in sheet
    assert "Load 2 (parallel)" in sheet


def test_construction_sheet_reports_realized_gain_and_losses(sample_project: Project) -> None:
    from antennadesk.domain.simulation.result import FarFieldPoint

    point = FarFieldPoint(
        theta_deg=90.0,
        phi_deg=0.0,
        gain_vertical_db=2.15,
        gain_horizontal_db=None,
        gain_total_db=2.15,
        axial_ratio=1.0,
        tilt_deg=0.0,
        polarization="linear",
        e_theta_magnitude_v_per_m=None,
        e_theta_phase_deg=None,
        e_phi_magnitude_v_per_m=None,
        e_phi_phase_deg=None,
    )
    result = _make_result()
    frequency = replace(
        result.frequencies[0],
        far_field=(point,),
        directivity_db=2.20,
        realized_gain_db=1.85,
        mismatch_loss_db=0.20,
        feed_line_loss_db=0.10,
        network_loss_db=0.05,
    )
    result = replace(result, frequencies=(frequency,))

    sheet = render_construction_sheet(sample_project, sample_project.designs[0], result)

    assert "Max power gain (NEC)" in sheet
    assert "2.15 dBi" in sheet
    assert "Max directivity (structure-corrected)" in sheet
    assert "2.20 dBi" in sheet
    assert "Max realized gain" in sheet
    assert "1.85 dBi" in sheet
    assert "Mismatch loss" in sheet
    assert "0.200 dB" in sheet


def test_construction_sheet_lists_transmission_lines(sample_project: Project) -> None:
    from antennadesk.domain.antennas.transmission_line import TransmissionLine

    line = TransmissionLine(
        id="line-1",
        start_wire_id="radiator",
        start_offset_m=0.0,
        end_wire_id="radiator",
        end_offset_m=10.0,
        characteristic_impedance_ohm=300.0,
        length_m=8.0,
        velocity_factor=0.9,
    )
    design = sample_project.designs[0].with_transmission_lines((line,))
    project = sample_project.with_design(design, updated_at=sample_project.updated_at)

    sheet = render_construction_sheet(project, design, None)

    assert "Transmission line 1" in sheet
    assert "300 Ω" in sheet
    assert "VF 0.9" in sheet


def test_zepp_construction_sheet_lists_the_stub_and_choke(sample_project: Project) -> None:
    from antennadesk.domain.antennas.zepp import zepp_parameters

    design = sample_project.designs[0].with_parameters(zepp_parameters())
    project = sample_project.with_design(design, updated_at=sample_project.updated_at)

    sheet = render_construction_sheet(project, design, None)

    assert "Radiator length" in sheet
    assert "Radiator height" in sheet
    assert "Matching stub length" in sheet
    assert "Conductor spacing" in sheet
    assert "Estimated stub impedance" in sheet
    assert "1:1 common-mode choke" in sheet
    assert "10.0283" in sheet


def test_endfed_construction_sheet_marks_the_internal_matching_as_overridden(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.endfed import shortened_efhw_80_10_parameters
    from antennadesk.domain.antennas.matching_network import LNetwork

    design = sample_project.designs[0].with_parameters(shortened_efhw_80_10_parameters())
    project_network = LNetwork(series_inductance_h=1e-6, shunt_capacitance_f=100e-12)
    project = sample_project.with_design(
        design,
        updated_at=sample_project.updated_at,
    ).with_matching_network(
        project_network,
        updated_at=sample_project.updated_at,
    )

    sheet = render_construction_sheet(project, design, None)

    assert "retained; project network overrides" in sheet
    assert "Project matching" in sheet
    assert "L network" in sheet
    assert "do not cascade both networks" in sheet


def test_endfed_bend_construction_sheet_lists_the_vertical_and_horizontal_sections(
    sample_project: Project,
) -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.endfed import shortened_efhw_80_10_parameters

    parameters = replace(
        shortened_efhw_80_10_parameters(feed_height_m=2.0),
        bend_enabled=True,
        bend_vertical_length_m=8.0,
    )
    design = sample_project.designs[0].with_parameters(parameters)
    project = sample_project.with_design(design, updated_at=sample_project.updated_at)

    sheet = render_construction_sheet(project, design, None)

    assert "Vertical section" in sheet
    assert "8.0000 m" in sheet
    assert "Horizontal run" in sheet
    assert "14.7400 m" in sheet
    assert "Top height" in sheet
    assert "The bend is a 90° corner" in sheet


def test_endfed_construction_sheet_lists_the_optional_transformer_loss(
    sample_project: Project,
) -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.endfed import (
        EndFedTransformerLossModel,
        shortened_efhw_40_10_parameters,
    )

    parameters = replace(
        shortened_efhw_40_10_parameters(),
        transformer_loss_model=EndFedTransformerLossModel.SQUASH_PRACTICE_49_1,
    )
    design = sample_project.designs[0].with_parameters(parameters)
    project = sample_project.with_design(design, updated_at=sample_project.updated_at)

    sheet = render_construction_sheet(project, design, None)

    assert "Transformer loss" in sheet
    assert "measured 49:1 (Squash Practice)" in sheet


def test_endfed_construction_sheet_lists_the_design_l_network(
    sample_project: Project,
) -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.endfed import shortened_efhw_40_10_parameters
    from antennadesk.domain.antennas.matching_network import LNetwork

    parameters = replace(
        shortened_efhw_40_10_parameters(),
        design_matching_network=LNetwork(
            series_inductance_h=1.2e-6,
            shunt_capacitance_f=82e-12,
        ),
    )
    design = sample_project.designs[0].with_parameters(parameters)
    project = sample_project.with_design(design, updated_at=sample_project.updated_at)

    sheet = render_construction_sheet(project, design, None)

    assert "Design matching network" in sheet
    assert "L network (primary side)" in sheet
    assert "Design series" in sheet
    assert "1.2 µH" in sheet
    assert "Design shunt" in sheet
    assert "82 pF" in sheet


def test_endfed_construction_sheet_lists_a_pi_design_network(
    sample_project: Project,
) -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.endfed import shortened_efhw_40_10_parameters
    from antennadesk.domain.antennas.matching_network import PiNetwork

    parameters = replace(
        shortened_efhw_40_10_parameters(),
        design_matching_network=PiNetwork(
            input_shunt_capacitance_f=120e-12,
            series_inductance_h=1.1e-6,
            output_shunt_capacitance_f=68e-12,
        ),
    )
    design = sample_project.designs[0].with_parameters(parameters)
    project = sample_project.with_design(design, updated_at=sample_project.updated_at)

    sheet = render_construction_sheet(project, design, None)

    assert "Pi network (primary side)" in sheet
    assert "Input shunt" in sheet
    assert "120 pF" in sheet
    assert "Output shunt" in sheet
    assert "68 pF" in sheet


def test_endfed_construction_sheet_lists_the_feedpoint_choke(
    sample_project: Project,
) -> None:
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
    design = sample_project.designs[0].with_parameters(parameters)
    project = sample_project.with_design(design, updated_at=sample_project.updated_at)

    sheet = render_construction_sheet(project, design, None)

    assert "Common-mode choke" in sheet
    assert "120 + j300 Ω at 7.1 MHz" in sheet


def test_endfed_coax_shield_construction_sheet_lists_the_return_path(
    sample_project: Project,
) -> None:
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
    design = sample_project.designs[0].with_parameters(parameters)
    project = sample_project.with_design(design, updated_at=sample_project.updated_at)

    sheet = render_construction_sheet(project, design, None)

    assert "Return path" in sheet
    assert "coax shield" in sheet
    assert "Coax shield" in sheet
    assert "5.0000 m" in sheet
    assert "Installation return (proxy)" not in sheet


def _preflight_report():
    from antennadesk.domain.common.validation import Severity
    from antennadesk.domain.design.preflight import (
        PreflightAction,
        PreflightCategory,
        PreflightFinding,
        PreflightReport,
    )

    return PreflightReport(
        (
            PreflightFinding(
                code="supports.height_exceeded",
                category=PreflightCategory.SUPPORTS,
                severity=Severity.ERROR,
                message="the design is too tall",
                subject="Small yard",
                action=PreflightAction.EDIT_SUPPORTS,
                values=(("top", "8.000"), ("available", "5.000")),
            ),
            PreflightFinding(
                code="geometry.wire_crossing",
                category=PreflightCategory.GEOMETRY,
                severity=Severity.WARNING,
                message="Wires a and b cross without a shared connection.",
                subject="a / b",
                action=PreflightAction.EDIT_GEOMETRY,
                values=(("first", "a"), ("second", "b")),
            ),
        )
    )


def test_construction_sheet_includes_the_preflight_report(sample_project: Project) -> None:
    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0],
        None,
        preflight=_preflight_report(),
    )

    assert "Construction pre-flight" in sheet
    assert "Not ready to build" in sheet
    assert "Site and supports" in sheet
    assert "Small yard" in sheet
    assert "Wires a and b cross" in sheet


def test_construction_sheet_preflight_ready_state(sample_project: Project) -> None:
    from antennadesk.domain.design.preflight import PreflightReport

    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0],
        None,
        preflight=PreflightReport(),
    )

    assert "Construction pre-flight" in sheet
    assert "Ready to build." in sheet
    assert "No pre-flight issues found." in sheet


def test_construction_sheet_preflight_is_localized(sample_project: Project) -> None:
    from antennadesk.ui.i18n import Language, Translator

    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0],
        None,
        labeler=Translator(Language.SPANISH).report,
        language="es",
        preflight=_preflight_report(),
    )

    assert "Pre-flight de construcción" in sheet
    assert "No listo para construir" in sheet
    assert "Sitio y soportes" in sheet
    assert "supera la altura disponible" in sheet


def test_construction_sheet_omits_preflight_when_not_provided(
    sample_project: Project,
) -> None:
    sheet = render_construction_sheet(sample_project, sample_project.designs[0], None)

    assert "Construction pre-flight" not in sheet


def test_construction_sheet_uses_automatic_units(sample_project: Project) -> None:
    from antennadesk.domain.antennas.dipole import DipoleParameters
    from antennadesk.ui.units import DisplayUnits, LengthPolicy, UnitSystem

    parameters = DipoleParameters(
        frequency_hz=435_000_000.0,
        total_length_m=0.33,
        height_m=0.5,
    )
    design = replace(
        sample_project.designs[0],
        parameters=parameters,
        antenna=parameters.to_antenna(name="UHF dipole"),
    )
    sheet = render_construction_sheet(
        sample_project,
        design,
        None,
        display_units=DisplayUnits(UnitSystem.METRIC, LengthPolicy.AUTO),
    )

    assert "Metric auto (mm/cm/m, MHz, Ω)" in sheet
    assert "33.00 cm" in sheet
    assert "16.50 cm from the wire start" in sheet
    assert "16.50 cm from the start of the wire" in sheet
    assert "Length (cm)" in sheet


def test_dual_polarization_yagi_construction_sheet_lists_the_ideal_cp_feed(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.dual_polarization_yagi import (
        DualPolarizationMode,
        dual_polarization_yagi_parameters,
    )

    design = sample_project.designs[0]
    parameters = dual_polarization_yagi_parameters(
        frequency_hz=145_000_000.0,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
    )
    crossed = design.with_parameters(parameters)
    sheet = render_construction_sheet(sample_project, crossed, None)

    assert "Dual-polarization Yagi" in sheet
    assert "LHCP" in sheet
    assert "Polarization spacing" in sheet
    assert f"{parameters.spacing_m:.4f} m" in sheet
    assert "Build two identical 5-element copies" in sheet
    assert "use hybrid feed mode for a CP system SWR" in sheet
    assert "evidence C" in sheet


def test_dual_polarization_yagi_construction_sheet_lists_the_hybrid_feed(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.dual_polarization_yagi import (
        DualPolarizationFeed,
        DualPolarizationFeedMode,
        DualPolarizationMode,
        dual_polarization_yagi_parameters,
    )

    design = sample_project.designs[0]
    parameters = dual_polarization_yagi_parameters(
        frequency_hz=145_000_000.0,
        height_m=12.0,
        mode=DualPolarizationMode.LHCP,
        feed=DualPolarizationFeed(
            mode=DualPolarizationFeedMode.BRANCH_LINE_HYBRID,
            design_frequency_hz=146_000_000.0,
            characteristic_impedance_ohm=50.0,
            feed_line_lengths_m=(0.4, 0.6),
            feed_line_velocity_factor=0.8,
            feed_line_loss_db_per_100m=1.5,
            branch_loss_db_per_100m=0.2,
            branch_length_tolerance_pct=1.5,
            branch_impedance_tolerance_pct=2.5,
        ),
    )
    crossed = design.with_parameters(parameters)
    sheet = render_construction_sheet(sample_project, crossed, None)

    assert "branch-line quadrature hybrid" in sheet
    assert "Hybrid design frequency" in sheet
    assert "146.000000 MHz" in sheet
    assert "Series arm impedance" in sheet
    assert "35.36 Ω" in sheet
    assert "Quarter-wave arm length" in sheet
    assert "Isolated termination" in sheet
    assert "H port line" in sheet
    assert "Branch length tolerance" in sheet
    assert "Tolerance corners" in sheet
    assert "Worst isolation" in sheet
    assert "Build the four quarter-wave hybrid arms" in sheet
    assert "bounded design-frequency check" in sheet
    assert "Hybrid isolation is input-to-isolated-termination" in sheet
    from antennadesk.domain.antennas.stacked_yagi import StackedYagiParameters
    from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters

    design = sample_project.designs[0]
    stack = design.with_parameters(
        StackedYagiParameters(
            yagi=YagiParameters(
                frequency_hz=14_100_000.0,
                elements=(
                    YagiElement(position_m=0.0, length_m=10.2, radius_m=0.001),
                    YagiElement(position_m=2.1, length_m=9.8, radius_m=0.001),
                ),
                height_m=10.0,
            ),
            count=2,
            spacing_m=10.6,
            phase_step_deg=180.0,
        )
    )
    sheet = render_construction_sheet(sample_project, stack, None)

    assert "Stacked Yagi" in sheet
    assert "Level spacing" in sheet
    assert "10.6000 m" in sheet
    assert "Build 2 identical Yagis" in sheet
    assert "ideal sources" in sheet
    assert "power splitter" in sheet


def test_stacked_yagi_phase_line_construction_sheet_lists_the_feed(
    sample_project: Project,
) -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.stacked_yagi import (
        StackedYagiFeed,
        StackedYagiFeedMode,
        StackedYagiParameters,
    )
    from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters

    base = StackedYagiParameters(
        yagi=YagiParameters(
            frequency_hz=14_100_000.0,
            elements=(
                YagiElement(position_m=0.0, length_m=10.2, radius_m=0.001),
                YagiElement(position_m=2.1, length_m=9.8, radius_m=0.001),
            ),
            height_m=10.0,
        ),
        count=3,
        spacing_m=10.6,
    )
    stack = sample_project.designs[0].with_parameters(
        replace(
            base,
            feed=StackedYagiFeed(
                mode=StackedYagiFeedMode.PHASE_LINES,
                reference_length_m=2.0,
                line_increment_m=2.65,
                velocity_factor=0.8,
                characteristic_impedance_ohm=75.0,
                splitter_loss_db=0.4,
            ),
        )
    )
    sheet = render_construction_sheet(sample_project, stack, None)

    assert "Feed network" in sheet
    assert "splitter + phase lines" in sheet
    assert "Level 1 line" in sheet
    assert "Level 3 line" in sheet
    assert "2.0000 m" in sheet
    assert "7.3000 m" in sheet
    assert "0.800" in sheet
    assert "75.0 Ω" in sheet
    assert "0.40 dB" in sheet
    assert "Matched line loss" not in sheet
    assert "phase lines: level 1" in sheet


def test_stacked_yagi_network_construction_sheet_mentions_co_simulation(
    sample_project: Project,
) -> None:
    from dataclasses import replace

    from antennadesk.domain.antennas.stacked_yagi import (
        StackedYagiFeed,
        StackedYagiFeedMode,
        StackedYagiParameters,
    )
    from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters

    base = StackedYagiParameters(
        yagi=YagiParameters(
            frequency_hz=14_100_000.0,
            elements=(
                YagiElement(position_m=0.0, length_m=10.2, radius_m=0.001),
                YagiElement(position_m=2.1, length_m=9.8, radius_m=0.001),
            ),
            height_m=10.0,
        ),
        count=2,
        spacing_m=10.6,
    )
    stack = sample_project.designs[0].with_parameters(
        replace(
            base,
            feed=StackedYagiFeed(
                mode=StackedYagiFeedMode.NETWORK,
                reference_length_m=2.0,
                line_increment_m=2.65,
                velocity_factor=0.8,
                characteristic_impedance_ohm=75.0,
                line_loss_db_per_100m=1.5,
            ),
        )
    )
    sheet = render_construction_sheet(sample_project, stack, None)

    assert "co-simulated lossless TL network" in sheet
    assert "Matched line loss" in sheet
    assert "co-simulates the network" in sheet
    assert "every port" in sheet


def test_stacked_yagi_construction_sheet_mentions_the_shared_mast(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.stacked_yagi import StackedYagiParameters
    from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters

    stack = StackedYagiParameters(
        yagi=YagiParameters(
            frequency_hz=14_100_000.0,
            elements=(
                YagiElement(position_m=0.0, length_m=10.2, radius_m=0.001),
                YagiElement(position_m=2.1, length_m=9.8, radius_m=0.001),
            ),
            height_m=10.0,
            mast_diameter_m=0.05,
            mast_offset_m=1.5,
            guy_count=3,
            guy_anchor_radius_m=4.0,
            guy_diameter_m=0.004,
        ),
        count=2,
        spacing_m=10.6,
    )
    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0].with_parameters(stack),
        None,
    )

    assert "One shared mast runs from ground to the top boom" in sheet
    assert "The shared mast and guys are not modeled" not in sheet


def test_stacked_yagi_construction_sheet_lists_the_beta_match(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.stacked_yagi import StackedYagiParameters
    from antennadesk.domain.antennas.yagi import (
        YagiElement,
        YagiMatchType,
        YagiParameters,
    )

    stack = StackedYagiParameters(
        yagi=YagiParameters(
            frequency_hz=14_100_000.0,
            elements=(
                YagiElement(position_m=0.0, length_m=10.2, radius_m=0.001),
                YagiElement(position_m=2.1, length_m=9.8, radius_m=0.001),
            ),
            height_m=10.0,
            match_type=YagiMatchType.BETA_HAIRPIN,
            match_length_m=0.3,
            match_spacing_m=0.12,
        ),
        count=2,
        spacing_m=10.6,
    )
    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0].with_parameters(stack),
        None,
    )

    assert "Feed match" in sheet
    assert "beta / hairpin" in sheet
    assert "Hairpin length" in sheet
    assert "0.3000 m" in sheet
    assert "Hairpin spacing" in sheet
    assert "0.1200 m" in sheet


def test_stacked_yagi_wilkinson_construction_sheet_lists_the_divider(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.matching_network import design_l_network
    from antennadesk.domain.antennas.stacked_yagi import (
        StackedYagiFeed,
        StackedYagiFeedMode,
        StackedYagiParameters,
    )
    from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters

    matching = design_l_network(100.0 + 0.0j, 14_100_000.0, source_impedance_ohm=50.0)
    assert matching is not None
    stack = StackedYagiParameters(
        yagi=YagiParameters(
            frequency_hz=14_100_000.0,
            elements=(
                YagiElement(position_m=0.0, length_m=10.2, radius_m=0.001),
                YagiElement(position_m=2.1, length_m=9.8, radius_m=0.001),
            ),
            height_m=10.0,
        ),
        count=2,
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
            level_matching_networks=(matching, matching),
            level_transformer_ratios=(4.0, 1.0),
            branch_impedance_tolerance_pct=5.0,
            isolation_resistor_tolerance_pct=5.0,
            branch_loss_db_per_100m=10.0,
            isolation_resistor_inductance_h=120e-9,
            isolation_resistor_capacitance_f=2e-12,
        ),
    )
    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0].with_parameters(stack),
        None,
    )

    assert "Wilkinson N-port divider" in sheet
    assert "Divider design frequency" in sheet
    assert "14.1000 MHz" in sheet
    assert "Branch impedance" in sheet
    assert f"{stack.branch_impedance_ohm:.1f} Ω" in sheet
    assert "Isolation resistors" in sheet
    assert "quarter-wave" in sheet
    assert "pattern is reconstructed" in sheet
    assert "Level 1 matching" in sheet
    assert "Level 2 matching" in sheet
    assert "L network" in sheet
    assert "Level 1 transformer" in sheet
    assert "4:1" in sheet
    assert "Level 2 transformer" not in sheet
    assert "Branch matched loss" in sheet
    assert "10.00 dB/100 m" in sheet
    assert "Isolation resistor inductance" in sheet
    assert "120.0 nH" in sheet
    assert "Isolation resistor capacitance" in sheet
    assert "2.00 pF" in sheet
    assert "Branch impedance tolerance" in sheet
    assert "Isolation resistor tolerance" in sheet
    assert "Tolerance corners" in sheet
    assert "Worst input return loss" in sheet


def test_stacked_yagi_folded_construction_sheet_reports_geometry_only(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.stacked_yagi import StackedYagiParameters
    from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters

    stack = StackedYagiParameters(
        yagi=YagiParameters(
            frequency_hz=14_100_000.0,
            elements=(
                YagiElement(position_m=0.0, length_m=10.2, radius_m=0.001),
                YagiElement(position_m=2.1, length_m=9.8, radius_m=0.001),
            ),
            height_m=10.0,
            driven_index=1,
            driven_folded=True,
            driven_fold_spacing_m=0.1,
            transformer_ratio=1.0,
        ),
        count=2,
        spacing_m=10.6,
    )
    sheet = render_construction_sheet(
        sample_project,
        sample_project.designs[0].with_parameters(stack),
        None,
    )

    assert "Folded driven element" in sheet
    assert "Fold spacing" in sheet
    assert "0.1000 m" in sheet
    assert "No transformer is built into the geometry" in sheet


def test_folded_vertical_construction_sheet_reports_base_height(
    sample_project: Project,
) -> None:
    from antennadesk.domain.antennas.dipole import DipoleOrientation
    from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters

    design = sample_project.designs[0]
    parameters = FoldedDipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=0.25,
        spacing_m=0.2,
        azimuth_deg=30.0,
        orientation=DipoleOrientation.VERTICAL,
    )
    folded = design.with_parameters(parameters)
    sheet = render_construction_sheet(sample_project, folded, None)

    assert "Orientation" in sheet
    assert "vertical" in sheet
    assert "Base height" in sheet
    assert "0.2500 m" in sheet
    assert "Top height" in sheet
    assert "0.4500 m" in sheet
    assert "vertical plane" in sheet
    assert "upper conductor" in sheet
    assert "30.0°" in sheet
