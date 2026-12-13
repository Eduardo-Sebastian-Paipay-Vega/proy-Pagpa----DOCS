# Evidencias de Pruebas — `SDD-2026-042`

> Solo resultados realmente observados el 2026-11-27 tras la edición final del código.

## 1. Calidad técnica

| Comando | Resultado observado |
|---|---|
| `cd frontend && npm run lint` | Exit 0 — `0 errors, 2 warnings` (ambas preexistentes: `app/layout.tsx:42` `no-page-custom-font`; `kiosco-staff.service.ts:18` variable sin uso) |
| `cd frontend && npm run worker:check` (`tsc -p tsconfig.worker.json`) | Exit 0 |
| `cd frontend && npm run build` (`next build`) | Exit 0 — todas las rutas compiladas, incluidas `/verificar`, `/verificar/[token]`, `/verificar/credencial/[codigo]`, `/tramites/consulta`, `/kiosco`, `/login` |
| `cd frontend && npm run build:vinext` | Exit 0 — `Build complete.`; el bundle `dist/server/_next/static/worker-entry-*.js` contiene `noindex, nofollow` |
| `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `0 error(es), 0 aviso(s)` |

## 2. Reglas de prefijos (`lib/seo/indexing-rules.ts`)

Script temporal (fuera del repo) con `node --experimental-strip-types` (Node v26.12.1): **17/17 casos OK** — p. ej. `/` y `/niveles` → indexables; `/login`, `/intranet/perfil`, `/kiosco`, `/api/v1/public/verify/x` → noindex; `/loginx`, `/verificarx` → no coinciden; `/verificar/abc`, `/tramites/consulta`, `/activar-cuenta`, `/restablecer-clave` → `no-referrer`.

## 3. HTML real (`next start -p 3100`, build de `next build`)

| Ruta | HTTP | `robots` / `googlebot` | `referrer` |
|---|---|---|---|
| `/`, `/niveles`, `/admision`, `/servicios`, `/por-que-elegirnos`, `/noticias`, `/testimonios`, `/contacto` | 200 | — (indexables, **CA-04 OK**) | — |
| `/login` | 200 | `noindex, follow` | — |
| `/intranet`, `/kiosco`, `/activar-cuenta`, `/activar-apoderado`, `/recuperar-clave`, `/restablecer-clave` | 200 | `noindex, nofollow` (**CA-02 OK**) | — |
| `/verificar`, `/verificar/token-falso`, `/verificar/credencial/cod-falso`, `/tramites/consulta` | 200 | `noindex, nofollow` | `no-referrer` (**CA-01 OK**) |

- `preview_logs` del servidor: sin errores. Captura de `/verificar`: la vista renderiza igual que antes.

## 4. Auditor `/busqueda`

- `autopilot busqueda auditar --url http://localhost:3100 --strict` → exit 1 por **SEO-CORE-001** (falta `docs/seo/seo-config.json`), hallazgo preexistente fuera del alcance de la Fase 1. Puntuación del CLI sin cambio (43/100): el CLI no mide `robots` por ruta.

## 5. No verificado

- **CA-03 (cabeceras del Worker en Cloudflare):** no se ejecutó `wrangler dev` ni despliegue; solo verificado por tipado (`worker:check`), build vinext y prueba de las reglas. Pendiente comprobar con `curl -I https://staging.pagpa.org/verificar/x` tras el despliegue de `dev`.
- Soft-404 de `/verificar/token-falso` (HTTP 200): esperado; queda mitigado por `noindex` y se corrige en Fase 2 (SEO-BE-001/FE-001).
- Envío de Mesa de Partes con Turnstile bajo `Referrer-Policy: no-referrer`: no probado en navegador con backend real.

## 6. Verificación posterior (2026-11-27, durante `SDD-2026-043`)

- **CA-03 verificado en local con el Worker real** (`vite preview`, vinext + workerd): `X-Robots-Tag: noindex, nofollow` en `/login`, `/intranet`, `/verificar/abc`, `/tramites/consulta` y `/api/v1/*`; `Referrer-Policy: no-referrer` en `/verificar/*` y `/tramites/*`; `/` y `/niveles` sin `X-Robots-Tag`. Evidencia en [`../SDD-2026-043/TESTING.md`](../SDD-2026-043/TESTING.md). Sigue pendiente la comprobación en `staging.pagpa.org`.
