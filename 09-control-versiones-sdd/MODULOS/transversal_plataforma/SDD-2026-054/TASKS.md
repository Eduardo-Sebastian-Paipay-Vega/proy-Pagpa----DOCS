# Lista de Tareas — `SDD-2026-054`

## Checklist de Ejecución

- [x] **T1 (Paso 1–2):** Módulo, RF/CU y archivos reales verificados; `SPEC.md` redactado.
- [x] **T2 (Paso 3):** `PLAN.md` y `TASKS.md` definidos con dependencias y estrategia de reversión.
- [x] **T3 (Paso 3):** No aplica actualización de contratos OpenAPI ni migraciones SQL.
- [x] **T4 (Paso 4):** Implementación sobre `frontend/components/ui/sheet.tsx` y `frontend/modules/landing/components/Navbar.tsx` completada.
- [x] **T5 (Paso 5):** Verificaciones técnicas y visuales en Playwright ejecutadas; `TESTING.md` completado.
- [x] **T6 (Paso 6):** `IMPLEMENTACION.md` completado con rutas exactas, decisiones y referencia Git.
- [x] **T7 (Paso 7):** Actualizados `SDD_VERSIONES/CHANGELOG.md`, `SDD_VERSIONES/TRAZABILIDAD.md`, `SDD_VERSIONES/VERSIONES.md`, `SDD_VERSIONES/MODULOS/transversal_plataforma/README.md` y `SDD_VERSIONES/MODULOS/squad_5_secretaria/README.md`.

---

## Desglose Técnico de Tareas

| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Portar `SheetContent` a `document.body` con bloqueo de scroll, gestión de foco, cierre seguro con `Escape` y `shrink-0` en `SheetHeader` | `frontend/components/ui/sheet.tsx` | Completada |
| `TASK-02` | Ajustar espaciado `< sm` del `Navbar`, cierre en cambio de ruta, `pr-12` en `SheetHeader` y anillos de foco en el drawer móvil | `frontend/modules/landing/components/Navbar.tsx` | Completada |
| `TASK-03` | Ejecutar compuertas Q1–Q7 (`audit_primereact.py`, `lint`, `tsc`, `build:vinext`, Playwright Chromium en `360`/`768`/`1280` px) | `frontend/` | Completada |
| `TASK-04` | Registrar expediente `SDD-2026-054` y actualizar índices acumulativos | `SDD_VERSIONES/` | Completada |
