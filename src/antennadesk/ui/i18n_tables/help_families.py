# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Translation table: English/Spanish help for antenna families."""

from __future__ import annotations

from ..language import Language

TRANSLATIONS: dict[str, dict[Language, str]] = {
    "help.custom.pattern_resolution": {
        Language.ENGLISH: (
            "Angular step between far-field pattern points. Smaller steps resolve "
            "lobes better but increase runtime and file size. Auto follows the "
            "template or selected bands."
        ),
        Language.SPANISH: (
            "Paso angular entre puntos del patrón de campo lejano. Pasos menores "
            "resuelven mejor los lóbulos pero aumentan el tiempo y el tamaño del "
            "archivo. Automática sigue la plantilla o las bandas seleccionadas."
        ),
    },
    "help.custom.pattern_frequencies": {
        Language.ENGLISH: (
            "Number of pattern snapshot frequencies. More snapshots increase "
            "runtime and file size; Auto follows the template or selected bands."
        ),
        Language.SPANISH: (
            "Cantidad de frecuencias de instantánea del patrón. Más instantáneas "
            "aumentan el tiempo y el tamaño del archivo; Automática sigue la "
            "plantilla o las bandas seleccionadas."
        ),
    },
    "help.biquad.loop_side": {
        Language.ENGLISH: "Side length of each square biquad loop.",
        Language.SPANISH: "Longitud del lado de cada bucle cuadrado del biquad.",
    },
    "help.discone.cone_height": {
        Language.ENGLISH: "Vertical height of the conical skirt from the feed to the base.",
        Language.SPANISH: "Altura vertical del cono desde la alimentación hasta la base.",
    },
    "help.discone.disc_radius": {
        Language.ENGLISH: "Radius of the top disc; with cone height it sets the aperture.",
        Language.SPANISH: "Radio del disco superior; junto con la altura del cono define la apertura.",
    },
    "help.yagi.radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.yagi.driven": {
        Language.ENGLISH: "Element-table row used as the driven element; it sets which wire is fed.",
        Language.SPANISH: "Fila de la tabla usada como elemento alimentado; define qué hilo se alimenta.",
    },
    "help.endfed.feed_height": {
        Language.ENGLISH: "Height of the feed point above ground for the end-fed wire.",
        Language.SPANISH: "Altura del punto de alimentación sobre el suelo para el hilo alimentado en el extremo.",
    },
    "help.endfed.end_height": {
        Language.ENGLISH: "Height of the far end of the wire; use it with feed height for a sloper.",
        Language.SPANISH: "Altura del extremo lejano del hilo; usala con la altura de alimentación para una inclinada.",
    },
    "help.endfed.bend_horizontal": {
        Language.ENGLISH: "Horizontal run after the inverted-L bend; ignored when the bend is disabled.",
        Language.SPANISH: "Tramo horizontal tras el codo en L invertida; se ignora si el codo está desactivado.",
    },
    "help.endfed.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.endfed.feed_section": {
        Language.ENGLISH: "Length of the vertical feed section before the radiator.",
        Language.SPANISH: "Longitud del tramo vertical de alimentación antes del radiador.",
    },
    "help.endfed.installation_return": {
        Language.ENGLISH: "Return path for the installation model: counterpoise, ground, or none.",
        Language.SPANISH: "Camino de retorno del modelo de instalación: contraantena, suelo o ninguno.",
    },
    "help.endfed.matching_capacitance": {
        Language.ENGLISH: "Capacitance of the matching capacitor in the transformer model.",
        Language.SPANISH: "Capacitancia del capacitor de adaptación en el modelo del transformador.",
    },
    "help.endfed.transformer_leakage": {
        Language.ENGLISH: "Leakage inductance of the transformer model; it affects the match at the feed.",
        Language.SPANISH: "Inductancia de fuga del modelo del transformador; afecta la adaptación en la alimentación.",
    },
    "help.fan.apex_height": {
        Language.ENGLISH: "Height of the common fan-dipole apex.",
        Language.SPANISH: "Altura del vértice común del dipolo abanico.",
    },
    "help.fan.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.hexbeam.driver_half": {
        Language.ENGLISH: "Length of one half of the driven element.",
        Language.SPANISH: "Longitud de una mitad del elemento alimentado.",
    },
    "help.hexbeam.reflector_half": {
        Language.ENGLISH: "Length of one half of the reflector element.",
        Language.SPANISH: "Longitud de una mitad del elemento reflector.",
    },
    "help.hexbeam.feed_gap": {
        Language.ENGLISH: "Gap between the two driven-element halves at the feed.",
        Language.SPANISH: "Separación entre las dos mitades del elemento alimentado en la alimentación.",
    },
    "help.inverted_l.horizontal_length": {
        Language.ENGLISH: "Length of the horizontal top run of the inverted L.",
        Language.SPANISH: "Longitud del tramo horizontal superior de la L invertida.",
    },
    "help.inverted_l.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.inverted_v.apex_height": {
        Language.ENGLISH: "Height of the inverted-V apex above ground.",
        Language.SPANISH: "Altura del vértice de la V invertida sobre el suelo.",
    },
    "help.inverted_v.leg_length": {
        Language.ENGLISH: "Length of each sloping leg of the inverted V.",
        Language.SPANISH: "Longitud de cada pierna inclinada de la V invertida.",
    },
    "help.inverted_v.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.j_pole.stub_length": {
        Language.ENGLISH: "Length of the matching stub below the radiator.",
        Language.SPANISH: "Longitud del stub de adaptación bajo el radiador.",
    },
    "help.j_pole.base_height": {
        Language.ENGLISH: "Height of the J-pole base above ground.",
        Language.SPANISH: "Altura de la base del J-pole sobre el suelo.",
    },
    "help.j_pole.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.magnetic_loop.diameter": {
        Language.ENGLISH: "Diameter of the loop conductor.",
        Language.SPANISH: "Diámetro del conductor del bucle.",
    },
    "help.magnetic_loop.height": {
        Language.ENGLISH: "Height of the loop center above ground.",
        Language.SPANISH: "Altura del centro del bucle sobre el suelo.",
    },
    "help.magnetic_loop.sides": {
        Language.ENGLISH: "Number of straight sides approximating the loop; more sides approach a circle.",
        Language.SPANISH: "Cantidad de lados rectos que aproximan el bucle; más lados se acercan a un círculo.",
    },
    "help.vertical.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.moxon.width": {
        Language.ENGLISH: "Overall width of the Moxon rectangle.",
        Language.SPANISH: "Ancho total del rectángulo Moxon.",
    },
    "help.moxon.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.ocfd.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.phased_vertical.element_count": {
        Language.ENGLISH: "Number of identical vertical elements in the array.",
        Language.SPANISH: "Cantidad de elementos verticales idénticos del arreglo.",
    },
    "help.quad_beam.element_count": {
        Language.ENGLISH: "Number of quad loops in the beam.",
        Language.SPANISH: "Cantidad de bucles quad del haz.",
    },
    "help.quad_beam.loop_side": {
        Language.ENGLISH: "Side length of each square quad loop.",
        Language.SPANISH: "Longitud del lado de cada bucle quad cuadrado.",
    },
    "help.ringo.ring_sides": {
        Language.ENGLISH: "Number of straight sides approximating the ring; more sides approach a circle.",
        Language.SPANISH: "Cantidad de lados rectos que aproximan el anillo; más lados se acercan a un círculo.",
    },
    "help.ringo.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.scv.horizontal_length": {
        Language.ENGLISH: "Length of the horizontal top run of the half-square.",
        Language.SPANISH: "Longitud del tramo horizontal superior de la media onda cuadrada.",
    },
    "help.scv.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.t2fd.lowest_frequency": {
        Language.ENGLISH: "Lowest frequency in the T2FD design band.",
        Language.SPANISH: "Frecuencia más baja de la banda de diseño del T2FD.",
    },
    "help.t2fd.highest_frequency": {
        Language.ENGLISH: "Highest frequency in the T2FD design band.",
        Language.SPANISH: "Frecuencia más alta de la banda de diseño del T2FD.",
    },
    "help.t2fd.length": {
        Language.ENGLISH: "Overall length of the terminated folded dipole.",
        Language.SPANISH: "Longitud total del dipolo plegado terminado.",
    },
    "help.t2fd.spacing": {
        Language.ENGLISH: "Spacing between the two T2FD conductors.",
        Language.SPANISH: "Separación entre los dos conductores del T2FD.",
    },
    "help.t2fd.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.g5rv.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.trap_dipole.low_band": {
        Language.ENGLISH: "Lower operating band of the trap dipole.",
        Language.SPANISH: "Banda inferior de operación del dipolo con trampas.",
    },
    "help.trap_dipole.high_band": {
        Language.ENGLISH: "Upper operating band selected by the trap.",
        Language.SPANISH: "Banda superior de operación seleccionada por la trampa.",
    },
    "help.trap_dipole.inner_length": {
        Language.ENGLISH: "Length of each inner radiator section, from the center to the trap.",
        Language.SPANISH: "Longitud de cada sección interna del radiador, del centro a la trampa.",
    },
    "help.trap_dipole.outer_length": {
        Language.ENGLISH: "Length of each outer section beyond the trap.",
        Language.SPANISH: "Longitud de cada sección externa más allá de la trampa.",
    },
    "help.trap_dipole.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.trap_yagi.element_count": {
        Language.ENGLISH: "Number of elements in the trap Yagi.",
        Language.SPANISH: "Cantidad de elementos del Yagi con trampas.",
    },
    "help.trap_yagi.driven_length": {
        Language.ENGLISH: "Length of the driven element before trap loading.",
        Language.SPANISH: "Longitud del elemento alimentado antes de la carga por trampa.",
    },
    "help.trap_yagi.reflector_spacing": {
        Language.ENGLISH: "Spacing from the driven element to the reflector.",
        Language.SPANISH: "Separación del elemento alimentado al reflector.",
    },
    "help.trap_yagi.director_spacing": {
        Language.ENGLISH: "Spacing between adjacent directors.",
        Language.SPANISH: "Separación entre directores adyacentes.",
    },
    "help.trap_yagi.reflector_scale": {
        Language.ENGLISH: "Length scale of the reflector relative to the driven element.",
        Language.SPANISH: "Escala de longitud del reflector respecto del elemento alimentado.",
    },
    "help.trap_yagi.director_scale": {
        Language.ENGLISH: "Length scale of the directors relative to the driven element.",
        Language.SPANISH: "Escala de longitud de los directores respecto del elemento alimentado.",
    },
    "help.vertical.base_height": {
        Language.ENGLISH: "Height of the vertical base above the selected ground model.",
        Language.SPANISH: "Altura de la base vertical sobre el modelo de suelo elegido.",
    },
    "help.vertical.loading_coil_q": {
        Language.ENGLISH: "Quality factor of the loading coil; lower Q means more coil loss.",
        Language.SPANISH: "Factor de calidad de la bobina de carga; un Q menor implica más pérdida.",
    },
    "help.zepp.radiator_length": {
        Language.ENGLISH: "Length of the Zepp radiator wire.",
        Language.SPANISH: "Longitud del hilo radiador del Zepp.",
    },
    "help.zepp.base_height": {
        Language.ENGLISH: "Height of the Zepp feed end above ground.",
        Language.SPANISH: "Altura del extremo de alimentación del Zepp sobre el suelo.",
    },
    "help.beverage.termination_enabled": {
        Language.ENGLISH: "Terminate the Beverage with a resistor matched to its surge impedance.",
        Language.SPANISH: "Terminá la Beverage con una resistencia adaptada a su impedancia característica.",
    },
    "help.biquad.reflector_enabled": {
        Language.ENGLISH: "Add a wire reflector behind the biquad loop.",
        Language.SPANISH: "Agregá un reflector de hilo detrás del bucle biquad.",
    },
    "help.loaded_dipole.link_open": {
        Language.ENGLISH: "Open the link at the loading-coil position instead of shorting it.",
        Language.SPANISH: "Abrí el enlace en la posición de la bobina de carga en lugar de cortocircuitarlo.",
    },
    "help.loaded_dipole.coil_enabled": {
        Language.ENGLISH: "Enable the loading coils in each dipole leg.",
        Language.SPANISH: "Activá las bobinas de carga en cada rama del dipolo.",
    },
    "help.vertical.loading_coil_enabled": {
        Language.ENGLISH: "Enable the loading coil on the vertical radiator.",
        Language.SPANISH: "Activá la bobina de carga en el radiador vertical.",
    },
    "help.vertical.top_hat_enabled": {
        Language.ENGLISH: "Add a top-hat capacitance hat to the vertical.",
        Language.SPANISH: "Agregá una capacidad de sombrero superior a la vertical.",
    },
    "help.endfed.counterpoise_enabled": {
        Language.ENGLISH: "Add a counterpoise wire as the installation return path.",
        Language.SPANISH: "Agregá un hilo de contraantena como camino de retorno de la instalación.",
    },
    "help.j_pole.folded": {
        Language.ENGLISH: "Use the folded Slim-Jim geometry instead of the classic J-pole.",
        Language.SPANISH: "Usá la geometría plegada Slim Jim en lugar del J-pole clásico.",
    },
    "help.fan.add_element": {
        Language.ENGLISH: "Add a fan-dipole element pair at the next length.",
        Language.SPANISH: "Agregá un par de elementos al dipolo abanico con la siguiente longitud.",
    },
    "help.fan.remove_element": {
        Language.ENGLISH: "Remove the selected fan-dipole element pair.",
        Language.SPANISH: "Quitá el par de elementos seleccionado del dipolo abanico.",
    },
    "help.yagi.add_element": {
        Language.ENGLISH: "Append an element row to the Yagi table.",
        Language.SPANISH: "Agregá una fila de elemento a la tabla del Yagi.",
    },
    "help.yagi.remove_element": {
        Language.ENGLISH: "Remove the selected Yagi element row.",
        Language.SPANISH: "Quitá la fila de elemento seleccionada del Yagi.",
    },
    "help.yagi.nbs_preset": {
        Language.ENGLISH: "Replace the edited Yagi geometry with the NBS five-element reference preset.",
        Language.SPANISH: "Reemplazá la geometría editada del Yagi con el preset de referencia NBS de cinco elementos.",
    },
    "help.t2fd.starting_dimensions": {
        Language.ENGLISH: "Replace the edited T2FD dimensions with values derived from the lowest frequency.",
        Language.SPANISH: "Reemplazá las dimensiones editadas del T2FD con valores derivados de la frecuencia más baja.",
    },
    "help.trap_dipole.starting_dimensions": {
        Language.ENGLISH: "Replace the edited trap-dipole dimensions with values derived from the bands.",
        Language.SPANISH: "Reemplazá las dimensiones editadas del dipolo con trampas con valores derivados de las bandas.",
    },
    "help.custom.add_wire": {
        Language.ENGLISH: "Append a wire row to the custom antenna geometry.",
        Language.SPANISH: "Agregá una fila de hilo a la geometría de la antena personalizada.",
    },
    "help.custom.remove_wire": {
        Language.ENGLISH: "Remove the selected wire row from the custom antenna.",
        Language.SPANISH: "Quitá la fila de hilo seleccionada de la antena personalizada.",
    },
    "help.custom.add_radials": {
        Language.ENGLISH: "Append radial wires around the current base point.",
        Language.SPANISH: "Agregá hilos radiales alrededor del punto de base actual.",
    },
    "help.g5rv.line_option": {
        Language.ENGLISH: "Published matching-line preset used by the G5RV or ZS6BKW model.",
        Language.SPANISH: "Preset publicado de línea de adaptación usado por el modelo G5RV o ZS6BKW.",
    },
    "help.g5rv.feed_height": {
        Language.ENGLISH: "Height of the feed line above ground.",
        Language.SPANISH: "Altura de la línea de alimentación sobre el suelo.",
    },
    "help.zs6bkw.variant": {
        Language.ENGLISH: "Published ZS6BKW variant used for the matching-line preset.",
        Language.SPANISH: "Variante publicada del ZS6BKW usada para el preset de línea de adaptación.",
    },
    "help.custom.wire_table": {
        Language.ENGLISH: "Wire coordinates are right-handed with X east, Y north, and Z up; values use the displayed length unit.",
        Language.SPANISH: "Las coordenadas de los hilos son dextrógiras con X al este, Y al norte y Z hacia arriba; los valores usan la unidad de longitud mostrada.",
    },
    "help.wire_dipole.field.height": {
        Language.ENGLISH: (
            "Height of the horizontal wire above ground; the feed and ends share this "
            "default height."
        ),
        Language.SPANISH: (
            "Altura del hilo horizontal sobre el suelo; la alimentación y los extremos "
            "usan esta altura por defecto."
        ),
    },
    "help.yagi.field.height": {
        Language.ENGLISH: (
            "Boom centerline height above ground; vertical polarization also uses it "
            "for element clearance."
        ),
        Language.SPANISH: (
            "Altura de la línea central del boom sobre el suelo; la polarización "
            "vertical también la usa para la separación de los elementos."
        ),
    },
    "help.yagi.field.polarization": {
        Language.ENGLISH: (
            "Vertical polarization keeps the boom horizontal and rotates the elements "
            "around it; height is the boom centerline."
        ),
        Language.SPANISH: (
            "La polarización vertical mantiene el boom horizontal y gira los elementos "
            "alrededor de él; la altura es la línea central del boom."
        ),
    },
    "help.moxon.field.polarization": {
        Language.ENGLISH: (
            "Vertical polarization turns the Moxon rectangle into a vertical-plane "
            "array; height stays the rectangle center."
        ),
        Language.SPANISH: (
            "La polarización vertical convierte el rectángulo Moxon en un arreglo en "
            "plano vertical; la altura sigue siendo el centro del rectángulo."
        ),
    },
    "help.moxon.field.height": {
        Language.ENGLISH: (
            "Height of the Moxon rectangle center above ground; it sets the modeled "
            "installation, not the rectangle size."
        ),
        Language.SPANISH: (
            "Altura del centro del rectángulo Moxon sobre el suelo; define la "
            "instalación modelada, no el tamaño del rectángulo."
        ),
    },
    "help.hexbeam.field.height": {
        Language.ENGLISH: (
            "Height of the hexbeam center above ground; the spreader geometry is "
            "rebuilt around this center."
        ),
        Language.SPANISH: (
            "Altura del centro del hexbeam sobre el suelo; la geometría de los "
            "separadores se reconstruye alrededor de este centro."
        ),
    },
    "help.trap_yagi.field.height": {
        Language.ENGLISH: (
            "Boom centerline height above ground; the trap elements keep their "
            "published spacing around it."
        ),
        Language.SPANISH: (
            "Altura de la línea central del boom sobre el suelo; los elementos con "
            "trampas mantienen su separación publicada alrededor de ella."
        ),
    },
    "help.phased_vertical.height": {
        Language.ENGLISH: (
            "Physical length of each vertical element above its base; spacing and "
            "phase set the array pattern."
        ),
        Language.SPANISH: (
            "Largo físico de cada elemento vertical sobre su base; la separación y "
            "la fase definen el patrón del arreglo."
        ),
    },
    "help.quad_beam.field.height": {
        Language.ENGLISH: (
            "Height of the driven loop center above ground; reflector and director "
            "loops share the same center height."
        ),
        Language.SPANISH: (
            "Altura del centro del lazo alimentado sobre el suelo; los lazos reflector "
            "y director comparten esa altura."
        ),
    },
    "help.dipole.field.spacing": {
        Language.ENGLISH: (
            "Separation between the two folded-dipole conductors; it does not apply to "
            "a straight wire dipole."
        ),
        Language.SPANISH: (
            "Separación entre los dos conductores del dipolo plegado; no se aplica a "
            "un dipolo de hilo recto."
        ),
    },
    "help.dipole.field.transformer_ratio": {
        Language.ENGLISH: (
            "Ideal feed transformer ratio. 1.0 shows the raw antenna impedance; 4:1 is "
            "typical for a folded dipole and 2:1 for a full-wave loop. Verify the "
            "residual SWR and add a matching network if needed."
        ),
        Language.SPANISH: (
            "Relación del transformador ideal. 1.0 muestra la impedancia cruda de la "
            "antena; 4:1 es lo típico para un dipolo plegado y 2:1 para un lazo de onda "
            "completa. Verificá la ROE residual y agregá una red de adaptación si hace "
            "falta."
        ),
    },
    "help.beverage.termination_resistance": {
        Language.ENGLISH: (
            "Termination resistor at the far end; it absorbs the traveling wave and "
            "reduces the back lobe."
        ),
        Language.SPANISH: (
            "Resistencia de terminación en el extremo lejano; absorbe la onda viajera y "
            "reduce el lóbulo trasero."
        ),
    },
    "help.beverage.transformer_ratio": {
        Language.ENGLISH: (
            "Ideal feed transformer ratio applied to the reported SWR; it does not "
            "change the wire geometry. 9:1 is a practical start for a 50 ohm system; "
            "1.0 shows the raw antenna impedance."
        ),
        Language.SPANISH: (
            "Relación ideal del transformador aplicada a la ROE informada; no cambia "
            "la geometría. 9:1 es un inicio práctico para 50 ohm; 1.0 muestra la "
            "impedancia cruda."
        ),
    },
    "help.biquad.kind": {
        Language.ENGLISH: (
            "Biquad variant; single and double biquads use different loop and reflector geometry."
        ),
        Language.SPANISH: (
            "Variante de biquad; el biquad simple y el doble usan geometrías de lazo y "
            "reflector diferentes."
        ),
    },
    "help.biquad.reflector_spacing": {
        Language.ENGLISH: "Distance from the driven loop to the reflector loop.",
        Language.SPANISH: "Distancia desde el lazo alimentado hasta el lazo reflector.",
    },
    "help.biquad.transformer_ratio": {
        Language.ENGLISH: (
            "Ideal feed transformer ratio applied to the reported SWR; it does not "
            "change the wire geometry. 4:1 is a practical starting point for the "
            "double biquad, but the feedpoint impedance is not independently validated."
        ),
        Language.SPANISH: (
            "Relación ideal del transformador aplicada a la ROE informada; no cambia "
            "la geometría de los hilos. 4:1 es un punto de partida práctico para el "
            "biquad doble, pero la impedancia de alimentación no está validada "
            "independientemente."
        ),
    },
    "help.discone.load_starting": {
        Language.ENGLISH: (
            "Set the cone and disc to a quarter-wave slant at the current frequency; "
            "keep the base height, feed gap, wire count, conductor, ground, and azimuth."
        ),
        Language.SPANISH: (
            "Ajusta el cono y el disco a una inclinación de cuarto de onda en la "
            "frecuencia actual; conserva la altura de base, la brecha, los hilos, el "
            "conductor, el suelo y el azimut."
        ),
    },
    "help.discone.cone_radius": {
        Language.ENGLISH: ("Radius of the cone base; the wire cone approximates a solid skirt."),
        Language.SPANISH: (
            "Radio de la base del cono; el cono de hilos aproxima una falda sólida."
        ),
    },
    "help.discone.disc_gap": {
        Language.ENGLISH: "Feed gap between the cone apex and the disc.",
        Language.SPANISH: "Separación de alimentación entre el vértice del cono y el disco.",
    },
    "help.discone.wire_count": {
        Language.ENGLISH: "Number of radial wires used to approximate the cone and disc.",
        Language.SPANISH: "Cantidad de hilos radiales usados para aproximar el cono y el disco.",
    },
    "help.endfed.design_matching_network": {
        Language.ENGLISH: (
            "Optional design-specific L-network on the primary side. The project "
            "network overrides it; the fixed internal unit is retained as fallback."
        ),
        Language.SPANISH: (
            "Red L opcional específica del diseño en el primario. La red de "
            "proyecto la anula; la unidad interna fija queda como respaldo."
        ),
    },
    "help.endfed.design_matching_auto": {
        Language.ENGLISH: (
            "Synthesize a lossless L-network from the current feedpoint impedance "
            "on the primary side. The values only populate the editor; review and "
            "apply them explicitly."
        ),
        Language.SPANISH: (
            "Sintetiza una red L sin pérdidas desde la impedancia actual del punto "
            "de alimentación en el primario. Los valores solo cargan el editor; "
            "revisalos y aplicalos explícitamente."
        ),
    },
    "help.endfed.design_matching_topology": {
        Language.ENGLISH: (
            "Choose an L, Pi, or T network. The visible component fields and the "
            "automatic design follow the selected topology."
        ),
        Language.SPANISH: (
            "Elegí una red L, Pi o T. Los campos de componentes visibles y el "
            "diseño automático siguen la topología seleccionada."
        ),
    },
    "help.endfed.design_matching_loaded_q": {
        Language.ENGLISH: (
            "Total loaded Q for a Pi or T automatic design. Zero selects an "
            "automatic value above the minimum; higher Q narrows the bandwidth."
        ),
        Language.SPANISH: (
            "Q total de diseño para un diseño automático Pi o T. Cero selecciona "
            "un valor automático por encima del mínimo; un Q mayor reduce el "
            "ancho de banda."
        ),
    },
    "help.endfed.design_matching_input_shunt_l": {
        Language.ENGLISH: "Input-side shunt inductance of the Pi network.",
        Language.SPANISH: "Inductancia paralelo del lado de entrada de la red Pi.",
    },
    "help.endfed.design_matching_input_shunt_c": {
        Language.ENGLISH: "Input-side shunt capacitance of the Pi network.",
        Language.SPANISH: "Capacidad paralelo del lado de entrada de la red Pi.",
    },
    "help.endfed.design_matching_output_shunt_l": {
        Language.ENGLISH: "Output-side shunt inductance of the Pi network.",
        Language.SPANISH: "Inductancia paralelo del lado de salida de la red Pi.",
    },
    "help.endfed.design_matching_output_shunt_c": {
        Language.ENGLISH: "Output-side shunt capacitance of the Pi network.",
        Language.SPANISH: "Capacidad paralelo del lado de salida de la red Pi.",
    },
    "help.endfed.design_matching_input_series_l": {
        Language.ENGLISH: "Input-side series inductance of the T network.",
        Language.SPANISH: "Inductancia serie del lado de entrada de la red T.",
    },
    "help.endfed.design_matching_input_series_c": {
        Language.ENGLISH: "Input-side series capacitance of the T network.",
        Language.SPANISH: "Capacidad serie del lado de entrada de la red T.",
    },
    "help.endfed.design_matching_output_series_l": {
        Language.ENGLISH: "Output-side series inductance of the T network.",
        Language.SPANISH: "Inductancia serie del lado de salida de la red T.",
    },
    "help.endfed.design_matching_output_series_c": {
        Language.ENGLISH: "Output-side series capacitance of the T network.",
        Language.SPANISH: "Capacidad serie del lado de salida de la red T.",
    },
    "help.endfed.design_matching_series_l": {
        Language.ENGLISH: "Series inductance of the design-specific L-network.",
        Language.SPANISH: "Inductancia serie de la red L específica del diseño.",
    },
    "help.endfed.design_matching_series_c": {
        Language.ENGLISH: "Series capacitance of the design-specific L-network.",
        Language.SPANISH: "Capacidad serie de la red L específica del diseño.",
    },
    "help.endfed.design_matching_shunt_l": {
        Language.ENGLISH: "Shunt inductance of the design-specific L-network.",
        Language.SPANISH: "Inductancia paralelo de la red L específica del diseño.",
    },
    "help.endfed.design_matching_shunt_c": {
        Language.ENGLISH: "Shunt capacitance of the design-specific L-network.",
        Language.SPANISH: "Capacidad paralelo de la red L específica del diseño.",
    },
    "help.endfed.design_matching_shunt_at_input": {
        Language.ENGLISH: (
            "Place the shunt element on the input side instead of the antenna side."
        ),
        Language.SPANISH: (
            "Ubica el elemento paralelo del lado de entrada en lugar del lado de la antena."
        ),
    },
    "help.endfed.common_mode_choke": {
        Language.ENGLISH: (
            "Optional measured feedpoint choke in series with the coax shield. "
            "The model holds R constant and realizes X as L or C; it is not a "
            "shack-end choke or a shield-transfer-impedance model."
        ),
        Language.SPANISH: (
            "Choke opcional medido en el punto de alimentación, en serie con la "
            "malla del coaxil. El modelo mantiene R constante y realiza X como L o "
            "C; no es un choke en el extremo del shack ni un modelo de impedancia "
            "de transferencia de la malla."
        ),
    },
    "help.endfed.common_mode_choke_resistance": {
        Language.ENGLISH: ("Measured series resistance of the choke at the measurement frequency."),
        Language.SPANISH: ("Resistencia serie medida del choke en la frecuencia de medición."),
    },
    "help.endfed.common_mode_choke_reactance": {
        Language.ENGLISH: (
            "Measured series reactance of the choke; positive is inductive and "
            "negative is capacitive."
        ),
        Language.SPANISH: (
            "Reactancia serie medida del choke; positiva es inductiva y negativa es capacitiva."
        ),
    },
    "help.endfed.common_mode_choke_frequency": {
        Language.ENGLISH: (
            "Frequency at which R and X were measured. Re-measure at the design "
            "frequency for the least extrapolation."
        ),
        Language.SPANISH: (
            "Frecuencia a la que se midieron R y X. Volvé a medir en la frecuencia "
            "de diseño para minimizar la extrapolación."
        ),
    },
    "help.endfed.common_mode_choke_source": {
        Language.ENGLISH: (
            "Traceable source or description of the choke measurement; required "
            "when the choke is enabled."
        ),
        Language.SPANISH: (
            "Fuente trazable o descripción de la medición del choke; obligatoria "
            "cuando el choke está habilitado."
        ),
    },
    "help.endfed.transformer_loss_model": {
        Language.ENGLISH: (
            "Optional measured 49:1 transformer loss table from Squash Practice; "
            "it is separate from mismatch loss and from the project balun loss."
        ),
        Language.SPANISH: (
            "Tabla opcional de pérdidas medidas del transformador 49:1 de Squash "
            "Practice; es independiente de la pérdida por desadaptación y del "
            "balún del proyecto."
        ),
    },
    "help.endfed.return_path": {
        Language.ENGLISH: (
            "Select the return conductor: legacy automatic, installation proxy, "
            "counterpoise, or a coax-shield wire approximation."
        ),
        Language.SPANISH: (
            "Elegí el conductor de retorno: automático heredado, proxy de "
            "instalación, contrapeso o aproximación de la malla del coaxil."
        ),
    },
    "help.endfed.counterpoise_length": {
        Language.ENGLISH: ("Counterpoise wire length; it is a real wire, not an ideal ground."),
        Language.SPANISH: ("Longitud del hilo de contrapeso; es un hilo real, no un suelo ideal."),
    },
    "help.endfed.counterpoise_height": {
        Language.ENGLISH: "Counterpoise height above ground.",
        Language.SPANISH: "Altura del contrapeso sobre el suelo.",
    },
    "help.endfed.counterpoise_azimuth": {
        Language.ENGLISH: "Counterpoise direction around the feed.",
        Language.SPANISH: "Dirección del contrapeso alrededor de la alimentación.",
    },
    "help.endfed.bend_enabled": {
        Language.ENGLISH: (
            "Use an inverted-L installation: a vertical rise from the feed followed by "
            "a horizontal run."
        ),
        Language.SPANISH: (
            "Usa una instalación en L invertida: un tramo vertical desde la alimentación "
            "seguido de un tramo horizontal."
        ),
    },
    "help.endfed.bend_vertical": {
        Language.ENGLISH: (
            "Wire length from the feed to the bend; the horizontal run is the rest of "
            "the total wire length."
        ),
        Language.SPANISH: (
            "Longitud de hilo desde la alimentación hasta el codo; el tramo horizontal "
            "es el resto de la longitud total."
        ),
    },
    "help.endfed.transformer_ratio": {
        Language.ENGLISH: (
            "Ideal transformer ratio; the antenna-side impedance is divided by this "
            "value for reports."
        ),
        Language.SPANISH: (
            "Relación ideal del transformador; la impedancia del lado de la antena se "
            "divide por este valor en los informes."
        ),
    },
    "help.endfed.transformer_model": {
        Language.ENGLISH: (
            "Ideal uses the ratio only. The measured 49:1 preset adds measured "
            "leakage, winding capacitance, and magnetizing inductance."
        ),
        Language.SPANISH: (
            "La relación ideal usa solo el cociente. El preset 49:1 medido agrega "
            "fuga, capacidad de bobinado e inductancia de magnetización medidas."
        ),
    },
    "help.endfed.loading_coil_inductance": {
        Language.ENGLISH: (
            "Series loading-coil inductance; the coil is ideal unless a resistance is entered."
        ),
        Language.SPANISH: (
            "Inductancia de la bobina serie; la bobina es ideal salvo que se ingrese "
            "una resistencia."
        ),
    },
    "help.endfed.loading_coil_offset": {
        Language.ENGLISH: "Distance from the feed to the loading coil.",
        Language.SPANISH: "Distancia desde la alimentación hasta la bobina de carga.",
    },
    "help.endfed.loading_coil_resistance": {
        Language.ENGLISH: "Series resistance of the loading coil; zero keeps it ideal.",
        Language.SPANISH: "Resistencia serie de la bobina de carga; cero la mantiene ideal.",
    },
    "help.endfed.loading_coil_q": {
        Language.ENGLISH: (
            "Coil Q at the design frequency; shown only when a series resistance is entered."
        ),
        Language.SPANISH: (
            "Q de la bobina en la frecuencia de diseño; se muestra solo cuando hay una "
            "resistencia serie."
        ),
    },
    "help.g5rv.line_impedance": {
        Language.ENGLISH: "Characteristic impedance of the matching line.",
        Language.SPANISH: "Impedancia característica de la línea de adaptación.",
    },
    "help.g5rv.line_length": {
        Language.ENGLISH: "Physical length of the matching line.",
        Language.SPANISH: "Longitud física de la línea de adaptación.",
    },
    "help.g5rv.velocity_factor": {
        Language.ENGLISH: (
            "Line velocity factor; it changes the electrical length of the matching section."
        ),
        Language.SPANISH: (
            "Factor de velocidad de la línea; cambia la longitud eléctrica del tramo de adaptación."
        ),
    },
    "help.hexbeam.load_starting": {
        Language.ENGLISH: (
            "Scale the published G3TXQ hexbeam to the current frequency; keep the "
            "installation height, conductor, ground, and azimuth."
        ),
        Language.SPANISH: (
            "Escala el hexbeam G3TXQ publicado a la frecuencia actual; conserva la "
            "altura de instalación, el conductor, el suelo y el azimut."
        ),
    },
    "help.hexbeam.tip_gap": {
        Language.ENGLISH: (
            "Insulating spacer between the driver tip and reflector end on each "
            "side; it is not a gap in the reflector wire."
        ),
        Language.SPANISH: (
            "Separador aislante entre la punta del excitado y el extremo del "
            "reflector en cada lado; no es una brecha en el hilo del reflector."
        ),
    },
    "help.hexbeam.field.frequency": {
        Language.ENGLISH: (
            "For a multi-band stack this is the primary/largest-band frequency. "
            "Changing it uniformly scales the selected published set only while "
            "the target stays inside that band; the result is reference-scaled."
        ),
        Language.SPANISH: (
            "Para una pila multibanda esta es la frecuencia de la banda "
            "primaria/más grande. Cambiarla escala uniformemente el set publicado "
            "solo mientras el objetivo permanezca dentro de esa banda; el "
            "resultado es una referencia escalada."
        ),
    },
    "help.hexbeam.active_band": {
        Language.ENGLISH: (
            "Choose which band's geometry is dimensioned and emphasized in the "
            "scene; the other bands stay visible. This is a view setting and is "
            "not saved with the design."
        ),
        Language.SPANISH: (
            "Elegí qué banda se acota y se resalta en la escena; las demás bandas "
            "siguen visibles. Es una preferencia de vista y no se guarda con el "
            "diseño."
        ),
    },
    "help.hexbeam.bands": {
        Language.ENGLISH: (
            "Published G3TXQ bands. Check boxes seed the stack; the table rows are "
            "editable and become the source of truth. The largest (lowest-frequency) "
            "band must be first; higher bands are nested inboard and stacked by "
            "vertical offset."
        ),
        Language.SPANISH: (
            "Bandas publicadas G3TXQ. Las casillas inician la pila; las filas son "
            "editables y pasan a ser la fuente de verdad. La banda más grande (menor "
            "frecuencia) va primero; las superiores se anidan y apilan por "
            "desplazamiento vertical."
        ),
    },
    "help.hexbeam.band_table": {
        Language.ENGLISH: (
            "Double-click a cell to edit the band label, frequency, half-lengths, "
            "gaps, or vertical offset. Rows must stay ordered from the lowest "
            "frequency (largest band) to the highest."
        ),
        Language.SPANISH: (
            "Hacé doble clic en una celda para editar la etiqueta, la frecuencia, "
            "las semilongitudes, las separaciones o el desplazamiento vertical. Las "
            "filas deben quedar ordenadas de menor a mayor frecuencia."
        ),
    },
    "help.hexbeam.add_band": {
        Language.ENGLISH: (
            "Append an empty band row. Fill every cell; up to six bands are supported."
        ),
        Language.SPANISH: (
            "Agrega una fila de banda vacía. Completá todas las celdas; se admiten "
            "hasta seis bandas."
        ),
    },
    "help.hexbeam.remove_band": {
        Language.ENGLISH: (
            "Remove the selected band row. Removing down to one row returns to a "
            "single-band design."
        ),
        Language.SPANISH: (
            "Quita la fila de banda seleccionada. Si queda una sola fila, se vuelve "
            "a un diseño de banda única."
        ),
    },
    "help.hexbeam.band_20m": {
        Language.ENGLISH: "Published 20 m row: 218 in driver half, 412 in reflector total, 24 in tip gap.",
        Language.SPANISH: "Fila publicada de 20 m: 218 in de semilongitud del excitado, 412 in de total del reflector, 24 in de separación de puntas.",
    },
    "help.hexbeam.band_17m": {
        Language.ENGLISH: "Published 17 m row: 169.5 in driver half, 321 in reflector total, 18.5 in tip gap.",
        Language.SPANISH: "Fila publicada de 17 m: 169,5 in de semilongitud del excitado, 321 in de total del reflector, 18,5 in de separación de puntas.",
    },
    "help.hexbeam.band_15m": {
        Language.ENGLISH: "Published 15 m row: 144.5 in driver half, 274.4 in reflector total, 16 in tip gap.",
        Language.SPANISH: "Fila publicada de 15 m: 144,5 in de semilongitud del excitado, 274,4 in de total del reflector, 16 in de separación de puntas.",
    },
    "help.hexbeam.band_12m": {
        Language.ENGLISH: "Published 12 m row: 121.7 in driver half, 232 in reflector total, 13.5 in tip gap.",
        Language.SPANISH: "Fila publicada de 12 m: 121,7 in de semilongitud del excitado, 232 in de total del reflector, 13,5 in de separación de puntas.",
    },
    "help.hexbeam.band_10m": {
        Language.ENGLISH: "Published 10 m row: 106.8 in driver half, 204.4 in reflector total, 12 in tip gap.",
        Language.SPANISH: "Fila publicada de 10 m: 106,8 in de semilongitud del excitado, 204,4 in de total del reflector, 12 in de separación de puntas.",
    },
    "help.hexbeam.band_6m": {
        Language.ENGLISH: "Published 6 m row from the K4KIO G3TXQ guide: 58.5 in driver half, 112.5 in reflector total, 6.5 in tip gap, 4 in below the 10 m element. The 6 m row is a starting dimension, not a performance claim.",
        Language.SPANISH: "Fila publicada de 6 m (K4KIO/G3TXQ): 58,5 in de semilongitud, 112,5 in de reflector, 6,5 in de separación y 4 in debajo de 10 m. Dimensión inicial, sin promesa de desempeño.",
    },
    "help.hexbeam.element_separation": {
        Language.ENGLISH: (
            "Small rearward fore-aft trim of the reflector U; it is not a "
            "center-to-center element spacing."
        ),
        Language.SPANISH: (
            "Pequeño ajuste longitudinal del reflector en U hacia atrás; no es una "
            "separación entre centros de elementos."
        ),
    },
    "help.hexbeam.turning_radius": {
        Language.ENGLISH: "Spreader tip radius from the center post.",
        Language.SPANISH: "Radio de la punta de los separadores desde el poste central.",
    },
    "help.inverted_l.vertical_height": {
        Language.ENGLISH: (
            "Physical length of the vertical section; base and top heights are "
            "installation dimensions."
        ),
        Language.SPANISH: (
            "Largo físico de la sección vertical; las alturas de base y superior "
            "son dimensiones de instalación."
        ),
    },
    "help.j_pole.radiator_height": {
        Language.ENGLISH: (
            "Physical length of the vertical radiator; base height and feed offset "
            "are installation dimensions."
        ),
        Language.SPANISH: (
            "Largo físico del radiador vertical; la altura de base y el offset de "
            "alimentación son dimensiones de instalación."
        ),
    },
    "help.j_pole.feed_offset": {
        Language.ENGLISH: "Feed-point distance above the stub.",
        Language.SPANISH: "Distancia del punto de alimentación por encima del stub.",
    },
    "help.j_pole.gap": {
        Language.ENGLISH: "Gap between the radiator and the stub.",
        Language.SPANISH: "Separación entre el radiador y el stub.",
    },
    "help.j_pole.spacing": {
        Language.ENGLISH: "Center-to-center spacing between the radiator and stub.",
        Language.SPANISH: "Separación entre centros del radiador y el stub.",
    },
    "help.loaded_dipole.link_offset": {
        Language.ENGLISH: "Distance from the center to the loading coil or link.",
        Language.SPANISH: "Distancia desde el centro hasta la bobina de carga o el enlace.",
    },
    "help.loaded_dipole.coil_inductance": {
        Language.ENGLISH: "Loading-coil inductance.",
        Language.SPANISH: "Inductancia de la bobina de carga.",
    },
    "help.loaded_dipole.coil_resistance": {
        Language.ENGLISH: "Series resistance of the loading coil; zero keeps it ideal.",
        Language.SPANISH: "Resistencia serie de la bobina de carga; cero la mantiene ideal.",
    },
    "help.magnetic_loop.capacitance": {
        Language.ENGLISH: (
            "Tuning capacitance; it sets the resonant frequency with the loop inductance."
        ),
        Language.SPANISH: (
            "Capacitancia de sintonía; define la frecuencia de resonancia junto con la "
            "inductancia del lazo."
        ),
    },
    "help.magnetic_loop.esr": {
        Language.ENGLISH: "Equivalent series resistance of the tuning capacitor.",
        Language.SPANISH: "Resistencia serie equivalente del capacitor de sintonía.",
    },
    "help.magnetic_loop.gap": {
        Language.ENGLISH: "Gap in the loop where the tuning capacitor is connected.",
        Language.SPANISH: "Separación en el lazo donde se conecta el capacitor de sintonía.",
    },
    "help.moxon.depth": {
        Language.ENGLISH: "Front-to-back depth of the Moxon rectangle.",
        Language.SPANISH: "Profundidad frontal-trasera del rectángulo Moxon.",
    },
    "help.moxon.reflector_tip": {
        Language.ENGLISH: "Reflector tip length beyond the side connector.",
        Language.SPANISH: "Longitud de la punta del reflector más allá del conector lateral.",
    },
    "help.moxon.driven_tip": {
        Language.ENGLISH: "Driven-element tip length beyond the side connector.",
        Language.SPANISH: "Longitud de la punta del elemento alimentado más allá del conector lateral.",
    },
    "help.ocfd.feed_offset": {
        Language.ENGLISH: (
            "Feed-point distance from the wire center as a fraction of total length."
        ),
        Language.SPANISH: (
            "Distancia del punto de alimentación desde el centro del hilo como fracción "
            "de la longitud total."
        ),
    },
    "help.ocfd.transformer_ratio": {
        Language.ENGLISH: (
            "Ideal transformer ratio; the antenna-side impedance is divided by this "
            "value for reports."
        ),
        Language.SPANISH: (
            "Relación ideal del transformador; la impedancia del lado de la antena se "
            "divide por este valor en los informes."
        ),
    },
    "help.stacked_yagi.max_top_height": {
        Language.ENGLISH: (
            "Optional mechanical ceiling for the highest conductor. The optimizer "
            "uses it as the upper bound for level spacing; zero leaves it unset."
        ),
        Language.SPANISH: (
            "Techo mecánico opcional para el conductor más alto. El optimizador lo "
            "usa como límite superior de la separación entre niveles; cero lo deja "
            "sin definir."
        ),
    },
    "help.stacked_yagi.level_count": {
        Language.ENGLISH: "Number of identical Yagi levels; two to four.",
        Language.SPANISH: "Cantidad de niveles Yagi idénticos; de dos a cuatro.",
    },
    "help.stacked_yagi.spacing": {
        Language.ENGLISH: (
            "Vertical distance between the booms of adjacent levels. It must be "
            "longer than the longest element for vertical polarization."
        ),
        Language.SPANISH: (
            "Distancia vertical entre los boms de niveles adyacentes. Debe ser "
            "mayor que el elemento más largo para polarización vertical."
        ),
    },
    "help.stacked_yagi.phase_step": {
        Language.ENGLISH: (
            "Progressive phase applied to each additional level relative to level 1."
        ),
        Language.SPANISH: ("Fase progresiva aplicada a cada nivel adicional respecto del nivel 1."),
    },
    "help.stacked_yagi.amplitude_ratio": {
        Language.ENGLISH: (
            "Ideal voltage ratio of every additional level relative to the primary "
            "feed; 1.0 is an equal-amplitude progression."
        ),
        Language.SPANISH: (
            "Relación de tensión ideal de cada nivel adicional respecto de la "
            "alimentación principal; 1,0 es una progresión de igual amplitud."
        ),
    },
    "help.stacked_yagi.feed_mode": {
        Language.ENGLISH: (
            "Ideal uses the phase-step field. Splitter + phase lines derives it "
            "from the extra line length. Co-simulated network uses NEC lines. "
            "Wilkinson solves a real divider with the N-port solver."
        ),
        Language.SPANISH: (
            "Ideal usa el escalón de fase. Divisor + líneas de fase lo deriva del "
            "largo adicional. La red co-simulada usa líneas NEC. Wilkinson resuelve "
            "un divisor real con el solver N-port."
        ),
    },
    "help.stacked_yagi.splitter_design_frequency": {
        Language.ENGLISH: (
            "Frequency where the Wilkinson branches are quarter-wave; zero uses "
            "the Yagi design frequency. The divider is narrowband."
        ),
        Language.SPANISH: (
            "Frecuencia donde las ramas del Wilkinson son de cuarto de onda; cero "
            "usa la frecuencia de diseño del Yagi. El divisor es de banda angosta."
        ),
    },
    "help.stacked_yagi.level_matching": {
        Language.ENGLISH: (
            "Each level has its own optional L, Pi, or T network between the "
            "Wilkinson feed line and the level. Opens the matching-network editor."
        ),
        Language.SPANISH: (
            "Cada nivel tiene su propia red L, Pi o T opcional entre la línea del "
            "Wilkinson y el nivel. Abre el editor de red de adaptación."
        ),
    },
    "help.stacked_yagi.branch_loss": {
        Language.ENGLISH: (
            "Matched attenuation of each Wilkinson quarter-wave branch in dB per "
            "100 m. It is applied by the N-port solver and included in divider "
            "loss and S-parameters; feed-line loss remains a separate field."
        ),
        Language.SPANISH: (
            "Atenuación adaptada de cada rama de cuarto de onda del Wilkinson en dB "
            "por 100 m. La aplica el solver N-port y se incluye en la pérdida y los "
            "parámetros S del divisor; la pérdida de línea sigue siendo otro campo."
        ),
    },
    "help.stacked_yagi.isolation_capacitance": {
        Language.ENGLISH: (
            "Parallel parasitic capacitance across every Wilkinson isolation "
            "resistor. Together with the series inductance it makes return loss "
            "and isolation frequency-dependent."
        ),
        Language.SPANISH: (
            "Capacidad parásita en paralelo con cada resistencia de aislación del "
            "Wilkinson. Junto con la inductancia serie, hace que la ROE de entrada "
            "y la aislación varíen con la frecuencia."
        ),
    },
    "help.stacked_yagi.isolation_inductance": {
        Language.ENGLISH: (
            "Series parasitic inductance added to every Wilkinson isolation "
            "resistor. The solver uses the resulting R-L impedance at each "
            "frequency, so return loss and isolation become frequency-dependent."
        ),
        Language.SPANISH: (
            "Inductancia parásita serie agregada a cada resistencia de aislación "
            "del Wilkinson. El solver usa la impedancia R-L resultante en cada "
            "frecuencia, por lo que la ROE de entrada y la aislación varían con la "
            "frecuencia."
        ),
    },
    "help.stacked_yagi.branch_tolerance": {
        Language.ENGLISH: (
            "Symmetric percentage tolerance on every Wilkinson branch impedance. "
            "The worst-case summary evaluates deterministic high, low, and "
            "single-branch corners at the design frequency."
        ),
        Language.SPANISH: (
            "Tolerancia porcentual simétrica sobre la impedancia de cada rama del "
            "Wilkinson. El resumen del peor caso evalúa esquinas altas, bajas y de "
            "una sola rama a la frecuencia de diseño."
        ),
    },
    "help.stacked_yagi.isolation_tolerance": {
        Language.ENGLISH: (
            "Symmetric percentage tolerance on every Wilkinson isolation resistor. "
            "The worst-case summary evaluates deterministic high, low, and "
            "single-resistor corners at the design frequency."
        ),
        Language.SPANISH: (
            "Tolerancia porcentual simétrica sobre cada resistencia de aislación del "
            "Wilkinson. El resumen del peor caso evalúa esquinas altas, bajas y de "
            "una sola resistencia a la frecuencia de diseño."
        ),
    },
    "help.stacked_yagi.level_transformer": {
        Language.ENGLISH: (
            "Ideal impedance transformer at this Wilkinson level, written as an "
            "impedance ratio. 1:1 means no transformer. The feed sees the antenna "
            "impedance divided by this value."
        ),
        Language.SPANISH: (
            "Transformador de impedancia ideal en este nivel del Wilkinson, expresado "
            "como relación de impedancia. 1:1 significa sin transformador. La "
            "alimentación ve la impedancia de antena dividida por este valor."
        ),
    },
    "help.stacked_yagi.reference_line": {
        Language.ENGLISH: (
            "Physical splitter-to-level-1 line length. Phase-line mode uses only "
            "the additional length to set phase; network mode co-simulates this "
            "reference line and applies its matched plus mismatch loss."
        ),
        Language.SPANISH: (
            "Largo físico de la línea del divisor al nivel 1. El modo de líneas "
            "de fase solo usa el largo adicional para fijar la fase; el modo red "
            "co-simula esta línea y aplica pérdida adaptada más desadapto."
        ),
    },
    "help.stacked_yagi.line_increment": {
        Language.ENGLISH: (
            "Extra line length per higher level. Phase-line mode derives the "
            "phase step; network mode uses the physical length at every frequency "
            "and applies matched plus mismatch loss."
        ),
        Language.SPANISH: (
            "Largo adicional de línea por nivel superior. El modo de líneas de "
            "fase deriva el escalón; el modo red usa el largo físico en cada "
            "frecuencia y aplica pérdida adaptada más desadapto."
        ),
    },
    "help.stacked_yagi.velocity_factor": {
        Language.ENGLISH: "Coaxial velocity factor, between 0 and 1.",
        Language.SPANISH: "Factor de velocidad del coaxil, entre 0 y 1.",
    },
    "help.stacked_yagi.line_z0": {
        Language.ENGLISH: (
            "Nominal phase-line characteristic impedance; recorded for construction."
        ),
        Language.SPANISH: (
            "Impedancia característica nominal de la línea de fase; se registra para "
            "la construcción."
        ),
    },
    "help.stacked_yagi.line_loss": {
        Language.ENGLISH: (
            "Matched phase-line loss in dB per 100 m. Network mode adds a load-"
            "mismatch correction from each port impedance; the primary SWR stays "
            "lossless and the input-impedance shift is not re-solved."
        ),
        Language.SPANISH: (
            "Pérdida de línea adaptada en dB por 100 m. El modo red agrega una "
            "corrección por desadapto de cada puerto; la ROE primaria queda sin "
            "pérdidas y no se recalcula el corrimiento de impedancia de entrada."
        ),
    },
    "help.stacked_yagi.splitter_loss": {
        Language.ENGLISH: (
            "Excess loss beyond the ideal equal power division; it reduces realized "
            "gain in phase-line mode."
        ),
        Language.SPANISH: (
            "Pérdida extra más allá de la división ideal de potencia; reduce la "
            "ganancia realizada en modo de líneas de fase."
        ),
    },
    "help.stacked_yagi.load_starting": {
        Language.ENGLISH: (
            "Rebuild the base Yagi from the NBS starting preset at the current "
            "frequency and set a half-wave level spacing; keep the count, phase, "
            "amplitude ratio, conductor, and ground."
        ),
        Language.SPANISH: (
            "Reconstruye el Yagi base con el preset inicial NBS en la frecuencia "
            "actual y fija una separación de media onda; conserva la cantidad, la "
            "fase, la relación de amplitud, el conductor y el suelo."
        ),
    },
    "help.dual_polarization_yagi.mode": {
        Language.ENGLISH: (
            "H and V drive one copy and leave the other port open. RHCP/LHCP use "
            "equal ideal sources with the V copy at -90°/+90° for the declared "
            "forward axis. Custom keeps the requested ideal amplitude and phase."
        ),
        Language.SPANISH: (
            "H y V alimentan una copia y dejan el otro puerto abierto. RHCP/LHCP usan "
            "fuentes ideales iguales con la copia V a -90°/+90° para el eje frontal "
            "declarado. Personalizado conserva la amplitud y fase ideales pedidas."
        ),
    },
    "help.dual_polarization_yagi.spacing": {
        Language.ENGLISH: (
            "Center-to-center longitudinal separation of the H and V copies. Default "
            "is 0.025 wavelength; the allowed range is 0.01 to 0.10 wavelength. Zero "
            "or coincident feeds are rejected."
        ),
        Language.SPANISH: (
            "Separación longitudinal entre centros de las copias H y V. Por defecto "
            "0,025 longitudes de onda; el rango permitido es 0,01 a 0,10. Se rechazan "
            "la separación cero y las alimentaciones coincidentes."
        ),
    },
    "help.dual_polarization_yagi.custom_amplitude": {
        Language.ENGLISH: (
            "Ideal vertical-source amplitude relative to the horizontal source in "
            "Custom mode. This is not a hybrid or feed-network model."
        ),
        Language.SPANISH: (
            "Amplitud ideal de la fuente vertical respecto de la horizontal en modo "
            "Personalizado. No es un modelo de híbrido ni de red de alimentación."
        ),
    },
    "help.dual_polarization_yagi.custom_phase": {
        Language.ENGLISH: (
            "Ideal vertical-source phase relative to the horizontal source in Custom "
            "mode. Use the RHCP/LHCP modes for the conventional ±90° excitation."
        ),
        Language.SPANISH: (
            "Fase ideal de la fuente vertical respecto de la horizontal en modo "
            "Personalizado. Usá los modos RHCP/LHCP para la excitación convencional "
            "de ±90°."
        ),
    },
    "help.dual_polarization_yagi.feed_mode": {
        Language.ENGLISH: (
            "Ideal H/V sources keep the DP2 behavior. The branch-line quadrature "
            "hybrid is available only for RHCP/LHCP and makes the hybrid input the "
            "CP system SWR reference."
        ),
        Language.SPANISH: (
            "Las fuentes H/V ideales conservan el comportamiento DP2. El híbrido de "
            "cuadratura de línea ramificada solo está disponible para RHCP/LHCP y "
            "hace que la entrada del híbrido sea la referencia de ROE del sistema CP."
        ),
    },
    "help.dual_polarization_yagi.hybrid_group": {
        Language.ENGLISH: (
            "Bounded ideal branch-line hybrid: four quarter-wave arms, an internal "
            "isolated termination, and two feed lines to the H/V antenna ports. It is "
            "narrowband and uses no measured hybrid data."
        ),
        Language.SPANISH: (
            "Híbrido de línea ramificada ideal y acotado: cuatro ramas de cuarto de "
            "onda, una terminación aislada interna y dos líneas a los puertos H/V. Es "
            "de banda estrecha y no usa datos medidos del híbrido."
        ),
    },
    "help.dual_polarization_yagi.hybrid_design_frequency": {
        Language.ENGLISH: (
            "Design frequency where the four hybrid arms are quarter-wave. Auto uses "
            "the antenna design frequency. The network is solved at every sweep "
            "frequency but is not broadband."
        ),
        Language.SPANISH: (
            "Frecuencia de diseño donde las cuatro ramas del híbrido son de cuarto de "
            "onda. Auto usa la frecuencia de diseño de la antena. La red se resuelve "
            "en cada frecuencia del barrido pero no es de banda ancha."
        ),
    },
    "help.dual_polarization_yagi.hybrid_z0": {
        Language.ENGLISH: (
            "Reference impedance for the hybrid arms, the two feed lines, the SWR, "
            "and the internal isolated termination."
        ),
        Language.SPANISH: (
            "Impedancia de referencia de las ramas del híbrido, las dos líneas, la ROE "
            "y la terminación aislada interna."
        ),
    },
    "help.dual_polarization_yagi.branch_loss": {
        Language.ENGLISH: (
            "Matched loss per 100 m applied to each hybrid arm. It is a bounded "
            "approximation, not a measured hybrid loss model."
        ),
        Language.SPANISH: (
            "Pérdida adaptada por cada 100 m aplicada a cada rama del híbrido. Es una "
            "aproximación acotada, no un modelo de pérdida medido."
        ),
    },
    "help.dual_polarization_yagi.branch_length_tolerance": {
        Language.ENGLISH: (
            "Symmetric percentage error applied to each hybrid arm length in the "
            "deterministic tolerance corners. It is not a direct phase slider."
        ),
        Language.SPANISH: (
            "Error porcentual simétrico aplicado al largo de cada rama del híbrido "
            "en las esquinas deterministas. No es un control directo de fase."
        ),
    },
    "help.dual_polarization_yagi.branch_impedance_tolerance": {
        Language.ENGLISH: (
            "Symmetric percentage error applied to each hybrid arm impedance in the "
            "deterministic tolerance corners. It is not a direct amplitude slider."
        ),
        Language.SPANISH: (
            "Error porcentual simétrico aplicado a la impedancia de cada rama del "
            "híbrido en las esquinas deterministas. No es un control directo de "
            "amplitud."
        ),
    },
    "help.dual_polarization_yagi.feed_line_h": {
        Language.ENGLISH: (
            "Physical line from the horizontal hybrid output to the H antenna port. "
            "Zero means a direct connection. The line uses the system impedance."
        ),
        Language.SPANISH: (
            "Línea física desde la salida horizontal del híbrido al puerto H. Cero "
            "significa conexión directa. La línea usa la impedancia del sistema."
        ),
    },
    "help.dual_polarization_yagi.feed_line_v": {
        Language.ENGLISH: (
            "Physical line from the vertical hybrid output to the V antenna port. "
            "Zero means a direct connection. The line uses the system impedance."
        ),
        Language.SPANISH: (
            "Línea física desde la salida vertical del híbrido al puerto V. Cero "
            "significa conexión directa. La línea usa la impedancia del sistema."
        ),
    },
    "help.dual_polarization_yagi.feed_line_velocity": {
        Language.ENGLISH: (
            "Velocity factor of both internal port lines. It sets their electrical "
            "length at every solver frequency."
        ),
        Language.SPANISH: (
            "Factor de velocidad de ambas líneas internas. Fija su largo eléctrico en "
            "cada frecuencia del solver."
        ),
    },
    "help.dual_polarization_yagi.feed_line_loss": {
        Language.ENGLISH: (
            "Matched loss per 100 m for both internal port lines; it is applied with "
            "the actual line length and mismatch."
        ),
        Language.SPANISH: (
            "Pérdida adaptada por cada 100 m para ambas líneas internas; se aplica con "
            "el largo real y el desadapto."
        ),
    },
    "help.dual_polarization_yagi.port_matching": {
        Language.ENGLISH: (
            "Optional ideal L, Pi, or T network at each antenna port. It is placed "
            "after the port line, at the antenna end."
        ),
        Language.SPANISH: (
            "Red L, Pi o T ideal opcional en cada puerto de antena. Se ubica después "
            "de la línea de puerto, en el extremo de la antena."
        ),
    },
    "help.dual_polarization_yagi.port_transformer": {
        Language.ENGLISH: (
            "Optional ideal transformer ratio at each antenna port. A ratio r means "
            "the feed sees the antenna impedance divided by r."
        ),
        Language.SPANISH: (
            "Relación de transformador ideal opcional en cada puerto de antena. Una "
            "relación r hace que la alimentación vea la impedancia de antena dividida "
            "por r."
        ),
    },
    "help.phased_vertical.load_starting": {
        Language.ENGLISH: (
            "Set the element length, spacing, and radial length to a quarter wave at "
            "the current frequency; keep the base height, phase, taper, radial count, "
            "conductor, ground, and azimuth."
        ),
        Language.SPANISH: (
            "Ajusta el largo de los elementos, la separación y el largo de los radiales "
            "a un cuarto de onda en la frecuencia actual; conserva la altura de base, la "
            "fase, la taper, la cantidad de radiales, el conductor, el suelo y el azimut."
        ),
    },
    "help.phased_vertical.amplitude_taper": {
        Language.ENGLISH: "Relative amplitude applied across the vertical elements.",
        Language.SPANISH: "Amplitud relativa aplicada a los elementos verticales.",
    },
    "help.phased_vertical.phase_step": {
        Language.ENGLISH: "Progressive phase difference between adjacent vertical elements.",
        Language.SPANISH: "Diferencia de fase progresiva entre elementos verticales adyacentes.",
    },
    "help.phased_vertical.spacing": {
        Language.ENGLISH: "Center-to-center spacing between adjacent vertical elements.",
        Language.SPANISH: "Separación entre centros de elementos verticales adyacentes.",
    },
    "help.quad_beam.load_starting": {
        Language.ENGLISH: (
            "Set the loop side to a quarter wave and the spacing to a fifth wave "
            "at the current frequency; keep the installation height, conductor, "
            "ground, scales, and transformer."
        ),
        Language.SPANISH: (
            "Ajusta el lado del lazo a un cuarto de onda y la separación a un quinto "
            "de onda en la frecuencia actual; conserva la altura de instalación, el "
            "conductor, el suelo, los factores y el transformador."
        ),
    },
    "help.quad_beam.director_scale": {
        Language.ENGLISH: "Scale factor applied to the director loop size.",
        Language.SPANISH: "Factor de escala aplicado al tamaño del lazo director.",
    },
    "help.quad_beam.reflector_scale": {
        Language.ENGLISH: "Scale factor applied to the reflector loop size.",
        Language.SPANISH: "Factor de escala aplicado al tamaño del lazo reflector.",
    },
    "help.quad_beam.director_spacing": {
        Language.ENGLISH: "Boom-axis spacing from the driven loop to the director.",
        Language.SPANISH: "Separación sobre el boom desde el lazo alimentado hasta el director.",
    },
    "help.quad_beam.reflector_spacing": {
        Language.ENGLISH: "Boom-axis spacing from the reflector to the driven loop.",
        Language.SPANISH: "Separación sobre el boom desde el reflector hasta el lazo alimentado.",
    },
    "help.quad_beam.transformer_ratio": {
        Language.ENGLISH: (
            "Ideal feed transformer ratio applied to the reported SWR; it does not "
            "change the wire geometry. 4:1 is a practical starting point for the "
            "2-element quad and 2:1 for the 3-element quad; the feedpoint impedance "
            "is not independently validated."
        ),
        Language.SPANISH: (
            "Relación ideal del transformador aplicada a la ROE informada; no cambia "
            "la geometría de los hilos. 4:1 es un punto de partida práctico para el "
            "quad de 2 elementos y 2:1 para el de 3; la impedancia no está validada "
            "independientemente."
        ),
    },
    "help.log_periodic.frequency_low": {
        Language.ENGLISH: (
            "Lowest design frequency. Changing it scales the element lengths and "
            "keeps the band ratio."
        ),
        Language.SPANISH: (
            "Frecuencia de diseño más baja. Al cambiarla se escalan los elementos "
            "y se mantiene la relación de banda."
        ),
    },
    "help.log_periodic.frequency_high": {
        Language.ENGLISH: "Highest design frequency. The reference 10 m array covers 28-30 MHz.",
        Language.SPANISH: "Frecuencia de diseño más alta. La referencia de 10 m cubre 28-30 MHz.",
    },
    "help.log_periodic.longest_element": {
        Language.ENGLISH: (
            "Physical tip-to-tip length of the rear element. The other lengths "
            "and spacings follow tau and sigma."
        ),
        Language.SPANISH: (
            "Largo físico punta a punta del elemento trasero. Los demás largos y "
            "separaciones siguen tau y sigma."
        ),
    },
    "help.log_periodic.tau": {
        Language.ENGLISH: (
            "Ratio between adjacent element lengths and spacings (0.50-0.98). "
            "Higher tau increases gain and the number of elements."
        ),
        Language.SPANISH: (
            "Relación entre largos y separaciones de elementos adyacentes "
            "(0,50-0,98). Mayor tau aumenta la ganancia y la cantidad de elementos."
        ),
    },
    "help.log_periodic.sigma": {
        Language.ENGLISH: (
            "First spacing divided by twice the longest element (0.02-0.20). "
            "Higher sigma lengthens the boom."
        ),
        Language.SPANISH: (
            "Primera separación dividida por el doble del elemento más largo "
            "(0,02-0,20). Mayor sigma alarga el boom."
        ),
    },
    "help.log_periodic.element_count": {
        Language.ENGLISH: (
            "Number of straight dipole elements. The rear element is the longest "
            "and the front element is fed."
        ),
        Language.SPANISH: (
            "Cantidad de dipolos rectos. El elemento trasero es el más largo y el "
            "frontal es el alimentado."
        ),
    },
    "help.log_periodic.phase_line_impedance": {
        Language.ENGLISH: (
            "Characteristic impedance of the transposed phase line. NEC models it "
            "as an ideal lossless two-port."
        ),
        Language.SPANISH: (
            "Impedancia característica de la línea de fase transpuesta. NEC la "
            "modela como un cuadripolo ideal sin pérdidas."
        ),
    },
    "help.log_periodic.phase_line_velocity_factor": {
        Language.ENGLISH: (
            "Velocity factor of the phase line; the electrical length is the "
            "physical spacing divided by this value."
        ),
        Language.SPANISH: (
            "Factor de velocidad de la línea de fase; el largo eléctrico es la "
            "separación física dividida por este valor."
        ),
    },
    "help.log_periodic.feed_transformer_ratio": {
        Language.ENGLISH: (
            "Ideal transformer ratio at the feed. It is applied in post-processing, "
            "not as a wire or a solver load."
        ),
        Language.SPANISH: (
            "Relación de transformación ideal en la alimentación. Se aplica en "
            "post-proceso, no como hilo ni carga del solver."
        ),
    },
    "help.log_periodic.reference_preset": {
        Language.ENGLISH: (
            "Reset tau, sigma, element count, diameter, phase line, and feed to "
            "the published Cebik 10 m reference at the current low frequency."
        ),
        Language.SPANISH: (
            "Restablece tau, sigma, cantidad de elementos, diámetro, línea de fase "
            "y alimentación a la referencia publicada de Cebik para 10 m en la "
            "frecuencia baja actual."
        ),
    },
    "help.log_periodic.table": {
        Language.ENGLISH: (
            "Read-only element schedule. Lengths and spacings are generated from "
            "the longest element, tau, and sigma."
        ),
        Language.SPANISH: (
            "Tabla de elementos de solo lectura. Los largos y separaciones se "
            "generan desde el elemento más largo, tau y sigma."
        ),
    },
    "help.log_periodic.evidence": {
        Language.ENGLISH: (
            "Level B evidence: a published NEC-4 comparison, not a measurement. "
            "The model omits the balun, feed-line loss, rear stub, boom, and mast."
        ),
        Language.SPANISH: (
            "Evidencia nivel B: comparación con un modelo NEC-4 publicado, no una "
            "medición. El modelo omite balun, pérdida de línea, stub trasero, boom "
            "y mástil."
        ),
    },
    "help.log_periodic.geometry_summary": {
        Language.ENGLISH: (
            "Boom length, extreme element lengths, and phase-line impedance of the "
            "current geometry."
        ),
        Language.SPANISH: (
            "Largo del boom, elementos extremos e impedancia de la línea de fase "
            "de la geometría actual."
        ),
    },
    "help.ringo.radiator_height": {
        Language.ENGLISH: (
            "Physical length of the vertical radiator above the matching ring; ring "
            "height is an installation dimension."
        ),
        Language.SPANISH: (
            "Largo físico del radiador vertical sobre el anillo de adaptación; la "
            "altura del anillo es una dimensión de instalación."
        ),
    },
    "help.ringo.ring_diameter": {
        Language.ENGLISH: "Diameter of the matching ring.",
        Language.SPANISH: "Diámetro del anillo de adaptación.",
    },
    "help.ringo.ring_height": {
        Language.ENGLISH: "Height of the matching ring above ground.",
        Language.SPANISH: "Altura del anillo de adaptación sobre el suelo.",
    },
    "help.cobweb.band": {
        Language.ENGLISH: (
            "Band label from the G3TXQ table. Keep the 20/17/15/12/10 m order "
            "when you use the catalog preset."
        ),
        Language.SPANISH: (
            "Etiqueta de banda de la tabla G3TXQ. Mantené el orden 20/17/15/12/10 m "
            "al usar el preset del catálogo."
        ),
    },
    "help.cobweb.bands": {
        Language.ENGLISH: (
            "One row per band. The wire length is the published cut on each side "
            "of the feedpoint; the corner and tip-gap columns are derived."
        ),
        Language.SPANISH: (
            "Una fila por banda. El largo de hilo es el corte publicado a cada "
            "lado del feed; las columnas de esquina y separación son derivadas."
        ),
    },
    "help.cobweb.active_band": {
        Language.ENGLISH: (
            "The solver simulates one Cobweb band at a time because the shared "
            "feed couples the elements. Analyze Bands runs each selected band; "
            "the drawing still shows all five."
        ),
        Language.SPANISH: (
            "El solver simula una banda por vez porque la alimentación común "
            "acopla los elementos. Analizar bandas ejecuta cada banda; el dibujo "
            "muestra las cinco."
        ),
    },
    "help.cobweb.half_length": {
        Language.ENGLISH: (
            "Published wire length on each side of the feedpoint, not the total "
            "dipole length. The total conductor for one band is twice this value; "
            "the corner radius scales with the wire when you edit it."
        ),
        Language.SPANISH: (
            "Largo de hilo publicado a cada lado del punto de alimentación, no el "
            "largo total del dipolo. El conductor total de una banda es el doble; "
            "el radio de esquina escala con el hilo al editarlo."
        ),
    },
    "help.cobweb.center_to_corner": {
        Language.ENGLISH: (
            "Installation distance from the square center to a wire corner. The "
            "wire length is authoritative; the square is enlarged only when the "
            "published length would close the left-side tip gap."
        ),
        Language.SPANISH: (
            "Distancia de instalación desde el centro del cuadrado hasta una esquina "
            "del hilo. El largo del hilo es la autoridad; el cuadrado se agranda "
            "solo cuando el largo publicado cerraría la separación de puntas."
        ),
    },
    "help.cobweb.tip_gap": {
        Language.ENGLISH: (
            "Open gap between the two wire tips at the left side center. A small "
            "positive gap is required; the 10 m published wire enlarges its square "
            "slightly to keep this gap open."
        ),
        Language.SPANISH: (
            "Separación abierta entre las dos puntas en el centro del lado "
            "izquierdo. Se requiere una separación positiva pequeña; el hilo "
            "publicado de 10 m agranda apenas su cuadrado para mantenerla."
        ),
    },
    "help.cobweb.feed_offset": {
        Language.ENGLISH: (
            "Distance from the square center to the common balun feed node. The "
            "short harness connects all five band feedpoints to this node; it is "
            "an installation approximation, not a published element dimension."
        ),
        Language.SPANISH: (
            "Distancia desde el centro del cuadrado hasta el nodo común del balún. "
            "El arnés corto conecta los cinco puntos de alimentación a este nodo; "
            "es una aproximación de instalación, no una dimensión publicada del "
            "elemento."
        ),
    },
    "help.cobweb.electrical_length_scale": {
        Language.ENGLISH: (
            "Solver-only scale for the PVC-insulated wire. The default 1.04 is "
            "calibrated to the published 20 m SWR minimum; the physical G3TXQ "
            "cuts and corner dimensions are unchanged. Set it to 1.0 to see the "
            "bare-wire model, which resonates high."
        ),
        Language.SPANISH: (
            "Escala solo para el solver por el hilo con aislamiento de PVC. El "
            "valor 1,04 se calibra con el mínimo de ROE de 20 m; los cortes "
            "físicos de G3TXQ no cambian. Poné 1,0 para el modelo de hilo desnudo."
        ),
    },
    "help.cobweb.load_g3txq": {
        Language.ENGLISH: (
            "Restore the five published G3TXQ bands, the 25 ft reference height, "
            "the 36 in feed offset, and the ideal 4:1 transformer. This replaces "
            "the current band rows."
        ),
        Language.SPANISH: (
            "Restaura las cinco bandas publicadas de G3TXQ, la altura de referencia "
            "de 25 ft, el desplazamiento de feed de 36 in y el transformador 4:1 "
            "ideal. Reemplaza las filas de banda actuales."
        ),
    },
    "help.flower_pot.top_length": {
        Language.ENGLISH: (
            "Physical top coax cut from the feed junction to the upper end. Use the "
            "published cut list, not the scaled electrical length."
        ),
        Language.SPANISH: (
            "Corte físico superior del coaxil desde la unión de alimentación hasta "
            "el extremo. Usá la lista física, no la longitud eléctrica escalada."
        ),
    },
    "help.flower_pot.bottom_length": {
        Language.ENGLISH: (
            "Physical bottom coax cut from the lower end to the feed junction. The "
            "solver adds the electrical tail below this cut."
        ),
        Language.SPANISH: (
            "Corte físico inferior del coaxil desde el extremo inferior hasta la "
            "unión de alimentación. El solver agrega la cola eléctrica debajo."
        ),
    },
    "help.flower_pot.base_height": {
        Language.ENGLISH: (
            "Height of the physical feed connector at the bottom of the choke. The "
            "lower cut starts the choke height above it; the scaled NEC lower tip "
            "must stay above the ground plane."
        ),
        Language.SPANISH: (
            "Altura del conector de alimentación en el fondo del choke. El corte "
            "inferior empieza la altura del choke por encima; la punta NEC escalada "
            "debe quedar sobre el plano de tierra."
        ),
    },
    "help.flower_pot.choke_height": {
        Language.ENGLISH: (
            "Construction-only distance from the feed to the lower cut (top of the "
            "choke): 45 mm for the published 2 m row and 63 mm for 6 m. It is not "
            "an electrical length or an impedance model."
        ),
        Language.SPANISH: (
            "Distancia de construcción desde el feed hasta el corte inferior (parte "
            "superior del choke): 45 mm para 2 m y 63 mm para 6 m. No es una longitud "
            "eléctrica ni un modelo de impedancia."
        ),
    },
    "help.flower_pot.construction_factor": {
        Language.ENGLISH: (
            "Published construction shortening factor (default 0.88) for the coax "
            "and grey PVC conduit. It is not the 1.087 NEC electrical scale and "
            "does not change the solved geometry."
        ),
        Language.SPANISH: (
            "Factor de acortamiento de construcción publicado (0,88 por defecto) "
            "para el coaxil y el conduit de PVC gris. No es la escala eléctrica NEC "
            "de 1,087 ni cambia la geometría resuelta."
        ),
    },
    "help.flower_pot.top_radius": {
        Language.ENGLISH: (
            "Radius of the upper conductor in the NEC model, normally the coax center conductor."
        ),
        Language.SPANISH: (
            "Radio del conductor superior en el modelo NEC, normalmente el "
            "conductor central del coaxil."
        ),
    },
    "help.flower_pot.bottom_radius": {
        Language.ENGLISH: (
            "Radius of the lower conductor in the NEC model, normally the coax braid."
        ),
        Language.SPANISH: (
            "Radio del conductor inferior en el modelo NEC, normalmente la malla del coaxil."
        ),
    },
    "help.scv.vertical_height": {
        Language.ENGLISH: (
            "Physical length of each vertical element; base and top heights are "
            "installation dimensions."
        ),
        Language.SPANISH: (
            "Largo físico de cada elemento vertical; las alturas de base y superior "
            "son dimensiones de instalación."
        ),
    },
    "help.scv.kind": {
        Language.ENGLISH: "Self-contained vertical variant: half square or bobtail curtain.",
        Language.SPANISH: "Variante vertical autocontenida: media cuadrada o cortina bobtail.",
    },
    "help.scv.feed_offset": {
        Language.ENGLISH: "Feed-point distance below the top corner.",
        Language.SPANISH: "Distancia del punto de alimentación por debajo de la esquina superior.",
    },
    "help.t2fd.termination": {
        Language.ENGLISH: (
            "Termination resistance at the far end; it dissipates part of the input power."
        ),
        Language.SPANISH: (
            "Resistencia de terminación en el extremo lejano; disipa parte de la "
            "potencia de entrada."
        ),
    },
    "help.t2fd.transformer": {
        Language.ENGLISH: "Ideal transformer ratio at the feed.",
        Language.SPANISH: "Relación ideal del transformador en la alimentación.",
    },
    "help.trap_dipole.trap_frequency": {
        Language.ENGLISH: "Trap resonant frequency.",
        Language.SPANISH: "Frecuencia de resonancia de la trampa.",
    },
    "help.trap_dipole.trap_inductance": {
        Language.ENGLISH: ("Trap inductance; the capacitance is derived from the trap frequency."),
        Language.SPANISH: (
            "Inductancia de la trampa; la capacitancia se deriva de la frecuencia de la trampa."
        ),
    },
    "help.trap_dipole.trap_capacitance": {
        Language.ENGLISH: "Trap capacitance derived from the trap frequency and inductance.",
        Language.SPANISH: "Capacitancia derivada de la frecuencia y la inductancia de la trampa.",
    },
    "help.trap_yagi.load_starting": {
        Language.ENGLISH: (
            "Set the driven element, spacing, and trap inset to the current low/high "
            "band; keep the trap inductance, element count, scales, height, conductor, "
            "ground, and azimuth."
        ),
        Language.SPANISH: (
            "Ajusta el elemento excitado, la separación y la posición de las trampas a "
            "la banda baja/alta actual; conserva la inductancia, la cantidad de "
            "elementos, los factores, la altura, el conductor, el suelo y el azimut."
        ),
    },
    "help.trap_yagi.high_band_frequency": {
        Language.ENGLISH: "High-band design frequency for the trapped elements.",
        Language.SPANISH: "Frecuencia de diseño de banda alta para los elementos con trampas.",
    },
    "help.trap_yagi.trap_frequency": {
        Language.ENGLISH: "Trap resonant frequency.",
        Language.SPANISH: "Frecuencia de resonancia de la trampa.",
    },
    "help.trap_yagi.trap_inductance": {
        Language.ENGLISH: ("Trap inductance; the capacitance is derived from the trap frequency."),
        Language.SPANISH: (
            "Inductancia de la trampa; la capacitancia se deriva de la frecuencia de la trampa."
        ),
    },
    "help.trap_yagi.trap_inset": {
        Language.ENGLISH: "Distance from the element center to each trap.",
        Language.SPANISH: "Distancia desde el centro del elemento hasta cada trampa.",
    },
    "help.vertical.height": {
        Language.ENGLISH: (
            "Physical length of the vertical radiator, not its top height above "
            "ground. A loading coil or top hat can make the total conductor longer."
        ),
        Language.SPANISH: (
            "Largo físico del radiador vertical, no su altura superior sobre el "
            "suelo. Una bobina de carga o un sombrero capacitivo pueden alargar el "
            "conductor total."
        ),
    },
    "help.vertical.radial_system": {
        Language.ENGLISH: ("Radial model; it changes the ground return and the modeled pattern."),
        Language.SPANISH: ("Modelo de radiales; cambia el retorno de tierra y el patrón modelado."),
    },
    "help.vertical.radial_count": {
        Language.ENGLISH: "Number of radials.",
        Language.SPANISH: "Cantidad de radiales.",
    },
    "help.vertical.radial_length": {
        Language.ENGLISH: "Radial length.",
        Language.SPANISH: "Longitud de los radiales.",
    },
    "help.vertical.radial_angle": {
        Language.ENGLISH: "Azimuth step between radials.",
        Language.SPANISH: "Paso de azimut entre radiales.",
    },
    "help.vertical.radial_droop": {
        Language.ENGLISH: (
            "Uniform downward angle of the radials. Radial length is the physical "
            "conductor; the horizontal footprint is shorter and the tips must stay "
            "above ground."
        ),
        Language.SPANISH: (
            "Ángulo descendente uniforme de los radiales. La longitud es la del "
            "conductor físico; la huella horizontal es menor y las puntas deben "
            "quedar sobre el suelo."
        ),
    },
    "help.vertical.loading_coil_inductance": {
        Language.ENGLISH: "Loading-coil inductance.",
        Language.SPANISH: "Inductancia de la bobina de carga.",
    },
    "help.vertical.loading_coil_offset": {
        Language.ENGLISH: "Distance from the base to the loading coil.",
        Language.SPANISH: "Distancia desde la base hasta la bobina de carga.",
    },
    "help.vertical.loading_coil_resistance": {
        Language.ENGLISH: "Series resistance of the loading coil; zero keeps it ideal.",
        Language.SPANISH: "Resistencia serie de la bobina de carga; cero la mantiene ideal.",
    },
    "help.vertical.top_hat_radius": {
        Language.ENGLISH: "Top-hat radius.",
        Language.SPANISH: "Radio del sombrero capacitivo.",
    },
    "help.vertical.top_hat_wires": {
        Language.ENGLISH: "Number of top-hat wires.",
        Language.SPANISH: "Cantidad de hilos del sombrero capacitivo.",
    },
    "help.yagi.match_type": {
        Language.ENGLISH: (
            "Feed match: none, beta/hairpin stub, or experimental gamma match. "
            "Gamma is MoMWire-only with no measured reference; nec2c rejects it, "
            "so use the equivalent L/Pi/T network."
        ),
        Language.SPANISH: (
            "Adaptación de alimentación: ninguna, horquilla beta/hairpin o "
            "adaptación gamma experimental. Gamma es solo para MoMWire y no tiene "
            "referencia medida; nec2c la rechaza, así que usá la red equivalente L/Pi/T."
        ),
    },
    "help.yagi.match_length": {
        Language.ENGLISH: "Hairpin stub length (beta/hairpin match only).",
        Language.SPANISH: "Longitud del stub en horquilla (solo adaptación beta/hairpin).",
    },
    "help.yagi.match_spacing": {
        Language.ENGLISH: "Hairpin stub spacing (beta/hairpin match only).",
        Language.SPANISH: "Separación del stub en horquilla (solo adaptación beta/hairpin).",
    },
    "help.yagi.gamma_rod_length": {
        Language.ENGLISH: "Gamma rod length: must be shorter than half the driven element.",
        Language.SPANISH: (
            "Longitud de la varilla gamma: debe ser menor que la mitad del elemento alimentado."
        ),
    },
    "help.yagi.gamma_spacing": {
        Language.ENGLISH: (
            "Center-to-center spacing from the driven element to the gamma rod; "
            "must exceed the element and rod radii sum."
        ),
        Language.SPANISH: (
            "Separación entre centros del elemento alimentado y la varilla gamma; "
            "debe superar la suma de radios del elemento y la varilla."
        ),
    },
    "help.yagi.match_rod_diameter": {
        Language.ENGLISH: "Diameter of the parallel gamma rod; the rod is not the driven element.",
        Language.SPANISH: (
            "Diámetro de la varilla gamma paralela; la varilla no es el elemento alimentado."
        ),
    },
    "help.yagi.match_capacitance": {
        Language.ENGLISH: (
            "Series capacitance between the coax center conductor and the gamma rod; "
            "ideal capacitor, ESR not modeled."
        ),
        Language.SPANISH: (
            "Capacitancia serie entre el conductor central del coaxil y la varilla "
            "gamma; capacitor ideal, ESR no modelada."
        ),
    },
    "help.yagi.taper_length": {
        Language.ENGLISH: "Optional tapered tip length; zero keeps a straight element.",
        Language.SPANISH: "Longitud opcional de la punta cónica; cero mantiene el elemento recto.",
    },
    "help.yagi.mast_diameter": {
        Language.ENGLISH: "Optional modeled mast diameter; zero disables the mast conductor.",
        Language.SPANISH: "Diámetro opcional del mástil modelado; cero desactiva el conductor.",
    },
    "help.yagi.mast_offset": {
        Language.ENGLISH: "Horizontal distance from the reflector to the modeled mast.",
        Language.SPANISH: "Distancia horizontal desde el reflector hasta el mástil modelado.",
    },
    "help.yagi.guy_count": {
        Language.ENGLISH: "Number of guy wires from the mast top to ground anchors; zero disables.",
        Language.SPANISH: "Cantidad de vientos desde la punta del mástil a anclajes en tierra; cero desactiva.",
    },
    "help.yagi.guy_anchor": {
        Language.ENGLISH: "Horizontal radius from the mast to each ground anchor.",
        Language.SPANISH: "Radio horizontal desde el mástil hasta cada anclaje en tierra.",
    },
    "help.yagi.guy_diameter": {
        Language.ENGLISH: "Diameter of the modeled guy wires.",
        Language.SPANISH: "Diámetro de los vientos modelados.",
    },
    "help.yagi.taper_radius": {
        Language.ENGLISH: "Radius at the tapered tip.",
        Language.SPANISH: "Radio en la punta cónica.",
    },
    "help.yagi.fold_spacing": {
        Language.ENGLISH: "Spacing between the two conductors of the folded driven element.",
        Language.SPANISH: "Separación entre los dos conductores del elemento alimentado plegado.",
    },
    "help.yagi.field.transformer_ratio": {
        Language.ENGLISH: (
            "Ideal feed transformer for the folded driven element. 4:1 is typical; "
            "use 1.0 with a beta/hairpin match. A transformer alone may not fix a "
            "reactive feed."
        ),
        Language.SPANISH: (
            "Transformador ideal para el elemento alimentado plegado. 4:1 es lo "
            "típico; usá 1.0 con un beta/hairpin. Un transformador solo puede no "
            "corregir una alimentación reactiva."
        ),
    },
    "help.zepp.impedance": {
        Language.ENGLISH: "Characteristic impedance of the matching stub.",
        Language.SPANISH: "Impedancia característica del stub de adaptación.",
    },
    "help.zepp.matching_length": {
        Language.ENGLISH: "Physical length of the matching stub.",
        Language.SPANISH: "Longitud física del stub de adaptación.",
    },
    "help.zepp.spacing": {
        Language.ENGLISH: "Spacing between the radiator and matching stub.",
        Language.SPANISH: "Separación entre el radiador y el stub de adaptación.",
    },
    "help.inverted_v.included_angle": {
        Language.ENGLISH: "Angle between the two legs at the apex.",
        Language.SPANISH: "Ángulo entre las dos patas en el vértice.",
    },
    "help.custom.feed_wire": {
        Language.ENGLISH: "Wire selected for the feed point.",
        Language.SPANISH: "Hilo seleccionado para el punto de alimentación.",
    },
    "help.custom.feed_offset": {
        Language.ENGLISH: "Distance from the wire start to the feed point.",
        Language.SPANISH: "Distancia desde el inicio del hilo hasta el punto de alimentación.",
    },
    "help.custom.radial_count": {
        Language.ENGLISH: "Number of radial wires.",
        Language.SPANISH: "Cantidad de hilos radiales.",
    },
    "help.custom.radial_length": {
        Language.ENGLISH: "Radial wire length.",
        Language.SPANISH: "Longitud de los hilos radiales.",
    },
    "help.custom.radial_angle": {
        Language.ENGLISH: "Azimuth step between radial wires.",
        Language.SPANISH: "Paso de azimut entre hilos radiales.",
    },
    "help.endfed.efhw_preset": {
        Language.ENGLISH: (
            "Load the published ARRL EFHW band lengths and counterpoise while keeping "
            "the current installation."
        ),
        Language.SPANISH: (
            "Cargá las longitudes y contrapeso publicados del EFHW ARRL conservando "
            "la instalación actual."
        ),
    },
    "help.endfed.shortened_preset": {
        Language.ENGLISH: (
            "Load the published shortened EFHW reference while preserving installation "
            "and matching fields."
        ),
        Language.SPANISH: (
            "Cargá la referencia publicada de EFHW acortada conservando la instalación "
            "y los campos de adaptación."
        ),
    },
    "help.moxon.reference_preset": {
        Language.ENGLISH: (
            "Reset the Moxon dimensions to the published 20 m design scaled to the "
            "current frequency."
        ),
        Language.SPANISH: (
            "Restablecé las dimensiones del Moxon al diseño publicado de 20 m escalado "
            "a la frecuencia actual."
        ),
    },
    "help.quagi.preset": {
        Language.ENGLISH: "Select a published Quagi reference geometry and load it at its anchor frequency.",
        Language.SPANISH: "Elegí una geometría Quagi publicada y cargala en su frecuencia de referencia.",
    },
    "help.quagi.reflector_side": {
        Language.ENGLISH: "Square loop side length of the reflector element.",
        Language.SPANISH: "Largo del lado del lazo cuadrado reflector.",
    },
    "help.quagi.driven_side": {
        Language.ENGLISH: "Square loop side length of the driven element.",
        Language.SPANISH: "Largo del lado del lazo cuadrado excitado.",
    },
    "help.quagi.driven_position": {
        Language.ENGLISH: "Boom-axis spacing from the reflector plane to the driven loop plane.",
        Language.SPANISH: "Separación sobre el boom desde el plano reflector hasta el lazo excitado.",
    },
    "help.quagi.loop_radius": {
        Language.ENGLISH: "Conductor radius of the reflector and driven square loops.",
        Language.SPANISH: "Radio del conductor de los lazos cuadrados reflector y excitado.",
    },
    "help.quagi.director_radius": {
        Language.ENGLISH: "Radius of the linear director rods.",
        Language.SPANISH: "Radio de las varillas lineales de los directores.",
    },
    "help.quagi.directors": {
        Language.ENGLISH: "Linear directors ahead of the driven loop; edit position and length in the table.",
        Language.SPANISH: "Directores lineales delante del lazo excitado; editá posición y largo en la tabla.",
    },
    "help.quagi.add_director": {
        Language.ENGLISH: "Add a linear director after the current front director.",
        Language.SPANISH: "Agregá un director lineal después del director frontal actual.",
    },
    "help.quagi.remove_director": {
        Language.ENGLISH: "Remove the selected director; the family needs at least one director.",
        Language.SPANISH: "Quitá el director seleccionado; la familia necesita al menos un director.",
    },
    "help.quagi.load_reference": {
        Language.ENGLISH: "Reload the selected reference geometry at the current frequency; keep installation fields.",
        Language.SPANISH: "Recargá la geometría de referencia elegida en la frecuencia actual; conservá los campos de instalación.",
    },
    "help.quagi.field.height": {
        Language.ENGLISH: "Height of the boom and loop centers above ground; each loop extends half a side above and below.",
        Language.SPANISH: "Altura del boom y del centro de los lazos sobre el suelo; cada lazo se extiende medio lado arriba y abajo.",
    },
    "help.quagi.field.polarization": {
        Language.ENGLISH: "Horizontal feeds the bottom-center of the driven loop; vertical feeds a side center and rotates the directors vertical.",
        Language.SPANISH: "La horizontal alimenta el centro inferior del lazo excitado; la vertical alimenta el centro lateral y gira los directores a vertical.",
    },
    "help.phased_beam.variant": {
        Language.ENGLISH: "Choose the ZL Special phase-line feed or the HB9CV geometry with ideal sources; HB9CV matching is not modeled.",
        Language.SPANISH: "Elegí la alimentación con línea de fase ZL Special o la geometría HB9CV con fuentes ideales; la adaptación HB9CV no está modelada.",
    },
    "help.phased_beam.preset": {
        Language.ENGLISH: "Select a published ZL Special or HB9CV reference geometry and load it at its anchor frequency.",
        Language.SPANISH: "Elegí una geometría de referencia ZL Special o HB9CV publicada y cargala en su frecuencia de referencia.",
    },
    "help.phased_beam.load_reference": {
        Language.ENGLISH: "Reload the selected reference geometry at the current frequency; keep installation fields.",
        Language.SPANISH: "Recargá la geometría de referencia elegida en la frecuencia actual; conservá los campos de instalación.",
    },
    "help.phased_beam.forward_length": {
        Language.ENGLISH: "Full length of the forward driven element; its center is the feed point.",
        Language.SPANISH: "Largo total del elemento delantero excitado; su centro es el punto de alimentación.",
    },
    "help.phased_beam.rear_length": {
        Language.ENGLISH: "Full length of the rear element connected by the phase line or second ideal source.",
        Language.SPANISH: "Largo total del elemento trasero conectado por la línea de fase o la segunda fuente ideal.",
    },
    "help.phased_beam.phase_line_impedance": {
        Language.ENGLISH: "Characteristic impedance of the ideal lossless phase line between the ZL Special element centers.",
        Language.SPANISH: "Impedancia característica de la línea de fase ideal sin pérdidas entre los centros de los elementos ZL Special.",
    },
    "help.phased_beam.phase_line_velocity_factor": {
        Language.ENGLISH: "Velocity factor of the phase line; electrical length is physical length divided by this factor.",
        Language.SPANISH: "Factor de velocidad de la línea de fase; el largo eléctrico es el largo físico dividido por este factor.",
    },
    "help.phased_beam.phase_line_length": {
        Language.ENGLISH: "Physical length of the ZL Special phase line; it must be at least the element spacing.",
        Language.SPANISH: "Largo físico de la línea de fase ZL Special; debe ser al menos la separación entre elementos.",
    },
    "help.phased_beam.ideal_source_amplitude": {
        Language.ENGLISH: "HB9CV ideal rear-source amplitude relative to the forward source; gamma/Tee match is not modeled.",
        Language.SPANISH: "Amplitud relativa de la fuente trasera ideal HB9CV respecto de la delantera; la adaptación gamma/T no está modelada.",
    },
    "help.phased_beam.ideal_source_phase": {
        Language.ENGLISH: "HB9CV ideal rear-source phase relative to the forward source on the reversed rear element.",
        Language.SPANISH: "Fase relativa de la fuente trasera ideal HB9CV respecto de la delantera sobre el elemento trasero invertido.",
    },
    "help.terminated_loop.variant": {
        Language.ENGLISH: "Choose the grounded K9AY quasi-delta, the ground-independent Flag rectangle, or the Pennant triangle.",
        Language.SPANISH: "Eleg\u00ed el cuasi-delta K9AY con tierra, el rect\u00e1ngulo Flag independiente de tierra o el tri\u00e1ngulo Pennant.",
    },
    "help.terminated_loop.preset": {
        Language.ENGLISH: "Select a published QST/K6SE reference geometry and load it at its anchor frequency.",
        Language.SPANISH: "Eleg\u00ed una geometr\u00eda de referencia publicada QST/K6SE y cargala en su frecuencia de referencia.",
    },
    "help.terminated_loop.load_reference": {
        Language.ENGLISH: "Reload the selected reference geometry at the current frequency; keep installation fields.",
        Language.SPANISH: "Recarg\u00e1 la geometr\u00eda de referencia elegida en la frecuencia actual; conserv\u00e1 los campos de instalaci\u00f3n.",
    },
    "help.terminated_loop.width": {
        Language.ENGLISH: "K9AY side-to-side span, Flag width, or Pennant apex distance from the vertical feed side.",
        Language.SPANISH: "Luz entre soportes laterales K9AY, ancho Flag o distancia del v\u00e9rtice Pennant al lado vertical de alimentaci\u00f3n.",
    },
    "help.terminated_loop.bottom_height": {
        Language.ENGLISH: "Height of the loop base or bottom wire above ground.",
        Language.SPANISH: "Altura de la base o del hilo inferior del lazo sobre el suelo.",
    },
    "help.terminated_loop.top_height": {
        Language.ENGLISH: "Height of the K9AY apex or Flag/Pennant top wire above ground.",
        Language.SPANISH: "Altura del v\u00e9rtice K9AY o del hilo superior Flag/Pennant sobre el suelo.",
    },
    "help.terminated_loop.side_height": {
        Language.ENGLISH: "K9AY side-support corner height above ground; only used by the K9AY variant.",
        Language.SPANISH: "Altura de los soportes laterales K9AY sobre el suelo; solo se usa en la variante K9AY.",
    },
    "help.terminated_loop.termination_resistance": {
        Language.ENGLISH: "Series termination resistance at the opposite loop end; QST values are 390 \u03a9 for 160 m, 560 \u03a9 for 80 m, and 470 \u03a9 compromise; Flag/Pennant typically use about 900 \u03a9.",
        Language.SPANISH: "Resistencia serie de terminaci\u00f3n en el extremo opuesto del lazo; los valores QST son 390 \u03a9 para 160 m, 560 \u03a9 para 80 m y 470 \u03a9 de compromiso; Flag/Pennant suelen usar unos 900 \u03a9.",
    },
    "help.terminated_loop.termination_reactance": {
        Language.ENGLISH: "Optional series termination reactance, positive inductive or negative capacitive, realized as an ideal L or C at the design frequency.",
        Language.SPANISH: "Reactancia serie opcional de terminaci\u00f3n, positiva inductiva o negativa capacitiva, realizada como L o C ideal en la frecuencia de dise\u00f1o.",
    },
    "help.terminated_loop.transformer_ratio": {
        Language.ENGLISH: "Ideal antenna-to-line impedance ratio at the feed: 9:1 for K9AY and 16:1 for Flag/Pennant; transformer loss is not modeled.",
        Language.SPANISH: "Relaci\u00f3n ideal de impedancia antena-l\u00ednea en la alimentaci\u00f3n: 9:1 para K9AY y 16:1 para Flag/Pennant; la p\u00e9rdida del transformador no est\u00e1 modelada.",
    },
    "help.trapped_vertical.bands": {
        Language.ENGLISH: "Design band frequencies in MHz (2 to 4 distinct bands, separated by commas).",
        Language.SPANISH: "Frecuencias de diseño en MHz (2 a 4 bandas distintas, separadas por comas).",
    },
    "help.trapped_vertical.preset": {
        Language.ENGLISH: "Load a published generic anchor geometry: I3RKE 40/20 m or Antentop/K2GU 4B-W3DZZ 40/20/15/10 m.",
        Language.SPANISH: "Cargá una geometría genérica publicada: I3RKE 40/20 m o Antentop/K2GU 4B-W3DZZ 40/20/15/10 m.",
    },
    "help.trapped_vertical.radiator_height": {
        Language.ENGLISH: "Length of the single vertical radiator from its base node to the top.",
        Language.SPANISH: "Largo del único radiador vertical desde su nodo de base hasta la parte superior.",
    },
    "help.trapped_vertical.traps": {
        Language.ENGLISH: "Ideal parallel LC traps: position along the radiator, inductance, capacitance, and optional parallel resistance (ESR/loss). Trap Q is not modeled.",
        Language.SPANISH: "Trampas LC paralelas ideales: posición sobre el radiador, inductancia, capacitancia y resistencia paralela opcional (ESR/pérdida). La Q de la trampa no está modelada.",
    },
    "help.trapped_vertical.radial_groups": {
        Language.ENGLISH: "Radial screen groups: count, length, start angle, downward droop, and optional band label. Tips must stay at or above ground.",
        Language.SPANISH: "Grupos de pantalla de radiales: cantidad, largo, ángulo inicial, inclinación hacia abajo y banda opcional. Las puntas deben quedar a nivel del suelo o por encima.",
    },
    "help.trapped_vertical.wire_radius": {
        Language.ENGLISH: "Conductor radius used for the radiator, radials, and top hat; the published anchors do not print a radius.",
        Language.SPANISH: "Radio del conductor usado para radiador, radiales y sombrero; los anclajes publicados no imprimen un radio.",
    },
    "help.trapped_vertical.load_reference": {
        Language.ENGLISH: "Reload the selected published reference geometry while keeping material, ground, and wire radius.",
        Language.SPANISH: "Recargá la geometría de referencia publicada elegida conservando material, suelo y radio del hilo.",
    },
    "help.trapped_vertical.add_trap": {
        Language.ENGLISH: "Add one ideal parallel LC trap; at most three traps are supported.",
        Language.SPANISH: "Agregá una trampa LC paralela ideal; se admiten como máximo tres trampas.",
    },
    "help.trapped_vertical.remove_trap": {
        Language.ENGLISH: "Remove the selected trap; at least one trap is required.",
        Language.SPANISH: "Quitá la trampa seleccionada; se requiere al menos una trampa.",
    },
    "help.trapped_vertical.add_radial": {
        Language.ENGLISH: "Add one radial group to the screen.",
        Language.SPANISH: "Agregá un grupo de radiales a la pantalla.",
    },
    "help.trapped_vertical.remove_radial": {
        Language.ENGLISH: "Remove the selected radial group.",
        Language.SPANISH: "Quitá el grupo de radiales seleccionado.",
    },
    "help.trapped_vertical.top_hat_enabled": {
        Language.ENGLISH: "Enable optional horizontal top-hat wires at the radiator top.",
        Language.SPANISH: "Habilitá hilos horizontales opcionales de sombrero en la parte superior del radiador.",
    },
    "help.trapped_vertical.loading_coil_enabled": {
        Language.ENGLISH: "Enable an optional ideal series loading coil along the radiator.",
        Language.SPANISH: "Habilitá una bobina de carga serie ideal opcional a lo largo del radiador.",
    },
    "help.eggbeater.variant": {
        Language.ENGLISH: "Choose Eggbeater (two orthogonal full-wave loops) or Turnstile (two crossed horizontal dipoles).",
        Language.SPANISH: "Elegí Eggbeater (dos lazos de onda completa ortogonales) o Turnstile (dos dipolos horizontales cruzados).",
    },
    "help.eggbeater.preset": {
        Language.ENGLISH: "Load a published M2 or Cebik reference geometry; changing the preset resets the managed geometry while keeping installation material, ground, and radius.",
        Language.SPANISH: "Cargá una geometría de referencia publicada de M2 o Cebik; cambiar el preset restablece la geometría gestionada conservando material de instalación, suelo y radio.",
    },
    "help.eggbeater.height": {
        Language.ENGLISH: "For an Eggbeater this is the loop base/feed height above ground; for a Turnstile it is the mean dipole crossing height above ground.",
        Language.SPANISH: "Para un Eggbeater es la altura de la base/alimentación del lazo sobre el suelo; para un Turnstile es la altura media del cruce de dipolos sobre el suelo.",
    },
    "help.eggbeater.loop_circumference": {
        Language.ENGLISH: "Total wire length around each full-wave loop (70 cm anchor: 29-1/8 in; 2 m anchor: 28 in width derived to circumference).",
        Language.SPANISH: "Largo total del hilo alrededor de cada lazo de onda completa (anclaje 70 cm: 29-1/8 in; anclaje 2 m: ancho de 28 in derivado a circunferencia).",
    },
    "help.eggbeater.reflector_enabled": {
        Language.ENGLISH: "Add the published eight-radial reflector screen below the loops for overhead CP study; disable for a bare/high-mast terrestrial model.",
        Language.SPANISH: "Agregá la pantalla reflectora publicada de ocho radiales debajo de los lazos para estudiar PC cenital; deshabilitá para un modelo pelado/mástil alto terrestre.",
    },
    "help.eggbeater.reflector_radial_count": {
        Language.ENGLISH: "Number of radial rods in the horizontal reflector screen (M2 reference: 8).",
        Language.SPANISH: "Cantidad de varillas radiales en la pantalla reflectora horizontal (referencia M2: 8).",
    },
    "help.eggbeater.reflector_radial_length": {
        Language.ENGLISH: "Length of each reflector radial rod (RK-70CM: 9 in; RK-2M: 20 in).",
        Language.SPANISH: "Largo de cada varilla radial del reflector (RK-70CM: 9 in; RK-2M: 20 in).",
    },
    "help.eggbeater.reflector_spacing": {
        Language.ENGLISH: "Vertical distance from the loop base/feed down to the reflector radial plane (published 1/8-wave: 3.5 in at 70 cm, 10 in at 2 m).",
        Language.SPANISH: "Distancia vertical desde la base/alimentación del lazo hasta el plano de radiales del reflector (1/8 de onda publicado: 3,5 in en 70 cm, 10 in en 2 m).",
    },
    "help.eggbeater.reflector_wire_radius": {
        Language.ENGLISH: "Conductor radius used for the reflector rods (M2 1/4 in rod radius 3.175 mm).",
        Language.SPANISH: "Radio del conductor usado para las varillas del reflector (radio de varilla de 1/4 in de M2: 3,175 mm).",
    },
    "help.eggbeater.reflector_azimuth": {
        Language.ENGLISH: "Azimuth of the first reflector radial; the manual does not print the radial azimuth relative to the loop planes, so this is an explicit modeling assumption.",
        Language.SPANISH: "Azimut del primer radial del reflector; el manual no imprime el azimut de los radiales respecto de los planos de los lazos, por lo que es una suposición explícita del modelo.",
    },
    "help.eggbeater.crossing_separation": {
        Language.ENGLISH: "Small vertical separation between orthogonal loops or crossed dipoles so they do not share a solver node; Cebik used 0.005 λ for the turnstile model.",
        Language.SPANISH: "Pequeña separación vertical entre lazos ortogonales o dipolos cruzados para que no compartan un nodo del solver; Cebik usó 0,005 λ para el modelo turnstile.",
    },
    "help.eggbeater.ideal_source_amplitude": {
        Language.ENGLISH: "Amplitude ratio of the second ideal loop source relative to the primary feed; 1.0 is equal-amplitude quadrature.",
        Language.SPANISH: "Relación de amplitud de la segunda fuente ideal del lazo respecto de la alimentación primaria; 1,0 es cuadratura de amplitud igual.",
    },
    "help.eggbeater.ideal_source_phase": {
        Language.ENGLISH: "Phase of the second ideal loop source relative to the primary feed; ±90° produces overhead circular polarization for the crossed loops.",
        Language.SPANISH: "Fase de la segunda fuente ideal del lazo respecto de la alimentación primaria; ±90° produce polarización circular cenital en los lazos cruzados.",
    },
    "help.eggbeater.dipole_length": {
        Language.ENGLISH: "Total end-to-end length of each crossed horizontal turnstile dipole (Cebik 50.5 MHz reference: 111.6 in).",
        Language.SPANISH: "Largo total punta a punta de cada dipolo horizontal cruzado del turnstile (referencia Cebik 50,5 MHz: 111,6 in).",
    },
    "help.eggbeater.phase_line_impedance": {
        Language.ENGLISH: "Characteristic impedance of the lossless turnstile phase line (Cebik model: 70 Ω).",
        Language.SPANISH: "Impedancia característica de la línea de fase sin pérdidas del turnstile (modelo Cebik: 70 Ω).",
    },
    "help.eggbeater.phase_line_velocity_factor": {
        Language.ENGLISH: "Velocity factor converting the turnstile phase-line electrical length to physical length (0.66 solid / 0.78 foam coax; Cebik model uses 1.0).",
        Language.SPANISH: "Factor de velocidad que convierte el largo eléctrico de la línea de fase del turnstile en largo físico (0,66 coaxil macizo / 0,78 espuma; el modelo Cebik usa 1,0).",
    },
    "help.eggbeater.phase_line_electrical_length": {
        Language.ENGLISH: "Electrical length of the turnstile phase line (90° quarter-wave for quadrature feeding).",
        Language.SPANISH: "Largo eléctrico de la línea de fase del turnstile (90°, cuarto de onda para alimentación en cuadratura).",
    },
    "help.eggbeater.load_reference": {
        Language.ENGLISH: "Reload the selected reference geometry at the current frequency while keeping material, ground, azimuth, and wire radius.",
        Language.SPANISH: "Recargá la geometría de referencia seleccionada a la frecuencia actual conservando material, suelo, azimut y radio del hilo.",
    },
}
