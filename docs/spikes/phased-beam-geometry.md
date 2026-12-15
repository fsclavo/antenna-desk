# Phased two-element beam geometry note (CW3)

- **Scope:** ZL Special primary and HB9CV variant, schema 82.
- **Reference package:** [`../CW0_REFERENCE_DOSSIER.md`](../CW0_REFERENCE_DOSSIER.md)
  §CW3 (accepted 2026-12-15).

## Coordinates and variant semantics

- The boom axis is local +X: the rear element is at x=0 and the forward
  element at x=`spacing_m`; maximum radiation is toward +X after the azimuth
  rotation. Horizontal polarization places elements across local Y at
  `height_m`; vertical polarization places them across local Z centered on
  `height_m`.
- The feed is the center of the forward element. The ZL Special adds one
  ideal lossless `TransmissionLine` from the rear center to the forward center
  with `phase_reversal=True` (the NEC negative-characteristic-impedance
  convention), representing the half twist without routing a physical wire
  near the elements.
- The HB9CV variant uses no transmission line or gamma/Tee/capacitor geometry.
  The rear wire is reversed and driven by one ideal `Source` at its center,
  with `ideal_source_amplitude_ratio` and `ideal_source_phase_deg` as the
  voltage-source ratio/phase relative to the primary forward source. This
  models pattern/gain shape only; the input impedance and 50 Ω match are not
  claims. The presets use Cebik's 0.92/−44° maximum-F/B starting values.
- DK7ZB 10 m/6 m telescoping elements are modeled as a uniform 16 mm center
  tube; 2 m uses the published single 8 mm tube. The 2 m printed table is
  retained despite its ~147 MHz effective frequency and 180 mm SS value.

## Matching-line reference

Cebik's ZL Special reference matching section is 0.13 λ of 35 Ω RG-83 at
VF 0.66. `PhasedBeamParameters.matching_line_input_impedance_ohm()` transforms
a simulated feedpoint impedance analytically for reporting/verification, but
the matching section is not emitted in the solver deck. Add a project matching
network or feed line when the simulated 50 Ω match matters.

## Geometry presentation and reporting

The scene draws the two canonical element wires and the phase line as a dashed
`transmission-line` overlay (not a canonical wire). Dimensions anchor to the
real element endpoints and centers; elevation/plan views are chosen by
`recommended_view()` (plan for horizontal, elevation for vertical). Reports
include variant, element lengths, spacing, phase-line fields or ideal-source
fields, the reference matching section, and the HB9CV limitation.
