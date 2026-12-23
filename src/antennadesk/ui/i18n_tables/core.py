# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Translation table: Core shell, actions, dialogs, status, and shared field translations."""

from __future__ import annotations

from ..language import Language

TRANSLATIONS: dict[str, dict[Language, str]] = {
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
    "action.new": {Language.ENGLISH: "New Antenna...", Language.SPANISH: "Nueva antena..."},
    "status.reference_opened": {
        Language.ENGLISH: "Reference design opened.",
        Language.SPANISH: "Diseño de referencia abierto.",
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
    "panel.results": {Language.ENGLISH: "Results", Language.SPANISH: "Resultados"},
    "field.project_name": {
        Language.ENGLISH: "Project name",
        Language.SPANISH: "Nombre del proyecto",
    },
    "field.frequency": {Language.ENGLISH: "Frequency (MHz)", Language.SPANISH: "Frecuencia (MHz)"},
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
    "field.reference_impedance": {
        Language.ENGLISH: "Reference impedance (Ω)",
        Language.SPANISH: "Impedancia de referencia (Ω)",
    },
    "action.feed_connection": {
        Language.ENGLISH: "Feed Connection Detail...",
        Language.SPANISH: "Detalle de conexión de alimentación...",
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
    "tab.diagnostics": {Language.ENGLISH: "Diagnostics", Language.SPANISH: "Diagnósticos"},
    "tab.raw": {Language.ENGLISH: "Raw data", Language.SPANISH: "Datos crudos"},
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
    "table.swr_target": {
        Language.ENGLISH: "SWR (target)",
        Language.SPANISH: "ROE (objetivo)",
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
    "action.edit_port_matching": {
        Language.ENGLISH: "Edit {port} matching...",
        Language.SPANISH: "Editar adaptación {port}...",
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
    "action.live_tuning": {
        Language.ENGLISH: "Live Tuning...",
        Language.SPANISH: "Ajuste en vivo...",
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
    "action.tuner_match": {
        Language.ENGLISH: "Tuner Matchability...",
        Language.SPANISH: "Compatibilidad del sintonizador...",
    },
    "severity.info": {Language.ENGLISH: "Info", Language.SPANISH: "Información"},
    "severity.warning": {Language.ENGLISH: "Warning", Language.SPANISH: "Advertencia"},
    "severity.error": {Language.ENGLISH: "Error", Language.SPANISH: "Error"},
    "status_value.completed": {Language.ENGLISH: "completed", Language.SPANISH: "completada"},
    "status_value.cancelled": {Language.ENGLISH: "cancelled", Language.SPANISH: "cancelada"},
    "status_value.partial": {Language.ENGLISH: "partial", Language.SPANISH: "parcial"},
    "status_value.error": {Language.ENGLISH: "error", Language.SPANISH: "error"},
    "raw.input": {Language.ENGLISH: "Input deck", Language.SPANISH: "Deck de entrada"},
    "raw.output": {Language.ENGLISH: "Output", Language.SPANISH: "Salida"},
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
}
