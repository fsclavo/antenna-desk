# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Translation table: Antenna-family geometry, presets, and form translations."""

from __future__ import annotations

from ..language import Language

TRANSLATIONS: dict[str, dict[Language, str]] = {
    "g5rv.title": {
        Language.ENGLISH: "G5RV Generator",
        Language.SPANISH: "Generador G5RV",
    },
    "g5rv.feed_height": {
        Language.ENGLISH: "Feed height",
        Language.SPANISH: "Altura de alimentación",
    },
    "g5rv.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "g5rv.line_option": {
        Language.ENGLISH: "Matching line",
        Language.SPANISH: "Línea de adaptación",
    },
    "g5rv.line_option.0": {
        Language.ENGLISH: "300 Ω / 8.84 m (29 ft)",
        Language.SPANISH: "300 Ω / 8.84 m (29 pies)",
    },
    "g5rv.line_option.1": {
        Language.ENGLISH: "450 Ω / 10.36 m (34 ft)",
        Language.SPANISH: "450 Ω / 10.36 m (34 pies)",
    },
    "g5rv.line_impedance": {
        Language.ENGLISH: "Matching-line impedance",
        Language.SPANISH: "Impedancia de la línea de adaptación",
    },
    "g5rv.line_length": {
        Language.ENGLISH: "Matching-line length",
        Language.SPANISH: "Longitud de la línea de adaptación",
    },
    "g5rv.velocity_factor": {
        Language.ENGLISH: "Line velocity factor",
        Language.SPANISH: "Factor de velocidad de la línea",
    },
    "g5rv.geometry": {
        Language.ENGLISH: (
            "Dipole {dipole} {unit} · matching line {line_impedance} Ω / {line_length} {unit}"
        ),
        Language.SPANISH: (
            "Dipolo {dipole} {unit} · línea de adaptación {line_impedance} Ω / {line_length} {unit}"
        ),
    },
    "g5rv.hint": {
        Language.ENGLISH: (
            "Published G5RV dimensions: 102 ft dipole with a 29 ft 300 Ω or "
            "34 ft 450 Ω matching section. The line is modeled as lossless. "
            "Set the line velocity factor for your hardware; the default "
            "treats the published length as the electrical length. The custom "
            "panel starts with a 41-point 3.5-30 MHz sweep and automatic "
            "pattern resolution. Add the transmitter coax as a Feed Line."
        ),
        Language.SPANISH: (
            "Dimensiones publicadas del G5RV: dipolo de 102 pies con sección "
            "de adaptación de 29 pies y 300 Ω o 34 pies y 450 Ω. La línea se "
            "modela sin pérdidas. Ajustá el factor de velocidad de tu línea; "
            "el valor por defecto trata la longitud publicada como longitud "
            "eléctrica. Agregá el coaxil del transmisor como Feed Line."
        ),
    },
    "g5rv.evidence": {
        Language.ENGLISH: (
            "Reference-backed dimensions from Carr, Practical Antenna Handbook "
            "(via the Wikipedia G5RV article); the transmission-line model is "
            "lossless and simplified."
        ),
        Language.SPANISH: (
            "Dimensiones con referencia de Carr, Practical Antenna Handbook "
            "(vía el artículo de Wikipedia sobre G5RV); el modelo de línea de "
            "transmisión es sin pérdidas y simplificado."
        ),
    },
    "zs6bkw.title": {
        Language.ENGLISH: "ZS6BKW Generator",
        Language.SPANISH: "Generador ZS6BKW",
    },
    "zs6bkw.wire_length": {
        Language.ENGLISH: "Wire length",
        Language.SPANISH: "Longitud del hilo",
    },
    "zs6bkw.line_length": {
        Language.ENGLISH: "Matching line length",
        Language.SPANISH: "Longitud de la línea de adaptación",
    },
    "zs6bkw.variant_label": {
        Language.ENGLISH: "Preset",
        Language.SPANISH: "Preset",
    },
    "zs6bkw.variant.0": {
        Language.ENGLISH: "28.4 m wire · 400 Ω / 13.6 m line (Cebik/W4RNL)",
        Language.SPANISH: "Hilo de 28.4 m · línea de 400 Ω / 13.6 m (Cebik/W4RNL)",
    },
    "zs6bkw.variant.1": {
        Language.ENGLISH: "27.5 m wire · 450 Ω / 12.2 m line (commercial)",
        Language.SPANISH: "Hilo de 27.5 m · línea de 450 Ω / 12.2 m (comercial)",
    },
    "zs6bkw.geometry": {
        Language.ENGLISH: (
            "Wire {dipole} {unit} · matching line {line_impedance} Ω / {line_length} {unit}"
        ),
        Language.SPANISH: (
            "Hilo {dipole} {unit} · línea de adaptación {line_impedance} Ω / {line_length} {unit}"
        ),
    },
    "zs6bkw.hint": {
        Language.ENGLISH: (
            "Reference-backed ZS6BKW dimensions. The 400 Ω / 13.6 m variant "
            "follows Cebik/W4RNL; the 450 Ω / 12.2 m variant records the common "
            "commercial implementation. The matching section is lossless. "
            "Set the line velocity factor for your hardware; the default "
            "treats the published length as the electrical length. Add the "
            "transmitter coax as a Feed Line."
        ),
        Language.SPANISH: (
            "Dimensiones del ZS6BKW con referencia. La variante de 400 Ω / "
            "13.6 m sigue a Cebik/W4RNL; la de 450 Ω / 12.2 m registra la "
            "implementación comercial habitual. La sección de adaptación es "
            "sin pérdidas. Ajustá el factor de velocidad de tu línea; el valor "
            "por defecto trata la longitud publicada como longitud eléctrica. "
            "Agregá el coaxil del transmisor como Feed Line."
        ),
    },
    "zs6bkw.evidence": {
        Language.ENGLISH: (
            "Dimensions from L. B. Cebik, W4RNL, “The G5RV Antenna System "
            "Re-Visited, Part 3: The Almost-No-ATU ZS6BKW”, and the 450 Ω "
            "commercial variant reported by PA0FRI. The transmission-line "
            "model is lossless and simplified."
        ),
        Language.SPANISH: (
            "Dimensiones de L. B. Cebik, W4RNL, “The G5RV Antenna System "
            "Re-Visited, Part 3: The Almost-No-ATU ZS6BKW”, y de la variante "
            "comercial de 450 Ω reportada por PA0FRI. El modelo de línea de "
            "transmisión es sin pérdidas y simplificado."
        ),
    },
    "zepp.title": {
        Language.ENGLISH: "Zepp Generator",
        Language.SPANISH: "Generador Zepp",
    },
    "zepp.radiator_length": {
        Language.ENGLISH: "Radiator length",
        Language.SPANISH: "Longitud del radiador",
    },
    "zepp.matching_length": {
        Language.ENGLISH: "Matching section length",
        Language.SPANISH: "Longitud de la sección de adaptación",
    },
    "zepp.spacing": {
        Language.ENGLISH: "Conductor spacing",
        Language.SPANISH: "Separación entre conductores",
    },
    "zepp.impedance": {
        Language.ENGLISH: "Estimated impedance",
        Language.SPANISH: "Impedancia estimada",
    },
    "zepp.base_height": {
        Language.ENGLISH: "Feed/base height",
        Language.SPANISH: "Altura de alimentación/base",
    },
    "zepp.starting_dimensions": {
        Language.ENGLISH: "Set starting dimensions from frequency",
        Language.SPANISH: "Establecer dimensiones iniciales desde la frecuencia",
    },
    "zepp.geometry": {
        Language.ENGLISH: (
            "Radiator {radiator} {unit} · matching section {matching} {unit} · "
            "spacing {spacing} {unit} · ≈{impedance} Ω · base {base_height} {unit} · "
            "top {top_height} {unit}"
        ),
        Language.SPANISH: (
            "Radiador {radiator} {unit} · sección de adaptación {matching} {unit} · "
            "separación {spacing} {unit} · ≈{impedance} Ω · base {base_height} {unit} · "
            "altura superior {top_height} {unit}"
        ),
    },
    "zepp.hint": {
        Language.ENGLISH: (
            "The matching section is drawn as two real conductors: one connects "
            "to the radiator, the other is open at the antenna end, and both meet "
            "at the base feed connector. A 1:1 common-mode choke at the "
            "transmitter end is required but is not modeled. The coax, "
            "common-mode current, and installation effects are not modeled; tune "
            "the radiator and stub for your height, ground, and hardware."
        ),
        Language.SPANISH: (
            "La sección de adaptación se dibuja como dos conductores reales: uno "
            "se conecta al radiador, el otro queda abierto en el extremo de la "
            "antena y ambos se unen en el conector de alimentación de la base. Se "
            "requiere un choque de modo común 1:1 en el extremo del transmisor, "
            "pero no se modela. No se modelan el coaxil, la corriente de modo "
            "común ni los efectos de la instalación; ajustá el radiador y el stub "
            "para tu altura, terreno y hardware."
        ),
    },
    "zepp.evidence": {
        Language.ENGLISH: (
            "Classic 3/4-wave end-fed Zepp topology: a half-wave radiator with a "
            "quarter-wave parallel-wire stub. The second stub conductor is real "
            "geometry; the 1:1 choke and coaxial feed are not modeled, so the "
            "match and common-mode current are not independently validated."
        ),
        Language.SPANISH: (
            "Topología clásica Zepp alimentada en el extremo de 3/4 de onda: "
            "radiador de media onda con stub de cuarto de onda de dos "
            "conductores. El segundo conductor del stub es geometría real; el "
            "choque 1:1 y la alimentación coaxil no se modelan, por lo que la "
            "adaptación y la corriente de modo común no están validadas de forma "
            "independiente."
        ),
    },
    "doublet.title": {
        Language.ENGLISH: "Doublet Generator",
        Language.SPANISH: "Generador de doublet",
    },
    "doublet.hint": {
        Language.ENGLISH: (
            "A center-fed dipole intended for open-wire feed line and a tuner. "
            "The feed line is project-level; adjust it later in Design → Feed "
            "Line. The dimensions and 450 Ω line are application starting points."
        ),
        Language.SPANISH: (
            "Un dipolo alimentado en el centro pensado para línea abierta y "
            "sintonizador. La línea es del proyecto; ajustala después en "
            "Diseño → Línea de alimentación. Las dimensiones y la línea de "
            "450 Ω son puntos de partida."
        ),
    },
    "doublet.geometry": {
        Language.ENGLISH: (
            "Length {length} {unit} · feed line {line} Ω · adjust the line in Design → Feed Line"
        ),
        Language.SPANISH: (
            "Longitud {length} {unit} · línea de {line} Ω · ajustá la línea en "
            "Diseño → Línea de alimentación"
        ),
    },
    "doublet.evidence": {
        Language.ENGLISH: (
            "Experimental preset: the dipole geometry is standard, but the "
            "open-wire line and tuner are not modeled as a matching network."
        ),
        Language.SPANISH: (
            "Preset experimental: la geometría del dipolo es estándar, pero la "
            "línea abierta y el sintonizador no se modelan como red de adaptación."
        ),
    },
    "yagi.title": {
        Language.ENGLISH: "Yagi Generator",
        Language.SPANISH: "Generador de Yagi",
    },
    "inverted_l.title": {
        Language.ENGLISH: "Inverted-L Generator",
        Language.SPANISH: "Generador de L invertida",
    },
    "inverted_l.vertical_height": {
        Language.ENGLISH: "Vertical length",
        Language.SPANISH: "Largo vertical",
    },
    "inverted_l.horizontal_length": {
        Language.ENGLISH: "Horizontal length",
        Language.SPANISH: "Longitud horizontal",
    },
    "inverted_l.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "inverted_l.geometry": {
        Language.ENGLISH: "Total wire {total} {unit} · top {top} {unit}",
        Language.SPANISH: "Hilo total {total} {unit} · parte superior {top} {unit}",
    },
    "inverted_l.hint": {
        Language.ENGLISH: (
            "The vertical section is fed at the base and continues into a "
            "horizontal top wire. Define the azimuth as the direction of the "
            "horizontal run; base height keeps the feed and corner above ground."
        ),
        Language.SPANISH: (
            "La sección vertical se alimenta en la base y continúa en un tramo "
            "horizontal superior. El azimut define la dirección del tramo "
            "horizontal; la altura de base mantiene la alimentación y la esquina "
            "sobre el suelo."
        ),
    },
    "inverted_l.evidence": {
        Language.ENGLISH: (
            "Experimental generator: the bent-wire geometry is tested, but "
            "there is no independent numerical reference for this configuration."
        ),
        Language.SPANISH: (
            "Generador experimental: se prueba la geometría de hilo doblado, "
            "pero no hay una referencia numérica independiente para esta "
            "configuración."
        ),
    },
    "magnetic_loop.title": {
        Language.ENGLISH: "Magnetic-Loop Generator",
        Language.SPANISH: "Generador de lazo magnético",
    },
    "magnetic_loop.diameter": {
        Language.ENGLISH: "Loop diameter",
        Language.SPANISH: "Diámetro del lazo",
    },
    "magnetic_loop.diameter_note": {
        Language.ENGLISH: (
            "circumscribed loop diameter {diameter}; the polygon is not drawn as a circle"
        ),
        Language.SPANISH: (
            "diámetro circunscripto del lazo {diameter}; el polígono no se dibuja como círculo"
        ),
    },
    "magnetic_loop.height": {
        Language.ENGLISH: "Bottom height",
        Language.SPANISH: "Altura inferior",
    },
    "magnetic_loop.sides": {
        Language.ENGLISH: "Polygon sides",
        Language.SPANISH: "Lados del polígono",
    },
    "magnetic_loop.gap": {
        Language.ENGLISH: "Tuning gap",
        Language.SPANISH: "Gap de sintonía",
    },
    "magnetic_loop.capacitance": {
        Language.ENGLISH: "Tuning capacitance",
        Language.SPANISH: "Capacidad de sintonía",
    },
    "magnetic_loop.esr": {
        Language.ENGLISH: "Capacitor ESR",
        Language.SPANISH: "ESR del capacitor",
    },
    "magnetic_loop.geometry": {
        Language.ENGLISH: (
            "Diameter {diameter} {unit} · path {circumference} {unit} · "
            "top {top} {unit} · gap {gap} {unit} · {capacitance} pF"
        ),
        Language.SPANISH: (
            "Diámetro {diameter} {unit} · recorrido {circumference} {unit} · "
            "superior {top} {unit} · gap {gap} {unit} · {capacitance} pF"
        ),
    },
    "magnetic_loop.model_hint": {
        Language.ENGLISH: (
            "The capacitor is an ideal series RLC element with the entered ESR. "
            "Conductor loss comes from the material and radius; a coupling loop "
            "and capacitor voltage are not modeled."
        ),
        Language.SPANISH: (
            "El capacitor es un elemento RLC serie ideal con la ESR ingresada. "
            "La pérdida del conductor surge del material y el radio; no se "
            "modelan el lazo de acoplamiento ni la tensión del capacitor."
        ),
    },
    "magnetic_loop.hint": {
        Language.ENGLISH: (
            "The loop is a vertical regular polygon with a gap centred on the "
            "top side. The feed is at the midpoint of the bottom side. Tune the "
            "capacitance with a fine SWR sweep or a measurement."
        ),
        Language.SPANISH: (
            "El lazo es un polígono regular vertical con un gap centrado en el "
            "lado superior. La alimentación está en el punto medio del lado "
            "inferior. Sintonizá la capacidad con un barrido fino de ROE o una "
            "medición."
        ),
    },
    "magnetic_loop.evidence": {
        Language.ENGLISH: (
            "Experimental model: geometry, gap, and series capacitor are tested, "
            "but there is no independent numerical reference for the generated "
            "design. Efficiency and bandwidth depend on conductor loss, capacitor "
            "ESR, and the matching network."
        ),
        Language.SPANISH: (
            "Modelo experimental: se prueban la geometría, el gap y el capacitor "
            "serie, pero no hay una referencia numérica independiente para el "
            "diseño generado. La eficiencia y el ancho de banda dependen de la "
            "pérdida del conductor, la ESR del capacitor y la red de adaptación."
        ),
    },
    "inverted_v.title": {
        Language.ENGLISH: "Inverted-V Generator",
        Language.SPANISH: "Generador de V invertida",
    },
    "scv.title": {
        Language.ENGLISH: "Half-Square / Bobtail-Curtain Generator",
        Language.SPANISH: "Generador de medio cuadrado / cortina bobtail",
    },
    "scv.kind": {
        Language.ENGLISH: "Array type",
        Language.SPANISH: "Tipo de conjunto",
    },
    "scv.kind.half_square": {
        Language.ENGLISH: "Half square",
        Language.SPANISH: "Medio cuadrado",
    },
    "scv.kind.bobtail_curtain": {
        Language.ENGLISH: "Bobtail curtain",
        Language.SPANISH: "Cortina bobtail",
    },
    "scv.horizontal_length": {
        Language.ENGLISH: "Overall horizontal length",
        Language.SPANISH: "Longitud horizontal total",
    },
    "scv.vertical_height": {
        Language.ENGLISH: "Vertical length",
        Language.SPANISH: "Largo vertical",
    },
    "scv.vertical_elements": {
        Language.ENGLISH: "Vertical elements",
        Language.SPANISH: "Elementos verticales",
    },
    "scv.feed_top": {
        Language.ENGLISH: "feed at top junction",
        Language.SPANISH: "alimentación en la unión superior",
    },
    "scv.feed_offset": {
        Language.ENGLISH: "Feed offset below top junction",
        Language.SPANISH: "Offset de alimentación bajo la unión superior",
    },
    "scv.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "scv.geometry": {
        Language.ENGLISH: "{type} · horizontal {horizontal} {unit} · vertical {vertical} {unit}",
        Language.SPANISH: ("{type} · horizontal {horizontal} {unit} · vertical {vertical} {unit}"),
    },
    "scv.load_reference": {
        Language.ENGLISH: "Load Cebik reference scaled to current frequency",
        Language.SPANISH: "Cargar referencia Cebik escalada a la frecuencia actual",
    },
    "scv.load_reference_hint": {
        Language.ENGLISH: (
            "Scale the published 62.4 x 39 ft or 125 x 38 ft dimensions from "
            "7.15 MHz to the current frequency."
        ),
        Language.SPANISH: (
            "Escala las dimensiones publicadas de 62,4 x 39 ft o 125 x 38 ft "
            "desde 7,15 MHz a la frecuencia actual."
        ),
    },
    "scv.hint": {
        Language.ENGLISH: (
            "Both arrays are monoband, broadside, vertically polarized wire "
            "antennas. The half square uses two quarter-wave verticals and a "
            "half-wave top; the bobtail curtain adds a third vertical and a "
            "second top section. Feed at the top junction of an outer vertical "
            "(half square) or the center vertical (bobtail), not at a bottom "
            "voltage point. Moving the feed down the fed vertical is a matching "
            "adjustment. The published Cebik dimensions are a free-space starting "
            "point; ground, support height, and the feed line remain "
            "installation-specific."
        ),
        Language.SPANISH: (
            "Ambos conjuntos son antenas de hilo monobanda, bidireccionales y con "
            "polarización vertical. El medio cuadrado usa dos verticales de cuarto "
            "de onda y un hilo superior de media onda; la cortina bobtail agrega "
            "una tercera vertical y un segundo tramo superior. Alimentá en la unión "
            "superior de una vertical externa (medio cuadrado) o de la vertical "
            "central (bobtail), no en un punto de tensión inferior. Mover la "
            "alimentación hacia abajo de la vertical alimentada es un ajuste de "
            "adaptación. Las dimensiones publicadas de Cebik son un punto de "
            "partida en espacio libre; el suelo, la altura de soporte y la línea "
            "de alimentación dependen de la instalación."
        ),
    },
    "scv.evidence": {
        Language.ENGLISH: (
            "Published Cebik 7.15 MHz free-space starting geometry: half square "
            "62.4 ft by 39 ft, about 4.6 dBi and 65 ohm; bobtail curtain 125 ft by "
            "38 ft, about 6.3 dBi and 40 ohm at the center-wire/top junction. "
            "Dimensions scaled to another frequency are a heuristic starting "
            "point, not an independent reference. AntennaDesk does not "
            "independently validate the pattern, feedpoint impedance, ground, or "
            "matching."
        ),
        Language.SPANISH: (
            "Geometría inicial publicada por Cebik para 7,15 MHz en espacio libre: "
            "medio cuadrado de 62,4 ft por 39 ft, unos 4,6 dBi y 65 ohm; cortina "
            "bobtail de 125 ft por 38 ft, unos 6,3 dBi y 40 ohm en la unión de la "
            "vertical central con el hilo superior. Las dimensiones escaladas a "
            "otra frecuencia son un punto de partida heurístico, no una referencia "
            "independiente. AntennaDesk no valida independientemente el patrón, la "
            "impedancia de alimentación, el suelo ni la adaptación."
        ),
    },
    "biquad.title": {
        Language.ENGLISH: "Biquad Generator",
        Language.SPANISH: "Generador biquad",
    },
    "biquad.kind": {
        Language.ENGLISH: "Biquad type",
        Language.SPANISH: "Tipo de biquad",
    },
    "biquad.kind.single": {
        Language.ENGLISH: "Biquad (two loops)",
        Language.SPANISH: "Biquad (dos lazos)",
    },
    "biquad.kind.double": {
        Language.ENGLISH: "Double biquad (four loops)",
        Language.SPANISH: "Biquad doble (cuatro lazos)",
    },
    "biquad.loop_side": {
        Language.ENGLISH: "Loop side",
        Language.SPANISH: "Lado del lazo",
    },
    "biquad.loops": {
        Language.ENGLISH: "Loops",
        Language.SPANISH: "Lazos",
    },
    "biquad.height": {
        Language.ENGLISH: "Stack height",
        Language.SPANISH: "Altura de la pila",
    },
    "biquad.reflector_enabled": {
        Language.ENGLISH: "Wire reflector",
        Language.SPANISH: "Reflector de hilo",
    },
    "biquad.reflector_spacing": {
        Language.ENGLISH: "Reflector spacing",
        Language.SPANISH: "Separación del reflector",
    },
    "biquad.transformer_ratio": {
        Language.ENGLISH: "Transformer ratio",
        Language.SPANISH: "Relación del transformador",
    },
    "biquad.transformer_hint": {
        Language.ENGLISH: (
            "Ideal feed transformer. 4.0 is a practical starting point for the "
            "double biquad; set 1.0 to see the raw antenna impedance."
        ),
        Language.SPANISH: (
            "Transformador de alimentación ideal. 4.0 es un punto de partida "
            "práctico para el biquad doble; poné 1.0 para ver la impedancia cruda "
            "de la antena."
        ),
    },
    "biquad.reflector": {
        Language.ENGLISH: "Reflector",
        Language.SPANISH: "Reflector",
    },
    "biquad.reflector_off": {
        Language.ENGLISH: "off",
        Language.SPANISH: "desactivado",
    },
    "biquad.reflector_spacing_note": {
        Language.ENGLISH: "Reflector wire {spacing} behind the driven plane.",
        Language.SPANISH: "Hilo reflector {spacing} detrás del plano activo.",
    },
    "biquad.geometry": {
        Language.ENGLISH: (
            "{loops} loops · side {side} {unit} · stack {height} {unit} · "
            "base {base} {unit} · reflector {reflector}"
        ),
        Language.SPANISH: (
            "{loops} lazos · lado {side} {unit} · pila {height} {unit} · "
            "base {base} {unit} · reflector {reflector}"
        ),
    },
    "biquad.load_starting": {
        Language.ENGLISH: "Load quarter-wave starting dimensions",
        Language.SPANISH: "Cargar dimensiones iniciales de cuarto de onda",
    },
    "biquad.load_starting_hint": {
        Language.ENGLISH: "Set the loop side to a quarter wave and the reflector to half that side.",
        Language.SPANISH: "Ajusta el lado del lazo a un cuarto de onda y el reflector a la mitad de ese lado.",
    },
    "biquad.hint": {
        Language.ENGLISH: (
            "A biquad is a vertical stack of square loops with a wire reflector. "
            "The single variant has two loops; the double variant has four. The "
            "loops share their horizontal rails and the feed sits at the midpoint "
            "of the central rail. The quarter-wave side and eighth-wave reflector "
            "spacing are starting heuristics; gain, impedance, and the reflector "
            "model are not independently validated. The feed transformer is ideal."
        ),
        Language.SPANISH: (
            "Un biquad es una pila vertical de lazos cuadrados con un reflector de "
            "hilo. La variante simple tiene dos lazos; la doble tiene cuatro. Los "
            "lazos comparten sus travesaños horizontales y la alimentación está en "
            "el punto medio del travesaño central. El lado de cuarto de onda y la "
            "separación de octavo de onda son heurísticas iniciales; la ganancia, "
            "la impedancia y el modelo del reflector no están validados "
            "independientemente. El transformador de alimentación es ideal."
        ),
    },
    "biquad.evidence": {
        Language.ENGLISH: (
            "Starting geometry only. The model is a wire approximation of a "
            "biquad; it does not claim a published gain, feedpoint impedance, or "
            "bandwidth. The feed transformer is ideal; balun loss, common-mode "
            "current, and balance are not modeled. Measure or simulate the "
            "installed antenna before relying on the result."
        ),
        Language.SPANISH: (
            "Solo geometría inicial. El modelo es una aproximación de hilo de un "
            "biquad; no afirma una ganancia, impedancia de alimentación ni ancho de "
            "banda publicados. El transformador de alimentación es ideal; no se "
            "modelan las pérdidas del balun, la corriente de modo común ni el "
            "balance. Medí o simulá la antena instalada antes de confiar en el "
            "resultado."
        ),
    },
    "beverage.title": {
        Language.ENGLISH: "Beverage Generator",
        Language.SPANISH: "Generador Beverage",
    },
    "beverage.termination_enabled": {
        Language.ENGLISH: "Resistive termination to ground",
        Language.SPANISH: "Terminación resistiva a tierra",
    },
    "beverage.termination_resistance": {
        Language.ENGLISH: "Termination resistance",
        Language.SPANISH: "Resistencia de terminación",
    },
    "beverage.transformer_ratio": {
        Language.ENGLISH: "Feed transformer",
        Language.SPANISH: "Transformador de alimentación",
    },
    "beverage.transformer_hint": {
        Language.ENGLISH: (
            "Ideal feed transformer. A Beverage is a few hundred ohms at the feedpoint; "
            "9:1 is a practical starting point for a 50 ohm system. Set 1.0 to see the "
            "raw antenna impedance."
        ),
        Language.SPANISH: (
            "Transformador de alimentación ideal. Una Beverage presenta unos cientos de "
            "ohm en el punto de alimentación; 9:1 es un punto de partida práctico para un "
            "sistema de 50 ohm. Poné 1.0 para ver la impedancia cruda de la antena."
        ),
    },
    "beverage.transformer": {
        Language.ENGLISH: "Feed transformer",
        Language.SPANISH: "Transformador de alimentación",
    },
    "beverage.transformer_note": {
        Language.ENGLISH: "Ideal feed transformer: {ratio}.",
        Language.SPANISH: "Transformador de alimentación ideal: {ratio}.",
    },
    "beverage.termination": {
        Language.ENGLISH: "Termination",
        Language.SPANISH: "Terminación",
    },
    "beverage.termination_note": {
        Language.ENGLISH: "Resistive termination to ground: {resistance}.",
        Language.SPANISH: "Terminación resistiva a tierra: {resistance}.",
    },
    "beverage.termination_off": {
        Language.ENGLISH: "off",
        Language.SPANISH: "desactivada",
    },
    "beverage.geometry": {
        Language.ENGLISH: (
            "length {length} {unit} · height {height} {unit} · "
            "termination {termination} · transformer {transformer}"
        ),
        Language.SPANISH: (
            "longitud {length} {unit} · altura {height} {unit} · "
            "terminación {termination} · transformador {transformer}"
        ),
    },
    "beverage.load_starting": {
        Language.ENGLISH: "Load one-wavelength starting length",
        Language.SPANISH: "Cargar longitud inicial de una onda",
    },
    "beverage.load_starting_hint": {
        Language.ENGLISH: "Set the wire length to one wavelength at the current frequency.",
        Language.SPANISH: "Ajusta la longitud del hilo a una onda en la frecuencia actual.",
    },
    "beverage.hint": {
        Language.ENGLISH: (
            "A Beverage is a long horizontal receiving wire with a short vertical "
            "feed stub at the near end and a resistor to ground at the far end. "
            "The simulation applies an ideal feed transformer; a 9:1 ratio is a "
            "practical starting point for a 50 ohm system. The one-wavelength "
            "length, 500 ohm termination, and transformer ratio are starting "
            "assumptions, not validated low-band receiving performance."
        ),
        Language.SPANISH: (
            "Una Beverage es un hilo receptor horizontal largo con un tramo "
            "vertical corto de alimentación en el extremo cercano y una resistencia "
            "a tierra en el extremo lejano. La simulación aplica un transformador "
            "de alimentación ideal; 9:1 es un punto de partida práctico para un "
            "sistema de 50 ohm. La longitud de una onda, la terminación de 500 ohm "
            "y la relación del transformador son supuestos iniciales, no un "
            "rendimiento de recepción validado en bandas bajas."
        ),
    },
    "beverage.evidence": {
        Language.ENGLISH: (
            "Experimental receiving model. The feed and termination are short "
            "vertical stubs to ground, not a complete ground system. The feed "
            "transformer is ideal and its loss is not modeled. Gain is low and is "
            "not independently validated; use the model for relative pattern and "
            "termination studies, then verify with a measurement."
        ),
        Language.SPANISH: (
            "Modelo de recepción experimental. La alimentación y la terminación son "
            "tramos verticales cortos a tierra, no un sistema de tierra completo. "
            "El transformador de alimentación es ideal y su pérdida no está "
            "modelada. La ganancia es baja y no está validada independientemente; "
            "usá el modelo para estudios relativos de patrón y terminación, y "
            "verificá con una medición."
        ),
    },
    "loaded_dipole.title": {
        Language.ENGLISH: "Loaded / Linked Dipole Generator",
        Language.SPANISH: "Generador de dipolo cargado / enlazado",
    },
    "loaded_dipole.link_open": {
        Language.ENGLISH: "Links open (center section only)",
        Language.SPANISH: "Enlaces abiertos (solo sección central)",
    },
    "loaded_dipole.link_offset": {
        Language.ENGLISH: "Link / coil offset from feed",
        Language.SPANISH: "Offset de enlace / bobina desde la alimentación",
    },
    "loaded_dipole.active_length": {
        Language.ENGLISH: "Active length",
        Language.SPANISH: "Longitud activa",
    },
    "loaded_dipole.full_length": {
        Language.ENGLISH: "Full length",
        Language.SPANISH: "Longitud total",
    },
    "loaded_dipole.state": {
        Language.ENGLISH: "State",
        Language.SPANISH: "Estado",
    },
    "loaded_dipole.coil_enabled": {
        Language.ENGLISH: "Loading coils",
        Language.SPANISH: "Bobinas de carga",
    },
    "loaded_dipole.coil_inductance": {
        Language.ENGLISH: "Coil inductance",
        Language.SPANISH: "Inductancia de la bobina",
    },
    "loaded_dipole.coil_resistance": {
        Language.ENGLISH: "Coil series resistance",
        Language.SPANISH: "Resistencia serie de la bobina",
    },
    "loaded_dipole.state_loaded": {
        Language.ENGLISH: "{inductance:.3f} µH coils, Q {q}",
        Language.SPANISH: "bobinas de {inductance:.3f} µH, Q {q}",
    },
    "loaded_dipole.state_linked": {
        Language.ENGLISH: "links open",
        Language.SPANISH: "enlaces abiertos",
    },
    "loaded_dipole.state_plain": {
        Language.ENGLISH: "no loading coils",
        Language.SPANISH: "sin bobinas de carga",
    },
    "loaded_dipole.coil_note": {
        Language.ENGLISH: "Two {inductance:.3f} µH loading coils, {offset} from the feed.",
        Language.SPANISH: "Dos bobinas de carga de {inductance:.3f} µH, a {offset} de la alimentación.",
    },
    "loaded_dipole.geometry": {
        Language.ENGLISH: (
            "active {active} {unit} · full {total} {unit} · link offset {offset} {unit} · {state}"
        ),
        Language.SPANISH: (
            "activo {active} {unit} · total {total} {unit} · "
            "offset de enlace {offset} {unit} · {state}"
        ),
    },
    "loaded_dipole.hint": {
        Language.ENGLISH: (
            "The loaded state keeps the full wire and places a series coil at each "
            "link position. The linked state disconnects the outer sections and "
            "leaves only the center wire active. Coil Q is reported from the "
            "explicit series resistance; it is not a hidden correction."
        ),
        Language.SPANISH: (
            "El estado cargado conserva el hilo completo y coloca una bobina serie "
            "en cada posición de enlace. El estado enlazado desconecta las "
            "secciones externas y deja activo solo el hilo central. La Q de la "
            "bobina se informa a partir de la resistencia serie explícita; no es "
            "una corrección oculta."
        ),
    },
    "loaded_dipole.evidence": {
        Language.ENGLISH: (
            "Experimental portable model. The coil is an ideal series R-L load; "
            "core loss, self-capacitance, link contact resistance, and the "
            "installation are not independently validated. Tune with the solver "
            "or a measurement."
        ),
        Language.SPANISH: (
            "Modelo portátil experimental. La bobina es una carga R-L serie ideal; "
            "las pérdidas del núcleo, la capacidad parásita, la resistencia de "
            "contacto de los enlaces y la instalación no están validadas "
            "independientemente. Ajustá con el solver o una medición."
        ),
    },
    "phased_vertical.title": {
        Language.ENGLISH: "Phased Vertical Array Generator",
        Language.SPANISH: "Generador de arreglo vertical en fase",
    },
    "phased_vertical.element_count": {
        Language.ENGLISH: "Verticals",
        Language.SPANISH: "Verticales",
    },
    "phased_vertical.spacing": {
        Language.ENGLISH: "Element spacing",
        Language.SPANISH: "Separación entre elementos",
    },
    "phased_vertical.phase_step": {
        Language.ENGLISH: "Phase step per element",
        Language.SPANISH: "Escalón de fase por elemento",
    },
    "phased_vertical.amplitude_taper": {
        Language.ENGLISH: "Amplitude taper",
        Language.SPANISH: "Atenuación de amplitud",
    },
    "phased_vertical.height": {
        Language.ENGLISH: "Element length",
        Language.SPANISH: "Largo del elemento",
    },
    "phased_vertical.geometry": {
        Language.ENGLISH: (
            "{count} verticals · spacing {spacing} {unit} · length {height} {unit} · "
            "phase step {phase}° · taper {taper:.0f}% · {radials} radials each"
        ),
        Language.SPANISH: (
            "{count} verticales · separación {spacing} {unit} · largo {height} {unit} · "
            "escalón de fase {phase}° · atenuación {taper:.0f}% · {radials} radiales cada una"
        ),
    },
    "phased_vertical.radial_overlap_warning": {
        Language.ENGLISH: (
            "The radial screens overlap: twice the radial length exceeds the "
            "element spacing. Adjacent radials may cross or touch, which can "
            "produce unreliable NEC impedance or negative resistance. Shorten "
            "the radials, increase the spacing, or model the bonded screen "
            "explicitly."
        ),
        Language.SPANISH: (
            "Las pantallas de radiales se superponen: el doble del largo del "
            "radial supera la separación entre elementos. Los radiales vecinos "
            "pueden cruzarse o tocarse, lo que puede producir impedancia poco "
            "confiable o resistencia negativa en NEC. Acortá los radiales, "
            "aumentá la separación o modelá la pantalla unida explícitamente."
        ),
    },
    "phased_vertical.hint": {
        Language.ENGLISH: (
            "The first vertical is the primary feed with unit amplitude and zero "
            "phase. Later verticals use index x phase step and a linear amplitude "
            "taper. The array feed network is ideal; per-element matching and "
            "feed-line loss are not modeled."
        ),
        Language.SPANISH: (
            "La primera vertical es la alimentación principal con amplitud unitaria "
            "y fase cero. Las siguientes usan índice x escalón de fase y una "
            "atenuación lineal de amplitud. La red de alimentación del arreglo es "
            "ideal; no se modelan el ajuste por elemento ni las pérdidas de línea."
        ),
    },
    "phased_vertical.evidence": {
        Language.ENGLISH: (
            "Experimental array model. The elements are ideal thin wires over the "
            "selected ground; mutual coupling is included by the solver, but the "
            "combining network, per-element matching, feed lines, and installation "
            "are not independently validated. Verify the pattern and match with "
            "the solver or a measurement."
        ),
        Language.SPANISH: (
            "Modelo experimental de arreglo. Los elementos son hilos delgados "
            "ideales sobre el suelo elegido; el solver incluye el acoplamiento "
            "mutuo, pero la red combinadora, el ajuste por elemento, las líneas de "
            "alimentación y la instalación no están validadas independientemente. "
            "Verificá el patrón y el ajuste con el solver o una medición."
        ),
    },
    "phased_vertical.phase_note": {
        Language.ENGLISH: (
            "Phase step {phase}° · amplitude taper {taper}% · first vertical is "
            "the primary feed · ideal combining network"
        ),
        Language.SPANISH: (
            "Escalón de fase {phase}° · atenuación de amplitud {taper}% · la "
            "primera vertical es la alimentación principal · red combinadora ideal"
        ),
    },
    "phased_vertical.constraint.phase": {
        Language.ENGLISH: "The phase step must stay within ±360°.",
        Language.SPANISH: "El escalón de fase debe quedar dentro de ±360°.",
    },
    "phased_vertical.constraint.amplitude_taper": {
        Language.ENGLISH: "The amplitude taper must stay between 0 and 0.9.",
        Language.SPANISH: "La atenuación de amplitud debe quedar entre 0 y 0,9.",
    },
    "stacked_yagi.title": {
        Language.ENGLISH: "Stacked Yagi Generator",
        Language.SPANISH: "Generador de Yagi apilado",
    },
    "dual_polarization_yagi.title": {
        Language.ENGLISH: "Dual-Polarization Yagi Generator",
        Language.SPANISH: "Generador de Yagi de doble polarización",
    },
    "dual_polarization_yagi.mode": {
        Language.ENGLISH: "Polarization mode",
        Language.SPANISH: "Modo de polarización",
    },
    "dual_polarization_yagi.mode.h": {
        Language.ENGLISH: "Horizontal (vertical port open)",
        Language.SPANISH: "Horizontal (puerto vertical abierto)",
    },
    "dual_polarization_yagi.mode.v": {
        Language.ENGLISH: "Vertical (horizontal port open)",
        Language.SPANISH: "Vertical (puerto horizontal abierto)",
    },
    "dual_polarization_yagi.mode.rhcp": {
        Language.ENGLISH: "RHCP (ideal -90°)",
        Language.SPANISH: "RHCP (-90° ideal)",
    },
    "dual_polarization_yagi.mode.lhcp": {
        Language.ENGLISH: "LHCP (ideal +90°)",
        Language.SPANISH: "LHCP (+90° ideal)",
    },
    "dual_polarization_yagi.mode.custom": {
        Language.ENGLISH: "Custom ideal amplitude/phase",
        Language.SPANISH: "Amplitud/fase ideal personalizada",
    },
    "dual_polarization_yagi.spacing": {
        Language.ENGLISH: "Polarization spacing",
        Language.SPANISH: "Separación de polarización",
    },
    "dual_polarization_yagi.custom_amplitude": {
        Language.ENGLISH: "Vertical/Horizontal amplitude",
        Language.SPANISH: "Amplitud vertical/horizontal",
    },
    "dual_polarization_yagi.custom_phase": {
        Language.ENGLISH: "Vertical phase relative to horizontal",
        Language.SPANISH: "Fase vertical respecto de la horizontal",
    },
    "dual_polarization_yagi.feed_mode": {
        Language.ENGLISH: "Excitation",
        Language.SPANISH: "Excitación",
    },
    "dual_polarization_yagi.feed_mode.ideal": {
        Language.ENGLISH: "Ideal H/V sources",
        Language.SPANISH: "Fuentes H/V ideales",
    },
    "dual_polarization_yagi.feed_mode.hybrid": {
        Language.ENGLISH: "Branch-line quadrature hybrid",
        Language.SPANISH: "Híbrido de cuadratura de línea ramificada",
    },
    "dual_polarization_yagi.hybrid_group": {
        Language.ENGLISH: "Branch-line hybrid feed",
        Language.SPANISH: "Alimentación por híbrido de línea ramificada",
    },
    "dual_polarization_yagi.hybrid_design_frequency": {
        Language.ENGLISH: "Hybrid design frequency",
        Language.SPANISH: "Frecuencia de diseño del híbrido",
    },
    "dual_polarization_yagi.hybrid_design_frequency_auto": {
        Language.ENGLISH: "Auto (antenna)",
        Language.SPANISH: "Auto (antena)",
    },
    "dual_polarization_yagi.hybrid_z0": {
        Language.ENGLISH: "System / line impedance",
        Language.SPANISH: "Impedancia de sistema / línea",
    },
    "dual_polarization_yagi.branch_loss": {
        Language.ENGLISH: "Hybrid branch loss",
        Language.SPANISH: "Pérdida de ramas del híbrido",
    },
    "dual_polarization_yagi.branch_length_tolerance": {
        Language.ENGLISH: "Branch length tolerance",
        Language.SPANISH: "Tolerancia de largo de ramas",
    },
    "dual_polarization_yagi.branch_impedance_tolerance": {
        Language.ENGLISH: "Branch impedance tolerance",
        Language.SPANISH: "Tolerancia de impedancia de ramas",
    },
    "dual_polarization_yagi.hybrid_tolerance_summary": {
        Language.ENGLISH: (
            "{corners} corners · worst return loss {return_loss} dB · isolation "
            "{isolation} dB · amplitude {imbalance} dB · phase {phase}°"
        ),
        Language.SPANISH: (
            "{corners} esquinas · peor pérdida de retorno {return_loss} dB · "
            "aislamiento {isolation} dB · amplitud {imbalance} dB · fase {phase}°"
        ),
    },
    "dual_polarization_yagi.feed_line_h": {
        Language.ENGLISH: "Horizontal port line length",
        Language.SPANISH: "Largo de línea al puerto horizontal",
    },
    "dual_polarization_yagi.feed_line_v": {
        Language.ENGLISH: "Vertical port line length",
        Language.SPANISH: "Largo de línea al puerto vertical",
    },
    "dual_polarization_yagi.feed_line_velocity": {
        Language.ENGLISH: "Port line velocity factor",
        Language.SPANISH: "Factor de velocidad de la línea de puerto",
    },
    "dual_polarization_yagi.feed_line_loss": {
        Language.ENGLISH: "Port line loss",
        Language.SPANISH: "Pérdida de la línea de puerto",
    },
    "dual_polarization_yagi.port_matching": {
        Language.ENGLISH: "Port matching",
        Language.SPANISH: "Adaptación por puerto",
    },
    "dual_polarization_yagi.port_transformer": {
        Language.ENGLISH: "Port transformer ratio",
        Language.SPANISH: "Relación de transformador por puerto",
    },
    "dual_polarization_yagi.port_matching_none": {
        Language.ENGLISH: "Direct (no network)",
        Language.SPANISH: "Directa (sin red)",
    },
    "dual_polarization_yagi.port_matching_l": {
        Language.ENGLISH: "L network",
        Language.SPANISH: "Red L",
    },
    "dual_polarization_yagi.port_matching_pi": {
        Language.ENGLISH: "Pi network",
        Language.SPANISH: "Red Pi",
    },
    "dual_polarization_yagi.port_matching_t": {
        Language.ENGLISH: "T network",
        Language.SPANISH: "Red T",
    },
    "dual_polarization_yagi.port_matching_inactive": {
        Language.ENGLISH: "Hybrid mode only",
        Language.SPANISH: "Solo en modo híbrido",
    },
    "dual_polarization_yagi.hybrid_note": {
        Language.ENGLISH: (
            "The branch-line is narrowband at its design frequency. Both driven "
            "elements stay continuous; the hybrid input is the CP system SWR "
            "reference. The isolated termination is internal."
        ),
        Language.SPANISH: (
            "La línea ramificada es de banda estrecha en su frecuencia de diseño. "
            "Ambos elementos excitados permanecen continuos; la entrada del híbrido "
            "es la referencia de ROE del sistema CP. La terminación aislada es interna."
        ),
    },
    "dual_polarization_yagi.geometry": {
        Language.ENGLISH: (
            "Boom envelope {envelope}; polarization spacing {spacing}; "
            "H and V copies share the mast."
        ),
        Language.SPANISH: (
            "Envolvente del boom {envelope}; separación de polarización {spacing}; "
            "las copias H y V comparten el mástil."
        ),
    },
    "dual_polarization_yagi.scene_note": {
        Language.ENGLISH: (
            "Two identical copies, {spacing} apart along a {envelope} boom; mode "
            "{mode}; shared mast. Evidence C: boom and mounts are not modeled."
        ),
        Language.SPANISH: (
            "Dos copias idénticas, separadas {spacing} sobre un boom de {envelope}; "
            "modo {mode}; mástil compartido. Evidencia C: boom y soportes no están "
            "modelados."
        ),
    },
    "dual_polarization_yagi.plan_note": {
        Language.ENGLISH: (
            "Plan view: the vertical elements are edge-on; use the 3D or elevation "
            "view to inspect both polarizations."
        ),
        Language.SPANISH: (
            "Planta: los elementos verticales se ven de canto; usá la vista 3D o de "
            "elevación para inspeccionar ambas polarizaciones."
        ),
    },
    "dual_polarization_yagi.port_note": {
        Language.ENGLISH: (
            "In H/V modes the active port is the SWR reference and the inactive port "
            "is open. In CP ideal mode the primary port is horizontal. In hybrid mode "
            "the hybrid input is the SWR reference and both antenna ports are network "
            "ports."
        ),
        Language.SPANISH: (
            "En H/V el puerto activo es la referencia de ROE y el inactivo está "
            "abierto. En CP ideal el puerto primario es horizontal. En modo híbrido la "
            "entrada del híbrido es la referencia de ROE y ambos puertos de antena son "
            "puertos de la red."
        ),
    },
    "dual_polarization_yagi.feed_note": {
        Language.ENGLISH: (
            "Ideal mode uses voltage sources only. Hybrid mode solves the branch-line "
            "hybrid, the internal port lines, and the isolated termination; it is not "
            "a measured hybrid model."
        ),
        Language.SPANISH: (
            "El modo ideal usa solo fuentes de tensión. El modo híbrido resuelve el "
            "híbrido de línea ramificada, las líneas internas y la terminación "
            "aislada; no es un modelo de híbrido medido."
        ),
    },
    "dual_polarization_yagi.hint": {
        Language.ENGLISH: (
            "The NBS five-element Yagi is copied horizontally and vertically on one "
            "boom. The default 0.025 wavelength spacing is a DP1 starting value, "
            "not a validated CP design."
        ),
        Language.SPANISH: (
            "El Yagi NBS de cinco elementos se copia en horizontal y vertical sobre "
            "un boom. La separación por defecto de 0,025 longitudes de onda es un "
            "valor inicial de DP1, no un diseño CP validado."
        ),
    },
    "dual_polarization_yagi.evidence": {
        Language.ENGLISH: (
            "Evidence C: no published crossed-Yagi or measured hybrid data is used. "
            "The boom and mounts are not modeled. The branch-line hybrid is ideal and "
            "narrowband. Verify CP gain, axial ratio, isolation, and impedance with a "
            "measurement before claiming them."
        ),
        Language.SPANISH: (
            "Evidencia C: no se usa una medición publicada de Yagi cruzado ni datos "
            "medidos del híbrido. El boom y los soportes no están modelados. El híbrido "
            "de línea ramificada es ideal y de banda estrecha. Verificá ganancia CP, "
            "relación axial, aislamiento e impedancia con una medición antes de "
            "afirmarlos."
        ),
    },
    "stacked_yagi.level_count": {
        Language.ENGLISH: "Levels",
        Language.SPANISH: "Niveles",
    },
    "stacked_yagi.spacing": {
        Language.ENGLISH: "Level spacing",
        Language.SPANISH: "Separación entre niveles",
    },
    "stacked_yagi.phase_step": {
        Language.ENGLISH: "Phase step per level",
        Language.SPANISH: "Escalón de fase por nivel",
    },
    "stacked_yagi.feed_mode": {
        Language.ENGLISH: "Feed network",
        Language.SPANISH: "Red de alimentación",
    },
    "stacked_yagi.feed_mode.ideal": {
        Language.ENGLISH: "Ideal phase step",
        Language.SPANISH: "Escalón de fase ideal",
    },
    "stacked_yagi.feed_mode.phase_lines": {
        Language.ENGLISH: "Splitter + phase lines",
        Language.SPANISH: "Divisor + líneas de fase",
    },
    "stacked_yagi.feed_mode.network": {
        Language.ENGLISH: "Co-simulated TL network",
        Language.SPANISH: "Red de líneas co-simulada",
    },
    "stacked_yagi.feed_mode.wilkinson": {
        Language.ENGLISH: "Wilkinson divider",
        Language.SPANISH: "Divisor Wilkinson",
    },
    "stacked_yagi.reference_line": {
        Language.ENGLISH: "Level-1 line length",
        Language.SPANISH: "Largo de línea al nivel 1",
    },
    "stacked_yagi.line_increment": {
        Language.ENGLISH: "Additional line per level",
        Language.SPANISH: "Línea adicional por nivel",
    },
    "stacked_yagi.velocity_factor": {
        Language.ENGLISH: "Line velocity factor",
        Language.SPANISH: "Factor de velocidad de la línea",
    },
    "stacked_yagi.line_z0": {
        Language.ENGLISH: "Line characteristic impedance",
        Language.SPANISH: "Impedancia característica de la línea",
    },
    "stacked_yagi.splitter_loss": {
        Language.ENGLISH: "Splitter excess loss",
        Language.SPANISH: "Pérdida extra del divisor",
    },
    "stacked_yagi.line_loss": {
        Language.ENGLISH: "Matched line loss",
        Language.SPANISH: "Pérdida de línea adaptada",
    },
    "stacked_yagi.splitter_design_frequency": {
        Language.ENGLISH: "Divider design frequency",
        Language.SPANISH: "Frecuencia de diseño del divisor",
    },
    "stacked_yagi.branch_loss": {
        Language.ENGLISH: "Branch matched loss",
        Language.SPANISH: "Pérdida adaptada de rama",
    },
    "stacked_yagi.branch_tolerance": {
        Language.ENGLISH: "Branch impedance tolerance",
        Language.SPANISH: "Tolerancia de impedancia de rama",
    },
    "stacked_yagi.isolation_tolerance": {
        Language.ENGLISH: "Isolation resistor tolerance",
        Language.SPANISH: "Tolerancia de resistencias de aislación",
    },
    "stacked_yagi.isolation_inductance": {
        Language.ENGLISH: "Isolation resistor inductance",
        Language.SPANISH: "Inductancia de resistencias de aislación",
    },
    "stacked_yagi.isolation_capacitance": {
        Language.ENGLISH: "Isolation resistor capacitance",
        Language.SPANISH: "Capacidad de resistencias de aislación",
    },
    "stacked_yagi.tolerance_summary": {
        Language.ENGLISH: (
            "Worst case over {corners} corner(s): input RL ≥ {rl} dB, isolation ≥ "
            "{isolation} dB, imbalance ≤ {imbalance} dB (divider only)."
        ),
        Language.SPANISH: (
            "Peor caso sobre {corners} esquina(s): ROE de entrada ≥ {rl} dB, "
            "aislación ≥ {isolation} dB, desbalance ≤ {imbalance} dB (solo divisor)."
        ),
    },
    "stacked_yagi.level_matching": {
        Language.ENGLISH: "Per-level matching",
        Language.SPANISH: "Matching por nivel",
    },
    "stacked_yagi.level_matching_none": {
        Language.ENGLISH: "none",
        Language.SPANISH: "ninguno",
    },
    "stacked_yagi.level_matching_level": {
        Language.ENGLISH: "Level {level}",
        Language.SPANISH: "Nivel {level}",
    },
    "stacked_yagi.level_matching_l": {
        Language.ENGLISH: "L network",
        Language.SPANISH: "Red L",
    },
    "stacked_yagi.level_matching_pi": {
        Language.ENGLISH: "Pi network",
        Language.SPANISH: "Red Pi",
    },
    "stacked_yagi.level_matching_t": {
        Language.ENGLISH: "T network",
        Language.SPANISH: "Red T",
    },
    "stacked_yagi.level_matching_inactive": {
        Language.ENGLISH: "Wilkinson mode only",
        Language.SPANISH: "Solo modo Wilkinson",
    },
    "stacked_yagi.level_transformer": {
        Language.ENGLISH: "Per-level transformer",
        Language.SPANISH: "Transformador por nivel",
    },
    "stacked_yagi.level_transformer_level": {
        Language.ENGLISH: "Level {level} transformer",
        Language.SPANISH: "Transformador del nivel {level}",
    },
    "stacked_yagi.derived_phase": {
        Language.ENGLISH: "Derived phase step: {phase}° per level",
        Language.SPANISH: "Escalón de fase derivado: {phase}° por nivel",
    },
    "stacked_yagi.network_scene_note": {
        Language.ENGLISH: (
            "network mode: the splitter node is a numerical feed point; dashed "
            "lines are the lossless transmission lines"
        ),
        Language.SPANISH: (
            "modo red: el nodo del divisor es un punto de alimentación numérico; "
            "las líneas discontinuas son las líneas de transmisión sin pérdidas"
        ),
    },
    "stacked_yagi.wilkinson_note": {
        Language.ENGLISH: (
            "{count}-way Wilkinson at {design} MHz: {branch} Ω quarter-wave branches, "
            "{isolation} Ω star isolation resistors, ideal components. Narrowband; "
            "feed-line and splitter excess losses are applied to realized gain; "
            "the pattern is reconstructed from the N-port port voltages."
        ),
        Language.SPANISH: (
            "Wilkinson de {count} vías a {design} MHz: ramas de cuarto de onda de "
            "{branch} Ω, resistencias de aislación en estrella de {isolation} Ω, "
            "componentes ideales. Banda angosta; las pérdidas de línea y extra del "
            "divisor se aplican a la ganancia realizada; el patrón se reconstruye "
            "desde las tensiones de puerto del solver N-port."
        ),
    },
    "stacked_yagi.network_note": {
        Language.ENGLISH: (
            "The lossless TL network is co-simulated by NEC; the per-port table "
            "comes from the network connection points. The reference line is "
            "included. Line loss is applied to realized gain using the matched "
            "loss plus a per-port load-mismatch correction; the primary SWR is the "
            "lossless input and its impedance shift is not re-solved. The "
            "splitter's internal mismatch is not modeled."
        ),
        Language.SPANISH: (
            "La red de líneas sin pérdidas se co-simula en NEC; la tabla por "
            "puerto viene de los puntos de conexión de la red. La línea de "
            "referencia está incluida. La pérdida de línea se aplica a la ganancia "
            "realizada como pérdida adaptada más una corrección por desadapto de "
            "cada puerto; la ROE primaria es la entrada sin pérdidas y no se "
            "recalcula su corrimiento de impedancia. No se modela el desajuste "
            "interno del divisor."
        ),
    },
    "stacked_yagi.amplitude_ratio": {
        Language.ENGLISH: "Additional-level voltage ratio",
        Language.SPANISH: "Relación de tensión de niveles adicionales",
    },
    "stacked_yagi.folded_note": {
        Language.ENGLISH: (
            "Folded driven elements are geometry-only. In Wilkinson mode, set the "
            "per-level transformer or matching network; the other feed modes use the "
            "feed network."
        ),
        Language.SPANISH: (
            "Los elementos alimentados plegados son solo geometría. En modo "
            "Wilkinson, configurá el transformador o el matching por nivel; los "
            "demás modos usan la red de alimentación."
        ),
    },
    "stacked_yagi.geometry": {
        Language.ENGLISH: (
            "{count} levels · spacing {spacing} {unit} · top {top} {unit} · phase step {phase}°"
        ),
        Language.SPANISH: (
            "{count} niveles · separación {spacing} {unit} · tope {top} {unit} · "
            "escalón de fase {phase}°"
        ),
    },
    "stacked_yagi.overlap_warning": {
        Language.ENGLISH: (
            "Vertical-polarized levels overlap: the level spacing is not longer "
            "than the longest element. Adjacent elements would share the same "
            "axis and produce an invalid wire model. Increase the spacing or "
            "use horizontal polarization."
        ),
        Language.SPANISH: (
            "Los niveles con polarización vertical se superponen: la separación "
            "no supera el elemento más largo. Los elementos adyacentes compartirían "
            "el mismo eje y producirían un modelo de hilos inválido. Aumentá la "
            "separación o usá polarización horizontal."
        ),
    },
    "stacked_yagi.hint": {
        Language.ENGLISH: (
            "Every level is the same Yagi. In ideal and phase-line modes level 1 "
            "is the primary feed; in network mode the numerical splitter node is "
            "the primary input and every level is a network port. The feed can be "
            "an ideal phase step, a splitter + phase-line specification, or a "
            "co-simulated lossless TL network, or a bounded Wilkinson divider solved "
            "by the N-port solver. Network mode applies a line loss with a per-port "
            "mismatch correction to realized gain; splitter internal mismatch and "
            "the loss-induced input-impedance shift are not modeled. The optional mast and "
            "guy wires are shared by every level, and a beta/hairpin match is "
            "built at every driven element."
        ),
        Language.SPANISH: (
            "Cada nivel es el mismo Yagi. En modos ideal y de líneas de fase, el "
            "nivel 1 es la alimentación principal; en modo red, el nodo numérico "
            "del divisor es la entrada principal y cada nivel es un puerto de red. "
            "La alimentación puede ser un escalón de fase ideal, una "
            "especificación de divisor + líneas de fase o una red de líneas sin "
            "pérdidas co-simulada o un divisor Wilkinson acotado resuelto por el "
            "solver N-port. El modo red aplica una pérdida de línea con "
            "corrección por desadapto de cada puerto a la ganancia realizada; no "
            "se modelan el desajuste interno del divisor ni el corrimiento de "
            "impedancia de entrada por la pérdida. El mástil y los vientos "
            "opcionales son compartidos por todos los niveles, y se arma un match "
            "beta/hairpin en cada elemento excitado."
        ),
    },
    "stacked_yagi.evidence": {
        Language.ENGLISH: (
            "Experimental composed array. Mutual coupling is included by the wire "
            "solver. The optional feed specification sets the source phase and "
            "splitter excess loss; network mode also applies a line loss with a "
            "per-port mismatch correction to realized gain while the primary SWR "
            "stays lossless. The Wilkinson mode solves a real N-way divider and "
            "reconstructs the pattern from its port voltages. Splitter internal "
            "mismatch, the loss-induced input-impedance shift, and per-level matching "
            "networks are not modeled. An optional mast and "
            "guy wires are modeled once for the whole stack, and a beta/hairpin "
            "match is built at every driven element. In network mode the reference "
            "line and differential TL impedance transformation are included; "
            "phase-line mode does not include them. No stacking gain is claimed; "
            "verify spacing, phase, and matching with the solver or a measurement."
        ),
        Language.SPANISH: (
            "Arreglo compuesto experimental. El solver de hilos incluye el "
            "acoplamiento mutuo. La especificación opcional de alimentación fija la "
            "fase de las fuentes y la pérdida extra del divisor; el modo red "
            "también aplica una pérdida de línea con corrección por desadapto de "
            "cada puerto a la ganancia realizada mientras la ROE primaria queda "
            "sin pérdidas. El modo Wilkinson resuelve un divisor real de N vías y "
            "reconstruye el patrón desde sus tensiones de puerto. No se modelan el "
            "desajuste interno del divisor, el "
            "corrimiento de impedancia de entrada por la pérdida ni el ajuste por "
            "nivel. Un mástil y vientos opcionales se modelan una sola "
            "vez para toda la pila, y se arma un match beta/hairpin en cada "
            "elemento excitado. En modo red se incluyen la línea de referencia "
            "y la transformación de impedancia de las líneas diferenciales; el modo "
            "de líneas de fase no las incluye. No se declara ganancia de apilado; "
            "verificá separación, fase y ajuste con el solver o una medición."
        ),
    },
    "stacked_yagi.scene_note": {
        Language.ENGLISH: (
            "{count} levels · phase step {phase}° · level 1 is the primary port · ideal feed split"
        ),
        Language.SPANISH: (
            "{count} niveles · escalón de fase {phase}° · el nivel 1 es el puerto "
            "principal · división de alimentación ideal"
        ),
    },
    "stacked_yagi.max_top_height": {
        Language.ENGLISH: "Maximum top height",
        Language.SPANISH: "Altura máxima de la pila",
    },
    "stacked_yagi.optimizer_note": {
        Language.ENGLISH: (
            "Spacing and the phase variable are optimized inside the level count, "
            "base Yagi, amplitude ratio, and maximum top height you provide. In "
            "phase-line and network mode the search moves the additional line "
            "length; the splitter and line losses stay fixed."
        ),
        Language.SPANISH: (
            "La separación y la variable de fase se optimizan dentro de la cantidad "
            "de niveles, el Yagi base, la relación de amplitud y la altura máxima "
            "indicada. En modo de líneas de fase y en modo red, la búsqueda mueve "
            "el largo adicional de línea; las pérdidas del divisor y de línea "
            "quedan fijas."
        ),
    },
    "stacked_yagi.constraint.phase": {
        Language.ENGLISH: "The phase step must stay within ±180° for the search.",
        Language.SPANISH: "El escalón de fase debe quedar dentro de ±180° para la búsqueda.",
    },
    "stacked_yagi.constraint.line_increment": {
        Language.ENGLISH: (
            "The additional phase line must stay between zero and one electrical wavelength."
        ),
        Language.SPANISH: (
            "La línea de fase adicional debe quedar entre cero y una longitud de onda eléctrica."
        ),
    },
    "stacked_yagi.constraint.amplitude_ratio": {
        Language.ENGLISH: "The additional-level voltage ratio must stay between 0.05 and 2.0.",
        Language.SPANISH: "La relación de tensión adicional debe quedar entre 0,05 y 2,0.",
    },
    "stacked_yagi.envelope_warning": {
        Language.ENGLISH: (
            "The current stack top is above the maximum top height. Raise the "
            "envelope or reduce the level spacing."
        ),
        Language.SPANISH: (
            "La parte superior actual de la pila supera la altura máxima. Aumentá "
            "la envolvente o reducí la separación entre niveles."
        ),
    },
    "stacked_yagi.feed_note": {
        Language.ENGLISH: (
            "Ideal and phase-line modes report level 1 as the primary port. "
            "Network mode reports the numerical splitter node as the primary "
            "input; Wilkinson mode reports the splitter input. The Sources tab "
            "also lists every level port."
        ),
        Language.SPANISH: (
            "Los modos ideal y de líneas de fase informan el nivel 1 como puerto "
            "principal. El modo red informa el nodo numérico del divisor como "
            "entrada principal; el modo Wilkinson informa la entrada del divisor. "
            "La pestaña Fuentes también lista cada puerto de nivel."
        ),
    },
    "hexbeam.title": {
        Language.ENGLISH: "Hexbeam Generator",
        Language.SPANISH: "Generador de hexbeam",
    },
    "hexbeam.driver_half": {
        Language.ENGLISH: "Driver half-length",
        Language.SPANISH: "Semilongitud del excitado",
    },
    "hexbeam.reflector_half": {
        Language.ENGLISH: "Reflector half-length",
        Language.SPANISH: "Semilongitud del reflector",
    },
    "hexbeam.turning_radius": {
        Language.ENGLISH: "Turning radius",
        Language.SPANISH: "Radio de giro",
    },
    "hexbeam.tip_gap": {
        Language.ENGLISH: "Tip gap",
        Language.SPANISH: "Separación de puntas",
    },
    "hexbeam.feed_gap": {
        Language.ENGLISH: "Center feed gap",
        Language.SPANISH: "Brecha de alimentación central",
    },
    "hexbeam.element_separation": {
        Language.ENGLISH: "Reflector fore-aft trim",
        Language.SPANISH: "Ajuste longitudinal del reflector",
    },
    "hexbeam.bands": {
        Language.ENGLISH: "Bands",
        Language.SPANISH: "Bandas",
    },
    "hexbeam.active_band": {
        Language.ENGLISH: "Active band",
        Language.SPANISH: "Banda activa",
    },
    "hexbeam.bands_hint": {
        Language.ENGLISH: (
            "Select published bands to seed the stack, or edit the table rows. "
            "Two or more rows form a nested stack; the largest (lowest-frequency) "
            "band must be first. The real coax harness, inter-band coupling, and "
            "balun are not modeled."
        ),
        Language.SPANISH: (
            "Seleccioná bandas publicadas para iniciar la pila o editá las filas de "
            "la tabla. Dos o más filas forman una pila anidada; la banda más grande "
            "(menor frecuencia) debe ir primero. No se modelan el arnés de coaxil "
            "real, el acoplamiento entre bandas ni el balun."
        ),
    },
    "hexbeam.add_band": {
        Language.ENGLISH: "Add band",
        Language.SPANISH: "Agregar banda",
    },
    "hexbeam.remove_band": {
        Language.ENGLISH: "Remove band",
        Language.SPANISH: "Quitar banda",
    },
    "hexbeam.custom_bands_hint": {
        Language.ENGLISH: (
            "Custom band set: these rows are user-supplied, not a published G3TXQ "
            "reference. Verify the shared frame fit, vertical clearance, and "
            "performance."
        ),
        Language.SPANISH: (
            "Set de bandas personalizado: estas filas son provistas por el usuario, "
            "no son una referencia publicada G3TXQ. Verificá el encaje en el marco "
            "compartido, la separación vertical y el desempeño."
        ),
    },
    "hexbeam.bands_incomplete": {
        Language.ENGLISH: (
            "Complete the band table or remove empty rows. Every band needs a unique "
            "label, frequency, half-lengths, gaps, and vertical offset, ordered from "
            "lowest to highest frequency."
        ),
        Language.SPANISH: (
            "Completá la tabla de bandas o quitá las filas vacías. Cada banda "
            "necesita etiqueta y frecuencia únicas, semilongitudes, separaciones y "
            "desplazamiento vertical, ordenadas de menor a mayor frecuencia."
        ),
    },
    "hexbeam.starting_needs_published": {
        Language.ENGLISH: (
            "Load starting dimensions needs published band labels. Rename the "
            "custom rows or edit their values directly."
        ),
        Language.SPANISH: (
            "Cargar dimensiones iniciales requiere etiquetas de bandas publicadas. "
            "Renombrá las filas personalizadas o editá sus valores directamente."
        ),
    },
    "hexbeam.replace_custom_confirm": {
        Language.ENGLISH: (
            "Replace the current band rows with the selected published set? Values "
            "that differ from the published rows will be lost."
        ),
        Language.SPANISH: (
            "¿Reemplazar las filas actuales por el set publicado seleccionado? Se "
            "perderán los valores que difieran de las filas publicadas."
        ),
    },
    "hexbeam.scaled_bands_hint": {
        Language.ENGLISH: (
            "Reference-scaled band stack at {primary} MHz. All published rows "
            "were scaled uniformly; labels are nominal and the geometry is not "
            "an independently validated multiband design."
        ),
        Language.SPANISH: (
            "Pila de bandas escalada desde la referencia a {primary} MHz. Todas "
            "las filas publicadas se escalaron uniformemente; las etiquetas son "
            "nominales y la geometría no es un diseño multibanda validado "
            "independientemente."
        ),
    },
    "hexbeam.scaled_bands_out_of_band": {
        Language.ENGLISH: (
            "The requested frequency is outside the primary band; the band stack was not changed."
        ),
        Language.SPANISH: (
            "La frecuencia pedida está fuera de la banda primaria; la pila de "
            "bandas no se modificó."
        ),
    },
    "hexbeam.band.20m": {
        Language.ENGLISH: "20 m",
        Language.SPANISH: "20 m",
    },
    "hexbeam.band.17m": {
        Language.ENGLISH: "17 m",
        Language.SPANISH: "17 m",
    },
    "hexbeam.band.15m": {
        Language.ENGLISH: "15 m",
        Language.SPANISH: "15 m",
    },
    "hexbeam.band.12m": {
        Language.ENGLISH: "12 m",
        Language.SPANISH: "12 m",
    },
    "hexbeam.band.10m": {
        Language.ENGLISH: "10 m",
        Language.SPANISH: "10 m",
    },
    "hexbeam.band.6m": {
        Language.ENGLISH: "6 m",
        Language.SPANISH: "6 m",
    },
    "hexbeam.vertical_offset": {
        Language.ENGLISH: "Vertical offset",
        Language.SPANISH: "Desplazamiento vertical",
    },
    "hexbeam.multiband_geometry": {
        Language.ENGLISH: (
            "{bands} bands · span {span} {unit} · turning radius {radius} {unit} · "
            "reference height {height} {unit}"
        ),
        Language.SPANISH: (
            "{bands} bandas · envergadura {span} {unit} · radio de giro {radius} "
            "{unit} · altura de referencia {height} {unit}"
        ),
    },
    "hexbeam.geometry": {
        Language.ENGLISH: (
            "driver {driver} {unit} half · reflector {reflector} {unit} half · "
            "span {span} {unit} · turning radius {radius} {unit}"
        ),
        Language.SPANISH: (
            "excitado {driver} {unit} semilongitud · reflector {reflector} {unit} "
            "semilongitud · envergadura {span} {unit} · radio de giro {radius} {unit}"
        ),
    },
    "hexbeam.hint": {
        Language.ENGLISH: (
            "The driver is an M-shaped wire with a small center feed gap; the "
            "reflector is one U-shaped wire around the rear three sides. The "
            "driver knees lie on the 30° front spreaders, and the tip spacers "
            "connect the driver tips to the reflector ends. The published 20 m "
            "reference is scaled linearly with frequency."
        ),
        Language.SPANISH: (
            "El excitado es un hilo en forma de M con una pequeña brecha central de "
            "alimentación; el reflector es un solo hilo en forma de U alrededor de "
            "los tres lados traseros. Las rodillas del excitado se apoyan en los "
            "separadores delanteros a 30°, y los separadores de punta unen las "
            "puntas del excitado con los extremos del reflector. La referencia "
            "publicada de 20 m se escala linealmente con la frecuencia."
        ),
    },
    "hexbeam.evidence": {
        Language.ENGLISH: (
            "Published starting dimensions from G3TXQ (218 in driver half, 412 in "
            "reflector total, 24 in tip gap, 130 in turning radius at 14.184 MHz), "
            "reconstructed as an M-shaped driver and a rear U-shaped reflector on "
            "the six-spreader frame. The frame, spreader sag, feed harness, balun, "
            "and inter-band coupling are not modeled; gain, front-to-back ratio, "
            "and impedance are not independently validated."
        ),
        Language.SPANISH: (
            "Dimensiones iniciales publicadas por G3TXQ (218 in de semilongitud del "
            "excitado, 412 in de total del reflector, 24 in de separación de puntas y 130 in "
            "de radio de giro a 14,184 MHz), reconstruidas como excitado en M y "
            "reflector en U trasero sobre el marco de seis separadores. No se "
            "modelan el marco, la flecha de los separadores, el arnés de "
            "alimentación, el balun ni el acoplamiento entre bandas; la ganancia, "
            "la relación delante/atrás y la impedancia no están validadas "
            "independientemente."
        ),
    },
    "hexbeam.constraint.driver_length": {
        Language.ENGLISH: (
            "The driver half-length cannot be fitted inside the turning radius on "
            "the front spreader."
        ),
        Language.SPANISH: (
            "La semilongitud del excitado no se puede ajustar dentro del radio de "
            "giro sobre el separador delantero."
        ),
    },
    "hexbeam.constraint.reflector_length": {
        Language.ENGLISH: "The reflector half-length is too short for the turning radius.",
        Language.SPANISH: "La semilongitud del reflector es demasiado corta para el radio de giro.",
    },
    "hexbeam.constraint.tip_gap": {
        Language.ENGLISH: ("The tip gap places the driver tip beyond the front spreader."),
        Language.SPANISH: (
            "La separación de puntas coloca la punta del excitado más allá del separador delantero."
        ),
    },
    "hexbeam.constraint.band_collision": {
        Language.ENGLISH: (
            "This band would touch another band's nested path on the shared frame. "
            "Keep at least one conductor diameter between adjacent band radii."
        ),
        Language.SPANISH: (
            "Esta banda tocaría la trayectoria anidada de otra banda en el marco "
            "compartido. Dejá al menos un diámetro de conductor entre los radios de "
            "bandas adyacentes."
        ),
    },
    "hexbeam.geometry_note": {
        Language.ENGLISH: (
            "M driver and rear U reflector on a six-spreader frame; turning radius "
            "{radius}. Frame, spreader sag, and balun are not modeled."
        ),
        Language.SPANISH: (
            "Excitado en M y reflector en U trasero sobre un marco de seis "
            "separadores; radio de giro {radius}. No se modelan el marco, la flecha "
            "de los separadores ni el balun."
        ),
    },
    "hexbeam.multiband_scene_note": {
        Language.ENGLISH: (
            "Bands: {bands}. Dimensions and the feed marker refer to the "
            "{active} band; the other bands remain visible."
        ),
        Language.SPANISH: (
            "Bandas: {bands}. Las cotas y el marcador de alimentación "
            "corresponden a la banda de {active}; las demás bandas siguen "
            "visibles."
        ),
    },
    "hexbeam.spreader_angle_note": {
        Language.ENGLISH: (
            "front spreader angle {spreader}° from the boom axis; adjacent "
            "spreaders are 60° apart; wire bend at the knee {bend}°"
        ),
        Language.SPANISH: (
            "ángulo del separador delantero {spreader}° desde el eje del boom; los "
            "separadores adyacentes están a 60°; quiebre del hilo en la rodilla "
            "{bend}°"
        ),
    },
    "hexbeam.tip_gap_note": {
        Language.ENGLISH: ("tip gap {gap} between the driver tip and reflector end on each side"),
        Language.SPANISH: (
            "separación de puntas {gap} entre la punta del excitado y el extremo "
            "del reflector en cada lado"
        ),
    },
    "trap_yagi.title": {
        Language.ENGLISH: "Trapped Yagi Generator",
        Language.SPANISH: "Generador de Yagi con trampas",
    },
    "trap_yagi.high_band_frequency": {
        Language.ENGLISH: "High-band frequency",
        Language.SPANISH: "Frecuencia de banda alta",
    },
    "trap_yagi.element_count": {
        Language.ENGLISH: "Elements",
        Language.SPANISH: "Elementos",
    },
    "trap_yagi.driven_length": {
        Language.ENGLISH: "Driven element length",
        Language.SPANISH: "Longitud del elemento excitado",
    },
    "trap_yagi.reflector_spacing": {
        Language.ENGLISH: "Reflector spacing",
        Language.SPANISH: "Separación del reflector",
    },
    "trap_yagi.director_spacing": {
        Language.ENGLISH: "Director spacing",
        Language.SPANISH: "Separación del director",
    },
    "trap_yagi.reflector_scale": {
        Language.ENGLISH: "Reflector length factor",
        Language.SPANISH: "Factor de longitud del reflector",
    },
    "trap_yagi.director_scale": {
        Language.ENGLISH: "Director length factor",
        Language.SPANISH: "Factor de longitud del director",
    },
    "trap_yagi.trap_inset": {
        Language.ENGLISH: "Trap inset from center",
        Language.SPANISH: "Inserción de la trampa desde el centro",
    },
    "trap_yagi.trap_frequency": {
        Language.ENGLISH: "Trap frequency",
        Language.SPANISH: "Frecuencia de la trampa",
    },
    "trap_yagi.trap_inductance": {
        Language.ENGLISH: "Trap inductance",
        Language.SPANISH: "Inductancia de la trampa",
    },
    "trap_yagi.geometry": {
        Language.ENGLISH: (
            "{count} elements · driven {driven} {unit} · boom {boom} {unit} · "
            "trap inset {inset} {unit} · traps {trap:.3f} MHz"
        ),
        Language.SPANISH: (
            "{count} elementos · excitado {driven} {unit} · boom {boom} {unit} · "
            "inserción de trampa {inset} {unit} · trampas {trap:.3f} MHz"
        ),
    },
    "trap_yagi.hint": {
        Language.ENGLISH: (
            "Each element has one parallel LC trap on each side of its center. "
            "The traps are resonant on the high band and isolate the outer tips "
            "there; on the low band they load the elements. The trap model is "
            "ideal and has no core or dielectric loss."
        ),
        Language.SPANISH: (
            "Cada elemento tiene una trampa LC en paralelo a cada lado de su "
            "centro. Las trampas resuenan en la banda alta y aíslan allí las "
            "puntas externas; en la banda baja cargan los elementos. El modelo de "
            "trampa es ideal y no tiene pérdidas de núcleo ni dieléctricas."
        ),
    },
    "trap_yagi.evidence": {
        Language.ENGLISH: (
            "Experimental trapped-Yagi model. The parallel LC traps are ideal, "
            "and boom mounting, trap hardware, feed line, and matching network "
            "are not modeled. Gain, front-to-back ratio, and impedance on either "
            "band are not independently validated."
        ),
        Language.SPANISH: (
            "Modelo experimental de Yagi con trampas. Las trampas LC en paralelo "
            "son ideales y no se modelan el montaje en boom, el hardware de las "
            "trampas, la línea de alimentación ni la red de ajuste. La ganancia, "
            "la relación delante/atrás y la impedancia en ambas bandas no están "
            "validadas independientemente."
        ),
    },
    "trap_yagi.constraint.trap_inset": {
        Language.ENGLISH: "The trap inset must lie inside every element.",
        Language.SPANISH: "La inserción de la trampa debe quedar dentro de cada elemento.",
    },
    "trap_yagi.constraint.reflector_scale": {
        Language.ENGLISH: "The reflector length factor must stay between 1.0 and 1.2.",
        Language.SPANISH: "El factor de longitud del reflector debe quedar entre 1,0 y 1,2.",
    },
    "trap_yagi.constraint.director_scale": {
        Language.ENGLISH: "The director length factor must stay between 0.8 and 1.0.",
        Language.SPANISH: "El factor de longitud del director debe quedar entre 0,8 y 1,0.",
    },
    "trap_yagi.geometry_note": {
        Language.ENGLISH: (
            "Traps at {inset} from each element center, resonant at {trap} MHz. "
            "Boom mounting, trap loss, and the matching network are not modeled."
        ),
        Language.SPANISH: (
            "Trampas a {inset} del centro de cada elemento, resonantes en {trap} "
            "MHz. No se modelan el montaje en boom, las pérdidas de las trampas "
            "ni la red de ajuste."
        ),
    },
    "discone.title": {
        Language.ENGLISH: "Discone Generator",
        Language.SPANISH: "Generador de discono",
    },
    "discone.cone_height": {
        Language.ENGLISH: "Cone height",
        Language.SPANISH: "Altura del cono",
    },
    "discone.cone_radius": {
        Language.ENGLISH: "Cone base radius",
        Language.SPANISH: "Radio de la base del cono",
    },
    "discone.disc_radius": {
        Language.ENGLISH: "Disc radius",
        Language.SPANISH: "Radio del disco",
    },
    "discone.disc_gap": {
        Language.ENGLISH: "Feed gap",
        Language.SPANISH: "Brecha de alimentación",
    },
    "discone.wire_count": {
        Language.ENGLISH: "Radial wires",
        Language.SPANISH: "Hilos radiales",
    },
    "discone.geometry": {
        Language.ENGLISH: (
            "cone {height} {unit} high · base radius {radius} {unit} · disc {disc} {unit} · "
            "{count} radial wires"
        ),
        Language.SPANISH: (
            "cono de {height} {unit} de alto · radio de base {radius} {unit} · "
            "disco {disc} {unit} · {count} hilos radiales"
        ),
    },
    "discone.hint": {
        Language.ENGLISH: (
            "The cone opens downward and the disc sits above the apex with a "
            "small feed gap. The source is on the vertical wire across that gap. "
            "The cone and disc are radial wire approximations, not solid surfaces."
        ),
        Language.SPANISH: (
            "El cono se abre hacia abajo y el disco está sobre el vértice con una "
            "pequeña brecha de alimentación. La fuente está en el hilo vertical "
            "que cruza esa brecha. El cono y el disco son aproximaciones de hilos "
            "radiales, no superficies sólidas."
        ),
    },
    "discone.evidence": {
        Language.ENGLISH: (
            "Experimental discone model. The radial wires approximate the solid "
            "cone and disc; the coax, mast, and feed transition are not modeled. "
            "Impedance, bandwidth, and pattern are not independently validated. "
            "Use it as a starting point and verify with the solver or a measurement."
        ),
        Language.SPANISH: (
            "Modelo experimental de discono. Los hilos radiales aproximan el cono "
            "y el disco sólidos; no se modelan el coaxil, el mástil ni la "
            "transición de alimentación. La impedancia, el ancho de banda y el "
            "patrón no están validados independientemente. Usalo como punto de "
            "partida y verificá con el solver o una medición."
        ),
    },
    "discone.constraint.disc_radius": {
        Language.ENGLISH: "The disc radius must be at least the cone radius.",
        Language.SPANISH: "El radio del disco debe ser al menos el radio del cono.",
    },
    "discone.angle_note": {
        Language.ENGLISH: ("cone half-angle {half}°; {count} radial wires every {step}°"),
        Language.SPANISH: ("semángulo del cono {half}°; {count} hilos radiales cada {step}°"),
    },
    "discone.geometry_note": {
        Language.ENGLISH: (
            "Radial-wire cone and disc. The source is across the small apex gap; "
            "coax, mast, and solid surfaces are not modeled."
        ),
        Language.SPANISH: (
            "Cono y disco de hilos radiales. La fuente está en la pequeña brecha "
            "del vértice; no se modelan coaxil, mástil ni superficies sólidas."
        ),
    },
    "quad_beam.title": {
        Language.ENGLISH: "Quad Beam Generator",
        Language.SPANISH: "Generador de beam cuádruple",
    },
    "quad_beam.element_count": {
        Language.ENGLISH: "Loops",
        Language.SPANISH: "Lazos",
    },
    "quad_beam.load_starting": {
        Language.ENGLISH: "Load starting dimensions",
        Language.SPANISH: "Cargar dimensiones iniciales",
    },
    "quad_beam.loop_side": {
        Language.ENGLISH: "Driven loop side",
        Language.SPANISH: "Lado del lazo excitado",
    },
    "quad_beam.reflector_spacing": {
        Language.ENGLISH: "Reflector spacing",
        Language.SPANISH: "Separación del reflector",
    },
    "quad_beam.director_spacing": {
        Language.ENGLISH: "Director spacing",
        Language.SPANISH: "Separación del director",
    },
    "quad_beam.reflector_scale": {
        Language.ENGLISH: "Reflector length factor",
        Language.SPANISH: "Factor de longitud del reflector",
    },
    "quad_beam.director_scale": {
        Language.ENGLISH: "Director length factor",
        Language.SPANISH: "Factor de longitud del director",
    },
    "quad_beam.transformer_ratio": {
        Language.ENGLISH: "Transformer ratio",
        Language.SPANISH: "Relación del transformador",
    },
    "quad_beam.transformer_hint": {
        Language.ENGLISH: (
            "Ideal feed transformer. New 2-element designs start at 4:1 and "
            "3-element designs at 2:1; tune the loop side to resonance before "
            "judging the match; set 1.0 to see the raw antenna impedance."
        ),
        Language.SPANISH: (
            "Transformador de alimentación ideal. Los diseños nuevos de 2 elementos "
            "salen con 4:1 y los de 3 con 2:1; sintonizá el lado del lazo antes de "
            "juzgar la adaptación; poné 1.0 para ver la impedancia cruda de la antena."
        ),
    },
    "quad_beam.geometry": {
        Language.ENGLISH: (
            "{count} loops · driven side {side} {unit} · spacing {spacing} {unit} · "
            "boom {boom} {unit} · height {height} {unit}"
        ),
        Language.SPANISH: (
            "{count} lazos · lado excitado {side} {unit} · separación {spacing} {unit} · "
            "boom {boom} {unit} · altura {height} {unit}"
        ),
    },
    "quad_beam.hint": {
        Language.ENGLISH: (
            "The reflector sits behind the driven loop and the optional director "
            "in front. The feed is the midpoint of the left vertical side of the "
            "driven loop. Loop sides and spacing are starting heuristics; the "
            "boom, spreaders, and matching network are not modeled. The feed "
            "transformer is ideal."
        ),
        Language.SPANISH: (
            "El reflector está detrás del lazo excitado y el director opcional "
            "delante. La alimentación es el punto medio del lado vertical "
            "izquierdo del lazo excitado. Los lados y la separación son heurísticas "
            "de partida; no se modelan el boom, los separadores ni la red de ajuste. "
            "El transformador de alimentación es ideal."
        ),
    },
    "quad_beam.evidence": {
        Language.ENGLISH: (
            "Experimental quad-beam model. The loops are ideal thin-wire squares "
            "over the selected ground. Gain, front-to-back ratio, feedpoint "
            "impedance, boom and mast effects, and the matching network are not "
            "independently validated. The feed transformer is ideal; balun loss, "
            "common-mode current, and balance are not modeled. Verify the pattern "
            "and match with the solver or a measurement."
        ),
        Language.SPANISH: (
            "Modelo experimental de beam cuádruple. Los lazos son cuadrados de "
            "hilo delgado ideales sobre el suelo elegido. La ganancia, la relación "
            "delante/atrás, la impedancia de alimentación, los efectos del boom y "
            "del mástil y la red de ajuste no están validadas independientemente. "
            "El transformador de alimentación es ideal; no se modelan las pérdidas "
            "del balun, la corriente de modo común ni el balance. Verificá el patrón "
            "y el ajuste con el solver o una medición."
        ),
    },
    "quad_beam.geometry_note": {
        Language.ENGLISH: (
            "Square loops across the boom; feed at the driven loop's left side "
            "midpoint. Boom, spreaders, and matching network are not modeled."
        ),
        Language.SPANISH: (
            "Lazos cuadrados perpendiculares al boom; alimentación en el punto "
            "medio del lado izquierdo del lazo excitado. No se modelan el boom, "
            "los separadores ni la red de ajuste."
        ),
    },
    "quad_beam.constraint.reflector_scale": {
        Language.ENGLISH: "The reflector length factor must stay between 1.0 and 1.2.",
        Language.SPANISH: "El factor de longitud del reflector debe quedar entre 1,0 y 1,2.",
    },
    "quad_beam.constraint.director_scale": {
        Language.ENGLISH: "The director length factor must stay between 0.8 and 1.0.",
        Language.SPANISH: "El factor de longitud del director debe quedar entre 0,8 y 1,0.",
    },
    "log_periodic.title": {
        Language.ENGLISH: "Log-Periodic Dipole Array",
        Language.SPANISH: "Agrupación log-periódica de dipolos",
    },
    "log_periodic.frequency_low": {
        Language.ENGLISH: "Low frequency",
        Language.SPANISH: "Frecuencia baja",
    },
    "log_periodic.frequency_high": {
        Language.ENGLISH: "High frequency",
        Language.SPANISH: "Frecuencia alta",
    },
    "log_periodic.longest_element": {
        Language.ENGLISH: "Longest element",
        Language.SPANISH: "Elemento más largo",
    },
    "log_periodic.tau": {
        Language.ENGLISH: "Tau (τ)",
        Language.SPANISH: "Tau (τ)",
    },
    "log_periodic.sigma": {
        Language.ENGLISH: "Sigma",
        Language.SPANISH: "Sigma",
    },
    "log_periodic.element_count": {
        Language.ENGLISH: "Elements",
        Language.SPANISH: "Elementos",
    },
    "log_periodic.phase_line_impedance": {
        Language.ENGLISH: "Phase-line Z0",
        Language.SPANISH: "Z0 de la línea de fase",
    },
    "log_periodic.phase_line_velocity_factor": {
        Language.ENGLISH: "Phase-line velocity factor",
        Language.SPANISH: "Factor de velocidad de la línea de fase",
    },
    "log_periodic.feed_transformer_ratio": {
        Language.ENGLISH: "Feed transformer",
        Language.SPANISH: "Transformador de alimentación",
    },
    "log_periodic.reference_preset": {
        Language.ENGLISH: "Load Cebik 10 m reference",
        Language.SPANISH: "Cargar referencia Cebik de 10 m",
    },
    "log_periodic.element": {
        Language.ENGLISH: "Element",
        Language.SPANISH: "Elemento",
    },
    "log_periodic.length": {
        Language.ENGLISH: "Length",
        Language.SPANISH: "Largo",
    },
    "log_periodic.spacing": {
        Language.ENGLISH: "Spacing",
        Language.SPANISH: "Separación",
    },
    "log_periodic.position": {
        Language.ENGLISH: "Position",
        Language.SPANISH: "Posición",
    },
    "log_periodic.geometry_summary": {
        Language.ENGLISH: (
            "{elements} elements · boom {boom} · longest {longest} · "
            "shortest {shortest} · phase line {z0} Ω"
        ),
        Language.SPANISH: (
            "{elements} elementos · boom {boom} · más largo {longest} · "
            "más corto {shortest} · línea de fase {z0} Ω"
        ),
    },
    "log_periodic.hint": {
        Language.ENGLISH: (
            "The phase line connects adjacent element centers with a crossover "
            "between each pair; the rear element short-terminates the line and the "
            "front element is the feed point. The reference is the published Cebik "
            "10 m design. Use tau and sigma to scale the element sequence, or edit "
            "the longest element directly."
        ),
        Language.SPANISH: (
            "La línea de fase conecta los centros de elementos adyacentes con un "
            "cruce entre cada par; el elemento trasero corta la línea y el frontal "
            "es el punto de alimentación. La referencia es el diseño publicado de "
            "Cebik para 10 m. Usá tau y sigma para escalar la secuencia, o editá "
            "directamente el elemento más largo."
        ),
    },
    "log_periodic.evidence": {
        Language.ENGLISH: (
            "Level B: the straight-element Cebik 10 m geometry and transposed "
            "phase line reproduce the published NEC-4 gain and front-to-back ratio "
            "at 29 MHz. This is a published-model comparison, not a measurement. "
            "The model is lossless and does not include a balun, feed-line loss, "
            "rear stub, boom, mast, or construction tolerances."
        ),
        Language.SPANISH: (
            "Nivel B: la geometría de elementos rectos de Cebik para 10 m y la "
            "línea de fase transpuesta reproducen la ganancia y la relación "
            "delante/atrás publicadas en NEC-4 a 29 MHz. Es una comparación con un "
            "modelo publicado, no una medición. El modelo es sin pérdidas y no "
            "incluye balun, pérdida de línea, stub trasero, boom, mástil ni "
            "tolerancias de construcción."
        ),
    },
    "log_periodic.geometry_note": {
        Language.ENGLISH: (
            "Straight elements on a common boom; the dashed line is the transposed "
            "phase line. The rear element terminates the line and the front element "
            "is fed."
        ),
        Language.SPANISH: (
            "Elementos rectos sobre un boom común; la línea de trazos es la línea "
            "de fase transpuesta. El elemento trasero termina la línea y el frontal "
            "es la alimentación."
        ),
    },
    "cobweb.title": {
        Language.ENGLISH: "Cobweb Generator",
        Language.SPANISH: "Generador Cobweb",
    },
    "cobweb.bands": {
        Language.ENGLISH: "Bands",
        Language.SPANISH: "Bandas",
    },
    "cobweb.band": {
        Language.ENGLISH: "Band",
        Language.SPANISH: "Banda",
    },
    "cobweb.active_band": {
        Language.ENGLISH: "Active band (simulation)",
        Language.SPANISH: "Banda activa (simulación)",
    },
    "cobweb.half_length": {
        Language.ENGLISH: "Half-length per side",
        Language.SPANISH: "Media longitud por lado",
    },
    "cobweb.center_to_corner": {
        Language.ENGLISH: "Center to corner",
        Language.SPANISH: "Centro a esquina",
    },
    "cobweb.tip_gap": {
        Language.ENGLISH: "Tip gap",
        Language.SPANISH: "Separación de puntas",
    },
    "cobweb.feed_offset": {
        Language.ENGLISH: "Feed offset from center",
        Language.SPANISH: "Desplazamiento del feed desde el centro",
    },
    "cobweb.electrical_length_scale": {
        Language.ENGLISH: "Electrical length scale",
        Language.SPANISH: "Escala de longitud eléctrica",
    },
    "cobweb.per_side_lengths": {
        Language.ENGLISH: "Per-side lengths",
        Language.SPANISH: "Largos por lado",
    },
    "cobweb.load_g3txq": {
        Language.ENGLISH: "Load G3TXQ five-band table",
        Language.SPANISH: "Cargar tabla G3TXQ de cinco bandas",
    },
    "cobweb.geometry": {
        Language.ENGLISH: (
            "Physical element conductor {physical} {unit}; modeled conductor "
            "{total} {unit}; feed harness {harness} {unit}"
        ),
        Language.SPANISH: (
            "Conductor físico de elementos {physical} {unit}; conductor modelado "
            "{total} {unit}; arnés de alimentación {harness} {unit}"
        ),
    },
    "cobweb.band_geometry": {
        Language.ENGLISH: "{band}: side {side} {unit}, corner {center} {unit}, tip gap {gap} {unit}",
        Language.SPANISH: "{band}: lado {side} {unit}, esquina {center} {unit}, separación de puntas {gap} {unit}",
    },
    "cobweb.model_note": {
        Language.ENGLISH: (
            "The five nested dipoles share a compact feed harness at the balun. "
            "The harness is an installation approximation; the G3TXQ element "
            "lengths and corner dimensions remain the construction authority. "
            "The electrical length scale is a solver calibration to the published "
            "PVC-insulated wire; the 1:4 transformer is ideal and common-mode "
            "current is not modeled."
        ),
        Language.SPANISH: (
            "Los cinco dipolos anidados comparten un arnés de alimentación compacto "
            "en el balún. El arnés es una aproximación de instalación; los largos "
            "de elemento y dimensiones de esquina de G3TXQ siguen siendo la "
            "autoridad de construcción. La escala de longitud eléctrica es una "
            "calibración del solver para el hilo con aislamiento de PVC publicado; "
            "el transformador 1:4 es ideal y no se modela la corriente de modo común."
        ),
    },
    "cobweb.hint": {
        Language.ENGLISH: (
            "Start from the published G3TXQ table. Each band is a square dipole "
            "open at the left center and fed at the right center; verify the "
            "corner radius and tip gap before cutting wire."
        ),
        Language.SPANISH: (
            "Empezá con la tabla publicada de G3TXQ. Cada banda es un dipolo "
            "cuadrado abierto en el centro izquierdo y alimentado en el centro "
            "derecho; verificá el radio de esquina y la separación de puntas antes "
            "de cortar el hilo."
        ),
    },
    "cobweb.evidence": {
        Language.ENGLISH: (
            "Evidence B: G3TXQ published the five-band wire and corner table at "
            "25 ft, plus measured SWR bandwidths. Gain and inter-band coupling are "
            "not independently validated; the 20 m pattern comparison is a model, "
            "not a measurement."
        ),
        Language.SPANISH: (
            "Evidencia B: G3TXQ publicó la tabla de hilo y esquina de cinco bandas "
            "a 25 ft, además de los anchos de banda de ROE medidos. La ganancia y el "
            "acoplamiento entre bandas no están validados independientemente; la "
            "comparación de patrón de 20 m es un modelo, no una medición."
        ),
    },
    "flower_pot.title": {
        Language.ENGLISH: "Flower Pot Generator",
        Language.SPANISH: "Generador Flower Pot",
    },
    "flower_pot.top_length": {
        Language.ENGLISH: "Top cut length",
        Language.SPANISH: "Largo del corte superior",
    },
    "flower_pot.bottom_length": {
        Language.ENGLISH: "Bottom cut length",
        Language.SPANISH: "Largo del corte inferior",
    },
    "flower_pot.base_height": {
        Language.ENGLISH: "Feed height",
        Language.SPANISH: "Altura del feed",
    },
    "flower_pot.choke_height": {
        Language.ENGLISH: "Choke height",
        Language.SPANISH: "Altura del choke",
    },
    "flower_pot.lower_cut_height": {
        Language.ENGLISH: "Lower cut height",
        Language.SPANISH: "Altura del corte inferior",
    },
    "flower_pot.junction_height": {
        Language.ENGLISH: "Junction / NEC source height",
        Language.SPANISH: "Altura de la unión / fuente NEC",
    },
    "flower_pot.nec_source": {
        Language.ENGLISH: "NEC equivalent source",
        Language.SPANISH: "Fuente NEC equivalente",
    },
    "flower_pot.construction_factor": {
        Language.ENGLISH: "Construction factor",
        Language.SPANISH: "Factor de construcción",
    },
    "flower_pot.top_radius": {
        Language.ENGLISH: "Top conductor radius (mm)",
        Language.SPANISH: "Radio del conductor superior (mm)",
    },
    "flower_pot.bottom_radius": {
        Language.ENGLISH: "Bottom conductor radius (mm)",
        Language.SPANISH: "Radio del conductor inferior (mm)",
    },
    "flower_pot.electrical_total": {
        Language.ENGLISH: "Electrical total",
        Language.SPANISH: "Total eléctrico",
    },
    "flower_pot.electrical_lower_tip": {
        Language.ENGLISH: "Electrical lower tip",
        Language.SPANISH: "Punta eléctrica inferior",
    },
    "flower_pot.geometry": {
        Language.ENGLISH: (
            "Physical {physical} {unit} · electrical {electrical} {unit} · "
            "feed {feed} {unit} · choke {choke} {unit}"
        ),
        Language.SPANISH: (
            "Físico {physical} {unit} · eléctrico {electrical} {unit} · "
            "feed {feed} {unit} · choke {choke} {unit}"
        ),
    },
    "flower_pot.model_note": {
        Language.ENGLISH: (
            "Physical cuts drive construction. The feed is at the bottom of the "
            "choke; above it are the full-coax lower section and the center-only "
            "upper section. The solver uses a 1.087-scaled center-fed equivalent "
            "with its source at the junction, not at the physical feed."
        ),
        Language.SPANISH: (
            "Los cortes físicos definen la construcción. El feed está en el fondo "
            "del choke; arriba están el tramo inferior de coaxil completo y el "
            "superior de solo centro. El solver usa un equivalente centro-alimentado "
            "escalado por 1,087, con fuente en la unión, no en el feed físico."
        ),
    },
    "flower_pot.scene_note": {
        Language.ENGLISH: (
            "Feed at the bottom of the choke; the choke isolates the feedline below "
            "it from the full-coax lower arm and the center-only upper arm. Solid "
            "wires are the 1.087-scaled NEC equivalent with its source at the "
            "junction, not the physical feed. The choke is ideal and the electrical "
            "tail is model-only."
        ),
        Language.SPANISH: (
            "Feed en el fondo del choke; arriba están el brazo inferior de coaxil "
            "completo y el superior de solo centro. Los hilos sólidos son el "
            "equivalente NEC escalado por 1,087, con fuente en la unión, no en el "
            "feed físico. El choke es ideal y la cola eléctrica es solo del modelo."
        ),
    },
    "flower_pot.choke_inset": {
        Language.ENGLISH: "Choke detail · not to scale",
        Language.SPANISH: "Detalle del choke · no a escala",
    },
    "flower_pot.choke_note": {
        Language.ENGLISH: "choke: ideal, not modeled",
        Language.SPANISH: "choke: ideal, no modelado",
    },
    "flower_pot.hint": {
        Language.ENGLISH: (
            "The half-wave Flower Pot is a coax vertical. The physical feed is at "
            "the bottom of the choke; the choke isolates the feedline below it from "
            "the full-coax lower arm and the center-only upper arm. Enter the "
            "physical feed, choke, and cut lengths. The solver uses a center-fed "
            "equivalent at the junction."
        ),
        Language.SPANISH: (
            "El Flower Pot de media onda es una vertical de coaxil. El feed físico "
            "está en el fondo del choke; arriba están el brazo inferior de coaxil "
            "completo y el superior de solo centro. Ingresá feed, choke y cortes "
            "físicos. El solver usa un equivalente centro-alimentado en la unión."
        ),
    },
    "flower_pot.evidence": {
        Language.ENGLISH: (
            "Published 2 m and 6 m construction rows include the choke and physical "
            "cuts. The NEC equivalent applies a separate 1.087 scale at the arm "
            "junction; impedance, gain, bandwidth, and real choke behavior are not "
            "independently validated."
        ),
        Language.SPANISH: (
            "Las filas publicadas de 2 m y 6 m incluyen el choke y los cortes "
            "físicos. El equivalente NEC aplica una escala separada de 1,087 en la "
            "unión de brazos; impedancia, ganancia, ancho de banda y comportamiento "
            "real del choke no están validados independientemente."
        ),
    },
    "flower_pot.load_2m": {
        Language.ENGLISH: "Load 2 m published row (146 MHz)",
        Language.SPANISH: "Cargar fila publicada de 2 m (146 MHz)",
    },
    "flower_pot.load_2m_hint": {
        Language.ENGLISH: (
            "Sets 146 MHz, a 0.457 m top cut, a 0.447 m bottom cut, a 45 mm choke, "
            "and a 1.0 m feed height."
        ),
        Language.SPANISH: (
            "Configura 146 MHz, corte superior 0,457 m, corte inferior 0,447 m, "
            "choke de 45 mm y altura de feed 1,0 m."
        ),
    },
    "flower_pot.load_6m": {
        Language.ENGLISH: "Load 6 m published row (52.7 MHz)",
        Language.SPANISH: "Cargar fila publicada de 6 m (52,7 MHz)",
    },
    "flower_pot.load_6m_hint": {
        Language.ENGLISH: (
            "Sets 52.7 MHz, a 1.273 m top cut, a 1.245 m bottom cut, a 63 mm choke, "
            "and a 1.0 m feed height."
        ),
        Language.SPANISH: (
            "Configura 52,7 MHz, corte superior 1,273 m, corte inferior 1,245 m, "
            "choke de 63 mm y altura de feed 1,0 m."
        ),
    },
    "ringo.title": {
        Language.ENGLISH: "Ringo Generator",
        Language.SPANISH: "Generador Ringo",
    },
    "ringo.radiator_height": {
        Language.ENGLISH: "Radiator length",
        Language.SPANISH: "Largo del radiador",
    },
    "ringo.ring_diameter": {
        Language.ENGLISH: "Ring diameter",
        Language.SPANISH: "Diámetro del anillo",
    },
    "ringo.ring_height": {
        Language.ENGLISH: "Ring height",
        Language.SPANISH: "Altura del anillo",
    },
    "ringo.ring_sides": {
        Language.ENGLISH: "Ring sides",
        Language.SPANISH: "Lados del anillo",
    },
    "ringo.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "ringo.geometry": {
        Language.ENGLISH: "Length {height} {unit} · ring {ring} {unit}",
        Language.SPANISH: "Largo {height} {unit} · anillo {ring} {unit}",
    },
    "ringo.hint": {
        Language.ENGLISH: (
            "The Ringo is a vertical radiator with a horizontal matching ring "
            "at its base. The generated antenna is an editable first-class design."
        ),
        Language.SPANISH: (
            "El Ringo es un radiador vertical con un anillo horizontal de "
            "adaptación en la base. La antena generada es un diseño editable de primera clase."
        ),
    },
    "ringo.evidence": {
        Language.ENGLISH: (
            "Experimental generator: the Cushcraft AR-6 starting dimensions are "
            "published, but the simplified matching ring is not an exact "
            "electrical model and its impedance and pattern are not validated."
        ),
        Language.SPANISH: (
            "Generador experimental: las dimensiones iniciales de la Cushcraft "
            "AR-6 están publicadas, pero el anillo de adaptación simplificado no "
            "es un modelo eléctrico exacto y no se validan impedancia ni patrón."
        ),
    },
    "ringo.ar6_example": {
        Language.ENGLISH: "Load Cushcraft AR-6 dimensions (52 MHz)",
        Language.SPANISH: "Cargar dimensiones Cushcraft AR-6 (52 MHz)",
    },
    "ringo.ar6_example_hint": {
        Language.ENGLISH: (
            "Sets 52 MHz, 3.1 m overall length, and a 0.33 m ring. The ring is "
            "modeled at 0.05 m above the base, so the radiator is 3.05 m."
        ),
        Language.SPANISH: (
            "Configura 52 MHz, 3,1 m de largo total y un anillo de 0.33 m. El "
            "anillo se modela a 0.05 m de la base, por lo que el radiador mide "
            "3.05 m."
        ),
    },
    "j_pole.title": {
        Language.ENGLISH: "J-Pole / Slim-Jim Generator",
        Language.SPANISH: "Generador J Pole / Slim Jim",
    },
    "j_pole.radiator_height": {
        Language.ENGLISH: "Radiator length",
        Language.SPANISH: "Largo del radiador",
    },
    "j_pole.stub_length": {
        Language.ENGLISH: "Stub length",
        Language.SPANISH: "Longitud del stub",
    },
    "j_pole.spacing": {
        Language.ENGLISH: "Stub spacing",
        Language.SPANISH: "Separación del stub",
    },
    "j_pole.feed_offset": {
        Language.ENGLISH: "Feed offset from base",
        Language.SPANISH: "Offset de alimentación desde la base",
    },
    "j_pole.gap": {
        Language.ENGLISH: "Gap",
        Language.SPANISH: "Brecha",
    },
    "j_pole.base_height": {
        Language.ENGLISH: "Base height",
        Language.SPANISH: "Altura de la base",
    },
    "j_pole.folded": {
        Language.ENGLISH: "Folded (Slim Jim)",
        Language.SPANISH: "Plegada (Slim Jim)",
    },
    "j_pole.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "j_pole.geometry": {
        Language.ENGLISH: "{template} · length {height} {unit}",
        Language.SPANISH: "{template} · largo {height} {unit}",
    },
    "j_pole.hint": {
        Language.ENGLISH: (
            "The J Pole has a vertical radiator and a parallel stub. Enable "
            "Folded for a Slim-Jim geometry."
        ),
        Language.SPANISH: (
            "La J Pole tiene un radiador vertical y un stub paralelo. Activá "
            "Plegada para una geometría Slim Jim."
        ),
    },
    "j_pole.evidence": {
        Language.ENGLISH: (
            "Experimental generator: geometry is tested, but there is no "
            "independent numerical reference for this configuration."
        ),
        Language.SPANISH: (
            "Generador experimental: se prueba la geometría, pero no hay una "
            "referencia numérica independiente para esta configuración."
        ),
    },
    "trap_dipole.title": {
        Language.ENGLISH: "Trap Dipole Generator",
        Language.SPANISH: "Generador de dipolo con trampas",
    },
    "trap_dipole.low_band": {
        Language.ENGLISH: "Low-band frequency",
        Language.SPANISH: "Frecuencia de banda baja",
    },
    "trap_dipole.high_band": {
        Language.ENGLISH: "High-band frequency",
        Language.SPANISH: "Frecuencia de banda alta",
    },
    "trap_dipole.inner_length": {
        Language.ENGLISH: "Center section length",
        Language.SPANISH: "Longitud de la sección central",
    },
    "trap_dipole.outer_length": {
        Language.ENGLISH: "Outer section length (each side)",
        Language.SPANISH: "Longitud de la sección exterior (cada lado)",
    },
    "trap_dipole.starting_dimensions": {
        Language.ENGLISH: "Set starting dimensions from bands",
        Language.SPANISH: "Calcular dimensiones iniciales desde las bandas",
    },
    "trap_dipole.trap_frequency": {
        Language.ENGLISH: "Trap frequency",
        Language.SPANISH: "Frecuencia de la trampa",
    },
    "trap_dipole.trap_inductance": {
        Language.ENGLISH: "Trap inductance",
        Language.SPANISH: "Inductancia de la trampa",
    },
    "trap_dipole.trap_capacitance": {
        Language.ENGLISH: "Trap capacitance",
        Language.SPANISH: "Capacitancia de la trampa",
    },
    "trap_dipole.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "trap_dipole.geometry": {
        Language.ENGLISH: (
            "Total {total} {unit} · center {inner} {unit} · traps at {left}/{right} {unit}"
        ),
        Language.SPANISH: (
            "Total {total} {unit} · centro {inner} {unit} · trampas en {left}/{right} {unit}"
        ),
    },
    "trap_dipole.trap_below_high_band": {
        Language.ENGLISH: (
            "Trap frequency is below the high band; verify that the traps "
            "isolate the outer sections."
        ),
        Language.SPANISH: (
            "La frecuencia de la trampa está por debajo de la banda alta; "
            "verificá que las trampas aíslen las secciones exteriores."
        ),
    },
    "trap_dipole.hint": {
        Language.ENGLISH: (
            "Starting dimensions use the half-wave factors for both bands. The "
            "traps load the outer sections on the low band, so the total length "
            "usually needs to be shorter; tune it with the solver. Trap "
            "capacitance is calculated from the target frequency and inductance."
        ),
        Language.SPANISH: (
            "Las dimensiones iniciales usan los factores de media onda para "
            "ambas bandas. Las trampas cargan las secciones exteriores en la "
            "banda baja, así que la longitud total normalmente debe ser menor; "
            "sintonizala con el solver. La capacitancia de la trampa se calcula "
            "a partir de la frecuencia objetivo y la inductancia."
        ),
    },
    "trap_dipole.evidence": {
        Language.ENGLISH: (
            "Experimental template: geometry and parallel LC traps are tested, "
            "but there is no independent numerical reference for this trap dipole."
        ),
        Language.SPANISH: (
            "Plantilla experimental: se prueban la geometría y las trampas LC "
            "paralelas, pero no hay una referencia numérica independiente para "
            "este dipolo con trampas."
        ),
    },
    "t2fd.title": {
        Language.ENGLISH: "T2FD Generator",
        Language.SPANISH: "Generador T2FD",
    },
    "t2fd.lowest_frequency": {
        Language.ENGLISH: "Lowest design frequency",
        Language.SPANISH: "Frecuencia más baja de diseño",
    },
    "t2fd.highest_frequency": {
        Language.ENGLISH: "Highest design frequency",
        Language.SPANISH: "Frecuencia más alta de diseño",
    },
    "t2fd.length": {
        Language.ENGLISH: "Element length",
        Language.SPANISH: "Longitud de cada elemento",
    },
    "t2fd.spacing": {
        Language.ENGLISH: "Conductor spacing",
        Language.SPANISH: "Separación entre conductores",
    },
    "t2fd.starting_dimensions": {
        Language.ENGLISH: "Set starting dimensions from frequency",
        Language.SPANISH: "Calcular dimensiones iniciales desde la frecuencia",
    },
    "t2fd.termination": {
        Language.ENGLISH: "Termination resistance",
        Language.SPANISH: "Resistencia de terminación",
    },
    "t2fd.transformer": {
        Language.ENGLISH: "Feed transformer ratio",
        Language.SPANISH: "Relación del transformador de alimentación",
    },
    "t2fd.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "t2fd.geometry": {
        Language.ENGLISH: (
            "Band {low}-{high} MHz · element {length} {unit} · spacing "
            "{spacing} {unit} · termination {termination} Ω · {ratio}:1"
        ),
        Language.SPANISH: (
            "Banda {low}-{high} MHz · elemento {length} {unit} · separación "
            "{spacing} {unit} · terminación {termination} Ω · {ratio}:1"
        ),
    },
    "t2fd.band_order": {
        Language.ENGLISH: (
            "The highest design frequency must be above the lowest design frequency."
        ),
        Language.SPANISH: ("La frecuencia más alta de diseño debe ser mayor que la más baja."),
    },
    "t2fd.hint": {
        Language.ENGLISH: (
            "Starting dimensions follow Cebik's wide-long T2FD: about "
            "300/F(MHz) feet of span and 10/F(MHz) feet of spacing. The "
            "800 Ω termination and 16:1 transformer follow the commercial "
            "3-30 MHz B&W design. The resistor dissipates a significant part "
            "of the applied power; the model uses an ideal resistor, an ideal "
            "transformer, and no balun losses."
        ),
        Language.SPANISH: (
            "Las dimensiones iniciales siguen el T2FD ancho y largo de Cebik: "
            "aproximadamente 300/F(MHz) pies de longitud y 10/F(MHz) pies de "
            "separación. La terminación de 800 Ω y el transformador 16:1 "
            "siguen el diseño comercial B&W de 3-30 MHz. El resistor disipa "
            "una parte importante de la potencia aplicada; el modelo usa un "
            "resistor ideal, un transformador ideal y no incluye pérdidas del "
            "balun."
        ),
    },
    "t2fd.evidence": {
        Language.ENGLISH: (
            "Reference-backed starting dimensions (Cebik, W4RNL; Wikipedia "
            "and the B&W AC3-30 commercial design). No independent numerical "
            "reference is claimed for the ideal termination and transformer "
            "model."
        ),
        Language.SPANISH: (
            "Dimensiones iniciales con referencia (Cebik, W4RNL; Wikipedia y "
            "el diseño comercial B&W AC3-30). No se reclama una referencia "
            "numérica independiente para el modelo ideal de terminación y "
            "transformador."
        ),
    },
    "endfed.preset.endfed": {
        Language.ENGLISH: "End-fed half-wave (EFHW)",
        Language.SPANISH: "Media onda alimentada en el extremo (EFHW)",
    },
    "endfed.efhw_presets": {
        Language.ENGLISH: "EFHW band preset",
        Language.SPANISH: "Preset EFHW por banda",
    },
    "endfed.shortened_presets": {
        Language.ENGLISH: "Shortened EFHW reference",
        Language.SPANISH: "Referencia EFHW acortada",
    },
    "endfed.preset.shortened_80_10": {
        Language.ENGLISH: "80-10 m",
        Language.SPANISH: "80-10 m",
    },
    "endfed.preset.shortened_40_10": {
        Language.ENGLISH: "40-20-10 m",
        Language.SPANISH: "40-20-10 m",
    },
    "endfed.loading_coil": {
        Language.ENGLISH: "Loading coil",
        Language.SPANISH: "Bobina de carga",
    },
    "endfed.loading_coil_offset": {
        Language.ENGLISH: "Coil position from feed",
        Language.SPANISH: "Posición de la bobina desde la alimentación",
    },
    "endfed.loading_coil_inductance": {
        Language.ENGLISH: "Coil inductance",
        Language.SPANISH: "Inductancia de la bobina",
    },
    "endfed.loading_coil_resistance": {
        Language.ENGLISH: "Coil series resistance",
        Language.SPANISH: "Resistencia serie de la bobina",
    },
    "endfed.loading_coil_q": {
        Language.ENGLISH: "Coil Q at design frequency",
        Language.SPANISH: "Q de la bobina en la frecuencia de diseño",
    },
    "endfed.ideal_coil": {
        Language.ENGLISH: "ideal",
        Language.SPANISH: "ideal",
    },
    "endfed.preset.sloper": {
        Language.ENGLISH: "Sloper",
        Language.SPANISH: "Sloper",
    },
    "endfed.preset.random_wire": {
        Language.ENGLISH: "Random wire",
        Language.SPANISH: "Hilo aleatorio",
    },
    "endfed.sloper_title": {
        Language.ENGLISH: "Sloper Generator",
        Language.SPANISH: "Generador de sloper",
    },
    "endfed.random_wire_title": {
        Language.ENGLISH: "Random Wire Generator",
        Language.SPANISH: "Generador de hilo aleatorio",
    },
    "endfed.shortened_80_10_title": {
        Language.ENGLISH: "Shortened EFHW 80-10 m",
        Language.SPANISH: "EFHW acortada 80-10 m",
    },
    "endfed.shortened_40_10_title": {
        Language.ENGLISH: "Shortened EFHW 40-20-10 m",
        Language.SPANISH: "EFHW acortada 40-20-10 m",
    },
    "endfed.sloper_hint": {
        Language.ENGLISH: (
            "A half-wave wire sloping from a high feed point to a lower far end. "
            "The 49:1 transformer and counterpoise are application starting "
            "points; tune the length, slope, and matching with the solver."
        ),
        Language.SPANISH: (
            "Un hilo de media onda inclinado desde un punto de alimentación alto "
            "hacia un extremo más bajo. El transformador 49:1 y el contrapeso son "
            "puntos de partida; sintonizá la longitud, la inclinación y la "
            "adaptación con el solver."
        ),
    },
    "endfed.random_wire_hint": {
        Language.ENGLISH: (
            "A non-resonant end-fed wire with a 9:1 transformer and counterpoise. "
            "The 17 m length, transformer, and counterpoise are application "
            "starting points; tune them for your band and installation."
        ),
        Language.SPANISH: (
            "Un hilo no resonante alimentado en el extremo con transformador 9:1 "
            "y contrapeso. La longitud de 17 m, el transformador y el contrapeso "
            "son puntos de partida; sintonizalos para tu banda e instalación."
        ),
    },
    "endfed.shortened_80_10_hint": {
        Language.ENGLISH: (
            "Published shortened EFHW: 20.35 m lower section, 110 µH loading "
            "coil, 2.39 m top section, 49:1 transformer, and a 100 pF matching "
            "capacitor. The default is horizontal at 10 m; change the feed/end "
            "heights for a sloper, or enable the inverted-L bend for the published "
            "8 m vertical / about 15 m horizontal starting installation. The "
            "primary 100 pF shunt and 0.198 µH leakage starting value are modeled; "
            "the sharp bend, choke, ground, core loss, winding capacitance, and "
            "capacitor ESR are not independently validated."
        ),
        Language.SPANISH: (
            "EFHW acortada publicada: tramo inferior de 20,35 m, bobina de carga "
            "de 110 µH, tramo superior de 2,39 m, transformador 49:1 y capacitor "
            "de adaptación de 100 pF. El valor por defecto es horizontal a 10 m; "
            "cambiá las alturas de alimentación/extremo para un sloper, o "
            "habilitá el codo en L invertida para la instalación publicada de "
            "unos 8 m verticales y 15 m horizontales. Se modelan el shunt de "
            "100 pF en el primario y una fuga inicial de 0,198 µH; el codo recto, "
            "el choke, el suelo, las pérdidas del núcleo, la capacidad de los "
            "bobinados y el ESR del capacitor no están validados independientemente."
        ),
    },
    "endfed.shortened_40_10_hint": {
        Language.ENGLISH: (
            "Published shortened EFHW: 10.01 m lower section, 23 µH loading "
            "coil, 1.85 m top section, 49:1 transformer, and a 100 pF matching "
            "capacitor. The default is horizontal at 10 m; change the feed/end "
            "heights for a sloper, or enable the inverted-L bend. The primary "
            "100 pF shunt and 0.198 µH leakage starting value are modeled; the "
            "sharp bend, choke, ground, support geometry, core loss, winding "
            "capacitance, and capacitor ESR are not independently validated. "
            "CA4EMT documents a different 40-20-10 variant (34 µH, 1.6 m top, "
            "1:8); this preset follows the 23 µH/100 pF schematic."
        ),
        Language.SPANISH: (
            "EFHW acortada publicada: tramo inferior de 10,01 m, bobina de carga "
            "de 23 µH, tramo superior de 1,85 m, transformador 49:1 y capacitor "
            "de adaptación de 100 pF. El valor por defecto es horizontal a 10 m; "
            "cambiá las alturas de alimentación/extremo para un sloper, o "
            "habilitá el codo en L invertida. Se modelan el shunt de 100 pF en "
            "el primario y una fuga inicial de 0,198 µH; el codo recto, el "
            "choke, el suelo, la geometría de soporte, las pérdidas del núcleo, "
            "la capacidad de los bobinados y el ESR del capacitor no están "
            "validados independientemente. CA4EMT documenta otra variante de "
            "40-20-10 (34 µH, tramo superior de 1,6 m, 1:8); este preset sigue "
            "el esquema de 23 µH/100 pF."
        ),
    },
    "endfed.sloper_evidence": {
        Language.ENGLISH: (
            "Experimental preset: the geometry and matching are application "
            "starting points, with no independent numerical reference for this "
            "sloper."
        ),
        Language.SPANISH: (
            "Preset experimental: la geometría y la adaptación son puntos de "
            "partida, sin una referencia numérica independiente para este sloper."
        ),
    },
    "endfed.random_wire_evidence": {
        Language.ENGLISH: (
            "Experimental preset: the geometry and matching are application "
            "starting points, with no independent numerical reference for this "
            "random wire."
        ),
        Language.SPANISH: (
            "Preset experimental: la geometría y la adaptación son puntos de "
            "partida, sin una referencia numérica independiente para este hilo "
            "aleatorio."
        ),
    },
    "endfed.shortened_80_10_evidence": {
        Language.ENGLISH: (
            "Published starting dimensions from G0KYA, EA7EER, and G4WIF. "
            "The exact 110 µH / 20.35 m / 2.39 m geometry is reference-backed "
            "for construction only. The primary 100 pF shunt and 0.198 µH "
            "leakage starting estimate are modeled; the optional inverted-L bend "
            "uses a sharp 90° corner and is not independently validated. Core "
            "loss, winding capacitance, capacitor ESR, common-mode choke, ground, "
            "and installation are not modeled."
        ),
        Language.SPANISH: (
            "Dimensiones iniciales publicadas por G0KYA, EA7EER y G4WIF. La "
            "geometría exacta de 110 µH / 20,35 m / 2,39 m tiene referencia "
            "solo para la construcción. Se modelan el shunt de 100 pF en el "
            "primario y una fuga inicial de 0,198 µH; el codo opcional en L "
            "invertida usa una esquina recta de 90° y no está validado "
            "independientemente. Las pérdidas del núcleo, la capacidad de los "
            "bobinados, el ESR del capacitor, el choke de modo común, el suelo y "
            "la instalación no están modelados."
        ),
    },
    "endfed.shortened_40_10_evidence": {
        Language.ENGLISH: (
            "Published starting dimensions from the radioaficion / PA0EJH "
            "schematic: 23 µH / 10.01 m / 1.85 m. The primary 100 pF shunt and "
            "0.198 µH leakage starting estimate are modeled; the optional "
            "inverted-L bend is a sharp 90° corner with no independent reference. "
            "Core loss, winding capacitance, capacitor ESR, choke, ground, and "
            "installation are not modeled. CA4EMT documents a different 34 µH "
            "variant."
        ),
        Language.SPANISH: (
            "Dimensiones iniciales publicadas en el esquema de radioaficion / "
            "PA0EJH: 23 µH / 10,01 m / 1,85 m. Se modelan el shunt de 100 pF "
            "en el primario y una fuga inicial de 0,198 µH; el codo opcional en "
            "L invertida es una esquina recta de 90° sin referencia independiente. "
            "Las pérdidas del núcleo, la capacidad de los bobinados, el ESR del "
            "capacitor, el choke, el suelo y la instalación no están modelados. "
            "CA4EMT documenta otra variante de 34 µH."
        ),
    },
    "endfed.title": {
        Language.ENGLISH: "End-Fed Half-Wave (EFHW) Generator",
        Language.SPANISH: "Generador de media onda alimentada (EFHW)",
    },
    "endfed.feed_height": {
        Language.ENGLISH: "Feed height",
        Language.SPANISH: "Altura de alimentación",
    },
    "endfed.end_height": {
        Language.ENGLISH: "End height",
        Language.SPANISH: "Altura del extremo",
    },
    "endfed.bend_enabled": {
        Language.ENGLISH: "Inverted-L bend",
        Language.SPANISH: "Codo en L invertida",
    },
    "endfed.bend_vertical": {
        Language.ENGLISH: "Vertical section",
        Language.SPANISH: "Tramo vertical",
    },
    "endfed.bend_vertical_hint": {
        Language.ENGLISH: (
            "Conductor length from the feed up to the bend. The horizontal run is "
            "the remaining wire length. The published G0KYA installation uses about "
            "8 m vertical and 15 m horizontal."
        ),
        Language.SPANISH: (
            "Longitud de conductor desde la alimentación hasta el codo. El tramo "
            "horizontal es el resto de la longitud del hilo. La instalación publicada "
            "de G0KYA usa unos 8 m verticales y 15 m horizontales."
        ),
    },
    "endfed.bend_horizontal": {
        Language.ENGLISH: "Horizontal run",
        Language.SPANISH: "Tramo horizontal",
    },
    "endfed.bend_horizontal_none": {
        Language.ENGLISH: "Disabled; the wire stays straight or sloped.",
        Language.SPANISH: "Deshabilitado; el hilo queda recto o inclinado.",
    },
    "endfed.bend_horizontal_value": {
        Language.ENGLISH: "{horizontal} {unit} horizontal · top at {top} {unit}",
        Language.SPANISH: "{horizontal} {unit} horizontales · parte superior a {top} {unit}",
    },
    "endfed.bend_geometry": {
        Language.ENGLISH: (
            "feed {feed} {unit} · vertical {vertical} {unit} · horizontal "
            "{horizontal} {unit} · top {top_height} {unit} · counterpoise "
            "{counterpoise} · {ratio}:1"
        ),
        Language.SPANISH: (
            "alimentación {feed} {unit} · vertical {vertical} {unit} · horizontal "
            "{horizontal} {unit} · parte superior {top_height} {unit} · contrapeso "
            "{counterpoise} · {ratio}:1"
        ),
    },
    "endfed.loaded_bend_geometry": {
        Language.ENGLISH: (
            "feed {feed} {unit} · vertical {vertical} {unit} · horizontal "
            "{horizontal} {unit} · top {top_height} {unit} · coil {coil} {unit} · "
            "{inductance} µH · top section {top} {unit} · counterpoise "
            "{counterpoise} · {ratio}:1"
        ),
        Language.SPANISH: (
            "alimentación {feed} {unit} · vertical {vertical} {unit} · horizontal "
            "{horizontal} {unit} · parte superior {top_height} {unit} · bobina "
            "{coil} {unit} · {inductance} µH · tramo superior {top} {unit} · "
            "contrapeso {counterpoise} · {ratio}:1"
        ),
    },
    "endfed.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "endfed.geometry": {
        Language.ENGLISH: (
            "Feed {feed} {unit} · end {end} {unit} · counterpoise {counterpoise} · {ratio}:1"
        ),
        Language.SPANISH: (
            "Alimentación {feed} {unit} · extremo {end} {unit} · contrapeso "
            "{counterpoise} · {ratio}:1"
        ),
    },
    "endfed.feed_section_summary": {
        Language.ENGLISH: "feed section {value} {unit}",
        Language.SPANISH: "tramo de alimentación {value} {unit}",
    },
    "endfed.installation_return_summary": {
        Language.ENGLISH: "installation return {value} {unit} (proxy)",
        Language.SPANISH: "retorno de instalación {value} {unit} (proxy)",
    },
    "endfed.coax_shield_summary": {
        Language.ENGLISH: "coax shield {value} {unit} (wire approximation)",
        Language.SPANISH: "malla del coaxil {value} {unit} (aproximación de hilo)",
    },
    "endfed.loaded_geometry": {
        Language.ENGLISH: (
            "Feed {feed} {unit} · end {end} {unit} · coil at {coil} {unit} · "
            "{inductance} µH · top {top} {unit} · counterpoise {counterpoise} · "
            "{ratio}:1"
        ),
        Language.SPANISH: (
            "Alimentación {feed} {unit} · extremo {end} {unit} · bobina a "
            "{coil} {unit} · {inductance} µH · tramo superior {top} {unit} · "
            "contrapeso {counterpoise} · {ratio}:1"
        ),
    },
    "endfed.transformer_ratio": {
        Language.ENGLISH: "Transformer ratio",
        Language.SPANISH: "Relación del transformador",
    },
    "endfed.transformer_model": {
        Language.ENGLISH: "Transformer model",
        Language.SPANISH: "Modelo de transformador",
    },
    "endfed.transformer_model.ideal": {
        Language.ENGLISH: "Ideal ratio",
        Language.SPANISH: "Relación ideal",
    },
    "endfed.transformer_model.squash_practice_49_1": {
        Language.ENGLISH: "Measured 49:1 (Squash Practice)",
        Language.SPANISH: "49:1 medido (Squash Practice)",
    },
    "endfed.transformer_model_hint": {
        Language.ENGLISH: (
            "Ideal uses only the ratio. The measured 49:1 model uses the "
            "2xFT114-43, 5T/30T reference: 198 nH leakage, 2.7 pF secondary "
            "winding capacitance, and 25.8 µH magnetizing inductance. It is not "
            "your transformer."
        ),
        Language.SPANISH: (
            "La relación ideal usa solo el cociente. El modelo 49:1 medido usa "
            "la referencia 2xFT114-43, 5T/30T: 198 nH de fuga, 2,7 pF de "
            "capacidad de secundario y 25,8 µH de magnetización. No es tu "
            "transformador."
        ),
    },
    "endfed.transformer_loss_model": {
        Language.ENGLISH: "Transformer loss",
        Language.SPANISH: "Pérdida del transformador",
    },
    "endfed.transformer_loss_model.none": {
        Language.ENGLISH: "None (ideal)",
        Language.SPANISH: "Ninguna (ideal)",
    },
    "endfed.transformer_loss_model.squash_practice_49_1": {
        Language.ENGLISH: "Measured 49:1 (Squash Practice)",
        Language.SPANISH: "49:1 medido (Squash Practice)",
    },
    "endfed.transformer_loss_model_hint": {
        Language.ENGLISH: (
            "Optional measured loss table for the 2xFT114-43, 5T/30T reference: "
            "0.43/0.33/0.30/0.32 dB at the 80/40/20/10 m band centers. Values "
            "are interpolated in log frequency and clamped outside 3.75-28.5 MHz. "
            "It is a reference build, not a universal loss model."
        ),
        Language.SPANISH: (
            "Tabla de pérdidas medida opcional para la referencia 2xFT114-43, "
            "5T/30T: 0,43/0,33/0,30/0,32 dB en los centros de 80/40/20/10 m. Los "
            "valores se interpolan en frecuencia logarítmica y se recortan fuera "
            "de 3,75-28,5 MHz. Es una construcción de referencia, no un modelo "
            "universal de pérdidas."
        ),
    },
    "endfed.matching_capacitance": {
        Language.ENGLISH: "Matching capacitor (primary)",
        Language.SPANISH: "Capacitor de adaptación (primario)",
    },
    "endfed.matching_capacitance_hint": {
        Language.ENGLISH: (
            "Ideal shunt across the 49:1 primary. The shortened presets start at "
            "100 pF with 0.198 µH leakage; the standard EFHW starts at 0 pF and "
            "0 µH."
        ),
        Language.SPANISH: (
            "Shunt ideal en el primario 49:1. Los presets acortados arrancan con "
            "100 pF y 0,198 µH de fuga; el EFHW estándar arranca con 0 pF y 0 µH."
        ),
    },
    "endfed.transformer_leakage": {
        Language.ENGLISH: "Transformer leakage",
        Language.SPANISH: "Fuga del transformador",
    },
    "endfed.transformer_leakage_hint": {
        Language.ENGLISH: (
            "Primary leakage inductance. Shortened presets start at 0.198 µH, an "
            "estimate from a measured 49:1 transformer, not this exact build; the "
            "standard EFHW starts at 0. Edit it or use 0 for an ideal transformer."
        ),
        Language.SPANISH: (
            "Inductancia de fuga del primario. Los presets acortados arrancan con "
            "0,198 µH, una estimación de un transformador 49:1 medido, no de esta "
            "construcción; el EFHW estándar arranca en 0. Editalo o usá 0 para un "
            "transformador ideal."
        ),
    },
    "endfed.matching_summary": {
        Language.ENGLISH: "matching {capacitance} pF + {leakage} µH leakage",
        Language.SPANISH: "adaptación {capacitance} pF + {leakage} µH de fuga",
    },
    "endfed.matching_override": {
        Language.ENGLISH: (
            "Internal matching values are retained but inactive because the project "
            "matching network overrides them. Use Edit or Remove in Feed & matching."
        ),
        Language.SPANISH: (
            "Los valores de adaptación internos se retienen pero están inactivos "
            "porque la red de adaptación del proyecto los reemplaza. Usá Editar o "
            "Quitar en Alimentación y adaptación."
        ),
    },
    "endfed.return_path": {
        Language.ENGLISH: "Return path",
        Language.SPANISH: "Camino de retorno",
    },
    "endfed.return_path.auto": {
        Language.ENGLISH: "Automatic (legacy)",
        Language.SPANISH: "Automático (heredado)",
    },
    "endfed.return_path.installation_proxy": {
        Language.ENGLISH: "Installation proxy",
        Language.SPANISH: "Proxy de instalación",
    },
    "endfed.return_path.counterpoise": {
        Language.ENGLISH: "Counterpoise",
        Language.SPANISH: "Contrapeso",
    },
    "endfed.return_path.coax_shield": {
        Language.ENGLISH: "Coax shield",
        Language.SPANISH: "Malla del coaxil",
    },
    "endfed.return_path_hint": {
        Language.ENGLISH: (
            "Counterpoise and coax shield use the return length/height/azimuth "
            "fields. The coax shield is a wire approximation, not a common-mode "
            "choke model; the installation proxy is a numerical placeholder."
        ),
        Language.SPANISH: (
            "Contrapeso y malla del coaxil usan los campos de longitud/altura/"
            "azimut del retorno. La malla es una aproximación de hilo, no un "
            "modelo de choke de modo común; el proxy de instalación es un "
            "reemplazo numérico."
        ),
    },
    "endfed.return_path_length": {
        Language.ENGLISH: "Return path length",
        Language.SPANISH: "Longitud del camino de retorno",
    },
    "endfed.design_matching_network": {
        Language.ENGLISH: "Design-specific L-network",
        Language.SPANISH: "Red L específica del diseño",
    },
    "endfed.design_matching_network_hint": {
        Language.ENGLISH: (
            "Optional L-network on the primary side of the ideal transformer. "
            "A project matching network overrides it; the fixed internal unit is "
            "retained but not applied. Use either L or C in each branch."
        ),
        Language.SPANISH: (
            "Red L opcional en el primario del transformador ideal. Una red de "
            "proyecto la anula; la unidad interna fija se conserva pero no se "
            "aplica. Usá L o C en cada rama, no ambas."
        ),
    },
    "endfed.design_matching_auto": {
        Language.ENGLISH: "Design network from current result",
        Language.SPANISH: "Diseñar red desde el resultado actual",
    },
    "endfed.design_matching_loaded_q": {
        Language.ENGLISH: "Design Q (0 = auto)",
        Language.SPANISH: "Q de diseño (0 = automático)",
    },
    "endfed.design_matching_loaded_q_auto": {
        Language.ENGLISH: "Auto",
        Language.SPANISH: "Automático",
    },
    "endfed.design_matching_no_result": {
        Language.ENGLISH: (
            "Run a simulation first so the current feedpoint impedance is available."
        ),
        Language.SPANISH: (
            "Ejecutá una simulación primero para tener disponible la impedancia "
            "actual del punto de alimentación."
        ),
    },
    "endfed.design_matching_no_solution": {
        Language.ENGLISH: (
            "No lossless matching-network solution exists for this load at the "
            "current frequency and design Q. Check the load, transformer ratio, "
            "and design Q."
        ),
        Language.SPANISH: (
            "No existe una solución de red de adaptación sin pérdidas para esta "
            "carga en la frecuencia y el Q de diseño actuales. Revisá la carga, "
            "la relación del transformador y el Q de diseño."
        ),
    },
    "endfed.design_matching_populated": {
        Language.ENGLISH: (
            "Matching-network values populated from the current result. Review "
            "them before applying the design."
        ),
        Language.SPANISH: (
            "Valores de la red de adaptación cargados desde el resultado actual. "
            "Revisalos antes de aplicar el diseño."
        ),
    },
    "endfed.design_matching_shunt_at_input": {
        Language.ENGLISH: "Shunt element on the input side",
        Language.SPANISH: "Elemento paralelo del lado de entrada",
    },
    "endfed.design_matching_series_l": {
        Language.ENGLISH: "Series inductance",
        Language.SPANISH: "Inductancia serie",
    },
    "endfed.design_matching_series_c": {
        Language.ENGLISH: "Series capacitance",
        Language.SPANISH: "Capacidad serie",
    },
    "endfed.design_matching_shunt_l": {
        Language.ENGLISH: "Shunt inductance",
        Language.SPANISH: "Inductancia paralelo",
    },
    "endfed.design_matching_shunt_c": {
        Language.ENGLISH: "Shunt capacitance",
        Language.SPANISH: "Capacidad paralelo",
    },
    "endfed.design_matching_input_shunt_l": {
        Language.ENGLISH: "Input shunt inductance",
        Language.SPANISH: "Inductancia paralelo de entrada",
    },
    "endfed.design_matching_input_shunt_c": {
        Language.ENGLISH: "Input shunt capacitance",
        Language.SPANISH: "Capacidad paralelo de entrada",
    },
    "endfed.design_matching_output_shunt_l": {
        Language.ENGLISH: "Output shunt inductance",
        Language.SPANISH: "Inductancia paralelo de salida",
    },
    "endfed.design_matching_output_shunt_c": {
        Language.ENGLISH: "Output shunt capacitance",
        Language.SPANISH: "Capacidad paralelo de salida",
    },
    "endfed.design_matching_input_series_l": {
        Language.ENGLISH: "Input series inductance",
        Language.SPANISH: "Inductancia serie de entrada",
    },
    "endfed.design_matching_input_series_c": {
        Language.ENGLISH: "Input series capacitance",
        Language.SPANISH: "Capacidad serie de entrada",
    },
    "endfed.design_matching_output_series_l": {
        Language.ENGLISH: "Output series inductance",
        Language.SPANISH: "Inductancia serie de salida",
    },
    "endfed.design_matching_output_series_c": {
        Language.ENGLISH: "Output series capacitance",
        Language.SPANISH: "Capacidad serie de salida",
    },
    "endfed.design_matching_topology": {
        Language.ENGLISH: "Topology",
        Language.SPANISH: "Topología",
    },
    "endfed.design_matching_topology.l": {
        Language.ENGLISH: "L",
        Language.SPANISH: "L",
    },
    "endfed.design_matching_topology.pi": {
        Language.ENGLISH: "Pi",
        Language.SPANISH: "Pi",
    },
    "endfed.design_matching_topology.t": {
        Language.ENGLISH: "T",
        Language.SPANISH: "T",
    },
    "endfed.common_mode_choke": {
        Language.ENGLISH: "Feedpoint common-mode choke",
        Language.SPANISH: "Choke de modo común en el punto de alimentación",
    },
    "endfed.common_mode_choke_hint": {
        Language.ENGLISH: (
            "Optional measured series R/X of a choke installed at the feedpoint, "
            "in series with the coax shield. This is not a shack-end choke or a "
            "shield-transfer-impedance model. Enter the source of the measurement."
        ),
        Language.SPANISH: (
            "R/X en serie medidas opcionalmente para un choke instalado en el punto "
            "de alimentación, en serie con la malla del coaxil. No es un choke en el "
            "extremo del shack ni un modelo de impedancia de transferencia de la "
            "malla. Indicá la fuente de la medición."
        ),
    },
    "endfed.common_mode_choke_resistance": {
        Language.ENGLISH: "Series R",
        Language.SPANISH: "R en serie",
    },
    "endfed.common_mode_choke_reactance": {
        Language.ENGLISH: "Series X",
        Language.SPANISH: "X en serie",
    },
    "endfed.common_mode_choke_frequency": {
        Language.ENGLISH: "Measured at",
        Language.SPANISH: "Medida en",
    },
    "endfed.common_mode_choke_source": {
        Language.ENGLISH: "Measurement source",
        Language.SPANISH: "Fuente de la medición",
    },
    "endfed.common_mode_choke_source_placeholder": {
        Language.ENGLISH: "e.g. VNA measurement of my choke",
        Language.SPANISH: "p. ej. medición con VNA de mi choke",
    },
    "endfed.counterpoise_enabled": {
        Language.ENGLISH: "Use counterpoise",
        Language.SPANISH: "Usar contrapeso",
    },
    "endfed.feed_section": {
        Language.ENGLISH: "Fixed feed section",
        Language.SPANISH: "Tramo de alimentación fijo",
    },
    "endfed.feed_section_hint": {
        Language.ENGLISH: (
            "Modeling partition at the start of the same wire; it stabilizes the "
            "NEC end-fed source. Do not cut a separate conductor."
        ),
        Language.SPANISH: (
            "Partición de modelo al inicio del mismo hilo; estabiliza la fuente "
            "NEC alimentada en el extremo. No cortar un conductor separado."
        ),
    },
    "endfed.installation_return": {
        Language.ENGLISH: "Installation return (proxy)",
        Language.SPANISH: "Retorno de instalación (proxy)",
    },
    "endfed.installation_return_hint": {
        Language.ENGLISH: (
            "A short return models the unavoidable coax/mast/earth path. It is "
            "not a physical radial; the real coax routing dominates the SWR. "
            "Use a real counterpoise when available."
        ),
        Language.SPANISH: (
            "Un retorno corto modela el camino inevitable del coaxil/mástil/"
            "tierra. No es una radial física; el ruteo real del coaxil domina la "
            "ROE. Usá un contrapeso real cuando esté disponible."
        ),
    },
    "endfed.warning.feed_section": {
        Language.ENGLISH: ("No fixed feed section: the end-fed source is segmentation-sensitive."),
        Language.SPANISH: (
            "Sin tramo de alimentación fijo: la fuente alimentada en el extremo es "
            "sensible a la segmentación."
        ),
    },
    "endfed.warning.return": {
        Language.ENGLISH: (
            "No counterpoise or installation return: feedpoint impedance depends "
            "on the coax/mast/earth path."
        ),
        Language.SPANISH: (
            "Sin contrapeso ni retorno de instalación: la impedancia de entrada "
            "depende del camino del coaxil/mástil/tierra."
        ),
    },
    "endfed.warning.convergence_40_10": {
        Language.ENGLISH: (
            "The 40-20-10 m preset remains R/X-sensitive at the standard "
            "convergence check. Treat absolute SWR as informational and verify "
            "the installed antenna with a VNA."
        ),
        Language.SPANISH: (
            "El preset 40-20-10 m sigue siendo sensible a R/X en la verificación "
            "de convergencia estándar. Tratá la ROE absoluta como informativa y "
            "verificá la antena instalada con un VNA."
        ),
    },
    "endfed.warning.return_proxy": {
        Language.ENGLISH: (
            "The shortened EFHW uses a 0.10 m installation-return proxy, not a "
            "physical counterpoise. Absolute SWR is informational; the real "
            "coax/mast/earth path dominates it."
        ),
        Language.SPANISH: (
            "La EFHW acortada usa un retorno de instalación proxy de 0,10 m, no "
            "un contrapeso físico. La ROE absoluta es informativa; el camino real "
            "del coaxil/mástil/tierra la domina."
        ),
    },
    "endfed.warning.return_coax_shield": {
        Language.ENGLISH: (
            "The coax shield is modeled as a straight wire return. A feedpoint "
            "choke can be added as a measured series R/X, but shack-end placement, "
            "shield transfer impedance, and the real cable route are not included; "
            "absolute SWR is informational."
        ),
        Language.SPANISH: (
            "La malla del coaxil se modela como un hilo recto de retorno. Se puede "
            "agregar un choke en el punto de alimentación como R/X medidas en "
            "serie, pero no se incluyen su ubicación en el extremo del shack, la "
            "impedancia de transferencia de la malla ni el recorrido real del "
            "cable; la ROE absoluta es informativa."
        ),
    },
    "endfed.warning.choke_frequency": {
        Language.ENGLISH: (
            "The common-mode choke R/X were measured at a different frequency than "
            "the design. Re-measure at the design frequency or treat the result as "
            "an extrapolation."
        ),
        Language.SPANISH: (
            "La R/X del choke de modo común se midieron a una frecuencia distinta "
            "de la de diseño. Volvé a medir en la frecuencia de diseño o tratá el "
            "resultado como extrapolación."
        ),
    },
    "endfed.warning.choke_reactive": {
        Language.ENGLISH: (
            "The common-mode choke is predominantly reactive. Its reactance can "
            "cancel the shield reactance and increase common-mode current; a "
            "resistive choke is safer. This is a model warning, not a measurement."
        ),
        Language.SPANISH: (
            "El choke de modo común es predominantemente reactivo. Su reactancia "
            "puede cancelar la reactancia de la malla y aumentar la corriente de "
            "modo común; un choke resistivo es más seguro. Es una advertencia del "
            "modelo, no una medición."
        ),
    },
    "endfed.warning.matching_leakage": {
        Language.ENGLISH: (
            "Primary matching capacitor without transformer leakage: set a "
            "measured leakage or treat the capacitor as experimental."
        ),
        Language.SPANISH: (
            "Capacitor de adaptación en el primario sin fuga del transformador: "
            "ingresá una fuga medida o tratá el capacitor como experimental."
        ),
    },
    "endfed.convergence_check": {
        Language.ENGLISH: "Check convergence",
        Language.SPANISH: "Verificar convergencia",
    },
    "endfed.convergence_running": {
        Language.ENGLISH: "Checking segment convergence...",
        Language.SPANISH: "Verificando convergencia de segmentos...",
    },
    "endfed.convergence_converged": {
        Language.ENGLISH: ("Converged: R, X and SWR are stable across segment counts."),
        Language.SPANISH: ("Convergido: R, X y la ROE son estables entre segmentaciones."),
    },
    "endfed.convergence_unresolved": {
        Language.ENGLISH: (
            "Not converged: the absolute SWR is segmentation-sensitive; verify with a VNA."
        ),
        Language.SPANISH: (
            "No convergido: la ROE absoluta es sensible a la segmentación; verificá con VNA."
        ),
    },
    "endfed.convergence_impedance_converged": {
        Language.ENGLISH: ("Impedance converged: R and X are stable across segment counts."),
        Language.SPANISH: ("Impedancia convergida: R y X son estables entre segmentaciones."),
    },
    "endfed.convergence_impedance_unresolved": {
        Language.ENGLISH: ("Not converged: R or X changes with segmentation."),
        Language.SPANISH: ("No convergida: R o X cambian con la segmentación."),
    },
    "endfed.convergence_result": {
        Language.ENGLISH: (
            "{status}\n{points}\nSWR spread {swr_spread:.3f} · R spread "
            "{resistance_spread:.1%} · X spread {reactance_spread:.2f} Ω"
        ),
        Language.SPANISH: (
            "{status}\n{points}\nDispersión de ROE {swr_spread:.3f} · R "
            "{resistance_spread:.1%} · X {reactance_spread:.2f} Ω"
        ),
    },
    "endfed.convergence_result_impedance": {
        Language.ENGLISH: (
            "{status}\n{points}\nR spread {resistance_spread:.2f} Ω · X "
            "spread {reactance_spread:.2f} Ω\nSWR is informational; the "
            "matching unit is not fully modeled."
        ),
        Language.SPANISH: (
            "{status}\n{points}\nDispersión de R {resistance_spread:.2f} Ω · X "
            "{reactance_spread:.2f} Ω\nLa ROE es informativa; la unidad de "
            "adaptación no está completamente modelada."
        ),
    },
    "endfed.convergence_matching_note": {
        Language.ENGLISH: (
            "The primary 100 pF shunt and leakage estimate are modeled, but "
            "core loss, capacitor ESR, winding capacitance, and the exact "
            "transformer are not; use the R/X stability and verify the absolute "
            "SWR with a VNA."
        ),
        Language.SPANISH: (
            "Se modelan el shunt de 100 pF en el primario y la fuga estimada, "
            "pero no las pérdidas del núcleo, el ESR del capacitor, la capacidad "
            "de los bobinados ni el transformador exacto; usá la estabilidad de "
            "R/X y verificá la ROE absoluta con un VNA."
        ),
    },
    "endfed.counterpoise_length": {
        Language.ENGLISH: "Counterpoise length (0 = none)",
        Language.SPANISH: "Longitud del contrapeso (0 = ninguno)",
    },
    "endfed.counterpoise_height": {
        Language.ENGLISH: "Counterpoise height",
        Language.SPANISH: "Altura del contrapeso",
    },
    "endfed.counterpoise_azimuth": {
        Language.ENGLISH: "Counterpoise azimuth",
        Language.SPANISH: "Azimut del contrapeso",
    },
    "endfed.hint": {
        Language.ENGLISH: (
            "The wire is fed at one end. The EFHW band buttons load the published "
            "ARRL 40/20/10 m lengths and a 49:1 transformer, plus a 0.05λ "
            "counterpoise starting point. The optional counterpoise is modeled as "
            "a drop plus a horizontal wire. The transformer ratio is an ideal "
            "post-processing step: 49:1 means the antenna-side impedance is "
            "divided by 49 for the reported impedance and SWR."
        ),
        Language.SPANISH: (
            "El hilo se alimenta en un extremo. Los botones EFHW cargan las "
            "longitudes publicadas de ARRL para 40/20/10 m y un transformador "
            "49:1, más un contrapeso inicial de 0,05λ. El contrapeso opcional se "
            "modela como una bajada más un tramo horizontal. La relación del "
            "transformador es un post-proceso ideal: 49:1 significa que la "
            "impedancia del lado de la antena se divide por 49 para la "
            "impedancia y la ROE informadas."
        ),
    },
    "endfed.evidence": {
        Language.ENGLISH: (
            "The EFHW preset uses the published ARRL 66/33/16 ft radiator "
            "lengths and 49:1 transformer ratio. The counterpoise, installation, "
            "and edited geometry remain starting points, not independently "
            "validated impedance predictions."
        ),
        Language.SPANISH: (
            "El preset EFHW usa las longitudes publicadas de ARRL de 66/33/16 ft "
            "y una relación de transformador 49:1. El contrapeso, la instalación "
            "y la geometría editada siguen siendo puntos de partida, no "
            "predicciones de impedancia validadas independientemente."
        ),
    },
    "fan.title": {
        Language.ENGLISH: "Fan Dipole Generator",
        Language.SPANISH: "Generador de dipolo ventilador",
    },
    "fan.length": {
        Language.ENGLISH: "Element length",
        Language.SPANISH: "Longitud del elemento",
    },
    "fan.included_angle": {
        Language.ENGLISH: "Included angle",
        Language.SPANISH: "Ángulo incluido",
    },
    "fan.apex_height": {
        Language.ENGLISH: "Apex height",
        Language.SPANISH: "Altura del vértice",
    },
    "fan.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "fan.add_element": {
        Language.ENGLISH: "Add pair",
        Language.SPANISH: "Agregar par",
    },
    "fan.remove_element": {
        Language.ENGLISH: "Remove pair",
        Language.SPANISH: "Quitar par",
    },
    "fan.geometry": {
        Language.ENGLISH: "{count} pairs · apex {height} {unit}",
        Language.SPANISH: "{count} pares · vértice {height} {unit}",
    },
    "fan.hint": {
        Language.ENGLISH: (
            "Each row is one center-fed dipole pair sharing the apex. "
            "The generated antenna is an editable first-class design."
        ),
        Language.SPANISH: (
            "Cada fila es un par de dipolos con alimentación central que comparte "
            "el vértice. La antena generada es un diseño editable de primera clase."
        ),
    },
    "fan.evidence": {
        Language.ENGLISH: (
            "Experimental generator: geometry is tested, but there is no "
            "independent numerical reference for this configuration."
        ),
        Language.SPANISH: (
            "Generador experimental: se prueba la geometría, pero no hay una "
            "referencia numérica independiente para esta configuración."
        ),
    },
    "moxon.title": {
        Language.ENGLISH: "Moxon Generator",
        Language.SPANISH: "Generador Moxon",
    },
    "moxon.width": {
        Language.ENGLISH: "Element width",
        Language.SPANISH: "Ancho del elemento",
    },
    "moxon.depth": {
        Language.ENGLISH: "Element spacing",
        Language.SPANISH: "Separación entre elementos",
    },
    "moxon.reflector_tip": {
        Language.ENGLISH: "Reflector tip",
        Language.SPANISH: "Punta del reflector",
    },
    "moxon.driven_tip": {
        Language.ENGLISH: "Driven tip",
        Language.SPANISH: "Punta del elemento alimentado",
    },
    "moxon.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "moxon.geometry": {
        Language.ENGLISH: "Tip gap {gap} {unit}",
        Language.SPANISH: "Separación de puntas {gap} {unit}",
    },
    "moxon.reference_preset": {
        Language.ENGLISH: "Load 20 m reference scaled to current frequency",
        Language.SPANISH: "Cargar referencia de 20 m escalada a la frecuencia actual",
    },
    "moxon.frequency_mismatch": {
        Language.ENGLISH: (
            "The rectangle width is {wavelength_ratio} lambda at the current "
            "design frequency. The geometry and design frequency disagree. "
            "Use Load 20 m reference scaled to current frequency to rebuild "
            "the starting dimensions; edited geometry is never rescaled "
            "automatically."
        ),
        Language.SPANISH: (
            "El ancho del rectángulo es {wavelength_ratio} lambda en la "
            "frecuencia de diseño actual. La geometría y la frecuencia de "
            "diseño no coinciden. Usá Cargar referencia de 20 m escalada a la "
            "frecuencia actual para reconstruir las dimensiones iniciales; la "
            "geometría editada nunca se reescala automáticamente."
        ),
    },
    "moxon.polarization_hint": {
        Language.ENGLISH: (
            "Vertical polarization puts the whole rectangle in a vertical "
            "plane. Height is the boom centerline and must clear the rectangle."
        ),
        Language.SPANISH: (
            "La polarización vertical ubica todo el rectángulo en un plano "
            "vertical. La altura es la línea central del boom y debe dejar "
            "libre el rectángulo."
        ),
    },
    "moxon.clearance_warning": {
        Language.ENGLISH: (
            "A vertical Moxon needs a boom center height greater than {height} "
            "{unit} so the rectangle stays above ground."
        ),
        Language.SPANISH: (
            "Un Moxon vertical necesita una altura de centro del boom mayor "
            "que {height} {unit} para que el rectángulo quede sobre el suelo."
        ),
    },
    "moxon.constraint.positive": {
        Language.ENGLISH: "Moxon dimensions must be positive ({actual:.4g}).",
        Language.SPANISH: "Las dimensiones del Moxon deben ser positivas ({actual:.4g}).",
    },
    "moxon.constraint.gap_positive": {
        Language.ENGLISH: ("The Moxon tip lengths must leave a positive gap ({actual:.4g} m)."),
        Language.SPANISH: (
            "Las longitudes de las puntas del Moxon deben dejar una separación "
            "positiva ({actual:.4g} m)."
        ),
    },
    "moxon.constraint.gap_clearance": {
        Language.ENGLISH: (
            "The Moxon gap ({actual:.4g} m) must exceed the conductor diameter ({minimum:.4g} m)."
        ),
        Language.SPANISH: (
            "La separación del Moxon ({actual:.4g} m) debe superar el diámetro del "
            "conductor ({minimum:.4g} m)."
        ),
    },
    "moxon.constraint.gap_wavelength": {
        Language.ENGLISH: (
            "The Moxon gap/lambda ratio ({actual:.4g}) must be between {minimum:.4g} "
            "and {maximum:.4g}."
        ),
        Language.SPANISH: (
            "La relación separación/longitud de onda del Moxon ({actual:.4g}) debe "
            "estar entre {minimum:.4g} y {maximum:.4g}."
        ),
    },
    "moxon.constraint.gap_depth": {
        Language.ENGLISH: (
            "The Moxon gap/depth ratio ({actual:.4g}) must be between {minimum:.4g} "
            "and {maximum:.4g}."
        ),
        Language.SPANISH: (
            "La relación separación/profundidad del Moxon ({actual:.4g}) debe estar "
            "entre {minimum:.4g} y {maximum:.4g}."
        ),
    },
    "moxon.constraint.gap_width": {
        Language.ENGLISH: (
            "The Moxon gap/width ratio ({actual:.4g}) must be between {minimum:.4g} "
            "and {maximum:.4g}."
        ),
        Language.SPANISH: (
            "La relación separación/ancho del Moxon ({actual:.4g}) debe estar entre "
            "{minimum:.4g} y {maximum:.4g}."
        ),
    },
    "moxon.constraint.width_depth": {
        Language.ENGLISH: (
            "The Moxon width/depth ratio ({actual:.4g}) must be between "
            "{minimum:.4g} and {maximum:.4g}."
        ),
        Language.SPANISH: (
            "La relación ancho/profundidad del Moxon ({actual:.4g}) debe estar entre "
            "{minimum:.4g} y {maximum:.4g}."
        ),
    },
    "moxon.constraint.reflector_tip_depth": {
        Language.ENGLISH: (
            "The Moxon reflector-tip/depth ratio ({actual:.4g}) must be between "
            "{minimum:.4g} and {maximum:.4g}."
        ),
        Language.SPANISH: (
            "La relación punta del reflector/profundidad del Moxon ({actual:.4g}) "
            "debe estar entre {minimum:.4g} y {maximum:.4g}."
        ),
    },
    "moxon.constraint.driven_tip_depth": {
        Language.ENGLISH: (
            "The Moxon driven-tip/depth ratio ({actual:.4g}) must be between "
            "{minimum:.4g} and {maximum:.4g}."
        ),
        Language.SPANISH: (
            "La relación punta del excitado/profundidad del Moxon ({actual:.4g}) "
            "debe estar entre {minimum:.4g} y {maximum:.4g}."
        ),
    },
    "moxon.constraint.tips_sum_depth": {
        Language.ENGLISH: (
            "The Moxon tip-sum/depth ratio ({actual:.4g}) must be between "
            "{minimum:.4g} and {maximum:.4g}."
        ),
        Language.SPANISH: (
            "La relación suma de puntas/profundidad del Moxon ({actual:.4g}) debe "
            "estar entre {minimum:.4g} y {maximum:.4g}."
        ),
    },
    "moxon.hint": {
        Language.ENGLISH: (
            "The generator starts at 28.500 MHz with the published Cebik 20 m "
            "wire dimensions scaled to that frequency. It creates a reflector and "
            "driven element with bent tips. Vertical polarization puts the whole "
            "rectangle in a vertical plane with a horizontal boom. The reference "
            "preset rescales those dimensions to the current frequency and keeps the "
            "current height, ground, wire radius, and polarization."
        ),
        Language.SPANISH: (
            "El generador empieza en 28,500 MHz con las dimensiones publicadas de "
            "Cebik para alambre de 20 m escaladas a esa frecuencia. Crea un reflector "
            "y un elemento alimentado con puntas dobladas. La polarización vertical "
            "ubica todo el rectángulo en un plano vertical con el boom horizontal. El "
            "preset de referencia vuelve a escalar esas dimensiones a la frecuencia "
            "actual y conserva la altura, el ground, el radio de hilo y la "
            "polarización actuales."
        ),
    },
    "moxon.evidence": {
        Language.ENGLISH: (
            "The exact 14.17 MHz Cebik 20 m wire dimensions are reference-backed. "
            "The 28.500 MHz editor default is scaled from that reference and is a "
            "heuristic starting point. Dimensions scaled to another frequency or "
            "edited are also a heuristic, not an independent reference."
        ),
        Language.SPANISH: (
            "Las dimensiones exactas de Cebik para alambre de 20 m a 14,17 MHz "
            "tienen referencia publicada. El valor inicial del editor a 28,500 MHz "
            "está escalado desde esa referencia y es un punto de partida heurístico. "
            "Las dimensiones escaladas a otra frecuencia o editadas también son "
            "heurísticas, no una referencia independiente."
        ),
    },
    "ocfd.title": {
        Language.ENGLISH: "Off-Center-Fed Dipole Generator",
        Language.SPANISH: "Generador de dipolo con alimentación descentrada",
    },
    "ocfd.feed_offset": {
        Language.ENGLISH: "Feed offset",
        Language.SPANISH: "Desplazamiento de alimentación",
    },
    "ocfd.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "ocfd.geometry": {
        Language.ENGLISH: "Feed at {offset} {unit} from the start · total {total} {unit}",
        Language.SPANISH: "Alimentación a {offset} {unit} del inicio · total {total} {unit}",
    },
    "ocfd.transformer_ratio": {
        Language.ENGLISH: "Transformer ratio",
        Language.SPANISH: "Relación del transformador",
    },
    "ocfd.transformer_hint": {
        Language.ENGLISH: (
            "Ideal feed transformer. 4.0 is the common OCFD 4:1 balun; "
            "set 1.0 to see the raw antenna impedance."
        ),
        Language.SPANISH: (
            "Transformador de alimentación ideal. 4.0 es el balún 4:1 habitual "
            "del OCFD; poné 1.0 para ver la impedancia cruda de la antena."
        ),
    },
    "ocfd.hint": {
        Language.ENGLISH: (
            "The generator creates one horizontal wire with an offset feed. "
            "The generated antenna is an editable custom-wire design."
        ),
        Language.SPANISH: (
            "El generador crea un hilo horizontal con alimentación descentrada. "
            "La antena generada es un diseño de hilos editable."
        ),
    },
    "ocfd.evidence": {
        Language.ENGLISH: (
            "Experimental generator: geometry and scaling are tested, but there "
            "is no independent numerical reference for this configuration."
        ),
        Language.SPANISH: (
            "Generador experimental: se prueban geometría y escalado, pero no "
            "hay una referencia numérica independiente para esta configuración."
        ),
    },
    "vertical.title": {
        Language.ENGLISH: "Vertical Generator",
        Language.SPANISH: "Generador de vertical",
    },
    "vertical.height": {
        Language.ENGLISH: "Radiator length",
        Language.SPANISH: "Largo del radiador",
    },
    "vertical.base_height": {
        Language.ENGLISH: "Base height",
        Language.SPANISH: "Altura de la base",
    },
    "vertical.radial_system": {
        Language.ENGLISH: "Radial system",
        Language.SPANISH: "Sistema de radiales",
    },
    "vertical.radial_system_hint": {
        Language.ENGLISH: (
            "Starting presets only. They set the base/radial-plane height, "
            "radial count, and radial length; the numeric fields stay editable."
        ),
        Language.SPANISH: (
            "Solo presets de inicio. Ajustan la altura de base/plano de "
            "radiales, la cantidad y la longitud; los campos numéricos siguen "
            "siendo editables."
        ),
    },
    "vertical.top_hat_wire_count": {
        Language.ENGLISH: "Top-hat wire count",
        Language.SPANISH: "Cantidad de hilos del sombrero",
    },
    "vertical.radial_count": {
        Language.ENGLISH: "Radial count",
        Language.SPANISH: "Cantidad de radiales",
    },
    "vertical.radial_length": {
        Language.ENGLISH: "Radial length",
        Language.SPANISH: "Longitud de radiales",
    },
    "vertical.radial_angle": {
        Language.ENGLISH: "First radial angle",
        Language.SPANISH: "Ángulo del primer radial",
    },
    "vertical.radial_droop": {
        Language.ENGLISH: "Radial droop",
        Language.SPANISH: "Inclinación de los radiales",
    },
    "vertical.radial_tip_height": {
        Language.ENGLISH: "Radial tip height",
        Language.SPANISH: "Altura de las puntas de los radiales",
    },
    "vertical.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "vertical.geometry": {
        Language.ENGLISH: "Top height {top} {unit} · {count} radials",
        Language.SPANISH: "Altura superior {top} {unit} · {count} radiales",
    },
    "vertical.loading_coil": {
        Language.ENGLISH: "Loading coil",
        Language.SPANISH: "Bobina de carga",
    },
    "vertical.loading_coil_enabled": {
        Language.ENGLISH: "Use loading coil",
        Language.SPANISH: "Usar bobina de carga",
    },
    "vertical.loading_coil_offset": {
        Language.ENGLISH: "Coil height above base",
        Language.SPANISH: "Altura de la bobina sobre la base",
    },
    "vertical.loading_coil_inductance": {
        Language.ENGLISH: "Inductance",
        Language.SPANISH: "Inductancia",
    },
    "vertical.loading_coil_q": {
        Language.ENGLISH: "Coil Q",
        Language.SPANISH: "Q de la bobina",
    },
    "vertical.loading_coil_q_hint": {
        Language.ENGLISH: (
            "Q is derived from the coil reactance and series resistance. "
            "Enter 0 for an ideal lossless coil."
        ),
        Language.SPANISH: (
            "La Q se deriva de la reactancia de la bobina y la resistencia "
            "serie. Ingresá 0 para una bobina ideal sin pérdidas."
        ),
    },
    "vertical.loading_coil_resistance": {
        Language.ENGLISH: "Coil resistance",
        Language.SPANISH: "Resistencia de la bobina",
    },
    "vertical.top_hat": {
        Language.ENGLISH: "Capacitive top hat",
        Language.SPANISH: "Sombrero capacitivo",
    },
    "vertical.top_hat_enabled": {
        Language.ENGLISH: "Enable top hat",
        Language.SPANISH: "Habilitar sombrero capacitivo",
    },
    "vertical.top_hat_radius": {
        Language.ENGLISH: "Hat radius",
        Language.SPANISH: "Radio del sombrero",
    },
    "vertical.top_hat_wires": {
        Language.ENGLISH: "Hat wires",
        Language.SPANISH: "Hilos del sombrero",
    },
    "vertical.loading_coil_summary": {
        Language.ENGLISH: "Series {inductance} µH at {offset} {unit} · R {resistance} Ω",
        Language.SPANISH: "Serie {inductance} µH a {offset} {unit} · R {resistance} Ω",
    },
    "vertical.hint": {
        Language.ENGLISH: (
            "The radiator is fed at its base. Radials use their physical length; "
            "a droop lowers the tips without shortening the wire. Over finite "
            "ground use at least 0.25 m to avoid numerical instability close to "
            "the soil."
        ),
        Language.SPANISH: (
            "El radiador se alimenta en la base. Los radiales usan su longitud "
            "física; una inclinación baja las puntas sin acortar el hilo. Sobre "
            "suelo finito usá al menos 0.25 m para evitar inestabilidad numérica "
            "cerca del suelo."
        ),
    },
    "vertical.evidence": {
        Language.ENGLISH: (
            "Experimental generator: geometry and radial topology are tested, "
            "but there is no independent numerical reference for this configuration."
        ),
        Language.SPANISH: (
            "Generador experimental: se prueban geometría y topología de radiales, "
            "pero no hay una referencia numérica independiente para esta configuración."
        ),
    },
    "vertical.mobile_title": {
        Language.ENGLISH: "Loaded vertical / mobile whip generator",
        Language.SPANISH: "Generador de vertical cargada / whip móvil",
    },
    "vertical.mobile_hint": {
        Language.ENGLISH: (
            "A short vertical with a series loading coil. The mobile preset uses "
            "a small radial plane as a simplified counterpoise; it does not model "
            "a vehicle body. The coil values are application starting points: "
            "tune the inductance and position with the solver."
        ),
        Language.SPANISH: (
            "Una vertical corta con bobina de carga en serie. El preset móvil usa "
            "un plano de radiales pequeño como contrapeso simplificado; no modela "
            "la carrocería de un vehículo. Los valores de la bobina son puntos de "
            "partida: sintonizá la inductancia y la posición con el solver."
        ),
    },
    "vertical.mobile_evidence": {
        Language.ENGLISH: (
            "Starting dimensions: only the published 102 in / 14.1 MHz example is "
            "reference-backed. Coil Q, ground, and the installation are not "
            "modeled; other loaded verticals remain experimental."
        ),
        Language.SPANISH: (
            "Dimensiones de partida: solo el ejemplo publicado de 102 in / "
            "14.1 MHz tiene referencia. No se modelan la Q de la bobina, el suelo "
            "ni la instalación; otras verticales cargadas siguen siendo "
            "experimentales."
        ),
    },
    "vertical.mobile_example": {
        Language.ENGLISH: "Load 102 in example (14.1 MHz)",
        Language.SPANISH: "Cargar ejemplo de 102 in (14,1 MHz)",
    },
    "vertical.mobile_example_hint": {
        Language.ENGLISH: (
            "Sets 14.1 MHz, a 102 in whip, and a 4.511 µH base loading coil. "
            "Coil Q, ground, and the installation are not modeled."
        ),
        Language.SPANISH: (
            "Configura 14.1 MHz, un whip de 102 in y una bobina de carga de "
            "4.511 µH en la base. No se modelan la Q de la bobina, el suelo ni "
            "la instalación."
        ),
    },
    "inverted_v.apex_height": {
        Language.ENGLISH: "Apex height",
        Language.SPANISH: "Altura del vértice",
    },
    "inverted_v.leg_length": {
        Language.ENGLISH: "Leg length",
        Language.SPANISH: "Longitud de cada rama",
    },
    "inverted_v.included_angle": {
        Language.ENGLISH: "Included angle",
        Language.SPANISH: "Ángulo incluido",
    },
    "inverted_v.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "inverted_v.geometry": {
        Language.ENGLISH: "Horizontal span {span} {unit} · end height {end} {unit}",
        Language.SPANISH: "Ancho horizontal {span} {unit} · altura de puntas {end} {unit}",
    },
    "inverted_v.hint": {
        Language.ENGLISH: (
            "The generator creates two sloping wires with a center feed at the "
            "apex. The generated antenna is an editable custom-wire design."
        ),
        Language.SPANISH: (
            "El generador crea dos hilos inclinados con alimentación central en "
            "el vértice. La antena generada es un diseño de hilos editable."
        ),
    },
    "inverted_v.evidence": {
        Language.ENGLISH: (
            "Experimental generator: geometry and scaling are tested, but there "
            "is no independent numerical reference for this configuration."
        ),
        Language.SPANISH: (
            "Generador experimental: se prueban geometría y escalado, pero no "
            "hay una referencia numérica independiente para esta configuración."
        ),
    },
    "yagi.element": {
        Language.ENGLISH: "Element",
        Language.SPANISH: "Elemento",
    },
    "yagi.position": {
        Language.ENGLISH: "Boom position",
        Language.SPANISH: "Posición en el boom",
    },
    "yagi.length": {
        Language.ENGLISH: "Element length",
        Language.SPANISH: "Longitud del elemento",
    },
    "yagi.radius": {
        Language.ENGLISH: "Element radius",
        Language.SPANISH: "Radio del elemento",
    },
    "yagi.taper_length": {
        Language.ENGLISH: "Tapered tip length (0 = straight)",
        Language.SPANISH: "Longitud de punta cónica (0 = recto)",
    },
    "yagi.mast_diameter": {
        Language.ENGLISH: "Mast diameter",
        Language.SPANISH: "Diámetro del mástil",
    },
    "yagi.mast_offset": {
        Language.ENGLISH: "Mast offset",
        Language.SPANISH: "Separación del mástil",
    },
    "yagi.guy_count": {
        Language.ENGLISH: "Guy wires",
        Language.SPANISH: "Vientos",
    },
    "yagi.guy_anchor": {
        Language.ENGLISH: "Guy anchor radius",
        Language.SPANISH: "Radio de anclaje de vientos",
    },
    "yagi.guy_diameter": {
        Language.ENGLISH: "Guy wire diameter",
        Language.SPANISH: "Diámetro de vientos",
    },
    "yagi.taper_radius": {
        Language.ENGLISH: "Tapered tip radius",
        Language.SPANISH: "Radio de punta cónica",
    },
    "yagi.taper_geometry": {
        Language.ENGLISH: "tips {length} {unit} at {radius} {radius_unit}",
        Language.SPANISH: "puntas {length} {unit} a {radius} {radius_unit}",
    },
    "yagi.taper_note": {
        Language.ENGLISH: "tapered tips: {length}; tip radius {radius}",
        Language.SPANISH: "puntas cónicas: {length}; radio de punta {radius}",
    },
    "yagi.taper_summary": {
        Language.ENGLISH: "Tapered tips",
        Language.SPANISH: "Puntas cónicas",
    },
    "yagi.boom_note": {
        Language.ENGLISH: (
            "Element lengths are physical tip-to-tip dimensions. A boom-mounting "
            "correction is not modeled; use published or measured lengths when "
            "the boom diameter and clamps matter."
        ),
        Language.SPANISH: (
            "Las longitudes son de punta a punta. No se modela una corrección de "
            "montaje sobre el boom; usá longitudes publicadas o medidas cuando el "
            "diámetro del boom y las abrazaderas importen."
        ),
    },
    "yagi.add_element": {
        Language.ENGLISH: "Add element",
        Language.SPANISH: "Agregar elemento",
    },
    "yagi.remove_element": {
        Language.ENGLISH: "Remove element",
        Language.SPANISH: "Quitar elemento",
    },
    "yagi.nbs_preset": {
        Language.ENGLISH: "Load NBS 5-element preset",
        Language.SPANISH: "Cargar preset NBS de 5 elementos",
    },
    "yagi.driven": {
        Language.ENGLISH: "Driven element",
        Language.SPANISH: "Elemento alimentado",
    },
    "yagi.frequency_mismatch": {
        Language.ENGLISH: (
            "Element dimensions do not match the current frequency. Use the "
            "NBS 5-element preset or Estimate Dimensions to rebuild the Yagi; "
            "edited geometry is never rescaled automatically."
        ),
        Language.SPANISH: (
            "Las dimensiones de los elementos no coinciden con la frecuencia "
            "actual. Usá el preset NBS de 5 elementos o Estimar dimensiones "
            "para regenerar la Yagi; la geometría editada nunca se reescala "
            "automáticamente."
        ),
    },
    "yagi.geometry": {
        Language.ENGLISH: "{count} elements · boom {boom} {unit}",
        Language.SPANISH: "{count} elementos · boom {boom} {unit}",
    },
    "yagi.folded_driven": {
        Language.ENGLISH: "Folded driven element",
        Language.SPANISH: "Elemento alimentado plegado",
    },
    "yagi.match_type": {
        Language.ENGLISH: "Feed match",
        Language.SPANISH: "Adaptación de alimentación",
    },
    "yagi.match_none": {
        Language.ENGLISH: "None",
        Language.SPANISH: "Ninguna",
    },
    "yagi.match_beta_hairpin": {
        Language.ENGLISH: "Beta / hairpin",
        Language.SPANISH: "Beta / horquilla",
    },
    "yagi.match_gamma": {
        Language.ENGLISH: "Gamma (experimental)",
        Language.SPANISH: "Adaptación gamma (experimental)",
    },
    "yagi.match_length": {
        Language.ENGLISH: "Hairpin length",
        Language.SPANISH: "Longitud de horquilla",
    },
    "yagi.match_spacing": {
        Language.ENGLISH: "Hairpin spacing",
        Language.SPANISH: "Separación de horquilla",
    },
    "yagi.gamma_rod_length": {
        Language.ENGLISH: "Gamma rod length",
        Language.SPANISH: "Longitud de la varilla gamma",
    },
    "yagi.gamma_spacing": {
        Language.ENGLISH: "Gamma spacing",
        Language.SPANISH: "Separación gamma",
    },
    "yagi.match_rod_diameter": {
        Language.ENGLISH: "Gamma rod diameter",
        Language.SPANISH: "Diámetro de la varilla gamma",
    },
    "yagi.match_capacitance": {
        Language.ENGLISH: "Series capacitor",
        Language.SPANISH: "Capacitor serie",
    },
    "yagi.match_geometry": {
        Language.ENGLISH: "beta/hairpin · length {length} {unit} · spacing {spacing} {unit}",
        Language.SPANISH: "beta/horquilla · longitud {length} {unit} · separación {spacing} {unit}",
    },
    "yagi.gamma_geometry": {
        Language.ENGLISH: (
            "gamma · rod {length} {unit} · spacing {spacing} {unit} · "
            "diameter {diameter} {unit} · capacitor {capacitance} pF"
        ),
        Language.SPANISH: (
            "gamma · varilla {length} {unit} · separación {spacing} {unit} · "
            "diámetro {diameter} {unit} · capacitor {capacitance} pF"
        ),
    },
    "yagi.match_clearance_warning": {
        Language.ENGLISH: (
            "Hairpin length and spacing must be greater than twice the driven-element "
            "radius (minimum {minimum} {unit}); otherwise the conductors overlap."
        ),
        Language.SPANISH: (
            "La longitud y la separación de la horquilla deben superar el doble del "
            "radio del elemento alimentado (mínimo {minimum} {unit}); de lo contrario "
            "los conductores se superponen."
        ),
    },
    "yagi.gamma_length_warning": {
        Language.ENGLISH: (
            "Gamma rod length must be shorter than half the driven element "
            "(maximum {maximum} {unit}); the rod would pass the driven-element center."
        ),
        Language.SPANISH: (
            "La longitud de la varilla gamma debe ser menor que la mitad del elemento "
            "alimentado (máximo {maximum} {unit}); la varilla pasaría el centro del "
            "elemento alimentado."
        ),
    },
    "yagi.gamma_spacing_warning": {
        Language.ENGLISH: (
            "Gamma spacing must exceed the driven-element and gamma-rod radii sum "
            "(minimum {minimum} {unit}); otherwise the conductors overlap."
        ),
        Language.SPANISH: (
            "La separación gamma debe superar la suma de los radios del elemento "
            "alimentado y de la varilla gamma (mínimo {minimum} {unit}); de lo "
            "contrario los conductores se superponen."
        ),
    },
    "yagi.taper_match_warning": {
        Language.ENGLISH: (
            "Tapered elements cannot be combined with a beta/hairpin or gamma match; "
            "set the taper length to zero or clear the match."
        ),
        Language.SPANISH: (
            "Los elementos con punta cónica no se pueden combinar con adaptación "
            "beta/hairpin ni gamma; poné la longitud de la punta en cero o quitá la "
            "adaptación."
        ),
    },
    "yagi.fold_spacing_clearance": {
        Language.ENGLISH: (
            "Fold spacing must be greater than twice the driven-element radius "
            "(minimum {minimum} {unit}); otherwise the conductors overlap."
        ),
        Language.SPANISH: (
            "La separación del plegado debe superar el doble del radio del elemento "
            "alimentado (mínimo {minimum} {unit}); de lo contrario los conductores se "
            "superponen."
        ),
    },
    "yagi.match_hint": {
        Language.ENGLISH: (
            "Feed match: none, a shorted beta/hairpin stub across the driven-element "
            "gap, or an experimental gamma match (MoMWire-only; no measured reference). "
            "Use the equivalent L/Pi/T matching network with the default nec2c solver."
        ),
        Language.SPANISH: (
            "Adaptación de alimentación: ninguna, una horquilla beta/hairpin "
            "cortocircuitada sobre el gap del elemento alimentado o una adaptación "
            "gamma experimental (solo MoMWire; sin referencia medida). Usá la red "
            "equivalente L/Pi/T con el solver predeterminado nec2c."
        ),
    },
    "yagi.gamma_note": {
        Language.ENGLISH: (
            "Experimental gamma match (MoMWire-only): coax center feeds the gamma rod "
            "through the series capacitor; shield returns to the driven-element center; "
            "the far connector shorts the rod to the driven element. No measured gamma "
            "reference; nec2c rejects gamma designs, so use the equivalent L/Pi/T "
            "matching network with the default solver."
        ),
        Language.SPANISH: (
            "Adaptación gamma experimental (solo MoMWire): el centro del coaxil alimenta "
            "la varilla gamma mediante el capacitor serie; la malla retorna al centro "
            "del elemento alimentado; el conector lejano cortocircuita la varilla con el "
            "elemento alimentado. No hay referencia gamma medida; nec2c rechaza los "
            "diseños gamma, así que usá la red equivalente L/Pi/T con el solver "
            "predeterminado."
        ),
    },
    "yagi.gamma_scene_summary": {
        Language.ENGLISH: (
            "gamma match (experimental, MoMWire-only, no measured reference) · "
            "rod {rod} · spacing {spacing} · diameter {diameter} · "
            "capacitor {capacitance} pF"
        ),
        Language.SPANISH: (
            "adaptación gamma (experimental, solo MoMWire, sin referencia medida) · "
            "varilla {rod} · separación {spacing} · diámetro {diameter} · "
            "capacitor {capacitance} pF"
        ),
    },
    "yagi.gamma_scene_note": {
        Language.ENGLISH: (
            "Gamma match is experimental (MoMWire-only) with no measured reference; "
            "the far connector shorts the rod to the driven element. Use the "
            "equivalent L/Pi/T matching network for nec2c."
        ),
        Language.SPANISH: (
            "La adaptación gamma es experimental (solo MoMWire) y no tiene referencia "
            "medida; el conector lejano cortocircuita la varilla con el elemento "
            "alimentado. Usá la red equivalente L/Pi/T para nec2c."
        ),
    },
    "yagi.fold_spacing": {
        Language.ENGLISH: "Fold spacing",
        Language.SPANISH: "Separación del plegado",
    },
    "yagi.folded_geometry": {
        Language.ENGLISH: "folded driven · spacing {spacing} {unit}",
        Language.SPANISH: "alimentado plegado · separación {spacing} {unit}",
    },
    "yagi.transformer_geometry": {
        Language.ENGLISH: "feed transformer {ratio}:1",
        Language.SPANISH: "transformador de alimentación {ratio}:1",
    },
    "yagi.folded_stack_hint": {
        Language.ENGLISH: (
            "Adds a second driven conductor and two end connectors on every level. "
            "The driven element length stays the same; spacing changes the feed "
            "impedance. In Wilkinson mode, set the per-level transformer or matching "
            "network; the other feed modes use the feed network."
        ),
        Language.SPANISH: (
            "Agrega un segundo conductor alimentado y dos conectores de extremo en "
            "cada nivel. El largo del elemento alimentado no cambia; la separación "
            "cambia la impedancia de alimentación. En modo Wilkinson, configurá el "
            "transformador o el matching por nivel; los demás modos usan la red de "
            "alimentación."
        ),
    },
    "yagi.folded_hint": {
        Language.ENGLISH: (
            "Adds a second driven conductor and two end connectors. The driven "
            "element length stays the same; spacing changes the feed impedance. "
            "A 4:1 transformer is the typical starting point; use 1.0 with a "
            "beta/hairpin match."
        ),
        Language.SPANISH: (
            "Agrega un segundo conductor alimentado y dos conectores de extremo. "
            "La longitud del elemento alimentado no cambia; la separación cambia "
            "la impedancia de alimentación. Un transformador 4:1 es el punto de "
            "partida típico; usá 1.0 con un beta/hairpin."
        ),
    },
    "yagi.polarization_hint": {
        Language.ENGLISH: (
            "Vertical polarization keeps the boom horizontal and rotates the "
            "elements around it. Height is the boom centerline."
        ),
        Language.SPANISH: (
            "La polarización vertical mantiene el boom horizontal y gira los "
            "elementos alrededor de él. La altura es la línea central del boom."
        ),
    },
    "yagi.clearance_warning": {
        Language.ENGLISH: (
            "Vertical elements need a boom center height greater than {height} "
            "{unit} so the longest element stays above ground."
        ),
        Language.SPANISH: (
            "Los elementos verticales necesitan una altura de centro del boom "
            "mayor que {height} {unit} para que el elemento más largo quede "
            "sobre el suelo."
        ),
    },
    "yagi.hint": {
        Language.ENGLISH: (
            "The editor starts at 145.000 MHz with the NBS five-element preset "
            "scaled from its published 50.1 MHz reference. Positions and lengths "
            "are editable. Polarization rotates the elements around a horizontal "
            "boom. The generated antenna is an editable custom-wire design."
        ),
        Language.SPANISH: (
            "El editor empieza en 145,000 MHz con el preset NBS de cinco elementos "
            "escalado desde su referencia publicada de 50,1 MHz. Las posiciones y "
            "longitudes son editables. La polarización gira los elementos alrededor "
            "de un boom horizontal. La antena generada es un diseño de hilos "
            "personalizado editable."
        ),
    },
    "yagi.evidence": {
        Language.ENGLISH: (
            "NBS TN-688 preset: 5 elements, 0.8 wavelength, 9.2 dBd reference "
            "gain. The published reference is at 50.1 MHz; the 145.000 MHz editor "
            "default is scaled from it and is a heuristic starting point. Modified "
            "geometries are experimental and have no external reference. The folded "
            "driven element changes feed impedance and has no independent impedance "
            "reference. The experimental MoMWire-only gamma match is B for the "
            "Cebik published comparator and C for the product geometry/optimizer; "
            "there is no measured gamma reference or accuracy claim."
        ),
        Language.SPANISH: (
            "Preset NBS TN-688: 5 elementos, 0.8 longitud de onda, ganancia de "
            "referencia 9.2 dBd. La referencia publicada es a 50,1 MHz; el valor "
            "inicial del editor a 145,000 MHz está escalado desde ella y es un punto "
            "de partida heurístico. Las geometrías modificadas son experimentales y "
            "no tienen referencia externa. El elemento alimentado plegado cambia la "
            "impedancia de alimentación y no tiene referencia independiente de "
            "impedancia. La adaptación gamma experimental solo MoMWire es B para el "
            "comparador publicado de Cebik y C para la geometría/optimizador del "
            "producto; no hay referencia gamma medida ni declaración de exactitud."
        ),
    },
    "loaded_dipole.constraint.offset": {
        Language.ENGLISH: "The link offset must not exceed half the total length.",
        Language.SPANISH: "El offset del enlace no debe superar la mitad de la longitud total.",
    },
    "quagi.title": {
        Language.ENGLISH: "Quagi Generator",
        Language.SPANISH: "Generador de Quagi",
    },
    "quagi.preset": {
        Language.ENGLISH: "Reference geometry",
        Language.SPANISH: "Geometría de referencia",
    },
    "quagi.preset.wb4wen_7_2m": {
        Language.ENGLISH: "2 m WB4WEN 7-element (146 MHz)",
        Language.SPANISH: "2 m WB4WEN 7 elementos (146 MHz)",
    },
    "quagi.preset.wb4wen_8_2m": {
        Language.ENGLISH: "2 m WB4WEN 8-element (146 MHz)",
        Language.SPANISH: "2 m WB4WEN 8 elementos (146 MHz)",
    },
    "quagi.preset.arrl_7_2m": {
        Language.ENGLISH: "2 m ARRL Handbook 7-element (146 MHz)",
        Language.SPANISH: "2 m ARRL Handbook 7 elementos (146 MHz)",
    },
    "quagi.preset.n6nb_8_2m_144_5": {
        Language.ENGLISH: "2 m N6NB 8-element (144.5 MHz)",
        Language.SPANISH: "2 m N6NB 8 elementos (144,5 MHz)",
    },
    "quagi.preset.n6nb_8_2m_147": {
        Language.ENGLISH: "2 m N6NB 8-element (147 MHz)",
        Language.SPANISH: "2 m N6NB 8 elementos (147 MHz)",
    },
    "quagi.preset.arrl_15_70cm": {
        Language.ENGLISH: "70 cm ARRL 15-element (432 MHz)",
        Language.SPANISH: "70 cm ARRL 15 elementos (432 MHz)",
    },
    "quagi.reflector_side": {
        Language.ENGLISH: "Reflector loop side",
        Language.SPANISH: "Lado del lazo reflector",
    },
    "quagi.driven_side": {
        Language.ENGLISH: "Driven loop side",
        Language.SPANISH: "Lado del lazo excitado",
    },
    "quagi.driven_position": {
        Language.ENGLISH: "Driven spacing",
        Language.SPANISH: "Separación del lazo excitado",
    },
    "quagi.loop_radius": {
        Language.ENGLISH: "Loop wire radius",
        Language.SPANISH: "Radio del hilo del lazo",
    },
    "quagi.director_radius": {
        Language.ENGLISH: "Director radius",
        Language.SPANISH: "Radio del director",
    },
    "quagi.directors": {
        Language.ENGLISH: "Directors",
        Language.SPANISH: "Directores",
    },
    "quagi.director": {
        Language.ENGLISH: "Director",
        Language.SPANISH: "Director",
    },
    "quagi.position": {
        Language.ENGLISH: "Boom position",
        Language.SPANISH: "Posición en el boom",
    },
    "quagi.length": {
        Language.ENGLISH: "Length",
        Language.SPANISH: "Largo",
    },
    "quagi.add_director": {
        Language.ENGLISH: "Add director",
        Language.SPANISH: "Agregar director",
    },
    "quagi.remove_director": {
        Language.ENGLISH: "Remove director",
        Language.SPANISH: "Quitar director",
    },
    "quagi.load_reference": {
        Language.ENGLISH: "Load reference geometry",
        Language.SPANISH: "Cargar geometría de referencia",
    },
    "quagi.geometry": {
        Language.ENGLISH: (
            "{elements} elements · driven loop {driven} {unit} · boom {boom} {unit} · "
            "height {height} {unit}"
        ),
        Language.SPANISH: (
            "{elements} elementos · lazo excitado {driven} {unit} · boom {boom} {unit} · "
            "altura {height} {unit}"
        ),
    },
    "quagi.hint": {
        Language.ENGLISH: (
            "Start from a published WB4WEN/Cebik or N6NB Quagi reference on a "
            "nonconductive boom. The driven square loop is fed directly at its "
            "bottom center for horizontal polarization or side center for vertical "
            "polarization; boom, spreaders, gamma/Tee match, balun, and feed line "
            "are not modeled."
        ),
        Language.SPANISH: (
            "Empezá con una referencia publicada WB4WEN/Cebik o N6NB sobre un boom "
            "no conductor. El lazo excitado cuadrado se alimenta directamente en el "
            "centro inferior para polarización horizontal o en el centro lateral para "
            "vertical; no se modelan el boom, los separadores, la adaptación gamma/T, "
            "el balun ni la línea de alimentación."
        ),
    },
    "quagi.evidence": {
        Language.ENGLISH: (
            "Evidence A/B: N6NB reports measured 12-13 dBd for the 8-element model and "
            "14-15 dBd for the 15-element model; Cebik/ARRL publish the exact 2 m and "
            "70 cm geometries and modeled SWR/F/B trends. The applied geometry must "
            "match those conditions; edited or scaled geometry is a starting point."
        ),
        Language.SPANISH: (
            "Evidencia A/B: N6NB informa 12-13 dBd medidos para el modelo de 8 "
            "elementos y 14-15 dBd para el de 15; Cebik/ARRL publican las geometrías "
            "exactas de 2 m y 70 cm y tendencias modeladas de ROE/relación frente-espalda. "
            "La geometría aplicada debe coincidir con esas condiciones; la editada o "
            "escalada es un punto de partida."
        ),
    },
    "quagi.geometry_note": {
        Language.ENGLISH: (
            "Square loop reflector and driven element with linear directors on a "
            "nonconductive boom. Feed at the driven-loop bottom or side midpoint; "
            "boom, spreaders, gamma/Tee match, balun, and feed line are not modeled."
        ),
        Language.SPANISH: (
            "Lazo cuadrado reflector y excitado con directores lineales sobre un boom "
            "no conductor. Alimentación en el centro inferior o lateral del lazo "
            "excitado; no se modelan boom, separadores, adaptación gamma/T, balun ni línea."
        ),
    },
    "phased_beam.title": {
        Language.ENGLISH: "Phased Beam Generator",
        Language.SPANISH: "Generador de haz fasificado",
    },
    "phased_beam.variant": {
        Language.ENGLISH: "Variant",
        Language.SPANISH: "Variante",
    },
    "phased_beam.variant.zl_special": {
        Language.ENGLISH: "ZL Special (single phase line)",
        Language.SPANISH: "ZL Special (línea de fase única)",
    },
    "phased_beam.variant.hb9cv": {
        Language.ENGLISH: "HB9CV (ideal sources; match not modeled)",
        Language.SPANISH: "HB9CV (fuentes ideales; adaptación no modelada)",
    },
    "phased_beam.preset": {
        Language.ENGLISH: "Reference geometry",
        Language.SPANISH: "Geometría de referencia",
    },
    "phased_beam.preset.zl_special_10m": {
        Language.ENGLISH: "10 m ZL Special (Cebik 28.5 MHz)",
        Language.SPANISH: "10 m ZL Special (Cebik 28,5 MHz)",
    },
    "phased_beam.preset.hb9cv_10m": {
        Language.ENGLISH: "10 m HB9CV (Rothammels/Cebik 28.5 MHz)",
        Language.SPANISH: "10 m HB9CV (Rothammels/Cebik 28,5 MHz)",
    },
    "phased_beam.preset.hb9cv_10m_dk7zb": {
        Language.ENGLISH: "10 m HB9CV (DK7ZB 28.3 MHz)",
        Language.SPANISH: "10 m HB9CV (DK7ZB 28,3 MHz)",
    },
    "phased_beam.preset.hb9cv_6m": {
        Language.ENGLISH: "6 m HB9CV (DK7ZB 50 MHz)",
        Language.SPANISH: "6 m HB9CV (DK7ZB 50 MHz)",
    },
    "phased_beam.preset.hb9cv_2m": {
        Language.ENGLISH: "2 m HB9CV (DK7ZB printed table)",
        Language.SPANISH: "2 m HB9CV (tabla impresa DK7ZB)",
    },
    "phased_beam.forward_length": {
        Language.ENGLISH: "Forward element",
        Language.SPANISH: "Elemento delantero",
    },
    "phased_beam.rear_length": {
        Language.ENGLISH: "Rear element",
        Language.SPANISH: "Elemento trasero",
    },
    "phased_beam.phase_line_impedance": {
        Language.ENGLISH: "Phase-line impedance",
        Language.SPANISH: "Impedancia de la línea de fase",
    },
    "phased_beam.phase_line_velocity_factor": {
        Language.ENGLISH: "Phase-line velocity factor",
        Language.SPANISH: "Factor de velocidad de la línea de fase",
    },
    "phased_beam.phase_line_length": {
        Language.ENGLISH: "Phase-line length",
        Language.SPANISH: "Largo de la línea de fase",
    },
    "phased_beam.ideal_source_amplitude": {
        Language.ENGLISH: "Ideal source ratio",
        Language.SPANISH: "Relación de fuente ideal",
    },
    "phased_beam.ideal_source_phase": {
        Language.ENGLISH: "Ideal source phase",
        Language.SPANISH: "Fase de fuente ideal",
    },
    "phased_beam.load_reference": {
        Language.ENGLISH: "Load reference geometry",
        Language.SPANISH: "Cargar geometría de referencia",
    },
    "phased_beam.geometry": {
        Language.ENGLISH: (
            "{variant} · forward {forward} {unit} · rear {rear} {unit} · "
            "spacing {spacing} {unit} · height {height} {unit}"
        ),
        Language.SPANISH: (
            "{variant} · delantero {forward} {unit} · trasero {rear} {unit} · "
            "separación {spacing} {unit} · altura {height} {unit}"
        ),
    },
    "phased_beam.hint": {
        Language.ENGLISH: (
            "Start from the Cebik 10 m ZL Special or the published HB9CV reference "
            "tables. ZL Special uses a lossless 35 Ω phase line with a half twist "
            "and a reference 0.13 λ RG-83 matching section that is not in the "
            "solver model. HB9CV uses an ideal source pair; gamma/Tee bars, series "
            "capacitor, boom, balun, and feed line are not modeled."
        ),
        Language.SPANISH: (
            "Empezá con el ZL Special Cebik de 10 m o las tablas publicadas de "
            "HB9CV. El ZL Special usa una línea de fase sin pérdidas de 35 Ω con "
            "media torsión y una sección de adaptación de referencia de 0,13 λ "
            "RG-83 que no está en el solver. El HB9CV usa un par de fuentes "
            "ideales; las barras gamma/T, el capacitor serie, el boom, el balún y "
            "la línea de alimentación no se modelan."
        ),
    },
    "phased_beam.evidence": {
        Language.ENGLISH: (
            "Evidence B/C: Cebik publishes the 28.5 MHz ZL Special geometry and "
            "modeled 6.34 dBi / 30.15 dB F/B; HB9CV ideal-source limits are "
            "modeled but gamma/Tee matching and exact input impedance are not. "
            "DK7ZB 2 m/6 m/10 m construction claims have unstated conditions; "
            "edited or scaled geometry is a starting point."
        ),
        Language.SPANISH: (
            "Evidencia B/C: Cebik publica la geometría ZL Special de 28,5 MHz y "
            "6,34 dBi / 30,15 dB de relación frente-espalda modelados; los límites "
            "HB9CV con fuentes ideales están modelados pero la adaptación gamma/T "
            "y la impedancia exacta no. Las afirmaciones DK7ZB de 2 m/6 m/10 m no "
            "indican condiciones; la geometría editada o escalada es un punto de partida."
        ),
    },
    "phased_beam.geometry_note": {
        Language.ENGLISH: (
            "Two straight elements and a dashed phase-line overlay; HB9CV "
            "gamma/Tee/capacitor match, boom, supports, and feed line are not modeled."
        ),
        Language.SPANISH: (
            "Dos elementos rectos y una línea de fase superpuesta en trazos; no se "
            "modelan la adaptación gamma/T/capacitor del HB9CV, el boom, los soportes "
            "ni la línea de alimentación."
        ),
    },
    "terminated_loop.title": {
        Language.ENGLISH: "Terminated Loop Generator",
        Language.SPANISH: "Generador de lazo terminado",
    },
    "terminated_loop.variant": {
        Language.ENGLISH: "Variant",
        Language.SPANISH: "Variante",
    },
    "terminated_loop.variant.k9ay": {
        Language.ENGLISH: "K9AY (grounded quasi-delta)",
        Language.SPANISH: "K9AY (cuasi-delta con tierra)",
    },
    "terminated_loop.variant.flag": {
        Language.ENGLISH: "Flag (rectangular, ground-independent)",
        Language.SPANISH: "Flag (rectangular, independiente de tierra)",
    },
    "terminated_loop.variant.pennant": {
        Language.ENGLISH: "Pennant (triangular, ground-independent)",
        Language.SPANISH: "Pennant (triangular, independiente de tierra)",
    },
    "terminated_loop.preset": {
        Language.ENGLISH: "Reference geometry",
        Language.SPANISH: "Geometr\u00eda de referencia",
    },
    "terminated_loop.preset.k9ay_160m": {
        Language.ENGLISH: "K9AY 160 m (QST 1997, 390 \u03a9)",
        Language.SPANISH: "K9AY 160 m (QST 1997, 390 \u03a9)",
    },
    "terminated_loop.preset.k9ay_80m": {
        Language.ENGLISH: "K9AY 80 m (QST 1997, 560 \u03a9)",
        Language.SPANISH: "K9AY 80 m (QST 1997, 560 \u03a9)",
    },
    "terminated_loop.preset.flag_160m": {
        Language.ENGLISH: "Flag 160 m (K6SE 29 x 14 ft)",
        Language.SPANISH: "Flag 160 m (geometr\u00eda K6SE 29 x 14 ft)",
    },
    "terminated_loop.preset.pennant_160m": {
        Language.ENGLISH: "Pennant 160 m (K6SE 14 ft / 29 ft 10 in)",
        Language.SPANISH: "Pennant 160 m (geometr\u00eda K6SE 14 ft / 29 ft 10 in)",
    },
    "terminated_loop.width": {
        Language.ENGLISH: "Loop width / apex distance",
        Language.SPANISH: "Ancho del lazo / distancia al v\u00e9rtice",
    },
    "terminated_loop.bottom_height": {
        Language.ENGLISH: "Bottom height",
        Language.SPANISH: "Altura inferior",
    },
    "terminated_loop.top_height": {
        Language.ENGLISH: "Top height",
        Language.SPANISH: "Altura superior",
    },
    "terminated_loop.side_height": {
        Language.ENGLISH: "Side support height",
        Language.SPANISH: "Altura de soportes laterales",
    },
    "terminated_loop.termination_resistance": {
        Language.ENGLISH: "Termination resistance",
        Language.SPANISH: "Resistencia de terminaci\u00f3n",
    },
    "terminated_loop.termination_reactance": {
        Language.ENGLISH: "Termination reactance (series)",
        Language.SPANISH: "Reactancia de terminaci\u00f3n (serie)",
    },
    "terminated_loop.transformer_ratio": {
        Language.ENGLISH: "Feed transformer",
        Language.SPANISH: "Transformador de alimentaci\u00f3n",
    },
    "terminated_loop.load_reference": {
        Language.ENGLISH: "Load reference geometry",
        Language.SPANISH: "Cargar geometr\u00eda de referencia",
    },
    "terminated_loop.termination": {
        Language.ENGLISH: "Termination",
        Language.SPANISH: "Terminaci\u00f3n",
    },
    "terminated_loop.vertical_height": {
        Language.ENGLISH: "Vertical height",
        Language.SPANISH: "Altura vertical",
    },
    "terminated_loop.geometry": {
        Language.ENGLISH: "{variant} \u00b7 width {width} {unit} \u00b7 bottom {bottom} {unit} \u00b7 top {top} {unit} \u00b7 termination {termination} \u00b7 transformer {transformer}",
        Language.SPANISH: "{variant} \u00b7 ancho {width} {unit} \u00b7 inferior {bottom} {unit} \u00b7 superior {top} {unit} \u00b7 terminaci\u00f3n {termination} \u00b7 transformador {transformer}",
    },
    "terminated_loop.hint": {
        Language.ENGLISH: "Start from the QST 1997 K9AY or the K6SE/WA1ION Flag or Pennant. K9AY is grounded at the base with a 9:1 transformer; Flag and Pennant are ground-independent with a 16:1 transformer. The termination R/X, transformer, and supports are ideal; common-mode chokes, relay hardware, and feed line are not modeled.",
        Language.SPANISH: "Empez\u00e1 con el K9AY de QST 1997 o el Flag/Pennant de K6SE/WA1ION. El K9AY est\u00e1 conectado a tierra en la base con transformador 9:1; Flag y Pennant son independientes de tierra con transformador 16:1. La terminaci\u00f3n R/X, el transformador y los soportes son ideales; los chokes de modo com\u00fan, el herraje de rel\u00e9s y la l\u00ednea de alimentaci\u00f3n no se modelan.",
    },
    "terminated_loop.evidence": {
        Language.ENGLISH: "Evidence A/B: QST 1997 and independent models give K9AY RDF 7.3-7.5 dB and geometry; K6SE/WA1ION give Flag/Pennant geometry and field nulls. Absolute gain and exact null depth are not claimed; finite-ground behavior is a documented limitation.",
        Language.SPANISH: "Evidencia A/B: QST 1997 y modelos independientes dan RDF K9AY de 7,3-7,5 dB y geometr\u00eda; K6SE/WA1ION dan geometr\u00eda y nulos de campo Flag/Pennant. No se declara ganancia absoluta ni profundidad exacta de nulo; el comportamiento sobre suelo finito es una limitaci\u00f3n documentada.",
    },
    "terminated_loop.geometry_note": {
        Language.ENGLISH: "Vertical-plane terminated loop; the feed and termination are marked, the transformer/load are ideal, and ground/hardware coupling is not modeled.",
        Language.SPANISH: "Lazo terminado en plano vertical; se marcan alimentaci\u00f3n y terminaci\u00f3n, el transformador/carga son ideales y el acoplamiento con suelo/herrajes no est\u00e1 modelado.",
    },
    "trapped_vertical.title": {
        Language.ENGLISH: "Trapped Vertical Generator",
        Language.SPANISH: "Generador de vertical con trampas",
    },
    "trapped_vertical.bands": {
        Language.ENGLISH: "Band frequencies (MHz, 2-4)",
        Language.SPANISH: "Frecuencias de banda (MHz, 2-4)",
    },
    "trapped_vertical.bands_short": {
        Language.ENGLISH: "bands",
        Language.SPANISH: "bandas",
    },
    "trapped_vertical.bands_placeholder": {
        Language.ENGLISH: "7.100, 14.200",
        Language.SPANISH: "7.100, 14.200",
    },
    "trapped_vertical.preset": {
        Language.ENGLISH: "Reference geometry",
        Language.SPANISH: "Geometría de referencia",
    },
    "trapped_vertical.preset.two_band_40_20": {
        Language.ENGLISH: "40/20 m two-band vertical (I3RKE 5.1 + 2.0 m, 10.3 µH / 12 pF)",
        Language.SPANISH: "Vertical bi-banda 40/20 m (I3RKE 5,1 + 2,0 m, 10,3 µH / 12 pF)",
    },
    "trapped_vertical.preset.four_band_40_20_15_10": {
        Language.ENGLISH: "40/20/15/10 m vertical (4B-W3DZZ 5.1 + 3.2 m, 5.1 µH / 25 pF)",
        Language.SPANISH: "Vertical 40/20/15/10 m (4B-W3DZZ 5,1 + 3,2 m, 5,1 µH / 25 pF)",
    },
    "trapped_vertical.radiator_height": {
        Language.ENGLISH: "Radiator height",
        Language.SPANISH: "Altura del radiador",
    },
    "trapped_vertical.base_height": {
        Language.ENGLISH: "Base height",
        Language.SPANISH: "Altura de base",
    },
    "trapped_vertical.traps": {
        Language.ENGLISH: "Traps (position, L, C, R)",
        Language.SPANISH: "Trampas (posición, L, C, R)",
    },
    "trapped_vertical.radial_groups": {
        Language.ENGLISH: "Radial groups (count, length, angle, droop, band)",
        Language.SPANISH: "Grupos de radiales (cantidad, largo, ángulo, inclinación, banda)",
    },
    "trapped_vertical.wire_radius": {
        Language.ENGLISH: "Wire radius",
        Language.SPANISH: "Radio del hilo",
    },
    "trapped_vertical.trap_position": {
        Language.ENGLISH: "Trap position",
        Language.SPANISH: "Posición de trampa",
    },
    "trapped_vertical.trap_inductance": {
        Language.ENGLISH: "Trap inductance",
        Language.SPANISH: "Inductancia de trampa",
    },
    "trapped_vertical.trap_capacitance": {
        Language.ENGLISH: "Trap capacitance",
        Language.SPANISH: "Capacitancia de trampa",
    },
    "trapped_vertical.trap_resistance": {
        Language.ENGLISH: "Trap resistance",
        Language.SPANISH: "Resistencia de trampa",
    },
    "trapped_vertical.trap_count": {
        Language.ENGLISH: "Trap count",
        Language.SPANISH: "Cantidad de trampas",
    },
    "trapped_vertical.radial_count": {
        Language.ENGLISH: "Radial count",
        Language.SPANISH: "Cantidad de radiales",
    },
    "trapped_vertical.radial_count_short": {
        Language.ENGLISH: "Count",
        Language.SPANISH: "Cant.",
    },
    "trapped_vertical.radial_length": {
        Language.ENGLISH: "Radial length",
        Language.SPANISH: "Largo del radial",
    },
    "trapped_vertical.radial_angle": {
        Language.ENGLISH: "Radial angle",
        Language.SPANISH: "Ángulo del radial",
    },
    "trapped_vertical.radial_droop": {
        Language.ENGLISH: "Radial droop",
        Language.SPANISH: "Inclinación del radial",
    },
    "trapped_vertical.radial_band": {
        Language.ENGLISH: "Band",
        Language.SPANISH: "Banda",
    },
    "trapped_vertical.load_reference": {
        Language.ENGLISH: "Load reference geometry",
        Language.SPANISH: "Cargar geometría de referencia",
    },
    "trapped_vertical.add_trap": {
        Language.ENGLISH: "Add trap",
        Language.SPANISH: "Agregar trampa",
    },
    "trapped_vertical.remove_trap": {
        Language.ENGLISH: "Remove trap",
        Language.SPANISH: "Quitar trampa",
    },
    "trapped_vertical.add_radial": {
        Language.ENGLISH: "Add radial group",
        Language.SPANISH: "Agregar grupo de radiales",
    },
    "trapped_vertical.remove_radial": {
        Language.ENGLISH: "Remove radial group",
        Language.SPANISH: "Quitar grupo de radiales",
    },
    "trapped_vertical.top_hat_enabled": {
        Language.ENGLISH: "Capacitive top hat",
        Language.SPANISH: "Sombrero capacitivo",
    },
    "trapped_vertical.loading_coil_enabled": {
        Language.ENGLISH: "Base/loading coil",
        Language.SPANISH: "Bobina de carga",
    },
    "trapped_vertical.geometry": {
        Language.ENGLISH: "{bands} MHz · radiator {height} {unit} · base {base} {unit} · traps {traps} · radials {radials}",
        Language.SPANISH: "{bands} MHz · radiador {height} {unit} · base {base} {unit} · trampas {traps} · radiales {radials}",
    },
    "trapped_vertical.hint": {
        Language.ENGLISH: "Start from the I3RKE 40/20 m or 4B-W3DZZ 40/20/15/10 m generic vertical. Traps are ideal parallel LC loads with no Q/loss; commercial base matching, trap hardware, and gain/pattern claims are excluded. Verify per-band SWR with the solver or band analysis.",
        Language.SPANISH: "Empezá con la vertical genérica I3RKE 40/20 m o 4B-W3DZZ 40/20/15/10 m. Las trampas son LC paralelas ideales sin Q/pérdidas; se excluyen adaptación comercial de base, herraje de trampas y afirmaciones de ganancia/patrón. Verificá la ROE por banda con el solver o el análisis de bandas.",
    },
    "trapped_vertical.evidence": {
        Language.ENGLISH: "Evidence B for published section/trap/radial geometry and R/X trends; C for gain, pattern, and trap loss. The 4B-W3DZZ 15/10 m match is poor and needs an ATU in the source.",
        Language.SPANISH: "Evidencia B para geometría publicada de secciones/trampas/radiales y tendencias R/X; C para ganancia, patrón y pérdida de trampa. La adaptación 15/10 m del 4B-W3DZZ es pobre y requiere ATU en la fuente.",
    },
    "trapped_vertical.geometry_note": {
        Language.ENGLISH: "Trapped vertical: ideal parallel LC trap markers, radial screen, and base feed; the 50 Ω direct feed has no commercial base matching network, and trap Q/loss and pattern/gain accuracy are not claimed.",
        Language.SPANISH: "Vertical con trampas: marcadores de trampas LC paralelas ideales, pantalla de radiales y alimentación de base; la alimentación directa de 50 Ω no incluye red comercial de adaptación y no se declara exactitud de Q/pérdida de trampa ni patrón/ganancia.",
    },
    "eggbeater.title": {
        Language.ENGLISH: "Eggbeater / Turnstile Generator",
        Language.SPANISH: "Generador Eggbeater / Turnstile",
    },
    "eggbeater.variant": {
        Language.ENGLISH: "Variant",
        Language.SPANISH: "Variante",
    },
    "eggbeater.variant.eggbeater": {
        Language.ENGLISH: "Eggbeater",
        Language.SPANISH: "Eggbeater",
    },
    "eggbeater.variant.turnstile": {
        Language.ENGLISH: "Turnstile",
        Language.SPANISH: "Turnstile",
    },
    "eggbeater.preset": {
        Language.ENGLISH: "Reference geometry",
        Language.SPANISH: "Geometría de referencia",
    },
    "eggbeater.preset.eggbeater_70cm_m2": {
        Language.ENGLISH: "M2 EB-432/RK70CM 70 cm (29-1/8 in loops, 8 x 9 in reflector)",
        Language.SPANISH: "M2 EB-432/RK70CM 70 cm (lazos de 29-1/8 in, reflector de 8 x 9 in)",
    },
    "eggbeater.preset.eggbeater_2m_m2": {
        Language.ENGLISH: "M2 EB-144/RK2M 2 m (28 in loops derived, 8 x 20 in reflector)",
        Language.SPANISH: "M2 EB-144/RK2M 2 m (lazos de 28 in derivados, reflector de 8 x 20 in)",
    },
    "eggbeater.preset.turnstile_6m_cebik": {
        Language.ENGLISH: "Cebik turnstile 50.5 MHz (111.6 in dipoles, 70 Ω 0.25 λ line)",
        Language.SPANISH: "Turnstile Cebik 50,5 MHz (dipolos de 111,6 in, línea de 70 Ω 0,25 λ)",
    },
    "eggbeater.height": {
        Language.ENGLISH: "Height",
        Language.SPANISH: "Altura",
    },
    "eggbeater.loop_circumference": {
        Language.ENGLISH: "Loop wire length",
        Language.SPANISH: "Largo del hilo del lazo",
    },
    "eggbeater.loop_diameter": {
        Language.ENGLISH: "Loop diameter",
        Language.SPANISH: "Diámetro del lazo",
    },
    "eggbeater.reflector_enabled": {
        Language.ENGLISH: "Reflector enabled",
        Language.SPANISH: "Reflector habilitado",
    },
    "eggbeater.none": {
        Language.ENGLISH: "none",
        Language.SPANISH: "ninguno",
    },
    "eggbeater.reflector_radial_count": {
        Language.ENGLISH: "Reflector radials",
        Language.SPANISH: "Radiales del reflector",
    },
    "eggbeater.reflector_radial_length": {
        Language.ENGLISH: "Reflector radial length",
        Language.SPANISH: "Largo del radial del reflector",
    },
    "eggbeater.reflector_spacing": {
        Language.ENGLISH: "Reflector spacing",
        Language.SPANISH: "Separación del reflector",
    },
    "eggbeater.reflector_wire_radius": {
        Language.ENGLISH: "Reflector wire radius",
        Language.SPANISH: "Radio del hilo del reflector",
    },
    "eggbeater.reflector_azimuth": {
        Language.ENGLISH: "Reflector azimuth",
        Language.SPANISH: "Azimut del reflector",
    },
    "eggbeater.crossing_separation": {
        Language.ENGLISH: "Crossing separation",
        Language.SPANISH: "Separación en el cruce",
    },
    "eggbeater.ideal_source_amplitude": {
        Language.ENGLISH: "Quadrature source amplitude ratio",
        Language.SPANISH: "Relación de amplitud de la fuente en cuadratura",
    },
    "eggbeater.ideal_source_phase": {
        Language.ENGLISH: "Quadrature source phase",
        Language.SPANISH: "Fase de la fuente en cuadratura",
    },
    "eggbeater.dipole_length": {
        Language.ENGLISH: "Dipole length",
        Language.SPANISH: "Largo del dipolo",
    },
    "eggbeater.phase_line_impedance": {
        Language.ENGLISH: "Phase-line impedance",
        Language.SPANISH: "Impedancia de la línea de fase",
    },
    "eggbeater.phase_line_velocity_factor": {
        Language.ENGLISH: "Phase-line velocity factor",
        Language.SPANISH: "Factor de velocidad de la línea de fase",
    },
    "eggbeater.phase_line_electrical_length": {
        Language.ENGLISH: "Phase-line electrical length",
        Language.SPANISH: "Largo eléctrico de la línea de fase",
    },
    "eggbeater.phase_line_length": {
        Language.ENGLISH: "Phase-line physical length",
        Language.SPANISH: "Largo físico de la línea de fase",
    },
    "eggbeater.load_reference": {
        Language.ENGLISH: "Load reference geometry",
        Language.SPANISH: "Cargar geometría de referencia",
    },
    "eggbeater.geometry": {
        Language.ENGLISH: "{variant} · {frequency} MHz · height {height} {unit} · {detail}",
        Language.SPANISH: "{variant} · {frequency} MHz · altura {height} {unit} · {detail}",
    },
    "eggbeater.geometry_eggbeater": {
        Language.ENGLISH: "loop {loop} {unit}, diameter {diameter} {unit}, {radials} reflector radials",
        Language.SPANISH: "lazo {loop} {unit}, diámetro {diameter} {unit}, {radials} radiales de reflector",
    },
    "eggbeater.geometry_turnstile": {
        Language.ENGLISH: "dipoles {dipole} {unit} each, {phase}° phase line",
        Language.SPANISH: "dipolos de {dipole} {unit} cada uno, línea de fase de {phase}°",
    },
    "eggbeater.hint": {
        Language.ENGLISH: "The canonical model uses an ideal 90° quadrature feed: two ideal sources for crossed loops or a lossless phase line for crossed dipoles. The proprietary M2 balun/phasing harness, optional matching section, and feed-line loss are not modeled; no satellite-link or commercial-clone claim is made.",
        Language.SPANISH: "El modelo canónico usa una alimentación ideal en cuadratura de 90°: dos fuentes ideales para los lazos cruzados o una línea de fase sin pérdidas para los dipolos cruzados. No se modelan el arnés/balun propietario de M2, la sección de adaptación opcional ni la pérdida de la línea de alimentación; no se declara enlace satelital ni clon comercial.",
    },
    "eggbeater.evidence": {
        Language.ENGLISH: "M2 EB-432/RK70CM and EB-144/RK2M manuals plus the independent Antenna Test Lab 70 cm measured dataset; Cebik 50.5 MHz turnstile model and AntenneX height table. The 2 m loop cut length is derived from the 28 in width; turnstile 2 m/70 cm dimensions are heuristic.",
        Language.SPANISH: "Manuales M2 EB-432/RK70CM y EB-144/RK2M más el conjunto medido independiente Antenna Test Lab de 70 cm; modelo turnstile Cebik de 50,5 MHz y tabla de alturas AntenneX. El largo de corte del lazo de 2 m se deriva del ancho de 28 in; las dimensiones de turnstile en 2 m/70 cm son heurísticas.",
    },
    "eggbeater.geometry_note": {
        Language.ENGLISH: "Ideal 90° quadrature feed shown; proprietary M2 balun/phasing harness and turnstile 1:1 balun/matching section are not modeled.",
        Language.SPANISH: "Se muestra la alimentación ideal en cuadratura de 90°; no se modelan el arnés/balun propietario de M2 ni el balun 1:1/sección de adaptación del turnstile.",
    },
    "eggbeater.eggbeater_edge_on_note": {
        Language.ENGLISH: "Elevation: one crossed loop plane is edge-on; use Plan to see both loops and the reflector radials.",
        Language.SPANISH: "Alzado: un plano de lazo cruzado está de canto; usá Planta para ver ambos lazos y los radiales del reflector.",
    },
    "eggbeater.turnstile_edge_on_note": {
        Language.ENGLISH: "Elevation: one crossed dipole is end-on; use Plan to see both crossed dipoles.",
        Language.SPANISH: "Alzado: un dipolo cruzado se ve de punta; usá Planta para ver ambos dipolos cruzados.",
    },
}
