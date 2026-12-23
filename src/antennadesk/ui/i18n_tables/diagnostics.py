# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Translation table: Diagnostics, evidence sources, and confidence translations."""

from __future__ import annotations

from ..language import Language

TRANSLATIONS: dict[str, dict[Language, str]] = {
    "confidence.physical": {
        Language.ENGLISH: "physical",
        Language.SPANISH: "física",
    },
    "confidence.empirical": {
        Language.ENGLISH: "empirical",
        Language.SPANISH: "empírica",
    },
    "confidence.reference_scaled": {
        Language.ENGLISH: "reference scaled",
        Language.SPANISH: "referencia escalada",
    },
    "confidence.heuristic": {
        Language.ENGLISH: "heuristic",
        Language.SPANISH: "heurística",
    },
    "source.arrl.antenna_book.dipole.end_effect": {
        Language.ENGLISH: "ARRL Antenna Book — dipole end effect",
        Language.SPANISH: "ARRL Antenna Book — efecto de extremo del dipolo",
    },
    "source.arrl.antenna_book.loop.resonant_circumference": {
        Language.ENGLISH: "ARRL Antenna Book — resonant loop circumference",
        Language.SPANISH: "ARRL Antenna Book — circunferencia resonante del lazo",
    },
    "source.arrl.antenna_book.vertical.quarter_wave": {
        Language.ENGLISH: "ARRL Antenna Book — vertical length factors",
        Language.SPANISH: "ARRL Antenna Book — factores de longitud para verticales",
    },
    "source.nbs.tn688.five_element": {
        Language.ENGLISH: "NBS TN-688 — five-element Yagi",
        Language.SPANISH: "NBS TN-688 — Yagi de cinco elementos",
    },
    "source.cebik.t2fd.wide_long": {
        Language.ENGLISH: "Cebik, W4RNL, “Modeling the T2FD”: wide-long rule",
        Language.SPANISH: "Cebik, W4RNL, “Modeling the T2FD”: regla wide-long",
    },
    "source.cebik.moxon_review.table1": {
        Language.ENGLISH: "Cebik, W4RNL — Moxon review, Table 1",
        Language.SPANISH: "Cebik, W4RNL — revisión Moxon, Tabla 1",
    },
    "source.g3txq.broadband_hexbeam.20m_reference": {
        Language.ENGLISH: "G3TXQ — broadband HexBeam 20 m reference",
        Language.SPANISH: "G3TXQ — referencia de 20 m del HexBeam de banda ancha",
    },
    "source.g3txq.cobweb.five_band_table": {
        Language.ENGLISH: "G3TXQ — Cobweb five-band wire and corner table",
        Language.SPANISH: "G3TXQ — tabla de hilo y esquina de cinco bandas del Cobweb",
    },
    "source.antennadesk.heuristic.application_preset": {
        Language.ENGLISH: "AntennaDesk application preset (heuristic)",
        Language.SPANISH: "Preset de aplicación de AntennaDesk (heurístico)",
    },
    "source.cebik.dl6wu.32_element_rsgb": {
        Language.ENGLISH: "Cebik DL6WU 32-element reference (RSGB VHF/UHF DX Book)",
        Language.SPANISH: "Referencia DL6WU de 32 elementos de Cebik (RSGB VHF/UHF DX Book)",
    },
    "confidence.title": {
        Language.ENGLISH: "Result confidence",
        Language.SPANISH: "Confianza del resultado",
    },
    "confidence.topic_label": {
        Language.ENGLISH: "What does this mean?",
        Language.SPANISH: "¿Qué significa esto?",
    },
    "confidence.no_design": {
        Language.ENGLISH: "Select a design to see its evidence and limitations.",
        Language.SPANISH: "Seleccioná un diseño para ver su evidencia y limitaciones.",
    },
    "confidence.modeled": {
        Language.ENGLISH: (
            "Modeled: canonical wires, feed, ground, loads, and the feed-line/"
            "matching post-processing chain."
        ),
        Language.SPANISH: (
            "Modelado: hilos canónicos, alimentación, suelo, cargas y la cadena de "
            "post-procesamiento de línea y adaptación."
        ),
    },
    "confidence.uncertainties": {
        Language.ENGLISH: (
            "Dominant uncertainties: ground model, installation height, feed-line "
            "routing, common-mode current, and construction tolerances."
        ),
        Language.SPANISH: (
            "Incertidumbres dominantes: modelo de suelo, altura de instalación, "
            "recorrido de la línea, corriente de modo común y tolerancias de construcción."
        ),
    },
    "confidence.disclaimer": {
        Language.ENGLISH: (
            "The model is an estimate. Verify critical dimensions and the installed "
            "match with measurements."
        ),
        Language.SPANISH: (
            "El modelo es una estimación. Verificá las dimensiones críticas y la "
            "adaptación instalada con mediciones."
        ),
    },
    "confidence.topic.impedance": {
        Language.ENGLISH: "Impedance",
        Language.SPANISH: "Impedancia",
    },
    "confidence.topic.swr": {Language.ENGLISH: "SWR", Language.SPANISH: "ROE"},
    "confidence.topic.efficiency": {
        Language.ENGLISH: "Efficiency",
        Language.SPANISH: "Eficiencia",
    },
    "confidence.topic.gain": {
        Language.ENGLISH: "Gain, directivity, and realized gain",
        Language.SPANISH: "Ganancia, directividad y ganancia realizada",
    },
    "confidence.topic.takeoff": {
        Language.ENGLISH: "Takeoff angle",
        Language.SPANISH: "Ángulo de salida",
    },
    "confidence.topic.bandwidth": {
        Language.ENGLISH: "Bandwidth",
        Language.SPANISH: "Ancho de banda",
    },
    "confidence.topic.ground": {
        Language.ENGLISH: "Ground model",
        Language.SPANISH: "Modelo de suelo",
    },
    "confidence.topic.feed_loss": {
        Language.ENGLISH: "Feed-line and matching losses",
        Language.SPANISH: "Pérdidas de línea y adaptación",
    },
    "confidence.explain.impedance": {
        Language.ENGLISH: (
            "Impedance has a resistive part R and a reactive part X. R includes "
            "radiation and loss; X comes from stored energy. A 50 Ω system wants "
            "about 50 + j0 Ω at the feedpoint, but a good match does not guarantee "
            "high efficiency."
        ),
        Language.SPANISH: (
            "La impedancia tiene una parte resistiva R y una reactiva X. R incluye "
            "radiación y pérdidas; X viene de energía almacenada. Un sistema de 50 Ω "
            "quiere unos 50 + j0 Ω en el punto de alimentación, pero una buena "
            "adaptación no garantiza alta eficiencia."
        ),
    },
    "confidence.explain.swr": {
        Language.ENGLISH: (
            "SWR describes mismatch at the reference plane, not antenna quality. A "
            "low SWR can hide high loss in a lossy antenna or feed line. Read SWR "
            "together with efficiency and realized gain."
        ),
        Language.SPANISH: (
            "La ROE (relación de ondas estacionarias) mide la desadaptación en el "
            "plano de referencia, no la calidad de la antena. Una ROE baja puede "
            "ocultar pérdidas altas. Leé la ROE junto con la eficiencia y la "
            "ganancia realizada."
        ),
    },
    "confidence.explain.efficiency": {
        Language.ENGLISH: (
            "Efficiency is radiated power divided by accepted power. Conductor, "
            "ground, load, and mismatch losses reduce it. A low-efficiency antenna "
            "can still show a low SWR."
        ),
        Language.SPANISH: (
            "La eficiencia es la potencia radiada dividida por la potencia aceptada. "
            "Las pérdidas de conductor, suelo, cargas y desadaptación la reducen. Una "
            "antena de baja eficiencia puede mostrar igualmente una ROE baja."
        ),
    },
    "confidence.explain.gain": {
        Language.ENGLISH: (
            "Power gain is the far-field maximum relative to an isotropic radiator "
            "(dBi). Directivity ignores losses; realized gain includes mismatch, "
            "feed-line, matching, and balun loss. Compare like with like."
        ),
        Language.SPANISH: (
            "La ganancia de potencia es el máximo de campo lejano respecto de un "
            "radiador isotrópico (dBi). La directividad ignora las pérdidas; la "
            "ganancia realizada incluye desadaptación, línea, adaptación y balun. "
            "Compará cosas equivalentes."
        ),
    },
    "confidence.explain.takeoff": {
        Language.ENGLISH: (
            "Takeoff angle is the elevation of the main lobe. Low angles favor DX; "
            "high angles favor NVIS and regional paths. Height, ground, and the "
            "antenna type change it."
        ),
        Language.SPANISH: (
            "El ángulo de salida es la elevación del lóbulo principal. Los ángulos "
            "bajos favorecen DX; los altos favorecen NVIS y trayectos regionales. La "
            "altura, el suelo y el tipo de antena lo cambian."
        ),
    },
    "confidence.explain.bandwidth": {
        Language.ENGLISH: (
            "Bandwidth is the frequency range that meets the chosen SWR or gain "
            "criterion. It depends on conductor size, height, ground, and matching. "
            "A narrow design may need careful tuning."
        ),
        Language.SPANISH: (
            "El ancho de banda es el rango de frecuencia que cumple el criterio de ROE "
            "o ganancia elegido. Depende del diámetro del conductor, la altura, el "
            "suelo y la adaptación. Un diseño angosto puede necesitar ajuste cuidadoso."
        ),
    },
    "confidence.explain.ground": {
        Language.ENGLISH: (
            "The ground model changes the pattern, feedpoint impedance, and losses. "
            "Average soil is a starting point, not a measurement. Use the soil "
            "presets and verify with the installed antenna."
        ),
        Language.SPANISH: (
            "El modelo de suelo cambia el patrón, la impedancia de alimentación y las "
            "pérdidas. El suelo promedio es un punto de partida, no una medición. Usá "
            "los presets y verificá con la antena instalada."
        ),
    },
    "confidence.explain.feed_loss": {
        Language.ENGLISH: (
            "Feed-line, matching-network, and balun losses reduce realized gain. A "
            "tuner can lower SWR at the transmitter while increasing line loss, "
            "especially with high SWR. Check the loss breakdown, not only SWR."
        ),
        Language.SPANISH: (
            "Las pérdidas de línea, red de adaptación y balun reducen la ganancia "
            "realizada. Un sintonizador puede bajar la ROE en el transmisor y a la vez "
            "aumentar la pérdida de línea, sobre todo con ROE alta. Revisá el desglose "
            "de pérdidas, no solo la ROE."
        ),
    },
    "sources.note": {
        Language.ENGLISH: (
            "Ideal source inputs. Negative power means that source absorbs power; "
            "the primary feed still sets the reported impedance and SWR."
        ),
        Language.SPANISH: (
            "Entradas ideales de las fuentes. Potencia negativa significa que esa "
            "fuente absorbe potencia; la alimentación primaria sigue definiendo la "
            "impedancia y la ROE informadas."
        ),
    },
    "diagnostic.geometry.wire_too_short": {
        Language.ENGLISH: "Wire {wire} is shorter than 1 cm.",
        Language.SPANISH: "El hilo {wire} mide menos de 1 cm.",
    },
    "diagnostic.geometry.wire_overlap": {
        Language.ENGLISH: (
            "Wires {first} and {second} overlap. Separate or merge them before construction."
        ),
        Language.SPANISH: (
            "Los hilos {first} y {second} se superponen. Sepalos o unificalos antes de construir."
        ),
    },
    "diagnostic.geometry.wire_crossing": {
        Language.ENGLISH: (
            "Wires {first} and {second} cross without a shared connection. "
            "Add an insulator or reroute them."
        ),
        Language.SPANISH: (
            "Los hilos {first} y {second} se cruzan sin una conexión compartida. "
            "Agregá un aislador o cambiales el recorrido."
        ),
    },
    "diagnostic.geometry.free_space": {
        Language.ENGLISH: (
            "The model uses free space. Confirm that this matches the installed antenna."
        ),
        Language.SPANISH: (
            "El modelo usa espacio libre. Confirmá que coincida con la antena instalada."
        ),
    },
    "diagnostic.supports.no_profile": {
        Language.ENGLISH: (
            "No active installation profile: height, width, and support type are unchecked."
        ),
        Language.SPANISH: (
            "No hay un perfil de instalación activo: no se verificaron altura, ancho ni soporte."
        ),
    },
    "diagnostic.supports.height_unknown": {
        Language.ENGLISH: "The profile has no available height; confirm the {top} m top height fits.",
        Language.SPANISH: (
            "El perfil no tiene altura disponible; confirmá que entren los {top} m de altura."
        ),
    },
    "diagnostic.supports.height_exceeded": {
        Language.ENGLISH: (
            "The design top height {top} m exceeds the profile's available height {available} m."
        ),
        Language.SPANISH: (
            "La altura superior del diseño ({top} m) supera la altura disponible del perfil "
            "({available} m)."
        ),
    },
    "diagnostic.supports.width_unknown": {
        Language.ENGLISH: "The profile has no available width; confirm the {span} m span fits.",
        Language.SPANISH: (
            "El perfil no tiene ancho disponible; confirmá que entren los {span} m de extensión."
        ),
    },
    "diagnostic.supports.width_exceeded": {
        Language.ENGLISH: (
            "The design horizontal span {span} m exceeds the profile's available width "
            "{available} m."
        ),
        Language.SPANISH: (
            "La extensión horizontal del diseño ({span} m) supera el ancho disponible del "
            "perfil ({available} m)."
        ),
    },
    "diagnostic.supports.ground_mismatch": {
        Language.ENGLISH: (
            "The model ground differs from the installation profile's recommended ground."
        ),
        Language.SPANISH: (
            "El suelo del modelo difiere del suelo recomendado por el perfil de instalación."
        ),
    },
    "diagnostic.construction.record_missing": {
        Language.ENGLISH: "No as-built record or checklist has been started.",
        Language.SPANISH: "No se inició un registro as-built ni una lista de control.",
    },
    "diagnostic.construction.dimensions_missing": {
        Language.ENGLISH: "The as-built record has no measured dimensions yet.",
        Language.SPANISH: "El registro as-built todavía no tiene dimensiones medidas.",
    },
    "diagnostic.construction.checklist_incomplete": {
        Language.ENGLISH: "The construction checklist is incomplete ({checked} of {total}).",
        Language.SPANISH: "La lista de control de construcción está incompleta ({checked} de {total}).",
    },
    "diagnostic.simulation.missing": {
        Language.ENGLISH: "No simulation result is stored; electrical performance is unverified.",
        Language.SPANISH: "No hay un resultado de simulación guardado; el desempeño eléctrico no está verificado.",
    },
    "diagnostic.simulation.failed": {
        Language.ENGLISH: "The latest simulation finished with an error.",
        Language.SPANISH: "La última simulación terminó con un error.",
    },
    "diagnostic.simulation.cancelled": {
        Language.ENGLISH: "The latest simulation was cancelled.",
        Language.SPANISH: "La última simulación se canceló.",
    },
    "diagnostic.simulation.partial": {
        Language.ENGLISH: "The latest simulation finished only partially.",
        Language.SPANISH: "La última simulación terminó solo parcialmente.",
    },
    "diagnostic.simulation.stale": {
        Language.ENGLISH: "The latest simulation used a different antenna model.",
        Language.SPANISH: "La última simulación usó un modelo de antena diferente.",
    },
    "diagnostic.segmentation.invalid": {
        Language.ENGLISH: "Segmentation could not be evaluated for this model.",
        Language.SPANISH: "No se pudo evaluar la segmentación de este modelo.",
    },
    "diagnostic.severity": {Language.ENGLISH: "Severity", Language.SPANISH: "Severidad"},
    "diagnostic.code": {Language.ENGLISH: "Code", Language.SPANISH: "Código"},
    "diagnostic.message": {Language.ENGLISH: "Message", Language.SPANISH: "Mensaje"},
    "diagnostic.none": {Language.ENGLISH: "No diagnostics.", Language.SPANISH: "Sin diagnósticos."},
    "diagnostic.antenna.feed.at_wire_end": {
        Language.ENGLISH: "The feed is at the end of its wire.",
        Language.SPANISH: "La alimentación está en el extremo del hilo.",
    },
    "diagnostic.antenna.feed.out_of_range": {
        Language.ENGLISH: "The feed offset is outside its wire.",
        Language.SPANISH: "La posición de alimentación está fuera del hilo.",
    },
    "diagnostic.antenna.feed.unknown_wire": {
        Language.ENGLISH: "The feed references an unknown wire.",
        Language.SPANISH: "La alimentación referencia un hilo inexistente.",
    },
    "diagnostic.antenna.frequency.invalid": {
        Language.ENGLISH: "The antenna frequency is invalid.",
        Language.SPANISH: "La frecuencia de la antena es inválida.",
    },
    "diagnostic.antenna.name.empty": {
        Language.ENGLISH: "The antenna name is empty.",
        Language.SPANISH: "El nombre de la antena está vacío.",
    },
    "diagnostic.antenna.wire.duplicate_id": {
        Language.ENGLISH: "Two wires use the same identifier.",
        Language.SPANISH: "Dos hilos usan el mismo identificador.",
    },
    "diagnostic.antenna.wires.empty": {
        Language.ENGLISH: "The antenna has no wires.",
        Language.SPANISH: "La antena no tiene hilos.",
    },
    "diagnostic.antenna.load.duplicate_id": {
        Language.ENGLISH: "Two loads use the same identifier.",
        Language.SPANISH: "Dos cargas usan el mismo identificador.",
    },
    "diagnostic.antenna.load.out_of_range": {
        Language.ENGLISH: "A load position is outside its wire.",
        Language.SPANISH: "La posición de una carga está fuera de su hilo.",
    },
    "diagnostic.antenna.load.unknown_wire": {
        Language.ENGLISH: "A load references an unknown wire.",
        Language.SPANISH: "Una carga referencia un hilo inexistente.",
    },
    "diagnostic.antenna.source.duplicate": {
        Language.ENGLISH: "Two sources use the same wire point.",
        Language.SPANISH: "Dos fuentes usan el mismo punto del hilo.",
    },
    "diagnostic.antenna.source.out_of_range": {
        Language.ENGLISH: "A source position is outside its wire.",
        Language.SPANISH: "La posición de una fuente está fuera de su hilo.",
    },
    "diagnostic.antenna.source.unknown_wire": {
        Language.ENGLISH: "A source references an unknown wire.",
        Language.SPANISH: "Una fuente referencia un hilo inexistente.",
    },
    "diagnostic.antenna.transmission_line.duplicate_id": {
        Language.ENGLISH: "Two transmission lines use the same identifier.",
        Language.SPANISH: "Dos líneas de transmisión usan el mismo identificador.",
    },
    "diagnostic.antenna.transmission_line.out_of_range": {
        Language.ENGLISH: "A transmission-line endpoint is outside its wire.",
        Language.SPANISH: "Un extremo de la línea de transmisión está fuera de su hilo.",
    },
    "diagnostic.antenna.transmission_line.unknown_wire": {
        Language.ENGLISH: "A transmission line references an unknown wire.",
        Language.SPANISH: "Una línea de transmisión referencia un hilo inexistente.",
    },
    "diagnostic.far_field.below_ground": {
        Language.ENGLISH: "The far-field request goes below ground.",
        Language.SPANISH: "La solicitud de campo lejano llega debajo del suelo.",
    },
    "diagnostic.normalization.feed_segment_missing": {
        Language.ENGLISH: "The feed segment was not found in the solver output.",
        Language.SPANISH: "No se encontró el segmento de alimentación en la salida del solver.",
    },
    "diagnostic.normalization.impedance_missing": {
        Language.ENGLISH: "The solver output has no impedance data.",
        Language.SPANISH: "La salida del solver no tiene datos de impedancia.",
    },
    "diagnostic.normalization.pattern_missing": {
        Language.ENGLISH: (
            "One or more far-field snapshots were missing and were interpolated or omitted."
        ),
        Language.SPANISH: (
            "Faltaban una o más instantáneas de campo lejano y se interpolaron u omitieron."
        ),
    },
    "diagnostic.normalization.source_absorbs_power": {
        Language.ENGLISH: (
            "One or more ideal sources absorb power; the primary feed remains "
            "the impedance/SWR reference."
        ),
        Language.SPANISH: (
            "Una o más fuentes ideales absorben potencia; la alimentación "
            "principal sigue siendo la referencia de impedancia/ROE."
        ),
    },
    "diagnostic.matching_network.applied": {
        Language.ENGLISH: ("Impedance, SWR, and realized gain include the matching network."),
        Language.SPANISH: (
            "La impedancia, la ROE y la ganancia realizada incluyen la red de adaptación."
        ),
    },
    "diagnostic.matching_network.override": {
        Language.ENGLISH: (
            "The project matching network replaces the internal EFHW matching "
            "network; the two networks are not cascaded."
        ),
        Language.SPANISH: (
            "La red de adaptación del proyecto reemplaza la red interna del EFHW; "
            "las dos redes no se conectan en cascada."
        ),
    },
    "diagnostic.matching_network.topology_limit": {
        Language.ENGLISH: (
            "The fixed input-shunt matching network cannot match a load resistance "
            "above the source reference; the SWR floor is set by that resistance. "
            "Check the transformer ratio or the antenna return path."
        ),
        Language.SPANISH: (
            "La red fija con shunt de entrada no puede adaptar una carga con "
            "resistencia mayor que la referencia de la fuente; el piso de ROE lo "
            "fija esa resistencia. Revisá la relación del transformador o el "
            "retorno de la antena."
        ),
    },
    "diagnostic.transformer.applied": {
        Language.ENGLISH: ("Impedance, SWR, and realized gain include the ideal feed transformer."),
        Language.SPANISH: (
            "La impedancia, la ROE y la ganancia realizada incluyen el "
            "transformador de alimentación ideal."
        ),
    },
    "diagnostic.balun_loss.applied": {
        Language.ENGLISH: (
            "Impedance and SWR exclude the matched balun/unun loss; realized gain includes it."
        ),
        Language.SPANISH: (
            "La impedancia y la ROE excluyen la pérdida adaptada del balun/unun; "
            "la ganancia realizada la incluye."
        ),
    },
    "diagnostic.feed_line.attenuation_range": {
        Language.ENGLISH: (
            "The feed-line attenuation table covers {minimum}-{maximum} MHz. The "
            "simulation plan extends outside that range and uses endpoint values."
        ),
        Language.SPANISH: (
            "La tabla de atenuación de la línea cubre {minimum}-{maximum} MHz. El "
            "plan de simulación sale de ese rango y usa los valores extremos."
        ),
    },
    "diagnostic.feed_line.applied": {
        Language.ENGLISH: ("Impedance, SWR, and realized gain include the feed line."),
        Language.SPANISH: (
            "La impedancia, la ROE y la ganancia realizada incluyen la línea de alimentación."
        ),
    },
    "diagnostic.band.cancelled": {
        Language.ENGLISH: "Band analysis cancelled before this band ran.",
        Language.SPANISH: "El análisis por banda se canceló antes de ejecutar esta banda.",
    },
    "diagnostic.band.error": {
        Language.ENGLISH: "A band analysis failed.",
        Language.SPANISH: "Falló un análisis por banda.",
    },
    "diagnostic.custom.wire.short": {
        Language.ENGLISH: "A wire is shorter than 1 cm.",
        Language.SPANISH: "Un hilo mide menos de 1 cm.",
    },
    "diagnostic.custom.wires.cross": {
        Language.ENGLISH: "Two wires cross.",
        Language.SPANISH: "Dos hilos se cruzan.",
    },
    "diagnostic.custom.wires.overlap": {
        Language.ENGLISH: "Two wires overlap.",
        Language.SPANISH: "Dos hilos se superponen.",
    },
    "diagnostic.wilkinson.pattern_reconstruction": {
        Language.ENGLISH: (
            "Pattern reconstructed from the N-port splitter port voltages; feed-network "
            "losses are applied to realized gain."
        ),
        Language.SPANISH: (
            "Patrón reconstruido desde las tensiones de puerto del divisor N-port; las "
            "pérdidas de la red de alimentación se aplican a la ganancia realizada."
        ),
    },
    "diagnostic.wilkinson.ideal_components": {
        Language.ENGLISH: (
            "Wilkinson branches, isolation resistors, and feed lines are ideal; component "
            "tolerance and loss are not modeled."
        ),
        Language.SPANISH: (
            "Las ramas del Wilkinson, las resistencias de aislación y las líneas son "
            "ideales; no se modelan tolerancia ni pérdida de componentes."
        ),
    },
    "diagnostic.wilkinson.power_budget_unavailable": {
        Language.ENGLISH: (
            "The reconstructed multi-source power budget is not used; realized gain comes "
            "from the N-port feed solution."
        ),
        Language.SPANISH: (
            "No se usa el balance de potencia multifuente reconstruido; la ganancia "
            "realizada proviene de la solución N-port."
        ),
    },
    "diagnostic.wilkinson.port_count_mismatch": {
        Language.ENGLISH: "The feed-network port count does not match the antenna ports.",
        Language.SPANISH: "La cantidad de puertos de la red no coincide con los de la antena.",
    },
    "diagnostic.wilkinson.solve_failed": {
        Language.ENGLISH: "The Wilkinson feed-network solve failed.",
        Language.SPANISH: "Falló la resolución de la red Wilkinson.",
    },
    "diagnostic.hybrid.pattern_reconstruction": {
        Language.ENGLISH: (
            "Pattern reconstructed from the branch-line hybrid port voltages; the hybrid "
            "input is the CP system SWR reference."
        ),
        Language.SPANISH: (
            "Patrón reconstruido desde las tensiones de puerto del híbrido de línea "
            "ramificada; la entrada del híbrido es la referencia de ROE del sistema de "
            "polarización circular."
        ),
    },
    "diagnostic.hybrid.ideal_branch_line": {
        Language.ENGLISH: (
            "The branch-line hybrid, isolated termination, and feed are ideal; measured "
            "data, broadband behavior, and component parasitics are not modeled."
        ),
        Language.SPANISH: (
            "El híbrido de línea ramificada, la terminación aislada y la alimentación son "
            "ideales; no se modelan datos medidos, comportamiento de banda ancha ni "
            "parásitos de componentes."
        ),
    },
    "diagnostic.hybrid.isolation_semantics": {
        Language.ENGLISH: (
            "The isolated termination is internal and its dissipation is included in "
            "network loss; explicit hybrid isolation and H/V output coupling are separate "
            "results in the feed/report slice."
        ),
        Language.SPANISH: (
            "La terminación aislada es interna y su disipación se incluye en la pérdida de "
            "red; el aislamiento explícito del híbrido y el acoplamiento entre las salidas "
            "H y V son resultados separados en la etapa de red e informes."
        ),
    },
    "diagnostic.hybrid.power_budget_unavailable": {
        Language.ENGLISH: (
            "The reconstructed multi-source power budget is not used; realized gain is "
            "adjusted from the N-port hybrid solution."
        ),
        Language.SPANISH: (
            "No se usa el balance de potencia multifuente reconstruido; la ganancia "
            "realizada se ajusta desde la solución N-port del híbrido."
        ),
    },
    "diagnostic.hybrid.port_count_mismatch": {
        Language.ENGLISH: "The branch-line hybrid requires exactly two antenna ports.",
        Language.SPANISH: "El híbrido de línea ramificada requiere exactamente dos puertos de antena.",
    },
    "diagnostic.hybrid.feed_network_conflict": {
        Language.ENGLISH: (
            "The hybrid solve takes its network from the hybrid configuration; the "
            "simulation spec must not also carry a feed network."
        ),
        Language.SPANISH: (
            "La resolución del híbrido toma su red de la configuración del híbrido; la "
            "especificación de simulación no debe incluir también una red de alimentación."
        ),
    },
    "diagnostic.hybrid.solve_failed": {
        Language.ENGLISH: "The branch-line hybrid feed-network solve failed.",
        Language.SPANISH: "Falló la resolución de la red de alimentación del híbrido de línea ramificada.",
    },
    "diagnostic.normalization.negative_resistance": {
        Language.ENGLISH: (
            "Negative input resistance: the passive antenna model is invalid. "
            "Check very short gaps or matching wires, segmentation, radial height, "
            "and the ground model; far-field gains are unavailable."
        ),
        Language.SPANISH: (
            "Resistencia de entrada negativa: el modelo pasivo de la antena no es "
            "válido. Revisá gaps o hilos de adaptación muy cortos, la segmentación, "
            "la altura de los radiales y el modelo de suelo; las ganancias de campo "
            "lejano no están disponibles."
        ),
    },
    "diagnostic.project.measurement.duplicate_id": {
        Language.ENGLISH: "Two measurements use the same identifier.",
        Language.SPANISH: "Dos mediciones usan el mismo identificador.",
    },
    "diagnostic.project.measurement.unknown_session": {
        Language.ENGLISH: "A measurement references an unknown session.",
        Language.SPANISH: "Una medición referencia una sesión inexistente.",
    },
    "diagnostic.project.measurement_session.duplicate_id": {
        Language.ENGLISH: "Two measurement sessions use the same identifier.",
        Language.SPANISH: "Dos sesiones de medición usan el mismo identificador.",
    },
    "diagnostic.project.measurement_session.unknown_design": {
        Language.ENGLISH: "A measurement session references an unknown design.",
        Language.SPANISH: "Una sesión de medición referencia un diseño inexistente.",
    },
    "diagnostic.project.journal_entry.duplicate_id": {
        Language.ENGLISH: "Two journal entries use the same identifier.",
        Language.SPANISH: "Dos entradas de la bitácora usan el mismo identificador.",
    },
    "diagnostic.project.journal_entry.unknown_design": {
        Language.ENGLISH: "A journal entry references an unknown design.",
        Language.SPANISH: "Una entrada de la bitácora referencia un diseño inexistente.",
    },
    "diagnostic.project.design.duplicate_id": {
        Language.ENGLISH: "Two designs use the same identifier.",
        Language.SPANISH: "Dos diseños usan el mismo identificador.",
    },
    "diagnostic.project.design.duplicate_name": {
        Language.ENGLISH: "Two designs use the same name.",
        Language.SPANISH: "Dos diseños usan el mismo nombre.",
    },
    "diagnostic.project.installation_profile.duplicate_id": {
        Language.ENGLISH: "Two installation profiles use the same identifier.",
        Language.SPANISH: "Dos perfiles de instalación usan el mismo identificador.",
    },
    "diagnostic.project.installation_profile.duplicate_name": {
        Language.ENGLISH: "Two installation profiles use the same name.",
        Language.SPANISH: "Dos perfiles de instalación usan el mismo nombre.",
    },
    "diagnostic.project.installation_profile.unknown_active": {
        Language.ENGLISH: "The active installation profile does not exist.",
        Language.SPANISH: "El perfil de instalación activo no existe.",
    },
    "diagnostic.project.name.empty": {
        Language.ENGLISH: "The project name is empty.",
        Language.SPANISH: "El nombre del proyecto está vacío.",
    },
    "diagnostic.project.simulation_run.duplicate_id": {
        Language.ENGLISH: "Two simulation runs use the same identifier.",
        Language.SPANISH: "Dos corridas usan el mismo identificador.",
    },
    "diagnostic.project.simulation_run.unknown_design": {
        Language.ENGLISH: "A simulation run references an unknown design.",
        Language.SPANISH: "Una corrida referencia un diseño inexistente.",
    },
    "diagnostic.project.timestamp.invalid": {
        Language.ENGLISH: "A project timestamp is invalid.",
        Language.SPANISH: "Una marca de tiempo del proyecto es inválida.",
    },
    "diagnostic.project.timestamp.order": {
        Language.ENGLISH: "The project timestamps are out of order.",
        Language.SPANISH: "Las marcas de tiempo del proyecto están fuera de orden.",
    },
    "diagnostic.solver.pattern_resolution_reduced": {
        Language.ENGLISH: (
            "The far-field pattern resolution was reduced to fit the project storage limit."
        ),
        Language.SPANISH: (
            "Se redujo la resolución del patrón de campo lejano para ajustarse "
            "al límite de almacenamiento del proyecto."
        ),
    },
    "diagnostic.solver.pattern_disabled": {
        Language.ENGLISH: (
            "The far-field pattern was disabled because the sweep is too large "
            "for the project storage limit."
        ),
        Language.SPANISH: (
            "Se desactivó el patrón de campo lejano porque el barrido es "
            "demasiado grande para el límite de almacenamiento del proyecto."
        ),
    },
    "diagnostic.solver.pattern_budget_exceeded": {
        Language.ENGLISH: (
            "The run produced more far-field patterns than the plan allows. "
            "Reduce sweep points, use a coarser pattern step, or disable the "
            "far-field pattern before saving."
        ),
        Language.SPANISH: (
            "La corrida produjo más patrones de campo lejano de los que permite "
            "el plan. Reducí los puntos del barrido, usá un paso de patrón más "
            "grueso o desactivá el patrón de campo lejano antes de guardar."
        ),
    },
    "diagnostic.geometry.ground_clearance": {
        Language.ENGLISH: (
            "The model was raised slightly above the ground plane so NEC can "
            "evaluate the ground-mounted wires."
        ),
        Language.SPANISH: (
            "El modelo se elevó ligeramente sobre el plano de tierra para que "
            "NEC pueda evaluar los hilos montados sobre el suelo."
        ),
    },
    "diagnostic.geometry.ground_mounted_wires": {
        Language.ENGLISH: (
            "Conductors at or near ground level (for example, ground-mounted "
            "radials) use a 1 cm NEC clearance. NEC-2 does not model buried or "
            "soil-contact wires, so impedance and gain may be numerically "
            "unreliable. Use a sensitivity study and measurement, or raise the "
            "radial plane."
        ),
        Language.SPANISH: (
            "Los conductores al nivel del suelo o muy cerca de él (por ejemplo, "
            "radiales apoyados) usan un despeje NEC de 1 cm. NEC-2 no modela "
            "hilos enterrados ni en contacto con el suelo, así que la impedancia "
            "y la ganancia pueden no ser confiables numéricamente. Usá un estudio "
            "de sensibilidad y medición, o elevá el plano de radiales."
        ),
    },
    "diagnostic.geometry.below_ground": {
        Language.ENGLISH: (
            "The model has wires below the ground plane. Raise the geometry above z = 0."
        ),
        Language.SPANISH: (
            "El modelo tiene hilos debajo del plano de tierra. Elevá la "
            "geometría por encima de z = 0."
        ),
    },
    "diagnostic.solver.output_too_large": {
        Language.ENGLISH: (
            "The solver output exceeded the storage limit. Reduce sweep points, "
            "use a coarser pattern resolution, or disable the far-field pattern."
        ),
        Language.SPANISH: (
            "La salida del solver superó el límite de almacenamiento. Reducí los "
            "puntos del barrido, usá una resolución de patrón más gruesa o "
            "desactivá el patrón de campo lejano."
        ),
    },
    "diagnostic.segmentation.transmission_line_offset": {
        Language.ENGLISH: (
            "A transmission-line endpoint is not at a segment center; the "
            "connection is approximate."
        ),
        Language.SPANISH: (
            "Un extremo de la línea de transmisión no está en el centro de un "
            "segmento; la conexión es aproximada."
        ),
    },
    "diagnostic.segmentation.feed_offset": {
        Language.ENGLISH: "The feed is not centered on a segment; the delta gap is approximate.",
        Language.SPANISH: "La alimentación no está centrada en un segmento; el gap delta es aproximado.",
    },
    "diagnostic.segmentation.few_segments": {
        Language.ENGLISH: "A wire uses too few segments for an accurate current distribution.",
        Language.SPANISH: "Un hilo usa muy pocos segmentos para una distribución de corriente precisa.",
    },
    "diagnostic.segmentation.segment_too_long": {
        Language.ENGLISH: "A segment is longer than lambda/10; NEC accuracy may degrade.",
        Language.SPANISH: "Un segmento supera lambda/10; la precisión de NEC puede degradarse.",
    },
    "diagnostic.segmentation.segment_too_short": {
        Language.ENGLISH: "A segment is shorter than 1/1000 of a wavelength; NEC loses accuracy.",
        Language.SPANISH: (
            "Un segmento es más corto que 1/1000 de una longitud de onda; NEC pierde precisión."
        ),
    },
    "diagnostic.segmentation.radius_ratio_low": {
        Language.ENGLISH: (
            "The segment length to radius ratio is below 8; the thin-wire kernel "
            "can exceed 1% error."
        ),
        Language.SPANISH: (
            "La relación entre longitud de segmento y radio es menor que 8; el "
            "kernel de hilo delgado puede superar el 1% de error."
        ),
    },
    "diagnostic.segmentation.segment_too_thin": {
        Language.ENGLISH: "A segment is shorter than twice the wire radius.",
        Language.SPANISH: "Un segmento es más corto que dos veces el radio del hilo.",
    },
    "diagnostic.segmentation.gamma_override_missing": {
        Language.ENGLISH: (
            "The full-wave gamma match needs explicit junction-aligned segment "
            "overrides; generic Yagi segmentation is not allowed."
        ),
        Language.SPANISH: (
            "El adaptador gamma de onda completa necesita segmentos explícitos "
            "alineados con las uniones; no se permite la segmentación genérica "
            "del Yagi."
        ),
    },
    "diagnostic.segmentation.gamma_connector_invalid": {
        Language.ENGLISH: (
            "Gamma connector segment counts must be equal odd numbers so the "
            "source and capacitor land on the middle segment and the taps stay aligned."
        ),
        Language.SPANISH: (
            "La cantidad de segmentos de los conectores gamma debe ser impar e "
            "igual para que la fuente y el capacitor caigan en el segmento central "
            "y las tomas queden alineadas."
        ),
    },
    "diagnostic.segmentation.gamma_feed_alignment": {
        Language.ENGLISH: (
            "The gamma primary feed and series capacitor must be on "
            "gamma-connector-center at the middle-segment offset."
        ),
        Language.SPANISH: (
            "La alimentación principal y el capacitor serie gamma deben estar en "
            "gamma-connector-center en el desplazamiento del segmento central."
        ),
    },
    "diagnostic.segmentation.gamma_kernel_policy": {
        Language.ENGLISH: (
            "The gamma match keeps explicit junction-aligned segmentation and "
            "selects the extended thin-wire kernel."
        ),
        Language.SPANISH: (
            "El adaptador gamma mantiene la segmentación explícita alineada con "
            "las uniones y selecciona el kernel extendido de hilo delgado."
        ),
    },
    "diagnostic.solver.closed": {
        Language.ENGLISH: "The optional solver has been closed.",
        Language.SPANISH: "El solver opcional se cerró.",
    },
    "diagnostic.solver.cancelled": {
        Language.ENGLISH: "Simulation cancelled.",
        Language.SPANISH: "Simulación cancelada.",
    },
    "diagnostic.solver.execution_error": {
        Language.ENGLISH: "The solver process failed.",
        Language.SPANISH: "El proceso del solver falló.",
    },
    "diagnostic.solver.exit_code": {
        Language.ENGLISH: "The solver exited with an error.",
        Language.SPANISH: "El solver terminó con error.",
    },
    "diagnostic.solver.input_error": {
        Language.ENGLISH: "The solver rejected the input.",
        Language.SPANISH: "El solver rechazó la entrada.",
    },
    "diagnostic.solver.not_available": {
        Language.ENGLISH: "The NEC2C executable is not available.",
        Language.SPANISH: "El ejecutable NEC2C no está disponible.",
    },
    "diagnostic.solver.permeability_unsupported": {
        Language.ENGLISH: "Relative permeability is not emitted to NEC.",
        Language.SPANISH: "La permeabilidad relativa no se envía a NEC.",
    },
    "diagnostic.solver.full_wave_gamma_requires_momwire": {
        Language.ENGLISH: (
            "The full-wave gamma match is experimental and requires MoMWire; "
            "nec2c does not support it. Use the equivalent L/Pi/T matching network "
            "with nec2c, or select MoMWire (experimental)."
        ),
        Language.SPANISH: (
            "El adaptador gamma de onda completa es experimental y requiere "
            "MoMWire; nec2c no lo admite. Usá la red equivalente L/Pi/T con nec2c "
            "o seleccioná MoMWire (experimental)."
        ),
    },
    "diagnostic.solver.full_wave_gamma_experimental": {
        Language.ENGLISH: (
            "The full-wave gamma match is experimental; MoMWire uses the bs2 basis. "
            "There is no measured gamma reference. The equivalent L/Pi/T matching "
            "network is recommended for NEC-2/default use."
        ),
        Language.SPANISH: (
            "El adaptador gamma de onda completa es experimental; MoMWire usa la "
            "base bs2. No hay una referencia gamma medida. Se recomienda la red "
            "equivalente L/Pi/T para el uso predeterminado con NEC-2."
        ),
    },
    "diagnostic.solver.timeout": {
        Language.ENGLISH: "The solver timed out.",
        Language.SPANISH: "El solver agotó el tiempo de espera.",
    },
    "source.n6nb.quagi.qst_1977_1978": {
        Language.ENGLISH: "N6NB — The VHF Quagi (QST 1977) and The Long-Boom Quagi (QST 1978)",
        Language.SPANISH: "N6NB — The VHF Quagi (QST 1977) y The Long-Boom Quagi (QST 1978)",
    },
    "source.cebik.quagi_vs_yagi_2m": {
        Language.ENGLISH: "Cebik, W4RNL — Quagi and Yagi on 2 Meters",
        Language.SPANISH: "Cebik, W4RNL — Quagi and Yagi on 2 Meters",
    },
    "source.arrl.antenna_book.quagi_432_table19": {
        Language.ENGLISH: "ARRL Antenna Book — 432 MHz 15-element Quagi Table 19",
        Language.SPANISH: "ARRL Antenna Book — tabla 19 del Quagi de 15 elementos para 432 MHz",
    },
    "source.cebik.zl_special.phase3": {
        Language.ENGLISH: "Cebik, W4RNL — The Limits of a Single Phase Line: The ZL-Special (2002)",
        Language.SPANISH: "Cebik, W4RNL — Los límites de una línea de fase única: el ZL-Special (2002)",
    },
    "source.dk7zb.hb9cv.fa_12_97": {
        Language.ENGLISH: "DK7ZB — HB9CV antennas for 2 m, 6 m and 10 m (Funkamateur 12/97)",
        Language.SPANISH: "DK7ZB — Antenas HB9CV para 2 m, 6 m y 10 m (Funkamateur 12/97)",
    },
    "source.k9ay.terminated_loop.qst_1997": {
        Language.ENGLISH: "K9AY \u2014 The K9AY Terminated Loop (QST, September 1997)",
        Language.SPANISH: "K9AY \u2014 El lazo terminado K9AY (QST, septiembre de 1997)",
    },
    "source.pa3a.k9ay.eznec": {
        Language.ENGLISH: "PA3A \u2014 Antenna design with EZNEC (K9AY model)",
        Language.SPANISH: "PA3A \u2014 Dise\u00f1o de antenas con EZNEC (modelo K9AY)",
    },
    "source.k6se.flag_pennant.qst_2000": {
        Language.ENGLISH: "K6SE \u2014 Flags, Pennants, and Other Ground-Independent Low Band Receiving Antennas (QST, July 2000)",
        Language.SPANISH: "K6SE \u2014 Banderas, gallardetes y otras antenas receptoras de banda baja independientes de tierra (QST, julio de 2000)",
    },
    "source.i3rke.trapped_vertical.arivv_2020": {
        Language.ENGLISH: "I3RKE — Antenna verticale bi-banda (20/40 m) trappolata (ARI Vittorio Veneto, 2020)",
        Language.SPANISH: "I3RKE — Antena vertical bi-banda (20/40 m) con trampas (ARI Vittorio Veneto, 2020)",
    },
    "source.k2gu.w3dzz.antentop_006_2004": {
        Language.ENGLISH: "K2GU / 4B-W3DZZ — Antentop #006 (2004), Figure 5 and MMANA tables",
        Language.SPANISH: "K2GU / 4B-W3DZZ — Antentop #006 (2004), Figura 5 y tablas MMANA",
    },
    "source.m2.eb432_rk70cm.manual_2015": {
        Language.ENGLISH: "M2 EB-432/RK70CM assembly manual, Rev. 02 (2015)",
        Language.SPANISH: "Manual de ensamblaje M2 EB-432/RK70CM, Rev. 02 (2015)",
    },
    "source.m2.eb144_rk2m.manual_2018": {
        Language.ENGLISH: "M2 EB-144/RK2M assembly manual, Rev. 4 (2018)",
        Language.SPANISH: "Manual de ensamblaje M2 EB-144/RK2M, Rev. 4 (2018)",
    },
    "source.antenna_test_lab.eb432_rk70cm.2018": {
        Language.ENGLISH: "Antenna Test Lab — Example 10 EB-432/RK70CM measured 3D vector-gain dataset (2018)",
        Language.SPANISH: "Antenna Test Lab — conjunto medido de ganancia vectorial 3D Example 10 EB-432/RK70CM (2018)",
    },
    "source.cebik.turnstile.qex_2002": {
        Language.ENGLISH: "L. B. Cebik, W4RNL — “Some Notes on Turnstile Antenna Properties”, QEX (2002)",
        Language.SPANISH: "L. B. Cebik, W4RNL — «Some Notes on Turnstile Antenna Properties», QEX (2002)",
    },
    "source.cebik.turnstile.antennex_2000": {
        Language.ENGLISH: "L. B. Cebik, W4RNL — “The Turnstile”, AntenneX (2000)",
        Language.SPANISH: "L. B. Cebik, W4RNL — «The Turnstile», AntenneX (2000)",
    },
}
