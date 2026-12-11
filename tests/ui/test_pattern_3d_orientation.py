# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""UX46 orientation indicators in the 3D pattern view."""

from __future__ import annotations

from pathlib import Path

import pytest
from PySide6.QtCore import QRectF
from pytestqt.qtbot import QtBot

from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.pattern_overlay import OverlayMode
from antennadesk.ui.pattern_scale import PatternRadialScale, PatternScale
from antennadesk.ui.widgets.radiation_pattern_3d_view import (
    RadiationPattern3DView,
    back_gain_db,
    pattern_radius_fraction,
)

POINTS = (
    (0.0, 0.0, 12.3),
    (45.0, 0.0, 6.0),
    (45.0, 90.0, 3.0),
    (90.0, 0.0, 1.0),
    (90.0, 180.0, 0.5),
)


def test_pattern_3d_accepts_orientation_and_back_ray_metadata(qtbot: QtBot) -> None:
    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_points(
        POINTS,
        antenna_azimuth=90.0,
        forward_azimuth=90.0,
        front_to_back_db=12.34,
    )

    assert view._antenna_azimuth == pytest.approx(90.0)
    assert view._forward_azimuth == pytest.approx(90.0)
    assert view._front_to_back_db == pytest.approx(12.34)
    assert view._shows_back_ray() is True
    assert view._back_label() == "Back (same elevation) · F/B 12.3 dB"
    assert view._antenna_label() == "Antenna φ=90°"
    assert "φ=90°" in view._max_gain_label_with_azimuth((75.0, 90.0, 12.34))


def test_back_gain_uses_the_f_b_and_handles_missing_or_anomalous_values() -> None:
    assert back_gain_db(10.0, 6.0) == pytest.approx(4.0)
    assert back_gain_db(10.0, 0.0) == pytest.approx(10.0)
    assert back_gain_db(10.0, None) is None
    assert back_gain_db(10.0, float("nan")) is None
    assert back_gain_db(10.0, -3.0) == pytest.approx(10.0)
    rear = back_gain_db(10.0, 6.0)
    assert rear is not None
    assert pattern_radius_fraction(rear, -30.0, 10.0) == pytest.approx(34.0 / 40.0)
    assert pattern_radius_fraction(10.0, -30.0, 10.0) == pytest.approx(1.0)


def test_pattern_3d_hides_the_back_ray_without_a_finite_f_b(qtbot: QtBot) -> None:
    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_points(POINTS, forward_azimuth=0.0, front_to_back_db=None)
    assert view._shows_back_ray() is False
    assert view._back_gain(10.0) is None

    view.set_points(POINTS, forward_azimuth=0.0, front_to_back_db=float("inf"))
    assert view._shows_back_ray() is False

    view.set_points(POINTS, forward_azimuth=0.0, front_to_back_db=6.0)
    assert view._shows_back_ray() is True
    assert view._back_gain(10.0) == pytest.approx(4.0)


def test_pattern_3d_vertical_antenna_uses_a_dot_not_a_front_axis(qtbot: QtBot) -> None:
    view = RadiationPattern3DView(Translator(Language.SPANISH))
    qtbot.addWidget(view)

    view.set_points(
        POINTS,
        antenna_azimuth=0.0,
        antenna_vertical=True,
        front_to_back_db=None,
    )

    assert view._antenna_label() == "Antena"
    assert view._back_label() == "Atrás (misma elevación)"
    assert view._shows_back_ray() is False
    assert view.accessibleDescription()


def test_pattern_3d_orientation_labels_survive_compact_sizes(qtbot: QtBot) -> None:
    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.resize(300, 220)
    view.set_points(
        POINTS,
        antenna_azimuth=0.0,
        forward_azimuth=0.0,
        front_to_back_db=8.0,
    )

    view.show()
    qtbot.wait(10)

    assert view.grab().isNull() is False


def test_results_view_passes_forward_axis_and_front_to_back(
    qtbot: QtBot,
    tmp_path: Path,
) -> None:
    from datetime import UTC, datetime

    from antennadesk.application.use_cases.create_dipole_project import (
        CreateDipoleProject,
        CreateDipoleProjectCommand,
    )
    from antennadesk.domain.antennas.yagi import YagiElement, YagiParameters
    from antennadesk.domain.simulation.frequency import FrequencyPlan
    from antennadesk.domain.simulation.result import (
        FarFieldPoint,
        FrequencyResult,
        SimulationResult,
        SimulationStatus,
    )
    from antennadesk.domain.simulation.solver import SolverMetadata
    from antennadesk.domain.simulation.spec import SimulationSpec
    from antennadesk.ui.widgets.results_view import ResultsView

    parameters = YagiParameters(
        frequency_hz=14_100_000.0,
        elements=(
            YagiElement(position_m=0.0, length_m=10.2, radius_m=0.001),
            YagiElement(position_m=2.1, length_m=9.8, radius_m=0.001),
        ),
        height_m=10.0,
        azimuth_deg=90.0,
    )
    design = CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="Orientation",
            variant_name="Yagi",
            parameters=parameters,
        )
    )
    spec = SimulationSpec(frequency_plan=FrequencyPlan.single(parameters.frequency_hz))
    frequency = FrequencyResult(
        frequency_hz=parameters.frequency_hz,
        feed_tag=1,
        feed_segment=1,
        impedance_ohm=complex(50.0, 0.0),
        swr=1.0,
        input_power_w=0.001,
        far_field=(
            FarFieldPoint(45.0, 0.0, None, None, 10.0, 0.0, 0.0, None, None, None, None, None),
            FarFieldPoint(45.0, 180.0, None, None, 0.0, 0.0, 0.0, None, None, None, None, None),
        ),
    )
    result = SimulationResult(
        status=SimulationStatus.COMPLETED,
        spec=spec,
        model_fingerprint="a" * 64,
        solver=SolverMetadata(name="fake", version="1.0"),
        frequencies=(frequency,),
        duration_s=0.1,
        started_at=datetime(2026, 11, 26, tzinfo=UTC),
        finished_at=datetime(2026, 11, 26, tzinfo=UTC),
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_result(result)
    view.set_design(design.designs[0])

    assert view._pattern_3d._antenna_azimuth == pytest.approx(90.0)
    assert view._pattern_3d._forward_azimuth == pytest.approx(90.0)
    assert view._pattern_3d._front_to_back_db == pytest.approx(10.0)
    assert view._pattern_3d._footprint_segments
    assert view._pattern_3d._feed_point is not None
    assert view._pattern_overlay_show.isChecked() is False
    view._pattern_overlay_show.setChecked(True)
    assert view._pattern_3d._overlay_visible is True
    view._pattern_overlay_mode.setCurrentIndex(
        view._pattern_overlay_mode.findData(OverlayMode.OUTLINE.value)
    )
    assert view._pattern_3d._overlay_mode is OverlayMode.OUTLINE
    image_path = tmp_path / "pattern-overlay.png"
    view.save_pattern_image(image_path)
    assert image_path.read_bytes().startswith(b"\x89PNG")


def test_results_view_centers_a_quad_overlay_on_the_symmetry_plane(
    qtbot: QtBot,
) -> None:
    from antennadesk.application.use_cases.create_dipole_project import (
        CreateDipoleProject,
        CreateDipoleProjectCommand,
    )
    from antennadesk.domain.antennas.quad_beam import quad_beam_parameters
    from antennadesk.ui.widgets.results_view import ResultsView

    parameters = quad_beam_parameters(frequency_hz=14_100_000.0, azimuth_deg=0.0)
    design = CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="Quad overlay",
            variant_name="Quad",
            parameters=parameters,
        )
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_design(design.designs[0])

    overlay = view._pattern_3d._overlay
    assert overlay is not None
    assert overlay.center is not None
    assert overlay.center[1] == pytest.approx(0.0)
    assert overlay.feed[1] < overlay.center[1]
    assert "Schematic" in view._pattern_3d._overlay_note()


def test_pattern_3d_fixed_scale_clips_the_back_ray_and_legend(
    qtbot: QtBot,
) -> None:
    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    points = (
        (45.0, 0.0, 10.0),
        (45.0, 90.0, 0.0),
        (90.0, 0.0, -5.0),
        (90.0, 180.0, -10.0),
    )
    view.set_points(
        points,
        forward_azimuth=0.0,
        front_to_back_db=42.0,
    )
    view.set_scale(PatternRadialScale.FIXED_DB, 30.0)

    scale = view._current_scale()
    assert scale is not None
    assert scale.is_fixed is True
    assert scale.fraction(-10.8) == pytest.approx(PatternScale.fixed(10.0, 30.0).fraction(-10.8))
    assert view._scale_caption() == "30 dB relative to max · peak 10.0 dBi"
    assert view._back_label() == "Back (same elevation) · F/B 42.0 dB · ≤ -30 dB"

    view.resize(720, 480)
    view.show()
    qtbot.wait(10)
    assert view.grab().isNull() is False


def test_pattern_3d_auto_scale_keeps_the_current_radius_mapping(qtbot: QtBot) -> None:
    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_points(POINTS)

    scale = view._current_scale()
    assert scale is not None
    assert scale.fraction(1.0) == pytest.approx(pattern_radius_fraction(1.0, 0.5, 12.3))
    assert view._scale_caption() == "Auto · 0.5 to 12.3 dBi"
    assert view._back_label() == "Back (same elevation)"
    with pytest.raises(ValueError, match="floor"):
        view.set_scale(PatternRadialScale.FIXED_DB, 0.0)


def test_pattern_3d_flat_auto_scale_stays_at_the_midpoint(qtbot: QtBot) -> None:
    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.resize(640, 420)
    view.set_points(
        (
            (0.0, 0.0, 3.0),
            (45.0, 0.0, 3.0),
            (90.0, 0.0, 3.0),
            (90.0, 90.0, 3.0),
            (180.0, 0.0, 3.0),
        )
    )

    scale = view._current_scale()
    assert scale is not None
    assert scale.uniform is True
    assert scale.fraction(3.0) == pytest.approx(0.5)
    assert view._scale_caption() == "Auto · flat 3.0 dBi"
    assert view.grab().isNull() is False


def test_pattern_3d_draws_a_plan_inset_with_footprint_and_feed(qtbot: QtBot) -> None:
    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.resize(720, 480)
    view.set_points(
        POINTS,
        antenna_azimuth=90.0,
        forward_azimuth=90.0,
        front_to_back_db=6.0,
        footprint_segments=((0.0, -5.0, 0.0, 5.0), (2.1, -4.9, 2.1, 4.9)),
        feed_point=(2.1, 0.0),
    )

    assert view._feed_point == (2.1, 0.0)
    assert view._minimap_rect(QRectF(0.0, 0.0, 632.0, 402.0)) is not None
    view.show()
    qtbot.wait(10)
    assert view.grab().isNull() is False


def test_pattern_3d_hides_the_plan_inset_at_compact_sizes(qtbot: QtBot) -> None:
    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    assert view._minimap_rect(QRectF(0.0, 0.0, 320.0, 220.0)) is None


def test_folded_vertical_design_uses_the_azimuth_pattern_marker(qtbot: QtBot) -> None:
    from datetime import UTC, datetime

    from antennadesk.application.use_cases.create_dipole_project import (
        CreateDipoleProject,
        CreateDipoleProjectCommand,
    )
    from antennadesk.domain.antennas.dipole import DipoleOrientation
    from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters
    from antennadesk.domain.simulation.frequency import FrequencyPlan
    from antennadesk.domain.simulation.result import (
        FarFieldPoint,
        FrequencyResult,
        SimulationResult,
        SimulationStatus,
    )
    from antennadesk.domain.simulation.solver import SolverMetadata
    from antennadesk.domain.simulation.spec import SimulationSpec
    from antennadesk.ui.widgets.results_view import ResultsView

    parameters = FoldedDipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=0.25,
        spacing_m=0.2,
        azimuth_deg=75.0,
        orientation=DipoleOrientation.VERTICAL,
    )
    design = CreateDipoleProject().execute(
        CreateDipoleProjectCommand(
            project_name="Folded vertical",
            variant_name="Folded vertical",
            parameters=parameters,
        )
    )
    spec = SimulationSpec(frequency_plan=FrequencyPlan.single(parameters.frequency_hz))
    frequency = FrequencyResult(
        frequency_hz=parameters.frequency_hz,
        feed_tag=1,
        feed_segment=1,
        impedance_ohm=complex(50.0, 0.0),
        swr=1.0,
        input_power_w=0.001,
        far_field=(
            FarFieldPoint(45.0, 75.0, None, None, 10.0, 0.0, 0.0, None, None, None, None, None),
        ),
    )
    result = SimulationResult(
        status=SimulationStatus.COMPLETED,
        spec=spec,
        model_fingerprint="a" * 64,
        solver=SolverMetadata(name="fake", version="1.0"),
        frequencies=(frequency,),
        duration_s=0.1,
        started_at=datetime(2026, 12, 11, tzinfo=UTC),
        finished_at=datetime(2026, 12, 11, tzinfo=UTC),
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_result(result)
    view.set_design(design.designs[0])

    assert view._pattern_3d._antenna_azimuth == pytest.approx(75.0)
    assert view._pattern_3d._antenna_vertical is False
