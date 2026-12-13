# Registro de Implementación — `SDD-2026-043`

## 1. Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/lib/seo/site.ts` | **Nuevo.** `SITE_URL` (`NEXT_PUBLIC_SITE_URL`, por defecto `https://pagpa.org`), identidad, `absoluteUrl()`, `buildPublicMetadata()`. |
| `frontend/lib/seo/json-ld.tsx` | **Nuevo.** `<JsonLd>` (escapa `<`), `organizationJsonLd()`, `breadcrumbJsonLd()`. |
| `frontend/lib/server/api-fetch.ts` | **Nuevo.** `serverPublicGet()`: binding `API` (`cloudflare:workers`) o `CORE_API_URL`/`NEXT_PUBLIC_CORE_API_URL`. |
| `frontend/modules/landing/services/portal-public.mapper.ts` | **Nuevo.** Mapeo puro DTO → modelo y `findNoticiaInFeed()` (extraídos del servicio). |
| `frontend/modules/landing/services/portal-public.service.ts` | Usa el mapper (comportamiento cliente idéntico). |
| `frontend/modules/landing/services/portal-public.server.ts` | **Nuevo.** `getPublicPortalFeedServer()`. |
| `frontend/modules/landing/types/portal-public.types.ts` | Campo opcional `fechaPublicacionIso`. |
| `frontend/modules/landing/views/{Niveles,Admision,Servicios,PorQueElegirnos,Testimonios,Contacto}View.tsx` | Movidos con `git mv` desde `app/(landing)/*/page.tsx`; solo cambia el nombre de la función. |
| `frontend/modules/landing/views/NoticiasView.tsx` | Movido; prop `initialArticles` (omite la carga en cliente si llega). |
| `frontend/modules/landing/views/NoticiaDetailView.tsx` | Movido; recibe `noticia`/`relacionadas` del servidor (sin `useEffect` ni estado de carga). |
| `frontend/app/(landing)/{niveles,admision,servicios,por-que-elegirnos,testimonios,contacto}/page.tsx` | **Nuevos** componentes servidor con `buildPublicMetadata`. |
| `frontend/app/(landing)/noticias/page.tsx`, `noticias/[slug]/page.tsx` | **Nuevos.** SSR, `force-dynamic`, `generateMetadata`, `notFound()`, JSON-LD `NewsArticle` + `BreadcrumbList`, `React.cache` para una sola consulta. |
| `frontend/app/(landing)/page.tsx` | Metadatos con canonical `/`. |
| `frontend/app/(landing)/layout.tsx` | JSON-LD `EducationalOrganization`. |
| `frontend/app/layout.tsx` | `metadataBase`, OG/Twitter base, iconos PNG y `apple`. |
| `frontend/app/{robots,sitemap,manifest}.ts` | **Nuevos.** |
| `frontend/worker/index.ts` | 301 `www.<host>` → `<host>`. |
| `.claude/launch.json` | Se mantiene solo `frontend-start-3100`; las configuraciones temporales de la copia aislada se retiraron. |

## 2. Decisiones

- **D-01:** dominio canónico `https://pagpa.org` asumido (pendiente de confirmación del usuario); cambiable con `NEXT_PUBLIC_SITE_URL` sin tocar código.
- **D-02:** sin `title.template` ni canonical en el layout raíz: evitaría sufijos duplicados en la intranet y canonicals falsos en rutas privadas.
- **D-03:** `robots.txt` no bloquea las rutas `noindex` (si se bloquean, el rastreador no lee el `noindex`); solo `/api/`.
- **D-04:** el detalle de noticia lanza error si la API falla (5xx), y 404 solo si la API responde sin ese slug.
- **D-05:** `manifest` con `display: 'browser'` para no alterar instalación PWA ni el kiosco.
- **D-06:** las vistas se movieron a `modules/landing/views/` (Feature-First) sin cambios de JSX para minimizar regresiones visuales.

## 3. Referencias Git

- **Commit base:** `19af9f88` (`dev`), con `SDD-2026-042` aún sin confirmar en el árbol.
- **Commit del cambio:** pendiente.
- **Reversión:** `git revert <hash>` tras el commit; antes, `git restore --staged --worktree` de los archivos listados y eliminar los nuevos.
- **Fuera de este cambio:** `frontend/modules/squads/squad_2_asistencia/components/KioscoPorteriaView.tsx` aparece modificado por otra sesión; no se tocó ni debe incluirse en este commit.
