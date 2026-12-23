# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Translation table: English/Spanish help for shared UI fields, actions, and panels."""

from __future__ import annotations

from ..language import Language

TRANSLATIONS: dict[str, dict[Language, str]] = {
    "help.chart.impedance": {
        Language.ENGLISH: "Resistance and reactance versus frequency.",
        Language.SPANISH: "Resistencia y reactancia en función de la frecuencia.",
    },
    "help.chart.swr": {
        Language.ENGLISH: "SWR versus frequency for the selected reference impedance.",
        Language.SPANISH: "ROE en función de la frecuencia para la impedancia de referencia.",
    },
    "help.chart.smith": {
        Language.ENGLISH: (
            "Normalized impedance locus. Hover to read frequency, R, X, "
            "reflection coefficient, and SWR. Wheel zooms, drag pans, and "
            "double-click or 0 resets; + and - also zoom."
        ),
        Language.SPANISH: (
            "Locus de impedancia normalizada. Pasá el cursor para leer frecuencia, "
            "R, X, coeficiente de reflexión y ROE. La rueda acerca, el arrastre "
            "desplaza y el doble clic o 0 restablecen; + y - también acercan."
        ),
    },
    "help.chart.pattern": {
        Language.ENGLISH: "Far-field gain pattern at the selected snapshot frequency.",
        Language.SPANISH: "Patrón de ganancia de campo lejano en la frecuencia seleccionada.",
    },
    "help.chart.axial_ratio": {
        Language.ENGLISH: (
            "Axial ratio versus angle for the selected cut. 0 dB is circular; "
            "higher values are more linear. The dashed reference is 3 dB. "
            "Descriptive values from the stored far field."
        ),
        Language.SPANISH: (
            "Relación axial versus ángulo para el corte elegido. 0 dB es "
            "circular; valores mayores son más lineales. La referencia punteada "
            "es 3 dB. Valores descriptivos del campo lejano guardado."
        ),
    },
    "help.chart.currents": {
        Language.ENGLISH: (
            "Current magnitude in milliamperes along the modeled wires at the selected frequency."
        ),
        Language.SPANISH: (
            "Magnitud de corriente en miliamperes a lo largo de los hilos "
            "modelados en la frecuencia seleccionada."
        ),
    },
    "help.chart.measurement": {
        Language.ENGLISH: "Imported measurement compared with the simulated SWR.",
        Language.SPANISH: "Medición importada comparada con la ROE simulada.",
    },
    "help.band.selector": {
        Language.ENGLISH: "Select the band shown in the result tabs.",
        Language.SPANISH: "Seleccioná la banda que se muestra en las pestañas de resultados.",
    },
    "help.smith.plane": {
        Language.ENGLISH: "Select the reference plane shown on the Smith chart.",
        Language.SPANISH: "Seleccioná el plano de referencia que se muestra en la carta de Smith.",
    },
    "help.smith.frequency": {
        Language.ENGLISH: "Frequency highlighted by the Smith-chart marker.",
        Language.SPANISH: "Frecuencia resaltada por el marcador de la carta de Smith.",
    },
    "help.smith.measurement": {
        Language.ENGLISH: "Overlay an imported measurement on the Smith chart.",
        Language.SPANISH: "Superponé una medición importada en la carta de Smith.",
    },
    "help.smith.export_png": {
        Language.ENGLISH: "Export the Smith chart as a PNG image.",
        Language.SPANISH: "Exportá la carta de Smith como imagen PNG.",
    },
    "help.smith.export_svg": {
        Language.ENGLISH: "Export the Smith chart as an SVG image.",
        Language.SPANISH: "Exportá la carta de Smith como imagen SVG.",
    },
    "help.smith.export_csv": {
        Language.ENGLISH: "Export the simulated and measured Smith points as CSV.",
        Language.SPANISH: "Exportá los puntos simulados y medidos de la carta de Smith como CSV.",
    },
    "help.smith.reset_view": {
        Language.ENGLISH: "Reset the Smith chart to the full view (zoom 1, centered).",
        Language.SPANISH: "Restablecé la carta de Smith a la vista completa (zoom 1, centrada).",
    },
    "help.smith.feed_group": {
        Language.ENGLISH: "Optional lossless feed-line preview applied to the antenna feedpoint.",
        Language.SPANISH: "Vista previa opcional sin pérdidas de la línea aplicada al punto de alimentación.",
    },
    "help.smith.feed_length": {
        Language.ENGLISH: "Preview feed-line length; it does not change the project feed line.",
        Language.SPANISH: "Longitud de la línea de vista previa; no cambia la línea del proyecto.",
    },
    "help.smith.feed_z0": {
        Language.ENGLISH: "Preview feed-line characteristic impedance.",
        Language.SPANISH: "Impedancia característica de la línea de vista previa.",
    },
    "help.smith.feed_vf": {
        Language.ENGLISH: "Preview feed-line velocity factor.",
        Language.SPANISH: "Factor de velocidad de la línea de vista previa.",
    },
    "help.smith.match_group": {
        Language.ENGLISH: "Optional matching-network preview designed from the marker point.",
        Language.SPANISH: "Vista previa opcional de una red de adaptación diseñada desde el marcador.",
    },
    "help.smith.match.edit": {
        Language.ENGLISH: "Open the component editor for a manual preview network; the values are not saved as the project network.",
        Language.SPANISH: "Abre el editor de componentes para una red de vista previa manual; los valores no se guardan como la red del proyecto.",
    },
    "help.smith.match_topology": {
        Language.ENGLISH: "Preview network topology: L, Pi, or T.",
        Language.SPANISH: "Topología de la red de vista previa: L, Pi o T.",
    },
    "help.smith.match_q": {
        Language.ENGLISH: "Design Q for Pi or T; zero lets the domain choose a practical value.",
        Language.SPANISH: "Q de diseño para Pi o T; cero deja que el dominio elija un valor práctico.",
    },
    "help.pattern.frequency": {
        Language.ENGLISH: "Snapshot frequency used for the pattern.",
        Language.SPANISH: "Frecuencia de captura usada para el patrón.",
    },
    "help.pattern.mode": {
        Language.ENGLISH: "Pattern cut plane.",
        Language.SPANISH: "Plano de corte del patrón.",
    },
    "help.pattern.cut": {
        Language.ENGLISH: "Cut angle for the polar pattern.",
        Language.SPANISH: "Ángulo de corte para el patrón polar.",
    },
    "help.pattern.overlay_show": {
        Language.ENGLISH: (
            "Overlay the canonical antenna wireframe. Beam families are centered "
            "on the beam symmetry plane; other families are feed-centered. "
            "Orientation is exact; size and height are not to scale; the feed "
            "marker keeps its real offset."
        ),
        Language.SPANISH: (
            "Superponé el esquema canónico. Las familias de haz se centran en su "
            "plano de simetría; las demás, en la alimentación. Orientación exacta; "
            "tamaño y altura no a escala; el marcador de alimentación conserva su "
            "desplazamiento real."
        ),
    },
    "help.pattern.cp_overlay": {
        Language.ENGLISH: (
            "Circular-polarization gain available to a same-sense CP wave, "
            "derived from total gain and axial ratio. At 0 dB axial ratio there "
            "is no CP mismatch penalty. Overlay only; descriptive."
        ),
        Language.SPANISH: (
            "Ganancia de polarización circular disponible para una onda CP del "
            "mismo sentido, derivada de la ganancia total y la relación axial. "
            "Con 0 dB de relación axial no hay penalidad por desadaptación CP. "
            "Solo superposición; descriptiva."
        ),
    },
    "help.pattern.overlay_mode": {
        Language.ENGLISH: (
            "Auto draws every canonical wire below the display budget and a "
            "derived outline above it. Full always draws every wire. Outline is a "
            "simplified projection for large arrays."
        ),
        Language.SPANISH: (
            "Auto dibuja todos los hilos por debajo del presupuesto y un contorno "
            "derivado por encima. Completa siempre dibuja todos los hilos. "
            "Contorno es una proyección simplificada para arrays grandes."
        ),
    },
    "help.pattern.3d_view": {
        Language.ENGLISH: (
            "3D pattern. Drag to rotate, wheel to zoom, double-click to reset. "
            "Solid ray: maximum gain; dashed ray: same-elevation back; plan "
            "inset: antenna and maximum-gain azimuth."
        ),
        Language.SPANISH: (
            "Patrón 3D. Arrastrá para rotar, rueda para zoom y doble clic para "
            "restablecer. Rayo sólido: ganancia máxima; discontinuo: atrás a igual "
            "elevación; planta: azimut de antena y ganancia máxima."
        ),
    },
    "help.pattern.polar_view": {
        Language.ENGLISH: (
            "Polar cut of the radiation pattern with angle labels and the selected "
            "gain, directivity, or realized-gain scale."
        ),
        Language.SPANISH: (
            "Corte polar del patrón de radiación con etiquetas de ángulo y la escala "
            "seleccionada de ganancia, directividad o ganancia realizada."
        ),
    },
    "help.pattern.azimuth_cut": {
        Language.ENGLISH: ("Elevation angle θ used for the azimuth cut; the chart sweeps φ."),
        Language.SPANISH: (
            "Ángulo de elevación θ usado para el corte de azimut; el gráfico recorre φ."
        ),
    },
    "help.pattern.elevation_cut": {
        Language.ENGLISH: ("Azimuth plane φ used for the elevation cut; the chart sweeps θ."),
        Language.SPANISH: (
            "Plano de azimut φ usado para el corte de elevación; el gráfico recorre θ."
        ),
    },
    "help.pattern.metric": {
        Language.ENGLISH: "Gain metric shown in both cuts and the 3D lobe.",
        Language.SPANISH: "Métrica de ganancia mostrada en ambos cortes y el lóbulo 3D.",
    },
    "help.pattern.metric.power": {
        Language.ENGLISH: (
            "Power gain relative to accepted power at the feed point; structure "
            "losses are included, mismatch and feed-chain losses are not."
        ),
        Language.SPANISH: (
            "Ganancia de potencia respecto de la potencia aceptada en la "
            "alimentación; incluye pérdidas de estructura, no desadaptación ni "
            "cadena de alimentación."
        ),
    },
    "help.pattern.metric.directivity": {
        Language.ENGLISH: (
            "Structure-corrected total directivity: NEC power gain divided by "
            "structure efficiency, removing structure losses. Excludes feed-chain "
            "and mismatch losses. Ground patterns are upper-hemisphere only."
        ),
        Language.SPANISH: (
            "Directividad total corregida por estructura: ganancia NEC dividida por "
            "eficiencia de estructura, quitando pérdidas de estructura. Excluye "
            "cadena y desadaptación. Los patrones de suelo son solo hemisferio superior."
        ),
    },
    "help.pattern.metric.realized": {
        Language.ENGLISH: (
            "Realized gain includes mismatch and the transmitter-side feed-chain "
            "cascade; it is at or below power gain."
        ),
        Language.SPANISH: (
            "La ganancia realizada incluye la desadaptación y la cadena de "
            "alimentación del transmisor; es igual o menor que la ganancia de "
            "potencia."
        ),
    },
    "help.pattern.scale": {
        Language.ENGLISH: (
            "Radial scale for the polar cuts and 3D lobe. Auto uses the pattern "
            "min-max and is not comparable across runs. Fixed dB puts 0 dB at the "
            "peak and clips below the floor. A 3D gain volume is not power."
        ),
        Language.SPANISH: (
            "Escala radial de los cortes polares y el lóbulo 3D. Auto usa el "
            "mínimo-máximo del patrón y no es comparable entre corridas. dB fijo "
            "pone 0 dB en el pico y recorta bajo el piso. El volumen 3D no es potencia."
        ),
    },
    "help.pattern.metric_summary": {
        Language.ENGLISH: ("Power gain, directivity, and realized gain at the selected frequency."),
        Language.SPANISH: (
            "Ganancia de potencia, directividad y ganancia realizada en la frecuencia seleccionada."
        ),
    },
    "help.currents.frequency": {
        Language.ENGLISH: "Frequency used for the current distribution.",
        Language.SPANISH: "Frecuencia usada para la distribución de corriente.",
    },
    "help.table.impedance": {
        Language.ENGLISH: "Frequency, resistance, reactance, impedance, and SWR rows.",
        Language.SPANISH: "Filas de frecuencia, resistencia, reactancia, impedancia y ROE.",
    },
    "help.table.sources": {
        Language.ENGLISH: "Per-source voltage, current, impedance, amplitude, phase, and power.",
        Language.SPANISH: "Tensión, corriente, impedancia, amplitud, fase y potencia por fuente.",
    },
    "help.table.bands": {
        Language.ENGLISH: "Best SWR, frequency, gain, takeoff, efficiency, and status per band.",
        Language.SPANISH: "Mejor ROE, frecuencia, ganancia, ángulo de salida, eficiencia y estado por banda.",
    },
    "help.table.measurement": {
        Language.ENGLISH: "Imported measurement points and comparison values.",
        Language.SPANISH: "Puntos de medición importados y valores de comparación.",
    },
    "help.table.diagnostics": {
        Language.ENGLISH: "Severity, message, and field for solver diagnostics.",
        Language.SPANISH: "Severidad, mensaje y campo de los diagnósticos del solver.",
    },
    "help.status.progress": {
        Language.ENGLISH: "Current background task and its estimated progress.",
        Language.SPANISH: "Tarea en segundo plano y su progreso estimado.",
    },
    "help.status.solver": {
        Language.ENGLISH: "Configured NEC engine and executable.",
        Language.SPANISH: "Motor NEC configurado y ejecutable.",
    },
    "help.status.message": {
        Language.ENGLISH: "Current application status and last operation result.",
        Language.SPANISH: "Estado actual de la aplicación y resultado de la última operación.",
    },
    "help.action.load_starting_dimensions": {
        Language.ENGLISH: "Replace edited dimensions with fresh starting values; the current geometry is overwritten.",
        Language.SPANISH: "Reemplazá las dimensiones editadas con valores iniciales nuevos; se sobrescribe la geometría actual.",
    },
    "help.geometry.end_height": {
        Language.ENGLISH: "Height of the far end of an end-fed wire; used with the feed height.",
        Language.SPANISH: "Altura del extremo lejano de un hilo alimentado en el extremo; se usa con la altura de alimentación.",
    },
    "help.geometry.elements": {
        Language.ENGLISH: "Number of elements in the Yagi or beam.",
        Language.SPANISH: "Cantidad de elementos del Yagi o del haz.",
    },
    "help.band_analysis.preset": {
        Language.ENGLISH: "Preset band selection; Custom keeps the checked bands and point counts.",
        Language.SPANISH: "Selección de bandas predefinida; Personalizado conserva las bandas marcadas y sus puntos.",
    },
    "help.band_analysis.points": {
        Language.ENGLISH: "Frequency points per band; more points resolve narrow features but increase runtime.",
        Language.SPANISH: "Puntos de frecuencia por banda; más puntos resuelven detalles estrechos pero aumentan el tiempo.",
    },
    "help.band_analysis.table": {
        Language.ENGLISH: "Band plan used by the analysis. Check a band and set its frequency points.",
        Language.SPANISH: "Plan de bandas usado por el análisis. Marcá una banda y fijá sus puntos de frecuencia.",
    },
    "help.antenna_catalog.search": {
        Language.ENGLISH: "Filter templates by name, description, family, or evidence label.",
        Language.SPANISH: "Filtrá plantillas por nombre, descripción, familia o etiqueta de evidencia.",
    },
    "help.antenna_catalog.list": {
        Language.ENGLISH: "Available antenna templates; select one to see its details.",
        Language.SPANISH: "Plantillas de antena disponibles; seleccioná una para ver sus detalles.",
    },
    "help.antenna_catalog.detail": {
        Language.ENGLISH: "Template description, family, and evidence label. Built-in/published models are documented; experimental models are exploratory.",
        Language.SPANISH: "Descripción, familia y etiqueta de evidencia. Los modelos integrados/publicados están documentados; los experimentales son exploratorios.",
    },
    "help.preferences.language": {
        Language.ENGLISH: "Interface language; changes apply after accepting preferences.",
        Language.SPANISH: "Idioma de la interfaz; los cambios se aplican al aceptar las preferencias.",
    },
    "help.preferences.font_size": {
        Language.ENGLISH: "Interface font size; affects widgets and charts after applying.",
        Language.SPANISH: "Tamaño de fuente de la interfaz; afecta widgets y gráficos al aplicar.",
    },
    "help.action.cancel": {
        Language.ENGLISH: "Stop the running simulation or analysis.",
        Language.SPANISH: "Detené la simulación o el análisis en curso.",
    },
    "help.action.import_vna": {
        Language.ENGLISH: (
            "Import one or more VNA CSV, S1P, or S2P files as measured sweeps. "
            "S2P asks which port to use and never substitutes S21 for S11."
        ),
        Language.SPANISH: (
            "Importá uno o más archivos CSV, S1P o S2P de VNA como barridos medidos. "
            "S2P pregunta qué puerto usar y nunca sustituye S11 por S21."
        ),
    },
    "help.action.export": {
        Language.ENGLISH: "Export the current result, geometry, or construction data.",
        Language.SPANISH: "Exportá el resultado, la geometría o los datos de construcción actuales.",
    },
    "help.action.export_touchstone": {
        Language.ENGLISH: ("Export the simulated impedance sweep as a one-port Touchstone file."),
        Language.SPANISH: (
            "Exportá el barrido de impedancia simulado como Touchstone de un puerto."
        ),
    },
    "help.action.export_nec": {
        Language.ENGLISH: (
            "Export or copy the current model as a portable NEC-2 deck with a "
            "provenance header. The deck is deterministic and contains no solver output."
        ),
        Language.SPANISH: (
            "Exportá o copiá el modelo actual como un deck NEC-2 portable con una "
            "cabecera de procedencia. Es determinista y no incluye la salida del solver."
        ),
    },
    "help.field.frequency": {
        Language.ENGLISH: (
            "Design frequency in MHz. It seeds the template's starting dimensions and "
            "defines the default simulation band; use a sweep or band analysis for "
            "other frequencies."
        ),
        Language.SPANISH: (
            "Frecuencia de diseño en MHz. Define las dimensiones iniciales de la "
            "plantilla y la banda de simulación por defecto; usá un barrido o análisis "
            "de bandas para otras frecuencias."
        ),
    },
    "help.field.height": {
        Language.ENGLISH: (
            "Wire height above the selected ground model. It is installation context, "
            "not optimized by default."
        ),
        Language.SPANISH: (
            "Altura del hilo sobre el modelo de suelo elegido. Es contexto de "
            "instalación y no se optimiza por defecto."
        ),
    },
    "help.field.antenna_type": {
        Language.ENGLISH: (
            "Antenna family selected for this design. Changing the family may replace "
            "the editable topology."
        ),
        Language.SPANISH: (
            "Familia de antena seleccionada para este diseño. Cambiar de familia puede "
            "reemplazar la topología editable."
        ),
    },
    "help.field.azimuth": {
        Language.ENGLISH: (
            "Rotation of the antenna around the vertical axis, in degrees clockwise from north."
        ),
        Language.SPANISH: (
            "Rotación de la antena alrededor del eje vertical, en grados y en sentido "
            "horario desde el norte."
        ),
    },
    "help.field.base_height": {
        Language.ENGLISH: "Height of the feed or base above the selected ground model.",
        Language.SPANISH: "Altura de la alimentación o de la base sobre el modelo de suelo elegido.",
    },
    "help.field.circumference": {
        Language.ENGLISH: (
            "Total conductor length around the loop; the polygon side length follows "
            "the side count."
        ),
        Language.SPANISH: (
            "Longitud total del conductor del lazo; el lado del polígono depende de la "
            "cantidad de lados."
        ),
    },
    "help.field.conductivity": {
        Language.ENGLISH: (
            "Ground conductivity in siemens per metre; used only by the finite-ground model."
        ),
        Language.SPANISH: (
            "Conductividad del suelo en siemens por metro; solo la usa el modelo de suelo finito."
        ),
    },
    "help.field.design_frequency": {
        Language.ENGLISH: (
            "Frequency used for the template's starting dimensions and the default simulation band."
        ),
        Language.SPANISH: (
            "Frecuencia usada para las dimensiones iniciales de la plantilla y la banda "
            "de simulación por defecto."
        ),
    },
    "help.field.diameter": {
        Language.ENGLISH: "Conductor diameter; it affects the modeled impedance and losses.",
        Language.SPANISH: "Diámetro del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.field.element_length": {
        Language.ENGLISH: "Length of one driven or parasitic element in the current array.",
        Language.SPANISH: "Longitud de un elemento alimentado o parásito del arreglo actual.",
    },
    "help.field.family": {
        Language.ENGLISH: "Broad antenna family shown for the current template.",
        Language.SPANISH: "Familia amplia de antena que corresponde a la plantilla actual.",
    },
    "help.field.fundamental_frequency": {
        Language.ENGLISH: (
            "Lowest design frequency used to derive the template's harmonic coverage."
        ),
        Language.SPANISH: (
            "Frecuencia de diseño más baja usada para derivar la cobertura armónica de "
            "la plantilla."
        ),
    },
    "help.field.ground": {
        Language.ENGLISH: "Ground model used by the solver: free space, perfect, or finite.",
        Language.SPANISH: "Modelo de suelo del solver: espacio libre, perfecto o finito.",
    },
    "help.field.length": {
        Language.ENGLISH: (
            "Primary conductor length; the template defines which physical span it represents."
        ),
        Language.SPANISH: (
            "Longitud principal del conductor; la plantilla define qué tramo físico representa."
        ),
    },
    "help.field.material": {
        Language.ENGLISH: (
            "Conductor preset; sets conductivity only. Stainless 304 has higher "
            "RF loss and its permeability is rounded to 1.0."
        ),
        Language.SPANISH: (
            "Preset de conductor; ajusta solo la conductividad. El acero 304 "
            "tiene más pérdida de RF y su permeabilidad se redondea a 1,0."
        ),
    },
    "help.field.orientation": {
        Language.ENGLISH: (
            "Plane of the antenna: horizontal, vertical, or the template-specific equivalent."
        ),
        Language.SPANISH: (
            "Plano de la antena: horizontal, vertical o el equivalente de la plantilla."
        ),
    },
    "help.field.permittivity": {
        Language.ENGLISH: (
            "Relative permittivity of the ground; used only by the finite-ground model."
        ),
        Language.SPANISH: (
            "Permitividad relativa del suelo; solo la usa el modelo de suelo finito."
        ),
    },
    "help.field.polarization": {
        Language.ENGLISH: (
            "Polarization of the radiated field; it controls the element orientation."
        ),
        Language.SPANISH: (
            "Polarización del campo radiado; controla la orientación de los elementos."
        ),
    },
    "help.field.primary_dimension": {
        Language.ENGLISH: "Main dimension optimized by the current template.",
        Language.SPANISH: "Dimensión principal que optimiza la plantilla actual.",
    },
    "help.field.project_name": {
        Language.ENGLISH: "Name shown in the project title and saved in the project file.",
        Language.SPANISH: "Nombre que aparece en el título del proyecto y se guarda en el archivo.",
    },
    "help.variant.label": {
        Language.ENGLISH: (
            "Active design variant. Switching variants loads its parameters and stored results."
        ),
        Language.SPANISH: (
            "Variante de diseño activa. Al cambiar de variante se cargan sus "
            "parámetros y resultados guardados."
        ),
    },
    "help.field.reference_impedance": {
        Language.ENGLISH: (
            "Impedance used for the reported SWR; it does not change the antenna model."
        ),
        Language.SPANISH: (
            "Impedancia usada para la ROE informada; no cambia el modelo de la antena."
        ),
    },
    "help.field.sag": {
        Language.ENGLISH: (
            "Additional conductor length for a sagging horizontal span; zero keeps the "
            "span straight."
        ),
        Language.SPANISH: (
            "Longitud adicional de conductor para un tramo horizontal con flecha; cero "
            "lo mantiene recto."
        ),
    },
    "help.field.secondary_dimension": {
        Language.ENGLISH: "Second dimension optimized alongside the primary dimension.",
        Language.SPANISH: "Segunda dimensión que se optimiza junto con la dimensión principal.",
    },
    "help.field.sides": {
        Language.ENGLISH: "Number of straight segments used to approximate the loop.",
        Language.SPANISH: "Cantidad de segmentos rectos usados para aproximar el lazo.",
    },
    "help.field.soil_preset": {
        Language.ENGLISH: (
            "Starting ground values for a typical soil; choosing one fills permittivity "
            "and conductivity."
        ),
        Language.SPANISH: (
            "Valores iniciales de suelo típico; al elegir uno se completan permitividad "
            "y conductividad."
        ),
    },
    "help.field.spacing": {
        Language.ENGLISH: (
            "Separation between parallel conductors or array elements, depending on the template."
        ),
        Language.SPANISH: (
            "Separación entre conductores paralelos o elementos del arreglo, según la plantilla."
        ),
    },
    "help.field.transformer_ratio": {
        Language.ENGLISH: (
            "Ideal feed transformer ratio applied by the simulation; 1.0 means no transformer."
        ),
        Language.SPANISH: (
            "Relación del transformador ideal de alimentación aplicada por la simulación; "
            "1.0 significa sin transformador."
        ),
    },
    "help.field.sweep": {
        Language.ENGLISH: "Frequency range used for the impedance and SWR sweep.",
        Language.SPANISH: "Rango de frecuencias usado para el barrido de impedancia y ROE.",
    },
    "help.field.sweep_enabled": {
        Language.ENGLISH: "Adds a frequency sweep instead of a single-frequency run.",
        Language.SPANISH: "Agrega un barrido de frecuencia en lugar de una corrida de frecuencia única.",
    },
    "help.field.sweep_points": {
        Language.ENGLISH: (
            "Number of frequency samples in the sweep; more points resolve narrow features."
        ),
        Language.SPANISH: (
            "Cantidad de muestras del barrido; más puntos resuelven detalles estrechos."
        ),
    },
    "help.field.sweep_start": {
        Language.ENGLISH: "Lowest frequency in the custom sweep.",
        Language.SPANISH: "Frecuencia más baja del barrido personalizado.",
    },
    "help.field.sweep_stop": {
        Language.ENGLISH: "Highest frequency in the custom sweep.",
        Language.SPANISH: "Frecuencia más alta del barrido personalizado.",
    },
    "help.field.template": {
        Language.ENGLISH: "Catalog template that defines the current editable fields.",
        Language.SPANISH: "Plantilla del catálogo que define los campos editables actuales.",
    },
    "help.field.wire_radius": {
        Language.ENGLISH: "Conductor radius; it affects the modeled impedance and losses.",
        Language.SPANISH: "Radio del conductor; afecta la impedancia y las pérdidas modeladas.",
    },
    "help.measurement.name": {
        Language.ENGLISH: "Label used for this measurement.",
        Language.SPANISH: "Etiqueta usada para esta medición.",
    },
    "help.measurement.calibration": {
        Language.ENGLISH: "Calibration type recorded with the measurement.",
        Language.SPANISH: "Tipo de calibración registrado con la medición.",
    },
    "help.measurement.reference_plane": {
        Language.ENGLISH: "Reference plane of the measurement.",
        Language.SPANISH: "Plano de referencia de la medición.",
    },
    "help.measurement.feed_line": {
        Language.ENGLISH: "Feed line associated with the measurement.",
        Language.SPANISH: "Línea de alimentación asociada con la medición.",
    },
    "help.measurement.notes": {
        Language.ENGLISH: "Free-form notes stored with the measurement.",
        Language.SPANISH: "Notas libres guardadas con la medición.",
    },
    "help.results.decision_metrics": {
        Language.ENGLISH: (
            "Metrics derived from the stored sweep and far-field grid. HPBW, "
            "front-to-back, sidelobe level, and resolution are limited by angular "
            "sampling. CP values use the stored axial ratio and are descriptive."
        ),
        Language.SPANISH: (
            "Métricas derivadas del barrido y de la grilla de campo lejano guardados. "
            "HPBW, delante/atrás, lóbulo lateral y resolución están limitados por el "
            "muestreo angular. Los valores CP usan la relación axial guardada y son "
            "descriptivos."
        ),
    },
    "help.results.metric.bandwidth": {
        Language.ENGLISH: (
            "Contiguous SWR ≤ 2.0 range around the selected frequency. A boundary "
            "beyond the sweep is unbracketed."
        ),
        Language.SPANISH: (
            "Rango contiguo con ROE ≤ 2,0 alrededor de la frecuencia seleccionada. "
            "Un borde fuera del barrido queda sin bordes."
        ),
    },
    "help.results.metric.hpbw_azimuth": {
        Language.ENGLISH: (
            "-3 dB width of the azimuth cut through the sampled maximum-gain "
            "direction; 0/360 wrapping is handled."
        ),
        Language.SPANISH: (
            "Ancho a -3 dB del corte de azimut por la dirección de máxima ganancia "
            "muestreada; contempla el cruce 0/360."
        ),
    },
    "help.results.metric.hpbw_elevation": {
        Language.ENGLISH: (
            "-3 dB width of the elevation cut through the sampled maximum-gain "
            "direction; theta is measured from the zenith."
        ),
        Language.SPANISH: (
            "Ancho a -3 dB del corte de elevación por la dirección de máxima "
            "ganancia muestreada; theta se mide desde el cenit."
        ),
    },
    "help.results.metric.front_to_back": {
        Language.ENGLISH: (
            "Forward maximum minus the gain 180° away in azimuth at the same elevation."
        ),
        Language.SPANISH: "Máximo frontal menos la ganancia a 180° en azimut a la misma elevación.",
    },
    "help.results.metric.sidelobe": {
        Language.ENGLISH: (
            "Largest local maximum other than the main peak, relative to the main "
            "peak; limited by the angular grid."
        ),
        Language.SPANISH: (
            "Mayor máximo local distinto del principal, relativo al pico; limitado "
            "por la grilla angular."
        ),
    },
    "help.results.metric.takeoff": {
        Language.ENGLISH: (
            "Elevation above the horizon (90 - theta) at the maximum sampled power gain."
        ),
        Language.SPANISH: (
            "Elevación sobre el horizonte (90 - theta) en la máxima ganancia de "
            "potencia muestreada."
        ),
    },
    "help.results.metric.efficiency": {
        Language.ENGLISH: "Structure radiation efficiency from the power budget.",
        Language.SPANISH: "Eficiencia de radiación de estructura según el balance de potencia.",
    },
    "help.results.metric.directivity": {
        Language.ENGLISH: (
            "Structure-corrected total directivity: NEC power gain divided by "
            "structure efficiency, removing structure losses. Excludes feed-chain "
            "and mismatch losses. Ground patterns are upper-hemisphere only."
        ),
        Language.SPANISH: (
            "Directividad total corregida por estructura: ganancia NEC dividida por "
            "eficiencia de estructura, quitando pérdidas de estructura. Excluye "
            "cadena y desadaptación. Los patrones de suelo son solo hemisferio superior."
        ),
    },
    "help.results.metric.realized": {
        Language.ENGLISH: (
            "Realized gain includes mismatch and the transmitter-side feed-chain "
            "cascade; it is at or below power gain."
        ),
        Language.SPANISH: (
            "La ganancia realizada incluye la desadaptación y la cadena de "
            "alimentación del transmisor; es igual o menor que la ganancia de "
            "potencia."
        ),
    },
    "help.results.metric.axial_ratio": {
        Language.ENGLISH: (
            "20 log10(max(AR, 1/AR)); 0 dB is circular, higher values are more linear."
        ),
        Language.SPANISH: "20 log10(máx(AR, 1/AR)); 0 dB es circular, valores mayores son más lineales.",
    },
    "help.results.metric.polarization": {
        Language.ENGLISH: (
            "Sense derived from the stored polarization: RHCP, LHCP, linear, or the raw label."
        ),
        Language.SPANISH: (
            "Sentido derivado de la polarización guardada: RHCP, LHCP, lineal o la "
            "etiqueta original."
        ),
    },
    "help.results.metric.cp_gain": {
        Language.ENGLISH: (
            "Co-pol CP gain = total gain plus the elliptical mismatch loss; a "
            "heuristic projection, not a validated CP reference."
        ),
        Language.SPANISH: (
            "Ganancia CP copolar = ganancia total más la pérdida por desadaptación "
            "elíptica; proyección heurística, no referencia CP validada."
        ),
    },
    "help.results.metric.xpd": {
        Language.ENGLISH: (
            "Cross-pol discrimination = 20 log10((AR + 1)/(AR - 1)); infinite for "
            "perfect circular polarization."
        ),
        Language.SPANISH: (
            "Discriminación cross-pol = 20 log10((AR + 1)/(AR - 1)); infinita para "
            "polarización circular perfecta."
        ),
    },
    "help.results.metric.resolution": {
        Language.ENGLISH: (
            "Angular spacing of the stored far-field samples, not a solver error estimate."
        ),
        Language.SPANISH: (
            "Separación angular de las muestras de campo lejano guardadas, no una "
            "estimación de error del solver."
        ),
    },
    "help.results.create_matching_network": {
        Language.ENGLISH: (
            "Create a project matching network from the raw primary-side feed "
            "impedance of the selected frequency row."
        ),
        Language.SPANISH: (
            "Crea una red de adaptación del proyecto desde la impedancia cruda de "
            "alimentación del lado primario de la fila de frecuencia seleccionada."
        ),
    },
    "help.section.design": {
        Language.ENGLISH: (
            "Antenna type, template, geometry, feed, ground, and the apply, estimate, "
            "and optimize actions."
        ),
        Language.SPANISH: (
            "Tipo de antena, plantilla, geometría, alimentación, suelo y las acciones "
            "de aplicar, estimar y optimizar."
        ),
    },
    "help.section.solver": {
        Language.ENGLISH: (
            "Per-run solver timeout. It limits each NEC process and does not change the model."
        ),
        Language.SPANISH: (
            "Tiempo límite por corrida. Limita cada proceso NEC y no cambia el modelo."
        ),
    },
    "help.section.sweep": {
        Language.ENGLISH: "Frequency range used for the impedance and SWR sweep.",
        Language.SPANISH: "Rango de frecuencias usado para el barrido de impedancia y ROE.",
    },
    "help.section.pattern": {
        Language.ENGLISH: (
            "Far-field pattern resolution and the frequencies used for pattern snapshots."
        ),
        Language.SPANISH: (
            "Resolución del patrón de campo lejano y las frecuencias usadas para las "
            "capturas de patrón."
        ),
    },
    "help.section.band": {
        Language.ENGLISH: "Select and run the amateur bands analyzed for the current design.",
        Language.SPANISH: "Seleccioná y ejecutá las bandas de radioaficionado analizadas para el diseño actual.",
    },
    "help.section.geometry": {
        Language.ENGLISH: "Dimensioned construction view and 3D view of the canonical wire model.",
        Language.SPANISH: "Vista de construcción acotada y vista 3D del modelo de hilos canónico.",
    },
    "help.action.show_geometry_panel": {
        Language.ENGLISH: (
            "Show or hide the geometry panel. Hiding gives the results charts the "
            "full editor height; restore it from the Geometry bar, the chevron, or "
            "Ctrl+Shift+G."
        ),
        Language.SPANISH: (
            "Mostrá u ocultá el panel de geometría. Ocultarlo le da a los gráficos "
            "de resultados toda la altura del editor; restauralo desde la barra "
            "Geometría, el chevrón o Ctrl+Shift+G."
        ),
    },
    "help.geometry.collapse_panel": {
        Language.ENGLISH: (
            "Collapse the geometry panel to give the results charts more vertical "
            "space. Restore it from the Geometry bar or View > Show geometry panel "
            "(Ctrl+Shift+G)."
        ),
        Language.SPANISH: (
            "Contraé el panel de geometría para darle más espacio vertical a los "
            "gráficos de resultados. Restauralo desde la barra Geometría o Ver > "
            "Mostrar panel de geometría (Ctrl+Shift+G)."
        ),
    },
    "help.geometry.link_3d_views": {
        Language.ENGLISH: (
            "Synchronize yaw and pitch with the 3D pattern lobe. Zoom and pan stay "
            "independent. Enabling the link switches Construction to 3D and adopts "
            "the geometry camera; returning to Construction turns the link off."
        ),
        Language.SPANISH: (
            "Sincroniza guiñada e inclinación con el lóbulo 3D del patrón. Zoom y "
            "desplazamiento son independientes. Al activar el enlace, Construcción "
            "cambia a 3D y se adopta la cámara de geometría; al volver a Construcción, "
            "el enlace se desactiva."
        ),
    },
    "help.geometry.view": {
        Language.ENGLISH: (
            "Construction shows the dimensioned sketch; 3D shows the interactive "
            "geometry and linked pattern lobe."
        ),
        Language.SPANISH: (
            "Construcción muestra el croquis acotado; 3D muestra la geometría "
            "interactiva y el lóbulo del patrón enlazado."
        ),
    },
    "help.geometry.vertical_scale": {
        Language.ENGLISH: (
            "Vertical exaggeration for the 3D geometry view. It changes the display "
            "only, not the antenna model."
        ),
        Language.SPANISH: (
            "Exageración vertical de la vista 3D de geometría. Cambia solo la "
            "visualización, no el modelo de antena."
        ),
    },
    "help.geometry.zoom": {
        Language.ENGLISH: (
            "Selected zoom factor for the sketch. Use the mouse wheel to zoom, drag "
            "to pan, or double-click to reset; + and - also zoom."
        ),
        Language.SPANISH: (
            "Factor de zoom seleccionado para el croquis. Usá la rueda para acercar, "
            "arrastrá para desplazar o doble clic para restablecer; + y - también "
            "acercan."
        ),
    },
    "help.section.feed_matching": {
        Language.ENGLISH: (
            "Internal EFHW matching, project matching network, feed line, and balun "
            "loss for the current design."
        ),
        Language.SPANISH: (
            "Adaptación interna del EFHW, red de adaptación del proyecto, línea de "
            "alimentación y pérdida del balun para el diseño actual."
        ),
    },
    "help.section.workflow": {
        Language.ENGLISH: "Current recommendation and the next action for this design.",
        Language.SPANISH: "Recomendación actual y próxima acción para este diseño.",
    },
    "help.section.installation": {
        Language.ENGLISH: "Active installation profile: site envelope, support, ground, and notes.",
        Language.SPANISH: "Perfil de instalación activo: entorno, soporte, suelo y notas del sitio.",
    },
    "help.action.installation_profile": {
        Language.ENGLISH: "Create, edit, duplicate, or activate an installation profile.",
        Language.SPANISH: "Creá, editá, duplicá o activá un perfil de instalación.",
    },
    "help.action.site_ground": {
        Language.ENGLISH: "Edit the project-level second-medium/cliff profile. It changes far-field patterns only; SWR and currents stay on the design ground.",
        Language.SPANISH: "Editá el perfil de segundo medio/acantilado del proyecto. Solo cambia el patrón de campo lejano; la ROE y las corrientes quedan en el suelo del diseño.",
    },
    "help.action.feed_chain": {
        Language.ENGLISH: "Show the feed-chain stages and their dissipative losses.",
        Language.SPANISH: "Mostrá las etapas de la cadena y sus pérdidas disipativas.",
    },
    "help.action.component_calculator": {
        Language.ENGLISH: "Open coil, trap, balun, and conductor construction calculators.",
        Language.SPANISH: "Abrí calculadoras de bobina, trampa, balun y conductor.",
    },
    "help.action.materials_reference": {
        Language.ENGLISH: ("Open source-backed wire, coax, ferrite, and insulator reference data."),
        Language.SPANISH: (
            "Abrí datos de referencia con fuentes de alambre, coaxil, ferrita y aisladores."
        ),
    },
    "help.action.measurement_sessions": {
        Language.ENGLISH: (
            "Group measurements into field sessions and compare them before and after tuning."
        ),
        Language.SPANISH: (
            "Agrupá mediciones en sesiones de campo y comparalas antes y después de ajustar."
        ),
    },
    "help.action.project_journal": {
        Language.ENGLISH: (
            "Record dated decisions, as-built changes, photos, and notes, and compare "
            "captured design snapshots."
        ),
        Language.SPANISH: (
            "Registrá decisiones fechadas, cambios as-built, fotos y notas, y compará "
            "instantáneas de diseño capturadas."
        ),
    },
    "help.action.tuning_assistant": {
        Language.ENGLISH: (
            "Estimate a bounded primary-dimension change from a measured reference and solver sensitivity."
        ),
        Language.SPANISH: (
            "Estimá un cambio acotado de la dimensión principal a partir de una referencia "
            "medida y la sensibilidad del solver."
        ),
    },
    "help.action.parameter_sweep": {
        Language.ENGLISH: ("Run a bounded 1D or 2D what-if sweep over family design variables."),
        Language.SPANISH: ("Ejecutá un barrido acotado 1D o 2D de variables del diseño."),
    },
    "help.action.guided_experiments": {
        Language.ENGLISH: (
            "Run one of three curated sweeps that explain resonance, ground height, "
            "and two-dimensional interaction."
        ),
        Language.SPANISH: (
            "Ejecutá uno de tres barridos guiados que explican resonancia, altura "
            "sobre el suelo e interacción en dos dimensiones."
        ),
    },
    "help.action.robustness": {
        Language.ENGLISH: (
            "Run deterministic corner cases and a seeded Monte Carlo tolerance analysis."
        ),
        Language.SPANISH: (
            "Ejecutá casos de esquina deterministas y un análisis de tolerancia "
            "Monte Carlo con semilla."
        ),
    },
    "help.measurement.session": {
        Language.ENGLISH: "Optional field session that groups measurements taken under the same setup.",
        Language.SPANISH: "Sesión de campo opcional que agrupa mediciones tomadas con la misma instalación.",
    },
    "help.measurement.select": {
        Language.ENGLISH: "Imported measurement used for the chart, table, and details.",
        Language.SPANISH: "Medición importada usada para el gráfico, la tabla y los detalles.",
    },
    "help.measurement.metric": {
        Language.ENGLISH: (
            "Quantity plotted against the simulated sweep: SWR, resistance, "
            "reactance, or impedance magnitude."
        ),
        Language.SPANISH: (
            "Cantidad graficada contra el barrido simulado: ROE, resistencia, "
            "reactancia o magnitud de impedancia."
        ),
    },
    "help.measurement.edit": {
        Language.ENGLISH: "Edit the selected measurement's metadata and stored samples.",
        Language.SPANISH: "Editá los metadatos y las muestras guardadas de la medición seleccionada.",
    },
    "help.measurement.delete": {
        Language.ENGLISH: "Delete the selected measurement from the project after confirmation.",
        Language.SPANISH: "Eliminá la medición seleccionada del proyecto tras confirmar.",
    },
    "help.measurement.uncertainty.title": {
        Language.ENGLISH: "Documentation and comparison limits for the selected measurement.",
        Language.SPANISH: "Límites de documentación y comparación de la medición seleccionada.",
    },
    "help.measurement.uncertainty.level": {
        Language.ENGLISH: (
            "Documentation quality based on calibration, reference plane, feed line, "
            "and session conditions; not a numerical uncertainty."
        ),
        Language.SPANISH: (
            "Calidad de documentación según calibración, plano de referencia, línea y "
            "condiciones; no es una incertidumbre numérica."
        ),
    },
    "help.measurement.uncertainty.factors": {
        Language.ENGLISH: (
            "Documented fields, sweep resolution, resonance count, and simulated coverage."
        ),
        Language.SPANISH: (
            "Campos documentados, resolución del barrido, cantidad de resonancias y "
            "cobertura simulada."
        ),
    },
    "help.measurement.uncertainty.warnings": {
        Language.ENGLISH: (
            "Missing metadata and comparison limits that can affect interpretation."
        ),
        Language.SPANISH: (
            "Metadatos faltantes y límites de comparación que pueden afectar la interpretación."
        ),
    },
    "help.measurement.sessions": {
        Language.ENGLISH: "Open the measurement timeline and session manager.",
        Language.SPANISH: "Abrí la línea de tiempo y el gestor de sesiones de medición.",
    },
    "help.measurement.compare": {
        Language.ENGLISH: "Compare two measurements on their overlapping frequency range.",
        Language.SPANISH: "Compará dos mediciones en su rango de frecuencia superpuesto.",
    },
    "help.measurement.tune": {
        Language.ENGLISH: "Estimate a bounded dimension change from this measurement and the solver.",
        Language.SPANISH: "Estimá un cambio acotado de dimensión desde esta medición y el solver.",
    },
    "help.measurement.session.name": {
        Language.ENGLISH: "Name shown in the timeline and measurement selector.",
        Language.SPANISH: "Nombre que aparece en la línea de tiempo y el selector.",
    },
    "help.measurement.session.date": {
        Language.ENGLISH: "Date and time of the field session.",
        Language.SPANISH: "Fecha y hora de la sesión de campo.",
    },
    "help.measurement.session.design": {
        Language.ENGLISH: "Design measured in this session; optional.",
        Language.SPANISH: "Diseño medido en esta sesión; opcional.",
    },
    "help.measurement.session.location": {
        Language.ENGLISH: "Site or location of the session.",
        Language.SPANISH: "Sitio o ubicación de la sesión.",
    },
    "help.measurement.session.conditions": {
        Language.ENGLISH: "Ground, weather, height, and other conditions.",
        Language.SPANISH: "Suelo, clima, altura y otras condiciones.",
    },
    "help.measurement.session.notes": {
        Language.ENGLISH: "What changed or what to remember about the session.",
        Language.SPANISH: "Qué cambió o qué recordar de la sesión.",
    },
    "help.measurement.sessions.timeline": {
        Language.ENGLISH: "Sessions ordered by date; unassigned measurements appear at the end.",
        Language.SPANISH: "Sesiones ordenadas por fecha; las mediciones sin sesión aparecen al final.",
    },
    "help.measurement.sessions.details": {
        Language.ENGLISH: "Selected session date, design, location, conditions, and notes.",
        Language.SPANISH: "Fecha, diseño, ubicación, condiciones y notas de la sesión.",
    },
    "help.measurement.sessions.table": {
        Language.ENGLISH: "Measurements in the selected session.",
        Language.SPANISH: "Mediciones de la sesión seleccionada.",
    },
    "help.measurement.sessions.new": {
        Language.ENGLISH: "Create a field session.",
        Language.SPANISH: "Crear una sesión de campo.",
    },
    "help.measurement.sessions.edit": {
        Language.ENGLISH: "Change the selected session.",
        Language.SPANISH: "Cambiar la sesión seleccionada.",
    },
    "help.measurement.sessions.delete": {
        Language.ENGLISH: "Delete the session and keep its measurements as unassigned.",
        Language.SPANISH: "Eliminar la sesión y conservar sus mediciones sin sesión.",
    },
    "help.measurement.sessions.edit_measurement": {
        Language.ENGLISH: "Edit the selected measurement or assign it to a session.",
        Language.SPANISH: "Editar la medición seleccionada o asignarla a una sesión.",
    },
    "help.measurement.sessions.compare": {
        Language.ENGLISH: "Compare two measurements from any session.",
        Language.SPANISH: "Comparar dos mediciones de cualquier sesión.",
    },
    "help.measurement.comparison.reference": {
        Language.ENGLISH: "Reference impedance used for both SWR curves; it does not change R or X.",
        Language.SPANISH: "Impedancia de referencia usada para ambas curvas de ROE; no cambia R ni X.",
    },
    "help.measurement.comparison.before": {
        Language.ENGLISH: "Baseline measurement.",
        Language.SPANISH: "Medición de referencia.",
    },
    "help.measurement.comparison.after": {
        Language.ENGLISH: "Measurement after the change.",
        Language.SPANISH: "Medición después del cambio.",
    },
    "help.measurement.comparison.summary": {
        Language.ENGLISH: "Compared points and mean/max impedance change.",
        Language.SPANISH: "Puntos comparados y cambio medio/máximo de impedancia.",
    },
    "help.measurement.comparison.table": {
        Language.ENGLISH: "Aligned frequency, R, X, SWR, and deltas for both measurements.",
        Language.SPANISH: "Frecuencia, R, X, ROE y diferencias alineadas para ambas mediciones.",
    },
    "help.measurement.comparison.plot": {
        Language.ENGLISH: "SWR before and after at the comparison reference impedance.",
        Language.SPANISH: "ROE antes y después con la impedancia de referencia elegida.",
    },
    "help.action.preflight": {
        Language.ENGLISH: (
            "Pre-flight check of geometry, feedpoint, segmentation, site, "
            "simulation, and construction data before building."
        ),
        Language.SPANISH: (
            "Revisá geometría, alimentación, segmentación, sitio, simulación y "
            "datos de construcción antes de construir."
        ),
    },
    "help.action.construction_record": {
        Language.ENGLISH: "Record as-built dimensions, notes, and the construction checklist.",
        Language.SPANISH: "Registrá dimensiones as-built, notas y la lista de control.",
    },
    "help.action.bom_costs": {
        Language.ENGLISH: (
            "Enter manual unit costs for the conductor and hardware BOM rows; "
            "the total is shown in the construction sheet and PDF."
        ),
        Language.SPANISH: (
            "Ingresá costos unitarios manuales para las filas de conductores y "
            "herrajes; el total se muestra en la hoja de construcción y el PDF."
        ),
    },
    "help.table.feed_chain": {
        Language.ENGLISH: "Per-frequency SWR, mismatch, line, network, balun, delivered, and radiated power.",
        Language.SPANISH: "ROE, desadaptación, línea, red, balun, potencia entregada y radiada por frecuencia.",
    },
    "help.section.advisor": {
        Language.ENGLISH: "Bands, site limits, and practical preferences used to shortlist catalog antennas.",
        Language.SPANISH: "Bandas, límites del sitio y preferencias prácticas para preseleccionar antenas del catálogo.",
    },
    "help.action.reference_library": {
        Language.ENGLISH: (
            "Browse source-backed starting designs, inspect their published reference "
            "and modeled scope, and open one as a new project."
        ),
        Language.SPANISH: (
            "Recorré diseños iniciales con fuente, revisá su referencia publicada y "
            "alcance modelado, y abrí uno como proyecto nuevo."
        ),
    },
    "help.action.antenna_advisor": {
        Language.ENGLISH: "Describe your needs and get a shortlist of catalog antennas.",
        Language.SPANISH: "Describí tus necesidades y obtené una preselección de antenas del catálogo.",
    },
    "help.action.new": {
        Language.ENGLISH: "Create a project from the antenna catalog.",
        Language.SPANISH: "Creá un proyecto desde el catálogo de antenas.",
    },
    "help.action.open": {
        Language.ENGLISH: "Open an existing .antennadesk project.",
        Language.SPANISH: "Abrí un proyecto .antennadesk existente.",
    },
    "help.action.save": {
        Language.ENGLISH: "Save the current project to its existing file.",
        Language.SPANISH: "Guardá el proyecto actual en su archivo existente.",
    },
    "help.action.save_as": {
        Language.ENGLISH: "Save the current project under a new file name.",
        Language.SPANISH: "Guardá el proyecto actual con un nombre de archivo nuevo.",
    },
    "help.action.exit": {
        Language.ENGLISH: "Close AntennaDesk and prompt to save unsaved project changes.",
        Language.SPANISH: "Cerrá AntennaDesk y pedí guardar los cambios no guardados del proyecto.",
    },
    "help.action.import_nec": {
        Language.ENGLISH: "Import an NEC deck as a new editable antenna design.",
        Language.SPANISH: "Importá un deck NEC como un diseño de antena editable nuevo.",
    },
    "help.action.import_mmana": {
        Language.ENGLISH: "Import a MMANA antenna file as a new editable design.",
        Language.SPANISH: "Importá un archivo de antena MMANA como un diseño editable nuevo.",
    },
    "help.action.undo": {
        Language.ENGLISH: "Undo the last project edit.",
        Language.SPANISH: "Deshacé la última edición del proyecto.",
    },
    "help.action.redo": {
        Language.ENGLISH: "Redo the last undone project edit.",
        Language.SPANISH: "Rehacé la última edición deshecha del proyecto.",
    },
    "help.action.preferences": {
        Language.ENGLISH: ("Change language, display units, theme, font size, and workflow mode."),
        Language.SPANISH: (
            "Cambiá idioma, unidades de visualización, tema, tamaño de fuente y modo de trabajo."
        ),
    },
    "help.action.change_template": {
        Language.ENGLISH: (
            "Change the current antenna family while keeping or replacing compatible data."
        ),
        Language.SPANISH: (
            "Cambiá la familia de antena actual conservando o reemplazando los datos compatibles."
        ),
    },
    "help.action.construction": {
        Language.ENGLISH: "Open the construction sheet and its print and package options.",
        Language.SPANISH: "Abrí la hoja de construcción y sus opciones de impresión y paquete.",
    },
    "help.action.loads": {
        Language.ENGLISH: "Edit series loads and parallel traps on antenna wires.",
        Language.SPANISH: "Editá cargas en serie y trampas paralelas en los hilos de la antena.",
    },
    "help.action.transmission_lines": {
        Language.ENGLISH: "Edit transmission-line segments attached to the antenna model.",
        Language.SPANISH: "Editá segmentos de línea de transmisión conectados al modelo de antena.",
    },
    "help.action.new_variant": {
        Language.ENGLISH: "Create another design variant in the current project.",
        Language.SPANISH: "Creá otra variante de diseño en el proyecto actual.",
    },
    "help.action.rename_variant": {
        Language.ENGLISH: "Rename the current design variant.",
        Language.SPANISH: "Renombrá la variante de diseño actual.",
    },
    "help.action.delete_variant": {
        Language.ENGLISH: "Delete the current design variant after confirmation.",
        Language.SPANISH: "Eliminá la variante de diseño actual después de confirmar.",
    },
    "help.action.compare": {
        Language.ENGLISH: "Compare simulated results across project design variants.",
        Language.SPANISH: "Compará resultados simulados entre variantes del proyecto.",
    },
    "help.action.edit_custom": {
        Language.ENGLISH: "Edit the custom wire coordinates and wire properties.",
        Language.SPANISH: "Editá las coordenadas y propiedades de los hilos personalizados.",
    },
    "help.action.convert_custom": {
        Language.ENGLISH: "Convert the current template wires into editable custom wires.",
        Language.SPANISH: "Convertí los hilos de la plantilla actual en hilos personalizados editables.",
    },
    "help.action.feed_line": {
        Language.ENGLISH: "Edit the project feed-line type, length, velocity factor, and loss.",
        Language.SPANISH: (
            "Editá tipo, longitud, factor de velocidad y pérdida de la línea de alimentación."
        ),
    },
    "help.action.balun_loss": {
        Language.ENGLISH: "Edit the balun or unun loss model used by the feed chain.",
        Language.SPANISH: (
            "Editá el modelo de pérdida del balun o unun usado por la cadena de alimentación."
        ),
    },
    "help.action.locate_solver": {
        Language.ENGLISH: "Choose the external NEC-2 solver executable path.",
        Language.SPANISH: "Elegí la ruta del ejecutable del solver NEC-2 externo.",
    },
    "help.action.compact_history": {
        Language.ENGLISH: "Remove cached simulation runs that are not referenced by the project.",
        Language.SPANISH: (
            "Eliminá corridas de simulación en caché que el proyecto no referencia."
        ),
    },
    "help.action.whats_this": {
        Language.ENGLISH: (
            "Enter What's This mode, then click a control or label to read its help."
        ),
        Language.SPANISH: (
            "Activá el modo ¿Qué es esto? y hacé clic en un control o etiqueta para leer su ayuda."
        ),
    },
    "help.action.about": {
        Language.ENGLISH: "Show application version, license, and author information.",
        Language.SPANISH: "Mostrá versión, licencia y datos del autor de la aplicación.",
    },
    "help.menu.file": {
        Language.ENGLISH: "Project, design, bundle, import, export, and exit commands.",
        Language.SPANISH: "Comandos de proyecto, diseño, bundle, importación, exportación y salida.",
    },
    "help.menu.edit": {
        Language.ENGLISH: "Undo or redo edits and open application preferences.",
        Language.SPANISH: "Deshacé o rehacé cambios y abrí las preferencias de la aplicación.",
    },
    "help.menu.view": {
        Language.ENGLISH: "Choose the workflow mode and show or hide the geometry panel.",
        Language.SPANISH: "Elegí el modo de trabajo y mostrá u ocultá el panel de geometría.",
    },
    "help.menu.workflow_mode": {
        Language.ENGLISH: "Switch between guided, standard, and advanced interface density.",
        Language.SPANISH: "Cambiá entre interfaz guiada, estándar y avanzada.",
    },
    "help.menu.import": {
        Language.ENGLISH: "Import NEC decks, MMANA files, bundles, or VNA measurements.",
        Language.SPANISH: "Importá decks NEC, archivos MMANA, bundles o mediciones VNA.",
    },
    "help.menu.export": {
        Language.ENGLISH: "Export results, geometry, NEC decks, CSV tables, reports, and bundles.",
        Language.SPANISH: (
            "Exportá resultados, geometría, decks NEC, tablas CSV, informes y bundles."
        ),
    },
    "help.menu.design": {
        Language.ENGLISH: "Edit the current design, matching, feed, loads, and construction data.",
        Language.SPANISH: (
            "Editá el diseño actual, adaptación, alimentación, cargas y datos de construcción."
        ),
    },
    "help.menu.variants": {
        Language.ENGLISH: "Create, rename, delete, or compare designs in the project.",
        Language.SPANISH: "Creá, renombrá, eliminá o compará diseños del proyecto.",
    },
    "help.menu.custom_wires": {
        Language.ENGLISH: "Edit or convert custom wire geometry.",
        Language.SPANISH: "Editá o convertí la geometría de hilos personalizados.",
    },
    "help.menu.simulation": {
        Language.ENGLISH: ("Run simulations, band analysis, convergence, and feed-chain setup."),
        Language.SPANISH: (
            "Ejecutá simulaciones, análisis por banda, convergencia y configuración de la cadena."
        ),
    },
    "help.menu.tools": {
        Language.ENGLISH: (
            "Open calculators, references, measurements, tuning, analysis, and history tools."
        ),
        Language.SPANISH: (
            "Abrí calculadoras, referencias, mediciones, ajuste, análisis y herramientas de historial."
        ),
    },
    "help.menu.help": {
        Language.ENGLISH: "Open What's This help and application information.",
        Language.SPANISH: "Abrí la ayuda ¿Qué es esto? y la información de la aplicación.",
    },
    "help.start.no_recent": {
        Language.ENGLISH: "No recent projects are available yet. Open or save a project to add it here.",
        Language.SPANISH: "Todavía no hay proyectos recientes. Abrí o guardá un proyecto para agregarlo aquí.",
    },
    "help.start.example.dipole": {
        Language.ENGLISH: "Create a new editable 40 m wire dipole example project.",
        Language.SPANISH: "Creá un proyecto de ejemplo editable con un dipolo de hilo de 40 m.",
    },
    "help.start.example.yagi": {
        Language.ENGLISH: "Create a new editable 20 m five-element Yagi example project.",
        Language.SPANISH: "Creá un proyecto de ejemplo editable con una Yagi de cinco elementos de 20 m.",
    },
    "help.start.example.vertical": {
        Language.ENGLISH: "Create a new editable 20 m ground-plane vertical example project.",
        Language.SPANISH: (
            "Creá un proyecto de ejemplo editable con una vertical plano de tierra de 20 m."
        ),
    },
    "help.action.edit_generator": {
        Language.ENGLISH: "Edit the generator preset and parameters for the custom wire geometry.",
        Language.SPANISH: (
            "Editá el preset y los parámetros del generador para la geometría de hilos personalizados."
        ),
    },
    "help.preferences.restore_defaults": {
        Language.ENGLISH: "Restore all displayed preferences to their default values.",
        Language.SPANISH: "Restablecé todas las preferencias mostradas a sus valores predeterminados.",
    },
    "help.start.recent": {
        Language.ENGLISH: (
            "Double-click a recent project to open it. Only the file name is shown; "
            "the full path stays in the local settings."
        ),
        Language.SPANISH: (
            "Hacé doble clic en un proyecto reciente para abrirlo. Solo se muestra "
            "el nombre del archivo; la ruta completa queda en la configuración local."
        ),
    },
    "help.start.remove_recent": {
        Language.ENGLISH: "Remove the selected project from the recent list.",
        Language.SPANISH: "Quitá el proyecto seleccionado de la lista de recientes.",
    },
    "help.start.examples": {
        Language.ENGLISH: "Create a normal editable project from a catalog example.",
        Language.SPANISH: "Creá un proyecto editable normal a partir de un ejemplo del catálogo.",
    },
    "help.start.reference_library": {
        Language.ENGLISH: "Open the source-backed reference design library.",
        Language.SPANISH: "Abrí la biblioteca de diseños de referencia con fuentes.",
    },
    "help.action.save_design_only": {
        Language.ENGLISH: (
            "Save the project metadata and designs without simulation runs or "
            "optimization summaries. The saved file is smaller but loses the "
            "stored history."
        ),
        Language.SPANISH: (
            "Guarda los metadatos y diseños del proyecto sin corridas de "
            "simulación ni resúmenes de optimización. El archivo es más chico "
            "pero pierde el historial guardado."
        ),
    },
    "help.action.export_project_bundle": {
        Language.ENGLISH: (
            "Save the project and its referenced images as one portable ZIP bundle."
        ),
        Language.SPANISH: (
            "Guardá el proyecto y sus imágenes referenciadas en un único bundle ZIP portátil."
        ),
    },
    "help.action.import_project_bundle": {
        Language.ENGLISH: (
            "Import a project bundle and extract its images into a new local folder."
        ),
        Language.SPANISH: (
            "Importá un bundle de proyecto y extraé sus imágenes en una carpeta local nueva."
        ),
    },
    "help.table.advisor": {
        Language.ENGLISH: "Shortlisted antennas, fit level, bands, space, height, feed, and build effort.",
        Language.SPANISH: "Antenas preseleccionadas, encaje, bandas, espacio, altura, alimentación y esfuerzo.",
    },
    "help.table.comparison": {
        Language.ENGLISH: "Metric-by-design comparison table.",
        Language.SPANISH: "Tabla de métricas por diseño.",
    },
    "help.confidence.title": {
        Language.ENGLISH: "Evidence, modeled scope, limitations, and uncertainties for the current result.",
        Language.SPANISH: "Evidencia, alcance modelado, limitaciones e incertidumbres del resultado actual.",
    },
    "help.confidence.topic": {
        Language.ENGLISH: "Choose a result topic to read its practical meaning and limitations.",
        Language.SPANISH: "Elegí un tema del resultado para leer su significado práctico y sus límites.",
    },
    "help.action.next_step": {
        Language.ENGLISH: "Run the recommended next action for the current design.",
        Language.SPANISH: "Ejecutá la próxima acción recomendada para el diseño actual.",
    },
    "help.action.show_advanced": {
        Language.ENGLISH: "Reveal the full editor and advanced simulation controls.",
        Language.SPANISH: "Mostrá el editor completo y los controles de simulación avanzada.",
    },
    "help.mode.guided": {
        Language.ENGLISH: "Guided hides advanced options and shows one next step at a time.",
        Language.SPANISH: "Guiado oculta las opciones avanzadas y muestra un próximo paso por vez.",
    },
    "help.mode.standard": {
        Language.ENGLISH: "Standard shows the full editor with advanced options collapsed.",
        Language.SPANISH: "Estándar muestra el editor completo con las opciones avanzadas contraídas.",
    },
    "help.mode.advanced": {
        Language.ENGLISH: "Advanced expands the solver, sweep, pattern, and band-analysis controls.",
        Language.SPANISH: "Avanzado expande el solver, el barrido, el patrón y el análisis por banda.",
    },
    "help.preferences.units": {
        Language.ENGLISH: (
            "Automatic length units follow each value: mm/cm/m in metric or in/ft "
            "in imperial. Fixed meters or feet applies one unit to every length."
        ),
        Language.SPANISH: (
            "Las unidades automáticas siguen cada valor: mm/cm/m en métrico o in/ft "
            "en imperial. Metros o pies fijos aplican una sola unidad a cada largo."
        ),
    },
    "help.preferences.solver": {
        Language.ENGLISH: (
            "nec2c is the default solver. MoMWire is optional, experimental, and "
            "pinned to the bs2 basis; switching solvers clears cached results and "
            "cross-solver comparisons."
        ),
        Language.SPANISH: (
            "nec2c es el solver predeterminado. MoMWire es opcional, experimental y "
            "fija la base bs2; cambiar de solver borra los resultados en caché y las "
            "comparaciones entre solvers."
        ),
    },
    "help.preferences.workflow_mode": {
        Language.ENGLISH: "Guided, Standard, or Advanced control how much of the editor is visible.",
        Language.SPANISH: "Guiado, Estándar o Avanzado controlan cuánto del editor se muestra.",
    },
    "help.preferences.report_3d": {
        Language.ENGLISH: (
            "Adds one deterministic vector 3D total-gain wireframe to the primary "
            "far-field section of HTML and PDF reports. Band sections keep their "
            "2D cuts. Single-cut results still report the unavailable state."
        ),
        Language.SPANISH: (
            "Agrega una figura vectorial 3D determinista de ganancia total a la "
            "sección principal de campo lejano de los informes HTML y PDF. Las "
            "bandas conservan sus cortes 2D; un solo corte muestra el estado no "
            "disponible."
        ),
    },
    "help.preferences.report_band_3d": {
        Language.ENGLISH: (
            "Adds one 3D wireframe per analyzed band after its 2D cuts. This "
            "makes reports longer and larger; leave it off for routine exports."
        ),
        Language.SPANISH: (
            "Agrega una figura 3D por banda analizada después de sus cortes 2D. "
            "Hace los informes más largos y pesados; dejala apagada para "
            "exportaciones habituales."
        ),
    },
    "help.preferences.restore_last_project": {
        Language.ENGLISH: (
            "On startup, reopen the most recent project if its file still exists. "
            "A missing file is removed from the recent list instead of being recreated."
        ),
        Language.SPANISH: (
            "Al iniciar, reabre el proyecto más reciente si el archivo todavía existe. "
            "Un archivo faltante se quita de la lista de recientes en vez de recrearse."
        ),
    },
    "help.preferences.autosave": {
        Language.ENGLISH: (
            "While a project has unsaved changes, write an atomic recovery copy in the "
            "application data folder. A normal save or close removes it. This never "
            "overwrites the project file."
        ),
        Language.SPANISH: (
            "Mientras un proyecto tiene cambios sin guardar, escribe una copia de "
            "recuperación atómica en la carpeta de datos de la aplicación. Un guardado "
            "o cierre normal la elimina. Nunca sobrescribe el archivo del proyecto."
        ),
    },
    "help.preferences.theme": {
        Language.ENGLISH: (
            "System follows the operating-system palette at startup. Light and Dark "
            "apply a fixed application palette immediately."
        ),
        Language.SPANISH: (
            "Sistema sigue la paleta del sistema operativo al iniciar. Claro y Oscuro "
            "aplican una paleta fija de la aplicación de inmediato."
        ),
    },
    "help.action.matching_network": {
        Language.ENGLISH: "Edit or create the project-wide L, Pi, or T matching network.",
        Language.SPANISH: "Edita o crea la red de adaptación L, Pi o T de todo el proyecto.",
    },
    "help.action.simulate": {
        Language.ENGLISH: "Save the current form values and run the solver.",
        Language.SPANISH: "Guardá los valores actuales del formulario y ejecutá el solver.",
    },
    "help.action.design_from_frequency": {
        Language.ENGLISH: (
            "Estimate the current template's dimensions from its design "
            "frequency. Disabled when the template has no frequency-first "
            "estimator."
        ),
        Language.SPANISH: (
            "Estimá las dimensiones de la plantilla actual desde su frecuencia "
            "de diseño. Se deshabilita cuando la plantilla no tiene estimador "
            "desde frecuencia."
        ),
    },
    "help.action.analyze_bands": {
        Language.ENGLISH: "Run the current design over a selected set of amateur bands.",
        Language.SPANISH: "Ejecutá el diseño actual sobre un conjunto seleccionado de bandas.",
    },
    "help.action.convergence_study": {
        Language.ENGLISH: (
            "Run the same model at three to five segment densities and report "
            "self-consistency, not validated accuracy."
        ),
        Language.SPANISH: (
            "Ejecutá el mismo modelo con tres a cinco densidades de segmentos y "
            "mostrá autocoherencia, no exactitud validada."
        ),
    },
    "help.action.apply_design": {
        Language.ENGLISH: "Save the current form values without running the solver.",
        Language.SPANISH: "Guardá los valores actuales del formulario sin ejecutar el solver.",
    },
    "help.action.optimize": {
        Language.ENGLISH: "Open the family optimizer for the current design.",
        Language.SPANISH: "Abrí el optimizador de familia para el diseño actual.",
    },
    "help.action.scale_frequency": {
        Language.ENGLISH: (
            "Scale the tuned electrical geometry to a new design frequency; installation "
            "and matching values are preserved."
        ),
        Language.SPANISH: (
            "Escalá la geometría eléctrica ajustada a una nueva frecuencia de diseño; se "
            "conservan la instalación y los valores de adaptación."
        ),
    },
    "help.action.optimize_apply_best": {
        Language.ENGLISH: (
            "Apply the candidate with the best optimization score; another candidate "
            "may have a lower SWR."
        ),
        Language.SPANISH: (
            "Aplicá el candidato con la mejor puntuación de optimización; otro candidato "
            "puede tener una ROE más baja."
        ),
    },
    "help.action.optimize_apply_best_swr": {
        Language.ENGLISH: (
            "Apply the feasible candidate with the lowest modeled SWR, regardless of "
            "its optimization score."
        ),
        Language.SPANISH: (
            "Aplicá el candidato factible con la ROE modelada más baja, sin importar "
            "su puntuación de optimización."
        ),
    },
    "help.tab.design": {
        Language.ENGLISH: (
            "Antenna parameters, feed and matching, and the active installation profile."
        ),
        Language.SPANISH: (
            "Parámetros de la antena, alimentación y adaptación, y perfil de instalación activo."
        ),
    },
    "help.tab.simulation": {
        Language.ENGLISH: (
            "Solver timeout, frequency sweep, pattern resolution, and band analysis."
        ),
        Language.SPANISH: (
            "Tiempo límite del solver, barrido de frecuencias, resolución del patrón y "
            "análisis por bandas."
        ),
    },
    "help.tab.impedance": {
        Language.ENGLISH: "Impedance, SWR, and band charts.",
        Language.SPANISH: "Gráficos de impedancia, ROE y bandas.",
    },
    "help.tab.smith": {
        Language.ENGLISH: "Impedance locus and reference-plane preview on the Smith chart.",
        Language.SPANISH: (
            "Locus de impedancia y vista previa del plano de referencia en la carta de Smith."
        ),
    },
    "help.tab.sources": {
        Language.ENGLISH: "Per-source voltage, current, impedance, and power for multi-source antennas.",
        Language.SPANISH: "Tensión, corriente, impedancia y potencia por fuente para antenas multifuente.",
    },
    "help.tab.pattern": {
        Language.ENGLISH: (
            "Side-by-side azimuth and elevation cuts, the 3D radiation pattern, "
            "and the axial-ratio view."
        ),
        Language.SPANISH: (
            "Cortes de azimut y elevación lado a lado, el patrón de radiación 3D "
            "y la vista de relación axial."
        ),
    },
    "help.tab.polarization": {
        Language.ENGLISH: ("Axial ratio versus angle for the selected azimuth and elevation cuts."),
        Language.SPANISH: (
            "Relación axial versus ángulo para los cortes de azimut y elevación seleccionados."
        ),
    },
    "help.tab.currents": {
        Language.ENGLISH: "Wire current distribution.",
        Language.SPANISH: "Distribución de corriente en los hilos.",
    },
    "help.tab.measurements": {
        Language.ENGLISH: "Imported VNA measurements and comparison.",
        Language.SPANISH: "Mediciones VNA importadas y comparación.",
    },
    "help.tab.diagnostics": {
        Language.ENGLISH: "Solver warnings and validation messages.",
        Language.SPANISH: "Advertencias del solver y mensajes de validación.",
    },
    "help.tab.raw": {
        Language.ENGLISH: "Raw NEC input and solver output.",
        Language.SPANISH: "Entrada NEC y salida del solver sin procesar.",
    },
    "help.tab.bands": {
        Language.ENGLISH: "Per-band results from the last analysis.",
        Language.SPANISH: "Resultados por banda del último análisis.",
    },
    "help.section.feed_connection": {
        Language.ENGLISH: "Physical feed wiring, interface, and modeled limits.",
        Language.SPANISH: "Cableado físico de alimentación, interfaz y límites modelados.",
    },
    "help.action.feed_connection": {
        Language.ENGLISH: "Open the read-only physical feed connection detail.",
        Language.SPANISH: "Abrí el detalle físico de conexión de alimentación, solo lectura.",
    },
    "help.action.live_tuning": {
        Language.ENGLISH: "Preview one primary dimension with a coarse single-frequency solve.",
        Language.SPANISH: "Previsualizá una dimensión primaria con una corrida gruesa a una frecuencia.",
    },
    "help.action.tuner_match": {
        Language.ENGLISH: "Check whether a bounded L, Pi, or T tuner can match the simulated points.",
        Language.SPANISH: "Verificá si un sintonizador L, Pi o T con rangos puede adaptar los puntos simulados.",
    },
}
