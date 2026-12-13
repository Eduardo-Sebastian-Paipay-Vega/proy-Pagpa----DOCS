# Evidencias de Pruebas — `SDD-2026-043`

> Solo resultados observados el 2026-11-27 tras la edición final del código.

## 1. Calidad técnica (repositorio)

| Comando | Resultado |
|---|---|
| `npm run lint` | `0 errors, 2 warnings` (ambas preexistentes) |
| `npx tsc --noEmit` | Exit 0 |
| `npm run worker:check` | Exit 0 |
| `audit_primereact.py frontend` | `0 error(es), 0 aviso(s)` |
| `npm run build` (en `frontend/`) | Exit 0; rutas nuevas `/robots.txt` (○), `/sitemap.xml` (ƒ), `/manifest.webmanifest` (○), `/noticias` y `/noticias/[slug]` (ƒ) |
| `autopilot busqueda extraer --json` | `hasRobots`, `hasSitemap`, `hasManifest`, `hasOpenGraph`, `hasJsonLd`, `hasCanonical`: `true`; `jsonLdErrors: []` |

> **Interferencia detectada:** tres procesos `next dev` de otras sesiones escriben en `frontend/.next` y sobrescribieron los chunks del build (`Cannot find module './vendor-chunks/next.js'`). Por eso las pruebas HTTP se repitieron sobre una **copia aislada** del frontend (scratchpad, `node_modules` enlazado por junction ya retirada) con el mismo código: `next build` exit 0 y `vite build` (vinext) `Build complete.`

## 2. HTML real — `next start` (copia aislada)

- **8 rutas públicas:** título y descripción únicos, `canonical` y `og:url` = `https://pagpa.org<ruta>`, sin `robots` (**CA-01, CA-03 OK**).
- `/login`, `/verificar`, `/intranet`: sin canonical; `noindex` de la Fase 1 intacto (**CA-07 OK**).
- `/robots.txt`: `Allow: /`, `Disallow: /api/`, `Sitemap: https://pagpa.org/sitemap.xml`. `/sitemap.xml`: 200 `application/xml`, 8 URL públicas, sin rutas privadas (**CA-02 OK**). `/manifest.webmanifest`: 200.
- **Con API simulada** (stub local con una noticia ficticia, fuera del repo, `CORE_API_URL=http://localhost:3199`):
  - `/noticias` 200 con el título de la noticia en el HTML inicial; `/noticias/noticia-prueba-seo` 200 con cuerpo en el HTML inicial, `<title>` propio, canonical, `og:type=article`, `article:published_time`.
  - JSON-LD parseado: `EducationalOrganization+School`, `NewsArticle`, `BreadcrumbList` (**CA-04 OK**).
  - `/noticias/no-existe-xyz` → **404** con `noindex`; sitemap incluye la noticia con `lastmod` (**CA-05 OK**).
- **Sin API:** `/noticias` 200 (la vista reintenta en cliente); `/noticias/x` → 500 (no soft-404).
- Capturas de `/niveles` y del detalle de noticia: las vistas renderizan igual. Consola: un 404 de `/favicon.ico` (archivo inexistente también antes del cambio).

## 3. Worker real — `vite preview` (vinext + workerd, copia aislada)

| Prueba | Resultado |
|---|---|
| `Host: www.localhost:3102` `/niveles?a=1` | **301** → `http://localhost:3102/niveles?a=1` (**CA-06 OK**) |
| `/`, `/niveles` | 200, sin `X-Robots-Tag` |
| `/login`, `/intranet` | 200, `X-Robots-Tag: noindex, nofollow` |
| `/verificar/abc`, `/tramites/consulta` | 200, `X-Robots-Tag: noindex, nofollow`, `Referrer-Policy: no-referrer` |
| `/api/v1/public/portal/x` | 503 (sin `sms-api` local) con `X-Robots-Tag: noindex, nofollow` |
| `/noticias/x` | 500 con `ServerApiError: HTTP 503` desde el binding `API` → la ruta `cloudflare:workers` funciona en workerd |

Esto también cierra localmente el **CA-03 de `SDD-2026-042`**.

## 4. No verificado

- Despliegue real en `staging.pagpa.org` / `pagpa.org` y datos reales de `sms-api` vía binding.
- Validación externa (Rich Results Test, Search Console) — requiere el sitio publicado.
