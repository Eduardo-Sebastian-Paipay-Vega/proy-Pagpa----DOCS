# Especificación del Cambio — `SDD-2026-047`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-047` |
| **Versión objetivo / asociada** | Sin liberar (`PATCH`: ajuste visual del pie) |
| **Módulo real** | `squad_5_secretaria` (`frontend/modules/landing/components/Footer.tsx`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web / Agente (Claude Code) por encargo del equipo |
| **RF / RNF / CU vinculados** | `RF-71` (portal web institucional) |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | 2026-11-27 |
| **Estado** | Verificado |
| **Registro urgente posterior** | No |

## 2. Problema o Necesidad

Observaciones del equipo sobre el pie del landing en `staging.pagpa.org` (2026-11-27):

1. La tarjeta de contacto usa rosa `#F9A7B1`, que no se reconoce como color institucional.
2. La marca «Guamán Poma» usa un recuadro con las letras `GP`, pero los Planteles comparten el escudo de la UNSCH.
3. Falta un crédito al equipo que desarrolla el sistema (Servicio Social Universitario de Ingeniería de Sistemas, IS-480).

## 3. Objetivo y Alcance

- **Dentro del alcance:**
  - Tarjeta del pie en marfil institucional `#FAF7F3` (`--accent-colors-ivory`), textos en borgoña `#4F000B` y lema gigante en guinda `#6B1D2F` (opción elegida por el usuario).
  - Marca «Guamán Poma» con el mismo escudo de la UNSCH (`emblema-unsch-grabado.webp`) en lugar de `GP`.
  - Línea de crédito: desarrollo por estudiantes de Ingeniería de Sistemas, Servicio Social Universitario IS-480 (2026-II), con un guiño visual `</>`.
- **Fuera del alcance:** franja CTA guinda superior, contenido de contacto, destinos de los iconos sociales (pendiente de cuentas oficiales), enlace al repositorio (es privado).

## 4. Archivos Reales Afectados

| Capa | Ruta | Tipo |
|---|---|---|
| UI | `frontend/modules/landing/components/Footer.tsx` | Modificar |

## 5. Criterios de Aceptación

1. **CA-01:** la tarjeta del pie es marfil con textos borgoña; contraste WCAG AA (Lighthouse accesibilidad sin `color-contrast`).
2. **CA-02:** la marca «Guamán Poma» muestra el escudo de la UNSCH con texto alternativo; no aparece `GP`.
3. **CA-03:** la línea de crédito es visible, legible y no es un enlace falso.
4. **CA-04:** sin regresiones: lint, `tsc`, `next build`, `build:vinext`, auditor PrimeReact, `tests/seo/`.
