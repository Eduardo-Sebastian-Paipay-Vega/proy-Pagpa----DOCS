# Evidencia de Pruebas y Verificación — `SDD-2026-006`

## 1. Entorno de Verificación

| Campo | Detalle |
|---|---|
| **Fecha de ejecución** | `2026-11-21` |
| **Rama / Commit evaluado** | `dev` / base `b28e9b51` |
| **Servicios activos (si aplica)** | Verificación TypeScript estricta (`tsc --noEmit`), ESLint 9 y Auditor PrimeReact |

---

## 2. Comandos Ejecutados y Resultados Reales

| Verificación | Directorio | Comando exacto | Resultado real | Observaciones / Alcance |
|---|---|---|---|---|
| Auditor PrimeReact | `.` | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `OK` | `0 error(es), 0 aviso(s)` |
| TypeScript Check | `frontend/` | `npx tsc --noEmit` | `OK (0 errores)` | Compilación de tipos sin errores en `IntranetShell`, `IntranetHubView`, `navigation.types.ts` y primitivas `avatar`/`dropdown-menu`/`sheet` |
| Lint Frontend | `frontend/` | `npm run lint` | `0 errores, 1 aviso` | 0 errores y 0 avisos en todos los archivos nuevos/modificados |

---

## 3. Verificación de Criterios de Aceptación (`SPEC.md`)

| Criterio | Estado | Evidencia observada |
|---|---|---|
| `CA-01` (Separación Rutas Auth vs. Rutas `/intranet/*`) | `Cumplido` | `IntranetShell.tsx` verifica `pathname.startsWith('/intranet')`, renderizando sin Sidebar las páginas `/login`, `/recuperar-clave`, `/restablecer-clave`, `/activar-cuenta` y `/activar-apoderado`. |
| `CA-02` (RBAC Dinámico `RF-04`) | `Cumplido` | `getAuthorizedNavItemsForRole()` filtra el Sidebar y las tarjetas del Hub según `activeRole` y los 20 permisos oficiales de `permisos_core`. |
| `CA-03` (Campana de Notificaciones `RF-76`) | `Cumplido` | Topbar consulta `request('/notifications/unread-count')`, `request('/notifications?limit=6&offset=0')` y escucha `subscribeNotifications()` con fallback a `MOCK_INTERNAL_NOTIFICATIONS`. |
| `CA-04` (Inactividad `RF-02`) | `Cumplido` | Detector de inactividad y `Dialog` preventivo de 60 segundos (`tabular-nums`) con opción `"Mantener sesión activa"` o redirección a `/login?reason=inactivity`. |
| `CA-05` (Calidad Técnica) | `Cumplido` | `audit_primereact.py`, `npx tsc --noEmit` y `npm run lint` con **0 errores**. |

---

## 4. Limitaciones o Brechas No Probadas

- Sin cambios en los controladores del backend (`backend/src/routes/`).
