# Especificación del Cambio — `SDD-2026-053`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-053` |
| **Versión objetivo / asociada** | Sin liberar (`MINOR`: mockups 3D interactivos en `/proyecto`) |
| **Módulo real** | `squad_5_secretaria` (`frontend/modules/landing/`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web |
| **RF / RNF / CU vinculados** | `RF-71` (portal web institucional), Ley N.° 29733 |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | 2026-11-27 |
| **Estado** | Verificado |
| **Registro urgente posterior** | No |

## 2. Problema o Necesidad

Las vistas de `/proyecto` (`Visión General`, `Desarrollo de la Intranet` y `Futura App de Asistencias`) necesitaban una presentación visual interactiva mediante mockups de navegador y smartphone con perspectiva 3D al hacer scroll, preparados para recibir capturas reales (`.webp`) sin exponer datos personales de estudiantes (Ley N.° 29733).

## 3. Objetivo y Alcance

- **Dentro del alcance:**
  - Crear `DeviceMockups.tsx` usando `m` de `framer-motion` (compatible con `LandingMotionProvider` en modo `strict`), con `Perspective3DWrapper`, `SafariMockup` (con modal de ampliación `Dialog`), `SmartphoneMockup`, `IntranetSchematicScreen` y `AppAsistenciasSchematicScreen`.
  - Agregar `INTRANET_MOCKUPS` y `APP_ASISTENCIAS_MOCKUPS` en `frontend/modules/landing/constants/proyecto.ts` con soporte opcional `screenshotSrc?: string` para capturas `.webp` en `public/proyecto/` y respaldo visual esquemático anonimizado.
  - Integrar los mockups en `ProyectoOverviewView.tsx`, `ProyectoIntranetView.tsx` y `ProyectoAppAsistenciasView.tsx`.
- **Fuera del alcance:** nuevas dependencias npm, archivos binarios de capturas reales (pendientes de subida anonimizada), cambios en rutas privadas o backend.

## 4. Archivos Reales Afectados

| Capa | Ruta | Tipo |
|---|---|---|
| Datos | `frontend/modules/landing/constants/proyecto.ts` | Modificar |
| UI | `frontend/modules/landing/components/DeviceMockups.tsx` | Crear |
| UI | `frontend/modules/landing/views/{ProyectoOverviewView,ProyectoIntranetView,ProyectoAppAsistenciasView}.tsx` | Modificar |

## 5. Criterios de Aceptación

1. **CA-01:** Todas las animaciones de `DeviceMockups.tsx` usan `m.*` (`LazyMotion strict`) y respetan `useReducedMotion`.
2. **CA-02:** `SafariMockup` y `SmartphoneMockup` soportan `screenshotSrc` con fallback automático a las vistas esquemáticas anonimizadas, y `SafariMockup` permite ampliar en `Dialog`.
3. **CA-03:** Cero datos personales reales en los esquemas de ejemplo (Ley N.° 29733) y etiqueta explícita `Fase 3 · Concepto` en el smartphone.
4. **CA-04:** `audit_primereact.py`, `tsc --noEmit`, `npm run lint`, `npm run build`, `npm run build:vinext` y `tests/seo/seo.test.mjs` pasan sin errores.
