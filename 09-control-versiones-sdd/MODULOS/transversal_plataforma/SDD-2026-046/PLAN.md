# Plan Técnico de Implementación — `SDD-2026-046`

## 1. Estrategia Técnica

- **CSP:** quitar `https://fonts.googleapis.com` de `style-src` y `https://fonts.gstatic.com` de `font-src` en las dos copias de la política (Worker y `_headers`), que deben seguir idénticas.
- **Pie:** el glifo `in` pasa a `aria-hidden` y el enlace se nombra por su destino real (`Portal Institucional UNSCH`); igual con el icono X, que apunta al mismo sitio. Sin cambios de clases ni de estructura visual.
- **Iconos:** script de un solo uso con `sharp` (ya instalado en `frontend/node_modules`) que centra `emblema-unsch.png` sobre un lienzo cuadrado. El ICO se arma con PNG embebidos (formato admitido por todos los navegadores actuales). `apple-touch-icon` con fondo `#FFFCF8` (iOS rellena la transparencia en negro).
- **Metadatos:** `icons.icon` = `favicon.ico` (48×48) + `icon-192.png`; `icons.apple` = `apple-touch-icon.png`; manifiesto con `icon-192.png` y `icon-512.png`.
- **Pruebas:** `/favicon.ico` 200 con `image/*`; cada icono del manifiesto con `sizes` cuadrado.

## 2. Dependencias e Impacto Cruzado

- La CSP está en modo `Report-Only`: retirar orígenes no puede bloquear nada, solo deja de permitirlos en informes.
- `emblema-unsch.png/.webp` siguen en uso por otras vistas; no se modifican.

## 3. Riesgos y Mitigación

| Riesgo | Prob. / Impacto | Mitigación |
|---|---|---|
| Algún recurso aún cargado desde Google Fonts | Baja / Baja | Búsqueda en el código y DOM sin `fonts.g*` (`SDD-2026-044`) |
| Escudo deformado o recortado en el icono | Baja / Media | `fit: contain`, revisión visual de los PNG generados |
| Cambio visual en el pie | Baja / Baja | Solo atributos ARIA; captura antes/después |

## 4. Plan de Pruebas Previsto

- `npm run lint`, `npx tsc --noEmit`, `npm run worker:check`, auditor PrimeReact.
- `next build` + `node --test tests/seo/` y `build:vinext` en copia aislada.
- Lighthouse móvil en `/` (accesibilidad).
- `busqueda auditar --strict`.

## 5. Estrategia de Reversión en Git

- **Commit base:** `4f99ea7d` (`dev`).
- **Reversión:** `git revert <commit>`.
