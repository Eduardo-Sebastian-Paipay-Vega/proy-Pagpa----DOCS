# Plan — `SDD-2026-026`

## Enfoque

1. Buscar en los servicios y componentes de S3/S4 los `catch` que devuelven datos, los `MOCK_*` fuera de la simulación y los rellenos con valores por defecto.
2. Helper compartido `emptyIfForbidden` en `modules/shared/api/client.ts`: solo el 403 se convierte en lista vacía; aplicarlo en las cuatro llamadas.
3. RF-43: con la API real, deshabilitar "Rectificar" (con explicación), no montar el diálogo y no listar solicitudes del navegador en la bandeja.
4. Ficha 360°: `null` en el backend para el promedio y cada dimensión sin datos; tipos nulos en el frontend; "—" y "Sin datos" en la vista.
5. Mapa de calor: `alumnosEnRiesgo` nulo sin registros de asistencia; la celda muestra "—".
6. Corregir la matriz RF (`docs/requirements/estado-real-rf-2026-11-22.md`).

## Riesgos

| Riesgo | Mitigación |
|---|---|
| Algún consumidor del radar 360° espera números | `tsc` en el frontend; en el repo no hay otro consumidor de `/analytics/student/:id/radar-360` |
| Un rol sin permiso de asistencia veía antes el mapa completo | `emptyIfForbidden` conserva ese comportamiento con el 403 |

## Reversión segura

`git revert` del commit. No hay cambios de BD.
