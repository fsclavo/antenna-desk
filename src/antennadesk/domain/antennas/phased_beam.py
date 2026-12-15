# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Phased two-element horizontal beam: ZL Special primary and HB9CV variant.

The ZL Special is modeled as two straight elements connected by an ideal
lossless transmission line with a 180-degree phase reversal (the half twist).
The feed is at the forward element centre. Cebik's published 28.5 MHz design
uses 0.465 lambda forward, 0.506 lambda rear and 0.125 lambda spacing with
0.5 in aluminium elements and a 35 ohm, VF 0.66 RG-83 phase line whose
physical length is 0.13 lambda.

The HB9CV construction presets carry the published element geometry, but the
gamma/Tee matching bars and series capacitor are not modeled. Its canonical
model uses an ideal pair of voltage sources at the element centres so that
only pattern/gain shape can be studied; no exact input impedance or 50 ohm
match is claimed. The default ideal-source rear current follows Cebik's
maximum-front-to-back target values (0.92 at -44 degrees) as ideal-source
starting values; the actual current depends on mutual coupling and the gamma/Tee
match is not modeled.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from enum import StrEnum

from ..common import units
from ..common.units import ensure_non_negative, ensure_positive
from ..environment.environment import Environment
from ..environment.ground import FREE_SPACE, GroundModel
from .antenna import AntennaModel
from .feed import FeedPoint, Source
from .feed_line import FeedLine
from .geometry import Point3D
from .materials import ALUMINUM, ConductorMaterial
from .polarization import Polarization
from .transmission_line import TransmissionLine
from .wire import Wire

ANTENNA_TYPE_PHASED_BEAM = "phased_beam"
PHASED_BEAM_REAR_WIRE_ID = "phased-beam-rear"
PHASED_BEAM_FORWARD_WIRE_ID = "phased-beam-forward"
PHASED_BEAM_PHASE_LINE_ID = "phased-beam-phase-line"
PHASED_BEAM_DEFAULT_FREQUENCY_HZ = 28_500_000.0
PHASED_BEAM_DEFAULT_HEIGHT_M = 10.0

# Cebik's 28.5 MHz ZL Special reference matching section.
PHASED_BEAM_REFERENCE_MATCHING_LINE_FRACTION = 0.13
PHASED_BEAM_REFERENCE_MATCHING_LINE_IMPEDANCE_OHM = 35.0
PHASED_BEAM_REFERENCE_MATCHING_LINE_VELOCITY_FACTOR = 0.66

# Cebik's HB9CV maximum-front-to-back ideal-source example. These values are
# only ideal-source pattern defaults; the gamma/Tee feed is not modeled.
PHASED_BEAM_IDEAL_SOURCE_AMPLITUDE_RATIO = 0.92
PHASED_BEAM_IDEAL_SOURCE_PHASE_DEG = -44.0


def _inches(value: float) -> float:
    return value * 0.0254


def _mm(value: float) -> float:
    return value * 0.001


class PhasedBeamVariant(StrEnum):
    """Electrical feed variant carried by the family."""

    ZL_SPECIAL = "zl_special"
    HB9CV = "hb9cv"

    @property
    def template_name(self) -> str:
        if self is PhasedBeamVariant.ZL_SPECIAL:
            return "ZL Special"
        return "HB9CV"


class PhasedBeamPreset(StrEnum):
    """Published reference geometries carried by the family."""

    ZL_SPECIAL_10M = "zl_special_10m"
    HB9CV_10M = "hb9cv_10m"
    HB9CV_10M_DK7ZB = "hb9cv_10m_dk7zb"
    HB9CV_6M = "hb9cv_6m"
    HB9CV_2M = "hb9cv_2m"

    @property
    def label_key(self) -> str:
        return f"phased_beam.preset.{self.value}"

    @property
    def variant(self) -> PhasedBeamVariant:
        return _PRESET_GEOMETRY[self].variant

    @property
    def anchor_frequency_hz(self) -> float:
        return _PRESET_GEOMETRY[self].frequency_hz

    @property
    def default_wire_radius_m(self) -> float:
        return _PRESET_GEOMETRY[self].wire_radius_m


@dataclass(frozen=True, slots=True)
class _ReferenceGeometry:
    variant: PhasedBeamVariant
    frequency_hz: float
    forward_length_m: float
    rear_length_m: float
    spacing_m: float
    wire_radius_m: float
    phase_line_impedance_ohm: float | None
    phase_line_velocity_factor: float | None
    phase_line_length_m: float | None
    ideal_source_amplitude_ratio: float
    ideal_source_phase_deg: float


def _lambda_at(frequency_hz: float) -> float:
    return units.wavelength_m(frequency_hz)


_ZL_FREQUENCY_HZ = 28_500_000.0
_ZL_WAVELENGTH_M = _lambda_at(_ZL_FREQUENCY_HZ)

_PRESET_GEOMETRY: dict[PhasedBeamPreset, _ReferenceGeometry] = {
    PhasedBeamPreset.ZL_SPECIAL_10M: _ReferenceGeometry(
        variant=PhasedBeamVariant.ZL_SPECIAL,
        frequency_hz=_ZL_FREQUENCY_HZ,
        forward_length_m=0.465 * _ZL_WAVELENGTH_M,
        rear_length_m=0.506 * _ZL_WAVELENGTH_M,
        spacing_m=0.125 * _ZL_WAVELENGTH_M,
        wire_radius_m=_inches(0.5) / 2.0,
        phase_line_impedance_ohm=35.0,
        phase_line_velocity_factor=0.66,
        phase_line_length_m=0.13 * _ZL_WAVELENGTH_M,
        ideal_source_amplitude_ratio=PHASED_BEAM_IDEAL_SOURCE_AMPLITUDE_RATIO,
        ideal_source_phase_deg=PHASED_BEAM_IDEAL_SOURCE_PHASE_DEG,
    ),
    # Cebik / Rothammels 10 m HB9CV element geometry at 28.5 MHz.
    PhasedBeamPreset.HB9CV_10M: _ReferenceGeometry(
        variant=PhasedBeamVariant.HB9CV,
        frequency_hz=28_500_000.0,
        forward_length_m=_inches(190.5),
        rear_length_m=_inches(210.31),
        spacing_m=_inches(51.77),
        wire_radius_m=_inches(1.0) / 2.0,
        phase_line_impedance_ohm=None,
        phase_line_velocity_factor=None,
        phase_line_length_m=None,
        ideal_source_amplitude_ratio=PHASED_BEAM_IDEAL_SOURCE_AMPLITUDE_RATIO,
        ideal_source_phase_deg=PHASED_BEAM_IDEAL_SOURCE_PHASE_DEG,
    ),
    # DK7ZB table 1 (FA 12/97): 10 m row R=5300 mm, S=4900 mm, A=1330 mm;
    # center element tube 16 mm diameter (ends telescope to 12 mm and are not modeled).
    PhasedBeamPreset.HB9CV_10M_DK7ZB: _ReferenceGeometry(
        variant=PhasedBeamVariant.HB9CV,
        frequency_hz=28_300_000.0,
        forward_length_m=_mm(4900.0),
        rear_length_m=_mm(5300.0),
        spacing_m=_mm(1330.0),
        wire_radius_m=_mm(16.0) / 2.0,
        phase_line_impedance_ohm=None,
        phase_line_velocity_factor=None,
        phase_line_length_m=None,
        ideal_source_amplitude_ratio=PHASED_BEAM_IDEAL_SOURCE_AMPLITUDE_RATIO,
        ideal_source_phase_deg=PHASED_BEAM_IDEAL_SOURCE_PHASE_DEG,
    ),
    # DK7ZB table 1 (FA 12/97): R=3000 mm, S=2770 mm, A=750 mm; center
    # element tube 16 mm diameter (ends telescope to 12 mm and are not modeled).
    PhasedBeamPreset.HB9CV_6M: _ReferenceGeometry(
        variant=PhasedBeamVariant.HB9CV,
        frequency_hz=50_000_000.0,
        forward_length_m=_mm(2770.0),
        rear_length_m=_mm(3000.0),
        spacing_m=_mm(750.0),
        wire_radius_m=_mm(16.0) / 2.0,
        phase_line_impedance_ohm=None,
        phase_line_velocity_factor=None,
        phase_line_length_m=None,
        ideal_source_amplitude_ratio=PHASED_BEAM_IDEAL_SOURCE_AMPLITUDE_RATIO,
        ideal_source_phase_deg=PHASED_BEAM_IDEAL_SOURCE_PHASE_DEG,
    ),
    # DK7ZB table 1: printed 2 m row R=1020, S=945, A=260, RS=190, SS=180,
    # C=12 pF. The 1020/945 lengths equal l=150/f and l=139/f at ~147 MHz;
    # the printed geometry is retained and the frequency discrepancy is
    # documented in the CW0 dossier. The 2 m element is one 8x1 mm tube.
    PhasedBeamPreset.HB9CV_2M: _ReferenceGeometry(
        variant=PhasedBeamVariant.HB9CV,
        frequency_hz=147_000_000.0,
        forward_length_m=_mm(945.0),
        rear_length_m=_mm(1020.0),
        spacing_m=_mm(260.0),
        wire_radius_m=_mm(8.0) / 2.0,
        phase_line_impedance_ohm=None,
        phase_line_velocity_factor=None,
        phase_line_length_m=None,
        ideal_source_amplitude_ratio=PHASED_BEAM_IDEAL_SOURCE_AMPLITUDE_RATIO,
        ideal_source_phase_deg=PHASED_BEAM_IDEAL_SOURCE_PHASE_DEG,
    ),
}

PHASED_BEAM_PRESET_ORDER = (
    PhasedBeamPreset.ZL_SPECIAL_10M,
    PhasedBeamPreset.HB9CV_10M,
    PhasedBeamPreset.HB9CV_10M_DK7ZB,
    PhasedBeamPreset.HB9CV_6M,
    PhasedBeamPreset.HB9CV_2M,
)


def phased_beam_minimum_height_m(
    preset: PhasedBeamPreset = PhasedBeamPreset.ZL_SPECIAL_10M,
    *,
    frequency_hz: float | None = None,
    polarization: Polarization = Polarization.HORIZONTAL,
) -> float:
    """Return the element-center height where vertical elements clear ground."""

    key = PhasedBeamPreset(preset)
    reference = _PRESET_GEOMETRY[key]
    target = reference.frequency_hz if frequency_hz is None else frequency_hz
    ensure_positive(target, name="frequency_hz")
    ratio = reference.frequency_hz / target
    longest = max(reference.forward_length_m, reference.rear_length_m) * ratio
    if Polarization(polarization) is Polarization.VERTICAL:
        return longest / 2.0
    return 0.0


def phased_beam_parameters(
    preset: PhasedBeamPreset = PhasedBeamPreset.ZL_SPECIAL_10M,
    *,
    frequency_hz: float | None = None,
    height_m: float = PHASED_BEAM_DEFAULT_HEIGHT_M,
    azimuth_deg: float = 0.0,
    polarization: Polarization = Polarization.HORIZONTAL,
    wire_radius_m: float | None = None,
    material: ConductorMaterial = ALUMINUM,
    ground: GroundModel = FREE_SPACE,
) -> PhasedBeamParameters:
    """Return a published phased-beam geometry, optionally scaled in frequency.

    Longitudinal dimensions (element lengths, spacing and the ZL Special
    phase-line length) scale as ``anchor / target``. The conductor radius,
    phase-line Z0/VF, variant, and HB9CV ideal-source values stay at their
    published construction/reference defaults. The reference table is the
    authority.
    """

    key = PhasedBeamPreset(preset)
    reference = _PRESET_GEOMETRY[key]
    target = reference.frequency_hz if frequency_hz is None else frequency_hz
    ensure_positive(target, name="frequency_hz")
    ratio = reference.frequency_hz / target
    return PhasedBeamParameters(
        variant=reference.variant,
        frequency_hz=target,
        forward_length_m=reference.forward_length_m * ratio,
        rear_length_m=reference.rear_length_m * ratio,
        spacing_m=reference.spacing_m * ratio,
        wire_radius_m=(reference.wire_radius_m if wire_radius_m is None else wire_radius_m),
        height_m=height_m,
        azimuth_deg=azimuth_deg,
        polarization=polarization,
        phase_line_impedance_ohm=reference.phase_line_impedance_ohm,
        phase_line_velocity_factor=reference.phase_line_velocity_factor,
        phase_line_length_m=(
            None if reference.phase_line_length_m is None else reference.phase_line_length_m * ratio
        ),
        ideal_source_amplitude_ratio=reference.ideal_source_amplitude_ratio,
        ideal_source_phase_deg=reference.ideal_source_phase_deg,
        material=material,
        ground=ground,
    )


@dataclass(frozen=True, slots=True)
class PhasedBeamParameters:
    """Two-element phased array with a ZL Special or HB9CV feed variant.

    ``height_m`` is the element-center height. The rear element is at local
    x=0 and the forward element at local x=spacing; maximum radiation is in
    the +x direction after the azimuth rotation. Horizontal polarization keeps
    the elements across local y at z=height_m; vertical polarization rotates
    them across z centered on height_m.

    ZL Special uses a single feed at the forward element center and an ideal
    lossless transmission line from the rear element center with
    ``phase_reversal=True`` to represent the half twist. HB9CV uses ideal
    sources at both element centers; its gamma/Tee matching bars and series
    capacitor are deliberately not modeled, so no exact HB9CV input impedance
    or 50 ohm match is claimed.
    """

    variant: PhasedBeamVariant
    frequency_hz: float
    forward_length_m: float
    rear_length_m: float
    spacing_m: float
    wire_radius_m: float
    height_m: float = PHASED_BEAM_DEFAULT_HEIGHT_M
    azimuth_deg: float = 0.0
    polarization: Polarization = Polarization.HORIZONTAL
    phase_line_impedance_ohm: float | None = None
    phase_line_velocity_factor: float | None = None
    phase_line_length_m: float | None = None
    ideal_source_amplitude_ratio: float = PHASED_BEAM_IDEAL_SOURCE_AMPLITUDE_RATIO
    ideal_source_phase_deg: float = PHASED_BEAM_IDEAL_SOURCE_PHASE_DEG
    material: ConductorMaterial = ALUMINUM
    ground: GroundModel = FREE_SPACE

    def __post_init__(self) -> None:
        ensure_positive(self.frequency_hz, name="frequency_hz")
        ensure_positive(self.forward_length_m, name="forward_length_m")
        ensure_positive(self.rear_length_m, name="rear_length_m")
        ensure_positive(self.spacing_m, name="spacing_m")
        ensure_positive(self.wire_radius_m, name="wire_radius_m")
        ensure_non_negative(self.height_m, name="height_m")
        ensure_positive(
            self.ideal_source_amplitude_ratio,
            name="ideal_source_amplitude_ratio",
        )
        if not math.isfinite(self.ideal_source_phase_deg):
            raise ValueError("ideal_source_phase_deg must be finite")
        object.__setattr__(self, "variant", PhasedBeamVariant(self.variant))
        object.__setattr__(self, "polarization", Polarization(self.polarization))
        object.__setattr__(
            self,
            "azimuth_deg",
            units.normalize_azimuth_degrees(self.azimuth_deg),
        )
        if self.forward_length_m <= 2.0 * self.wire_radius_m:
            raise ValueError("forward_length_m must exceed the conductor diameter")
        if self.rear_length_m <= 2.0 * self.wire_radius_m:
            raise ValueError("rear_length_m must exceed the conductor diameter")
        if self.spacing_m <= 2.0 * self.wire_radius_m:
            raise ValueError("phased-beam element spacing must exceed the conductor diameter")
        if self.variant is PhasedBeamVariant.ZL_SPECIAL:
            for name, value in (
                ("phase_line_impedance_ohm", self.phase_line_impedance_ohm),
                ("phase_line_velocity_factor", self.phase_line_velocity_factor),
                ("phase_line_length_m", self.phase_line_length_m),
            ):
                if value is None:
                    raise ValueError(f"ZL Special requires {name}")
                ensure_positive(value, name=name)
            if (
                self.phase_line_velocity_factor is not None
                and self.phase_line_velocity_factor > 1.0
            ):
                raise ValueError("phase_line_velocity_factor must not exceed 1")
            if self.phase_line_length_m is not None and self.phase_line_length_m < self.spacing_m:
                raise ValueError("phase_line_length_m must be at least spacing_m for a ZL Special")
        else:
            if any(
                value is not None
                for value in (
                    self.phase_line_impedance_ohm,
                    self.phase_line_velocity_factor,
                    self.phase_line_length_m,
                )
            ):
                raise ValueError(
                    "HB9CV phase-line fields are not modeled; leave them empty "
                    "and use the ideal-source limitation"
                )
        if self.polarization is Polarization.VERTICAL and self.lowest_point_m <= 0.0:
            raise ValueError(
                "vertical phased-beam elements would extend below ground; "
                "increase height_m or reduce the longest element"
            )

    @property
    def template_name(self) -> str:
        return self.variant.template_name

    @property
    def is_zl_special(self) -> bool:
        return self.variant is PhasedBeamVariant.ZL_SPECIAL

    @property
    def is_hb9cv(self) -> bool:
        return self.variant is PhasedBeamVariant.HB9CV

    @property
    def wavelength_m(self) -> float:
        return units.wavelength_m(self.frequency_hz)

    @property
    def boom_length_m(self) -> float:
        """Element-center span along the boom (rear to forward plane)."""

        return self.spacing_m

    @property
    def feed_wire_id(self) -> str:
        return PHASED_BEAM_FORWARD_WIRE_ID

    @property
    def feed_height_m(self) -> float:
        return self.height_m

    @property
    def lowest_point_m(self) -> float:
        if self.polarization is Polarization.VERTICAL:
            return self.height_m - max(self.forward_length_m, self.rear_length_m) / 2.0
        return self.height_m

    @property
    def top_height_m(self) -> float:
        if self.polarization is Polarization.VERTICAL:
            return self.height_m + max(self.forward_length_m, self.rear_length_m) / 2.0
        return self.height_m

    @property
    def total_conductor_length_m(self) -> float:
        return self.forward_length_m + self.rear_length_m

    @property
    def phase_line_electrical_length_m(self) -> float | None:
        if self.phase_line_length_m is None or self.phase_line_velocity_factor is None:
            return None
        return self.phase_line_length_m / self.phase_line_velocity_factor

    @property
    def reference_matching_line_length_m(self) -> float | None:
        if not self.is_zl_special:
            return None
        return PHASED_BEAM_REFERENCE_MATCHING_LINE_FRACTION * self.wavelength_m

    def matching_line_input_impedance_ohm(
        self,
        load_impedance_ohm: complex,
        *,
        frequency_hz: float | None = None,
    ) -> complex | None:
        """Transform a ZL Special feedpoint impedance through the reference section.

        The published 0.13 lambda, 35 ohm, VF 0.66 matching section is a
        construction/analysis reference only; it is not part of the canonical
        solver model. HB9CV has no modeled matching section and returns None.
        """

        if not self.is_zl_special:
            return None
        length_m = self.reference_matching_line_length_m
        if length_m is None:
            return None
        target = self.frequency_hz if frequency_hz is None else frequency_hz
        ensure_positive(target, name="frequency_hz")
        line = FeedLine(
            characteristic_impedance_ohm=PHASED_BEAM_REFERENCE_MATCHING_LINE_IMPEDANCE_OHM,
            length_m=length_m,
            velocity_factor=PHASED_BEAM_REFERENCE_MATCHING_LINE_VELOCITY_FACTOR,
        )
        return line.input_impedance(load_impedance_ohm, target)

    def to_antenna(self, *, name: str | None = None) -> AntennaModel:
        angle = units.degrees_to_radians(self.azimuth_deg)
        cos_angle = math.cos(angle)
        sin_angle = math.sin(angle)

        def point(local_x_m: float, local_y_m: float, local_z_m: float) -> Point3D:
            return Point3D(
                x_m=local_x_m * cos_angle - local_y_m * sin_angle,
                y_m=local_x_m * sin_angle + local_y_m * cos_angle,
                z_m=local_z_m,
            )

        def element_wire(wire_id: str, position_m: float, length_m: float) -> Wire:
            half = length_m / 2.0
            if self.polarization is Polarization.VERTICAL:
                start = point(position_m, 0.0, self.height_m - half)
                end = point(position_m, 0.0, self.height_m + half)
            else:
                start = point(position_m, -half, self.height_m)
                end = point(position_m, half, self.height_m)
            return Wire(
                id=wire_id,
                start=start,
                end=end,
                radius_m=self.wire_radius_m,
                material=self.material,
            )

        rear = element_wire(
            PHASED_BEAM_REAR_WIRE_ID,
            0.0,
            self.rear_length_m,
        )
        if self.is_hb9cv:
            # Cebik's ideal-source HB9CV convention reverses the rear element
            # so the published relative current phase applies directly.
            rear = Wire(
                id=rear.id,
                start=rear.end,
                end=rear.start,
                radius_m=rear.radius_m,
                material=rear.material,
            )
        forward = element_wire(
            PHASED_BEAM_FORWARD_WIRE_ID,
            self.spacing_m,
            self.forward_length_m,
        )
        wires: tuple[Wire, ...] = (rear, forward)

        transmission_lines: tuple[TransmissionLine, ...] = ()
        sources: tuple[Source, ...] = ()
        if self.is_zl_special:
            impedance = self.phase_line_impedance_ohm
            velocity_factor = self.phase_line_velocity_factor
            line_length = self.phase_line_length_m
            if impedance is None or velocity_factor is None or line_length is None:
                raise ValueError("ZL Special requires the phase-line fields")
            transmission_lines = (
                TransmissionLine(
                    id=PHASED_BEAM_PHASE_LINE_ID,
                    start_wire_id=PHASED_BEAM_REAR_WIRE_ID,
                    start_offset_m=self.rear_length_m / 2.0,
                    end_wire_id=PHASED_BEAM_FORWARD_WIRE_ID,
                    end_offset_m=self.forward_length_m / 2.0,
                    characteristic_impedance_ohm=impedance,
                    length_m=line_length,
                    velocity_factor=velocity_factor,
                    phase_reversal=True,
                ),
            )
        else:
            sources = (
                Source(
                    wire_id=PHASED_BEAM_REAR_WIRE_ID,
                    offset_m=self.rear_length_m / 2.0,
                    amplitude=self.ideal_source_amplitude_ratio,
                    phase_deg=self.ideal_source_phase_deg,
                ),
            )

        return AntennaModel(
            name=name or self.template_name,
            design_frequency_hz=self.frequency_hz,
            wires=wires,
            feed=FeedPoint(
                wire_id=PHASED_BEAM_FORWARD_WIRE_ID,
                offset_m=self.forward_length_m / 2.0,
            ),
            environment=Environment(ground=self.ground),
            transmission_lines=transmission_lines,
            sources=sources,
        )
