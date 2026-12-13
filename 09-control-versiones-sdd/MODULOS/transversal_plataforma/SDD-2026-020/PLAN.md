# Plan — `SDD-2026-020`

## Dependencias

- Contratos reales leídos en el backend: `POST /attendance/scan` y `POST /attendance/sync-batch` (`backend/src/routes/attendance.routes.ts`), `GET /public/verify/:token` (`backend/src/routes/portal.routes.ts`), `GET /audit/verify-chain` y `GET /audit/logs` (`backend/src/routes/audit.routes.ts`, `AuditService.verifyChain`).
- Columnas confirmadas en migraciones: `personas.codigo_siagie` (`20261022010100_s1_nucleo_identidad.sql`), `logs_auditoria.hash_previo` y `hash_registro` (`20261022000000_baseline_consolidado.sql`).
- `ApiError`/`isApiError` (`status === 0` = sin respuesta HTTP) y `ApiErrorState` de `SDD-2026-016`.

## Pasos

1. Kiosco: enviar el QR leído; encolar solo ante caída de red; sync por lotes de 500 que retira únicamente lo confirmado (`removeOfflineKioskScans`).
2. Backend `/attendance/scan`: devolver también `codigo_siagie` (campo adicional, compatible).
3. Verificador: sin catálogo de demostración ni `localStorage` fuera de `next dev`; 404 → "no registrado"; otro error → `ApiErrorState` sin dictamen; sin valores inventados.
4. Auditoría: mapear el contrato real de `verify-chain`; sin `catch` silencioso; backend `/audit/logs` devuelve `hash_previo` y `hash_registro`; estados de error y vacío en `AuditChainPanel`.
5. `modules/shared/mock-mode.ts` como interruptor único (`MOCKS_ALLOWED = NODE_ENV === 'development'`); login simulado y `applySimulatedSession` sin efecto fuera de desarrollo.
6. `lint`, `build`, scanner `scan-mocks.mjs`, auditor PrimeReact y Chaos Test del verificador con el backend apagado.

## Riesgos

| Riesgo | Mitigación |
|---|---|
| Lecturas offline con QR inválido se pierden al sincronizar | El backend las cuenta como `omitidos`; la vista informa cuántas se rechazaron |
| Un fallo al borrar en IndexedDB reenvía lecturas ya registradas | `sync-batch` hace `ON CONFLICT (matricula_id, fecha) DO UPDATE`: reenviar es idempotente |
| Los botones de "Simulación táctil" del kiosco envían tokens del mock al backend real | Ahora reciben el 404 real (no datos falsos); se retiran en la fase D |
| QA que dependía de `NEXT_PUBLIC_USE_MOCKS` en un build | El modo simulación sigue disponible en `next dev` |

## Reversión

`git revert` del commit de este expediente. No hay migraciones; los dos cambios de backend solo añaden campos a respuestas existentes.
