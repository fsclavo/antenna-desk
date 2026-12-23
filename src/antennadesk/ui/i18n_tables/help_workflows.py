# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Translation table: English/Spanish help for workflows, feed, and analysis tools."""

from __future__ import annotations

from ..language import Language

TRANSLATIONS: dict[str, dict[Language, str]] = {
    "help.design_from_frequency.loop_shape": {
        Language.ENGLISH: "Loop shape used by the estimator: round loop, quad, or delta.",
        Language.SPANISH: "Forma de bucle usada por el estimador: bucle redondo, quad o delta.",
    },
    "help.design_from_frequency.vertical_form": {
        Language.ENGLISH: "Vertical radiator type: quarter wave, half wave, or 5/8 wave.",
        Language.SPANISH: "Tipo de radiador vertical: cuarto de onda, media onda o 5/8 de onda.",
    },
    "help.design_from_frequency.j_pole_variant": {
        Language.ENGLISH: "J-pole geometry: classic J-pole or folded Slim Jim.",
        Language.SPANISH: "Geometría J-pole: J-pole clásica o Slim Jim plegada.",
    },
    "help.design_from_frequency.fan_bands": {
        Language.ENGLISH: "Comma-separated design frequencies for each fan-dipole element.",
        Language.SPANISH: "Frecuencias de diseño separadas por comas para cada elemento del dipolo abanico.",
    },
    "help.design_from_frequency.estimate": {
        Language.ENGLISH: "Compute dimensions from the current inputs; edited dimensions change only after Apply.",
        Language.SPANISH: "Calculá dimensiones con los valores actuales; las dimensiones editadas cambian solo al aplicar.",
    },
    "help.design_from_frequency.apply": {
        Language.ENGLISH: "Apply the estimated dimensions to the current template.",
        Language.SPANISH: "Aplicá las dimensiones estimadas a la plantilla actual.",
    },
    "help.design_from_frequency.refine_after_apply": {
        Language.ENGLISH: "Open the family optimizer after applying the estimate.",
        Language.SPANISH: "Abrí el optimizador de la familia después de aplicar la estimación.",
    },
    "help.element_optimize.band": {
        Language.ENGLISH: "Band used to set the target frequency and band edges.",
        Language.SPANISH: "Banda usada para fijar la frecuencia objetivo y los bordes de banda.",
    },
    "help.element_optimize.weight_gain": {
        Language.ENGLISH: "Weight of forward gain in the optimization score; zero disables it.",
        Language.SPANISH: "Peso de la ganancia directa en la puntuación; cero la desactiva.",
    },
    "help.element_optimize.weight_fb": {
        Language.ENGLISH: "Weight of front-to-back ratio in the optimization score; zero disables it.",
        Language.SPANISH: "Peso de la relación delante/atrás en la puntuación; cero la desactiva.",
    },
    "help.element_optimize.weight_swr": {
        Language.ENGLISH: "Weight of SWR in the optimization score; zero disables it.",
        Language.SPANISH: "Peso de la ROE en la puntuación; cero la desactiva.",
    },
    "help.element_optimize.weight_efficiency": {
        Language.ENGLISH: "Weight of radiation efficiency in the optimization score; zero disables it.",
        Language.SPANISH: "Peso de la eficiencia de radiación en la puntuación; cero la desactiva.",
    },
    "help.yagi_optimize.bound": {
        Language.ENGLISH: "Maximum percent change allowed for each optimized dimension.",
        Language.SPANISH: "Cambio porcentual máximo permitido en cada dimensión optimizada.",
    },
    "help.yagi_optimize.samples": {
        Language.ENGLISH: "Samples per variable and pass; more samples improve the search but increase runtime.",
        Language.SPANISH: "Muestras por variable y pasada; más muestras mejoran la búsqueda pero aumentan el tiempo.",
    },
    "help.yagi_optimize.passes": {
        Language.ENGLISH: "Optimization passes; more passes refine the result and increase runtime.",
        Language.SPANISH: "Pasadas de optimización; más pasadas refinan el resultado y aumentan el tiempo.",
    },
    "help.convergence.table": {
        Language.ENGLISH: "Segmentation-density ladder from the self-consistency study.",
        Language.SPANISH: "Escalera de densidad de segmentación del estudio de autoconsistencia.",
    },
    "help.convergence.column.density": {
        Language.ENGLISH: "Relative segmentation density compared with the baseline.",
        Language.SPANISH: "Densidad de segmentación relativa respecto de la base.",
    },
    "help.convergence.column.segments": {
        Language.ENGLISH: "Total number of wire segments in this run.",
        Language.SPANISH: "Cantidad total de segmentos de hilo en esta corrida.",
    },
    "help.convergence.column.resistance": {
        Language.ENGLISH: "Feed-point resistance at the study frequency.",
        Language.SPANISH: "Resistencia en el punto de alimentación en la frecuencia del estudio.",
    },
    "help.convergence.column.reactance": {
        Language.ENGLISH: "Feed-point reactance at the study frequency.",
        Language.SPANISH: "Reactancia en el punto de alimentación en la frecuencia del estudio.",
    },
    "help.convergence.column.magnitude": {
        Language.ENGLISH: "Feed-point impedance magnitude at the study frequency.",
        Language.SPANISH: "Magnitud de la impedancia de alimentación en la frecuencia del estudio.",
    },
    "help.convergence.column.swr": {
        Language.ENGLISH: "SWR at the study frequency.",
        Language.SPANISH: "ROE en la frecuencia del estudio.",
    },
    "help.convergence.column.gain": {
        Language.ENGLISH: "Maximum power gain at the study frequency.",
        Language.SPANISH: "Ganancia de potencia máxima en la frecuencia del estudio.",
    },
    "help.convergence.column.takeoff": {
        Language.ENGLISH: "Takeoff angle of the maximum sampled gain.",
        Language.SPANISH: "Ángulo de salida de la ganancia máxima muestreada.",
    },
    "help.convergence.column.status": {
        Language.ENGLISH: "Run status for this density step.",
        Language.SPANISH: "Estado de la corrida para este paso de densidad.",
    },
    "help.construction.save_html": {
        Language.ENGLISH: "Save the construction sheet as a standalone HTML file.",
        Language.SPANISH: "Guardá la hoja de construcción como archivo HTML autónomo.",
    },
    "help.construction.save_pdf": {
        Language.ENGLISH: "Save the construction sheet as a native PDF.",
        Language.SPANISH: "Guardá la hoja de construcción como PDF nativo.",
    },
    "help.construction.save_package": {
        Language.ENGLISH: "Save a package with the sheet and its linked images.",
        Language.SPANISH: "Guardá un paquete con la hoja y sus imágenes vinculadas.",
    },
    "help.loads.table": {
        Language.ENGLISH: "Loads attached to the selected wires. Select a row to remove it.",
        Language.SPANISH: "Cargas asociadas a los hilos seleccionados. Seleccioná una fila para quitarla.",
    },
    "help.transmission_lines.table": {
        Language.ENGLISH: "Transmission lines between wire points. Select a row to remove it.",
        Language.SPANISH: "Líneas de transmisión entre puntos de hilos. Seleccioná una fila para quitarla.",
    },
    "help.balun_loss.enabled": {
        Language.ENGLISH: "Include the balun insertion-loss model in the feed-chain cascade.",
        Language.SPANISH: "Incluí el modelo de pérdida de inserción del balun en la cadena de alimentación.",
    },
    "help.feed_line.enabled": {
        Language.ENGLISH: "Include a feed line in the transmitter-side cascade.",
        Language.SPANISH: "Incluí una línea de alimentación en la cadena del lado del transmisor.",
    },
    "help.matching_network.enabled": {
        Language.ENGLISH: "Include the project matching network in the feed chain.",
        Language.SPANISH: "Incluí la red de adaptación del proyecto en la cadena de alimentación.",
    },
    "help.vna.mapping_frequency": {
        Language.ENGLISH: "Column that contains the measurement frequency.",
        Language.SPANISH: "Columna que contiene la frecuencia de medición.",
    },
    "help.vna.mapping_mode": {
        Language.ENGLISH: "How the two value columns encode the impedance or S11.",
        Language.SPANISH: "Cómo codifican las dos columnas de valores la impedancia o S11.",
    },
    "help.vna.mapping_first": {
        Language.ENGLISH: "First value column: R, S11 real, or magnitude.",
        Language.SPANISH: "Primera columna: R, S11 real o magnitud.",
    },
    "help.vna.mapping_second": {
        Language.ENGLISH: "Second value column: X, S11 imaginary, or phase.",
        Language.SPANISH: "Segunda columna: X, S11 imaginaria o fase.",
    },
    "help.vna.mapping_reference": {
        Language.ENGLISH: (
            "Reference impedance used to convert S11 to impedance; R/X mode does not use it."
        ),
        Language.SPANISH: (
            "Impedancia de referencia usada para convertir S11 a impedancia; el modo R/X no la usa."
        ),
    },
    "help.sweep.mode": {
        Language.ENGLISH: (
            "Auto follows the template or band plan; Custom uses the start, stop, "
            "and point values below."
        ),
        Language.SPANISH: (
            "Automático sigue la plantilla o el plan de bandas; Personalizado usa "
            "los valores de inicio, fin y puntos de abajo."
        ),
    },
    "help.feed_line.catalog": {
        Language.ENGLISH: (
            "Fill the feed line from a source-backed coax datasheet point. Selecting a "
            "cable also enables the feed line; the length stays editable."
        ),
        Language.SPANISH: (
            "Completá la línea de alimentación desde un punto de hoja de datos de coaxil "
            "con fuente. Seleccionar un cable también habilita la línea; la longitud sigue "
            "editable."
        ),
    },
    "help.feed_line.catalog_hint": {
        Language.ENGLISH: (
            "Shows the selected cable's reference frequency and constant matched loss."
        ),
        Language.SPANISH: (
            "Muestra la frecuencia de referencia y la pérdida adaptada constante del cable "
            "seleccionado."
        ),
    },
    "help.feed_line.characteristic_impedance": {
        Language.ENGLISH: (
            "Characteristic impedance of the feed line; it sets the transformation and "
            "the SWR at the transmitter end."
        ),
        Language.SPANISH: (
            "Impedancia característica de la línea; define la transformación y la ROE "
            "en el extremo del transmisor."
        ),
    },
    "help.feed_line.length": {
        Language.ENGLISH: "Physical feed-line length.",
        Language.SPANISH: "Longitud física de la línea de alimentación.",
    },
    "help.feed_line.velocity_factor": {
        Language.ENGLISH: (
            "Velocity factor of the feed line; it sets the electrical length for a "
            "given physical length."
        ),
        Language.SPANISH: (
            "Factor de velocidad de la línea; define la longitud eléctrica para una "
            "longitud física dada."
        ),
    },
    "help.feed_line.loss": {
        Language.ENGLISH: "Matched loss per 100 m at the operating frequency.",
        Language.SPANISH: "Pérdida adaptada por 100 m en la frecuencia de operación.",
    },
    "help.balun_loss.reference_frequency": {
        Language.ENGLISH: "Frequency at which the reference insertion loss is specified.",
        Language.SPANISH: "Frecuencia en la que se especifica la pérdida de inserción de referencia.",
    },
    "help.balun_loss.reference_loss": {
        Language.ENGLISH: "Matched insertion loss at the reference frequency.",
        Language.SPANISH: "Pérdida de inserción adaptada en la frecuencia de referencia.",
    },
    "help.balun_loss.exponent": {
        Language.ENGLISH: (
            "Frequency exponent used to scale the loss away from the reference frequency."
        ),
        Language.SPANISH: (
            "Exponente de frecuencia usado para escalar la pérdida fuera de la "
            "frecuencia de referencia."
        ),
    },
    "help.loads.kind": {
        Language.ENGLISH: "Load type: series or parallel; trap loads combine inductance and capacitance.",
        Language.SPANISH: "Tipo de carga: serie o paralelo; las trampas combinan inductancia y capacitancia.",
    },
    "help.loads.wire": {
        Language.ENGLISH: "Wire that carries the load.",
        Language.SPANISH: "Hilo que lleva la carga.",
    },
    "help.loads.offset": {
        Language.ENGLISH: "Distance from the wire start to the load.",
        Language.SPANISH: "Distancia desde el inicio del hilo hasta la carga.",
    },
    "help.loads.resistance": {
        Language.ENGLISH: "Load resistance.",
        Language.SPANISH: "Resistencia de la carga.",
    },
    "help.loads.inductance": {
        Language.ENGLISH: "Load inductance.",
        Language.SPANISH: "Inductancia de la carga.",
    },
    "help.loads.capacitance": {
        Language.ENGLISH: "Load capacitance.",
        Language.SPANISH: "Capacitancia de la carga.",
    },
    "help.loads.trap_frequency": {
        Language.ENGLISH: "Resonant frequency of the parallel LC trap.",
        Language.SPANISH: "Frecuencia de resonancia de la trampa LC paralelo.",
    },
    "help.transmission_lines.start_wire": {
        Language.ENGLISH: "Wire where the transmission line starts.",
        Language.SPANISH: "Hilo donde comienza la línea de transmisión.",
    },
    "help.transmission_lines.start_offset": {
        Language.ENGLISH: "Distance from the start wire's beginning to the line connection.",
        Language.SPANISH: "Distancia desde el inicio del hilo hasta la conexión de la línea.",
    },
    "help.transmission_lines.end_wire": {
        Language.ENGLISH: "Wire where the transmission line ends.",
        Language.SPANISH: "Hilo donde termina la línea de transmisión.",
    },
    "help.transmission_lines.end_offset": {
        Language.ENGLISH: "Distance from the end wire's beginning to the line connection.",
        Language.SPANISH: "Distancia desde el inicio del hilo final hasta la conexión de la línea.",
    },
    "help.transmission_lines.z0": {
        Language.ENGLISH: "Characteristic impedance of the transmission line.",
        Language.SPANISH: "Impedancia característica de la línea de transmisión.",
    },
    "help.transmission_lines.length": {
        Language.ENGLISH: "Physical transmission-line length.",
        Language.SPANISH: "Longitud física de la línea de transmisión.",
    },
    "help.transmission_lines.velocity_factor": {
        Language.ENGLISH: "Velocity factor used to convert physical length to electrical length.",
        Language.SPANISH: "Factor de velocidad usado para convertir longitud física en eléctrica.",
    },
    "help.synthesis.target_frequency": {
        Language.ENGLISH: "Frequency at which the impedance target is evaluated.",
        Language.SPANISH: "Frecuencia en la que se evalúa el objetivo de impedancia.",
    },
    "help.synthesis.target_resistance": {
        Language.ENGLISH: "Target feed-point resistance.",
        Language.SPANISH: "Resistencia objetivo en el punto de alimentación.",
    },
    "help.synthesis.target_reactance": {
        Language.ENGLISH: "Target feed-point reactance.",
        Language.SPANISH: "Reactancia objetivo en el punto de alimentación.",
    },
    "help.synthesis.minimum": {
        Language.ENGLISH: "Lower bound for the selected synthesis variable.",
        Language.SPANISH: "Límite inferior de la variable de síntesis seleccionada.",
    },
    "help.synthesis.maximum": {
        Language.ENGLISH: "Upper bound for the selected synthesis variable.",
        Language.SPANISH: "Límite superior de la variable de síntesis seleccionada.",
    },
    "help.optimize.objective": {
        Language.ENGLISH: (
            "Objective used to rank candidates. Target impedance minimizes "
            "|Z - Z0|, not SWR; choose Minimum SWR for a return-loss goal."
        ),
        Language.SPANISH: (
            "Objetivo para ordenar candidatos. Impedancia objetivo minimiza "
            "|Z - Z0|, no la ROE; elegí ROE mínima para optimizar la ROE."
        ),
    },
    "help.optimize.mode": {
        Language.ENGLISH: (
            "Single frequency solves one point. Band-edge sweep solves the start, "
            "center, and stop of each selected band. Robust adds dimensional "
            "tolerance corners at the same frequencies; it does not create bands."
        ),
        Language.SPANISH: (
            "Frecuencia única resuelve un punto. El barrido de bordes resuelve el "
            "inicio, el centro y el fin de cada banda seleccionada. Robusto agrega "
            "esquinas de tolerancia dimensional en las mismas frecuencias; no crea "
            "bandas."
        ),
    },
    "help.optimize.band_edges": {
        Language.ENGLISH: (
            "Scoring frequencies resolved from the current band plan. Editing them "
            "switches the scope to manual edges. Analyze Bands is not required."
        ),
        Language.SPANISH: (
            "Frecuencias de evaluación resueltas del plan de bandas actual. Editarlas "
            "cambia el alcance a bordes manuales. No se requiere Analizar bandas."
        ),
    },
    "help.optimize.robust_tolerance": {
        Language.ENGLISH: (
            "Perturbs each active length and radius by this percentage at every "
            "scoring frequency. It does not add or change bands."
        ),
        Language.SPANISH: (
            "Perturba cada longitud y radio activos en este porcentaje en cada "
            "frecuencia de evaluación. No agrega ni cambia bandas."
        ),
    },
    "help.optimize.scope": {
        Language.ENGLISH: (
            "Shows the scoring-plan source and size. A monoband design can still "
            "use a three-point band-edge sweep; the band plan is not a multiband "
            "declaration."
        ),
        Language.SPANISH: (
            "Muestra el origen y el tamaño del plan de evaluación. Un diseño "
            "monobanda puede usar un barrido de tres puntos; el plan de bandas no "
            "declara un modelo multibanda."
        ),
    },
    "help.optimize.min_length": {
        Language.ENGLISH: "Lower bound for the optimized dimension.",
        Language.SPANISH: "Límite inferior de la dimensión optimizada.",
    },
    "help.optimize.max_length": {
        Language.ENGLISH: "Upper bound for the optimized dimension.",
        Language.SPANISH: "Límite superior de la dimensión optimizada.",
    },
    "help.optimize.target_resistance": {
        Language.ENGLISH: "Target resistance for the impedance objective.",
        Language.SPANISH: "Resistencia objetivo para el objetivo de impedancia.",
    },
    "help.optimize.target_reactance": {
        Language.ENGLISH: "Target reactance for the reactance objective.",
        Language.SPANISH: "Reactancia objetivo para el objetivo de reactancia.",
    },
    "help.optimize.swr_limit": {
        Language.ENGLISH: "SWR limit used by the bandwidth objective.",
        Language.SPANISH: "Límite de ROE usado por el objetivo de ancho de banda.",
    },
    "help.optimize.swr_weight": {
        Language.ENGLISH: "Relative SWR weight in the balanced objective.",
        Language.SPANISH: "Peso relativo de la ROE en el objetivo balanceado.",
    },
    "help.optimize.gain_weight": {
        Language.ENGLISH: "Relative gain weight in the balanced objective.",
        Language.SPANISH: "Peso relativo de la ganancia en el objetivo balanceado.",
    },
    "help.optimize.max_evaluations": {
        Language.ENGLISH: "Maximum number of solver evaluations.",
        Language.SPANISH: "Cantidad máxima de evaluaciones del solver.",
    },
    "help.optimize.tolerance": {
        Language.ENGLISH: "Convergence tolerance for the selected objective.",
        Language.SPANISH: "Tolerancia de convergencia para el objetivo seleccionado.",
    },
    "help.matching_network.topology": {
        Language.ENGLISH: "Matching-network topology; it determines which component fields apply.",
        Language.SPANISH: "Topología de la red de adaptación; determina qué campos de componentes se usan.",
    },
    "help.matching_network.position": {
        Language.ENGLISH: (
            "Place the network at the antenna feedpoint or in the shack before "
            "the feed line. A shack tuner makes the line carry a high SWR."
        ),
        Language.SPANISH: (
            "Ubicá la red en el punto de alimentación o en la estación antes de la "
            "línea. Un sintonizador de shack hace que la línea transporte ROE alta."
        ),
    },
    "help.matching_network.q_factor": {
        Language.ENGLISH: "Component Q used to estimate matching-network loss.",
        Language.SPANISH: "Q de los componentes usado para estimar las pérdidas de la red.",
    },
    "help.matching_network.load_r": {
        Language.ENGLISH: "Load resistance presented to the matching network.",
        Language.SPANISH: "Resistencia de carga presentada a la red de adaptación.",
    },
    "help.matching_network.load_x": {
        Language.ENGLISH: "Load reactance presented to the matching network.",
        Language.SPANISH: "Reactancia de carga presentada a la red de adaptación.",
    },
    "help.matching_network.frequency": {
        Language.ENGLISH: "Frequency used to compute the component values.",
        Language.SPANISH: "Frecuencia usada para calcular los valores de los componentes.",
    },
    "help.matching_network.source_impedance": {
        Language.ENGLISH: "Real source impedance the network is designed to match.",
        Language.SPANISH: "Impedancia real de la fuente a la que se adapta la red.",
    },
    "help.matching_network.design_origin": {
        Language.ENGLISH: "Where the stored design target came from.",
        Language.SPANISH: "Origen del objetivo de diseño guardado.",
    },
    "help.matching_network.use_current_point": {
        Language.ENGLISH: (
            "Copy frequency and the raw feed impedance from the current simulation "
            "result into the design target."
        ),
        Language.SPANISH: (
            "Copia la frecuencia y la impedancia cruda de alimentación del resultado "
            "de simulación actual al objetivo de diseño."
        ),
    },
    "help.matching_network.auto_design": {
        Language.ENGLISH: (
            "Compute a lossless L, Pi, or T network for the current design target. "
            "The selected topology and design Q control the result."
        ),
        Language.SPANISH: (
            "Calcula una red L, Pi o T sin pérdidas para el objetivo de diseño "
            "actual. La topología y el Q de diseño seleccionados controlan el "
            "resultado."
        ),
    },
    "help.matching_network.design_q": {
        Language.ENGLISH: (
            "Total loaded Q for a Pi or T design. Zero selects an automatic value "
            "above the minimum; higher Q gives more selectivity and narrower "
            "bandwidth."
        ),
        Language.SPANISH: (
            "Q total de diseño para una red Pi o T. Cero selecciona un valor "
            "automático por encima del mínimo; un Q mayor da más selectividad y "
            "menor ancho de banda."
        ),
    },
    "help.matching_network.shunt_at_input": {
        Language.ENGLISH: "Place the L-network shunt element on the transmitter side.",
        Language.SPANISH: "Coloca el elemento en derivación de la red L del lado del transmisor.",
    },
    "help.matching_network.series_l": {
        Language.ENGLISH: "Series inductance in the matching network.",
        Language.SPANISH: "Inductancia serie de la red de adaptación.",
    },
    "help.matching_network.series_c": {
        Language.ENGLISH: "Series capacitance in the matching network.",
        Language.SPANISH: "Capacitancia serie de la red de adaptación.",
    },
    "help.matching_network.shunt_l": {
        Language.ENGLISH: "Shunt inductance at the selected node.",
        Language.SPANISH: "Inductancia en derivación en el nodo seleccionado.",
    },
    "help.matching_network.shunt_c": {
        Language.ENGLISH: "Shunt capacitance at the selected node.",
        Language.SPANISH: "Capacitancia en derivación en el nodo seleccionado.",
    },
    "help.matching_network.input_shunt_l": {
        Language.ENGLISH: "Shunt inductance on the input side.",
        Language.SPANISH: "Inductancia en derivación del lado de entrada.",
    },
    "help.matching_network.input_shunt_c": {
        Language.ENGLISH: "Shunt capacitance on the input side.",
        Language.SPANISH: "Capacitancia en derivación del lado de entrada.",
    },
    "help.matching_network.output_shunt_l": {
        Language.ENGLISH: "Shunt inductance on the output side.",
        Language.SPANISH: "Inductancia en derivación del lado de salida.",
    },
    "help.matching_network.output_shunt_c": {
        Language.ENGLISH: "Shunt capacitance on the output side.",
        Language.SPANISH: "Capacitancia en derivación del lado de salida.",
    },
    "help.matching_network.input_series_l": {
        Language.ENGLISH: "Series inductance on the input side.",
        Language.SPANISH: "Inductancia serie del lado de entrada.",
    },
    "help.matching_network.input_series_c": {
        Language.ENGLISH: "Series capacitance on the input side.",
        Language.SPANISH: "Capacitancia serie del lado de entrada.",
    },
    "help.matching_network.output_series_l": {
        Language.ENGLISH: "Series inductance on the output side.",
        Language.SPANISH: "Inductancia serie del lado de salida.",
    },
    "help.matching_network.output_series_c": {
        Language.ENGLISH: "Series capacitance on the output side.",
        Language.SPANISH: "Capacitancia serie del lado de salida.",
    },
    "help.optimize.results_table": {
        Language.ENGLISH: "Ranked candidates; the rank stays global when the Pareto filter is active.",
        Language.SPANISH: "Candidatos ordenados; el ranking sigue siendo global cuando el filtro Pareto está activo.",
    },
    "help.optimize.pareto_filter": {
        Language.ENGLISH: "Show only candidates not dominated on the active weighted metrics.",
        Language.SPANISH: "Mostrá solo los candidatos no dominados en las métricas ponderadas activas.",
    },
    "help.optimize.detail_panel": {
        Language.ENGLISH: "Values and full metrics for the selected candidate.",
        Language.SPANISH: "Valores y métricas completas del candidato seleccionado.",
    },
    "help.optimize.tab.configuration": {
        Language.ENGLISH: "Choose the objective, mode, budget, and variables.",
        Language.SPANISH: "Elegí el objetivo, el modo, el presupuesto y las variables.",
    },
    "help.optimize.tab.results": {
        Language.ENGLISH: "Review the ranked candidates and apply a design.",
        Language.SPANISH: "Revisá los candidatos ordenados y aplicá un diseño.",
    },
    "help.optimize.tab.diagnostics": {
        Language.ENGLISH: "Review the last-run summary, seeds, and recommendations.",
        Language.SPANISH: "Revisá el resumen, las semillas y las recomendaciones.",
    },
    "help.optimize.advanced": {
        Language.ENGLISH: "Show seed, worker, and geometric-limit settings.",
        Language.SPANISH: "Mostrá semilla, workers y límites geométricos.",
    },
    "help.materials.reference_only": {
        Language.ENGLISH: (
            "Reference data only. Verify the manufacturer datasheet for the exact part."
        ),
        Language.SPANISH: (
            "Solo datos de referencia. Verificá la hoja de datos del fabricante para la "
            "pieza exacta."
        ),
    },
    "help.materials.wire": {
        Language.ENGLISH: (
            "Conductor conductivity and permeability reference; not a wire product catalog."
        ),
        Language.SPANISH: (
            "Referencia de conductividad y permeabilidad de conductores; no es un "
            "catálogo de alambres."
        ),
    },
    "help.materials.coax": {
        Language.ENGLISH: (
            "Datasheet impedance, velocity factor, and matched loss at a stated frequency."
        ),
        Language.SPANISH: (
            "Impedancia, factor de velocidad y pérdida adaptada de hoja de datos a una "
            "frecuencia indicada."
        ),
    },
    "help.materials.ferrite": {
        Language.ENGLISH: (
            "Fair-Rite mix permeability and suppression range; not a common-mode choke model."
        ),
        Language.SPANISH: (
            "Permeabilidad y rango de supresión de mezclas Fair-Rite; no es un modelo de "
            "choke de modo común."
        ),
    },
    "help.materials.insulator": {
        Language.ENGLISH: (
            "Typical dielectric strength and weather resistance for construction insulators."
        ),
        Language.SPANISH: (
            "Rigidez dieléctrica y resistencia a la intemperie típicas de aisladores de "
            "construcción."
        ),
    },
    "help.materials.table": {
        Language.ENGLISH: "Reference rows; select a row to see its note and source.",
        Language.SPANISH: "Filas de referencia; seleccioná una fila para ver su nota y fuente.",
    },
    "help.materials.apply": {
        Language.ENGLISH: (
            "Initialize the project feed line from the selected coax datasheet point."
        ),
        Language.SPANISH: (
            "Inicializá la línea de alimentación del proyecto con el punto de hoja de "
            "datos del coaxil seleccionado."
        ),
    },
    "help.materials.apply_hint": {
        Language.ENGLISH: (
            "The current feed-line length is preserved. The simulation uses a constant "
            "matched loss and does not interpolate by frequency."
        ),
        Language.SPANISH: (
            "Se conserva la longitud actual de la línea. La simulación usa una pérdida "
            "adaptada constante y no interpola por frecuencia."
        ),
    },
    "help.materials.details": {
        Language.ENGLISH: "Selected row note, limitation, and source link.",
        Language.SPANISH: "Nota, limitación y enlace de fuente de la fila seleccionada.",
    },
    "help.guided.list": {
        Language.ENGLISH: (
            "Choose one of three experiments; unavailable experiments state why this "
            "family cannot run them."
        ),
        Language.SPANISH: (
            "Elegí uno de tres experimentos; los no disponibles explican por qué esta "
            "familia no puede ejecutarlos."
        ),
    },
    "help.guided.details": {
        Language.ENGLISH: (
            "Question, steps, variable range, what to look for, and limits before running."
        ),
        Language.SPANISH: (
            "Pregunta, pasos, rango de variables, qué observar y límites antes de ejecutar."
        ),
    },
    "help.guided.start": {
        Language.ENGLISH: (
            "Open the sweep dialog with this experiment preset; ranges and points remain editable."
        ),
        Language.SPANISH: (
            "Abrí el barrido con este experimento preconfigurado; los rangos y puntos "
            "siguen siendo editables."
        ),
    },
    "help.guided.guide": {
        Language.ENGLISH: (
            "The experiment question, what to look for, and limits while the sweep is running."
        ),
        Language.SPANISH: (
            "La pregunta del experimento, qué observar y sus límites durante el barrido."
        ),
    },
    "help.robustness.variables": {
        Language.ENGLISH: "Continuous length or radius dimensions to perturb.",
        Language.SPANISH: "Dimensiones continuas de longitud o radio a perturbar.",
    },
    "help.robustness.tolerance": {
        Language.ENGLISH: "Fractional band around each current dimension value.",
        Language.SPANISH: "Banda fraccional alrededor de cada valor actual.",
    },
    "help.robustness.corners": {
        Language.ENGLISH: "Evaluate every combination of the tolerance endpoints.",
        Language.SPANISH: "Evaluá cada combinación de los extremos de tolerancia.",
    },
    "help.robustness.samples": {
        Language.ENGLISH: "Number of uniform Monte Carlo samples inside the tolerance band.",
        Language.SPANISH: "Cantidad de muestras Monte Carlo uniformes dentro de la banda.",
    },
    "help.robustness.seed": {
        Language.ENGLISH: "Deterministic seed for the Monte Carlo sample.",
        Language.SPANISH: "Semilla determinista para la muestra Monte Carlo.",
    },
    "help.robustness.swr_limit": {
        Language.ENGLISH: "SWR threshold used for the Monte Carlo pass fraction.",
        Language.SPANISH: "Umbral de ROE usado para la fracción aprobada de Monte Carlo.",
    },
    "help.robustness.target": {
        Language.ENGLISH: "Frequency at which every scenario is evaluated.",
        Language.SPANISH: "Frecuencia en la que se evalúa cada escenario.",
    },
    "help.robustness.run": {
        Language.ENGLISH: "Run the bounded robustness analysis.",
        Language.SPANISH: "Ejecutá el análisis acotado de robustez.",
    },
    "help.robustness.cancel": {
        Language.ENGLISH: "Stop the analysis and keep completed scenarios.",
        Language.SPANISH: "Detené el análisis y conservá los escenarios completados.",
    },
    "help.robustness.plot": {
        Language.ENGLISH: "Monte Carlo SWR histogram with the SWR limit marked.",
        Language.SPANISH: "Histograma de ROE Monte Carlo con el límite de ROE marcado.",
    },
    "help.robustness.table": {
        Language.ENGLISH: "Nominal, corner, and Monte Carlo scenarios with metrics and status.",
        Language.SPANISH: "Escenarios nominal, de esquina y Monte Carlo con métricas y estado.",
    },
    "help.sweep.axes": {
        Language.ENGLISH: "Choose the variable ranges and number of points for the sweep.",
        Language.SPANISH: "Elegí los rangos de variables y la cantidad de puntos del barrido.",
    },
    "help.sweep.variable": {
        Language.ENGLISH: "Family variable to vary; the other variables keep their current values.",
        Language.SPANISH: "Variable de la familia a variar; las demás conservan sus valores actuales.",
    },
    "help.sweep.metric": {
        Language.ENGLISH: "Metric shown at the target frequency.",
        Language.SPANISH: "Métrica mostrada en la frecuencia objetivo.",
    },
    "help.sweep.target": {
        Language.ENGLISH: "Frequency at which every sweep point is evaluated.",
        Language.SPANISH: "Frecuencia en la que se evalúa cada punto del barrido.",
    },
    "help.sweep.run": {
        Language.ENGLISH: "Run the bounded solver sweep.",
        Language.SPANISH: "Ejecutá el barrido acotado del solver.",
    },
    "help.sweep.cancel": {
        Language.ENGLISH: "Stop the running sweep and keep completed points.",
        Language.SPANISH: "Detené el barrido y conservá los puntos completados.",
    },
    "help.sweep.apply_selected": {
        Language.ENGLISH: "Apply the variable values of the selected point to the design.",
        Language.SPANISH: "Aplicá al diseño los valores de la variable del punto seleccionado.",
    },
    "help.sweep.apply_best": {
        Language.ENGLISH: "Apply the point with the lowest modeled SWR.",
        Language.SPANISH: "Aplicá el punto con la ROE modelada más baja.",
    },
    "help.sweep.plot": {
        Language.ENGLISH: "1D metric overlay with a dashed line at the current design value.",
        Language.SPANISH: "Superposición de métricas 1D con una línea punteada en el valor actual.",
    },
    "help.sweep.table": {
        Language.ENGLISH: "Sweep points; in 2D the colored grid is the heatmap and supports selection.",
        Language.SPANISH: "Puntos del barrido; en 2D la grilla coloreada es el mapa de calor y permite seleccionar.",
    },
    "help.tuning.measurement": {
        Language.ENGLISH: "Measurement used for the current physical reference.",
        Language.SPANISH: "Medición usada como referencia física actual.",
    },
    "help.tuning.target": {
        Language.ENGLISH: "Frequency the tuned antenna should reach.",
        Language.SPANISH: "Frecuencia que debería alcanzar la antena ajustada.",
    },
    "help.tuning.current_dimension": {
        Language.ENGLISH: "Primary family dimension that the assistant will adjust.",
        Language.SPANISH: "Dimensión principal de la familia que ajustará el asistente.",
    },
    "help.tuning.max_adjustment": {
        Language.ENGLISH: "Hard bound on the proposed change; the estimate is clipped to this value.",
        Language.SPANISH: "Límite duro del cambio propuesto; la estimación se recorta a este valor.",
    },
    "help.tuning.analyze": {
        Language.ENGLISH: "Run the bounded solver probes and build a proposal.",
        Language.SPANISH: "Ejecutá las sondas acotadas del solver y generá una propuesta.",
    },
    "help.tuning.cancel": {
        Language.ENGLISH: "Stop the running solver probes.",
        Language.SPANISH: "Detené las sondas del solver en ejecución.",
    },
    "help.tuning.apply": {
        Language.ENGLISH: "Apply the proposed primary dimension to the design.",
        Language.SPANISH: "Aplicá la dimensión principal propuesta al diseño.",
    },
    "help.tuning.table": {
        Language.ENGLISH: "Solver probes at the current, lower, higher, and proposed dimensions.",
        Language.SPANISH: "Sondas del solver en la dimensión actual, menor, mayor y propuesta.",
    },
    "help.tuning.assumptions": {
        Language.ENGLISH: "The estimate is local and model-based; verify with a new measurement.",
        Language.SPANISH: "La estimación es local y basada en el modelo; verificá con una nueva medición.",
    },
    "help.component_calculator.coil": {
        Language.ENGLISH: "Wheeler air-core coil approximation and turns estimate.",
        Language.SPANISH: "Aproximación de Wheeler para bobina de aire y estimación de vueltas.",
    },
    "help.component_calculator.trap": {
        Language.ENGLISH: "Ideal LC trap resonance and reactance calculation.",
        Language.SPANISH: "Resonancia y reactancia ideales de una trampa LC.",
    },
    "help.component_calculator.balun": {
        Language.ENGLISH: "Ideal turns ratio and impedance ratio relation.",
        Language.SPANISH: "Relación ideal entre vueltas e impedancias.",
    },
    "help.component_calculator.conductor": {
        Language.ENGLISH: "Compare DC and approximate RF conductor resistance.",
        Language.SPANISH: "Compará resistencia CC y RF aproximada de conductores.",
    },
    "help.component_calculator.choke": {
        Language.ENGLISH: "Reference notes for common-mode chokes; no numeric model.",
        Language.SPANISH: "Notas de referencia sobre chokes de modo común; sin modelo numérico.",
    },
    "help.component_calculator.inductance": {
        Language.ENGLISH: "Target or calculated inductance in microhenries.",
        Language.SPANISH: "Inductancia objetivo o calculada en microhenrios.",
    },
    "help.component_calculator.diameter": {
        Language.ENGLISH: "Coil form or conductor diameter in the current units.",
        Language.SPANISH: "Diámetro del soporte o conductor en las unidades actuales.",
    },
    "help.component_calculator.winding_length": {
        Language.ENGLISH: "Physical length of the single-layer winding.",
        Language.SPANISH: "Longitud física del bobinado de una capa.",
    },
    "help.component_calculator.turns": {
        Language.ENGLISH: "Number of turns in the coil.",
        Language.SPANISH: "Cantidad de vueltas de la bobina.",
    },
    "help.component_calculator.frequency": {
        Language.ENGLISH: "Operating or resonant frequency.",
        Language.SPANISH: "Frecuencia de operación o resonancia.",
    },
    "help.component_calculator.capacitance": {
        Language.ENGLISH: "Capacitance in picofarads.",
        Language.SPANISH: "Capacitancia en picofaradios.",
    },
    "help.component_calculator.turns_ratio": {
        Language.ENGLISH: "Ideal transformer turns ratio.",
        Language.SPANISH: "Relación de vueltas del transformador ideal.",
    },
    "help.component_calculator.impedance_ratio": {
        Language.ENGLISH: "Ideal impedance transformation ratio.",
        Language.SPANISH: "Relación de transformación de impedancia ideal.",
    },
    "help.component_calculator.material": {
        Language.ENGLISH: "Conductor material preset.",
        Language.SPANISH: "Preset de material conductor.",
    },
    "help.component_calculator.use": {
        Language.ENGLISH: "Return the coil or trap result to the load editor.",
        Language.SPANISH: "Devolver el resultado de bobina o trampa al editor de cargas.",
    },
    "help.component_calculator.calculate": {
        Language.ENGLISH: "Calculate the conductor comparison.",
        Language.SPANISH: "Calcular la comparación de conductores.",
    },
    "help.loads.calculator": {
        Language.ENGLISH: "Open a coil or trap calculator seeded from these load fields.",
        Language.SPANISH: "Abrí una calculadora de bobina o trampa con estos campos.",
    },
    "help.preflight.table": {
        Language.ENGLISH: "Findings grouped by severity, with the affected item and the suggested fix.",
        Language.SPANISH: "Hallazgos agrupados por severidad, con el elemento afectado y la corrección sugerida.",
    },
    "help.preflight.status": {
        Language.ENGLISH: "Overall readiness. Any error blocks a ready-to-build result.",
        Language.SPANISH: "Preparación general. Cualquier error impide declarar listo para construir.",
    },
    "help.preflight.go_to": {
        Language.ENGLISH: "Close this report and open the editor that can resolve the selected finding.",
        Language.SPANISH: "Cerrá este informe y abrí el editor que puede resolver el hallazgo seleccionado.",
    },
    "help.bom_costs.currency": {
        Language.ENGLISH: "Free-form currency label shown with the BOM costs.",
        Language.SPANISH: "Etiqueta de moneda libre que se muestra con los costos del BOM.",
    },
    "help.bom_costs.table": {
        Language.ENGLISH: ("BOM rows and their quantities. Enter a unit cost in the cost column."),
        Language.SPANISH: (
            "Filas del BOM y sus cantidades. Ingresá un costo unitario en la columna de costo."
        ),
    },
    "help.bom_costs.unit_cost": {
        Language.ENGLISH: (
            "Manual cost per displayed unit (metre, piece, wire, or set). A dash means no cost."
        ),
        Language.SPANISH: (
            "Costo manual por unidad mostrada (metro, pieza, hilo o juego). "
            "Un guion significa sin costo."
        ),
    },
    "help.bom_costs.total": {
        Language.ENGLISH: "Sum of the entered line costs; it does not include blank rows.",
        Language.SPANISH: "Suma de los costos ingresados; no incluye las filas vacías.",
    },
    "help.bom_costs.hint": {
        Language.ENGLISH: (
            "Costs are manual and saved with the project; no price catalog or currency "
            "conversion. Conductor rows already cover the antenna conductor, so the "
            "hardware summary line is not costed separately."
        ),
        Language.SPANISH: (
            "Los costos son manuales y se guardan con el proyecto; no hay catálogo de "
            "precios ni conversión de moneda. Las filas de conductores cubren el "
            "conductor de antena; la línea resumen de herrajes no se costea aparte."
        ),
    },
    "help.construction_record.notes": {
        Language.ENGLISH: "Free notes about the actual build and any deviations from the design.",
        Language.SPANISH: "Notas libres sobre la construcción real y desvíos del diseño.",
    },
    "help.construction_record.dimensions": {
        Language.ENGLISH: "Compare design and measured dimensions; differences use the current units.",
        Language.SPANISH: "Compará dimensiones de diseño y medidas; las diferencias usan las unidades actuales.",
    },
    "help.construction_record.checklist": {
        Language.ENGLISH: "Mark the construction, safety, and measurement checks you completed.",
        Language.SPANISH: "Marcá las verificaciones de construcción, seguridad y medición completadas.",
    },
    "help.construction_record.add": {
        Language.ENGLISH: "Add a measured dimension row.",
        Language.SPANISH: "Agregá una fila de dimensión medida.",
    },
    "help.construction_record.remove": {
        Language.ENGLISH: "Remove the selected measured dimension row.",
        Language.SPANISH: "Quitá la fila de dimensión medida seleccionada.",
    },
    "help.feed_chain.path": {
        Language.ENGLISH: "Order of the transmitter, matching network, feed line, and antenna.",
        Language.SPANISH: "Orden del transmisor, red de adaptación, línea y antena.",
    },
    "help.feed_chain.power": {
        Language.ENGLISH: "Transmitter power used to estimate power at the antenna and radiated power.",
        Language.SPANISH: "Potencia del transmisor usada para estimar la potencia en antena y radiada.",
    },
    "help.feed_chain.hint": {
        Language.ENGLISH: "Loss components are evaluated from the current simulation result.",
        Language.SPANISH: "Los componentes de pérdida se evalúan con el resultado actual.",
    },
    "help.reference.library.search": {
        Language.ENGLISH: "Filter by design name, band, family, or source term.",
        Language.SPANISH: "Filtrá por nombre, banda, familia o término de la fuente.",
    },
    "help.reference.library.list": {
        Language.ENGLISH: "Curated designs with their band and evidence level.",
        Language.SPANISH: "Diseños curados con su banda y nivel de evidencia.",
    },
    "help.reference.library.details": {
        Language.ENGLISH: (
            "Published reference, modeled scope, source, tolerance, and limitations."
        ),
        Language.SPANISH: (
            "Referencia publicada, alcance modelado, fuente, tolerancia y limitaciones."
        ),
    },
    "help.reference.library.open": {
        Language.ENGLISH: "Create a new project from the selected source-backed design.",
        Language.SPANISH: "Creá un proyecto nuevo con el diseño de referencia elegido.",
    },
    "help.reference.library.simulate": {
        Language.ENGLISH: (
            "Run the normal solver after opening so published and simulated values can "
            "be compared in Results."
        ),
        Language.SPANISH: (
            "Ejecutá el solver normal después de abrir para comparar valores publicados "
            "y simulados en Resultados."
        ),
    },
    "help.loads.add": {
        Language.ENGLISH: "Add the configured series load or parallel trap to the selected wire.",
        Language.SPANISH: "Agregá la carga en serie o trampa paralela configurada al hilo seleccionado.",
    },
    "help.loads.add_trap": {
        Language.ENGLISH: "Add a parallel LC trap at the selected wire offset.",
        Language.SPANISH: "Agregá una trampa LC paralela en el desplazamiento seleccionado del hilo.",
    },
    "help.loads.remove": {
        Language.ENGLISH: "Remove the selected load from the antenna.",
        Language.SPANISH: "Quitá la carga seleccionada de la antena.",
    },
    "help.transmission_lines.use_distance": {
        Language.ENGLISH: (
            "Set the length from the straight-line distance between the selected wire points."
        ),
        Language.SPANISH: (
            "Ajustá la longitud a la distancia recta entre los puntos seleccionados de los hilos."
        ),
    },
    "help.transmission_lines.add": {
        Language.ENGLISH: "Add the configured transmission line to the antenna model.",
        Language.SPANISH: "Agregá la línea de transmisión configurada al modelo de antena.",
    },
    "help.transmission_lines.remove": {
        Language.ENGLISH: "Remove the selected transmission line from the antenna.",
        Language.SPANISH: "Quitá la línea de transmisión seleccionada de la antena.",
    },
    "help.component_calculator.from_turns": {
        Language.ENGLISH: "Compute inductance from winding diameter, length, and turn count.",
        Language.SPANISH: (
            "Calculá la inductancia a partir del diámetro y largo del bobinado y la cantidad de vueltas."
        ),
    },
    "help.component_calculator.for_inductance": {
        Language.ENGLISH: "Compute the turn count needed for the target inductance.",
        Language.SPANISH: "Calculá la cantidad de vueltas necesaria para la inductancia objetivo.",
    },
    "help.component_calculator.solve_c": {
        Language.ENGLISH: "Solve the trap capacitance from inductance and frequency.",
        Language.SPANISH: (
            "Resolvé la capacidad de la trampa a partir de la inductancia y la frecuencia."
        ),
    },
    "help.component_calculator.solve_l": {
        Language.ENGLISH: "Solve the trap inductance from capacitance and frequency.",
        Language.SPANISH: (
            "Resolvé la inductancia de la trampa a partir de la capacidad y la frecuencia."
        ),
    },
    "help.component_calculator.solve_f": {
        Language.ENGLISH: "Solve the trap resonant frequency from inductance and capacitance.",
        Language.SPANISH: (
            "Resolvé la frecuencia de resonancia de la trampa a partir de la inductancia y la capacidad."
        ),
    },
    "help.component_calculator.impedance_from_turns": {
        Language.ENGLISH: "Compute the impedance ratio from the turns ratio.",
        Language.SPANISH: "Calculá la relación de impedancia a partir de la relación de vueltas.",
    },
    "help.component_calculator.turns_from_impedance": {
        Language.ENGLISH: "Compute the turns ratio needed for the target impedance ratio.",
        Language.SPANISH: (
            "Calculá la relación de vueltas necesaria para la relación de impedancia objetivo."
        ),
    },
    "help.convergence.export_csv": {
        Language.ENGLISH: "Export the convergence study table as CSV.",
        Language.SPANISH: "Exportá la tabla del estudio de convergencia como CSV.",
    },
    "help.live.apply": {
        Language.ENGLISH: (
            "Apply the previewed dimension to the current design and run a simulation."
        ),
        Language.SPANISH: (
            "Aplicá la dimensión previsualizada al diseño actual y ejecutá una simulación."
        ),
    },
    "help.tuner.recompute": {
        Language.ENGLISH: (
            "Recompute the tuner matchability table with the current limits and load."
        ),
        Language.SPANISH: (
            "Recalculá la tabla de adaptabilidad del sintonizador con los límites y la carga actuales."
        ),
    },
    "help.advisor.bands": {
        Language.ENGLISH: "Select the amateur bands the antenna should cover.",
        Language.SPANISH: "Seleccioná las bandas de radioaficionado que debe cubrir la antena.",
    },
    "help.advisor.height": {
        Language.ENGLISH: "Maximum height available for the antenna, or Not specified.",
        Language.SPANISH: "Altura máxima disponible para la antena, o Sin especificar.",
    },
    "help.advisor.width": {
        Language.ENGLISH: "Maximum horizontal space available, or Not specified.",
        Language.SPANISH: "Espacio horizontal máximo disponible, o Sin especificar.",
    },
    "help.advisor.installation": {
        Language.ENGLISH: "Whether the antenna is permanent or must be easy to deploy and remove.",
        Language.SPANISH: "Si la antena es permanente o debe ser fácil de instalar y quitar.",
    },
    "help.advisor.intent": {
        Language.ENGLISH: "Main use: NVIS/local, regional, DX, or receive only.",
        Language.SPANISH: "Uso principal: NVIS/local, regional, DX o solo recepción.",
    },
    "help.advisor.complexity": {
        Language.ENGLISH: "Maximum construction and tuning effort you want.",
        Language.SPANISH: "Esfuerzo máximo de construcción y ajuste que querés asumir.",
    },
    "help.advisor.directionality": {
        Language.ENGLISH: "Prefer an omnidirectional antenna, a directional beam, or no preference.",
        Language.SPANISH: "Preferí una antena omnidireccional, un beam direccional o sin preferencia.",
    },
    "help.advisor.tuner": {
        Language.ENGLISH: "Allow designs that need an antenna tuner on some bands.",
        Language.SPANISH: "Permitir diseños que necesitan sintonizador en algunas bandas.",
    },
    "help.advisor.multiband": {
        Language.ENGLISH: "Require one antenna to cover all selected bands.",
        Language.SPANISH: "Exigir que una sola antena cubra todas las bandas seleccionadas.",
    },
    "help.advisor.find": {
        Language.ENGLISH: "Apply the constraints and show up to three catalog matches.",
        Language.SPANISH: "Aplicá las restricciones y mostrá hasta tres coincidencias del catálogo.",
    },
    "help.advisor.open": {
        Language.ENGLISH: "Open the selected antenna family in its normal editor.",
        Language.SPANISH: "Abrí la familia de antena seleccionada en su editor normal.",
    },
    "help.compare.designs": {
        Language.ENGLISH: "Select two to four designs to compare.",
        Language.SPANISH: "Seleccioná de dos a cuatro diseños para comparar.",
    },
    "help.compare.start": {
        Language.ENGLISH: "First frequency of the common comparison sweep.",
        Language.SPANISH: "Primera frecuencia del barrido común de comparación.",
    },
    "help.compare.stop": {
        Language.ENGLISH: "Last frequency of the common comparison sweep.",
        Language.SPANISH: "Última frecuencia del barrido común de comparación.",
    },
    "help.compare.points": {
        Language.ENGLISH: "Number of frequency points used for every design.",
        Language.SPANISH: "Cantidad de puntos de frecuencia usados para cada diseño.",
    },
    "help.compare.ground": {
        Language.ENGLISH: "Ground model applied to every design before recomputing.",
        Language.SPANISH: "Modelo de suelo aplicado a cada diseño antes de recalcular.",
    },
    "help.compare.reference_height": {
        Language.ENGLISH: "Common height, or Native heights to keep each design's height.",
        Language.SPANISH: "Altura común, o Alturas nativas para conservar la de cada diseño.",
    },
    "help.compare.reference_frequency": {
        Language.ENGLISH: "Frequency used for impedance, SWR, and pattern comparison.",
        Language.SPANISH: "Frecuencia usada para comparar impedancia, ROE y patrón.",
    },
    "help.compare.recompute": {
        Language.ENGLISH: "Re-run every selected design with the common basis.",
        Language.SPANISH: "Volvé a simular cada diseño con la base común.",
    },
    "help.installation.profiles": {
        Language.ENGLISH: "Saved profiles for this project; the selected one is active.",
        Language.SPANISH: "Perfiles guardados del proyecto; el seleccionado está activo.",
    },
    "help.installation.name": {
        Language.ENGLISH: "A short name for this site, such as Home, Portable, or Field day.",
        Language.SPANISH: "Un nombre corto para el sitio, como Casa, Portátil o Field day.",
    },
    "help.installation.available_height": {
        Language.ENGLISH: "Maximum height available for the antenna, or Not specified.",
        Language.SPANISH: "Altura máxima disponible para la antena, o Sin especificar.",
    },
    "help.installation.available_width": {
        Language.ENGLISH: "Maximum horizontal space available, or Not specified.",
        Language.SPANISH: "Espacio horizontal máximo disponible, o Sin especificar.",
    },
    "help.installation.orientation": {
        Language.ENGLISH: "Preferred installation orientation in degrees from north.",
        Language.SPANISH: "Orientación preferida de la instalación en grados desde el norte.",
    },
    "help.installation.support": {
        Language.ENGLISH: "Structure that supports the antenna: mast, tree, building, fence, or portable.",
        Language.SPANISH: "Estructura que soporta la antena: mástil, árbol, edificio, cerca o portátil.",
    },
    "help.installation.ground": {
        Language.ENGLISH: "Recommended site ground preset; it is not applied automatically.",
        Language.SPANISH: "Suelo de referencia recomendado para el sitio; no se aplica automáticamente.",
    },
    "help.installation.notes": {
        Language.ENGLISH: "Free notes about access, restrictions, supports, and site conditions.",
        Language.SPANISH: "Notas libres sobre acceso, restricciones, soportes y condiciones del sitio.",
    },
    "help.installation.image_reference": {
        Language.ENGLISH: "Optional local image path; the image is not embedded in the project.",
        Language.SPANISH: "Ruta local opcional de una imagen; la imagen no se incrusta en el proyecto.",
    },
    "help.installation.add": {
        Language.ENGLISH: "Add a new installation profile to this project.",
        Language.SPANISH: "Agregá un nuevo perfil de instalación al proyecto.",
    },
    "help.installation.duplicate": {
        Language.ENGLISH: "Copy the selected profile with a new name.",
        Language.SPANISH: "Copiá el perfil seleccionado con un nombre nuevo.",
    },
    "help.installation.remove": {
        Language.ENGLISH: "Remove the selected profile from this project.",
        Language.SPANISH: "Quitá el perfil seleccionado del proyecto.",
    },
    "help.feed_matching.override": {
        Language.ENGLISH: (
            "The project matching network replaces the internal EFHW matching unit; "
            "the two networks are not cascaded."
        ),
        Language.SPANISH: (
            "La red del proyecto reemplaza la unidad de adaptación interna del EFHW; "
            "las dos redes no se conectan en cascada."
        ),
    },
    "help.feed_matching.remove": {
        Language.ENGLISH: (
            "Remove the project matching network and restore the internal EFHW matching unit."
        ),
        Language.SPANISH: (
            "Quita la red de adaptación del proyecto y restaura la unidad interna del EFHW."
        ),
    },
    "help.feed_matching.current_balun": {
        Language.ENGLISH: (
            "Record that a physical current balun/choke is installed. It is a "
            "construction note; common-mode current is not modeled."
        ),
        Language.SPANISH: (
            "Registra que hay un balún/choke de corriente físico instalado. Es una "
            "nota de construcción; la corriente de modo común no está modelada."
        ),
    },
    "help.feed_matching.balance": {
        Language.ENGLISH: (
            "Shows whether this family has a balanced feed that normally needs a "
            "current balun/choke."
        ),
        Language.SPANISH: (
            "Muestra si esta familia tiene una alimentación balanceada que normalmente "
            "requiere un balún/choke de corriente."
        ),
    },
    "help.scale_frequency.target": {
        Language.ENGLISH: (
            "Target design frequency in MHz. The geometry scales by the old/new frequency ratio."
        ),
        Language.SPANISH: (
            "Frecuencia de diseño destino en MHz. La geometría se escala por la relación "
            "entre la frecuencia vieja y la nueva."
        ),
    },
    "help.scale_frequency.warning": {
        Language.ENGLISH: (
            "Approximate scaling of the current geometry; verify the result with the "
            "simulator and do not treat it as an optimized design."
        ),
        Language.SPANISH: (
            "Escalado aproximado de la geometría actual; verificá el resultado con el "
            "simulador y no lo trates como un diseño optimizado."
        ),
    },
    "help.feed_matching.connection": {
        Language.ENGLISH: "One-line summary of the physical feed connection.",
        Language.SPANISH: "Resumen de una línea de la conexión física de alimentación.",
    },
    "help.feed_connection.summary": {
        Language.ENGLISH: "Physical wiring summary; it is not a solver result.",
        Language.SPANISH: "Resumen del cableado físico; no es un resultado del solver.",
    },
    "help.feed_connection.schematic": {
        Language.ENGLISH: (
            "Physical wiring schematic: coax is shown with its center conductor "
            "and shield. Not to scale."
        ),
        Language.SPANISH: (
            "Esquema del cableado físico: el coaxil se muestra con su conductor "
            "central y su malla. No a escala."
        ),
    },
    "help.feed_connection.table": {
        Language.ENGLISH: "Ordered terminal-to-terminal connection table.",
        Language.SPANISH: "Tabla ordenada de conexiones entre terminales.",
    },
    "help.feed_connection.steps": {
        Language.ENGLISH: "Construction steps for the physical feed.",
        Language.SPANISH: "Pasos de construcción de la alimentación física.",
    },
    "help.feed_connection.limitations": {
        Language.ENGLISH: "What the model does not predict about the feed.",
        Language.SPANISH: "Lo que el modelo no predice sobre la alimentación.",
    },
    "help.journal.timeline": {
        Language.ENGLISH: (
            "Entries are listed newest first. Automatic history is not inferred; every "
            "record is manual."
        ),
        Language.SPANISH: (
            "Las entradas se ordenan de la más nueva a la más antigua. No se infiere "
            "historial automático; cada registro es manual."
        ),
    },
    "help.journal.table": {
        Language.ENGLISH: "Dated journal entries with their kind, design link, and snapshot.",
        Language.SPANISH: "Entradas fechadas con su tipo, diseño vinculado e instantánea.",
    },
    "help.journal.details": {
        Language.ENGLISH: "Notes, image references, and stored snapshot for the selected entry.",
        Language.SPANISH: "Notas, referencias de imágenes e instantánea de la entrada elegida.",
    },
    "help.journal.new": {
        Language.ENGLISH: "Create a dated note, decision, as-built record, or photo entry.",
        Language.SPANISH: "Creá una nota, decisión, registro as-built o foto con fecha.",
    },
    "help.journal.edit": {
        Language.ENGLISH: "Edit the selected entry. A stored snapshot is never recaptured.",
        Language.SPANISH: "Editá la entrada elegida. Una instantánea guardada nunca se recaptura.",
    },
    "help.journal.delete": {
        Language.ENGLISH: "Delete the selected entry after confirmation.",
        Language.SPANISH: "Eliminá la entrada elegida después de confirmar.",
    },
    "help.journal.compare": {
        Language.ENGLISH: "Compare two stored snapshots or a snapshot with the current design.",
        Language.SPANISH: "Compará dos instantáneas o una instantánea con el diseño actual.",
    },
    "help.journal.title": {
        Language.ENGLISH: "Short label shown on the timeline and in snapshot choices.",
        Language.SPANISH: "Etiqueta corta en la línea de tiempo y en las instantáneas.",
    },
    "help.journal.date": {
        Language.ENGLISH: (
            "When the event happened or was recorded. Stored in UTC, independent of the "
            "design timestamp."
        ),
        Language.SPANISH: (
            "Cuándo ocurrió o se registró el evento. Se guarda en UTC, independiente de "
            "la fecha del diseño."
        ),
    },
    "help.journal.kind": {
        Language.ENGLISH: "Entry category for scanning the timeline; it does not change behavior.",
        Language.SPANISH: "Categoría para recorrer la línea de tiempo; no cambia el comportamiento.",
    },
    "help.journal.design": {
        Language.ENGLISH: "Optional design this entry refers to. Deleting the design detaches it.",
        Language.SPANISH: "Diseño opcional al que se refiere la entrada. Si se elimina, se desvincula.",
    },
    "help.journal.body": {
        Language.ENGLISH: "Manual notes about decisions, construction, tuning, or observations.",
        Language.SPANISH: "Notas manuales sobre decisiones, construcción, ajuste u observaciones.",
    },
    "help.journal.snapshot": {
        Language.ENGLISH: (
            "Store the design summary and model counts for later comparison. Snapshots "
            "are historical and never update automatically."
        ),
        Language.SPANISH: (
            "Guarda el resumen del diseño y los conteos del modelo para comparar luego. "
            "Las instantáneas son históricas y no se actualizan solas."
        ),
    },
    "help.journal.images": {
        Language.ENGLISH: "Local file references only; images are not embedded in the project.",
        Language.SPANISH: "Solo referencias a archivos locales; las imágenes no se incrustan.",
    },
    "help.journal.image_add": {
        Language.ENGLISH: "Choose local image files to reference from this entry.",
        Language.SPANISH: "Elegí archivos de imagen locales para referenciar desde la entrada.",
    },
    "help.journal.image_remove": {
        Language.ENGLISH: "Remove the selected image reference; the file on disk is unchanged.",
        Language.SPANISH: "Quitá la referencia elegida; el archivo en disco no cambia.",
    },
    "help.journal.image_open": {
        Language.ENGLISH: "Open the selected local image in the system viewer.",
        Language.SPANISH: "Abrí la imagen local elegida en el visor del sistema.",
    },
    "help.journal.preview": {
        Language.ENGLISH: "Preview of the selected local image reference when it is available.",
        Language.SPANISH: "Vista previa de la referencia local elegida cuando está disponible.",
    },
    "help.journal.comparison.left": {
        Language.ENGLISH: "Older snapshot; it remains historical even when the design changes.",
        Language.SPANISH: "Instantánea anterior; sigue siendo histórica aunque cambie el diseño.",
    },
    "help.journal.comparison.right": {
        Language.ENGLISH: "Newer snapshot or the current design summary.",
        Language.SPANISH: "Instantánea más nueva o el resumen del diseño actual.",
    },
    "help.journal.comparison.table": {
        Language.ENGLISH: (
            "Field-by-field text comparison. It reports differences but does not judge "
            "which version is better."
        ),
        Language.SPANISH: (
            "Comparación campo por campo. Informa diferencias pero no juzga qué versión es mejor."
        ),
    },
    "help.live.pattern_preview": {
        Language.ENGLISH: "Run a coarse far-field elevation cut with the preview. It is marked as a preview and is never saved.",
        Language.SPANISH: "Ejecutá un corte de elevación de campo lejano grueso junto con la vista previa. Está marcado como preview y nunca se guarda.",
    },
    "help.live.dimension": {
        Language.ENGLISH: "Drag the primary dimension; the preview re-solves after a short delay.",
        Language.SPANISH: "Arrastrá la dimensión primaria; la vista previa recalcula tras una breve pausa.",
    },
    "help.tuner.topology": {
        Language.ENGLISH: "Tuner topology being checked: L, Pi, or T.",
        Language.SPANISH: "Topología del sintonizador a verificar: L, Pi o T.",
    },
    "help.tuner.rows": {
        Language.ENGLISH: (
            "Show one row per simulated frequency, or one row per amateur band with "
            "its worst matching point. Band rows use only simulated points inside "
            "the band and sample up to 25 of them; no impedance is interpolated."
        ),
        Language.SPANISH: (
            "Mostrá una fila por frecuencia simulada, o una fila por banda de "
            "radioaficionado con su peor punto de adaptación. Las filas de banda "
            "usan solo puntos simulados dentro de la banda y muestrean hasta 25; "
            "no se interpola ninguna impedancia."
        ),
    },
    "help.tuner.series": {
        Language.ENGLISH: "Use ideal values or snap components to E12/E24.",
        Language.SPANISH: "Usá valores ideales o ajustá los componentes a E12/E24.",
    },
    "help.tuner.q": {
        Language.ENGLISH: "Design Q for Pi/T; zero lets the domain choose a practical value.",
        Language.SPANISH: "Q de diseño para Pi/T; cero deja que el dominio elija un valor práctico.",
    },
    "help.tuner.power": {
        Language.ENGLISH: "Input power used for the port voltage and current estimates.",
        Language.SPANISH: "Potencia de entrada usada para estimar tensión y corriente en los puertos.",
    },
    "help.tuner.c_min": {
        Language.ENGLISH: "Lowest capacitance the tuner can present.",
        Language.SPANISH: "Capacidad mínima que puede presentar el sintonizador.",
    },
    "help.tuner.c_max": {
        Language.ENGLISH: "Highest capacitance the tuner can present.",
        Language.SPANISH: "Capacidad máxima que puede presentar el sintonizador.",
    },
    "help.tuner.l_min": {
        Language.ENGLISH: "Lowest inductance the tuner can present.",
        Language.SPANISH: "Inductancia mínima que puede presentar el sintonizador.",
    },
    "help.tuner.l_max": {
        Language.ENGLISH: "Highest inductance the tuner can present.",
        Language.SPANISH: "Inductancia máxima que puede presentar el sintonizador.",
    },
    "help.tuner.v_max": {
        Language.ENGLISH: (
            "Generic peak voltage limit applied to every L/Pi/T branch. Zero "
            "disables the check. Use the lower rating when your components differ."
        ),
        Language.SPANISH: (
            "Límite genérico de tensión pico aplicado a cada rama L/Pi/T. Cero "
            "desactiva el chequeo. Usá el menor rating cuando tus componentes difieren."
        ),
    },
    "help.tuner.i_max": {
        Language.ENGLISH: (
            "Generic peak current limit applied to every L/Pi/T branch. Zero "
            "disables the check. Use the lower rating when your components differ."
        ),
        Language.SPANISH: (
            "Límite genérico de corriente pico aplicado a cada rama L/Pi/T. Cero "
            "desactiva el chequeo. Usá el menor rating cuando tus componentes difieren."
        ),
    },
    "help.tuner.branch_detail": {
        Language.ENGLISH: (
            "Per-branch peak voltage and current for the selected row. Band rows "
            "show the worst simulated point and how many points were evaluated. "
            "The branch limits are operator input, not a component database; "
            "these are circuit estimates."
        ),
        Language.SPANISH: (
            "Tensión y corriente pico por rama para la fila seleccionada. Las "
            "filas de banda muestran el peor punto simulado y cuántos puntos se "
            "evaluaron. Son estimaciones de circuito, no ratings de componentes."
        ),
    },
    "help.site_ground.enabled": {
        Language.ENGLISH: "Enable the optional second-medium/cliff profile for this project.",
        Language.SPANISH: "Activá el perfil opcional de segundo medio/acantilado para este proyecto.",
    },
    "help.site_ground.permittivity": {
        Language.ENGLISH: "Relative permittivity of the medium outside the edge.",
        Language.SPANISH: "Permitividad relativa del medio fuera del borde.",
    },
    "help.site_ground.conductivity": {
        Language.ENGLISH: "Conductivity of the medium outside the edge in S/m. Salt water is about 5 S/m; fresh water is about 0.001 S/m.",
        Language.SPANISH: "Conductividad del medio fuera del borde en S/m. El agua salada ronda 5 S/m; el agua dulce, 0.001 S/m.",
    },
    "help.site_ground.edge_shape": {
        Language.ENGLISH: "Choose the NEC linear or circular cliff option. The circular edge is centered at the coordinate origin.",
        Language.SPANISH: "Elegí la opción de acantilado lineal o circular de NEC. El borde circular se centra en el origen de coordenadas.",
    },
    "help.site_ground.edge_distance": {
        Language.ENGLISH: "Distance from the origin to the edge: radius for a circle, distance along +X for a line.",
        Language.SPANISH: "Distancia del origen al borde: radio para un círculo, distancia sobre +X para una línea.",
    },
    "help.site_ground.edge_height": {
        Language.ENGLISH: "How far the second-medium surface is below the first. Use zero for a flat edge.",
        Language.SPANISH: "Cuánto está la superficie del segundo medio por debajo del primero. Usá cero para un borde plano.",
    },
    "help.site_ground.label": {
        Language.ENGLISH: "Optional short name for the site profile.",
        Language.SPANISH: "Nombre corto opcional para el perfil del sitio.",
    },
    "help.site_ground.notes": {
        Language.ENGLISH: "Optional notes about the site, source, or measurement.",
        Language.SPANISH: "Notas opcionales sobre el sitio, la fuente o la medición.",
    },
}
