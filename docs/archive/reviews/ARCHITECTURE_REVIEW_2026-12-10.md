# Revisión de arquitectura — AntennaDesk

**Fecha:** 2026-12-10
**Alcance:** revisión completa de solo lectura. No se modificó código, configuración ni datos; no se ejecutó la suite ni benchmarks.
**Aplicación:** AntennaDesk, aplicación de escritorio local-first para diseño, simulación y construcción de antenas de radioaficionado.
**Stack:** Python 3.11+, PySide6 6.9.2–<6.12, PyQtGraph, Pydantic v2, ezdxf; NEC-2 (`nec2c`) como solver por defecto y MoMWire opcional/experimental.

---

## 1. Resumen ejecutivo

- **No es un amasijo: es un monolito ordenado.** La dirección de dependencias se cumple, los puertos/adaptadores son reales y están protegidos por tests (`tests/unit/test_architecture_boundaries.py:119`). No encontré ciclos de importación evidentes a nivel de módulo.
- **La fortaleza principal es el núcleo:** dominio inmutable, persistencia atómica y validada, solver aislado, 5.451 tests reportados y umbrales de cobertura por capa (`docs/STATUS.md:117`, `.github/workflows/ci.yml:461`).
- **El coste principal está en la UI.** La UI concentra 90.472 de las 150.794 líneas de `src/` (60%). `MainWindow` tiene 8.383 líneas y 277 métodos; `ResultsView` tiene 3.439 líneas y 113 métodos.
- **Añadir una familia es caro.** El conocimiento de cada familia está replicado en cadenas `isinstance` de dominio, schema, UI, geometría y reporting. `_apply_fields` solo tiene 610 líneas y 17 ramas que repiten casi el mismo flujo.
- **Hay fórmulas duplicadas fuera de su dueño natural:** SWR/reflexión, resonancia LC, reactancia inductiva e impedancia de rama Wilkinson. Hoy los valores coinciden, pero una corrección puede divergir.
- **La documentación es abundante pero ya tiene deriva:** `docs/ARCHITECTURE.md:427` dice container 1/schema 77 y `:444` dice container 2/schema 78; `:475` afirma que el proyecto "no se ha publicado" cuando 0.20.0 está publicado. `docs/ROADMAP.md:3` sigue en 0.19.0 y PF3 "planned".
- **Veredicto:** arquitectura apta para seguir evolucionando sin reescritura. La prioridad no es añadir capas, sino **consolidar los puntos de despacho por familia, centralizar fórmulas y corregir la documentación de estado**.

---

## 2. Veredicto y scorecard

**Veredicto:** monolito ordenado con dos puntos calientes claros (`MainWindow`/`ResultsView`) y una deuda sistémica de despacho por familia. No hay evidencia para justificar una reescritura ni para introducir DDD, CQRS o microservicios. El riesgo real es el coste de cambio y la deriva documental, no la falta de capas.

| Dimensión | Nota | Justificación breve |
|---|---:|---|
| Alineación con el propósito | **5/5** | La app cumple lo que promete el README, con limitaciones declaradas y trazabilidad de evidencia. |
| Claridad de límites | **4/5** | Puertos/adaptadores reales y testeados; pequeñas fugas: fórmulas en UI/reporting y UI que conoce 31 tipos de parámetros. |
| Cohesión | **3/5** | `MainWindow`, `ResultsView`, `design_summary_rows` y `render_construction_sheet` concentran demasiadas responsabilidades. |
| Acoplamiento | **4/5** | Dirección de dependencias limpia; `main_window.py` importa 93 símbolos de dominio/aplicación, señal de acoplamiento de presentación. |
| Duplicidad | **3/5** | Despacho por familia y fórmulas replicadas; parte es deliberada, parte es accidental. |
| Testabilidad y robustez | **4/5** | Robustez alta: persistencia, solver y workers muy cubiertos. Testabilidad lastrada por funciones gigantes y falta de matriz exhaustiva de formularios. |
| Evolutividad | **3/5** | Añadir una familia obliga a tocar muchos archivos; el patrón tabla ya existe en otros módulos y no se aplicó aquí. |
| **Global** | **≈3,7/5** | Suspende en evolutividad, aprueba alto en propósito y robustez. |

---

## 3. Datos faltantes y supuestos

- **[SPEC]** No hay un PRD externo. Tomé como especificación `README.md`, `docs/ARCHITECTURE.md`, `docs/DOMAIN_MODEL.md`, `docs/ROADMAP.md`, los 67 ADR y `AGENTS.md`.
- **[INFERENCIA]** El proyecto parece mantenido por una sola persona (`AUTHORS.md:3`). Si hay más maintainers, el coste de los registros se reparte y la prioridad de H2 baja.
- **[CÓDIGO]** Tamaño medido: 150.794 líneas en `src/`, 96.968 en `tests/`, 431 archivos de código y 427 de test. Esto no es una app "pequeña"; es una app mediana-grande de escritorio.
- **[FALTA INFO]** No ejecuté tests ni benchmarks. Los conteos de tests vienen de `docs/STATUS.md`; el `coverage.xml` local está fechado 2026-11-10 y puede no reflejar el código actual.
- **[FALTA INFO]** No hay datos de uso, telemetría ni feedback de usuarios; no puedo priorizar familias por valor real.
- **[FALTA INFO]** No verifiqué Windows/macOS en runtime; solo leí empaquetado y documentación. El README declara Linux y Windows.
- **[INFERENCIA]** Revisé por muestreo: dominio, aplicación, persistencia, solver, reporting, `MainWindow`, `ResultsView`, optimizador y documentación. No revisé los 429 módulos uno por uno.
- **[FALTA INFO]** No hay presupuesto declarado de rendimiento, arranque o tiempo máximo de test; solo benchmarks puntuales en `docs/`.

---

## 4. Mapa de módulos y flujo principal

```text
UI PySide6 — 90.472 líneas / 188 archivos
  main_window.py 8.383 · dialogs/ 20.780 · widgets/ 25.596
  geometry/ 5.989 · workers/ 1.261 · i18n.py 20.231
        │  use cases + ports
        ▼
Application — 8.461 líneas / 51 archivos
  RunSimulation · OptimizeAntenna · AnalyzeBands · Read/WriteProject
  simulation_specs.py · pattern_planning · project_session
        │  domain values
        ▼
Domain — 33.978 líneas / 143 archivos
  antennas · design · optimization · simulation · projects · measurement
        ▲
        │  adapters implementan puertos
Adapters
  persistence 6.516 · simulation/nec2+momwire 2.846
  reporting 7.430 · importers 945 · presentation 131
```

**Flujo principal:**

```text
Catálogo/editor → AntennaDesignParameters → Project inmutable
→ SimulationSpec (application/simulation_specs.py)
→ TaskRunner (worker) → RunSimulation → AntennaSolver
→ Nec2cSolver / MoMWireSolver → SimulationResult normalizado
→ ResultsView + SimulationRun persistido → Reporting/export
```

**Persistencia:**

```text
Project → ProjectIO → SaveProject → ProjectRepository
→ ProjectContainerRepository → ZIP v2 / schema 78, escritura atómica
```

Los límites están bien definidos: el dominio no importa Qt, Pydantic ni el solver; la UI no importa adaptadores concretos salvo en `ui/app.py`; el solver traduce y normaliza. La excepción es que la UI conoce todos los tipos de parámetros y algunas fórmulas viven fuera del dominio.

---

## 5. Matriz funcionalidad ↔ implementación

| Funcionalidad | Dónde vive | Estado | Evidencia |
|---|---|---|---|
| Catálogo y 31 tipos de diseño | `domain/antennas/*`, `ui/catalog.py`, `ui/dialogs/*` | **Cubierta** | `domain/antennas/design.py:66-99`; `ui/catalog.py:310,518` |
| Simulación NEC-2 y normalización | `application/use_cases/run_simulation.py`, `simulation/nec2/*` | **Cubierta** | `docs/ARCHITECTURE.md:109-130`; `docs/SOLVER_ADAPTER.md` |
| Persistencia ZIP v2 / schema 78 | `persistence/container.py`, `schema.py` | **Cubierta** | `persistence/constants.py:21-23`; `docs/DOMAIN_MODEL.md:1017` |
| Optimizador familiar | `domain/optimization/*`, `application/use_cases/optimize_antenna.py` | **Cubierta**: 28 tipos optimizables, 3 con razón explícita | `domain/optimization/registry.py:112-223`; `tests/unit/optimization/test_registry.py:156` |
| Medidas VNA CSV/.s1p/.s2p | `importers/*`, `domain/measurement.py`, `ui/import_actions.py` | **Cubierta** | `ui/import_actions.py:148`; `README.md:136-138` |
| Reportes y export CSV/HTML/PDF/SVG/DXF | `reporting/*`, `ui/exporters.py` | **Cubierta** | `reporting/construction_sheet.py:334`; `README.md:249-250` |
| Geometría, escena y dimensiones | `ui/geometry/*` | **Cubierta** | `ui/geometry/builder.py:4543`; `docs/GEOMETRY_PRESENTATION.md` |
| i18n, ayuda y unidades | `ui/i18n.py`, `ui/help.py`, `presentation/units.py` | **Cubierta** | `tests/unit/ui/test_i18n.py:540`; `docs/DISPLAY_UNITS_SPEC.md` |
| Empaquetado Linux/Windows | `packaging/*`, `.github/workflows/*` | **Cubierta** | `README.md:74-99`; `docs/RELEASE.md` |
| MoMWire opcional | `simulation/momwire/*`, `ui/app.py` | **Parcial / experimental** | `README.md:18-19`; `docs/MOMWIRE_ADAPTER.md` |
| Optimizador log-periodic, magnetic loop y custom | `domain/optimization/registry.py` | **Ausente con razón explícita** | `registry.py:215-222`; `README.md:326-332` |
| VNA en vivo, terreno completo, firma de binarios | `README.md` Known limitations | **Ausente / documentado** | `README.md:311-314`, `:341-343` |
| `EditDipoleLength` | `application/use_cases/edit_dipole_length.py` | **Implementada sin documentar** | Solo tests y sin consumidor de producción: `tests/acceptance/test_phase1_flow.py:55` |

---

## 6. Hallazgos

| ID | Área | Severidad | Hallazgo | Evidencia | Impacto | Recomendación | Esf. |
|---|---|---|---|---|---|---|---|
| **H1** | UI / `MainWindow` | **Alto** | Ventana principal de 8.383 líneas y 277 métodos; `_apply_fields` ocupa 610 líneas con 17 ramas que repiten el mismo flujo de actualización. | `ui/main_window.py:436`; `:3226-3835`; 17 llamadas a `UpdateDipoleDesign().execute`; `wc -l` y `grep -c '    def '`. | Cualquier cambio de formulario puede requerir editar una cadena enorme; alto riesgo de regresión y de conflicto. | Extraer un registro `tipo de parámetros → getter del formulario` y una única rutina de actualización; añadir un test matriz de los 31 tipos. | **M** |
| **H2** | Dominio / UI / reporting | **Alto** | El conocimiento de cada familia está replicado en varias cadenas `isinstance`: tipo de antena, template id, familia, dimensión primaria, schema, formulario, resumen y escena. | `domain/antennas/design.py:118,194,242`; `domain/antennas/family.py:87,155`; `persistence/schema.py:1859,3266`; `ui/main_window.py:3226`; `ui/geometry/builder.py:3404`; `reporting/design_summary.py:469`. | Añadir una familia obliga a tocar 7+ archivos; si se olvida un despacho aparece un `TypeError` o una UI/reporte incoherente. Es el mayor coste de evolución. | Crear un `FamilyDescriptor` central para los mapeos mecánicos (tipo, `antenna_type`, `template_id`, familia, dimensión primaria, clave de formulario). Migrar por partes, sin big-bang. | **M–L** |
| **H3** | UI / reporting | **Medio** | `ResultsView` y las funciones de reporting son otros "dioses": `ResultsView` 3.439 líneas/113 métodos; `design_summary_rows` 1.298 líneas; `render_construction_sheet` ~1.898 líneas. | `ui/widgets/results_view.py:146`; `reporting/design_summary.py:469-1766`; `reporting/construction_sheet.py:334-2231`. | Difícil testear por unidad, alto coste de merge y de añadir una pestaña o familia. La UI de resultados mezcla impedancia, SWR, Smith, patrón, 3D, corrientes, bandas, medidas y export. | Extraer por "extract-on-touch": tabs de `ResultsView` a widgets/controladores; filas por familia a builders registrados. No reescribir de golpe. | **M–L** |
| **H4** | Dominio / UI / reporting | **Medio** | Fórmulas de ingeniería duplicadas fuera de su dueño: SWR/reflexión, resonancia LC, reactancia inductiva e impedancia de rama Wilkinson. | SWR: `domain/measurement.py:24,45` vs `domain/common/reflection.py:12,27`. LC: `ui/dialogs/loads_dialog.py:257` vs `domain/design/component_calculators.py:79`. Reactancia: `ui/widgets/vertical_form.py:376`, `ui/widgets/endfed_form.py:1138` vs `component_calculators.py:91`. Wilkinson: `ui/widgets/stacked_yagi_form.py:882`, `reporting/design_summary.py:1436`, `reporting/construction_sheet.py:1582,1654`. | Hoy los valores coinciden; una corrección futura puede aplicarse en un sitio y no en los demás. Riesgo bajo de ocurrencia, alto de impacto si toca SWR o LC. | Mover cada fórmula a una única función/propiedad de dominio; UI y reporting solo formatean. Añadir tests de paridad entre rutas. | **S–M** |
| **H5** | Documentación | **Medio** | Deriva y contradicción en las fuentes de verdad: `ARCHITECTURE` dice container 1/schema 77 y "no se ha publicado"; el código y `STATUS` dicen container 2/schema 78 y 0.20.0. `ROADMAP` sigue en 0.19.0/PF3 "planned". | `docs/ARCHITECTURE.md:427`, `:444-447`, `:475`; `docs/ROADMAP.md:3-6`; `docs/STATUS.md:4`; `docs/README.md:10-12`. | Una decisión de migración, release o compatibilidad puede basarse en un dato obsoleto. La documentación es fuente de verdad declarada. | Pasada de verdad documental; añadir al checklist de release la verificación de schema/container/versión en `ARCHITECTURE`, `ROADMAP` y `README`. | **S** |
| **H6** | Documentación / proceso | **Bajo** | `STATUS` y `AUTONOMOUS_BACKLOG` funcionan como historial acumulado: `STATUS` 779 líneas con releases 0.10–0.20; backlog 7.043 líneas con más de 130 líneas marcadas como cerradas. | `docs/STATUS.md` (779 líneas); `docs/AUTONOMOUS_BACKLOG.md` (7.043 líneas); `CHANGELOG.md` (3.235 líneas). | El estado actual es difícil de escanear; el historial duplicado envejece y compite con `CHANGELOG`. | `STATUS` a una pantalla (release actual, schema, próximo paso); mover cerrados a `docs/archive/`; dejar el historial en `CHANGELOG`. | **S** |
| **H7** | Tests | **Bajo** | El test que dice cubrir "todos los tipos de antena" para estimadores solo importa 13 módulos elegidos a mano; no deriva del union de `AntennaDesignParameters`. | `tests/unit/domain/design/test_estimators.py:474-505`; contraste con `tests/unit/optimization/test_registry.py:156`, que sí usa `get_args(AntennaDesignParameters)`. | Una familia nueva puede quedar fuera del registro de estimadores y el test seguir pasando. La cobertura "exhaustiva" no es exhaustiva. | Derivar los tipos del union o de un registro central; añadir un test de cobertura real. | **S** |
| **H8** | Código muerto / ruido | **Bajo** | Restos sin consumidor o sin efecto: `EditDipoleLength` solo lo usan tests; `_REASON_PENDING`/`_REASON_UNSUPPORTED` nunca se retornan; `conductivity_s_per_m * 0.0 + 0.001` es un no-op. | `application/use_cases/edit_dipole_length.py:25`; `domain/optimization/registry.py:82,91,271`; `ui/dialogs/custom_antenna_dialog.py:338`. | Ruido y falsa superficie de API; confunde qué es estable y qué es residual. | Eliminar o documentar como API pública; simplificar el no-op. | **S** |

**No encontré hallazgos críticos** de correctitud, seguridad, pérdida de datos ni corrupción de proyectos. La persistencia tiene validación por entrada, CRC32/SHA-256, límites y escritura atómica; el solver se ejecuta sin shell y con timeout/cancelación.

---

## 7. Solapamientos y duplicidades

| Solapamiento | Archivos | Tipo | Lectura |
|---|---|---|---|
| Metadatos de familia en cadenas `isinstance` | `design.py`, `family.py`, `schema.py`, `main_window.py`, `builder.py`, `design_summary.py` | **Accidental** | Cada cadena es exhaustiva y testeada, pero el mismo conocimiento se mantiene 7 veces. Es el olor principal del proyecto. |
| SWR/coeficiente de reflexión | `domain/measurement.py` vs `domain/common/reflection.py` | **Accidental** | Dos implementaciones matemáticamente equivalentes. Debería quedar una. |
| Resonancia LC | `ui/dialogs/loads_dialog.py:257` vs `component_calculators.py:79` | **Accidental** | La UI calcula una regla de dominio. Debe llamar a la función existente. |
| Reactancia inductiva / Q de bobina | `vertical_form.py:376`, `endfed_form.py:1138` vs `component_calculators.py:91` | **Accidental** | Tres copias de `2πfL`, con unidades convertidas a mano. |
| Impedancia de rama Wilkinson | `stacked_yagi_form.py:882`, `design_summary.py:1436`, `construction_sheet.py:1582,1654` | **Accidental** | Cuatro copias de `Z0 · √N`; debería ser una propiedad de `StackedYagiFeed`. |
| Filas de resumen por familia | `ui/geometry/builder.py:3404`, `reporting/design_summary.py:469`, `reporting/construction_sheet.py:334` | **Deliberada con coste alto** | Cada superficie tiene un formato distinto, pero las mismas dimensiones/etiquetas se eligen tres veces. Es defendible, pero pide un descriptor común y tests cruzados. |
| Historial en `STATUS`, `CHANGELOG` y backlog | `docs/STATUS.md`, `CHANGELOG.md`, `docs/AUTONOMOUS_BACKLOG.md` | **Acumulada** | El mismo release se cuenta en tres sitios. No es incorrecto, pero envejece y duplica mantenimiento. |
| Traducciones UI vs reportes | `ui/i18n.py:10` importa `report_i18n` | **Deliberada** | Correcta: reporting es Qt-free y usa claves inglesas; la UI compone ambos catálogos. No tocar. |
| Re-export de unidades | `ui/units.py:8-13` re-exporta `presentation/units.py` | **Deliberada** | Una sola política de presentación con una fachada de UI. Correcto. |
| Validación schema + container | `persistence/schema.py` y `container.py` | **Defensa en profundidad** | No es duplicación: schema valida la forma; container valida el archivo y sus límites. Correcto. |

**Conclusión:** la duplicación accidental se concentra en metadatos de familia y fórmulas; la deliberada (traducciones, unidades, validación) está bien justificada y no debería tocarse.

---

## 8. Riesgos

| Riesgo | Probabilidad | Impacto | Evidencia | Mitigación |
|---|---|---|---|---|
| Añadir una familia y olvidar un despacho | **Alta** | **Medio** | 7+ cadenas `isinstance`; H2 | Registro central + tests de exhaustividad derivados del union |
| Regresión en `MainWindow`/`ResultsView` por cambio lateral | **Media** | **Medio** | 8.383 y 3.439 líneas; `main_window.py` es el segundo archivo con más commits (245) | Extract-on-touch; tests de flujo por acción; no reescribir |
| Divergencia de una fórmula (SWR, LC, rama Wilkinson) | **Baja** | **Alto** | H4 | Una sola función/propiedad de dominio + tests de paridad |
| Decisión basada en documentación obsoleta | **Alta** | **Medio** | H5 | Pasada de verdad + checklist de release |
| Crecimiento de alcance y coste de mantenimiento | **Media** | **Medio** | 31 tipos, 67 ADR, 3.235 líneas de changelog, maintainer único [INFERENCIA] | Congelar catálogo un ciclo, consolidar registros, priorizar calidad de familias existentes |
| Suite de UI pesada y lenta de mantener | **Media** | **Bajo** | UI = 60% de `src/`; 170 archivos de test de UI | Mantener el fast lane; vigilar tiempos; no añadir tests de UI para reglas de dominio |

---

## 9. Plan

### Quick wins — días

1. **Tabla de formularios en `MainWindow`.** Sustituir las 17 ramas repetidas de `_apply_fields` por un mapa `tipo de parámetros → getter` y una rutina única. Resultado: añadir una familia deja de requerir editar una cadena de 610 líneas.
2. **Centralizar las fórmulas duplicadas.** SWR/reflexión en `common/reflection.py`; LC y reactancia en `component_calculators.py`; impedancia de rama en `StackedYagiFeed`. Añadir tests de paridad. Resultado: una sola fuente de verdad.
3. **Pasada de verdad documental.** Corregir `docs/ARCHITECTURE.md` (schema 78/container 2, proyecto publicado), `docs/ROADMAP.md` (0.20.0/PF3 cerrado) y añadir la verificación al checklist de release. Resultado: release, schema y arquitectura cuentan lo mismo.
4. **Limpiar residuos.** `EditDipoleLength`, constantes de razón no usadas y el no-op del editor custom. Resultado: menos ruido y una API más honesta.
5. **Test exhaustivo de estimadores.** Derivar los tipos del union, como ya hace el registro de optimizadores. Resultado: una familia nueva no puede quedar fuera sin fallar el test.

### Mejoras estructurales — semanas

6. **`FamilyDescriptor` central.** Un registro para los mapeos mecánicos: tipo, `antenna_type`, `template_id`, familia, dimensión primaria y clave de formulario. Migrar primero dominio + `main_window`; después schema/reporting. Resultado: añadir una familia toca 2–3 puntos, no 7+.
7. **Descomponer `ResultsView` y las funciones de reporting.** Extraer tabs/controladores por superficie (impedancia, patrón, Smith, bandas, medidas) y builders de filas por familia. Hacerlo solo al tocar cada zona. Resultado: tests unitarios por tab y menor superficie de merge.
8. **Adelgazar `STATUS` y el backlog.** `STATUS` a una pantalla; cerrados a `docs/archive/`; historial solo en `CHANGELOG`. Resultado: el estado actual se lee en menos de cinco minutos.

### Qué NO tocar

- **Los puertos/adaptadores y los tests de arquitectura.** Son reales, están usados y evitan que la UI vuelva a depender del solver o de Pydantic.
- **El dominio inmutable y el modelo de snapshots.** Es la base de Undo/Redo y de que editar un diseño no altere resultados anteriores.
- **La persistencia ZIP, la validación por entrada y la escritura atómica.** Están bien resueltas y muy testeadas.
- **El adaptador NEC-2 y la normalización.** La separación solver/dominio es correcta; no mover cálculos electromagnéticos a la UI.
- **La disciplina de tests, evidencia y ADR.** En una app científica es carga útil, no burocracia.
- **No introducir DDD, CQRS, microservicios ni capas nuevas.** El tamaño y el equipo no lo justifican; el problema es consolidar lo que ya existe.
- **No reescribir `MainWindow` de golpe.** El documento de estado ya declaró cerrada la descomposición standalone (`docs/STATUS.md:686-688`); la vía correcta es extract-on-touch.

---

## 10. Preguntas abiertas

1. ¿Habrá más de un maintainer en los próximos 12 meses? Determina si el registro de familias se justifica ahora o puede esperar.
2. ¿Se van a seguir añadiendo familias o se congela el catálogo un ciclo? Si se congela, H2 baja de prioridad.
3. ¿`EditDipoleLength` es API pública, ejemplo de arquitectura o residuo de la fase 1?
4. ¿La documentación debe ser "estado actual" o también "registro histórico"? Eso decide si `STATUS` y el backlog se recortan o se archivan.
5. ¿Hay objetivos concretos de arranque, apertura de proyecto y tiempo de test? No los encontré medidos de forma continua.
6. ¿La distribución objetivo es solo Linux/Windows, o macOS está en el alcance? El README solo promete Linux y Windows.
7. ¿Hay feedback de usuarios que priorice familias o funciones? Sin esos datos, la priorización de producto es una inferencia.
8. ¿Se acepta tocar el schema en el futuro para centralizar metadatos de familia, o se prefiere mantenerlo estable y duplicar los mapeos?
