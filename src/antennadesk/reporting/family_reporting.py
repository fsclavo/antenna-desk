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
from ..domain.antennas.dipole import DipoleParameters
from ..domain.antennas.discone import DisconeParameters
from ..domain.antennas.eggbeater import EggbeaterParameters
from ..domain.antennas.fan_dipole import FanDipoleParameters
from ..domain.antennas.flower_pot import FlowerPotParameters
from ..domain.antennas.folded_dipole import FoldedDipoleParameters
from ..domain.antennas.hexbeam import HexbeamParameters
from ..domain.antennas.inverted_l import InvertedLParameters
from ..domain.antennas.inverted_v import InvertedVParameters
from ..domain.antennas.j_pole import JPoleParameters
from ..domain.antennas.loaded_dipole import LoadedDipoleParameters
from ..domain.antennas.log_periodic import LogPeriodicParameters
from ..domain.antennas.loop import LoopParameters
from ..domain.antennas.magnetic_loop import MagneticLoopParameters
from ..domain.antennas.moxon import MoxonParameters
from ..domain.antennas.ocfd import OCFDParameters
from ..domain.antennas.phased_beam import PhasedBeamParameters
from ..domain.antennas.phased_vertical import PhasedVerticalParameters
from ..domain.antennas.quad_beam import QuadBeamParameters
from ..domain.antennas.quagi import QuagiParameters
from ..domain.antennas.ringo import RingoParameters
from ..domain.antennas.scv import ScvParameters
from ..domain.antennas.t2fd import T2FDParameters
from ..domain.antennas.terminated_loop import TerminatedLoopParameters
from ..domain.antennas.transmission_line_doublet import (
    TransmissionLineDoubletParameters,
)
from ..domain.antennas.trap_dipole import TrapDipoleParameters
from ..domain.antennas.trap_yagi import TrapYagiParameters
from ..domain.antennas.trapped_vertical import TrappedVerticalParameters
from ..domain.antennas.vertical import VerticalParameters
from ..domain.antennas.zepp import ZeppParameters
from ..presentation.units import DisplayUnits
from .array_family_reporting import (
    discone_construction_section,
    discone_summary_rows,
    log_periodic_construction_section,
    log_periodic_summary_rows,
    phased_vertical_construction_section,
    phased_vertical_summary_rows,
)
from .beam_reporting import (
    hexbeam_construction_section,
    hexbeam_summary_rows,
    moxon_construction_section,
    moxon_summary_rows,
    quad_beam_construction_section,
    quad_beam_summary_rows,
    trap_yagi_construction_section,
    trap_yagi_summary_rows,
)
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
from .eggbeater_reporting import (
    eggbeater_construction_section,
    eggbeater_summary_rows,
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
from .phased_beam_reporting import (
    phased_beam_construction_section,
    phased_beam_summary_rows,
)
from .quagi_reporting import quagi_construction_section, quagi_summary_rows
from .terminated_loop_reporting import (
    terminated_loop_construction_section,
    terminated_loop_summary_rows,
)
from .trapped_vertical_reporting import (
    trapped_vertical_construction_section,
    trapped_vertical_summary_rows,
)
from .vertical_family_reporting import (
    flower_pot_construction_section,
    flower_pot_summary_rows,
    inverted_l_construction_section,
    inverted_l_summary_rows,
    inverted_v_construction_section,
    inverted_v_summary_rows,
    vertical_construction_section,
    vertical_summary_rows,
)
from .wire_loop_reporting import (
    dipole_construction_section,
    dipole_summary_rows,
    loop_construction_section,
    loop_summary_rows,
    magnetic_loop_construction_section,
    magnetic_loop_summary_rows,
    ocfd_construction_section,
    ocfd_summary_rows,
    t2fd_construction_section,
    t2fd_summary_rows,
    trap_dipole_construction_section,
    trap_dipole_summary_rows,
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
    VerticalParameters: FamilyReporting(
        summary_rows=_summary_builder(VerticalParameters, vertical_summary_rows),
        construction_section=_construction_builder(
            VerticalParameters,
            vertical_construction_section,
        ),
    ),
    InvertedLParameters: FamilyReporting(
        summary_rows=_summary_builder(InvertedLParameters, inverted_l_summary_rows),
        construction_section=_construction_builder(
            InvertedLParameters,
            inverted_l_construction_section,
        ),
    ),
    InvertedVParameters: FamilyReporting(
        summary_rows=_summary_builder(InvertedVParameters, inverted_v_summary_rows),
        construction_section=_construction_builder(
            InvertedVParameters,
            inverted_v_construction_section,
        ),
    ),
    FlowerPotParameters: FamilyReporting(
        summary_rows=_summary_builder(
            FlowerPotParameters,
            flower_pot_summary_rows,
        ),
        construction_section=_construction_builder(
            FlowerPotParameters,
            flower_pot_construction_section,
        ),
    ),
    DipoleParameters: FamilyReporting(
        summary_rows=_summary_builder(DipoleParameters, dipole_summary_rows),
        construction_section=_construction_builder(
            DipoleParameters,
            dipole_construction_section,
        ),
    ),
    TrapDipoleParameters: FamilyReporting(
        summary_rows=_summary_builder(
            TrapDipoleParameters,
            trap_dipole_summary_rows,
        ),
        construction_section=_construction_builder(
            TrapDipoleParameters,
            trap_dipole_construction_section,
        ),
    ),
    T2FDParameters: FamilyReporting(
        summary_rows=_summary_builder(T2FDParameters, t2fd_summary_rows),
        construction_section=_construction_builder(
            T2FDParameters,
            t2fd_construction_section,
        ),
    ),
    OCFDParameters: FamilyReporting(
        summary_rows=_summary_builder(OCFDParameters, ocfd_summary_rows),
        construction_section=_construction_builder(
            OCFDParameters,
            ocfd_construction_section,
        ),
    ),
    MagneticLoopParameters: FamilyReporting(
        summary_rows=_summary_builder(
            MagneticLoopParameters,
            magnetic_loop_summary_rows,
        ),
        construction_section=_construction_builder(
            MagneticLoopParameters,
            magnetic_loop_construction_section,
        ),
    ),
    LoopParameters: FamilyReporting(
        summary_rows=_summary_builder(LoopParameters, loop_summary_rows),
        construction_section=_construction_builder(
            LoopParameters,
            loop_construction_section,
        ),
    ),
    HexbeamParameters: FamilyReporting(
        summary_rows=_summary_builder(HexbeamParameters, hexbeam_summary_rows),
        construction_section=_construction_builder(
            HexbeamParameters,
            hexbeam_construction_section,
        ),
    ),
    TrapYagiParameters: FamilyReporting(
        summary_rows=_summary_builder(TrapYagiParameters, trap_yagi_summary_rows),
        construction_section=_construction_builder(
            TrapYagiParameters,
            trap_yagi_construction_section,
        ),
    ),
    QuadBeamParameters: FamilyReporting(
        summary_rows=_summary_builder(QuadBeamParameters, quad_beam_summary_rows),
        construction_section=_construction_builder(
            QuadBeamParameters,
            quad_beam_construction_section,
        ),
    ),
    QuagiParameters: FamilyReporting(
        summary_rows=_summary_builder(QuagiParameters, quagi_summary_rows),
        construction_section=_construction_builder(
            QuagiParameters,
            quagi_construction_section,
        ),
    ),
    PhasedBeamParameters: FamilyReporting(
        summary_rows=_summary_builder(PhasedBeamParameters, phased_beam_summary_rows),
        construction_section=_construction_builder(
            PhasedBeamParameters,
            phased_beam_construction_section,
        ),
    ),
    TerminatedLoopParameters: FamilyReporting(
        summary_rows=_summary_builder(
            TerminatedLoopParameters,
            terminated_loop_summary_rows,
        ),
        construction_section=_construction_builder(
            TerminatedLoopParameters,
            terminated_loop_construction_section,
        ),
    ),
    EggbeaterParameters: FamilyReporting(
        summary_rows=_summary_builder(
            EggbeaterParameters,
            eggbeater_summary_rows,
        ),
        construction_section=_construction_builder(
            EggbeaterParameters,
            eggbeater_construction_section,
        ),
    ),
    TrappedVerticalParameters: FamilyReporting(
        summary_rows=_summary_builder(
            TrappedVerticalParameters,
            trapped_vertical_summary_rows,
        ),
        construction_section=_construction_builder(
            TrappedVerticalParameters,
            trapped_vertical_construction_section,
        ),
    ),
    MoxonParameters: FamilyReporting(
        summary_rows=_summary_builder(MoxonParameters, moxon_summary_rows),
        construction_section=_construction_builder(
            MoxonParameters,
            moxon_construction_section,
        ),
    ),
    DisconeParameters: FamilyReporting(
        summary_rows=_summary_builder(DisconeParameters, discone_summary_rows),
        construction_section=_construction_builder(
            DisconeParameters,
            discone_construction_section,
        ),
    ),
    LogPeriodicParameters: FamilyReporting(
        summary_rows=_summary_builder(
            LogPeriodicParameters,
            log_periodic_summary_rows,
        ),
        construction_section=_construction_builder(
            LogPeriodicParameters,
            log_periodic_construction_section,
        ),
    ),
    PhasedVerticalParameters: FamilyReporting(
        summary_rows=_summary_builder(
            PhasedVerticalParameters,
            phased_vertical_summary_rows,
        ),
        construction_section=_construction_builder(
            PhasedVerticalParameters,
            phased_vertical_construction_section,
        ),
    ),
}


def family_reporting(parameters: object) -> FamilyReporting | None:
    """Return the registered builders for a parameter type, if any."""

    return REPORTING_BUILDERS.get(type(parameters))
