# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Bounded per-family reporting builder registry.

Families already extracted from the shared report functions register their row
and construction builders here. Families still on the shared path keep the
documented extract-on-touch behavior; no family is required to register until
its report surface is touched.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol

from ..domain.antennas.beverage import BeverageParameters
from ..domain.antennas.biquad import BiquadParameters
from ..domain.antennas.cobweb import CobwebParameters
from ..domain.antennas.fan_dipole import FanDipoleParameters
from ..domain.antennas.folded_dipole import FoldedDipoleParameters
from ..domain.antennas.j_pole import JPoleParameters
from ..domain.antennas.loaded_dipole import LoadedDipoleParameters
from ..domain.antennas.ringo import RingoParameters
from ..domain.antennas.scv import ScvParameters
from ..domain.antennas.transmission_line_doublet import (
    TransmissionLineDoubletParameters,
)
from ..domain.antennas.zepp import ZeppParameters
from ..presentation.units import DisplayUnits
from .cobweb_reporting import cobweb_construction_section, cobweb_summary_rows
from .compact_family_reporting import (
    beverage_construction_section,
    beverage_summary_rows,
    biquad_construction_section,
    biquad_summary_rows,
    j_pole_construction_section,
    j_pole_summary_rows,
    ringo_construction_section,
    ringo_summary_rows,
    scv_construction_section,
    scv_summary_rows,
)
from .folded_dipole_reporting import (
    folded_dipole_construction_section,
    folded_dipole_summary_rows,
)
from .localization import Labeler
from .matched_wire_reporting import (
    fan_dipole_construction_section,
    fan_dipole_summary_rows,
    loaded_dipole_construction_section,
    loaded_dipole_summary_rows,
    transmission_line_doublet_construction_section,
    transmission_line_doublet_summary_rows,
    zepp_construction_section,
    zepp_summary_rows,
)

SummaryRows = tuple[tuple[str, str], ...]
SummaryBuilder = Callable[
    [object, Labeler | None, DisplayUnits | None],
    SummaryRows,
]


class ConstructionSection(Protocol):
    """The fields a construction-sheet family section must expose."""

    @property
    def feed_rows(self) -> str: ...

    @property
    def construction_note(self) -> str: ...


ConstructionBuilder = Callable[..., ConstructionSection]


@dataclass(frozen=True, slots=True)
class FamilyReporting:
    """The optional builders registered for one parameter type."""

    summary_rows: SummaryBuilder | None = None
    construction_section: ConstructionBuilder | None = None


def _summary_builder(
    expected_type: type[object],
    builder: Callable[..., SummaryRows],
) -> SummaryBuilder:
    def build(
        parameters: object,
        labeler: Labeler | None,
        display_units: DisplayUnits | None,
    ) -> SummaryRows:
        if not isinstance(parameters, expected_type):
            raise TypeError(f"{expected_type.__name__} expected")
        return builder(parameters, labeler, display_units)

    return build


def _construction_builder(
    expected_type: type[object],
    builder: Callable[..., ConstructionSection],
) -> ConstructionBuilder:
    def build(
        parameters: object,
        *,
        feed_height_m: float,
        display_units: DisplayUnits | None,
        tr: Labeler,
    ) -> ConstructionSection:
        if not isinstance(parameters, expected_type):
            raise TypeError(f"{expected_type.__name__} expected")
        return builder(
            parameters,
            feed_height_m=feed_height_m,
            display_units=display_units,
            tr=tr,
        )

    return build


def _folded_summary_adapter(
    parameters: object,
    labeler: Labeler | None,
    display_units: DisplayUnits | None,
) -> SummaryRows:
    if not isinstance(parameters, FoldedDipoleParameters):
        raise TypeError("FoldedDipoleParameters expected")
    return folded_dipole_summary_rows(parameters, display_units)


REPORTING_BUILDERS: dict[type[object], FamilyReporting] = {
    FoldedDipoleParameters: FamilyReporting(
        summary_rows=_folded_summary_adapter,
        construction_section=_construction_builder(
            FoldedDipoleParameters,
            folded_dipole_construction_section,
        ),
    ),
    CobwebParameters: FamilyReporting(
        summary_rows=_summary_builder(CobwebParameters, cobweb_summary_rows),
        construction_section=_construction_builder(
            CobwebParameters,
            cobweb_construction_section,
        ),
    ),
    ScvParameters: FamilyReporting(
        summary_rows=_summary_builder(ScvParameters, scv_summary_rows),
        construction_section=_construction_builder(
            ScvParameters,
            scv_construction_section,
        ),
    ),
    BeverageParameters: FamilyReporting(
        summary_rows=_summary_builder(BeverageParameters, beverage_summary_rows),
        construction_section=_construction_builder(
            BeverageParameters,
            beverage_construction_section,
        ),
    ),
    BiquadParameters: FamilyReporting(
        summary_rows=_summary_builder(BiquadParameters, biquad_summary_rows),
        construction_section=_construction_builder(
            BiquadParameters,
            biquad_construction_section,
        ),
    ),
    RingoParameters: FamilyReporting(
        summary_rows=_summary_builder(RingoParameters, ringo_summary_rows),
        construction_section=_construction_builder(
            RingoParameters,
            ringo_construction_section,
        ),
    ),
    JPoleParameters: FamilyReporting(
        summary_rows=_summary_builder(JPoleParameters, j_pole_summary_rows),
        construction_section=_construction_builder(
            JPoleParameters,
            j_pole_construction_section,
        ),
    ),
    LoadedDipoleParameters: FamilyReporting(
        summary_rows=_summary_builder(
            LoadedDipoleParameters,
            loaded_dipole_summary_rows,
        ),
        construction_section=_construction_builder(
            LoadedDipoleParameters,
            loaded_dipole_construction_section,
        ),
    ),
    FanDipoleParameters: FamilyReporting(
        summary_rows=_summary_builder(FanDipoleParameters, fan_dipole_summary_rows),
        construction_section=_construction_builder(
            FanDipoleParameters,
            fan_dipole_construction_section,
        ),
    ),
    TransmissionLineDoubletParameters: FamilyReporting(
        summary_rows=_summary_builder(
            TransmissionLineDoubletParameters,
            transmission_line_doublet_summary_rows,
        ),
        construction_section=_construction_builder(
            TransmissionLineDoubletParameters,
            transmission_line_doublet_construction_section,
        ),
    ),
    ZeppParameters: FamilyReporting(
        summary_rows=_summary_builder(ZeppParameters, zepp_summary_rows),
        construction_section=_construction_builder(
            ZeppParameters,
            zepp_construction_section,
        ),
    ),
}


def family_reporting(parameters: object) -> FamilyReporting | None:
    """Return the registered builders for a parameter type, if any."""

    return REPORTING_BUILDERS.get(type(parameters))
