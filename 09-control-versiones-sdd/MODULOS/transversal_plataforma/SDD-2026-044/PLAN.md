# Plan Técnico de Implementación — `SDD-2026-044`

## 1. Estrategia Técnica

- **Fuentes:** `next/font/google` con `Roboto` (300/400/500/700) y `Roboto_Condensed` (300/700/900), `display: 'swap'`, `variable` en `<html>`. En `globals.css`, las variables `--font-roboto` / `--font-roboto-condensed` pasan a apuntar a las variables de `next/font` con el mismo fallback. Se elimina el `<link>` externo y sus `preconnect`.
- **tests/seo:** `node:test` + `fetch` nativo (Node 22 en CI). La suite arranca `next start` sobre el build existente en un puerto libre (o usa `SEO_BASE_URL` si se define) y comprueba los criterios de las Fases 1–2. Sin dependencias nuevas.
- **CI:** paso `node --test ../tests/seo/` tras `npm run build` en el job `frontend`.
- **Docs:** `routes-map.json` con `routes-cli extract --merge` (inventario real) y anotación de `purpose` en rutas públicas no indexables; `seo-config.json` escrito a mano con el esquema del CLI y los valores reales (no la plantilla genérica de `iniciar`, que inventaría títulos, logo y OG).
- **Medición:** Lighthouse (Chrome DevTools MCP) sobre `next start` de una copia aislada, antes y después, misma máquina y condiciones.

## 2. Dependencias e Impacto Cruzado

- Depende de `next/font` (ya usado para Inter/Outfit, soportado por vinext).
- Impacta a todo el sitio (layout raíz) en tipografía: misma familia, distinto origen.

## 3. Riesgos y Mitigación

| Riesgo | Prob. / Impacto | Mitigación |
|---|---|---|
| Cambio de métrica tipográfica (layout shift o ancho distinto) | Baja / Media | Mismas familias y pesos; capturas y `font-family` computada antes/después |
| Suite SEO frágil en CI (puerto, arranque) | Media / Media | Espera activa con tiempo límite, puerto aleatorio, cierre garantizado del proceso |
| Interferencia de `next dev` ajenos en `.next` | Alta (local) / Media | Verificación local en copia aislada; CI usa runner limpio |
| Números de Lighthouse de laboratorio no representan campo | Alta / Baja | Se reportan como laboratorio, no como CWV de campo |

## 4. Plan de Pruebas Previsto

- `cd frontend && npm run lint && npx tsc --noEmit && npm run worker:check && npm run build && npm run build:vinext`
- `node --test tests/seo/` contra el build (copia aislada) y prueba negativa (romper un control y ver que falla).
- `autopilot busqueda auditar --strict`
- Lighthouse antes/después en `/`.

## 5. Estrategia de Reversión en Git

- **Commit base:** `19af9f88` (`dev`), con `SDD-2026-042/043` sin confirmar en el árbol.
- **Reversión:** `git revert <commit>`; antes del commit, `git restore --source 19af9f88 -- frontend/app/layout.tsx frontend/app/globals.css .github/workflows/ci.yml` (cuidando conservar los cambios de 043 en `layout.tsx`) y borrar los archivos nuevos.
