# Tareas — `SDD-2026-020`

- [x] H-01: `syncOfflineKioskBatch` propaga el error y retira solo los lotes confirmados (`removeOfflineKioskScans`).
- [x] H-02: `processKioskScan` envía el QR leído; identidad desde la respuesta del backend; solo `status 0` se encola; la vista muestra errores y arranca sin lecturas ficticias.
- [x] H-02 (backend): `/attendance/scan` devuelve `codigo_siagie`.
- [x] H-03: verificador sin fallback a catálogo de demostración ni valores inventados; estado de error sin dictamen.
- [x] H-04: registro `localStorage` de documentos simulados desactivado fuera de `next dev`.
- [x] H-05: `verifyAuditHashChain` con contrato real y sin `catch`; `fetchAuditLogsList` sin relleno mock; backend `/audit/logs` devuelve hashes; estados de error y vacío.
- [x] H-06: `modules/shared/mock-mode.ts`; login simulado y `applySimulatedSession` bloqueados fuera de desarrollo.
- [x] `npm run lint`, `npm run build` (frontend y backend), scanner, auditor PrimeReact.
- [x] Chaos Test del verificador público con backend apagado.
- [ ] Round-trip del kiosco (escaneo → sync → recarga) y de Auditoría con sesión real: requiere una BD aislada de pruebas (ver `TESTING.md`).
