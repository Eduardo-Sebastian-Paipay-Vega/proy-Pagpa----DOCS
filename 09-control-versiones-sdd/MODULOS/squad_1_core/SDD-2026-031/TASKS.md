# Lista de Tareas — `SDD-2026-031`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo, RF/CU y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 4):** Contratos / Migraciones actualizados (No aplica: usa endpoints `/api/v1` existentes).
- [x] **T4 (Paso 4):** Implementación sobre archivos originales del proyecto completada.
- [x] **T5 (Paso 5):** Verificaciones y pruebas reales ejecutadas; `TESTING.md` completado.
- [x] **T6 (Paso 6):** `IMPLEMENTACION.md` completado con rutas exactas, decisiones y commit Git.
- [x] **T7 (Paso 7):** Actualizados `SDD_VERSIONES/CHANGELOG.md`, `SDD_VERSIONES/TRAZABILIDAD.md`, `SDD_VERSIONES/VERSIONES.md` y `SDD_VERSIONES/MODULOS/squad_1_core/README.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Crear servicio de carga de KPIs reales por rol desde `/api/v1/*` | `frontend/modules/intranet/services/hub-kpis.service.ts` | Completado |
| `TASK-02` | Conectar `IntranetHubView.tsx` al servicio de KPIs reales con estados de carga, error y tarjetas `tabular-nums` | `frontend/modules/intranet/components/IntranetHubView.tsx` | Completado |
