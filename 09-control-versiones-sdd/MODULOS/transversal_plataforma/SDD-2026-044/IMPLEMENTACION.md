# Registro de Implementación — `SDD-2026-044`

## 1. Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/app/layout.tsx` | `Roboto` y `Roboto_Condensed` desde `next/font/google` (variables `--font-roboto-nf`, `--font-roboto-condensed-nf`, `display: 'swap'`, `preload: false`); se eliminan el `<link>` a Google Fonts y sus `preconnect`. |
| `frontend/app/globals.css` | `--font-roboto` y `--font-roboto-condensed` apuntan a las variables de `next/font`, con el mismo fallback anterior. |
| `tests/seo/seo.test.mjs` | **Nuevo.** 12 pruebas `node:test` sin dependencias (ver `tests/seo/README.md`). |
| `tests/seo/README.md` | **Nuevo.** Alcance, ejecución y variables (`SEO_BASE_URL`, `SEO_SITE_URL`, `SEO_FRONTEND_DIR`). |
| `.github/workflows/ci.yml` | Paso `Pruebas SEO (tests/seo, SDD-2026-044)` tras `npm run build` en el job `frontend`. |
| `docs/arquitectura/routes-map.json` | **Nuevo.** Generado con `routes-cli init` + `extract --merge`; se quitó la entrada duplicada `/login` (plantilla, `PLANNED`) y se anotó `purpose` en `/noticias/[slug]`, `/verificar/**` (con `RF-60`) y `/tramites/consulta`. |
| `docs/seo/seo-config.json` | **Nuevo.** Títulos y descripciones tomados del HTML construido; dominio `https://pagpa.org`, OG `hero-pabellon.png`, logo `emblema-unsch.png`, tema `#6B1D2F`, `Disallow: /api/`, 301 `www` → apex. Las rutas noindex van en `noindexPages` (sin canonical), no en `pages`. |

## 2. Decisiones

- **Fuentes variables en lugar de pesos fijos (desvío del `PLAN.md`):** con `weight` fijo, `next build` falló en el cargador de `next/font` (`TypeError: Cannot read properties of null (reading '1')`). Roboto y Roboto Condensed tienen versión variable (eje `wght` 100–900), que cubre los pesos usados (300–900) y es como ya se cargan Inter y Outfit.
- **`preload: false`:** antes, estas familias se descargaban solo cuando una regla CSS las usaba; se conserva ese comportamiento para no precargar fuentes en la intranet.
- **`seo-config.json` a mano y no con `busqueda iniciar`:** la plantilla de `iniciar` genera títulos, logo (`/logo.png`) y OG (`/og/default.jpg`) que no existen.
- **`noindexPages` separado:** el CLI exige canonical y `ogImage` en todo `pages[]`; las rutas noindex no deben declarar canonical (`SDD-2026-042`), así que se documentan aparte.
- **CSP sin cambio:** `fonts.googleapis.com` / `fonts.gstatic.com` siguen permitidos en `frontend/worker/index.ts` y `frontend/public/_headers`; retirarlos queda como cambio aparte.

## 3. Referencias Git

- **Base:** `19af9f88` (`dev`), con `SDD-2026-042` y `SDD-2026-043` sin confirmar en el árbol.
- **Commit:** pendiente de autorización.
- **Reversión:** `git revert <commit>`.
