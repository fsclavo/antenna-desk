# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Small English/Spanish translation layer for the Phase 3 UI."""

from __future__ import annotations

from enum import StrEnum

from .evidence_i18n import EVIDENCE_SPANISH
from .report_i18n import REPORT_SPANISH


class Language(StrEnum):
    ENGLISH = "en"
    SPANISH = "es"


_TRANSLATIONS: dict[str, dict[Language, str]] = {
    "app.title": {
        Language.ENGLISH: "AntennaDesk — Antenna Designer",
        Language.SPANISH: "AntennaDesk — Diseñador de antenas",
    },
    "app.untitled": {
        Language.ENGLISH: "Untitled",
        Language.SPANISH: "Sin título",
    },
    "start.title": {
        Language.ENGLISH: "Start an antenna project",
        Language.SPANISH: "Iniciá un proyecto de antena",
    },
    "start.description": {
        Language.ENGLISH: (
            "Create a project from a template, or open an existing .antennadesk file."
        ),
        Language.SPANISH: (
            "Creá un proyecto a partir de una plantilla o abrí un archivo .antennadesk existente."
        ),
    },
    "start.flow": {
        Language.ENGLISH: (
            "Typical flow: choose a template, estimate dimensions if needed, "
            "refine the design, then simulate."
        ),
        Language.SPANISH: (
            "Flujo típico: elegí una plantilla, estimá las dimensiones si hace "
            "falta, refiná el diseño y después simulá."
        ),
    },
    "workflow.mode_label": {
        Language.ENGLISH: "Mode",
        Language.SPANISH: "Modo",
    },
    "workflow.mode.guided": {
        Language.ENGLISH: "Guided",
        Language.SPANISH: "Guiado",
    },
    "workflow.mode.standard": {
        Language.ENGLISH: "Standard",
        Language.SPANISH: "Estándar",
    },
    "workflow.mode.advanced": {
        Language.ENGLISH: "Advanced",
        Language.SPANISH: "Avanzado",
    },
    "workflow.panel_title": {
        Language.ENGLISH: "Next step",
        Language.SPANISH: "Próximo paso",
    },
    "workflow.show_advanced": {
        Language.ENGLISH: "Show advanced options",
        Language.SPANISH: "Mostrar opciones avanzadas",
    },
    "workflow.next.create_project.title": {
        Language.ENGLISH: "Start a project",
        Language.SPANISH: "Iniciá un proyecto",
    },
    "workflow.next.create_project.body": {
        Language.ENGLISH: ("Create an antenna from the catalog or open an existing project."),
        Language.SPANISH: ("Creá una antena desde el catálogo o abrí un proyecto existente."),
    },
    "workflow.next.create_project.action": {
        Language.ENGLISH: "New Antenna...",
        Language.SPANISH: "Nueva antena...",
    },
    "workflow.next.configure_solver.title": {
        Language.ENGLISH: "Configure the solver",
        Language.SPANISH: "Configurá el solver",
    },
    "workflow.next.configure_solver.body": {
        Language.ENGLISH: (
            "AntennaDesk needs nec2c to simulate. Locate the executable and "
            "then return to this design."
        ),
        Language.SPANISH: (
            "AntennaDesk necesita nec2c para simular. Ubicá el ejecutable y volvé a este diseño."
        ),
    },
    "workflow.next.configure_solver.action": {
        Language.ENGLISH: "Locate solver...",
        Language.SPANISH: "Ubicar solver...",
    },
    "workflow.next.simulate.title": {
        Language.ENGLISH: "Simulate the design",
        Language.SPANISH: "Simulá el diseño",
    },
    "workflow.next.simulate.body": {
        Language.ENGLISH: (
            "Run the solver to get impedance, SWR, gain, and the radiation pattern."
        ),
        Language.SPANISH: (
            "Ejecutá el solver para obtener impedancia, ROE, ganancia y patrón de radiación."
        ),
    },
    "workflow.next.simulate.action": {
        Language.ENGLISH: "Simulate",
        Language.SPANISH: "Simular",
    },
    "workflow.next.review_diagnostics.title": {
        Language.ENGLISH: "Review the diagnostics",
        Language.SPANISH: "Revisá los diagnósticos",
    },
    "workflow.next.review_diagnostics.body": {
        Language.ENGLISH: (
            "The last run finished with warnings or errors. Check the diagnostics "
            "before building or comparing."
        ),
        Language.SPANISH: (
            "La última corrida terminó con advertencias o errores. Revisá los "
            "diagnósticos antes de construir o comparar."
        ),
    },
    "workflow.next.review_diagnostics.action": {
        Language.ENGLISH: "View diagnostics",
        Language.SPANISH: "Ver diagnósticos",
    },
    "workflow.next.review_swr.title": {
        Language.ENGLISH: "Review the match",
        Language.SPANISH: "Revisá la adaptación",
    },
    "workflow.next.review_swr.body": {
        Language.ENGLISH: (
            "The SWR at the design frequency is above 2:1. Inspect the impedance "
            "and consider a matching network, a length adjustment, or a different "
            "feed point."
        ),
        Language.SPANISH: (
            "La ROE en la frecuencia de diseño supera 2:1. Revisá la impedancia y "
            "considerá una red de adaptación, un ajuste de longitud u otro punto "
            "de alimentación."
        ),
    },
    "workflow.next.review_swr.action": {
        Language.ENGLISH: "Review impedance",
        Language.SPANISH: "Revisar impedancia",
    },
    "workflow.next.build_sheet.title": {
        Language.ENGLISH: "Prepare the construction sheet",
        Language.SPANISH: "Prepará la hoja de construcción",
    },
    "workflow.next.build_sheet.body": {
        Language.ENGLISH: (
            "The design is simulated. Generate the construction sheet to check "
            "dimensions, the wire schedule, and the bill of materials."
        ),
        Language.SPANISH: (
            "El diseño está simulado. Generá la hoja de construcción para revisar "
            "dimensiones, el listado de hilos y la lista de materiales."
        ),
    },
    "workflow.next.build_sheet.action": {
        Language.ENGLISH: "Open construction sheet",
        Language.SPANISH: "Abrir hoja de construcción",
    },
    "workflow.next.measure.title": {
        Language.ENGLISH: "Measure the built antenna",
        Language.SPANISH: "Medí la antena construida",
    },
    "workflow.next.measure.body": {
        Language.ENGLISH: (
            "Import a VNA CSV or Touchstone file to compare the real antenna with the model. "
            "This closes the design loop."
        ),
        Language.SPANISH: (
            "Importá un CSV de VNA o un archivo Touchstone para comparar la antena real "
            "con el modelo. Así cerrás el ciclo de diseño."
        ),
    },
    "workflow.next.measure.action": {
        Language.ENGLISH: "Import VNA Data...",
        Language.SPANISH: "Importar datos de VNA...",
    },
    "workflow.next.compare_measurement.title": {
        Language.ENGLISH: "Compare measured and simulated",
        Language.SPANISH: "Compará medido y simulado",
    },
    "workflow.next.compare_measurement.body": {
        Language.ENGLISH: (
            "Open the Measurements tab to compare SWR, R, X, and resonance with the simulation."
        ),
        Language.SPANISH: (
            "Abrí la pestaña Mediciones para comparar ROE, R, X y resonancia con la simulación."
        ),
    },
    "workflow.next.compare_measurement.action": {
        Language.ENGLISH: "Compare measurement",
        Language.SPANISH: "Comparar medición",
    },
    "workflow.next.complete.title": {
        Language.ENGLISH: "Design loop complete",
        Language.SPANISH: "Ciclo de diseño completo",
    },
    "workflow.next.complete.body": {
        Language.ENGLISH: (
            "You have a simulated design, a construction sheet, and a measurement "
            "comparison. Export the report or start another design."
        ),
        Language.SPANISH: (
            "Tenés un diseño simulado, una hoja de construcción y una comparación "
            "de mediciones. Exportá el informe o empezá otro diseño."
        ),
    },
    "workflow.next.complete.action": {
        Language.ENGLISH: "Export PDF report",
        Language.SPANISH: "Exportar informe PDF",
    },
    "installation.title": {
        Language.ENGLISH: "Installation profiles",
        Language.SPANISH: "Perfiles de instalación",
    },
    "installation.hint": {
        Language.ENGLISH: (
            "Describe the site envelope and constraints. Profiles are metadata: "
            "they do not change the antenna model by themselves."
        ),
        Language.SPANISH: (
            "Describí el entorno y las restricciones del sitio. Los perfiles son "
            "metadatos: no cambian el modelo de antena por sí solos."
        ),
    },
    "installation.profiles": {
        Language.ENGLISH: "Saved installation profiles",
        Language.SPANISH: "Perfiles de instalación guardados",
    },
    "installation.name": {
        Language.ENGLISH: "Profile name",
        Language.SPANISH: "Nombre del perfil",
    },
    "installation.available_height": {
        Language.ENGLISH: "Available height",
        Language.SPANISH: "Altura disponible",
    },
    "installation.available_width": {
        Language.ENGLISH: "Available horizontal space",
        Language.SPANISH: "Espacio horizontal disponible",
    },
    "installation.orientation": {
        Language.ENGLISH: "Orientation",
        Language.SPANISH: "Orientación",
    },
    "installation.support": {
        Language.ENGLISH: "Support",
        Language.SPANISH: "Soporte",
    },
    "installation.ground": {
        Language.ENGLISH: "Ground preset",
        Language.SPANISH: "Suelo de referencia",
    },
    "installation.notes": {
        Language.ENGLISH: "Notes",
        Language.SPANISH: "Notas",
    },
    "installation.notes_placeholder": {
        Language.ENGLISH: "Roof, tree, mast, restrictions, access, and other site notes.",
        Language.SPANISH: "Techo, árbol, mástil, restricciones, acceso y otras notas del sitio.",
    },
    "installation.image_reference": {
        Language.ENGLISH: "Image reference",
        Language.SPANISH: "Referencia de imagen",
    },
    "installation.add": {
        Language.ENGLISH: "Add",
        Language.SPANISH: "Agregar",
    },
    "installation.duplicate": {
        Language.ENGLISH: "Duplicate",
        Language.SPANISH: "Duplicar",
    },
    "installation.remove": {
        Language.ENGLISH: "Remove",
        Language.SPANISH: "Quitar",
    },
    "installation.edit": {
        Language.ENGLISH: "Edit profile...",
        Language.SPANISH: "Editar perfil...",
    },
    "installation.browse": {
        Language.ENGLISH: "Browse...",
        Language.SPANISH: "Examinar...",
    },
    "installation.default_name": {
        Language.ENGLISH: "Site {index}",
        Language.SPANISH: "Sitio {index}",
    },
    "installation.copy_name": {
        Language.ENGLISH: "{name} copy",
        Language.SPANISH: "{name} (copia)",
    },
    "installation.active_note": {
        Language.ENGLISH: "The selected profile is the active one.",
        Language.SPANISH: "El perfil seleccionado es el activo.",
    },
    "installation.not_set": {
        Language.ENGLISH: "Not specified",
        Language.SPANISH: "Sin especificar",
    },
    "installation.none": {
        Language.ENGLISH: "No installation profile",
        Language.SPANISH: "Sin perfil de instalación",
    },
    "installation.none_hint": {
        Language.ENGLISH: (
            "Add a profile to record the available height, space, orientation, support, and ground."
        ),
        Language.SPANISH: (
            "Agregá un perfil para registrar la altura, el espacio, la orientación, "
            "el soporte y el suelo disponibles."
        ),
    },
    "installation.duplicate_name": {
        Language.ENGLISH: "Profile names must be unique.",
        Language.SPANISH: "Los nombres de perfil deben ser únicos.",
    },
    "installation.no_selection": {
        Language.ENGLISH: "Select an installation profile first.",
        Language.SPANISH: "Seleccioná primero un perfil de instalación.",
    },
    "installation.ground_none": {
        Language.ENGLISH: "Not specified",
        Language.SPANISH: "Sin especificar",
    },
    "installation.ground_free_space": {
        Language.ENGLISH: "Free space",
        Language.SPANISH: "Espacio libre",
    },
    "installation.ground_perfect": {
        Language.ENGLISH: "Perfect ground",
        Language.SPANISH: "Plano perfecto",
    },
    "installation.ground_custom": {
        Language.ENGLISH: "Custom / not listed",
        Language.SPANISH: "Personalizado / no listado",
    },
    "installation.ground_custom_value": {
        Language.ENGLISH: "Custom (eps_r={permittivity}, sigma={conductivity} S/m)",
        Language.SPANISH: "Personalizado (eps_r={permittivity}, sigma={conductivity} S/m)",
    },
    "installation.image_title": {
        Language.ENGLISH: "Select an installation image",
        Language.SPANISH: "Seleccionar una imagen de instalación",
    },
    "installation.image_filter": {
        Language.ENGLISH: "Images (*.png *.jpg *.jpeg *.webp *.bmp)",
        Language.SPANISH: "Imágenes (*.png *.jpg *.jpeg *.webp *.bmp)",
    },
    "installation.support.mast": {
        Language.ENGLISH: "Mast",
        Language.SPANISH: "Mástil",
    },
    "installation.support.tree": {
        Language.ENGLISH: "Tree",
        Language.SPANISH: "Árbol",
    },
    "installation.support.building": {
        Language.ENGLISH: "Building",
        Language.SPANISH: "Edificio",
    },
    "installation.support.fence": {
        Language.ENGLISH: "Fence",
        Language.SPANISH: "Cerca",
    },
    "installation.support.portable": {
        Language.ENGLISH: "Portable",
        Language.SPANISH: "Portátil",
    },
    "installation.support.other": {
        Language.ENGLISH: "Other",
        Language.SPANISH: "Otro",
    },
    "advisor.title": {
        Language.ENGLISH: "Antenna advisor",
        Language.SPANISH: "Asesor de antenas",
    },
    "advisor.hint": {
        Language.ENGLISH: (
            "Describe your bands and site. The advisor applies hard constraints "
            "and shows up to three practical alternatives. It does not simulate "
            "every candidate; open one to refine it with the solver."
        ),
        Language.SPANISH: (
            "Describí tus bandas y tu sitio. El asesor aplica restricciones duras "
            "y muestra hasta tres alternativas prácticas. No simula todos los "
            "candidatos; abrí uno para refinarlo con el solver."
        ),
    },
    "advisor.criteria": {
        Language.ENGLISH: "Your constraints",
        Language.SPANISH: "Tus restricciones",
    },
    "advisor.bands": {
        Language.ENGLISH: "Bands",
        Language.SPANISH: "Bandas",
    },
    "advisor.height": {
        Language.ENGLISH: "Available height",
        Language.SPANISH: "Altura disponible",
    },
    "advisor.width": {
        Language.ENGLISH: "Available horizontal space",
        Language.SPANISH: "Espacio horizontal disponible",
    },
    "advisor.not_set": {
        Language.ENGLISH: "Not specified",
        Language.SPANISH: "Sin especificar",
    },
    "advisor.installation": {
        Language.ENGLISH: "Installation",
        Language.SPANISH: "Instalación",
    },
    "advisor.permanent": {
        Language.ENGLISH: "Permanent",
        Language.SPANISH: "Permanente",
    },
    "advisor.portable": {
        Language.ENGLISH: "Portable",
        Language.SPANISH: "Portátil",
    },
    "advisor.intent": {
        Language.ENGLISH: "Main use",
        Language.SPANISH: "Uso principal",
    },
    "advisor.intent.nvis": {
        Language.ENGLISH: "NVIS / local",
        Language.SPANISH: "NVIS / local",
    },
    "advisor.intent.regional": {
        Language.ENGLISH: "Regional",
        Language.SPANISH: "Regional",
    },
    "advisor.intent.dx": {
        Language.ENGLISH: "DX",
        Language.SPANISH: "DX",
    },
    "advisor.intent.receive": {
        Language.ENGLISH: "Receive only",
        Language.SPANISH: "Solo recepción",
    },
    "advisor.tuner": {
        Language.ENGLISH: "I have an antenna tuner",
        Language.SPANISH: "Tengo un sintonizador de antena",
    },
    "advisor.complexity": {
        Language.ENGLISH: "Maximum construction effort",
        Language.SPANISH: "Esfuerzo máximo de construcción",
    },
    "advisor.complexity.simple": {
        Language.ENGLISH: "Simple",
        Language.SPANISH: "Simple",
    },
    "advisor.complexity.moderate": {
        Language.ENGLISH: "Moderate",
        Language.SPANISH: "Moderado",
    },
    "advisor.complexity.advanced": {
        Language.ENGLISH: "Advanced",
        Language.SPANISH: "Avanzado",
    },
    "advisor.directionality": {
        Language.ENGLISH: "Pattern preference",
        Language.SPANISH: "Preferencia de patrón",
    },
    "advisor.directionality.any": {
        Language.ENGLISH: "No preference",
        Language.SPANISH: "Sin preferencia",
    },
    "advisor.directionality.omni": {
        Language.ENGLISH: "Omnidirectional",
        Language.SPANISH: "Omnidireccional",
    },
    "advisor.directionality.directional": {
        Language.ENGLISH: "Directional",
        Language.SPANISH: "Direccional",
    },
    "advisor.multiband": {
        Language.ENGLISH: "One antenna should cover all selected bands",
        Language.SPANISH: "Una sola antena debe cubrir todas las bandas seleccionadas",
    },
    "advisor.find": {
        Language.ENGLISH: "Find antennas",
        Language.SPANISH: "Buscar antenas",
    },
    "advisor.results": {
        Language.ENGLISH: "Top matches",
        Language.SPANISH: "Mejores coincidencias",
    },
    "advisor.table.antenna": {
        Language.ENGLISH: "Antenna",
        Language.SPANISH: "Antena",
    },
    "advisor.table.fit": {
        Language.ENGLISH: "Fit",
        Language.SPANISH: "Encaje",
    },
    "advisor.table.bands": {
        Language.ENGLISH: "Bands",
        Language.SPANISH: "Bandas",
    },
    "advisor.table.space": {
        Language.ENGLISH: "Typical space",
        Language.SPANISH: "Espacio típico",
    },
    "advisor.table.height": {
        Language.ENGLISH: "Minimum height",
        Language.SPANISH: "Altura mínima",
    },
    "advisor.table.feed": {
        Language.ENGLISH: "Feed",
        Language.SPANISH: "Alimentación",
    },
    "advisor.table.complexity": {
        Language.ENGLISH: "Build",
        Language.SPANISH: "Construcción",
    },
    "advisor.open": {
        Language.ENGLISH: "Open selected design",
        Language.SPANISH: "Abrir diseño seleccionado",
    },
    "advisor.no_bands": {
        Language.ENGLISH: "Select at least one band.",
        Language.SPANISH: "Seleccioná al menos una banda.",
    },
    "advisor.no_match": {
        Language.ENGLISH: (
            "No catalog antenna fits all hard constraints. Try allowing a tuner, "
            "more space or height, fewer bands, or a simpler build."
        ),
        Language.SPANISH: (
            "Ninguna antena del catálogo cumple todas las restricciones duras. "
            "Probá permitir un sintonizador, más espacio o altura, menos bandas "
            "o una construcción más simple."
        ),
    },
    "advisor.blockers": {
        Language.ENGLISH: "Constraints that blocked candidates:",
        Language.SPANISH: "Restricciones que bloquearon candidatos:",
    },
    "advisor.blocker.bands": {
        Language.ENGLISH: "band coverage",
        Language.SPANISH: "cobertura de bandas",
    },
    "advisor.blocker.space": {
        Language.ENGLISH: "available space",
        Language.SPANISH: "espacio disponible",
    },
    "advisor.blocker.height": {
        Language.ENGLISH: "available height",
        Language.SPANISH: "altura disponible",
    },
    "advisor.blocker.portable": {
        Language.ENGLISH: "portable installation",
        Language.SPANISH: "instalación portátil",
    },
    "advisor.blocker.tuner": {
        Language.ENGLISH: "tuner required",
        Language.SPANISH: "sintonizador requerido",
    },
    "advisor.blocker.complexity": {
        Language.ENGLISH: "construction effort",
        Language.SPANISH: "esfuerzo de construcción",
    },
    "advisor.blocker.pattern": {
        Language.ENGLISH: "pattern preference",
        Language.SPANISH: "preferencia de patrón",
    },
    "advisor.fit.excellent": {
        Language.ENGLISH: "Excellent fit",
        Language.SPANISH: "Encaje excelente",
    },
    "advisor.fit.good": {
        Language.ENGLISH: "Good fit",
        Language.SPANISH: "Buen encaje",
    },
    "advisor.fit.conditional": {
        Language.ENGLISH: "Conditional",
        Language.SPANISH: "Condicional",
    },
    "advisor.feed.direct": {
        Language.ENGLISH: "Direct 50 Ω",
        Language.SPANISH: "Directa 50 Ω",
    },
    "advisor.feed.tuner": {
        Language.ENGLISH: "Tuner",
        Language.SPANISH: "Sintonizador",
    },
    "advisor.feed.transformer": {
        Language.ENGLISH: "Transformer",
        Language.SPANISH: "Transformador",
    },
    "advisor.feed.matching": {
        Language.ENGLISH: "Matching network",
        Language.SPANISH: "Red de adaptación",
    },
    "advisor.reason.covers_requested_bands": {
        Language.ENGLISH: "Covers all selected bands",
        Language.SPANISH: "Cubre todas las bandas seleccionadas",
    },
    "advisor.reason.covers_a_requested_band": {
        Language.ENGLISH: "Covers a selected band",
        Language.SPANISH: "Cubre una banda seleccionada",
    },
    "advisor.reason.fits_available_space": {
        Language.ENGLISH: "Fits the available space",
        Language.SPANISH: "Entra en el espacio disponible",
    },
    "advisor.reason.fits_available_height": {
        Language.ENGLISH: "Fits the available height",
        Language.SPANISH: "Entra en la altura disponible",
    },
    "advisor.reason.portable_supported": {
        Language.ENGLISH: "Suitable for portable use",
        Language.SPANISH: "Apta para uso portátil",
    },
    "advisor.reason.no_tuner_required": {
        Language.ENGLISH: "No tuner required",
        Language.SPANISH: "No requiere sintonizador",
    },
    "advisor.reason.tuner_optional": {
        Language.ENGLISH: "Tuner optional",
        Language.SPANISH: "Sintonizador opcional",
    },
    "advisor.reason.tuner_required": {
        Language.ENGLISH: "Tuner required",
        Language.SPANISH: "Requiere sintonizador",
    },
    "advisor.warning.height_below_recommended": {
        Language.ENGLISH: "Below the recommended height; the pattern may change.",
        Language.SPANISH: "Por debajo de la altura recomendada; el patrón puede cambiar.",
    },
    "advisor.warning.needs_tuner": {
        Language.ENGLISH: "Needs a tuner on at least some bands.",
        Language.SPANISH: "Necesita sintonizador en algunas bandas.",
    },
    "advisor.warning.intent_mismatch": {
        Language.ENGLISH: "Not the strongest match for the selected use.",
        Language.SPANISH: "No es la mejor opción para el uso seleccionado.",
    },
    "advisor.warning.space_tight": {
        Language.ENGLISH: "Fits, but with little clearance.",
        Language.SPANISH: "Entra, pero con poco margen.",
    },
    "advisor.warning.experimental_starting_point": {
        Language.ENGLISH: "Experimental starting point; verify with the solver.",
        Language.SPANISH: "Punto de partida experimental; verificá con el solver.",
    },
    "advisor.details.typical": {
        Language.ENGLISH: "Typical: gain {gain} · takeoff {takeoff} · bandwidth {bandwidth}",
        Language.SPANISH: "Típico: ganancia {gain} · salida {takeoff} · ancho de banda {bandwidth}",
    },
    "advisor.details.evidence": {
        Language.ENGLISH: "Evidence: {value}",
        Language.SPANISH: "Evidencia: {value}",
    },
    "advisor.details.reasons": {
        Language.ENGLISH: "Why it fits:",
        Language.SPANISH: "Por qué encaja:",
    },
    "advisor.details.warnings": {
        Language.ENGLISH: "Watch out:",
        Language.SPANISH: "Atención:",
    },
    "advisor.open_hint": {
        Language.ENGLISH: (
            "Opening a design opens its editor. Set the final frequency and use "
            "Estimate Dimensions there."
        ),
        Language.SPANISH: (
            "Abrir un diseño abre su editor. Ahí definí la frecuencia final y usá "
            "Estimar dimensiones."
        ),
    },
    "advisor.disclaimer": {
        Language.ENGLISH: (
            "Suitability values are planning heuristics, not validated construction dimensions."
        ),
        Language.SPANISH: (
            "Los valores de idoneidad son heurísticas de planificación, no "
            "dimensiones de construcción validadas."
        ),
    },
    "advisor.gain.low": {
        Language.ENGLISH: "low",
        Language.SPANISH: "baja",
    },
    "advisor.gain.medium": {
        Language.ENGLISH: "medium",
        Language.SPANISH: "media",
    },
    "advisor.gain.high": {
        Language.ENGLISH: "high",
        Language.SPANISH: "alta",
    },
    "advisor.takeoff.high": {
        Language.ENGLISH: "high angle",
        Language.SPANISH: "ángulo alto",
    },
    "advisor.takeoff.medium": {
        Language.ENGLISH: "medium angle",
        Language.SPANISH: "ángulo medio",
    },
    "advisor.takeoff.low": {
        Language.ENGLISH: "low angle",
        Language.SPANISH: "ángulo bajo",
    },
    "advisor.bandwidth.narrow": {
        Language.ENGLISH: "narrow",
        Language.SPANISH: "angosto",
    },
    "advisor.bandwidth.moderate": {
        Language.ENGLISH: "moderate",
        Language.SPANISH: "moderado",
    },
    "advisor.bandwidth.wide": {
        Language.ENGLISH: "wide",
        Language.SPANISH: "amplio",
    },
    "advisor.profile.wire_dipole.tradeoff": {
        Language.ENGLISH: (
            "Simple, inexpensive, and easy to tune. One band per dipole; height "
            "strongly affects the takeoff angle."
        ),
        Language.SPANISH: (
            "Simple, económico y fácil de sintonizar. Un dipolo por banda; la altura "
            "afecta mucho el ángulo de salida."
        ),
    },
    "advisor.profile.inverted_v.tradeoff": {
        Language.ENGLISH: (
            "Needs one high support and less horizontal span. Higher angle of "
            "radiation; good for local and NVIS work."
        ),
        Language.SPANISH: (
            "Necesita un soporte alto y menos espacio horizontal. Ángulo de radiación "
            "más alto; bueno para trabajo local y NVIS."
        ),
    },
    "advisor.profile.endfed.tradeoff": {
        Language.ENGLISH: (
            "One wire and a transformer; easy to deploy. Needs a counterpoise or a "
            "good installation return, and the feed line can affect SWR."
        ),
        Language.SPANISH: (
            "Un solo hilo y un transformador; fácil de instalar. Necesita contrapeso "
            "o un buen retorno de instalación, y la línea puede afectar la ROE."
        ),
    },
    "advisor.profile.ocfd.tradeoff": {
        Language.ENGLISH: (
            "Multiband with a 4:1 transformer; no tuner on the designed bands. Needs "
            "a longer span and a clear feed point."
        ),
        Language.SPANISH: (
            "Multibanda con transformador 4:1; sin sintonizador en las bandas de "
            "diseño. Necesita más luz y un punto de alimentación despejado."
        ),
    },
    "advisor.profile.g5rv.tradeoff": {
        Language.ENGLISH: (
            "Classic multiband wire with a matching section; a tuner is normally "
            "required. Long span and feed-line losses matter."
        ),
        Language.SPANISH: (
            "Hilo multibanda clásico con sección de adaptación; normalmente requiere "
            "sintonizador. Importan la luz y las pérdidas de la línea."
        ),
    },
    "advisor.profile.vertical.tradeoff": {
        Language.ENGLISH: (
            "Low angle and small footprint; needs a radial system or counterpoise. "
            "Ground and radial quality dominate efficiency."
        ),
        Language.SPANISH: (
            "Ángulo bajo y poca planta; necesita radiales o contrapeso. La calidad "
            "del suelo y de los radiales domina la eficiencia."
        ),
    },
    "advisor.profile.loop.tradeoff": {
        Language.ENGLISH: (
            "Quiet receive and broad pattern; needs a large horizontal footprint and "
            "a matching network."
        ),
        Language.SPANISH: (
            "Recepción más silenciosa y patrón amplio; necesita una planta horizontal "
            "grande y una red de adaptación."
        ),
    },
    "advisor.profile.yagi.tradeoff": {
        Language.ENGLISH: (
            "Directional gain and front-to-back; needs a boom, rotator, and careful "
            "tuning. Best for DX."
        ),
        Language.SPANISH: (
            "Ganancia directiva y relación frente-espalda; necesita boom, rotor y "
            "ajuste cuidadoso. Ideal para DX."
        ),
    },
    "advisor.profile.moxon.tradeoff": {
        Language.ENGLISH: (
            "Compact directional beam with good front-to-back; less gain than a full "
            "Yagi and still needs aiming."
        ),
        Language.SPANISH: (
            "Beam direccional compacto con buena relación frente-espalda; menos "
            "ganancia que un Yagi completo y también necesita orientación."
        ),
    },
    "advisor.profile.random_wire.tradeoff": {
        Language.ENGLISH: (
            "Very simple wire and a tuner; performance depends on the tuner, "
            "counterpoise, and installation. Experimental starting point."
        ),
        Language.SPANISH: (
            "Hilo muy simple y sintonizador; el rendimiento depende del sintonizador, "
            "el contrapeso y la instalación. Punto de partida experimental."
        ),
    },
    "advisor.profile.fan_dipole.tradeoff": {
        Language.ENGLISH: (
            "Multiband with separate resonant legs; no tuner on the designed bands, "
            "but interaction between legs requires tuning."
        ),
        Language.SPANISH: (
            "Multibanda con ramas resonantes separadas; sin sintonizador en las bandas "
            "de diseño, pero la interacción entre ramas exige ajuste."
        ),
    },
    "advisor.profile.trap_dipole.tradeoff": {
        Language.ENGLISH: (
            "Multiband with traps; compact for its bands, but trap loss and tuning need attention."
        ),
        Language.SPANISH: (
            "Multibanda con trampas; compacto para sus bandas, pero la pérdida de las "
            "trampas y el ajuste requieren atención."
        ),
    },
    "solver.group_title": {
        Language.ENGLISH: "Solver",
        Language.SPANISH: "Solver",
    },
    "solver.timeout": {
        Language.ENGLISH: "Analysis timeout",
        Language.SPANISH: "Tiempo máximo de análisis",
    },
    "solver.timeout_hint": {
        Language.ENGLISH: (
            "Maximum wall-clock time for one solver run. Raise it for large "
            "arrays; the default is 180 s."
        ),
        Language.SPANISH: (
            "Tiempo máximo de una corrida del solver. Aumentalo para arrays "
            "grandes; el valor por defecto es 180 s."
        ),
    },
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
    "app.about": {
        Language.ENGLISH: (
            "AntennaDesk {version} — GPL-3.0-or-later\n"
            "Developed by Fernando Sclavo (LU2EFI).\n"
            "Local-first antenna design and simulation."
        ),
        Language.SPANISH: (
            "AntennaDesk {version} — GPL-3.0-or-later\n"
            "Desarrollado por Fernando Sclavo (LU2EFI).\n"
            "Diseño y simulación de antenas local-first."
        ),
    },
    "menu.file": {Language.ENGLISH: "File", Language.SPANISH: "Archivo"},
    "menu.edit": {Language.ENGLISH: "Edit", Language.SPANISH: "Editar"},
    "menu.view": {Language.ENGLISH: "View", Language.SPANISH: "Ver"},
    "menu.workflow_mode": {
        Language.ENGLISH: "Workflow mode",
        Language.SPANISH: "Modo de trabajo",
    },
    "menu.import": {Language.ENGLISH: "Import", Language.SPANISH: "Importar"},
    "menu.export": {Language.ENGLISH: "Export", Language.SPANISH: "Exportar"},
    "menu.design": {Language.ENGLISH: "Design", Language.SPANISH: "Diseño"},
    "menu.variants": {Language.ENGLISH: "Designs", Language.SPANISH: "Diseños"},
    "menu.custom_wires": {
        Language.ENGLISH: "Custom Wires",
        Language.SPANISH: "Hilos personalizados",
    },
    "menu.simulation": {
        Language.ENGLISH: "Simulation",
        Language.SPANISH: "Simulación",
    },
    "menu.tools": {Language.ENGLISH: "Tools", Language.SPANISH: "Herramientas"},
    "menu.help": {Language.ENGLISH: "Help", Language.SPANISH: "Ayuda"},
    "font_size.small": {Language.ENGLISH: "Small", Language.SPANISH: "Pequeño"},
    "font_size.medium": {Language.ENGLISH: "Normal", Language.SPANISH: "Normal"},
    "font_size.large": {Language.ENGLISH: "Large", Language.SPANISH: "Grande"},
    "theme.system": {Language.ENGLISH: "System", Language.SPANISH: "Sistema"},
    "theme.light": {Language.ENGLISH: "Light", Language.SPANISH: "Claro"},
    "theme.dark": {Language.ENGLISH: "Dark", Language.SPANISH: "Oscuro"},
    "preferences.title": {
        Language.ENGLISH: "Preferences",
        Language.SPANISH: "Preferencias",
    },
    "preferences.language": {
        Language.ENGLISH: "Language",
        Language.SPANISH: "Idioma",
    },
    "preferences.language_system": {
        Language.ENGLISH: "System",
        Language.SPANISH: "Sistema",
    },
    "preferences.restore_defaults": {
        Language.ENGLISH: "Restore Defaults",
        Language.SPANISH: "Restaurar valores",
    },
    "preferences.units": {
        Language.ENGLISH: "Units",
        Language.SPANISH: "Unidades",
    },
    "preferences.solver": {
        Language.ENGLISH: "Solver",
        Language.SPANISH: "Solver",
    },
    "preferences.solver_nec2c": {
        Language.ENGLISH: "nec2c (default)",
        Language.SPANISH: "nec2c (predeterminado)",
    },
    "preferences.solver_momwire": {
        Language.ENGLISH: "MoMWire (experimental)",
        Language.SPANISH: "MoMWire (experimental)",
    },
    "preferences.solver_momwire_unavailable": {
        Language.ENGLISH: "Install the optional solvers extra to enable MoMWire.",
        Language.SPANISH: "Instalá el extra opcional de solvers para habilitar MoMWire.",
    },
    "preferences.font_size": {
        Language.ENGLISH: "Font Size",
        Language.SPANISH: "Tamaño de fuente",
    },
    "preferences.theme": {
        Language.ENGLISH: "Theme",
        Language.SPANISH: "Tema",
    },
    "preferences.workflow_mode": {
        Language.ENGLISH: "Workflow mode",
        Language.SPANISH: "Modo de trabajo",
    },
    "preferences.report_options": {
        Language.ENGLISH: "Report options",
        Language.SPANISH: "Opciones de informe",
    },
    "preferences.report_3d": {
        Language.ENGLISH: "Include static 3D far-field figure",
        Language.SPANISH: "Incluir figura 3D estática de campo lejano",
    },
    "preferences.report_band_sections": {
        Language.ENGLISH: "Band sections",
        Language.SPANISH: "Secciones por banda",
    },
    "preferences.report_band_3d": {
        Language.ENGLISH: "Include 3D figure in each analyzed band (larger report)",
        Language.SPANISH: "Incluir figura 3D en cada banda analizada (informe más grande)",
    },
    "preferences.startup": {
        Language.ENGLISH: "Startup",
        Language.SPANISH: "Inicio",
    },
    "preferences.restore_last_project": {
        Language.ENGLISH: "Restore the last project on startup",
        Language.SPANISH: "Restaurar el último proyecto al iniciar",
    },
    "preferences.recovery": {
        Language.ENGLISH: "Recovery",
        Language.SPANISH: "Recuperación",
    },
    "preferences.autosave": {
        Language.ENGLISH: "Autosave a recovery file while editing",
        Language.SPANISH: "Autoguardar un archivo de recuperación mientras editás",
    },
    "preferences.hint": {
        Language.ENGLISH: (
            "Language, units, solver, font size, theme, workflow mode, report 3D "
            "figures, and startup restore apply after you accept. Automatic length "
            "units follow each value; fixed units use one length unit everywhere. "
            "System follows the operating system language and palette at startup. "
            "Project files always store metric SI units."
        ),
        Language.SPANISH: (
            "El idioma, las unidades, el solver, el tamaño de fuente, el tema, el modo de "
            "trabajo, las figuras 3D del informe y la restauración al iniciar se "
            "aplican al aceptar. Las unidades automáticas siguen cada valor; las "
            "fijas usan una sola unidad de longitud en todas partes. Sistema sigue el "
            "idioma y la paleta del sistema operativo al iniciar. Los archivos de "
            "proyecto siempre guardan unidades SI métricas."
        ),
    },
    "action.preferences": {
        Language.ENGLISH: "Preferences...",
        Language.SPANISH: "Preferencias...",
    },
    "action.show_geometry_panel": {
        Language.ENGLISH: "Show geometry panel",
        Language.SPANISH: "Mostrar panel de geometría",
    },
    "action.edit_level_matching": {
        Language.ENGLISH: "Edit level matching...",
        Language.SPANISH: "Editar matching por nivel...",
    },
    "action.load_starting_dimensions": {
        Language.ENGLISH: "Load starting dimensions",
        Language.SPANISH: "Cargar dimensiones iniciales",
    },
    "starting_dimensions.updated": {
        Language.ENGLISH: "Starting dimensions updated for {frequency} MHz.",
        Language.SPANISH: "Dimensiones iniciales actualizadas para {frequency} MHz.",
    },
    "starting_dimensions.stale": {
        Language.ENGLISH: (
            "Frequency changed to {frequency} MHz; dimensions were not resized "
            "because the geometry was edited. Use Load starting dimensions to rebuild "
            "them."
        ),
        Language.SPANISH: (
            "La frecuencia cambió a {frequency} MHz; no se redimensionaron las "
            "dimensiones porque la geometría fue editada. Usá Cargar dimensiones "
            "iniciales para reconstruirlas."
        ),
    },
    "scale_frequency.title": {
        Language.ENGLISH: "Scale Geometry to Frequency",
        Language.SPANISH: "Escalar geometría a la frecuencia",
    },
    "scale_frequency.current": {
        Language.ENGLISH: "Current design frequency: {frequency} MHz",
        Language.SPANISH: "Frecuencia de diseño actual: {frequency} MHz",
    },
    "scale_frequency.target": {
        Language.ENGLISH: "Target frequency (MHz)",
        Language.SPANISH: "Frecuencia destino (MHz)",
    },
    "scale_frequency.warning": {
        Language.ENGLISH: (
            "This scales the electrical geometry by the frequency ratio. Installation "
            "height, conductor, ground, material, feed line, and matching values are "
            "preserved. It is an approximation, not an optimizer; verify with the "
            "simulator."
        ),
        Language.SPANISH: (
            "Escala la geometría eléctrica por la relación de frecuencias. Conserva la "
            "altura de instalación, el conductor, el suelo, el material, la línea y los "
            "valores de adaptación. Es una aproximación, no un optimizador; verificá con "
            "el simulador."
        ),
    },
    "scale_frequency.unsupported": {
        Language.ENGLISH: (
            "The current template has no reliable frequency-scaling rule. Use Load "
            "starting dimensions or edit the geometry explicitly."
        ),
        Language.SPANISH: (
            "La plantilla actual no tiene una regla confiable para escalar por "
            "frecuencia. Usá Cargar dimensiones iniciales o editá la geometría "
            "explícitamente."
        ),
    },
    "action.installation_profile": {
        Language.ENGLISH: "Installation profile...",
        Language.SPANISH: "Perfil de instalación...",
    },
    "action.site_ground": {
        Language.ENGLISH: "Site Ground...",
        Language.SPANISH: "Suelo del sitio...",
    },
    "action.reference_library": {
        Language.ENGLISH: "Reference Design Library...",
        Language.SPANISH: "Biblioteca de diseños de referencia...",
    },
    "action.antenna_advisor": {
        Language.ENGLISH: "Help me choose...",
        Language.SPANISH: "Ayúdame a elegir...",
    },
    "start.advise": {
        Language.ENGLISH: "Help me choose...",
        Language.SPANISH: "Ayúdame a elegir...",
    },
    "start.recent": {
        Language.ENGLISH: "Recent projects",
        Language.SPANISH: "Proyectos recientes",
    },
    "start.no_recent": {
        Language.ENGLISH: "No recent projects yet.",
        Language.SPANISH: "Todavía no hay proyectos recientes.",
    },
    "start.recent_missing": {
        Language.ENGLISH: "{name} (missing)",
        Language.SPANISH: "{name} (faltante)",
    },
    "start.remove_recent": {
        Language.ENGLISH: "Remove from list",
        Language.SPANISH: "Quitar de la lista",
    },
    "start.examples": {
        Language.ENGLISH: "Open example",
        Language.SPANISH: "Abrir ejemplo",
    },
    "start.example.dipole": {
        Language.ENGLISH: "40 m wire dipole",
        Language.SPANISH: "Dipolo de hilo de 40 m",
    },
    "start.example.yagi": {
        Language.ENGLISH: "20 m five-element Yagi",
        Language.SPANISH: "Yagi de cinco elementos de 20 m",
    },
    "start.example.vertical": {
        Language.ENGLISH: "20 m ground-plane vertical",
        Language.SPANISH: "Vertical plano de tierra de 20 m",
    },
    "start.reference_library": {
        Language.ENGLISH: "Reference design library",
        Language.SPANISH: "Biblioteca de diseños de referencia",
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
    "action.new": {Language.ENGLISH: "New Antenna...", Language.SPANISH: "Nueva antena..."},
    "catalog.title": {
        Language.ENGLISH: "New Antenna",
        Language.SPANISH: "Nueva antena",
    },
    "catalog.type": {
        Language.ENGLISH: "Antenna Type",
        Language.SPANISH: "Tipo de antena",
    },
    "catalog.search": {
        Language.ENGLISH: "Search antenna types...",
        Language.SPANISH: "Buscar tipos de antena...",
    },
    "catalog.evidence": {
        Language.ENGLISH: "Evidence",
        Language.SPANISH: "Evidencia",
    },
    "catalog.family.dipole": {
        Language.ENGLISH: "Dipole",
        Language.SPANISH: "Dipolo",
    },
    "catalog.family.yagi": {
        Language.ENGLISH: "Yagi",
        Language.SPANISH: "Yagi",
    },
    "catalog.family.log_periodic": {
        Language.ENGLISH: "Log-periodic",
        Language.SPANISH: "Log-periódica",
    },
    "catalog.family.vertical": {
        Language.ENGLISH: "Vertical",
        Language.SPANISH: "Vertical",
    },
    "catalog.family.loop": {
        Language.ENGLISH: "Loop",
        Language.SPANISH: "Lazo",
    },
    "catalog.family.custom": {
        Language.ENGLISH: "Custom",
        Language.SPANISH: "Personalizada",
    },
    "catalog.wire_dipole.description": {
        Language.ENGLISH: "Center-fed straight wire with horizontal or vertical orientation.",
        Language.SPANISH: "Hilo recto con alimentación central, horizontal o vertical.",
    },
    "catalog.folded_dipole.description": {
        Language.ENGLISH: "Two parallel elements joined at the ends, with adjustable spacing.",
        Language.SPANISH: "Dos elementos paralelos unidos en los extremos, con separación ajustable.",
    },
    "catalog.folded_dipole_vertical": {
        Language.ENGLISH: "Folded dipole (vertical)",
        Language.SPANISH: "Dipolo plegado (vertical)",
    },
    "catalog.folded_dipole_vertical.description": {
        Language.ENGLISH: (
            "Folded dipole turned onto a vertical plane: the two long conductors "
            "stay horizontal, one above the other, and the lower conductor sits at "
            "the selected base height. Azimuth rotates the plane."
        ),
        Language.SPANISH: (
            "Dipolo plegado girado a un plano vertical: los dos conductores largos "
            "quedan horizontales, uno encima del otro, y el conductor inferior queda "
            "a la altura base elegida. El azimut rota el plano."
        ),
    },
    "catalog.cobweb": {
        Language.ENGLISH: "Cobweb",
        Language.SPANISH: "Cobweb",
    },
    "catalog.cobweb.description": {
        Language.ENGLISH: (
            "Five nested square dipoles for 20/17/15/12/10 m, sharing one 4:1 "
            "feed; the G3TXQ single-wire design."
        ),
        Language.SPANISH: (
            "Cinco dipolos cuadrados anidados para 20/17/15/12/10 m, con una "
            "alimentación 4:1 común; el diseño G3TXQ de hilo simple."
        ),
    },
    "catalog.loop.description": {
        Language.ENGLISH: "Regular-polygon loop in a vertical or horizontal plane.",
        Language.SPANISH: "Lazo poligonal regular en un plano vertical u horizontal.",
    },
    "catalog.yagi": {Language.ENGLISH: "Yagi", Language.SPANISH: "Yagi"},
    "catalog.stacked_yagi": {
        Language.ENGLISH: "Stacked Yagi",
        Language.SPANISH: "Yagi apilado",
    },
    "catalog.stacked_yagi.description": {
        Language.ENGLISH: (
            "Two to four identical Yagis on a vertical stack with ideal phase "
            "and amplitude sources; level 1 is the primary feed."
        ),
        Language.SPANISH: (
            "De dos a cuatro Yagis idénticos en una pila vertical con fuentes "
            "ideales de fase y amplitud; el nivel 1 es la alimentación principal."
        ),
    },
    "catalog.dual_polarization_yagi": {
        Language.ENGLISH: "Dual-polarization Yagi",
        Language.SPANISH: "Yagi de doble polarización",
    },
    "catalog.dual_polarization_yagi.description": {
        Language.ENGLISH: (
            "One Yagi copied horizontally and vertically on a shared boom, with "
            "H/V or ideal CP excitation. Evidence C; no hybrid or conductive boom."
        ),
        Language.SPANISH: (
            "Un Yagi copiado en horizontal y vertical sobre un boom compartido, con "
            "excitación H/V o CP ideal. Evidencia C; sin híbrido ni boom conductor."
        ),
    },
    "catalog.yagi.description": {
        Language.ENGLISH: (
            "Editable multi-element Yagi with horizontal or vertical "
            "polarization and an NBS starting preset."
        ),
        Language.SPANISH: (
            "Yagi editable de múltiples elementos con polarización horizontal "
            "o vertical y preset inicial NBS."
        ),
    },
    "catalog.log_periodic": {
        Language.ENGLISH: "Log-periodic (LPDA)",
        Language.SPANISH: "Log-periódica (LPDA)",
    },
    "catalog.log_periodic.description": {
        Language.ENGLISH: (
            "Straight-element log-periodic dipole array with a transposed phase "
            "line. The Cebik 10 m reference is the starting design; edited or "
            "scaled geometry is a starting point."
        ),
        Language.SPANISH: (
            "Agrupación log-periódica de dipolos con elementos rectos y línea de "
            "fase transpuesta. El diseño de referencia de Cebik para 10 m es el "
            "punto de partida; la geometría editada o escalada es orientativa."
        ),
    },
    "catalog.inverted_v": {
        Language.ENGLISH: "Inverted-V",
        Language.SPANISH: "V invertida",
    },
    "catalog.ringo": {
        Language.ENGLISH: "Ringo",
        Language.SPANISH: "Ringo",
    },
    "catalog.ringo.description": {
        Language.ENGLISH: "Half-wave vertical with a base matching ring.",
        Language.SPANISH: "Vertical de media onda con anillo de adaptación en la base.",
    },
    "catalog.j_pole": {
        Language.ENGLISH: "J Pole",
        Language.SPANISH: "J Pole",
    },
    "catalog.j_pole.description": {
        Language.ENGLISH: "Vertical radiator with a parallel matching stub.",
        Language.SPANISH: "Radiador vertical con stub de adaptación paralelo.",
    },
    "catalog.flower_pot": {
        Language.ENGLISH: "Flower Pot",
        Language.SPANISH: "Flower Pot",
    },
    "catalog.flower_pot.description": {
        Language.ENGLISH: "Half-wave coax vertical with an ideal common-mode choke at the feed.",
        Language.SPANISH: "Vertical de coaxil de media onda con choke de modo común ideal en la alimentación.",
    },
    "catalog.half_square": {
        Language.ENGLISH: "Half square",
        Language.SPANISH: "Medio cuadrado",
    },
    "catalog.half_square.description": {
        Language.ENGLISH: (
            "Two quarter-wave verticals joined by a half-wave top wire, fed at a "
            "top corner; broadside and vertically polarized."
        ),
        Language.SPANISH: (
            "Dos verticales de cuarto de onda unidas por un hilo superior de media "
            "onda, alimentadas en una esquina superior; bidireccional y polarización "
            "vertical."
        ),
    },
    "catalog.bobtail_curtain": {
        Language.ENGLISH: "Bobtail curtain",
        Language.SPANISH: "Cortina bobtail",
    },
    "catalog.bobtail_curtain.description": {
        Language.ENGLISH: (
            "Three quarter-wave verticals joined by two half-wave top wires, fed "
            "at the top of the center vertical; broadside and vertically polarized."
        ),
        Language.SPANISH: (
            "Tres verticales de cuarto de onda unidas por dos hilos superiores de "
            "media onda, alimentadas en la parte superior de la vertical central; "
            "bidireccional y polarización vertical."
        ),
    },
    "catalog.biquad": {
        Language.ENGLISH: "Biquad",
        Language.SPANISH: "Biquad",
    },
    "catalog.biquad.description": {
        Language.ENGLISH: (
            "Two stacked square loops with an optional wire reflector, fed at the "
            "central rail; a broadband broadside starting point."
        ),
        Language.SPANISH: (
            "Dos lazos cuadrados apilados con reflector de hilo opcional, "
            "alimentados en el travesaño central; un punto de partida bidireccional "
            "y de banda ancha."
        ),
    },
    "catalog.double_biquad": {
        Language.ENGLISH: "Double biquad",
        Language.SPANISH: "Biquad doble",
    },
    "catalog.double_biquad.description": {
        Language.ENGLISH: (
            "Four stacked loops sharing horizontal rails, with an optional wire "
            "reflector; a higher-gain extension of the biquad starting point."
        ),
        Language.SPANISH: (
            "Cuatro lazos apilados que comparten travesaños horizontales, con "
            "reflector de hilo opcional; una extensión de mayor ganancia del punto "
            "de partida biquad."
        ),
    },
    "catalog.beverage": {
        Language.ENGLISH: "Beverage",
        Language.SPANISH: "Beverage",
    },
    "catalog.beverage.description": {
        Language.ENGLISH: (
            "Long horizontal traveling-wave receiving wire with an optional "
            "resistor termination to ground; broadside end-fire toward the "
            "termination."
        ),
        Language.SPANISH: (
            "Hilo receptor horizontal largo de onda viajera con terminación "
            "resistiva opcional a tierra; patrón directivo hacia la terminación."
        ),
    },
    "catalog.loaded_dipole": {
        Language.ENGLISH: "Loaded / linked dipole",
        Language.SPANISH: "Dipolo cargado / enlazado",
    },
    "catalog.loaded_dipole.description": {
        Language.ENGLISH: (
            "Center-fed dipole with symmetric loading coils, or with open links "
            "that leave only the center section active; portable and SOTA use."
        ),
        Language.SPANISH: (
            "Dipolo alimentado en el centro con bobinas de carga simétricas, o con "
            "enlaces abiertos que dejan activa solo la sección central; uso "
            "portátil y SOTA."
        ),
    },
    "catalog.phased_vertical": {
        Language.ENGLISH: "Phased vertical array",
        Language.SPANISH: "Arreglo vertical en fase",
    },
    "catalog.phased_vertical.description": {
        Language.ENGLISH: (
            "Two to four vertical radiators spaced along a line and driven with "
            "an ideal phase step and amplitude taper; the first vertical is the "
            "primary feed."
        ),
        Language.SPANISH: (
            "De dos a cuatro verticales separadas sobre una línea y excitadas con "
            "un escalón de fase y una atenuación de amplitud ideales; la primera "
            "vertical es la alimentación principal."
        ),
    },
    "catalog.quad_beam": {
        Language.ENGLISH: "Quad beam",
        Language.SPANISH: "Beam cuádruple",
    },
    "catalog.quad_beam.description": {
        Language.ENGLISH: (
            "Two or three square loops on a boom: a reflector, a driven loop, "
            "and an optional director, with a horizontal pattern."
        ),
        Language.SPANISH: (
            "Dos o tres lazos cuadrados sobre un boom: reflector, lazo excitado "
            "y director opcional, con patrón horizontal."
        ),
    },
    "catalog.discone": {
        Language.ENGLISH: "Discone",
        Language.SPANISH: "Discono",
    },
    "catalog.discone.description": {
        Language.ENGLISH: (
            "Broadband vertical antenna with a radial-wire cone and a larger top "
            "disc, fed across a small gap at the apex."
        ),
        Language.SPANISH: (
            "Antena vertical de banda ancha con un cono de hilos radiales y un "
            "disco superior más grande, alimentada en una pequeña brecha del vértice."
        ),
    },
    "catalog.trap_yagi": {
        Language.ENGLISH: "Trapped Yagi",
        Language.SPANISH: "Yagi con trampas",
    },
    "catalog.trap_yagi.description": {
        Language.ENGLISH: (
            "Two-band Yagi with one parallel LC trap pair on every element; the "
            "traps isolate the outer tips on the high band."
        ),
        Language.SPANISH: (
            "Yagi de dos bandas con un par de trampas LC en paralelo en cada "
            "elemento; las trampas aíslan las puntas externas en la banda alta."
        ),
    },
    "catalog.hexbeam": {
        Language.ENGLISH: "Hexbeam",
        Language.SPANISH: "Hexbeam",
    },
    "catalog.hexbeam.description": {
        Language.ENGLISH: (
            "Broadband beam with an M-shaped driven element and a U-shaped "
            "reflector around the rear of a six-spreader frame; one to five "
            "nested bands."
        ),
        Language.SPANISH: (
            "Beam de banda ancha con elemento excitado en forma de M y reflector "
            "en forma de U alrededor de la parte trasera de un marco de seis "
            "separadores; de una a cinco bandas anidadas."
        ),
    },
    "catalog.family.wire": {
        Language.ENGLISH: "Wire antennas",
        Language.SPANISH: "Antenas de hilo",
    },
    "catalog.slim_jim": {
        Language.ENGLISH: "Slim Jim",
        Language.SPANISH: "Slim Jim",
    },
    "catalog.slim_jim.description": {
        Language.ENGLISH: "Folded rectangle with a gap in one vertical leg.",
        Language.SPANISH: "Rectángulo plegado con una brecha en una pata vertical.",
    },
    "catalog.trap_dipole": {
        Language.ENGLISH: "Trap dipole",
        Language.SPANISH: "Dipolo con trampas",
    },
    "catalog.trap_dipole.description": {
        Language.ENGLISH: ("Center-fed dipole with two parallel LC traps for two-band operation."),
        Language.SPANISH: (
            "Dipolo alimentado en el centro con dos trampas LC paralelas para operar en dos bandas."
        ),
    },
    "catalog.t2fd": {
        Language.ENGLISH: "T2FD",
        Language.SPANISH: "T2FD",
    },
    "catalog.t2fd.description": {
        Language.ENGLISH: (
            "Terminated folded dipole with a broadband non-inductive resistor "
            "and a feed transformer."
        ),
        Language.SPANISH: (
            "Dipolo plegado terminado con resistor no inductivo de banda ancha "
            "y transformador de alimentación."
        ),
    },
    "catalog.evidence.t2fd": {
        Language.ENGLISH: ("Reference-backed starting dimensions; ideal resistor and transformer"),
        Language.SPANISH: (
            "Dimensiones iniciales con referencia; resistor y transformador ideales"
        ),
    },
    "catalog.sloper": {
        Language.ENGLISH: "Sloper",
        Language.SPANISH: "Sloper",
    },
    "catalog.sloper.description": {
        Language.ENGLISH: "End-fed half-wave wire sloping from a high feed point to a lower end.",
        Language.SPANISH: "Hilo de media onda alimentado en el extremo, inclinado desde un punto alto hacia un extremo más bajo.",
    },
    "catalog.random_wire": {
        Language.ENGLISH: "Random wire",
        Language.SPANISH: "Hilo aleatorio",
    },
    "catalog.random_wire.description": {
        Language.ENGLISH: "Non-resonant end-fed wire with a 9:1 transformer and counterpoise.",
        Language.SPANISH: "Hilo no resonante alimentado en el extremo con transformador 9:1 y contrapeso.",
    },
    "catalog.g5rv": {
        Language.ENGLISH: "G5RV",
        Language.SPANISH: "G5RV",
    },
    "catalog.g5rv.description": {
        Language.ENGLISH: ("Published 102 ft dipole with a 300 Ω or 450 Ω matching line."),
        Language.SPANISH: (
            "Dipolo publicado de 102 pies con línea de adaptación de 300 Ω o 450 Ω."
        ),
    },
    "catalog.evidence.g5rv": {
        Language.ENGLISH: "Published G5RV dimensions; lossless TL model",
        Language.SPANISH: "Dimensiones publicadas del G5RV; modelo de línea sin pérdidas",
    },
    "catalog.zs6bkw": {
        Language.ENGLISH: "ZS6BKW",
        Language.SPANISH: "ZS6BKW",
    },
    "catalog.zs6bkw.description": {
        Language.ENGLISH: (
            "Reference-backed multiband doublet with a 400 Ω or 450 Ω matching section."
        ),
        Language.SPANISH: (
            "Doblete multibanda con referencia y sección de adaptación de 400 Ω o 450 Ω."
        ),
    },
    "catalog.evidence.zs6bkw": {
        Language.ENGLISH: "Cebik/W4RNL and commercial dimensions; lossless TL model",
        Language.SPANISH: "Dimensiones de Cebik/W4RNL y comercial; modelo de línea sin pérdidas",
    },
    "catalog.zepp": {
        Language.ENGLISH: "Zepp",
        Language.SPANISH: "Zepp",
    },
    "catalog.zepp.description": {
        Language.ENGLISH: (
            "Classic end-fed half-wave radiator with a real two-conductor "
            "quarter-wave matching stub."
        ),
        Language.SPANISH: (
            "Radiador clásico de media onda alimentado en el extremo, con stub de "
            "adaptación real de dos conductores y cuarto de onda."
        ),
    },
    "catalog.doublet": {
        Language.ENGLISH: "Doublet",
        Language.SPANISH: "Doublet",
    },
    "catalog.doublet.description": {
        Language.ENGLISH: "Center-fed dipole for open-wire feed line and a tuner.",
        Language.SPANISH: "Dipolo alimentado en el centro para línea abierta y sintonizador.",
    },
    "catalog.endfed": {
        Language.ENGLISH: "End-fed wire / EFHW",
        Language.SPANISH: "Hilo alimentado en el extremo / EFHW",
    },
    "catalog.endfed.description": {
        Language.ENGLISH: (
            "Single wire fed at one end; the EFHW preset uses the published "
            "40/20/10 m lengths and a 49:1 transformer."
        ),
        Language.SPANISH: (
            "Hilo único alimentado en un extremo; el preset EFHW usa las "
            "longitudes publicadas de 40/20/10 m y un transformador 49:1."
        ),
    },
    "catalog.shortened_endfed_80_10": {
        Language.ENGLISH: "Shortened EFHW 80-10 m",
        Language.SPANISH: "EFHW acortada 80-10 m",
    },
    "catalog.shortened_endfed_80_10.description": {
        Language.ENGLISH: (
            "End-fed half-wave with a 110 µH loading coil: 20.35 m lower "
            "section, 2.39 m top section, and a 49:1 transformer."
        ),
        Language.SPANISH: (
            "Media onda alimentada en el extremo con bobina de carga de 110 µH: "
            "tramo inferior de 20,35 m, tramo superior de 2,39 m y "
            "transformador 49:1."
        ),
    },
    "catalog.shortened_endfed_40_10": {
        Language.ENGLISH: "Shortened EFHW 40-20-10 m",
        Language.SPANISH: "EFHW acortada 40-20-10 m",
    },
    "catalog.shortened_endfed_40_10.description": {
        Language.ENGLISH: (
            "End-fed half-wave with a 23 µH loading coil: 10.01 m lower "
            "section, 1.85 m top section, and a 49:1 transformer."
        ),
        Language.SPANISH: (
            "Media onda alimentada en el extremo con bobina de carga de 23 µH: "
            "tramo inferior de 10,01 m, tramo superior de 1,85 m y "
            "transformador 49:1."
        ),
    },
    "catalog.fan_dipole": {
        Language.ENGLISH: "Fan dipole",
        Language.SPANISH: "Dipolo ventilador",
    },
    "catalog.fan_dipole.description": {
        Language.ENGLISH: "Multiple center-fed dipoles sharing a common apex feed.",
        Language.SPANISH: "Varios dipolos con alimentación central y vértice común.",
    },
    "catalog.moxon": {
        Language.ENGLISH: "Moxon rectangle",
        Language.SPANISH: "Rectángulo Moxon",
    },
    "catalog.moxon.description": {
        Language.ENGLISH: (
            "Two-element rectangle with bent tips and horizontal or vertical polarization."
        ),
        Language.SPANISH: (
            "Rectángulo de dos elementos con puntas dobladas y polarización horizontal o vertical."
        ),
    },
    "catalog.ocfd": {
        Language.ENGLISH: "Off-center-fed dipole",
        Language.SPANISH: "Dipolo con alimentación descentrada",
    },
    "catalog.ocfd.description": {
        Language.ENGLISH: "Single-wire dipole fed away from the center.",
        Language.SPANISH: "Dipolo de un solo hilo alimentado fuera del centro.",
    },
    "catalog.inverted_v.description": {
        Language.ENGLISH: "Two sloping wires fed at the apex, with adjustable included angle.",
        Language.SPANISH: "Dos hilos inclinados alimentados en el vértice, con ángulo ajustable.",
    },
    "catalog.inverted_l": {
        Language.ENGLISH: "Inverted L",
        Language.SPANISH: "L invertida",
    },
    "catalog.inverted_l.description": {
        Language.ENGLISH: "End-fed vertical section with a horizontal top wire.",
        Language.SPANISH: "Sección vertical alimentada en la base con un tramo horizontal superior.",
    },
    "catalog.delta_loop": {
        Language.ENGLISH: "Delta loop",
        Language.SPANISH: "Lazo delta",
    },
    "catalog.delta_loop.description": {
        Language.ENGLISH: "Three-sided loop preset; the loop editor opens with three sides.",
        Language.SPANISH: "Preset de lazo de tres lados; el editor abre con tres lados.",
    },
    "catalog.quad_loop": {
        Language.ENGLISH: "Quad loop",
        Language.SPANISH: "Lazo cuadrado",
    },
    "catalog.quad_loop.description": {
        Language.ENGLISH: "Four-sided loop preset; the loop editor opens with four sides.",
        Language.SPANISH: "Preset de lazo de cuatro lados; el editor abre con cuatro lados.",
    },
    "catalog.magnetic_loop": {
        Language.ENGLISH: "Magnetic loop",
        Language.SPANISH: "Lazo magnético",
    },
    "catalog.magnetic_loop.description": {
        Language.ENGLISH: (
            "Small tuned loop with a top gap and series capacitor; experimental "
            "loss and matching model."
        ),
        Language.SPANISH: (
            "Lazo pequeño sintonizado con gap superior y capacitor serie; "
            "modelo de pérdidas y adaptación experimental."
        ),
    },
    "catalog.vertical": {
        Language.ENGLISH: "Vertical + radials",
        Language.SPANISH: "Vertical + radiales",
    },
    "catalog.vertical.description": {
        Language.ENGLISH: "Vertical radiator with an optional radial ground plane.",
        Language.SPANISH: "Radiador vertical con plano de radiales opcional.",
    },
    "catalog.loaded_vertical": {
        Language.ENGLISH: "Loaded vertical / mobile whip",
        Language.SPANISH: "Vertical cargada / whip móvil",
    },
    "catalog.loaded_vertical.description": {
        Language.ENGLISH: "Short vertical with a series loading coil for mobile or restricted spaces.",
        Language.SPANISH: "Vertical corta con bobina de carga en serie para móvil o espacios reducidos.",
    },
    "catalog.custom": {
        Language.ENGLISH: "Custom wires",
        Language.SPANISH: "Hilos personalizados",
    },
    "catalog.custom.description": {
        Language.ENGLISH: "Start from an empty wire table and define arbitrary coordinates.",
        Language.SPANISH: "Comenzar con una tabla vacía y definir coordenadas arbitrarias.",
    },
    "reference.library.title": {
        Language.ENGLISH: "Reference design library",
        Language.SPANISH: "Biblioteca de diseños de referencia",
    },
    "reference.library.intro": {
        Language.ENGLISH: (
            "Twelve source-backed starting designs. Published values and the modeled "
            "scope are shown before opening; the library does not pre-run simulations."
        ),
        Language.SPANISH: (
            "Doce diseños iniciales con fuente. Los valores publicados y el alcance "
            "modelado se muestran antes de abrir; la biblioteca no precalcula simulaciones."
        ),
    },
    "reference.library.search_placeholder": {
        Language.ENGLISH: "Search by name, band, family, or source term",
        Language.SPANISH: "Buscá por nombre, banda, familia o término de la fuente",
    },
    "reference.library.item": {
        Language.ENGLISH: "{title} · {band} · {level}",
        Language.SPANISH: "{title} · {band} · {level}",
    },
    "reference.library.band": {
        Language.ENGLISH: "Band",
        Language.SPANISH: "Banda",
    },
    "reference.library.evidence": {
        Language.ENGLISH: "Evidence",
        Language.SPANISH: "Evidencia",
    },
    "reference.library.published": {
        Language.ENGLISH: "Published reference",
        Language.SPANISH: "Referencia publicada",
    },
    "reference.library.modeled": {
        Language.ENGLISH: "Modeled here",
        Language.SPANISH: "Modelado aquí",
    },
    "reference.library.source": {
        Language.ENGLISH: "Source",
        Language.SPANISH: "Fuente",
    },
    "reference.library.tolerance": {
        Language.ENGLISH: "Published tolerance",
        Language.SPANISH: "Tolerancia publicada",
    },
    "reference.library.limitation": {
        Language.ENGLISH: "Limits",
        Language.SPANISH: "Límites",
    },
    "reference.library.simulate_after": {
        Language.ENGLISH: "Run a normal simulation after opening",
        Language.SPANISH: "Ejecutar una simulación normal después de abrir",
    },
    "reference.library.open": {
        Language.ENGLISH: "Open design",
        Language.SPANISH: "Abrir diseño",
    },
    "reference.library.no_match": {
        Language.ENGLISH: "No reference design matches the search.",
        Language.SPANISH: "Ningún diseño de referencia coincide con la búsqueda.",
    },
    "reference.library.project_description": {
        Language.ENGLISH: (
            "Reference design. Published: {published} Compare this with the simulated "
            "results and the evidence card."
        ),
        Language.SPANISH: (
            "Diseño de referencia. Publicado: {published} Compará esto con los resultados "
            "simulados y la tarjeta de evidencia."
        ),
    },
    "reference.library.evidence.reference": {
        Language.ENGLISH: "A — reference-backed",
        Language.SPANISH: "A — con referencia",
    },
    "reference.library.evidence.published": {
        Language.ENGLISH: "B — published starting point",
        Language.SPANISH: "B — punto de partida publicado",
    },
    "reference.library.evidence.experimental": {
        Language.ENGLISH: "C — experimental",
        Language.SPANISH: "C — experimental",
    },
    "status.reference_opened": {
        Language.ENGLISH: "Reference design opened.",
        Language.SPANISH: "Diseño de referencia abierto.",
    },
    "reference.arrl_dipole_40m.title": {
        Language.ENGLISH: "40 m half-wave wire dipole",
        Language.SPANISH: "Dipolo de hilo de media onda para 40 m",
    },
    "reference.arrl_dipole_40m.project_name": {
        Language.ENGLISH: "40 m dipole",
        Language.SPANISH: "Dipolo de 40 m",
    },
    "reference.arrl_dipole_40m.summary": {
        Language.ENGLISH: "Classic center-fed half-wave wire for the 40 m band.",
        Language.SPANISH: "Hilo clásico de media onda alimentado al centro para 40 m.",
    },
    "reference.arrl_dipole_40m.published": {
        Language.ENGLISH: (
            "Practical half-wave length at 7.1 MHz; the free-space gain is about 2.15 dBi."
        ),
        Language.SPANISH: (
            "Longitud práctica de media onda en 7.1 MHz; la ganancia en espacio libre "
            "es de aproximadamente 2.15 dBi."
        ),
    },
    "reference.arrl_dipole_40m.modeled": {
        Language.ENGLISH: (
            "Ideal center-fed wire at 10 m over free space; no balun, feed line, or supports."
        ),
        Language.SPANISH: (
            "Hilo ideal alimentado al centro a 10 m en espacio libre; sin balun, línea "
            "de alimentación ni soportes."
        ),
    },
    "reference.cebik_moxon_20m.title": {
        Language.ENGLISH: "20 m Moxon rectangle",
        Language.SPANISH: "Rectángulo Moxon de 20 m",
    },
    "reference.cebik_moxon_20m.project_name": {
        Language.ENGLISH: "20 m Moxon",
        Language.SPANISH: "Moxon de 20 m",
    },
    "reference.cebik_moxon_20m.summary": {
        Language.ENGLISH: "Cebik's published 20 m wire Moxon with bent tips.",
        Language.SPANISH: "Moxon de hilo de 20 m publicado por Cebik, con puntas dobladas.",
    },
    "reference.cebik_moxon_20m.published": {
        Language.ENGLISH: (
            "14.17 MHz: 25.00 ft width, 9.57 ft depth, 4.85/4.00 ft tips; "
            "56-58 Ω, 5.8 dBi, and greater than 32 dB front-to-back."
        ),
        Language.SPANISH: (
            "14.17 MHz: 25.00 ft de ancho, 9.57 ft de profundidad, puntas de "
            "4.85/4.00 ft; 56-58 Ω, 5.8 dBi y más de 32 dB de relación frente-espalda."
        ),
    },
    "reference.cebik_moxon_20m.modeled": {
        Language.ENGLISH: (
            "Bent-wire Moxon at 10 m over free space; no supports, balun, or matching hardware."
        ),
        Language.SPANISH: (
            "Moxon de hilos doblados a 10 m en espacio libre; sin soportes, balun ni "
            "hardware de adaptación."
        ),
    },
    "reference.nbs_yagi_6m.title": {
        Language.ENGLISH: "6 m NBS five-element Yagi",
        Language.SPANISH: "Yagi NBS de cinco elementos para 6 m",
    },
    "reference.nbs_yagi_6m.project_name": {
        Language.ENGLISH: "6 m NBS Yagi",
        Language.SPANISH: "Yagi NBS de 6 m",
    },
    "reference.nbs_yagi_6m.summary": {
        Language.ENGLISH: "NBS TN-688 five-element, 0.8 λ starting beam at 50.1 MHz.",
        Language.SPANISH: "Haz inicial NBS TN-688 de cinco elementos y 0.8 λ a 50.1 MHz.",
    },
    "reference.nbs_yagi_6m.published": {
        Language.ENGLISH: "NBS TN-688 geometry with a measured 9.2 dBd (11.35 dBi) gain.",
        Language.SPANISH: "Geometría NBS TN-688 con ganancia medida de 9.2 dBd (11.35 dBi).",
    },
    "reference.nbs_yagi_6m.modeled": {
        Language.ENGLISH: (
            "Five straight wire elements at 10 m over free space; no boom, balun, or mount."
        ),
        Language.SPANISH: (
            "Cinco elementos de hilo recto a 10 m en espacio libre; sin boom, balun ni montaje."
        ),
    },
    "reference.w3dzz_trap_dipole.title": {
        Language.ENGLISH: "W3DZZ trap dipole",
        Language.SPANISH: "Dipolo con trampas W3DZZ",
    },
    "reference.w3dzz_trap_dipole.project_name": {
        Language.ENGLISH: "W3DZZ trap dipole",
        Language.SPANISH: "Dipolo W3DZZ",
    },
    "reference.w3dzz_trap_dipole.summary": {
        Language.ENGLISH: "Published 80-10 m trap dipole with two 7.1 MHz traps.",
        Language.SPANISH: "Dipolo con trampas de 80-10 m con dos trampas de 7.1 MHz.",
    },
    "reference.w3dzz_trap_dipole.published": {
        Language.ENGLISH: (
            "33 ft inner and 22 ft outer sections, 7.1 MHz traps, 5.024 µH and 100 pF; "
            "80/40/20/15/10 m coverage."
        ),
        Language.SPANISH: (
            "Secciones internas de 33 ft y externas de 22 ft, trampas de 7.1 MHz, "
            "5.024 µH y 100 pF; cobertura de 80/40/20/15/10 m."
        ),
    },
    "reference.w3dzz_trap_dipole.modeled": {
        Language.ENGLISH: ("Ideal parallel-LC traps; no feed line, tuner, trap loss, or hardware."),
        Language.SPANISH: (
            "Trampas LC paralelo ideales; sin línea, sintonizador, pérdidas de trampa ni hardware."
        ),
    },
    "reference.g3txq_hexbeam_20m.title": {
        Language.ENGLISH: "G3TXQ 20 m hexbeam",
        Language.SPANISH: "Hexbeam G3TXQ de 20 m",
    },
    "reference.g3txq_hexbeam_20m.project_name": {
        Language.ENGLISH: "20 m hexbeam",
        Language.SPANISH: "Hexbeam de 20 m",
    },
    "reference.g3txq_hexbeam_20m.summary": {
        Language.ENGLISH: "Published 20 m reference geometry for the G3TXQ hexbeam.",
        Language.SPANISH: "Geometría de referencia publicada del hexbeam G3TXQ de 20 m.",
    },
    "reference.g3txq_hexbeam_20m.published": {
        Language.ENGLISH: (
            "14.184 MHz: 218 in driver half, 412 in reflector total, 24 in tip gap, "
            "and 130 in turning radius."
        ),
        Language.SPANISH: (
            "14.184 MHz: media del excitador de 218 in, total del reflector de 412 in, "
            "separación de puntas de 24 in y radio de giro de 130 in."
        ),
    },
    "reference.g3txq_hexbeam_20m.modeled": {
        Language.ENGLISH: (
            "Bent M/U wire approximation on a six-spreader frame; no spreaders, "
            "frame, balun, or multiband nesting."
        ),
        Language.SPANISH: (
            "Aproximación de hilos en M/U sobre un marco de seis separadores; sin "
            "largueros, marco, balun ni anidado multibanda."
        ),
    },
    "reference.g5rv.title": {
        Language.ENGLISH: "G5RV multiband doublet",
        Language.SPANISH: "Doblete multibanda G5RV",
    },
    "reference.g5rv.project_name": {
        Language.ENGLISH: "G5RV",
        Language.SPANISH: "G5RV",
    },
    "reference.g5rv.summary": {
        Language.ENGLISH: "102 ft doublet with a published matching section.",
        Language.SPANISH: "Doble 102 ft con sección de adaptación publicada.",
    },
    "reference.g5rv.published": {
        Language.ENGLISH: ("102 ft dipole with a 300 Ω/29 ft or 450 Ω/34 ft matching section."),
        Language.SPANISH: (
            "Dipolo de 102 ft con sección de adaptación de 300 Ω/29 ft o 450 Ω/34 ft."
        ),
    },
    "reference.g5rv.modeled": {
        Language.ENGLISH: (
            "Wire dipole plus ideal transmission line; no tuner, balun, or line loss."
        ),
        Language.SPANISH: (
            "Dipolo de hilo con línea de transmisión ideal; sin sintonizador, balun "
            "ni pérdidas de línea."
        ),
    },
    "reference.zs6bkw.title": {
        Language.ENGLISH: "ZS6BKW multiband doublet",
        Language.SPANISH: "Doble ZS6BKW multibanda",
    },
    "reference.zs6bkw.project_name": {
        Language.ENGLISH: "ZS6BKW",
        Language.SPANISH: "ZS6BKW",
    },
    "reference.zs6bkw.summary": {
        Language.ENGLISH: "Cebik's 28.4 m doublet with a 13.6 m matching section.",
        Language.SPANISH: "Doble Cebik de 28.4 m con sección de adaptación de 13.6 m.",
    },
    "reference.zs6bkw.published": {
        Language.ENGLISH: (
            "28.4 m doublet with a 13.6 m, 400 Ω matching section (Cebik reference)."
        ),
        Language.SPANISH: (
            "Doble de 28.4 m con sección de adaptación de 13.6 m y 400 Ω (referencia de Cebik)."
        ),
    },
    "reference.zs6bkw.modeled": {
        Language.ENGLISH: (
            "Wire doublet plus ideal transmission line; no tuner, balun, or line loss."
        ),
        Language.SPANISH: (
            "Doble de hilo con línea de transmisión ideal; sin sintonizador, balun "
            "ni pérdidas de línea."
        ),
    },
    "reference.cebik_half_square.title": {
        Language.ENGLISH: "Cebik half square",
        Language.SPANISH: "Half square de Cebik",
    },
    "reference.cebik_half_square.project_name": {
        Language.ENGLISH: "Half square",
        Language.SPANISH: "Half square",
    },
    "reference.cebik_half_square.summary": {
        Language.ENGLISH: "Two verticals joined by a top wire, fed at one corner.",
        Language.SPANISH: "Dos verticales unidas por un hilo superior, alimentadas en una esquina.",
    },
    "reference.cebik_half_square.published": {
        Language.ENGLISH: (
            "7.15 MHz: 62.4 ft horizontal by 39 ft vertical; about 4.6 dBi and 65 Ω."
        ),
        Language.SPANISH: (
            "7.15 MHz: 62.4 ft horizontal por 39 ft vertical; aproximadamente 4.6 dBi y 65 Ω."
        ),
    },
    "reference.cebik_half_square.modeled": {
        Language.ENGLISH: (
            "Wire array at 2.5 m base height over free space; no supports, feed line, "
            "or matching network."
        ),
        Language.SPANISH: (
            "Conjunto de hilos con base a 2.5 m en espacio libre; sin soportes, línea "
            "ni red de adaptación."
        ),
    },
    "reference.cebik_bobtail_curtain.title": {
        Language.ENGLISH: "Cebik bobtail curtain",
        Language.SPANISH: "Bobtail curtain de Cebik",
    },
    "reference.cebik_bobtail_curtain.project_name": {
        Language.ENGLISH: "Bobtail curtain",
        Language.SPANISH: "Bobtail curtain",
    },
    "reference.cebik_bobtail_curtain.summary": {
        Language.ENGLISH: "Three verticals joined by a top wire, fed at the center.",
        Language.SPANISH: "Tres verticales unidas por un hilo superior, alimentadas al centro.",
    },
    "reference.cebik_bobtail_curtain.published": {
        Language.ENGLISH: (
            "7.15 MHz: 125 ft horizontal by 38 ft vertical; about 6.3 dBi and 40 Ω "
            "at the center-wire/top junction."
        ),
        Language.SPANISH: (
            "7.15 MHz: 125 ft horizontal por 38 ft vertical; aproximadamente 6.3 dBi "
            "y 40 Ω en la unión del hilo central con el superior."
        ),
    },
    "reference.cebik_bobtail_curtain.modeled": {
        Language.ENGLISH: (
            "Wire array at 2.5 m base height over free space; no supports, feed line, "
            "or matching network."
        ),
        Language.SPANISH: (
            "Conjunto de hilos con base a 2.5 m en espacio libre; sin soportes, línea "
            "ni red de adaptación."
        ),
    },
    "reference.arrl_efhw_40m.title": {
        Language.ENGLISH: "ARRL 40 m end-fed half-wave",
        Language.SPANISH: "End-fed de media onda ARRL para 40 m",
    },
    "reference.arrl_efhw_40m.project_name": {
        Language.ENGLISH: "40 m EFHW",
        Language.SPANISH: "EFHW de 40 m",
    },
    "reference.arrl_efhw_40m.summary": {
        Language.ENGLISH: "End-fed half-wave wire with a 49:1 transformer and counterpoise.",
        Language.SPANISH: "Hilo de media onda alimentado en el extremo con transformador 49:1 y contrapeso.",
    },
    "reference.arrl_efhw_40m.published": {
        Language.ENGLISH: (
            "66 ft radiator, 49:1 transformer, about 2500 Ω, and a 0.05 λ counterpoise."
        ),
        Language.SPANISH: (
            "Radiador de 66 ft, transformador 49:1, aproximadamente 2500 Ω y contrapeso de 0.05 λ."
        ),
    },
    "reference.arrl_efhw_40m.modeled": {
        Language.ENGLISH: (
            "End-fed wire with an ideal 49:1 transformer and straight counterpoise; "
            "no core loss, choke, or site coupling."
        ),
        Language.SPANISH: (
            "Hilo alimentado en el extremo con transformador 49:1 ideal y contrapeso "
            "recto; sin pérdidas de núcleo, choke ni acople del sitio."
        ),
    },
    "reference.chameleon_sloper.title": {
        Language.ENGLISH: "Chameleon LEFS sloper",
        Language.SPANISH: "Sloper Chameleon LEFS",
    },
    "reference.chameleon_sloper.project_name": {
        Language.ENGLISH: "LEFS sloper",
        Language.SPANISH: "Sloper LEFS",
    },
    "reference.chameleon_sloper.summary": {
        Language.ENGLISH: "Portable 66.5 ft end-fed sloper for 40-10 m.",
        Language.SPANISH: "Sloper portátil end-fed de 66.5 ft para 40-10 m.",
    },
    "reference.chameleon_sloper.published": {
        Language.ENGLISH: (
            "66.5 ft radiator, 49:1 transformer, about 3 ft feed height and 25 ft "
            "far end; tested on 40/20/15/10 m."
        ),
        Language.SPANISH: (
            "Radiador de 66.5 ft, transformador 49:1, alimentación a unos 3 ft y "
            "extremo lejano a 25 ft; probado en 40/20/15/10 m."
        ),
    },
    "reference.chameleon_sloper.modeled": {
        Language.ENGLISH: (
            "Straight sloper with an ideal 49:1 transformer; no transformer loss, "
            "feed line, choke, or site coupling."
        ),
        Language.SPANISH: (
            "Sloper recto con transformador 49:1 ideal; sin pérdidas del transformador, "
            "línea, choke ni acople del sitio."
        ),
    },
    "reference.arrl_inverted_v.title": {
        Language.ENGLISH: "ARRL 120° inverted V",
        Language.SPANISH: "V invertida ARRL de 120°",
    },
    "reference.arrl_inverted_v.project_name": {
        Language.ENGLISH: "40 m inverted V",
        Language.SPANISH: "V invertida de 40 m",
    },
    "reference.arrl_inverted_v.summary": {
        Language.ENGLISH: "Apex-fed 120° inverted V for the 40 m band.",
        Language.SPANISH: "V invertida de 120° alimentada en el vértice para 40 m.",
    },
    "reference.arrl_inverted_v.published": {
        Language.ENGLISH: "120° inverted V with a total length of 465.6/f MHz feet.",
        Language.SPANISH: "V invertida de 120° con longitud total de 465.6/f MHz pies.",
    },
    "reference.arrl_inverted_v.modeled": {
        Language.ENGLISH: (
            "Two sloping wires with an apex feed at 10 m over free space; no supports, "
            "balun, or site coupling."
        ),
        Language.SPANISH: (
            "Dos hilos inclinados con alimentación en el vértice a 10 m en espacio "
            "libre; sin soportes, balun ni acople del sitio."
        ),
    },
    "catalog.evidence.builtin": {
        Language.ENGLISH: "Built-in template; simulation model",
        Language.SPANISH: "Plantilla integrada; modelo de simulación",
    },
    "catalog.evidence.moxon": {
        Language.ENGLISH: "Reference-backed 20 m wire preset; edited geometry is experimental",
        Language.SPANISH: "Preset de alambre de 20 m con referencia; la geometría editada es experimental",
    },
    "catalog.evidence.yagi": {
        Language.ENGLISH: "Reference-backed NBS preset; edited geometry is experimental",
        Language.SPANISH: "Preset NBS con referencia; la geometría editada es experimental",
    },
    "catalog.evidence.experimental": {
        Language.ENGLISH: "Experimental; no independent numeric reference",
        Language.SPANISH: "Experimental; sin referencia numérica independiente",
    },
    "catalog.evidence.published": {
        Language.ENGLISH: (
            "Published starting dimensions; no independent impedance or pattern validation"
        ),
        Language.SPANISH: (
            "Dimensiones iniciales publicadas; sin validación independiente de impedancia o patrón"
        ),
    },
    "catalog.evidence.custom": {
        Language.ENGLISH: "User-defined geometry",
        Language.SPANISH: "Geometría definida por el usuario",
    },
    "action.open": {Language.ENGLISH: "Open Project...", Language.SPANISH: "Abrir proyecto..."},
    "action.save": {Language.ENGLISH: "Save", Language.SPANISH: "Guardar"},
    "action.save_as": {Language.ENGLISH: "Save As...", Language.SPANISH: "Guardar como..."},
    "action.save_design_only": {
        Language.ENGLISH: "Save Design Only...",
        Language.SPANISH: "Guardar solo el diseño...",
    },
    "action.export_project_bundle": {
        Language.ENGLISH: "Export Project Bundle...",
        Language.SPANISH: "Exportar bundle del proyecto...",
    },
    "action.import_project_bundle": {
        Language.ENGLISH: "Import Project Bundle...",
        Language.SPANISH: "Importar bundle del proyecto...",
    },
    "action.locate_solver": {
        Language.ENGLISH: "Locate NEC2C...",
        Language.SPANISH: "Ubicar NEC2C...",
    },
    "action.feed_line": {
        Language.ENGLISH: "Feed Line...",
        Language.SPANISH: "Línea de alimentación...",
    },
    "action.matching_network": {
        Language.ENGLISH: "Matching Network...",
        Language.SPANISH: "Red de adaptación...",
    },
    "action.balun_loss": {
        Language.ENGLISH: "Balun/Unun Loss...",
        Language.SPANISH: "Pérdida de balun/unun...",
    },
    "action.feed_chain": {
        Language.ENGLISH: "Feed-Chain Loss Budget...",
        Language.SPANISH: "Presupuesto de pérdidas...",
    },
    "action.component_calculator": {
        Language.ENGLISH: "Component Calculators...",
        Language.SPANISH: "Calculadoras de componentes...",
    },
    "action.materials_reference": {
        Language.ENGLISH: "Materials Reference...",
        Language.SPANISH: "Referencia de materiales...",
    },
    "action.measurement_sessions": {
        Language.ENGLISH: "Measurement Sessions...",
        Language.SPANISH: "Sesiones de medición...",
    },
    "action.project_journal": {
        Language.ENGLISH: "Project Journal...",
        Language.SPANISH: "Bitácora del proyecto...",
    },
    "action.tuning_assistant": {
        Language.ENGLISH: "Tuning Assistant...",
        Language.SPANISH: "Asistente de ajuste...",
    },
    "action.parameter_sweep": {
        Language.ENGLISH: "Parameter Sweep...",
        Language.SPANISH: "Barrido de parámetros...",
    },
    "action.guided_experiments": {
        Language.ENGLISH: "Guided Experiments...",
        Language.SPANISH: "Experimentos guiados...",
    },
    "action.robustness": {
        Language.ENGLISH: "Tolerance & Robustness...",
        Language.SPANISH: "Tolerancia y robustez...",
    },
    "action.exit": {Language.ENGLISH: "Exit", Language.SPANISH: "Salir"},
    "action.about": {
        Language.ENGLISH: "About AntennaDesk",
        Language.SPANISH: "Acerca de AntennaDesk",
    },
    "action.whats_this": {
        Language.ENGLISH: "What's This?",
        Language.SPANISH: "¿Qué es esto?",
    },
    "action.whats_this.tooltip": {
        Language.ENGLISH: "Click a control or label to read its help.",
        Language.SPANISH: "Hacé clic en un control o etiqueta para leer su ayuda.",
    },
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
    "help.action.load_starting_dimensions": {
        Language.ENGLISH: "Replace edited dimensions with fresh starting values; the current geometry is overwritten.",
        Language.SPANISH: "Reemplazá las dimensiones editadas con valores iniciales nuevos; se sobrescribe la geometría actual.",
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
    "help.geometry.end_height": {
        Language.ENGLISH: "Height of the far end of an end-fed wire; used with the feed height.",
        Language.SPANISH: "Altura del extremo lejano de un hilo alimentado en el extremo; se usa con la altura de alimentación.",
    },
    "help.geometry.elements": {
        Language.ENGLISH: "Number of elements in the Yagi or beam.",
        Language.SPANISH: "Cantidad de elementos del Yagi o del haz.",
    },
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
    "help.preferences.language": {
        Language.ENGLISH: "Interface language; changes apply after accepting preferences.",
        Language.SPANISH: "Idioma de la interfaz; los cambios se aplican al aceptar las preferencias.",
    },
    "help.preferences.font_size": {
        Language.ENGLISH: "Interface font size; affects widgets and charts after applying.",
        Language.SPANISH: "Tamaño de fuente de la interfaz; afecta widgets y gráficos al aplicar.",
    },
    "help.loads.table": {
        Language.ENGLISH: "Loads attached to the selected wires. Select a row to remove it.",
        Language.SPANISH: "Cargas asociadas a los hilos seleccionados. Seleccioná una fila para quitarla.",
    },
    "help.transmission_lines.table": {
        Language.ENGLISH: "Transmission lines between wire points. Select a row to remove it.",
        Language.SPANISH: "Líneas de transmisión entre puntos de hilos. Seleccioná una fila para quitarla.",
    },
    "help.custom.wire_table": {
        Language.ENGLISH: "Wire coordinates are right-handed with X east, Y north, and Z up; values use the displayed length unit.",
        Language.SPANISH: "Las coordenadas de los hilos son dextrógiras con X al este, Y al norte y Z hacia arriba; los valores usan la unidad de longitud mostrada.",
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
    "action.simulate": {Language.ENGLISH: "Simulate", Language.SPANISH: "Simular"},
    "action.convergence_study": {
        Language.ENGLISH: "Convergence study...",
        Language.SPANISH: "Estudio de convergencia...",
    },
    "action.ok": {Language.ENGLISH: "OK", Language.SPANISH: "Aceptar"},
    "action.cancel": {Language.ENGLISH: "Cancel", Language.SPANISH: "Cancelar"},
    "action.apply": {Language.ENGLISH: "Apply design", Language.SPANISH: "Aplicar diseño"},
    "action.scale_frequency": {
        Language.ENGLISH: "Scale Geometry to Frequency...",
        Language.SPANISH: "Escalar geometría a la frecuencia...",
    },
    "action.apply.tooltip": {
        Language.ENGLISH: "Save the current form values without running the solver.",
        Language.SPANISH: "Guardá los valores actuales del formulario sin ejecutar el solver.",
    },
    "action.simulate.tooltip": {
        Language.ENGLISH: "Save the current form values and run the solver.",
        Language.SPANISH: "Guardá los valores actuales del formulario y ejecutá el solver.",
    },
    "action.next": {Language.ENGLISH: "Next", Language.SPANISH: "Siguiente"},
    "action.back": {Language.ENGLISH: "Back", Language.SPANISH: "Atrás"},
    "action.finish": {Language.ENGLISH: "Create", Language.SPANISH: "Crear"},
    "action.change": {Language.ENGLISH: "Change...", Language.SPANISH: "Cambiar..."},
    "action.close": {Language.ENGLISH: "Close", Language.SPANISH: "Cerrar"},
    "action.yes": {Language.ENGLISH: "Yes", Language.SPANISH: "Sí"},
    "action.no": {Language.ENGLISH: "No", Language.SPANISH: "No"},
    "action.english": {Language.ENGLISH: "English", Language.SPANISH: "English"},
    "action.spanish": {Language.ENGLISH: "Español", Language.SPANISH: "Español"},
    "action.metric": {Language.ENGLISH: "Metric", Language.SPANISH: "Métrico"},
    "action.imperial": {Language.ENGLISH: "Imperial", Language.SPANISH: "Imperial"},
    "panel.design": {Language.ENGLISH: "Design", Language.SPANISH: "Diseño"},
    "panel.geometry": {Language.ENGLISH: "Geometry", Language.SPANISH: "Geometría"},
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
    "design_from_frequency.title": {
        Language.ENGLISH: "Estimate Dimensions",
        Language.SPANISH: "Estimar dimensiones",
    },
    "design_from_frequency.current_template_hint": {
        Language.ENGLISH: (
            "This estimate refines the current template only; it does not "
            "change the template or antenna type. Use Change Template for a "
            "different family."
        ),
        Language.SPANISH: (
            "Esta estimación solo refina la plantilla actual; no cambia la "
            "plantilla ni el tipo de antena. Usá Cambiar plantilla para otra "
            "familia."
        ),
    },
    "design_from_frequency.template_locked": {
        Language.ENGLISH: "Locked to the current template. Use Change Template instead.",
        Language.SPANISH: "Fijado a la plantilla actual. Usá Cambiar plantilla en su lugar.",
    },
    "design_from_frequency.unsupported": {
        Language.ENGLISH: (
            "This template has no frequency-first estimator. Use the template "
            "editor's own controls or change the template explicitly."
        ),
        Language.SPANISH: (
            "Esta plantilla no tiene estimador desde frecuencia. Usá los "
            "controles del editor de la plantilla o cambiá la plantilla de "
            "forma explícita."
        ),
    },
    "design_from_frequency.unsupported_loaded_vertical": {
        Language.ENGLISH: (
            "A loaded vertical depends on its loading coil, so automatic "
            "frequency-first estimation is not available."
        ),
        Language.SPANISH: (
            "Una vertical cargada depende de su bobina de carga, por lo que no "
            "hay estimación automática desde frecuencia."
        ),
    },
    "design_from_frequency.unsupported_loaded_endfed": {
        Language.ENGLISH: (
            "A shortened EFHW depends on its loading coil and matching unit, so "
            "automatic frequency-first estimation is not available."
        ),
        Language.SPANISH: (
            "Una EFHW acortada depende de su bobina de carga y su unidad de "
            "adaptación, por lo que no hay estimación automática desde frecuencia."
        ),
    },
    "design_from_frequency.unsupported_random_wire": {
        Language.ENGLISH: (
            "A random-wire length is deliberately non-resonant; use its "
            "template editor to adjust the length and matching."
        ),
        Language.SPANISH: (
            "La longitud de un hilo aleatorio es deliberadamente no resonante; "
            "usá el editor de la plantilla para ajustar la longitud y la "
            "adaptación."
        ),
    },
    "design_from_frequency.family": {
        Language.ENGLISH: "Antenna family",
        Language.SPANISH: "Familia de antena",
    },
    "design_from_frequency.loop_shape": {
        Language.ENGLISH: "Loop shape",
        Language.SPANISH: "Forma del lazo",
    },
    "design_from_frequency.vertical_form": {
        Language.ENGLISH: "Vertical type",
        Language.SPANISH: "Tipo de vertical",
    },
    "design_from_frequency.j_pole_variant": {
        Language.ENGLISH: "J-pole variant",
        Language.SPANISH: "Variante J-pole",
    },
    "design_from_frequency.fan_bands": {
        Language.ENGLISH: "Band frequencies (MHz, comma-separated)",
        Language.SPANISH: "Frecuencias de banda (MHz, separadas por coma)",
    },
    "design_from_frequency.invalid_bands": {
        Language.ENGLISH: "Enter at least one valid band frequency.",
        Language.SPANISH: "Ingresá al menos una frecuencia de banda válida.",
    },
    "design_from_frequency.dimension": {
        Language.ENGLISH: "Dimension",
        Language.SPANISH: "Dimensión",
    },
    "design_from_frequency.value": {
        Language.ENGLISH: "Value",
        Language.SPANISH: "Valor",
    },
    "design_from_frequency.estimate": {
        Language.ENGLISH: "Estimate",
        Language.SPANISH: "Estimar",
    },
    "design_from_frequency.apply": {
        Language.ENGLISH: "Apply to current design",
        Language.SPANISH: "Aplicar al diseño actual",
    },
    "design_from_frequency.refine_after_apply": {
        Language.ENGLISH: "Open the family optimizer after applying",
        Language.SPANISH: "Abrir el optimizador de familia después de aplicar",
    },
    "design_from_frequency.hint": {
        Language.ENGLISH: "These are starting dimensions, not verified construction values. Apply them and refine with the family optimizer when available.",
        Language.SPANISH: "Son dimensiones iniciales, no valores de construcción verificados. Aplicarlas y refinar con el optimizador de familia cuando esté disponible.",
    },
    "design_from_frequency.confidence": {
        Language.ENGLISH: "Confidence: {value}",
        Language.SPANISH: "Confianza: {value}",
    },
    "design_from_frequency.tolerance": {
        Language.ENGLISH: "Tolerance: {value}",
        Language.SPANISH: "Tolerancia: {value}",
    },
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
    "design_from_frequency.assumptions": {
        Language.ENGLISH: "Assumptions: {values}",
        Language.SPANISH: "Supuestos: {values}",
    },
    "design_from_frequency.warnings": {
        Language.ENGLISH: "Warnings: {values}",
        Language.SPANISH: "Advertencias: {values}",
    },
    "design_from_frequency.sources": {
        Language.ENGLISH: "Sources: {values}",
        Language.SPANISH: "Fuentes: {values}",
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
    "estimator.assumption.t2fd_broadband": {
        Language.ENGLISH: "broadband starting dimensions; not a resonant design",
        Language.SPANISH: "dimensiones iniciales de banda ancha; no es un diseño resonante",
    },
    "estimator.assumption.height_and_ground": {
        Language.ENGLISH: "height and ground affect the final resonance and feed impedance",
        Language.SPANISH: "la altura y el ground afectan la resonancia y la impedancia final",
    },
    "estimator.assumption.inverted_v_angle": {
        Language.ENGLISH: "the included angle changes the feed impedance",
        Language.SPANISH: "el ángulo incluido cambia la impedancia de alimentación",
    },
    "estimator.assumption.flower_pot_construction": {
        Language.ENGLISH: (
            "physical cuts follow the published construction rows; the electrical "
            "model is a separate calibration"
        ),
        Language.SPANISH: (
            "los cortes físicos siguen las filas publicadas de construcción; el "
            "modelo eléctrico es una calibración separada"
        ),
    },
    "estimator.assumption.endfed_matching": {
        Language.ENGLISH: (
            "the transformer ratio and counterpoise are starting values; verify "
            "them for the installation"
        ),
        Language.SPANISH: (
            "la relación del transformador y el contrapeso son valores de "
            "partida; verificarlos para la instalación"
        ),
    },
    "estimator.assumption.yagi_reference": {
        Language.ENGLISH: "dimensions are scaled from the DL6WU trimming reference",
        Language.SPANISH: "las dimensiones se escalan desde la referencia DL6WU",
    },
    "estimator.assumption.yagi_element_diameter": {
        Language.ENGLISH: "the reference assumes 4 mm elements at 432 MHz; element-diameter correction is not applied",
        Language.SPANISH: "la referencia supone elementos de 4 mm a 432 MHz; no se aplica corrección por diámetro",
    },
    "estimator.assumption.reference_scaling": {
        Language.ENGLISH: "dimensions are scaled from a published reference design",
        Language.SPANISH: "las dimensiones se escalan desde un diseño de referencia publicado",
    },
    "estimator.assumption.cobweb_harness": {
        Language.ENGLISH: (
            "the common feed harness and the ideal 4:1 transformer are an "
            "installation approximation; the published element lengths are the "
            "construction authority"
        ),
        Language.SPANISH: (
            "el arnés de alimentación común y el transformador 4:1 ideal son una "
            "aproximación de instalación; los largos de elemento publicados son la "
            "autoridad de construcción"
        ),
    },
    "estimator.assumption.moxon_extrapolation": {
        Language.ENGLISH: (
            "dimensions are extrapolated from the Cebik 20 m reference; this is "
            "not an independently validated high-frequency Moxon"
        ),
        Language.SPANISH: (
            "las dimensiones se extrapolan de la referencia Cebik de 20 m; este "
            "no es un Moxon de alta frecuencia validado independientemente"
        ),
    },
    "estimator.warning.t2fd_broadband": {
        Language.ENGLISH: "T2FD dimensions are broadband starting points; verify termination and transformer",
        Language.SPANISH: "Las dimensiones del T2FD son puntos de partida de banda ancha; verificá terminación y transformador",
    },
    "estimator.warning.starting_point": {
        Language.ENGLISH: "starting point only; verify with simulation or measurement",
        Language.SPANISH: "solo punto de partida; verificar con simulación o medición",
    },
    "estimator.warning.hexbeam_single_band": {
        Language.ENGLISH: (
            "this estimate creates one scaled band; add the remaining published "
            "bands in the HexBeam editor"
        ),
        Language.SPANISH: (
            "esta estimación crea una sola banda escalada; agregá las demás "
            "bandas publicadas en el editor del HexBeam"
        ),
    },
    "estimator.warning.cobweb_single_band": {
        Language.ENGLISH: (
            "this estimate creates one scaled Cobweb band; use the catalog preset "
            "for the published five-band table"
        ),
        Language.SPANISH: (
            "esta estimación crea una sola banda Cobweb escalada; usá el preset "
            "del catálogo para la tabla publicada de cinco bandas"
        ),
    },
    "estimator.warning.cobweb_out_of_range": {
        Language.ENGLISH: ("the G3TXQ table covers 20-10 m; this frequency is an extrapolation"),
        Language.SPANISH: ("la tabla G3TXQ cubre 20-10 m; esta frecuencia es una extrapolación"),
    },
    "estimator.warning.inverted_v_angle_increased": {
        Language.ENGLISH: ("the included angle was widened to keep the leg ends above ground"),
        Language.SPANISH: (
            "el ángulo incluido se amplió para mantener los extremos sobre el suelo"
        ),
    },
    "estimator.warning.fan_angle_increased": {
        Language.ENGLISH: ("one or more element angles were widened to keep the ends above ground"),
        Language.SPANISH: (
            "uno o más ángulos de elemento se ampliaron para mantener los extremos sobre el suelo"
        ),
    },
    "estimator.warning.endfed_end_height_clamped": {
        Language.ENGLISH: ("the end height was clamped to the wire's vertical reach"),
        Language.SPANISH: ("la altura del extremo se limitó al alcance vertical del hilo"),
    },
    "estimator.warning.folded_impedance": {
        Language.ENGLISH: (
            "the 4:1 starting transformer is ideal; a real 4:1 leaves about 67 Ω, so "
            "verify the residual SWR or add a matching network"
        ),
        Language.SPANISH: (
            "el transformador 4:1 inicial es ideal; un 4:1 real deja unos 67 Ω, así "
            "que verificá la ROE residual o agregá una red de adaptación"
        ),
    },
    "estimator.warning.vertical_matching": {
        Language.ENGLISH: "5/8-wave verticals need matching and a suitable radial system",
        Language.SPANISH: "las verticales de 5/8 necesitan adaptación y un sistema de radiales adecuado",
    },
    "estimator.warning.loop_matching": {
        Language.ENGLISH: (
            "full-wave loops normally present 100-150 Ω; the 2:1 starting transformer "
            "is ideal, so verify the residual SWR or add a matching network"
        ),
        Language.SPANISH: (
            "los lazos de onda completa suelen presentar 100-150 Ω; el transformador "
            "2:1 inicial es ideal, así que verificá la ROE residual o agregá una red "
            "de adaptación"
        ),
    },
    "estimator.warning.quad_beam_tuning": {
        Language.ENGLISH: (
            "the quarter-wave side is a starting point and usually short/reactive; "
            "tune the loop side before judging the match"
        ),
        Language.SPANISH: (
            "el lado de cuarto de onda es un punto de partida y suele quedar "
            "corto/reactivo; sintonizá el lado del lazo antes de juzgar la adaptación"
        ),
    },
    "estimator.warning.ocfd_matching": {
        Language.ENGLISH: "off-center feed impedance depends on the offset and height; the preset uses an ideal 4:1 transformer, so verify the real balun",
        Language.SPANISH: "la impedancia del feed descentrado depende del offset y la altura; el preset usa un transformador ideal 4:1, verificá el balún real",
    },
    "estimator.warning.fan_interaction": {
        Language.ENGLISH: (
            "fan elements interact and the V angle shifts resonance, especially "
            "on the highest band; tune with all bands visible"
        ),
        Language.SPANISH: (
            "los elementos del fan interactúan y el ángulo en V desplaza la "
            "resonancia, especialmente en la banda más alta; ajustar con todas "
            "las bandas visibles"
        ),
    },
    "estimator.warning.endfed_matching": {
        Language.ENGLISH: "end-fed matching and counterpoise are installation-specific",
        Language.SPANISH: "la adaptación y el contrapeso del end-fed dependen de la instalación",
    },
    "estimator.warning.j_pole_matching": {
        Language.ENGLISH: "stub and feed offset must be tuned with simulation or measurement",
        Language.SPANISH: "el stub y el offset de alimentación deben ajustarse con simulación o medición",
    },
    "estimator.warning.ringo_heuristic": {
        Language.ENGLISH: "Ringo proportions are an application preset, not a universal formula",
        Language.SPANISH: "las proporciones del Ringo son un preset de la aplicación, no una fórmula universal",
    },
    "estimator.warning.flower_pot_construction": {
        Language.ENGLISH: (
            "cut lengths assume the published coax and grey PVC conduit; verify "
            "your materials and choke"
        ),
        Language.SPANISH: (
            "los largos de corte suponen el coaxil y el conduit de PVC gris "
            "publicados; verificá tus materiales y el choke"
        ),
    },
    "estimator.warning.flower_pot_electrical": {
        Language.ENGLISH: (
            "the NEC model uses a 1.087 scale centered on the feed; the physical "
            "cuts remain the construction authority"
        ),
        Language.SPANISH: (
            "el modelo NEC usa una escala 1,087 centrada en la alimentación; los "
            "cortes físicos siguen siendo la autoridad de construcción"
        ),
    },
    "estimator.warning.flower_pot_choke": {
        Language.ENGLISH: "the common-mode choke is ideal and not modeled; verify it for the installation",
        Language.SPANISH: "el choke de modo común es ideal y no está modelado; verificalo para la instalación",
    },
    "estimator.warning.yagi_not_unique": {
        Language.ENGLISH: "a Yagi design is not unique; gain, bandwidth and F/B trade off",
        Language.SPANISH: "un diseño Yagi no es único; ganancia, ancho de banda y F/B se compensan",
    },
    "estimator.warning.moxon_gap": {
        Language.ENGLISH: "the Moxon gap is sensitive; verify the scaled design",
        Language.SPANISH: "el gap del Moxon es sensible; verificar el diseño escalado",
    },
    "estimator.warning.moxon_high_frequency": {
        Language.ENGLISH: (
            "the Cebik 20 m reference is extrapolated outside the 20 m band; the "
            "wire radius is not scaled and the gap may be comparable to the "
            "conductor diameter. Verify the high-frequency Moxon with simulation "
            "or measurement."
        ),
        Language.SPANISH: (
            "la referencia Cebik de 20 m se extrapola fuera de la banda de 20 m; "
            "el radio del conductor no se escala y el gap puede ser comparable al "
            "diámetro del conductor. Verificá el Moxon de alta frecuencia con "
            "simulación o medición."
        ),
    },
    "source.cebik.dl6wu.32_element_rsgb": {
        Language.ENGLISH: "Cebik DL6WU 32-element reference (RSGB VHF/UHF DX Book)",
        Language.SPANISH: "Referencia DL6WU de 32 elementos de Cebik (RSGB VHF/UHF DX Book)",
    },
    "panel.results": {Language.ENGLISH: "Results", Language.SPANISH: "Resultados"},
    "field.project_name": {
        Language.ENGLISH: "Project name",
        Language.SPANISH: "Nombre del proyecto",
    },
    "field.frequency": {Language.ENGLISH: "Frequency (MHz)", Language.SPANISH: "Frecuencia (MHz)"},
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
        Language.ENGLISH: "Matching method; beta/hairpin adds a shorted stub.",
        Language.SPANISH: "Método de adaptación; beta/hairpin agrega un stub en cortocircuito.",
    },
    "help.yagi.match_length": {
        Language.ENGLISH: "Hairpin stub length.",
        Language.SPANISH: "Longitud del stub en horquilla.",
    },
    "help.yagi.match_spacing": {
        Language.ENGLISH: "Hairpin stub spacing.",
        Language.SPANISH: "Separación del stub en horquilla.",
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
    "help.action.robustness": {
        Language.ENGLISH: (
            "Run deterministic corner cases and a seeded Monte Carlo tolerance analysis."
        ),
        Language.SPANISH: (
            "Ejecutá casos de esquina deterministas y un análisis de tolerancia "
            "Monte Carlo con semilla."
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
    "help.table.advisor": {
        Language.ENGLISH: "Shortlisted antennas, fit level, bands, space, height, feed, and build effort.",
        Language.SPANISH: "Antenas preseleccionadas, encaje, bandas, espacio, altura, alimentación y esfuerzo.",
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
    "field.fundamental_frequency": {
        Language.ENGLISH: "Fundamental design frequency (MHz)",
        Language.SPANISH: "Frecuencia fundamental de diseño (MHz)",
    },
    "field.design_frequency": {
        Language.ENGLISH: "Design frequency (MHz)",
        Language.SPANISH: "Frecuencia de diseño (MHz)",
    },
    "field.length": {Language.ENGLISH: "Total length", Language.SPANISH: "Longitud total"},
    "field.element_length": {
        Language.ENGLISH: "Element length",
        Language.SPANISH: "Longitud del elemento",
    },
    "field.circumference": {
        Language.ENGLISH: "Circumference",
        Language.SPANISH: "Circunferencia",
    },
    "field.antenna_type": {
        Language.ENGLISH: "Antenna type",
        Language.SPANISH: "Tipo de antena",
    },
    "field.family": {
        Language.ENGLISH: "Family",
        Language.SPANISH: "Familia",
    },
    "field.template": {
        Language.ENGLISH: "Template",
        Language.SPANISH: "Plantilla",
    },
    "family.dipole": {
        Language.ENGLISH: "Dipole",
        Language.SPANISH: "Dipolo",
    },
    "family.yagi": {Language.ENGLISH: "Yagi", Language.SPANISH: "Yagi"},
    "family.log_periodic": {
        Language.ENGLISH: "Log-periodic",
        Language.SPANISH: "Log-periódica",
    },
    "family.loop": {Language.ENGLISH: "Loop", Language.SPANISH: "Lazo"},
    "family.vertical": {
        Language.ENGLISH: "Vertical",
        Language.SPANISH: "Vertical",
    },
    "family.custom": {
        Language.ENGLISH: "Custom",
        Language.SPANISH: "Personalizada",
    },
    "custom.family": {
        Language.ENGLISH: "Family: {value}",
        Language.SPANISH: "Familia: {value}",
    },
    "custom.template": {
        Language.ENGLISH: "Template: {value}",
        Language.SPANISH: "Plantilla: {value}",
    },
    "field.spacing": {Language.ENGLISH: "Spacing", Language.SPANISH: "Separación"},
    "field.feed_ratio": {
        Language.ENGLISH: "Feed ratio",
        Language.SPANISH: "Relación de alimentación",
    },
    "field.transformer_ratio": {
        Language.ENGLISH: "Feed transformer ratio",
        Language.SPANISH: "Relación del transformador de alimentación",
    },
    "field.sides": {Language.ENGLISH: "Sides", Language.SPANISH: "Lados"},
    "field.primary_dimension": {
        Language.ENGLISH: "Main dimension",
        Language.SPANISH: "Dimensión principal",
    },
    "field.secondary_dimension": {
        Language.ENGLISH: "Secondary dimension",
        Language.SPANISH: "Dimensión secundaria",
    },
    "antenna_type.wire_dipole": {
        Language.ENGLISH: "Wire dipole",
        Language.SPANISH: "Dipolo de hilo",
    },
    "antenna_type.folded_dipole": {
        Language.ENGLISH: "Folded dipole",
        Language.SPANISH: "Dipolo plegado",
    },
    "antenna_type.loop": {Language.ENGLISH: "Loop", Language.SPANISH: "Lazo"},
    "antenna_type.magnetic_loop": {
        Language.ENGLISH: "Magnetic loop",
        Language.SPANISH: "Lazo magnético",
    },
    "antenna_type.trap_dipole": {
        Language.ENGLISH: "Trap dipole",
        Language.SPANISH: "Dipolo con trampas",
    },
    "antenna_type.t2fd": {
        Language.ENGLISH: "T2FD",
        Language.SPANISH: "T2FD",
    },
    "field.height": {Language.ENGLISH: "Height", Language.SPANISH: "Altura"},
    "field.apex_height": {
        Language.ENGLISH: "Apex height",
        Language.SPANISH: "Altura del vértice",
    },
    "field.feed_height": {
        Language.ENGLISH: "Feed height",
        Language.SPANISH: "Altura del punto de alimentación",
    },
    "field.end_height": {
        Language.ENGLISH: "End height",
        Language.SPANISH: "Altura del extremo",
    },
    "field.vertical_height": {
        Language.ENGLISH: "Vertical height",
        Language.SPANISH: "Altura vertical",
    },
    "field.radial_length": {
        Language.ENGLISH: "Radial length",
        Language.SPANISH: "Longitud de radiales",
    },
    "field.reflector_spacing": {
        Language.ENGLISH: "Reflector spacing",
        Language.SPANISH: "Separación del reflector",
    },
    "field.director_spacing": {
        Language.ENGLISH: "Director spacing",
        Language.SPANISH: "Separación del director",
    },
    "field.top_hat_radius": {
        Language.ENGLISH: "Top-hat radius",
        Language.SPANISH: "Radio del sombrero capacitivo",
    },
    "field.loading_coil_offset": {
        Language.ENGLISH: "Loading-coil offset",
        Language.SPANISH: "Posición de la bobina de carga",
    },
    "field.sag": {
        Language.ENGLISH: "Wire sag",
        Language.SPANISH: "Flecha del hilo",
    },
    "geometry.sag_note": {
        Language.ENGLISH: "Sagged wire: {segments} straight segments.",
        Language.SPANISH: "Hilo con flecha: {segments} tramos rectos.",
    },
    "geometry.cobweb_note": {
        Language.ENGLISH: "{band} square side {side} m; nested bands share the feed.",
        Language.SPANISH: "Lado del cuadrado de {band} {side} m; las bandas anidadas comparten la alimentación.",
    },
    "field.base_height": {Language.ENGLISH: "Base height", Language.SPANISH: "Altura de base"},
    "field.orientation": {Language.ENGLISH: "Orientation", Language.SPANISH: "Orientación"},
    "field.polarization": {
        Language.ENGLISH: "Polarization",
        Language.SPANISH: "Polarización",
    },
    "orientation.horizontal": {Language.ENGLISH: "Horizontal", Language.SPANISH: "Horizontal"},
    "orientation.vertical": {Language.ENGLISH: "Vertical", Language.SPANISH: "Vertical"},
    "field.azimuth": {Language.ENGLISH: "Azimuth (°)", Language.SPANISH: "Azimut (°)"},
    "field.diameter": {Language.ENGLISH: "Wire diameter", Language.SPANISH: "Diámetro del hilo"},
    "field.wire_radius": {
        Language.ENGLISH: "Wire radius (mm)",
        Language.SPANISH: "Radio del hilo (mm)",
    },
    "field.material": {Language.ENGLISH: "Material", Language.SPANISH: "Material"},
    "field.ground": {Language.ENGLISH: "Ground", Language.SPANISH: "Suelo"},
    "field.permittivity": {
        Language.ENGLISH: "Relative permittivity",
        Language.SPANISH: "Permitividad relativa",
    },
    "field.conductivity": {
        Language.ENGLISH: "Conductivity (S/m)",
        Language.SPANISH: "Conductividad (S/m)",
    },
    "field.soil_preset": {
        Language.ENGLISH: "Soil preset",
        Language.SPANISH: "Tipo de suelo",
    },
    "soil.custom": {
        Language.ENGLISH: "Custom / measured",
        Language.SPANISH: "Personalizado / medido",
    },
    "soil.average": {
        Language.ENGLISH: "Average soil / clay",
        Language.SPANISH: "Suelo promedio / arcilla",
    },
    "soil.rich": {
        Language.ENGLISH: "Rich soil / loam",
        Language.SPANISH: "Suelo rico / limo",
    },
    "soil.dry_sand": {
        Language.ENGLISH: "Dry sand",
        Language.SPANISH: "Arena seca",
    },
    "soil.rocky": {
        Language.ENGLISH: "Rocky soil",
        Language.SPANISH: "Suelo rocoso",
    },
    "soil.fresh_water": {
        Language.ENGLISH: "Fresh water",
        Language.SPANISH: "Agua dulce",
    },
    "soil.salt_water": {
        Language.ENGLISH: "Salt water",
        Language.SPANISH: "Agua salada",
    },
    "soil.hint": {
        Language.ENGLISH: (
            "Typical HF starting values adapted from the ARRL/Terman ground "
            "table. Moisture, frequency, and local geology change the real "
            "values; edit the numbers or choose Custom for measurements."
        ),
        Language.SPANISH: (
            "Valores típicos de partida para HF adaptados de la tabla de suelo "
            "ARRL/Terman. La humedad, la frecuencia y la geología local cambian "
            "los valores reales; editá los números o elegí Personalizado para "
            "usar mediciones."
        ),
    },
    "field.reference_impedance": {
        Language.ENGLISH: "Reference impedance (Ω)",
        Language.SPANISH: "Impedancia de referencia (Ω)",
    },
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
    "feed_line.title": {
        Language.ENGLISH: "Feed Line",
        Language.SPANISH: "Línea de alimentación",
    },
    "feed_line.enabled": {
        Language.ENGLISH: "Enable feed line",
        Language.SPANISH: "Habilitar línea de alimentación",
    },
    "feed_line.catalog": {
        Language.ENGLISH: "Catalog",
        Language.SPANISH: "Catálogo",
    },
    "feed_line.catalog_custom": {
        Language.ENGLISH: "Custom",
        Language.SPANISH: "Personalizado",
    },
    "feed_line.catalog_custom_hint": {
        Language.ENGLISH: (
            "Custom values. Select a catalog cable to fill impedance, velocity factor, "
            "and matched loss and enable the feed line."
        ),
        Language.SPANISH: (
            "Valores personalizados. Seleccioná un cable del catálogo para completar "
            "impedancia, factor de velocidad y pérdida adaptada y habilitar la línea de "
            "alimentación."
        ),
    },
    "feed_line.catalog_table_hint": {
        Language.ENGLISH: (
            "Frequency-dependent datasheet attenuation from {source}, "
            "{minimum}-{maximum} MHz. Values are interpolated in log frequency; "
            "endpoint values are used outside the range and preflight warns."
        ),
        Language.SPANISH: (
            "Atenuación de hoja de datos dependiente de la frecuencia de {source}, "
            "{minimum}-{maximum} MHz. Los valores se interpolan en frecuencia "
            "logarítmica; fuera del rango se usan los extremos y la verificación "
            "previa lo advierte."
        ),
    },
    "feed_line.catalog_hint": {
        Language.ENGLISH: (
            "Datasheet point: {loss} at {frequency}. The simulation uses this constant "
            "matched loss."
        ),
        Language.SPANISH: (
            "Punto de hoja de datos: {loss} a {frequency}. La simulación usa esta pérdida "
            "adaptada constante."
        ),
    },
    "feed_line.characteristic_impedance": {
        Language.ENGLISH: "Characteristic impedance",
        Language.SPANISH: "Impedancia característica",
    },
    "feed_line.length": {
        Language.ENGLISH: "Length",
        Language.SPANISH: "Longitud",
    },
    "feed_line.velocity_factor": {
        Language.ENGLISH: "Velocity factor",
        Language.SPANISH: "Factor de velocidad",
    },
    "feed_line.loss": {
        Language.ENGLISH: "Matched loss",
        Language.SPANISH: "Pérdida adaptada",
    },
    "feed_line.hint": {
        Language.ENGLISH: (
            "The feed line transforms the impedance and SWR to the transmitter. "
            "It does not change the antenna pattern or power gain."
        ),
        Language.SPANISH: (
            "La línea transforma la impedancia y la ROE hacia el transmisor. "
            "No cambia el patrón ni la ganancia de potencia de la antena."
        ),
    },
    "balun_loss.title": {
        Language.ENGLISH: "Balun/Unun Loss",
        Language.SPANISH: "Pérdida de balun/unun",
    },
    "balun_loss.enabled": {
        Language.ENGLISH: "Enable balun/unun loss",
        Language.SPANISH: "Habilitar pérdida de balun/unun",
    },
    "balun_loss.reference_frequency": {
        Language.ENGLISH: "Reference frequency",
        Language.SPANISH: "Frecuencia de referencia",
    },
    "balun_loss.reference_loss": {
        Language.ENGLISH: "Loss at reference",
        Language.SPANISH: "Pérdida en la referencia",
    },
    "balun_loss.exponent": {
        Language.ENGLISH: "Frequency exponent",
        Language.SPANISH: "Exponente de frecuencia",
    },
    "balun_loss.preview": {
        Language.ENGLISH: "{values}",
        Language.SPANISH: "{values}",
    },
    "balun_loss.disabled": {
        Language.ENGLISH: "Disabled.",
        Language.SPANISH: "Deshabilitado.",
    },
    "balun_loss.hint": {
        Language.ENGLISH: (
            "Matched insertion loss fitted as loss = Lref x (f/fref)^n. It "
            "reduces realized gain but does not change geometry, impedance, or "
            "SWR. This is an application model, not a core-loss calculation."
        ),
        Language.SPANISH: (
            "Pérdida de inserción adaptada ajustada como pérdida = Lref x "
            "(f/fref)^n. Reduce la ganancia realizada pero no cambia la "
            "geometría, la impedancia ni la ROE. Es un modelo de aplicación, no "
            "un cálculo de pérdidas del núcleo."
        ),
    },
    "feed_matching.title": {
        Language.ENGLISH: "Feed & matching",
        Language.SPANISH: "Alimentación y adaptación",
    },
    "feed_matching.endfed": {
        Language.ENGLISH: "EFHW design matching",
        Language.SPANISH: "Adaptación del diseño EFHW",
    },
    "feed_matching.project": {
        Language.ENGLISH: "Project matching",
        Language.SPANISH: "Adaptación del proyecto",
    },
    "feed_matching.feed_line": {
        Language.ENGLISH: "Feed line",
        Language.SPANISH: "Línea de alimentación",
    },
    "feed_matching.balun": {
        Language.ENGLISH: "Balun/unun loss",
        Language.SPANISH: "Pérdida de balun/unun",
    },
    "feed_matching.connection": {
        Language.ENGLISH: "Connection",
        Language.SPANISH: "Conexión",
    },
    "feed_matching.balance": {
        Language.ENGLISH: "Feed balance",
        Language.SPANISH: "Balance de alimentación",
    },
    "feed_matching.current_balun": {
        Language.ENGLISH: "Current balun/choke installed",
        Language.SPANISH: "Balún/choke de corriente instalado",
    },
    "feed_matching.balance_integrated": {
        Language.ENGLISH: ("Integrated common-mode choke: no separate current balun is required."),
        Language.SPANISH: (
            "Choke de modo común integrado: no se requiere un balún de corriente separado."
        ),
    },
    "feed_matching.balance_required": {
        Language.ENGLISH: (
            "Balanced antenna: a current balun/choke is normally required. "
            "Common-mode choking is not modeled."
        ),
        Language.SPANISH: (
            "Antena balanceada: normalmente se requiere un balún/choke de corriente. "
            "El choking de modo común no está modelado."
        ),
    },
    "feed_matching.balance_installed": {
        Language.ENGLISH: (
            "Balanced antenna: a current balun/choke is recorded. Common-mode "
            "choking is not modeled."
        ),
        Language.SPANISH: (
            "Antena balanceada: hay un balún/choke de corriente registrado. El "
            "choking de modo común no está modelado."
        ),
    },
    "feed_matching.balance_not_required": {
        Language.ENGLISH: "This feed is unbalanced; a current balun/choke is not required by the family.",
        Language.SPANISH: "Esta alimentación es desbalanceada; la familia no requiere un balún/choke de corriente.",
    },
    "feed_matching.balance_unknown": {
        Language.ENGLISH: (
            "Feed balance is not classified for this geometry; verify whether a "
            "current balun/choke is needed."
        ),
        Language.SPANISH: (
            "El balance de alimentación no está clasificado para esta geometría; "
            "verificá si hace falta un balún/choke de corriente."
        ),
    },
    "feed_matching.none": {
        Language.ENGLISH: "None",
        Language.SPANISH: "Ninguna",
    },
    "feed_matching.not_applicable": {
        Language.ENGLISH: "Not applicable",
        Language.SPANISH: "No aplica",
    },
    "feed_matching.active": {
        Language.ENGLISH: "active",
        Language.SPANISH: "activa",
    },
    "feed_matching.inactive": {
        Language.ENGLISH: "inactive",
        Language.SPANISH: "inactiva",
    },
    "feed_matching.retained": {
        Language.ENGLISH: "retained, not applied",
        Language.SPANISH: "retenida, no aplicada",
    },
    "feed_matching.internal_value": {
        Language.ENGLISH: ("{capacitance} pF shunt + {leakage} µH leakage ({status})"),
        Language.SPANISH: ("{capacitance} pF en paralelo + {leakage} µH de fuga ({status})"),
    },
    "feed_matching.network_state": {
        Language.ENGLISH: "{network} ({state}, {position})",
        Language.SPANISH: "{network} ({state}, {position})",
    },
    "feed_matching.position_feedpoint": {
        Language.ENGLISH: "at feedpoint",
        Language.SPANISH: "en el feedpoint",
    },
    "feed_matching.position_shack": {
        Language.ENGLISH: "in shack",
        Language.SPANISH: "en la estación",
    },
    "feed_matching.feed_line_value": {
        Language.ENGLISH: "{impedance} Ω · {length} {unit} · VF {velocity}",
        Language.SPANISH: "{impedance} Ω · {length} {unit} · FV {velocity}",
    },
    "feed_matching.balun_value": {
        Language.ENGLISH: "{loss} dB at {frequency} MHz · exponent {exponent}",
        Language.SPANISH: "{loss} dB a {frequency} MHz · exponente {exponent}",
    },
    "feed_connection.title": {
        Language.ENGLISH: "Feed connection detail",
        Language.SPANISH: "Detalle de conexión de alimentación",
    },
    "feed_connection.view": {
        Language.ENGLISH: "View feed connection...",
        Language.SPANISH: "Ver conexión de alimentación...",
    },
    "feed_connection.unavailable": {
        Language.ENGLISH: "Not available",
        Language.SPANISH: "No disponible",
    },
    "feed_connection.from": {
        Language.ENGLISH: "From",
        Language.SPANISH: "Desde",
    },
    "feed_connection.to": {
        Language.ENGLISH: "To",
        Language.SPANISH: "Hacia",
    },
    "feed_connection.notes": {
        Language.ENGLISH: "Notes",
        Language.SPANISH: "Notas",
    },
    "feed_connection.modeled": {
        Language.ENGLISH: "Modeled",
        Language.SPANISH: "Modelado",
    },
    "feed_connection.recorded": {
        Language.ENGLISH: "Recorded",
        Language.SPANISH: "Registrado",
    },
    "feed_connection.recommended": {
        Language.ENGLISH: "Recommended",
        Language.SPANISH: "Recomendado",
    },
    "feed_connection.not_modeled": {
        Language.ENGLISH: "Not modeled",
        Language.SPANISH: "No modelado",
    },
    "feed_connection.hardware": {
        Language.ENGLISH: "Matching hardware: {value}",
        Language.SPANISH: "Herraje de adaptación: {value}",
    },
    "feed_connection.steps_value": {
        Language.ENGLISH: "Assembly steps:\n{value}",
        Language.SPANISH: "Pasos de armado:\n{value}",
    },
    "feed_connection.limitations_value": {
        Language.ENGLISH: "Limitations:\n{value}",
        Language.SPANISH: "Limitaciones:\n{value}",
    },
    "action.feed_connection": {
        Language.ENGLISH: "Feed Connection Detail...",
        Language.SPANISH: "Detalle de conexión de alimentación...",
    },
    "help.section.feed_connection": {
        Language.ENGLISH: "Physical feed wiring, interface, and modeled limits.",
        Language.SPANISH: "Cableado físico de alimentación, interfaz y límites modelados.",
    },
    "help.action.feed_connection": {
        Language.ENGLISH: "Open the read-only physical feed connection detail.",
        Language.SPANISH: "Abrí el detalle físico de conexión de alimentación, solo lectura.",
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
    "feed_chain.title": {
        Language.ENGLISH: "Feed-chain loss budget",
        Language.SPANISH: "Presupuesto de pérdidas de la cadena",
    },
    "feed_chain.path_direct": {
        Language.ENGLISH: "Transmitter → feed line → antenna.",
        Language.SPANISH: "Transmisor → línea → antena.",
    },
    "feed_chain.path_feedpoint": {
        Language.ENGLISH: "Transmitter → feed line → matching network (feedpoint) → antenna.",
        Language.SPANISH: "Transmisor → línea → red de adaptación (feedpoint) → antena.",
    },
    "feed_chain.path_shack": {
        Language.ENGLISH: "Transmitter → matching network (shack) → feed line → antenna.",
        Language.SPANISH: "Transmisor → red de adaptación (estación) → línea → antena.",
    },
    "feed_chain.power": {
        Language.ENGLISH: "Transmitter power",
        Language.SPANISH: "Potencia del transmisor",
    },
    "feed_chain.frequency": {
        Language.ENGLISH: "Frequency (MHz)",
        Language.SPANISH: "Frecuencia (MHz)",
    },
    "feed_chain.swr": {
        Language.ENGLISH: "SWR",
        Language.SPANISH: "ROE",
    },
    "feed_chain.mismatch": {
        Language.ENGLISH: "Mismatch",
        Language.SPANISH: "Desadaptación",
    },
    "feed_chain.line": {
        Language.ENGLISH: "Line",
        Language.SPANISH: "Línea",
    },
    "feed_chain.branch": {
        Language.ENGLISH: "Branch",
        Language.SPANISH: "Ramas",
    },
    "feed_chain.network": {
        Language.ENGLISH: "Network",
        Language.SPANISH: "Red",
    },
    "feed_chain.isolation": {
        Language.ENGLISH: "Isolation",
        Language.SPANISH: "Aislamiento",
    },
    "feed_chain.balun": {
        Language.ENGLISH: "Balun",
        Language.SPANISH: "Balun",
    },
    "feed_chain.transformer": {
        Language.ENGLISH: "Transformer",
        Language.SPANISH: "Transformador",
    },
    "feed_chain.delivered": {
        Language.ENGLISH: "At antenna",
        Language.SPANISH: "En antena",
    },
    "feed_chain.radiated": {
        Language.ENGLISH: "Radiated",
        Language.SPANISH: "Radiada",
    },
    "feed_chain.dominant": {
        Language.ENGLISH: "Dominant loss",
        Language.SPANISH: "Pérdida dominante",
    },
    "feed_chain.summary": {
        Language.ENGLISH: ("At {power} W: worst line loss {line} dB, worst SWR {swr}."),
        Language.SPANISH: ("Con {power} W: peor pérdida de línea {line} dB, peor ROE {swr}."),
    },
    "feed_chain.hint": {
        Language.ENGLISH: (
            "Losses are evaluated from the current simulation. The component "
            "values may not add exactly under mismatch. Change the matching-network "
            "position or feed line and simulate again to update the budget."
        ),
        Language.SPANISH: (
            "Las pérdidas se evalúan con la simulación actual. Los componentes "
            "pueden no sumar exactamente con desadaptación. Cambiá la posición de "
            "la red o la línea y volvé a simular para actualizar el presupuesto."
        ),
    },
    "feed_matching.override_warning": {
        Language.ENGLISH: (
            "The project matching network overrides the internal EFHW matching "
            "network. The internal values are retained but not applied; the two "
            "networks are not cascaded."
        ),
        Language.SPANISH: (
            "La red de adaptación del proyecto reemplaza la red interna del EFHW. "
            "Los valores internos se retienen pero no se aplican; las dos redes no "
            "se conectan en cascada."
        ),
    },
    "feed_matching.edit": {
        Language.ENGLISH: "Edit project network...",
        Language.SPANISH: "Editar red del proyecto...",
    },
    "feed_matching.remove": {
        Language.ENGLISH: "Remove project network",
        Language.SPANISH: "Quitar red del proyecto",
    },
    "feed_matching.remove_title": {
        Language.ENGLISH: "Remove matching network",
        Language.SPANISH: "Quitar red de adaptación",
    },
    "feed_matching.remove_question": {
        Language.ENGLISH: (
            "Remove the project matching network? The internal EFHW matching "
            "network will become effective again."
        ),
        Language.SPANISH: (
            "¿Quitar la red de adaptación del proyecto? La red interna del EFHW "
            "volverá a ser efectiva."
        ),
    },
    "matching_network.replace_title": {
        Language.ENGLISH: "Replace matching network",
        Language.SPANISH: "Reemplazar red de adaptación",
    },
    "matching_network.replace_question": {
        Language.ENGLISH: (
            "A project matching network already exists. Replace it with a network "
            "designed from this impedance point?"
        ),
        Language.SPANISH: (
            "Ya existe una red de adaptación del proyecto. ¿Reemplazarla por una "
            "red diseñada desde este punto de impedancia?"
        ),
    },
    "matching_network.efhw_override_title": {
        Language.ENGLISH: "EFHW matching override",
        Language.SPANISH: "Reemplazo de adaptación del EFHW",
    },
    "matching_network.efhw_override_question": {
        Language.ENGLISH: (
            "This design has an active internal EFHW matching network. The project "
            "network will replace it; the two networks are not cascaded. Continue?"
        ),
        Language.SPANISH: (
            "Este diseño tiene una red de adaptación interna del EFHW activa. La "
            "red del proyecto la reemplazará; las dos redes no se conectan en "
            "cascada. ¿Continuar?"
        ),
    },
    "results.create_matching_network": {
        Language.ENGLISH: "Create Project Matching Network...",
        Language.SPANISH: "Crear red de adaptación del proyecto...",
    },
    "results.matching_point_unavailable": {
        Language.ENGLISH: "Raw feed impedance is unavailable for this row.",
        Language.SPANISH: "La impedancia cruda de alimentación no está disponible para esta fila.",
    },
    "matching_network.title": {
        Language.ENGLISH: "Matching Network",
        Language.SPANISH: "Red de adaptación",
    },
    "matching_network.preview_title": {
        Language.ENGLISH: "Matching preview",
        Language.SPANISH: "Vista previa de adaptación",
    },
    "matching_network.preview_note": {
        Language.ENGLISH: (
            "Preview only: edit the component values to move the Smith locus. "
            "This network is not saved as the project matching network."
        ),
        Language.SPANISH: (
            "Solo vista previa: editá los componentes para mover el locus de Smith. "
            "Esta red no se guarda como la red de adaptación del proyecto."
        ),
    },
    "matching_network.design_target": {
        Language.ENGLISH: "Design target",
        Language.SPANISH: "Objetivo de diseño",
    },
    "matching_network.components": {
        Language.ENGLISH: "Components",
        Language.SPANISH: "Componentes",
    },
    "matching_network.enabled": {
        Language.ENGLISH: "Enable matching network",
        Language.SPANISH: "Habilitar red de adaptación",
    },
    "matching_network.series_l": {
        Language.ENGLISH: "Series inductance",
        Language.SPANISH: "Inductancia serie",
    },
    "matching_network.series_c": {
        Language.ENGLISH: "Series capacitance",
        Language.SPANISH: "Capacitancia serie",
    },
    "matching_network.shunt_l": {
        Language.ENGLISH: "Shunt inductance",
        Language.SPANISH: "Inductancia paralelo",
    },
    "matching_network.shunt_c": {
        Language.ENGLISH: "Shunt capacitance",
        Language.SPANISH: "Capacitancia paralelo",
    },
    "matching_network.q_factor": {
        Language.ENGLISH: "Component Q (0 = lossless)",
        Language.SPANISH: "Q de componentes (0 = sin pérdidas)",
    },
    "matching_network.design_q": {
        Language.ENGLISH: "Design Q (0 = auto)",
        Language.SPANISH: "Q de diseño (0 = automático)",
    },
    "matching_network.design_q_auto": {
        Language.ENGLISH: "Auto",
        Language.SPANISH: "Automático",
    },
    "matching_network.lossless": {
        Language.ENGLISH: "Lossless",
        Language.SPANISH: "Sin pérdidas",
    },
    "matching_network.topology": {
        Language.ENGLISH: "Topology",
        Language.SPANISH: "Topología",
    },
    "matching_network.position": {
        Language.ENGLISH: "Position",
        Language.SPANISH: "Posición",
    },
    "matching_network.position_feedpoint": {
        Language.ENGLISH: "At the antenna feedpoint",
        Language.SPANISH: "En el punto de alimentación",
    },
    "matching_network.position_shack": {
        Language.ENGLISH: "In the shack, before the feed line",
        Language.SPANISH: "En la estación, antes de la línea",
    },
    "matching_network.input_shunt_l": {
        Language.ENGLISH: "Input shunt inductance",
        Language.SPANISH: "Inductancia paralelo de entrada",
    },
    "matching_network.input_shunt_c": {
        Language.ENGLISH: "Input shunt capacitance",
        Language.SPANISH: "Capacitancia paralelo de entrada",
    },
    "matching_network.output_shunt_l": {
        Language.ENGLISH: "Output shunt inductance",
        Language.SPANISH: "Inductancia paralelo de salida",
    },
    "matching_network.output_shunt_c": {
        Language.ENGLISH: "Output shunt capacitance",
        Language.SPANISH: "Capacitancia paralelo de salida",
    },
    "matching_network.input_series_l": {
        Language.ENGLISH: "Input series inductance",
        Language.SPANISH: "Inductancia serie de entrada",
    },
    "matching_network.input_series_c": {
        Language.ENGLISH: "Input series capacitance",
        Language.SPANISH: "Capacitancia serie de entrada",
    },
    "matching_network.output_series_l": {
        Language.ENGLISH: "Output series inductance",
        Language.SPANISH: "Inductancia serie de salida",
    },
    "matching_network.output_series_c": {
        Language.ENGLISH: "Output series capacitance",
        Language.SPANISH: "Capacitancia serie de salida",
    },
    "matching_network.load_r": {
        Language.ENGLISH: "Load R at design frequency",
        Language.SPANISH: "R de carga en la frecuencia de diseño",
    },
    "matching_network.load_x": {
        Language.ENGLISH: "Load X at design frequency",
        Language.SPANISH: "X de carga en la frecuencia de diseño",
    },
    "matching_network.source_impedance": {
        Language.ENGLISH: "Source impedance",
        Language.SPANISH: "Impedancia de la fuente",
    },
    "matching_network.design_origin": {
        Language.ENGLISH: "Target origin",
        Language.SPANISH: "Origen del objetivo",
    },
    "matching_network.origin.none": {
        Language.ENGLISH: "Not recorded",
        Language.SPANISH: "Sin registrar",
    },
    "matching_network.origin.manual": {
        Language.ENGLISH: "Manual entry",
        Language.SPANISH: "Entrada manual",
    },
    "matching_network.origin.simulation": {
        Language.ENGLISH: "Current simulation point",
        Language.SPANISH: "Punto de simulación actual",
    },
    "matching_network.use_current_point": {
        Language.ENGLISH: "Use current simulation point",
        Language.SPANISH: "Usar punto de simulación actual",
    },
    "matching_network.frequency": {
        Language.ENGLISH: "Design frequency",
        Language.SPANISH: "Frecuencia de diseño",
    },
    "matching_network.auto_design": {
        Language.ENGLISH: "Auto-design network",
        Language.SPANISH: "Diseñar red automáticamente",
    },
    "matching_network.auto_unavailable": {
        Language.ENGLISH: (
            "No matching network fits this load, frequency, and design Q. "
            "Increase the design Q or choose another topology."
        ),
        Language.SPANISH: (
            "Ninguna red de adaptación encaja con esta carga, frecuencia y Q de "
            "diseño. Aumentá el Q de diseño o elegí otra topología."
        ),
    },
    "matching_network.shunt_at_input": {
        Language.ENGLISH: "Shunt element on the transmitter side",
        Language.SPANISH: "Elemento paralelo del lado del transmisor",
    },
    "matching_network.hint": {
        Language.ENGLISH: (
            "Lossless L, Pi, or T network evaluated before the feed line. It "
            "changes impedance and SWR but not the antenna pattern or power gain."
        ),
        Language.SPANISH: (
            "Red L, Pi o T sin pérdidas evaluada antes de la línea. Cambia la "
            "impedancia y la ROE, pero no el patrón ni la ganancia de potencia."
        ),
    },
    "matching_network.override_warning": {
        Language.ENGLISH: (
            "This network replaces the internal EFHW matching unit on end-fed "
            "designs. The internal values stay in the design but are not applied; "
            "the networks are not cascaded."
        ),
        Language.SPANISH: (
            "Esta red reemplaza la unidad de adaptación interna del EFHW en diseños "
            "alimentados en el extremo. Los valores internos quedan en el diseño "
            "pero no se aplican; las redes no se conectan en cascada."
        ),
    },
    "field.sweep": {Language.ENGLISH: "Frequency sweep", Language.SPANISH: "Barrido de frecuencia"},
    "field.sweep_enabled": {
        Language.ENGLISH: "Enable sweep",
        Language.SPANISH: "Habilitar barrido",
    },
    "field.sweep_start": {Language.ENGLISH: "Start (MHz)", Language.SPANISH: "Inicio (MHz)"},
    "field.sweep_stop": {Language.ENGLISH: "Stop (MHz)", Language.SPANISH: "Fin (MHz)"},
    "field.sweep_points": {Language.ENGLISH: "Points", Language.SPANISH: "Puntos"},
    "material.copper": {Language.ENGLISH: "Copper", Language.SPANISH: "Cobre"},
    "material.aluminum": {Language.ENGLISH: "Aluminum", Language.SPANISH: "Aluminio"},
    "material.stainless_steel_304": {
        Language.ENGLISH: "Stainless steel 304",
        Language.SPANISH: "Acero inoxidable 304",
    },
    "ground.free_space": {Language.ENGLISH: "Free space", Language.SPANISH: "Espacio libre"},
    "ground.perfect": {Language.ENGLISH: "Perfect ground", Language.SPANISH: "Suelo perfecto"},
    "ground.finite": {Language.ENGLISH: "Finite ground", Language.SPANISH: "Suelo finito"},
    "units.metric_auto": {
        Language.ENGLISH: "Metric — Auto (mm/cm/m)",
        Language.SPANISH: "Métrico — Automático (mm/cm/m)",
    },
    "units.metric_fixed": {
        Language.ENGLISH: "Metric — Meters (fixed)",
        Language.SPANISH: "Métrico — Metros (fijo)",
    },
    "units.imperial_auto": {
        Language.ENGLISH: "Imperial — Auto (in/ft)",
        Language.SPANISH: "Imperial — Automático (in/ft)",
    },
    "units.imperial_fixed": {
        Language.ENGLISH: "Imperial — Feet (fixed)",
        Language.SPANISH: "Imperial — Pies (fijo)",
    },
    "status.loading_design": {
        Language.ENGLISH: "Loading design results…",
        Language.SPANISH: "Cargando resultados del diseño…",
    },
    "status.loading_patterns": {
        Language.ENGLISH: "Loading far-field patterns…",
        Language.SPANISH: "Cargando patrones de campo lejano…",
    },
    "status.ready": {Language.ENGLISH: "Ready", Language.SPANISH: "Listo"},
    "status.camera_linked": {
        Language.ENGLISH: "3D views linked; geometry camera adopted.",
        Language.SPANISH: "Vistas 3D vinculadas; se adoptó la cámara de geometría.",
    },
    "status.camera_unlinked": {
        Language.ENGLISH: "3D view link off.",
        Language.SPANISH: "Enlace de vistas 3D desactivado.",
    },
    "status.camera_link_construction": {
        Language.ENGLISH: "3D view link off: geometry is in Construction view.",
        Language.SPANISH: "Enlace 3D desactivado: geometría está en vista de Construcción.",
    },
    "status.simulating": {Language.ENGLISH: "Simulating...", Language.SPANISH: "Simulando..."},
    "status.comparing": {
        Language.ENGLISH: "Comparing designs...",
        Language.SPANISH: "Comparando diseños...",
    },
    "status.comparing_progress": {
        Language.ENGLISH: "Comparing {index}/{total}: {name}",
        Language.SPANISH: "Comparando {index}/{total}: {name}",
    },
    "status.comparison_done": {
        Language.ENGLISH: "Comparison complete.",
        Language.SPANISH: "Comparación completa.",
    },
    "status.comparison_cancelled": {
        Language.ENGLISH: "Comparison cancelled.",
        Language.SPANISH: "Comparación cancelada.",
    },
    "status.completed": {
        Language.ENGLISH: "Simulation completed",
        Language.SPANISH: "Simulación completada",
    },
    "status.cancelled": {
        Language.ENGLISH: "Simulation cancelled",
        Language.SPANISH: "Simulación cancelada",
    },
    "status.partial": {
        Language.ENGLISH: "Simulation partially completed",
        Language.SPANISH: "Simulación completada parcialmente",
    },
    "status.error": {Language.ENGLISH: "Simulation failed", Language.SPANISH: "Simulación fallida"},
    "status.solver": {
        Language.ENGLISH: "NEC engine: {solver}",
        Language.SPANISH: "Motor NEC: {solver}",
    },
    "status.no_solver": {
        Language.ENGLISH: "NEC engine not configured",
        Language.SPANISH: "Motor NEC no configurado",
    },
    "status.solver_missing": {
        Language.ENGLISH: "Solver not found. Build nec2c or set NEC2C.",
        Language.SPANISH: "No se encontró el motor. Compilá nec2c o definí NEC2C.",
    },
    "status.unsaved": {
        Language.ENGLISH: "Unsaved changes",
        Language.SPANISH: "Cambios sin guardar",
    },
    "status.installation_profile": {
        Language.ENGLISH: "Installation profile updated.",
        Language.SPANISH: "Perfil de instalación actualizado.",
    },
    "status.construction_record": {
        Language.ENGLISH: "As-built record updated.",
        Language.SPANISH: "Registro as-built actualizado.",
    },
    "status.bom_costs_saved": {
        Language.ENGLISH: "BOM costs saved.",
        Language.SPANISH: "Costos del BOM guardados.",
    },
    "status.design_changed": {
        Language.ENGLISH: "Design changed. Simulate again.",
        Language.SPANISH: "Diseño modificado. Simulá de nuevo.",
    },
    "status.solver_changed_results_cleared": {
        Language.ENGLISH: (
            "Solver changed. Cached results and cross-solver comparisons were "
            "cleared; simulate or compare again."
        ),
        Language.SPANISH: (
            "Solver cambiado. Se borraron los resultados en caché y las "
            "comparaciones entre solvers; simulá o compará de nuevo."
        ),
    },
    "status.vna_imported": {
        Language.ENGLISH: "VNA measurements imported.",
        Language.SPANISH: "Mediciones de VNA importadas.",
    },
    "status.measurement_updated": {
        Language.ENGLISH: "Measurement details updated.",
        Language.SPANISH: "Detalles de la medición actualizados.",
    },
    "status.measurement_deleted": {
        Language.ENGLISH: "Measurement deleted.",
        Language.SPANISH: "Medición eliminada.",
    },
    "status.measurement_sessions": {
        Language.ENGLISH: "Measurement sessions updated.",
        Language.SPANISH: "Sesiones de medición actualizadas.",
    },
    "status.project_journal": {
        Language.ENGLISH: "Project journal updated.",
        Language.SPANISH: "Bitácora del proyecto actualizada.",
    },
    "status.tuning_applied": {
        Language.ENGLISH: "Tuning change applied.",
        Language.SPANISH: "Cambio de ajuste aplicado.",
    },
    "status.parameter_sweep_applied": {
        Language.ENGLISH: "Sweep point applied.",
        Language.SPANISH: "Punto del barrido aplicado.",
    },
    "status.guided_experiment_applied": {
        Language.ENGLISH: "Guided experiment point applied.",
        Language.SPANISH: "Punto del experimento guiado aplicado.",
    },
    "design.provenance": {
        Language.ENGLISH: "Estimated design: {method} · confidence: {confidence} · tolerance: {tolerance}",
        Language.SPANISH: "Diseño estimado: {method} · confianza: {confidence} · tolerancia: {tolerance}",
    },
    "status.design_estimated": {
        Language.ENGLISH: "Estimated dimensions applied. Review them and simulate.",
        Language.SPANISH: "Dimensiones estimadas aplicadas. Revisalas y simulá.",
    },
    "status.frequency_scaled": {
        Language.ENGLISH: "Geometry scaled. Review the dimensions and simulate.",
        Language.SPANISH: "Geometría escalada. Revisá las dimensiones y simulá.",
    },
    "status.estimate_apply_manual_refine": {
        Language.ENGLISH: "Estimated dimensions applied. Open the family optimizer to refine them when available.",
        Language.SPANISH: "Dimensiones estimadas aplicadas. Abrí el optimizador de familia para refinarlas cuando esté disponible.",
    },
    "status.cancelling": {Language.ENGLISH: "Cancelling...", Language.SPANISH: "Cancelando..."},
    "progress.accessible_name": {
        Language.ENGLISH: "Task progress",
        Language.SPANISH: "Progreso de la tarea",
    },
    "progress.working": {
        Language.ENGLISH: "Working...",
        Language.SPANISH: "Trabajando...",
    },
    "progress.preparing": {
        Language.ENGLISH: "Preparing model...",
        Language.SPANISH: "Preparando modelo...",
    },
    "progress.running_solver": {
        Language.ENGLISH: "Running {solver}...",
        Language.SPANISH: "Ejecutando {solver}...",
    },
    "progress.solver_unknown": {
        Language.ENGLISH: "solver",
        Language.SPANISH: "solver",
    },
    "progress.processing": {
        Language.ENGLISH: "Processing results...",
        Language.SPANISH: "Procesando resultados...",
    },
    "progress.analyzing_bands": {
        Language.ENGLISH: "Analyzing bands...",
        Language.SPANISH: "Analizando bandas...",
    },
    "progress.with_elapsed": {
        Language.ENGLISH: "{text} · {seconds} s",
        Language.SPANISH: "{text} · {seconds} s",
    },
    "progress.completed": {
        Language.ENGLISH: "Completed",
        Language.SPANISH: "Completado",
    },
    "progress.cancelled": {
        Language.ENGLISH: "Cancelled",
        Language.SPANISH: "Cancelado",
    },
    "progress.failed": {
        Language.ENGLISH: "Failed",
        Language.SPANISH: "Fallido",
    },
    "status.preparing_save": {
        Language.ENGLISH: "Preparing project...",
        Language.SPANISH: "Preparando proyecto...",
    },
    "status.loading_results": {
        Language.ENGLISH: "Loading project results...",
        Language.SPANISH: "Cargando resultados del proyecto...",
    },
    "status.preparing_recovery": {
        Language.ENGLISH: "Preparing recovery...",
        Language.SPANISH: "Preparando recuperación...",
    },
    "status.opening": {
        Language.ENGLISH: "Opening project...",
        Language.SPANISH: "Abriendo proyecto...",
    },
    "status.writing": {
        Language.ENGLISH: "Writing project…",
        Language.SPANISH: "Escribiendo proyecto…",
    },
    "status.reopening": {
        Language.ENGLISH: "Reopening project…",
        Language.SPANISH: "Reabriendo proyecto…",
    },
    "status.saved": {Language.ENGLISH: "Project saved.", Language.SPANISH: "Proyecto guardado."},
    "status.opened": {Language.ENGLISH: "Project opened.", Language.SPANISH: "Proyecto abierto."},
    "status.opened_design_only": {
        Language.ENGLISH: "Project opened without simulation history.",
        Language.SPANISH: "Proyecto abierto sin historial de simulaciones.",
    },
    "status.saved_design_only": {
        Language.ENGLISH: "Project saved without simulation history.",
        Language.SPANISH: "Proyecto guardado sin historial de simulaciones.",
    },
    "status.recent_removed": {
        Language.ENGLISH: "Removed from recent projects.",
        Language.SPANISH: "Quitado de proyectos recientes.",
    },
    "status.recovered": {
        Language.ENGLISH: "Recovered unsaved project.",
        Language.SPANISH: "Proyecto sin guardar recuperado.",
    },
    "status.recent_missing": {
        Language.ENGLISH: "The last project was missing; removed from recent projects.",
        Language.SPANISH: "El último proyecto faltaba; se quitó de recientes.",
    },
    "status.exporting_bundle": {
        Language.ENGLISH: "Preparing project bundle...",
        Language.SPANISH: "Preparando bundle del proyecto...",
    },
    "status.importing_bundle": {
        Language.ENGLISH: "Importing project bundle...",
        Language.SPANISH: "Importando bundle del proyecto...",
    },
    "status.bundle_exported": {
        Language.ENGLISH: "Project bundle exported.",
        Language.SPANISH: "Bundle del proyecto exportado.",
    },
    "status.bundle_imported": {
        Language.ENGLISH: "Project bundle imported.",
        Language.SPANISH: "Bundle del proyecto importado.",
    },
    "status.no_project": {
        Language.ENGLISH: "No project open.",
        Language.SPANISH: "No hay proyecto abierto.",
    },
    "tab.bands": {Language.ENGLISH: "Bands", Language.SPANISH: "Bandas"},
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
    "parallel.workers_serial_hint": {
        Language.ENGLISH: (
            "The active solver runs one simulation at a time; parallel workers "
            "are unavailable for this engine."
        ),
        Language.SPANISH: (
            "El solver activo ejecuta una simulación por vez; los workers "
            "paralelos no están disponibles para este motor."
        ),
    },
    "parallel.workers_limit": {
        Language.ENGLISH: "This run can use up to {count} parallel runs.",
        Language.SPANISH: "Esta ejecución puede usar hasta {count} ejecuciones en paralelo.",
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
    "status.analyzing_bands": {
        Language.ENGLISH: "Analyzing bands...",
        Language.SPANISH: "Analizando bandas...",
    },
    "status.bands_done": {
        Language.ENGLISH: "Band analysis complete.",
        Language.SPANISH: "Análisis por bandas completado.",
    },
    "status.bands_progress": {
        Language.ENGLISH: "Band {index}/{total}: {band}",
        Language.SPANISH: "Banda {index}/{total}: {band}",
    },
    "tab.design": {Language.ENGLISH: "Design", Language.SPANISH: "Diseño"},
    "tab.simulation": {Language.ENGLISH: "Simulation", Language.SPANISH: "Simulación"},
    "tab.impedance": {Language.ENGLISH: "Impedance / SWR", Language.SPANISH: "Impedancia / ROE"},
    "tab.smith": {Language.ENGLISH: "Smith", Language.SPANISH: "Smith"},
    "tab.sources": {Language.ENGLISH: "Sources", Language.SPANISH: "Fuentes"},
    "tab.pattern": {Language.ENGLISH: "Pattern", Language.SPANISH: "Patrón"},
    "tab.currents": {Language.ENGLISH: "Currents", Language.SPANISH: "Corrientes"},
    "tab.measurements": {
        Language.ENGLISH: "Measurements",
        Language.SPANISH: "Mediciones",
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
    "tab.diagnostics": {Language.ENGLISH: "Diagnostics", Language.SPANISH: "Diagnósticos"},
    "tab.raw": {Language.ENGLISH: "Raw data", Language.SPANISH: "Datos crudos"},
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
    "table.frequency": {Language.ENGLISH: "Frequency (MHz)", Language.SPANISH: "Frecuencia (MHz)"},
    "table.resistance": {Language.ENGLISH: "R (Ω)", Language.SPANISH: "R (Ω)"},
    "table.reactance": {Language.ENGLISH: "X (Ω)", Language.SPANISH: "X (Ω)"},
    "table.impedance": {Language.ENGLISH: "|Z| (Ω)", Language.SPANISH: "|Z| (Ω)"},
    "table.swr": {Language.ENGLISH: "SWR", Language.SPANISH: "ROE"},
    "table.source": {Language.ENGLISH: "Source", Language.SPANISH: "Fuente"},
    "table.wire": {Language.ENGLISH: "Wire", Language.SPANISH: "Hilo"},
    "table.amplitude": {Language.ENGLISH: "Amplitude", Language.SPANISH: "Amplitud"},
    "table.phase": {Language.ENGLISH: "Phase", Language.SPANISH: "Fase"},
    "table.power": {Language.ENGLISH: "Power (W)", Language.SPANISH: "Potencia (W)"},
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
    "table.swr_target": {
        Language.ENGLISH: "SWR (target)",
        Language.SPANISH: "ROE (objetivo)",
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
    "action.compare": {
        Language.ENGLISH: "Compare Designs...",
        Language.SPANISH: "Comparar diseños...",
    },
    "action.new_variant": {
        Language.ENGLISH: "New Design in Project...",
        Language.SPANISH: "Nuevo diseño en el proyecto...",
    },
    "action.rename_variant": {
        Language.ENGLISH: "Rename Design...",
        Language.SPANISH: "Renombrar diseño...",
    },
    "action.delete_variant": {
        Language.ENGLISH: "Delete Design",
        Language.SPANISH: "Eliminar diseño",
    },
    "action.export_csv": {Language.ENGLISH: "Export CSV...", Language.SPANISH: "Exportar CSV..."},
    "action.export_touchstone": {
        Language.ENGLISH: "Export Touchstone (.s1p)...",
        Language.SPANISH: "Exportar Touchstone (.s1p)...",
    },
    "action.export_nec": {
        Language.ENGLISH: "Export NEC Deck (.nec)...",
        Language.SPANISH: "Exportar deck NEC (.nec)...",
    },
    "action.copy_nec": {
        Language.ENGLISH: "Copy NEC Deck",
        Language.SPANISH: "Copiar deck NEC",
    },
    "action.export_sources_csv": {
        Language.ENGLISH: "Export source results CSV...",
        Language.SPANISH: "Exportar resultados de fuentes CSV...",
    },
    "action.export_wire_schedule_csv": {
        Language.ENGLISH: "Export wire schedule CSV...",
        Language.SPANISH: "Exportar lista de hilos CSV...",
    },
    "action.export_bom_csv": {
        Language.ENGLISH: "Export bill of materials CSV...",
        Language.SPANISH: "Exportar lista de materiales CSV...",
    },
    "action.export_pattern_csv": {
        Language.ENGLISH: "Export Pattern CSV...",
        Language.SPANISH: "Exportar CSV de patrón...",
    },
    "action.export_pattern_png": {
        Language.ENGLISH: "Export Pattern PNG...",
        Language.SPANISH: "Exportar PNG de patrón...",
    },
    "action.export_geometry_png": {
        Language.ENGLISH: "Export Geometry PNG...",
        Language.SPANISH: "Exportar PNG de geometría...",
    },
    "action.export_geometry_svg": {
        Language.ENGLISH: "Export Geometry SVG...",
        Language.SPANISH: "Exportar SVG de geometría...",
    },
    "action.export_geometry_pdf": {
        Language.ENGLISH: "Export Geometry PDF...",
        Language.SPANISH: "Exportar PDF de geometría...",
    },
    "action.export_geometry_dxf": {
        Language.ENGLISH: "Export Geometry DXF...",
        Language.SPANISH: "Exportar DXF de geometría...",
    },
    "action.export_html": {
        Language.ENGLISH: "Export HTML Report...",
        Language.SPANISH: "Exportar informe HTML...",
    },
    "action.export_pdf": {
        Language.ENGLISH: "Export PDF Report...",
        Language.SPANISH: "Exportar informe PDF...",
    },
    "action.compact_history": {
        Language.ENGLISH: "Compact Simulation History...",
        Language.SPANISH: "Compactar historial de simulaciones...",
    },
    "variant.label": {Language.ENGLISH: "Design", Language.SPANISH: "Diseño"},
    "variant.name": {Language.ENGLISH: "Design name", Language.SPANISH: "Nombre del diseño"},
    "variant.new_title": {
        Language.ENGLISH: "New Design in Project",
        Language.SPANISH: "Nuevo diseño en el proyecto",
    },
    "variant.rename_title": {
        Language.ENGLISH: "Rename Design",
        Language.SPANISH: "Renombrar diseño",
    },
    "variant.delete_title": {
        Language.ENGLISH: "Delete Design",
        Language.SPANISH: "Eliminar diseño",
    },
    "variant.delete_confirm": {
        Language.ENGLISH: "Delete design “{name}”?",
        Language.SPANISH: "¿Eliminar el diseño “{name}”?",
    },
    "variant.last_cannot_delete": {
        Language.ENGLISH: "A project must keep at least one design.",
        Language.SPANISH: "Un proyecto debe conservar al menos un diseño.",
    },
    "dialog.pattern_csv_title": {
        Language.ENGLISH: "Save pattern CSV",
        Language.SPANISH: "Guardar CSV de patrón",
    },
    "dialog.mmana_title": {
        Language.ENGLISH: "Import MMANA file",
        Language.SPANISH: "Importar archivo MMANA",
    },
    "dialog.mmana_filter": {
        Language.ENGLISH: "MMANA files (*.maa *.MAA);;All files (*)",
        Language.SPANISH: "Archivos MMANA (*.maa *.MAA);;Todos los archivos (*)",
    },
    "dialog.mmana_warnings": {
        Language.ENGLISH: "Imported with {count} warning(s):\n{details}",
        Language.SPANISH: "Importado con {count} advertencia(s):\n{details}",
    },
    "error.import_mmana": {
        Language.ENGLISH: "Could not import MMANA file: {message}",
        Language.SPANISH: "No se pudo importar el archivo MMANA: {message}",
    },
    "error.import_nec": {
        Language.ENGLISH: "Could not import NEC deck: {message}",
        Language.SPANISH: "No se pudo importar el archivo NEC: {message}",
    },
    "dialog.nec_title": {
        Language.ENGLISH: "Import NEC deck",
        Language.SPANISH: "Importar archivo NEC",
    },
    "dialog.nec_filter": {
        Language.ENGLISH: "NEC decks (*.nec *.NEC *.txt);;All files (*)",
        Language.SPANISH: "Archivos NEC (*.nec *.NEC *.txt);;Todos los archivos (*)",
    },
    "dialog.nec_warnings": {
        Language.ENGLISH: "Imported with {count} warning(s):\n{details}",
        Language.SPANISH: "Importado con {count} advertencia(s):\n{details}",
    },
    "dialog.undo_dirty_title": {
        Language.ENGLISH: "Unapplied design changes",
        Language.SPANISH: "Cambios de diseño sin aplicar",
    },
    "dialog.undo_dirty_message": {
        Language.ENGLISH: "There are unapplied design changes. Discard them and undo?",
        Language.SPANISH: "Hay cambios de diseño sin aplicar. ¿Descartarlos y deshacer?",
    },
    "dialog.redo_dirty_message": {
        Language.ENGLISH: "There are unapplied design changes. Discard them and redo?",
        Language.SPANISH: "Hay cambios de diseño sin aplicar. ¿Descartarlos y rehacer?",
    },
    "dialog.yagi_mismatch_title": {
        Language.ENGLISH: "Yagi dimensions and frequency",
        Language.SPANISH: "Dimensiones y frecuencia de la Yagi",
    },
    "dialog.yagi_mismatch_message": {
        Language.ENGLISH: "Element lengths do not look consistent with the design frequency. Simulate anyway?",
        Language.SPANISH: "Las longitudes de los elementos no parecen coincidir con la frecuencia de diseño. ¿Simular igualmente?",
    },
    "dialog.geometry_png_title": {
        Language.ENGLISH: "Save geometry image",
        Language.SPANISH: "Guardar imagen de geometría",
    },
    "dialog.geometry_svg_title": {
        Language.ENGLISH: "Save geometry SVG",
        Language.SPANISH: "Guardar SVG de geometría",
    },
    "dialog.geometry_pdf_title": {
        Language.ENGLISH: "Save geometry PDF",
        Language.SPANISH: "Guardar PDF de geometría",
    },
    "dialog.geometry_dxf_title": {
        Language.ENGLISH: "Save geometry DXF",
        Language.SPANISH: "Guardar DXF de geometría",
    },
    "dialog.pattern_png_title": {
        Language.ENGLISH: "Save pattern image",
        Language.SPANISH: "Guardar imagen de patrón",
    },
    "dialog.band_pattern_png_title": {
        Language.ENGLISH: "Select a folder for the band pattern images",
        Language.SPANISH: "Seleccioná una carpeta para las imágenes de patrón por banda",
    },
    "dialog.csv_title": {
        Language.ENGLISH: "Export simulation CSV",
        Language.SPANISH: "Exportar CSV de simulación",
    },
    "dialog.touchstone_title": {
        Language.ENGLISH: "Export Touchstone S1P",
        Language.SPANISH: "Exportar S1P de Touchstone",
    },
    "dialog.touchstone_filter": {
        Language.ENGLISH: "Touchstone files (*.s1p);;All files (*)",
        Language.SPANISH: "Archivos Touchstone (*.s1p);;Todos los archivos (*)",
    },
    "dialog.export_nec_title": {
        Language.ENGLISH: "Export NEC-2 deck",
        Language.SPANISH: "Exportar deck NEC-2",
    },
    "dialog.export_nec_filter": {
        Language.ENGLISH: "NEC-2 files (*.nec);;All files (*)",
        Language.SPANISH: "Archivos NEC-2 (*.nec);;Todos los archivos (*)",
    },
    "dialog.sources_csv_title": {
        Language.ENGLISH: "Export source results CSV",
        Language.SPANISH: "Exportar CSV de resultados de fuentes",
    },
    "dialog.wire_schedule_csv_title": {
        Language.ENGLISH: "Export wire schedule CSV",
        Language.SPANISH: "Exportar CSV de lista de hilos",
    },
    "dialog.bom_csv_title": {
        Language.ENGLISH: "Export bill of materials CSV",
        Language.SPANISH: "Exportar CSV de lista de materiales",
    },
    "dialog.html_title": {
        Language.ENGLISH: "Export HTML report",
        Language.SPANISH: "Exportar informe HTML",
    },
    "dialog.png_filter": {
        Language.ENGLISH: "PNG images (*.png)",
        Language.SPANISH: "Imágenes PNG (*.png)",
    },
    "dialog.svg_filter": {
        Language.ENGLISH: "SVG images (*.svg)",
        Language.SPANISH: "Imágenes SVG (*.svg)",
    },
    "dialog.dxf_filter": {
        Language.ENGLISH: "DXF drawings (*.dxf)",
        Language.SPANISH: "Dibujos DXF (*.dxf)",
    },
    "dialog.csv_filter": {
        Language.ENGLISH: "CSV files (*.csv);;All files (*)",
        Language.SPANISH: "Archivos CSV (*.csv);;Todos los archivos (*)",
    },
    "dialog.html_filter": {
        Language.ENGLISH: "HTML files (*.html);;All files (*)",
        Language.SPANISH: "Archivos HTML (*.html);;Todos los archivos (*)",
    },
    "status.exported": {
        Language.ENGLISH: "Export complete.",
        Language.SPANISH: "Exportación completada.",
    },
    "status.copied": {
        Language.ENGLISH: "Copied to clipboard.",
        Language.SPANISH: "Copiado al portapapeles.",
    },
    "status.compacted": {
        Language.ENGLISH: "Simulation history compacted.",
        Language.SPANISH: "Historial de simulaciones compactado.",
    },
    "variant.copy_name": {Language.ENGLISH: "{name} copy", Language.SPANISH: "{name} copia"},
    "error.no_result": {
        Language.ENGLISH: "Simulate the current design before exporting.",
        Language.SPANISH: "Simulá el diseño actual antes de exportar.",
    },
    "error.invalid_sweep": {
        Language.ENGLISH: "Sweep start must be lower than sweep stop.",
        Language.SPANISH: "El inicio del barrido debe ser menor que el fin.",
    },
    "error.estimate_changes_template": {
        Language.ENGLISH: (
            "The estimate attempted to change the current template. "
            "Use Change Template explicitly if you want a different family."
        ),
        Language.SPANISH: (
            "La estimación intentó cambiar la plantilla actual. Usá Cambiar "
            "plantilla de forma explícita si querés otra familia."
        ),
    },
    "error.export": {
        Language.ENGLISH: "Could not export: {message}",
        Language.SPANISH: "No se pudo exportar: {message}",
    },
    "action.undo": {Language.ENGLISH: "Undo", Language.SPANISH: "Deshacer"},
    "action.redo": {Language.ENGLISH: "Redo", Language.SPANISH: "Rehacer"},
    "history.apply_design": {
        Language.ENGLISH: "Apply design",
        Language.SPANISH: "Aplicar diseño",
    },
    "history.change_template": {
        Language.ENGLISH: "Change template",
        Language.SPANISH: "Cambiar plantilla",
    },
    "history.design_from_frequency": {
        Language.ENGLISH: "Estimate dimensions",
        Language.SPANISH: "Estimar dimensiones",
    },
    "history.scale_frequency": {
        Language.ENGLISH: "Scale geometry to frequency",
        Language.SPANISH: "Escalar geometría a la frecuencia",
    },
    "history.new_variant": {
        Language.ENGLISH: "New design in project",
        Language.SPANISH: "Nuevo diseño en el proyecto",
    },
    "history.rename_variant": {
        Language.ENGLISH: "Rename design",
        Language.SPANISH: "Renombrar diseño",
    },
    "history.delete_variant": {
        Language.ENGLISH: "Delete design",
        Language.SPANISH: "Eliminar diseño",
    },
    "history.feed_line": {
        Language.ENGLISH: "Feed line",
        Language.SPANISH: "Línea de alimentación",
    },
    "history.matching_network": {
        Language.ENGLISH: "Matching network",
        Language.SPANISH: "Red de adaptación",
    },
    "history.installation_profile": {
        Language.ENGLISH: "installation profile",
        Language.SPANISH: "perfil de instalación",
    },
    "history.site_ground": {
        Language.ENGLISH: "site ground",
        Language.SPANISH: "suelo del sitio",
    },
    "history.construction_record": {
        Language.ENGLISH: "as-built record",
        Language.SPANISH: "registro as-built",
    },
    "history.bom_costs": {
        Language.ENGLISH: "BOM costs",
        Language.SPANISH: "costos del BOM",
    },
    "history.balun_loss": {
        Language.ENGLISH: "Balun/unun loss",
        Language.SPANISH: "Pérdida de balun/unun",
    },
    "history.current_balun": {
        Language.ENGLISH: "Current balun/choke",
        Language.SPANISH: "Balún/choke de corriente",
    },
    "history.loads": {
        Language.ENGLISH: "Series loads",
        Language.SPANISH: "Cargas serie",
    },
    "history.measurement_import": {
        Language.ENGLISH: "Import measurement",
        Language.SPANISH: "Importar medición",
    },
    "history.measurement_edit": {
        Language.ENGLISH: "Edit measurement",
        Language.SPANISH: "Editar medición",
    },
    "history.measurement_delete": {
        Language.ENGLISH: "Delete measurement",
        Language.SPANISH: "Eliminar medición",
    },
    "history.measurement_sessions": {
        Language.ENGLISH: "Measurement sessions",
        Language.SPANISH: "Sesiones de medición",
    },
    "history.project_journal": {
        Language.ENGLISH: "Project journal",
        Language.SPANISH: "Bitácora del proyecto",
    },
    "history.tuning": {
        Language.ENGLISH: "Apply tuning change",
        Language.SPANISH: "Aplicar cambio de ajuste",
    },
    "history.parameter_sweep": {
        Language.ENGLISH: "Apply sweep point",
        Language.SPANISH: "Aplicar punto del barrido",
    },
    "history.guided_experiment": {
        Language.ENGLISH: "Apply guided experiment",
        Language.SPANISH: "Aplicar experimento guiado",
    },
    "history.simulate": {
        Language.ENGLISH: "Simulate",
        Language.SPANISH: "Simular",
    },
    "history.optimize": {
        Language.ENGLISH: "Optimize dimensions",
        Language.SPANISH: "Optimizar dimensiones",
    },
    "history.convert_custom": {
        Language.ENGLISH: "Convert to custom wires",
        Language.SPANISH: "Convertir a hilos personalizados",
    },
    "history.edit_generator": {
        Language.ENGLISH: "Edit generator",
        Language.SPANISH: "Editar generador",
    },
    "history.edit_custom": {
        Language.ENGLISH: "Edit custom wires",
        Language.SPANISH: "Editar hilos personalizados",
    },
    "history.save": {
        Language.ENGLISH: "Apply design before saving",
        Language.SPANISH: "Aplicar diseño antes de guardar",
    },
    "history.export_bundle": {
        Language.ENGLISH: "Export bundle",
        Language.SPANISH: "Exportar bundle",
    },
    "action.optimize": {
        Language.ENGLISH: "Optimize...",
        Language.SPANISH: "Optimizar...",
    },
    "action.design_from_frequency": {
        Language.ENGLISH: "Estimate Dimensions...",
        Language.SPANISH: "Estimar dimensiones...",
    },
    "action.synthesize": {
        Language.ENGLISH: "Synthesize Dimensions...",
        Language.SPANISH: "Sintetizar dimensiones...",
    },
    "action.optimize_yagi": {
        Language.ENGLISH: "Optimize Yagi Elements...",
        Language.SPANISH: "Optimizar elementos del Yagi...",
    },
    "action.optimize_fan": {
        Language.ENGLISH: "Optimize Fan Elements...",
        Language.SPANISH: "Optimizar elementos del dipolo abanico...",
    },
    "action.optimize_moxon": {
        Language.ENGLISH: "Optimize Moxon Dimensions...",
        Language.SPANISH: "Optimizar dimensiones del Moxon...",
    },
    "action.preflight": {
        Language.ENGLISH: "Construction Pre-flight...",
        Language.SPANISH: "Pre-flight de construcción...",
    },
    "action.construction": {
        Language.ENGLISH: "Construction Sheet...",
        Language.SPANISH: "Hoja de construcción...",
    },
    "action.construction_record": {
        Language.ENGLISH: "As-Built / Checklist...",
        Language.SPANISH: "As-built / lista de control...",
    },
    "action.bom_costs": {
        Language.ENGLISH: "BOM Costs...",
        Language.SPANISH: "Costos del BOM...",
    },
    "bom_costs.title": {
        Language.ENGLISH: "BOM Costs",
        Language.SPANISH: "Costos del BOM",
    },
    "bom_costs.currency": {
        Language.ENGLISH: "Currency",
        Language.SPANISH: "Moneda",
    },
    "bom_costs.item": {
        Language.ENGLISH: "Item",
        Language.SPANISH: "Ítem",
    },
    "bom_costs.quantity": {
        Language.ENGLISH: "Quantity",
        Language.SPANISH: "Cantidad",
    },
    "bom_costs.unit": {
        Language.ENGLISH: "Unit",
        Language.SPANISH: "Unidad",
    },
    "bom_costs.unit_cost": {
        Language.ENGLISH: "Unit cost",
        Language.SPANISH: "Costo unitario",
    },
    "bom_costs.line_total": {
        Language.ENGLISH: "Line total",
        Language.SPANISH: "Total de la línea",
    },
    "bom_costs.total_value": {
        Language.ENGLISH: "Total: {total}",
        Language.SPANISH: "Total: {total}",
    },
    "bom_costs.no_cost": {
        Language.ENGLISH: "—",
        Language.SPANISH: "—",
    },
    "bom_costs.hint": {
        Language.ENGLISH: (
            "Costs are manual and stored with the project. Enter a unit cost per "
            "displayed unit; a dash means no cost. The total sums the entered lines; "
            "no price catalog or currency conversion is used. The conductor rows already "
            "cover the antenna conductor, so the hardware summary line is not costed "
            "separately."
        ),
        Language.SPANISH: (
            "Los costos son manuales y se guardan con el proyecto. Ingresá un costo "
            "unitario por unidad mostrada; un guion significa sin costo. El total suma "
            "las líneas ingresadas; no se usa un catálogo de precios ni conversión de "
            "moneda. Las filas de conductores ya cubren el conductor de antena, por lo "
            "que la línea resumen de herrajes no se costea por separado."
        ),
    },
    "construction_record.title": {
        Language.ENGLISH: "As-built record and checklist",
        Language.SPANISH: "Registro as-built y lista de control",
    },
    "construction_record.notes": {
        Language.ENGLISH: "As-built notes",
        Language.SPANISH: "Notas as-built",
    },
    "construction_record.notes_placeholder": {
        Language.ENGLISH: "Actual build deviations, hardware substitutions, and field notes.",
        Language.SPANISH: "Desvíos reales de construcción, sustituciones de hardware y notas de campo.",
    },
    "construction_record.dimensions": {
        Language.ENGLISH: "Measured dimensions",
        Language.SPANISH: "Dimensiones medidas",
    },
    "construction_record.checklist": {
        Language.ENGLISH: "Construction checklist",
        Language.SPANISH: "Lista de control de construcción",
    },
    "construction_record.add": {
        Language.ENGLISH: "Add dimension",
        Language.SPANISH: "Agregar dimensión",
    },
    "construction_record.remove": {
        Language.ENGLISH: "Remove dimension",
        Language.SPANISH: "Quitar dimensión",
    },
    "construction_record.label": {
        Language.ENGLISH: "Dimension",
        Language.SPANISH: "Dimensión",
    },
    "construction_record.design_value": {
        Language.ENGLISH: "Design ({unit})",
        Language.SPANISH: "Diseño ({unit})",
    },
    "construction_record.actual_value": {
        Language.ENGLISH: "Actual ({unit})",
        Language.SPANISH: "Real ({unit})",
    },
    "construction_record.notes_column": {
        Language.ENGLISH: "Notes",
        Language.SPANISH: "Notas",
    },
    "construction_record.invalid_value": {
        Language.ENGLISH: "Row {row}, column {column}: enter a valid number or leave it empty.",
        Language.SPANISH: "Fila {row}, columna {column}: ingresá un número válido o dejalo vacío.",
    },
    "construction_record.checklist.prepare_drawings": {
        Language.ENGLISH: "Prepare the construction drawing and wire schedule.",
        Language.SPANISH: "Preparar el plano de construcción y la lista de hilos.",
    },
    "construction_record.checklist.check_dimensions": {
        Language.ENGLISH: "Check every dimension against the design before cutting.",
        Language.SPANISH: "Verificar cada dimensión contra el diseño antes de cortar.",
    },
    "construction_record.checklist.inspect_insulators": {
        Language.ENGLISH: "Inspect insulators, supports, and hardware for damage.",
        Language.SPANISH: "Inspeccionar aisladores, soportes y herrajes en busca de daños.",
    },
    "construction_record.checklist.check_feedpoint": {
        Language.ENGLISH: "Check the feedpoint, balun/unun, and strain relief.",
        Language.SPANISH: "Revisar el punto de alimentación, balun/unun y alivio de tensión.",
    },
    "construction_record.checklist.seal_connectors": {
        Language.ENGLISH: "Seal outdoor connectors and route the coax safely.",
        Language.SPANISH: "Sellar conectores exteriores y tender el coax de forma segura.",
    },
    "construction_record.checklist.check_supports": {
        Language.ENGLISH: "Check mast, guy lines, and clearances.",
        Language.SPANISH: "Revisar mástil, vientos y distancias de seguridad.",
    },
    "construction_record.checklist.verify_grounding": {
        Language.ENGLISH: "Verify station and antenna grounding.",
        Language.SPANISH: "Verificar la puesta a tierra de la estación y la antena.",
    },
    "construction_record.checklist.measure_swr": {
        Language.ENGLISH: "Measure SWR and resonance with the installed feed line.",
        Language.SPANISH: "Medir ROE y resonancia con la línea instalada.",
    },
    "construction_record.checklist.record_measurement": {
        Language.ENGLISH: "Record the measurement session in the project.",
        Language.SPANISH: "Registrar la sesión de medición en el proyecto.",
    },
    "construction_record.checklist.update_as_built": {
        Language.ENGLISH: "Update the as-built dimensions and notes.",
        Language.SPANISH: "Actualizar las dimensiones y notas as-built.",
    },
    "preflight.title": {
        Language.ENGLISH: "Construction pre-flight",
        Language.SPANISH: "Pre-flight de construcción",
    },
    "preflight.intro": {
        Language.ENGLISH: (
            "Read-only checks of the current design before cutting wire. "
            "Pre-flight does not replace a simulation or a physical measurement."
        ),
        Language.SPANISH: (
            "Verificaciones de solo lectura del diseño actual antes de cortar "
            "hilo. El pre-flight no reemplaza una simulación ni una medición real."
        ),
    },
    "preflight.summary.error": {
        Language.ENGLISH: "Not ready to build: {errors} error(s) must be fixed.",
        Language.SPANISH: "No listo para construir: hay que corregir {errors} error(es).",
    },
    "preflight.summary.warning": {
        Language.ENGLISH: (
            "Ready to build with {warnings} warning(s). Review them before cutting."
        ),
        Language.SPANISH: (
            "Listo para construir con {warnings} advertencia(s). Revisalas antes de cortar."
        ),
    },
    "preflight.summary.ready": {
        Language.ENGLISH: "Ready to build: no pre-flight issues found.",
        Language.SPANISH: "Listo para construir: no se encontraron problemas de pre-flight.",
    },
    "preflight.summary.ready_info": {
        Language.ENGLISH: "Ready to build: {info} informational note(s).",
        Language.SPANISH: "Listo para construir: {info} nota(s) informativa(s).",
    },
    "preflight.counts": {
        Language.ENGLISH: "Errors: {errors} · Warnings: {warnings} · Info: {info}",
        Language.SPANISH: "Errores: {errors} · Advertencias: {warnings} · Información: {info}",
    },
    "preflight.group.errors": {
        Language.ENGLISH: "Errors",
        Language.SPANISH: "Errores",
    },
    "preflight.group.warnings": {
        Language.ENGLISH: "Warnings",
        Language.SPANISH: "Advertencias",
    },
    "preflight.group.info": {
        Language.ENGLISH: "Information",
        Language.SPANISH: "Información",
    },
    "preflight.column.finding": {
        Language.ENGLISH: "Finding",
        Language.SPANISH: "Hallazgo",
    },
    "preflight.column.category": {
        Language.ENGLISH: "Category",
        Language.SPANISH: "Categoría",
    },
    "preflight.column.where": {
        Language.ENGLISH: "Where",
        Language.SPANISH: "Dónde",
    },
    "preflight.column.action": {
        Language.ENGLISH: "Suggested action",
        Language.SPANISH: "Acción sugerida",
    },
    "preflight.no_findings": {
        Language.ENGLISH: "No pre-flight issues found.",
        Language.SPANISH: "No se encontraron problemas de pre-flight.",
    },
    "preflight.go_to": {
        Language.ENGLISH: "Go to problem",
        Language.SPANISH: "Ir al problema",
    },
    "preflight.category.geometry": {
        Language.ENGLISH: "Geometry",
        Language.SPANISH: "Geometría",
    },
    "preflight.category.feed": {
        Language.ENGLISH: "Feedpoint and connections",
        Language.SPANISH: "Alimentación y conexiones",
    },
    "preflight.category.segmentation": {
        Language.ENGLISH: "Segmentation",
        Language.SPANISH: "Segmentación",
    },
    "preflight.category.supports": {
        Language.ENGLISH: "Site and supports",
        Language.SPANISH: "Sitio y soportes",
    },
    "preflight.category.construction": {
        Language.ENGLISH: "Construction data",
        Language.SPANISH: "Datos de construcción",
    },
    "preflight.category.simulation": {
        Language.ENGLISH: "Simulation",
        Language.SPANISH: "Simulación",
    },
    "preflight.category.solver": {
        Language.ENGLISH: "Solver assumptions",
        Language.SPANISH: "Supuestos del solver",
    },
    "preflight.action.edit_geometry": {
        Language.ENGLISH: "Review the geometry",
        Language.SPANISH: "Revisar la geometría",
    },
    "preflight.action.edit_feed": {
        Language.ENGLISH: "Review the feedpoint",
        Language.SPANISH: "Revisar la alimentación",
    },
    "preflight.action.edit_loads": {
        Language.ENGLISH: "Open the loads editor",
        Language.SPANISH: "Abrir el editor de cargas",
    },
    "preflight.action.edit_lines": {
        Language.ENGLISH: "Open the transmission lines editor",
        Language.SPANISH: "Abrir el editor de líneas de transmisión",
    },
    "preflight.action.edit_segmentation": {
        Language.ENGLISH: "Review segmentation",
        Language.SPANISH: "Revisar la segmentación",
    },
    "preflight.action.edit_supports": {
        Language.ENGLISH: "Open the installation profile",
        Language.SPANISH: "Abrir el perfil de instalación",
    },
    "preflight.action.edit_construction": {
        Language.ENGLISH: "Open the as-built record",
        Language.SPANISH: "Abrir el registro as-built",
    },
    "preflight.action.run_simulation": {
        Language.ENGLISH: "Review or run the simulation",
        Language.SPANISH: "Revisar o ejecutar la simulación",
    },
    "construction.project": {
        Language.ENGLISH: "Project",
        Language.SPANISH: "Proyecto",
    },
    "construction.design": {
        Language.ENGLISH: "Design",
        Language.SPANISH: "Diseño",
    },
    "construction.antenna": {
        Language.ENGLISH: "Antenna",
        Language.SPANISH: "Antena",
    },
    "construction.frequency": {
        Language.ENGLISH: "Frequency",
        Language.SPANISH: "Frecuencia",
    },
    "construction.units": {
        Language.ENGLISH: "Units",
        Language.SPANISH: "Unidades",
    },
    "construction.updated": {
        Language.ENGLISH: "Updated",
        Language.SPANISH: "Actualizado",
    },
    "construction.as_built": {
        Language.ENGLISH: "As-built record",
        Language.SPANISH: "Registro as-built",
    },
    "construction.hardware_bom": {
        Language.ENGLISH: "Hardware BOM",
        Language.SPANISH: "Lista de materiales de herrajes",
    },
    "construction.coils_traps": {
        Language.ENGLISH: "Coils and traps",
        Language.SPANISH: "Bobinas y trampas",
    },
    "construction.checklist": {
        Language.ENGLISH: "Construction checklist",
        Language.SPANISH: "Lista de control de construcción",
    },
    "construction.bom": {
        Language.ENGLISH: "Bill of materials",
        Language.SPANISH: "Lista de materiales",
    },
    "construction.evidence": {
        Language.ENGLISH: "Evidence and limitations",
        Language.SPANISH: "Evidencia y limitaciones",
    },
    "construction.title": {
        Language.ENGLISH: "Construction Sheet",
        Language.SPANISH: "Hoja de construcción",
    },
    "construction.save": {
        Language.ENGLISH: "Save HTML...",
        Language.SPANISH: "Guardar HTML...",
    },
    "construction.save_pdf": {
        Language.ENGLISH: "Save PDF...",
        Language.SPANISH: "Guardar PDF...",
    },
    "construction.save_package": {
        Language.ENGLISH: "Save Package...",
        Language.SPANISH: "Guardar paquete...",
    },
    "construction.pdf_subtitle": {
        Language.ENGLISH: "AntennaDesk construction sheet · SI units",
        Language.SPANISH: "Hoja de construcción de AntennaDesk · unidades SI",
    },
    "construction.view": {
        Language.ENGLISH: "Construction view",
        Language.SPANISH: "Vista de construcción",
    },
    "construction.isometric_view": {
        Language.ENGLISH: "Isometric view",
        Language.SPANISH: "Vista isométrica",
    },
    "construction.additional_views": {
        Language.ENGLISH: "Additional views",
        Language.SPANISH: "Vistas adicionales",
    },
    "construction.installation_view": {
        Language.ENGLISH: "Installation view (front)",
        Language.SPANISH: "Vista de instalación (frontal)",
    },
    "construction.top_layout": {
        Language.ENGLISH: "Top layout",
        Language.SPANISH: "Disposición en planta",
    },
    "construction.wire_schedule": {
        Language.ENGLISH: "Wire schedule",
        Language.SPANISH: "Lista de hilos",
    },
    "construction.dimensions": {
        Language.ENGLISH: "Dimensions",
        Language.SPANISH: "Dimensiones",
    },
    "construction.feed_connection": {
        Language.ENGLISH: "Feed connection",
        Language.SPANISH: "Conexión de alimentación",
    },
    "construction.connection": {
        Language.ENGLISH: "Connection",
        Language.SPANISH: "Conexión",
    },
    "construction.modeled": {
        Language.ENGLISH: "Modeled",
        Language.SPANISH: "Modelado",
    },
    "construction.recorded": {
        Language.ENGLISH: "Recorded",
        Language.SPANISH: "Registrado",
    },
    "construction.recommended": {
        Language.ENGLISH: "Recommended",
        Language.SPANISH: "Recomendado",
    },
    "construction.not_modeled": {
        Language.ENGLISH: "Not modeled",
        Language.SPANISH: "No modelado",
    },
    "construction.matching_hardware": {
        Language.ENGLISH: "Matching hardware",
        Language.SPANISH: "Herraje de adaptación",
    },
    "construction.assembly_steps": {
        Language.ENGLISH: "Assembly steps",
        Language.SPANISH: "Pasos de armado",
    },
    "construction.limitations": {
        Language.ENGLISH: "Limitations",
        Language.SPANISH: "Limitaciones",
    },
    "construction.feed_height": {
        Language.ENGLISH: "Feed height above ground",
        Language.SPANISH: "Altura de alimentación sobre el suelo",
    },
    "construction.simulation": {
        Language.ENGLISH: "Simulation",
        Language.SPANISH: "Simulación",
    },
    "construction.no_result": {
        Language.ENGLISH: "No result yet.",
        Language.SPANISH: "Todavía no hay resultado.",
    },
    "construction.conductor_row.one": {
        Language.ENGLISH: "{count} wire · {length}",
        Language.SPANISH: "{count} hilo · {length}",
    },
    "construction.conductor_row.other": {
        Language.ENGLISH: "{count} wires · {length}",
        Language.SPANISH: "{count} hilos · {length}",
    },
    "construction.solver": {Language.ENGLISH: "Solver", Language.SPANISH: "Solver"},
    "construction.fingerprint": {
        Language.ENGLISH: "Fingerprint",
        Language.SPANISH: "Huella",
    },
    "construction.simulated_frequency": {
        Language.ENGLISH: "Simulated frequency",
        Language.SPANISH: "Frecuencia simulada",
    },
    "construction.impedance": {
        Language.ENGLISH: "Impedance",
        Language.SPANISH: "Impedancia",
    },
    "construction.max_gain": {
        Language.ENGLISH: "Max power gain",
        Language.SPANISH: "Ganancia máxima de potencia",
    },
    "construction.efficiency": {
        Language.ENGLISH: "Efficiency",
        Language.SPANISH: "Eficiencia",
    },
    "construction.resonance": {
        Language.ENGLISH: "Resonance",
        Language.SPANISH: "Resonancia",
    },
    "construction.no_resonance": {
        Language.ENGLISH: "No resonance in the sweep.",
        Language.SPANISH: "No hay resonancia en el barrido.",
    },
    "construction.notes": {
        Language.ENGLISH: "Construction notes",
        Language.SPANISH: "Notas de construcción",
    },
    "construction.pdf_notes": {
        Language.ENGLISH: "Trim and re-measure after installation. Real ground, supports, feed line, and nearby objects can shift the result. A low SWR does not prove high efficiency or a useful radiation pattern.",
        Language.SPANISH: "Recortá y volvé a medir después de la instalación. El suelo real, los soportes, la línea de alimentación y los objetos cercanos pueden modificar el resultado. Una ROE baja no garantiza alta eficiencia ni un patrón útil.",
    },
    "construction.pdf_footer": {
        Language.ENGLISH: "AntennaDesk · GPL-3.0-or-later",
        Language.SPANISH: "AntennaDesk · GPL-3.0-or-later",
    },
    "report.pdf_subtitle": {
        Language.ENGLISH: "AntennaDesk simulation report · finished {finished}",
        Language.SPANISH: "Informe de simulación de AntennaDesk · finalizado {finished}",
    },
    "report.not_recorded": {
        Language.ENGLISH: "not recorded",
        Language.SPANISH: "sin registrar",
    },
    "report.reproducibility": {
        Language.ENGLISH: "Reproducibility",
        Language.SPANISH: "Reproducibilidad",
    },
    "report.gain": {
        Language.ENGLISH: "Gain and efficiency",
        Language.SPANISH: "Ganancia y eficiencia",
    },
    "report.configuration": {
        Language.ENGLISH: "Simulation configuration",
        Language.SPANISH: "Configuración de la simulación",
    },
    "report.frequency_plan": {
        Language.ENGLISH: "Frequency plan",
        Language.SPANISH: "Plan de frecuencia",
    },
    "report.reference_impedance": {
        Language.ENGLISH: "Reference impedance",
        Language.SPANISH: "Impedancia de referencia",
    },
    "report.conductor_losses": {
        Language.ENGLISH: "Conductor losses",
        Language.SPANISH: "Pérdidas en conductores",
    },
    "report.far_field": {
        Language.ENGLISH: "Far field",
        Language.SPANISH: "Campo lejano",
    },
    "report.enabled": {Language.ENGLISH: "enabled", Language.SPANISH: "habilitado"},
    "report.disabled": {Language.ENGLISH: "disabled", Language.SPANISH: "deshabilitado"},
    "report.resonance": {
        Language.ENGLISH: "Resonance",
        Language.SPANISH: "Resonancia",
    },
    "report.charts": {Language.ENGLISH: "Charts", Language.SPANISH: "Gráficos"},
    "dialog.pdf_title": {
        Language.ENGLISH: "Save PDF",
        Language.SPANISH: "Guardar PDF",
    },
    "dialog.zip_title": {
        Language.ENGLISH: "Export construction package",
        Language.SPANISH: "Exportar paquete de construcción",
    },
    "dialog.zip_filter": {
        Language.ENGLISH: "ZIP package (*.zip)",
        Language.SPANISH: "Paquete ZIP (*.zip)",
    },
    "dialog.pdf_filter": {
        Language.ENGLISH: "PDF files (*.pdf)",
        Language.SPANISH: "Archivos PDF (*.pdf)",
    },
    "dialog.large_project": {
        Language.ENGLISH: "Project is {size:.1f} MB compressed ({expanded:.1f} MB expanded). Save anyway? Use Compact Simulation History to reduce it.",
        Language.SPANISH: "El proyecto pesa {size:.1f} MB comprimido ({expanded:.1f} MB expandido). ¿Guardar igualmente? Usá Compactar historial para reducirlo.",
    },
    "dialog.project_too_large_choose": {
        Language.ENGLISH: "The project is too large to save and reopen ({size:.1f} MB against a {limit:.0f} MB limit). Compact the history, or save only metadata and designs (without runs or optimization summaries).",
        Language.SPANISH: "El proyecto es demasiado grande para guardarlo y reabrirlo ({size:.1f} MB frente a un límite de {limit:.0f} MB). Compactá el historial o guardá solo metadatos y diseños (sin corridas ni resúmenes de optimización).",
    },
    "dialog.compact_and_save": {
        Language.ENGLISH: "Compact history and save",
        Language.SPANISH: "Compactar historial y guardar",
    },
    "dialog.save_design_only": {
        Language.ENGLISH: "Save design only",
        Language.SPANISH: "Guardar solo el diseño",
    },
    "dialog.save_design_only_warning": {
        Language.ENGLISH: "Save only the project metadata and designs? Simulation runs and optimization summaries will not be saved.",
        Language.SPANISH: "¿Guardar solo los metadatos y diseños del proyecto? No se guardarán las corridas de simulación ni los resúmenes de optimización.",
    },
    "dialog.compact_history": {
        Language.ENGLISH: "Remove older simulation runs? {count} runs will be reduced to the latest run per design ({keep} kept).",
        Language.SPANISH: "¿Eliminar corridas antiguas? {count} corridas se reducirán a la última por diseño ({keep} conservadas).",
    },
    "dialog.construction_title": {
        Language.ENGLISH: "Save construction sheet",
        Language.SPANISH: "Guardar hoja de construcción",
    },
    "custom.pattern_resolution": {
        Language.ENGLISH: "Pattern resolution",
        Language.SPANISH: "Resolución del patrón",
    },
    "custom.pattern_auto": {
        Language.ENGLISH: "Auto (max)",
        Language.SPANISH: "Automática (máx.)",
    },
    "custom.pattern_frequencies": {
        Language.ENGLISH: "Pattern frequencies",
        Language.SPANISH: "Frecuencias de patrón",
    },
    "custom.pattern_frequencies_auto": {
        Language.ENGLISH: "Auto (bands)",
        Language.SPANISH: "Automática (bandas)",
    },
    "custom.pattern_frequencies_option": {
        Language.ENGLISH: "{count} frequencies",
        Language.SPANISH: "{count} frecuencias",
    },
    "custom.pattern_requested": {
        Language.ENGLISH: (
            "Requested resolution: {value} · {count} pattern frequencies ({sweep} sweep points)"
        ),
        Language.SPANISH: (
            "Resolución solicitada: {value} · {count} frecuencias de patrón "
            "({sweep} puntos de barrido)"
        ),
    },
    "custom.pattern_effective": {
        Language.ENGLISH: (
            "Using {value} at {patterns} pattern frequencies · estimated project size {size:.1f} MB"
        ),
        Language.SPANISH: (
            "Usando {value} en {patterns} frecuencias de patrón · tamaño estimado del "
            "proyecto {size:.1f} MB"
        ),
    },
    "custom.pattern_reduced": {
        Language.ENGLISH: (
            "Using {value} (requested {requested}) at {patterns} pattern frequencies · "
            "estimated project size {size:.1f} MB"
        ),
        Language.SPANISH: (
            "Usando {value} (solicitada {requested}) en {patterns} frecuencias de patrón · "
            "tamaño estimado del proyecto {size:.1f} MB"
        ),
    },
    "custom.pattern_disabled": {
        Language.ENGLISH: (
            "Pattern disabled: the sweep is too large for the project size "
            "limit. Reduce frequencies or run a shorter pattern sweep."
        ),
        Language.SPANISH: (
            "Patrón desactivado: el barrido es demasiado grande para el límite "
            "de tamaño del proyecto. Reducí las frecuencias o hacé un barrido "
            "de patrón más corto."
        ),
    },
    "custom.title": {
        Language.ENGLISH: "Custom wire antenna",
        Language.SPANISH: "Antena de hilos personalizada",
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
    "action.edit_port_matching": {
        Language.ENGLISH: "Edit {port} matching...",
        Language.SPANISH: "Editar adaptación {port}...",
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
    "feed_matching.design_network_value": {
        Language.ENGLISH: "{network} ({status})",
        Language.SPANISH: "{network} ({status})",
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
    "radial_preset.custom": {
        Language.ENGLISH: "Custom / measured",
        Language.SPANISH: "Personalizado / medido",
    },
    "radial_preset.none": {
        Language.ENGLISH: "No radials",
        Language.SPANISH: "Sin radiales",
    },
    "radial_preset.ground": {
        Language.ENGLISH: "Ground radials (16 x 0.25λ)",
        Language.SPANISH: "Radiales de suelo (16 x 0,25λ)",
    },
    "radial_preset.elevated": {
        Language.ENGLISH: "Elevated radials (4 x 0.25λ)",
        Language.SPANISH: "Radiales elevados (4 x 0,25λ)",
    },
    "radial_preset.screen": {
        Language.ENGLISH: "Ground screen (32 x 0.10λ)",
        Language.SPANISH: "Pantalla de suelo (32 x 0,10λ)",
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
    "yagi.match_length": {
        Language.ENGLISH: "Hairpin length",
        Language.SPANISH: "Longitud de horquilla",
    },
    "yagi.match_spacing": {
        Language.ENGLISH: "Hairpin spacing",
        Language.SPANISH: "Separación de horquilla",
    },
    "yagi.match_geometry": {
        Language.ENGLISH: "beta/hairpin · length {length} {unit} · spacing {spacing} {unit}",
        Language.SPANISH: "beta/horquilla · longitud {length} {unit} · separación {spacing} {unit}",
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
            "A beta/hairpin is a shorted stub across the driven-element gap. It "
            "changes the feed impedance without adding a lumped matching network."
        ),
        Language.SPANISH: (
            "Una beta/horquilla es un stub cortocircuitado sobre el gap del "
            "elemento alimentado. Cambia la impedancia de alimentación sin agregar "
            "una red de adaptación concentrada."
        ),
    },
    "yagi.gamma_note": {
        Language.ENGLISH: (
            "Gamma match: not modeled because NEC-2 close-spaced gamma assemblies "
            "are unreliable. Use the Matching Network dialog for an equivalent."
        ),
        Language.SPANISH: (
            "Gamma match: no modelado porque los ensambles gamma de NEC-2 con "
            "conductores muy cercanos no son confiables. Usá el diálogo de red de "
            "adaptación para un equivalente."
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
    "yagi.evidence": {
        Language.ENGLISH: (
            "NBS TN-688 preset: 5 elements, 0.8 wavelength, 9.2 dBd reference "
            "gain. The published reference is at 50.1 MHz; the 145.000 MHz editor "
            "default is scaled from it and is a heuristic starting point. Modified "
            "geometries are experimental and have no external reference. The folded "
            "driven element changes feed impedance and has no independent impedance "
            "reference."
        ),
        Language.SPANISH: (
            "Preset NBS TN-688: 5 elementos, 0.8 longitud de onda, ganancia de "
            "referencia 9.2 dBd. La referencia publicada es a 50,1 MHz; el valor "
            "inicial del editor a 145,000 MHz está escalado desde ella y es un punto "
            "de partida heurístico. Las geometrías modificadas son experimentales y "
            "no tienen referencia externa. El elemento alimentado plegado cambia la "
            "impedancia de alimentación y no tiene referencia independiente de "
            "impedancia."
        ),
    },
    "custom.metric_hint": {
        Language.ENGLISH: "Coordinates use the application length unit; wire radius is in mm.",
        Language.SPANISH: "Las coordenadas usan la unidad de longitud de la aplicación; el radio está en mm.",
    },
    "custom.id": {Language.ENGLISH: "ID", Language.SPANISH: "ID"},
    "custom.start_x": {Language.ENGLISH: "Start X", Language.SPANISH: "Inicio X"},
    "custom.start_y": {Language.ENGLISH: "Start Y", Language.SPANISH: "Inicio Y"},
    "custom.start_z": {Language.ENGLISH: "Start Z", Language.SPANISH: "Inicio Z"},
    "custom.end_x": {Language.ENGLISH: "End X", Language.SPANISH: "Fin X"},
    "custom.end_y": {Language.ENGLISH: "End Y", Language.SPANISH: "Fin Y"},
    "custom.end_z": {Language.ENGLISH: "End Z", Language.SPANISH: "Fin Z"},
    "custom.radius": {
        Language.ENGLISH: "Radius ({unit})",
        Language.SPANISH: "Radio ({unit})",
    },
    "custom.add_wire": {
        Language.ENGLISH: "Add wire",
        Language.SPANISH: "Agregar hilo",
    },
    "custom.remove_wire": {
        Language.ENGLISH: "Remove wires",
        Language.SPANISH: "Quitar hilos",
    },
    "custom.radials_title": {
        Language.ENGLISH: "Ground radials (experimental)",
        Language.SPANISH: "Radiales de suelo (experimental)",
    },
    "custom.radial_count": {
        Language.ENGLISH: "Radials",
        Language.SPANISH: "Radiales",
    },
    "custom.radial_length": {
        Language.ENGLISH: "Radial length",
        Language.SPANISH: "Longitud del radial",
    },
    "custom.radial_angle": {
        Language.ENGLISH: "Start angle",
        Language.SPANISH: "Ángulo inicial",
    },
    "custom.add_radials": {
        Language.ENGLISH: "Add radials",
        Language.SPANISH: "Agregar radiales",
    },
    "custom.radials_hint": {
        Language.ENGLISH: "Adds wires from the origin (0,0,0) on the ground plane. Edit coordinates after adding.",
        Language.SPANISH: "Agrega hilos desde el origen (0,0,0) sobre el plano de suelo. Editá las coordenadas después.",
    },
    "custom.feed_wire": {
        Language.ENGLISH: "Feed wire",
        Language.SPANISH: "Hilo de alimentación",
    },
    "custom.feed_offset": {
        Language.ENGLISH: "Feed offset",
        Language.SPANISH: "Posición de alimentación",
    },
    "action.import_nec": {
        Language.ENGLISH: "Import NEC Deck...",
        Language.SPANISH: "Importar archivo NEC...",
    },
    "action.import_vna": {
        Language.ENGLISH: "Import VNA Data...",
        Language.SPANISH: "Importar datos de VNA...",
    },
    "dialog.vna_title": {
        Language.ENGLISH: "Import VNA data",
        Language.SPANISH: "Importar datos de VNA",
    },
    "dialog.vna_filter": {
        Language.ENGLISH: (
            "VNA files (*.csv *.txt *.s1p *.s2p);;"
            "CSV files (*.csv *.txt);;Touchstone files (*.s1p *.s2p);;All files (*)"
        ),
        Language.SPANISH: (
            "Archivos de VNA (*.csv *.txt *.s1p *.s2p);;"
            "Archivos CSV (*.csv *.txt);;Archivos Touchstone (*.s1p *.s2p);;Todos los archivos (*)"
        ),
    },
    "dialog.vna_s2p_port": {
        Language.ENGLISH: "Select the measurement port for {name}:",
        Language.SPANISH: "Elegí el puerto de medición para {name}:",
    },
    "dialog.vna_duplicate": {
        Language.ENGLISH: (
            "A measurement named {name} already exists. Replace it? No creates a numbered copy."
        ),
        Language.SPANISH: (
            "Ya existe una medición llamada {name}. ¿Reemplazarla? No crea una copia numerada."
        ),
    },
    "dialog.vna_warnings": {
        Language.ENGLISH: "Imported with {count} warning(s):\n{details}",
        Language.SPANISH: "Importado con {count} advertencia(s):\n{details}",
    },
    "vna.s2p_port1": {
        Language.ENGLISH: "Port 1 (S11)",
        Language.SPANISH: "Puerto 1 (S11)",
    },
    "vna.s2p_port2": {
        Language.ENGLISH: "Port 2 (S22)",
        Language.SPANISH: "Puerto 2 (S22)",
    },
    "vna.mapping_title": {
        Language.ENGLISH: "Map VNA columns",
        Language.SPANISH: "Mapear columnas de VNA",
    },
    "vna.mapping_frequency": {
        Language.ENGLISH: "Frequency column",
        Language.SPANISH: "Columna de frecuencia",
    },
    "vna.mapping_mode": {
        Language.ENGLISH: "Data mode",
        Language.SPANISH: "Modo de datos",
    },
    "vna.mapping_rx": {
        Language.ENGLISH: "R and X ohms",
        Language.SPANISH: "R y X en ohm",
    },
    "vna.mapping_complex": {
        Language.ENGLISH: "S11 real and imaginary",
        Language.SPANISH: "S11 real e imaginaria",
    },
    "vna.mapping_polar": {
        Language.ENGLISH: "Magnitude and phase",
        Language.SPANISH: "Magnitud y fase",
    },
    "vna.mapping_first": {
        Language.ENGLISH: "First value column",
        Language.SPANISH: "Primera columna de valor",
    },
    "vna.mapping_second": {
        Language.ENGLISH: "Second value column",
        Language.SPANISH: "Segunda columna de valor",
    },
    "vna.mapping_reference": {
        Language.ENGLISH: "Reference impedance",
        Language.SPANISH: "Impedancia de referencia",
    },
    "vna.mapping_hint": {
        Language.ENGLISH: (
            "Use R/X for impedance columns, S11 real/imaginary for complex "
            "reflection data, or magnitude/phase for polar data."
        ),
        Language.SPANISH: (
            "Usá R/X para columnas de impedancia, S11 real/imaginaria para datos "
            "complejos de reflexión, o magnitud/fase para datos polares."
        ),
    },
    "error.import_vna": {
        Language.ENGLISH: "Could not import VNA data: {message}",
        Language.SPANISH: "No se pudieron importar los datos de VNA: {message}",
    },
    "error.import_vna_file": {
        Language.ENGLISH: "Could not import {name}: {message}",
        Language.SPANISH: "No se pudo importar {name}: {message}",
    },
    "error.measurement": {
        Language.ENGLISH: "Could not update the measurement: {message}",
        Language.SPANISH: "No se pudo actualizar la medición: {message}",
    },
    "action.import_mmana": {
        Language.ENGLISH: "Import MMANA File...",
        Language.SPANISH: "Importar archivo MMANA...",
    },
    "action.edit_custom": {
        Language.ENGLISH: "Edit Custom Wires...",
        Language.SPANISH: "Editar hilos personalizados...",
    },
    "action.edit_generator": {
        Language.ENGLISH: "Edit Generator...",
        Language.SPANISH: "Editar generador...",
    },
    "action.change_template": {
        Language.ENGLISH: "Change Template...",
        Language.SPANISH: "Cambiar plantilla...",
    },
    "dialog.change_template_title": {
        Language.ENGLISH: "Change Template",
        Language.SPANISH: "Cambiar plantilla",
    },
    "dialog.change_template_message": {
        Language.ENGLISH: "Replace the current design with the selected template?",
        Language.SPANISH: "¿Reemplazar el diseño actual por la plantilla seleccionada?",
    },
    "action.convert_custom": {
        Language.ENGLISH: "Convert to Custom Wires...",
        Language.SPANISH: "Convertir a hilos personalizados...",
    },
    "custom.panel_title": {
        Language.ENGLISH: "Custom wires",
        Language.SPANISH: "Hilos personalizados",
    },
    "custom.summary.one": {
        Language.ENGLISH: "{count} wire · {length} total conductor",
        Language.SPANISH: "{count} hilo · {length} de conductor total",
    },
    "custom.summary.other": {
        Language.ENGLISH: "{count} wires · {length} total conductor",
        Language.SPANISH: "{count} hilos · {length} de conductor total",
    },
    "transmission_lines.title": {
        Language.ENGLISH: "Transmission lines",
        Language.SPANISH: "Líneas de transmisión",
    },
    "transmission_lines.start_wire": {
        Language.ENGLISH: "Start wire",
        Language.SPANISH: "Hilo inicial",
    },
    "transmission_lines.start_offset": {
        Language.ENGLISH: "Start offset",
        Language.SPANISH: "Desplazamiento inicial",
    },
    "transmission_lines.end_wire": {
        Language.ENGLISH: "End wire",
        Language.SPANISH: "Hilo final",
    },
    "transmission_lines.end_offset": {
        Language.ENGLISH: "End offset",
        Language.SPANISH: "Desplazamiento final",
    },
    "transmission_lines.z0": {
        Language.ENGLISH: "Characteristic impedance",
        Language.SPANISH: "Impedancia característica",
    },
    "transmission_lines.length": {
        Language.ENGLISH: "Physical length",
        Language.SPANISH: "Longitud física",
    },
    "transmission_lines.velocity_factor": {
        Language.ENGLISH: "Velocity factor",
        Language.SPANISH: "Factor de velocidad",
    },
    "transmission_lines.use_distance": {
        Language.ENGLISH: "Use straight-line distance",
        Language.SPANISH: "Usar distancia en línea recta",
    },
    "transmission_lines.add": {
        Language.ENGLISH: "Add line",
        Language.SPANISH: "Agregar línea",
    },
    "transmission_lines.remove": {
        Language.ENGLISH: "Remove line",
        Language.SPANISH: "Quitar línea",
    },
    "transmission_lines.hint": {
        Language.ENGLISH: (
            "A transmission line is a mathematical two-port between two wire "
            "points. It does not radiate. NEC-2 models it as lossless; use the "
            "feed-line post-processing model when line loss matters."
        ),
        Language.SPANISH: (
            "Una línea de transmisión es un dos-puertos matemático entre dos "
            "puntos de hilo. No irradia. NEC-2 la modela sin pérdidas; usá el "
            "modelo de línea de alimentación cuando importen las pérdidas."
        ),
    },
    "component_calculator.title": {
        Language.ENGLISH: "Component calculators",
        Language.SPANISH: "Calculadoras de componentes",
    },
    "component_calculator.coil": {
        Language.ENGLISH: "Coil",
        Language.SPANISH: "Bobina",
    },
    "component_calculator.trap": {
        Language.ENGLISH: "Trap / LC",
        Language.SPANISH: "Trampa / LC",
    },
    "component_calculator.balun": {
        Language.ENGLISH: "Balun / unun",
        Language.SPANISH: "Balun / unun",
    },
    "component_calculator.conductor": {
        Language.ENGLISH: "Conductor",
        Language.SPANISH: "Conductor",
    },
    "component_calculator.choke": {
        Language.ENGLISH: "Common-mode choke",
        Language.SPANISH: "Choke de modo común",
    },
    "component_calculator.inductance": {
        Language.ENGLISH: "Inductance",
        Language.SPANISH: "Inductancia",
    },
    "component_calculator.diameter": {
        Language.ENGLISH: "Diameter",
        Language.SPANISH: "Diámetro",
    },
    "component_calculator.winding_length": {
        Language.ENGLISH: "Winding length",
        Language.SPANISH: "Longitud del bobinado",
    },
    "component_calculator.turns": {
        Language.ENGLISH: "Turns",
        Language.SPANISH: "Vueltas",
    },
    "component_calculator.frequency": {
        Language.ENGLISH: "Frequency",
        Language.SPANISH: "Frecuencia",
    },
    "component_calculator.capacitance": {
        Language.ENGLISH: "Capacitance",
        Language.SPANISH: "Capacitancia",
    },
    "component_calculator.turns_ratio": {
        Language.ENGLISH: "Turns ratio",
        Language.SPANISH: "Relación de vueltas",
    },
    "component_calculator.impedance_ratio": {
        Language.ENGLISH: "Impedance ratio",
        Language.SPANISH: "Relación de impedancias",
    },
    "component_calculator.material": {
        Language.ENGLISH: "Material",
        Language.SPANISH: "Material",
    },
    "component_calculator.copper": {
        Language.ENGLISH: "Copper",
        Language.SPANISH: "Cobre",
    },
    "component_calculator.aluminum": {
        Language.ENGLISH: "Aluminum",
        Language.SPANISH: "Aluminio",
    },
    "component_calculator.stainless_steel_304": {
        Language.ENGLISH: "Stainless steel 304",
        Language.SPANISH: "Acero inoxidable 304",
    },
    "component_calculator.from_turns": {
        Language.ENGLISH: "Inductance from turns",
        Language.SPANISH: "Inductancia desde vueltas",
    },
    "component_calculator.for_inductance": {
        Language.ENGLISH: "Turns for inductance",
        Language.SPANISH: "Vueltas para inductancia",
    },
    "component_calculator.solve_c": {
        Language.ENGLISH: "Solve C",
        Language.SPANISH: "Resolver C",
    },
    "component_calculator.solve_l": {
        Language.ENGLISH: "Solve L",
        Language.SPANISH: "Resolver L",
    },
    "component_calculator.solve_f": {
        Language.ENGLISH: "Solve f",
        Language.SPANISH: "Resolver f",
    },
    "component_calculator.impedance_from_turns": {
        Language.ENGLISH: "Impedance from turns",
        Language.SPANISH: "Impedancia desde vueltas",
    },
    "component_calculator.turns_from_impedance": {
        Language.ENGLISH: "Turns from impedance",
        Language.SPANISH: "Vueltas desde impedancia",
    },
    "component_calculator.calculate": {
        Language.ENGLISH: "Calculate",
        Language.SPANISH: "Calcular",
    },
    "component_calculator.use": {
        Language.ENGLISH: "Use result",
        Language.SPANISH: "Usar resultado",
    },
    "component_calculator.result_coil": {
        Language.ENGLISH: "Estimated {inductance} µH for {turns} turns (Wheeler approximation).",
        Language.SPANISH: "Inductancia estimada: {inductance} µH para {turns} vueltas (aproximación de Wheeler).",
    },
    "component_calculator.result_turns": {
        Language.ENGLISH: "Estimated {turns} turns for {inductance} µH (Wheeler approximation).",
        Language.SPANISH: "Vueltas estimadas: {turns} para {inductance} µH (aproximación de Wheeler).",
    },
    "component_calculator.result_trap_c": {
        Language.ENGLISH: "Capacitance {capacitance} pF resonates at {frequency} MHz.",
        Language.SPANISH: "Una capacidad de {capacitance} pF resuena a {frequency} MHz.",
    },
    "component_calculator.result_trap_l": {
        Language.ENGLISH: "Inductance {inductance} µH resonates at {frequency} MHz.",
        Language.SPANISH: "Una inductancia de {inductance} µH resuena a {frequency} MHz.",
    },
    "component_calculator.result_trap_f": {
        Language.ENGLISH: "Resonance at {frequency} MHz · XL {xl} Ω · XC {xc} Ω.",
        Language.SPANISH: "Resonancia a {frequency} MHz · XL {xl} Ω · XC {xc} Ω.",
    },
    "component_calculator.result_balun_impedance": {
        Language.ENGLISH: "{turns}:1 turns gives a {ratio}:1 impedance ratio.",
        Language.SPANISH: "{turns}:1 vueltas dan una relación de impedancias {ratio}:1.",
    },
    "component_calculator.result_balun_turns": {
        Language.ENGLISH: "{ratio}:1 impedance needs about {turns}:1 turns.",
        Language.SPANISH: "{ratio}:1 de impedancia necesita unas {turns}:1 vueltas.",
    },
    "component_calculator.result_conductor": {
        Language.ENGLISH: "DC {dc} Ω/m · RF estimate {rf} Ω/m · skin depth {depth} µm.",
        Language.SPANISH: "CC {dc} Ω/m · estimación RF {rf} Ω/m · profundidad de piel {depth} µm.",
    },
    "component_calculator.coil_hint": {
        Language.ENGLISH: "Wheeler air-core approximation. Winding length should not be much shorter than the diameter; verify the actual coil.",
        Language.SPANISH: "Aproximación de Wheeler para núcleo de aire. El bobinado no debería ser mucho más corto que el diámetro; verificá la bobina real.",
    },
    "component_calculator.trap_hint": {
        Language.ENGLISH: "Ideal LC resonance. Trap loss, self-capacitance, and component tolerance are not included.",
        Language.SPANISH: "Resonancia LC ideal. No se incluyen pérdidas de la trampa, autocapacidad ni tolerancias de componentes.",
    },
    "component_calculator.balun_hint": {
        Language.ENGLISH: "Ideal turns/impedance relation only. Core loss, winding capacitance, power rating, and bandwidth are not modeled.",
        Language.SPANISH: "Solo la relación ideal vueltas/impedancia. No se modelan pérdidas de núcleo, capacidad de bobinado, potencia ni ancho de banda.",
    },
    "component_calculator.conductor_hint": {
        Language.ENGLISH: "DC resistance plus an approximate high-frequency skin-effect estimate. Compare materials and diameters, not exact losses.",
        Language.SPANISH: "Resistencia CC más una estimación aproximada de efecto piel. Compará materiales y diámetros, no pérdidas exactas.",
    },
    "component_calculator.choke_text": {
        Language.ENGLISH: (
            "<h3>Common-mode choke reference</h3>"
            "<p>A current balun/choke suppresses common-mode current on the outside "
            "of the coax. It is not the same as a differential impedance transformer.</p>"
            "<p>The useful quantity is the common-mode impedance <b>Zcm(f)</b>; it "
            "depends on the ferrite mix, number of turns, cable diameter, and power "
            "level. A matched insertion-loss number does not describe it.</p>"
            "<p>AntennaDesk does not model a common-mode choke. Use the manufacturer's "
            "Zcm(f) data or a measurement; do not count its resistance as differential "
            "feed-line loss.</p>"
        ),
        Language.SPANISH: (
            "<h3>Referencia de choke de modo común</h3>"
            "<p>Un balun/choke de corriente suprime la corriente de modo común por el "
            "exterior del coax. No es lo mismo que un transformador de impedancia "
            "diferencial.</p>"
            "<p>La magnitud útil es la impedancia de modo común <b>Zcm(f)</b>; depende "
            "del material de ferrita, las vueltas, el diámetro del cable y la potencia. "
            "Una pérdida de inserción adaptada no la describe.</p>"
            "<p>AntennaDesk no modela un choke de modo común. Usá datos Zcm(f) del "
            "fabricante o una medición; no cuentes su resistencia como pérdida "
            "diferencial de la línea.</p>"
        ),
    },
    "materials.title": {
        Language.ENGLISH: "Materials Reference",
        Language.SPANISH: "Referencia de materiales",
    },
    "materials.reference_only": {
        Language.ENGLISH: (
            "Reference data only. Values are nominal datasheet or standards data, not "
            "measurements of a specific part. Verify the manufacturer datasheet before "
            "buying or building."
        ),
        Language.SPANISH: (
            "Solo datos de referencia. Los valores son nominales de hojas de datos o "
            "normas, no mediciones de una pieza específica. Verificá la hoja de datos del "
            "fabricante antes de comprar o construir."
        ),
    },
    "materials.wire": {
        Language.ENGLISH: "Wire",
        Language.SPANISH: "Alambre",
    },
    "materials.coax": {
        Language.ENGLISH: "Coax",
        Language.SPANISH: "Coaxil",
    },
    "materials.ferrite": {
        Language.ENGLISH: "Ferrite",
        Language.SPANISH: "Ferrita",
    },
    "materials.insulator": {
        Language.ENGLISH: "Insulators",
        Language.SPANISH: "Aisladores",
    },
    "materials.column.material": {
        Language.ENGLISH: "Material",
        Language.SPANISH: "Material",
    },
    "materials.column.conductivity": {
        Language.ENGLISH: "Conductivity",
        Language.SPANISH: "Conductividad",
    },
    "materials.column.permeability": {
        Language.ENGLISH: "Relative permeability",
        Language.SPANISH: "Permeabilidad relativa",
    },
    "materials.column.source": {
        Language.ENGLISH: "Source",
        Language.SPANISH: "Fuente",
    },
    "materials.column.type": {
        Language.ENGLISH: "Type",
        Language.SPANISH: "Tipo",
    },
    "materials.column.impedance": {
        Language.ENGLISH: "Z₀",
        Language.SPANISH: "Z₀",
    },
    "materials.column.velocity_factor": {
        Language.ENGLISH: "Velocity factor",
        Language.SPANISH: "Factor de velocidad",
    },
    "materials.column.loss": {
        Language.ENGLISH: "Matched loss",
        Language.SPANISH: "Pérdida adaptada",
    },
    "materials.column.reference_frequency": {
        Language.ENGLISH: "Reference frequency",
        Language.SPANISH: "Frecuencia de referencia",
    },
    "materials.column.mix": {
        Language.ENGLISH: "Mix",
        Language.SPANISH: "Mezcla",
    },
    "materials.column.material_type": {
        Language.ENGLISH: "Type",
        Language.SPANISH: "Tipo",
    },
    "materials.column.initial_permeability": {
        Language.ENGLISH: "µi",
        Language.SPANISH: "µi",
    },
    "materials.column.frequency_range": {
        Language.ENGLISH: "Range",
        Language.SPANISH: "Rango",
    },
    "materials.column.dielectric_strength": {
        Language.ENGLISH: "Dielectric strength",
        Language.SPANISH: "Rigidez dieléctrica",
    },
    "materials.column.weather": {
        Language.ENGLISH: "Weather",
        Language.SPANISH: "Intemperie",
    },
    "materials.apply": {
        Language.ENGLISH: "Apply to feed line",
        Language.SPANISH: "Aplicar a la línea de alimentación",
    },
    "materials.apply_hint": {
        Language.ENGLISH: (
            "Uses the selected coax impedance, velocity factor, and matched loss. The "
            "current feed-line length is preserved; a new line uses 10 m. The simulation "
            "keeps a constant loss and does not interpolate by frequency."
        ),
        Language.SPANISH: (
            "Usa la impedancia, el factor de velocidad y la pérdida adaptada del coaxil "
            "seleccionado. Se conserva la longitud actual de la línea; una línea nueva usa "
            "10 m. La simulación mantiene una pérdida constante y no interpola por "
            "frecuencia."
        ),
    },
    "materials.apply_unavailable": {
        Language.ENGLISH: "Open a project to apply a coax preset to its feed line.",
        Language.SPANISH: "Abrí un proyecto para aplicar un coaxil a su línea de alimentación.",
    },
    "materials.details.none": {
        Language.ENGLISH: "Select a row to see its note and source.",
        Language.SPANISH: "Seleccioná una fila para ver su nota y fuente.",
    },
    "materials.source": {
        Language.ENGLISH: "Source",
        Language.SPANISH: "Fuente",
    },
    "materials.revision": {
        Language.ENGLISH: "Revision",
        Language.SPANISH: "Revisión",
    },
    "materials.weather.excellent": {
        Language.ENGLISH: "Excellent",
        Language.SPANISH: "Excelente",
    },
    "materials.weather.good": {
        Language.ENGLISH: "Good (UV-stabilized grades)",
        Language.SPANISH: "Buena (grados estabilizados UV)",
    },
    "materials.weather.limited": {
        Language.ENGLISH: "Limited",
        Language.SPANISH: "Limitada",
    },
    "materials.wire.copper.name": {
        Language.ENGLISH: "Copper",
        Language.SPANISH: "Cobre",
    },
    "materials.wire.copper.note": {
        Language.ENGLISH: (
            "Bare or insulated wire, traps, coils, and general HF conductors. Nominal "
            "annealed copper (100% IACS); plating, stranding, and temperature change the "
            "effective loss."
        ),
        Language.SPANISH: (
            "Alambre desnudo o aislado, trampas, bobinas y conductores generales de HF. "
            "Cobre recocido nominal (100 % IACS); el baño, el cableado y la temperatura "
            "cambian la pérdida efectiva."
        ),
    },
    "materials.wire.aluminum.name": {
        Language.ENGLISH: "Aluminum",
        Language.SPANISH: "Aluminio",
    },
    "materials.wire.aluminum.note": {
        Language.ENGLISH: (
            "Lightweight elements and long spans. Nominal 1350 aluminum (61% IACS); alloy, "
            "temper, and connection quality change the effective loss."
        ),
        Language.SPANISH: (
            "Elementos livianos y vanos largos. Aluminio 1350 nominal (61 % IACS); la "
            "aleación, el temple y la calidad de las conexiones cambian la pérdida efectiva."
        ),
    },
    "materials.wire.stainless_steel_304.name": {
        Language.ENGLISH: "Stainless steel 304",
        Language.SPANISH: "Acero inoxidable 304",
    },
    "materials.wire.stainless_steel_304.note": {
        Language.ENGLISH: (
            "Corrosion-resistant whips, portable/marine elements, and mechanical "
            "conductors. Nominal annealed 304 (1.389 MS/m); about 6.5x the RF "
            "resistance of copper for the same diameter at 7.1 MHz and 2 mm. Not "
            "for coils, traps, or small loops. The solver uses conductivity only "
            "with μr = 1.0; cold-worked 304 can be slightly magnetic. Evidence B."
        ),
        Language.SPANISH: (
            "Látigos resistentes a la corrosión, elementos portátiles/marinos y "
            "conductores mecánicos. 304 recocido nominal (1,389 MS/m); alrededor de "
            "6,5 veces la resistencia de RF del cobre para el mismo diámetro a 7,1 MHz y "
            "2 mm. No para bobinas, trampas ni loops pequeños. El solver usa solo "
            "conductividad con μr = 1,0; el 304 trabajado en frío puede ser algo "
            "magnético. Evidencia B."
        ),
    },
    "materials.coax.rg58a.name": {
        Language.ENGLISH: "RG-58A/U",
        Language.SPANISH: "RG-58A/U",
    },
    "materials.coax.rg58a.note": {
        Language.ENGLISH: (
            "Flexible 50 Ω cable for short jumpers and low-power runs. Datasheet loss at "
            "100 MHz; the simulator uses a constant matched loss."
        ),
        Language.SPANISH: (
            "Cable flexible de 50 Ω para puentes cortos y potencias bajas. Pérdida de hoja "
            "de datos a 100 MHz; el simulador usa una pérdida adaptada constante."
        ),
    },
    "materials.coax.rg213.name": {
        Language.ENGLISH: "RG-213/U",
        Language.SPANISH: "RG-213/U",
    },
    "materials.coax.rg213.note": {
        Language.ENGLISH: (
            "Rugged 50 Ω cable for permanent HF/VHF runs. Datasheet loss at 100 MHz; the "
            "simulator uses a constant matched loss."
        ),
        Language.SPANISH: (
            "Cable robusto de 50 Ω para instalaciones permanentes de HF/VHF. Pérdida de "
            "hoja de datos a 100 MHz; el simulador usa una pérdida adaptada constante."
        ),
    },
    "materials.coax.lmr400.name": {
        Language.ENGLISH: "LMR-400",
        Language.SPANISH: "LMR-400",
    },
    "materials.coax.lmr400.note": {
        Language.ENGLISH: (
            "Low-loss 50 Ω cable for longer VHF/UHF runs. Datasheet loss at 150 MHz; the "
            "simulator uses a constant matched loss."
        ),
        Language.SPANISH: (
            "Cable de 50 Ω de baja pérdida para tiradas largas de VHF/UHF. Pérdida de hoja "
            "de datos a 150 MHz; el simulador usa una pérdida adaptada constante."
        ),
    },
    "materials.coax.rg8x.name": {
        Language.ENGLISH: "RG-8X",
        Language.SPANISH: "RG-8X",
    },
    "materials.coax.rg8x.note": {
        Language.ENGLISH: (
            "Flexible medium-loss 50 Ω cable for portable and medium HF/VHF runs. Datasheet "
            "loss at 100 MHz; the simulator uses a constant matched loss."
        ),
        Language.SPANISH: (
            "Cable flexible de 50 Ω y pérdida media para uso portátil y tiradas medias de "
            "HF/VHF. Pérdida de hoja de datos a 100 MHz; el simulador usa una pérdida "
            "adaptada constante."
        ),
    },
    "materials.coax.rg8.name": {
        Language.ENGLISH: "RG-8/U",
        Language.SPANISH: "RG-8/U",
    },
    "materials.coax.rg8.note": {
        Language.ENGLISH: (
            "Legacy 50 Ω cable for medium HF/VHF runs. Datasheet loss at 100 MHz; the "
            "simulator uses a constant matched loss."
        ),
        Language.SPANISH: (
            "Cable legacy de 50 Ω para tiradas medias de HF/VHF. Pérdida de hoja de datos a "
            "100 MHz; el simulador usa una pérdida adaptada constante."
        ),
    },
    "materials.coax.rg214.name": {
        Language.ENGLISH: "RG-214/U",
        Language.SPANISH: "RG-214/U",
    },
    "materials.coax.rg214.note": {
        Language.ENGLISH: (
            "Double-shielded RG-213 for rugged or low-leakage runs. Datasheet loss at "
            "100 MHz; the simulator uses a constant matched loss."
        ),
        Language.SPANISH: (
            "RG-213 de doble blindaje para instalaciones robustas o de baja fuga. Pérdida de "
            "hoja de datos a 100 MHz; el simulador usa una pérdida adaptada constante."
        ),
    },
    "materials.coax.rg174.name": {
        Language.ENGLISH: "RG-174/U",
        Language.SPANISH: "RG-174/U",
    },
    "materials.coax.rg174.note": {
        Language.ENGLISH: (
            "Very small 50 Ω cable for short jumpers and portable use. High loss; datasheet "
            "value at 100 MHz."
        ),
        Language.SPANISH: (
            "Cable de 50 Ω muy pequeño para puentes cortos y uso portátil. Pérdida alta; "
            "valor de hoja de datos a 100 MHz."
        ),
    },
    "materials.coax.rg316.name": {
        Language.ENGLISH: "RG-316/U",
        Language.SPANISH: "RG-316/U",
    },
    "materials.coax.rg316.note": {
        Language.ENGLISH: (
            "PTFE 50 Ω cable for short SDR and portable jumpers. High loss; datasheet value "
            "at 100 MHz."
        ),
        Language.SPANISH: (
            "Cable de 50 Ω con PTFE para puentes cortos de SDR y portátiles. Pérdida alta; "
            "valor de hoja de datos a 100 MHz."
        ),
    },
    "materials.coax.rg400.name": {
        Language.ENGLISH: "RG-400/U",
        Language.SPANISH: "RG-400/U",
    },
    "materials.coax.rg400.note": {
        Language.ENGLISH: (
            "Double-shielded PTFE 50 Ω cable for short VHF/UHF jumpers. Datasheet value at "
            "400 MHz; the simulator uses that constant loss."
        ),
        Language.SPANISH: (
            "Cable de 50 Ω con PTFE y doble blindaje para puentes cortos de VHF/UHF. Valor "
            "de hoja de datos a 400 MHz; el simulador usa esa pérdida constante."
        ),
    },
    "materials.coax.rg6.name": {
        Language.ENGLISH: "RG-6/U",
        Language.SPANISH: "RG-6/U",
    },
    "materials.coax.rg6.note": {
        Language.ENGLISH: (
            "75 Ω receive, SDR, and satellite cable. Datasheet loss at 100 MHz; verify "
            "connectors and matching before using it on a 50 Ω transmitter."
        ),
        Language.SPANISH: (
            "Cable de 75 Ω para recepción, SDR y satélite. Pérdida de hoja de datos a "
            "100 MHz; verificá conectores y adaptación antes de usarlo en un transmisor de "
            "50 Ω."
        ),
    },
    "materials.coax.rg11.name": {
        Language.ENGLISH: "RG-11/U",
        Language.SPANISH: "RG-11/U",
    },
    "materials.coax.rg11.note": {
        Language.ENGLISH: (
            "Low-loss 75 Ω cable for longer receive and SDR runs. Datasheet loss at 100 MHz; "
            "not a 50 Ω transmitter cable without matching."
        ),
        Language.SPANISH: (
            "Cable de 75 Ω de baja pérdida para tiradas largas de recepción y SDR. Pérdida "
            "de hoja de datos a 100 MHz; no es un cable de 50 Ω para transmisor sin "
            "adaptación."
        ),
    },
    "materials.coax.lmr240.name": {
        Language.ENGLISH: "LMR-240",
        Language.SPANISH: "LMR-240",
    },
    "materials.coax.lmr240.note": {
        Language.ENGLISH: (
            "Small low-loss 50 Ω cable for HF/VHF/UHF runs. Datasheet loss at 150 MHz; the "
            "simulator uses a constant matched loss."
        ),
        Language.SPANISH: (
            "Cable de 50 Ω pequeño y de baja pérdida para HF/VHF/UHF. Pérdida de hoja de "
            "datos a 150 MHz; el simulador usa una pérdida adaptada constante."
        ),
    },
    "materials.coax.lmr600.name": {
        Language.ENGLISH: "LMR-600",
        Language.SPANISH: "LMR-600",
    },
    "materials.coax.lmr600.note": {
        Language.ENGLISH: (
            "Large low-loss 50 Ω cable for long VHF/UHF runs. Datasheet loss at 150 MHz; the "
            "simulator uses a constant matched loss."
        ),
        Language.SPANISH: (
            "Cable de 50 Ω grande y de baja pérdida para tiradas largas de VHF/UHF. Pérdida "
            "de hoja de datos a 150 MHz; el simulador usa una pérdida adaptada constante."
        ),
    },
    "materials.coax.belden9913.name": {
        Language.ENGLISH: "Belden 9913",
        Language.SPANISH: "Belden 9913",
    },
    "materials.coax.belden9913.note": {
        Language.ENGLISH: (
            "Low-loss 50 Ω cable with a semi-air dielectric. Datasheet loss at 100 MHz; keep "
            "water out of the air space."
        ),
        Language.SPANISH: (
            "Cable de 50 Ω de baja pérdida con dieléctrico semi-aire. Pérdida de hoja de "
            "datos a 100 MHz; evitá el ingreso de agua en el espacio de aire."
        ),
    },
    "materials.coax.ldf4.name": {
        Language.ENGLISH: "LDF4-50A",
        Language.SPANISH: "LDF4-50A",
    },
    "materials.coax.ldf4.note": {
        Language.ENGLISH: (
            "1/2-inch hardline for long low-loss runs. Datasheet loss at 100 MHz; rigid "
            "installation and connectors are not modeled."
        ),
        Language.SPANISH: (
            "Hardline de 1/2 pulgada para tiradas largas de baja pérdida. Pérdida de hoja de "
            "datos a 100 MHz; no se modelan la instalación rígida ni los conectores."
        ),
    },
    "materials.coax.ultraflex7.name": {
        Language.ENGLISH: "Ultraflex 7",
        Language.SPANISH: "Ultraflex 7",
    },
    "materials.coax.ultraflex7.note": {
        Language.ENGLISH: (
            "Flexible low-loss 50 Ω cable common in Europe. Datasheet loss at 100 MHz; the "
            "simulator uses a constant matched loss."
        ),
        Language.SPANISH: (
            "Cable flexible de 50 Ω y baja pérdida común en Europa. Pérdida de hoja de datos "
            "a 100 MHz; el simulador usa una pérdida adaptada constante."
        ),
    },
    "materials.ferrite.fairrite_31.name": {
        Language.ENGLISH: "Fair-Rite 31",
        Language.SPANISH: "Fair-Rite 31",
    },
    "materials.ferrite.fairrite_31.note": {
        Language.ENGLISH: (
            "MnZn broadband suppression from HF through UHF. Reference only; ferrite cores "
            "and common-mode impedance are not modeled."
        ),
        Language.SPANISH: (
            "Supresión de banda ancha MnZn desde HF hasta UHF. Solo referencia; no se "
            "modelan núcleos de ferrita ni impedancia de modo común."
        ),
    },
    "materials.ferrite.fairrite_43.name": {
        Language.ENGLISH: "Fair-Rite 43",
        Language.SPANISH: "Fair-Rite 43",
    },
    "materials.ferrite.fairrite_43.note": {
        Language.ENGLISH: (
            "Popular NiZn suppression mix for upper HF and VHF. Reference only; ferrite "
            "cores and common-mode impedance are not modeled."
        ),
        Language.SPANISH: (
            "Mezcla NiZn popular para la parte alta de HF y VHF. Solo referencia; no se "
            "modelan núcleos de ferrita ni impedancia de modo común."
        ),
    },
    "materials.ferrite.fairrite_61.name": {
        Language.ENGLISH: "Fair-Rite 61",
        Language.SPANISH: "Fair-Rite 61",
    },
    "materials.ferrite.fairrite_61.note": {
        Language.ENGLISH: (
            "Low-permeability NiZn mix for VHF/UHF suppression; Fair-Rite also lists "
            "inductive use up to 25 MHz. Reference only; not a common-mode model."
        ),
        Language.SPANISH: (
            "Mezcla NiZn de baja permeabilidad para supresión de VHF/UHF; Fair-Rite también "
            "indica uso inductivo hasta 25 MHz. Solo referencia; no es un modelo de modo común."
        ),
    },
    "materials.insulator.ptfe.name": {
        Language.ENGLISH: "PTFE (Teflon)",
        Language.SPANISH: "PTFE (Teflón)",
    },
    "materials.insulator.ptfe.note": {
        Language.ENGLISH: (
            "Excellent weather and chemical resistance. Dielectric strength depends on "
            "thickness and test method; use for exposed feedpoint supports and high-voltage "
            "insulation."
        ),
        Language.SPANISH: (
            "Excelente resistencia a la intemperie y a los químicos. La rigidez dieléctrica "
            "depende del espesor y del método de ensayo; usalo para soportes de feedpoint "
            "expuestos y aislamiento de alta tensión."
        ),
    },
    "materials.insulator.delrin.name": {
        Language.ENGLISH: "Delrin (acetal)",
        Language.SPANISH: "Delrin (acetal)",
    },
    "materials.insulator.delrin.note": {
        Language.ENGLISH: (
            "Easy to machine and dimensionally stable. Use UV-stabilized grades outdoors; "
            "the dielectric strength is quoted at 3.2 mm."
        ),
        Language.SPANISH: (
            "Fácil de mecanizar y dimensionalmente estable. Usá grados estabilizados UV a "
            "la intemperie; la rigidez dieléctrica corresponde a 3.2 mm."
        ),
    },
    "materials.insulator.alumina_96.name": {
        Language.ENGLISH: "96% alumina ceramic",
        Language.SPANISH: "Cerámica de alúmina 96 %",
    },
    "materials.insulator.alumina_96.note": {
        Language.ENGLISH: (
            "Excellent weather and heat resistance; brittle, so avoid point loads. The range "
            "is typical for 96% alumina and depends on thickness and porosity."
        ),
        Language.SPANISH: (
            "Excelente resistencia a la intemperie y al calor; es frágil, evitá cargas "
            "puntuales. El rango es típico de alúmina 96 % y depende del espesor y la "
            "porosidad."
        ),
    },
    "loads.title": {
        Language.ENGLISH: "Series Loads",
        Language.SPANISH: "Cargas en serie",
    },
    "loads.calculator": {
        Language.ENGLISH: "Calculator...",
        Language.SPANISH: "Calculadora...",
    },
    "loads.protected_message": {
        Language.ENGLISH: (
            "This load is managed by the antenna template. Change or disable it "
            "in the design panel."
        ),
        Language.SPANISH: (
            "Esta carga es administrada por la plantilla de antena. Cambiala o "
            "desactivala en el panel de diseño."
        ),
    },
    "loads.add": {Language.ENGLISH: "Add", Language.SPANISH: "Agregar"},
    "loads.remove": {Language.ENGLISH: "Remove", Language.SPANISH: "Quitar"},
    "loads.kind": {Language.ENGLISH: "Type", Language.SPANISH: "Tipo"},
    "loads.series": {Language.ENGLISH: "Series", Language.SPANISH: "Serie"},
    "loads.parallel": {Language.ENGLISH: "Parallel", Language.SPANISH: "Paralelo"},
    "loads.wire": {Language.ENGLISH: "Wire", Language.SPANISH: "Hilo"},
    "loads.offset": {
        Language.ENGLISH: "Position",
        Language.SPANISH: "Posición",
    },
    "loads.resistance": {
        Language.ENGLISH: "Resistance (Ω)",
        Language.SPANISH: "Resistencia (Ω)",
    },
    "loads.inductance": {
        Language.ENGLISH: "Inductance (µH)",
        Language.SPANISH: "Inductancia (µH)",
    },
    "loads.capacitance": {
        Language.ENGLISH: "Capacitance (pF)",
        Language.SPANISH: "Capacitancia (pF)",
    },
    "loads.trap_frequency": {
        Language.ENGLISH: "Trap frequency (MHz)",
        Language.SPANISH: "Frecuencia de trampa (MHz)",
    },
    "loads.add_trap": {
        Language.ENGLISH: "Add parallel trap",
        Language.SPANISH: "Agregar trampa paralelo",
    },
    "loads.trap_requires_l": {
        Language.ENGLISH: "Enter a positive inductance to calculate the trap capacitance.",
        Language.SPANISH: "Ingresá una inductancia positiva para calcular la capacidad de la trampa.",
    },
    "action.transmission_lines": {
        Language.ENGLISH: "Transmission Lines...",
        Language.SPANISH: "Líneas de transmisión...",
    },
    "history.transmission_lines": {
        Language.ENGLISH: "Edit transmission lines",
        Language.SPANISH: "Editar líneas de transmisión",
    },
    "action.loads": {
        Language.ENGLISH: "Edit Series Loads...",
        Language.SPANISH: "Editar cargas en serie...",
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
    "loaded_dipole.constraint.offset": {
        Language.ENGLISH: "The link offset must not exceed half the total length.",
        Language.SPANISH: "El offset del enlace no debe superar la mitad de la longitud total.",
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
    "error.optimize": {
        Language.ENGLISH: "Optimization failed: {message}",
        Language.SPANISH: "Falló la optimización: {message}",
    },
    "error.optimize_custom": {
        Language.ENGLISH: "Custom or imported geometry has no generic optimizer. Select variables explicitly or use a template.",
        Language.SPANISH: "La geometría personalizada o importada no tiene un optimizador genérico. Seleccioná variables explícitamente o usá una plantilla.",
    },
    "error.optimize_magnetic_loop": {
        Language.ENGLISH: (
            "The magnetic-loop generator has no generic optimizer yet. Tune the "
            "capacitance with the SWR sweep or a measurement."
        ),
        Language.SPANISH: (
            "El generador de lazo magnético todavía no tiene un optimizador "
            "genérico. Sintonizá el capacitor con el barrido de ROE o una "
            "medición."
        ),
    },
    "error.optimize_inverted_l": {
        Language.ENGLISH: (
            "The inverted-L generator has no generic optimizer yet. Adjust the "
            "vertical length and horizontal run directly, or optimize a related "
            "wire design."
        ),
        Language.SPANISH: (
            "El generador de L invertida todavía no tiene un optimizador "
            "genérico. Ajustá el largo vertical y el tramo horizontal "
            "directamente, u optimizá un diseño de hilo relacionado."
        ),
    },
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
    "action.live_tuning": {
        Language.ENGLISH: "Live Tuning...",
        Language.SPANISH: "Ajuste en vivo...",
    },
    "help.action.live_tuning": {
        Language.ENGLISH: "Preview one primary dimension with a coarse single-frequency solve.",
        Language.SPANISH: "Previsualizá una dimensión primaria con una corrida gruesa a una frecuencia.",
    },
    "live.title": {
        Language.ENGLISH: "Live tuning",
        Language.SPANISH: "Ajuste en vivo",
    },
    "live.pattern_preview": {
        Language.ENGLISH: "Show a coarse pattern preview",
        Language.SPANISH: "Mostrar una vista previa gruesa del patrón",
    },
    "live.pattern_title": {
        Language.ENGLISH: "Coarse elevation cut",
        Language.SPANISH: "Corte de elevación grueso",
    },
    "help.live.pattern_preview": {
        Language.ENGLISH: "Run a coarse far-field elevation cut with the preview. It is marked as a preview and is never saved.",
        Language.SPANISH: "Ejecutá un corte de elevación de campo lejano grueso junto con la vista previa. Está marcado como preview y nunca se guarda.",
    },
    "live.dimension_selector": {
        Language.ENGLISH: "Dimension",
        Language.SPANISH: "Dimensión",
    },
    "live.dimension_value": {
        Language.ENGLISH: "{dimension}: {value}",
        Language.SPANISH: "{dimension}: {value}",
    },
    "live.preview_note": {
        Language.ENGLISH: "Preview only: coarse segmentation, optional coarse pattern, not saved. Apply runs the full simulation.",
        Language.SPANISH: "Solo vista previa: segmentación gruesa, patrón grueso opcional, no se guarda. Aplicar corre la simulación completa.",
    },
    "live.waiting": {
        Language.ENGLISH: "Waiting for the slider to settle...",
        Language.SPANISH: "Esperando que se estabilice el control...",
    },
    "live.running": {
        Language.ENGLISH: "Running coarse preview...",
        Language.SPANISH: "Ejecutando vista previa gruesa...",
    },
    "live.preview": {
        Language.ENGLISH: "Preview result — not a saved simulation.",
        Language.SPANISH: "Resultado de vista previa — no es una simulación guardada.",
    },
    "live.result": {
        Language.ENGLISH: "SWR {swr} · R {r} Ω · X {x} Ω · |Z| {z} Ω",
        Language.SPANISH: "ROE {swr} · R {r} Ω · X {x} Ω · |Z| {z} Ω",
    },
    "live.no_result": {
        Language.ENGLISH: "The preview returned no frequency result.",
        Language.SPANISH: "La vista previa no devolvió resultados de frecuencia.",
    },
    "live.apply": {
        Language.ENGLISH: "Apply and simulate",
        Language.SPANISH: "Aplicar y simular",
    },
    "live.close": {
        Language.ENGLISH: "Close",
        Language.SPANISH: "Cerrar",
    },
    "live.wait_simulation": {
        Language.ENGLISH: "Wait for the current simulation to finish before applying another change.",
        Language.SPANISH: "Esperá a que termine la simulación actual antes de aplicar otro cambio.",
    },
    "live.unsupported": {
        Language.ENGLISH: "Live tuning is available only for designs with one primary dimension.",
        Language.SPANISH: "El ajuste en vivo solo está disponible para diseños con una dimensión primaria.",
    },
    "help.live.dimension": {
        Language.ENGLISH: "Drag the primary dimension; the preview re-solves after a short delay.",
        Language.SPANISH: "Arrastrá la dimensión primaria; la vista previa recalcula tras una breve pausa.",
    },
    "action.tuner_match": {
        Language.ENGLISH: "Tuner Matchability...",
        Language.SPANISH: "Compatibilidad del sintonizador...",
    },
    "help.action.tuner_match": {
        Language.ENGLISH: "Check whether a bounded L, Pi, or T tuner can match the simulated points.",
        Language.SPANISH: "Verificá si un sintonizador L, Pi o T con rangos puede adaptar los puntos simulados.",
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
    "plot.pattern": {
        Language.ENGLISH: "Power gain pattern",
        Language.SPANISH: "Patrón de ganancia de potencia",
    },
    "results.none": {
        Language.ENGLISH: "No simulation results yet.",
        Language.SPANISH: "Todavía no hay resultados de simulación.",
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
    "severity.info": {Language.ENGLISH: "Info", Language.SPANISH: "Información"},
    "severity.warning": {Language.ENGLISH: "Warning", Language.SPANISH: "Advertencia"},
    "severity.error": {Language.ENGLISH: "Error", Language.SPANISH: "Error"},
    "status_value.completed": {Language.ENGLISH: "completed", Language.SPANISH: "completada"},
    "status_value.cancelled": {Language.ENGLISH: "cancelled", Language.SPANISH: "cancelada"},
    "status_value.partial": {Language.ENGLISH: "partial", Language.SPANISH: "parcial"},
    "status_value.error": {Language.ENGLISH: "error", Language.SPANISH: "error"},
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
    "raw.input": {Language.ENGLISH: "Input deck", Language.SPANISH: "Deck de entrada"},
    "raw.output": {Language.ENGLISH: "Output", Language.SPANISH: "Salida"},
    "site_ground.title": {
        Language.ENGLISH: "Site ground — cliff / second medium",
        Language.SPANISH: "Suelo del sitio — acantilado / segundo medio",
    },
    "site_ground.enabled": {
        Language.ENGLISH: "Use a second-medium / cliff profile",
        Language.SPANISH: "Usar un perfil de segundo medio / acantilado",
    },
    "site_ground.permittivity": {
        Language.ENGLISH: "Second-medium relative permittivity",
        Language.SPANISH: "Permitividad relativa del segundo medio",
    },
    "site_ground.conductivity": {
        Language.ENGLISH: "Second-medium conductivity",
        Language.SPANISH: "Conductividad del segundo medio",
    },
    "site_ground.edge_shape": {
        Language.ENGLISH: "Edge shape",
        Language.SPANISH: "Forma del borde",
    },
    "site_ground.linear": {
        Language.ENGLISH: "Straight edge (parallel to Y, along +X)",
        Language.SPANISH: "Borde recto (paralelo a Y, sobre +X)",
    },
    "site_ground.circular": {
        Language.ENGLISH: "Circular edge centered at the antenna",
        Language.SPANISH: "Borde circular centrado en la antena",
    },
    "site_ground.edge_distance": {
        Language.ENGLISH: "Edge distance",
        Language.SPANISH: "Distancia al borde",
    },
    "site_ground.edge_height": {
        Language.ENGLISH: "Second medium below the first",
        Language.SPANISH: "Segundo medio por debajo del primero",
    },
    "site_ground.label": {
        Language.ENGLISH: "Label",
        Language.SPANISH: "Etiqueta",
    },
    "site_ground.notes": {
        Language.ENGLISH: "Notes",
        Language.SPANISH: "Notas",
    },
    "site_ground.hint": {
        Language.ENGLISH: "The second medium changes far-field patterns only. Antenna impedance, currents, and SWR remain those of the design's first-medium ground. This is a single straight or circular edge, not full terrain.",
        Language.SPANISH: "El segundo medio solo cambia el patrón de campo lejano. La impedancia, las corrientes y la ROE siguen siendo las del primer medio del diseño. Es un solo borde recto o circular, no terreno completo.",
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
    "status.site_ground_updated": {
        Language.ENGLISH: "Site ground updated.",
        Language.SPANISH: "Suelo del sitio actualizado.",
    },
    "dialog.open_title": {
        Language.ENGLISH: "Open AntennaDesk project",
        Language.SPANISH: "Abrir proyecto AntennaDesk",
    },
    "dialog.open_design_only": {
        Language.ENGLISH: "The project cannot be opened with its simulation runs ({message}). Open the design only and discard the saved runs?",
        Language.SPANISH: "El proyecto no se puede abrir con sus corridas de simulación ({message}). ¿Abrir solo el diseño y descartar las corridas guardadas?",
    },
    "dialog.recovery_title": {
        Language.ENGLISH: "Recover unsaved project",
        Language.SPANISH: "Recuperar proyecto sin guardar",
    },
    "dialog.recovery_message": {
        Language.ENGLISH: (
            "AntennaDesk found an autosave for {name}. Recover it? "
            "Choose No to discard the recovery copy."
        ),
        Language.SPANISH: (
            "AntennaDesk encontró un autoguardado de {name}. ¿Recuperarlo? "
            "Elegí No para descartar la copia de recuperación."
        ),
    },
    "dialog.recovery_corrupt": {
        Language.ENGLISH: ("The autosave recovery file is corrupt or unreadable. It was removed."),
        Language.SPANISH: (
            "El archivo de recuperación está corrupto o no se puede leer. Se eliminó."
        ),
    },
    "recovery.untitled": {
        Language.ENGLISH: "an untitled project",
        Language.SPANISH: "un proyecto sin título",
    },
    "dialog.save_title": {
        Language.ENGLISH: "Save AntennaDesk project",
        Language.SPANISH: "Guardar proyecto AntennaDesk",
    },
    "dialog.project_filter": {
        Language.ENGLISH: "AntennaDesk project (*.antennadesk);;All files (*)",
        Language.SPANISH: "Proyecto AntennaDesk (*.antennadesk);;Todos los archivos (*)",
    },
    "dialog.project_bundle_filter": {
        Language.ENGLISH: "AntennaDesk project bundle (*.antennadesk-bundle);;All files (*)",
        Language.SPANISH: (
            "Bundle de proyecto AntennaDesk (*.antennadesk-bundle);;Todos los archivos (*)"
        ),
    },
    "dialog.export_bundle_title": {
        Language.ENGLISH: "Export project bundle",
        Language.SPANISH: "Exportar bundle del proyecto",
    },
    "dialog.import_bundle_title": {
        Language.ENGLISH: "Import project bundle",
        Language.SPANISH: "Importar bundle del proyecto",
    },
    "dialog.import_bundle_destination": {
        Language.ENGLISH: "Choose the destination folder",
        Language.SPANISH: "Elegí la carpeta de destino",
    },
    "dialog.bundle_missing_title": {
        Language.ENGLISH: "Project bundle images",
        Language.SPANISH: "Imágenes del bundle del proyecto",
    },
    "dialog.bundle_missing": {
        Language.ENGLISH: (
            "The project has {count} image reference(s) that are not available locally. "
            "They remain in the project:\n{assets}"
        ),
        Language.SPANISH: (
            "El proyecto tiene {count} referencia(s) de imagen que no están disponibles "
            "localmente. Permanecen en el proyecto:\n{assets}"
        ),
    },
    "dialog.all_files": {
        Language.ENGLISH: "All files (*)",
        Language.SPANISH: "Todos los archivos (*)",
    },
    "dialog.solver_title": {
        Language.ENGLISH: "Select nec2c executable",
        Language.SPANISH: "Seleccionar el ejecutable nec2c",
    },
    "dialog.save_changes": {
        Language.ENGLISH: "Save changes before continuing?",
        Language.SPANISH: "¿Guardar los cambios antes de continuar?",
    },
    "error.not_custom": {
        Language.ENGLISH: "This design is not a custom-wire antenna.",
        Language.SPANISH: "Este diseño no es una antena de hilos personalizada.",
    },
    "error.validation_field": {
        Language.ENGLISH: "Check the value of {field}.",
        Language.SPANISH: "Revisá el valor de {field}.",
    },
    "error.validation_generic": {
        Language.ENGLISH: (
            "The entered values are not valid for this antenna. Check the fields and the geometry."
        ),
        Language.SPANISH: (
            "Los valores ingresados no son válidos para esta antena. "
            "Revisá los campos y la geometría."
        ),
    },
    "error.invalid_design": {
        Language.ENGLISH: "Invalid design: {message}",
        Language.SPANISH: "Diseño inválido: {message}",
    },
    "error.open": {
        Language.ENGLISH: "Could not open project: {message}",
        Language.SPANISH: "No se pudo abrir el proyecto: {message}",
    },
    "error.read_run": {
        Language.ENGLISH: "Could not read the saved simulation run: {message}",
        Language.SPANISH: "No se pudo leer la corrida de simulación guardada: {message}",
    },
    "error.file_missing": {
        Language.ENGLISH: "file not found: {name}",
        Language.SPANISH: "archivo no encontrado: {name}",
    },
    "error.save": {
        Language.ENGLISH: "Could not save project: {message}",
        Language.SPANISH: "No se pudo guardar el proyecto: {message}",
    },
    "error.export_bundle": {
        Language.ENGLISH: "Could not export the project bundle: {message}",
        Language.SPANISH: "No se pudo exportar el bundle del proyecto: {message}",
    },
    "error.import_bundle": {
        Language.ENGLISH: "Could not import the project bundle: {message}",
        Language.SPANISH: "No se pudo importar el bundle del proyecto: {message}",
    },
    "error.bundle_no_designs": {
        Language.ENGLISH: "The bundle project has no designs.",
        Language.SPANISH: "El proyecto del bundle no tiene diseños.",
    },
    "error.no_project": {
        Language.ENGLISH: "No project is open.",
        Language.SPANISH: "No hay ningún proyecto abierto.",
    },
    "error.solver": {
        Language.ENGLISH: "The solver is not configured. Locate nec2c or set NEC2C.",
        Language.SPANISH: "El motor no está configurado. Ubicá nec2c o definí NEC2C.",
    },
    "error.simulation": {
        Language.ENGLISH: "Simulation failed: {message}",
        Language.SPANISH: "Simulación fallida: {message}",
    },
    "error.solver_start": {
        Language.ENGLISH: "The selected executable could not be started: {message}",
        Language.SPANISH: "No se pudo iniciar el ejecutable seleccionado: {message}",
    },
    "dialog.close_simulation": {
        Language.ENGLISH: "Cancel the running simulation before closing the window.",
        Language.SPANISH: "Cancelá la simulación en curso antes de cerrar la ventana.",
    },
    "unit.m": {Language.ENGLISH: "m", Language.SPANISH: "m"},
    "unit.ft": {Language.ENGLISH: "ft", Language.SPANISH: "ft"},
    "unit.mm": {Language.ENGLISH: "mm", Language.SPANISH: "mm"},
    "unit.cm": {Language.ENGLISH: "cm", Language.SPANISH: "cm"},
    "unit.in": {Language.ENGLISH: "in", Language.SPANISH: "in"},
    "catalog.quagi": {
        Language.ENGLISH: "Quagi",
        Language.SPANISH: "Quagi",
    },
    "catalog.quagi.description": {
        Language.ENGLISH: (
            "Hybrid VHF/UHF beam with square loop reflector and driven elements "
            "plus linear directors on a nonconductive boom."
        ),
        Language.SPANISH: (
            "Haz híbrido de VHF/UHF con lazos cuadrados de reflector y excitado, "
            "más directores lineales sobre un boom no conductor."
        ),
    },
    "catalog.evidence.quagi": {
        Language.ENGLISH: (
            "N6NB measured 8/15-element gain references and published Cebik/ARRL "
            "geometries; edited or scaled geometry is a starting point"
        ),
        Language.SPANISH: (
            "Referencias medidas de ganancia de 8/15 elementos de N6NB y geometrías "
            "publicadas de Cebik/ARRL; la geometría editada o escalada es un punto de partida"
        ),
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
    "estimator.assumption.quagi_published_radii": {
        Language.ENGLISH: "conductor radii stay at the published reference values; longitudinal dimensions scale with frequency",
        Language.SPANISH: "los radios de los conductores mantienen los valores publicados; las dimensiones longitudinales escalan con la frecuencia",
    },
    "estimator.warning.quagi_out_of_range": {
        Language.ENGLISH: "outside the published 2 m and 70 cm anchors; scaled geometry is heuristic",
        Language.SPANISH: "fuera de las referencias publicadas de 2 m y 70 cm; la geometría escalada es heurística",
    },
    "optimize.constraint.quagi_ground_clearance": {
        Language.ENGLISH: "The Quagi loops or vertical directors would extend below ground; increase the boom height.",
        Language.SPANISH: "Los lazos o directores verticales del Quagi quedarían bajo el suelo; aumentá la altura del boom.",
    },
    "catalog.zl_special": {
        Language.ENGLISH: "ZL Special",
        Language.SPANISH: "ZL Special",
    },
    "catalog.zl_special.description": {
        Language.ENGLISH: (
            "Two-element phased beam with a single phase line and half twist; "
            "Cebik 10 m reference with editable Z0, VF, and length."
        ),
        Language.SPANISH: (
            "Haz fasificado de dos elementos con una línea de fase y media torsión; "
            "referencia Cebik de 10 m con Z0, VF y largo editables."
        ),
    },
    "catalog.hb9cv": {
        Language.ENGLISH: "HB9CV",
        Language.SPANISH: "HB9CV",
    },
    "catalog.hb9cv.description": {
        Language.ENGLISH: (
            "Two-element phased beam with published HB9CV geometry and an ideal "
            "source pair; gamma/Tee and capacitor matching are not modeled."
        ),
        Language.SPANISH: (
            "Haz fasificado de dos elementos con geometría HB9CV publicada y un par "
            "de fuentes ideales; la adaptación gamma/T y el capacitor no se modelan."
        ),
    },
    "catalog.evidence.phased_beam": {
        Language.ENGLISH: (
            "Cebik ZL Special/HB9CV models and DK7ZB construction tables; HB9CV "
            "pattern is ideal-source only and the gamma/Tee match is not modeled"
        ),
        Language.SPANISH: (
            "Modelos Cebik ZL Special/HB9CV y tablas de construcción DK7ZB; el "
            "patrón HB9CV es solo con fuentes ideales y la adaptación gamma/T no "
            "está modelada"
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
    "source.cebik.zl_special.phase3": {
        Language.ENGLISH: "Cebik, W4RNL — The Limits of a Single Phase Line: The ZL-Special (2002)",
        Language.SPANISH: "Cebik, W4RNL — Los límites de una línea de fase única: el ZL-Special (2002)",
    },
    "source.dk7zb.hb9cv.fa_12_97": {
        Language.ENGLISH: "DK7ZB — HB9CV antennas for 2 m, 6 m and 10 m (Funkamateur 12/97)",
        Language.SPANISH: "DK7ZB — Antenas HB9CV para 2 m, 6 m y 10 m (Funkamateur 12/97)",
    },
    "estimator.assumption.phased_beam_published_radius": {
        Language.ENGLISH: "conductor radius stays at the published reference value; longitudinal dimensions scale with frequency",
        Language.SPANISH: "el radio del conductor mantiene el valor publicado; las dimensiones longitudinales escalan con la frecuencia",
    },
    "estimator.warning.phased_beam_out_of_range": {
        Language.ENGLISH: "outside the published 10 m, 6 m and 2 m anchors; scaled ZL Special geometry is heuristic",
        Language.SPANISH: "fuera de las referencias publicadas de 10 m, 6 m y 2 m; la geometría ZL Special escalada es heurística",
    },
    "estimator.warning.hb9cv_match_not_modeled": {
        Language.ENGLISH: "HB9CV gamma/Tee and capacitor matching are not modeled; ideal-source pattern is a starting point",
        Language.SPANISH: "la adaptación gamma/T y el capacitor HB9CV no están modelados; el patrón con fuentes ideales es un punto de partida",
    },
    "optimize.unavailable.hb9cv_match": {
        Language.ENGLISH: "HB9CV gamma/Tee and capacitor matching are not modeled; only the ZL Special optimizer is available.",
        Language.SPANISH: "La adaptación gamma/T y el capacitor HB9CV no están modelados; solo está disponible el optimizador ZL Special.",
    },
    "optimize.unavailable.yagi_gamma": {
        Language.ENGLISH: (
            "Full-wave gamma matching is experimental and requires MoMWire; its "
            "optimizer is not available yet. The equivalent matching network "
            "remains the default product path."
        ),
        Language.SPANISH: (
            "El adaptador gamma de onda completa es experimental y requiere "
            "MoMWire; su optimizador aún no está disponible. La red de adaptación "
            "equivalente sigue siendo el camino predeterminado del producto."
        ),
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
    "catalog.k9ay": {
        Language.ENGLISH: "K9AY",
        Language.SPANISH: "K9AY",
    },
    "catalog.k9ay.description": {
        Language.ENGLISH: "Grounded terminated receiving loop with a 9:1 transformer and 390/560/470 \u03a9 termination; QST 1997 geometry.",
        Language.SPANISH: "Lazo receptor terminado con tierra, transformador 9:1 y terminaci\u00f3n de 390/560/470 \u03a9; geometr\u00eda QST 1997.",
    },
    "catalog.flag": {
        Language.ENGLISH: "Flag",
        Language.SPANISH: "Flag",
    },
    "catalog.flag.description": {
        Language.ENGLISH: "Ground-independent rectangular 29 x 14 ft receiving loop with a 16:1 transformer and ~900 \u03a9 termination.",
        Language.SPANISH: "Lazo receptor rectangular independiente de tierra de 29 x 14 ft con transformador 16:1 y terminaci\u00f3n de ~900 \u03a9.",
    },
    "catalog.pennant": {
        Language.ENGLISH: "Pennant",
        Language.SPANISH: "Pennant",
    },
    "catalog.pennant.description": {
        Language.ENGLISH: "Ground-independent triangular receiving loop with a 14 ft vertical side, 29 ft 10 in sloping sides, and apex termination.",
        Language.SPANISH: "Lazo receptor triangular independiente de tierra con lado vertical de 14 ft, lados inclinados de 29 ft 10 in y terminaci\u00f3n en el v\u00e9rtice.",
    },
    "catalog.evidence.terminated_loop": {
        Language.ENGLISH: "QST 1997 K9AY geometry and modeled RDF; K6SE/WA1ION Flag/Pennant geometry and field nulls; ground/hardware limitations are explicit",
        Language.SPANISH: "Geometr\u00eda K9AY QST 1997 y RDF modelada; geometr\u00eda y nulos de campo Flag/Pennant de K6SE/WA1ION; las limitaciones de suelo y herrajes son expl\u00edcitas",
    },
    "band.note.terminated_loop": {
        Language.ENGLISH: "Receive loop; verify the termination and ground model for the current band.",
        Language.SPANISH: "Lazo receptor; verific\u00e1 la terminaci\u00f3n y el modelo de suelo para la banda actual.",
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
    "estimator.assumption.terminated_loop_broadband": {
        Language.ENGLISH: "published K9AY/Flag/Pennant dimensions are retained across 1.8-4.0 MHz; receiving loops are broadband",
        Language.SPANISH: "las dimensiones publicadas K9AY/Flag/Pennant se retienen entre 1,8 y 4,0 MHz; los lazos receptores son de banda ancha",
    },
    "estimator.assumption.terminated_loop_published_radius": {
        Language.ENGLISH: "conductor radius stays at the published or standard wire default; transformer and termination are ideal",
        Language.SPANISH: "el radio del conductor mantiene el valor publicado o est\u00e1ndar; el transformador y la terminaci\u00f3n son ideales",
    },
    "estimator.warning.terminated_loop_out_of_range": {
        Language.ENGLISH: "outside the published 1.8-4.0 MHz receiving-loop reference range; scaled geometry is heuristic",
        Language.SPANISH: "fuera del rango de referencia publicado de 1,8-4,0 MHz para lazos receptores; la geometr\u00eda escalada es heur\u00edstica",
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
    "catalog.trapped_vertical": {
        Language.ENGLISH: "Trapped vertical",
        Language.SPANISH: "Vertical con trampas",
    },
    "catalog.trapped_vertical.description": {
        Language.ENGLISH: "Generic 2-4 band vertical with ideal parallel LC traps, radial screen, and optional top hat/base loading coil; no commercial base matching.",
        Language.SPANISH: "Vertical genérica de 2-4 bandas con trampas LC paralelas ideales, pantalla de radiales y sombrero/bobina de carga opcionales; sin adaptación comercial de base.",
    },
    "catalog.evidence.trapped_vertical": {
        Language.ENGLISH: "Published I3RKE 40/20 m and Antentop/K2GU 4B-W3DZZ geometry and R/X trends; ideal traps, no base matching; gain/pattern/trap loss not claimed",
        Language.SPANISH: "Geometría y tendencias R/X publicadas de I3RKE 40/20 m y Antentop/K2GU 4B-W3DZZ; trampas ideales, sin adaptación de base; no se declara ganancia/patrón/pérdida de trampa",
    },
    "band.note.trapped_vertical": {
        Language.ENGLISH: "Trapped vertical bands; verify per-band resonance, SWR, and the ground/radial model.",
        Language.SPANISH: "Bandas de vertical con trampas; verificá resonancia, ROE y modelo de suelo/radiales por banda.",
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
    "source.i3rke.trapped_vertical.arivv_2020": {
        Language.ENGLISH: "I3RKE — Antenna verticale bi-banda (20/40 m) trappolata (ARI Vittorio Veneto, 2020)",
        Language.SPANISH: "I3RKE — Antena vertical bi-banda (20/40 m) con trampas (ARI Vittorio Veneto, 2020)",
    },
    "source.k2gu.w3dzz.antentop_006_2004": {
        Language.ENGLISH: "K2GU / 4B-W3DZZ — Antentop #006 (2004), Figure 5 and MMANA tables",
        Language.SPANISH: "K2GU / 4B-W3DZZ — Antentop #006 (2004), Figura 5 y tablas MMANA",
    },
    "estimator.assumption.trapped_vertical_published_anchor": {
        Language.ENGLISH: "published anchor geometry and printed trap L/C are retained for the exact 40/20 m or 40/20/15/10 m band set",
        Language.SPANISH: "se retienen la geometría del anclaje publicado y los valores L/C impresos para el conjunto exacto de bandas 40/20 m o 40/20/15/10 m",
    },
    "estimator.assumption.trapped_vertical_ideal_traps": {
        Language.ENGLISH: "parallel LC traps are ideal; trap Q/loss and commercial base matching are not modeled",
        Language.SPANISH: "las trampas LC paralelas son ideales; no se modelan Q/pérdida de trampa ni adaptación comercial de base",
    },
    "estimator.assumption.trapped_vertical_heuristic": {
        Language.ENGLISH: "no exact anchor exists for this band combination; quarter-wave base section, anchor L/C ratio, and quarter-wave per-band radials are heuristic starting points",
        Language.SPANISH: "no existe un anclaje exacto para esta combinación de bandas; sección de base de cuarto de onda, relación L/C del anclaje y radiales de cuarto de onda por banda son puntos de partida heurísticos",
    },
    "estimator.warning.trapped_vertical_base_match": {
        Language.ENGLISH: "base matching and trap loss are not modeled; verify per-band SWR with the solver",
        Language.SPANISH: "no se modelan la adaptación de base ni la pérdida de trampa; verificá la ROE por banda con el solver",
    },
    "estimator.warning.trapped_vertical_no_exact_anchor": {
        Language.ENGLISH: "no exact published anchor exists for this band combination; geometry and trap values are heuristic",
        Language.SPANISH: "no existe un anclaje publicado exacto para esta combinación de bandas; geometría y valores de trampa son heurísticos",
    },
    "estimator.warning.trapped_vertical_15_10_mismatch": {
        Language.ENGLISH: "4B-W3DZZ is poorly matched on 15/10 m and needs an ATU in the source; do not treat 15/10 m SWR as a match target",
        Language.SPANISH: "el 4B-W3DZZ está mal adaptado en 15/10 m y requiere ATU en la fuente; no trates la ROE de 15/10 m como objetivo de adaptación",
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
    "catalog.eggbeater": {
        Language.ENGLISH: "Eggbeater / Turnstile",
        Language.SPANISH: "Eggbeater / Turnstile",
    },
    "catalog.eggbeater.description": {
        Language.ENGLISH: "Two crossed full-wave loops (eggbeater) or crossed dipoles (turnstile) with an ideal 90° feed and optional radial reflector; proprietary commercial harness not modeled.",
        Language.SPANISH: "Dos lazos de onda completa cruzados (eggbeater) o dipolos cruzados (turnstile) con alimentación ideal de 90° y reflector radial opcional; no se modela el arnés comercial propietario.",
    },
    "catalog.evidence.eggbeater": {
        Language.ENGLISH: "M2 EB-432/RK70CM and EB-144/RK2M geometry and independent 70 cm Antenna Test Lab CP/AR/gain measurement; Cebik 50.5 MHz turnstile model; ideal harness, derivative 2 m loop length, and heuristic 2 m/70 cm turnstile starting dimensions",
        Language.SPANISH: "Geometría M2 EB-432/RK70CM y EB-144/RK2M y medición independiente Antenna Test Lab de 70 cm de polarización circular/AR/ganancia; modelo turnstile Cebik de 50,5 MHz; arnés ideal, largo derivado del lazo de 2 m y dimensiones iniciales heurísticas de turnstile en 2 m/70 cm",
    },
    "band.note.eggbeater": {
        Language.ENGLISH: "Eggbeater/turnstile band; verify skyward circular polarization, axial ratio, and horizon pattern with the documented feed and ground model.",
        Language.SPANISH: "Banda de eggbeater/turnstile; verificá polarización circular cenital, relación axial y patrón de horizonte con el modelo de alimentación y suelo documentado.",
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
    "estimator.assumption.eggbeater_ideal_feed": {
        Language.ENGLISH: "the canonical model uses an ideal 90° quadrature feed; the proprietary balun/phasing harness and its loss are not modeled",
        Language.SPANISH: "el modelo canónico usa una alimentación ideal en cuadratura de 90°; no se modelan el arnés/balun propietario ni sus pérdidas",
    },
    "estimator.assumption.eggbeater_published_anchor": {
        Language.ENGLISH: "M2 EB-432/RK70CM published 70 cm anchor geometry (29-1/8 in loops, 8 x 9 in reflector, 1/8-wave spacing) retained in the 420-450 MHz neighborhood",
        Language.SPANISH: "se retiene la geometría publicada del anclaje M2 EB-432/RK70CM de 70 cm (lazos de 29-1/8 in, reflector de 8 x 9 in, separación de 1/8 de onda) en la vecindad de 420-450 MHz",
    },
    "estimator.assumption.eggbeater_2m_derived": {
        Language.ENGLISH: "M2 EB-144/RK2M published 28 in width is treated as loop diameter and converted to circumference; the manual omits the loop cut length",
        Language.SPANISH: "el ancho publicado de 28 in del M2 EB-144/RK2M se trata como diámetro del lazo y se convierte a circunferencia; el manual omite el largo de corte del lazo",
    },
    "estimator.assumption.eggbeater_heuristic": {
        Language.ENGLISH: "no exact published anchor exists at this frequency; the nearest M2 geometry is frequency-scaled as a starting point",
        Language.SPANISH: "no existe un anclaje publicado exacto a esta frecuencia; la geometría M2 más cercana se escala en frecuencia como punto de partida",
    },
    "estimator.assumption.eggbeater_turnstile_published": {
        Language.ENGLISH: "Cebik 50.5 MHz turnstile model geometry, 70 Ω quarter-wave phase line, 0.005 λ crossing separation, and 1 λ height are retained",
        Language.SPANISH: "se retienen la geometría del modelo turnstile Cebik de 50,5 MHz, la línea de fase de 70 Ω y cuarto de onda, la separación de cruce de 0,005 λ y la altura de 1 λ",
    },
    "estimator.assumption.eggbeater_turnstile_heuristic": {
        Language.SPANISH: "las dimensiones iniciales del turnstile se derivan de las fracciones eléctricas de Cebik; no hay tabla de corte publicada para 2 m/70 cm",
        Language.ENGLISH: "turnstile starting dimensions are derived from Cebik electrical fractions; no published 2 m/70 cm cut table exists",
    },
    "estimator.warning.eggbeater_ideal_harness": {
        Language.ENGLISH: "ideal quadrature feed: proprietary commercial balun/phasing loss and balance are not modeled; no satellite-link guarantee",
        Language.SPANISH: "alimentación ideal en cuadratura: no se modelan pérdidas ni balance del balun/arnés comercial propietario; sin garantía de enlace satelital",
    },
    "estimator.warning.eggbeater_2m_derived": {
        Language.ENGLISH: "the 2 m EB-144 loop circumference is derived from the published 28 in width; the manual does not print the loop cut length",
        Language.SPANISH: "la circunferencia del lazo EB-144 de 2 m se deriva del ancho publicado de 28 in; el manual no imprime el largo de corte del lazo",
    },
    "estimator.warning.eggbeater_no_exact_anchor": {
        Language.ENGLISH: "no exact published anchor exists at this frequency; geometry is a frequency-scaled starting point, not an accuracy claim",
        Language.SPANISH: "no existe un anclaje publicado exacto a esta frecuencia; la geometría es un punto de partida escalado en frecuencia, no una afirmación de exactitud",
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


class Translator:
    def __init__(self, language: Language = Language.ENGLISH) -> None:
        self._language = language

    @property
    def language(self) -> Language:
        return self._language

    def set_language(self, language: Language) -> None:
        self._language = language

    def t(self, key: str, **values: object) -> str:
        template = _TRANSLATIONS.get(key, {}).get(self._language)
        if template is None:
            return key
        return template.format(**values)

    def t_plural(self, key: str, count: int, **values: object) -> str:
        """Translate a count-bearing string with singular/plural variants.

        The catalog stores ``<key>.one`` for exactly one item and
        ``<key>.other`` for zero or many. A missing variant falls back to the
        unsuffixed key so an older catalog entry never becomes a raw key.
        """

        suffix = "one" if count == 1 else "other"
        lookup = f"{key}.{suffix}"
        template = _TRANSLATIONS.get(lookup, {}).get(self._language)
        if template is None:
            template = _TRANSLATIONS.get(key, {}).get(self._language)
        if template is None:
            return key
        return template.format(count=count, **values)

    def optional(self, key: str) -> str | None:
        """Return the translated text for ``key``, or ``None`` when absent.

        Unlike :meth:`t`, this never returns the raw key. It is used by
        optional UI help, where a missing translation must leave the widget
        without a tooltip instead of showing an internal identifier.
        """

        return _TRANSLATIONS.get(key, {}).get(self._language)

    def report(self, text: str, /, **values: object) -> str:
        """Translate an English report label, template, or value.

        Reporting modules stay Qt-free and English-first.  They call this
        callback only when the UI asks for another language.  Unknown strings
        fall back to the English source, and named placeholders are formatted
        after translation so each language can reorder them.
        """

        if self._language is Language.SPANISH and text.startswith("diagnostic."):
            diagnostic = _TRANSLATIONS.get(text, {}).get(self._language)
            if diagnostic is not None:
                return diagnostic.format(**values) if values else diagnostic
        if self._language is Language.SPANISH and text.startswith("evidence."):
            parts = text.split(".", 2)
            if len(parts) == 3:
                translated = EVIDENCE_SPANISH.get(parts[1], {}).get(parts[2])
                if translated is not None:
                    return translated.format(**values) if values else translated
        template = text if self._language is Language.ENGLISH else REPORT_SPANISH.get(text, text)
        return template.format(**values) if values else template
