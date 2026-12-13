# Plan Técnico de Implementación — `SDD-2026-043`

## 1. Estrategia Técnica

- **Separación servidor/cliente:** cada `page.tsx` `'use client'` del landing se mueve con `git mv` a `frontend/modules/landing/views/<Nombre>View.tsx` (Feature-First) y `page.tsx` pasa a ser componente servidor que exporta `metadata` y renderiza la vista. El JSX no cambia.
- **Metadatos:** `buildPublicMetadata({ title, description, path })` en `lib/seo/site.ts` produce `title`, `description`, `alternates.canonical`, `openGraph` y `twitter` coherentes. Sin `title.template` en la raíz para no duplicar el sufijo de los títulos de la intranet; sin canonical en la raíz para que las rutas privadas no hereden un canonical falso.
- **Datos de noticias en servidor:** `lib/server/api-fetch.ts` usa el binding `API` vía `import('cloudflare:workers')` (soporte nativo de vinext) y, fuera de workerd (`next build/start/dev`), la URL absoluta `CORE_API_URL` o `NEXT_PUBLIC_CORE_API_URL`. El sobre `{ success, data }` se interpreta sin efectos de navegador. El mapeo DTO → modelo se reutiliza del servicio cliente.
- **Noticias:** el listado recibe `initialArticles` (si la API falla, la vista conserva su carga en cliente). El detalle hace la consulta en servidor: `notFound()` si el feed responde y no existe el slug; si la API falla, se lanza el error (5xx, no soft-404).
- **robots.txt:** `Allow: /`, `Disallow: /api/`. Las rutas con `noindex` no se bloquean a propósito: si el rastreador no puede leerlas no verá el `noindex` (guía de Google Search Central).
- **sitemap.xml:** dinámico (`force-dynamic`) para no congelar la lista de noticias del momento del build.
- **301:** el Worker redirige `www.<host>` → `<host>` antes de cualquier otra lógica.

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `GET /api/v1/public/portal/:codigoModular` (sin autenticación), binding `API` (`sms-api`), `vinext` ≥ soporte `cloudflare:workers`.
- **Impacta a:** Squad 5 (landing/noticias). Sin cambios de contratos ni de backend.

## 3. Riesgos y Mitigación

| Riesgo | Prob. / Impacto | Mitigación |
|---|---|---|
| `import('cloudflare:workers')` rompe `next build` | Media / Alta | Especificador en variable + `webpackIgnore`/`@vite-ignore` + `try/catch` |
| Build intenta llamar a la API | Media / Media | `dynamic = 'force-dynamic'` en noticias y sitemap |
| Diferencias visuales al mover las vistas | Baja / Media | `git mv` sin tocar el JSX; captura comparativa |
| Canonical a un dominio equivocado | Media / Alta | `NEXT_PUBLIC_SITE_URL` configurable; dominio pendiente de confirmación del usuario |

## 4. Plan de Pruebas Previsto

- `cd frontend && npm run lint && npm run build && npm run worker:check && npm run build:vinext`
- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`
- HTML/HTTP real con `next start -p 3100`: títulos únicos, canonical, OG, JSON-LD, robots, sitemap, 404 de slug.
- Prueba unitaria del redirect `www` (script temporal).

## 5. Estrategia de Reversión en Git

- **Commit base:** `19af9f88` (`dev`, con los cambios de `SDD-2026-042` sin confirmar en el árbol).
- **Reversión:** `git revert <commit>`; antes del commit, `git restore --source 19af9f88 -- <ruta>` para los modificados, `git mv` inverso para las vistas y borrar los archivos nuevos.
