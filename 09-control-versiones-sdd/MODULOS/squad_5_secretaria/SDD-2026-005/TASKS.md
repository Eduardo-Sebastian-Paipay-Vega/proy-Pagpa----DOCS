# Lista de Tareas — `SDD-2026-005`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo `squad_5_secretaria`, `RF-69`, `RF-70`, `RF-84`, `RF-85` y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 4):** Crear `portal-public.types.ts`, `portal-public.mock.ts`, `portal-public.service.ts` y `PortalPublicDemoSimulator.tsx`.
- [x] **T4 (Paso 4):** Crear `CarteleraDigitalSection.tsx`, integrar en `/` y limpiar imports no usados en `Home.tsx`.
- [x] **T5 (Paso 4):** Evolucionar `/noticias/page.tsx`, crear `/noticias/[slug]/page.tsx` e integrar Calendario Cívico (`RF-70`) en `/contacto/page.tsx`.
- [x] **T6 (Paso 5–6):** Ejecutar `npx tsc --noEmit` y `npm run lint`; completar `TESTING.md` e `IMPLEMENTACION.md`.
- [x] **T7 (Paso 7):** Actualizar `SDD_VERSIONES/CHANGELOG.md`, `SDD_VERSIONES/TRAZABILIDAD.md`, `SDD_VERSIONES/VERSIONES.md` y `SDD_VERSIONES/MODULOS/squad_5_secretaria/README.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Definir contratos de Cartelera, Noticias con Galería y Calendario Cívico | `frontend/modules/landing/types/portal-public.types.ts` | Completado |
| `TASK-02` | Crear catálogo de mocks UNSCH (comunicados, noticias con galería, calendario Ayacucho) | `frontend/modules/landing/mocks/portal-public.mock.ts` | Completado |
| `TASK-03` | Implementar servicio adaptador dual hacia `/public/portal/:codigoModular` | `frontend/modules/landing/services/portal-public.service.ts` | Completado |
| `TASK-04` | Construir `PortalPublicDemoSimulator.tsx` y `CarteleraDigitalSection.tsx` + limpiar `Home.tsx` | `frontend/modules/landing/components/*.tsx`, `frontend/app/(landing)/page.tsx` | Completado |
| `TASK-05` | Actualizar `/noticias`, crear `/noticias/[slug]` y añadir Calendario Cívico en `/contacto` | `frontend/app/(landing)/{noticias,contacto}/**` | Completado |
