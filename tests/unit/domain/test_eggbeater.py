# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import math
from dataclasses import replace

import pytest

from antennadesk.domain.antennas.eggbeater import (
    CEBIK_TURNSTILE_REFERENCE_CROSSING_SEPARATION_M,
    CEBIK_TURNSTILE_REFERENCE_FREQUENCY_HZ,
    EGGBEATER_PRESET_ORDER,
    M2_EB144_REFERENCE_LOOP_DIAMETER_M,
    M2_EB144_REFERENCE_LOOP_LENGTH_M,
    M2_EB432_REFERENCE_LOOP_LENGTH_M,
    EggbeaterParameters,
    EggbeaterPreset,
    EggbeaterVariant,
    eggbeater_parameters,
)
from antennadesk.domain.antennas.materials import ALUMINUM, COPPER
from antennadesk.domain.design.band_plan import BandEvidence, default_band_plan
from antennadesk.domain.design.feed_balance import feed_balance, requires_current_balun


def test_eggbeater_presets_match_the_dossier() -> None:
    seventy = eggbeater_parameters(EggbeaterPreset.EGGBEATER_70CM_M2)
    assert seventy.variant is EggbeaterVariant.EGGBEATER
    assert seventy.frequency_hz == pytest.approx(432_000_000.0)
    assert seventy.loop_circumference_m == pytest.approx(0.739775)
    assert seventy.loop_diameter_m == pytest.approx(M2_EB432_REFERENCE_LOOP_LENGTH_M / math.pi)
    assert seventy.wire_radius_m == pytest.approx(0.00129413)
    assert seventy.material is COPPER
    assert seventy.reflector_enabled is True
    assert seventy.reflector_radial_count == 8
    assert seventy.reflector_radial_length_m == pytest.approx(0.2286)
    assert seventy.reflector_spacing_m == pytest.approx(0.0889)
    assert seventy.ideal_source_phase_deg == pytest.approx(-90.0)
    model = seventy.to_antenna()
    assert len(model.wires) == 40
    assert len(model.sources) == 1
    assert model.transmission_lines == ()
    feed_wire = model.wire_by_id("eggbeater-loop-feed-1")
    assert model.feed.wire_id == "eggbeater-loop-feed-1"
    assert model.feed.offset_m == pytest.approx(feed_wire.length_m / 2.0)
    source = model.sources[0]
    assert source.wire_id == "eggbeater-loop-feed-2"
    assert source.phase_deg == pytest.approx(270.0)
    loop_wires = [wire for wire in model.wires if wire.id.startswith("eggbeater-loop-")]
    assert len(loop_wires) == 32
    assert sum(wire.length_m for wire in loop_wires) == pytest.approx(
        2.0 * 0.739775,
        rel=1e-9,
    )

    two = eggbeater_parameters(EggbeaterPreset.EGGBEATER_2M_M2)
    assert two.frequency_hz == pytest.approx(145_000_000.0)
    assert two.loop_circumference_m == pytest.approx(M2_EB144_REFERENCE_LOOP_LENGTH_M)
    assert two.loop_diameter_m == pytest.approx(M2_EB144_REFERENCE_LOOP_DIAMETER_M)
    assert two.reflector_radial_length_m == pytest.approx(0.508)
    assert two.reflector_spacing_m == pytest.approx(0.254)

    turnstile = eggbeater_parameters(EggbeaterPreset.TURNSTILE_6M_CEBIK)
    assert turnstile.variant is EggbeaterVariant.TURNSTILE
    assert turnstile.frequency_hz == pytest.approx(CEBIK_TURNSTILE_REFERENCE_FREQUENCY_HZ)
    assert turnstile.dipole_length_m == pytest.approx(111.6 * 0.0254)
    assert turnstile.wire_radius_m == pytest.approx(0.44 * 0.0254 / 2.0)
    assert turnstile.crossing_separation_m == pytest.approx(
        0.005 * 299_792_458.0 / CEBIK_TURNSTILE_REFERENCE_FREQUENCY_HZ
    )
    assert turnstile.height_m == pytest.approx(
        299_792_458.0 / CEBIK_TURNSTILE_REFERENCE_FREQUENCY_HZ
    )
    assert turnstile.phase_line_impedance_ohm == pytest.approx(70.0)
    assert turnstile.phase_line_velocity_factor == pytest.approx(1.0)
    assert turnstile.phase_line_electrical_length_deg == pytest.approx(90.0)
    assert turnstile.phase_line_length_m == pytest.approx(0.25 * turnstile.wavelength_m)
    assert turnstile.material is ALUMINUM
    assert turnstile.reflector_enabled is False
    model = turnstile.to_antenna()
    assert len(model.wires) == 2
    assert len(model.transmission_lines) == 1
    assert model.sources == ()
    line = model.transmission_lines[0]
    assert line.id == "eggbeater-phase-line"
    assert line.characteristic_impedance_ohm == pytest.approx(70.0)
    assert line.electrical_length_m == pytest.approx(0.25 * turnstile.wavelength_m)
    assert model.feed.wire_id == "eggbeater-dipole-1"
    assert model.feed.offset_m == pytest.approx(turnstile.dipole_length_m / 2.0)


def test_eggbeater_loop_geometry_is_orthogonal_and_clear_of_the_reflector() -> None:
    parameters = eggbeater_parameters(EggbeaterPreset.EGGBEATER_70CM_M2)
    model = parameters.to_antenna()
    loops = {
        index: tuple(wire for wire in model.wires if wire.id.startswith(f"eggbeater-loop-{index}-"))
        for index in (1, 2)
    }
    assert all(loops[index] for index in (1, 2))
    for index in (1, 2):
        points = [point for wire in loops[index] for point in (wire.start, wire.end)]
        y_values = {round(point.y_m, 9) for point in points}
        if index == 1:
            assert y_values == {0.0}
        else:
            assert all(abs(value) < 1e-9 or abs(value) > 1e-9 for value in y_values)
    reflector = [wire for wire in model.wires if wire.id.startswith("eggbeater-reflector-")]
    assert len(reflector) == 8
    expected_z = parameters.height_m - parameters.reflector_spacing_m
    assert all(wire.start.z_m == pytest.approx(expected_z) for wire in reflector)
    assert all(wire.start.z_m < parameters.height_m for wire in reflector)


def test_eggbeater_preset_band_anchors_and_scaling() -> None:
    assert EGGBEATER_PRESET_ORDER == (
        EggbeaterPreset.EGGBEATER_70CM_M2,
        EggbeaterPreset.EGGBEATER_2M_M2,
        EggbeaterPreset.TURNSTILE_6M_CEBIK,
    )
    reference = eggbeater_parameters(EggbeaterPreset.EGGBEATER_70CM_M2)
    in_band = eggbeater_parameters(
        EggbeaterPreset.EGGBEATER_70CM_M2,
        frequency_hz=435_000_000.0,
    )
    assert in_band.loop_circumference_m == pytest.approx(reference.loop_circumference_m)
    scaled = eggbeater_parameters(
        EggbeaterPreset.EGGBEATER_70CM_M2,
        frequency_hz=864_000_000.0,
    )
    assert scaled.loop_circumference_m == pytest.approx(reference.loop_circumference_m * 0.5)
    assert scaled.reflector_spacing_m == pytest.approx(reference.reflector_spacing_m * 0.5)
    assert scaled.height_m == pytest.approx(reference.height_m * 0.5)

    turnstile = eggbeater_parameters(
        EggbeaterPreset.TURNSTILE_6M_CEBIK,
        frequency_hz=145_000_000.0,
    )
    assert turnstile.dipole_length_m == pytest.approx(
        0.4775 * turnstile.wavelength_m,
        rel=1e-4,
    )
    assert turnstile.height_m == pytest.approx(turnstile.wavelength_m)
    assert turnstile.crossing_separation_m == pytest.approx(
        CEBIK_TURNSTILE_REFERENCE_CROSSING_SEPARATION_M
    )


@pytest.mark.parametrize(
    ("changes", "match"),
    [
        ({"crossing_separation_m": 0.001}, "crossing_separation_m"),
        ({"loop_circumference_m": 0.00001}, "loop_circumference_m"),
        ({"reflector_radial_count": 0}, "reflector_radial_count"),
        ({"reflector_spacing_m": 2.5}, "reflector spacing"),
        ({"wire_radius_m": 0.0}, "wire_radius_m"),
        ({"ideal_source_amplitude_ratio": 0.0}, "ideal_source_amplitude_ratio"),
        ({"phase_line_velocity_factor": 1.2}, "phase_line_velocity_factor"),
        ({"phase_line_electrical_length_deg": 0.0}, "phase_line_electrical_length_deg"),
    ],
)
def test_eggbeater_validation(changes: dict[str, object], match: str) -> None:
    base = eggbeater_parameters(EggbeaterPreset.EGGBEATER_70CM_M2)
    with pytest.raises(ValueError, match=match):
        replace(base, **changes)  # type: ignore[arg-type]


def test_turnstile_validation_and_variant_guards() -> None:
    base = eggbeater_parameters(EggbeaterPreset.TURNSTILE_6M_CEBIK)
    with pytest.raises(ValueError, match="turnstile does not support"):
        replace(base, reflector_enabled=True)
    with pytest.raises(ValueError, match="dipole_length_m"):
        replace(base, dipole_length_m=0.0001)
    with pytest.raises(ValueError, match="turnstile height"):
        replace(base, height_m=0.0)
    with pytest.raises(ValueError, match="phase_line_electrical_length_deg"):
        replace(base, phase_line_electrical_length_deg=360.0)


def test_eggbeater_band_plan_and_feed_classification() -> None:
    for preset in EGGBEATER_PRESET_ORDER:
        parameters = eggbeater_parameters(preset)
        plan = default_band_plan(parameters)
        assert plan.note_key == "band.note.eggbeater"
        assert plan.evidence is BandEvidence.CURRENT
        assert feed_balance(parameters).value == "balanced"
        assert requires_current_balun(parameters) is True
        assert parameters.managed_load_ids == frozenset()


def test_eggbeater_direct_construction_uses_defaults() -> None:
    parameters = EggbeaterParameters(frequency_hz=432_000_000.0)
    assert parameters.variant is EggbeaterVariant.EGGBEATER
    assert parameters.reflector_enabled is False
    model = parameters.to_antenna()
    assert len(model.wires) == 32
    assert len(model.sources) == 1
    assert parameters.top_height_m > parameters.height_m
