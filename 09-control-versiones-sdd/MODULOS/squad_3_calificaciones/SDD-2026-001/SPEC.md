# Especificación del Cambio — `SDD-2026-001`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-001` |
| **Versión objetivo / asociada** | `Sin liberar` (`MINOR`: nuevas pantallas compatibles; sin cambios de API ni BD) |
| **Módulo real** | `squad_3_calificaciones` (M8) |
| **Squad / Responsable** | Squad 3 — Calificaciones y Modo Excel / Agente de IA (Claude Code) bajo solicitud del Líder de Proyecto |
| **RF / RNF / CU vinculados** | `RF-36`–`RF-46`, `RF-79`–`RF-82`, `RF-68` (enmascarado); `CU-NOT-01`–`CU-NOT-15` |
| **Rama Git de trabajo** | `claude/determined-gauss-nm5vo5` |
| **Fecha de creación** | 2026-11-21 |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

Auditoría de solo lectura (Fase 0) sobre `frontend/modules/squads/squad_3_calificaciones/CalificacionesModuleView.tsx` (595 líneas, monolítico) y las rutas reales de `backend/src/routes/grades.routes.ts` y `curriculum.routes.ts`:

1. **Defecto de contrato:** el autoguardado enviaba `PATCH /api/v1/grades/batch` con `{ cells: [...] }`; el backend valida `{ celdas: [...] }` (zod) → toda nota respondía `400 VALIDATION_FAILED` y se perdía en silencio.
2. **Defecto de datos:** se usaba `anio_lectivo_id` de la sección como `periodoId` de `/grades/sheet`; el periodo real proviene de `periodos_academicos` (`GET /api/v1/school/years/:id/periods`).
3. Solo se cubría parcialmente RF-38/RF-39; no existían pantallas para RF-36, 40, 42, 43, 44, 79, 80, 81, 82.
4. Planilla en escala literal pura, sin promedio ponderado (RF-41) ni conversión dual (RF-46) ni enmascarado de documento (RF-68).
5. El hub enlazaba una sola ruta y mostraba el módulo docente a ESTUDIANTE/APODERADO (permiso `grades:read`).

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** desacoplar el módulo en componentes por pantalla (29, 30, 31) sobre `shadcn/ui` + `lucide-react` con la paleta institucional, conservando las llamadas reales a la API.
- **Dentro del alcance:**
  - Primitivas `shadcn/ui` en `frontend/components/ui/` y tokens semánticos derivados de la paleta (`#4F000B`, `#FAF7F3`, `#AF8846`, `#D04343`).
  - Contratos de dominio, motor CNEB puro, mocks ficticios, adaptador dual API/simulación, store QA.
  - Paneles: Planilla Modo Excel, Conclusiones MINEDU, Actividades y plazos, Rectificaciones, Portal Mis calificaciones, simulador QA (solo `development`).
  - Rutas delgadas App Router y menú del hub con rutas granulares.
- **Fuera del alcance:**
  - Cambios de backend, OpenAPI o migraciones. RF-40 (borradores de practicante) y RF-43 (rectificaciones) **no tienen endpoint**: se modelan en estado de sesión y se señalan en la UI.
  - Lectura nativa `.xlsx` (no se añade dependencia; la plantilla es CSV `;` compatible con Excel).
  - Endpoint de "mis notas" para la cuenta ESTUDIANTE (no existe en `/api/v1`).

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend | `frontend/modules/squads/squad_3_calificaciones/**` | Modificar / Crear |
| Frontend | `frontend/app/(intranet)/intranet/calificaciones/{planilla,conclusiones,actividades,rectificaciones}/page.tsx`, `frontend/app/(intranet)/intranet/mis-calificaciones/page.tsx` | Crear |
| Frontend | `frontend/components/ui/*.tsx`, `frontend/components.json` | Crear |
| Frontend | `frontend/app/globals.css`, `frontend/tailwind.config.ts`, `frontend/package.json`, `frontend/package-lock.json` | Modificar |
| Frontend | `frontend/modules/intranet/mocks/hub.mock.ts`, `frontend/modules/intranet/components/IntranetHub.tsx`, `frontend/modules/squads/index.ts` | Crear / Modificar |
| Backend / BD / Contratos | — | Sin cambios |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01:** 0 imports de `primereact` en `frontend/modules/squads/squad_3_calificaciones/`.
2. **CA-02:** se conservan las llamadas reales `GET/POST /grades/evaluations`, `GET /grades/sheet`, `PATCH /grades/batch`, `POST /grades/publish`, `GET /grades/conclusions/bank`, `PUT /grades/conclusions`, `POST /grades/import-excel`, `GET/POST /curriculum/activities`, `GET/POST /curriculum/deadlines`, `GET /curriculum/alerts`.
3. **CA-03:** planilla navegable con Enter/Tab/flechas, autoguardado con debounce de 400 ms y bloqueo con periodo cerrado.
4. **CA-04:** conversión determinista Vigesimal ↔ CNEB (AD 18–20, A 14–17, B 11–13, C 0–10) idéntica al backend y promedio ponderado incompleto sin ceros (RF-41).
5. **CA-05:** documento enmascarado `****1234` en planillas y portal (RF-68).
6. **CA-06:** simulación frontend solo con `NODE_ENV === 'development'`; API real por defecto.
7. **Calidad técnica obligatoria:** auditor PrimeReact, `npx tsc --noEmit`, `npm run lint` con 0 errores y `npm run build` OK.
