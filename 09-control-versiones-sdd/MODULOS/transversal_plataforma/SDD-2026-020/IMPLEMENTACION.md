# Implementación — `SDD-2026-020`

## Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/modules/shared/mock-mode.ts` (nuevo) | `MOCKS_ALLOWED` (`NODE_ENV === 'development'`) y `DEFAULT_USE_MOCKS` |
| `frontend/modules/squads/squad_2_asistencia/services/kiosco-staff.service.ts` | Escaneo con el QR leído e identidad del backend; cola solo ante `status 0`; sync por lotes de 500 con retiro de lo confirmado; deja de exportar `MOCK_RECENT_KIOSK_SCANS` |
| `frontend/modules/squads/squad_2_asistencia/utils/kiosk-offline-queue.ts` | `removeOfflineKioskScans(localIds)` |
| `frontend/modules/squads/squad_2_asistencia/components/KioscoPorteriaView.tsx` | Sin lecturas ficticias iniciales; estados vacíos; errores de escaneo visibles; resultado del sync con registros rechazados |
| `backend/src/routes/attendance.routes.ts` | `/scan` devuelve `codigo_siagie` |
| `frontend/modules/squads/squad_5_secretaria/services/verification.service.ts` | Sin fallback al catálogo de demostración; 404 → no registrado; otros errores se propagan; sin valores inventados |
| `frontend/modules/squads/squad_5_secretaria/services/verification-registry.ts` | Lectura/escritura en `localStorage` solo en desarrollo |
| `frontend/modules/squads/squad_5_secretaria/components/PublicQrVerifierView.tsx` | Estado de error con `ApiErrorState` y reintento, sin dictamen |
| `frontend/modules/squads/squad_1_core/services/school-audit.service.ts` | `verifyAuditHashChain` con contrato real (`valid`, `totalRecords`, `errorIndex`); `fetchAuditLogsList` sin relleno ni `catch` |
| `frontend/modules/squads/squad_1_core/types/school-audit.types.ts` | `ultimoHashVerificado` opcional (el endpoint real no lo devuelve) |
| `frontend/modules/squads/squad_1_core/components/AuditChainPanel.tsx` | Estado de error con reintento, estado vacío, eslabón génesis |
| `backend/src/routes/audit.routes.ts` | `/logs` devuelve `hash_previo` y `hash_registro` |
| `frontend/modules/squads/squad_1_core/services/auth.service.ts` | Reexporta `DEFAULT_USE_MOCKS`; login simulado inalcanzable fuera de desarrollo |
| `frontend/modules/squads/squad_1_core/SessionProvider.tsx` | `applySimulatedSession` sin efecto fuera de desarrollo |
| `frontend/modules/squads/squad_5_secretaria/services/mesa-partes.service.ts`, `frontend/modules/landing/services/portal-public.service.ts` | Reexportan el interruptor único |

## Decisiones

- **La cola offline solo guarda caídas de red.** Un 4xx/5xx es una respuesta real del backend (QR inválido, sin matrícula, sin permiso) y encolarlo ocultaba el error.
- **Sin identidad local en el kiosco.** El frontend no tiene un padrón confiable; la identidad la resuelve el backend al escanear o al sincronizar.
- **El verificador público nunca emite dictamen sin respuesta del registro oficial.** Por el riesgo legal de certificar un documento inexistente.
- **El DNI no se muestra en el kiosco**: `/attendance/scan` no lo devuelve y no se amplió ese contrato.
- **Interruptor por `NODE_ENV`** en vez de eliminar los simuladores: se conserva la herramienta de QA en desarrollo y Next.js elimina las ramas en producción.

## Referencias Git

Base `f9f7d89b` (`sebas`), sin commit.
