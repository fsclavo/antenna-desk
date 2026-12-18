# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Contract tests that every antenna family must satisfy."""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
from dataclasses import dataclass
from pathlib import Path

import pytest
from PySide6.QtCore import QRectF
from PySide6.QtGui import QFont, QFontMetricsF
from pytestqt.qtbot import QtBot

from antennadesk.domain.antennas.beverage import beverage_parameters
from antennadesk.domain.antennas.biquad import BiquadKind, biquad_parameters
from antennadesk.domain.antennas.cobweb import CobwebParameters
from antennadesk.domain.antennas.custom import CustomAntennaParameters
from antennadesk.domain.antennas.dipole import DipoleParameters
from antennadesk.domain.antennas.discone import discone_parameters
from antennadesk.domain.antennas.eggbeater import (
    EggbeaterPreset,
    eggbeater_parameters,
)
from antennadesk.domain.antennas.endfed import (
    EndFedParameters,
    is_model_only_wire,
    shortened_efhw_40_10_parameters,
    shortened_efhw_80_10_parameters,
)
from antennadesk.domain.antennas.fan_dipole import FanDipoleParameters, FanElement
from antennadesk.domain.antennas.feed import FeedPoint
from antennadesk.domain.antennas.flower_pot import flower_pot_2m
from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters
from antennadesk.domain.antennas.geometry import Point3D
from antennadesk.domain.antennas.hexbeam import published_hexbeam_parameters
from antennadesk.domain.antennas.inverted_l import InvertedLParameters
from antennadesk.domain.antennas.inverted_v import InvertedVParameters
from antennadesk.domain.antennas.j_pole import JPoleParameters
from antennadesk.domain.antennas.loaded_dipole import loaded_dipole_parameters
from antennadesk.domain.antennas.log_periodic import log_periodic_parameters
from antennadesk.domain.antennas.loop import LoopOrientation, LoopParameters
from antennadesk.domain.antennas.magnetic_loop import MagneticLoopParameters
from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.moxon import MoxonParameters
from antennadesk.domain.antennas.ocfd import OCFDParameters
from antennadesk.domain.antennas.phased_beam import (
    PhasedBeamPreset,
    phased_beam_parameters,
)
from antennadesk.domain.antennas.phased_vertical import phased_vertical_parameters
from antennadesk.domain.antennas.polarization import Polarization
from antennadesk.domain.antennas.quad_beam import quad_beam_parameters
from antennadesk.domain.antennas.quagi import quagi_parameters
from antennadesk.domain.antennas.ringo import RingoParameters
from antennadesk.domain.antennas.scv import ScvKind, scv_parameters
from antennadesk.domain.antennas.stacked_yagi import StackedYagiParameters
from antennadesk.domain.antennas.t2fd import T2FDParameters
from antennadesk.domain.antennas.terminated_loop import (
    TerminatedLoopPreset,
    terminated_loop_parameters,
)
from antennadesk.domain.antennas.trap_dipole import TrapDipoleParameters
from antennadesk.domain.antennas.trap_yagi import trap_yagi_parameters
from antennadesk.domain.antennas.trapped_vertical import (
    TrappedVerticalPreset,
    trapped_vertical_parameters,
)
from antennadesk.domain.antennas.vertical import VerticalParameters
from antennadesk.domain.antennas.wire import Wire
from antennadesk.domain.antennas.yagi import YagiElement, YagiMatchType, YagiParameters
from antennadesk.domain.antennas.zepp import zepp_parameters, zepp_starting_parameters
from antennadesk.ui.geometry.builder import (
    SUPPORTED_PRESENTATION_TYPES,
    build_scene,
    effective_antenna_type,
)
from antennadesk.ui.geometry.layout import SceneTransform, layout_dimensions
from antennadesk.ui.geometry.scene import GeometryScene, ScenePoint
from antennadesk.ui.geometry.views import (
    GeometryViewMode,
    construction_view,
    recommended_view,
)
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem

TRANSLATOR = Translator(Language.ENGLISH)


@dataclass(frozen=True, slots=True)
class FamilyCase:
    name: str
    parameters: object
    antenna_type: str
    wires: int
    default_view: GeometryViewMode
    summary_parts: tuple[str, ...]


def _cases() -> tuple[FamilyCase, ...]:
    return (
        FamilyCase(
            "dipole",
            DipoleParameters(frequency_hz=7_100_000.0, total_length_m=20.0, height_m=8.0),
            "wire_dipole",
            1,
            GeometryViewMode.ELEVATION,
            ("Wire dipole", "length 20.00 m"),
        ),
        FamilyCase(
            "dipole_sag",
            DipoleParameters(
                frequency_hz=7_100_000.0,
                total_length_m=20.0,
                height_m=8.0,
                sag_m=1.5,
            ),
            "wire_dipole",
            9,
            GeometryViewMode.ELEVATION,
            ("Wire dipole", "sag", "Sagged wire"),
        ),
        FamilyCase(
            "trap_dipole",
            TrapDipoleParameters(
                frequency_hz=7_100_000.0,
                high_band_frequency_hz=14_100_000.0,
                inner_length_m=10.0,
                outer_length_m=5.0,
                trap_frequency_hz=14_100_000.0,
                trap_inductance_h=10e-6,
                height_m=12.0,
            ),
            "trap_dipole",
            1,
            GeometryViewMode.ELEVATION,
            ("Trap dipole", "traps 2", "total length"),
        ),
        FamilyCase(
            "t2fd",
            T2FDParameters(
                frequency_hz=3_500_000.0,
                highest_frequency_hz=30_000_000.0,
                length_m=26.0,
                spacing_m=0.9,
                height_m=10.0,
            ),
            "t2fd",
            4,
            GeometryViewMode.PLAN,
            ("T2FD", "element length 26.00 m", "conductor spacing 0.90 m"),
        ),
        FamilyCase(
            "folded",
            FoldedDipoleParameters(
                frequency_hz=7_100_000.0,
                total_length_m=20.0,
                height_m=8.0,
                spacing_m=0.2,
            ),
            "folded_dipole",
            4,
            GeometryViewMode.PLAN,
            ("Folded dipole", "spacing 0.20 m"),
        ),
        FamilyCase(
            "cobweb",
            CobwebParameters(),
            "cobweb",
            40,
            GeometryViewMode.ELEVATION,
            ("Cobweb", "bands", "per-side lengths", "20m", "1:4"),
        ),
        FamilyCase(
            "delta",
            LoopParameters(
                frequency_hz=7_100_000.0,
                circumference_m=40.0,
                height_m=8.0,
                sides=3,
            ),
            "loop",
            3,
            GeometryViewMode.ELEVATION,
            ("Delta loop", "sides 3"),
        ),
        FamilyCase(
            "quad",
            LoopParameters(
                frequency_hz=7_100_000.0,
                circumference_m=40.0,
                height_m=8.0,
                sides=4,
            ),
            "loop",
            4,
            GeometryViewMode.ELEVATION,
            ("Quad loop", "sides 4"),
        ),
        FamilyCase(
            "sky_loop",
            LoopParameters(
                frequency_hz=7_100_000.0,
                circumference_m=40.0,
                height_m=8.0,
                sides=4,
                orientation=LoopOrientation.HORIZONTAL,
            ),
            "loop",
            4,
            GeometryViewMode.PLAN,
            ("Quad loop", "orientation horizontal", "height 8.00 m"),
        ),
        FamilyCase(
            "magnetic_loop",
            MagneticLoopParameters(
                frequency_hz=7_100_000.0,
                diameter_m=1.0,
                height_m=1.5,
                sides=8,
                gap_length_m=0.05,
            ),
            "magnetic_loop",
            10,
            GeometryViewMode.ELEVATION,
            ("Magnetic loop", "diameter 1.00 m", "gap 0.050 m", "200.000 pF"),
        ),
        FamilyCase(
            "ocfd",
            OCFDParameters(frequency_hz=7_100_000.0, total_length_m=40.0),
            "ocfd",
            1,
            GeometryViewMode.ELEVATION,
            ("Off-center-fed dipole", "feed offset"),
        ),
        FamilyCase(
            "vertical",
            VerticalParameters(
                frequency_hz=7_100_000.0,
                height_m=10.0,
                radial_count=4,
                radial_length_m=5.2,
            ),
            "vertical",
            5,
            GeometryViewMode.ELEVATION,
            ("Vertical", "radials 4"),
        ),
        FamilyCase(
            "vertical_top_hat",
            VerticalParameters(
                frequency_hz=7_100_000.0,
                height_m=5.0,
                base_height_m=0.25,
                radial_count=4,
                radial_length_m=2.5,
                top_hat_enabled=True,
                top_hat_radius_m=0.75,
                top_hat_wire_count=4,
                loading_coil_enabled=True,
                loading_coil_offset_m=0.0,
                loading_coil_inductance_h=10e-6,
            ),
            "vertical",
            9,
            GeometryViewMode.ELEVATION,
            ("Vertical", "capacitive top hat 4 x 0.75 m", "loading coil"),
        ),
        FamilyCase(
            "inverted_v",
            InvertedVParameters(
                frequency_hz=7_100_000.0,
                leg_length_m=10.0,
                apex_height_m=12.0,
            ),
            "inverted_v",
            2,
            GeometryViewMode.ELEVATION,
            ("Inverted-V", "included angle"),
        ),
        FamilyCase(
            "inverted_l",
            InvertedLParameters(
                frequency_hz=7_100_000.0,
                vertical_height_m=10.0,
                horizontal_length_m=20.0,
                base_height_m=1.0,
            ),
            "inverted_l",
            2,
            GeometryViewMode.ELEVATION,
            ("Inverted L", "vertical length", "horizontal length"),
        ),
        FamilyCase(
            "yagi",
            YagiParameters(
                frequency_hz=14_100_000.0,
                elements=(
                    YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
                    YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
                ),
                height_m=10.0,
            ),
            "yagi",
            2,
            GeometryViewMode.PLAN,
            ("Yagi", "elements 2"),
        ),
        FamilyCase(
            "yagi_tapered",
            YagiParameters(
                frequency_hz=14_100_000.0,
                elements=(
                    YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
                    YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
                ),
                height_m=10.0,
                taper_tip_length_m=0.3,
                taper_tip_radius_m=0.0005,
            ),
            "yagi",
            6,
            GeometryViewMode.PLAN,
            ("Yagi", "elements 2", "tips"),
        ),
        FamilyCase(
            "log_periodic",
            log_periodic_parameters(frequency_hz=28_000_000.0),
            "log_periodic",
            4,
            GeometryViewMode.PLAN,
            ("Log-periodic", "elements 4", "boom"),
        ),
        FamilyCase(
            "moxon",
            MoxonParameters(
                frequency_hz=14_100_000.0,
                width_m=10.0,
                depth_m=3.0,
                reflector_tip_m=1.0,
                driven_tip_m=1.0,
                height_m=10.0,
            ),
            "moxon",
            6,
            GeometryViewMode.PLAN,
            ("Moxon", "gap"),
        ),
        FamilyCase(
            "yagi_folded",
            YagiParameters(
                frequency_hz=14_100_000.0,
                elements=(
                    YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
                    YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
                ),
                height_m=10.0,
                driven_folded=True,
                driven_fold_spacing_m=0.1,
            ),
            "yagi",
            5,
            GeometryViewMode.PLAN,
            ("Yagi", "elements 2", "folded driven"),
        ),
        FamilyCase(
            "yagi_hairpin",
            YagiParameters(
                frequency_hz=14_100_000.0,
                elements=(
                    YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
                    YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
                ),
                height_m=10.0,
                match_type=YagiMatchType.BETA_HAIRPIN,
                match_length_m=0.2,
                match_spacing_m=0.1,
            ),
            "yagi",
            7,
            GeometryViewMode.PLAN,
            ("Yagi", "elements 2", "beta / hairpin"),
        ),
        FamilyCase(
            "yagi_gamma",
            YagiParameters(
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
            ),
            "yagi",
            7,
            GeometryViewMode.PLAN,
            (
                "Yagi",
                "elements 2",
                "gamma match",
                "MoMWire-only",
                "no measured reference",
                "rod 0.20 m",
                "capacitor 50.000 pF",
            ),
        ),
        FamilyCase(
            "yagi_gamma_vertical",
            YagiParameters(
                frequency_hz=14_100_000.0,
                elements=(
                    YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
                    YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
                ),
                height_m=10.0,
                polarization=Polarization.VERTICAL,
                match_type=YagiMatchType.GAMMA,
                match_length_m=0.2,
                match_spacing_m=0.1,
            ),
            "yagi",
            7,
            GeometryViewMode.ELEVATION,
            (
                "Yagi",
                "elements 2",
                "polarization vertical",
                "gamma match",
            ),
        ),
        FamilyCase(
            "yagi_vertical",
            YagiParameters(
                frequency_hz=14_100_000.0,
                elements=(
                    YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
                    YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
                ),
                height_m=10.0,
                polarization=Polarization.VERTICAL,
            ),
            "yagi",
            2,
            GeometryViewMode.ELEVATION,
            ("Yagi", "elements 2", "polarization vertical"),
        ),
        FamilyCase(
            "moxon_vertical",
            MoxonParameters(
                frequency_hz=14_100_000.0,
                width_m=10.0,
                depth_m=3.0,
                reflector_tip_m=1.0,
                driven_tip_m=1.0,
                height_m=10.0,
                polarization=Polarization.VERTICAL,
            ),
            "moxon",
            6,
            GeometryViewMode.ELEVATION,
            ("Moxon", "gap", "polarization vertical"),
        ),
        FamilyCase(
            "fan",
            FanDipoleParameters(
                frequency_hz=7_100_000.0,
                elements=(FanElement(20.0, 120.0), FanElement(10.0, 90.0)),
                apex_height_m=12.0,
            ),
            "fan_dipole",
            4,
            GeometryViewMode.ELEVATION,
            ("Fan dipole", "elements 2"),
        ),
        FamilyCase(
            "endfed",
            EndFedParameters(
                frequency_hz=7_100_000.0,
                length_m=20.0,
                feed_height_m=2.0,
                end_height_m=10.0,
            ),
            "endfed",
            1,
            GeometryViewMode.ELEVATION,
            ("End-fed wire", "wire length 20.00 m"),
        ),
        FamilyCase(
            "shortened_endfed_80_10",
            shortened_efhw_80_10_parameters(),
            "endfed",
            4,
            GeometryViewMode.ELEVATION,
            (
                "End-fed wire",
                "wire length 22.74 m",
                "loading coil 110.0 µH",
                "feed section",
                "installation return",
            ),
        ),
        FamilyCase(
            "shortened_endfed_40_10",
            shortened_efhw_40_10_parameters(),
            "endfed",
            4,
            GeometryViewMode.ELEVATION,
            (
                "End-fed wire",
                "wire length 11.86 m",
                "loading coil 23.0 µH",
                "feed section",
                "installation return",
            ),
        ),
        FamilyCase(
            "jpole",
            JPoleParameters(
                frequency_hz=220_000_000.0,
                radiator_height_m=1.0,
                stub_length_m=0.5,
                spacing_m=0.05,
                feed_offset_m=0.1,
                base_height_m=0.25,
                folded=True,
            ),
            "j_pole",
            5,
            GeometryViewMode.ELEVATION,
            ("Slim Jim",),
        ),
        FamilyCase(
            "ringo",
            RingoParameters(
                frequency_hz=29_000_000.0,
                radiator_height_m=5.0,
                ring_diameter_m=0.5,
                ring_height_m=0.25,
                ring_sides=16,
            ),
            "ringo",
            18,
            GeometryViewMode.ELEVATION,
            ("Ringo", "diameter 0.50 m"),
        ),
        FamilyCase(
            "flower_pot",
            flower_pot_2m(),
            "flower_pot",
            2,
            GeometryViewMode.ELEVATION,
            ("Flower Pot", "top cut length", "choke height 0.045 m", "electrical total"),
        ),
        FamilyCase(
            "half_square",
            scv_parameters(ScvKind.HALF_SQUARE, 7_150_000.0),
            "half_square",
            3,
            GeometryViewMode.ELEVATION,
            (
                "Half square",
                "overall horizontal length",
                "vertical length",
                "vertical elements 2",
            ),
        ),
        FamilyCase(
            "loaded_dipole",
            loaded_dipole_parameters(),
            "loaded_dipole",
            1,
            GeometryViewMode.ELEVATION,
            (
                "Loaded / linked dipole",
                "active length",
                "full length",
                "link / coil offset",
                "state",
            ),
        ),
        FamilyCase(
            "stacked_yagi",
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
            ),
            "stacked_yagi",
            4,
            GeometryViewMode.ELEVATION,
            ("Stacked Yagi", "levels 2", "level spacing", "phase step"),
        ),
        FamilyCase(
            "phased_vertical",
            phased_vertical_parameters(
                frequency_hz=14_100_000.0,
                element_count=2,
                height_m=5.0,
                spacing_m=5.2,
                phase_step_deg=90.0,
                radial_count=4,
                radial_length_m=5.0,
            ),
            "phased_vertical",
            10,
            GeometryViewMode.ELEVATION,
            (
                "Phased vertical array",
                "verticals 2",
                "element spacing",
                "phase step",
                "amplitude taper",
            ),
        ),
        FamilyCase(
            "hexbeam",
            published_hexbeam_parameters(),
            "hexbeam",
            10,
            GeometryViewMode.PLAN,
            (
                "Hexbeam",
                "driver half-length",
                "reflector half-length",
                "turning radius",
                "tip gap",
            ),
        ),
        FamilyCase(
            "trap_yagi",
            trap_yagi_parameters(
                frequency_hz=7_100_000.0,
                high_band_frequency_hz=14_100_000.0,
                element_count=3,
                driven_length_m=20.0,
                reflector_spacing_m=4.0,
                director_spacing_m=3.0,
                trap_inset_m=3.0,
                trap_frequency_hz=14_100_000.0,
            ),
            "trap_yagi",
            3,
            GeometryViewMode.PLAN,
            (
                "Trapped Yagi",
                "elements 3",
                "driven element length",
                "trap inset",
                "trap frequency",
            ),
        ),
        FamilyCase(
            "discone",
            discone_parameters(
                frequency_hz=145_000_000.0,
                cone_height_m=0.5,
                cone_radius_m=0.3,
                disc_radius_m=0.5,
                base_height_m=0.5,
                wire_count=6,
            ),
            "discone",
            13,
            GeometryViewMode.ELEVATION,
            (
                "Discone",
                "radial wires 6",
                "cone height",
                "cone base radius",
                "disc radius",
            ),
        ),
        FamilyCase(
            "quad_beam",
            quad_beam_parameters(
                frequency_hz=14_100_000.0,
                element_count=3,
                loop_side_m=5.0,
                reflector_spacing_m=4.0,
                director_spacing_m=3.0,
                height_m=2.5,
            ),
            "quad_beam",
            12,
            GeometryViewMode.ELEVATION,
            (
                "Quad beam",
                "loops 3",
                "driven loop side",
                "reflector spacing",
                "director spacing",
                "boom length",
            ),
        ),
        FamilyCase(
            "quagi",
            quagi_parameters(frequency_hz=146_000_000.0, height_m=10.0),
            "quagi",
            13,
            GeometryViewMode.ELEVATION,
            (
                "Quagi",
                "elements 7",
                "directors 5",
                "reflector loop side",
                "driven loop side",
                "driven spacing",
                "boom length",
            ),
        ),
        FamilyCase(
            "phased_beam",
            phased_beam_parameters(PhasedBeamPreset.ZL_SPECIAL_10M),
            "phased_beam",
            2,
            GeometryViewMode.PLAN,
            (
                "ZL Special",
                "forward element",
                "rear element",
                "spacing",
                "phase-line impedance",
            ),
        ),
        FamilyCase(
            "phased_beam_hb9cv_vertical",
            phased_beam_parameters(
                PhasedBeamPreset.HB9CV_10M,
                height_m=15.0,
                polarization=Polarization.VERTICAL,
            ),
            "phased_beam",
            2,
            GeometryViewMode.ELEVATION,
            (
                "HB9CV",
                "forward element",
                "rear element",
                "spacing",
                "vertical",
            ),
        ),
        FamilyCase(
            "k9ay",
            terminated_loop_parameters(TerminatedLoopPreset.K9AY_160M),
            "terminated_loop",
            5,
            GeometryViewMode.ELEVATION,
            (
                "K9AY",
                "variant k9ay",
                "loop width / apex distance 9.14 m",
                "bottom height 0.30 m",
                "top height 7.62 m",
                "termination 390",
                "feed transformer ratio 9:1",
            ),
        ),
        FamilyCase(
            "flag",
            terminated_loop_parameters(TerminatedLoopPreset.FLAG_160M),
            "terminated_loop",
            4,
            GeometryViewMode.ELEVATION,
            (
                "Flag",
                "variant flag",
                "loop width / apex distance 8.84 m",
                "bottom height 2.00 m",
                "top height 6.27 m",
                "termination 900",
                "feed transformer ratio 16:1",
            ),
        ),
        FamilyCase(
            "pennant",
            terminated_loop_parameters(TerminatedLoopPreset.PENNANT_160M),
            "terminated_loop",
            3,
            GeometryViewMode.ELEVATION,
            (
                "Pennant",
                "variant pennant",
                "loop width / apex distance 8.84 m",
                "bottom height 2.00 m",
                "top height 6.27 m",
                "termination 900",
                "feed transformer ratio 16:1",
            ),
        ),
        FamilyCase(
            "trapped_vertical_two_band",
            trapped_vertical_parameters(TrappedVerticalPreset.TWO_BAND_40_20),
            "trapped_vertical",
            5,
            GeometryViewMode.ELEVATION,
            (
                "Trapped vertical",
                "bands 7.100 MHz, 14.200 MHz",
                "radiator height 7.10 m",
                "base height 2.00 m",
                "traps 1",
                "radials 4",
            ),
        ),
        FamilyCase(
            "trapped_vertical_four_band",
            trapped_vertical_parameters(TrappedVerticalPreset.FOUR_BAND_40_20_15_10),
            "trapped_vertical",
            5,
            GeometryViewMode.ELEVATION,
            (
                "Trapped vertical",
                "bands 7.100 MHz, 14.200 MHz, 21.200 MHz, 28.500 MHz",
                "radiator height 8.30 m",
                "base height 7.42 m",
                "traps 1",
                "radials 4",
            ),
        ),
        FamilyCase(
            "eggbeater_70cm",
            eggbeater_parameters(EggbeaterPreset.EGGBEATER_70CM_M2),
            "eggbeater",
            40,
            GeometryViewMode.ELEVATION,
            (
                "Eggbeater / Turnstile",
                "variant Eggbeater",
                "frequency (mhz) 432.000 MHz",
                "height 2.00 m",
                "top height 2.24 m",
                "crossing separation 0.005 m",
                "loop wire length 0.74 m",
                "loop diameter 0.24 m",
                "radials 8 x 0.23 m",
            ),
        ),
        FamilyCase(
            "turnstile_6m",
            eggbeater_parameters(EggbeaterPreset.TURNSTILE_6M_CEBIK),
            "eggbeater",
            2,
            GeometryViewMode.PLAN,
            (
                "Eggbeater / Turnstile",
                "variant Turnstile",
                "frequency (mhz) 50.500 MHz",
                "height 5.94 m",
                "crossing separation 0.030 m",
                "dipole length 2.83 m",
                "phase-line electrical length 90° / 70 Ω",
            ),
        ),
        FamilyCase(
            "beverage",
            beverage_parameters(frequency_hz=7_100_000.0, length_m=42.0),
            "beverage",
            3,
            GeometryViewMode.ELEVATION,
            ("Beverage", "length", "height", "termination", "transformer"),
        ),
        FamilyCase(
            "biquad",
            biquad_parameters(BiquadKind.SINGLE),
            "biquad",
            11,
            GeometryViewMode.ELEVATION,
            (
                "Biquad",
                "loops 2",
                "loop side",
                "stack height",
                "reflector",
            ),
        ),
        FamilyCase(
            "double_biquad",
            biquad_parameters(BiquadKind.DOUBLE),
            "double_biquad",
            17,
            GeometryViewMode.ELEVATION,
            ("Double biquad", "loops 4", "loop side", "stack height"),
        ),
        FamilyCase(
            "bobtail_curtain",
            scv_parameters(ScvKind.BOBTAIL_CURTAIN, 7_150_000.0),
            "bobtail_curtain",
            5,
            GeometryViewMode.ELEVATION,
            ("Bobtail curtain", "overall horizontal length", "vertical elements 3"),
        ),
        FamilyCase(
            "typed_zepp",
            zepp_starting_parameters(),
            "zepp",
            4,
            GeometryViewMode.ELEVATION,
            ("Zepp", "radiator 20.06 m", "stub 10.03 m", "spacing 0.050 m"),
        ),
        FamilyCase(
            "zepp",
            zepp_parameters(),
            "zepp",
            4,
            GeometryViewMode.ELEVATION,
            ("Zepp", "stub 10.03 m", "spacing 0.050 m"),
        ),
        FamilyCase(
            "custom",
            CustomAntennaParameters(
                frequency_hz=7_100_000.0,
                wires=(
                    Wire(
                        "w1",
                        Point3D(-3.0, 0.0, 5.0),
                        Point3D(3.0, 2.0, 9.0),
                        0.001,
                        COPPER,
                    ),
                ),
                feed=FeedPoint("w1", 2.0),
            ),
            "custom",
            1,
            GeometryViewMode.ELEVATION,
            ("Custom", "overall dimensions"),
        ),
    )


CASES = _cases()


def _scene(case: FamilyCase, mode: GeometryViewMode) -> GeometryScene:
    return build_scene(
        case.parameters.to_antenna(),
        antenna_type=case.antenna_type,
        parameters=case.parameters,
        display_name=None,
        mode=mode,
        translator=TRANSLATOR,
        unit_system=UnitSystem.METRIC,
    )


@pytest.mark.parametrize("case", list(CASES), ids=lambda case: case.name)
@pytest.mark.parametrize("mode", [GeometryViewMode.ELEVATION, GeometryViewMode.PLAN])
def test_family_scene_preserves_wires_and_positive_dimensions(
    case: FamilyCase,
    mode: GeometryViewMode,
) -> None:
    model = case.parameters.to_antenna()
    scene = _scene(case, mode)
    model_only = sum(1 for wire in model.wires if is_model_only_wire(wire.id))

    assert sum(1 for polyline in scene.polylines if polyline.role == "wire") == case.wires
    assert len(model.wires) - model_only == case.wires
    assert scene.summary
    assert any(marker.kind == "feed" for marker in scene.markers)
    if scene.show_ground:
        assert scene.ground_y_m is not None
    for polyline in scene.polylines:
        assert len(polyline.points) >= 2
        assert all(
            math.isfinite(point.x_m) and math.isfinite(point.y_m) for point in polyline.points
        )
    for dimension in scene.dimensions:
        assert dimension.text
        assert dimension.start.distance_to(dimension.end) > 0.0
    for angular in scene.angular_dimensions:
        assert angular.text
        assert angular.center.distance_to(angular.first) > 0.0
        assert angular.center.distance_to(angular.second) > 0.0
    for expected in case.summary_parts:
        assert expected in scene.summary


_DIMENSION_VALUE = re.compile(r"(-?\d+(?:\.\d+)?)\s*(m|mm|cm|ft|in)?")
_UNIT_TO_METERS = {
    None: 1.0,
    "m": 1.0,
    "mm": 0.001,
    "cm": 0.01,
    "ft": 0.3048,
    "in": 0.0254,
}


def _dimension_value_m(text: str) -> float | None:
    match = _DIMENSION_VALUE.search(text)
    if match is None:
        return None
    return float(match.group(1)) * _UNIT_TO_METERS[match.group(2)]


@pytest.mark.parametrize("case", list(CASES), ids=lambda case: case.name)
@pytest.mark.parametrize("mode", [GeometryViewMode.ELEVATION, GeometryViewMode.PLAN])
def test_dimension_text_matches_its_anchor_distance(
    case: FamilyCase,
    mode: GeometryViewMode,
) -> None:
    scene = _scene(case, mode)

    for dimension in scene.dimensions:
        value_m = _dimension_value_m(dimension.text)
        if value_m is None:
            continue
        anchor_m = dimension.start.distance_to(dimension.end)
        tolerance = max(0.0005, abs(value_m) * 0.01)
        assert abs(value_m - anchor_m) <= tolerance, (
            f"{case.name}:{mode.value} dimension {dimension.text!r} "
            f"does not match its {anchor_m:.4f} m anchor"
        )


@pytest.mark.parametrize("case", list(CASES), ids=lambda case: case.name)
def test_family_default_view_matches_geometry_policy(case: FamilyCase) -> None:
    assert recommended_view(case.parameters.to_antenna()) is case.default_view


def test_construction_view_uses_the_family_principal_plane() -> None:
    jpole = JPoleParameters(
        frequency_hz=220_000_000.0,
        radiator_height_m=1.0,
        stub_length_m=0.5,
        spacing_m=0.05,
        feed_offset_m=0.1,
    )
    yagi = YagiParameters(
        frequency_hz=14_100_000.0,
        elements=(
            YagiElement(position_m=0.0, length_m=10.0, radius_m=0.001),
            YagiElement(position_m=2.0, length_m=9.5, radius_m=0.001),
        ),
        height_m=10.0,
    )
    quad = quad_beam_parameters(
        frequency_hz=14_100_000.0,
        element_count=2,
        loop_side_m=5.0,
        reflector_spacing_m=4.0,
        height_m=2.5,
    )
    quagi = quagi_parameters(frequency_hz=146_000_000.0, height_m=10.0)

    assert (
        construction_view(jpole.to_antenna(), antenna_type="j_pole") is GeometryViewMode.ELEVATION
    )
    assert construction_view(yagi.to_antenna(), antenna_type="yagi") is GeometryViewMode.PLAN
    assert construction_view(quad.to_antenna(), antenna_type="quad_beam") is GeometryViewMode.PLAN
    assert construction_view(quagi.to_antenna(), antenna_type="quagi") is GeometryViewMode.PLAN
    eggbeater = eggbeater_parameters(EggbeaterPreset.EGGBEATER_70CM_M2)
    turnstile = eggbeater_parameters(EggbeaterPreset.TURNSTILE_6M_CEBIK)
    assert (
        construction_view(eggbeater.to_antenna(), antenna_type="eggbeater")
        is GeometryViewMode.ELEVATION
    )
    assert (
        construction_view(turnstile.to_antenna(), antenna_type="eggbeater") is GeometryViewMode.PLAN
    )


@pytest.mark.parametrize(
    "parameters",
    [
        eggbeater_parameters(EggbeaterPreset.EGGBEATER_70CM_M2),
        eggbeater_parameters(EggbeaterPreset.TURNSTILE_6M_CEBIK),
    ],
    ids=["eggbeater", "turnstile"],
)
def test_eggbeater_family_construction_view_does_not_collapse_a_wire(
    parameters: object,
) -> None:
    model = parameters.to_antenna()
    view = construction_view(model, antenna_type="eggbeater")
    scene = build_scene(
        model,
        antenna_type="eggbeater",
        parameters=parameters,
        display_name=None,
        mode=view,
        translator=TRANSLATOR,
        unit_system=UnitSystem.METRIC,
    )

    wire_polylines = [polyline for polyline in scene.polylines if polyline.role == "wire"]
    assert len(wire_polylines) == len(model.wires)
    for polyline in wire_polylines:
        assert polyline.points[0] != polyline.points[-1]


@pytest.mark.parametrize("case", list(CASES), ids=lambda case: case.name)
def test_family_layout_is_inside_safe_area_without_label_overlap(
    qtbot: QtBot,
    case: FamilyCase,
) -> None:
    del qtbot
    scene = _scene(case, GeometryViewMode.ELEVATION)
    safe, placed = _layout(scene, 900, 450)

    for index, first in enumerate(placed):
        assert safe.contains(first.text_rect)
        for second in placed[index + 1 :]:
            assert not first.text_rect.intersects(second.text_rect)


@pytest.mark.parametrize(
    "case",
    [case for case in CASES if case.name in {"eggbeater_70cm", "turnstile_6m"}],
    ids=lambda case: case.name,
)
@pytest.mark.parametrize("mode", [GeometryViewMode.ELEVATION, GeometryViewMode.PLAN])
def test_eggbeater_family_layout_fits_minimum_size(
    qtbot: QtBot,
    case: FamilyCase,
    mode: GeometryViewMode,
) -> None:
    del qtbot
    scene = _scene(case, mode)
    safe, placed = _layout(scene, 360, 240)

    for index, first in enumerate(placed):
        assert safe.contains(first.text_rect)
        for second in placed[index + 1 :]:
            assert not first.text_rect.intersects(second.text_rect)


def test_flower_pot_scene_separates_the_physical_feed_from_the_nec_source() -> None:
    parameters = flower_pot_2m()
    scene = build_scene(
        parameters.to_antenna(),
        antenna_type="flower_pot",
        parameters=parameters,
        display_name=None,
        mode=GeometryViewMode.ELEVATION,
        translator=TRANSLATOR,
        unit_system=UnitSystem.METRIC,
    )

    feed_markers = [marker for marker in scene.markers if marker.kind == "feed"]
    source_markers = [marker for marker in scene.markers if marker.kind == "source"]
    assert len(feed_markers) == 1
    assert len(source_markers) == 1
    assert feed_markers[0].label == "Feed"
    assert source_markers[0].label == "NEC equivalent source"
    assert source_markers[0].point.y_m - feed_markers[0].point.y_m == pytest.approx(
        parameters.physical_junction_height_m - parameters.physical_feed_height_m
    )
    assert any(
        dimension.label and "choke height" in dimension.label.lower()
        for dimension in scene.dimensions
    )


def test_loop_shape_signature_tracks_the_side_count() -> None:
    for sides in (3, 4, 16):
        parameters = LoopParameters(
            frequency_hz=7_100_000.0,
            circumference_m=40.0,
            height_m=8.0,
            sides=sides,
        )
        scene = build_scene(
            parameters.to_antenna(),
            antenna_type="loop",
            parameters=parameters,
            display_name=None,
            mode=GeometryViewMode.ELEVATION,
            translator=TRANSLATOR,
            unit_system=UnitSystem.METRIC,
        )
        vertices = {
            (round(point.x_m, 6), round(point.y_m, 6))
            for polyline in scene.polylines
            for point in polyline.points
        }
        assert len(scene.polylines) == sides
        assert len(vertices) == sides


def test_every_domain_antenna_type_has_a_presentation_family() -> None:
    from antennadesk.domain.antennas import (
        cobweb,
        custom,
        dipole,
        eggbeater,
        endfed,
        fan_dipole,
        flower_pot,
        folded_dipole,
        inverted_l,
        inverted_v,
        j_pole,
        log_periodic,
        loop,
        magnetic_loop,
        moxon,
        ocfd,
        ringo,
        scv,
        stacked_yagi,
        t2fd,
        terminated_loop,
        trapped_vertical,
        vertical,
        yagi,
    )

    modules = (
        cobweb,
        custom,
        dipole,
        eggbeater,
        endfed,
        fan_dipole,
        flower_pot,
        folded_dipole,
        inverted_l,
        inverted_v,
        j_pole,
        log_periodic,
        loop,
        magnetic_loop,
        moxon,
        ocfd,
        ringo,
        scv,
        stacked_yagi,
        t2fd,
        terminated_loop,
        trapped_vertical,
        vertical,
        yagi,
    )
    domain_types = {
        value
        for module in modules
        for name, value in vars(module).items()
        if name.startswith("ANTENNA_TYPE_") and isinstance(value, str)
    }

    assert domain_types <= SUPPORTED_PRESENTATION_TYPES


def test_legacy_generator_ids_map_to_presentation_types() -> None:
    parameters = (
        JPoleParameters(
            frequency_hz=220_000_000.0,
            radiator_height_m=1.0,
            stub_length_m=0.5,
            spacing_m=0.05,
            folded=True,
        ),
        RingoParameters(
            frequency_hz=29_000_000.0,
            radiator_height_m=5.0,
            ring_diameter_m=0.5,
        ),
        InvertedLParameters(
            frequency_hz=7_100_000.0,
            vertical_height_m=10.0,
            horizontal_length_m=20.0,
        ),
        MagneticLoopParameters(
            frequency_hz=7_100_000.0,
            diameter_m=1.0,
        ),
        VerticalParameters(frequency_hz=7_100_000.0, height_m=10.0),
        OCFDParameters(frequency_hz=7_100_000.0, total_length_m=40.0),
        EndFedParameters(frequency_hz=7_100_000.0, length_m=20.0),
        scv_parameters(ScvKind.HALF_SQUARE, 7_150_000.0),
        scv_parameters(ScvKind.BOBTAIL_CURTAIN, 7_150_000.0),
    )

    for item in parameters:
        custom = item.to_custom_parameters()
        assert effective_antenna_type("custom", custom) is not None


def _layout(scene: GeometryScene, width: int, height: int):
    safe = QRectF(12.0, 54.0, width - 24.0, height - 108.0)
    bounds = scene.bounds()
    assert bounds is not None
    min_point, max_point = bounds
    span_x = max(max_point.x_m - min_point.x_m, 1e-6)
    span_y = max(max_point.y_m - min_point.y_m, 1e-6)
    margin = min(max(38.0, safe.width() * 0.10), 90.0)
    available = QRectF(
        safe.left() + margin,
        safe.top() + 12.0,
        safe.width() - 2.0 * margin,
        safe.height() - 54.0,
    )
    scale = min(available.width() / span_x, available.height() / span_y)
    transform = SceneTransform(
        center_scene=ScenePoint(
            (min_point.x_m + max_point.x_m) / 2.0,
            (min_point.y_m + max_point.y_m) / 2.0,
        ),
        center_screen=available.center(),
        scale=scale,
        pan=QRectF().topLeft(),
    )
    points = [transform.to_screen(point) for point in scene.points()]
    geometry = QRectF(
        min(point.x() for point in points),
        min(point.y() for point in points),
        max(point.x() for point in points) - min(point.x() for point in points),
        max(point.y() for point in points) - min(point.y() for point in points),
    )
    return safe, layout_dimensions(
        scene,
        transform,
        safe,
        geometry,
        (),
        QFontMetricsF(QFont("Sans Serif", 8)),
    )


GOLDEN_PATH = Path(__file__).with_name("golden_scenes.json")


def _rounded(value: float) -> float:
    rounded = round(value, 6)
    return 0.0 if rounded == 0.0 else rounded


def _snapshot(case: FamilyCase, mode: GeometryViewMode) -> str:
    scene = _scene(case, mode)
    data = {
        "polylines": [
            [[_rounded(point.x_m), _rounded(point.y_m)] for point in polyline.points]
            for polyline in scene.polylines
        ],
        "markers": sorted(
            [
                [marker.kind, _rounded(marker.point.x_m), _rounded(marker.point.y_m)]
                for marker in scene.markers
            ]
        ),
        "dimensions": sorted(
            [
                [
                    _rounded(dimension.start.x_m),
                    _rounded(dimension.start.y_m),
                    _rounded(dimension.end.x_m),
                    _rounded(dimension.end.y_m),
                    dimension.text,
                ]
                for dimension in scene.dimensions
            ]
        ),
        "angular": sorted(
            [
                [
                    _rounded(dimension.center.x_m),
                    _rounded(dimension.center.y_m),
                    _rounded(dimension.first.x_m),
                    _rounded(dimension.first.y_m),
                    _rounded(dimension.second.x_m),
                    _rounded(dimension.second.y_m),
                    dimension.text,
                ]
                for dimension in scene.angular_dimensions
            ]
        ),
        "show_ground": scene.show_ground,
        "ground_y_m": (_rounded(scene.ground_y_m) if scene.ground_y_m is not None else None),
        "is_plan": scene.is_plan,
        "insets": [
            {
                "label": inset.label,
                "polylines": [
                    [[_rounded(point.x_m), _rounded(point.y_m)] for point in polyline.points]
                    for polyline in inset.polylines
                ],
                "dimensions": [
                    [
                        _rounded(dimension.start.x_m),
                        _rounded(dimension.start.y_m),
                        _rounded(dimension.end.x_m),
                        _rounded(dimension.end.y_m),
                        dimension.text,
                    ]
                    for dimension in inset.dimensions
                ],
            }
            for inset in scene.insets
        ],
    }
    encoded = json.dumps(data, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def test_scene_snapshots_are_stable() -> None:
    snapshots = {
        f"{case.name}:{mode.value}": _snapshot(case, mode)
        for case in CASES
        for mode in (GeometryViewMode.ELEVATION, GeometryViewMode.PLAN)
    }
    if os.environ.get("UPDATE_GEOMETRY_GOLDENS") == "1":
        GOLDEN_PATH.write_text(
            json.dumps(snapshots, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        return
    assert GOLDEN_PATH.is_file(), (
        "geometry golden snapshots are missing; run with UPDATE_GEOMETRY_GOLDENS=1 to create them"
    )
    expected = json.loads(GOLDEN_PATH.read_text(encoding="utf-8"))
    assert snapshots == expected
