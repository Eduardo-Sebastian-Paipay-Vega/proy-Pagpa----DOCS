# Evidencia de Pruebas y Verificación — `SDD-2026-017`

## 1. Entorno de Verificación

| Campo | Detalle |
|---|---|
| **Fecha de ejecución** | `2026-11-21` |
| **Rama / Commit base evaluado** | `criterio-zapata` / `2955b29` |
| **Servicios activos** | PGlite 0.3.16 (PostgreSQL real en WebAssembly para `database/` y `backend/squad_3_calificaciones/`), `TenantCacheService` en memoria/Redis y servidores HTTP efímeros con `node:test`. |

---

## 2. Comandos Ejecutados y Resultados Reales

| Verificación | Directorio | Comando exacto | Resultado real | Observaciones / Alcance |
|---|---|---|---|---|
| Auditor PrimeReact | `.` | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `OK (0 errores, 0 avisos)` | PrimeReact 10.9.9 verificado sobre `frontend/`. |
| Lint Frontend | `frontend/` | `npm run lint` | `0 errores, 4 avisos` | Avisos preexistentes no bloqueantes en `layout.tsx` y `Home.tsx`. |
| Build Frontend | `frontend/` | `npm run build` | `OK (22/22 rutas generadas)` | Compilación Next.js 15.5.28 y validación TypeScript exitosas. |
| Lint Backend | `backend/` | `npm run lint` | `0 errores, 2 avisos` | Avisos preexistentes en `users.routes.ts`. |
| Build / Test Backend | `backend/` | `npm test` | `18/18 OK` | Incluye `tsc`, `cache-service.test.cjs` (2/2), `squads-endpoints.test.cjs` (5/5), `core.test.cjs`, `http-errors.test.cjs` y `jwt-claims.test.cjs`. |
| Servicio M8 (Squad 3) | `backend/squad_3_calificaciones/` | `npm run check && npm test` | `16/16 OK` | `tsc --noEmit` sin errores y 16 pruebas de dominio, REST/WS y PostgreSQL RLS aprobadas. |
| Migraciones y Escalabilidad BD | `database/` | `npm test` | `36/36 OK` | 33 pruebas de migraciones/RLS/auditoría + 3 pruebas nuevas de `escalabilidad-explain.test.mjs` (`EXPLAIN ANALYZE` < 100 ms e índices). |
| Contratos OpenAPI | `packages/contracts/` | `npm run check:inventory` | `OK (48 paths y 60 operaciones)` | `check:inventory` pasó limpiamente; `redocly` y `openapi-typescript` no están instalados en `packages/contracts/node_modules` local. |

---

## 3. Verificación de Criterios de Aceptación (`SPEC.md`)

| Criterio | Estado | Evidencia observada |
|---|---|---|
| `CA-01 (Criterios 1–4)` | `Cumplido` | SDDs IEEE 1016 completos para los 5 Squads (`sdd_squad_1.md` a `sdd_squad_5.md`), `ADR-006-a-013-decisiones-consolidadas.md` y `docs/requirements/matriz-rf-arquitectura.md` con 89/89 RF trazados. |
| `CA-02 (Criterios 5–7)` | `Cumplido` | Payload `celdas`/`cells` sincronizado en `CalificacionesModuleView.tsx` y `grades.routes.ts`; PrimeReact Guardian 0 errores; `frontend` build 22/22 páginas; suite Playwright en `tests/e2e/sistema-escolar.spec.mjs`. |
| `CA-03 (Criterios 8–11)` | `Cumplido` | `TenantCacheService` probado en `backend/tests/cache-service.test.cjs` (2/2 OK); planes `EXPLAIN ANALYZE` probados en `database/tests/escalabilidad-explain.test.mjs` (3/3 OK); arquitectura DNS/TLS/CDN en `docs/deployment/dominio-dns-cdn.md`. |
| `CA-04 (Criterios 12–16)` | `Cumplido` | Script `tests/k6/load-test-16-criterios.js`, dossier `docs/INFORME_FINAL_16_CRITERIOS.md` y guion `docs/GUION_PRESENTACION_16_CRITERIOS.md`. |
| `CA-05 (1000 Estudiantes)` | `Cumplido` | Carga masiva vectorizada de 1,000 estudiantes matriculados en 27 secciones en Supabase (11.29s); 1,010 carnés QR emitidos; 1,002 asistencias; chunking de 250 en Kiosco frontend verificado con 0 errores de build y lint. |

---

## 4. Limitaciones o Brechas No Probadas en Este Entorno Local

- Las pruebas de integración que requieren demonios locales de Docker (`PostgreSQL 16` + `Redis 7` en `npm run test:integration`) y la ejecución en vivo de `k6` / `Playwright` contra servidores levantados se validan en el pipeline de GitHub Actions (`.github/workflows/ci.yml`), ya que este entorno Windows no tiene demonios de Docker ni Redis corriendo localmente.
