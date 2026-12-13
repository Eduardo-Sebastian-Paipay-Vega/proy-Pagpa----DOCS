# Especificación del Cambio — `SDD-2026-016`

| Campo | Valor |
|---|---|
| **ID_CAMBIO** | `SDD-2026-016` |
| **Versión objetivo** | `Sin liberar (v0.1.0-dev)` — MINOR |
| **Módulo real** | `transversal_plataforma` (frontend compartido y `backend/src/app.ts`), con impacto en `squad_1_core` (sesión, login, notificaciones) e `intranet` (shell) |
| **RF / CU** | Transversal. Toca `RF-01` (login: error de red distinto de credenciales), `RF-02` (sesión expirada → `/401` con `returnUrl`), `RF-04` (RBAC: 403 de ruta sin cerrar sesión), `RF-76` (bandeja vacía) y respeta el Kiosco offline-first (exento del banner y de la redirección 503) |
| **Rama** | `sebas` (base `d3bf75dc`) |
| **Fecha** | 2026-11-22 |
| **Estado** | Implementado y verificado localmente; sin commit |
| **Registro urgente** | No |

## 1. Problema / Motivación
- No existían `not-found.tsx`, `error.tsx`, `global-error.tsx` ni `loading.tsx`: una URL inexistente o una excepción de render mostraban la página por defecto de Next.
- El cliente HTTP lanzaba `Error` sin `status`: las vistas no podían distinguir 401, 403, 429, 5xx ni un fallo de red, y un 401 tras un refresh fallido no llevaba a ninguna pantalla.
- La intranet mostraba cualquier módulo aunque el rol activo no lo tuviera en su menú (solo el backend lo bloqueaba).
- No había detección de conectividad global, mantenimiento (503) ni versión obsoleta del cliente.
- El backend no devolvía un identificador de petición para soporte, y `Retry-After` no estaba expuesto por CORS.

## 2. Alcance
- **Base compartida** `frontend/modules/shared/system-states/`: `SystemStateLayout`, `StateIllustration` (16 ilustraciones SVG + CSS, contrato MDES M1/M2), `FullPageLoader` + `useBlockingTask`, `SkeletonScreen` (`table`, `cards`, `detail`, `form`, `page`), `EmptyState` (`first-use`, `no-results`, `zero-inbox`), `SuccessState`, `BackgroundProcessingState`, `ErrorScreen` (400/401/403/404/429/500/502/503/504) + `ApiErrorState`, `OfflineIndicator`/`OfflineScreen`, `ForceUpdateGate`/`ForceUpdateScreen`, `SystemStatesRoot`, `SystemPageFrame` y la galería QA `SystemStatesGallery` (solo `next dev`).
- **Rutas:** `/400`, `/401`, `/403`, `/429`, `/error-servidor` (500), `/502`, `/504`, `/mantenimiento` (503), `/offline`, `/estados-sistema` (QA; 404 en producción). Archivos especiales `app/not-found.tsx`, `app/error.tsx`, `app/global-error.tsx` y `app/(intranet)/intranet/{loading,error,not-found}.tsx`.
- **Interceptor central** (`modules/shared/api/client.ts`): `ApiError` (`status`, `code`, `traceId`, `retryAfterSeconds`), `apiFetch` (fallo de red → `ApiError(0)` + evento) y detección de 503 y `X-Min-App-Version`.
- **Sesión** (`SessionProvider.tsx`): `apiFetch` en todas las llamadas; refresh fallido (401/403) en `/intranet` → `/401?returnUrl=`; sin sesión → `/login?returnUrl=`; `SessionGate` con `FullPageLoader`. `LoginView` vuelve al `returnUrl` interno y distingue el error de red.
- **Shell:** 403 de ruta con la misma regla RBAC del menú (`getAuthorizedNavItemsForRole`).
- **Backend:** `X-Request-Id` por petición (también en el log de errores 500) y `exposedHeaders` CORS (`X-Request-Id`, `Retry-After`, `X-Min-App-Version`).

**Fuera de alcance:**
- No se crea endpoint de versión ni se emite `X-Min-App-Version` desde el backend: el gate queda listo y hoy se activa por *ChunkLoadError* tras un despliegue.
- No se añade rate limiting nuevo en el backend; el 429 se atiende cuando llegue.
- No se integran `SuccessState`, `BackgroundProcessingState` ni `EmptyState first-use/no-results` dentro de pantallas de cada squad (quedan disponibles y demostrados en la galería).
- La ruta 500 no es `/500`: Next reserva `500.html` y el build falla con `ENOENT` si existe `app/(system)/500`.

## 3. Criterios de aceptación
- **CA-1:** Una URL inexistente muestra el 404 institucional con estado HTTP 404.
- **CA-2:** `/401?returnUrl=/intranet/x` ofrece "Iniciar sesión" hacia `/login?returnUrl=%2Fintranet%2Fx`; tras iniciar sesión se vuelve a esa ruta. Los `returnUrl` externos (`//host`, `https://…`) se descartan.
- **CA-3:** Un rol sin el módulo en su menú ve 403 dentro del shell, con la sesión activa.
- **CA-4:** 429 deshabilita "Reintentar" durante `Retry-After` y lo habilita al terminar.
- **CA-5:** Un 503 del cliente central navega a `/mantenimiento?returnUrl=` (salvo en `/kiosco`); "Comprobar disponibilidad" consulta `/api/v1/health`.
- **CA-6:** Un fallo de red muestra un banner persistente que distingue "sin internet" de "servidor sin respuesta" y se oculta al recuperarse.
- **CA-7:** Una versión mínima superior o un *ChunkLoadError* muestran un `alertdialog` no descartable con foco en "Actualizar ahora".
- **CA-8:** El loader con progreso real expone `aria-valuenow`; sin progreso, la barra es indeterminada. Bloquea foco y scroll y los restaura.
- **CA-9:** Ninguna pantalla muestra stack ni mensaje crudo de BD; en 5xx solo una referencia (`X-Request-Id` o `digest`).
- **CA-10:** `npm run lint` (0 errores), `npx tsc --noEmit`, `next build`, backend `npm run build`, `validate-config.mjs` y `audit-motion.mjs` sin errores.
