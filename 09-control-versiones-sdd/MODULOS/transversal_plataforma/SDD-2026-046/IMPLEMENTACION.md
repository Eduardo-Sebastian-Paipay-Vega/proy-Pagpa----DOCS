# Registro de Implementación — `SDD-2026-046`

## 1. Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/worker/index.ts`, `frontend/public/_headers` | CSP sin `https://fonts.googleapis.com` (`style-src`) ni `https://fonts.gstatic.com` (`font-src`). |
| `frontend/modules/landing/components/Footer.tsx` | Glifo `in` como SVG (`aria-hidden`); ambos iconos con `aria-label` del destino real («Portal Institucional UNSCH (abre en una pestaña nueva)»). |
| `frontend/public/favicon.ico` | **Nuevo.** ICO con PNG 16/32/48 px. |
| `frontend/public/apple-touch-icon.png`, `icon-192.png`, `icon-512.png` | **Nuevos.** Escudo blanco centrado sobre `#6B1D2F`, PNG con paleta. |
| `frontend/app/layout.tsx` | `icons`: `favicon.ico` (48×48), `icon-192.png`, `apple-touch-icon.png`. |
| `frontend/app/manifest.ts` | Iconos `icon-192.png` y `icon-512.png` (antes PNG/WebP no cuadrados). |
| `tests/seo/seo.test.mjs`, `tests/seo/README.md` | Prueba de iconos cuadrados en el manifiesto y nueva prueba de `favicon.ico` + `<link rel="icon">` cuadrados (13 pruebas). |

## 2. Decisiones

- **ID `SDD-2026-046`:** el expediente nació como `SDD-2026-045`, pero otra sesión registró en paralelo `SDD-2026-045` para el portal de `squad_5_secretaria`; se renumeró este para evitar la colisión.
- **Fondo `#6B1D2F` en los iconos:** `emblema-unsch.png` es un trazo blanco (invisible en pestañas claras) y `emblema-unsch-grabado.png` un trazo negro (invisible en pestañas oscuras); el escudo blanco sobre el borgoña institucional se lee en ambos temas.
- **SVG en lugar de `aria-hidden`:** axe/Lighthouse seguía marcando `label-content-name-mismatch` con el texto `in` oculto.
- **Destinos de redes sin cambiar:** ambos iconos (LinkedIn, X) enlazan a `https://www.unsch.edu.pe/`; no se inventaron URL de cuentas. Pendiente: confirmar cuentas oficiales.
- **Script de iconos:** de un solo uso (fuera del repositorio), con `sharp` ya presente en `frontend/node_modules`.

## 3. Referencias Git

- **Base:** `4f99ea7d` (`dev`).
- **Reversión:** `git revert <commit>`.
