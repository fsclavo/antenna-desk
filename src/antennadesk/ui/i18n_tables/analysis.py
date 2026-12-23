# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Translation table: Results, charts, measurement, tuning, and analysis translations."""

from __future__ import annotations

from ..language import Language

TRANSLATIONS: dict[str, dict[Language, str]] = {
    "sweep.group_title": {
        Language.ENGLISH: "Simulation sweep",
        Language.SPANISH: "Barrido de simulación",
    },
    "sweep.mode": {Language.ENGLISH: "Sweep", Language.SPANISH: "Barrido"},
    "sweep.auto": {
        Language.ENGLISH: "Auto (template)",
        Language.SPANISH: "Automático (plantilla)",
    },
    "sweep.custom": {Language.ENGLISH: "Custom", Language.SPANISH: "Personalizado"},
    "sweep.hint": {
        Language.ENGLISH: (
            "Auto uses the current template's default sweep. Custom overrides "
            "Start/Stop/Points for the next run."
        ),
        Language.SPANISH: (
            "Automático usa el barrido por defecto de la plantilla actual. "
            "Personalizado reemplaza Inicio/Fin/Puntos para la próxima corrida."
        ),
    },
    "convergence.title": {
        Language.ENGLISH: "Segmentation convergence study",
        Language.SPANISH: "Estudio de convergencia de segmentación",
    },
    "convergence.description": {
        Language.ENGLISH: (
            "Runs the same canonical model at 0.10, 0.05, 0.025, and 0.0125 "
            "wavelength per segment. The verdict is self-consistency, not accuracy."
        ),
        Language.SPANISH: (
            "Ejecuta el mismo modelo canónico con 0,10, 0,05, 0,025 y 0,0125 "
            "longitudes de onda por segmento. El veredicto es autocoherencia, no exactitud."
        ),
    },
    "convergence.running": {
        Language.ENGLISH: "Running segmentation densities...",
        Language.SPANISH: "Ejecutando densidades de segmentación...",
    },
    "convergence.cancelling": {
        Language.ENGLISH: "Cancelling; completed densities will be kept.",
        Language.SPANISH: "Cancelando; se conservarán las densidades completadas.",
    },
    "convergence.failed": {
        Language.ENGLISH: "Convergence study failed: {message}",
        Language.SPANISH: "Falló el estudio de convergencia: {message}",
    },
    "convergence.summary": {
        Language.ENGLISH: (
            "Self-consistency: {verdict}. {points} valid densities. "
            "R spread {resistance_spread:.2f}%, X spread {reactance_spread:.2f} Ω, "
            "SWR spread {swr_spread:.3f}."
        ),
        Language.SPANISH: (
            "Autocoherencia: {verdict}. {points} densidades válidas. "
            "Dispersión de R {resistance_spread:.2f}%, de X {reactance_spread:.2f} Ω, "
            "de ROE {swr_spread:.3f}."
        ),
    },
    "convergence.partial": {
        Language.ENGLISH: "Study cancelled; completed densities are kept.",
        Language.SPANISH: "Estudio cancelado; se conservan las densidades completadas.",
    },
    "convergence.error": {
        Language.ENGLISH: "Study error: {message}",
        Language.SPANISH: "Error del estudio: {message}",
    },
    "convergence.export_csv": {
        Language.ENGLISH: "Export CSV...",
        Language.SPANISH: "Exportar CSV...",
    },
    "convergence.export_title": {
        Language.ENGLISH: "Export convergence CSV",
        Language.SPANISH: "Exportar CSV de convergencia",
    },
    "convergence.verdict.converged": {
        Language.ENGLISH: "converged",
        Language.SPANISH: "convergente",
    },
    "convergence.verdict.marginal": {
        Language.ENGLISH: "marginal",
        Language.SPANISH: "marginal",
    },
    "convergence.verdict.not_converged": {
        Language.ENGLISH: "not converged",
        Language.SPANISH: "no convergente",
    },
    "convergence.verdict.incomplete": {
        Language.ENGLISH: "incomplete",
        Language.SPANISH: "incompleto",
    },
    "convergence.column.density": {
        Language.ENGLISH: "Density (λ)",
        Language.SPANISH: "Densidad (λ)",
    },
    "convergence.column.segments": {
        Language.ENGLISH: "Segments",
        Language.SPANISH: "Segmentos",
    },
    "convergence.column.resistance": {
        Language.ENGLISH: "R (Ω)",
        Language.SPANISH: "R (Ω)",
    },
    "convergence.column.reactance": {
        Language.ENGLISH: "X (Ω)",
        Language.SPANISH: "X (Ω)",
    },
    "convergence.column.magnitude": {
        Language.ENGLISH: "|Z| (Ω)",
        Language.SPANISH: "|Z| (Ω)",
    },
    "convergence.column.swr": {
        Language.ENGLISH: "SWR",
        Language.SPANISH: "ROE",
    },
    "convergence.column.gain": {
        Language.ENGLISH: "Gain (dBi)",
        Language.SPANISH: "Ganancia (dBi)",
    },
    "convergence.column.takeoff": {
        Language.ENGLISH: "Takeoff (°)",
        Language.SPANISH: "Ángulo de salida (°)",
    },
    "convergence.column.status": {
        Language.ENGLISH: "Status",
        Language.SPANISH: "Estado",
    },
    "convergence.status.valid": {
        Language.ENGLISH: "valid",
        Language.SPANISH: "válida",
    },
    "convergence.status.invalid": {
        Language.ENGLISH: "invalid",
        Language.SPANISH: "inválida",
    },
    "geometry.collapse_panel": {
        Language.ENGLISH: "Collapse geometry panel",
        Language.SPANISH: "Contraer panel de geometría",
    },
    "geometry.none": {
        Language.ENGLISH: "No project open.",
        Language.SPANISH: "No hay ningún proyecto abierto.",
    },
    "geometry.distance": {
        Language.ENGLISH: "Distance along wire ({unit})",
        Language.SPANISH: "Distancia sobre el hilo ({unit})",
    },
    "geometry.height": {
        Language.ENGLISH: "Height ({unit})",
        Language.SPANISH: "Altura ({unit})",
    },
    "geometry.feed": {Language.ENGLISH: "Feed", Language.SPANISH: "Alimentación"},
    "geometry.end": {Language.ENGLISH: "End", Language.SPANISH: "Extremo"},
    "geometry.center": {Language.ENGLISH: "Center", Language.SPANISH: "Centro"},
    "geometry.scale": {Language.ENGLISH: "Scale", Language.SPANISH: "Escala"},
    "geometry.total_length": {Language.ENGLISH: "Total length", Language.SPANISH: "Longitud total"},
    "geometry.leg_length": {Language.ENGLISH: "Leg", Language.SPANISH: "Rama"},
    "geometry.azimuth": {Language.ENGLISH: "Azimuth", Language.SPANISH: "Azimut"},
    "geometry.radial_span": {
        Language.ENGLISH: "span {value}",
        Language.SPANISH: "huella {value}",
    },
    "geometry.vertical": {Language.ENGLISH: "Vertical wire", Language.SPANISH: "Hilo vertical"},
    "geometry.summary": {
        Language.ENGLISH: "Length {length} · Height {height} · Azimuth {azimuth}°",
        Language.SPANISH: "Longitud {length} · Altura {height} · Azimut {azimuth}°",
    },
    "geometry.plan_summary": {
        Language.ENGLISH: "Length {length} · Azimuth {azimuth}°",
        Language.SPANISH: "Longitud {length} · Azimut {azimuth}°",
    },
    "geometry.plan_summary_multi.one": {
        Language.ENGLISH: "{count} wire · {width} x {depth}",
        Language.SPANISH: "{count} hilo · {width} x {depth}",
    },
    "geometry.plan_summary_multi.other": {
        Language.ENGLISH: "{count} wires · {width} x {depth}",
        Language.SPANISH: "{count} hilos · {width} x {depth}",
    },
    "geometry.plan_summary_folded": {
        Language.ENGLISH: "Folded dipole · element {element} · spacing {spacing} · total conductor {total}",
        Language.SPANISH: "Dipolo plegado · elemento {element} · separación {spacing} · conductor total {total}",
    },
    "geometry.plan_summary_folded_vertical": {
        Language.ENGLISH: (
            "Folded dipole · vertical plane · element {element} · spacing {spacing} · "
            "base height {base} · azimuth {azimuth} · total conductor {total}"
        ),
        Language.SPANISH: (
            "Dipolo plegado · plano vertical · elemento {element} · separación {spacing} · "
            "altura base {base} · azimut {azimuth} · conductor total {total}"
        ),
    },
    "geometry.plan_summary_loop": {
        Language.ENGLISH: "Loop · circumference {circumference} · diameter {diameter} · {sides} sides",
        Language.SPANISH: "Lazo · circunferencia {circumference} · diámetro {diameter} · {sides} lados",
    },
    "geometry.multi_wire_elevation.one": {
        Language.ENGLISH: "{count} wire · span {span} · height {height}",
        Language.SPANISH: "{count} hilo · ancho {span} · altura {height}",
    },
    "geometry.multi_wire_elevation.other": {
        Language.ENGLISH: "{count} wires · span {span} · height {height}",
        Language.SPANISH: "{count} hilos · ancho {span} · altura {height}",
    },
    "geometry.j_pole_elevation": {
        Language.ENGLISH: (
            "{template} · radiator {radiator} · stub {stub} · spacing {spacing} · "
            "feed offset {feed} · base {base}"
        ),
        Language.SPANISH: (
            "{template} · radiador {radiator} · stub {stub} · separación {spacing} · "
            "desplazamiento de alimentación {feed} · base {base}"
        ),
    },
    "geometry.slim_jim_elevation": {
        Language.ENGLISH: (
            "{template} · radiator {radiator} · stub {stub} · gap {gap} · "
            "spacing {spacing} · feed offset {feed} · base {base}"
        ),
        Language.SPANISH: (
            "{template} · radiador {radiator} · stub {stub} · brecha {gap} · "
            "separación {spacing} · desplazamiento de alimentación {feed} · base {base}"
        ),
    },
    "geometry.j_pole_plan": {
        Language.ENGLISH: "{template} top view · spacing {spacing}",
        Language.SPANISH: "Vista superior {template} · separación {spacing}",
    },
    "geometry.zepp_summary": {
        Language.ENGLISH: (
            "{template} · radiator {radiator} · stub {stub} · spacing {spacing} · ≈{impedance} Ω"
        ),
        Language.SPANISH: (
            "{template} · radiador {radiator} · stub {stub} · separación {spacing} · ≈{impedance} Ω"
        ),
    },
    "geometry.zepp_note": {
        Language.ENGLISH: (
            "Two-wire quarter-wave stub; the 1:1 choke and coaxial feed are not drawn"
        ),
        Language.SPANISH: (
            "Stub de cuarto de onda de dos conductores; el choque 1:1 y la "
            "alimentación coaxil no se dibujan"
        ),
    },
    "geometry.zepp_legacy_note": {
        Language.ENGLISH: (
            "Legacy simplified Zepp model; recreate the design to use the two-wire stub"
        ),
        Language.SPANISH: (
            "Modelo Zepp simplificado heredado; recreá el diseño para usar el "
            "stub de dos conductores"
        ),
    },
    "geometry.endfed_return_proxy": {
        Language.ENGLISH: (
            "Installation return is modeled but not drawn; it represents the "
            "coax/mast/earth path, not a physical radial"
        ),
        Language.SPANISH: (
            "El retorno de instalación se modela pero no se dibuja; representa el "
            "camino del coaxil/mástil/tierra, no una radial física"
        ),
    },
    "geometry.endfed_coax_shield": {
        Language.ENGLISH: (
            "Coax shield is a wire approximation of the return path; common-mode "
            "choking and the real cable route are not modeled"
        ),
        Language.SPANISH: (
            "La malla del coaxil es una aproximación de hilo del camino de "
            "retorno; no se modelan el choke de modo común ni el recorrido real "
            "del cable"
        ),
    },
    "geometry.endfed_bend_note": {
        Language.ENGLISH: (
            "The inverted-L bend is a sharp 90° corner; support the corner and keep "
            "the horizontal run clear of nearby objects"
        ),
        Language.SPANISH: (
            "El codo en L invertida es una esquina recta de 90°; soportá la esquina y "
            "mantené el tramo horizontal alejado de objetos cercanos"
        ),
    },
    "geometry.radiator": {
        Language.ENGLISH: "Radiator",
        Language.SPANISH: "Radiador",
    },
    "geometry.stub": {
        Language.ENGLISH: "Stub",
        Language.SPANISH: "Stub",
    },
    "geometry.upper_section": {
        Language.ENGLISH: "upper section",
        Language.SPANISH: "tramo superior",
    },
    "geometry.lower_section": {
        Language.ENGLISH: "lower section",
        Language.SPANISH: "tramo inferior",
    },
    "geometry.left_leg": {
        Language.ENGLISH: "left leg",
        Language.SPANISH: "pierna izquierda",
    },
    "geometry.elevation_summary": {
        Language.ENGLISH: "Height {height} · feed height {feed}",
        Language.SPANISH: "Altura {height} · altura de alimentación {feed}",
    },
    "geometry.elevation_summary_typed": {
        Language.ENGLISH: "{type} · height {height} · feed height {feed}",
        Language.SPANISH: "{type} · altura {height} · altura de alimentación {feed}",
    },
    "geometry.loop_elevation_summary": {
        Language.ENGLISH: "Loop · bottom {bottom} · diameter {diameter}",
        Language.SPANISH: "Lazo · base {bottom} · diámetro {diameter}",
    },
    "geometry.spacing_exaggerated": {
        Language.ENGLISH: "Spacing exaggerated for clarity",
        Language.SPANISH: "Separación exagerada para mayor claridad",
    },
    "geometry.section": {Language.ENGLISH: "Section", Language.SPANISH: "Sección"},
    "geometry.two_conductors": {
        Language.ENGLISH: "2 conductors",
        Language.SPANISH: "2 conductores",
    },
    "geometry.diameter": {Language.ENGLISH: "Diameter", Language.SPANISH: "Diámetro"},
    "geometry.width": {Language.ENGLISH: "Width", Language.SPANISH: "Ancho"},
    "geometry.depth": {Language.ENGLISH: "Depth", Language.SPANISH: "Profundidad"},
    "geometry.inner": {Language.ENGLISH: "inner", Language.SPANISH: "interior"},
    "geometry.outer": {Language.ENGLISH: "outer", Language.SPANISH: "exterior"},
    "geometry.reflector_tip": {
        Language.ENGLISH: "reflector tip",
        Language.SPANISH: "punta del reflector",
    },
    "geometry.driven_tip": {
        Language.ENGLISH: "driven tip",
        Language.SPANISH: "punta del excitado",
    },
    "geometry.reflector_element": {
        Language.ENGLISH: "reflector",
        Language.SPANISH: "reflector",
    },
    "geometry.driven_element": {
        Language.ENGLISH: "driven",
        Language.SPANISH: "excitado",
    },
    "geometry.director_element": {
        Language.ENGLISH: "director",
        Language.SPANISH: "director",
    },
    "geometry.reflector_loop": {
        Language.ENGLISH: "reflector loop",
        Language.SPANISH: "lazo reflector",
    },
    "geometry.driven_loop": {
        Language.ENGLISH: "driven loop",
        Language.SPANISH: "lazo excitado",
    },
    "geometry.director_loop": {
        Language.ENGLISH: "director loop",
        Language.SPANISH: "lazo director",
    },
    "geometry.reflector_spacing": {
        Language.ENGLISH: "reflector spacing",
        Language.SPANISH: "separación del reflector",
    },
    "geometry.director_spacing": {
        Language.ENGLISH: "director spacing",
        Language.SPANISH: "separación del director",
    },
    "geometry.trap_inset_label": {
        Language.ENGLISH: "trap inset",
        Language.SPANISH: "inserción de trampa",
    },
    "geometry.detail_tip": {
        Language.ENGLISH: "tip detail (not to scale)",
        Language.SPANISH: "detalle de puntas (sin escala)",
    },
    "geometry.detail_half": {
        Language.ENGLISH: "left half; symmetric (not to scale)",
        Language.SPANISH: "mitad izquierda; simétrica (sin escala)",
    },
    "geometry.detail_loop": {
        Language.ENGLISH: "driven loop front detail · side {side} (not to scale)",
        Language.SPANISH: "detalle frontal del lazo excitado · lado {side} (sin escala)",
    },
    "geometry.detail_trap": {
        Language.ENGLISH: "trap detail; symmetric (not to scale)",
        Language.SPANISH: "detalle de trampas; simétrico (sin escala)",
    },
    "geometry.top_view": {
        Language.ENGLISH: "top view",
        Language.SPANISH: "vista superior",
    },
    "geometry.equivalent_diameter": {
        Language.ENGLISH: "equivalent diameter",
        Language.SPANISH: "diámetro equivalente",
    },
    "geometry.total_conductor": {
        Language.ENGLISH: "total conductor",
        Language.SPANISH: "conductor total",
    },
    "geometry.elements": {
        Language.ENGLISH: "elements",
        Language.SPANISH: "elementos",
    },
    "geometry.span": {
        Language.ENGLISH: "span",
        Language.SPANISH: "envergadura",
    },
    "geometry.boom_length": {
        Language.ENGLISH: "boom length",
        Language.SPANISH: "longitud del boom",
    },
    "geometry.gap": {Language.ENGLISH: "gap", Language.SPANISH: "brecha"},
    "geometry.traps": {Language.ENGLISH: "traps", Language.SPANISH: "trampas"},
    "geometry.transmission_lines": {
        Language.ENGLISH: "transmission lines: {count}",
        Language.SPANISH: "líneas de transmisión: {count}",
    },
    "geometry.end_height": {
        Language.ENGLISH: "end height",
        Language.SPANISH: "altura del extremo",
    },
    "geometry.feed_height": {
        Language.ENGLISH: "feed height",
        Language.SPANISH: "altura de alimentación",
    },
    "geometry.choke_height": {
        Language.ENGLISH: "choke height",
        Language.SPANISH: "altura del choke",
    },
    "geometry.top_cut": {
        Language.ENGLISH: "top cut",
        Language.SPANISH: "corte superior",
    },
    "geometry.bottom_cut": {
        Language.ENGLISH: "bottom cut",
        Language.SPANISH: "corte inferior",
    },
    "geometry.electrical_tail": {
        Language.ENGLISH: "electrical tail",
        Language.SPANISH: "cola eléctrica",
    },
    "geometry.feed_offset": {
        Language.ENGLISH: "feed offset",
        Language.SPANISH: "desplazamiento de alimentación",
    },
    "geometry.radials": {Language.ENGLISH: "radials", Language.SPANISH: "radiales"},
    "geometry.wires.one": {Language.ENGLISH: "wire", Language.SPANISH: "hilo"},
    "geometry.wires.other": {Language.ENGLISH: "wires", Language.SPANISH: "hilos"},
    "geometry.wire_length": {
        Language.ENGLISH: "wire length",
        Language.SPANISH: "longitud del hilo",
    },
    "geometry.arbitrary_geometry": {
        Language.ENGLISH: "arbitrary geometry · overall dimensions only",
        Language.SPANISH: "geometría arbitraria · solo dimensiones generales",
    },
    "geometry.front_overlap": {
        Language.ENGLISH: "front view: elements overlap; use Plan to see the layout",
        Language.SPANISH: "alzado: los elementos se superponen; use Planta para ver la disposición",
    },
    "geometry.projected_length_note": {
        Language.ENGLISH: (
            "true wire length {length}; the dimension shows the projected {projected}"
        ),
        Language.SPANISH: (
            "longitud real del hilo {length}; la cota muestra la proyección {projected}"
        ),
    },
    "geometry.edge_on": {
        Language.ENGLISH: "top view is edge-on",
        Language.SPANISH: "la vista superior es de canto",
    },
    "geometry.vertical_plane_edge_on": {
        Language.ENGLISH: "top view: vertical plane is edge-on; use Elevation to see the layout",
        Language.SPANISH: "vista superior: el plano vertical está de canto; usá Alzado para ver la disposición",
    },
    "geometry.stacked_yagi_plan_note": {
        Language.ENGLISH: (
            "plan view collapses the stack levels onto each other; use Elevation "
            "to see the level spacing"
        ),
        Language.SPANISH: (
            "la planta superpone los niveles de la pila; usá Alzado para ver la "
            "separación entre niveles"
        ),
    },
    "geometry.horizontal_plane_edge_on": {
        Language.ENGLISH: "elevation: horizontal loop is edge-on; use Plan to see the layout",
        Language.SPANISH: "alzado: el lazo horizontal está de canto; usá Planta para ver la disposición",
    },
    "geometry.top_height": {
        Language.ENGLISH: "top height",
        Language.SPANISH: "altura superior",
    },
    "geometry.element_length": {
        Language.ENGLISH: "Element length",
        Language.SPANISH: "Largo del elemento",
    },
    "geometry.sides_note": {
        Language.ENGLISH: "{sides}-sided polygon shown to scale",
        Language.SPANISH: "polígono de {sides} lados a escala",
    },
    "geometry.detail_gap": {
        Language.ENGLISH: "gap detail (not to scale)",
        Language.SPANISH: "detalle de brecha (fuera de escala)",
    },
    "geometry.detail_spacing": {
        Language.ENGLISH: "spacing detail (not to scale)",
        Language.SPANISH: "detalle de separación (fuera de escala)",
    },
    "geometry.hidden_values": {
        Language.ENGLISH: "Hidden for space: {values}",
        Language.SPANISH: "Ocultas por espacio: {values}",
    },
    "geometry.dimension_hidden": {
        Language.ENGLISH: "1 dimension hidden for space",
        Language.SPANISH: "1 cota oculta por espacio",
    },
    "geometry.dimensions_hidden": {
        Language.ENGLISH: "{count} dimensions hidden for space",
        Language.SPANISH: "{count} cotas ocultas por espacio",
    },
    "geometry.view": {Language.ENGLISH: "View", Language.SPANISH: "Vista"},
    "geometry.view_construction": {
        Language.ENGLISH: "Construction",
        Language.SPANISH: "Construcción",
    },
    "geometry.view_elevation": {Language.ENGLISH: "Elevation", Language.SPANISH: "Alzado"},
    "geometry.view_plan": {Language.ENGLISH: "Plan", Language.SPANISH: "Planta"},
    "geometry.view_3d": {Language.ENGLISH: "3D", Language.SPANISH: "3D"},
    "geometry.link_3d_views": {
        Language.ENGLISH: "Link 3D",
        Language.SPANISH: "Vincular 3D",
    },
    "geometry.3d_summary.one": {
        Language.ENGLISH: "{type} · {count} wire · max height {height}",
        Language.SPANISH: "{type} · {count} hilo · altura máxima {height}",
    },
    "geometry.3d_summary.other": {
        Language.ENGLISH: "{type} · {count} wires · max height {height}",
        Language.SPANISH: "{type} · {count} hilos · altura máxima {height}",
    },
    "geometry.vertical_scale": {
        Language.ENGLISH: "Vertical scale",
        Language.SPANISH: "Escala vertical",
    },
    "geometry.zoom": {Language.ENGLISH: "Zoom", Language.SPANISH: "Zoom"},
    "geometry.zoom_hint": {
        Language.ENGLISH: "Mouse wheel zooms; drag pans; double-click resets.",
        Language.SPANISH: "La rueda hace zoom; arrastrá para desplazar; doble clic restablece.",
    },
    "geometry.vertical_exaggeration": {
        Language.ENGLISH: "vertical x{factor}",
        Language.SPANISH: "vertical x{factor}",
    },
    "geometry.sag_note": {
        Language.ENGLISH: "Sagged wire: {segments} straight segments.",
        Language.SPANISH: "Hilo con flecha: {segments} tramos rectos.",
    },
    "geometry.cobweb_note": {
        Language.ENGLISH: "{band} square side {side} m; nested bands share the feed.",
        Language.SPANISH: "Lado del cuadrado de {band} {side} m; las bandas anidadas comparten la alimentación.",
    },
    "results.create_matching_network": {
        Language.ENGLISH: "Create Project Matching Network...",
        Language.SPANISH: "Crear red de adaptación del proyecto...",
    },
    "results.matching_point_unavailable": {
        Language.ENGLISH: "Raw feed impedance is unavailable for this row.",
        Language.SPANISH: "La impedancia cruda de alimentación no está disponible para esta fila.",
    },
    "band.group_title": {
        Language.ENGLISH: "Band analysis",
        Language.SPANISH: "Análisis por bandas",
    },
    "band.choose": {
        Language.ENGLISH: "Choose analysis bands...",
        Language.SPANISH: "Elegir bandas de análisis...",
    },
    "band.empty": {
        Language.ENGLISH: "Select at least one analysis band.",
        Language.SPANISH: "Seleccioná al menos una banda de análisis.",
    },
    "band.analyze": {
        Language.ENGLISH: "Analyze Bands...",
        Language.SPANISH: "Analizar bandas...",
    },
    "band.size_warning": {
        Language.ENGLISH: (
            "The selected bands and points are estimated at {size:.1f} MB "
            "compressed, above the {limit:.0f} MB warning threshold. Continue?"
        ),
        Language.SPANISH: (
            "Las bandas y puntos seleccionados se estiman en {size:.1f} MB "
            "comprimidos, por encima del umbral de aviso de {limit:.0f} MB. "
            "¿Continuar?"
        ),
    },
    "band.size_too_large": {
        Language.ENGLISH: (
            "The selected bands and points are estimated at {size:.1f} MB "
            "compressed, above the {limit:.0f} MB project limit. Reduce the "
            "points per band or the number of bands."
        ),
        Language.SPANISH: (
            "Las bandas y puntos seleccionados se estiman en {size:.1f} MB "
            "comprimidos, por encima del límite de proyecto de {limit:.0f} MB. "
            "Reducí los puntos por banda o la cantidad de bandas."
        ),
    },
    "band.dialog_title": {
        Language.ENGLISH: "Band analysis",
        Language.SPANISH: "Análisis por bandas",
    },
    "band.preset": {Language.ENGLISH: "Preset", Language.SPANISH: "Preajuste"},
    "band.workers": {
        Language.ENGLISH: "Parallel workers",
        Language.SPANISH: "Workers paralelos",
    },
    "band.workers_hint": {
        Language.ENGLISH: (
            "Analyze independent bands in parallel. Each worker launches a "
            "separate solver process; more workers reduce wall time but use more "
            "CPU and memory. Use 1 for large models or limited memory."
        ),
        Language.SPANISH: (
            "Analizá bandas independientes en paralelo. Cada worker lanza un "
            "proceso del solver separado; más workers reducen el tiempo pero usan "
            "más CPU y memoria. Usá 1 para modelos grandes o memoria limitada."
        ),
    },
    "band.preset.default": {
        Language.ENGLISH: "Family default",
        Language.SPANISH: "Predeterminado de la familia",
    },
    "band.preset.current": {
        Language.ENGLISH: "Current band",
        Language.SPANISH: "Banda actual",
    },
    "band.preset.40_20_10": {
        Language.ENGLISH: "40 / 20 / 10 m",
        Language.SPANISH: "40 / 20 / 10 m",
    },
    "band.preset.80_10": {
        Language.ENGLISH: "80-10 m",
        Language.SPANISH: "80-10 m",
    },
    "band.preset.all": {
        Language.ENGLISH: "All bands",
        Language.SPANISH: "Todas las bandas",
    },
    "band.preset.custom": {
        Language.ENGLISH: "Custom",
        Language.SPANISH: "Personalizado",
    },
    "band.table.band": {Language.ENGLISH: "Band", Language.SPANISH: "Banda"},
    "band.table.range": {
        Language.ENGLISH: "Range (MHz)",
        Language.SPANISH: "Rango (MHz)",
    },
    "band.table.points": {Language.ENGLISH: "Points", Language.SPANISH: "Puntos"},
    "band.table.best_swr": {
        Language.ENGLISH: "Best SWR",
        Language.SPANISH: "Mejor ROE",
    },
    "band.table.at_frequency": {
        Language.ENGLISH: "At frequency",
        Language.SPANISH: "En frecuencia",
    },
    "band.table.gain": {Language.ENGLISH: "Gain", Language.SPANISH: "Ganancia"},
    "band.table.takeoff": {
        Language.ENGLISH: "Takeoff",
        Language.SPANISH: "Disparo",
    },
    "band.table.efficiency": {
        Language.ENGLISH: "Efficiency",
        Language.SPANISH: "Eficiencia",
    },
    "band.table.status": {Language.ENGLISH: "Status", Language.SPANISH: "Estado"},
    "band.selected": {
        Language.ENGLISH: "Bands: {bands}",
        Language.SPANISH: "Bandas: {bands}",
    },
    "band.no_selection": {
        Language.ENGLISH: "No bands selected",
        Language.SPANISH: "Sin bandas seleccionadas",
    },
    "band.none_selected": {
        Language.ENGLISH: "Select at least one band.",
        Language.SPANISH: "Seleccioná al menos una banda.",
    },
    "band.evidence.published": {
        Language.ENGLISH: "Evidence: published reference",
        Language.SPANISH: "Evidencia: referencia publicada",
    },
    "band.evidence.heuristic": {
        Language.ENGLISH: "Evidence: heuristic starting point",
        Language.SPANISH: "Evidencia: punto de partida heurístico",
    },
    "band.evidence.tunable": {
        Language.ENGLISH: "Evidence: tuner-assisted starting point",
        Language.SPANISH: "Evidencia: punto de partida con sintonizador",
    },
    "band.evidence.broadband": {
        Language.ENGLISH: "Evidence: broadband design",
        Language.SPANISH: "Evidencia: diseño de banda ancha",
    },
    "band.evidence.current": {
        Language.ENGLISH: "Evidence: current design band only",
        Language.SPANISH: "Evidencia: solo la banda actual del diseño",
    },
    "band.note.g5rv": {
        Language.ENGLISH: "Published G5RV coverage. WARC bands may require a tuner.",
        Language.SPANISH: "Cobertura publicada del G5RV. Las bandas WARC pueden requerir sintonizador.",
    },
    "band.note.zepp": {
        Language.ENGLISH: (
            "Odd-harmonic analysis plan for the 3/4-wave Zepp; the stub balance "
            "degrades on even harmonics. Tune each band and use a 1:1 choke at "
            "the transmitter end."
        ),
        Language.SPANISH: (
            "Plan de análisis por armónicos impares para el Zepp de 3/4 de onda; "
            "el balance del stub se degrada en armónicos pares. Ajustá cada banda "
            "y usá un choque 1:1 en el extremo del transmisor."
        ),
    },
    "band.note.zs6bkw": {
        Language.ENGLISH: (
            "Cebik/W4RNL no-ATU bands: 40, 20, 17, 12, and 10 m. "
            "80, 30, and 15 m are poor matches without a tuner."
        ),
        Language.SPANISH: (
            "Bandas sin sintonizador según Cebik/W4RNL: 40, 20, 17, 12 y 10 m. "
            "80, 30 y 15 m presentan malas adaptaciones sin sintonizador."
        ),
    },
    "band.note.ocfd": {
        Language.ENGLISH: "Harmonically related bands; verify them with the feed arrangement.",
        Language.SPANISH: "Bandas relacionadas por armónicos; verificarlas con la alimentación.",
    },
    "band.note.endfed": {
        Language.ENGLISH: "Starting point; the transformer and counterpoise determine coverage.",
        Language.SPANISH: "Punto de partida; el transformador y el contrapeso determinan la cobertura.",
    },
    "band.note.endfed_loaded_80_10": {
        Language.ENGLISH: (
            "Published 80-10 m starting point; the loading coil, matching unit, "
            "and installation determine the actual coverage."
        ),
        Language.SPANISH: (
            "Punto de partida publicado para 80-10 m; la bobina de carga, la "
            "unidad de adaptación y la instalación determinan la cobertura real."
        ),
    },
    "band.note.endfed_loaded_40_10": {
        Language.ENGLISH: (
            "Published 40-20-10 m starting point; the loading coil, matching "
            "unit, and installation determine the actual coverage."
        ),
        Language.SPANISH: (
            "Punto de partida publicado para 40-20-10 m; la bobina de carga, la "
            "unidad de adaptación y la instalación determinan la cobertura real."
        ),
    },
    "band.note.random_wire": {
        Language.ENGLISH: "Non-resonant wire; an external tuner is required.",
        Language.SPANISH: "Hilo no resonante; se requiere un sintonizador externo.",
    },
    "band.note.sloper": {
        Language.ENGLISH: "End-fed sloper geometry; coverage depends on the transformer and tuner.",
        Language.SPANISH: "Geometría sloper alimentada en el extremo; la cobertura depende del transformador y el sintonizador.",
    },
    "band.note.fan": {
        Language.ENGLISH: "Bands derived from element lengths; elements interact.",
        Language.SPANISH: "Bandas derivadas de las longitudes de los elementos; los elementos interactúan.",
    },
    "band.note.trap": {
        Language.ENGLISH: "The low and high trap-dipole design frequencies.",
        Language.SPANISH: "Las frecuencias de diseño baja y alta del dipolo con trampas.",
    },
    "band.note.t2fd": {
        Language.ENGLISH: "Broadband terminated antenna; not a set of narrow resonances.",
        Language.SPANISH: "Antena terminada de banda ancha; no es un conjunto de resonancias estrechas.",
    },
    "band.note.doublet": {
        Language.ENGLISH: "High-impedance/open-wire feed line; a tuner is required.",
        Language.SPANISH: "Línea de alimentación de alta impedancia o hilo abierto; se requiere sintonizador.",
    },
    "band.note.current": {
        Language.ENGLISH: "Current band only; select more bands manually if needed.",
        Language.SPANISH: "Solo la banda actual; seleccioná más bandas manualmente si hace falta.",
    },
    "band.note.biquad": {
        Language.ENGLISH: "Current band only; the biquad is a broadband starting point, not a validated multiband design.",
        Language.SPANISH: "Solo la banda actual; el biquad es un punto de partida de banda ancha, no un diseño multibanda validado.",
    },
    "band.note.beverage": {
        Language.ENGLISH: "Current band only; the Beverage is a receiving starting point with low gain.",
        Language.SPANISH: "Solo la banda actual; la Beverage es un punto de partida de recepción con ganancia baja.",
    },
    "band.note.loaded_dipole": {
        Language.ENGLISH: "Current band only; the loaded/linked dipole is a monoband starting point.",
        Language.SPANISH: "Solo la banda actual; el dipolo cargado/enlazado es un punto de partida monobanda.",
    },
    "band.note.phased_vertical": {
        Language.ENGLISH: (
            "Current band only; the phased vertical array is a narrowband "
            "starting point and its combining network is ideal."
        ),
        Language.SPANISH: (
            "Solo la banda actual; el arreglo vertical en fase es un punto de "
            "partida de banda angosta y su red combinadora es ideal."
        ),
    },
    "band.note.quad_beam": {
        Language.ENGLISH: (
            "Current band only; the quad beam is a narrowband starting point "
            "with heuristic loop and spacing dimensions."
        ),
        Language.SPANISH: (
            "Solo la banda actual; el beam cuádruple es un punto de partida de "
            "banda angosta con dimensiones heurísticas de lazo y separación."
        ),
    },
    "band.note.discone": {
        Language.ENGLISH: (
            "Heuristic broadband plan from 0.5x to 1.5x the design frequency; "
            "the radial-wire surfaces are approximate."
        ),
        Language.SPANISH: (
            "Plan de banda ancha heurístico de 0,5x a 1,5x la frecuencia de "
            "diseño; las superficies de hilos radiales son aproximadas."
        ),
    },
    "band.note.trap_yagi": {
        Language.ENGLISH: (
            "Two-band starting plan from the trap design frequencies; trap loss "
            "and the installed bandwidth are not validated."
        ),
        Language.SPANISH: (
            "Plan de partida de dos bandas a partir de las frecuencias de diseño "
            "de las trampas; no están validadas las pérdidas de las trampas ni el "
            "ancho de banda instalado."
        ),
    },
    "band.note.cobweb": {
        Language.ENGLISH: (
            "Published G3TXQ 20/17/15/12/10 m plan; the common harness and ideal "
            "4:1 transformer are installation approximations."
        ),
        Language.SPANISH: (
            "Plan G3TXQ publicado de 20/17/15/12/10 m; el arnés común y el "
            "transformador 4:1 ideal son aproximaciones de instalación."
        ),
    },
    "band.note.hexbeam": {
        Language.ENGLISH: (
            "The design's bands; one driven band per analysis, with the other bands passive."
        ),
        Language.SPANISH: (
            "Las bandas del diseño; una banda excitada por análisis y las demás pasivas."
        ),
    },
    "measurement.details_title": {
        Language.ENGLISH: "Measurement Details",
        Language.SPANISH: "Detalles de la medición",
    },
    "measurement.name": {
        Language.ENGLISH: "Name",
        Language.SPANISH: "Nombre",
    },
    "measurement.calibration": {
        Language.ENGLISH: "Calibration",
        Language.SPANISH: "Calibración",
    },
    "measurement.reference_plane": {
        Language.ENGLISH: "Reference plane",
        Language.SPANISH: "Plano de referencia",
    },
    "measurement.feed_line": {
        Language.ENGLISH: "Feed line / accessories",
        Language.SPANISH: "Línea de alimentación / accesorios",
    },
    "measurement.notes": {
        Language.ENGLISH: "Notes",
        Language.SPANISH: "Notas",
    },
    "measurement.notes_hint": {
        Language.ENGLISH: "Optional measurement conditions or notes.",
        Language.SPANISH: "Condiciones o notas opcionales de la medición.",
    },
    "measurement.calibration_value": {
        Language.ENGLISH: "Calibration: {value}",
        Language.SPANISH: "Calibración: {value}",
    },
    "measurement.reference_plane_value": {
        Language.ENGLISH: "Reference plane: {value}",
        Language.SPANISH: "Plano de referencia: {value}",
    },
    "measurement.feed_line_value": {
        Language.ENGLISH: "Feed line: {value}",
        Language.SPANISH: "Línea: {value}",
    },
    "measurement.notes_value": {
        Language.ENGLISH: "Notes: {value}",
        Language.SPANISH: "Notas: {value}",
    },
    "measurement.source_value": {
        Language.ENGLISH: "Source: {value}",
        Language.SPANISH: "Origen: {value}",
    },
    "measurement.select": {
        Language.ENGLISH: "Measurement",
        Language.SPANISH: "Medición",
    },
    "measurement.edit": {
        Language.ENGLISH: "Edit...",
        Language.SPANISH: "Editar...",
    },
    "measurement.delete": {
        Language.ENGLISH: "Delete",
        Language.SPANISH: "Eliminar",
    },
    "measurement.delete_title": {
        Language.ENGLISH: "Delete measurement",
        Language.SPANISH: "Eliminar medición",
    },
    "measurement.delete_confirm": {
        Language.ENGLISH: "Delete measurement '{name}'? This cannot be undone.",
        Language.SPANISH: "¿Eliminar la medición '{name}'? No se puede deshacer.",
    },
    "measurement.session": {
        Language.ENGLISH: "Session",
        Language.SPANISH: "Sesión",
    },
    "measurement.session_unassigned": {
        Language.ENGLISH: "Unassigned",
        Language.SPANISH: "Sin sesión",
    },
    "measurement.session_value": {
        Language.ENGLISH: "Session: {value}",
        Language.SPANISH: "Sesión: {value}",
    },
    "measurement.sessions": {
        Language.ENGLISH: "Sessions...",
        Language.SPANISH: "Sesiones...",
    },
    "measurement.compare": {
        Language.ENGLISH: "Compare...",
        Language.SPANISH: "Comparar...",
    },
    "measurement.tune": {
        Language.ENGLISH: "Tune...",
        Language.SPANISH: "Ajustar...",
    },
    "measurement.session_title": {
        Language.ENGLISH: "Measurement session",
        Language.SPANISH: "Sesión de medición",
    },
    "measurement.session_name": {
        Language.ENGLISH: "Session name",
        Language.SPANISH: "Nombre de la sesión",
    },
    "measurement.session_name_required": {
        Language.ENGLISH: "Enter a session name.",
        Language.SPANISH: "Ingresá un nombre de sesión.",
    },
    "measurement.session_date": {
        Language.ENGLISH: "Date and time",
        Language.SPANISH: "Fecha y hora",
    },
    "measurement.session_design": {
        Language.ENGLISH: "Design",
        Language.SPANISH: "Diseño",
    },
    "measurement.session_location": {
        Language.ENGLISH: "Location",
        Language.SPANISH: "Ubicación",
    },
    "measurement.session_conditions": {
        Language.ENGLISH: "Conditions",
        Language.SPANISH: "Condiciones",
    },
    "measurement.session_notes": {
        Language.ENGLISH: "Notes",
        Language.SPANISH: "Notas",
    },
    "measurement.session_no_design": {
        Language.ENGLISH: "Project (all designs)",
        Language.SPANISH: "Proyecto (todos los diseños)",
    },
    "measurement.sessions_title": {
        Language.ENGLISH: "Measurement sessions",
        Language.SPANISH: "Sesiones de medición",
    },
    "measurement.sessions_timeline": {
        Language.ENGLISH: (
            "Timeline · newest sessions first. Select a session to see its measurements."
        ),
        Language.SPANISH: (
            "Línea de tiempo · sesiones más nuevas primero. Seleccioná una sesión "
            "para ver sus mediciones."
        ),
    },
    "measurement.sessions_measurements": {
        Language.ENGLISH: "Measurements in the selected session",
        Language.SPANISH: "Mediciones de la sesión seleccionada",
    },
    "measurement.sessions_unassigned": {
        Language.ENGLISH: "Unassigned measurements",
        Language.SPANISH: "Mediciones sin sesión",
    },
    "measurement.sessions_unassigned_hint": {
        Language.ENGLISH: ("Measurements without a session. Edit a measurement to assign it."),
        Language.SPANISH: ("Mediciones sin sesión. Editá una medición para asignarla."),
    },
    "measurement.sessions_count": {
        Language.ENGLISH: "Measurements",
        Language.SPANISH: "Mediciones",
    },
    "measurement.session_new": {
        Language.ENGLISH: "New session...",
        Language.SPANISH: "Nueva sesión...",
    },
    "measurement.session_edit": {
        Language.ENGLISH: "Edit session...",
        Language.SPANISH: "Editar sesión...",
    },
    "measurement.session_delete": {
        Language.ENGLISH: "Delete session",
        Language.SPANISH: "Eliminar sesión",
    },
    "measurement.session_delete_title": {
        Language.ENGLISH: "Delete measurement session",
        Language.SPANISH: "Eliminar sesión de medición",
    },
    "measurement.session_delete_confirm": {
        Language.ENGLISH: (
            "Delete session '{name}'? Its measurements are kept and become unassigned."
        ),
        Language.SPANISH: (
            "¿Eliminar la sesión '{name}'? Sus mediciones se conservan y quedan sin sesión."
        ),
    },
    "measurement.sessions_edit_measurement": {
        Language.ENGLISH: "Edit measurement...",
        Language.SPANISH: "Editar medición...",
    },
    "measurement.sessions_compare": {
        Language.ENGLISH: "Compare measurements...",
        Language.SPANISH: "Comparar mediciones...",
    },
    "measurement.points": {
        Language.ENGLISH: "Points",
        Language.SPANISH: "Puntos",
    },
    "measurement.reference": {
        Language.ENGLISH: "Reference",
        Language.SPANISH: "Referencia",
    },
    "measurement.source": {
        Language.ENGLISH: "Source",
        Language.SPANISH: "Origen",
    },
    "measurement.before_after_title": {
        Language.ENGLISH: "Measurement before / after",
        Language.SPANISH: "Medición antes / después",
    },
    "measurement.before_after_summary": {
        Language.ENGLISH: (
            "Compared {count} points · mean |ΔZ| {mean} Ω · max {maximum} Ω · "
            "mean SWR {before} → {after}"
        ),
        Language.SPANISH: (
            "Comparados {count} puntos · |ΔZ| medio {mean} Ω · máximo {maximum} Ω · "
            "ROE media {before} → {after}"
        ),
    },
    "measurement.before_after_no_overlap": {
        Language.ENGLISH: ("No overlapping frequency range between the selected measurements."),
        Language.SPANISH: (
            "No hay un rango de frecuencia superpuesto entre las mediciones seleccionadas."
        ),
    },
    "measurement.comparison_unavailable": {
        Language.ENGLISH: "Select two measurements.",
        Language.SPANISH: "Seleccioná dos mediciones.",
    },
    "measurement.comparison_need_two": {
        Language.ENGLISH: ("Import or record at least two measurements to compare."),
        Language.SPANISH: ("Importá o registrá al menos dos mediciones para comparar."),
    },
    "measurement.comparison_conditions": {
        Language.ENGLISH: ("Conditions differ: {fields}. Treat the comparison as indicative."),
        Language.SPANISH: (
            "Las condiciones difieren: {fields}. Tomá la comparación como indicativa."
        ),
    },
    "measurement.comparison_resonance_before": {
        Language.ENGLISH: "Resonance before: {value}",
        Language.SPANISH: "Resonancia antes: {value}",
    },
    "measurement.comparison_resonance_after": {
        Language.ENGLISH: "Resonance after: {value}",
        Language.SPANISH: "Resonancia después: {value}",
    },
    "measurement.comparison_resonance_shift": {
        Language.ENGLISH: "Shift: {value} kHz",
        Language.SPANISH: "Desplazamiento: {value} kHz",
    },
    "measurement.comparison_before": {
        Language.ENGLISH: "Before",
        Language.SPANISH: "Antes",
    },
    "measurement.comparison_after": {
        Language.ENGLISH: "After",
        Language.SPANISH: "Después",
    },
    "measurement.comparison_reference": {
        Language.ENGLISH: "Comparison SWR reference",
        Language.SPANISH: "Referencia de ROE para comparar",
    },
    "measurement.frequency_mhz": {
        Language.ENGLISH: "Frequency (MHz)",
        Language.SPANISH: "Frecuencia (MHz)",
    },
    "measurement.comparison_before_r": {
        Language.ENGLISH: "Before R (Ω)",
        Language.SPANISH: "R antes (Ω)",
    },
    "measurement.comparison_before_x": {
        Language.ENGLISH: "Before X (Ω)",
        Language.SPANISH: "X antes (Ω)",
    },
    "measurement.comparison_before_swr": {
        Language.ENGLISH: "Before SWR",
        Language.SPANISH: "ROE antes",
    },
    "measurement.comparison_after_r": {
        Language.ENGLISH: "After R (Ω)",
        Language.SPANISH: "R después (Ω)",
    },
    "measurement.comparison_after_x": {
        Language.ENGLISH: "After X (Ω)",
        Language.SPANISH: "X después (Ω)",
    },
    "measurement.comparison_after_swr": {
        Language.ENGLISH: "After SWR",
        Language.SPANISH: "ROE después",
    },
    "measurement.comparison_delta_z": {
        Language.ENGLISH: "Δ|Z| (Ω)",
        Language.SPANISH: "Δ|Z| (Ω)",
    },
    "measurement.comparison_delta_swr": {
        Language.ENGLISH: "ΔSWR",
        Language.SPANISH: "ΔROE",
    },
    "measurement.uncertainty.title": {
        Language.ENGLISH: "Measurement uncertainty",
        Language.SPANISH: "Incertidumbre de la medición",
    },
    "measurement.uncertainty.level.documented": {
        Language.ENGLISH: "Documented",
        Language.SPANISH: "Documentada",
    },
    "measurement.uncertainty.level.partial": {
        Language.ENGLISH: "Partially documented",
        Language.SPANISH: "Parcialmente documentada",
    },
    "measurement.uncertainty.level.limited": {
        Language.ENGLISH: "Limited documentation",
        Language.SPANISH: "Documentación limitada",
    },
    "measurement.uncertainty.level_label": {
        Language.ENGLISH: "Documentation: {level}",
        Language.SPANISH: "Documentación: {level}",
    },
    "measurement.uncertainty.calibration_value": {
        Language.ENGLISH: "Calibration: {value}",
        Language.SPANISH: "Calibración: {value}",
    },
    "measurement.uncertainty.calibration_missing": {
        Language.ENGLISH: "Calibration: not specified",
        Language.SPANISH: "Calibración: no especificada",
    },
    "measurement.uncertainty.calibration_uncertain": {
        Language.ENGLISH: "Calibration: {value} (method not recognized)",
        Language.SPANISH: "Calibración: {value} (método no reconocido)",
    },
    "measurement.uncertainty.reference_plane_value": {
        Language.ENGLISH: "Reference plane: {value}",
        Language.SPANISH: "Plano de referencia: {value}",
    },
    "measurement.uncertainty.reference_plane_missing": {
        Language.ENGLISH: "Reference plane: not specified",
        Language.SPANISH: "Plano de referencia: no especificado",
    },
    "measurement.uncertainty.feed_line_value": {
        Language.ENGLISH: "Feed line/accessories: {value}",
        Language.SPANISH: "Línea de alimentación/accesorios: {value}",
    },
    "measurement.uncertainty.feed_line_missing": {
        Language.ENGLISH: "Feed line/accessories: not specified",
        Language.SPANISH: "Línea de alimentación/accesorios: no especificados",
    },
    "measurement.uncertainty.conditions_value": {
        Language.ENGLISH: "Conditions: {value}",
        Language.SPANISH: "Condiciones: {value}",
    },
    "measurement.uncertainty.conditions_missing": {
        Language.ENGLISH: "Conditions: no session conditions recorded",
        Language.SPANISH: "Condiciones: no se registraron condiciones de sesión",
    },
    "measurement.uncertainty.points_value": {
        Language.ENGLISH: ("Points: {count} · {start} - {stop} MHz · max spacing {gap} kHz"),
        Language.SPANISH: ("Puntos: {count} · {start} - {stop} MHz · separación máxima {gap} kHz"),
    },
    "measurement.uncertainty.reference_impedance_value": {
        Language.ENGLISH: "Measurement reference impedance: {value} Ω",
        Language.SPANISH: "Impedancia de referencia de la medición: {value} Ω",
    },
    "measurement.uncertainty.resonance_none": {
        Language.ENGLISH: "Resonance: none in the sweep",
        Language.SPANISH: "Resonancia: ninguna en el barrido",
    },
    "measurement.uncertainty.resonance_one": {
        Language.ENGLISH: "Resonance: {frequency} MHz",
        Language.SPANISH: "Resonancia: {frequency} MHz",
    },
    "measurement.uncertainty.resonance_multiple": {
        Language.ENGLISH: "Resonances ({count}): {frequencies} MHz",
        Language.SPANISH: "Resonancias ({count}): {frequencies} MHz",
    },
    "measurement.uncertainty.comparison_unavailable": {
        Language.ENGLISH: "Simulated comparison: no simulation result",
        Language.SPANISH: "Comparación simulada: no hay resultado de simulación",
    },
    "measurement.uncertainty.comparison_value": {
        Language.ENGLISH: (
            "Simulated comparison: {compared}/{total} measured points inside the "
            "simulated range ({coverage}%)"
        ),
        Language.SPANISH: (
            "Comparación simulada: {compared}/{total} puntos medidos dentro del "
            "rango simulado ({coverage}%)"
        ),
    },
    "measurement.uncertainty.simulation_spacing_value": {
        Language.ENGLISH: "Simulated spacing: max {gap} kHz",
        Language.SPANISH: "Separación simulada: máxima {gap} kHz",
    },
    "measurement.uncertainty.simulation_single": {
        Language.ENGLISH: "Simulated sweep: single frequency",
        Language.SPANISH: "Barrido simulado: una sola frecuencia",
    },
    "measurement.uncertainty.warnings_none": {
        Language.ENGLISH: (
            "No missing documentation fields were found; the remaining limits are "
            "physical and calibration-related."
        ),
        Language.SPANISH: (
            "No se encontraron campos de documentación faltantes; los límites "
            "restantes son físicos y de calibración."
        ),
    },
    "measurement.uncertainty.disclaimer": {
        Language.ENGLISH: (
            "This card summarizes documentation and comparison coverage. It is not "
            "a calibrated uncertainty budget and does not assign ±Ω or ±dB values. "
            "Use a calibrated VNA, a known reference plane, and repeat measurements "
            "where possible."
        ),
        Language.SPANISH: (
            "Esta tarjeta resume la documentación y la cobertura de comparación. No "
            "es un presupuesto de incertidumbre calibrado y no asigna valores ±Ω ni "
            "±dB. Usá un VNA calibrado, un plano de referencia conocido y repetí "
            "mediciones cuando sea posible."
        ),
    },
    "measurement.uncertainty.warning.calibration_missing": {
        Language.ENGLISH: (
            "Calibration is not specified; measured impedance may include instrument "
            "and fixture errors."
        ),
        Language.SPANISH: (
            "No se especificó la calibración; la impedancia medida puede incluir "
            "errores del instrumento y del fixture."
        ),
    },
    "measurement.uncertainty.warning.calibration_unverified": {
        Language.ENGLISH: (
            "The calibration method is not recognized; verify that it applies to this measurement."
        ),
        Language.SPANISH: (
            "No se reconoce el método de calibración; verificá que se aplique a esta medición."
        ),
    },
    "measurement.uncertainty.warning.reference_plane_missing": {
        Language.ENGLISH: (
            "The reference plane is not specified; a reference-plane offset shifts "
            "impedance and SWR."
        ),
        Language.SPANISH: (
            "No se especificó el plano de referencia; un desplazamiento del plano "
            "cambia la impedancia y la ROE."
        ),
    },
    "measurement.uncertainty.warning.feed_line_missing": {
        Language.ENGLISH: (
            "Feed line and accessories are not specified; they transform impedance and add loss."
        ),
        Language.SPANISH: (
            "No se especificaron la línea ni los accesorios; transforman la impedancia "
            "y agregan pérdidas."
        ),
    },
    "measurement.uncertainty.warning.conditions_missing": {
        Language.ENGLISH: (
            "No session conditions are recorded; ground, height, weather, and nearby "
            "objects are unknown."
        ),
        Language.SPANISH: (
            "No hay condiciones de sesión registradas; se desconocen suelo, altura, "
            "clima y objetos cercanos."
        ),
    },
    "measurement.uncertainty.warning.no_resonance": {
        Language.ENGLISH: (
            "No resonance is present in the measured sweep; resonance comparison is unavailable."
        ),
        Language.SPANISH: (
            "No hay resonancia en el barrido medido; la comparación de resonancia no "
            "está disponible."
        ),
    },
    "measurement.uncertainty.warning.multiple_resonances": {
        Language.ENGLISH: (
            "The sweep contains multiple resonances; identify the one for the operating band."
        ),
        Language.SPANISH: (
            "El barrido contiene varias resonancias; identificá la de la banda de operación."
        ),
    },
    "measurement.uncertainty.warning.no_comparison": {
        Language.ENGLISH: (
            "No measured points fall inside the simulated frequency range; measured "
            "and simulated results cannot be compared."
        ),
        Language.SPANISH: (
            "Ningún punto medido cae dentro del rango simulado; no se pueden comparar "
            "los resultados medidos y simulados."
        ),
    },
    "measurement.uncertainty.warning.partial_comparison": {
        Language.ENGLISH: (
            "Less than half of the measured points overlap the simulated range; the "
            "comparison is partial."
        ),
        Language.SPANISH: (
            "Menos de la mitad de los puntos medidos se superponen con el rango "
            "simulado; la comparación es parcial."
        ),
    },
    "journal.title": {
        Language.ENGLISH: "Project journal",
        Language.SPANISH: "Bitácora del proyecto",
    },
    "journal.timeline": {
        Language.ENGLISH: (
            "Journal timeline · {count} entries · {snapshots} with design snapshots"
        ),
        Language.SPANISH: (
            "Línea de tiempo · {count} entradas · {snapshots} con instantáneas de diseño"
        ),
    },
    "journal.date": {
        Language.ENGLISH: "Date (UTC)",
        Language.SPANISH: "Fecha (UTC)",
    },
    "journal.kind_column": {
        Language.ENGLISH: "Kind",
        Language.SPANISH: "Tipo",
    },
    "journal.title_column": {
        Language.ENGLISH: "Title",
        Language.SPANISH: "Título",
    },
    "journal.design": {
        Language.ENGLISH: "Design",
        Language.SPANISH: "Diseño",
    },
    "journal.images": {
        Language.ENGLISH: "Images",
        Language.SPANISH: "Imágenes",
    },
    "journal.snapshot": {
        Language.ENGLISH: "Snapshot",
        Language.SPANISH: "Instantánea",
    },
    "journal.snapshot_available": {
        Language.ENGLISH: "Captured · {name}",
        Language.SPANISH: "Capturada · {name}",
    },
    "journal.details_meta": {
        Language.ENGLISH: "{date} · {kind} · {design}",
        Language.SPANISH: "{date} · {kind} · {design}",
    },
    "journal.no_design": {
        Language.ENGLISH: "No design",
        Language.SPANISH: "Sin diseño",
    },
    "journal.no_notes": {
        Language.ENGLISH: "No notes.",
        Language.SPANISH: "Sin notas.",
    },
    "journal.empty": {
        Language.ENGLISH: (
            "No journal entries yet. Add an entry to record decisions, as-built changes, "
            "photos, or measurements."
        ),
        Language.SPANISH: (
            "Todavía no hay entradas. Agregá una para registrar decisiones, cambios "
            "as-built, fotos o mediciones."
        ),
    },
    "journal.new": {
        Language.ENGLISH: "New entry",
        Language.SPANISH: "Nueva entrada",
    },
    "journal.edit": {
        Language.ENGLISH: "Edit entry",
        Language.SPANISH: "Editar entrada",
    },
    "journal.delete": {
        Language.ENGLISH: "Delete entry",
        Language.SPANISH: "Eliminar entrada",
    },
    "journal.compare": {
        Language.ENGLISH: "Compare versions...",
        Language.SPANISH: "Comparar versiones...",
    },
    "journal.delete_title": {
        Language.ENGLISH: "Delete journal entry",
        Language.SPANISH: "Eliminar entrada de la bitácora",
    },
    "journal.delete_confirm": {
        Language.ENGLISH: (
            "Delete “{title}”? Project undo can still restore it while the session is open."
        ),
        Language.SPANISH: (
            "¿Eliminar “{title}”? Deshacer el proyecto todavía puede restaurarla mientras "
            "la sesión esté abierta."
        ),
    },
    "journal.current_design": {
        Language.ENGLISH: "Current design — {name}",
        Language.SPANISH: "Diseño actual — {name}",
    },
    "journal.preview_hint": {
        Language.ENGLISH: "Select an image reference to preview it.",
        Language.SPANISH: "Seleccioná una referencia de imagen para previsualizarla.",
    },
    "journal.preview_unavailable": {
        Language.ENGLISH: "Preview unavailable or file not found.",
        Language.SPANISH: "Vista previa no disponible o archivo no encontrado.",
    },
    "journal.entry_title": {
        Language.ENGLISH: "Journal entry",
        Language.SPANISH: "Entrada de la bitácora",
    },
    "journal.field.title": {
        Language.ENGLISH: "Title",
        Language.SPANISH: "Título",
    },
    "journal.field.date": {
        Language.ENGLISH: "Date (UTC)",
        Language.SPANISH: "Fecha (UTC)",
    },
    "journal.field.kind": {
        Language.ENGLISH: "Kind",
        Language.SPANISH: "Tipo",
    },
    "journal.field.design": {
        Language.ENGLISH: "Linked design",
        Language.SPANISH: "Diseño vinculado",
    },
    "journal.field.body": {
        Language.ENGLISH: "Notes",
        Language.SPANISH: "Notas",
    },
    "journal.field.images": {
        Language.ENGLISH: "Image references",
        Language.SPANISH: "Referencias de imágenes",
    },
    "journal.capture_snapshot": {
        Language.ENGLISH: "Capture a design snapshot for version comparison",
        Language.SPANISH: "Capturar una instantánea del diseño para comparar versiones",
    },
    "journal.snapshot_stored": {
        Language.ENGLISH: (
            "Stored snapshot of {name} ({rows} rows). Editing this entry does not recapture it."
        ),
        Language.SPANISH: (
            "Instantánea guardada de {name} ({rows} filas). Editar esta entrada no la "
            "vuelve a capturar."
        ),
    },
    "journal.title_required": {
        Language.ENGLISH: "Enter a title for the journal entry.",
        Language.SPANISH: "Ingresá un título para la entrada.",
    },
    "journal.images_limit": {
        Language.ENGLISH: "A journal entry supports at most {maximum} image references.",
        Language.SPANISH: "Una entrada admite como máximo {maximum} referencias de imágenes.",
    },
    "journal.image_add": {
        Language.ENGLISH: "Add images...",
        Language.SPANISH: "Agregar imágenes...",
    },
    "journal.image_remove": {
        Language.ENGLISH: "Remove",
        Language.SPANISH: "Quitar",
    },
    "journal.image_open": {
        Language.ENGLISH: "Open",
        Language.SPANISH: "Abrir",
    },
    "journal.image_choose": {
        Language.ENGLISH: "Add image references",
        Language.SPANISH: "Agregar referencias de imágenes",
    },
    "journal.image_filter": {
        Language.ENGLISH: "Images (*.png *.jpg *.jpeg *.webp *.bmp)",
        Language.SPANISH: "Imágenes (*.png *.jpg *.jpeg *.webp *.bmp)",
    },
    "journal.image_missing": {
        Language.ENGLISH: "File not found: {path}",
        Language.SPANISH: "Archivo no encontrado: {path}",
    },
    "journal.kind.note": {
        Language.ENGLISH: "Note",
        Language.SPANISH: "Nota",
    },
    "journal.kind.decision": {
        Language.ENGLISH: "Decision",
        Language.SPANISH: "Decisión",
    },
    "journal.kind.as_built": {
        Language.ENGLISH: "As built",
        Language.SPANISH: "As-built",
    },
    "journal.kind.measurement": {
        Language.ENGLISH: "Measurement",
        Language.SPANISH: "Medición",
    },
    "journal.kind.tuning": {
        Language.ENGLISH: "Tuning",
        Language.SPANISH: "Ajuste",
    },
    "journal.kind.photo": {
        Language.ENGLISH: "Photo",
        Language.SPANISH: "Foto",
    },
    "journal.kind.other": {
        Language.ENGLISH: "Other",
        Language.SPANISH: "Otro",
    },
    "journal.comparison.title": {
        Language.ENGLISH: "Compare design versions",
        Language.SPANISH: "Comparar versiones de diseño",
    },
    "journal.comparison.before": {
        Language.ENGLISH: "Before",
        Language.SPANISH: "Antes",
    },
    "journal.comparison.after": {
        Language.ENGLISH: "After",
        Language.SPANISH: "Después",
    },
    "journal.comparison.field": {
        Language.ENGLISH: "Field",
        Language.SPANISH: "Campo",
    },
    "journal.comparison.change": {
        Language.ENGLISH: "Change",
        Language.SPANISH: "Cambio",
    },
    "journal.comparison.summary": {
        Language.ENGLISH: (
            "{changed} changed · {same} unchanged · {added} added · {removed} removed"
        ),
        Language.SPANISH: (
            "{changed} cambiados · {same} sin cambios · {added} agregados · {removed} quitados"
        ),
    },
    "journal.comparison.change.same": {
        Language.ENGLISH: "Same",
        Language.SPANISH: "Igual",
    },
    "journal.comparison.change.changed": {
        Language.ENGLISH: "Changed",
        Language.SPANISH: "Cambiado",
    },
    "journal.comparison.change.added": {
        Language.ENGLISH: "Added",
        Language.SPANISH: "Agregado",
    },
    "journal.comparison.change.removed": {
        Language.ENGLISH: "Removed",
        Language.SPANISH: "Quitado",
    },
    "journal.comparison.need_two": {
        Language.ENGLISH: (
            "Capture a design snapshot in a journal entry before comparing versions."
        ),
        Language.SPANISH: (
            "Capturá una instantánea de diseño en una entrada antes de comparar versiones."
        ),
    },
    "robustness.title": {
        Language.ENGLISH: "Tolerance and robustness",
        Language.SPANISH: "Tolerancia y robustez",
    },
    "robustness.critical_dimensions": {
        Language.ENGLISH: "Critical dimensions",
        Language.SPANISH: "Dimensiones críticas",
    },
    "robustness.variables": {
        Language.ENGLISH: "Dimensions to perturb",
        Language.SPANISH: "Dimensiones a perturbar",
    },
    "robustness.variables_hint": {
        Language.ENGLISH: (
            "Select up to 5 continuous length or radius dimensions. "
            "The tolerance is one fractional band around each current value."
        ),
        Language.SPANISH: (
            "Seleccioná hasta 5 dimensiones continuas de longitud o radio. "
            "La tolerancia es una banda fraccional alrededor de cada valor actual."
        ),
    },
    "robustness.settings": {
        Language.ENGLISH: "Analysis settings",
        Language.SPANISH: "Configuración del análisis",
    },
    "robustness.tolerance": {
        Language.ENGLISH: "Tolerance",
        Language.SPANISH: "Tolerancia",
    },
    "robustness.include_corners": {
        Language.ENGLISH: "Include corner cases",
        Language.SPANISH: "Incluir casos de esquina",
    },
    "robustness.samples": {
        Language.ENGLISH: "Monte Carlo samples",
        Language.SPANISH: "Muestras Monte Carlo",
    },
    "robustness.seed": {
        Language.ENGLISH: "Random seed",
        Language.SPANISH: "Semilla aleatoria",
    },
    "robustness.swr_limit": {
        Language.ENGLISH: "SWR limit",
        Language.SPANISH: "Límite de ROE",
    },
    "robustness.target": {
        Language.ENGLISH: "Target frequency",
        Language.SPANISH: "Frecuencia objetivo",
    },
    "robustness.budget": {
        Language.ENGLISH: (
            "{runs} solver runs · {corners} corner cases + {samples} Monte Carlo samples"
        ),
        Language.SPANISH: (
            "{runs} ejecuciones del solver · {corners} casos de esquina + "
            "{samples} muestras Monte Carlo"
        ),
    },
    "robustness.budget_unavailable": {
        Language.ENGLISH: "Budget unavailable; check the selected dimensions.",
        Language.SPANISH: "Presupuesto no disponible; revisá las dimensiones seleccionadas.",
    },
    "robustness.budget_warning": {
        Language.ENGLISH: ("Large analysis: {runs} solver runs. Reduce the dimensions or samples."),
        Language.SPANISH: (
            "Análisis grande: {runs} ejecuciones del solver. Reducí dimensiones o muestras."
        ),
    },
    "robustness.run": {
        Language.ENGLISH: "Run analysis",
        Language.SPANISH: "Ejecutar análisis",
    },
    "robustness.cancel": {
        Language.ENGLISH: "Cancel analysis",
        Language.SPANISH: "Cancelar análisis",
    },
    "robustness.progress": {
        Language.ENGLISH: "Robustness scenarios: {completed}/{total}",
        Language.SPANISH: "Escenarios de robustez: {completed}/{total}",
    },
    "robustness.progress_done": {
        Language.ENGLISH: "Analysis complete.",
        Language.SPANISH: "Análisis completo.",
    },
    "robustness.cancelling": {
        Language.ENGLISH: "Cancelling the analysis...",
        Language.SPANISH: "Cancelando el análisis...",
    },
    "robustness.cancelled": {
        Language.ENGLISH: "Analysis cancelled; completed scenarios are shown.",
        Language.SPANISH: "Análisis cancelado; se muestran los escenarios completados.",
    },
    "robustness.failed": {
        Language.ENGLISH: "Robustness analysis failed.",
        Language.SPANISH: "Falló el análisis de robustez.",
    },
    "robustness.summary_nominal": {
        Language.ENGLISH: "Nominal SWR {swr} · completed {completed}/{total}",
        Language.SPANISH: "ROE nominal {swr} · completados {completed}/{total}",
    },
    "robustness.summary_corner": {
        Language.ENGLISH: "Worst corner SWR {swr} at {values}",
        Language.SPANISH: "Peor caso de esquina: ROE {swr} en {values}",
    },
    "robustness.summary_no_mc": {
        Language.ENGLISH: "Monte Carlo: not requested or no valid samples.",
        Language.SPANISH: "Monte Carlo: no solicitado o sin muestras válidas.",
    },
    "robustness.summary_mc": {
        Language.ENGLISH: (
            "Monte Carlo: {count} samples · median {median} · P90 {p90} · "
            "P95 {p95} · {passed}/{count} at or below SWR {limit} ({fraction}%)"
        ),
        Language.SPANISH: (
            "Monte Carlo: {count} muestras · mediana {median} · P90 {p90} · "
            "P95 {p95} · {passed}/{count} con ROE igual o menor a {limit} ({fraction}%)"
        ),
    },
    "robustness.plot_title": {
        Language.ENGLISH: "Monte Carlo SWR distribution",
        Language.SPANISH: "Distribución de ROE Monte Carlo",
    },
    "robustness.count": {
        Language.ENGLISH: "Samples",
        Language.SPANISH: "Muestras",
    },
    "robustness.method": {
        Language.ENGLISH: "Method",
        Language.SPANISH: "Método",
    },
    "robustness.method.nominal": {
        Language.ENGLISH: "Nominal",
        Language.SPANISH: "Nominal",
    },
    "robustness.method.corner": {
        Language.ENGLISH: "Corner",
        Language.SPANISH: "Esquina",
    },
    "robustness.method.monte_carlo": {
        Language.ENGLISH: "Monte Carlo",
        Language.SPANISH: "Monte Carlo",
    },
    "robustness.dimensions": {
        Language.ENGLISH: "Dimensions",
        Language.SPANISH: "Dimensiones",
    },
    "robustness.worst_corner": {
        Language.ENGLISH: "Worst corner",
        Language.SPANISH: "Peor esquina",
    },
    "robustness.no_variables": {
        Language.ENGLISH: "Select at least one critical dimension.",
        Language.SPANISH: "Seleccioná al menos una dimensión crítica.",
    },
    "robustness.too_many_variables": {
        Language.ENGLISH: "Select at most {maximum} dimensions.",
        Language.SPANISH: "Seleccioná como máximo {maximum} dimensiones.",
    },
    "robustness.too_many_runs": {
        Language.ENGLISH: "The analysis is limited to {maximum} solver runs.",
        Language.SPANISH: "El análisis está limitado a {maximum} ejecuciones del solver.",
    },
    "robustness.unavailable_family": {
        Language.ENGLISH: "Tolerance analysis is not available for this family.",
        Language.SPANISH: "El análisis de tolerancia no está disponible para esta familia.",
    },
    "guided.title": {
        Language.ENGLISH: "Guided experiments",
        Language.SPANISH: "Experimentos guiados",
    },
    "guided.intro": {
        Language.ENGLISH: (
            "Choose one experiment. Each preset only fills the sweep controls; you can "
            "adjust the ranges and point counts before running."
        ),
        Language.SPANISH: (
            "Elegí un experimento. Cada preset solo completa los controles del barrido; "
            "podés ajustar rangos y cantidad de puntos antes de ejecutar."
        ),
    },
    "guided.start": {
        Language.ENGLISH: "Start experiment",
        Language.SPANISH: "Iniciar experimento",
    },
    "guided.unavailable_family": {
        Language.ENGLISH: "Guided experiments are not available for this family.",
        Language.SPANISH: "Los experimentos guiados no están disponibles para esta familia.",
    },
    "guided.steps": {
        Language.ENGLISH: "Steps",
        Language.SPANISH: "Pasos",
    },
    "guided.look_for": {
        Language.ENGLISH: "What to look for",
        Language.SPANISH: "Qué observar",
    },
    "guided.limits": {
        Language.ENGLISH: "Limits",
        Language.SPANISH: "Límites",
    },
    "guided.range_x": {
        Language.ENGLISH: ("Horizontal axis: {variable} · {low} to {high} · {points} points"),
        Language.SPANISH: ("Eje horizontal: {variable} · {low} a {high} · {points} puntos"),
    },
    "guided.range_y": {
        Language.ENGLISH: "Vertical axis: {variable} · {low} to {high} · {points} points",
        Language.SPANISH: "Eje vertical: {variable} · {low} a {high} · {points} puntos",
    },
    "guided.metric": {
        Language.ENGLISH: "Metric: {metric}",
        Language.SPANISH: "Métrica: {metric}",
    },
    "guided.unavailable": {
        Language.ENGLISH: "Unavailable: {reason}",
        Language.SPANISH: "No disponible: {reason}",
    },
    "guided.reason.primary": {
        Language.ENGLISH: "This family has no continuous length dimension to sweep.",
        Language.SPANISH: "Esta familia no tiene una dimensión de longitud continua para barrer.",
    },
    "guided.reason.height": {
        Language.ENGLISH: "This family has no separate continuous height dimension.",
        Language.SPANISH: "Esta familia no tiene una dimensión de altura continua separada.",
    },
    "guided.reason.interaction": {
        Language.ENGLISH: (
            "This experiment needs both a continuous length and a separate height dimension."
        ),
        Language.SPANISH: (
            "Este experimento necesita una longitud continua y una altura separada."
        ),
    },
    "guided.resonance.title": {
        Language.ENGLISH: "Resonance and match",
        Language.SPANISH: "Resonancia y adaptación",
    },
    "guided.resonance.question": {
        Language.ENGLISH: (
            "Where does the antenna become resonant, and does the lowest SWR occur there?"
        ),
        Language.SPANISH: ("¿Dónde entra en resonancia la antena y coincide allí la ROE más baja?"),
    },
    "guided.resonance.step.1": {
        Language.ENGLISH: "Run the sweep and inspect the reactance curve.",
        Language.SPANISH: "Ejecutá el barrido y mirá la curva de reactancia.",
    },
    "guided.resonance.step.2": {
        Language.ENGLISH: (
            "Find where reactance crosses zero and compare it with the lowest SWR row."
        ),
        Language.SPANISH: (
            "Buscá dónde cruza cero la reactancia y compará con la fila de ROE más baja."
        ),
    },
    "guided.resonance.step.3": {
        Language.ENGLISH: "Select a row to inspect R, X, |Z|, and SWR together.",
        Language.SPANISH: "Seleccioná una fila para ver R, X, |Z| y ROE juntos.",
    },
    "guided.resonance.look_for": {
        Language.ENGLISH: (
            "Zero reactance indicates resonance. SWR also depends on resistance, so "
            "the lowest SWR may not be exactly at resonance."
        ),
        Language.SPANISH: (
            "Reactancia cero indica resonancia. La ROE también depende de la resistencia, "
            "así que la ROE más baja puede no estar exactamente en resonancia."
        ),
    },
    "guided.resonance.limits": {
        Language.ENGLISH: (
            "One frequency is evaluated. This does not establish bandwidth, efficiency, "
            "pattern, or a construction tolerance."
        ),
        Language.SPANISH: (
            "Se evalúa una frecuencia. Esto no establece ancho de banda, eficiencia, "
            "patrón ni tolerancia de construcción."
        ),
    },
    "guided.ground_height.title": {
        Language.ENGLISH: "Height above ground",
        Language.SPANISH: "Altura sobre el suelo",
    },
    "guided.ground_height.question": {
        Language.ENGLISH: (
            "How does the height above the selected ground model change the feedpoint impedance?"
        ),
        Language.SPANISH: (
            "¿Cómo cambia la impedancia de alimentación con la altura sobre el modelo de suelo?"
        ),
    },
    "guided.ground_height.step.1": {
        Language.ENGLISH: "Run the sweep and follow R, X, and |Z| as height changes.",
        Language.SPANISH: "Ejecutá el barrido y seguí R, X y |Z| al cambiar la altura.",
    },
    "guided.ground_height.step.2": {
        Language.ENGLISH: "Compare the current-height marker with the curve.",
        Language.SPANISH: "Compará el marcador de altura actual con la curva.",
    },
    "guided.ground_height.step.3": {
        Language.ENGLISH: "Select a row to inspect SWR at that height.",
        Language.SPANISH: "Seleccioná una fila para ver la ROE a esa altura.",
    },
    "guided.ground_height.look_for": {
        Language.ENGLISH: (
            "Ground coupling changes the feedpoint impedance. A better match is not "
            "automatically a better radiator."
        ),
        Language.SPANISH: (
            "El acoplamiento con el suelo cambia la impedancia de alimentación. Mejor "
            "adaptación no significa automáticamente mejor radiación."
        ),
    },
    "guided.ground_height.limits": {
        Language.ENGLISH: (
            "The selected ground model is used as-is. Ground loss, takeoff angle, and "
            "gain are not reported by this experiment."
        ),
        Language.SPANISH: (
            "Se usa el modelo de suelo elegido. Este experimento no informa pérdidas "
            "en el suelo, ángulo de salida ni ganancia."
        ),
    },
    "guided.interaction.title": {
        Language.ENGLISH: "Two dimensions at once",
        Language.SPANISH: "Dos dimensiones a la vez",
    },
    "guided.interaction.question": {
        Language.ENGLISH: "Does the best primary dimension change when height changes?",
        Language.SPANISH: "¿La mejor dimensión principal cambia al variar la altura?",
    },
    "guided.interaction.step.1": {
        Language.ENGLISH: "Run the 2D sweep and read the SWR grid.",
        Language.SPANISH: "Ejecutá el barrido 2D y leé la grilla de ROE.",
    },
    "guided.interaction.step.2": {
        Language.ENGLISH: ("Pick several height rows and compare where SWR is lowest in each row."),
        Language.SPANISH: (
            "Elegí varias filas de altura y compará dónde es más baja la ROE en cada una."
        ),
    },
    "guided.interaction.step.3": {
        Language.ENGLISH: "Select a cell to inspect R, X, |Z|, and SWR.",
        Language.SPANISH: "Seleccioná una celda para ver R, X, |Z| y ROE.",
    },
    "guided.interaction.look_for": {
        Language.ENGLISH: (
            "If the low-SWR column moves as height changes, the dimensions interact. "
            "A one-dimensional sweep can hide that."
        ),
        Language.SPANISH: (
            "Si la columna de ROE baja se mueve al cambiar la altura, las dimensiones "
            "interactúan. Un barrido 1D puede ocultarlo."
        ),
    },
    "guided.interaction.limits": {
        Language.ENGLISH: (
            "SWR is evaluated at one frequency. The grid is descriptive, not an "
            "optimization, and invalid cells remain visible."
        ),
        Language.SPANISH: (
            "La ROE se evalúa en una frecuencia. La grilla es descriptiva, no una "
            "optimización, y las celdas inválidas siguen visibles."
        ),
    },
    "sweep.title": {
        Language.ENGLISH: "Parameter sweep",
        Language.SPANISH: "Barrido de parámetros",
    },
    "sweep.axes": {
        Language.ENGLISH: "Sweep axes",
        Language.SPANISH: "Ejes del barrido",
    },
    "sweep.x_axis": {
        Language.ENGLISH: "X variable",
        Language.SPANISH: "Variable X",
    },
    "sweep.y_axis": {
        Language.ENGLISH: "Y variable",
        Language.SPANISH: "Variable Y",
    },
    "sweep.from": {
        Language.ENGLISH: "From",
        Language.SPANISH: "Desde",
    },
    "sweep.to": {
        Language.ENGLISH: "To",
        Language.SPANISH: "Hasta",
    },
    "sweep.points": {
        Language.ENGLISH: "Points",
        Language.SPANISH: "Puntos",
    },
    "sweep.metric": {
        Language.ENGLISH: "Metric",
        Language.SPANISH: "Métrica",
    },
    "sweep.metric.swr": {
        Language.ENGLISH: "SWR",
        Language.SPANISH: "ROE",
    },
    "sweep.metric.resistance": {
        Language.ENGLISH: "Resistance",
        Language.SPANISH: "Resistencia",
    },
    "sweep.metric.reactance": {
        Language.ENGLISH: "Reactance",
        Language.SPANISH: "Reactancia",
    },
    "sweep.metric.impedance_magnitude": {
        Language.ENGLISH: "Impedance magnitude",
        Language.SPANISH: "Magnitud de impedancia",
    },
    "sweep.target": {
        Language.ENGLISH: "Target frequency",
        Language.SPANISH: "Frecuencia objetivo",
    },
    "sweep.none": {
        Language.ENGLISH: "None (1D sweep)",
        Language.SPANISH: "Ninguna (barrido 1D)",
    },
    "sweep.budget_1d": {
        Language.ENGLISH: "{runs} solver runs ({x} points)",
        Language.SPANISH: "{runs} ejecuciones del solver ({x} puntos)",
    },
    "sweep.budget_2d": {
        Language.ENGLISH: "{runs} solver runs ({x} x {y})",
        Language.SPANISH: "{runs} ejecuciones del solver ({x} x {y})",
    },
    "sweep.budget_unavailable": {
        Language.ENGLISH: "Budget unavailable; check the axis ranges.",
        Language.SPANISH: "Presupuesto no disponible; revisá los rangos.",
    },
    "sweep.budget_warning": {
        Language.ENGLISH: (
            "Large sweep: {runs} solver runs. Reduce the points for a faster what-if."
        ),
        Language.SPANISH: (
            "Barrido grande: {runs} ejecuciones del solver. Reducí los puntos para un what-if más rápido."
        ),
    },
    "sweep.run": {
        Language.ENGLISH: "Run sweep",
        Language.SPANISH: "Ejecutar barrido",
    },
    "sweep.cancel": {
        Language.ENGLISH: "Cancel sweep",
        Language.SPANISH: "Cancelar barrido",
    },
    "sweep.apply_selected": {
        Language.ENGLISH: "Apply selected",
        Language.SPANISH: "Aplicar seleccionado",
    },
    "sweep.apply_best": {
        Language.ENGLISH: "Apply best SWR",
        Language.SPANISH: "Aplicar mejor ROE",
    },
    "sweep.progress": {
        Language.ENGLISH: "Sweep points: {completed}/{total}",
        Language.SPANISH: "Puntos del barrido: {completed}/{total}",
    },
    "sweep.progress_done": {
        Language.ENGLISH: "Sweep complete.",
        Language.SPANISH: "Barrido completo.",
    },
    "sweep.cancelling": {
        Language.ENGLISH: "Cancelling the sweep...",
        Language.SPANISH: "Cancelando el barrido...",
    },
    "sweep.cancelled": {
        Language.ENGLISH: "Sweep cancelled; completed points are shown.",
        Language.SPANISH: "Barrido cancelado; se muestran los puntos completados.",
    },
    "sweep.failed": {
        Language.ENGLISH: "Sweep failed.",
        Language.SPANISH: "El barrido falló.",
    },
    "sweep.summary": {
        Language.ENGLISH: (
            "Completed {completed}/{total} points · {valid} valid · best SWR {best}"
        ),
        Language.SPANISH: (
            "Completados {completed}/{total} puntos · {valid} válidos · mejor ROE {best}"
        ),
    },
    "sweep.summary_cancelled": {
        Language.ENGLISH: (
            "Cancelled after {completed}/{total} points · {valid} valid · best SWR {best}"
        ),
        Language.SPANISH: (
            "Cancelado tras {completed}/{total} puntos · {valid} válidos · mejor ROE {best}"
        ),
    },
    "sweep.selected": {
        Language.ENGLISH: (
            "Selected: X {x} · Y {y} · SWR {swr} · R {r} Ω · X {x_reactance} Ω · |Z| {z} Ω"
        ),
        Language.SPANISH: (
            "Seleccionado: X {x} · Y {y} · ROE {swr} · R {r} Ω · X {x_reactance} Ω · |Z| {z} Ω"
        ),
    },
    "sweep.status": {
        Language.ENGLISH: "Status",
        Language.SPANISH: "Estado",
    },
    "sweep.valid": {
        Language.ENGLISH: "Valid",
        Language.SPANISH: "Válido",
    },
    "sweep.best_swr": {
        Language.ENGLISH: "Best SWR",
        Language.SPANISH: "Mejor ROE",
    },
    "sweep.cell_tooltip": {
        Language.ENGLISH: "SWR {swr} · R {r} Ω · X {x} Ω · |Z| {z} Ω",
        Language.SPANISH: "ROE {swr} · R {r} Ω · X {x} Ω · |Z| {z} Ω",
    },
    "sweep.heatmap_hint": {
        Language.ENGLISH: "Rows: {y} · Columns: {x} · Color: {metric}",
        Language.SPANISH: "Filas: {y} · Columnas: {x} · Color: {metric}",
    },
    "sweep.plot_title": {
        Language.ENGLISH: "{metric} across the sweep",
        Language.SPANISH: "{metric} a lo largo del barrido",
    },
    "sweep.error.range": {
        Language.ENGLISH: "The axis maximum must be greater than its minimum.",
        Language.SPANISH: "El máximo del eje debe ser mayor que el mínimo.",
    },
    "sweep.error.duplicate": {
        Language.ENGLISH: "Choose different variables for X and Y.",
        Language.SPANISH: "Elegí variables distintas para X e Y.",
    },
    "sweep.error.too_many": {
        Language.ENGLISH: "The sweep is limited to {maximum} points.",
        Language.SPANISH: "El barrido está limitado a {maximum} puntos.",
    },
    "sweep.no_variables": {
        Language.ENGLISH: "This family has no continuous or integer variables to sweep.",
        Language.SPANISH: "Esta familia no tiene variables continuas o enteras para barrer.",
    },
    "sweep.unavailable_family": {
        Language.ENGLISH: "The parameter sweep is not available for this family.",
        Language.SPANISH: "El barrido de parámetros no está disponible para esta familia.",
    },
    "tuning.title": {
        Language.ENGLISH: "Sensitivity tuning assistant",
        Language.SPANISH: "Asistente de ajuste por sensibilidad",
    },
    "tuning.measurement": {
        Language.ENGLISH: "Measurement",
        Language.SPANISH: "Medición",
    },
    "tuning.target": {
        Language.ENGLISH: "Target frequency",
        Language.SPANISH: "Frecuencia objetivo",
    },
    "tuning.current_dimension": {
        Language.ENGLISH: "Current primary dimension",
        Language.SPANISH: "Dimensión principal actual",
    },
    "tuning.max_adjustment": {
        Language.ENGLISH: "Maximum adjustment",
        Language.SPANISH: "Ajuste máximo",
    },
    "tuning.measured_resonance": {
        Language.ENGLISH: "Measured resonance: {value}",
        Language.SPANISH: "Resonancia medida: {value}",
    },
    "tuning.measured_min_swr": {
        Language.ENGLISH: "Measured minimum-SWR frequency: {value}",
        Language.SPANISH: "Frecuencia de ROE mínima medida: {value}",
    },
    "tuning.analyze": {
        Language.ENGLISH: "Analyze",
        Language.SPANISH: "Analizar",
    },
    "tuning.cancel": {
        Language.ENGLISH: "Cancel analysis",
        Language.SPANISH: "Cancelar análisis",
    },
    "tuning.apply": {
        Language.ENGLISH: "Apply proposed change",
        Language.SPANISH: "Aplicar cambio propuesto",
    },
    "tuning.sensitivity": {
        Language.ENGLISH: "Sensitivity: {value}",
        Language.SPANISH: "Sensibilidad: {value}",
    },
    "tuning.proposed_change": {
        Language.ENGLISH: "Proposed change: {value}",
        Language.SPANISH: "Cambio propuesto: {value}",
    },
    "tuning.proposed_change_clipped": {
        Language.ENGLISH: "Proposed change: {value} (clipped to the adjustment limit)",
        Language.SPANISH: "Cambio propuesto: {value} (limitado por el ajuste máximo)",
    },
    "tuning.bounds": {
        Language.ENGLISH: "Allowed change: {lower} to {upper}",
        Language.SPANISH: "Cambio permitido: {lower} a {upper}",
    },
    "tuning.predicted": {
        Language.ENGLISH: "Predicted model resonance: {resonance} · SWR at target: {swr}",
        Language.SPANISH: "Resonancia modelada prevista: {resonance} · ROE en el objetivo: {swr}",
    },
    "tuning.predicted_no_resonance": {
        Language.ENGLISH: "No modeled resonance in the verification sweep. Predicted SWR at target: {swr}",
        Language.SPANISH: "No hay resonancia modelada en el barrido de verificación. ROE prevista en el objetivo: {swr}",
    },
    "tuning.assumptions_text": {
        Language.ENGLISH: (
            "This is a local finite-difference estimate from the current solver model, "
            "not a measurement. Ground, height, nearby objects, and calibration can "
            "shift the real resonance. Change the antenna in small steps and re-measure."
        ),
        Language.SPANISH: (
            "Es una estimación local por diferencias finitas del modelo actual, no una "
            "medición. El suelo, la altura, los objetos cercanos y la calibración pueden "
            "desplazar la resonancia real. Cambiá la antena en pasos pequeños y volvé a medir."
        ),
    },
    "tuning.table.probe": {
        Language.ENGLISH: "Probe",
        Language.SPANISH: "Sonda",
    },
    "tuning.table.dimension": {
        Language.ENGLISH: "Dimension",
        Language.SPANISH: "Dimensión",
    },
    "tuning.table.resonance": {
        Language.ENGLISH: "Model resonance",
        Language.SPANISH: "Resonancia del modelo",
    },
    "tuning.table.swr": {
        Language.ENGLISH: "SWR at target",
        Language.SPANISH: "ROE en el objetivo",
    },
    "tuning.probe.current": {
        Language.ENGLISH: "Current",
        Language.SPANISH: "Actual",
    },
    "tuning.probe.lower": {
        Language.ENGLISH: "Lower",
        Language.SPANISH: "Menor",
    },
    "tuning.probe.higher": {
        Language.ENGLISH: "Higher",
        Language.SPANISH: "Mayor",
    },
    "tuning.probe.proposed": {
        Language.ENGLISH: "Proposed",
        Language.SPANISH: "Propuesta",
    },
    "tuning.message.ready": {
        Language.ENGLISH: "Set the target and maximum adjustment, then Analyze.",
        Language.SPANISH: "Definí el objetivo y el ajuste máximo, y luego Analizá.",
    },
    "tuning.message.running": {
        Language.ENGLISH: "Probing the solver around the current dimension.",
        Language.SPANISH: "Sondeando el solver alrededor de la dimensión actual.",
    },
    "tuning.message.proposed": {
        Language.ENGLISH: "A bounded adjustment is available for review.",
        Language.SPANISH: "Hay un ajuste acotado disponible para revisar.",
    },
    "tuning.message.verified": {
        Language.ENGLISH: "The proposed dimension was verified with the solver.",
        Language.SPANISH: "La dimensión propuesta se verificó con el solver.",
    },
    "tuning.message.verified_no_resonance": {
        Language.ENGLISH: "The proposed dimension has no modeled resonance in the sweep.",
        Language.SPANISH: "La dimensión propuesta no tiene resonancia modelada en el barrido.",
    },
    "tuning.message.no_change": {
        Language.ENGLISH: "The measured reference is already at the target within the estimate.",
        Language.SPANISH: "La referencia medida ya está en el objetivo dentro de la estimación.",
    },
    "tuning.message.no_sensitivity": {
        Language.ENGLISH: "The model resonance is not sensitive enough to this dimension.",
        Language.SPANISH: "La resonancia del modelo no es suficientemente sensible a esta dimensión.",
    },
    "tuning.message.no_resonance": {
        Language.ENGLISH: "No model resonance was found near the measured reference.",
        Language.SPANISH: "No se encontró una resonancia del modelo cerca de la referencia medida.",
    },
    "tuning.message.cancelled": {
        Language.ENGLISH: "Analysis cancelled.",
        Language.SPANISH: "Análisis cancelado.",
    },
    "tuning.message.error": {
        Language.ENGLISH: "The tuning analysis failed.",
        Language.SPANISH: "Falló el análisis de ajuste.",
    },
    "tuning.need_measurement": {
        Language.ENGLISH: "Import a measurement before using the tuning assistant.",
        Language.SPANISH: "Importá una medición antes de usar el asistente de ajuste.",
    },
    "tuning.unavailable_family": {
        Language.ENGLISH: (
            "The tuning assistant needs a family with an editable primary dimension."
        ),
        Language.SPANISH: (
            "El asistente de ajuste necesita una familia con una dimensión principal editable."
        ),
    },
    "tuning.progress": {
        Language.ENGLISH: "Solver probes: {completed}/{total}",
        Language.SPANISH: "Sondas del solver: {completed}/{total}",
    },
    "tuning.progress_done": {
        Language.ENGLISH: "Analysis complete.",
        Language.SPANISH: "Análisis completo.",
    },
    "tuning.cancelling": {
        Language.ENGLISH: "Cancelling the analysis...",
        Language.SPANISH: "Cancelando el análisis...",
    },
    "tuning.failed": {
        Language.ENGLISH: "Analysis failed.",
        Language.SPANISH: "El análisis falló.",
    },
    "measurement.none": {
        Language.ENGLISH: "No measurements imported.",
        Language.SPANISH: "No hay mediciones importadas.",
    },
    "measurement.swr": {
        Language.ENGLISH: "Measured and simulated SWR",
        Language.SPANISH: "ROE medida y simulada",
    },
    "measurement.measured": {
        Language.ENGLISH: "Measured",
        Language.SPANISH: "Medida",
    },
    "measurement.simulated": {
        Language.ENGLISH: "Simulated",
        Language.SPANISH: "Simulada",
    },
    "measurement.metric": {
        Language.ENGLISH: "Plot",
        Language.SPANISH: "Gráfico",
    },
    "measurement.measured_title": {
        Language.ENGLISH: "Measured: {metric}",
        Language.SPANISH: "Medido: {metric}",
    },
    "measurement.comparison_title": {
        Language.ENGLISH: "Measured vs simulated: {metric}",
        Language.SPANISH: "Medido vs simulado: {metric}",
    },
    "measurement.resonance_measured": {
        Language.ENGLISH: "Measured resonance: {frequency} MHz (R={resistance} Ω)",
        Language.SPANISH: "Resonancia medida: {frequency} MHz (R={resistance} Ω)",
    },
    "measurement.resonance_simulated": {
        Language.ENGLISH: "Simulated resonance: {frequency} MHz (R={resistance} Ω)",
        Language.SPANISH: "Resonancia simulada: {frequency} MHz (R={resistance} Ω)",
    },
    "measurement.resonance_delta": {
        Language.ENGLISH: "Resonance difference: {delta} MHz",
        Language.SPANISH: "Diferencia de resonancia: {delta} MHz",
    },
    "measurement.resonance_none": {
        Language.ENGLISH: "No measured resonance in the sweep.",
        Language.SPANISH: "Sin resonancia medida en el barrido.",
    },
    "pattern.settings_title": {
        Language.ENGLISH: "Simulation pattern",
        Language.SPANISH: "Patrón de simulación",
    },
    "pattern.frequency": {Language.ENGLISH: "Frequency", Language.SPANISH: "Frecuencia"},
    "pattern.cut_phi": {
        Language.ENGLISH: "Plane φ",
        Language.SPANISH: "Plano φ",
    },
    "pattern.cut_theta": {
        Language.ENGLISH: "Elevation θ",
        Language.SPANISH: "Elevación θ",
    },
    "pattern.azimuth_cut": {
        Language.ENGLISH: "Azimuth at θ",
        Language.SPANISH: "Azimut en θ",
    },
    "pattern.elevation_cut": {
        Language.ENGLISH: "Elevation at φ",
        Language.SPANISH: "Elevación en φ",
    },
    "pattern.azimuth_title": {
        Language.ENGLISH: "Azimuth · θ={cut}° · {metric}",
        Language.SPANISH: "Azimut · θ={cut}° · {metric}",
    },
    "pattern.elevation_title": {
        Language.ENGLISH: "Elevation · φ={cut}° · {metric}",
        Language.SPANISH: "Elevación · φ={cut}° · {metric}",
    },
    "pattern.metric_summary": {
        Language.ENGLISH: (
            "Power gain {power} · Directivity {directivity} · Realized gain {realized}"
        ),
        Language.SPANISH: (
            "Ganancia de potencia {power} · Directividad {directivity} · Ganancia "
            "realizada {realized}"
        ),
    },
    "pattern.metric_value_unavailable": {
        Language.ENGLISH: "unavailable",
        Language.SPANISH: "no disponible",
    },
    "pattern.max_metric_ground": {
        Language.ENGLISH: "{metric} {gain:.2f} dBi · {angle:.1f}° above ground",
        Language.SPANISH: "{metric} {gain:.2f} dBi · {angle:.1f}° sobre el suelo",
    },
    "pattern.max_metric_elevation": {
        Language.ENGLISH: "{metric} {gain:.2f} dBi · {angle:.1f}° elevation",
        Language.SPANISH: "{metric} {gain:.2f} dBi · {angle:.1f}° de elevación",
    },
    "pattern.mode": {Language.ENGLISH: "Pattern", Language.SPANISH: "Patrón"},
    "pattern.mode_azimuth": {
        Language.ENGLISH: "Azimuth",
        Language.SPANISH: "Azimut",
    },
    "pattern.mode_elevation": {
        Language.ENGLISH: "Elevation",
        Language.SPANISH: "Elevación",
    },
    "pattern.azimuth": {Language.ENGLISH: "Azimuth φ (°)", Language.SPANISH: "Azimut φ (°)"},
    "pattern.azimuth_short": {
        Language.ENGLISH: "φ={phi}°",
        Language.SPANISH: "φ={phi}°",
    },
    "pattern.azimuth_reference": {
        Language.ENGLISH: "Azimuth reference",
        Language.SPANISH: "Referencia de azimut",
    },
    "pattern.plan": {
        Language.ENGLISH: "Plan",
        Language.SPANISH: "Planta",
    },
    "pattern.overlay_show": {
        Language.ENGLISH: "Show antenna",
        Language.SPANISH: "Mostrar antena",
    },
    "pattern.overlay_mode.auto": {
        Language.ENGLISH: "Auto",
        Language.SPANISH: "Auto",
    },
    "pattern.overlay_mode.full": {
        Language.ENGLISH: "Full",
        Language.SPANISH: "Completa",
    },
    "pattern.overlay_mode.outline": {
        Language.ENGLISH: "Outline",
        Language.SPANISH: "Contorno",
    },
    "pattern.overlay_schematic": {
        Language.ENGLISH: "Schematic: orientation exact; size and height are not to scale.",
        Language.SPANISH: "Esquema: orientación exacta; tamaño y altura no a escala.",
    },
    "pattern.overlay_centered": {
        Language.ENGLISH: (
            "Schematic: centered on the beam symmetry plane; orientation exact; "
            "size and height are not to scale."
        ),
        Language.SPANISH: (
            "Esquema: centrado en el plano de simetría del haz; orientación exacta; "
            "tamaño y altura no a escala."
        ),
    },
    "pattern.overlay_outline": {
        Language.ENGLISH: "Outline: simplified envelope; choose Full for every wire.",
        Language.SPANISH: "Contorno: envolvente simplificada; elegí Completa para todos los hilos.",
    },
    "pattern.overlay_supports": {
        Language.ENGLISH: "Support wires are thinner and dashed.",
        Language.SPANISH: "Los hilos de soporte son más finos y discontinuos.",
    },
    "pattern.polar_elevation": {
        Language.ENGLISH: "Elevation lobes",
        Language.SPANISH: "Lóbulos de elevación",
    },
    "pattern.polar_azimuth": {
        Language.ENGLISH: "Azimuth lobes",
        Language.SPANISH: "Lóbulos de azimut",
    },
    "pattern.cut_tab": {
        Language.ENGLISH: "Cuts",
        Language.SPANISH: "Cortes",
    },
    "pattern.3d_tab": {
        Language.ENGLISH: "3D lobe",
        Language.SPANISH: "Lóbulo 3D",
    },
    "pattern.polarization_tab": {
        Language.ENGLISH: "Polarization",
        Language.SPANISH: "Polarización",
    },
    "pattern.cp_overlay": {
        Language.ENGLISH: "CP gain",
        Language.SPANISH: "Ganancia CP",
    },
    "pattern.ar_azimuth_title": {
        Language.ENGLISH: "Axial ratio · azimuth cut θ={cut}°",
        Language.SPANISH: "Relación axial · corte de azimut θ={cut}°",
    },
    "pattern.ar_elevation_title": {
        Language.ENGLISH: "Axial ratio · elevation cut φ={cut}°",
        Language.SPANISH: "Relación axial · corte de elevación φ={cut}°",
    },
    "pattern.ar_axis": {
        Language.ENGLISH: "Axial ratio (dB)",
        Language.SPANISH: "Relación axial (dB)",
    },
    "pattern.ar_reference": {
        Language.ENGLISH: "3 dB reference",
        Language.SPANISH: "Referencia 3 dB",
    },
    "pattern.ar_none": {
        Language.ENGLISH: "No axial-ratio data for this pattern.",
        Language.SPANISH: "Sin datos de relación axial para este patrón.",
    },
    "pattern.ground": {
        Language.ENGLISH: "Ground",
        Language.SPANISH: "Suelo",
    },
    "pattern.back_same_elevation": {
        Language.ENGLISH: "Back (same elevation)",
        Language.SPANISH: "Atrás (misma elevación)",
    },
    "pattern.back_with_fb": {
        Language.ENGLISH: "Back (same elevation) · F/B {value} dB",
        Language.SPANISH: "Atrás (misma elevación) · F/B {value} dB",
    },
    "pattern.antenna_azimuth": {
        Language.ENGLISH: "Antenna φ={phi}°",
        Language.SPANISH: "Antena φ={phi}°",
    },
    "pattern.max_gain_ground": {
        Language.ENGLISH: "Power gain {gain:.2f} dBi · {angle:.1f}° above ground",
        Language.SPANISH: "Ganancia de potencia {gain:.2f} dBi · {angle:.1f}° sobre el suelo",
    },
    "pattern.max_gain_elevation": {
        Language.ENGLISH: "Power gain {gain:.2f} dBi · {angle:.1f}° elevation",
        Language.SPANISH: "Ganancia de potencia {gain:.2f} dBi · {angle:.1f}° de elevación",
    },
    "pattern.3d_hint": {
        Language.ENGLISH: "Drag to rotate · Wheel to zoom · Double-click to reset",
        Language.SPANISH: "Arrastrá para rotar · Rueda para zoom · Doble clic para restablecer",
    },
    "pattern.3d_polar": {
        Language.ENGLISH: "3D radiation pattern",
        Language.SPANISH: "Patrón de radiación 3D",
    },
    "pattern.polar_canvas": {
        Language.ENGLISH: "Polar radiation pattern",
        Language.SPANISH: "Patrón de radiación polar",
    },
    "pattern.antenna": {
        Language.ENGLISH: "Antenna",
        Language.SPANISH: "Antena",
    },
    "pattern.elevation": {Language.ENGLISH: "Elevation θ (°)", Language.SPANISH: "Elevación θ (°)"},
    "pattern.gain": {
        Language.ENGLISH: "Power gain (dBi)",
        Language.SPANISH: "Ganancia de potencia (dBi)",
    },
    "pattern.metric": {
        Language.ENGLISH: "Metric",
        Language.SPANISH: "Métrica",
    },
    "pattern.scale": {
        Language.ENGLISH: "Scale",
        Language.SPANISH: "Escala",
    },
    "pattern.scale.auto": {
        Language.ENGLISH: "Auto",
        Language.SPANISH: "Auto",
    },
    "pattern.scale.fixed_option": {
        Language.ENGLISH: "-{floor} dB",
        Language.SPANISH: "-{floor} dB",
    },
    "pattern.scale.auto_caption": {
        Language.ENGLISH: "Auto · {minimum} to {maximum} dBi",
        Language.SPANISH: "Auto · {minimum} a {maximum} dBi",
    },
    "pattern.scale.auto_flat": {
        Language.ENGLISH: "Auto · flat {gain} dBi",
        Language.SPANISH: "Auto · plano {gain} dBi",
    },
    "pattern.scale.fixed_caption": {
        Language.ENGLISH: "{floor} dB relative to max · peak {peak} dBi",
        Language.SPANISH: "{floor} dB respecto al máximo · pico {peak} dBi",
    },
    "pattern.scale.relative": {
        Language.ENGLISH: "dB rel. max",
        Language.SPANISH: "dB rel. máx.",
    },
    "pattern.back_clipped": {
        Language.ENGLISH: "≤ -{floor} dB",
        Language.SPANISH: "≤ -{floor} dB",
    },
    "pattern.metric.power": {
        Language.ENGLISH: "Power gain",
        Language.SPANISH: "Ganancia de potencia",
    },
    "pattern.metric.directivity": {
        Language.ENGLISH: "Directivity",
        Language.SPANISH: "Directividad",
    },
    "pattern.metric.realized": {
        Language.ENGLISH: "Realized gain",
        Language.SPANISH: "Ganancia realizada",
    },
    "pattern.metric_axis": {
        Language.ENGLISH: "{metric} (dBi)",
        Language.SPANISH: "{metric} (dBi)",
    },
    "pattern.metric_unavailable": {
        Language.ENGLISH: "{metric} is unavailable for this frequency.",
        Language.SPANISH: "{metric} no está disponible para esta frecuencia.",
    },
    "pattern.none": {
        Language.ENGLISH: "No far-field pattern available.",
        Language.SPANISH: "No hay patrón de campo lejano disponible.",
    },
    "pattern.negative_resistance": {
        Language.ENGLISH: (
            "No pattern: negative input resistance. Check very short gaps or "
            "matching wires, segmentation, radial height, and the ground model."
        ),
        Language.SPANISH: (
            "Sin patrón: resistencia de entrada negativa. Revisá gaps o hilos de "
            "adaptación muy cortos, la segmentación, la altura de los radiales y el "
            "modelo de suelo."
        ),
    },
    "pattern.polar": {
        Language.ENGLISH: "Elevation lobes",
        Language.SPANISH: "Lóbulos de elevación",
    },
    "pattern.polar_scale": {
        Language.ENGLISH: "{metric} · {scale}",
        Language.SPANISH: "{metric} · {scale}",
    },
    "currents.frequency": {Language.ENGLISH: "Frequency", Language.SPANISH: "Frecuencia"},
    "compare.title": {Language.ENGLISH: "Compare Designs", Language.SPANISH: "Comparar diseños"},
    "compare.variant_a": {Language.ENGLISH: "Design A", Language.SPANISH: "Diseño A"},
    "compare.variant_b": {Language.ENGLISH: "Design B", Language.SPANISH: "Diseño B"},
    "compare.metric": {Language.ENGLISH: "Metric", Language.SPANISH: "Métrica"},
    "compare.swr": {Language.ENGLISH: "SWR comparison", Language.SPANISH: "Comparación de ROE"},
    "compare.pattern": {
        Language.ENGLISH: "Pattern comparison",
        Language.SPANISH: "Comparación de patrón",
    },
    "compare.max_gain": {
        Language.ENGLISH: "Max power gain (dBi)",
        Language.SPANISH: "Ganancia máxima de potencia (dBi)",
    },
    "compare.max_directivity": {
        Language.ENGLISH: "Max directivity (dBi)",
        Language.SPANISH: "Directividad máxima (dBi)",
    },
    "compare.max_realized_gain": {
        Language.ENGLISH: "Max realized gain (dBi)",
        Language.SPANISH: "Ganancia realizada máxima (dBi)",
    },
    "compare.efficiency": {Language.ENGLISH: "Efficiency (%)", Language.SPANISH: "Eficiencia (%)"},
    "compare.no_result": {
        Language.ENGLISH: "Simulate a design to include it in the comparison.",
        Language.SPANISH: "Simulá un diseño para incluirlo en la comparación.",
    },
    "compare.designs": {
        Language.ENGLISH: "Designs to compare",
        Language.SPANISH: "Diseños a comparar",
    },
    "compare.basis": {
        Language.ENGLISH: "Common comparison basis",
        Language.SPANISH: "Base común de comparación",
    },
    "compare.start": {
        Language.ENGLISH: "Start frequency",
        Language.SPANISH: "Frecuencia inicial",
    },
    "compare.stop": {
        Language.ENGLISH: "Stop frequency",
        Language.SPANISH: "Frecuencia final",
    },
    "compare.points": {
        Language.ENGLISH: "Sweep points",
        Language.SPANISH: "Puntos del barrido",
    },
    "compare.ground": {
        Language.ENGLISH: "Ground",
        Language.SPANISH: "Suelo",
    },
    "compare.ground_free_space": {
        Language.ENGLISH: "Free space",
        Language.SPANISH: "Espacio libre",
    },
    "compare.ground_perfect": {
        Language.ENGLISH: "Perfect ground",
        Language.SPANISH: "Plano perfecto",
    },
    "compare.reference_height": {
        Language.ENGLISH: "Reference height",
        Language.SPANISH: "Altura de referencia",
    },
    "compare.height_native": {
        Language.ENGLISH: "Native heights",
        Language.SPANISH: "Alturas nativas",
    },
    "compare.reference_frequency": {
        Language.ENGLISH: "Compare at",
        Language.SPANISH: "Comparar en",
    },
    "compare.recompute": {
        Language.ENGLISH: "Recompute comparison",
        Language.SPANISH: "Recalcular comparación",
    },
    "compare.basis_text": {
        Language.ENGLISH: (
            "Basis: {start}-{stop} MHz · {points} points · height {height} · "
            "compare at {frequency} MHz. Recompute to apply changes."
        ),
        Language.SPANISH: (
            "Base: {start}-{stop} MHz · {points} puntos · altura {height} · "
            "comparar en {frequency} MHz. Recalculá para aplicar cambios."
        ),
    },
    "compare.invalid_range": {
        Language.ENGLISH: "Stop frequency must be greater than start frequency.",
        Language.SPANISH: "La frecuencia final debe ser mayor que la inicial.",
    },
    "compare.select_two": {
        Language.ENGLISH: "Select at least two designs.",
        Language.SPANISH: "Seleccioná al menos dos diseños.",
    },
    "compare.max_four": {
        Language.ENGLISH: "Select up to four designs.",
        Language.SPANISH: "Seleccioná hasta cuatro diseños.",
    },
    "compare.recomputing": {
        Language.ENGLISH: "Recomputing with the selected basis...",
        Language.SPANISH: "Recalculando con la base seleccionada...",
    },
    "compare.recompute_error": {
        Language.ENGLISH: "Comparison failed: {message}",
        Language.SPANISH: "La comparación falló: {message}",
    },
    "compare.height_warning.native_height": {
        Language.ENGLISH: "Native height used for {name}.",
        Language.SPANISH: "Se usó la altura nativa de {name}.",
    },
    "compare.height_warning.height_too_low": {
        Language.ENGLISH: "Reference height is too low for {name}; native height used.",
        Language.SPANISH: "La altura de referencia es demasiado baja para {name}; se usó la nativa.",
    },
    "compare.height_warning.height_mapping_unavailable": {
        Language.ENGLISH: "Height mapping is not available for {name}; native height used.",
        Language.SPANISH: "No hay mapeo de altura para {name}; se usó la nativa.",
    },
    "compare.footprint": {
        Language.ENGLISH: "Footprint",
        Language.SPANISH: "Planta",
    },
    "compare.max_height": {
        Language.ENGLISH: "Max height",
        Language.SPANISH: "Altura máxima",
    },
    "compare.conductor_length": {
        Language.ENGLISH: "Conductor length",
        Language.SPANISH: "Longitud de conductor",
    },
    "compare.wires": {
        Language.ENGLISH: "Wires",
        Language.SPANISH: "Hilos",
    },
    "compare.loads": {
        Language.ENGLISH: "Loads",
        Language.SPANISH: "Cargas",
    },
    "compare.lines": {
        Language.ENGLISH: "Transmission lines",
        Language.SPANISH: "Líneas de transmisión",
    },
    "compare.build_effort": {
        Language.ENGLISH: "Build effort",
        Language.SPANISH: "Esfuerzo de construcción",
    },
    "measurement.measured_r": {
        Language.ENGLISH: "Measured R (Ω)",
        Language.SPANISH: "R medida (Ω)",
    },
    "measurement.measured_x": {
        Language.ENGLISH: "Measured X (Ω)",
        Language.SPANISH: "X medida (Ω)",
    },
    "measurement.measured_z": {
        Language.ENGLISH: "Measured |Z| (Ω)",
        Language.SPANISH: "|Z| medida (Ω)",
    },
    "measurement.measured_swr": {
        Language.ENGLISH: "Measured SWR",
        Language.SPANISH: "ROE medida",
    },
    "measurement.simulated_r": {
        Language.ENGLISH: "Simulated R (Ω)",
        Language.SPANISH: "R simulada (Ω)",
    },
    "measurement.simulated_x": {
        Language.ENGLISH: "Simulated X (Ω)",
        Language.SPANISH: "X simulada (Ω)",
    },
    "measurement.impedance_error": {
        Language.ENGLISH: "Impedance error (Ω)",
        Language.SPANISH: "Error de impedancia (Ω)",
    },
    "measurement.comparison_summary": {
        Language.ENGLISH: "Compared {count} points · mean |ΔZ| = {mean} Ω · max = {maximum} Ω",
        Language.SPANISH: "Comparados {count} puntos · |ΔZ| medio = {mean} Ω · máximo = {maximum} Ω",
    },
    "measurement.comparison_none": {
        Language.ENGLISH: "No overlapping simulated frequencies.",
        Language.SPANISH: "No hay frecuencias simuladas superpuestas.",
    },
    "currents.none": {
        Language.ENGLISH: (
            "No wire currents. Frequencies without a pattern snapshot use the "
            "circuit solution only."
        ),
        Language.SPANISH: (
            "Sin corrientes de hilo. Las frecuencias sin snapshot de patrón usan "
            "solo la solución de circuito."
        ),
    },
    "currents.segment": {Language.ENGLISH: "Segment", Language.SPANISH: "Segmento"},
    "currents.magnitude": {
        Language.ENGLISH: "Current (mA)",
        Language.SPANISH: "Corriente (mA)",
    },
    "resonance.label": {
        Language.ENGLISH: "Resonance: {frequency} MHz, R={resistance} Ω",
        Language.SPANISH: "Resonancia: {frequency} MHz, R={resistance} Ω",
    },
    "resonance.none": {
        Language.ENGLISH: "No resonance in the sweep.",
        Language.SPANISH: "Sin resonancia en el barrido.",
    },
    "cursor.impedance_readout": {
        Language.ENGLISH: "{frequency} · R {resistance} · X {reactance} · |Z| {magnitude} · SWR {swr}",
        Language.SPANISH: "{frequency} · R {resistance} · X {reactance} · |Z| {magnitude} · ROE {swr}",
    },
    "cursor.swr_readout": {
        Language.ENGLISH: "{frequency} · SWR {swr}",
        Language.SPANISH: "{frequency} · ROE {swr}",
    },
    "cursor.gain_readout": {
        Language.ENGLISH: "{angle} · {gain}",
        Language.SPANISH: "{angle} · {gain}",
    },
    "cursor.current_readout": {
        Language.ENGLISH: "{frequency} · segment {segment} · {current}",
        Language.SPANISH: "{frequency} · segmento {segment} · {current}",
    },
    "plot.currents": {
        Language.ENGLISH: "Segment current",
        Language.SPANISH: "Corriente por segmento",
    },
    "plot.impedance": {Language.ENGLISH: "Impedance", Language.SPANISH: "Impedancia"},
    "plot.impedance_axis": {Language.ENGLISH: "Impedance (Ω)", Language.SPANISH: "Impedancia (Ω)"},
    "plot.swr": {Language.ENGLISH: "SWR", Language.SPANISH: "ROE"},
    "plot.smith": {Language.ENGLISH: "Smith chart", Language.SPANISH: "Carta de Smith"},
    "smith.plane": {
        Language.ENGLISH: "Reference plane",
        Language.SPANISH: "Plano de referencia",
    },
    "smith.plane.simulated": {
        Language.ENGLISH: "As simulated",
        Language.SPANISH: "Según simulación",
    },
    "smith.plane.antenna": {
        Language.ENGLISH: "Antenna feedpoint",
        Language.SPANISH: "Punto de alimentación",
    },
    "smith.plane.feed_line": {
        Language.ENGLISH: "Feed line only",
        Language.SPANISH: "Solo línea de alimentación",
    },
    "smith.frequency": {
        Language.ENGLISH: "Marker frequency",
        Language.SPANISH: "Frecuencia del marcador",
    },
    "smith.measurement": {
        Language.ENGLISH: "Measured overlay",
        Language.SPANISH: "Superposición medida",
    },
    "smith.measurement.none": {
        Language.ENGLISH: "None",
        Language.SPANISH: "Ninguna",
    },
    "smith.no_data": {
        Language.ENGLISH: "No impedance data to plot.",
        Language.SPANISH: "No hay datos de impedancia para graficar.",
    },
    "smith.axis_hint": {
        Language.ENGLISH: "Resistance circles and reactance arcs are normalized to Z0.",
        Language.SPANISH: "Los círculos de resistencia y arcos de reactancia están normalizados a Z0.",
    },
    "smith.legend_simulated": {
        Language.ENGLISH: "Simulated",
        Language.SPANISH: "Simulada",
    },
    "smith.legend_measured": {
        Language.ENGLISH: "Measured",
        Language.SPANISH: "Medida",
    },
    "smith.summary": {
        Language.ENGLISH: "Z0 {z0} Ω · {count} points · {plane}",
        Language.SPANISH: "Z0 {z0} Ω · {count} puntos · {plane}",
    },
    "smith.target": {
        Language.ENGLISH: "Z0",
        Language.SPANISH: "Z0",
    },
    "smith.note.simulated": {
        Language.ENGLISH: (
            "As simulated includes the project feed line, matching network, "
            "balun, and ideal transformer."
        ),
        Language.SPANISH: (
            "La vista simulada incluye la línea de alimentación, la red de "
            "adaptación, el balun y el transformador ideal del proyecto."
        ),
    },
    "smith.note.antenna": {
        Language.ENGLISH: (
            "Raw primary-source impedance before the ideal feed transformer; "
            "feed line and matching network are not applied."
        ),
        Language.SPANISH: (
            "Impedancia cruda de la fuente primaria antes del transformador "
            "ideal; no se aplican línea ni red de adaptación."
        ),
    },
    "smith.note.feed_line": {
        Language.ENGLISH: ("Project feed-line-only preview; the matching network is not applied."),
        Language.SPANISH: (
            "Vista previa solo con la línea del proyecto; no se aplica la red de adaptación."
        ),
    },
    "smith.measured_note": {
        Language.ENGLISH: (
            "Measured points use display Z0 = {z0} Ω; the measurement reference is {measured_z0} Ω."
        ),
        Language.SPANISH: (
            "Los puntos medidos usan Z0 de pantalla = {z0} Ω; la referencia de "
            "la medición es {measured_z0} Ω."
        ),
    },
    "smith.export_title": {
        Language.ENGLISH: "Export Smith chart",
        Language.SPANISH: "Exportar carta de Smith",
    },
    "smith.export_png": {
        Language.ENGLISH: "PNG...",
        Language.SPANISH: "PNG...",
    },
    "smith.reset_view": {
        Language.ENGLISH: "Reset view",
        Language.SPANISH: "Restablecer vista",
    },
    "smith.export_svg": {
        Language.ENGLISH: "SVG...",
        Language.SPANISH: "SVG...",
    },
    "smith.export_csv": {
        Language.ENGLISH: "CSV...",
        Language.SPANISH: "CSV...",
    },
    "smith.export_filter_png": {
        Language.ENGLISH: "PNG image (*.png)",
        Language.SPANISH: "Imagen PNG (*.png)",
    },
    "smith.export_filter_svg": {
        Language.ENGLISH: "SVG image (*.svg)",
        Language.SPANISH: "Imagen SVG (*.svg)",
    },
    "smith.export_filter_csv": {
        Language.ENGLISH: "CSV file (*.csv)",
        Language.SPANISH: "Archivo CSV (*.csv)",
    },
    "smith.feed_group": {
        Language.ENGLISH: "Feed-line preview",
        Language.SPANISH: "Vista previa de línea de alimentación",
    },
    "smith.feed_length": {
        Language.ENGLISH: "Length",
        Language.SPANISH: "Longitud",
    },
    "smith.feed_z0": {
        Language.ENGLISH: "Z0",
        Language.SPANISH: "Z0",
    },
    "smith.feed_vf": {
        Language.ENGLISH: "Velocity factor",
        Language.SPANISH: "Factor de velocidad",
    },
    "smith.feed_note": {
        Language.ENGLISH: (
            "Lossless preview applied to the antenna feedpoint; the project feed line is unchanged."
        ),
        Language.SPANISH: (
            "Vista previa sin pérdidas aplicada al punto de alimentación de la "
            "antena; la línea del proyecto no cambia."
        ),
    },
    "smith.match.edit": {
        Language.ENGLISH: "Edit components...",
        Language.SPANISH: "Editar componentes...",
    },
    "smith.match_group": {
        Language.ENGLISH: "Matching preview",
        Language.SPANISH: "Vista previa de adaptación",
    },
    "smith.match_topology": {
        Language.ENGLISH: "Topology",
        Language.SPANISH: "Topología",
    },
    "smith.match_q": {
        Language.ENGLISH: "Design Q (0 = auto)",
        Language.SPANISH: "Q de diseño (0 = automática)",
    },
    "smith.match.l": {
        Language.ENGLISH: "L",
        Language.SPANISH: "L",
    },
    "smith.match.pi": {
        Language.ENGLISH: "Pi",
        Language.SPANISH: "Pi",
    },
    "smith.match.t": {
        Language.ENGLISH: "T",
        Language.SPANISH: "T",
    },
    "smith.match.input": {
        Language.ENGLISH: "input",
        Language.SPANISH: "entrada",
    },
    "smith.match.output": {
        Language.ENGLISH: "output",
        Language.SPANISH: "salida",
    },
    "smith.match.none_component": {
        Language.ENGLISH: "—",
        Language.SPANISH: "—",
    },
    "smith.match.no_solution": {
        Language.ENGLISH: "No solution for this topology at the marker.",
        Language.SPANISH: "Sin solución para esta topología en el marcador.",
    },
    "smith.match.no_data": {
        Language.ENGLISH: "No impedance data to design the network.",
        Language.SPANISH: "No hay datos de impedancia para diseñar la red.",
    },
    "smith.match.summary_l": {
        Language.ENGLISH: "L: series {series}, shunt {shunt} ({side})",
        Language.SPANISH: "L: serie {series}, paralelo {shunt} ({side})",
    },
    "smith.match.summary_pi": {
        Language.ENGLISH: "Pi: input {input}, series {series}, output {output}",
        Language.SPANISH: "Pi: entrada {input}, serie {series}, salida {output}",
    },
    "smith.match.summary_t": {
        Language.ENGLISH: "T: input {input}, shunt {shunt}, output {output}",
        Language.SPANISH: "T: entrada {input}, paralelo {shunt}, salida {output}",
    },
    "smith.match.q_summary": {
        Language.ENGLISH: "Q {q}",
        Language.SPANISH: "Q {q}",
    },
    "smith.unit_uh": {
        Language.ENGLISH: "µH",
        Language.SPANISH: "µH",
    },
    "smith.unit_pf": {
        Language.ENGLISH: "pF",
        Language.SPANISH: "pF",
    },
    "smith.preview.feed_line": {
        Language.ENGLISH: "Feed-line preview",
        Language.SPANISH: "Vista previa de línea",
    },
    "smith.preview.matching": {
        Language.ENGLISH: "Matching preview",
        Language.SPANISH: "Vista previa de adaptación",
    },
    "smith.legend_preview": {
        Language.ENGLISH: "Preview",
        Language.SPANISH: "Vista previa",
    },
    "tuner.title": {
        Language.ENGLISH: "Tuner matchability",
        Language.SPANISH: "Compatibilidad del sintonizador",
    },
    "tuner.topology": {
        Language.ENGLISH: "Topology",
        Language.SPANISH: "Topología",
    },
    "tuner.rows": {
        Language.ENGLISH: "Table rows",
        Language.SPANISH: "Filas de la tabla",
    },
    "tuner.rows.frequencies": {
        Language.ENGLISH: "Simulated frequencies",
        Language.SPANISH: "Frecuencias simuladas",
    },
    "tuner.rows.bands": {
        Language.ENGLISH: "Amateur bands (worst point)",
        Language.SPANISH: "Bandas de radioaficionado (peor punto)",
    },
    "tuner.series": {
        Language.ENGLISH: "Component series",
        Language.SPANISH: "Serie de componentes",
    },
    "tuner.series_ideal": {
        Language.ENGLISH: "Ideal values",
        Language.SPANISH: "Valores ideales",
    },
    "tuner.series_e12": {
        Language.ENGLISH: "E12",
        Language.SPANISH: "E12",
    },
    "tuner.series_e24": {
        Language.ENGLISH: "E24",
        Language.SPANISH: "E24",
    },
    "tuner.q": {
        Language.ENGLISH: "Design Q (0 = auto)",
        Language.SPANISH: "Q de diseño (0 = automática)",
    },
    "tuner.power": {
        Language.ENGLISH: "Input power",
        Language.SPANISH: "Potencia de entrada",
    },
    "tuner.c_min": {
        Language.ENGLISH: "Minimum capacitance",
        Language.SPANISH: "Capacidad mínima",
    },
    "tuner.c_max": {
        Language.ENGLISH: "Maximum capacitance",
        Language.SPANISH: "Capacidad máxima",
    },
    "tuner.l_min": {
        Language.ENGLISH: "Minimum inductance",
        Language.SPANISH: "Inductancia mínima",
    },
    "tuner.l_max": {
        Language.ENGLISH: "Maximum inductance",
        Language.SPANISH: "Inductancia máxima",
    },
    "tuner.v_max": {
        Language.ENGLISH: "Max branch voltage (0 = off)",
        Language.SPANISH: "Tensión máxima por rama (0 = off)",
    },
    "tuner.i_max": {
        Language.ENGLISH: "Max branch current (0 = off)",
        Language.SPANISH: "Corriente máxima por rama (0 = off)",
    },
    "tuner.note": {
        Language.ENGLISH: (
            "Read-only check at the simulated frequencies. Generic ranges and "
            "branch limits are operator input, not a specific commercial tuner "
            "model or component database; losses are computed from the designed "
            "network and component Q."
        ),
        Language.SPANISH: (
            "Chequeo de solo lectura en las frecuencias simuladas. Los rangos y "
            "límites por rama son datos del operador, no un modelo de un "
            "sintonizador comercial ni una base de componentes; las pérdidas se "
            "calculan con la red diseñada y el Q de componentes."
        ),
    },
    "tuner.recompute": {
        Language.ENGLISH: "Recompute",
        Language.SPANISH: "Recalcular",
    },
    "tuner.status.matched": {
        Language.ENGLISH: "Matched",
        Language.SPANISH: "Adaptable",
    },
    "tuner.status.best_effort": {
        Language.ENGLISH: "Best effort",
        Language.SPANISH: "Mejor esfuerzo",
    },
    "tuner.status.bypass": {
        Language.ENGLISH: "Bypass",
        Language.SPANISH: "Derivación",
    },
    "tuner.status.out_of_range": {
        Language.ENGLISH: "Out of range",
        Language.SPANISH: "Fuera de rango",
    },
    "tuner.status.no_solution": {
        Language.ENGLISH: "No solution",
        Language.SPANISH: "Sin solución",
    },
    "tuner.limit.capacitance_min": {
        Language.ENGLISH: "C below range",
        Language.SPANISH: "C por debajo del rango",
    },
    "tuner.limit.capacitance_max": {
        Language.ENGLISH: "C above range",
        Language.SPANISH: "C por encima del rango",
    },
    "tuner.limit.inductance_min": {
        Language.ENGLISH: "L below range",
        Language.SPANISH: "L por debajo del rango",
    },
    "tuner.limit.inductance_max": {
        Language.ENGLISH: "L above range",
        Language.SPANISH: "L por encima del rango",
    },
    "tuner.column.frequency": {
        Language.ENGLISH: "Frequency (MHz)",
        Language.SPANISH: "Frecuencia (MHz)",
    },
    "tuner.column.band": {
        Language.ENGLISH: "Band",
        Language.SPANISH: "Banda",
    },
    "tuner.column.resistance": {
        Language.ENGLISH: "R (Ω)",
        Language.SPANISH: "R (Ω)",
    },
    "tuner.column.reactance": {
        Language.ENGLISH: "X (Ω)",
        Language.SPANISH: "X (Ω)",
    },
    "tuner.column.status": {
        Language.ENGLISH: "Status",
        Language.SPANISH: "Estado",
    },
    "tuner.column.swr": {
        Language.ENGLISH: "SWR",
        Language.SPANISH: "ROE",
    },
    "tuner.column.loss": {
        Language.ENGLISH: "Loss (dB)",
        Language.SPANISH: "Pérdida (dB)",
    },
    "tuner.column.limiting": {
        Language.ENGLISH: "Limiting part",
        Language.SPANISH: "Componente limitante",
    },
    "tuner.column.input_voltage": {
        Language.ENGLISH: "Vin (V)",
        Language.SPANISH: "Vin (V)",
    },
    "tuner.column.input_current": {
        Language.ENGLISH: "Iin (A)",
        Language.SPANISH: "Iin (A)",
    },
    "tuner.column.load_voltage": {
        Language.ENGLISH: "Vload (V)",
        Language.SPANISH: "Vcarga (V)",
    },
    "tuner.column.load_current": {
        Language.ENGLISH: "Iload (A)",
        Language.SPANISH: "Icarga (A)",
    },
    "tuner.branch.series": {
        Language.ENGLISH: "series",
        Language.SPANISH: "serie",
    },
    "tuner.branch.shunt": {
        Language.ENGLISH: "shunt",
        Language.SPANISH: "paralelo",
    },
    "tuner.branch.input_shunt": {
        Language.ENGLISH: "input shunt",
        Language.SPANISH: "paralelo de entrada",
    },
    "tuner.branch.output_shunt": {
        Language.ENGLISH: "output shunt",
        Language.SPANISH: "paralelo de salida",
    },
    "tuner.branch.input_series": {
        Language.ENGLISH: "input series",
        Language.SPANISH: "serie de entrada",
    },
    "tuner.branch.output_series": {
        Language.ENGLISH: "output series",
        Language.SPANISH: "serie de salida",
    },
    "tuner.branch_detail_value": {
        Language.ENGLISH: "{branch}: {voltage} V / {current} A",
        Language.SPANISH: "{branch}: {voltage} V / {current} A",
    },
    "tuner.branch_detail_none": {
        Language.ENGLISH: "No matching network is active for this row; branch stresses are unavailable.",
        Language.SPANISH: "No hay una red de adaptación activa para esta fila; no hay tensiones ni corrientes por rama.",
    },
    "tuner.sweep_worst_all": {
        Language.ENGLISH: "Worst of {count} simulated points in band. {detail}",
        Language.SPANISH: "Peor de {count} puntos simulados en la banda. {detail}",
    },
    "tuner.sweep_worst_sampled": {
        Language.ENGLISH: "Worst of {sampled} sampled points ({available} in band). {detail}",
        Language.SPANISH: "Peor de {sampled} puntos muestreados ({available} en la banda). {detail}",
    },
    "tuner.branch_over_voltage": {
        Language.ENGLISH: "over {voltage} V",
        Language.SPANISH: "supera {voltage} V",
    },
    "tuner.branch_over_current": {
        Language.ENGLISH: "over {current} A",
        Language.SPANISH: "supera {current} A",
    },
    "tuner.branch_over_both": {
        Language.ENGLISH: "over {voltage} V and {current} A",
        Language.SPANISH: "supera {voltage} V y {current} A",
    },
    "tuner.branch_ratings_over": {
        Language.ENGLISH: "Over branch limits ({limits}). {detail}",
        Language.SPANISH: "Fuera de los límites por rama ({limits}). {detail}",
    },
    "tuner.branch_ratings_within": {
        Language.ENGLISH: "Within branch limits ({limits}). {detail}",
        Language.SPANISH: "Dentro de los límites por rama ({limits}). {detail}",
    },
    "plot.pattern": {
        Language.ENGLISH: "Power gain pattern",
        Language.SPANISH: "Patrón de ganancia de potencia",
    },
    "results.none": {
        Language.ENGLISH: "No simulation results yet.",
        Language.SPANISH: "Todavía no hay resultados de simulación.",
    },
    "results.status": {Language.ENGLISH: "Status", Language.SPANISH: "Estado"},
    "results.solver": {Language.ENGLISH: "Solver", Language.SPANISH: "Motor"},
    "results.duration": {Language.ENGLISH: "Duration", Language.SPANISH: "Duración"},
    "results.fingerprint": {Language.ENGLISH: "Fingerprint", Language.SPANISH: "Huella"},
    "results.frequency_count": {Language.ENGLISH: "Frequencies", Language.SPANISH: "Frecuencias"},
    "results.decision_metrics": {
        Language.ENGLISH: "Decision metrics",
        Language.SPANISH: "Métricas de decisión",
    },
    "results.metric.bandwidth": {
        Language.ENGLISH: "2:1 bandwidth",
        Language.SPANISH: "Ancho de banda 2:1",
    },
    "results.metric.unbracketed": {
        Language.ENGLISH: "unbracketed (sweep edge)",
        Language.SPANISH: "sin bordes (límite del barrido)",
    },
    "results.metric.unavailable": {
        Language.ENGLISH: "unavailable",
        Language.SPANISH: "no disponible",
    },
    "results.band_edge": {
        Language.ENGLISH: "{band} band edge",
        Language.SPANISH: "Borde de banda de {band}",
    },
    "results.metric.hpbw_azimuth": {
        Language.ENGLISH: "HPBW azimuth",
        Language.SPANISH: "HPBW azimut",
    },
    "results.metric.hpbw_elevation": {
        Language.ENGLISH: "HPBW elevation",
        Language.SPANISH: "HPBW elevación",
    },
    "results.metric.front_to_back": {
        Language.ENGLISH: "Front-to-back",
        Language.SPANISH: "Relación delante/atrás",
    },
    "results.metric.sidelobe": {
        Language.ENGLISH: "Sidelobe level",
        Language.SPANISH: "Nivel de lóbulo lateral",
    },
    "results.metric.takeoff": {
        Language.ENGLISH: "Takeoff angle",
        Language.SPANISH: "Ángulo de salida",
    },
    "results.metric.efficiency": {
        Language.ENGLISH: "Efficiency",
        Language.SPANISH: "Eficiencia",
    },
    "results.metric.directivity": {
        Language.ENGLISH: "Directivity",
        Language.SPANISH: "Directividad",
    },
    "results.metric.realized": {
        Language.ENGLISH: "Realized gain",
        Language.SPANISH: "Ganancia realizada",
    },
    "results.metric.axial_ratio": {
        Language.ENGLISH: "Axial ratio",
        Language.SPANISH: "Relación axial",
    },
    "results.metric.polarization": {
        Language.ENGLISH: "Polarization sense",
        Language.SPANISH: "Sentido de polarización",
    },
    "results.metric.cp_gain": {
        Language.ENGLISH: "Co-pol CP gain",
        Language.SPANISH: "Ganancia CP copolar",
    },
    "results.metric.xpd": {
        Language.ENGLISH: "Cross-pol discrimination",
        Language.SPANISH: "Discriminación cross-pol",
    },
    "results.metric.resolution": {
        Language.ENGLISH: "Pattern resolution",
        Language.SPANISH: "Resolución del patrón",
    },
    "results.gain_summary": {
        Language.ENGLISH: (
            "Power gain {gain} · Directivity {directivity} · Realized gain {realized}"
        ),
        Language.SPANISH: (
            "Ganancia de potencia {gain} · Directividad {directivity} · "
            "Ganancia realizada {realized}"
        ),
    },
    "results.link_summary": {
        Language.ENGLISH: (
            "Mismatch {mismatch} · line {line} · branch {branch} · network {network} · "
            "isolation {isolation} · balun {balun} · transformer {transformer} at "
            "{frequency} MHz"
        ),
        Language.SPANISH: (
            "Desadaptación {mismatch} · línea {line} · ramas {branch} · red {network} · "
            "aislamiento {isolation} · balun {balun} · transformador {transformer} a "
            "{frequency} MHz"
        ),
    },
    "results.summary": {
        Language.ENGLISH: "{status} · {solver} · {frequencies} frequencies · {duration:.3f} s · {fingerprint}",
        Language.SPANISH: "{status} · {solver} · {frequencies} frecuencias · {duration:.3f} s · {fingerprint}",
    },
    "band.note.quagi": {
        Language.ENGLISH: (
            "Current band only; the published reference geometry is scaled to the "
            "design frequency and matching is not modeled."
        ),
        Language.SPANISH: (
            "Solo la banda actual; la geometría de referencia publicada se escala a "
            "la frecuencia de diseño y la adaptación no está modelada."
        ),
    },
    "band.note.phased_beam": {
        Language.ENGLISH: (
            "Current band only; the reference geometry is scaled to the design "
            "frequency and matching is not modeled."
        ),
        Language.SPANISH: (
            "Solo la banda actual; la geometría de referencia se escala a la "
            "frecuencia de diseño y la adaptación no está modelada."
        ),
    },
    "band.note.terminated_loop": {
        Language.ENGLISH: "Receive loop; verify the termination and ground model for the current band.",
        Language.SPANISH: "Lazo receptor; verific\u00e1 la terminaci\u00f3n y el modelo de suelo para la banda actual.",
    },
    "band.note.trapped_vertical": {
        Language.ENGLISH: "Trapped vertical bands; verify per-band resonance, SWR, and the ground/radial model.",
        Language.SPANISH: "Bandas de vertical con trampas; verificá resonancia, ROE y modelo de suelo/radiales por banda.",
    },
    "band.note.eggbeater": {
        Language.ENGLISH: "Eggbeater/turnstile band; verify skyward circular polarization, axial ratio, and horizon pattern with the documented feed and ground model.",
        Language.SPANISH: "Banda de eggbeater/turnstile; verificá polarización circular cenital, relación axial y patrón de horizonte con el modelo de alimentación y suelo documentado.",
    },
}
