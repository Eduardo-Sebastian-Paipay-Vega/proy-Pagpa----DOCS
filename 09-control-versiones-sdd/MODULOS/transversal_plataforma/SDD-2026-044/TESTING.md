# Evidencias de Pruebas — `SDD-2026-044`

> Solo resultados observados el 2026-11-27 tras la edición final del código. Las mediciones son de laboratorio (máquina local, sin limitación de red ni CPU), no datos de campo (CrUX).

## 1. Calidad técnica (repositorio)

| Comando | Resultado |
|---|---|
| `npm run lint` | `0 errors, 1 warning` (`SYNC_BATCH_CHUNK_SIZE` en `squad_2_asistencia/services/kiosco-staff.service.ts`, ajeno a este cambio) |
| `npx tsc --noEmit` | Exit 0 |
| `npm run worker:check` | Exit 0 |
| `audit_primereact.py frontend` | `0 error(es), 0 aviso(s)` |
| `npx next build` (copia aislada) | `BUILD_OK` |
| `npm run build:vinext` (copia aislada, mismo código) | Exit 0, `Build complete.` |

> Igual que en `SDD-2026-043`, los builds y servidores se ejecutaron en copias aisladas del frontend (scratchpad) porque procesos `next dev` de otras sesiones escriben en `frontend/.next`. Las junctions de `node_modules` se retiraron al terminar.

## 2. Suite `tests/seo/` (CA-03)

| Escenario | Resultado |
|---|---|
| Contra el build **anterior** (sin este cambio, `SEO_BASE_URL`) | `11 pass / 1 fail`: solo falla «no cargan hojas de estilo externas de Google Fonts» (prueba negativa: la suite detecta la regresión) |
| Contra el build **nuevo**, levantando `next start` propio (`SEO_FRONTEND_DIR`) | `12 pass / 0 fail` |

## 3. Fuentes (CA-01, CA-02)

- HTML de las 8 rutas públicas: sin `fonts.googleapis.com` (prueba de la suite) y 0 `<link>` a Google Fonts en el DOM.
- Valores computados en `/` (build nuevo): `--font-roboto` = `"Roboto","Roboto Fallback","Roboto",Arial,sans-serif`; `--font-roboto-condensed` = `"Roboto Condensed","Roboto Condensed Fallback",…`; `h1` en `Roboto`. `document.fonts` cargadas: `Roboto 100 900`, `Roboto Condensed 100 900`, `Outfit 100 900` (variables, autoalojadas en `/_next/static/media/*.woff2`).
- Capturas 1920×862 de `/` antes y después: sin diferencia visible (hero, navegación, botones y tipografía idénticos).

## 4. Rendimiento (laboratorio, `/`)

Recarga sin caché alternando versiones, LCP/FCP leídos con `PerformanceObserver`:

| Corrida | Antes LCP / FCP (ms) | Después LCP / FCP (ms) |
|---|---|---|
| 1 | 2352 / 440 | 1836 / 320 |
| 2 | 2208 / 360 | 2028 / 428 |
| 3 | 2064 / 432 | 1968 / 352 |
| **Media** | **2208 / 411** | **1944 / 367** |

- Antes, la hoja `css2?family=Roboto+Condensed…` se descargaba en la ruta crítica (70–146 ms por carga); después no hay petición a orígenes de Google.
- Trazas de rendimiento: el ahorro estimado por recursos que bloquean el render pasó de 124–310 ms (antes) a 0 ms (después). CLS 0,00 en ambos.
- La mejora de LCP (~12 %) cae dentro de la variabilidad de la máquina; el resultado robusto es la eliminación del recurso bloqueante.

## 5. Lighthouse (móvil, laboratorio)

| Categoría | Antes | Después |
|---|---|---|
| Accesibilidad | 100 | 100 |
| Buenas prácticas | 96 | 96 |
| SEO | 100 | 100 |

Fallos idénticos en ambos (preexistentes, fuera de alcance): `errors-in-console` y `label-content-name-mismatch` (enlace UNSCH con `aria-label="LinkedIn / Portal Institucional UNSCH"`).

## 6. Toolkit (CA-05)

| Comando | Resultado |
|---|---|
| `routes-cli.mjs init` + `extract --merge` | 73 rutas frontend, 128 endpoints REST, 1 WebSocket |
| `routes-cli.mjs audit` | `0 errores, 89 avisos` (rutas internas sin RF/roles anotados: fuera de alcance) |
| `seo-cli.mjs auditar --strict` | Exit 0 · `0 errores bloqueantes, 0 avisos` · puntuación interna **89/100** |
| `seo-cli.mjs auditar --strict --url <build nuevo>` | Exit 0 · `0 errores, 0 avisos` |

## 7. No verificado

- Paso de CI en GitHub Actions: no se ha ejecutado (no hay push). Se validó localmente el mismo comando.
- CWV de campo (CrUX / Search Console): requiere despliegue y tráfico real.
