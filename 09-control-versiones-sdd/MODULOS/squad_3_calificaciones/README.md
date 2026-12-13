# Historial SDD — `squad_3_calificaciones` (M8)

**Responsable:** Squad 3 — Calificaciones y Modo Excel  
**RFs vinculados:** `RF-36`–`RF-46`, `RF-79`–`RF-82`

## Rutas reales conectadas
- **Frontend:** `frontend/modules/squads/squad_3_calificaciones/`, `frontend/app/(intranet)/intranet/calificaciones/` (`planilla/`, `conclusiones/`, `actividades/`, `rectificaciones/`), `frontend/app/(intranet)/intranet/mis-calificaciones/`
- **Backend (Servicio M8):** `backend/squad_3_calificaciones/src/{app,domain,store,server,provision}.ts`
- **Backend común:** `backend/src/routes/grades.routes.ts`
- **Base de datos:** `backend/squad_3_calificaciones/migrations/001_grades.sql`, `database/migrations/20261022000100_baseline_squad3.sql`
- **SDD IEEE 1016:** [`sdd_squad_3.md`](../../../03-arquitectura-y-diseno/sdd-squads/squad-3-calificaciones-y-modo-excel/sdd-squad-3.md)

## Expedientes registrados
*(Sin expedientes `SDD-YYYY-NNN` registrados aún desde la adopción de `SDD_VERSIONES/`.)*

| ID | Fecha | Resumen | Estado |
|---|---|---|---|
| [`SDD-2026-001`](SDD-2026-001/SPEC.md) | 2026-11-21 | Migración a `shadcn/ui` y rutas granulares (Pantallas 29–31); corrección del payload `celdas` y del `periodoId` real | Verificado |
| [`SDD-2026-011`](SDD-2026-011/SPEC.md) | 2026-11-21 | Endpoint `GET /grades/periods` (`grades:read`) para DOCENTE/ESTUDIANTE/APODERADO, ancho sin desborde en `Squad3PageShell` y bloqueo de salida de celda con nota inválida | Verificado (sin commit) |
| [`SDD-2026-037`](SDD-2026-037/SPEC.md) | 2026-11-26 | Firma HMAC de plantillas sin clave pública de reserva y motor CNEB con rechazo de valores fuera de escala; auditoría y pruebas externas | Verificado (sin commit) |

- [`SDD-2026-026`](../transversal_plataforma/SDD-2026-026/SPEC.md) (2026-11-22) — Planilla sin ocultar errores del padrón y rectificación (RF-43) deshabilitada con la API real hasta que exista el endpoint.
- [`SDD-2026-027`](../transversal_plataforma/SDD-2026-027/SPEC.md) (2026-11-23) — `tenant_id` + RLS en `evaluaciones`, `calificaciones` y `conclusiones_descriptivas`.
- [`SDD-2026-037`](SDD-2026-037/SPEC.md) (2026-11-26) — Firma HMAC de plantillas sin clave pública de reserva y motor CNEB con límites explícitos en Express y Worker; pruebas de regresión.
