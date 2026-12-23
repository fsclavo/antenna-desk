# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Translation table: Optimization, synthesis, and element-refinement translations."""

from __future__ import annotations

from ..language import Language

TRANSLATIONS: dict[str, dict[Language, str]] = {
    "element_optimize.loop_title": {
        Language.ENGLISH: "Optimize Loop Elements",
        Language.SPANISH: "Optimizar elementos del lazo",
    },
    "element_optimize.vertical_title": {
        Language.ENGLISH: "Optimize Vertical Elements",
        Language.SPANISH: "Optimizar elementos de la vertical",
    },
    "element_optimize.inverted_v_title": {
        Language.ENGLISH: "Optimize Inverted-V Elements",
        Language.SPANISH: "Optimizar elementos de la V invertida",
    },
    "element_optimize.ringo_title": {
        Language.ENGLISH: "Optimize Ringo Elements",
        Language.SPANISH: "Optimizar elementos del Ringo",
    },
    "element_optimize.zs6bkw_title": {
        Language.ENGLISH: "Optimize ZS6BKW",
        Language.SPANISH: "Optimizar ZS6BKW",
    },
    "element_optimize.zs6bkw_hint": {
        Language.ENGLISH: (
            "Vary the dipole wire length and matching-line length together. "
            "The line impedance, velocity factor, and installation stay fixed. "
            "Verify the chosen match with a full band sweep."
        ),
        Language.SPANISH: (
            "Variá juntas la longitud del hilo y la de la línea de adaptación. "
            "La impedancia de línea, el factor de velocidad y la instalación "
            "quedan fijos. Verificá la adaptación elegida con un barrido "
            "completo de banda."
        ),
    },
    "element_optimize.yagi_title": {
        Language.ENGLISH: "Optimize Yagi Elements",
        Language.SPANISH: "Optimizar elementos del Yagi",
    },
    "element_optimize.fan_title": {
        Language.ENGLISH: "Optimize Fan Dipole Elements",
        Language.SPANISH: "Optimizar elementos del dipolo abanico",
    },
    "element_optimize.moxon_title": {
        Language.ENGLISH: "Optimize Moxon Dimensions",
        Language.SPANISH: "Optimizar dimensiones del Moxon",
    },
    "element_optimize.objective.target_impedance": {
        Language.ENGLISH: "Target impedance",
        Language.SPANISH: "Impedancia objetivo",
    },
    "element_optimize.objective.max_gain": {
        Language.ENGLISH: "Maximum gain",
        Language.SPANISH: "Ganancia máxima",
    },
    "element_optimize.objective.max_front_to_back": {
        Language.ENGLISH: "Maximum front-to-back",
        Language.SPANISH: "Máxima relación frente/espalda",
    },
    "element_optimize.objective.multi_objective": {
        Language.ENGLISH: "Multi-objective",
        Language.SPANISH: "Multiobjetivo",
    },
    "element_optimize.current_value": {
        Language.ENGLISH: "Current value",
        Language.SPANISH: "Valor actual",
    },
    "element_optimize.band": {
        Language.ENGLISH: "Band",
        Language.SPANISH: "Banda",
    },
    "element_optimize.band_custom": {
        Language.ENGLISH: "Custom frequency",
        Language.SPANISH: "Frecuencia personalizada",
    },
    "element_optimize.frequency_hint": {
        Language.ENGLISH: (
            "Selecting a band sets the target frequency; editing the frequency "
            "switches the selector to Custom."
        ),
        Language.SPANISH: (
            "Elegir una banda ajusta la frecuencia objetivo; editar la frecuencia "
            "cambia el selector a Personalizada."
        ),
    },
    "element_optimize.band_mismatch": {
        Language.ENGLISH: (
            "Selected elements are for {selected}, but the target frequency is in {target}."
        ),
        Language.SPANISH: (
            "Los elementos seleccionados son de {selected}, pero la frecuencia "
            "objetivo está en {target}."
        ),
    },
    "element_optimize.pareto": {
        Language.ENGLISH: "Pareto",
        Language.SPANISH: "Pareto",
    },
    "element_optimize.weight_gain": {
        Language.ENGLISH: "Gain weight",
        Language.SPANISH: "Peso de ganancia",
    },
    "element_optimize.weight_fb": {
        Language.ENGLISH: "F/B weight",
        Language.SPANISH: "Peso de F/B",
    },
    "element_optimize.weight_swr": {
        Language.ENGLISH: "SWR penalty weight",
        Language.SPANISH: "Peso de penalización de ROE",
    },
    "element_optimize.weight_efficiency": {
        Language.ENGLISH: "Efficiency weight",
        Language.SPANISH: "Peso de eficiencia",
    },
    "element_optimize.hint": {
        Language.ENGLISH: "Selected dimensions change together. Select a table row to apply a different candidate or Pareto compromise. Verify the applied design with a full simulation.",
        Language.SPANISH: "Las dimensiones seleccionadas cambian juntas. Seleccioná una fila de la tabla para aplicar otro candidato o compromiso de Pareto. Verificá el diseño aplicado con una simulación completa.",
    },
    "element_optimize.fan_hint": {
        Language.ENGLISH: (
            "All fan elements remain in the antenna. The Optimize column only "
            "selects which lengths are varied; the short element's SWR includes "
            "coupling from the other elements. To evaluate an element alone, "
            "remove the other elements in the editor."
        ),
        Language.SPANISH: (
            "Todos los elementos del fan permanecen en la antena. La columna "
            "Optimizar solo elige qué longitudes se varían; el ROE del elemento "
            "corto incluye el acoplamiento de los demás. Para evaluar un elemento "
            "solo, quitá los otros en el editor."
        ),
    },
    "element_optimize.yagi_hint": {
        Language.ENGLISH: "The element count is fixed; only the selected element lengths and boom gaps are optimized. The first element position stays fixed, gaps keep a 0.1 m minimum, and radii stay fixed. To change the number of elements, edit the Yagi before optimizing.",
        Language.SPANISH: "La cantidad de elementos queda fija; solo se optimizan las longitudes y separaciones seleccionadas. La posición del primer elemento queda fija, las separaciones mantienen un mínimo de 0,1 m y los radios no cambian. Para cambiar la cantidad de elementos, editá la Yagi antes de optimizar.",
    },
    "element_optimize.loop_hint": {
        Language.ENGLISH: "The default 2:1 feed transformer is applied, so targets are transmitter-side: 50 Ω at the transmitter is about 100 Ω at the loop. Set the transformer to 1:1 in the design panel to target the raw loop impedance. The loop shape and side count are preserved.",
        Language.SPANISH: "Se aplica el transformador 2:1 por defecto, así que los objetivos son del lado del transmisor: 50 Ω en el transmisor equivalen a unos 100 Ω en el lazo. Poné el transformador en 1:1 en el panel de diseño para apuntar a la impedancia cruda del lazo. La forma y la cantidad de lados se conservan.",
    },
    "element_optimize.selected_summary": {
        Language.ENGLISH: "Selected candidate: {objective}",
        Language.SPANISH: "Candidato seleccionado: {objective}",
    },
    "element_optimize.run": {
        Language.ENGLISH: "Run optimization",
        Language.SPANISH: "Ejecutar optimización",
    },
    "element_optimize.apply": {
        Language.ENGLISH: "Apply dimensions",
        Language.SPANISH: "Aplicar dimensiones",
    },
    "element_optimize.no_variables": {
        Language.ENGLISH: "Select at least one dimension to optimize.",
        Language.SPANISH: "Seleccioná al menos una dimensión para optimizar.",
    },
    "element_optimize.running": {
        Language.ENGLISH: "Running optimization...",
        Language.SPANISH: "Ejecutando optimización...",
    },
    "element_optimize.error": {
        Language.ENGLISH: "Optimization failed: {message}",
        Language.SPANISH: "Falló la optimización: {message}",
    },
    "element_optimize.no_best": {
        Language.ENGLISH: "No valid dimensions were found.",
        Language.SPANISH: "No se encontraron dimensiones válidas.",
    },
    "element_optimize.summary": {
        Language.ENGLISH: "Best: {dimensions} · {objective}",
        Language.SPANISH: "Mejor: {dimensions} · {objective}",
    },
    "element_optimize.close": {
        Language.ENGLISH: "Cancel the running optimization before closing.",
        Language.SPANISH: "Cancelá la optimización en curso antes de cerrar.",
    },
    "moxon_optimize.title": {
        Language.ENGLISH: "Optimize Moxon Dimensions",
        Language.SPANISH: "Optimizar dimensiones del Moxon",
    },
    "moxon_optimize.variable": {
        Language.ENGLISH: "Dimension",
        Language.SPANISH: "Dimensión",
    },
    "moxon_optimize.target_impedance_objective": {
        Language.ENGLISH: "Target impedance",
        Language.SPANISH: "Impedancia objetivo",
    },
    "moxon_optimize.max_gain_objective": {
        Language.ENGLISH: "Maximum gain",
        Language.SPANISH: "Ganancia máxima",
    },
    "moxon_optimize.max_front_to_back_objective": {
        Language.ENGLISH: "Maximum front-to-back",
        Language.SPANISH: "Máxima relación frente/espalda",
    },
    "moxon_optimize.hint": {
        Language.ENGLISH: "Selected Moxon dimensions change together. Invalid tip/spacing combinations are rejected; verify the applied design with a full simulation.",
        Language.SPANISH: "Las dimensiones seleccionadas del Moxon cambian juntas. Las combinaciones inválidas de puntas/separación se rechazan; verificá el diseño aplicado con una simulación completa.",
    },
    "moxon_optimize.run": {
        Language.ENGLISH: "Run optimization",
        Language.SPANISH: "Ejecutar optimización",
    },
    "moxon_optimize.apply": {
        Language.ENGLISH: "Apply dimensions",
        Language.SPANISH: "Aplicar dimensiones",
    },
    "moxon_optimize.no_variables": {
        Language.ENGLISH: "Select at least one dimension to optimize.",
        Language.SPANISH: "Seleccioná al menos una dimensión para optimizar.",
    },
    "moxon_optimize.running": {
        Language.ENGLISH: "Running Moxon optimization...",
        Language.SPANISH: "Ejecutando optimización del Moxon...",
    },
    "moxon_optimize.error": {
        Language.ENGLISH: "Moxon optimization failed: {message}",
        Language.SPANISH: "Falló la optimización del Moxon: {message}",
    },
    "moxon_optimize.no_best": {
        Language.ENGLISH: "No valid Moxon dimensions were found.",
        Language.SPANISH: "No se encontraron dimensiones válidas del Moxon.",
    },
    "moxon_optimize.summary": {
        Language.ENGLISH: "Best: {dimensions} · {objective}",
        Language.SPANISH: "Mejor: {dimensions} · {objective}",
    },
    "moxon_optimize.close": {
        Language.ENGLISH: "Cancel the running optimization before closing.",
        Language.SPANISH: "Cancelá la optimización en curso antes de cerrar.",
    },
    "fan_optimize.title": {
        Language.ENGLISH: "Optimize Fan Dipole Elements",
        Language.SPANISH: "Optimizar elementos del dipolo abanico",
    },
    "fan_optimize.hint": {
        Language.ENGLISH: "Only selected element lengths change. The target is evaluated at one frequency; verify the other bands after applying.",
        Language.SPANISH: "Solo cambian las longitudes seleccionadas. El objetivo se evalúa en una frecuencia; verificá las otras bandas después de aplicar.",
    },
    "fan_optimize.run": {
        Language.ENGLISH: "Run optimization",
        Language.SPANISH: "Ejecutar optimización",
    },
    "fan_optimize.apply": {
        Language.ENGLISH: "Apply element lengths",
        Language.SPANISH: "Aplicar longitudes",
    },
    "fan_optimize.no_elements": {
        Language.ENGLISH: "Select at least one element to optimize.",
        Language.SPANISH: "Seleccioná al menos un elemento para optimizar.",
    },
    "fan_optimize.running": {
        Language.ENGLISH: "Running fan-dipole optimization...",
        Language.SPANISH: "Ejecutando optimización del dipolo abanico...",
    },
    "fan_optimize.error": {
        Language.ENGLISH: "Fan-dipole optimization failed: {message}",
        Language.SPANISH: "Falló la optimización del dipolo abanico: {message}",
    },
    "fan_optimize.no_best": {
        Language.ENGLISH: "No valid element lengths were found.",
        Language.SPANISH: "No se encontraron longitudes válidas.",
    },
    "fan_optimize.summary": {
        Language.ENGLISH: "Best: {lengths} · impedance error {error} Ω",
        Language.SPANISH: "Mejor: {lengths} · error de impedancia {error} Ω",
    },
    "fan_optimize.close": {
        Language.ENGLISH: "Cancel the running optimization before closing.",
        Language.SPANISH: "Cancelá la optimización en curso antes de cerrar.",
    },
    "yagi_optimize.title": {
        Language.ENGLISH: "Optimize Yagi Elements",
        Language.SPANISH: "Optimizar elementos del Yagi",
    },
    "yagi_optimize.front_to_back": {
        Language.ENGLISH: "F/B (dB)",
        Language.SPANISH: "F/B (dB)",
    },
    "yagi_optimize.objective_value": {
        Language.ENGLISH: "Objective",
        Language.SPANISH: "Objetivo",
    },
    "yagi_optimize.target_impedance_objective": {
        Language.ENGLISH: "Target impedance",
        Language.SPANISH: "Impedancia objetivo",
    },
    "yagi_optimize.max_gain_objective": {
        Language.ENGLISH: "Maximum gain",
        Language.SPANISH: "Ganancia máxima",
    },
    "yagi_optimize.max_front_to_back_objective": {
        Language.ENGLISH: "Maximum front-to-back",
        Language.SPANISH: "Máxima relación frente/espalda",
    },
    "yagi_optimize.use": {
        Language.ENGLISH: "Optimize",
        Language.SPANISH: "Optimizar",
    },
    "yagi_optimize.current": {
        Language.ENGLISH: "Current length",
        Language.SPANISH: "Longitud actual",
    },
    "yagi_optimize.current_length": {
        Language.ENGLISH: "Current length",
        Language.SPANISH: "Longitud actual",
    },
    "yagi_optimize.current_gap": {
        Language.ENGLISH: "Current gap",
        Language.SPANISH: "Separación actual",
    },
    "yagi_optimize.opt_length": {
        Language.ENGLISH: "Opt. length",
        Language.SPANISH: "Long. opt.",
    },
    "yagi_optimize.opt_gap": {
        Language.ENGLISH: "Opt. gap",
        Language.SPANISH: "Sep. opt.",
    },
    "yagi_optimize.length_range": {
        Language.ENGLISH: "Length range",
        Language.SPANISH: "Rango longitud",
    },
    "yagi_optimize.gap_range": {
        Language.ENGLISH: "Gap range",
        Language.SPANISH: "Rango separación",
    },
    "yagi_optimize.min_gap": {
        Language.ENGLISH: "Minimum gap",
        Language.SPANISH: "Separación mínima",
    },
    "yagi_optimize.minimum": {
        Language.ENGLISH: "Minimum",
        Language.SPANISH: "Mínimo",
    },
    "yagi_optimize.maximum": {
        Language.ENGLISH: "Maximum",
        Language.SPANISH: "Máximo",
    },
    "yagi_optimize.bound": {
        Language.ENGLISH: "Bound around current length",
        Language.SPANISH: "Margen alrededor de la longitud actual",
    },
    "yagi_optimize.samples": {
        Language.ENGLISH: "Samples per variable",
        Language.SPANISH: "Muestras por variable",
    },
    "yagi_optimize.passes": {
        Language.ENGLISH: "Refinement passes",
        Language.SPANISH: "Pasadas de refinamiento",
    },
    "yagi_optimize.run": {
        Language.ENGLISH: "Run optimization",
        Language.SPANISH: "Ejecutar optimización",
    },
    "yagi_optimize.apply": {
        Language.ENGLISH: "Apply element lengths",
        Language.SPANISH: "Aplicar longitudes",
    },
    "yagi_optimize.hint": {
        Language.ENGLISH: "Selected lengths and gaps change; the first element stays fixed and element order is preserved. Radii stay fixed.",
        Language.SPANISH: "Cambian las longitudes y separaciones seleccionadas; el primer elemento queda fijo y se conserva el orden. Los radios quedan fijos.",
    },
    "yagi_optimize.no_elements": {
        Language.ENGLISH: "Select at least one element to optimize.",
        Language.SPANISH: "Seleccioná al menos un elemento para optimizar.",
    },
    "yagi_optimize.running": {
        Language.ENGLISH: "Running Yagi optimization...",
        Language.SPANISH: "Ejecutando optimización del Yagi...",
    },
    "yagi_optimize.error": {
        Language.ENGLISH: "Yagi optimization failed: {message}",
        Language.SPANISH: "Falló la optimización del Yagi: {message}",
    },
    "yagi_optimize.no_best": {
        Language.ENGLISH: "No valid element lengths were found.",
        Language.SPANISH: "No se encontraron longitudes válidas.",
    },
    "yagi_optimize.summary": {
        Language.ENGLISH: "Best: {lengths} · impedance error {error} Ω",
        Language.SPANISH: "Mejor: {lengths} · error de impedancia {error} Ω",
    },
    "yagi_optimize.close": {
        Language.ENGLISH: "Cancel the running optimization before closing.",
        Language.SPANISH: "Cancelá la optimización en curso antes de cerrar.",
    },
    "optimize.title": {
        Language.ENGLISH: "Optimize Antenna Dimension",
        Language.SPANISH: "Optimizar dimensión de antena",
    },
    "optimize.min_length": {
        Language.ENGLISH: "Minimum dimension",
        Language.SPANISH: "Dimensión mínima",
    },
    "optimize.max_length": {
        Language.ENGLISH: "Maximum dimension",
        Language.SPANISH: "Dimensión máxima",
    },
    "optimize.objective": {
        Language.ENGLISH: "Objective",
        Language.SPANISH: "Objetivo",
    },
    "optimize.reactance_objective": {
        Language.ENGLISH: "Target reactance",
        Language.SPANISH: "Reactancia objetivo",
    },
    "optimize.target_impedance_objective": {
        Language.ENGLISH: "Target impedance",
        Language.SPANISH: "Impedancia objetivo",
    },
    "optimize.min_swr_objective": {
        Language.ENGLISH: "Minimum SWR",
        Language.SPANISH: "ROE mínima",
    },
    "optimize.min_swr_edges_objective": {
        Language.ENGLISH: "Minimum SWR at band edges",
        Language.SPANISH: "ROE mínima en bordes de banda",
    },
    "optimize.min_swr_operating_objective": {
        Language.ENGLISH: "Minimum SWR at operating frequencies",
        Language.SPANISH: "ROE mínima en frecuencias de operación",
    },
    "optimize.max_bandwidth_objective": {
        Language.ENGLISH: "Maximum SWR bandwidth",
        Language.SPANISH: "Máximo ancho de banda de ROE",
    },
    "optimize.max_gain_objective": {
        Language.ENGLISH: "Maximum power gain",
        Language.SPANISH: "Ganancia máxima de potencia",
    },
    "optimize.max_cp_gain_objective": {
        Language.ENGLISH: "Maximum circular-polarization gain",
        Language.SPANISH: "Ganancia máxima de polarización circular",
    },
    "optimize.min_axial_ratio_objective": {
        Language.ENGLISH: "Minimum axial ratio at the pattern peak",
        Language.SPANISH: "Relación axial mínima en el pico del patrón",
    },
    "optimize.max_efficiency_objective": {
        Language.ENGLISH: "Maximum efficiency",
        Language.SPANISH: "Máxima eficiencia",
    },
    "optimize.balanced_objective": {
        Language.ENGLISH: "Balanced SWR + gain",
        Language.SPANISH: "ROE + ganancia equilibradas",
    },
    "optimize.target_reactance": {
        Language.ENGLISH: "Target reactance (Ω)",
        Language.SPANISH: "Reactancia objetivo (Ω)",
    },
    "optimize.target_resistance": {
        Language.ENGLISH: "Target resistance R (Ω)",
        Language.SPANISH: "Resistencia objetivo R (Ω)",
    },
    "optimize.max_evaluations": {
        Language.ENGLISH: "Maximum evaluations",
        Language.SPANISH: "Evaluaciones máximas",
    },
    "optimize.tolerance": {
        Language.ENGLISH: "Reactance tolerance (Ω)",
        Language.SPANISH: "Tolerancia de reactancia (Ω)",
    },
    "optimize.impedance_tolerance": {
        Language.ENGLISH: "Impedance tolerance (Ω)",
        Language.SPANISH: "Tolerancia de impedancia (Ω)",
    },
    "optimize.swr_tolerance": {
        Language.ENGLISH: "SWR tolerance",
        Language.SPANISH: "Tolerancia de ROE",
    },
    "optimize.swr_limit": {
        Language.ENGLISH: "SWR limit for bandwidth",
        Language.SPANISH: "Límite de ROE para ancho de banda",
    },
    "optimize.bandwidth": {
        Language.ENGLISH: "Bandwidth (MHz)",
        Language.SPANISH: "Ancho de banda (MHz)",
    },
    "optimize.gain": {
        Language.ENGLISH: "Max gain (dBi)",
        Language.SPANISH: "Ganancia máx. (dBi)",
    },
    "optimize.efficiency": {
        Language.ENGLISH: "Efficiency (%)",
        Language.SPANISH: "Eficiencia (%)",
    },
    "optimize.swr_weight": {
        Language.ENGLISH: "SWR weight",
        Language.SPANISH: "Peso de ROE",
    },
    "optimize.gain_weight": {
        Language.ENGLISH: "Gain weight",
        Language.SPANISH: "Peso de ganancia",
    },
    "optimize.efficiency_weight": {
        Language.ENGLISH: "Efficiency weight",
        Language.SPANISH: "Peso de eficiencia",
    },
    "optimize.max_swr_constraint": {
        Language.ENGLISH: "Maximum SWR constraint",
        Language.SPANISH: "Restricción de ROE máxima",
    },
    "optimize.bandwidth_result": {
        Language.ENGLISH: "Bandwidth {value} MHz",
        Language.SPANISH: "Ancho de banda {value} MHz",
    },
    "optimize.gain_result": {
        Language.ENGLISH: "Max gain {value} dBi",
        Language.SPANISH: "Ganancia máxima {value} dBi",
    },
    "optimize.efficiency_result": {
        Language.ENGLISH: "Efficiency {value} %",
        Language.SPANISH: "Eficiencia {value} %",
    },
    "optimize.score_result": {
        Language.ENGLISH: "Score {value}",
        Language.SPANISH: "Puntuación {value}",
    },
    "optimize.impedance_error_result": {
        Language.ENGLISH: "Impedance error {value} Ω",
        Language.SPANISH: "Error de impedancia {value} Ω",
    },
    "optimize.bandwidth_needs_sweep": {
        Language.ENGLISH: "Bandwidth optimization requires a frequency sweep.",
        Language.SPANISH: "La optimización por ancho de banda requiere un barrido de frecuencia.",
    },
    "optimize.gain_needs_far_field": {
        Language.ENGLISH: "Gain optimization requires the far-field pattern.",
        Language.SPANISH: "La optimización por ganancia requiere el patrón de campo lejano.",
    },
    "optimize.run": {
        Language.ENGLISH: "Run optimization",
        Language.SPANISH: "Ejecutar optimización",
    },
    "optimize.cancel_run": {
        Language.ENGLISH: "Cancel optimization",
        Language.SPANISH: "Cancelar optimización",
    },
    "optimize.apply": {
        Language.ENGLISH: "Apply best dimension",
        Language.SPANISH: "Aplicar dimensión óptima",
    },
    "optimize.running": {
        Language.ENGLISH: "Running optimization...",
        Language.SPANISH: "Ejecutando optimización...",
    },
    "optimize.progress": {
        Language.ENGLISH: ("Evaluations {completed} / ~{total} (estimated) · best score {score}"),
        Language.SPANISH: (
            "Evaluaciones {completed} / ~{total} (estimadas) · mejor puntuación {score}"
        ),
    },
    "optimize.progress_evaluations": {
        Language.ENGLISH: "Evaluations {completed} / ~{total} (estimated)",
        Language.SPANISH: "Evaluaciones {completed} / ~{total} (estimadas)",
    },
    "optimize.progress_completed": {
        Language.ENGLISH: "Completed · {count} evaluations",
        Language.SPANISH: "Completado · {count} evaluaciones",
    },
    "optimize.summary": {
        Language.ENGLISH: "Status: {status} · Best dimension: {length} · X={reactance} Ω · SWR={swr}",
        Language.SPANISH: "Estado: {status} · Mejor dimensión: {length} · X={reactance} Ω · ROE={swr}",
    },
    "optimize.no_best": {
        Language.ENGLISH: "No valid dimension was found.",
        Language.SPANISH: "No se encontró una dimensión válida.",
    },
    "optimize.evaluations": {
        Language.ENGLISH: "Evaluations",
        Language.SPANISH: "Evaluaciones",
    },
    "optimize.sensitivity": {
        Language.ENGLISH: "Sensitivity",
        Language.SPANISH: "Sensibilidad",
    },
    "optimize.mode": {
        Language.ENGLISH: "Evaluation mode",
        Language.SPANISH: "Modo de evaluación",
    },
    "optimize.mode.single": {
        Language.ENGLISH: "Single frequency",
        Language.SPANISH: "Frecuencia única",
    },
    "optimize.mode.band_aware": {
        Language.ENGLISH: "Band-edge sweep",
        Language.SPANISH: "Barrido de bordes de banda",
    },
    "optimize.mode.robust": {
        Language.ENGLISH: "Robust (dimensional tolerance)",
        Language.SPANISH: "Robusto (tolerancia dimensional)",
    },
    "optimize.scope": {
        Language.ENGLISH: "Evaluation scope",
        Language.SPANISH: "Alcance de la evaluación",
    },
    "optimize.scope.single": {
        Language.ENGLISH: "Single frequency · 1 scoring frequency",
        Language.SPANISH: "Frecuencia única · 1 frecuencia de evaluación",
    },
    "optimize.scope.current_plan_one": {
        Language.ENGLISH: ("Current band plan · 1 band · {frequencies} scoring frequencies"),
        Language.SPANISH: (
            "Plan de bandas actual · 1 banda · {frequencies} frecuencias de evaluación"
        ),
    },
    "optimize.scope.current_plan_many": {
        Language.ENGLISH: ("Current band plan · {bands} bands · {frequencies} scoring frequencies"),
        Language.SPANISH: (
            "Plan de bandas actual · {bands} bandas · {frequencies} frecuencias de evaluación"
        ),
    },
    "optimize.scope.manual": {
        Language.ENGLISH: "Manual edges · {frequencies} scoring frequencies",
        Language.SPANISH: "Bordes manuales · {frequencies} frecuencias de evaluación",
    },
    "optimize.scope.fallback": {
        Language.ENGLISH: ("Design-frequency fallback · {frequencies} scoring frequencies"),
        Language.SPANISH: (
            "Respaldo por frecuencia de diseño · {frequencies} frecuencias de evaluación"
        ),
    },
    "optimize.scope.operating": {
        Language.ENGLISH: "Operating frequencies · {frequencies} scoring frequencies",
        Language.SPANISH: "Frecuencias de operación · {frequencies} frecuencias de evaluación",
    },
    "optimize.scope.invalid": {
        Language.ENGLISH: "Manual edges · invalid frequencies",
        Language.SPANISH: "Bordes manuales · frecuencias inválidas",
    },
    "optimize.scope.band_aware": {
        Language.ENGLISH: (
            "The band-edge sweep uses the start, center, and stop of each selected "
            "band; Analyze Bands is not required."
        ),
        Language.SPANISH: (
            "El barrido de bordes usa el inicio, el centro y el fin de cada banda "
            "seleccionada; no se requiere Analizar bandas."
        ),
    },
    "optimize.scope.robust": {
        Language.ENGLISH: (
            "Robust perturbs dimensions at each frequency; the band plan is unchanged."
        ),
        Language.SPANISH: (
            "Robusto perturba las dimensiones en cada frecuencia; el plan de bandas no cambia."
        ),
    },
    "optimize.band_edges": {
        Language.ENGLISH: "Band-edge frequencies (MHz)",
        Language.SPANISH: "Frecuencias de borde de banda (MHz)",
    },
    "optimize.band_edges_hint": {
        Language.ENGLISH: "Comma-separated frequencies in MHz; at least two.",
        Language.SPANISH: "Frecuencias separadas por comas en MHz; al menos dos.",
    },
    "optimize.band_edges_invalid": {
        Language.ENGLISH: "Enter at least two positive frequencies in MHz.",
        Language.SPANISH: "Introduce al menos dos frecuencias positivas en MHz.",
    },
    "optimize.operating_frequencies": {
        Language.ENGLISH: "Operating frequencies from the current band plan: {frequencies}",
        Language.SPANISH: "Frecuencias de operación del plan de bandas actual: {frequencies}",
    },
    "optimize.robust_tolerance": {
        Language.ENGLISH: "Dimensional tolerance",
        Language.SPANISH: "Tolerancia dimensional",
    },
    "optimize.max_boom": {
        Language.ENGLISH: "Maximum boom length",
        Language.SPANISH: "Longitud máxima del boom",
    },
    "optimize.max_turning": {
        Language.ENGLISH: "Maximum turning radius",
        Language.SPANISH: "Radio de giro máximo",
    },
    "optimize.no_limit": {
        Language.ENGLISH: "no limit",
        Language.SPANISH: "sin límite",
    },
    "optimize.export_csv": {
        Language.ENGLISH: "Export CSV...",
        Language.SPANISH: "Exportar CSV...",
    },
    "optimize.pareto": {
        Language.ENGLISH: "Pareto front (non-dominated trade-offs)",
        Language.SPANISH: "Frente de Pareto (compromisos no dominados)",
    },
    "optimize.recommendations": {
        Language.ENGLISH: "Recommendations",
        Language.SPANISH: "Recomendaciones",
    },
    "optimize.recommend.warning": {
        Language.ENGLISH: "Warning",
        Language.SPANISH: "Advertencia",
    },
    "optimize.recommend.info": {
        Language.ENGLISH: "Note",
        Language.SPANISH: "Nota",
    },
    "optimize.recommend.no_feasible": {
        Language.ENGLISH: (
            "No feasible candidate was found. Widen the variable bounds, relax a "
            "constraint, or unlock more variables."
        ),
        Language.SPANISH: (
            "No se encontró ningún candidato factible. Amplía los límites de las "
            "variables, relaja una restricción o desbloquea más variables."
        ),
    },
    "optimize.recommend.cancelled": {
        Language.ENGLISH: "The run was cancelled; the best candidate so far is not a completed result.",
        Language.SPANISH: "La ejecución se canceló; el mejor candidato hasta ahora no es un resultado completo.",
    },
    "optimize.recommend.budget": {
        Language.ENGLISH: "The evaluation budget was exhausted. Try the Thorough profile for a wider search.",
        Language.SPANISH: "Se agotó el presupuesto de evaluaciones. Prueba el perfil Exhaustivo para una búsqueda más amplia.",
    },
    "optimize.recommend.locked": {
        Language.ENGLISH: "Some variables were locked, so this is a partial optimization. Unlock them to search the full design.",
        Language.SPANISH: "Algunas variables estaban bloqueadas, así que esta es una optimización parcial. Desbloquéalas para buscar el diseño completo.",
    },
    "optimize.recommend.bound": {
        Language.ENGLISH: "The best candidate is at a search bound for {variables}. Widen the range only if the resulting geometry is buildable.",
        Language.SPANISH: "El mejor candidato está en un límite de búsqueda para {variables}. Ampliá el rango solo si la geometría resultante es construible.",
    },
    "optimize.recommend.high_swr": {
        Language.ENGLISH: "The best design still has high SWR at the evaluated points. Consider a matching network or a different topology.",
        Language.SPANISH: "El mejor diseño aún tiene una ROE alta en los puntos evaluados. Considera una red de adaptación u otra topología.",
    },
    "optimize.recommend.high_swr_constraint": {
        Language.ENGLISH: "The SWR constraint was not met. Relax it or add a matching stage before applying the result.",
        Language.SPANISH: "No se cumplió la restricción de ROE. Relájala o añade una etapa de adaptación antes de aplicar el resultado.",
    },
    "optimize.recommend.band_spread": {
        Language.ENGLISH: "SWR varies strongly across the evaluated points. Check the band edges before applying the result.",
        Language.SPANISH: "La ROE varía mucho entre los puntos evaluados. Revisa los bordes de banda antes de aplicar el resultado.",
    },
    "optimize.recommend.robust": {
        Language.ENGLISH: "The score is sensitive to the dimensional tolerance. Tighten construction tolerances or re-run in band-aware mode.",
        Language.SPANISH: "La puntuación es sensible a la tolerancia dimensional. Ajusta las tolerancias de construcción o vuelve a ejecutar en modo consciente de banda.",
    },
    "optimize.recommend.seed_divergence": {
        Language.ENGLISH: (
            "The seed runs found different designs or not all of them produced a "
            "feasible result. The best-scoring design was selected; review it "
            "before applying and consider a wider budget or a different objective."
        ),
        Language.SPANISH: (
            "Las ejecuciones con distintas semillas encontraron diseños diferentes "
            "o no todas produjeron un resultado factible. Se seleccionó el diseño "
            "con mejor puntuación; revísalo antes de aplicarlo y considera un "
            "presupuesto mayor u otro objetivo."
        ),
    },
    "optimize.recommend.sensitive": {
        Language.ENGLISH: "{variables} has the largest effect on the score. Control that dimension during construction.",
        Language.SPANISH: "{variables} tiene el mayor efecto en la puntuación. Controla esa dimensión durante la construcción.",
    },
    "optimize.last_summary": {
        Language.ENGLISH: (
            "Last run: {date} · {mode} · {objective} · {status} · "
            "{count} evaluations · best SWR {swr}"
        ),
        Language.SPANISH: (
            "Última ejecución: {date} · {mode} · {objective} · {status} · "
            "{count} evaluaciones · mejor ROE {swr}"
        ),
    },
    "optimize.budget_hint_quality": {
        Language.ENGLISH: (
            "Estimated solver runs: {count} ({points} frequencies x {scenarios} "
            "scenario(s) per candidate). Quality modes are expensive; the search "
            "may extend automatically."
        ),
        Language.SPANISH: (
            "Corridas estimadas del solver: {count} ({points} frecuencias x "
            "{scenarios} escenario(s) por candidato). Los modos de calidad son "
            "costosos; la búsqueda puede extenderse automáticamente."
        ),
    },
    "optimize.score": {
        Language.ENGLISH: "Score",
        Language.SPANISH: "Puntuación",
    },
    "optimize.rank": {Language.ENGLISH: "Rank", Language.SPANISH: "Ranking"},
    "optimize.iteration": {Language.ENGLISH: "#", Language.SPANISH: "#"},
    "optimize.length": {Language.ENGLISH: "Dimension", Language.SPANISH: "Dimensión"},
    "optimize.offset": {Language.ENGLISH: "Offset", Language.SPANISH: "Desvío"},
    "optimize.message": {Language.ENGLISH: "Message", Language.SPANISH: "Mensaje"},
    "optimize.apply_hint": {
        Language.ENGLISH: "Apply the best dimension and simulate to validate the full sweep.",
        Language.SPANISH: "Aplicá la mejor dimensión y simulá para validar el barrido completo.",
    },
    "optimize.close_optimization": {
        Language.ENGLISH: "Cancel the running optimization before closing.",
        Language.SPANISH: "Cancelá la optimización en curso antes de cerrar.",
    },
    "optimize.family_title": {
        Language.ENGLISH: "Family Optimizer",
        Language.SPANISH: "Optimizador de familia",
    },
    "optimize.target_band": {
        Language.ENGLISH: "Target band",
        Language.SPANISH: "Banda objetivo",
    },
    "optimize.initial_no_clamp": {
        Language.ENGLISH: (
            "The run starts from Current and is never silently clamped; an "
            "out-of-bounds active value blocks the run."
        ),
        Language.SPANISH: (
            "La ejecución parte del valor Actual y nunca se recorta en silencio; "
            "un valor activo fuera de límites bloquea la ejecución."
        ),
    },
    "optimize.moxon_quality": {
        Language.ENGLISH: (
            "Initial Moxon gap {gap} · gap/lambda {wavelength_ratio} · gap/radius {radius_ratio}."
        ),
        Language.SPANISH: (
            "Separación inicial del Moxon {gap} · separación/lambda "
            "{wavelength_ratio} · separación/radio {radius_ratio}."
        ),
    },
    "optimize.moxon_near_limit_confirm": {
        Language.ENGLISH: (
            "The selected Moxon is close to the geometry-envelope edge ({details}). "
            "Apply it anyway?"
        ),
        Language.SPANISH: (
            "El Moxon seleccionado está cerca del borde del envolvente geométrico "
            "({details}). ¿Aplicarlo igual?"
        ),
    },
    "optimize.context.hexbeam_band": {
        Language.ENGLISH: (
            "Only the selected band's driver and reflector halves, tip gap, and "
            "height are optimized. The shared turning radius, conductor, and every "
            "other band stay fixed; the selected band is excited alone in each "
            "simulation."
        ),
        Language.SPANISH: (
            "Solo se optimizan las semilongitudes del excitado y del reflector, la "
            "separación de puntas y la altura de la banda elegida. El radio de giro "
            "compartido, el conductor y las demás bandas quedan fijos; cada "
            "simulación excita únicamente la banda elegida."
        ),
    },
    "optimize.context.yagi_gamma": {
        Language.ENGLISH: (
            "Gamma match optimization uses the experimental MoMWire solver and fixes "
            "the gamma segmentation (driven element 50/50, rod 10, connectors 3, "
            "reflector 100). There is no measured gamma reference; verify the result "
            "against the equivalent L/Pi/T matching network."
        ),
        Language.SPANISH: (
            "La optimización de la adaptación gamma usa el solver MoMWire experimental "
            "y fija la segmentación gamma (elemento alimentado 50/50, varilla 10, "
            "conectores 3, reflector 100). No hay una referencia gamma medida; verificá "
            "el resultado frente a la red equivalente L/Pi/T."
        ),
    },
    "optimize.context.dual_polarization_yagi": {
        Language.ENGLISH: (
            "The feed mode and hybrid network are fixed. The optimizer searches the "
            "base-Yagi lengths, gaps, height, and H/V spacing; custom mode also "
            "searches amplitude and phase. The CP metrics are model-relative."
        ),
        Language.SPANISH: (
            "El modo de alimentación y la red híbrida quedan fijos. El optimizador "
            "busca las longitudes, separaciones y altura del Yagi base, y el "
            "espaciado H/V; el modo personalizado también busca amplitud y fase. "
            "Las métricas CP son relativas al modelo."
        ),
    },
    "optimize.variables": {
        Language.ENGLISH: "Design variables",
        Language.SPANISH: "Variables de diseño",
    },
    "optimize.use": {
        Language.ENGLISH: "Use",
        Language.SPANISH: "Usar",
    },
    "optimize.current": {
        Language.ENGLISH: "Current",
        Language.SPANISH: "Actual",
    },
    "optimize.minimum": {
        Language.ENGLISH: "Minimum",
        Language.SPANISH: "Mínimo",
    },
    "optimize.maximum": {
        Language.ENGLISH: "Maximum",
        Language.SPANISH: "Máximo",
    },
    "optimize.budget_profile": {
        Language.ENGLISH: "Search budget",
        Language.SPANISH: "Presupuesto de búsqueda",
    },
    "optimize.budget.fast": {
        Language.ENGLISH: "Fast",
        Language.SPANISH: "Rápido",
    },
    "optimize.budget.balanced": {
        Language.ENGLISH: "Balanced (recommended)",
        Language.SPANISH: "Balanceado (recomendado)",
    },
    "optimize.budget.thorough": {
        Language.ENGLISH: "Thorough",
        Language.SPANISH: "Exhaustivo",
    },
    "optimize.seed": {
        Language.ENGLISH: "Random seed",
        Language.SPANISH: "Semilla aleatoria",
    },
    "optimize.seed_runs": {
        Language.ENGLISH: "Seed runs",
        Language.SPANISH: "Ejecuciones con semilla",
    },
    "optimize.seed_runs_hint": {
        Language.ENGLISH: (
            "Run the search with consecutive seeds and compare the designs. "
            "Thorough defaults to 3; the best-scoring run is used and divergent "
            "designs are reported."
        ),
        Language.SPANISH: (
            "Ejecuta la búsqueda con semillas consecutivas y compara los diseños. "
            "Exhaustivo usa 3 por defecto; se usa la ejecución con mejor puntuación "
            "y se informan los diseños divergentes."
        ),
    },
    "optimize.tab.configuration": {
        Language.ENGLISH: "Configuration",
        Language.SPANISH: "Configuración",
    },
    "optimize.tab.results": {
        Language.ENGLISH: "Results",
        Language.SPANISH: "Resultados",
    },
    "optimize.tab.diagnostics": {
        Language.ENGLISH: "Diagnostics",
        Language.SPANISH: "Diagnóstico",
    },
    "optimize.advanced": {
        Language.ENGLISH: "Advanced",
        Language.SPANISH: "Avanzado",
    },
    "optimize.advanced_hint": {
        Language.ENGLISH: "Seed, worker, and geometric-limit settings.",
        Language.SPANISH: "Semilla, workers y límites geométricos.",
    },
    "optimize.lower_is_better": {
        Language.ENGLISH: "Lower score is better.",
        Language.SPANISH: "Una puntuación menor es mejor.",
    },
    "optimize.pareto_filter": {
        Language.ENGLISH: "Show Pareto front only",
        Language.SPANISH: "Mostrar solo el frente de Pareto",
    },
    "optimize.pareto_marker": {
        Language.ENGLISH: "Pareto",
        Language.SPANISH: "Pareto",
    },
    "optimize.pareto_hint": {
        Language.ENGLISH: "Filters the table to candidates not dominated on the active weighted metrics.",
        Language.SPANISH: "Filtra la tabla a los candidatos no dominados en las métricas ponderadas activas.",
    },
    "optimize.pareto_needs_metrics": {
        Language.ENGLISH: "Pareto needs at least two active weighted metrics.",
        Language.SPANISH: "Pareto necesita al menos dos métricas ponderadas activas.",
    },
    "optimize.pareto_empty": {
        Language.ENGLISH: "No non-dominated candidates exist for the active metrics.",
        Language.SPANISH: "No hay candidatos no dominados para las métricas activas.",
    },
    "optimize.pareto_all": {
        Language.ENGLISH: "All candidates are non-dominated; the filter is not needed.",
        Language.SPANISH: "Todos los candidatos son no dominados; el filtro no es necesario.",
    },
    "optimize.detail_title": {
        Language.ENGLISH: "Selected candidate",
        Language.SPANISH: "Candidato seleccionado",
    },
    "optimize.detail_empty": {
        Language.ENGLISH: "Select a candidate to see its values and metrics.",
        Language.SPANISH: "Seleccioná un candidato para ver sus valores y métricas.",
    },
    "optimize.results_empty": {
        Language.ENGLISH: "Run an optimization to see results.",
        Language.SPANISH: "Ejecutá una optimización para ver resultados.",
    },
    "optimize.diagnostics_empty": {
        Language.ENGLISH: "Run an optimization to see diagnostics.",
        Language.SPANISH: "Ejecutá una optimización para ver el diagnóstico.",
    },
    "optimize.workers": {
        Language.ENGLISH: "Parallel workers",
        Language.SPANISH: "Workers paralelos",
    },
    "optimize.workers_hint": {
        Language.ENGLISH: (
            "Each worker launches a separate solver process. More workers reduce "
            "wall time on independent candidates but use more CPU and memory; "
            "use 1 for large models or limited memory."
        ),
        Language.SPANISH: (
            "Cada worker lanza un proceso del solver separado. Más workers "
            "reducen el tiempo en candidatos independientes pero usan más CPU y "
            "memoria; usá 1 para modelos grandes o memoria limitada."
        ),
    },
    "optimize.run_family": {
        Language.ENGLISH: "Run optimization",
        Language.SPANISH: "Ejecutar optimización",
    },
    "optimize.apply_best": {
        Language.ENGLISH: "Apply Best...",
        Language.SPANISH: "Aplicar mejor...",
    },
    "optimize.apply_best_swr": {
        Language.ENGLISH: "Apply Best SWR...",
        Language.SPANISH: "Aplicar mejor ROE...",
    },
    "optimize.better_swr_available": {
        Language.ENGLISH: (
            "The selected candidate has SWR {selected}:1, but another feasible "
            "candidate has {best}:1. Use Apply Best SWR if SWR is your objective."
        ),
        Language.SPANISH: (
            "El candidato seleccionado tiene ROE {selected}:1, pero otro candidato "
            "factible tiene {best}:1. Usá Aplicar mejor ROE si tu objetivo es la ROE."
        ),
    },
    "optimize.locked_partial": {
        Language.ENGLISH: "Partial optimization: some variables are locked.",
        Language.SPANISH: "Optimización parcial: algunas variables están bloqueadas.",
    },
    "optimize.endfed.matching_context": {
        Language.ENGLISH: (
            "The primary matching capacitor and transformer leakage stay at "
            "their design values; they are not optimized until a measured "
            "transformer model is available."
        ),
        Language.SPANISH: (
            "El capacitor de adaptación en el primario y la fuga del "
            "transformador quedan en sus valores de diseño; no se optimizan "
            "hasta tener un modelo medido del transformador."
        ),
    },
    "optimize.feed_transformer.transformer_context": {
        Language.ENGLISH: (
            "Targets are transmitter-side. The ideal feed transformer is applied "
            "before the SWR target; the antenna-side target is the target "
            "multiplied by the transformer ratio."
        ),
        Language.SPANISH: (
            "Los objetivos son del lado del transmisor. El transformador ideal se "
            "aplica antes del objetivo de ROE; el objetivo del lado de la antena "
            "es el objetivo multiplicado por la relación del transformador."
        ),
    },
    "optimize.matching_override": {
        Language.ENGLISH: (
            "Optimization includes the project matching network, which replaces the "
            "internal EFHW matching network. The networks are not cascaded."
        ),
        Language.SPANISH: (
            "La optimización incluye la red de adaptación del proyecto, que "
            "reemplaza la red interna del EFHW. Las redes no se conectan en cascada."
        ),
    },
    "optimize.family_summary": {
        Language.ENGLISH: "Status: {status} · Best score: {score} · SWR: {swr}",
        Language.SPANISH: "Estado: {status} · Mejor puntuación: {score} · ROE: {swr}",
    },
    "optimize.no_feasible": {
        Language.ENGLISH: "No feasible design was found within the selected bounds and constraints.",
        Language.SPANISH: "No se encontró un diseño factible dentro de los límites y restricciones elegidos.",
    },
    "optimize.seed_verification_converged": {
        Language.ENGLISH: (
            "Seed verification: {count}/{requested} runs converged (score spread "
            "{score_spread}, parameter spread {parameter_spread}%). Winning seed "
            "{seed}."
        ),
        Language.SPANISH: (
            "Verificación de semillas: {count}/{requested} ejecuciones convergieron "
            "(dispersión de puntuación {score_spread}, dispersión de parámetros "
            "{parameter_spread}%). Semilla ganadora {seed}."
        ),
    },
    "optimize.seed_verification_diverged": {
        Language.ENGLISH: (
            "Seed verification warning: {count}/{requested} runs produced a "
            "feasible result, but the designs differ (score spread {score_spread}, "
            "parameter spread {parameter_spread}%). The best-scoring result was "
            "selected. Review it before applying."
        ),
        Language.SPANISH: (
            "Advertencia de verificación de semillas: {count}/{requested} "
            "ejecuciones produjeron un resultado factible, pero los diseños "
            "difieren (dispersión de puntuación {score_spread}, dispersión de "
            "parámetros {parameter_spread}%). Se seleccionó el resultado con mejor "
            "puntuación. Revísalo antes de aplicarlo."
        ),
    },
    "optimize.budget_hint": {
        Language.ENGLISH: "Estimated solver runs: {count}, including sensitivity probes. The search may extend automatically.",
        Language.SPANISH: "Corridas estimadas del solver: {count}, incluyendo sondas de sensibilidad. La búsqueda puede extenderse automáticamente.",
    },
    "optimize.budget_hint_sweep": {
        Language.ENGLISH: (
            "Estimated solver runs: {count} ({points} frequencies per candidate). "
            "Bandwidth optimization is expensive; the search may extend automatically."
        ),
        Language.SPANISH: (
            "Corridas estimadas del solver: {count} ({points} frecuencias por candidato). "
            "La optimización por ancho de banda es costosa; la búsqueda puede extenderse automáticamente."
        ),
    },
    "optimize.budget_hint_seeds": {
        Language.ENGLISH: (
            "Estimated solver runs: {count} ({seeds} seeds), including sensitivity "
            "probes. The search may extend automatically."
        ),
        Language.SPANISH: (
            "Corridas estimadas del solver: {count} ({seeds} semillas), incluyendo "
            "sondas de sensibilidad. La búsqueda puede extenderse automáticamente."
        ),
    },
    "optimize.budget_hint_sweep_seeds": {
        Language.ENGLISH: (
            "Estimated solver runs: {count} ({seeds} seeds x {points} frequencies "
            "per candidate). Bandwidth optimization is expensive; the search may "
            "extend automatically."
        ),
        Language.SPANISH: (
            "Corridas estimadas del solver: {count} ({seeds} semillas x {points} "
            "frecuencias por candidato). La optimización por ancho de banda es "
            "costosa; la búsqueda puede extenderse automáticamente."
        ),
    },
    "optimize.budget_hint_quality_seeds": {
        Language.ENGLISH: (
            "Estimated solver runs: {count} ({seeds} seeds x {points} frequencies "
            "x {scenarios} scenario(s) per candidate). Seed verification multiplies "
            "the cost; the search may extend automatically."
        ),
        Language.SPANISH: (
            "Corridas estimadas del solver: {count} ({seeds} semillas x {points} "
            "frecuencias x {scenarios} escenario(s) por candidato). La verificación "
            "de semillas multiplica el costo; la búsqueda puede extenderse "
            "automáticamente."
        ),
    },
    "optimize.group": {
        Language.ENGLISH: "Group",
        Language.SPANISH: "Grupo",
    },
    "optimize.group.geometry": {
        Language.ENGLISH: "Geometry",
        Language.SPANISH: "Geometría",
    },
    "optimize.group.feed": {
        Language.ENGLISH: "Feed",
        Language.SPANISH: "Alimentación",
    },
    "optimize.group.loads": {
        Language.ENGLISH: "Family loads",
        Language.SPANISH: "Cargas de familia",
    },
    "optimize.group.conductor": {
        Language.ENGLISH: "Conductor",
        Language.SPANISH: "Conductor",
    },
    "optimize.constraint.positive": {
        Language.ENGLISH: "This dimension must be positive.",
        Language.SPANISH: "Esta dimensión debe ser positiva.",
    },
    "optimize.constraint.non_negative": {
        Language.ENGLISH: "This dimension must not be negative.",
        Language.SPANISH: "Esta dimensión no puede ser negativa.",
    },
    "optimize.constraint.radial_count": {
        Language.ENGLISH: "The radial system requires at least one radial.",
        Language.SPANISH: "El sistema de radiales requiere al menos un radial.",
    },
    "optimize.constraint.coil_offset": {
        Language.ENGLISH: "The loading-coil offset must lie within the radiator.",
        Language.SPANISH: "El offset de la bobina debe quedar dentro del radiador.",
    },
    "optimize.constraint.top_hat_wires": {
        Language.ENGLISH: "The top hat requires at least one wire.",
        Language.SPANISH: "El top hat requiere al menos un hilo.",
    },
    "optimize.constraint.conductor_spacing": {
        Language.ENGLISH: "The conductor spacing is too small for the wire diameter.",
        Language.SPANISH: "La separación entre conductores es demasiado pequeña para el diámetro del hilo.",
    },
    "optimize.constraint.stacked_yagi_overlap": {
        Language.ENGLISH: (
            "The level spacing does not clear the longest element; vertical-polarized "
            "levels would overlap."
        ),
        Language.SPANISH: (
            "La separación entre niveles no supera el elemento más largo; los "
            "niveles con polarización vertical se superpondrían."
        ),
    },
    "optimize.constraint.stacked_yagi_envelope": {
        Language.ENGLISH: "The level spacing exceeds the maximum top-height envelope.",
        Language.SPANISH: "La separación entre niveles supera la envolvente de altura máxima.",
    },
    "optimize.constraint.reflector_spacing": {
        Language.ENGLISH: "The reflector spacing is too small for the wire diameter.",
        Language.SPANISH: "La separación del reflector es demasiado pequeña para el diámetro del hilo.",
    },
    "optimize.constraint.boom_length": {
        Language.ENGLISH: "The boom exceeds the maximum length.",
        Language.SPANISH: "El boom supera la longitud máxima.",
    },
    "optimize.constraint.turning_radius": {
        Language.ENGLISH: "The turning radius exceeds the maximum.",
        Language.SPANISH: "El radio de giro supera el máximo.",
    },
    "optimize.constraint.match_length": {
        Language.ENGLISH: "The hairpin match is shorter than the minimum conductor spacing.",
        Language.SPANISH: "El match hairpin es más corto que la separación mínima entre conductores.",
    },
    "optimize.constraint.feed_offset": {
        Language.ENGLISH: "The feed offset must be shorter than the fed element.",
        Language.SPANISH: "El offset de alimentación debe ser menor que el elemento alimentado.",
    },
    "optimize.constraint.endfed_height": {
        Language.ENGLISH: "The height difference must not exceed the end-fed wire length.",
        Language.SPANISH: "La diferencia de altura no puede superar la longitud del hilo alimentado en el extremo.",
    },
    "optimize.constraint.endfed_coil_offset": {
        Language.ENGLISH: "The loading-coil position must be shorter than the wire.",
        Language.SPANISH: "La posición de la bobina de carga debe ser menor que el hilo.",
    },
    "optimize.constraint.endfed_bend_length": {
        Language.ENGLISH: "The bend height must be shorter than the end-fed wire.",
        Language.SPANISH: "La altura del codo debe ser menor que el hilo alimentado en el extremo.",
    },
    "optimize.constraint.endfed_bend_feed_section": {
        Language.ENGLISH: "The bend must not fall inside the fixed feed section.",
        Language.SPANISH: "El codo no puede quedar dentro del tramo de alimentación fijo.",
    },
    "optimize.constraint.endfed_bend_coil": {
        Language.ENGLISH: "The bend must not fall inside the loading-coil section.",
        Language.SPANISH: "El codo no puede quedar dentro del tramo de la bobina de carga.",
    },
    "optimize.constraint.fan_angles": {
        Language.ENGLISH: "Fan-dipole elements must use distinct included angles.",
        Language.SPANISH: "Los elementos del dipolo abanico deben usar ángulos incluidos distintos.",
    },
    "optimize.constraint.trap_frequency": {
        Language.ENGLISH: "The trap frequency must be above the low-band design frequency.",
        Language.SPANISH: "La frecuencia de la trampa debe estar por encima de la frecuencia de diseño de la banda baja.",
    },
    "optimize.constraint.moxon_gap": {
        Language.ENGLISH: "The Moxon tips must leave a gap between the elements.",
        Language.SPANISH: "Las puntas del Moxon deben dejar una brecha entre los elementos.",
    },
    "optimize.constraint.model_quality": {
        Language.ENGLISH: (
            "The candidate violates the thin-wire model-quality gate; increase "
            "segmentation or reduce the wire radius."
        ),
        Language.SPANISH: (
            "El candidato viola el gate de calidad del modelo de hilo delgado; "
            "aumentá la segmentación o reducí el radio del conductor."
        ),
    },
    "optimize.constraint.moxon_geometry": {
        Language.ENGLISH: (
            "The Moxon gap or tip proportions are outside the valid geometry envelope."
        ),
        Language.SPANISH: (
            "La separación o las proporciones de las puntas del Moxon están fuera "
            "del envolvente geométrico válido."
        ),
    },
    "optimize.constraint.vertical_clearance": {
        Language.ENGLISH: "A vertically polarized array must clear the ground.",
        Language.SPANISH: "Un conjunto con polarización vertical debe quedar por encima del suelo.",
    },
    "optimize.constraint.dual_polarization_spacing": {
        Language.ENGLISH: (
            "The H/V spacing must stay between the family's minimum and maximum "
            "longitudinal offset and clear both element radii."
        ),
        Language.SPANISH: (
            "El espaciado H/V debe quedar entre el desplazamiento longitudinal "
            "mínimo y máximo de la familia y dejar libre ambos radios de elemento."
        ),
    },
    "optimize.constraint.radial_tip_height": {
        Language.ENGLISH: "Radial tips must stay above the ground plane.",
        Language.SPANISH: "Las puntas de los radiales deben quedar sobre el plano de tierra.",
    },
    "optimize.constraint.director_length_taper": {
        Language.ENGLISH: (
            "Director lengths must preserve the starting taper; a director cannot "
            "become longer than the previous one beyond the initial shape tolerance."
        ),
        Language.SPANISH: (
            "Las longitudes de los directores deben preservar el taper inicial; un "
            "director no puede volverse más largo que el anterior más allá de la "
            "tolerancia de forma inicial."
        ),
    },
    "optimize.constraint.director_gap_taper": {
        Language.ENGLISH: (
            "Director gaps must preserve the starting spacing trend; adjacent gaps "
            "cannot reverse the initial taper."
        ),
        Language.SPANISH: (
            "Las separaciones entre directores deben preservar la tendencia inicial; "
            "gaps adyacentes no pueden invertir el taper inicial."
        ),
    },
    "optimize.constraint.gamma_rod_length": {
        Language.ENGLISH: "The gamma rod must be shorter than half the driven element.",
        Language.SPANISH: (
            "La varilla gamma debe ser más corta que la mitad del elemento alimentado."
        ),
    },
    "optimize.constraint.gamma_spacing": {
        Language.ENGLISH: (
            "The gamma spacing must exceed the driven-element and gamma-rod radii sum."
        ),
        Language.SPANISH: (
            "La separación gamma debe superar la suma de los radios del elemento "
            "alimentado y de la varilla gamma."
        ),
    },
    "optimize.constraint.gamma_capacitance": {
        Language.ENGLISH: "The gamma series capacitance must be positive.",
        Language.SPANISH: "La capacitancia serie gamma debe ser positiva.",
    },
    "optimize.constraint.gamma_collision": {
        Language.ENGLISH: ("The gamma match must not collide with the modeled mast or guy wires."),
        Language.SPANISH: (
            "La adaptación gamma no debe colisionar con el mástil ni los vientos modelados."
        ),
    },
    "optimize.unavailable.pending_family": {
        Language.ENGLISH: "This family is waiting for its descriptor in the family-optimizer migration.",
        Language.SPANISH: "Esta familia espera su descriptor en la migración al optimizador de familias.",
    },
    "optimize.unavailable.stacked_yagi_envelope": {
        Language.ENGLISH: (
            "Set a maximum top height in the stack editor to define the mechanical "
            "envelope; spacing and phase optimization needs that limit."
        ),
        Language.SPANISH: (
            "Fijá una altura máxima en el editor de la pila para definir la "
            "envolvente mecánica; la optimización de separación y fase necesita "
            "ese límite."
        ),
    },
    "optimize.unavailable.dual_polarization_yagi": {
        Language.ENGLISH: (
            "No CP-aware objective exists yet. DP2 ships without an optimizer; do not "
            "optimize the linear base Yagi and present it as a CP result."
        ),
        Language.SPANISH: (
            "Todavía no existe un objetivo con CP. DP2 no incluye optimizador; no "
            "optimices el Yagi lineal base y lo presentes como resultado CP."
        ),
    },
    "optimize.unavailable.magnetic_loop": {
        Language.ENGLISH: "The magnetic-loop capacitor and loss model are not accurate enough for an optimizer.",
        Language.SPANISH: "El modelo de capacitor y pérdidas del lazo magnético no es suficientemente preciso para un optimizador.",
    },
    "optimize.unavailable.log_periodic": {
        Language.ENGLISH: (
            "The log-periodic reference is a single published 10 m design. "
            "There is no independent tolerance for an automated tau, sigma, or "
            "element search; use the design table or a solver sweep."
        ),
        Language.SPANISH: (
            "La referencia log-periódica es un único diseño publicado para 10 m. "
            "No hay una tolerancia independiente para una búsqueda automática de "
            "tau, sigma o elementos; usá la tabla de diseño o un barrido del solver."
        ),
    },
    "optimize.unavailable.random_wire": {
        Language.ENGLISH: "A random wire is deliberately non-resonant and tuner-assisted; it has no stable optimum.",
        Language.SPANISH: "Un hilo aleatorio es deliberadamente no resonante y depende de un tuner; no tiene un óptimo estable.",
    },
    "optimize.unavailable.custom_generator": {
        Language.ENGLISH: "This generator must first become a typed family before it can be optimized.",
        Language.SPANISH: "Este generador debe convertirse primero en una familia tipada antes de poder optimizarse.",
    },
    "optimize.unavailable.custom_geometry": {
        Language.ENGLISH: "Arbitrary custom geometry has no parameterized topology to optimize.",
        Language.SPANISH: "La geometría personalizada arbitraria no tiene una topología parametrizada para optimizar.",
    },
    "optimize.unavailable.hexbeam_multiband": {
        Language.ENGLISH: (
            "Select a band in the multi-band HexBeam editor to optimize that band; "
            "full-stack optimization is not available."
        ),
        Language.SPANISH: (
            "Elegí una banda en el editor del HexBeam multibanda para optimizarla; "
            "la optimización de toda la pila no está disponible."
        ),
    },
    "optimize.unavailable.cobweb_multiband": {
        Language.ENGLISH: (
            "The Cobweb is a fixed five-band family; a single-band target cannot "
            "optimize all five elements without detuning the others. Tune the "
            "published table with the solver instead."
        ),
        Language.SPANISH: (
            "El Cobweb es una familia fija de cinco bandas; un objetivo de una sola "
            "banda no puede optimizar los cinco elementos sin desintonizar los "
            "demás. Ajustá la tabla publicada con el solver."
        ),
    },
    "optimize.unavailable.frequency_mismatch": {
        Language.ENGLISH: (
            "Cannot optimize the {family} family: element {element} is "
            "{wavelength_ratio} lambda long at the design frequency. The "
            "geometry and design frequency disagree. Load starting dimensions "
            "for the current frequency before optimizing."
        ),
        Language.SPANISH: (
            "No se puede optimizar la familia {family}: el elemento {element} "
            "mide {wavelength_ratio} lambda en la frecuencia de diseño. La "
            "geometría y la frecuencia de diseño no coinciden. Cargá las "
            "dimensiones iniciales para la frecuencia actual antes de optimizar."
        ),
    },
    "optimize.unavailable.bounds.outside": {
        Language.ENGLISH: (
            "Cannot optimize the {family} family: {variable}={value:.6g} is outside "
            "its search bounds [{minimum:.6g}, {maximum:.6g}]. Change the design or "
            "the variable range; the optimizer will not start from a clamped design."
        ),
        Language.SPANISH: (
            "No se puede optimizar la familia {family}: {variable}={value:.6g} está "
            "fuera de sus límites de búsqueda [{minimum:.6g}, {maximum:.6g}]. Cambiá "
            "el diseño o el rango de la variable; el optimizador no arrancará desde "
            "un diseño recortado."
        ),
    },
    "optimize.unavailable.bounds.non_finite": {
        Language.ENGLISH: (
            "Cannot optimize the {family} family: {variable} has a non-finite initial "
            "value ({value:.6g}); bounds are [{minimum:.6g}, {maximum:.6g}]."
        ),
        Language.SPANISH: (
            "No se puede optimizar la familia {family}: {variable} tiene un valor "
            "inicial no finito ({value:.6g}); los límites son [{minimum:.6g}, "
            "{maximum:.6g}]."
        ),
    },
    "optimize.unavailable.bounds.degenerate_span": {
        Language.ENGLISH: (
            "Cannot optimize the {family} family: the search span for {variable} is "
            "degenerate around {value:.6g} (bounds [{minimum:.6g}, {maximum:.6g}])."
        ),
        Language.SPANISH: (
            "No se puede optimizar la familia {family}: el intervalo de búsqueda de "
            "{variable} es degenerado alrededor de {value:.6g} (límites "
            "[{minimum:.6g}, {maximum:.6g}])."
        ),
    },
    "optimize.unavailable.bounds.unrepresentable": {
        Language.ENGLISH: (
            "Cannot optimize the {family} family: {variable}={value:.6g} is not a "
            "representable value for this variable; bounds are [{minimum:.6g}, "
            "{maximum:.6g}]."
        ),
        Language.SPANISH: (
            "No se puede optimizar la familia {family}: {variable}={value:.6g} no es "
            "un valor representable para esta variable; los límites son "
            "[{minimum:.6g}, {maximum:.6g}]."
        ),
    },
    "optimize.unavailable.unsupported": {
        Language.ENGLISH: "This antenna type has no registered optimizer.",
        Language.SPANISH: "Este tipo de antena no tiene un optimizador registrado.",
    },
    "element_optimize.objective.min_swr": {
        Language.ENGLISH: "Minimum SWR",
        Language.SPANISH: "ROE mínima",
    },
    "element_optimize.objective.max_efficiency": {
        Language.ENGLISH: "Maximum efficiency",
        Language.SPANISH: "Máxima eficiencia",
    },
    "optimize_status.converged": {
        Language.ENGLISH: "converged",
        Language.SPANISH: "convergió",
    },
    "optimize_status.max_evaluations": {
        Language.ENGLISH: "maximum evaluations reached",
        Language.SPANISH: "máximo de evaluaciones alcanzado",
    },
    "optimize_status.no_feasible": {
        Language.ENGLISH: "no feasible design",
        Language.SPANISH: "sin diseño factible",
    },
    "optimize_status.no_bracket": {
        Language.ENGLISH: "target not bracketed",
        Language.SPANISH: "objetivo fuera del intervalo",
    },
    "optimize_status.cancelled": {
        Language.ENGLISH: "cancelled",
        Language.SPANISH: "cancelada",
    },
    "optimize_status.error": {Language.ENGLISH: "error", Language.SPANISH: "error"},
    "synthesis.title": {
        Language.ENGLISH: "Synthesize Antenna Dimensions",
        Language.SPANISH: "Sintetizar dimensiones de antena",
    },
    "synthesis.target_frequency": {
        Language.ENGLISH: "Target frequency (MHz)",
        Language.SPANISH: "Frecuencia objetivo (MHz)",
    },
    "synthesis.target_resistance": {
        Language.ENGLISH: "Target resistance R (Ω)",
        Language.SPANISH: "Resistencia objetivo R (Ω)",
    },
    "synthesis.target_reactance": {
        Language.ENGLISH: "Target reactance X (Ω)",
        Language.SPANISH: "Reactancia objetivo X (Ω)",
    },
    "synthesis.ocfd_transformer_note": {
        Language.ENGLISH: (
            "Targets are transmitter-side. With the {ratio}:1 ideal transformer, "
            "a {target} Ω target at the transmitter is about {antenna} Ω at the antenna."
        ),
        Language.SPANISH: (
            "Los objetivos son del lado del transmisor. Con el transformador ideal "
            "{ratio}:1, un objetivo de {target} Ω en el transmisor equivale a unos "
            "{antenna} Ω en la antena."
        ),
    },
    "synthesis.impedance_error": {
        Language.ENGLISH: "|Z-Zt| (Ω)",
        Language.SPANISH: "|Z-Zt| (Ω)",
    },
    "synthesis.minimum": {
        Language.ENGLISH: "Minimum",
        Language.SPANISH: "Mínimo",
    },
    "synthesis.maximum": {
        Language.ENGLISH: "Maximum",
        Language.SPANISH: "Máximo",
    },
    "synthesis.run": {
        Language.ENGLISH: "Run synthesis",
        Language.SPANISH: "Ejecutar síntesis",
    },
    "synthesis.apply": {
        Language.ENGLISH: "Apply dimensions",
        Language.SPANISH: "Aplicar dimensiones",
    },
    "synthesis.running": {
        Language.ENGLISH: "Running synthesis...",
        Language.SPANISH: "Ejecutando síntesis...",
    },
    "synthesis.summary": {
        Language.ENGLISH: "Status: {status} · {a} · {b} · R={resistance} Ω, X={reactance} Ω · SWR={swr} · impedance error={error} Ω",
        Language.SPANISH: "Estado: {status} · {a} · {b} · R={resistance} Ω, X={reactance} Ω · ROE={swr} · error de impedancia={error} Ω",
    },
    "synthesis.no_best": {
        Language.ENGLISH: "No valid dimensions were found ({status}).",
        Language.SPANISH: "No se encontraron dimensiones válidas ({status}).",
    },
    "synthesis.apply_hint": {
        Language.ENGLISH: "This is a numerical starting point. Apply it, run a full sweep, and verify the result before construction.",
        Language.SPANISH: "Este es un punto de partida numérico. Aplicalo, ejecutá un barrido completo y verificá el resultado antes de construir.",
    },
    "synthesis.error": {
        Language.ENGLISH: "Synthesis failed: {message}",
        Language.SPANISH: "Falló la síntesis: {message}",
    },
    "synthesis.close_synthesis": {
        Language.ENGLISH: "Cancel the running synthesis before closing.",
        Language.SPANISH: "Cancelá la síntesis en curso antes de cerrar.",
    },
    "optimize.constraint.quagi_ground_clearance": {
        Language.ENGLISH: "The Quagi loops or vertical directors would extend below ground; increase the boom height.",
        Language.SPANISH: "Los lazos o directores verticales del Quagi quedarían bajo el suelo; aumentá la altura del boom.",
    },
    "optimize.unavailable.hb9cv_match": {
        Language.ENGLISH: "HB9CV gamma/Tee and capacitor matching are not modeled; only the ZL Special optimizer is available.",
        Language.SPANISH: "La adaptación gamma/T y el capacitor HB9CV no están modelados; solo está disponible el optimizador ZL Special.",
    },
    "optimize.constraint.phased_beam_velocity_factor": {
        Language.ENGLISH: "The phase-line velocity factor must not exceed 1.",
        Language.SPANISH: "El factor de velocidad de la línea de fase no debe superar 1.",
    },
    "optimize.constraint.phased_beam_phase_line": {
        Language.ENGLISH: "The ZL Special phase-line length must be at least the element spacing.",
        Language.SPANISH: "El largo de la línea de fase ZL Special debe ser al menos la separación entre elementos.",
    },
    "optimize.constraint.phased_beam_ground_clearance": {
        Language.ENGLISH: "The vertical phased-beam elements would extend below ground; increase height_m or reduce the longest element.",
        Language.SPANISH: "Los elementos verticales del haz fasificado quedarían bajo el suelo; aumentá height_m o reducí el elemento más largo.",
    },
    "optimize.context.phased_beam_matching": {
        Language.ENGLISH: "ZL Special optimizer: the reference 0.13 λ, 35 Ω RG-83 matching section is not in the solver model; feed-point SWR is direct 50 Ω SWR unless you add a project matching network.",
        Language.SPANISH: "Optimizador ZL Special: la sección de adaptación de referencia de 0,13 λ y 35 Ω RG-83 no está en el solver; la ROE del punto de alimentación es directa a 50 Ω salvo que agregues una red de adaptación al proyecto.",
    },
    "optimize.max_rdf_objective": {
        Language.ENGLISH: "Maximize receiving directivity (RDF)",
        Language.SPANISH: "Maximizar directividad de recepci\u00f3n (RDF)",
    },
    "optimize.max_null_depth_objective": {
        Language.ENGLISH: "Maximize rear null depth",
        Language.SPANISH: "Maximizar profundidad del nulo trasero",
    },
    "optimize.context.terminated_loop": {
        Language.ENGLISH: "Terminated-loop optimizer: the transformer and series termination are ideal; the loop wire length is constrained to the documented 0.31 \u03bb size limit and termination power/choke hardware are not modeled.",
        Language.SPANISH: "Optimizador de lazo terminado: el transformador y la terminaci\u00f3n serie son ideales; el largo del hilo se limita al criterio documentado de 0,31 \u03bb y la potencia de terminaci\u00f3n y los chokes no est\u00e1n modelados.",
    },
    "optimize.constraint.terminated_loop_height": {
        Language.ENGLISH: "The terminated loop top height must exceed its bottom height.",
        Language.SPANISH: "La altura superior del lazo terminado debe superar la altura inferior.",
    },
    "optimize.constraint.terminated_loop_side_height": {
        Language.ENGLISH: "The K9AY side support height must lie between the base and top heights.",
        Language.SPANISH: "La altura de los soportes laterales K9AY debe quedar entre las alturas de base y superior.",
    },
    "optimize.constraint.terminated_loop_size": {
        Language.ENGLISH: "The loop wire length exceeds the documented 0.31 lambda receiving-loop size limit.",
        Language.SPANISH: "El largo del hilo del lazo supera el l\u00edmite documentado de 0,31 lambda para lazos receptores.",
    },
    "optimize.rdf": {
        Language.ENGLISH: "RDF",
        Language.SPANISH: "RDF",
    },
    "optimize.null_depth": {
        Language.ENGLISH: "Rear null depth",
        Language.SPANISH: "Profundidad del nulo trasero",
    },
    "optimize.context.trapped_vertical": {
        Language.ENGLISH: "Trapped-vertical optimizer: ideal parallel LC traps have no Q/loss or thermal rating model; commercial base matching, chokes, and mast coupling are not modeled. SWR is direct 50 Ω; 4B-W3DZZ 15/10 m is poorly matched in the source.",
        Language.SPANISH: "Optimizador de vertical con trampas: las trampas LC paralelas ideales no tienen modelo de Q/pérdida ni potencia térmica; no se modelan adaptación comercial de base, chokes ni acoplamiento con mástil. La ROE es directa a 50 Ω; el 4B-W3DZZ está mal adaptado en 15/10 m en la fuente.",
    },
    "optimize.constraint.trapped_vertical_trap_height": {
        Language.ENGLISH: "Every trap position must be below the radiator top.",
        Language.SPANISH: "Cada posición de trampa debe quedar por debajo de la parte superior del radiador.",
    },
    "optimize.constraint.trapped_vertical_trap_order": {
        Language.ENGLISH: "Trap positions must be strictly increasing along the radiator.",
        Language.SPANISH: "Las posiciones de las trampas deben ser estrictamente crecientes sobre el radiador.",
    },
    "optimize.context.eggbeater": {
        Language.ENGLISH: "Eggbeater/turnstile optimizer: ideal 90° quadrature feed and lossless phase line; proprietary balun/phasing harness, matching network, and feed-line losses are not modeled. Objectives use pattern-peak CP gain/AR and do not guarantee satellite-link performance.",
        Language.SPANISH: "Optimizador de eggbeater/turnstile: alimentación ideal en cuadratura de 90° y línea de fase sin pérdidas; no se modelan el arnés/balun propietario, la red de adaptación ni las pérdidas de la línea de alimentación. Los objetivos usan ganancia PC/AR del pico del patrón y no garantizan el enlace satelital.",
    },
    "optimize.constraint.eggbeater_reflector_height": {
        Language.ENGLISH: "Reflector radial plane must remain below the loop base/feed height.",
        Language.SPANISH: "El plano de radiales del reflector debe quedar por debajo de la altura de la base/alimentación del lazo.",
    },
    "optimize.constraint.eggbeater_phase_line": {
        Language.ENGLISH: "Phase-line electrical length must stay between 0 and 360 degrees.",
        Language.SPANISH: "El largo eléctrico de la línea de fase debe quedar entre 0 y 360 grados.",
    },
}
