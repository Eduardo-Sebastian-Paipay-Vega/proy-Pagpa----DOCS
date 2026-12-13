# Lista de Tareas — `SDD-2026-002`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo, RF/CU y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 4):** Corregir `parseEnvelope` en `frontend/modules/shared/api/client.ts` contra respuestas no-JSON (`500`/`502`).
- [x] **T4 (Paso 4):** Crear `self-service.types.ts`, `self-service.mock.ts`, `self-service.service.ts`, `SelfServiceDemoSimulator.tsx` y `SelfServiceView.tsx`, y actualizar `AccessLinkForm.tsx` y las 4 páginas `page.tsx`.
- [x] **T5 (Paso 5):** Ejecutar `npx tsc --noEmit`, `npm run lint` y `audit_primereact.py`; registrar resultados en `TESTING.md`.
- [x] **T6 (Paso 6):** Completar `IMPLEMENTACION.md` con rutas exactas y decisiones técnicas.
- [x] **T7 (Paso 7):** Actualizar `SDD_VERSIONES/CHANGELOG.md`, `SDD_VERSIONES/TRAZABILIDAD.md`, `SDD_VERSIONES/VERSIONES.md` y `SDD_VERSIONES/MODULOS/squad_1_core/README.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Blindar `parseEnvelope` en `client.ts` contra texto plano (`500 Internal Server Error`) | `frontend/modules/shared/api/client.ts` | Completado |
| `TASK-02` | Definir contratos de autoservicio y vínculo familiar verificado | `frontend/modules/squads/squad_1_core/types/self-service.types.ts` | Completado |
| `TASK-03` | Crear mocks UNSCH y texto legal íntegro Ley N.° 29733 | `frontend/modules/squads/squad_1_core/mocks/self-service.mock.ts` | Completado |
| `TASK-04` | Implementar servicio adaptador dual con fallback de consentimiento | `frontend/modules/squads/squad_1_core/services/self-service.service.ts` | Completado |
| `TASK-05` | Construir `SelfServiceDemoSimulator.tsx` y `SelfServiceView.tsx` con `shadcn/ui` | `frontend/modules/squads/squad_1_core/components/{SelfServiceDemoSimulator,SelfServiceView}.tsx` | Completado |
| `TASK-06` | Conectar `AccessLinkForm.tsx` y las 4 rutas de autoservicio + validar `tsc` y `lint` | `frontend/app/(intranet)/{recuperar-clave,restablecer-clave,activar-cuenta,activar-apoderado}/page.tsx` | Completado |
