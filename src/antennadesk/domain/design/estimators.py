# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Frequency-first dimension estimators for the current antenna families."""

from __future__ import annotations

import math

from ..antennas.cobweb import (
    ANTENNA_TYPE_COBWEB,
    COBWEB_REFERENCE_HEIGHT_M,
    COBWEB_REFERENCE_TRANSFORMER_RATIO,
    G3TXQ_COBWEB_BANDS,
    CobwebBand,
    CobwebParameters,
)
from ..antennas.custom import ANTENNA_TYPE_CUSTOM
from ..antennas.design import AntennaDesignParameters, antenna_type_for
from ..antennas.dipole import (
    ANTENNA_TYPE_WIRE_DIPOLE,
    DipoleOrientation,
    DipoleParameters,
)
from ..antennas.eggbeater import (
    ANTENNA_TYPE_EGGBEATER,
    CEBIK_TURNSTILE_BAND_HIGH_HZ,
    CEBIK_TURNSTILE_BAND_LOW_HZ,
    CEBIK_TURNSTILE_REFERENCE_HEIGHT_M,
    CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_ELECTRICAL_DEG,
    CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_IMPEDANCE_OHM,
    CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_VELOCITY_FACTOR,
    CEBIK_TURNSTILE_REFERENCE_WIRE_RADIUS_M,
    M2_EB144_BAND_HIGH_HZ,
    M2_EB144_BAND_LOW_HZ,
    M2_EB432_BAND_HIGH_HZ,
    M2_EB432_BAND_LOW_HZ,
    EggbeaterParameters,
    EggbeaterPreset,
    EggbeaterVariant,
    eggbeater_parameters,
)
from ..antennas.endfed import (
    ANTENNA_TYPE_ENDFED,
    EndFedParameters,
    EndFedPreset,
)
from ..antennas.fan_dipole import (
    ANTENNA_TYPE_FAN_DIPOLE,
    FanDipoleParameters,
    FanElement,
)
from ..antennas.flower_pot import (
    ANTENNA_TYPE_FLOWER_POT,
    FLOWER_POT_2M_CHOKE_HEIGHT_M,
    FLOWER_POT_2M_FREQUENCY_HZ,
    FLOWER_POT_6M_CHOKE_HEIGHT_M,
    FLOWER_POT_6M_FREQUENCY_HZ,
    FLOWER_POT_ELECTRICAL_LENGTH_SCALE,
    FlowerPotParameters,
)
from ..antennas.folded_dipole import (
    ANTENNA_TYPE_FOLDED_DIPOLE,
    FOLDED_DIPOLE_REFERENCE_TRANSFORMER_RATIO,
    FoldedDipoleParameters,
)
from ..antennas.hexbeam import (
    ANTENNA_TYPE_HEXBEAM,
    published_hexbeam_parameters,
)
from ..antennas.inverted_v import ANTENNA_TYPE_INVERTED_V, InvertedVParameters
from ..antennas.j_pole import ANTENNA_TYPE_J_POLE, JPoleParameters
from ..antennas.loop import (
    ANTENNA_TYPE_LOOP,
    LOOP_REFERENCE_TRANSFORMER_RATIO,
    LoopParameters,
)
from ..antennas.moxon import ANTENNA_TYPE_MOXON, moxon_20m_wire
from ..antennas.ocfd import (
    ANTENNA_TYPE_OCFD,
    OCFD_REFERENCE_TRANSFORMER_RATIO,
    OCFDParameters,
)
from ..antennas.phased_beam import (
    ANTENNA_TYPE_PHASED_BEAM,
    PhasedBeamParameters,
    PhasedBeamPreset,
    phased_beam_minimum_height_m,
    phased_beam_parameters,
)
from ..antennas.polarization import Polarization
from ..antennas.quad_beam import ANTENNA_TYPE_QUAD_BEAM, quad_beam_parameters
from ..antennas.quagi import (
    ANTENNA_TYPE_QUAGI,
    QuagiParameters,
    QuagiPreset,
    quagi_minimum_height_m,
    quagi_parameters,
)
from ..antennas.ringo import ANTENNA_TYPE_RINGO, RingoParameters
from ..antennas.t2fd import ANTENNA_TYPE_T2FD, T2FDParameters, t2fd_starting_dimensions
from ..antennas.terminated_loop import (
    ANTENNA_TYPE_TERMINATED_LOOP,
    K9AY_REFERENCE_FREQUENCY_160M_HZ,
    TerminatedLoopPreset,
    TerminatedLoopVariant,
    terminated_loop_parameters,
)
from ..antennas.trapped_vertical import (
    ANTENNA_TYPE_TRAPPED_VERTICAL,
    I3RKE_REFERENCE_BAND_IDS,
    K2GU_REFERENCE_BAND_IDS,
    TrappedVerticalParameters,
    TrappedVerticalPreset,
    TrappedVerticalRadialGroup,
    TrappedVerticalTrap,
    trapped_vertical_parameters,
)
from ..antennas.vertical import ANTENNA_TYPE_VERTICAL, VerticalParameters
from ..antennas.yagi import ANTENNA_TYPE_YAGI, YagiElement, YagiParameters
from ..simulation.bands import amateur_band_for
from .estimate import Confidence, DimensionEstimate, DimensionRow, DimensionUnit
from .formulas import (
    FOLDED_SPACING_FACTOR,
    RINGO_REFERENCE_FREQUENCY_HZ,
    SOURCE_ANTENNA_TEST_LAB_EB432,
    SOURCE_APPLICATION_PRESET,
    SOURCE_ARRL_DIPOLE,
    SOURCE_ARRL_EFHW,
    SOURCE_ARRL_LOOP,
    SOURCE_ARRL_QUAGI_432,
    SOURCE_ARRL_VERTICAL,
    SOURCE_CEBIK_MOXON,
    SOURCE_CEBIK_QUAGI,
    SOURCE_CEBIK_T2FD,
    SOURCE_CEBIK_TURNSTILE_QEX,
    SOURCE_CEBIK_ZL_SPECIAL,
    SOURCE_DK7ZB_HB9CV,
    SOURCE_DL6WU_YAGI,
    SOURCE_G3TXQ_COBWEB,
    SOURCE_G3TXQ_HEXBEAM,
    SOURCE_I3RKE_TRAPPED_VERTICAL,
    SOURCE_K2GU_TRAPPED_VERTICAL,
    SOURCE_K6SE_FLAG_PENNANT,
    SOURCE_K9AY_QST_1997,
    SOURCE_M0UKD_J_POLE,
    SOURCE_M2_EB144_EGGBEATER,
    SOURCE_M2_EB432_EGGBEATER,
    SOURCE_PA3A_K9AY,
    SOURCE_PA9X_EFHW,
    SOURCE_VK2ZOI_FLOWER_POT,
    SOURCE_VK4PK_6M_FLOWER_POT,
    default_radial_length_m,
    five_eighth_wave_length_m,
    half_wave_length_m,
    loop_circumference_m,
    quarter_wave_length_m,
    wavelength_m,
)
from .intent import DesignIntent, VerticalForm
from .yagi_reference import MAX_YAGI_ELEMENTS, MIN_YAGI_ELEMENTS, dl6wu_elements

# Application starting point for a half-wave end-fed installation. Both values
# are installation-specific and are documented in the estimator guide.
ENDFED_TRANSFORMER_RATIO = 49.0
ENDFED_COUNTERPOISE_FACTOR = 0.05

# The Cebik 20 m wire Moxon is the only independently published reference in
# this family. Scaling it inside the 20 m amateur band is reference-scaled;
# everything else is a labelled heuristic extrapolation. The starting gap must
# clear two conductor diameters so the thin-wire geometry is buildable.
MOXON_REFERENCE_BAND_HZ = (14_000_000.0, 14_350_000.0)
MOXON_MIN_STARTING_GAP_DIAMETERS = 2.0


class UnsupportedEstimateError(ValueError):
    """The requested family or intent has no estimator."""


def _length_row(label_key: str, value_m: float) -> DimensionRow:
    return DimensionRow(label_key, value_m, DimensionUnit.LENGTH)


def _angle_row(label_key: str, value_deg: float) -> DimensionRow:
    return DimensionRow(label_key, value_deg, DimensionUnit.ANGLE)


def _count_row(label_key: str, value: int | float) -> DimensionRow:
    return DimensionRow(label_key, float(value), DimensionUnit.COUNT)


def estimate_dipole(intent: DesignIntent) -> DimensionEstimate:
    length = half_wave_length_m(intent.frequency_hz)
    parameters = DipoleParameters(
        frequency_hz=intent.frequency_hz,
        total_length_m=length,
        height_m=intent.height_m,
        orientation=intent.orientation,
        azimuth_deg=intent.azimuth_deg,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="dipole.half_wave_end_effect",
        confidence=Confidence.EMPIRICAL,
        tolerance_m=length * 0.03,
        source_ids=(SOURCE_ARRL_DIPOLE,),
        assumptions=("estimator.assumption.height_and_ground",),
        warnings=("estimator.warning.starting_point",),
        rows=(
            _length_row("field.length", length),
            _length_row("field.height", intent.height_m),
        ),
    )


def estimate_folded_dipole(intent: DesignIntent) -> DimensionEstimate:
    length = half_wave_length_m(intent.frequency_hz)
    spacing = max(wavelength_m(intent.frequency_hz) * FOLDED_SPACING_FACTOR, 0.01)
    vertical = intent.orientation is DipoleOrientation.VERTICAL
    height_m = intent.base_height_m if vertical else intent.height_m
    parameters = FoldedDipoleParameters(
        frequency_hz=intent.frequency_hz,
        total_length_m=length,
        height_m=height_m,
        spacing_m=spacing,
        azimuth_deg=intent.azimuth_deg,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
        transformer_ratio=FOLDED_DIPOLE_REFERENCE_TRANSFORMER_RATIO,
        orientation=intent.orientation,
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="folded_dipole.half_wave_end_effect",
        confidence=Confidence.EMPIRICAL,
        tolerance_m=length * 0.03,
        source_ids=(SOURCE_ARRL_DIPOLE,),
        assumptions=("estimator.assumption.height_and_ground",),
        warnings=(
            "estimator.warning.starting_point",
            "estimator.warning.folded_impedance",
        ),
        rows=(
            _length_row("field.element_length", length),
            _length_row("field.spacing", spacing),
            _length_row("field.base_height" if vertical else "field.height", height_m),
        ),
    )


def estimate_loop(intent: DesignIntent) -> DimensionEstimate:
    sides = intent.loop_shape.sides
    circumference = loop_circumference_m(intent.frequency_hz, sides)
    parameters = LoopParameters(
        frequency_hz=intent.frequency_hz,
        circumference_m=circumference,
        height_m=intent.height_m,
        sides=sides,
        azimuth_deg=intent.azimuth_deg,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
        transformer_ratio=LOOP_REFERENCE_TRANSFORMER_RATIO,
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="loop.resonant_circumference",
        confidence=Confidence.EMPIRICAL,
        tolerance_m=circumference * 0.04,
        source_ids=(SOURCE_ARRL_LOOP, SOURCE_APPLICATION_PRESET),
        assumptions=("estimator.assumption.height_and_ground",),
        warnings=(
            "estimator.warning.starting_point",
            "estimator.warning.loop_matching",
        ),
        rows=(
            _length_row("field.circumference", circumference),
            _count_row("field.sides", sides),
            _length_row("field.height", intent.height_m),
        ),
    )


def estimate_quad_beam(intent: DesignIntent) -> DimensionEstimate:
    parameters = quad_beam_parameters(
        frequency_hz=intent.frequency_hz,
        element_count=intent.quad_beam_elements,
        height_m=intent.height_m,
        azimuth_deg=intent.azimuth_deg,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
    )
    rows = [
        _length_row("quad_beam.loop_side", parameters.loop_side_m),
        _length_row("quad_beam.reflector_spacing", parameters.reflector_spacing_m),
    ]
    if parameters.element_count == 3:
        rows.append(_length_row("quad_beam.director_spacing", parameters.director_spacing_m))
    rows.extend(
        (
            _length_row("field.height", parameters.height_m),
            _count_row("quad_beam.element_count", parameters.element_count),
        )
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="quad_beam.quarter_wave_side_fifth_wave_spacing",
        confidence=Confidence.HEURISTIC,
        tolerance_m=parameters.loop_side_m * 0.05,
        source_ids=(SOURCE_APPLICATION_PRESET,),
        assumptions=("estimator.assumption.height_and_ground",),
        warnings=(
            "estimator.warning.starting_point",
            "estimator.warning.quad_beam_tuning",
        ),
        rows=tuple(rows),
    )


def estimate_vertical(intent: DesignIntent) -> DimensionEstimate:
    if intent.vertical_form is VerticalForm.HALF_WAVE:
        height = half_wave_length_m(intent.frequency_hz)
        method_id = "vertical.half_wave"
        confidence = Confidence.EMPIRICAL
        warnings: tuple[str, ...] = (
            "estimator.warning.starting_point",
            "estimator.warning.vertical_matching",
        )
    elif intent.vertical_form is VerticalForm.FIVE_EIGHTH_WAVE:
        height = five_eighth_wave_length_m(intent.frequency_hz)
        method_id = "vertical.five_eighth_wave"
        confidence = Confidence.EMPIRICAL
        warnings = (
            "estimator.warning.starting_point",
            "estimator.warning.vertical_matching",
        )
    else:
        height = quarter_wave_length_m(intent.frequency_hz)
        method_id = "vertical.quarter_wave"
        confidence = Confidence.EMPIRICAL
        warnings = ("estimator.warning.starting_point",)
    radial_length = (
        intent.radial_length_m
        if intent.radial_length_m is not None
        else default_radial_length_m(intent.frequency_hz)
    )
    parameters = VerticalParameters(
        frequency_hz=intent.frequency_hz,
        height_m=height,
        base_height_m=intent.base_height_m,
        radial_count=intent.radial_count,
        radial_length_m=radial_length if intent.radial_count else 0.0,
        radial_angle_deg=intent.azimuth_deg,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
    )
    rows = [
        _length_row("field.height", height),
        _length_row("field.base_height", intent.base_height_m),
    ]
    if intent.radial_count:
        rows.append(_length_row("vertical.radial_length", radial_length))
        rows.append(_count_row("geometry.radials", intent.radial_count))
    return DimensionEstimate(
        parameters=parameters,
        method_id=method_id,
        confidence=confidence,
        tolerance_m=height * 0.03,
        source_ids=(SOURCE_ARRL_VERTICAL,),
        assumptions=("estimator.assumption.height_and_ground",),
        warnings=warnings,
        rows=tuple(rows),
    )


def estimate_inverted_v(intent: DesignIntent) -> DimensionEstimate:
    total = half_wave_length_m(intent.frequency_hz)
    leg = total / 2.0
    apex_height = max(intent.height_m, 0.01)
    included_angle = intent.included_angle_deg
    warnings: tuple[str, ...] = ("estimator.warning.starting_point",)
    required_cosine = min(max(apex_height / leg, 0.0), 1.0)
    if required_cosine < math.cos(math.radians(included_angle / 2.0)):
        included_angle = min(
            179.0,
            2.0 * math.degrees(math.acos(required_cosine)),
        )
        required_apex = leg * math.cos(math.radians(included_angle / 2.0))
        if apex_height < required_apex:
            apex_height = required_apex + 0.01
        warnings = (*warnings, "estimator.warning.inverted_v_angle_increased")
    parameters = InvertedVParameters(
        frequency_hz=intent.frequency_hz,
        leg_length_m=leg,
        apex_height_m=apex_height,
        included_angle_deg=included_angle,
        azimuth_deg=intent.azimuth_deg,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="inverted_v.dipole_total_length",
        confidence=Confidence.EMPIRICAL,
        tolerance_m=total * 0.04,
        source_ids=(SOURCE_ARRL_DIPOLE,),
        assumptions=(
            "estimator.assumption.height_and_ground",
            "estimator.assumption.inverted_v_angle",
        ),
        warnings=warnings,
        rows=(
            _length_row("geometry.leg_length", leg),
            _length_row("field.height", apex_height),
            _angle_row("inverted_v.included_angle", included_angle),
        ),
    )


def estimate_fan_dipole(intent: DesignIntent) -> DimensionEstimate:
    bands = tuple(sorted(set(intent.fan_bands_hz or (intent.frequency_hz,))))
    apex_height = max(intent.height_m, 0.01)
    warnings: tuple[str, ...] = ("estimator.warning.starting_point",)
    elements: list[FanElement] = []
    previous_angle = 180.0
    for index, band in enumerate(bands):
        length = half_wave_length_m(band)
        half_length = length / 2.0
        requested_angle = max(20.0, intent.included_angle_deg - 20.0 * index)
        required_cosine = min(max(apex_height / half_length, 0.0), 1.0)
        minimum_angle = 2.0 * math.degrees(math.acos(required_cosine))
        target_angle = min(requested_angle, previous_angle - 5.0)
        if minimum_angle > target_angle:
            required_apex = half_length * math.cos(math.radians(target_angle / 2.0))
            apex_height = max(apex_height, required_apex + 0.01)
            required_cosine = min(max(apex_height / half_length, 0.0), 1.0)
            minimum_angle = 2.0 * math.degrees(math.acos(required_cosine))
            warnings = (*warnings, "estimator.warning.fan_angle_increased")
        included_angle = max(minimum_angle, target_angle)
        previous_angle = included_angle
        elements.append(
            FanElement(
                length_m=length,
                included_angle_deg=included_angle,
            )
        )
    parameters = FanDipoleParameters(
        frequency_hz=bands[0],
        elements=tuple(elements),
        apex_height_m=apex_height,
        azimuth_deg=intent.azimuth_deg,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
    )
    warnings = (*warnings, "estimator.warning.fan_interaction")
    rows = tuple(_length_row("field.element_length", element.length_m) for element in elements)
    return DimensionEstimate(
        parameters=parameters,
        method_id="fan_dipole.per_band_half_wave",
        confidence=Confidence.EMPIRICAL,
        tolerance_m=half_wave_length_m(intent.frequency_hz) * 0.04,
        source_ids=(SOURCE_ARRL_DIPOLE,),
        assumptions=("estimator.assumption.height_and_ground",),
        warnings=warnings,
        rows=(*rows, _length_row("field.height", apex_height)),
    )


def estimate_endfed(intent: DesignIntent) -> DimensionEstimate:
    length = half_wave_length_m(intent.frequency_hz)
    end_height = intent.end_height_m if intent.end_height_m is not None else intent.height_m
    warnings: tuple[str, ...] = (
        "estimator.warning.starting_point",
        "estimator.warning.endfed_matching",
    )
    if end_height < intent.height_m:
        clamped = max(0.0, intent.height_m - length)
        if end_height < clamped:
            end_height = clamped
            warnings = (*warnings, "estimator.warning.endfed_end_height_clamped")
    elif end_height - intent.height_m > length:
        end_height = intent.height_m + length
        warnings = (*warnings, "estimator.warning.endfed_end_height_clamped")
    counterpoise_length = wavelength_m(intent.frequency_hz) * ENDFED_COUNTERPOISE_FACTOR
    parameters = EndFedParameters(
        frequency_hz=intent.frequency_hz,
        length_m=length,
        feed_height_m=intent.height_m,
        end_height_m=end_height,
        azimuth_deg=intent.azimuth_deg,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
        transformer_ratio=ENDFED_TRANSFORMER_RATIO,
        counterpoise_length_m=counterpoise_length,
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="endfed.half_wave",
        confidence=Confidence.HEURISTIC,
        tolerance_m=length * 0.05,
        source_ids=(
            SOURCE_ARRL_DIPOLE,
            SOURCE_ARRL_EFHW,
            SOURCE_PA9X_EFHW,
            SOURCE_APPLICATION_PRESET,
        ),
        assumptions=("estimator.assumption.endfed_matching",),
        warnings=warnings,
        rows=(
            _length_row("field.length", length),
            _length_row("geometry.feed_height", intent.height_m),
            _length_row("geometry.end_height", end_height),
            _count_row("endfed.transformer_ratio", ENDFED_TRANSFORMER_RATIO),
            _length_row("endfed.counterpoise_length", counterpoise_length),
        ),
    )


def estimate_ocfd(intent: DesignIntent) -> DimensionEstimate:
    length = half_wave_length_m(intent.frequency_hz)
    height_m = max(intent.height_m, 0.01)
    parameters = OCFDParameters(
        frequency_hz=intent.frequency_hz,
        total_length_m=length,
        feed_ratio=1.0 / 3.0,
        height_m=height_m,
        azimuth_deg=intent.azimuth_deg,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
        transformer_ratio=OCFD_REFERENCE_TRANSFORMER_RATIO,
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="ocfd.half_wave_one_third_feed",
        confidence=Confidence.HEURISTIC,
        tolerance_m=length * 0.05,
        source_ids=(SOURCE_ARRL_DIPOLE,),
        assumptions=("estimator.assumption.height_and_ground",),
        warnings=(
            "estimator.warning.starting_point",
            "estimator.warning.ocfd_matching",
        ),
        rows=(
            _length_row("field.length", length),
            _length_row("geometry.feed_offset", parameters.feed_offset_m),
            _length_row("field.height", height_m),
        ),
    )


def estimate_flower_pot(intent: DesignIntent) -> DimensionEstimate:
    wavelength = wavelength_m(intent.frequency_hz)
    physical_total = 0.44 * wavelength
    top = physical_total * 0.505
    bottom = physical_total * 0.495
    # The NEC-equivalent lower tip extends below the physical lower cut by the
    # electrical scale. The feed sits below the choke; together they must keep
    # that scaled tip clear of the ground plane.
    scaled_tip_extension = bottom * (FLOWER_POT_ELECTRICAL_LENGTH_SCALE - 1.0)
    reference = any(
        math.isclose(intent.frequency_hz, frequency, rel_tol=0.01)
        for frequency in (FLOWER_POT_2M_FREQUENCY_HZ, FLOWER_POT_6M_FREQUENCY_HZ)
    )
    if math.isclose(intent.frequency_hz, FLOWER_POT_2M_FREQUENCY_HZ, rel_tol=0.01):
        choke_height = FLOWER_POT_2M_CHOKE_HEIGHT_M
    elif math.isclose(intent.frequency_hz, FLOWER_POT_6M_FREQUENCY_HZ, rel_tol=0.01):
        choke_height = FLOWER_POT_6M_CHOKE_HEIGHT_M
    else:
        choke_height = FLOWER_POT_2M_CHOKE_HEIGHT_M
    minimum_feed = max(0.0, scaled_tip_extension - choke_height + 0.05)
    base_height = max(intent.base_height_m, 1.0, minimum_feed)
    parameters = FlowerPotParameters(
        frequency_hz=intent.frequency_hz,
        top_length_m=top,
        bottom_length_m=bottom,
        base_height_m=base_height,
        choke_height_m=choke_height,
        material=intent.material,
        ground=intent.ground,
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="flower_pot.half_wave_construction_rows",
        confidence=Confidence.REFERENCE_SCALED if reference else Confidence.HEURISTIC,
        tolerance_m=physical_total * 0.05,
        source_ids=(SOURCE_VK2ZOI_FLOWER_POT, SOURCE_VK4PK_6M_FLOWER_POT),
        assumptions=(
            "estimator.assumption.height_and_ground",
            "estimator.assumption.flower_pot_construction",
        ),
        warnings=(
            "estimator.warning.starting_point",
            "estimator.warning.flower_pot_construction",
            "estimator.warning.flower_pot_choke",
            "estimator.warning.flower_pot_electrical",
        ),
        rows=(
            _length_row("flower_pot.top_length", top),
            _length_row("flower_pot.bottom_length", bottom),
            _length_row("field.length", physical_total),
            _length_row("flower_pot.base_height", base_height),
            _length_row("flower_pot.choke_height", choke_height),
            _length_row(
                "flower_pot.construction_factor", parameters.construction_shortening_factor
            ),
            _length_row("flower_pot.electrical_scale", parameters.electrical_length_scale),
        ),
    )


def estimate_j_pole(intent: DesignIntent) -> DimensionEstimate:
    stub = quarter_wave_length_m(intent.frequency_hz)
    # A J pole is a half-wave radiator above a quarter-wave matching stub.
    # In the non-folded geometry both start at the base, so the vertical
    # radiator height is the total 3/4-wave height; the Slim Jim uses the
    # half-wave radiator portion above its folded matching section.
    radiator = (
        half_wave_length_m(intent.frequency_hz) + stub
        if not intent.folded
        else half_wave_length_m(intent.frequency_hz)
    )
    spacing = max(wavelength_m(intent.frequency_hz) * 0.02, 0.01)
    default_feed = stub * (0.4 if not intent.folded else 0.2)
    feed_offset = intent.feed_offset_m if intent.feed_offset_m is not None else default_feed
    feed_offset = min(max(feed_offset, 1e-3), stub * 0.95)
    parameters = JPoleParameters(
        frequency_hz=intent.frequency_hz,
        radiator_height_m=max(radiator, stub),
        stub_length_m=stub,
        spacing_m=spacing,
        feed_offset_m=feed_offset,
        gap_m=intent.gap_m,
        base_height_m=max(intent.base_height_m, 0.01),
        folded=intent.folded,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="j_pole.half_wave_radiator_quarter_wave_stub",
        confidence=Confidence.EMPIRICAL,
        tolerance_m=radiator * 0.04,
        source_ids=(SOURCE_ARRL_DIPOLE, SOURCE_M0UKD_J_POLE),
        assumptions=("estimator.assumption.height_and_ground",),
        warnings=(
            "estimator.warning.starting_point",
            "estimator.warning.j_pole_matching",
        ),
        rows=(
            _length_row("geometry.radiator", parameters.radiator_height_m),
            _length_row("geometry.stub", parameters.stub_length_m),
            _length_row("field.spacing", parameters.spacing_m),
            _length_row("geometry.feed_offset", parameters.feed_offset_m),
        ),
    )


def estimate_ringo(intent: DesignIntent) -> DimensionEstimate:
    scale = intent.frequency_hz / RINGO_REFERENCE_FREQUENCY_HZ
    # Application preset calibrated for AntennaDesk's simplified Ringo
    # geometry: a 0.725-wave vertical with a small horizontal matching ring.
    reference_radiator = 4.34
    reference_ring_diameter = 0.84
    reference_ring_height = 0.06
    radiator = reference_radiator / scale
    parameters = RingoParameters(
        frequency_hz=intent.frequency_hz,
        radiator_height_m=radiator,
        ring_diameter_m=reference_ring_diameter / scale,
        ring_height_m=reference_ring_height / scale,
        ring_sides=16,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="ringo.scaled_application_preset",
        confidence=Confidence.HEURISTIC,
        tolerance_m=radiator * 0.06,
        source_ids=(SOURCE_APPLICATION_PRESET,),
        assumptions=("estimator.assumption.height_and_ground",),
        warnings=(
            "estimator.warning.starting_point",
            "estimator.warning.ringo_heuristic",
        ),
        rows=(
            _length_row("geometry.radiator", radiator),
            _length_row("geometry.diameter", parameters.ring_diameter_m),
            _length_row("field.height", parameters.ring_height_m),
        ),
    )


def estimate_yagi(intent: DesignIntent) -> DimensionEstimate:
    if not MIN_YAGI_ELEMENTS <= intent.yagi_elements <= MAX_YAGI_ELEMENTS:
        raise UnsupportedEstimateError(
            f"the Yagi estimator supports {MIN_YAGI_ELEMENTS} to {MAX_YAGI_ELEMENTS} elements"
        )
    wavelength = wavelength_m(intent.frequency_hz)
    normalized = dl6wu_elements(intent.yagi_elements)
    elements = tuple(
        YagiElement(
            position_m=spacing * wavelength,
            length_m=length * wavelength,
            radius_m=intent.wire_radius_m,
        )
        for length, spacing in normalized
    )
    height_m = max(intent.height_m, 0.01)
    if intent.polarization is Polarization.VERTICAL:
        half_length = max(element.length_m for element in elements) / 2.0
        if height_m <= half_length:
            raise UnsupportedEstimateError(
                f"a vertical Yagi at {intent.frequency_hz / 1e6:.3f} MHz needs "
                f"height_m > {half_length:.2f} m; increase height_m or use "
                "horizontal polarization"
            )
    parameters = YagiParameters(
        frequency_hz=intent.frequency_hz,
        elements=elements,
        height_m=height_m,
        driven_index=1,
        azimuth_deg=intent.azimuth_deg,
        polarization=intent.polarization,
        material=intent.material,
        ground=intent.ground,
    )
    rows = (
        _count_row("geometry.elements", len(elements)),
        *tuple(_length_row("field.element_length", element.length_m) for element in elements),
        _length_row(
            "geometry.boom_length",
            elements[-1].position_m - elements[0].position_m,
        ),
        _length_row("field.height", height_m),
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="yagi.dl6wu_trimming_2_32",
        confidence=Confidence.REFERENCE_SCALED,
        tolerance_m=wavelength * 0.02,
        source_ids=(SOURCE_DL6WU_YAGI,),
        assumptions=(
            "estimator.assumption.yagi_reference",
            "estimator.assumption.yagi_element_diameter",
        ),
        warnings=(
            "estimator.warning.starting_point",
            "estimator.warning.yagi_not_unique",
        ),
        rows=rows,
    )


def estimate_t2fd(intent: DesignIntent) -> DimensionEstimate:
    if intent.highest_frequency_hz is None:
        raise UnsupportedEstimateError("the T2FD estimator requires a highest design frequency")
    span_m, spacing_m = t2fd_starting_dimensions(intent.frequency_hz)
    parameters = T2FDParameters(
        frequency_hz=intent.frequency_hz,
        highest_frequency_hz=intent.highest_frequency_hz,
        length_m=span_m,
        spacing_m=spacing_m,
        height_m=intent.height_m,
        orientation=intent.orientation,
        azimuth_deg=intent.azimuth_deg,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="t2fd.cebik_wide_long",
        confidence=Confidence.HEURISTIC,
        tolerance_m=span_m * 0.1,
        source_ids=(SOURCE_CEBIK_T2FD,),
        assumptions=("estimator.assumption.t2fd_broadband",),
        warnings=(
            "estimator.warning.starting_point",
            "estimator.warning.t2fd_broadband",
        ),
        rows=(
            _length_row("field.length", span_m),
            _length_row("field.spacing", spacing_m),
            _length_row("field.height", intent.height_m),
        ),
    )


def estimate_moxon(intent: DesignIntent) -> DimensionEstimate:
    height_m = max(intent.height_m, 0.01)
    try:
        parameters = moxon_20m_wire(
            frequency_hz=intent.frequency_hz,
            height_m=height_m,
            azimuth_deg=intent.azimuth_deg,
            polarization=intent.polarization,
            wire_radius_m=intent.wire_radius_m,
            material=intent.material,
            ground=intent.ground,
        )
    except ValueError as exc:
        detail = str(exc)
        if "conductor diameter" in detail or "gap_m ratio" in detail:
            raise UnsupportedEstimateError(
                f"the scaled Moxon at {intent.frequency_hz / 1e6:.3f} MHz does "
                f"not clear a {intent.wire_radius_m * 1000.0:.3f} mm wire radius; "
                "reduce wire_radius_m or use a higher frequency"
            ) from exc
        raise UnsupportedEstimateError(
            f"a vertical Moxon at {intent.frequency_hz / 1e6:.3f} MHz needs "
            "a higher height_m; increase height_m or use horizontal polarization"
        ) from exc
    minimum_gap_m = 2.0 * MOXON_MIN_STARTING_GAP_DIAMETERS * intent.wire_radius_m
    if parameters.gap_m < minimum_gap_m:
        raise UnsupportedEstimateError(
            f"the scaled Moxon at {intent.frequency_hz / 1e6:.3f} MHz has a "
            f"{parameters.gap_m * 1000.0:.3f} mm gap, below the "
            f"{minimum_gap_m * 1000.0:.3f} mm two-diameter starting clearance "
            f"for a {intent.wire_radius_m * 1000.0:.3f} mm wire radius; "
            "reduce wire_radius_m"
        )
    reference_scaled = (
        MOXON_REFERENCE_BAND_HZ[0] <= intent.frequency_hz <= MOXON_REFERENCE_BAND_HZ[1]
    )
    warnings = [
        "estimator.warning.starting_point",
        "estimator.warning.moxon_gap",
    ]
    if not reference_scaled:
        warnings.append("estimator.warning.moxon_high_frequency")
    return DimensionEstimate(
        parameters=parameters,
        method_id="moxon.cebik_20m_scaled",
        confidence=(Confidence.REFERENCE_SCALED if reference_scaled else Confidence.HEURISTIC),
        tolerance_m=(
            parameters.width_m * 0.02
            if reference_scaled
            else max(parameters.width_m * 0.05, parameters.gap_m)
        ),
        source_ids=(SOURCE_CEBIK_MOXON,),
        assumptions=(
            "estimator.assumption.reference_scaling"
            if reference_scaled
            else "estimator.assumption.moxon_extrapolation",
        ),
        warnings=tuple(warnings),
        rows=(
            _length_row("geometry.width", parameters.width_m),
            _length_row("geometry.depth", parameters.depth_m),
            _length_row("geometry.gap", parameters.gap_m),
            _length_row("field.height", height_m),
        ),
    )


def estimate_cobweb(intent: DesignIntent) -> DimensionEstimate:
    reference = G3TXQ_COBWEB_BANDS[0]
    scale = reference.frequency_hz / intent.frequency_hz
    half_length = reference.half_length_m * scale
    center_to_corner = reference.center_to_corner_m * scale
    reference_scaled = 14_000_000.0 <= intent.frequency_hz <= 29_700_000.0
    warnings = [
        "estimator.warning.starting_point",
        "estimator.warning.cobweb_single_band",
    ]
    if not reference_scaled:
        warnings.append("estimator.warning.cobweb_out_of_range")
    parameters = CobwebParameters(
        bands=(
            CobwebBand(
                name="estimated",
                frequency_hz=intent.frequency_hz,
                half_length_m=half_length,
                center_to_corner_m=center_to_corner,
            ),
        ),
        height_m=max(intent.height_m, COBWEB_REFERENCE_HEIGHT_M * 0.1),
        azimuth_deg=intent.azimuth_deg,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
        transformer_ratio=COBWEB_REFERENCE_TRANSFORMER_RATIO,
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="cobweb.g3txq_frequency_scaled",
        confidence=(Confidence.REFERENCE_SCALED if reference_scaled else Confidence.HEURISTIC),
        tolerance_m=half_length * (0.02 if reference_scaled else 0.05),
        source_ids=(SOURCE_G3TXQ_COBWEB,),
        assumptions=(
            "estimator.assumption.reference_scaling"
            if reference_scaled
            else "estimator.assumption.height_and_ground",
            "estimator.assumption.cobweb_harness",
        ),
        warnings=tuple(warnings),
        rows=(
            _length_row("cobweb.half_length", half_length),
            _length_row("cobweb.center_to_corner", center_to_corner),
            _length_row("field.height", parameters.height_m),
        ),
    )


def estimate_quagi(intent: DesignIntent) -> DimensionEstimate:
    two_meter = 144_000_000.0 <= intent.frequency_hz <= 148_000_000.0
    seventy_cm = 420_000_000.0 <= intent.frequency_hz <= 450_000_000.0
    if two_meter:
        preset = QuagiPreset.WB4WEN_7_2M
        source_ids = (SOURCE_CEBIK_QUAGI,)
        reference_scaled = True
    elif seventy_cm:
        preset = QuagiPreset.ARRL_15_70CM
        source_ids = (SOURCE_ARRL_QUAGI_432,)
        reference_scaled = True
    else:
        preset = (
            QuagiPreset.WB4WEN_7_2M
            if intent.frequency_hz < 300_000_000.0
            else QuagiPreset.ARRL_15_70CM
        )
        source_ids = (
            (SOURCE_CEBIK_QUAGI,) if preset is QuagiPreset.WB4WEN_7_2M else (SOURCE_ARRL_QUAGI_432,)
        )
        reference_scaled = False
    minimum_height_m = quagi_minimum_height_m(
        preset,
        frequency_hz=intent.frequency_hz,
        polarization=intent.polarization,
    )
    height_m = max(intent.height_m, minimum_height_m + 0.01)
    try:
        parameters: QuagiParameters = quagi_parameters(
            preset,
            frequency_hz=intent.frequency_hz,
            height_m=height_m,
            azimuth_deg=intent.azimuth_deg,
            polarization=intent.polarization,
            material=intent.material,
            ground=intent.ground,
        )
    except ValueError as exc:
        raise UnsupportedEstimateError(
            f"the scaled Quagi at {intent.frequency_hz / 1e6:.3f} MHz does not fit "
            f"above ground with height_m={height_m:.3f} m; increase height_m"
        ) from exc
    warnings = ["estimator.warning.starting_point"]
    if not reference_scaled:
        warnings.append("estimator.warning.quagi_out_of_range")
    return DimensionEstimate(
        parameters=parameters,
        method_id="quagi.published_reference_scaled",
        confidence=(Confidence.REFERENCE_SCALED if reference_scaled else Confidence.HEURISTIC),
        tolerance_m=parameters.driven_side_m * (0.01 if reference_scaled else 0.05),
        source_ids=source_ids,
        assumptions=(
            "estimator.assumption.reference_scaling"
            if reference_scaled
            else "estimator.assumption.height_and_ground",
            "estimator.assumption.quagi_published_radii",
        ),
        warnings=tuple(warnings),
        rows=(
            _count_row("geometry.elements", parameters.element_count),
            _length_row("quagi.reflector_side", parameters.reflector_side_m),
            _length_row("quagi.driven_side", parameters.driven_side_m),
            _length_row("geometry.boom_length", parameters.boom_length_m),
            _length_row("field.height", parameters.height_m),
        ),
    )


def estimate_phased_beam(intent: DesignIntent) -> DimensionEstimate:
    if 144_000_000.0 <= intent.frequency_hz <= 148_000_000.0:
        preset = PhasedBeamPreset.HB9CV_2M
        reference_scaled = True
        source_ids: tuple[str, ...] = (SOURCE_DK7ZB_HB9CV,)
    elif 50_000_000.0 <= intent.frequency_hz <= 54_000_000.0:
        preset = PhasedBeamPreset.HB9CV_6M
        reference_scaled = True
        source_ids = (SOURCE_DK7ZB_HB9CV,)
    elif 28_000_000.0 <= intent.frequency_hz <= 29_700_000.0:
        preset = PhasedBeamPreset.ZL_SPECIAL_10M
        reference_scaled = True
        source_ids = (SOURCE_CEBIK_ZL_SPECIAL,)
    else:
        preset = PhasedBeamPreset.ZL_SPECIAL_10M
        reference_scaled = False
        source_ids = (SOURCE_CEBIK_ZL_SPECIAL,)
    minimum_height_m = phased_beam_minimum_height_m(
        preset,
        frequency_hz=intent.frequency_hz,
        polarization=intent.polarization,
    )
    height_m = max(intent.height_m, minimum_height_m + 0.01)
    parameters: PhasedBeamParameters = phased_beam_parameters(
        preset,
        frequency_hz=intent.frequency_hz,
        height_m=height_m,
        azimuth_deg=intent.azimuth_deg,
        polarization=intent.polarization,
        material=intent.material,
        ground=intent.ground,
    )
    warnings = ["estimator.warning.starting_point"]
    if not reference_scaled:
        warnings.append("estimator.warning.phased_beam_out_of_range")
    if parameters.is_hb9cv:
        warnings.append("estimator.warning.hb9cv_match_not_modeled")
    rows: list[DimensionRow] = [
        _length_row("phased_beam.forward_length", parameters.forward_length_m),
        _length_row("phased_beam.rear_length", parameters.rear_length_m),
        _length_row("field.spacing", parameters.spacing_m),
        _length_row("field.height", parameters.height_m),
    ]
    if parameters.phase_line_length_m is not None:
        rows.append(_length_row("phased_beam.phase_line_length", parameters.phase_line_length_m))
    return DimensionEstimate(
        parameters=parameters,
        method_id="phased_beam.published_reference_scaled",
        confidence=(Confidence.REFERENCE_SCALED if reference_scaled else Confidence.HEURISTIC),
        tolerance_m=parameters.forward_length_m * (0.02 if reference_scaled else 0.05),
        source_ids=source_ids,
        assumptions=(
            "estimator.assumption.reference_scaling"
            if reference_scaled
            else "estimator.assumption.height_and_ground",
            "estimator.assumption.phased_beam_published_radius",
        ),
        warnings=tuple(warnings),
        rows=tuple(rows),
    )


def estimate_terminated_loop(intent: DesignIntent) -> DimensionEstimate:
    try:
        variant = TerminatedLoopVariant(intent.terminated_loop_variant)
    except ValueError:
        variant = TerminatedLoopVariant.K9AY
    frequency_hz = intent.frequency_hz
    if variant is TerminatedLoopVariant.K9AY:
        if 1_500_000.0 <= frequency_hz <= 2_200_000.0:
            preset = TerminatedLoopPreset.K9AY_160M
            reference_scaled = True
        elif 3_000_000.0 <= frequency_hz <= 4_100_000.0:
            preset = TerminatedLoopPreset.K9AY_80M
            reference_scaled = True
        else:
            preset = (
                TerminatedLoopPreset.K9AY_160M
                if frequency_hz < K9AY_REFERENCE_FREQUENCY_160M_HZ
                else TerminatedLoopPreset.K9AY_80M
            )
            reference_scaled = False
        source_ids: tuple[str, ...] = (SOURCE_K9AY_QST_1997, SOURCE_PA3A_K9AY)
        parameters = terminated_loop_parameters(
            preset,
            frequency_hz=frequency_hz,
            azimuth_deg=intent.azimuth_deg,
            material=intent.material,
            ground=intent.ground,
        )
    else:
        preset = (
            TerminatedLoopPreset.FLAG_160M
            if variant is TerminatedLoopVariant.FLAG
            else TerminatedLoopPreset.PENNANT_160M
        )
        reference_scaled = 1_800_000.0 <= frequency_hz <= 4_000_000.0
        reference = terminated_loop_parameters(preset)
        vertical_height = reference.vertical_height_m
        bottom_height = max(
            reference.bottom_height_m,
            intent.height_m - vertical_height,
        )
        parameters = terminated_loop_parameters(
            preset,
            frequency_hz=frequency_hz,
            bottom_height_m=bottom_height,
            azimuth_deg=intent.azimuth_deg,
            material=intent.material,
            ground=intent.ground,
        )
        source_ids = (SOURCE_K6SE_FLAG_PENNANT,)
    warnings = ["estimator.warning.starting_point"]
    if not reference_scaled:
        warnings.append("estimator.warning.terminated_loop_out_of_range")
    rows: list[DimensionRow] = [
        _length_row("terminated_loop.width", parameters.width_m),
        _length_row("terminated_loop.bottom_height", parameters.bottom_height_m),
        _length_row("terminated_loop.top_height", parameters.height_m),
    ]
    if parameters.is_k9ay and parameters.side_corner_height_m is not None:
        rows.append(
            _length_row(
                "terminated_loop.side_height",
                parameters.side_corner_height_m,
            )
        )
    return DimensionEstimate(
        parameters=parameters,
        method_id="terminated_loop.published_reference_scaled",
        confidence=(Confidence.REFERENCE_SCALED if reference_scaled else Confidence.HEURISTIC),
        tolerance_m=parameters.width_m * (0.05 if reference_scaled else 0.10),
        source_ids=source_ids,
        assumptions=(
            "estimator.assumption.terminated_loop_broadband"
            if reference_scaled
            else "estimator.assumption.height_and_ground",
            "estimator.assumption.terminated_loop_published_radius",
        ),
        warnings=tuple(warnings),
        rows=tuple(rows),
    )


def _trapped_vertical_band_ids(bands: tuple[float, ...]) -> tuple[str, ...]:
    ids: list[str] = []
    for frequency_hz in bands:
        band = amateur_band_for(frequency_hz, tolerance_fraction=0.01)
        if band is None:
            return ()
        ids.append(band.name)
    return tuple(ids)


def _trapped_vertical_requested_bands(intent: DesignIntent) -> tuple[float, ...]:
    if intent.trapped_vertical_bands_hz:
        return intent.trapped_vertical_bands_hz
    band = amateur_band_for(intent.frequency_hz, tolerance_fraction=0.01)
    if band is not None and band.name in {"15m", "10m"}:
        return (7_100_000.0, 14_200_000.0, 21_200_000.0, 28_500_000.0)
    return (7_100_000.0, 14_200_000.0)


def estimate_trapped_vertical(intent: DesignIntent) -> DimensionEstimate:
    bands = _trapped_vertical_requested_bands(intent)
    band_ids = _trapped_vertical_band_ids(bands)
    two_band = band_ids == I3RKE_REFERENCE_BAND_IDS
    four_band = band_ids == K2GU_REFERENCE_BAND_IDS
    warnings = [
        "estimator.warning.starting_point",
        "estimator.warning.trapped_vertical_base_match",
    ]
    if two_band or four_band:
        preset = (
            TrappedVerticalPreset.TWO_BAND_40_20
            if two_band
            else TrappedVerticalPreset.FOUR_BAND_40_20_15_10
        )
        reference = trapped_vertical_parameters(preset)
        base_height_m = max(intent.base_height_m, reference.base_height_m)
        parameters = TrappedVerticalParameters(
            band_frequencies_hz=bands,
            radiator_height_m=reference.radiator_height_m,
            base_height_m=base_height_m,
            traps=reference.traps,
            radial_groups=reference.radial_groups,
            wire_radius_m=intent.wire_radius_m,
            material=intent.material,
            ground=intent.ground,
        )
        confidence = Confidence.REFERENCE_SCALED
        source_ids = (
            (SOURCE_I3RKE_TRAPPED_VERTICAL,) if two_band else (SOURCE_K2GU_TRAPPED_VERTICAL,)
        )
        assumptions = (
            "estimator.assumption.trapped_vertical_published_anchor",
            "estimator.assumption.trapped_vertical_ideal_traps",
        )
        if four_band:
            warnings.append("estimator.warning.trapped_vertical_15_10_mismatch")
    else:
        warnings.append("estimator.warning.trapped_vertical_no_exact_anchor")
        anchor = (
            TrappedVerticalPreset.TWO_BAND_40_20
            if len(bands) == 2
            else TrappedVerticalPreset.FOUR_BAND_40_20_15_10
        )
        reference = trapped_vertical_parameters(anchor)
        lowest_hz = bands[0]
        highest_hz = bands[-1]
        base_section_m = quarter_wave_length_m(highest_hz)
        anchor_ratio = reference.radiator_height_m / quarter_wave_length_m(
            reference.band_frequencies_hz[0]
        )
        radiator_height_m = anchor_ratio * quarter_wave_length_m(lowest_hz)
        if radiator_height_m <= base_section_m * 1.1:
            radiator_height_m = base_section_m * 1.5
        trap = reference.traps[0]
        ratio = math.sqrt(trap.inductance_h / trap.capacitance_f)
        omega = 2.0 * math.pi * highest_hz
        inductance_h = ratio / omega
        capacitance_f = 1.0 / (omega * ratio)
        radial_groups = tuple(
            TrappedVerticalRadialGroup(
                count=2,
                length_m=quarter_wave_length_m(band_hz),
                angle_deg=index * 180.0 / len(bands),
                droop_deg=0.0,
                band_frequency_hz=band_hz,
            )
            for index, band_hz in enumerate(bands)
        )
        parameters = TrappedVerticalParameters(
            band_frequencies_hz=bands,
            radiator_height_m=radiator_height_m,
            base_height_m=max(intent.base_height_m, 2.0),
            traps=(
                TrappedVerticalTrap(
                    position_m=base_section_m,
                    inductance_h=inductance_h,
                    capacitance_f=capacitance_f,
                ),
            ),
            radial_groups=radial_groups,
            wire_radius_m=intent.wire_radius_m,
            material=intent.material,
            ground=intent.ground,
        )
        confidence = Confidence.HEURISTIC
        source_ids = (
            SOURCE_I3RKE_TRAPPED_VERTICAL
            if anchor is TrappedVerticalPreset.TWO_BAND_40_20
            else SOURCE_K2GU_TRAPPED_VERTICAL,
        )
        assumptions = (
            "estimator.assumption.trapped_vertical_heuristic",
            "estimator.assumption.trapped_vertical_ideal_traps",
        )
    rows: list[DimensionRow] = [
        _length_row("trapped_vertical.radiator_height", parameters.radiator_height_m),
        _length_row("trapped_vertical.base_height", parameters.base_height_m),
        _length_row("trapped_vertical.trap_position", parameters.traps[0].position_m),
        _count_row("trapped_vertical.trap_count", len(parameters.traps)),
        _count_row("trapped_vertical.radial_count", parameters.radial_count),
    ]
    return DimensionEstimate(
        parameters=parameters,
        method_id="trapped_vertical.published_reference_scaled",
        confidence=confidence,
        tolerance_m=parameters.radiator_height_m
        * (0.05 if confidence is Confidence.REFERENCE_SCALED else 0.10),
        source_ids=source_ids,
        assumptions=assumptions,
        warnings=tuple(warnings),
        rows=tuple(rows),
    )


def estimate_eggbeater(intent: DesignIntent) -> DimensionEstimate:
    try:
        variant = EggbeaterVariant(intent.eggbeater_variant)
    except ValueError:
        variant = EggbeaterVariant.EGGBEATER
    frequency_hz = intent.frequency_hz
    source_ids: tuple[str, ...]
    assumptions: tuple[str, ...]
    warnings = [
        "estimator.warning.starting_point",
        "estimator.warning.eggbeater_ideal_harness",
    ]
    if variant is EggbeaterVariant.TURNSTILE:
        in_reference_band = (
            CEBIK_TURNSTILE_BAND_LOW_HZ <= frequency_hz <= CEBIK_TURNSTILE_BAND_HIGH_HZ
        )
        if in_reference_band:
            parameters = eggbeater_parameters(
                EggbeaterPreset.TURNSTILE_6M_CEBIK,
                frequency_hz=frequency_hz,
                height_m=CEBIK_TURNSTILE_REFERENCE_HEIGHT_M,
                azimuth_deg=intent.azimuth_deg,
                wire_radius_m=CEBIK_TURNSTILE_REFERENCE_WIRE_RADIUS_M,
                material=intent.material,
                ground=intent.ground,
            )
            confidence = Confidence.REFERENCE_SCALED
            method_id = "eggbeater.cebik_published_reference"
            source_ids = (SOURCE_CEBIK_TURNSTILE_QEX,)
            assumptions = (
                "estimator.assumption.eggbeater_turnstile_published",
                "estimator.assumption.eggbeater_ideal_feed",
            )
            tolerance_m = parameters.dipole_length_m * 0.02
        else:
            wavelength = wavelength_m(frequency_hz)
            height_m = intent.base_height_m if intent.base_height_m > 0.0 else wavelength
            parameters = EggbeaterParameters(
                frequency_hz=frequency_hz,
                variant=EggbeaterVariant.TURNSTILE,
                height_m=height_m,
                azimuth_deg=intent.azimuth_deg,
                dipole_length_m=0.4775 * wavelength,
                phase_line_impedance_ohm=CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_IMPEDANCE_OHM,
                phase_line_velocity_factor=CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_VELOCITY_FACTOR,
                phase_line_electrical_length_deg=(
                    CEBIK_TURNSTILE_REFERENCE_PHASE_LINE_ELECTRICAL_DEG
                ),
                crossing_separation_m=max(
                    0.005 * wavelength,
                    2.0 * intent.wire_radius_m + 0.001,
                ),
                wire_radius_m=intent.wire_radius_m,
                material=intent.material,
                ground=intent.ground,
            )
            confidence = Confidence.HEURISTIC
            method_id = "eggbeater.turnstile_heuristic"
            source_ids = (SOURCE_CEBIK_TURNSTILE_QEX,)
            assumptions = (
                "estimator.assumption.eggbeater_turnstile_heuristic",
                "estimator.assumption.eggbeater_ideal_feed",
            )
            warnings.append("estimator.warning.eggbeater_no_exact_anchor")
            tolerance_m = parameters.dipole_length_m * 0.05
        rows = [
            _length_row("eggbeater.dipole_length", parameters.dipole_length_m),
            _length_row("eggbeater.height", parameters.height_m),
            _length_row("eggbeater.phase_line_length", parameters.phase_line_length_m),
        ]
        return DimensionEstimate(
            parameters=parameters,
            method_id=method_id,
            confidence=confidence,
            tolerance_m=tolerance_m,
            source_ids=source_ids,
            assumptions=assumptions,
            warnings=tuple(warnings),
            rows=tuple(rows),
        )

    in_70cm_band = M2_EB432_BAND_LOW_HZ <= frequency_hz <= M2_EB432_BAND_HIGH_HZ
    in_2m_band = M2_EB144_BAND_LOW_HZ <= frequency_hz <= M2_EB144_BAND_HIGH_HZ
    if in_70cm_band:
        preset = EggbeaterPreset.EGGBEATER_70CM_M2
        reference_scaled = True
        source_ids = (SOURCE_M2_EB432_EGGBEATER, SOURCE_ANTENNA_TEST_LAB_EB432)
        assumptions = (
            "estimator.assumption.eggbeater_published_anchor",
            "estimator.assumption.eggbeater_ideal_feed",
        )
        method_id = "eggbeater.published_reference_scaled"
    elif in_2m_band:
        preset = EggbeaterPreset.EGGBEATER_2M_M2
        reference_scaled = False
        source_ids = (SOURCE_M2_EB144_EGGBEATER,)
        assumptions = (
            "estimator.assumption.eggbeater_2m_derived",
            "estimator.assumption.eggbeater_ideal_feed",
        )
        method_id = "eggbeater.derived_2m_starting_point"
        warnings.append("estimator.warning.eggbeater_2m_derived")
    else:
        anchor = (
            EggbeaterPreset.EGGBEATER_2M_M2
            if frequency_hz < math.sqrt(M2_EB144_BAND_LOW_HZ * M2_EB432_BAND_LOW_HZ)
            else EggbeaterPreset.EGGBEATER_70CM_M2
        )
        preset = anchor
        reference_scaled = False
        source_ids = (
            SOURCE_M2_EB144_EGGBEATER
            if anchor is EggbeaterPreset.EGGBEATER_2M_M2
            else SOURCE_M2_EB432_EGGBEATER,
        )
        assumptions = (
            "estimator.assumption.eggbeater_heuristic",
            "estimator.assumption.eggbeater_ideal_feed",
        )
        method_id = "eggbeater.heuristic_starting_point"
        warnings.append("estimator.warning.eggbeater_no_exact_anchor")
    reference = eggbeater_parameters(preset)
    scale = (
        1.0
        if preset.reference_band_hz[0] <= frequency_hz <= preset.reference_band_hz[1]
        else preset.anchor_frequency_hz / frequency_hz
    )
    parameters = eggbeater_parameters(
        preset,
        frequency_hz=frequency_hz,
        height_m=max(intent.base_height_m, reference.height_m * scale),
        azimuth_deg=intent.azimuth_deg,
        wire_radius_m=reference.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
    )
    rows = [
        _length_row("eggbeater.loop_circumference", parameters.loop_circumference_m),
        _length_row("eggbeater.loop_diameter", parameters.loop_diameter_m),
        _length_row("eggbeater.height", parameters.height_m),
        _length_row(
            "eggbeater.reflector_radial_length",
            parameters.reflector_radial_length_m,
        ),
        _count_row("eggbeater.reflector_radials", parameters.radial_count),
    ]
    return DimensionEstimate(
        parameters=parameters,
        method_id=method_id,
        confidence=(Confidence.REFERENCE_SCALED if reference_scaled else Confidence.HEURISTIC),
        tolerance_m=parameters.loop_circumference_m * (0.02 if reference_scaled else 0.05),
        source_ids=source_ids,
        assumptions=assumptions,
        warnings=tuple(warnings),
        rows=tuple(rows),
    )


def estimate_hexbeam(intent: DesignIntent) -> DimensionEstimate:
    parameters = published_hexbeam_parameters(
        frequency_hz=intent.frequency_hz,
        height_m=intent.height_m,
        azimuth_deg=intent.azimuth_deg,
        wire_radius_m=intent.wire_radius_m,
        material=intent.material,
        ground=intent.ground,
    )
    return DimensionEstimate(
        parameters=parameters,
        method_id="hexbeam.g3txq_20m_scaled",
        confidence=Confidence.REFERENCE_SCALED,
        tolerance_m=parameters.driver_half_length_m * 0.02,
        source_ids=(SOURCE_G3TXQ_HEXBEAM,),
        assumptions=("estimator.assumption.reference_scaling",),
        warnings=(
            "estimator.warning.starting_point",
            "estimator.warning.hexbeam_single_band",
        ),
        rows=(
            _length_row("hexbeam.driver_half", parameters.driver_half_length_m),
            _length_row("hexbeam.reflector_half", parameters.reflector_half_length_m),
            _length_row("hexbeam.tip_gap", parameters.tip_gap_m),
            _length_row("hexbeam.turning_radius", parameters.turning_radius_m),
            _length_row("field.height", intent.height_m),
        ),
    )


ESTIMATORS = {
    ANTENNA_TYPE_WIRE_DIPOLE: estimate_dipole,
    ANTENNA_TYPE_FOLDED_DIPOLE: estimate_folded_dipole,
    ANTENNA_TYPE_COBWEB: estimate_cobweb,
    ANTENNA_TYPE_LOOP: estimate_loop,
    ANTENNA_TYPE_VERTICAL: estimate_vertical,
    ANTENNA_TYPE_INVERTED_V: estimate_inverted_v,
    ANTENNA_TYPE_FAN_DIPOLE: estimate_fan_dipole,
    ANTENNA_TYPE_ENDFED: estimate_endfed,
    ANTENNA_TYPE_OCFD: estimate_ocfd,
    ANTENNA_TYPE_J_POLE: estimate_j_pole,
    ANTENNA_TYPE_FLOWER_POT: estimate_flower_pot,
    ANTENNA_TYPE_RINGO: estimate_ringo,
    ANTENNA_TYPE_QUAD_BEAM: estimate_quad_beam,
    ANTENNA_TYPE_QUAGI: estimate_quagi,
    ANTENNA_TYPE_PHASED_BEAM: estimate_phased_beam,
    ANTENNA_TYPE_TERMINATED_LOOP: estimate_terminated_loop,
    ANTENNA_TYPE_EGGBEATER: estimate_eggbeater,
    ANTENNA_TYPE_TRAPPED_VERTICAL: estimate_trapped_vertical,
    ANTENNA_TYPE_YAGI: estimate_yagi,
    ANTENNA_TYPE_MOXON: estimate_moxon,
    ANTENNA_TYPE_HEXBEAM: estimate_hexbeam,
    ANTENNA_TYPE_T2FD: estimate_t2fd,
}

SUPPORTED_ESTIMATOR_TYPES = frozenset(ESTIMATORS)


def estimator_type_for(parameters: AntennaDesignParameters) -> str:
    """Return the estimator key that can refine an existing design.

    This is deliberately limited to the current template.  A loaded vertical,
    an arbitrary custom geometry, or a template without an estimator is not
    eligible; callers must ask the user to change the template explicitly
    instead of silently estimating a different family.
    """

    if isinstance(parameters, VerticalParameters) and parameters.loading_coil_enabled:
        raise UnsupportedEstimateError(
            "a loaded vertical depends on its loading coil and has no "
            "frequency-first refinement estimator"
        )
    if isinstance(parameters, EndFedParameters) and parameters.preset is EndFedPreset.RANDOM_WIRE:
        raise UnsupportedEstimateError(
            "a random-wire length is deliberately non-resonant and has no "
            "frequency-first refinement estimator"
        )
    if isinstance(parameters, EndFedParameters) and parameters.preset in {
        EndFedPreset.SHORTENED_80_10,
        EndFedPreset.SHORTENED_40_10,
    }:
        raise UnsupportedEstimateError(
            "a shortened EFHW depends on its loading coil and matching unit and "
            "has no frequency-first refinement estimator"
        )
    antenna_type = antenna_type_for(parameters)
    if antenna_type not in ESTIMATORS:
        raise UnsupportedEstimateError(
            f"the current template {antenna_type!r} has no frequency-first estimator"
        )
    return antenna_type


def supports_estimation(parameters: AntennaDesignParameters) -> bool:
    """Return whether the current template can be estimated without changing it."""

    try:
        estimator_type_for(parameters)
    except UnsupportedEstimateError:
        return False
    return True


def estimate_intent(intent: DesignIntent) -> DimensionEstimate:
    estimator = ESTIMATORS.get(intent.antenna_type)
    if estimator is None:
        if intent.antenna_type == ANTENNA_TYPE_CUSTOM:
            raise UnsupportedEstimateError(
                "arbitrary custom geometry has no frequency-only estimator"
            )
        raise UnsupportedEstimateError(
            f"no estimator is registered for antenna type {intent.antenna_type!r}"
        )
    return estimator(intent)
