# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Boundary translations for structured domain validation errors.

Domain parameter objects raise ``ValueError`` with short English engineering
messages. The UI must not show that English text in Spanish. This module keeps
the translation map at the UI boundary so the domain remains Qt-free and does
not grow a presentation dependency. Unknown messages fall back to a fully
Spanish, field-aware sentence instead of a raw key or English phrase.
"""

from __future__ import annotations

import re

from ..domain.common.validation import DomainValidationError
from .i18n import Language, Translator

FIELD_LABELS_ES: dict[str, str] = {
    "amplitude_taper": "la amplitud relativa",
    "base_height_m": "la altura de la base",
    "bend_horizontal_length_m": "la longitud horizontal del codo",
    "bend_vertical_length_m": "la longitud vertical del codo",
    "branch_velocity_factor": "el factor de velocidad de la rama",
    "construction_shortening_factor": "el factor de acortamiento de construcción",
    "counterpoise_length_m": "la longitud del contrapeso",
    "director_scale": "la escala del director",
    "director_spacing_m": "la separación del director",
    "driven_fold_spacing_m": "la separación del elemento plegado",
    "driven_length_m": "la longitud del elemento alimentado",
    "element_count": "la cantidad de elementos",
    "electrical_length_scale": "la escala de longitud eléctrica",
    "fan dipole": "el dipolo en abanico",
    "feed_line_lengths_m": "las longitudes de la línea de alimentación",
    "feed_line_velocity_factor": "el factor de velocidad de la línea de alimentación",
    "feed_offset_m": "el desplazamiento de la alimentación",
    "feed_ratio": "la relación de alimentación",
    "feed_section_length_m": "la longitud de la sección de alimentación",
    "frequency_high_hz": "la frecuencia superior",
    "frequency_hz": "la frecuencia",
    "frequency_low_hz": "la frecuencia inferior",
    "gap_length_m": "la separación",
    "gap_m": "la separación",
    "guy_anchor_radius_m": "el radio de anclaje de los vientos",
    "guy_count": "la cantidad de vientos",
    "guy_diameter_m": "el diámetro de los vientos",
    "height_m": "la altura",
    "high_band_frequency_hz": "la frecuencia de la banda alta",
    "highest_frequency_hz": "la frecuencia más alta",
    "included_angle_deg": "el ángulo incluido",
    "inner_length_m": "la longitud de la sección central",
    "line_increment_m": "el incremento de línea",
    "line_length_m": "la longitud de la línea",
    "outer_length_m": "la longitud de la sección exterior",
    "line_velocity_factor": "el factor de velocidad de la línea",
    "link_offset_m": "el desplazamiento de las uniones",
    "loading_coil_inductance_h": "la inductancia de la bobina de carga",
    "loading_coil_offset_m": "el desplazamiento de la bobina de carga",
    "loading_coil_resistance_ohm": "la resistencia de la bobina de carga",
    "longest_element_length_m": "la longitud del elemento más largo",
    "margin": "el margen",
    "match_length_m": "la longitud del stub de adaptación",
    "match_spacing_m": "la separación del stub de adaptación",
    "match_rod_diameter_m": "el diámetro de la varilla gamma",
    "match_capacitance_f": "la capacitancia del capacitor gamma",
    "max_top_height_m": "la altura máxima de la torre",
    "phase_line_velocity_factor": "el factor de velocidad de la línea de fase",
    "phase_line_impedance_ohm": "la impedancia de la línea de fase",
    "phase_line_length_m": "el largo de la línea de fase",
    "forward_length_m": "el largo del elemento delantero",
    "rear_length_m": "el largo del elemento trasero",
    "ideal_source_amplitude_ratio": "la relación de amplitud de la fuente ideal",
    "ideal_source_phase_deg": "la fase de la fuente ideal",
    "variant": "la variante",
    "phase_step_deg": "el paso de fase",
    "radial_count": "la cantidad de radiales",
    "radial_droop_deg": "la inclinación de los radiales",
    "radial_length_m": "la longitud de los radiales",
    "radiator_height_m": "la altura del radiador",
    "reference_length_m": "la longitud de referencia",
    "reflector_length_m": "la longitud del reflector",
    "reflector_scale": "la escala del reflector",
    "reflector_side_m": "el lado del reflector",
    "driven_side_m": "el lado del excitado",
    "driven_position_m": "la separación del excitado",
    "loop_radius_m": "el radio del hilo del lazo",
    "director_radius_m": "el radio del director",
    "reflector_spacing_m": "la separación del reflector",
    "ring_sides": "la cantidad de lados del anillo",
    "sag_m": "la flecha",
    "shortest_element_length_m": "la longitud del elemento más corto",
    "sides": "la cantidad de lados",
    "sigma": "el valor de sigma",
    "spacing_m": "la separación",
    "splitter_design_frequency_hz": "la frecuencia de diseño del divisor",
    "stub_length_m": "la longitud del stub",
    "tau": "el valor de tau",
    "tip_gap_m": "la separación de las puntas",
    "top_hat_radius_m": "el radio del sombrero superior",
    "top_hat_wire_count": "la cantidad de hilos del sombrero superior",
    "total_length_m": "la longitud total",
    "trap_inset_m": "la inserción de las trampas",
    "velocity_factor": "el factor de velocidad",
    "vertical_height_m": "la altura vertical",
    "wire_count": "la cantidad de hilos",
    "wire_radius_m": "el radio del hilo",
    "side_corner_height_m": "la altura de los soportes laterales",
    "termination_resistance_ohm": "la resistencia de terminación",
    "termination_reactance_ohm": "la reactancia de terminación",
    "transformer_ratio": "la relación del transformador",
    "bottom_height_m": "la altura inferior",
    "band_frequencies_hz": "las frecuencias de banda",
    "traps": "las trampas",
    "radial_groups": "los grupos de radiales",
    "position_m": "la posición",
    "inductance_h": "la inductancia",
    "capacitance_f": "la capacitancia",
    "resistance_ohm": "la resistencia",
    "crossing_separation_m": "la separación en el cruce",
    "loop_circumference_m": "el largo del hilo del lazo",
    "reflector_radial_count": "la cantidad de radiales del reflector",
    "reflector_radial_length_m": "el largo del radial del reflector",
    "reflector_wire_radius_m": "el radio del hilo del reflector",
    "reflector_azimuth_deg": "el azimut del reflector",
    "dipole_length_m": "el largo del dipolo",
    "phase_line_electrical_length_deg": "el largo eléctrico de la línea de fase",
}

EXACT_SPANISH: dict[str, str] = {
    "high_band_frequency_hz must exceed frequency_hz": (
        "La frecuencia de la banda alta debe ser mayor que la frecuencia de diseño."
    ),
    "total_length_m must exceed inner_length_m": (
        "La longitud total debe ser mayor que la longitud de la sección central."
    ),
    "link_offset_m must not exceed half the total length": (
        "El desplazamiento de las uniones no debe superar la mitad de la longitud total."
    ),
    "feed_offset_m must be shorter than the stub": (
        "El desplazamiento de la alimentación debe ser menor que el stub."
    ),
    "radiator_height_m must be at least the stub length": (
        "La altura del radiador debe ser al menos la longitud del stub."
    ),
    "gap_m must be positive for a Slim Jim": "La separación debe ser positiva para un Slim Jim.",
    "feed_offset_m must be shorter than the vertical height": (
        "El desplazamiento de la alimentación debe ser menor que la altura vertical."
    ),
    "the array feed offset must be shorter than the vertical height": (
        "El desplazamiento de la alimentación debe ser menor que la altura vertical."
    ),
    "the array horizontal span must be positive": (
        "El ancho horizontal del arreglo debe ser positivo."
    ),
    "the inverted-V ends would be below ground": (
        "Los extremos de la V invertida quedarían por debajo del suelo. "
        "Aumentá la altura del vértice o reducí la longitud de las ramas."
    ),
    "radial tips must stay at or above the ground plane": (
        "Las puntas de los radiales deben quedar a nivel del suelo o por encima. "
        "Reducí la inclinación o aumentá la altura de la base."
    ),
    "radial tips must stay above the ground plane when base_height_m is positive": (
        "Las puntas de los radiales deben quedar por encima del suelo. "
        "Reducí la inclinación o aumentá la altura de la base."
    ),
    "radial tips must not rise above the vertical base": (
        "Las puntas de los radiales no deben subir por encima de la base de la vertical."
    ),
    "a fan dipole element would end below ground": (
        "Un elemento del dipolo en abanico terminaría por debajo del suelo. "
        "Aumentá la altura del vértice o reducí la longitud de los elementos."
    ),
    "fan dipole elements must use different included angles to avoid overlapping wires": (
        "Los elementos del dipolo en abanico deben usar ángulos incluidos distintos "
        "para evitar que los hilos se superpongan."
    ),
    (
        "vertical Yagi elements would extend below ground; "
        "increase height_m or reduce the longest element"
    ): (
        "Los elementos verticales del Yagi quedarían por debajo del suelo. "
        "Aumentá la altura o reducí el elemento más largo."
    ),
    "tapered elements are not supported with a folded or matched driven element": (
        "Los elementos con extremos cónicos no son compatibles con un elemento "
        "alimentado plegado o adaptado."
    ),
    "taper_tip_length_m and taper_tip_radius_m must both be zero or positive": (
        "La longitud y el radio de los extremos cónicos deben ser ambos cero o positivos."
    ),
    "taper_tip_radius_m must be smaller than every element radius": (
        "El radio de los extremos cónicos debe ser menor que el radio de cada elemento."
    ),
    "taper_tip_length_m must leave a positive center section": (
        "La longitud de los extremos cónicos debe dejar una sección central positiva."
    ),
    "a vertical Moxon would extend below ground; increase height_m or reduce width_m": (
        "El Moxon vertical quedaría por debajo del suelo. Aumentá la altura o reducí el ancho."
    ),
    "the inverted-L vertical section must have positive height": (
        "La sección vertical de la L invertida debe tener altura positiva."
    ),
    "the inverted-L horizontal wire must have positive length": (
        "El hilo horizontal de la L invertida debe tener longitud positiva."
    ),
    "the magnetic-loop conductor is missing": (
        "Falta el conductor del lazo magnético. Revisá la geometría generada."
    ),
    "the magnetic-loop feed must be on the loop conductor": (
        "La alimentación del lazo magnético debe estar sobre el conductor del lazo."
    ),
    "a magnetic loop needs a series capacitance load": (
        "El lazo magnético necesita una capacidad en serie."
    ),
    "loop segment must have positive length": (
        "Cada segmento del lazo debe tener longitud positiva."
    ),
    "sides must be even so the loop has a top gap": (
        "La cantidad de lados debe ser par para que el lazo tenga una abertura superior."
    ),
    "gap_length_m must be shorter than one polygon side": (
        "La abertura debe ser menor que un lado del polígono."
    ),
    "the height difference between the feed and the end must not exceed the wire length": (
        "La diferencia de altura entre la alimentación y el extremo no debe superar "
        "la longitud del hilo."
    ),
    "termination_reactance_ohm must be finite": (
        "La reactancia de terminación debe ser un número finito."
    ),
    "height_m must exceed bottom_height_m": (
        "La altura superior debe ser mayor que la altura inferior del lazo."
    ),
    "width_m must exceed the conductor diameter": (
        "El ancho del lazo debe ser mayor que el diámetro del conductor."
    ),
    "K9AY requires side_corner_height_m": ("El K9AY requiere la altura de los soportes laterales."),
    "K9AY side_corner_height_m must lie between bottom_height_m and height_m": (
        "La altura de los soportes laterales K9AY debe quedar entre la altura "
        "inferior y la altura superior."
    ),
    "K9AY loop segments must exceed the conductor diameter": (
        "Los segmentos del lazo K9AY deben ser mayores que el diámetro del conductor."
    ),
    "side_corner_height_m is only used by the K9AY variant": (
        "La altura de los soportes laterales solo se usa en la variante K9AY."
    ),
    "vertical loop height must exceed the conductor diameter": (
        "La altura vertical del lazo debe ser mayor que el diámetro del conductor."
    ),
    "Pennant sloping sides must exceed the conductor diameter": (
        "Los lados inclinados del Pennant deben ser mayores que el diámetro del conductor."
    ),
    "the Squash Practice measured transformer model requires a 49:1 ratio": (
        "El modelo medido de transformador Squash Practice requiere una relación 49:1."
    ),
    "the Squash Practice loss model requires a 49:1 ratio": (
        "El modelo de pérdida Squash Practice requiere una relación 49:1."
    ),
    "counterpoise/coax-shield return paths require a positive counterpoise_length_m": (
        "El contrapeso o la malla del coaxil requieren una longitud de contrapeso positiva."
    ),
    "a common-mode choke requires the coax_shield return path": (
        "El choke de modo común requiere el camino de retorno por la malla del coaxil."
    ),
    "design_matching_network must be an L, Pi, or T network": (
        "La red de adaptación del diseño debe ser una red L, Pi o T."
    ),
    "design_matching_network must have active elements": (
        "La red de adaptación del diseño debe tener elementos activos."
    ),
    "an enabled common-mode choke needs a non-zero R or X": (
        "Un choke de modo común activo necesita una R o una X distinta de cero."
    ),
    "an enabled common-mode choke requires a measurement source": (
        "Un choke de modo común activo requiere una fuente de medición."
    ),
    "a Cobweb needs at least one band": "El Cobweb necesita al menos una banda.",
    "Cobweb band names must be unique": "Los nombres de las bandas del Cobweb deben ser únicos.",
    "Cobweb harness produced no feed wire": (
        "El arnés del Cobweb no produjo un hilo de alimentación."
    ),
    "band name must not be empty": "El nombre de la banda no debe estar vacío.",
    "at least one hexbeam band is required": "El Hexbeam necesita al menos una banda.",
    "Hexbeam band labels must be unique": "Las etiquetas de banda del Hexbeam deben ser únicas.",
    "Hexbeam band frequencies must be unique": (
        "Las frecuencias de las bandas del Hexbeam deben ser únicas."
    ),
    "the first hexbeam band must be the lowest frequency (largest element)": (
        "La primera banda del Hexbeam debe ser la de menor frecuencia (el elemento más grande)."
    ),
    "hexbeam bands must be ordered from lowest to highest frequency": (
        "Las bandas del Hexbeam deben ordenarse de menor a mayor frecuencia."
    ),
    "HexbeamParameters supports at most 6 bands": ("El Hexbeam admite como máximo 6 bandas."),
    "a Yagi requires at least a reflector and a driven element": (
        "Un Yagi necesita al menos un reflector y un elemento alimentado."
    ),
    "driven_index is outside the element list": (
        "El elemento alimentado elegido está fuera de la lista de elementos."
    ),
    "a Yagi requires at least two wires": "El Yagi necesita al menos dos hilos.",
    "Yagi elements must have distinct boom positions": (
        "Los elementos del Yagi deben tener posiciones distintas sobre el boom."
    ),
    "Yagi element positions must be distinct": (
        "Las posiciones de los elementos del Yagi deben ser distintas."
    ),
    "a modeled mast requires a positive boom height": (
        "Un mástil modelado requiere una altura de boom positiva."
    ),
    "guy wires require a modeled mast": "Los vientos requieren un mástil modelado.",
    "guy dimensions require guy_count > 0": (
        "Las dimensiones de los vientos requieren una cantidad de vientos mayor que cero."
    ),
    "a matching harness needs a straight driven element": (
        "El arnés de adaptación necesita un elemento alimentado recto."
    ),
    "a stacked Yagi requires 2 to 4 levels": "El Yagi apilado requiere de 2 a 4 niveles.",
    "vertical-polarized stack levels would overlap; increase spacing_m": (
        "Los niveles de la pila vertical se superpondrían. Aumentá la separación."
    ),
    "a Wilkinson divider requires at least two ways": (
        "El divisor Wilkinson requiere al menos dos salidas."
    ),
    "network mode requires a positive line_increment_m": (
        "El modo de red requiere un incremento de línea positivo."
    ),
    "network mode requires a positive reference_length_m": (
        "El modo de red requiere una longitud de referencia positiva."
    ),
    "Wilkinson mode requires a positive reference_length_m": (
        "El modo Wilkinson requiere una longitud de referencia positiva."
    ),
    "a Yagi requires at least two main elements": (
        "El Yagi necesita al menos dos elementos principales."
    ),
    "a folded Yagi requires at least two main elements": (
        "El Yagi plegado necesita al menos dos elementos principales."
    ),
    "the two-port input impedance is singular": (
        "La impedancia de entrada de dos puertos es singular."
    ),
    "the OCFD feed must be inside the wire": (
        "La alimentación del OCFD debe quedar dentro del hilo."
    ),
    "an OCFD must contain exactly one wire": "El OCFD debe contener exactamente un hilo.",
    "the OCFD wire must be horizontal": "El hilo del OCFD debe ser horizontal.",
    "the OCFD wire must have positive length": "El hilo del OCFD debe tener longitud positiva.",
    "feed_ratio must be between 0 and 1": "La relación de alimentación debe estar entre 0 y 1.",
    "an inverted-V must contain exactly two wires": (
        "La V invertida debe contener exactamente dos hilos."
    ),
    "inverted-V wires must share the apex": (
        "Los hilos de la V invertida deben compartir el vértice."
    ),
    "inverted-V legs must slope downward from the apex": (
        "Las ramas de la V invertida deben bajar desde el vértice."
    ),
    "the tuning-capacitor wire is missing": "Falta el hilo del capacitor de sintonía.",
    "the magnetic-loop feed wire is missing": "Falta el hilo de alimentación del lazo magnético.",
    "the magnetic loop must have one vertex per side": (
        "El lazo magnético debe tener un vértice por lado."
    ),
    "all loop wires must use the loop-N identifier": (
        "Todos los hilos del lazo deben usar el identificador loop-N."
    ),
    "loop wire identifiers must end in an integer": (
        "Los identificadores de los hilos del lazo deben terminar en un número entero."
    ),
    "an inverted L must contain exactly two wires": (
        "La L invertida debe contener exactamente dos hilos."
    ),
    "inverted-L feed wire is missing": "Falta el hilo de alimentación de la L invertida.",
    "inverted-L horizontal wire is missing": "Falta el hilo horizontal de la L invertida.",
    "the inverted-L feed must be at the base of the vertical": (
        "La alimentación de la L invertida debe estar en la base de la vertical."
    ),
    "the fed inverted-L wire must be vertical": (
        "El hilo alimentado de la L invertida debe ser vertical."
    ),
    "inverted-L wires must share the top corner": (
        "Los hilos de la L invertida deben compartir la esquina superior."
    ),
    "the inverted-L horizontal wire must be at the top of the vertical": (
        "El hilo horizontal de la L invertida debe estar en la parte superior de la vertical."
    ),
    "vertical radiator is missing": "Falta el radiador vertical.",
    "vertical radiator must be vertical": "El radiador debe ser vertical.",
    "top-hat wires must be horizontal": "Los hilos del sombrero superior deben ser horizontales.",
    "all radials must start at the vertical base": (
        "Todos los radiales deben empezar en la base de la vertical."
    ),
    "all non-radiator wires must start at the vertical base or top": (
        "Todos los hilos que no son radiales deben empezar en la base o en la parte "
        "superior de la vertical."
    ),
    "a fan dipole requires at least one element pair": (
        "El dipolo en abanico necesita al menos un par de elementos."
    ),
    "a radial screen requires a positive radial length": (
        "La pantalla de radiales requiere una longitud de radial positiva."
    ),
    "the branch-line hybrid feed requires RHCP or LHCP mode": (
        "La alimentación híbrida de línea de rama requiere modo RHCP o LHCP."
    ),
    "the dual-polarization Yagi base must be horizontal; the family builds both copies itself": (
        "El Yagi de doble polarización debe partir de una base horizontal; la familia "
        "construye ambas copias."
    ),
    "DP2 supports straight driven elements only": (
        "La doble polarización solo admite elementos alimentados rectos."
    ),
    "DP2 does not support a beta/hairpin or gamma match": (
        "La doble polarización no admite adaptación beta/hairpin ni gamma."
    ),
    "a stacked Yagi does not support a gamma match": (
        "Un Yagi apilado no admite adaptación gamma."
    ),
    "match_length_m must be shorter than half the driven element": (
        "La longitud de la varilla gamma debe ser menor que la mitad del elemento alimentado."
    ),
    "match_spacing_m must exceed the driven-element and gamma-rod radii sum": (
        "La separación del adaptador gamma debe superar la suma de los radios "
        "del elemento alimentado y la varilla gamma."
    ),
    "the gamma match connectors or rod are missing": (
        "Faltan los conectores o la varilla del adaptador gamma."
    ),
    "the gamma match driven element is incomplete": (
        "El elemento alimentado del adaptador gamma está incompleto."
    ),
    "the gamma match driven wire id is invalid": (
        "El identificador del hilo alimentado del adaptador gamma no es válido."
    ),
    "the gamma match capacitor is missing": ("Falta el capacitor del adaptador gamma."),
    "a gamma Yagi requires at least two main elements": (
        "El Yagi gamma necesita al menos dos elementos principales."
    ),
    "gamma Yagi elements must be all horizontal or vertical": (
        "Los elementos del Yagi gamma deben ser todos horizontales o todos verticales."
    ),
    "the gamma match collides with a mast or guy wire": (
        "El adaptador gamma se superpone con el mástil o un viento."
    ),
    "DP2 does not support tapered elements": (
        "La doble polarización no admite elementos con extremos cónicos."
    ),
    "DP2 does not support a base-Yagi feed transformer": (
        "La doble polarización no admite un transformador en el Yagi base."
    ),
    "vertical-polarization elements would extend below ground; increase the base Yagi height": (
        "Los elementos de polarización vertical quedarían por debajo del suelo. "
        "Aumentá la altura del Yagi base."
    ),
    "a Quagi requires at least one director": ("El Quagi necesita al menos un director."),
    "ZL Special requires phase_line_impedance_ohm": (
        "El ZL Special necesita una impedancia de línea de fase."
    ),
    "ZL Special requires phase_line_velocity_factor": (
        "El ZL Special necesita un factor de velocidad de línea de fase."
    ),
    "ZL Special requires phase_line_length_m": (
        "El ZL Special necesita un largo de línea de fase."
    ),
    (
        "HB9CV phase-line fields are not modeled; leave them empty and use the "
        "ideal-source limitation"
    ): (
        "Los campos de línea de fase del HB9CV no están modelados; dejalos vacíos "
        "y usá la limitación de fuentes ideales."
    ),
    "phased-beam element spacing must exceed the conductor diameter": (
        "La separación entre elementos del haz fasificado debe superar el diámetro del conductor."
    ),
    (
        "vertical phased-beam elements would extend below ground; "
        "increase height_m or reduce the longest element"
    ): (
        "Los elementos verticales del haz fasificado quedarían por debajo del suelo. "
        "Aumentá la altura o reducí el elemento más largo."
    ),
    "phase_line_length_m must be at least spacing_m for a ZL Special": (
        "El largo de la línea de fase debe ser al menos la separación entre elementos."
    ),
    "Quagi directors must sit ahead of the driven loop": (
        "Los directores del Quagi deben estar delante del lazo excitado."
    ),
    "Quagi element spacing must exceed the conductor diameter": (
        "La separación entre elementos del Quagi debe superar el diámetro del conductor."
    ),
    (
        "Quagi elements would extend below ground; "
        "increase height_m or reduce the loop/director size"
    ): (
        "Los elementos del Quagi quedarían por debajo del suelo. "
        "Aumentá la altura o reducí el tamaño de los lazos o directores."
    ),
    "a custom antenna field must not be empty": (
        "Los datos personalizados de la antena no deben quedar vacíos."
    ),
    "parameters are not a ZS6BKW preset": "Los parámetros no corresponden a un preset ZS6BKW.",
    "a ZS6BKW preset requires exactly one matching line": (
        "El preset ZS6BKW requiere exactamente una línea de adaptación."
    ),
    "a ZS6BKW preset requires dipole and source wires": (
        "El preset ZS6BKW requiere los hilos del dipolo y de la fuente."
    ),
    "band_frequencies_hz must contain 2 to 4 bands": (
        "Las frecuencias de banda deben contener entre 2 y 4 bandas."
    ),
    "band_frequencies_hz must contain distinct frequencies": (
        "Las frecuencias de banda deben ser distintas."
    ),
    "band_frequencies_hz must contain numeric MHz values": (
        "Las frecuencias de banda deben ser valores numéricos en MHz."
    ),
    "traps must contain 1 to 3 traps": "Debe haber entre 1 y 3 trampas.",
    "trap positions must be strictly increasing": (
        "Las posiciones de las trampas deben ser estrictamente crecientes."
    ),
    "trap position must be below the radiator top": (
        "La posición de la trampa debe quedar por debajo de la parte superior del radiador."
    ),
    "radial group count must be between 1 and 128": (
        "La cantidad de radiales del grupo debe estar entre 1 y 128."
    ),
    "radial group droop_deg must be between 0 and 90 degrees": (
        "La inclinación del grupo de radiales debe estar entre 0 y 90 grados."
    ),
    "loading_coil_offset_m must not exceed radiator_height_m": (
        "El desplazamiento de la bobina no debe superar la altura del radiador."
    ),
    "top_hat_wire_count must be between 0 and 32": (
        "La cantidad de hilos del sombrero debe estar entre 0 y 32."
    ),
    "top_hat_wire_count must be positive": ("La cantidad de hilos del sombrero debe ser positiva."),
    "resistance_ohm must be finite": "La resistencia debe ser un número finito.",
    "trapped_vertical table contains an incomplete row": (
        "La tabla de la vertical con trampas tiene una fila incompleta."
    ),
    "trapped_vertical table contains an invalid number": (
        "La tabla de la vertical con trampas contiene un número inválido."
    ),
    "crossing_separation_m must exceed the conductor diameter": (
        "La separación en el cruce debe superar el diámetro del conductor."
    ),
    "loop_circumference_m must exceed the conductor circumference": (
        "El largo del hilo del lazo debe superar la circunferencia del conductor."
    ),
    "reflector_radial_count must be between 1 and 32": (
        "La cantidad de radiales del reflector debe estar entre 1 y 32."
    ),
    "reflector spacing must stay below the loop base height": (
        "La separación del reflector debe quedar por debajo de la altura de la base del lazo."
    ),
    "turnstile does not support an eggbeater reflector": (
        "El turnstile no admite el reflector de eggbeater."
    ),
    "turnstile height must keep both dipoles above ground": (
        "La altura del turnstile debe mantener ambos dipolos sobre el suelo."
    ),
    "dipole_length_m must exceed the conductor diameter": (
        "El largo del dipolo debe superar el diámetro del conductor."
    ),
    "phase_line_velocity_factor must not exceed 1": (
        "El factor de velocidad de la línea de fase no debe superar 1."
    ),
    "phase_line_electrical_length_deg must be between 0 and 360 degrees": (
        "El largo eléctrico de la línea de fase debe estar entre 0 y 360 grados."
    ),
}

_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must be between (?P<low>.+) and (?P<high>.+)$"),
        "{field} debe estar entre {low} y {high}.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must not exceed (?P<other>.+)$"),
        "{field} no debe superar {other}.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must be shorter than (?P<other>.+)$"),
        "{field} debe ser menor que {other}.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must be (?:greater|longer) than (?P<other>.+)$"),
        "{field} debe ser mayor que {other}.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must exceed (?P<other>.+)$"),
        "{field} debe superar {other}.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must be at least (?P<other>.+)$"),
        "{field} debe ser al menos {other}.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must be at most (?P<other>.+)$"),
        "{field} debe ser como máximo {other}.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must be positive(?: .*)?$"),
        "{field} debe ser positivo.",
    ),
    (
        re.compile(
            r"^(?P<field>[a-z][a-z0-9_]*) must be finite and non-negative$",
        ),
        "{field} debe ser finito y no negativo.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must not be negative$"),
        "{field} no debe ser negativo.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must be finite$"),
        "{field} debe ser finito.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must not be empty(?: when provided)?$"),
        "{field} no debe estar vacío.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must be inside (?P<other>.+)$"),
        "{field} debe quedar dentro de {other}.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must be horizontal$"),
        "{field} debe ser horizontal.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must be vertical$"),
        "{field} debe ser vertical.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must be parallel$"),
        "{field} debe ser paralelo.",
    ),
    (
        re.compile(r"^(?P<field>[a-z][a-z0-9_]*) must be all horizontal or all vertical$"),
        "{field} deben ser todos horizontales o todos verticales.",
    ),
)


_OPERAND_ES: dict[str, str] = {
    "every element": "cada elemento",
    "every element radius": "el radio de cada elemento",
    "half the total length": "la mitad de la longitud total",
    "one polygon side": "un lado del polígono",
    "the boom": "el boom",
    "the conductor diameter": "el diámetro del conductor",
    "the driven element": "el elemento alimentado",
    "the element list": "la lista de elementos",
    "the ground plane": "el plano de tierra",
    "the inner length": "la longitud de la sección central",
    "the polygon side": "el lado del polígono",
    "the stub": "el stub",
    "the stub length": "la longitud del stub",
    "the top of the vertical": "la parte superior de la vertical",
    "the total length": "la longitud total",
    "the vertical base": "la base de la vertical",
    "the loop conductor diameter": "el diámetro del conductor del lazo",
    "the vertical height": "la altura vertical",
    "the wire length": "la longitud del hilo",
    "twice the driven-element radius": "el doble del radio del elemento alimentado",
    "twice the largest element radius": "el doble del radio del elemento más grande",
}


def _field_label(field: str) -> str:
    return FIELD_LABELS_ES.get(field, field.replace("_", " "))


def _operand_label(operand: str) -> str:
    stripped = operand.strip()
    if stripped in FIELD_LABELS_ES:
        return FIELD_LABELS_ES[stripped]
    if stripped in _OPERAND_ES:
        return _OPERAND_ES[stripped]
    if stripped.startswith("twice "):
        return f"el doble de {_operand_label(stripped.removeprefix('twice '))}"
    if stripped.startswith("half "):
        return f"la mitad de {_operand_label(stripped.removeprefix('half '))}"
    return stripped


def _translate_pattern(message: str) -> str | None:
    for pattern, template in _PATTERNS:
        match = pattern.match(message)
        if match is None:
            continue
        values = match.groupdict()
        return template.format(
            field=_field_label(values["field"]),
            low=_operand_label(values.get("low", "")),
            high=_operand_label(values.get("high", "")),
            other=_operand_label(values.get("other", "")),
        )
    return None


def translate_validation_error(error: BaseException, translator: Translator) -> str:
    """Return a Spanish validation message when the language is Spanish."""

    if translator.language is not Language.SPANISH:
        return str(error)
    if isinstance(error, DomainValidationError):
        parts: list[str] = []
        for diagnostic in error.diagnostics:
            if diagnostic.severity.value != "error":
                continue
            translated = translator.optional(f"diagnostic.{diagnostic.code}")
            if translated:
                parts.append(translated)
        if parts:
            return " ".join(parts)
        return translator.t("error.validation_generic")
    message = str(error)
    exact = EXACT_SPANISH.get(message)
    if exact is not None:
        return exact
    pattern = _translate_pattern(message)
    if pattern is not None:
        return pattern
    field_match = re.match(r"^([a-z][a-z0-9_]*)\b", message)
    if field_match is not None and field_match.group(1) in FIELD_LABELS_ES:
        return translator.t(
            "error.validation_field",
            field=_field_label(field_match.group(1)),
        )
    return translator.t("error.validation_generic")
