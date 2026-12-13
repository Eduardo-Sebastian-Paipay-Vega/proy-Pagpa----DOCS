# Lista de Tareas — `SDD-2026-003`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo `squad_5_secretaria`, `RF-60 / CU-REP-02` y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 4):** Crear `verification.types.ts`, `verification.mock.ts` y `verification.service.ts`.
- [x] **T4 (Paso 4):** Crear `VerifierDemoSimulator.tsx` y `PublicQrVerifierView.tsx`, actualizar `/verificar/[token]/page.tsx` y crear `/verificar/page.tsx`.
- [x] **T5 (Paso 5):** Ejecutar `npx tsc --noEmit`, `npm run lint` y `audit_primereact.py`; registrar resultados en `TESTING.md`.
- [x] **T6 (Paso 6):** Completar `IMPLEMENTACION.md`.
- [x] **T7 (Paso 7):** Actualizar `SDD_VERSIONES/CHANGELOG.md`, `SDD_VERSIONES/TRAZABILIDAD.md`, `SDD_VERSIONES/VERSIONES.md` y `SDD_VERSIONES/MODULOS/squad_5_secretaria/README.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Definir tipos del verificador criptográfico QR (`RF-60`) | `frontend/modules/squads/squad_5_secretaria/types/verification.types.ts` | Completado |
| `TASK-02` | Crear catálogo de mocks SHA-256 (`VERIFY-UNSCH-2026-OK`, `VERIFY-REVOCADO-001`) | `frontend/modules/squads/squad_5_secretaria/mocks/verification.mock.ts` | Completado |
| `TASK-03` | Implementar servicio adaptador dual con `publicGet` (`/public/verify/:token`) | `frontend/modules/squads/squad_5_secretaria/services/verification.service.ts` | Completado |
| `TASK-04` | Construir `VerifierDemoSimulator.tsx` y `PublicQrVerifierView.tsx` | `frontend/modules/squads/squad_5_secretaria/components/{VerifierDemoSimulator,PublicQrVerifierView}.tsx` | Completado |
| `TASK-05` | Conectar rutas `/verificar/[token]` y `/verificar` y validar `tsc` + `lint` | `frontend/app/(landing)/verificar/{page.tsx,[token]/page.tsx}` | Completado |
