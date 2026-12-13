# Historial SDD — `squad_4_analitica` (M9, M10)

**Responsable:** Squad 4 — Analítica y Dashboards  
**RFs vinculados:** `RF-47`–`RF-58`, `RF-83`, `RF-89`

## Rutas reales conectadas
- **Frontend:** `frontend/modules/squads/squad_4_analitica/`, `frontend/app/(intranet)/intranet/analitica/`
- **Backend:** `backend/src/routes/analytics.routes.ts`
- **Base de datos:** Vistas/tablas base en `database/migrations/20261022000000_baseline_consolidado.sql`
- **Arquitectura Squad:** [`Squad 4 - Analitica y Dashboards`](../../../03-arquitectura-y-diseno/sdd-squads/squad-4-analitica-y-dashboards/readme.md)

## Expedientes registrados
| ID | Fecha | Resumen | Estado |
|---|---|---|---|
| [`SDD-2026-013`](SDD-2026-013/SPEC.md) | 2026-11-22 | Migración a `shadcn/ui` y rutas granulares de las Pantallas 32–35 (mapas de calor, tablero directivo, deserción, Ficha 360°, impacto SSU y citas) con adaptador dual API/simulación | Verificado (código en `b07e7d12`) |
- [`SDD-2026-026`](../transversal_plataforma/SDD-2026-026/SPEC.md) (2026-11-22) — Mapa de calor y Ficha 360° sin errores ocultos ni valores inventados cuando faltan datos (`RF-47`–`RF-49`, `RF-56`).
- [`SDD-2026-027`](../transversal_plataforma/SDD-2026-027/SPEC.md) (2026-11-23) — Lecturas analíticas con `reports:read` y mapa de calor diario de asistencia (`RF-48`).
