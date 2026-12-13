# Implementación — `SDD-2026-027`

## Archivos afectados

| Archivo | Cambio |
|---|---|
| `database/migrations/20261122000300_s1_tenant_rls_tablas_heredadas.sql` | Nuevo. `tenant_id`, RLS y FK compuestas en 8 tablas; `uq_noticias_tenant_id` |
| `database/tests/migraciones.test.mjs` | 2 pruebas de aislamiento de las tablas heredadas |
| `database/README.md` | Migración nueva y alcance de la RLS en Supabase |
| `backend/src/routes/analytics.routes.ts` | `requirePermission('reports:read')` en 6 lecturas; nuevo `GET /attendance/daily-heatmap` (RF-48) |
| `backend/tests/squads-endpoints.test.cjs` | La ruta nueva exige sesión (401) |
| `frontend/modules/squads/squad_4_analitica/types/analitica.types.ts` | `ApiDailyAttendanceRow`, `DailyAttendanceFilter`, `DailyAttendanceCell`, `NivelEducativo` |
| `frontend/modules/squads/squad_4_analitica/services/analitica.service.ts` | `loadDailyAttendance` (API y simulación) |
| `frontend/modules/squads/squad_4_analitica/mocks/analitica.mock.ts` | `buildMockDailyAttendance` (solo QA en desarrollo) |
| `frontend/modules/squads/squad_4_analitica/utils/analitica.utils.ts` | Escala `DAILY_ATTENDANCE_SCALE` y `dailyAttendanceTone` |
| `frontend/modules/squads/squad_4_analitica/components/AsistenciaDiariaHeatmap.tsx` | Nuevo. Filtros, cuadrícula, error y vacío |
| `frontend/modules/squads/squad_4_analitica/components/MapasCalorPanel.tsx` | Monta la cuadrícula en *Asistencia y puntualidad* |
| `docs/requirements/estado-real-rf-2026-11-22.md` | RF-32 a RF-35 (bloqueo), RF-48 y sección de BD |

## Contrato nuevo

- **Ruta:** `GET /api/v1/analytics/attendance/daily-heatmap`.
- **Parámetros:**
  - obligatorios: `desde=AAAA-MM-DD` y `hasta=AAAA-MM-DD`;
  - opcionales: `seccionId=UUID` y `nivel=INICIAL|PRIMARIA|SECUNDARIA`.
- **Permiso:** `reports:read`.
- **Respuesta:** `[{ fecha, seccion_id, nivel, grado, seccion, total_registros, presentes, tardanzas, faltas, porcentaje_asistencia }]`.
- **Errores:** `400 INVALID_RANGE`, `500 ATTENDANCE_HEATMAP_ERROR`.

## Contrato modificado

Sin `reports:read`, estas lecturas responden `403 ACCESS_DENIED`:
- `GET /analytics/academic/heatmap`
- `GET /analytics/academic/merit-ranking`
- `GET /analytics/attendance/risk-dropout`
- `GET /analytics/compliance/teachers`
- `GET /analytics/student/:id/radar-360`
- `GET /analytics/ssu/impact`

Las rutas de citas no cambian.

## Decisiones

- Definición de asistencia: la de `vm_asistencia_mensual` (presentes y tardanzas sobre el total de registros), para que el mapa diario y el mensual coincidan.
- Las FK simples existentes se conservan; la migración solo agrega.

## Referencias Git

Base `7bac134c` (`sebas`). Sin commit: pendiente de confirmación explícita.
