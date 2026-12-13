# Especificación del Cambio — `SDD-2026-046`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-046` |
| **Versión objetivo / asociada** | Sin liberar (`PATCH`: limpieza de seguridad, accesibilidad e iconos) |
| **Módulo real** | `transversal_plataforma` (`frontend/worker/`, `frontend/public/`, `frontend/app/`) + `frontend/modules/landing/` |
| **Squad / Responsable** | Transversal / Agente (Claude Code) por encargo del equipo |
| **RF / RNF / CU vinculados** | RF-71 (portal web); RNF de seguridad y accesibilidad (WCAG 2.2 AA) |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | 2026-11-27 |
| **Estado** | Verificado |
| **Registro urgente posterior** | No |

## 2. Problema o Necesidad

Pendientes detectados al cerrar `SDD-2026-044`:

- **SEO-SEC-003:** la CSP (`Content-Security-Policy-Report-Only`) de `frontend/worker/index.ts` y `frontend/public/_headers` sigue permitiendo `https://fonts.googleapis.com` y `https://fonts.gstatic.com`, que ya no se usan desde `SDD-2026-044` (`SDD-2026-045` lo usa en paralelo el portal de `squad_5_secretaria`). Orígenes permitidos sin uso amplían la superficie de la política.
- **SEO-A11Y-001:** Lighthouse `label-content-name-mismatch` en el pie del landing: el enlace con texto visible `in` tiene `aria-label="LinkedIn / Portal Institucional UNSCH"` (WCAG 2.5.3). Además, ambos iconos sociales (`in`, X) apuntan a `https://www.unsch.edu.pe/`, por lo que los nombres «LinkedIn» y «X / Canal Oficial» no describen el destino.
- **SEO-ICON-001:** `https://pagpa.org/favicon.ico` responde 404 (observado en producción) y los iconos declarados (`emblema-unsch.png`, 1146×1373) no son cuadrados; Google Search exige favicon cuadrado y de tamaño múltiplo de 48 px.

> El fallo `errors-in-console` de Lighthouse se debe a `GET /api/v1/public/portal/0425892` → 404 en la verificación local sin backend; en producción ese endpoint responde 200. No es parte de este cambio.

## 3. Objetivo y Alcance

- **Dentro del alcance:**
  - Retirar los orígenes de Google Fonts de ambas CSP, sin tocar el resto de directivas.
  - Nombre accesible del enlace del pie que contenga lo visible o que excluya el glifo decorativo, y que describa el destino real.
  - `favicon.ico` cuadrado (16/32/48 px), `apple-touch-icon.png` (180 px) e iconos cuadrados 192/512 px para el manifiesto, generados desde `emblema-unsch.png` sin alterar el escudo.
  - Pruebas en `tests/seo/` para `favicon.ico` y los iconos cuadrados del manifiesto.
- **Fuera del alcance:** cambiar el diseño del pie o inventar URL de redes sociales (requiere las cuentas oficiales).

## 4. Archivos Reales Afectados

| Capa | Ruta | Tipo |
|---|---|---|
| Worker / CSP | `frontend/worker/index.ts`, `frontend/public/_headers` | Modificar |
| UI | `frontend/modules/landing/components/Footer.tsx` | Modificar (atributos de accesibilidad) |
| Iconos | `frontend/public/{favicon.ico,apple-touch-icon.png,icon-192.png,icon-512.png}` | Crear |
| Metadatos | `frontend/app/layout.tsx`, `frontend/app/manifest.ts` | Modificar |
| QA | `tests/seo/seo.test.mjs`, `tests/seo/README.md` | Modificar |

## 5. Criterios de Aceptación

1. **CA-01:** ninguna CSP contiene `fonts.googleapis.com` ni `fonts.gstatic.com`; el resto de directivas queda igual.
2. **CA-02:** Lighthouse sin `label-content-name-mismatch` en `/`; sin cambio visual en el pie.
3. **CA-03:** `/favicon.ico` responde 200 con imagen cuadrada; `<link rel="icon">` y el manifiesto declaran solo iconos cuadrados.
4. **CA-04:** `tests/seo/` pasa, con las pruebas nuevas.
5. **Calidad:** lint, `tsc`, `worker:check`, `next build`, `build:vinext`, auditor PrimeReact, `busqueda auditar --strict`.
