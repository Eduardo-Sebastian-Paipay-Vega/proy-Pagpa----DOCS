# Plan Técnico de Implementación — `SDD-2026-011`

## 1. Estrategia Técnica
- **Backend:** añadir `router.get('/periods', requirePermission('grades:read'), ...)` en `backend/src/routes/grades.routes.ts`. La ruta valida `anioLectivoId` con Zod y consulta `periodos_academicos` dentro de `withTenant`. Solo lee `id, tipo, numero, fecha_inicio, fecha_fin, fecha_limite_notas, cerrado` y no abre el resto de `/school`.
- **Frontend:** `loadPeriods` en `services/calificaciones.service.ts` pasa a `/grades/periods`.
- **Layout:** `Squad3PageShell` fija su ancho desde el viewport, con descuentos por breakpoint y `contain: inline-size`.
- **Planilla:** constante `CELL_EXIT_KEYS` y retorno temprano en el `onKeyDown` de `GradeCell` cuando la celda es inválida.

## 2. Dependencias e Impacto Cruzado
- Usa `requirePermission` del Squad 1 y el permiso existente `grades:read`. No se crean permisos ni migraciones.
- No cambia el contrato de `/school/years/:id/periods`, que sigue disponible para los roles con `school:read`.

## 3. Riesgos y Mitigación
| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Exponer datos de otro tenant | Baja / Alta | Consulta dentro de `withTenant` (RLS por tenant) |
| El ancho fijo rompe vistas móviles | Media / Media | Descuentos por breakpoint (`base`, `sm`, `lg`) y verificación en navegador |
| El bloqueo de teclas impide salir de la celda | Baja / Media | Escape sigue restaurando el valor; solo se bloquea con un valor inválido |

## 4. Plan de Pruebas Previsto
Build, lint y tests del backend; `tsc` y lint del frontend; auditor PrimeReact; prueba manual en navegador con una cuenta DOCENTE de QA contra la BD de desarrollo, restaurando las notas que se toquen.

## 5. Estrategia de Reversión en Git
`git revert <hash_commit>` del commit que registre este cambio. Antes del commit: `git restore -- <rutas>` de los archivos listados en `IMPLEMENTACION.md`.
