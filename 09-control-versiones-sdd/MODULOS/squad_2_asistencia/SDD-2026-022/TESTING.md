# Pruebas — `SDD-2026-022`

Resultados observados el 2026-11-22 en la rama `sebas` (base `f9f7d89b`, sin commit).

| Prueba | Comando / método | Resultado |
|---|---|---|
| Tipos | `npx tsc --noEmit -p .` (frontend) | OK, sin errores |
| Lint | `npm run lint` (frontend) | 0 errores, 1 aviso previo (`app/layout.tsx`, fuentes) |
| Build | `npm run build` (frontend) | OK |
| PrimeReact Guardian | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | 0 errores, 0 avisos (PrimeReact 10.9.9, sin módulos usados) |
| Scanner | `node .claude/skills/mock-free-audit/scripts/scan-mocks.mjs .` | 84 hallazgos (sin cambio). Los de Squad 2 son el directorio `mocks/` y latencias dentro de ramas `mode === 'mock'`, conservadas para QA en `next dev` |
| Greps | `sec-5a-2026`, `year-202x`, `0026410891`, nombres fijos, `catch {` fuera de `mocks/` | Solo quedan las filas SIAGIE de ejemplo dentro de la rama mock, un `placeholder` y los `catch` legítimos de `kiosk-offline-queue.ts` (IndexedDB/`localStorage`) |
| Chaos Test | Backend apagado, sesión mock SUPERADMIN en `next dev`, paneles en modo "API Real" | `/intranet/matricula`, `/intranet/asistencia/aula`, `/intranet/asistencia/carnes`, `/intranet/practicantes/horas`: `ApiErrorState` 500 con reintento, KPIs en 0 y filas vacías. `/intranet/docentes/jornada`: aviso "Módulo sin servicio en el backend", cobertura `—`. 0 registros de ejemplo |

## No ejecutado

- **Round-trip CRUD** (`Ctrl+Shift+R`) y escenarios con backend disponible: no hay BD aislada ni Docker en este equipo, y `backend/.env` apunta a la BD compartida, que no se usa para pruebas destructivas.
- Inspección visual con datos reales del backend.
