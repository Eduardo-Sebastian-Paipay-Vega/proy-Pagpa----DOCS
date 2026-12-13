# Evidencia de Pruebas y Verificación — `SDD-2026-052`

## 1. Resumen de Ejecución

| Suite / Verificación | Comando ejecutado | Resultado | Observaciones |
|---|---|---|---|
| Conversión PG → D1 | `cd database && node d1/scripts/pg-schema-to-d1.mjs` | **PASS** | `sqliteCheck: OK`, `23` migraciones + `1` contract, `68` core + `3` audit, `88` índices |
| OpenAPI Inventory | `node packages/contracts/scripts/check-inventory.mjs` | **PASS** | `49 paths y 61 operaciones preservados` |
| Batería Completa BD + RLS + Paridad | `cd database && node --test tests/migraciones.test.mjs tests/worker-parity-suite.test.mjs tests/d1-tenant-isolation.test.mjs tests/pg-to-d1.test.mjs tests/privacidad-rls-aislamiento.test.mjs` | **PASS (`64/64`)** | `0` fallos; incluye 6 escenarios Zero-Leakage y benchmark `EXPLAIN (ANALYZE, BUFFERS)` `< 1 ms` |
| Backend Build + Worker Types + Tests | `cd backend && npm run build && npm run worker:check && npm test` | **PASS (`23/23`)** | `0` errores TypeScript en Express y Cloudflare Worker |
| PrimeReact Guardian | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | **PASS** | `0` errores, `0` avisos |
| Frontend Lint & Build | `cd frontend && npm run lint && npm run build` | **PASS** | `0` errores ESLint; build Next.js completo |
| Playwright E2E Chromium | `cd frontend && npx playwright test e2e/privacidad-4-visiones.spec.mjs --project="Desktop Chromium (1280x720)"` | **PASS (`1/1`)** | Validado enlace `RF-07`, aislamiento horizontal/vertical 4 visiones y `X-Active-Role` en Chromium |

## 2. Benchmark `EXPLAIN (ANALYZE, BUFFERS)` Verificado

- `1. Planilla Modo Excel (calificaciones)`: `0.929 ms` (`Bitmap Heap Scan -> Bitmap Index Scan`)
- `2. Mapa de Calor Diario (asistencias_alumnos)`: `0.427 ms` (`Bitmap Heap Scan -> Bitmap Index Scan`)
- `3. Consulta Familiar de Notas (apoderados_estudiantes)`: `0.045 ms` (`Index Scan`)
- `4. Asistencia de Aula / Nómina (matriculas)`: `0.130 ms` (`Bitmap Heap Scan -> Bitmap Index Scan`)
- `5. Listado de Documentos Emitidos (documentos_emitidos)`: `0.045 ms` (`Limit -> Index Scan`)
- `6. Auditoría SHA-256 por Tenant/Fecha (logs_auditoria)`: `0.140 ms` (`Limit -> Append -> Index Scan`)
