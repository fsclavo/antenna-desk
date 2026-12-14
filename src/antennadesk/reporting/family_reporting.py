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

from ..domain.antennas.cobweb import CobwebParameters
from ..domain.antennas.folded_dipole import FoldedDipoleParameters
from ..presentation.units import DisplayUnits
from .cobweb_reporting import (
    CobwebConstructionSection,
    cobweb_construction_section,
    cobweb_summary_rows,
)
from .folded_dipole_reporting import (
    FoldedDipoleConstructionSection,
    folded_dipole_construction_section,
    folded_dipole_summary_rows,
)
from .localization import Labeler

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


def _folded_summary(
    parameters: object,
    labeler: Labeler | None,
    display_units: DisplayUnits | None,
) -> SummaryRows:
    if not isinstance(parameters, FoldedDipoleParameters):
        raise TypeError("FoldedDipoleParameters expected")
    return folded_dipole_summary_rows(parameters, display_units)


def _folded_section(
    parameters: object,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> FoldedDipoleConstructionSection:
    if not isinstance(parameters, FoldedDipoleParameters):
        raise TypeError("FoldedDipoleParameters expected")
    return folded_dipole_construction_section(
        parameters,
        feed_height_m=feed_height_m,
        display_units=display_units,
        tr=tr,
    )


def _cobweb_summary(
    parameters: object,
    labeler: Labeler | None,
    display_units: DisplayUnits | None,
) -> SummaryRows:
    if not isinstance(parameters, CobwebParameters):
        raise TypeError("CobwebParameters expected")
    return cobweb_summary_rows(parameters, labeler, display_units)


def _cobweb_section(
    parameters: object,
    *,
    feed_height_m: float,
    display_units: DisplayUnits | None,
    tr: Labeler,
) -> CobwebConstructionSection:
    if not isinstance(parameters, CobwebParameters):
        raise TypeError("CobwebParameters expected")
    return cobweb_construction_section(
        parameters,
        feed_height_m=feed_height_m,
        display_units=display_units,
        tr=tr,
    )


REPORTING_BUILDERS: dict[type[object], FamilyReporting] = {
    FoldedDipoleParameters: FamilyReporting(
        summary_rows=_folded_summary,
        construction_section=_folded_section,
    ),
    CobwebParameters: FamilyReporting(
        summary_rows=_cobweb_summary,
        construction_section=_cobweb_section,
    ),
}


def family_reporting(parameters: object) -> FamilyReporting | None:
    """Return the registered builders for a parameter type, if any."""

    return REPORTING_BUILDERS.get(type(parameters))
