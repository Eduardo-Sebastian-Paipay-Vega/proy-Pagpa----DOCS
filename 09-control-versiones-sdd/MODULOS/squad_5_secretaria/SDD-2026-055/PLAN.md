# Plan Técnico de Implementación — `SDD-2026-055`

## 1. Estrategia Técnica

Cambiar `<div className="bbd-page bg-transparent">` por `<div>` en `app/(landing)/page.tsx`. Antes se comprobó que ninguna regla usa `.bbd-page` con combinadores de hijo (`>`, `+`, `~`) ni como clase compuesta: solo selectores descendientes y `html:has(.bbd-page)`, que siguen coincidiendo gracias al `.bbd-page` del layout.

## 2. Dependencias e Impacto Cruzado

- Corrige una consecuencia de `SDD-2026-045` (otra sesión). No toca `globals.css`, compartido con la intranet.

## 3. Riesgos y Mitigación

| Riesgo | Prob. / Impacto | Mitigación |
|---|---|---|
| Cambia tipografía o color de la portada | Baja / Media | Se heredan del `.bbd-page` del layout; comparación de altura y captura |

## 4. Plan de Pruebas Previsto

- `eslint`, `tsc --noEmit`, `next build` y `build:vinext` en copia aislada.
- Captura de `/` a 2 500 px de scroll: staging (antes) frente a la copia con la corrección (después); color de fondo del contenedor y elemento opaco sobre el patrón.

## 5. Estrategia de Reversión en Git

- **Commit base:** `3170092c` (`dev`).
- **Reversión:** `git revert <commit>`.
