# Especificación del Cambio — `SDD-2026-055`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-055` |
| **Versión objetivo / asociada** | Sin liberar (`PATCH`: corrección visual del landing) |
| **Módulo real** | `squad_5_secretaria` (`frontend/app/(landing)/`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web / Agente (Claude Code) por encargo del equipo |
| **RF / RNF / CU vinculados** | `RF-71` (portal web institucional) |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | 2026-11-27 |
| **Estado** | Verificado |
| **Registro urgente posterior** | No |

## 2. Problema o Necesidad

El usuario reportó el 2026-11-27 que el fondo andino ya no se veía en la portada. Verificado en `staging.pagpa.org`:

- El patrón (`patron-andino-linea-fina.webp`) se descarga y se pinta con opacidad 0,24 en `app/(landing)/layout.tsx`.
- `app/(landing)/page.tsx` envuelve la portada en `<div className="bbd-page bg-transparent">`. La regla `.bbd-page` de `app/globals.css` (línea 599, después de `@tailwind utilities`) declara `background-color: var(--bbd-paper-lightest)` y gana a `bg-transparent`: el contenedor queda en `rgb(255, 255, 255)` y tapa el patrón en toda la portada.
- **Origen:** commit `3170092c` (`SDD-2026-045`), que movió el patrón de la portada al layout público y cambió este contenedor de `bg-[#FCFBF9]` a `bbd-page bg-transparent`.
- Ninguna otra página pública repite `.bbd-page` en su contenedor; solo afecta a `/`.

## 3. Objetivo y Alcance

- **Dentro del alcance:** quitar la clase `bbd-page bg-transparent` del contenedor de la portada. El `.bbd-page` del layout sigue aportando variables, tipografía y los selectores `.bbd-page …` y `:has(.bbd-page)`.
- **Fuera del alcance:** la regla `.bbd-page` de `globals.css` y el resto de páginas públicas.

## 4. Archivos Reales Afectados

| Capa | Ruta | Tipo |
|---|---|---|
| UI | `frontend/app/(landing)/page.tsx` | Modificar |

## 5. Criterios de Aceptación

1. **CA-01:** en `/` ningún elemento opaco cubre el patrón y este se ve en pantalla.
2. **CA-02:** la altura y la composición de la portada no cambian.
3. **CA-03:** sin regresiones: lint, `tsc`, `next build`, `build:vinext`.
