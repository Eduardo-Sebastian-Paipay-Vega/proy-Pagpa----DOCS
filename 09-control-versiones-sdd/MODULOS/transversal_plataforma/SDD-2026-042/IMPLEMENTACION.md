# Registro de Implementación — `SDD-2026-042`

## 1. Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/lib/seo/indexing-rules.ts` | **Nuevo.** `NOINDEX_PATH_PREFIXES`, `NO_REFERRER_PATH_PREFIXES` y `matchesPathPrefix()` (coincidencia por segmento completo). Sin imports. |
| `frontend/lib/seo/noindex-metadata.ts` | **Nuevo.** `NOINDEX_NOFOLLOW_ROBOTS` y `NOINDEX_FOLLOW_ROBOTS` (`Metadata['robots']`, con `googleBot`). |
| `frontend/app/(intranet)/layout.tsx` | `export const metadata = { robots: NOINDEX_NOFOLLOW_ROBOTS }` — cubre `/intranet/*`, `/activar-*`, `/recuperar-clave`, `/restablecer-clave`. |
| `frontend/app/(intranet)/login/page.tsx` | `robots: NOINDEX_FOLLOW_ROBOTS`. |
| `frontend/app/kiosco/page.tsx` | `robots: NOINDEX_NOFOLLOW_ROBOTS`. |
| `frontend/app/(landing)/verificar/layout.tsx` | **Nuevo.** `robots` noindex + `referrer: 'no-referrer'` (cubre también `[token]`, que es `'use client'`). |
| `frontend/app/(landing)/tramites/layout.tsx` | **Nuevo.** Igual que el anterior para Mesa de Partes. |
| `frontend/worker/index.ts` | `X-Robots-Tag: noindex, nofollow` en `/api/v1/*` (salvo `101`) y en prefijos privados en cualquier entorno; `Referrer-Policy: no-referrer` forzado en rutas con token. Se mantiene el noindex global fuera de producción. |
| `.claude/launch.json` | Configuración `frontend-start-3100` (`next start -p 3100`) para verificar sin chocar con el puerto 3000 ocupado por otro proyecto. Herramienta local, no afecta al producto. |

## 2. Decisiones

- **D-01:** doble capa (meta + cabecera) porque `next dev`/`next start` no pasan por el Worker y los buscadores aplican cualquiera de las dos.
- **D-02:** `/login` en `noindex, follow` por defecto (el usuario aún no confirma la política); reversible cambiando una constante.
- **D-03:** `robots` en layouts para cubrir páginas `'use client'` sin tocar su UI ni convertirlas (eso es Fase 2).
- **D-04:** la respuesta de la API se reconstruye con el mismo `body` (stream, sin leerlo) para no alterar contratos; si `sms-api` ya envía `X-Robots-Tag`, se respeta.
- **D-05:** soft-404 de `/noticias/[slug]` diferido a Fase 2: requiere convertir la página a componente servidor junto con SEO-FE-001.

## 3. Referencias Git

- **Commit base:** `19af9f88` (`dev`).
- **Commit del cambio:** pendiente (sin commit por decisión del usuario).
- **Reversión:** antes del commit `git restore --source 19af9f88 -- frontend/app/(intranet)/layout.tsx frontend/app/(intranet)/login/page.tsx frontend/app/kiosco/page.tsx frontend/worker/index.ts .claude/launch.json` y eliminar los archivos nuevos listados; después del commit `git revert <hash>`.
