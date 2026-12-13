# Evidencia de Pruebas y Verificación — `SDD-2026-018`

## 1. Entorno de Verificación

| Campo | Detalle |
|---|---|
| **Fecha de ejecución** | `2026-11-22` |
| **Rama / Commit evaluado** | `criterio-zapata` / merge `6303a8f` + corrección `6f213c7` + cambios de documentación y pruebas |
| **Servicios activos** | Windows 11; backend `npm run dev` (puerto 3001) contra Supabase remoto; frontend `next dev` (puerto 3000); Redis no disponible (modo degradado en memoria); PGlite para `database/` y M8 |

## 2. Comandos Ejecutados y Resultados Reales

| Verificación | Directorio | Comando exacto | Resultado real | Observaciones / Alcance |
|---|---|---|---|---|
| Lint Frontend | `frontend/` | `npm run lint` | `0 errores, 1 aviso` | Aviso preexistente `no-page-custom-font` en `app/layout.tsx` |
| Tipos Frontend | `frontend/` | `npx tsc --noEmit -p .` | `OK` | Tras la corrección del kiosco |
| Build Frontend | `frontend/` | `npm run build` | `OK` | Ejecutado tras el merge, con el servidor dev detenido |
| Auditor PrimeReact | `.` | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `OK (0 errores, 0 avisos)` | El auditor solo revisa imports y versión |
| Lint Backend | `backend/` | `npm run lint` | `0 errores, 2 avisos` | Avisos preexistentes en `users.routes.ts` |
| Build / Test Backend | `backend/` | `npm test` | `18/18 OK` | |
| Servicio M8 | `backend/squad_3_calificaciones/` | `npm run check && npm test` | `16/16 OK` | |
| Migraciones BD | `database/` | `npm test` | `36/36 OK` | Incluye `escalabilidad-explain.test.mjs` |
| Contratos OpenAPI | `packages/contracts/` | `npm run lint` | `No ejecutado` | Dependencias no instaladas en local |
| E2E Playwright | `frontend/` | `npm run test:e2e` | `8/8 OK` (2 corridas seguidas) | 4 pruebas × escritorio y móvil. La primera corrida contra `next dev` tuvo 4 fallos por timeout de compilación bajo demanda |
| Carga k6 | `.` | `k6 run -e BASE_URL=http://localhost:3001 tests/k6/load-test-16-criterios.js` | 3954 peticiones; `http_req_failed` 0,00 %; 4 de 5 umbrales cumplidos | Detalle en § 3 |

## 3. Resultados de k6 (k6 v2.0.0, sin `JWT_TOKEN`)

| Métrica | p95 observado | Umbral | Resultado | Lectura |
|---|---:|---:|---|---|
| `kiosk_scan_duration_ms` | 5,56 ms | < 300 ms | Cumple | Mide el rechazo 401; no prueba RNF-03 |
| `grades_batch_duration_ms` | 5,91 ms | < 1500 ms | Cumple | Mide el rechazo 401; no prueba RNF-01 |
| `analytics_query_duration_ms` | 8,82 ms | < 2000 ms | Cumple | Mide el rechazo 401 |
| `public_verify_duration_ms` | 548,34 ms | < 500 ms | **No cumple** | Lecturas reales contra Supabase; mínimo 125 ms por la red |
| `http_req_failed` | 0,00 % | < 1 % | Cumple | Antes de `expectedStatuses` mostraba 100 % por contar 401/404 esperados |

Tras la prueba, `GET /api/v1/health` respondió con la base de datos `CONNECTED`.

## 4. Verificación de Criterios de Aceptación

| Criterio | Estado | Evidencia observada |
|---|---|---|
| `CA-01` | Cumplido | 0 conflictos restantes; lint, build y pruebas en § 2 |
| `CA-02` | Cumplido por revisión de código | Cada lote se retira de la cola solo tras la respuesta; el error se propaga. No hay prueba automatizada de este flujo |
| `CA-03` | Cumplido | `npm run test:e2e`: 8/8 |
| `CA-04` | Cumplido | El resumen se genera contando la columna *Estado* (22 + 42 + 14 + 9 + 1 + 1 = 89) |
| `CA-05` | Cumplido | Informe con 10 criterios cumplidos y 6 parciales |

## 5. Limitaciones o Brechas No Probadas

- No se ejecutaron las pruebas de integración con Docker (PostgreSQL 16 + Redis 7) porque Docker Desktop no estaba activo.
- k6 no midió escaneos ni guardado de notas reales; requiere `JWT_TOKEN` de una cuenta de prueba.
- La corrección del kiosco no tiene prueba unitaria: el módulo depende de IndexedDB y el frontend no tiene runner de pruebas unitarias.
- La migración `20261122000100_s2_s5_cierre_brechas.sql` no se aplicó a Supabase.
