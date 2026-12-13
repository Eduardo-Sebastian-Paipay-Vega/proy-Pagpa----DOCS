# Pruebas — `SDD-2026-020`

Resultados observados el 2026-11-22 en la rama `sebas` (base `f9f7d89b`).

| Prueba | Resultado |
|---|---|
| `npm run lint` (frontend) | 0 errores, 1 aviso previo (`app/layout.tsx`, fuentes) |
| `npm run build` (frontend) | OK (68/68 páginas estáticas) |
| `npm run build` (backend, `tsc`) | OK |
| `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | 0 errores, 0 avisos (PrimeReact 10.9.9; ningún módulo usado) |
| `node .claude/skills/mock-free-audit/scripts/scan-mocks.mjs .` | 84 hallazgos (antes 86). Desaparecen los 4 `MK-010` críticos de `auth.service.ts`, `mesa-partes.service.ts`, `verification.service.ts` y `portal-public.service.ts`; el flag queda solo en `modules/shared/mock-mode.ts` (2 `MK-010` esperados: es el interruptor único). Los `MK-003` restantes de estos servicios están dentro de ramas `mode === 'mock'` |
| Chaos Test — `next dev`, backend apagado, `/verificar/VERIFY-UNSCH-2026-OK` (token del catálogo de demostración) | Antes del cambio: dictamen **AUTÉNTICO** del catálogo. Después: sin tarjeta de autenticidad ni de rechazo; tarjeta `certificate-verify-error` con el error 500 del proxy (`GET /api/v1/public/verify/... → 500`) y el texto "No se emitió ningún dictamen" |

**No verificado:**

- Round-trip del kiosco (escaneo real → caída de red → cola → sync → recarga) y la bitácora de Auditoría con sesión real. El único backend configurado (`backend/.env`) apunta a la BD remota compartida: `POST /attendance/scan` y `sync-batch` escriben asistencias y **notifican a apoderados**, así que no se ejecutaron sin una BD aislada. No hay Docker en el equipo.
- La pantalla "sin conexión" del verificador: en desarrollo la petición pasa por el proxy de Next.js, que responde 500 cuando el backend está apagado.
- No se inspeccionó un build de producción en ejecución; la inalcanzabilidad del modo simulación se apoya en que Next.js sustituye `process.env.NODE_ENV` por `'production'` al compilar.
