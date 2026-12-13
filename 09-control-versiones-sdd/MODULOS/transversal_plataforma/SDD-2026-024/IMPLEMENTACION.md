# Implementación — `SDD-2026-024`

## Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/modules/intranet/config/navigation.config.ts` | Nuevo: navegación movida sin cambios desde `mocks/hub.mock.ts` |
| `frontend/modules/intranet/mocks/hub.mock.ts` | Conserva solo datos de ejemplo (KPIs, período, notificaciones y catálogo de módulos sin uso) |
| `frontend/modules/intranet/config/sidebar.config.ts` | Importa la navegación desde `navigation.config.ts` |
| `frontend/modules/intranet/components/IntranetHubView.tsx` | KPIs y período solo en sesión simulada; aviso en sesión real |
| `frontend/modules/intranet/components/IntranetShell.tsx` | Período del encabezado solo en sesión simulada; navegación desde `config/` |
| `frontend/modules/squads/squad_1_core/SessionProvider.tsx` | `isSimulatedSession` en el contexto |

## Cierre de la auditoría anti-mock (fases A–E)

Pendientes que requieren decisión del líder o de los squads (no se inventan endpoints ni reglas):

- KPIs reales por rol en el hub y endpoint del período académico vigente accesible a todos los roles.
- *Dead endpoints* detectados en el Tiempo 1, sin consumidor en el frontend: `PATCH /academics/sections/:id/tutor`, `POST /curriculum/courses/:courseId/competencies`, `POST /curriculum/alerts/evaluate`, `DELETE /guardians/consent`, rutas `/users/dynamic-*` y `GET /auth/me` (conectar o retirar).
- Retirar los archivos `mocks/` del árbol productivo (hoy solo se usan en ramas de simulación que `MOCKS_ALLOWED` limita a `next dev`).
- `INTRANET_HUB_MODULES` y `canSeeHubLink` en `hub.mock.ts` no tienen consumidores.
- Pendientes de fases anteriores: jornada docente (H-12), lectura SIAGIE, pasar lista desde el padrón, QR escaneable (H-22), calendario cívico público y documentos de menos de 8 dígitos en Mesa de partes.

## Referencias Git

Base `f9f7d89b` (`sebas`). Sin commit: pendiente de confirmación explícita.
