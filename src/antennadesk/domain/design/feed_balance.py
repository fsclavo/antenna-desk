# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Feed-balance classification for construction guidance.

The simulator models ideal transformers but not common-mode current.  This
module identifies the families whose physical feed is balanced and therefore
normally needs a current balun or choke.  It is a construction note, not an
electromagnetic model.
"""

from __future__ import annotations

from ..antennas.biquad import BiquadParameters
from ..antennas.cobweb import CobwebParameters
from ..antennas.custom import CustomAntennaParameters
from ..antennas.design import AntennaDesignParameters
from ..antennas.dipole import DipoleParameters
from ..antennas.eggbeater import EggbeaterParameters
from ..antennas.feed_connection import FeedBalance
from ..antennas.flower_pot import FlowerPotParameters
from ..antennas.folded_dipole import FoldedDipoleParameters
from ..antennas.hexbeam import HexbeamParameters
from ..antennas.inverted_v import InvertedVParameters
from ..antennas.loaded_dipole import LoadedDipoleParameters
from ..antennas.log_periodic import LogPeriodicParameters
from ..antennas.loop import LoopParameters
from ..antennas.magnetic_loop import MagneticLoopParameters
from ..antennas.moxon import MoxonParameters
from ..antennas.ocfd import OCFDParameters
from ..antennas.phased_beam import PhasedBeamParameters
from ..antennas.quad_beam import QuadBeamParameters
from ..antennas.quagi import QuagiParameters
from ..antennas.scv import ScvParameters
from ..antennas.t2fd import T2FDParameters
from ..antennas.terminated_loop import TerminatedLoopParameters
from ..antennas.transmission_line_doublet import TransmissionLineDoubletParameters
from ..antennas.trap_dipole import TrapDipoleParameters
from ..antennas.trap_yagi import TrapYagiParameters
from ..antennas.trapped_vertical import TrappedVerticalParameters
from ..antennas.yagi import YagiParameters
from ..antennas.zepp import ZeppParameters

_BALANCED_TYPES = (
    BiquadParameters,
    CobwebParameters,
    DipoleParameters,
    FlowerPotParameters,
    FoldedDipoleParameters,
    HexbeamParameters,
    InvertedVParameters,
    LoadedDipoleParameters,
    LogPeriodicParameters,
    LoopParameters,
    MoxonParameters,
    OCFDParameters,
    QuadBeamParameters,
    QuagiParameters,
    ScvParameters,
    T2FDParameters,
    TransmissionLineDoubletParameters,
    TrapDipoleParameters,
    TrapYagiParameters,
    EggbeaterParameters,
    YagiParameters,
    ZeppParameters,
)


def feed_balance(parameters: AntennaDesignParameters) -> FeedBalance:
    """Classify the feed as balanced, unbalanced, or unknown."""

    if isinstance(parameters, PhasedBeamParameters):
        return FeedBalance.UNBALANCED if parameters.is_hb9cv else FeedBalance.BALANCED
    if isinstance(parameters, TerminatedLoopParameters):
        return FeedBalance.UNBALANCED if parameters.is_k9ay else FeedBalance.BALANCED
    if isinstance(parameters, TrappedVerticalParameters):
        return FeedBalance.UNBALANCED
    if isinstance(parameters, _BALANCED_TYPES):
        return FeedBalance.BALANCED
    if isinstance(parameters, (CustomAntennaParameters, MagneticLoopParameters)):
        return FeedBalance.UNKNOWN
    return FeedBalance.UNBALANCED


def requires_current_balun(parameters: AntennaDesignParameters) -> bool:
    """Return True when the family normally needs a separate current balun."""

    if isinstance(parameters, FlowerPotParameters):
        # The choke is wound on the same coax below the lower radiator; it is
        # part of the antenna construction, not a separate feed accessory.
        return False
    return feed_balance(parameters) is FeedBalance.BALANCED
