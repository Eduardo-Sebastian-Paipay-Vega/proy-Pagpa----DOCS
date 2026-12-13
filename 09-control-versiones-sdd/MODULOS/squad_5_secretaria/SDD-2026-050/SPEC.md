# Especificación del Cambio — `SDD-2026-050`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-050` |
| **Versión objetivo / asociada** | Sin liberar (`PATCH`: rendimiento del landing, P1) |
| **Módulo real** | `squad_5_secretaria` (`frontend/modules/landing/`, `frontend/public/`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web / Agente (Claude Code) por encargo del equipo |
| **RF / RNF / CU vinculados** | `RF-71` (portal web institucional) |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | 2026-11-27 |
| **Estado** | Verificado |
| **Registro urgente posterior** | No |

## 2. Problema o Necesidad

Continuación de `SDD-2026-048` según `docs/optimizacion/BLUEPRINT_F5.md` (autorizado por el usuario el 2026-11-27):

1. **LP-ASSET-002 (`T-03`):** `patron-andino-linea-fina.webp` pesa 791 KB (1672×941) y se muestra como mosaico decorativo a 20–24 % de opacidad con un ancho máximo de 860 px CSS (`clamp(480px, 55vw, 860px)`).
2. **LP-CLS-001 (`T-04`):** las portadas de noticias de la portada usan `<img>` sin dimensiones ni carga diferida (bajo el pliegue).
3. **Fuera del blueprint inicial:** `emblema-unsch-grabado.webp` pesa 607 KB (1146×1373) y se muestra a 64 px como máximo.

## 3. Objetivo y Alcance

- **Dentro del alcance:**
  - Patrón a 1254×706 (WebP q55, alfa q60), sin cambiar el tamaño visible del mosaico.
  - Portadas con `width`/`height` intrínsecos, `loading="lazy"` y `decoding="async"`.
  - Escudo grabado `.webp` a 214×256.
- **Fuera del alcance:** `emblema-unsch-grabado.png` (credenciales impresas, Squad 2), fuentes (`T-05`), reducción de JS (`T-06`).

## 4. Archivos Reales Afectados

| Capa | Ruta | Tipo |
|---|---|---|
| UI | `frontend/modules/landing/components/Home.tsx` | Modificar |
| Activo | `frontend/public/patron-andino-linea-fina.webp` | Reemplazar (binario) |
| Activo | `frontend/public/emblema-unsch-grabado.webp` | Reemplazar (binario) |

## 5. Criterios de Aceptación

1. **CA-01:** el patrón pesa ≤ 300 KB y se ve igual al ancho y la opacidad reales del landing.
2. **CA-02:** las portadas de noticias cargan en diferido y declaran dimensiones; la caja `h-52` no cambia.
3. **CA-03:** el escudo grabado `.webp` pesa ≤ 40 KB y se ve nítido a 64 px en DPR 2.
4. **CA-04:** sin regresiones: lint, `tsc`, auditor PrimeReact, `next build`, `build:vinext`.
