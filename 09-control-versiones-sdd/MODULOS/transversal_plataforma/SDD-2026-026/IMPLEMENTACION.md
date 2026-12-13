# Implementación — `SDD-2026-026`

## Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/modules/shared/api/client.ts`, `index.ts` | Nuevo `emptyIfForbidden`: el 403 se trata como lista vacía y el resto de errores se propaga |
| `frontend/modules/squads/squad_3_calificaciones/services/calificaciones.service.ts` | Padrón de la planilla con `emptyIfForbidden` |
| `frontend/modules/squads/squad_3_calificaciones/components/PlanillaModoExcelPanel.tsx` | "Rectificar" deshabilitado con la API real; el diálogo solo se monta en simulación; aviso de periodo cerrado sin remitir a un flujo inexistente |
| `frontend/modules/squads/squad_3_calificaciones/components/RectificacionesPanel.tsx` | Con la API real, aviso de no disponible, sin solicitudes del navegador y sin "Nueva solicitud" |
| `frontend/modules/squads/squad_4_analitica/services/analitica.service.ts` | Asistencia del mapa y su detalle, y citas de la Ficha 360°, con `emptyIfForbidden`; promedio, logro y dimensiones nulos sin datos; `alumnosEnRiesgo` nulo sin registros |
| `frontend/modules/squads/squad_4_analitica/types/analitica.types.ts` | `promedioVigesimal`, `logro`, `valor` y `alumnosEnRiesgo` admiten `null` |
| `frontend/modules/squads/squad_4_analitica/components/FichaEstudiante360View.tsx` | "—" en el promedio y "Sin datos" en las dimensiones nulas (radar y barras) |
| `frontend/modules/squads/squad_4_analitica/components/MapasCalorPanel.tsx` | "—" en alumnos en riesgo sin registros |
| `backend/src/routes/analytics.routes.ts` | `GET /analytics/student/:id/radar-360`: `null` en lugar de 14, 100, 75, 50 y 60 cuando no hay datos |
| `docs/requirements/estado-real-rf-2026-11-22.md` | Corrección de RF-24 y RF-32; actualización de los Squads 3 y 4 |

## Contrato

`GET /analytics/student/:id/radar-360` cambia: `resumenMetricas.promedioVigesimal` y `radarDimensiones[].valor` pueden ser `null`. El único consumidor es `analitica.service.ts`.

## Referencias Git

Base `7bac134c` (`sebas`). Sin commit: pendiente de confirmación explícita.
