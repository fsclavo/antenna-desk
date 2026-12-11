# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import itertools
import math
from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path

import pyqtgraph as pg
import pytest
from PySide6.QtWidgets import QDialog
from pytestqt.qtbot import QtBot

import antennadesk.ui.widgets.results_smith_tab as results_smith_tab_module
from antennadesk.domain.antennas.matching_network import PiNetwork
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.result import (
    CurrentSample,
    FarFieldPoint,
    FrequencyResult,
    SimulationResult,
    SimulationStatus,
    SourceResult,
)
from antennadesk.domain.simulation.solver import SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.widgets.results_view import (
    DEFAULT_MARKER_LIMIT,
    ResultsView,
    marker_indices,
)


def _make_result() -> SimulationResult:
    spec = SimulationSpec(frequency_plan=FrequencyPlan.sweep(7_000_000.0, 7_200_000.0, 3))
    currents = (
        CurrentSample(1, 1, -1.0, 0.0, 8.0, 1.0, complex(0.1, 0.0), 0.1, 0.0),
        CurrentSample(2, 1, 0.0, 0.0, 8.0, 1.0, complex(0.2, 0.0), 0.2, 0.0),
        CurrentSample(3, 1, 1.0, 0.0, 8.0, 1.0, complex(0.1, 0.0), 0.1, 0.0),
    )
    frequencies = (
        FrequencyResult(7_000_000.0, 1, 2, complex(70.0, -10.0), 2.5, 0.001, currents=currents),
        FrequencyResult(7_100_000.0, 1, 2, complex(75.0, 0.0), 1.5, 0.001, currents=currents),
        FrequencyResult(7_200_000.0, 1, 2, complex(80.0, 10.0), 2.0, 0.001, currents=currents),
    )
    return SimulationResult(
        status=SimulationStatus.COMPLETED,
        spec=spec,
        model_fingerprint="a" * 64,
        solver=SolverMetadata(name="nec2c", version="1.3.3"),
        frequencies=frequencies,
        duration_s=0.1,
        started_at=datetime(2026, 10, 29, tzinfo=UTC),
        finished_at=datetime(2026, 10, 29, tzinfo=UTC),
    )


def test_marker_indices_bound_the_symbol_layer_without_losing_endpoints() -> None:
    assert marker_indices(3) == (0, 1, 2)
    assert marker_indices(0) == ()
    assert marker_indices(100, limit=0) == ()

    indices = marker_indices(100)

    assert len(indices) <= DEFAULT_MARKER_LIMIT
    assert indices[0] == 0
    assert indices[-1] == 99
    assert len(set(indices)) == len(indices)


def _dense_result(count: int = 100) -> SimulationResult:
    base = _make_result()
    plan = FrequencyPlan.sweep(7_000_000.0, 7_200_000.0, count)
    points = tuple(
        replace(
            base.frequencies[0],
            frequency_hz=plan.frequencies_hz[index],
            impedance_ohm=complex(70.0 + index * 0.1, -10.0 + index * 0.2),
            swr=1.0 + index * 0.01,
        )
        for index in range(count)
    )
    return replace(base, spec=SimulationSpec(frequency_plan=plan), frequencies=points)


def test_impedance_charts_keep_all_points_and_bound_the_marker_layer(
    qtbot: QtBot,
) -> None:
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_result(_dense_result())

    assert view._table.rowCount() == 100
    lines = [
        item
        for item in view._impedance_plot.listDataItems()
        if getattr(item, "xData", None) is not None and len(item.xData) == 100
    ]
    assert len(lines) == 2
    assert len(view._impedance_cursor._series[0].x_values) == 100
    assert len(view._impedance_markers) == 2
    assert all(len(marker.data) <= DEFAULT_MARKER_LIMIT for marker in view._impedance_markers)
    assert len(view._swr_markers) == 1
    assert len(view._swr_markers[0].data) <= DEFAULT_MARKER_LIMIT

    view._impedance_cursor.show_at_x(7.1)
    assert "MHz" in view._impedance_cursor._label.text()


def test_results_view_shows_decision_metrics_and_band_edges(qtbot: QtBot) -> None:
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_result(_make_result())

    labels = [
        view._decision_table.item(row, 0).text() for row in range(view._decision_table.rowCount())
    ]
    assert "2:1 bandwidth" in labels
    assert "HPBW azimuth" in labels
    assert "Axial ratio" in labels
    assert view._decision_table.rowCount() >= 10
    assert any(
        isinstance(item, pg.InfiniteLine) and "band edge" in item.toolTip()
        for item in view._swr_plot.plotItem.items
    )


def test_results_view_shows_currents_and_resonance(qtbot: QtBot) -> None:
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_result(_make_result())

    assert view._tabs.count() == 8
    assert view._table.rowCount() == 3
    assert view._currents_frequency.count() == 3
    assert len(view._currents_plot.listDataItems()) >= 1
    assert "Resonance" in view._resonance_label.text()
    assert len(view._impedance_cursor._series) == 2
    view._impedance_cursor.show_at_x(7.1)
    assert "75.000" in view._impedance_cursor._label.text()
    assert "SWR 1.500" in view._impedance_cursor._label.text()
    view._swr_cursor.show_at_x(7.1)
    assert "SWR 1.500" in view._swr_cursor._label.text()
    view._currents_cursor.show_at_x(2.0)
    assert "segment 2" in view._currents_cursor._label.text()
    assert "200.0 mA" in view._currents_cursor._label.text()
    assert "(x0.001)" not in view._currents_cursor._label.text()


def test_results_view_shows_per_source_results(qtbot: QtBot) -> None:
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    result = _make_result()
    sources = (
        SourceResult(
            wire_id="first",
            offset_m=0.0,
            tag=1,
            segment=2,
            amplitude=1.0,
            phase_deg=0.0,
            voltage_v=complex(1.0, 0.0),
            current_a=complex(0.01, -0.02),
            impedance_ohm=complex(70.0, -10.0),
            power_w=0.001,
        ),
        SourceResult(
            wire_id="second",
            offset_m=0.0,
            tag=2,
            segment=4,
            amplitude=0.5,
            phase_deg=90.0,
            voltage_v=complex(0.0, 0.5),
            current_a=complex(0.005, 0.001),
            impedance_ohm=complex(40.0, 20.0),
            power_w=-0.0002,
        ),
    )
    frequencies = tuple(
        replace(frequency, source_results=sources) for frequency in result.frequencies
    )
    view.set_result(replace(result, frequencies=frequencies))

    index = view._tabs.indexOf(view._sources_tab)
    assert index >= 0
    assert view._tabs.isTabVisible(index) is True
    assert view._sources_table.rowCount() == 6
    assert view._sources_table.item(0, 1).text() == "S1"
    assert view._sources_table.item(1, 1).text() == "S2"
    assert view._sources_table.item(1, 7).text() == "-0.000200"


def test_results_view_reports_negative_resistance_instead_of_an_empty_pattern(
    qtbot: QtBot,
) -> None:
    result = _make_result()
    frequencies = tuple(
        replace(frequency, impedance_ohm=complex(-10.0, 20.0)) for frequency in result.frequencies
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_result(replace(result, frequencies=frequencies))

    expected = Translator(Language.ENGLISH).t("pattern.negative_resistance")
    assert view._azimuth_plot.plotItem.titleLabel.text == expected
    assert view._elevation_plot.plotItem.titleLabel.text == expected


def test_results_view_localizes_known_diagnostics(qtbot: QtBot) -> None:
    from dataclasses import replace

    from antennadesk.domain.common.validation import Diagnostic, Severity

    result = replace(
        _make_result(),
        diagnostics=(
            Diagnostic(
                code="solver.timeout",
                severity=Severity.ERROR,
                message="nec2c timed out after 30 s",
            ),
        ),
    )
    view = ResultsView(Translator(Language.SPANISH))
    qtbot.addWidget(view)

    view.set_result(result)

    message_item = view._diagnostics.item(0, 2)
    assert message_item.text() == "El solver agotó el tiempo de espera."
    assert message_item.toolTip() == "nec2c timed out after 30 s"


def test_results_view_builds_a_polar_lobe_plot(qtbot: QtBot, tmp_path: Path) -> None:
    from dataclasses import replace

    from antennadesk.domain.simulation.result import FarFieldPoint

    points = tuple(
        FarFieldPoint(
            theta_deg=float(theta),
            phi_deg=phi,
            gain_vertical_db=gain,
            gain_horizontal_db=None,
            gain_total_db=gain,
            axial_ratio=None,
            tilt_deg=None,
            polarization="LINEAR",
            e_theta_magnitude_v_per_m=None,
            e_theta_phase_deg=None,
            e_phi_magnitude_v_per_m=None,
            e_phi_phase_deg=None,
        )
        for phi in (0.0, 90.0)
        for theta, gain in ((0.0, 2.0), (45.0, 1.0), (90.0, -2.0), (180.0, -8.0))
    )
    result = replace(
        _make_result(),
        frequencies=(
            replace(
                _make_result().frequencies[0],
                far_field=points,
            ),
        ),
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_result(result)
    view._pattern_frequency.setCurrentIndex(0)

    assert view._azimuth_cut.currentData() == pytest.approx(0.0)
    assert len(view._azimuth_polar._points) == 2
    assert view._azimuth_polar._mirror is False
    assert view._azimuth_polar.grab().isNull() is False

    assert view._elevation_cut.currentData() == pytest.approx(0.0)
    assert len(view._elevation_polar._points) == 4
    assert view._elevation_polar._mirror is True
    assert len(view._elevation_cursor._series) == 1
    view._elevation_cursor.show_at_x(45.0)
    assert "θ=45" in view._elevation_cursor._label.text()
    assert len(view._pattern_3d._points) == 8

    view._azimuth_cut.setCurrentIndex(view._azimuth_cut.findData(90.0))
    assert view._elevation_cut.currentData() == pytest.approx(0.0)
    assert len(view._azimuth_polar._points) == 2
    view._elevation_cut.setCurrentIndex(view._elevation_cut.findData(90.0))
    assert view._azimuth_cut.currentData() == pytest.approx(90.0)
    assert len(view._elevation_polar._points) == 4
    view._pattern_view_tabs.setCurrentIndex(1)
    assert view._pattern_3d.grab().isNull() is False

    image_path = tmp_path / "pattern.png"
    view._pattern_view_tabs.setCurrentIndex(0)
    view.save_pattern_image(image_path)
    assert image_path.read_bytes().startswith(b"\x89PNG")


def test_results_view_lists_only_pattern_snapshot_frequencies(qtbot: QtBot) -> None:
    from dataclasses import replace

    from antennadesk.domain.simulation.result import FarFieldPoint

    point = FarFieldPoint(
        theta_deg=0.0,
        phi_deg=0.0,
        gain_vertical_db=2.0,
        gain_horizontal_db=None,
        gain_total_db=2.0,
        axial_ratio=None,
        tilt_deg=None,
        polarization="LINEAR",
        e_theta_magnitude_v_per_m=None,
        e_theta_phase_deg=None,
        e_phi_magnitude_v_per_m=None,
        e_phi_phase_deg=None,
    )
    base = _make_result()
    result = replace(
        base,
        frequencies=(
            base.frequencies[0],
            replace(base.frequencies[1], far_field=(point,)),
            base.frequencies[2],
        ),
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_result(result)

    assert view._currents_frequency.count() == 3
    assert view._pattern_frequency.count() == 1
    assert view._pattern_frequency.itemText(0) == "7.1 MHz (40m)"
    assert view._selected_pattern_frequency() is result.frequencies[1]
    assert len(view._azimuth_polar._points) == 1


def test_gain_color_maps_green_yellow_and_red() -> None:
    from antennadesk.ui.widgets.radiation_pattern_3d_view import gain_color

    low = gain_color(0.0)
    middle = gain_color(0.5)
    high = gain_color(1.0)

    assert low.green() > low.red()
    assert middle.red() > 200
    assert middle.green() > 150
    assert high.red() > high.green()
    assert gain_color(-1.0).getRgb()[:3] == gain_color(0.0).getRgb()[:3]
    assert gain_color(2.0).getRgb()[:3] == gain_color(1.0).getRgb()[:3]


def test_takeoff_angle_is_measured_from_the_ground_plane() -> None:
    from antennadesk.ui.widgets.radiation_pattern_3d_view import takeoff_angle_deg

    assert takeoff_angle_deg(0.0) == 90.0
    assert takeoff_angle_deg(30.0) == 60.0
    assert takeoff_angle_deg(90.0) == 0.0
    assert takeoff_angle_deg(150.0) == -60.0


def test_pattern_3d_max_label_shows_gain_and_takeoff_angle(qtbot: QtBot) -> None:
    from antennadesk.ui.widgets.radiation_pattern_3d_view import RadiationPattern3DView

    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_points(((75.0, 0.0, 12.34),), ground=True)
    assert view._max_gain_label((75.0, 0.0, 12.34)) == "Power gain 12.34 dBi · 15.0° above ground"

    view.set_points(((75.0, 0.0, 12.34),), ground=False)
    assert view._max_gain_label((75.0, 0.0, 12.34)) == "Power gain 12.34 dBi · 15.0° elevation"

    spanish = RadiationPattern3DView(Translator(Language.SPANISH))
    qtbot.addWidget(spanish)
    spanish.set_points(((75.0, 0.0, 12.34),), ground=True)
    assert (
        spanish._max_gain_label((75.0, 0.0, 12.34))
        == "Ganancia de potencia 12.34 dBi · 15.0° sobre el suelo"
    )


def test_pattern_3d_can_draw_a_ground_plane(qtbot: QtBot) -> None:
    from antennadesk.ui.widgets.radiation_pattern_3d_view import RadiationPattern3DView

    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    points = tuple(
        (float(theta), float(phi), 2.0 - theta / 90.0)
        for theta in range(0, 91, 10)
        for phi in range(0, 361, 30)
    )

    view.set_points(points, ground=True)

    assert view._ground is True
    assert view.grab().isNull() is False


def test_pattern_3d_supports_rotation_zoom_and_reset(qtbot: QtBot) -> None:
    from PySide6.QtCore import QPoint, Qt

    from antennadesk.ui.widgets.radiation_pattern_3d_view import RadiationPattern3DView

    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.show()
    view.set_points(((0.0, 0.0, 1.0), (90.0, 0.0, 0.0), (90.0, 180.0, 0.0), (45.0, 90.0, 0.5)))

    initial_yaw = view._yaw_deg
    initial_pitch = view._pitch_deg
    qtbot.mousePress(view, Qt.MouseButton.LeftButton, pos=QPoint(20, 20))
    qtbot.mouseMove(view, QPoint(60, 40))
    qtbot.mouseRelease(view, Qt.MouseButton.LeftButton, pos=QPoint(60, 40))
    assert view._yaw_deg != initial_yaw
    assert view._pitch_deg != initial_pitch

    class Wheel:
        def angleDelta(self) -> QPoint:
            return QPoint(0, 120)

        def accept(self) -> None:
            pass

    old_zoom = view._zoom
    view.wheelEvent(Wheel())  # type: ignore[arg-type]
    assert view._zoom > old_zoom

    view.reset_view()
    assert view._yaw_deg == 38.0
    assert view._pitch_deg == 26.0
    assert view._zoom == 1.0


def test_pattern_3d_uses_a_coarser_mesh_during_interaction(qtbot: QtBot) -> None:
    from antennadesk.ui.widgets.radiation_pattern_3d_view import RadiationPattern3DView

    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.resize(800, 560)
    points = tuple(
        (
            float(theta),
            float(phi),
            5.0 + 3.0 * math.sin(math.radians(theta)),
        )
        for theta in range(91)
        for phi in range(0, 361, 2)
    )

    view.set_points(points, ground=True)

    assert view._full_mesh is not None
    assert view._interactive_mesh is not None
    assert len(view._interactive_mesh.vertices) < len(view._full_mesh.vertices)
    assert len(view._interactive_mesh.segments) > 0
    assert view._interacting is False

    view._begin_interaction()
    assert view._interacting is True
    assert view.grab().isNull() is False
    view._end_interaction()
    assert view._interacting is False


def test_pattern_3d_reduces_the_full_mesh_resolution_by_40_percent(qtbot: QtBot) -> None:
    from antennadesk.ui.widgets.radiation_pattern_3d_view import RadiationPattern3DView

    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    points = tuple(
        (
            float(theta),
            float(phi),
            5.0 + 3.0 * math.sin(math.radians(theta)),
        )
        for theta in range(91)
        for phi in range(0, 361, 2)
    )

    view.set_points(points, ground=True)

    assert view._full_mesh is not None
    assert view._interactive_mesh is not None
    original_vertices = 91 * 181
    ratio = len(view._full_mesh.vertices) / original_vertices
    assert 0.45 < ratio < 0.60
    assert len(view._full_mesh.vertices) > len(view._interactive_mesh.vertices)
    assert view._full_mesh.raw_max_gain == pytest.approx(8.0)
    theta_values = sorted({vertex.theta_deg for vertex in view._full_mesh.vertices})
    phi_values = sorted({vertex.phi_deg for vertex in view._full_mesh.vertices})
    theta_steps = [second - first for first, second in itertools.pairwise(theta_values)]
    phi_steps = [second - first for first, second in itertools.pairwise(phi_values)]
    assert max(theta_steps) - min(theta_steps) < 1e-6
    assert max(phi_steps) - min(phi_steps) < 1e-6


def test_pattern_3d_clips_below_ground_points(qtbot: QtBot) -> None:
    from antennadesk.ui.widgets.radiation_pattern_3d_view import RadiationPattern3DView

    view = RadiationPattern3DView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_points(
        ((0.0, 0.0, 2.0), (90.0, 0.0, 0.0), (180.0, 0.0, -5.0)),
        ground=True,
    )

    assert len(view._points) == 2
    assert all(theta <= 90.0 for theta, _phi, _gain in view._points)


def test_impedance_and_swr_charts_are_side_by_side(qtbot: QtBot) -> None:
    from PySide6.QtCore import Qt

    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    assert view._impedance_charts_splitter.orientation() == Qt.Orientation.Horizontal
    assert view._impedance_charts_splitter.count() == 2


def test_results_view_compares_measured_and_simulated_impedance(qtbot: QtBot) -> None:
    from uuid import UUID

    from antennadesk.domain.measurement import Measurement, MeasurementPoint

    measurement = Measurement(
        id=UUID("00000000-0000-0000-0000-000000000003"),
        name="Field sweep",
        created_at=datetime(2026, 10, 30, tzinfo=UTC),
        reference_impedance_ohm=50.0,
        points=(
            MeasurementPoint(7_000_000.0, complex(70.0, -10.0)),
            MeasurementPoint(7_100_000.0, complex(75.0, 0.0)),
            MeasurementPoint(7_200_000.0, complex(80.0, 10.0)),
        ),
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_measurements((measurement,))
    view.set_result(_make_result())

    assert view._measurement_metric.count() == 4
    assert view._measurement_table.columnCount() == 8
    assert (
        len(
            [
                item
                for item in view._measurement_plot.listDataItems()
                if isinstance(item, pg.PlotDataItem)
            ]
        )
        == 2
    )
    assert "Compared 3 points" in view._measurement_comparison.text()
    assert "mean" in view._measurement_comparison.text()
    assert "Measured resonance" in view._measurement_resonance.text()
    assert "Simulated resonance" in view._measurement_resonance.text()
    assert "Resonance difference" in view._measurement_resonance.text()
    view._measurement_cursor.show_at_x(7.1)
    assert "7.100000 MHz" in view._measurement_cursor._label.text()
    assert "Measured" in view._measurement_cursor._label.text()
    assert "Simulated" in view._measurement_cursor._label.text()

    view._measurement_metric.setCurrentIndex(1)

    assert view._measurement_plot.getAxis("left").labelText == "R (Ω)"
    assert (
        len(
            [
                item
                for item in view._measurement_plot.listDataItems()
                if isinstance(item, pg.PlotDataItem)
            ]
        )
        == 2
    )


def test_results_view_shows_the_measurement_uncertainty_card(qtbot: QtBot) -> None:
    from datetime import UTC, datetime
    from uuid import UUID, uuid4

    from antennadesk.domain.measurement import (
        Measurement,
        MeasurementPoint,
        MeasurementSession,
    )

    session = MeasurementSession(
        id=uuid4(),
        name="Before tuning",
        created_at=datetime(2026, 11, 12, 15, 0, tzinfo=UTC),
        conditions="Dry ground, 8 m",
    )
    measurement = Measurement(
        id=UUID("00000000-0000-0000-0000-000000000071"),
        name="Field sweep",
        created_at=datetime(2026, 11, 12, 15, 0, tzinfo=UTC),
        reference_impedance_ohm=50.0,
        points=(
            MeasurementPoint(7_000_000.0, complex(50.0, -10.0)),
            MeasurementPoint(7_100_000.0, complex(50.0, 10.0)),
        ),
        calibration="SOL",
        reference_plane="antenna terminals",
        feed_line="10 m RG-58",
        session_id=session.id,
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_measurements((measurement,), {session.id: session.name}, (session,))
    view.set_result(_make_result())

    assert view._uncertainty_group.isHidden() is False
    assert "Documented" in view._uncertainty_level.text()
    assert "Calibration: SOL" in view._uncertainty_factors.text()
    assert "Conditions: Before tuning: Dry ground, 8 m" in view._uncertainty_factors.text()
    assert "Simulated comparison: 2/2" in view._uncertainty_factors.text()
    assert "No missing documentation" in view._uncertainty_warnings.text()
    assert "not a calibrated uncertainty budget" in view._uncertainty_disclaimer.text()


def test_results_view_warns_about_missing_measurement_documentation(
    qtbot: QtBot,
) -> None:
    from datetime import UTC, datetime
    from uuid import UUID

    from antennadesk.domain.measurement import Measurement, MeasurementPoint

    measurement = Measurement(
        id=UUID("00000000-0000-0000-0000-000000000072"),
        name="Field sweep",
        created_at=datetime(2026, 11, 12, 15, 0, tzinfo=UTC),
        reference_impedance_ohm=50.0,
        points=(MeasurementPoint(7_100_000.0, complex(50.0, 0.0)),),
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_measurements((measurement,))

    assert "Limited documentation" in view._uncertainty_level.text()
    assert "Calibration: not specified" in view._uncertainty_factors.text()
    assert "Calibration is not specified" in view._uncertainty_warnings.text()
    assert "Simulated comparison: no simulation result" in view._uncertainty_factors.text()


def test_results_view_uncertainty_card_retranslates(qtbot: QtBot) -> None:
    from datetime import UTC, datetime
    from uuid import UUID

    from antennadesk.domain.measurement import Measurement, MeasurementPoint

    measurement = Measurement(
        id=UUID("00000000-0000-0000-0000-000000000073"),
        name="Field sweep",
        created_at=datetime(2026, 11, 12, 15, 0, tzinfo=UTC),
        reference_impedance_ohm=50.0,
        points=(MeasurementPoint(7_100_000.0, complex(50.0, 0.0)),),
        calibration="SOL",
    )
    view = ResultsView(Translator(Language.SPANISH))
    qtbot.addWidget(view)

    view.set_measurements((measurement,))

    assert view._uncertainty_group.title() == "Incertidumbre de la medición"
    assert "Calibración: SOL" in view._uncertainty_factors.text()
    assert "No es un presupuesto de incertidumbre" in view._uncertainty_disclaimer.text()


def test_results_view_hides_uncertainty_without_measurements(qtbot: QtBot) -> None:
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_measurements(())

    assert view._uncertainty_group.isHidden() is True


def test_results_view_exposes_sessions_and_before_after_buttons(qtbot: QtBot) -> None:
    from datetime import UTC, datetime
    from uuid import uuid4

    from antennadesk.domain.measurement import Measurement, MeasurementPoint

    session_id = uuid4()
    measurements = (
        Measurement(
            id=uuid4(),
            name="Before",
            created_at=datetime(2026, 11, 12, 14, 0, tzinfo=UTC),
            reference_impedance_ohm=50.0,
            points=(MeasurementPoint(7_100_000.0, complex(50.0, 0.0)),),
            session_id=session_id,
        ),
        Measurement(
            id=uuid4(),
            name="After",
            created_at=datetime(2026, 11, 12, 16, 0, tzinfo=UTC),
            reference_impedance_ohm=50.0,
            points=(MeasurementPoint(7_100_000.0, complex(50.0, 0.0)),),
            session_id=session_id,
        ),
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_measurements(measurements, {session_id: "Field day"})

    assert view._measurement_sessions.text() == "Sessions..."
    assert view._measurement_compare.isEnabled()
    assert view._measurement_tune.isEnabled()
    assert view._measurement_tune.text() == "Tune..."
    assert "Field day" in view._measurement_selector.itemText(0)
    assert "Session: Field day" in view._measurement_details.text()

    with qtbot.waitSignal(view.measurement_sessions_requested):
        view._measurement_sessions.click()
    with qtbot.waitSignal(view.measurement_compare_requested) as compare_signal:
        view._measurement_compare.click()
    assert compare_signal.args[0] == measurements[0]
    with qtbot.waitSignal(view.measurement_tune_requested) as tune_signal:
        view._measurement_tune.click()
    assert tune_signal.args[0] == measurements[0]


def test_results_view_requests_measurement_edit_and_delete(qtbot: QtBot) -> None:
    from uuid import UUID

    from antennadesk.domain.measurement import Measurement, MeasurementPoint

    measurement = Measurement(
        id=UUID("00000000-0000-0000-0000-000000000004"),
        name="Field sweep",
        created_at=datetime(2026, 10, 30, tzinfo=UTC),
        reference_impedance_ohm=50.0,
        points=(MeasurementPoint(7_100_000.0, complex(50.0, 0.0)),),
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_measurements((measurement,))

    with qtbot.waitSignal(view.measurement_edit_requested) as edit_signal:
        view._measurement_edit.click()
    assert edit_signal.args[0] == measurement

    with qtbot.waitSignal(view.measurement_delete_requested) as delete_signal:
        view._measurement_delete.click()
    assert delete_signal.args[0] == measurement


def test_results_view_shows_imported_measurements(qtbot: QtBot) -> None:
    from datetime import UTC, datetime
    from uuid import UUID

    from antennadesk.domain.measurement import Measurement, MeasurementPoint

    measurement = Measurement(
        id=UUID("00000000-0000-0000-0000-000000000002"),
        name="Field sweep",
        created_at=datetime(2026, 10, 30, tzinfo=UTC),
        reference_impedance_ohm=50.0,
        points=(
            MeasurementPoint(7_000_000.0, complex(50.0, 0.0)),
            MeasurementPoint(7_100_000.0, complex(75.0, 0.0)),
        ),
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_measurements((measurement,))

    assert view._tabs.count() == 8
    assert view._measurement_selector.count() == 1
    assert view._measurement_table.rowCount() == 2
    assert view._measurement_plot.listDataItems()


def test_results_view_shows_directivity_and_realized_gain(qtbot: QtBot) -> None:
    from dataclasses import replace

    from antennadesk.domain.simulation.result import FarFieldPoint

    point = FarFieldPoint(
        theta_deg=90.0,
        phi_deg=0.0,
        gain_vertical_db=2.0,
        gain_horizontal_db=None,
        gain_total_db=2.0,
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
        result.frequencies[1],
        far_field=(point,),
        directivity_db=2.2,
        realized_gain_db=1.8,
        mismatch_loss_db=0.2,
        feed_line_loss_db=0.1,
        network_loss_db=0.05,
        balun_loss_db=0.03,
        transformer_loss_db=0.30,
    )
    result = replace(result, frequencies=(frequency,))
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_result(result)

    text = view._gain_summary.text()
    assert "Power gain 2.00 dBi" in text
    assert "Directivity 2.20 dBi" in text
    assert "Realized gain 1.80 dBi" in text
    assert "Mismatch 0.20 dB" in text
    assert "line 0.10 dB" in text
    assert "network 0.05 dB" in text
    assert "balun 0.03 dB" in text
    assert "transformer 0.30 dB" in text


def test_results_view_adds_a_band_summary_tab(qtbot: QtBot) -> None:
    from datetime import UTC, datetime
    from uuid import uuid4

    from antennadesk.domain.simulation.band_result import BandAnalysisResult, BandResult
    from antennadesk.domain.simulation.bands import amateur_band_by_id

    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    bands = tuple(
        BandResult(amateur_band_by_id(band_id), _make_result())
        for band_id in ("40m", "20m")
        if amateur_band_by_id(band_id) is not None
    )
    analysis = BandAnalysisResult(
        design_id=uuid4(),
        batch_id=uuid4(),
        created_at=datetime(2026, 11, 3, tzinfo=UTC),
        bands=bands,
    )
    assert view._bands_tab.isHidden()
    assert not view._bands_table.isVisibleTo(view)
    assert view._tabs.indexOf(view._bands_tab) == -1

    view.set_band_analysis(analysis)

    assert view._tabs.count() == 9
    assert view._tabs.indexOf(view._bands_tab) == 0
    assert view._bands_tab_index == 0
    assert view._bands_table.rowCount() == 2
    assert view._bands_table.item(0, 0).text() == "40m"
    assert view._bands_table.item(0, 2).text() == "1.500"
    assert view._bands_table.item(0, 7).text() == "Simulation completed"
    assert view._tabs.tabToolTip(view._bands_tab_index) == (
        "Per-band results from the last analysis."
    )
    assert not view._band_bar.isHidden()
    assert view._band_selector.count() == 2
    assert view._band_selector.itemText(0) == "40m"
    assert view._band_selector.itemText(1) == "20m"
    view.show_bands()
    assert view._tabs.currentWidget() is view._bands_tab
    assert not view._bands_tab.isHidden()

    with qtbot.waitSignal(view.band_selected, timeout=1_000):
        view._band_selector.setCurrentIndex(1)
    assert view._bands_table.currentRow() == 1
    assert view._result is not None
    assert view._result.frequencies[0].frequency_hz == 7_000_000.0
    assert "20m" in view._impedance_plot.plotItem.titleLabel.text
    assert "20m" in view._swr_plot.plotItem.titleLabel.text

    view._tabs.setCurrentWidget(view._bands_tab)
    view._on_band_double_clicked(view._bands_table.item(0, 0))
    assert view._tabs.currentWidget() is view._impedance_tab
    assert view._band_selector.currentIndex() == 0
    assert view._result is bands[0].result

    view.show_measurements()
    assert view._tabs.currentWidget() is view._measurements_tab
    view.show_bands()
    assert view._tabs.currentWidget() is view._bands_tab

    view.set_band_analysis(None)
    assert view._tabs.count() == 8
    assert view._bands_tab_index == -1
    assert view._tabs.currentWidget() is view._impedance_tab
    assert view._band_bar.isHidden()
    assert view._band_selector.count() == 0
    assert view._bands_tab.isHidden()
    assert not view._bands_table.isVisibleTo(view)
    assert "40m" not in view._impedance_plot.plotItem.titleLabel.text


def test_results_view_lists_all_band_patterns_in_one_selector(qtbot: QtBot) -> None:
    from dataclasses import replace
    from uuid import uuid4

    from antennadesk.domain.simulation.band_result import BandAnalysisResult, BandResult
    from antennadesk.domain.simulation.bands import amateur_band_by_id
    from antennadesk.domain.simulation.result import FarFieldPoint

    points = (FarFieldPoint(0.0, 0.0, 2.0, None, 2.0, 0.0, 0.0, "LINEAR", None, None, None, None),)
    base = _make_result()
    bands = []
    for band_id, frequency_hz in (("40m", 7_100_000.0), ("20m", 14_100_000.0)):
        band = amateur_band_by_id(band_id)
        assert band is not None
        frequency = replace(
            base.frequencies[1],
            frequency_hz=frequency_hz,
            far_field=points,
        )
        bands.append(BandResult(band, replace(base, frequencies=(frequency,))))
    analysis = BandAnalysisResult(
        design_id=uuid4(),
        batch_id=uuid4(),
        created_at=datetime(2026, 11, 3, tzinfo=UTC),
        bands=tuple(bands),
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_band_analysis(analysis)
    view.set_result(bands[0].result)

    assert view._pattern_frequency.count() == 2
    assert view._pattern_frequency.itemText(0).endswith("(40m)")
    assert view._pattern_frequency.itemText(1).endswith("(20m)")

    with qtbot.waitSignal(view.band_selected, timeout=1_000):
        view._pattern_frequency.setCurrentIndex(1)

    assert view._result is bands[1].result
    assert view._bands_table.currentRow() == 1


def test_results_view_saves_one_pattern_image_per_band(
    qtbot: QtBot,
    tmp_path: Path,
) -> None:
    from dataclasses import replace
    from uuid import uuid4

    from antennadesk.domain.simulation.band_result import BandAnalysisResult, BandResult
    from antennadesk.domain.simulation.bands import amateur_band_by_id
    from antennadesk.domain.simulation.result import FarFieldPoint

    points = (
        FarFieldPoint(0.0, 0.0, 2.0, None, 2.0, 0.0, 0.0, "LINEAR", None, None, None, None),
        FarFieldPoint(45.0, 0.0, 1.0, None, 1.0, 0.0, 0.0, None, None, None, None, None),
    )
    base = _make_result()
    result = replace(
        base,
        frequencies=tuple(replace(frequency, far_field=points) for frequency in base.frequencies),
    )
    bands = tuple(
        BandResult(amateur_band_by_id(band_id), result)
        for band_id in ("40m", "20m")
        if amateur_band_by_id(band_id) is not None
    )
    analysis = BandAnalysisResult(
        design_id=uuid4(),
        batch_id=uuid4(),
        created_at=datetime(2026, 11, 3, tzinfo=UTC),
        bands=bands,
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_band_analysis(analysis)
    paths = tuple(tmp_path / f"{band.band.name}.png" for band in bands)

    saved = view.save_band_pattern_images(paths)

    assert saved == paths
    assert all(path.read_bytes().startswith(b"\x89PNG") for path in paths)


def test_pattern_views_retranslate_labels_and_metric_summary(qtbot: QtBot) -> None:
    from dataclasses import replace

    from antennadesk.domain.simulation.result import FarFieldPoint

    translator = Translator(Language.ENGLISH)
    points = (
        FarFieldPoint(0.0, 0.0, 2.0, None, 5.0, 0.0, 0.0, "LINEAR", None, None, None, None),
        FarFieldPoint(90.0, 0.0, 2.0, None, 2.0, 0.0, 0.0, "LINEAR", None, None, None, None),
    )
    base = _make_result()
    frequency = replace(
        base.frequencies[0],
        far_field=points,
        directivity_db=8.0,
        realized_gain_db=4.0,
    )
    view = ResultsView(translator)
    qtbot.addWidget(view)
    view.set_result(replace(base, frequencies=(frequency,)))
    from antennadesk.domain.simulation.pattern import PatternGainMetric

    view._pattern_metric.setCurrentIndex(
        view._pattern_metric.findData(PatternGainMetric.REALIZED.value)
    )

    translator.set_language(Language.SPANISH)
    view.retranslate()

    assert view._azimuth_cut_label.text() == "Azimut en θ"
    assert view._elevation_cut_label.text() == "Elevación en φ"
    assert "Ganancia de potencia" in view._pattern_metric_summary.text()
    assert "Ganancia realizada" in view._pattern_metric_summary.text()
    assert "Ganancia realizada" in view._azimuth_plot.plotItem.titleLabel.text
    assert "Ganancia realizada" in view._elevation_plot.plotItem.titleLabel.text


def test_results_view_selects_the_pattern_gain_metric(qtbot: QtBot) -> None:
    from dataclasses import replace

    from antennadesk.domain.simulation.pattern import PatternGainMetric
    from antennadesk.domain.simulation.result import FarFieldPoint

    points = (
        FarFieldPoint(0.0, 0.0, 2.0, None, 5.0, 0.0, 0.0, "LINEAR", None, None, None, None),
        FarFieldPoint(90.0, 0.0, 2.0, None, 2.0, 0.0, 0.0, "LINEAR", None, None, None, None),
    )
    base = _make_result()
    frequency = replace(
        base.frequencies[0],
        far_field=points,
        directivity_db=8.0,
        realized_gain_db=4.0,
    )
    result = replace(base, frequencies=(frequency,))
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_result(result)

    view._pattern_metric.setCurrentIndex(
        view._pattern_metric.findData(PatternGainMetric.DIRECTIVITY.value)
    )
    view._azimuth_cursor.show_at_x(0.0)

    assert "Directivity" in view._azimuth_cursor._label.text()
    assert "8.000 dBi" in view._azimuth_cursor._label.text()
    assert "Power gain 5.00 dBi" in view._pattern_metric_summary.text()
    assert "Directivity 8.00 dBi" in view._pattern_metric_summary.text()
    assert "Realized gain 4.00 dBi" in view._pattern_metric_summary.text()
    assert "Directivity" in view._azimuth_plot.plotItem.titleLabel.text
    assert "Directivity" in view._elevation_plot.plotItem.titleLabel.text
    assert view._azimuth_polar._metric_label == "Directivity"
    assert view._elevation_polar._metric_label == "Directivity"
    assert view._pattern_3d._metric_label == "Directivity"

    frequency = replace(frequency, directivity_db=None)
    view.set_result(replace(result, frequencies=(frequency,)))
    view._pattern_metric.setCurrentIndex(
        view._pattern_metric.findData(PatternGainMetric.DIRECTIVITY.value)
    )
    assert "unavailable" in view._azimuth_plot.plotItem.titleLabel.text
    assert "unavailable" in view._pattern_metric_summary.text()


def test_results_view_smith_tab_tracks_locus_and_csv(qtbot: QtBot) -> None:
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_result(_make_result())
    view.show_smith()

    assert view.current_view() == "smith"
    assert len(view._smith_view.simulated_points()) == 3
    assert view._smith_plane.count() == 1
    assert view._smith_frequency.count() == 3

    csv_text = view._smith_csv_text()
    assert csv_text.startswith("series,frequency_hz")
    assert csv_text.count("simulated,") == 3


def test_results_view_smith_tab_exposes_the_raw_antenna_plane(qtbot: QtBot) -> None:
    base = _make_result()
    source = SourceResult(
        wire_id="wire-1",
        offset_m=0.0,
        tag=1,
        segment=2,
        amplitude=1.0,
        phase_deg=0.0,
        voltage_v=1.0 + 0.0j,
        current_a=0.01 + 0.0j,
        impedance_ohm=complex(120.0, 5.0),
        power_w=0.01,
    )
    frequencies = tuple(
        replace(frequency, source_results=(source,)) for frequency in base.frequencies
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_result(replace(base, frequencies=frequencies))

    assert view._smith_plane.count() == 2
    index = view._smith_plane.findData("antenna")
    assert index >= 0
    view._smith_plane.setCurrentIndex(index)

    assert view._smith_view.simulated_points()[0].impedance_ohm == pytest.approx(
        complex(120.0, 5.0)
    )
    assert "120.000000,5.000000" in view._smith_csv_text()


def test_results_view_smith_tab_offers_the_project_feed_line_plane(qtbot: QtBot) -> None:
    from antennadesk.domain.antennas.feed_line import FeedLine

    base = _make_result()
    line = FeedLine(characteristic_impedance_ohm=50.0, length_m=10.0, velocity_factor=0.66)
    result = replace(base, spec=replace(base.spec, feed_line=line))
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_result(result)

    assert view._smith_plane.findData("feed_line") >= 0


def test_results_view_smith_tab_overlays_a_measurement(qtbot: QtBot) -> None:
    from datetime import UTC, datetime
    from uuid import uuid4

    from antennadesk.domain.measurement import Measurement, MeasurementPoint

    measurement = Measurement(
        id=uuid4(),
        name="measured",
        created_at=datetime(2026, 11, 19, tzinfo=UTC),
        reference_impedance_ohm=75.0,
        points=(MeasurementPoint(7_100_000.0, complex(75.0, 0.0)),),
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_result(_make_result())
    view.set_measurements((measurement,))
    view._smith_measurement.setCurrentIndex(1)

    assert len(view._smith_view.measured_points()) == 1
    assert "measured," in view._smith_csv_text()


def test_results_view_smith_feed_line_preview(qtbot: QtBot) -> None:
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_result(_make_result())

    view._smith_feed_group.setChecked(True)
    view._smith_feed_length_field.set_value_m(10.0)
    view._smith_feed_z0.setValue(50.0)
    view._smith_feed_vf.setValue(0.66)
    view._on_smith_preview_changed()

    assert view._smith_view.preview_points()
    assert "preview," in view._smith_csv_text()
    assert "Lossless preview" in view._smith_note.text()


def test_results_view_smith_matching_preview(qtbot: QtBot) -> None:
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_result(_make_result())

    view._smith_match_group.setChecked(True)
    index = view._smith_match_topology.findData("l")
    assert index >= 0
    view._smith_match_topology.setCurrentIndex(index)
    view._on_smith_matching_changed()

    assert view._smith_view.preview_points()
    assert "L:" in view._smith_match_status.text()
    assert "preview," in view._smith_csv_text()


def test_results_view_smith_matching_preview_can_be_manually_edited(
    qtbot: QtBot,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    manual = PiNetwork(
        input_shunt_capacitance_f=80e-12,
        series_inductance_h=0.8e-6,
        output_shunt_capacitance_f=120e-12,
    )

    class _FakeDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted

        def result_network(self) -> PiNetwork:
            return manual

    monkeypatch.setattr(results_smith_tab_module, "MatchingNetworkDialog", _FakeDialog)
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_result(_make_result())
    view._smith_match_group.setChecked(True)
    assert view._smith_match_edit.isEnabled() is True

    view._edit_smith_matching_preview()

    assert view._smith_preview_network is manual
    assert view._smith_match_topology.currentData() == "pi"
    assert view._smith_match_status.text().startswith("Pi:")
    assert view._smith_view.preview_points()


def test_results_view_smith_feed_length_uses_display_units(qtbot: QtBot) -> None:
    from antennadesk.presentation.units import DisplayUnits, LengthPolicy, UnitSystem

    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_result(_make_result())

    view.set_display_units(DisplayUnits(UnitSystem.IMPERIAL, LengthPolicy.AUTO))

    assert "ft" in view._smith_feed_length.suffix()


def test_results_view_pattern_scale_selector_propagates_and_persists(
    qtbot: QtBot,
) -> None:
    from antennadesk.domain.simulation.pattern import PatternGainMetric
    from antennadesk.domain.simulation.result import FarFieldPoint
    from antennadesk.ui.pattern_scale import PatternRadialScale

    points = tuple(
        FarFieldPoint(
            theta_deg=theta,
            phi_deg=phi,
            gain_vertical_db=gain,
            gain_horizontal_db=None,
            gain_total_db=gain,
            axial_ratio=None,
            tilt_deg=None,
            polarization="LINEAR",
            e_theta_magnitude_v_per_m=None,
            e_theta_phase_deg=None,
            e_phi_magnitude_v_per_m=None,
            e_phi_phase_deg=None,
        )
        for phi in (0.0, 90.0)
        for theta, gain in ((0.0, 2.0), (45.0, 1.0), (90.0, -2.0), (180.0, -8.0))
    )
    base = _make_result()
    result = replace(
        base,
        frequencies=(
            replace(base.frequencies[0], far_field=points),
            replace(base.frequencies[1], far_field=points),
        ),
    )
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    assert view._pattern_scale.isEnabled() is False
    view.set_result(result)
    assert view._pattern_scale.isEnabled() is True
    assert view._pattern_scale.count() == 5
    assert [view._pattern_scale.itemText(index) for index in range(5)] == [
        "Auto",
        "-20 dB",
        "-30 dB",
        "-40 dB",
        "-60 dB",
    ]
    index = view._pattern_scale.findData(30.0)
    view._pattern_scale.setCurrentIndex(index)

    assert view._pattern_scale_label.text() == "Scale"
    assert view._pattern_3d._scale_mode is PatternRadialScale.FIXED_DB
    assert view._pattern_3d._scale_floor_db == pytest.approx(30.0)
    assert view._azimuth_polar._scale_mode is PatternRadialScale.FIXED_DB
    assert view._elevation_polar._scale_floor_db == pytest.approx(30.0)
    assert "30 dB relative to max" in view._pattern_3d._scale_caption()

    view._pattern_metric.setCurrentIndex(
        view._pattern_metric.findData(PatternGainMetric.DIRECTIVITY.value)
    )
    view._pattern_frequency.setCurrentIndex(1)
    assert view._pattern_3d._scale_mode is PatternRadialScale.FIXED_DB
    assert view._pattern_3d._scale_floor_db == pytest.approx(30.0)

    blank = replace(points[0], gain_vertical_db=None, gain_total_db=None)
    blank_result = replace(
        base,
        frequencies=(replace(base.frequencies[0], far_field=(blank,)),),
    )
    view.set_result(blank_result)
    assert view._pattern_scale.isEnabled() is False

    view.set_result(None)
    assert view._pattern_scale.isEnabled() is False

    translator = Translator(Language.SPANISH)
    spanish = ResultsView(translator)
    qtbot.addWidget(spanish)
    spanish.set_result(result)
    spanish.retranslate()
    assert spanish._pattern_scale_label.text() == "Escala"
    assert spanish._pattern_scale.itemText(0) == "Auto"
    assert spanish._pattern_scale.itemText(spanish._pattern_scale.findData(30.0)) == "-30 dB"
    assert "escala" in spanish._pattern_scale.toolTip().lower()


def _circular_result() -> SimulationResult:
    base = _make_result()

    def point(theta: float, phi: float, axial_ratio: float) -> FarFieldPoint:
        return FarFieldPoint(
            theta_deg=theta,
            phi_deg=phi,
            gain_vertical_db=10.0,
            gain_horizontal_db=10.0,
            gain_total_db=10.0,
            axial_ratio=axial_ratio,
            tilt_deg=0.0,
            polarization="RHCP",
            e_theta_magnitude_v_per_m=None,
            e_theta_phase_deg=None,
            e_phi_magnitude_v_per_m=None,
            e_phi_phase_deg=None,
        )

    far_field = (
        point(0.0, 0.0, 1.0),
        point(0.0, 90.0, 2.0),
        point(0.0, 180.0, 1.0),
        point(0.0, 270.0, 2.0),
        point(45.0, 0.0, 1.5),
    )
    frequency = replace(base.frequencies[1], far_field=far_field, directivity_db=10.0)
    return replace(base, frequencies=(base.frequencies[0], frequency, base.frequencies[2]))


def test_polarization_tab_plots_axial_ratio_and_cp_overlay(qtbot: QtBot) -> None:
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)

    view.set_result(_circular_result())

    assert view._pattern_view_tabs.count() == 3
    assert view._ar_azimuth_plot.listDataItems()
    assert view._ar_elevation_plot.listDataItems()
    assert view._cp_gain_overlay.isEnabled()

    view._cp_gain_overlay.setChecked(True)

    assert len(view._azimuth_plot.listDataItems()) >= 2
    assert "CP gain" in view._azimuth_plot.plotItem.titleLabel.text


def test_smith_result_identity_resets_the_view_but_the_same_result_preserves_it(
    qtbot: QtBot,
) -> None:
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    result = _make_result()
    view.set_result(result)
    view._smith_view.set_zoom(4.0)
    view._smith_view._view_center = complex(0.2, -0.1)

    view.set_result(result)
    assert view._smith_view.zoom == pytest.approx(4.0)
    assert view._smith_view.view_center == pytest.approx(complex(0.2, -0.1))

    view.set_result(replace(result, duration_s=0.2))
    assert view._smith_view.zoom == pytest.approx(1.0)
    assert view._smith_view.view_center == 0j


def test_smith_inactive_previews_are_compact(qtbot: QtBot) -> None:
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.show()
    view.set_result(_make_result())
    view._tabs.setCurrentWidget(view._smith_tab)

    assert all(widget.isHidden() for widget in view._smith_feed_controls)
    assert all(widget.isHidden() for widget in view._smith_match_controls)
    assert not view._smith_feed_group.isHidden()
    assert not view._smith_match_group.isHidden()

    view._smith_feed_group.setChecked(True)

    assert all(not widget.isHidden() for widget in view._smith_feed_controls)
    assert all(widget.isHidden() for widget in view._smith_match_controls)
    assert view._smith_feed_length.isVisible()


def test_smith_reset_button_and_help_follow_the_data_state(qtbot: QtBot) -> None:
    view = ResultsView(Translator(Language.ENGLISH))
    qtbot.addWidget(view)
    view.set_result(_make_result())
    view._smith_view.set_zoom(4.0)

    view._smith_reset.click()

    assert view._smith_view.zoom == pytest.approx(1.0)
    assert view._smith_reset.text() == "Reset view"
    assert view._smith_reset.toolTip()
    assert view._smith_reset.whatsThis()
    assert view._smith_reset.accessibleDescription()
    assert "Wheel zooms" in view._smith_view.toolTip()

    view.set_result(None)
    assert not view._smith_reset.isEnabled()
