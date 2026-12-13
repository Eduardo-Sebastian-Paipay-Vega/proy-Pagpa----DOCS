# Plan Técnico de Implementación — `SDD-2026-031`

## 1. Estrategia Técnica (Cómo se realizará)

- **Frontend (`frontend/modules/intranet/`):**
  - Crear `services/hub-kpis.service.ts` que recibe `request` (`useCoreSession().request`), el usuario autenticado (`CoreUser`), el `effectiveRole` (`OfficialRole`) y la cantidad de módulos autorizados.
  - Utilizar `emptyIfForbidden` de `@/modules/shared/api` para consultar endpoints en paralelo (`Promise.all`) respetando los permisos RBAC reales de `permisos_core`.
  - Actualizar `components/IntranetHubView.tsx` con `Card`, `CardHeader`, `CardDescription`, `CardTitle`, `CardContent` de `@/components/ui/card` y un botón de recarga (`RefreshCw`), cubriendo estados de carga, error y datos reales con `tabular-nums`.

---

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `SessionProvider` (`useCoreSession`), endpoints `/api/v1/analytics/*`, `/api/v1/guardians/students`, `/api/v1/attendance/*`, `/api/v1/curriculum/activities`, `/api/v1/portal/announcements` y `/api/v1/notifications/unread-count`.
- **Impacta a:** Pantalla principal `/intranet` (`IntranetHubView.tsx`).

---

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Rol sin permiso `reports:read` (ej. `ESTUDIANTE`, `APODERADO`) reciba `403` si se invoca `/analytics/*` | Baja / Media | ramificar las consultas por rol y permisos (`user.permissions.includes(...)`) y envolver lecturas opcionales con `emptyIfForbidden`. |

---

## 4. Plan de Pruebas Previsto

- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`
- `cd frontend && npm run lint`
- `cd frontend && npm run build`

---

## 5. Estrategia de Reversión en Git (Obligatoria)

- **Commit base antes del cambio:** `3a9b3ebe`
- **Reversión no destructiva recomendada:**
  - `git restore --source 3a9b3ebe -- frontend/modules/intranet/components/IntranetHubView.tsx` y eliminar `frontend/modules/intranet/services/hub-kpis.service.ts`.
