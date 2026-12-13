# Registro de Implementación — `SDD-2026-001`

## 1. Resumen de lo Implementado

- **Pantalla 29 — `/intranet/calificaciones/planilla`:** selectores Curso/Sección/Bimestre (periodos reales), toggle `Vigesimal 0–20` / `Dual CNEB`, tabla matricial con columna de estudiante fija, navegación `Enter`/`Shift+Enter`, `Tab`/`Shift+Tab` (con salto de fila), flechas (izquierda/derecha en el borde del texto) y `Esc` (revierte). Entrada 0–20 con hasta 2 decimales (punto o coma) o `AD/A/B/C`. Promedio ponderado redondeado medio punto arriba e "Incompleto" si falta una nota. Autoguardado: cola por celda → 400 ms → `PATCH /grades/batch { celdas, versionLock }`; indicador en vivo, conflictos por celda y reintento. Diálogo de rúbrica (`POST /grades/evaluations`), publicación (`POST /grades/publish` por evaluación), cierre (`POST /school/periods/:id/close`), exportación CSV y solicitud de rectificación con periodo cerrado.
- **`/intranet/calificaciones/rectificaciones` (RF-43):** bandeja por estado; decisión por directivo distinto del solicitante con confirmación electrónica (`CONFIRMO`) y registro inmutable de la decisión.
- **Pantalla 30 — `/intranet/calificaciones/conclusiones`:** lista con buscador y filtro por logro; banco MINEDU (`GET /grades/conclusions/bank?nivelLogro&area`) con filtro por nivel, competencia y texto; asignación en un clic (`PUT /grades/conclusions`, `esBanco: true`) o texto personalizado; pestaña de borradores de practicantes con *Aprobar borrador* (persiste con `PUT /grades/conclusions`) o *Rechazar* con observación.
- **Pantalla 31 — `/intranet/calificaciones/actividades`:** tabla de actividades (`GET /curriculum/activities`), programación (`POST /curriculum/activities`), carga masiva con plantilla CSV firmada (HMAC de `/grades/sheet`), vista previa validada y `POST /grades/import-excel`; semáforo de plazos (`GET/POST /curriculum/deadlines`) y alertas a docentes (`GET /curriculum/alerts`).
- **Pantalla 31 — `/intranet/mis-calificaciones`:** boleta de solo lectura por bimestre (notas publicadas, promedio, logro, conclusión) y próximas actividades.
- **`/intranet/calificaciones`:** índice del módulo con accesos a las 5 pantallas y referencia del motor CNEB.
- **Simulador QA** flotante (solo desarrollo): API real ↔ Simulación, cierre de bimestre, borradores de practicante, atajo de carga Excel y restablecer.

## 2. Archivos Modificados, Creados o Eliminados

| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Modificado | `frontend/modules/squads/squad_3_calificaciones/CalificacionesModuleView.tsx` | Reescrito como índice del módulo (595 → ~110 líneas); corrige `cells`→`celdas` y periodo al trasladar la lógica al servicio |
| Creado | `frontend/modules/squads/squad_3_calificaciones/types/calificaciones.types.ts` | Contratos API y de vista (`GradebookStudentRow`, `RubricCriterionItem`, `GradeRectificationItem`, `MineduConclusionTemplate`, `EvaluativeActivityItem`, `GradingDeadlineAlert`, `StudentPortalGradeSummary`, …) |
| Creado | `frontend/modules/squads/squad_3_calificaciones/utils/cneb-scale.ts` | Motor puro de conversión, parseo, redondeo, promedio ponderado y enmascarado |
| Creado | `frontend/modules/squads/squad_3_calificaciones/utils/excel-template.ts` | Plantilla CSV firmada, parser con vista previa, semáforo de plazos |
| Creado | `frontend/modules/squads/squad_3_calificaciones/mocks/calificaciones.mock.ts` | Datos ficticios (15 estudiantes/sección, banco 56 plantillas, actividades, plazos, alertas, rectificaciones) |
| Creado | `frontend/modules/squads/squad_3_calificaciones/services/calificaciones.service.ts` | Adaptador dual API real / simulación |
| Creado | `frontend/modules/squads/squad_3_calificaciones/state/squad3-qa.store.ts` | Store QA compartido (`useSyncExternalStore` + `sessionStorage`) |
| Creado | `frontend/modules/squads/squad_3_calificaciones/hooks/useCalificacionesDataSource.ts`, `hooks/useGradebookWorkspace.ts` | Selección de fuente y carga Curso/Sección/Periodo/Planilla |
| Creado | `frontend/modules/squads/squad_3_calificaciones/components/{PlanillaModoExcelPanel,ConclusionesMineduPanel,ActividadesPlazosPanel,RectificacionesPanel,MisCalificacionesPortalView,Squad3NotasDemoSimulator,Squad3Shared}.tsx` | Paneles por pantalla, simulador y shell común |
| Creado | `frontend/app/(intranet)/intranet/calificaciones/{planilla,conclusiones,actividades,rectificaciones}/page.tsx`, `frontend/app/(intranet)/intranet/mis-calificaciones/page.tsx` | Rutas delgadas |
| Modificado | `frontend/app/(intranet)/intranet/calificaciones/page.tsx` | Metadatos del índice |
| Modificado | `frontend/modules/squads/index.ts` | Exporta los 5 paneles |
| Creado | `frontend/components/ui/{alert,badge,button,card,dialog,input,label,select,separator,switch,table,tabs,textarea}.tsx`, `frontend/components.json` | Primitivas shadcn/ui |
| Modificado | `frontend/app/globals.css`, `frontend/tailwind.config.ts` | Tokens semánticos HSL y plugin `tailwindcss-animate` |
| Modificado | `frontend/package.json`, `frontend/package-lock.json` | `@radix-ui/react-{dialog,select,tabs,switch,slot,label,separator}`, `tailwindcss-animate` (46 paquetes añadidos; 0 versiones existentes alteradas, verificado por comparación del lockfile) |
| Creado | `frontend/modules/intranet/mocks/hub.mock.ts` | Menú del hub con submenú del Squad 3 y entrada *Mis calificaciones* |
| Modificado | `frontend/modules/intranet/components/IntranetHub.tsx` | Consume `hub.mock.ts`, renderiza submenús; `Button` de PrimeReact intacto |

## 3. Decisiones Técnicas y Notas de Integración

- **Prioridad de la instrucción del usuario:** se migró el Squad 3 a `shadcn/ui` por pedido explícito; `AGENTS.md` §5 (PrimeReact) se mantiene para el resto del frontend. El auditor PrimeReact se ejecutó igualmente.
- **Defectos corregidos:** payload `cells`→`celdas`; periodo real vía `/school/years/:id/periods` (antes `anio_lectivo_id`).
- **Enmascarado (RF-68):** `****` + `documento_ultimos4` de `GET /academics/enrollments?seccionId`; si falla, últimos 4 del código SIAGIE.
- **Celda vaciada:** no se envía (el contrato exige nota); se informa al docente.
- **Promedio:** redondeo a entero medio punto arriba solo en el promedio de periodo (RN-NOT-09); umbrales iguales a `vigesimalToLiteral` del backend.
- **Plantilla Excel:** CSV `;` con BOM y `sep=;`; incluye `#firma` y `#evaluacion`; valida firma y criterio antes de enviar; máx. 200 filas (límite zod del backend).
- **Hub:** el módulo docente ya no se muestra a ESTUDIANTE/APODERADO (se requiere `grades:edit`, `school:manage` o rol docente/coordinación/dirección); ellos ven *Mis calificaciones*.
- **Responsive:** el `<main>` del layout es ítem flex con `margin-inline:auto`; el shell fija el ancho útil y aplica `contain: inline-size` para que tablas anchas desplacen dentro de su tarjeta.
- **Efecto colateral visual:** `bg-primary` pasa a generar color (borgoña) en `squad_1_core/CoreModuleView.tsx:446`, coherente con su `text-white`.
- **Brechas backend detectadas (no corregidas, fuera de alcance frontend):**
  1. `GET /grades/sheet` devuelve a ESTUDIANTE/APODERADO las notas publicadas de **toda la sección**; el portal filtra la fila propia en cliente, pero la exposición ocurre en la respuesta HTTP (Ley 29733).
  2. Sin endpoints para RF-40 (borradores), RF-43 (rectificaciones) ni "mis notas" de la cuenta ESTUDIANTE.
  3. No existe edición/eliminación de evaluaciones (rúbrica solo admite altas).

## 4. Referencias Git y Recuperación

| Campo | Valor observado |
|---|---|
| **Rama** | `claude/determined-gauss-nm5vo5` |
| **Commit previo (base)** | `b28e9b5` |
| **Commit del cambio** | Ver `git log --grep "SDD-2026-001"` en la rama (el hash se asigna al confirmar este expediente junto al código) |
| **Comando de comparación** | `git diff b28e9b5 HEAD -- frontend/ SDD_VERSIONES/` |
| **Comando de reversión segura** | `git revert <hash_commit>` |
