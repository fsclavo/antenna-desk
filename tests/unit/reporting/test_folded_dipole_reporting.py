# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Folded-dipole report builders extracted from the shared report functions."""

from __future__ import annotations

from antennadesk.domain.antennas.dipole import DipoleOrientation
from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters
from antennadesk.presentation.units import DisplayUnits
from antennadesk.reporting.folded_dipole_reporting import (
    folded_dipole_construction_section,
    folded_dipole_summary_rows,
)
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem


def _parameters(
    orientation: DipoleOrientation = DipoleOrientation.HORIZONTAL,
) -> FoldedDipoleParameters:
    return FoldedDipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        spacing_m=0.845,
        azimuth_deg=30.0,
        orientation=orientation,
    )


def test_folded_summary_rows_horizontal_and_vertical() -> None:
    horizontal = dict(folded_dipole_summary_rows(_parameters()))
    vertical = dict(folded_dipole_summary_rows(_parameters(DipoleOrientation.VERTICAL)))

    assert horizontal["Type"] == "folded dipole"
    assert horizontal["Height"] == "8.0000 m"
    assert "Base height" not in horizontal
    assert "Top height" not in horizontal
    assert vertical["Type"] == "folded dipole (vertical)"
    assert vertical["Base height"] == "8.0000 m"
    assert vertical["Top height"] == "8.8450 m"


def test_folded_construction_section_uses_the_vertical_note_and_rows() -> None:
    section = folded_dipole_construction_section(
        _parameters(DipoleOrientation.VERTICAL),
        feed_height_m=8.0,
        display_units=DisplayUnits(UnitSystem.METRIC),
        tr=Translator(Language.ENGLISH).report,
    )

    assert "Base height" in section.feed_rows
    assert "Top height" in section.feed_rows
    assert "8.845 m" in section.feed_rows
    assert "vertical plane" in section.construction_note
    assert "lower conductor is 8.000 m" in section.construction_note
    assert "upper conductor is 8.845 m" in section.construction_note


def test_folded_construction_section_keeps_the_one_to_one_note() -> None:
    parameters = FoldedDipoleParameters(
        frequency_hz=7_100_000.0,
        total_length_m=20.0,
        height_m=8.0,
        spacing_m=0.845,
        transformer_ratio=1.0,
    )
    section = folded_dipole_construction_section(
        parameters,
        feed_height_m=8.0,
        display_units=DisplayUnits(UnitSystem.METRIC),
        tr=Translator(Language.ENGLISH).report,
    )

    assert "through a 1:1 transformer" not in section.construction_note
    assert "feed the center of one element" in section.construction_note
    assert "total conductor length is 41.690 m" in section.construction_note
