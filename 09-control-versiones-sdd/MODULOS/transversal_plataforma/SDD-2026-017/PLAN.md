# Plan Técnico de Implementación — `SDD-2026-017`

## 1. Estrategia Técnica (Cómo se realizará)

- **Fase 1 (Expediente SDD y Gobernanza):** Registrar `SDD-2026-017` en `SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-017/` siguiendo `AGENTS.md` §8.
- **Fase 2 (SDDs IEEE 1016 y ADRs — Criterios 1, 2, 3, 4):**
  - Redactar `sdd_squad_2.md`, `sdd_squad_4.md` y `sdd_squad_5.md` con diagramas Mermaid (`flowchart`, `erDiagram`, `sequenceDiagram`), modelo SQL real, contratos REST y matriz RF↔CU↔BD↔API↔UI.
  - Actualizar `D - Base 1 - 01092026/Fase 2/Arquitectura/ADR/README.md` y documentar las decisiones técnicas de los ADRs 006 al 013.
  - Actualizar `docs/requirements/matriz-rf-arquitectura.md` reflejando la cobertura real de rutas y vistas de los 5 squads.
- **Fase 3 (Caché Multi-Tenant, Corrección de Contratos y Escalabilidad — Criterios 7, 8, 9, 11):**
  - Implementar `TenantCacheService` en `backend/src/core/cache/cache.service.ts` con soporte Redis + fallback en memoria determinista, claves con prefijo `cache:t:{tenantId}:{namespace}:{key}`, TTL configurable, invalidación por prefijo en escrituras y métricas `hits`, `misses`, `invalidations`, `evictions`.
  - Integrar `TenantCacheService` en lecturas frecuentes (`analytics.routes.ts`, `portal.routes.ts`) e invalidación al registrar notas, asistencia, noticias o comunicados.
  - Corregir `PATCH /api/v1/grades/batch` para aceptar tanto `celdas` como `cells` y alinear `CalificacionesModuleView.tsx`.
  - Añadir prueba de planes de consulta `EXPLAIN` sobre PGlite en `database/tests/escalabilidad-explain.test.mjs`.
- **Fase 4 (Pruebas Unitarias, E2E Playwright, Carga k6, DNS/CDN y CI/CD — Criterios 5, 6, 10, 12, 13):**
  - Crear `backend/tests/cache-service.test.cjs` y ampliar `backend/tests/squads-endpoints.test.cjs`.
  - Configurar Playwright en `frontend/playwright.config.ts` y crear la suite E2E `frontend/e2e/sistema-escolar.spec.ts`.
  - Crear el script versionado de pruebas de carga `tests/k6/load-test-16-criterios.js`.
  - Documentar arquitectura y configuración de Dominio, Subdominios, DNS, TLS y CDN en `docs/deployment/dominio-dns-cdn.md`.
- **Fase 5 (Informe Final, Presentación y Verificación Total — Criterios 14, 15, 16):**
  - Redactar `docs/INFORME_FINAL_16_CRITERIOS.md` y `docs/GUION_PRESENTACION_16_CRITERIOS.md`.
  - Ejecutar `npm run lint`, `npm run build`, `npm test` y el auditor PrimeReact en todos los paquetes y registrar los resultados observados en `TESTING.md` e `IMPLEMENTACION.md`.

---

## 2. Dependencias e Impacto Cruzado

- **Depende de:** Esquema consolidado de migraciones en `database/migrations/`, cliente Redis con modo degradado en `backend/src/config/redis.ts` y contratos base en `packages/contracts/`.
- **Impacta a:** Rutas de Squads 3, 4 y 5 (`grades.routes.ts`, `analytics.routes.ts`, `portal.routes.ts`), vista `CalificacionesModuleView.tsx`, suites de pruebas de `backend/` y `database/`, y documentación arquitectónica de los 5 squads.

---

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Ruptura del inventario estricto de `packages/contracts` (`check:inventory`) | Media / Alta | Mantener intacto el inventario de Core en `packages/contracts` y verificar con `npm run check:inventory` y `npm run check:generated`. |
| Fuga de datos entre tenants en caché | Baja / Alta | Obligar a que toda clave de `TenantCacheService` incluya `tenantId` validado y probar el aislamiento A/B en `cache-service.test.cjs`. |
| Regresión de lint o tipos en Frontend/Backend | Baja / Media | Ejecutar `npm run lint`, `npm run build` y `npm test` en cada paquete antes del cierre. |

---

## 4. Plan de Pruebas Previsto

- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`
- `cd frontend && npm run lint && npm run build`
- `cd backend && npm run lint && npm test`
- `cd backend/squad_3_calificaciones && npm run check && npm test`
- `cd database && npm test`
- `cd packages/contracts && npm run lint && npm run check:inventory && npm run check:generated`

---

## 5. Estrategia de Reversión en Git (Obligatoria)

- **Commit base antes del cambio:** `2955b29` (`criterio-zapata`)
- **Reversión no destructiva recomendada:**
  - Si ya fue confirmado en un commit: `git revert <commit_hash>`
  - Si se requiere restaurar archivos puntuales antes de confirmar: `git restore --source 2955b29 -- <ruta_archivo>`
- **Restricción:** Prohibido ejecutar automáticamente `git reset --hard`, `git push --force` o borrar ramas.
