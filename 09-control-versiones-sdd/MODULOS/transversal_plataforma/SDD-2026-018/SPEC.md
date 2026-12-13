# Especificación del Cambio — `SDD-2026-018`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-018` |
| **Versión objetivo / asociada** | `Sin liberar` (`PATCH`) |
| **Módulo real** | `transversal_plataforma` (incluye un ajuste en `squad_2_asistencia`) |
| **Squad / Responsable** | Squad 3 (rama `criterio-zapata`) con asistencia de agente |
| **RF / RNF / CU vinculados** | `RF-25` (kiosco offline); trazabilidad `RF-01`..`RF-89`; `RNF-01`..`RNF-03` (rendimiento) |
| **Rama Git de trabajo** | `criterio-zapata` |
| **Fecha de creación** | `2026-11-22` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

## 2. Problema o Necesidad

1. La rama `criterio-zapata` estaba 13 commits detrás de `dev` y su expediente `SDD-2026-001` (transversal) repetía el ID de `SDD-2026-001` de `squad_1_core` y `squad_3_calificaciones`.
2. La matriz RF → arquitectura declaraba 89/89 RF implementados, pero 42 de sus filas decían "sin estructura física de backend".
3. El informe final marcaba los 16 criterios al 100 %, pero la suite E2E nunca había podido ejecutarse y k6 no tenía resultados registrados.
4. `syncOfflineKioskBatch` (introducido en `dev`) vaciaba la cola offline del kiosco aunque el servidor rechazara el envío.

## 3. Objetivo y Alcance

- Integrar `dev` en `criterio-zapata` sin perder historia SDD y renumerar el expediente propio a `SDD-2026-017`.
- Corregir la pérdida de marcaciones offline (RF-25).
- Hacer ejecutable la suite E2E y corregir la métrica de errores de k6.
- Reclasificar la matriz de RF y el informe final con evidencia verificada en el código y en ejecuciones reales.

**Fuera de alcance:** implementar los RF sin endpoint, generar PDF, crear contratos OpenAPI de Squads 2–5 y aplicar la migración `20261122000100_s2_s5_cierre_brechas.sql` en Supabase.

## 4. Archivos Reales Afectados

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend | `frontend/modules/squads/squad_2_asistencia/services/kiosco-staff.service.ts` | Modificar |
| Frontend | `frontend/modules/squads/squad_2_asistencia/utils/kiosk-offline-queue.ts` | Modificar |
| Frontend | `frontend/modules/squads/squad_2_asistencia/components/KioscoPorteriaView.tsx` | Modificar |
| Pruebas | `frontend/playwright.config.mjs`, `frontend/e2e/sistema-escolar.spec.mjs` | Mover desde `tests/e2e/` |
| Pruebas | `tests/k6/load-test-16-criterios.js` | Modificar |
| Configuración | `frontend/package.json` (`test:e2e`), `.gitignore` | Modificar |
| Documentación | `docs/requirements/matriz-rf-arquitectura.md`, `docs/INFORME_FINAL_16_CRITERIOS.md` | Modificar |
| SDD | `SDD_VERSIONES/` (CHANGELOG, TRAZABILIDAD, VERSIONES, README del módulo) | Agregar entradas |

## 5. Criterios de Aceptación

- `CA-01`: Merge sin marcadores de conflicto, lint y build del frontend con 0 errores, pruebas de backend, M8 y BD en verde.
- `CA-02`: Si un lote de sincronización falla, los registros no enviados permanecen en la cola.
- `CA-03`: `npm run test:e2e` descubre y ejecuta la suite.
- `CA-04`: El resumen de la matriz se deriva de sus filas y no las contradice.
- `CA-05`: El informe final refleja los resultados observados, incluidos los umbrales incumplidos.
