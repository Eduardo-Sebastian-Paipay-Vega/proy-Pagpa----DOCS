# Registro de Implementación — `SDD-2026-031`

## 1. Resumen de lo Implementado

Se conectó la sección **"Resumen Operativo"** del Hub Central (`/intranet` — `IntranetHubView.tsx`) a los endpoints reales de `/api/v1/*` mediante el nuevo servicio `frontend/modules/intranet/services/hub-kpis.service.ts`, reemplazando el aviso estático por 4 tarjetas KPI con datos reales de Supabase adaptados al rol activo (`effectiveRole`) y permisos del usuario (`RF-04`).

---

## 2. Archivos Modificados, Creados o Eliminados

| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Creado | `frontend/modules/intranet/services/hub-kpis.service.ts` | Servicio `loadRealHubKpis` que consulta en paralelo los endpoints reales de `/api/v1/*` autorizados para cada rol (`SUPERADMIN`/`DIRECTIVO`/`COORDINADOR_ACADEMICO`/`DOCENTE`, `APODERADO`, `ESTUDIANTE` y roles operativos) y calcula las 4 métricas `RoleKpiMetric`. |
| Modificado | `frontend/modules/intranet/components/IntranetHubView.tsx` | Sustituye el aviso estático por la grilla reactiva de 4 tarjetas KPI con estado de carga accesible (`role="status"`), manejo de error, botón `"Actualizar"` y tipografía numérica `tabular-nums`. |

---

## 3. Decisiones Técnicas y Notas de Integración

- Se utiliza `emptyIfForbidden` (`@/modules/shared/api`) y comprobación previa de `user.permissions.includes('reports:read')` para garantizar que roles sin acceso a analítica (`APODERADO`, `ESTUDIANTE`, `SECRETARIA`, `PORTERIA`, `AUXILIAR`) consulten únicamente sus propios endpoints autorizados sin provocar errores `403`.
- No se introducen datos simulados ni mocks, manteniendo estricto cumplimiento de `SDD-2026-030`.

---

## 4. Referencias Git y Recuperación

| Campo | Valor observado |
|---|---|
| **Rama** | `sebas` |
| **Commit previo (base)** | `3a9b3ebe` |
| **Commit del cambio** | `Pendiente de commit local` |
| **Comando de comparación** | `git diff 3a9b3ebe -- frontend/modules/intranet/` |
| **Comando de reversión segura** | `git restore --source 3a9b3ebe -- frontend/modules/intranet/components/IntranetHubView.tsx` + eliminar `frontend/modules/intranet/services/hub-kpis.service.ts` |
