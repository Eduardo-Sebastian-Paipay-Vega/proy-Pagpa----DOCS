# Especificación del Cambio — `SDD-2026-048`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-048` |
| **Versión objetivo / asociada** | Sin liberar (`PATCH`: rendimiento del landing) |
| **Módulo real** | `squad_5_secretaria` (`frontend/modules/landing/`, `frontend/public/`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web / Agente (Claude Code) por encargo del equipo |
| **RF / RNF / CU vinculados** | `RF-71` (portal web institucional) |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | 2026-11-27 |
| **Estado** | Verificado |
| **Registro urgente posterior** | No |

## 2. Problema o Necesidad

La auditoría `/landing-page-optimization-engineering` (`docs/optimizacion/BLUEPRINT_F5.md`) midió en `staging.pagpa.org/` (laboratorio, móvil, Slow 4G, CPU 4×) un **LCP de 10 052 ms**, con 94 % de *render delay*:

1. **LP-PERF-001:** el bloque de texto del hero (`HeroSection.tsx`) se servía con `opacity:0;transform:translateY(20px)` en el HTML del servidor por una animación de entrada de `framer-motion`; el párrafo LCP no pintaba hasta hidratar el JS.
2. **LP-ASSET-001:** `/emblema-unsch.webp` (1146×1373, 899 KB) se precargaba completo para un logo de 32 px (el `Image` con `priority` en vinext emite además un `preload` del `src` original).

## 3. Objetivo y Alcance

- **Dentro del alcance (P0 autorizado en `GATE 1`, 2026-11-27):**
  - `T-01`: el texto del hero es visible desde el HTML; la entrada conserva el desplazamiento (20 px, 0.7 s, misma curva) solo con CSS y respeta `prefers-reduced-motion`.
  - `T-02`: `emblema-unsch.webp` redimensionado a 134×160 (≈20 KB), mismo nombre y ruta.
- **Fuera del alcance:** patrón andino (`T-03`), portadas de noticias (`T-04`), fuentes (`T-05`), reducción de JS (`T-06`), otras animaciones bajo el pliegue, `emblema-unsch-grabado.webp`.

## 4. Archivos Reales Afectados

| Capa | Ruta | Tipo |
|---|---|---|
| UI | `frontend/modules/landing/components/HeroSection.tsx` | Modificar |
| Activo | `frontend/public/emblema-unsch.webp` | Reemplazar (binario) |

## 5. Criterios de Aceptación

1. **CA-01:** el HTML del servidor no contiene `opacity:0` en el bloque del hero.
2. **CA-02:** el LCP de laboratorio baja respecto a una línea base compilada en las mismas condiciones.
3. **CA-03:** `/emblema-unsch.webp` pesa ≤ 20 KB y el logo se ve nítido en el navbar.
4. **CA-04:** sin regresiones: lint, `tsc`, auditor PrimeReact, `next build`, `build:vinext`; aspecto final del hero idéntico.
