# Implementación — `SDD-2026-016`

## Archivos nuevos
- `frontend/modules/shared/system-states/index.ts`
- `frontend/modules/shared/system-states/lib/{system-events,navigation,version}.ts`
- `frontend/modules/shared/system-states/motion/{mdes-base.css,system-states.css,mdes.config.json}`
- `frontend/modules/shared/system-states/components/{StateIllustration,SystemStateLayout,StateAction,FullPageLoader,SkeletonScreen,EmptyState,SuccessState,BackgroundProcessingState,ErrorScreen,OfflineIndicator,ForceUpdateGate,SystemStatesRoot,SystemPageFrame,SystemStatesGallery}.tsx`
- `frontend/app/{not-found,error,global-error}.tsx`
- `frontend/app/(system)/layout.tsx` y `page.tsx` en `400/`, `401/`, `403/`, `429/`, `error-servidor/`, `502/`, `504/`, `mantenimiento/`, `offline/` y `estados-sistema/`
- `frontend/app/(intranet)/intranet/{loading,error,not-found}.tsx`

## Archivos modificados
| Archivo | Cambio |
|---|---|
| `frontend/modules/shared/api/{client,index}.ts` | `ApiError`, `isApiError`, `apiFetch`; `parseEnvelope` lanza `ApiError` con `status`, `code`, `X-Request-Id` y `Retry-After`; eventos 503, versión y red |
| `frontend/modules/squads/squad_1_core/SessionProvider.tsx` | `apiFetch`; `renewOrExpire` (401/403 del refresh → `/401?returnUrl=`, salvo sesión simulada o fallo de red); `/login?returnUrl=`; `SessionGate` con `FullPageLoader` |
| `frontend/modules/squads/squad_1_core/components/LoginView.tsx` | Vuelve al `returnUrl` interno de `/intranet`; el error de red tiene su propio mensaje |
| `frontend/modules/squads/squad_1_core/components/NotificationsCenterPanel.tsx` | Bandeja vacía con `EmptyState zero-inbox` ("Ver todas" desde "No leídas"); se retira el import `Bell` sin uso |
| `frontend/modules/intranet/components/IntranetShell.tsx` | `isForbiddenRoute` + `ErrorScreen 403` dentro de `<main>` |
| `frontend/app/layout.tsx` | CSS de movimiento y `<SystemStatesRoot />` |
| `frontend/next.config.mjs` | `env.NEXT_PUBLIC_APP_VERSION` desde `package.json` |
| `backend/src/app.ts` | Middleware `X-Request-Id`; `exposedHeaders` CORS |
| `backend/src/core/http/errors.ts` | Log del error 500 con `requestId` |

## Cómo probar cada estado
| Estado | Cómo |
|---|---|
| 404 | Cualquier URL inexistente |
| 400 / 401 / 403 / 429 / 500 / 502 / 504 / 503 / offline | `/400`, `/401?returnUrl=/intranet`, `/403`, `/429?retryAfter=10`, `/error-servidor?ref=abc`, `/502`, `/504`, `/mantenimiento?hasta=18:00`, `/offline` |
| 403 de ruta | Sesión con un rol sin el módulo y abrir su URL |
| 401 en uso | Expirar la cookie de refresh y hacer una petición en la intranet |
| Sin conexión | DevTools → Network → Offline, o "Evento: fallo de red" en `/estados-sistema` |
| 503 / versión | Botones de evento en `/estados-sistema`; en real, una respuesta 503 o el header `X-Min-App-Version` mayor que la versión de `frontend/package.json` |
| Skeleton, carga, vacíos, éxito, segundo plano | `/estados-sistema` (solo `next dev`) |

## Referencias Git
Base `d3bf75dc` (`sebas`). Sin commit.
