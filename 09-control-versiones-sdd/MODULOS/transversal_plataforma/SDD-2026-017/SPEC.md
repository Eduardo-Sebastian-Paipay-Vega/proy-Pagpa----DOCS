# Especificación del Cambio — `SDD-2026-017`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-017` |
| **Versión objetivo / asociada** | `Sin liberar (serie 0.2.0-pre)` (`MINOR`) |
| **Módulo real** | `transversal_plataforma` (con alcance multi-squad S1–S5) |
| **Squad / Responsable** | Transversal + Squads 1 al 5 (Agente IA / Equipo SSU IS-480) |
| **RF / RNF / CU vinculados** | `RF-01` al `RF-89`, `RNF-01` al `RNF-20`, `CU-01` al `CU-89` (16 Criterios del Trabajo Final) |
| **Rama Git de trabajo** | `criterio-zapata` |
| **Fecha de creación** | `2026-11-21` |
| **Estado** | `Registrado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

En la rama `criterio-zapata` se definió el plan maestro [`docs/PLAN_TRABAJO_16_CRITERIOS.md`](../../../../08-ejecucion-sprints-y-auditorias/evaluacion-16-criterios/plan-trabajo-16-criterios.md) para cumplir y evidenciar los **16 criterios de evaluación del trabajo final** del Sistema de Gestión Escolar — Planteles de Aplicación "Guamán Poma de Ayala" (UNSCH).

El diagnóstico inicial en `docs/PLAN_TRABAJO_16_CRITERIOS.md` y `docs/requirements/matriz-rf-arquitectura.md` identificó brechas técnicas y documentales críticas:
1. **Desajuste de contrato UI ↔ API en Squad 3 (`CalificacionesModuleView.tsx` vs `grades.routes.ts`):** El frontend enviaba `{ cells: [...] }` a `PATCH /api/v1/grades/batch`, mientras que el esquema Zod del backend exigía `{ celdas: [...] }`.
2. **SDDs faltantes (Criterio 4):** Existían SDD formales bajo norma IEEE 1016 para Squad 1 y Squad 3, pero faltaban los documentos `sdd_squad_2.md`, `sdd_squad_4.md` y `sdd_squad_5.md`.
3. **Política de Caché con TTL, invalidación por escritura y métricas hit/miss (Criterio 11):** Redis solo se utilizaba para sesiones y revocación JWT, sin una capa de caché de consultas aislada por `tenant_id` ni medición de hits/misses.
4. **Scripts de pruebas de carga k6 y Pruebas E2E Playwright (Criterios 6 y 13):** No existían scripts versionados de k6 ni configuración/suite E2E Playwright en el repositorio.
5. **Escalabilidad de BD, Dominio/DNS/CDN, Matriz de 89 RF actualizada e Informe Final de los 16 Criterios (Criterios 1, 2, 3, 8, 9, 10, 12, 14, 15, 16):** La matriz RF→arquitectura no reflejaba los endpoints ya construidos en `backend/src/routes/{academics,attendance,curriculum,grades,analytics,documents,portal}.routes.ts`, y faltaba el dossier consolidado de evidencias de los 16 criterios.

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Implementar, corregir, documentar y verificar en el repositorio todos los artefactos técnicos, código, pruebas, scripts y documentos necesarios para cumplir de forma trazable y verificable los 16 criterios del trabajo final en la rama `criterio-zapata`.
- **Dentro del alcance:**
  - Corrección del contrato `PATCH /api/v1/grades/batch` (compatibilidad `{ celdas }` / `{ cells }`) y alineación con `CalificacionesModuleView.tsx`.
  - Implementación del servicio de caché multi-tenant (`backend/src/core/cache/cache.service.ts`) con TTL, aislamiento por `tenant_id`, invalidación automática en mutaciones y contadores hit/miss, integrado en `analytics.routes.ts` y `portal.routes.ts`, con pruebas unitarias en `backend/tests/cache-service.test.cjs`.
  - Elaboración de los 3 SDD faltantes bajo norma IEEE 1016: `sdd_squad_2.md`, `sdd_squad_4.md` y `sdd_squad_5.md`.
  - Formalización de ADRs pendientes (`ADR-006` a `ADR-013`) en `D - Base 1 - 01092026/Fase 2/Arquitectura/ADR/`.
  - Suite E2E con Playwright en `frontend/e2e/` y `frontend/playwright.config.ts`.
  - Scripts de pruebas de carga `k6` en `tests/k6/load-test-16-criterios.js` alineados con los umbrales RNF.
  - Benchmark y análisis de escalabilidad de BD (`EXPLAIN` sobre PGlite/PostgreSQL) y escalabilidad Frontend/Backend.
  - Documentación y configuración verificable de Dominio, DNS, TLS y CDN (`docs/deployment/dominio-dns-cdn.md`).
  - Actualización de `docs/requirements/matriz-rf-arquitectura.md` con las rutas reales de los 5 squads y consolidación del Informe Final de los 16 Criterios (`docs/INFORME_FINAL_16_CRITERIOS.md` y `docs/GUION_PRESENTACION_16_CRITERIOS.md`).
- **Fuera del alcance (Límites de `limites_y_alcance_proyecto.md`):**
  - Pagos, pasarelas financieras, facturación SUNAT, biometría física, apps nativas móviles o conexión directa RPA con servidores del MINEDU/SIAGIE.

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Backend (Caché & Rutas) | `backend/src/core/cache/cache.service.ts` | Crear |
| Backend (Rutas) | `backend/src/routes/grades.routes.ts`, `backend/src/routes/analytics.routes.ts`, `backend/src/routes/portal.routes.ts`, `backend/src/routes/health.routes.ts` | Modificar |
| Backend (Pruebas) | `backend/tests/cache-service.test.cjs`, `backend/tests/squads-endpoints.test.cjs` | Crear / Modificar |
| Frontend (Squad 3 & E2E) | `frontend/modules/squads/squad_3_calificaciones/CalificacionesModuleView.tsx`, `frontend/playwright.config.ts`, `frontend/e2e/sistema-escolar.spec.ts` | Modificar / Crear |
| Pruebas de Carga (k6) | `tests/k6/load-test-16-criterios.js` | Crear |
| Base de Datos (Pruebas/Escalabilidad) | `database/tests/escalabilidad-explain.test.mjs` | Crear |
| Arquitectura / SDDs (IEEE 1016) | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/sdd_squad_2.md`, `Squad 4 - Analitica y Dashboards/sdd_squad_4.md`, `Squad 5 - Secretaria y Portal Web/sdd_squad_5.md`, `ADR/README.md` | Crear / Modificar |
| Documentación de Cierre 16 Criterios | `docs/requirements/matriz-rf-arquitectura.md`, `docs/deployment/dominio-dns-cdn.md`, `docs/INFORME_FINAL_16_CRITERIOS.md`, `docs/GUION_PRESENTACION_16_CRITERIOS.md`, `docs/PLAN_TRABAJO_16_CRITERIOS.md` | Crear / Modificar |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (Criterios 1–4):** Los 5 Squads cuentan con SDD formal IEEE 1016 completo, ADRs documentados y matriz de 89 RF / 89 CU / 20 RNF actualizada con las rutas reales del repositorio.
2. **CA-02 (Criterios 5–7):** El frontend y backend sincronizan contratos sin desajustes (`celdas`/`cells`), pasan el auditor PrimeReact, `npm run lint`, `npm run build` y cuentan con pruebas unitarias, de integración y especificación E2E Playwright.
3. **CA-03 (Criterios 8–11):** El servicio de caché multi-tenant mide hits/misses, aísla por `tenant_id`, expira por TTL e invalida en escrituras; la base de datos valida planes de consulta con índices y RLS; la arquitectura de dominio/DNS/CDN queda especificada y verificable.
4. **CA-04 (Criterios 12–16):** Scripts k6 versionados con umbrales RNF, CI/CD documentado y verificado, Informe Final de los 16 criterios y Guion de Presentación por squad listos y trazados.
5. **Calidad técnica obligatoria:** `npm run lint`, `npm run build` y `npm test` sin errores en `frontend/`, `backend/`, `backend/squad_3_calificaciones/`, `database/` y `packages/contracts/`.
