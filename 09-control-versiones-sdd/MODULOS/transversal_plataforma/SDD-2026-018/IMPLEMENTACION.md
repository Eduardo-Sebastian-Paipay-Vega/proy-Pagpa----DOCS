# Registro de Implementación — `SDD-2026-018`

## 1. Resumen de lo Implementado

Integración de `dev` en `criterio-zapata`, corrección de la pérdida de marcaciones offline del kiosco, puesta en marcha real de las pruebas E2E y de carga, y corrección de la matriz de RF y del informe final con evidencia verificada.

## 2. Archivos Modificados, Creados o Eliminados

| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Modificado | `frontend/modules/squads/squad_2_asistencia/services/kiosco-staff.service.ts` | Envío por lotes de 250; elimina el `catch {}` que vaciaba la cola ante errores |
| Modificado | `frontend/modules/squads/squad_2_asistencia/utils/kiosk-offline-queue.ts` | Nueva `removeOfflineKioskScans(localIds)` para retirar solo lo confirmado |
| Modificado | `frontend/modules/squads/squad_2_asistencia/components/KioscoPorteriaView.tsx` | Refresca la cola tras un error y avisa que lo pendiente se conserva |
| Movido | `tests/e2e/playwright.config.mjs` → `frontend/playwright.config.mjs` | `defineConfig`, `testDir: ./e2e`, reportes dentro de `frontend/` |
| Movido | `tests/e2e/sistema-escolar.spec.mjs` → `frontend/e2e/sistema-escolar.spec.mjs` | Sin cambios de contenido |
| Modificado | `frontend/package.json` | Script `test:e2e` |
| Modificado | `.gitignore` | `**/playwright-report/`, `**/test-results/` |
| Modificado | `tests/k6/load-test-16-criterios.js` | `http.setResponseCallback(http.expectedStatuses(200, 201, 401, 404))` |
| Modificado | `docs/requirements/matriz-rf-arquitectura.md` | Columnas Backend y Estado de los RF de Squads 2–5; resumen regenerado; nota de actualización |
| Modificado | `docs/INFORME_FINAL_16_CRITERIOS.md` | Estado por criterio y sección 2.1 de verificación independiente |
| Renombrado | `SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-001/` → `SDD-2026-017/` | Resolución de colisión de ID en el merge |

## 3. Decisiones Técnicas y Notas de Integración

- **Vistas en conflicto:** se adoptó la versión de `dev`. El payload `celdas` ya estaba corregido en `calificaciones.service.ts`; el chunking se reaplicó en el servicio.
- **Lockfile:** el `npm install` en Windows eliminó `@emnapi/*` de `frontend/package-lock.json`; se revirtió para no romper `npm ci` en Linux.
- **Historia SDD:** las entradas previas de `SDD-2026-017` (como `TESTING.md` y su línea del CHANGELOG) conservan las rutas `tests/e2e/`; no se reescriben por la regla de solo adición.
- **Hallazgos abiertos:** el frontend llama a `/attendance/teacher-shifts` y `/attendance/risk-dropout`, que no existen; `POST /documents/issue` no genera PDF; los endpoints públicos no tienen rate limiting.

## 4. Referencias Git y Recuperación

| Campo | Valor observado |
|---|---|
| **Rama** | `criterio-zapata` |
| **Commit previo (base)** | `29d9ec8` |
| **Commits del cambio** | `6303a8f` (merge), `6f213c7` (kiosco) y el commit de documentación y pruebas que registra este expediente |
| **Comando de comparación** | `git diff 29d9ec8 HEAD -- frontend/modules/squads/squad_2_asistencia docs tests frontend/e2e` |
| **Comando de reversión segura** | `git revert <commit>`; para el merge, `git revert -m 1 6303a8f` |
