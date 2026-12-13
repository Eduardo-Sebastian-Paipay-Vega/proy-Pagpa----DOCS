# Registro de Implementación — `SDD-2026-011`

## 1. Resumen de lo Implementado
Corrección de tres defectos hallados en las pruebas E2E de las Pantallas 29–31:
- permisos de lectura de bimestres para DOCENTE, ESTUDIANTE y APODERADO;
- desborde horizontal de la página;
- descarte silencioso de notas inválidas.

## 2. Archivos Modificados, Creados o Eliminados
| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Modificado | `backend/src/routes/grades.routes.ts` | Import de `requirePermission`; nueva ruta `GET /periods` con `grades:read` |
| Modificado | `frontend/modules/squads/squad_3_calificaciones/services/calificaciones.service.ts` | `loadPeriods` usa `/grades/periods?anioLectivoId=` |
| Modificado | `frontend/modules/squads/squad_3_calificaciones/components/Squad3Shared.tsx` | Ancho de `Squad3PageShell` por breakpoint, con `contain: inline-size` |
| Modificado | `frontend/modules/squads/squad_3_calificaciones/components/PlanillaModoExcelPanel.tsx` | `CELL_EXIT_KEYS` y bloqueo de la salida de celda con valor inválido |
| Modificado | `frontend/modules/squads/squad_3_calificaciones/components/MisCalificacionesPortalView.tsx` | Comentario de referencia al nuevo endpoint |
| Modificado | `frontend/modules/squads/squad_3_calificaciones/hooks/useGradebookWorkspace.ts` | Comentario de referencia al nuevo endpoint |

## 3. Decisiones Técnicas y Notas de Integración
- Se prefirió un endpoint propio bajo `/grades` antes que conceder `school:read` a DOCENTE, para no exponer el resto de la configuración escolar.
- El cierre de periodo sigue en `/school/periods/:id/close` (roles directivos). La UI ya lo condiciona con `ROLES_CLOSE_PERIOD`.

## 4. Referencias Git y Recuperación
| Campo | Valor observado |
|---|---|
| **Rama** | `sebas` |
| **Commit previo (base)** | `fdf9c593` |
| **Commit del cambio** | Pendiente de commit local |
| **Comando de comparación** | `git diff fdf9c593 HEAD -- backend/src/routes/grades.routes.ts frontend/modules/squads/squad_3_calificaciones/` |
| **Comando de reversión segura** | `git revert <hash_commit>` |
