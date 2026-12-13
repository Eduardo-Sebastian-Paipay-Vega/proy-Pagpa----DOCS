# Evidencia de Pruebas y Verificación — `SDD-2026-016`

## 1. Entorno
| Campo | Detalle |
|---|---|
| **Fecha** | 2026-11-22 |
| **Rama / base** | `sebas` / árbol de trabajo sobre `d3bf75dc` |
| **Servicios** | `next dev` propio en `localhost:3100` desde una copia aislada del frontend (otros 3 servidores dev comparten `frontend/.next`); backend local en `:3001` con `/api/v1/health` respondiendo 503 (DB/Redis no conectados) |

## 2. Comandos y resultados reales
| Verificación | Directorio | Comando | Resultado real |
|---|---|---|---|
| Tipos frontend | `frontend/` | `npx tsc --noEmit -p .` | `OK` |
| Lint frontend | `frontend/` | `npm run lint` | `0 errores, 1 aviso` previo (`app/layout.tsx`, fuentes) |
| Build frontend | copia aislada del frontend | `npx next build` | `OK`, 68 páginas. El primer intento falló con `ENOENT … export/500.html` por la ruta `/500`; se renombró a `/error-servidor` |
| Build backend | `backend/` | `npm run build` | `OK` |
| Auditor PrimeReact | `frontend/` | `py -I ../.claude/skills/primereact-guardian/scripts/audit_primereact.py .` | `0 errores, 0 avisos` |
| Contrato MDES | skill MDES | `node scripts/validate-config.mjs …/motion/mdes.config.json` | `OK` (`unsch-system-states · M2 · svg-css`) |
| Auditoría de movimiento | skill MDES | `node scripts/audit-motion.mjs …/motion` | `0 errores, 0 avisos` |

## 3. Navegador (`localhost:3100`)
- **Galería `/estados-sistema`:** se renderizan las 16 ilustraciones, el skeleton en 5 variantes, los vacíos, éxito, segundo plano y las 9 tarjetas de error.
- **Fallo de red (evento):** banner "No podemos contactar al servidor"; "Reintentar conexión" lo oculta porque `/health` responde (503 cuenta como servidor alcanzable).
- **Versión mínima (evento):** `alertdialog` con foco en "Actualizar ahora" y versiones `0.1.0` → `9.0.0`.
- **Carga global con progreso:** `role=dialog`, foco atrapado, `aria-valuenow=40` a mitad y `body.overflow=hidden`; al terminar se cierra y restaura `overflow`.
- **503 (evento):** navega a `/mantenimiento?returnUrl=%2Festados-sistema`; "Comprobar disponibilidad" muestra "El sistema sigue en mantenimiento…" (health 503).
- **`/429?retryAfter=4&returnUrl=//evil.example`:** "Reintentar en 4 s" deshabilitado; a los 5 s "Reintentar" habilitado y "Ya puedes reintentar."; el `returnUrl` externo se descarta.
- **`/401?returnUrl=/intranet/matricula`:** foco en `role=alert`; enlace `/login?returnUrl=%2Fintranet%2Fmatricula`.
- **`/no-existe/ruta`:** 404 institucional con estado HTTP 404.
- **`/intranet/matricula` sin sesión:** redirige a `/login?returnUrl=%2Fintranet%2Fmatricula`.
- **Login simulado PRACTICANTE con ese `returnUrl`:** aterriza en `/intranet/matricula` y muestra 403 dentro del shell ("Tu perfil activo (Practicante UNSCH (SSU IS-480)) no incluye este módulo."). Un primer intento terminó en `/intranet` mientras había clics manuales en el panel; el reintento sin interferencia confirmó el comportamiento.
- **Sesión simulada + API real (401):** la sesión no se expulsa (protección para QA).
- **Móvil 375 px (`/403`):** `scrollWidth = clientWidth = 375`; botones apilados a ancho completo.
- **Consola:** solo respuestas 401/403 de la API real a tokens simulados; sin errores de JavaScript.

## 4. No verificado
- `EmptyState zero-inbox` dentro de `/intranet/notificaciones`: con sesión simulada la bandeja depende de la API real y no se vació (el componente sí se verificó en la galería).
- `X-Request-Id` en una respuesta 500 real del backend y un `Retry-After` real (el backend actual no emite 429 fuera del login).
- `global-error.tsx` y `ForceUpdateGate` ante un *ChunkLoadError* real (requiere un despliegue nuevo con una pestaña abierta).
