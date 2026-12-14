# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Singular wire counts in the custom and 3D summaries."""

from __future__ import annotations

from main_window_support import use_parameters

from antennadesk.domain.antennas.custom import CustomAntennaParameters
from antennadesk.domain.antennas.feed import FeedPoint
from antennadesk.domain.antennas.geometry import Point3D
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.wire import Wire
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.main_window import MainWindow


def _one_wire_custom() -> CustomAntennaParameters:
    return CustomAntennaParameters(
        frequency_hz=7_100_000.0,
        wires=(
            Wire(
                id="w1",
                start=Point3D(0.0, 0.0, 10.0),
                end=Point3D(10.0, 0.0, 10.0),
                radius_m=0.001,
                material=COPPER,
            ),
        ),
        feed=FeedPoint(wire_id="w1", offset_m=5.0),
    )


def test_custom_summary_uses_one_wire_in_english_then_one_hilo_in_spanish(
    window: MainWindow,
) -> None:
    use_parameters(window, _one_wire_custom())
    assert window._project is not None
    assert window._design_id is not None
    design = window._project.design_by_id(window._design_id)

    window._translator.set_language(Language.ENGLISH)
    window._update_custom_panel(design)
    assert window._custom_summary.text().startswith("1 wire · ")
    assert "1 wires" not in window._custom_summary.text()

    window._translator.set_language(Language.SPANISH)
    window._update_custom_panel(design)
    assert window._custom_summary.text().startswith("1 hilo · ")
    assert "1 hilos" not in window._custom_summary.text()


def test_three_d_summary_singular_uses_t_plural_in_both_languages() -> None:
    english = Translator(Language.ENGLISH)
    spanish = Translator(Language.SPANISH)

    english_summary = english.t_plural(
        "geometry.3d_summary",
        1,
        type="Dipole",
        height="10 m",
    )
    spanish_summary = spanish.t_plural(
        "geometry.3d_summary",
        1,
        type="Dipolo",
        height="10 m",
    )

    assert english_summary == "Dipole · 1 wire · max height 10 m"
    assert spanish_summary == "Dipolo · 1 hilo · altura máxima 10 m"
