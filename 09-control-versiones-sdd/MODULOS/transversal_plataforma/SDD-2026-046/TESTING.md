# Evidencias de Pruebas — `SDD-2026-046`

> Solo resultados observados el 2026-11-27 tras la edición final del código. Builds y servidor en copia aislada del frontend (junction de `node_modules` retirada al terminar); la copia incluía también cambios en curso de otra sesión (portal de `squad_5_secretaria`), que no forman parte de este expediente.

## 1. Calidad técnica

| Comando | Resultado |
|---|---|
| `npm run lint` | `0 errors, 1 warning` (`kiosco-staff.service.ts`, ajeno) |
| `npx tsc --noEmit` | Exit 0 |
| `npm run worker:check` | Exit 0 |
| `audit_primereact.py frontend` | `0 error(es), 0 aviso(s)` |
| `npx next build` (copia aislada) | `BUILD_OK` |
| `npm run build:vinext` (copia aislada) | Exit 0; `dist/client` contiene `favicon.ico`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` |
| `seo-cli.mjs auditar --strict --url <build>` | Exit 0 · `0 errores, 0 avisos` · 89/100 |

## 2. CSP (CA-01)

- `grep fonts.g` en `frontend/worker/index.ts` y `frontend/public/_headers`: 0 coincidencias.
- Ambas políticas siguen idénticas entre sí; directivas resultantes `style-src 'self' 'unsafe-inline'; font-src 'self' data:`.

## 3. Accesibilidad del pie (CA-02)

| Lighthouse móvil `/` | Resultado |
|---|---|
| Solo `aria-hidden` en el texto `in` | `label-content-name-mismatch` **seguía fallando** (axe cuenta el texto visible aunque esté oculto a lectores) |
| Glifo `in` como trazo SVG + `aria-label` del destino real | Accesibilidad **100**, sin `label-content-name-mismatch` |

- Ambos enlaces: `aria-label="Portal Institucional UNSCH (abre en una pestaña nueva)"`.
- Captura del pie: iconos `in` y X sin diferencia visible respecto a la versión anterior.

## 4. Iconos (CA-03, CA-04)

- Generados: `favicon.ico` (PNG 16/32/48), `icon-192.png` (192×192), `icon-512.png` (512×512), `apple-touch-icon.png` (180×180); escudo blanco sobre `#6B1D2F`, revisados visualmente (legibles también a 16 px).
- `<head>` de `/`: `icon /favicon.ico 48x48`, `icon /icon-192.png 192x192`, `apple-touch-icon /apple-touch-icon.png 180x180`.
- `tests/seo/`: **13/13** contra el build nuevo. Prueba negativa contra `https://pagpa.org` (sin el cambio): las dos pruebas de iconos **fallan** (`favicon.ico` 404 en producción).

## 5. Lighthouse restante

- `errors-in-console`: único error `GET /api/v1/public/portal/0425892` → 404 en el servidor local sin backend. En producción ese endpoint responde 200 (comprobado con `curl`). No es un defecto del sitio.

## 6. No verificado

- Paso de CI en GitHub Actions tras el push.
- Cabeceras CSP servidas por el Worker desplegado.
