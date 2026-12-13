# Plan Técnico de Implementación — `SDD-2026-006`

## 1. Estrategia Técnica (Cómo se realizará)

- **Primitivas `shadcn/ui` (`frontend/components/ui/`):**
  - Crear `avatar.tsx`, `dropdown-menu.tsx` y `sheet.tsx` con semántica accesible (`role="dialog"`, `role="menu"`, escape key, clic exterior) y `cn()` de `@/lib/utils`.
- **Shell Condicional por Ruta (`IntranetShell.tsx` y `app/(intranet)/layout.tsx`):**
  - En `IntranetShell.tsx`, evaluar `pathname.startsWith('/intranet')`.
  - Si `pathname` NO inicia con `/intranet` (ej. `/login`, `/recuperar-clave`, `/restablecer-clave`, `/activar-cuenta`, `/activar-apoderado`), renderizar la cabecera pública limpia de acceso sin Sidebar.
  - Si `pathname` inicia con `/intranet`, envolver en `<SessionGate>` y mostrar el layout de Dashboard con Sidebar fijo en desktop (`lg:w-64`), `Sheet` lateral en móvil, Topbar sticky (`h-16`) y detector de inactividad (`RF-02`).
- **Preservación de Red (`SessionProvider.tsx`):**
  - En la campana de notificaciones (`RF-76`), invocar `request<{ count: number }>('/notifications/unread-count')` y `request<NotificationItem[]>('/notifications?limit=8&offset=0')` además de suscribirse al canal WebSocket con `subscribeNotifications()`. Si la sesión es simulada en desarrollo o el backend no está activo, usar el estado de `hub.mock.ts`.

---

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `frontend/modules/squads/squad_1_core/SessionProvider.tsx`, `frontend/modules/squads/squad_1_core/mocks/auth.mock.ts`, `frontend/components/ui/*`.
- **Impacta a:** `frontend/app/(intranet)/layout.tsx`, `frontend/app/(intranet)/intranet/page.tsx` y todas las vistas bajo `/intranet/*`.

---

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Mostrar Sidebar accidentalmente en `/login` o `/activar-apoderado` | Baja / Alta | Verificar explícitamente `const isProtectedIntranetRoute = pathname.startsWith('/intranet')` en `IntranetShell.tsx`. |
| Redirección de `SessionGate` al cambiar de rol en el simulador QA | Baja / Media | `IntranetHubDemoSimulator` invoca `applySimulatedSession(account.user)` y `setActiveRole(role)` de `SessionProvider`. |

---

## 4. Plan de Pruebas Previsto

- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`
- `cd frontend && npx tsc --noEmit`
- `cd frontend && npm run lint`

---

## 5. Estrategia de Reversión en Git (Obligatoria)

- **Commit base antes del cambio:** `b28e9b51` (rama `dev`)
- **Reversión no destructiva recomendada:**
  - `git restore --source b28e9b51 -- frontend/app/(intranet)/layout.tsx frontend/modules/intranet/components/IntranetHub.tsx frontend/modules/intranet/index.ts`
