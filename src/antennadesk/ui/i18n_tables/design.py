# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Translation table: Catalog, reference, installation, feed, and construction translations."""

from __future__ import annotations

from ..language import Language

TRANSLATIONS: dict[str, dict[Language, str]] = {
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
        Language.ENGLISH: (
            "Reference-backed NBS preset; edited geometry and gamma are experimental "
            "(gamma evidence B/C, no measured reference)"
        ),
        Language.SPANISH: (
            "Preset NBS con referencia; la geometría editada y gamma son "
            "experimentales (evidencia gamma B/C, sin referencia medida)"
        ),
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
    "feed_matching.design_network_value": {
        Language.ENGLISH: "{network} ({status})",
        Language.SPANISH: "{network} ({status})",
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
    "estimator.assumption.quagi_published_radii": {
        Language.ENGLISH: "conductor radii stay at the published reference values; longitudinal dimensions scale with frequency",
        Language.SPANISH: "los radios de los conductores mantienen los valores publicados; las dimensiones longitudinales escalan con la frecuencia",
    },
    "estimator.warning.quagi_out_of_range": {
        Language.ENGLISH: "outside the published 2 m and 70 cm anchors; scaled geometry is heuristic",
        Language.SPANISH: "fuera de las referencias publicadas de 2 m y 70 cm; la geometría escalada es heurística",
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
}
