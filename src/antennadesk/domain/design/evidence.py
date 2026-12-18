# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Evidence level of every catalog template.

`docs/VALIDATION_PLAN.md` defines three evidence levels:

- **A, reference-backed:** compared with a traceable independent source using a
  metric-specific tolerance.
- **B, published/heuristic:** based on a published design rule or starting
  point; structural and scaling tests are still required.
- **C, experimental:** arbitrary or unverified geometry.  Structural tests and
  a visible limitation are required; no accuracy claim is made.

This module is the machine-readable form of that classification.  The catalog
cannot add a template without an entry, and the table in the validation plan is
generated from it.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class EvidenceLevel(StrEnum):
    REFERENCE = "A"
    PUBLISHED = "B"
    EXPERIMENTAL = "C"


class ReferenceType(StrEnum):
    """The kind of reference behind an evidence row."""

    MEASUREMENT = "measurement"
    PUBLISHED_MODEL = "published_model"
    ANALYTICAL = "analytical"


@dataclass(frozen=True, slots=True)
class EvidenceEntry:
    template: str
    level: EvidenceLevel
    source: str
    tolerance: str
    limitation: str
    reference_type: ReferenceType = ReferenceType.ANALYTICAL


EVIDENCE: dict[str, EvidenceEntry] = {
    "wire_dipole": EvidenceEntry(
        template="wire_dipole",
        level=EvidenceLevel.REFERENCE,
        source=("NEC-2 User's Guide examples 1 and 3; ARRL Antenna Book, 24th ed., Ch. 2, p. 2.12"),
        tolerance="0.05 Ω impedance; 0.15 dB gain",
        limitation=(
            "Free-space and the published ground cases only. Optional wire sag "
            "uses a nine-segment parabolic approximation and is not part of the "
            "published reference comparison."
        ),
        reference_type=ReferenceType.PUBLISHED_MODEL,
    ),
    "folded_dipole": EvidenceEntry(
        template="folded_dipole",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "ARRL Antenna Book, 24th ed., Ch. 2, pp. 2.12-2.13: an equal-conductor "
            "folded dipole has the same gain and four times the resistance"
        ),
        tolerance="0.2 dB gain; 0.5 on the resistance ratio",
        limitation="No independent absolute impedance reference.",
    ),
    "folded_dipole_vertical": EvidenceEntry(
        template="folded_dipole_vertical",
        level=EvidenceLevel.EXPERIMENTAL,
        source=(
            "Derived from the published horizontal folded-dipole geometry by "
            "turning it 90 degrees about its long axis; the long conductors stay "
            "horizontal, the loop plane becomes vertical, and the feed is on the "
            "lower conductor. Checked by free-space rotational invariance and "
            "perfect/finite-ground sanity tests."
        ),
        tolerance="No independent vertical-plane gain or impedance reference.",
        limitation=(
            "The vertical-plane variant inherits the horizontal folded-dipole "
            "model, remains horizontally polarized, and is not separately "
            "measured."
        ),
    ),
    "cobweb": EvidenceEntry(
        template="cobweb",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "S. Hunt, G3TXQ, 'Cobweb Antenna' (2012): five-band per-side wire, "
            "center-to-corner, and measured SWR rows at 25 ft; ARRL/MFJ-1836H "
            "EZNEC 20 m pattern comparison is background only"
        ),
        tolerance=(
            "±2% on matched band-center resonance; ±2 Ω on the ~12 Ω 20 m "
            "pre-transformer resistance; regression gate SWR ≤1.5 at the matched "
            "band center"
        ),
        limitation=(
            "The common feed harness and ideal 1:4 transformer are installation "
            "approximations. Balun loss, common-mode current, insulation velocity "
            "factor, inter-band coupling, bandwidth, and absolute gain are not "
            "validated; the 20 m gain comparison is not a product tolerance."
        ),
        reference_type=ReferenceType.MEASUREMENT,
    ),
    "loop": EvidenceEntry(
        template="loop",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "ARRL Antenna Book, 24th ed., Ch. 5, p. 5.4, for the quad case; "
            "the polygon correction is a calibrated starting rule"
        ),
        tolerance="15 Ω for the quad preset only",
        limitation="Delta and arbitrary polygon side counts are structural.",
    ),
    "quad_loop": EvidenceEntry(
        template="quad_loop",
        level=EvidenceLevel.REFERENCE,
        source="ARRL Antenna Book, 24th ed., Ch. 5, p. 5.4: about 120 Ω at resonance",
        tolerance="15 Ω",
        limitation="Published quad geometry only.",
        reference_type=ReferenceType.PUBLISHED_MODEL,
    ),
    "delta_loop": EvidenceEntry(
        template="delta_loop",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "ON4UN, Low-Band DXing, Ch. 10: resonant delta-loop circumference "
            "is approximately 1.05-1.06 wavelengths"
        ),
        tolerance="1% on the resonant circumference",
        limitation=(
            "Circumference only; feedpoint impedance and polarization depend on "
            "the feed position and height."
        ),
    ),
    "magnetic_loop": EvidenceEntry(
        template="magnetic_loop",
        level=EvidenceLevel.EXPERIMENTAL,
        source=(
            "Small-loop geometry with an ideal series tuning capacitor; no "
            "independent numerical reference for the generated design"
        ),
        tolerance="Not applicable (structural)",
        limitation=(
            "The capacitor is an ideal series RLC element with optional ESR; the "
            "coupling loop, capacitor voltage, and detailed loss mechanisms are "
            "not modeled. Tune the capacitance with the solver or a measurement."
        ),
    ),
    "vertical": EvidenceEntry(
        template="vertical",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "ARRL practical length rules 234/f for a quarter-wave vertical and "
            "585/f for a 5/8-wave vertical"
        ),
        tolerance="0.5% on radiator length",
        limitation=(
            "Gain and feedpoint impedance depend on radial count, ground, and any "
            "capacitive top hat; those are not independently validated."
        ),
    ),
    "loaded_vertical": EvidenceEntry(
        template="loaded_vertical",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "K7MEM, 'Short Loaded Vertical', citing ARRL Antenna Book, 17th ed., "
            "pp. 16-5 to 16-11: a 102 in whip at 14.1 MHz needs a 4.511 µH base "
            "loading coil"
        ),
        tolerance="5% on the 102 in whip length and the 4.511 µH coil inductance",
        limitation=(
            "Only the published 14.1 MHz mobile example is reference-backed. The "
            "coil is an ideal series load; coil Q, ground, and the mobile "
            "installation are not modeled. Other loaded verticals remain "
            "experimental."
        ),
    ),
    "yagi": EvidenceEntry(
        template="yagi",
        level=EvidenceLevel.REFERENCE,
        source=(
            "NBS TN-688 5-element preset, 9.2 dBd (11.35 dBi); Cebik 28 MHz "
            "two-element gamma comparator (B: published-model comparator only)"
        ),
        tolerance=(
            "0.5 dB for the NBS preset only; gamma comparator B and product "
            "geometry/optimizer C have no numeric accuracy tolerance and no A claim"
        ),
        limitation=(
            "Only the published NBS preset at 50.1 MHz is reference-backed; the "
            "145 MHz editor default is scaled and heuristic. Edited element "
            "geometry is experimental. The optional folded driven element and "
            "beta/hairpin match change feed impedance and have no independent "
            "impedance reference. Tapered tips are geometric only; boom-mounting "
            "correction is not modeled. Gamma matches use the experimental "
            "MoMWire-only full-wave path: the Cebik 28 MHz comparator is B "
            "(published model, not a measurement), while the product gamma "
            "geometry/optimizer/segmentation/connectors/series capacitor/UI are C "
            "with no A, no measured gamma reference, and no accuracy claim. The "
            "GM1 18-case sweep found a persistent NEC-4/corrected-MININEC method "
            "split (nec2c 55.56 - j4.75 Ω / 5.79 dBi / AGT 0.9336 vs MoMWire bs2 "
            "49.48 - j2.39 Ω / 6.23 dBi / AGT 1.0278); no case met the gamma "
            "cross-engine tolerance (5 Ω / 0.3 dB / 0.05 AGT). nec2c rejects "
            "gamma with no fallback; the equivalent L/Pi/T network remains the "
            "product path."
        ),
        reference_type=ReferenceType.PUBLISHED_MODEL,
    ),
    "stacked_yagi": EvidenceEntry(
        template="stacked_yagi",
        level=EvidenceLevel.EXPERIMENTAL,
        source=(
            "Two to four identical Yagis on a vertical stack with ideal amplitude "
            "and phase sources; no independent numerical reference or published "
            "stacking measurement is used"
        ),
        tolerance="Not applicable (structural)",
        limitation=(
            "Mutual coupling is included by the wire solver. The feed network can "
            "be specified as an ideal N-way splitter plus equal phase-line "
            "increments; phase-line mode fixes the derived phase at the design "
            "frequency, while network mode co-simulates lossless NEC TL cards "
            "with frequency-dependent electrical length, the reference line, "
            "and their differential impedance transformation. A Wilkinson mode "
            "solves an equal N-way divider with ideal quarter-wave branches and "
            "star isolation resistors at a declared narrowband design frequency; "
            "splitter excess loss and a user-entered matched line loss plus a "
            "per-port load-mismatch correction are applied to realized gain. The "
            "loss-induced input-impedance shift, broadband Wilkinson "
            "component-tolerance guarantees, and the co-simulated network "
            "mode's ideal splitter are not modeled; "
            "a folded driven element is copied to every level as geometry-only, "
            "and Wilkinson mode provides optional per-level L/Pi/T matching "
            "networks, ideal transformer ratios, matched branch loss, a series R-L with "
            "parallel-C isolation-resistor model, and a bounded design-frequency "
            "component-tolerance corner check. An optional mast and "
            "guy wires are modeled once for the whole stack, and a beta/hairpin "
            "match is built at every driven element. "
            "The reported impedance and SWR refer to the primary network node "
            "(the splitter node in network mode or the Wilkinson splitter input). "
            "No stacking gain is claimed; "
            "verify spacing, phase, and matching with the solver or a measurement."
        ),
    ),
    "dual_polarization_yagi": EvidenceEntry(
        template="dual_polarization_yagi",
        level=EvidenceLevel.EXPERIMENTAL,
        source=(
            "DP1 145 MHz NEC2C spike: one NBS five-element Yagi copied "
            "horizontally and vertically with a symmetric longitudinal offset; "
            "DP3 adds an ideal branch-line quadrature hybrid and two internal feed "
            "lines. No published crossed-Yagi measurement or measured hybrid data "
            "is used"
        ),
        tolerance="Not applicable (structural; ideal hybrid)",
        limitation=(
            "The base Yagi is a scaled NBS starting design. The crossed geometry, "
            "0.025-wavelength default spacing, open inactive port, ideal sources, "
            "and CP metrics are not validated. The branch-line hybrid, isolated "
            "termination, port lines, matching networks, and transformers are "
            "ideal; the hybrid is narrowband. The boom, element mounts, mast "
            "interaction, relay, and measured hybrid behavior are not modeled. H/V "
            "modes still report the primary antenna port; hybrid mode reports the "
            "hybrid input. Branch tolerance corners are a bounded design-frequency "
            "check of the four hybrid arms; port lines, matching networks, and "
            "transformers are excluded. CP gain, axial ratio, and isolation are "
            "descriptive until a measurement or published crossed-Yagi reference "
            "exists; no gain or polarization accuracy claim is made."
        ),
    ),
    "log_periodic": EvidenceEntry(
        template="log_periodic",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "L. B. Cebik, W4RNL, 'A 10-Meter LPDA', Phase 3 (28-30 MHz, "
            "1.0 in elements, 75 ohm phase line); ARRL Antenna Book, 21st ed., "
            "Ch. 10, Table 2 (tau/sigma geometry)"
        ),
        tolerance=(
            "Published Cebik 10 m NEC-4 reference: 0.05 dB gain and 0.5 dB "
            "front-to-back at 29 MHz; 1% on the generated element lengths and "
            "spacings"
        ),
        limitation=(
            "Performance is compared with a published NEC-4 model, not a "
            "measurement. The reference is a free-space 28-30 MHz design at "
            "29 MHz; scaled or edited geometry is a starting point. The model "
            "is lossless, has no balun or feed-line loss, and does not include "
            "a rear stub or boom/mast interaction. The ARRL 7 MHz wire design "
            "is a swept-element V array and is not reproduced by this "
            "straight-element family. The 52 Ω impedance check is a nec2c "
            "regression baseline, not a published tolerance."
        ),
        reference_type=ReferenceType.PUBLISHED_MODEL,
    ),
    "moxon": EvidenceEntry(
        template="moxon",
        level=EvidenceLevel.REFERENCE,
        source="L. B. Cebik, W4RNL, 'The Moxon Rectangle: A Review', Table 1 and text",
        tolerance="1.5 Ω real; 5 Ω reactance; 0.3 dB gain; better than 30 dB F/B",
        limitation=(
            "Reference-backed at 14.17 MHz only; the 28.5 MHz editor default and "
            "dimensions scaled to another frequency or edited are a heuristic "
            "starting point."
        ),
        reference_type=ReferenceType.PUBLISHED_MODEL,
    ),
    "ocfd": EvidenceEntry(
        template="ocfd",
        level=EvidenceLevel.PUBLISHED,
        source="R. Sanders, VK2WB, 'Analysis of the Off Centre Fed (OCF) dipole', Table 1",
        tolerance="Published 200-350 Ω range, not a strict numeric tolerance",
        limitation="The source does not fully specify its EZNEC ground model.",
        reference_type=ReferenceType.PUBLISHED_MODEL,
    ),
    "inverted_v": EvidenceEntry(
        template="inverted_v",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "ARRL, 'Wire Antennas for the Beginner': 120-degree inverted-V total "
            "length is 465.6/f MHz feet"
        ),
        tolerance="1% on total length for the 120-degree case",
        limitation=(
            "The 90-degree case and ground detuning use separate empirical "
            "starting rules; gain and feedpoint impedance are not independently "
            "validated."
        ),
    ),
    "inverted_l": EvidenceEntry(
        template="inverted_l",
        level=EvidenceLevel.EXPERIMENTAL,
        source="Bent end-fed wire starting geometry; no independent numerical reference",
        tolerance="Not applicable (structural)",
        limitation=(
            "Vertical length, horizontal run, ground, and matching determine the "
            "result; tune them with the solver or a measurement."
        ),
    ),
    "fan_dipole": EvidenceEntry(
        template="fan_dipole",
        level=EvidenceLevel.EXPERIMENTAL,
        source="Per-band half-wave starting rule; mutual coupling is not modeled",
        tolerance="Not applicable (structural)",
        limitation="A coupled fan is not a parallel combination of independent dipoles.",
    ),
    "trap_dipole": EvidenceEntry(
        template="trap_dipole",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "RSARS, 'W3DZZ Multi-band Antenna 80-40-20-15-10m': 33 ft inner and "
            "22 ft outer sections, 7.1 MHz traps, 5.024 µH and 100 pF"
        ),
        tolerance="1% on the 33/22 ft sections; 2% on the trap resonance",
        limitation=(
            "The feed line and tuner are not modeled; the trap is an ideal "
            "parallel LC, and the default starting dimensions are a full-size "
            "80/20 m trap dipole rather than W3DZZ."
        ),
    ),
    "t2fd": EvidenceEntry(
        template="t2fd",
        level=EvidenceLevel.PUBLISHED,
        source="Cebik wide-long broadband starting rule",
        tolerance="Not a strict numeric tolerance",
        limitation="Termination resistor and transformer are ideal.",
    ),
    "endfed": EvidenceEntry(
        template="endfed",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "ARRL End-Fed Half-Wave Antenna Kit: 66 ft on 40 m, 33 ft on 20 m, "
            "16 ft on 10 m, 49:1 transformer, about 2500 Ω; PA9X: counterpoise "
            "0.05λ of the longest wavelength"
        ),
        tolerance="5% on the half-wave wire length; 0.05λ counterpoise; 49:1 ratio",
        limitation=(
            "The 49:1 transformer is an ideal ratio; the counterpoise is a "
            "straight wire; height and ground are not modeled. An optional "
            "feedpoint common-mode choke accepts measured series R/X at one "
            "frequency, but shack-end placement, shield transfer impedance, and "
            "the real cable route are not modeled. The fixed feed section and "
            "installation return reduce NEC end-source sensitivity, but absolute "
            "SWR remains segmentation-sensitive and must be verified with a VNA."
        ),
    ),
    "shortened_endfed_80_10": EvidenceEntry(
        template="shortened_endfed_80_10",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "Steve Nichols G0KYA, 'A shortened multi-band End-Fed Half Wave "
            "(EFHW) antenna for 80-10m'; EA7EER, 'Antena End Fed para 10-15-20-40 "
            "y 80 m'; G4WIF, 'End Fed Half Wave Antenna' (20.35 m + 110 µH + "
            "2.39 m, 49:1, 100 pF)"
        ),
        tolerance=(
            "Starting dimensions: 20.35 m lower section, 110 µH coil, 2.39 m "
            "top section; optional inverted-L starting installation about 8 m "
            "vertical and 15 m horizontal; published SWR 1.2-3.0 on 80 m and "
            "1.0-1.2 on 40 m"
        ),
        limitation=(
            "Starting dimensions only. The optional inverted-L bend is modeled as "
            "a sharp 90° corner; the horizontal run is the remaining wire length, "
            "so the published 8 m/15 m figures are a starting installation rather "
            "than an exact fixed geometry. The 49:1 transformer uses an ideal ratio "
            "with an optional primary 100 pF shunt and 0.198 µH leakage starting "
            "estimate; an optional measured loss table from Squash Practice/AF7NX "
            "is available (0.43/0.33/0.30/0.32 dB at the 80/40/20/10 m band "
            "centers, log-frequency interpolation between 3.75 and 28.5 MHz, "
            "clamped outside). Winding capacitance, capacitor ESR, ground, and "
            "matching losses are not modeled. An optional feedpoint common-mode "
            "choke accepts measured series R/X at one frequency; shack-end "
            "placement, shield transfer impedance, and the real cable route are "
            "not modeled. The leakage and loss values are from Squash Practice's "
            "measured 49:1 transformer, not this exact build. The cited comparison "
            "is 8-12 dB below a dipole on 80 m. Convergence is judged on R/X "
            "stability; SWR remains "
            "informational. Scaled or edited geometry is experimental."
        ),
    ),
    "shortened_endfed_40_10": EvidenceEntry(
        template="shortened_endfed_40_10",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "radioaficion.com, PA0EJH design, kx4o schematic: 40-20-10 m "
            "shortened EFHW with 10.01 m lower section, 23 µH coil, 1.85 m top "
            "section, 49:1 transformer, and 100 pF matching capacitor"
        ),
        tolerance="Starting dimensions only; no independent R/X or pattern tolerance is published",
        limitation=(
            "The 49:1 transformer uses an ideal ratio with an optional primary "
            "100 pF shunt and 0.198 µH leakage starting estimate; an optional "
            "measured loss table from Squash Practice/AF7NX is available "
            "(0.43/0.33/0.30/0.32 dB at the 80/40/20/10 m band centers, "
            "log-frequency interpolation between 3.75 and 28.5 MHz, clamped "
            "outside). Winding capacitance, capacitor ESR, ground, installation, "
            "and matching losses are not modeled. An optional feedpoint "
            "common-mode choke accepts measured series R/X at one frequency; "
            "shack-end placement, shield transfer impedance, and the real cable "
            "route are not modeled. The optional inverted-L bend uses a sharp 90° "
            "corner and the same remaining-length "
            "rule, but has no independent reference for this preset. The leakage "
            "and loss values are from Squash Practice's measured 49:1 transformer, "
            "not this exact build. CA4EMT documents a different 40-20-10 variant "
            "(34 µH, 1.6 m top, 1:8, 150 pF); this preset follows the 23 µH/100 pF "
            "schematic. Scaled or edited geometry is experimental. Convergence is "
            "judged on R/X stability; SWR remains informational."
        ),
    ),
    "sloper": EvidenceEntry(
        template="sloper",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "Chameleon Antenna CHA LEFS Feather operator's manual: 66.5 ft "
            "EFHW radiator, 49:1 transformer, far end about 25 ft, feed "
            "transformer about 3 ft; tested 40/20/15/10 m sloper patterns"
        ),
        tolerance="5% on the radiator length and deployment heights",
        limitation=(
            "The transformer, feed line, choke, and site coupling are not "
            "modeled; the editor's default sloper is 10 m to 0.5 m, so the "
            "published geometry is a starting point, not the default."
        ),
    ),
    "random_wire": EvidenceEntry(
        template="random_wire",
        level=EvidenceLevel.EXPERIMENTAL,
        source="Random-wire geometry with a tuner-assisted band plan",
        tolerance="Not applicable (structural)",
        limitation="No accuracy claim.",
    ),
    "g5rv": EvidenceEntry(
        template="g5rv",
        level=EvidenceLevel.PUBLISHED,
        source="Published G5RV dimensions; lossless transmission-line model",
        tolerance="Not a strict numeric tolerance",
        limitation="Line loss is not modeled; matching depends on the installation.",
    ),
    "zs6bkw": EvidenceEntry(
        template="zs6bkw",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "Cebik/W4RNL free-space SWR values 1.15, 1.47, and 1.56 at "
            "7.15/14.175/28.8 MHz; commercial 27.5 m / 450 Ω variant"
        ),
        tolerance=(
            "0.3 SWR nec2c regression band against the published model values at "
            "40/20/10 m; not an accuracy or measurement tolerance"
        ),
        limitation=(
            "Lossless line model. The 0.1 m source stub is shorter than NEC's "
            "recommended minimum segment length, so low bands report a "
            "segmentation warning; the 0.3 SWR band is a regression gate, not a "
            "published accuracy claim."
        ),
        reference_type=ReferenceType.PUBLISHED_MODEL,
    ),
    "zepp": EvidenceEntry(
        template="zepp",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "ARRL Antenna Book, 24th ed., Ch. 20: a true Zepp is an end-fed "
            "half-wave radiator matched by a quarter-wave open-wire line; "
            "W8JI, 'End-fed vertical J-pole and horizontal Zepp': a 1/4λ stub "
            "feeding a 1/2λ element with a 1:1 current balun at the tuner"
        ),
        tolerance=(
            "5% on the half-wave and quarter-wave starting lengths; the "
            "conductor spacing and radius set the stub impedance"
        ),
        limitation=(
            "Starting dimensions only. The 1:1 common-mode choke, coaxial feed "
            "line, common-mode current, and installation are not modeled; the "
            "stub balance degrades on even harmonics and the match requires "
            "tuning."
        ),
    ),
    "j_pole": EvidenceEntry(
        template="j_pole",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "M0UKD, 'Slim Jim and J Pole calculator': a J pole is 0.75λ tall, "
            "with a 0.5λ radiator and a 0.25λ matching stub; ARRL QST, Feb 2003, "
            "conventional 2 m J-pole dimensions"
        ),
        tolerance=(
            "1% on the half-wave and quarter-wave sections; 10% on the overall "
            "height against the ARRL 2 m construction"
        ),
        limitation=(
            "Starting dimensions only; the 50 Ω feed offset, ground, mast, and "
            "feed-line coupling are not independently validated."
        ),
    ),
    "slim_jim": EvidenceEntry(
        template="slim_jim",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "F. Judd, G2BCX, 'Slim Jim - 2 metre aerial', Practical Wireless, "
            "1978: about 60 in overall at 145 MHz; M0UKD calculator: 0.5λ "
            "radiator above a 0.25λ stub with a small gap"
        ),
        tolerance="1% on the half-wave and quarter-wave sections; 5% on the overall length at 2 m",
        limitation=(
            "Starting dimensions only; the feed point, fold spacing, and the "
            "effect of the feed line are not independently validated."
        ),
    ),
    "ringo": EvidenceEntry(
        template="ringo",
        level=EvidenceLevel.EXPERIMENTAL,
        source="Ringo radiator and ring starting geometry",
        tolerance="Not applicable (structural)",
        limitation="No independent numerical reference.",
    ),
    "flower_pot": EvidenceEntry(
        template="flower_pot",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "VK2ZOI, 'The Flower Pot Antenna': physical feed at the bottom of the "
            "choke, 45 mm choke, and 0.457 m top / 0.447 m bottom coax cuts; VK4PK "
            "6 m construction survey with a 63 mm choke and 1.273 m top / 1.245 m "
            "bottom cuts"
        ),
        tolerance=(
            "About 1% on the published 2 m and 6 m cut and choke lengths; the "
            "0.44λ estimator is a starting rule"
        ),
        limitation=(
            "Published physical construction only. The NEC model applies a separate "
            "1.087 electrical scale centered on the equivalent source at the arm "
            "junction, not at the physical feed. Impedance, gain, bandwidth, "
            "ground, mast, and real choke behavior are not validated; the choke is "
            "ideal and is not part of the geometry."
        ),
    ),
    "half_square": EvidenceEntry(
        template="half_square",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "L. B. Cebik, W4RNL, 'SCVs: A Family Album', Table 1 (7.15 MHz): "
            "62.4 ft horizontal by 39 ft vertical, about 4.6 dBi and 65 ohm"
        ),
        tolerance="5% on the frequency-scaled horizontal and vertical dimensions",
        limitation=(
            "Published free-space, maximum-gain starting geometry only. Pattern, "
            "feedpoint impedance, ground, support height, feed line, and the "
            "matching network are not independently validated."
        ),
    ),
    "bobtail_curtain": EvidenceEntry(
        template="bobtail_curtain",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "L. B. Cebik, W4RNL, 'SCVs: A Family Album', Table 1 (7.15 MHz): "
            "125 ft horizontal by 38 ft vertical, about 6.3 dBi and 40 ohm at "
            "the center-wire/top-horizontal junction"
        ),
        tolerance="5% on the frequency-scaled horizontal and vertical dimensions",
        limitation=(
            "Published free-space, maximum-gain starting geometry only. Pattern, "
            "feedpoint impedance versus feed height, ground, support height, and "
            "the feed line are not independently validated."
        ),
    ),
    "biquad": EvidenceEntry(
        template="biquad",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "Martybugs, 'Biquad Antenna Construction' (after Trevor Marshall), "
            "2.44 GHz: two square loops with quarter-wave sides (about 31 mm), "
            "15 mm reflector spacing, and a 123 mm square solid reflector; "
            "measured 11-12 dBi"
        ),
        tolerance="2% on loop side; 10% on reflector spacing",
        limitation=(
            "Only the starting loop side and spacing are reference-backed. The "
            "model uses a wire-rectangle reflector and shared rails, not the "
            "published solid reflector, so gain, feedpoint impedance, bandwidth, "
            "and ground effects are not reproduced. Tune or measure the "
            "installed antenna."
        ),
    ),
    "double_biquad": EvidenceEntry(
        template="double_biquad",
        level=EvidenceLevel.EXPERIMENTAL,
        source=(
            "Martybugs, 'Double Biquad Antenna', 2.4 GHz: two biquads side by "
            "side on a 110 x 220 mm solid reflector, about 13-14 dBi; the "
            "template is a four-loop vertical stack with a wire reflector"
        ),
        tolerance="Not applicable (structural mismatch)",
        limitation=(
            "The published double biquad is a side-by-side pair on a solid "
            "reflector, while the template stacks four loops vertically around "
            "shared rails with a wire reflector. The different topology changes "
            "the current distribution and feed impedance, so the published gain "
            "and dimensions are not a direct reference. Keep experimental."
        ),
    ),
    "beverage": EvidenceEntry(
        template="beverage",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "W. Silver, N0AX, and F. Donovan, W3LPL, 'The Beverage Antenna, 100 "
            "Years Later', QST, November 2021, pp. 55-57: a one-wavelength "
            "starting length, 500 ohm termination, and 6-10 ft typical height"
        ),
        tolerance="1% on the one-wavelength starting length; 500 ohm nominal termination",
        limitation=(
            "Only the starting length, termination, and height rule are "
            "reference-backed. The feed and termination are short vertical stubs "
            "to ground, not a complete ground system. The ideal 9:1 feed "
            "transformer is a practical matching assumption, not a published "
            "value. Gain, pattern, termination efficiency, ground conductivity, "
            "and feed line are not independently validated."
        ),
    ),
    "loaded_dipole": EvidenceEntry(
        template="loaded_dipole",
        level=EvidenceLevel.EXPERIMENTAL,
        source=(
            "R. Hiller, W5RH, 'Designing a Coil-Loaded (short) Dipole', BVARC, "
            "3.91 MHz: 62 ft total, coils about 50% out each side, 38.6 uH "
            "each; EZNEC feed resistance 8/21/25 ohm at 25/35/50 ft"
        ),
        tolerance="Not applicable (ground model unspecified)",
        limitation=(
            "The published example is a specific 3.91 MHz, 62 ft portable "
            "dipole; its EZNEC ground model is not stated, so the feed "
            "resistance could not be reproduced reliably. The template's "
            "generic defaults use a different coil position. Coil Q, core loss, "
            "self-capacitance, link contact resistance, and the portable "
            "installation are not modeled. Keep experimental."
        ),
    ),
    "phased_vertical": EvidenceEntry(
        template="phased_vertical",
        level=EvidenceLevel.EXPERIMENTAL,
        source=(
            "Quarter-wave-spaced vertical radiators with an ideal linear phase "
            "and amplitude progression; no independent numerical reference for "
            "the generated array"
        ),
        tolerance="Not applicable (structural)",
        limitation=(
            "Mutual coupling is included by the wire solver, but the combining "
            "network, per-element matching, feed-line loss, radial screen "
            "efficiency, and the installation are not modeled. The reported "
            "impedance and SWR refer only to the primary feed. Verify the pattern "
            "and match with the solver or a measurement."
        ),
    ),
    "quad_beam": EvidenceEntry(
        template="quad_beam",
        level=EvidenceLevel.EXPERIMENTAL,
        source=(
            "Quarter-wave-side square loops with a scaled reflector and optional "
            "director, fifth-wave spacing, and a center-side feed; no independent "
            "numerical reference for the generated beam"
        ),
        tolerance="Not applicable (structural)",
        limitation=(
            "The square loops are ideal thin-wire polygons. Spreaders, boom and "
            "mast effects, feed-line routing, and the matching network are not "
            "modeled. The quarter-wave side and fifth-wave spacing are starting "
            "heuristics; gain, front-to-back ratio, and feedpoint impedance are "
            "not independently validated."
        ),
    ),
    "quagi": EvidenceEntry(
        template="quagi",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "N6NB (W. Overbeck), 'The VHF Quagi', QST April 1977, and 'The "
            "Long-Boom Quagi', QST February 1978: 2 m 8-element and 432 MHz "
            "15-element measured gain ranges of 12-13 dBd and 14-15 dBd; "
            "Cebik, W4RNL, 'Quagi and Yagi on 2 Meters' (2001): WB4WEN-derived "
            "7/8-element and ARRL Handbook 7-element geometry and modeled 2 m "
            "SWR/F/B; ARRL Antenna Book, 18th ed., Table 19: 432 MHz "
            "15-element geometry"
        ),
        tolerance=(
            "1% on published dimensions; 2 m WB4WEN/Cebik direct 50 Ω SWR "
            "≤1.9:1 across 144-148 MHz (regression accepts ≤2.0:1); 8-element "
            "F/B ≥20 dB across 144-148 MHz (accept ≥17 dB); N6NB 2 m 8-element "
            "measured gain 12-13 dBd (accept 11-14 dBd); 70 cm 15-element F/B "
            "and SWR are model baselines only"
        ),
        limitation=(
            "Measured gain ranges apply only to the N6NB 8-element 2 m and "
            "15-element 432 MHz geometries, not the differently dimensioned "
            "Cebik 8-element or the ARRL Table 19 70 cm Quagi. The model uses "
            "a direct delta-gap feed on the closed driven loop; gamma/Tee "
            "matches, balun/choke, feed line, metal-boom correction, spreaders, "
            "TW/THHN insulation and the published ~1% loop-length shift, "
            "element taper, stacking/phasing, and absolute impedance are not "
            "modeled. Edited or frequency-scaled geometry is a starting point; "
            "the ARRL Table 19 70 cm geometry has no published F/B or SWR "
            "numeric target."
        ),
        reference_type=ReferenceType.MEASUREMENT,
    ),
    "zl_special": EvidenceEntry(
        template="zl_special",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "L. B. Cebik, W4RNL, 'Some Notes on Two-Element Horizontal Phased "
            "Arrays' Parts 3/4 (2002) and 'The HB9CV Phased Array and Gain "
            "Comparisons': 28.5 MHz ZL Special geometry and modeled 6.34 dBi / "
            "30.15 dB F/B; HB9CV ideal-source limits; M. Steyer, DK7ZB, "
            "'HB9CV-Antennen für 2 m, 6 m und 10 m', Funkamateur 12/97: "
            "published 2 m/6 m/10 m construction tables"
        ),
        tolerance=(
            "±2% on element lengths, spacing, and phase-line physical length; "
            "ZL Special 28.5 MHz free-space gain 6.34 dBi ±1 dB, F/B 30.15 dB "
            "±3 dB, feedpoint 20.76 + j5.70 Ω (R ±2 Ω, X ±3 Ω); HB9CV ideal-source "
            "limits only; gamma/Tee/capacitor match is not a solver accuracy claim"
        ),
        limitation=(
            "The ZL Special is a published NEC model and the HB9CV feed uses an "
            "ideal source pair; the HB9CV gamma/Tee bars, crossed phase lines, "
            "series capacitor, exact input impedance, and 50 Ω match are not "
            "modeled. The 2 m/6 m/10 m DK7ZB construction claims do not state "
            "height, ground, or solver conditions and are sanity checks only. "
            "The reference 0.13 λ RG-83 matching section is an analysis reference, "
            "not part of the solver model. Boom, supports, balun/choke, feed line, "
            "element taper, and absolute measurements are not modeled."
        ),
        reference_type=ReferenceType.PUBLISHED_MODEL,
    ),
    "hb9cv": EvidenceEntry(
        template="hb9cv",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "L. B. Cebik, W4RNL, 'Some Notes on Two-Element Horizontal Phased "
            "Arrays' Parts 3/4 (2002) and 'The HB9CV Phased Array and Gain "
            "Comparisons': 28.5 MHz ZL Special geometry and modeled 6.34 dBi / "
            "30.15 dB F/B; HB9CV ideal-source limits; M. Steyer, DK7ZB, "
            "'HB9CV-Antennen für 2 m, 6 m und 10 m', Funkamateur 12/97: "
            "published 2 m/6 m/10 m construction tables"
        ),
        tolerance=(
            "±2% on element lengths, spacing, and phase-line physical length; "
            "ZL Special 28.5 MHz free-space gain 6.34 dBi ±1 dB, F/B 30.15 dB "
            "±3 dB, feedpoint 20.76 + j5.70 Ω (R ±2 Ω, X ±3 Ω); HB9CV ideal-source "
            "limits only; gamma/Tee/capacitor match is not a solver accuracy claim"
        ),
        limitation=(
            "The ZL Special is a published NEC model and the HB9CV feed uses an "
            "ideal source pair; the HB9CV gamma/Tee bars, crossed phase lines, "
            "series capacitor, exact input impedance, and 50 Ω match are not "
            "modeled. The 2 m/6 m/10 m DK7ZB construction claims do not state "
            "height, ground, or solver conditions and are sanity checks only. "
            "The reference 0.13 λ RG-83 matching section is an analysis reference, "
            "not part of the solver model. Boom, supports, balun/choke, feed line, "
            "element taper, and absolute measurements are not modeled."
        ),
        reference_type=ReferenceType.PUBLISHED_MODEL,
    ),
    "k9ay": EvidenceEntry(
        template="k9ay",
        level=EvidenceLevel.REFERENCE,
        source=(
            "G. Breed, K9AY, 'The K9AY Terminated Loop—A Compact, Directional "
            "Receiving Antenna', QST vol. 81 no. 9, pp. 43-46 (Sept 1997): "
            "QST 1997 geometry, 9:1 transformer, 390/560/470 Ω termination, and "
            "ground-rod construction; K4IQJ/KA4PKB Dayton 2012 modeled single-loop "
            "RDF; PA3A EZNEC 160/80 m directivity; W8JI/Lewallen current and RDF "
            "cross-check"
        ),
        tolerance=(
            "±5% on published loop dimensions; modeled single-loop RDF 7.5 dB at "
            "160 m and ~7.3 dB at 80 m ±1 dB when the reference ground condition "
            "is matched; null depth and on-air F/B are report-only (no exact dB "
            "target)"
        ),
        limitation=(
            "K9AY is a small grounded receiving antenna; ground conductivity, "
            "height, installation, and the termination resistance strongly affect "
            "the null. The app's finite-ground GN 0 reflection-coefficient model "
            "differs from the Sommerfeld EZNEC/QST reference for this near-ground "
            "loop, so absolute null elevation and depth are not claimed; the base "
            "is modeled at the ~1 ft ground-rod attachment with a short ground lead. "
            "Transformer loss, choke/relay hardware, preamp/noise figure, arrays, "
            "and absolute gain are not modeled or claimed."
        ),
        reference_type=ReferenceType.PUBLISHED_MODEL,
    ),
    "flag": EvidenceEntry(
        template="flag",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "E. W. Cunningham, K6SE, 'Flags, Pennants, and Other Ground-Independent "
            "Low Band Receiving Antennas', QST July 2000, pp. 34-37, as reproduced "
            "with WA1ION construction/test results: Flag 29 ft x 14 ft, 16:1 feed "
            "transformer, ~900 Ω termination; W8JI receiving-antenna comparison"
        ),
        tolerance=(
            "±5% on published 29 ft x 14 ft geometry; 16:1 transformer ratio exact; "
            "900 Ω termination preset exact; modeled RDF 7.39 dB ±2 dB for the "
            "secondary W8JI comparison; measured null depths are report-only"
        ),
        limitation=(
            "Ground-independent Flag is a broadband receive antenna with no "
            "published absolute gain; the 16:1 transformer and termination are "
            "ideal, and common-mode choking, feed line, supports, transformer loss, "
            "preamp/noise figure, and measured null depth are not modeled. WA1ION "
            "field nulls depend on geometry, height, feed box, and termination."
        ),
        reference_type=ReferenceType.PUBLISHED_MODEL,
    ),
    "pennant": EvidenceEntry(
        template="pennant",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "E. W. Cunningham, K6SE, 'Flags, Pennants, and Other Ground-Independent "
            "Low Band Receiving Antennas', QST July 2000, pp. 34-37, as reproduced "
            "with WA1ION construction/test results: Pennant 14 ft vertical side, "
            "29 ft 10 in sloping sides, 29 ft apex distance, 16:1 feed transformer, "
            "~900 Ω termination; W8JI receiving-antenna comparison"
        ),
        tolerance=(
            "±5% on published 14 ft/29 ft 10 in/29 ft geometry; 16:1 transformer "
            "ratio exact; 900 Ω termination preset exact; modeled RDF 7.39 dB ±2 dB "
            "for the secondary W8JI comparison; measured null depths are report-only"
        ),
        limitation=(
            "Ground-independent Pennant is a broadband receive antenna with no "
            "published absolute gain; the 16:1 transformer and termination are "
            "ideal, and common-mode choking, feed line, supports, transformer loss, "
            "preamp/noise figure, local ground/obstacle coupling, and measured null "
            "depth are not modeled. WA1ION field nulls depend on height, feed line, "
            "and termination."
        ),
        reference_type=ReferenceType.PUBLISHED_MODEL,
    ),
    "eggbeater": EvidenceEntry(
        template="eggbeater",
        level=EvidenceLevel.REFERENCE,
        source=(
            "M2 Antenna Systems EB-432/RK70CM (Rev. 02, 2015) and EB-144/RK2M "
            "(Rev. 4, 2018) assembly manuals: two #10 Copperweld full-wave loops, "
            "29-1/8 in loop cut length (70 cm), 28 in overall width (2 m), "
            "RK-70CM 8 x 9 in and RK-2M 8 x 20 in radial reflectors at 1/8-wave "
            "spacing; Antenna Test Lab Example 10 (17 July 2018) independent "
            "anechoic 3D vector-gain measurement of EB-432/RK70CM, 400-470 MHz at "
            "1 MHz and 10 degree steps; L. B. Cebik, W4RNL, 'Some Notes on "
            "Turnstile Antenna Properties', QEX March 2002, and 'The Turnstile', "
            "AntenneX January 2000: 50.5 MHz crossed-dipole model, 70 ohm "
            "quarter-wave phase line, 1 lambda height table"
        ),
        tolerance=(
            "70 cm ATL measured trend ±1 dB gain and ±2 dB skyward axial ratio "
            "only when the documented loop/reflector/ideal-feed condition is "
            "matched; ±2% on published/derived loop circumference and diameter "
            "and ±5% on spacing/reflector envelope; exact printed preset "
            "dimensions and exact Cebik 50.5 MHz model geometry; Cebik model "
            "±0.5 dB gain/ripple and ±5% feedpoint resistance; Cebik height-table "
            "±1 dB and ±5 degrees; no absolute gain, AR, harness-loss, or "
            "satellite-link accuracy claim (C)"
        ),
        limitation=(
            "The M2 balun/phasing harness schematic, phase/amplitude balance, "
            "loss, hub plate, and radial azimuth are unpublished and are modeled "
            "as an ideal 90-degree feed; the EB-144 parts list omits loop cut "
            "length, so 2 m loop circumference is derived from the 28 in width "
            "and flagged. The independent 70 cm ATL measurement (skyward 1-2 dBi, "
            "axial ratio 4-6 dB, peak 3-5 dBi) is lower than the manufacturer "
            "5.5 dBic/5.62 dBi annotations and includes the commercial harness/"
            "reflector. Turnstile references are a published model (horizontal "
            "omni, no independent AR measurement); its 2 m/70 cm dimensions are "
            "heuristic, not a published cut table. No commercial clone, satellite "
            "link guarantee, or unverified absolute gain/AR claim is made."
        ),
        reference_type=ReferenceType.MEASUREMENT,
    ),
    "trapped_vertical": EvidenceEntry(
        template="trapped_vertical",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "L. I3RKE/AC2OG, 'Antenna verticale bi-banda (20/40m) trappolata', "
            "ARI Vittorio Veneto (2020): 5.1 + 2.0 m sections, 10.3 µH / 12 pF "
            "trap, 2 x 5.1 m + 2 x 10.4 m elevated radials; I. RK3ZK, Antentop "
            "#006 (2004), Figure 5 / 4B-W3DZZ after K2GU/ARRL Handbook 1970: "
            "5.1 + 3.2 m sections, 5.1 µH / 25 pF trap, 4 x 10.5 m 45° "
            "counterpoises and MMANA R/X tables"
        ),
        tolerance=(
            "±5% on published section/radial dimensions and trap resonant "
            "frequency; printed preset L/C values exact; ±10% R/X only when the "
            "documented solver condition matches; ±2 dB absolute gain is a "
            "report-only sanity band (C)"
        ),
        limitation=(
            "Parallel LC traps are ideal with no core/dielectric loss or Q; "
            "commercial base matching networks, 75 Ω matching lines, chokes, "
            "masts, and brand geometry are not modeled. Ground/radials strongly "
            "affect R/X/SWR and pattern; source base height, ground constants, "
            "and radii are partly unstated. 4B-W3DZZ 15/10 m is poorly matched "
            "and ATU-dependent in the source; WA1LNQ and commercial manual "
            "figures are context only. No absolute gain, pattern, trap-loss, or "
            "commercial-clone accuracy claim is made (C)."
        ),
        reference_type=ReferenceType.PUBLISHED_MODEL,
    ),
    "discone": EvidenceEntry(
        template="discone",
        level=EvidenceLevel.EXPERIMENTAL,
        source=(
            "Quarter-wave-slant radial-wire cone with a 0.7x top disc and a small "
            "feed gap; no independent numerical reference for the generated "
            "discone"
        ),
        tolerance="Not applicable (structural)",
        limitation=(
            "The cone and disc are radial wire approximations, not solid "
            "surfaces. The coax, mast, and feed transition are not modeled. "
            "Impedance, bandwidth, and radiation pattern are not independently "
            "validated; the shape is a starting point for simulation."
        ),
    ),
    "trap_yagi": EvidenceEntry(
        template="trap_yagi",
        level=EvidenceLevel.EXPERIMENTAL,
        source=(
            "Two-band Yagi with one ideal parallel LC trap pair per element; no "
            "independent numerical reference for the generated trapped array"
        ),
        tolerance="Not applicable (structural)",
        limitation=(
            "The traps are ideal parallel LC loads with no core or dielectric "
            "loss. Boom mounting, trap hardware, feed line, and matching network "
            "are not modeled. Gain, front-to-back ratio, and impedance on either "
            "band are not independently validated."
        ),
    ),
    "hexbeam": EvidenceEntry(
        template="hexbeam",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "Steve Hunt, G3TXQ, 'A Broadband Hexbeam', antenneX no. 128, "
            "December 2007: 20 m reference at 14.184 MHz with a 218 in driver "
            "half, 412 in reflector total, 24 in tip gap, and 130 in turning radius; "
            "optional 6 m row from the K4KIO G3TXQ guide: 58.5/112.5/6.5 in, "
            "4 in below 10 m, 53.0 MHz"
        ),
        tolerance=(
            "1% on the published driver/reflector half-lengths, tip gap, and turning radius"
        ),
        limitation=(
            "The model reconstructs the M-shaped driver and rear U-shaped reflector "
            "on the six-spreader frame; every wire point stays inside the turning "
            "radius, and the tip spacer matches the published gap. Custom band rows "
            "are user-supplied and are not covered by the published reference. It "
            "does not reproduce the exact commercial frame, spreader sag, feed "
            "harness, balun, or inter-band coupling. Gain, front-to-back ratio, and "
            "impedance are not independently validated. The optional 6 m row is a "
            "published starting dimension; its interaction with the crowded 10 m "
            "stack is not validated."
        ),
    ),
    "doublet": EvidenceEntry(
        template="doublet",
        level=EvidenceLevel.PUBLISHED,
        source=(
            "VU3DXR, '94-Foot Multi Band Doublet Antenna': 94 ft total, 41 ft "
            "of 450 Ω ladder line, 1:1 current balun, and a tuner"
        ),
        tolerance="5% on the radiator and feed-line lengths; 450 Ω line",
        limitation=(
            "The tuner and balun are not modeled; feed-line length, impedance, "
            "and installation dominate the match. The editor default is a "
            "half-wave dipole, so the 94 ft design is a starting point."
        ),
    ),
    "custom": EvidenceEntry(
        template="custom",
        level=EvidenceLevel.EXPERIMENTAL,
        source="User-defined wire geometry",
        tolerance="Not applicable",
        limitation="No accuracy claim; imports and diagnostics only.",
    ),
}


def evidence_for(template: str) -> EvidenceEntry:
    return EVIDENCE[template]


def render_markdown_table() -> str:
    lines = [
        "| Template | Level | Reference type | Source | Tolerance | Limitation |",
        "|---|---|---|---|---|---|",
    ]
    for entry in EVIDENCE.values():
        lines.append(
            f"| `{entry.template}` | {entry.level.value} | {entry.reference_type.value} "
            f"| {entry.source} | {entry.tolerance} | {entry.limitation} |"
        )
    return "\n".join(lines)
