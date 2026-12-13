# Implementación — `SDD-2026-014`

## Archivos
| Archivo | Cambio |
|---|---|
| `database/migrations/20261122000100_s2_s5_cierre_brechas.sql` | **Nuevo.** `asistencias_docentes`; `tenant_id` + RLS en `expedientes_movimientos` y `expedientes_adjuntos`; `vm_asistencia_mensual`, `v_asistencia_mensual` y `fn_refrescar_asistencia_mensual()` |
| `frontend/modules/squads/squad_5_secretaria/types/portal-difusion.types.ts` | **Nuevo.** Tipos API y de vista |
| `frontend/modules/squads/squad_5_secretaria/services/portal-difusion.service.ts` | **Nuevo.** Adaptador dual y `PORTAL_PUBLISH_ROLES` |
| `frontend/modules/squads/squad_5_secretaria/components/PortalDifusionPanel.tsx` | **Nuevo.** Pestañas Comunicados / Noticias |
| `frontend/app/(intranet)/intranet/secretaria/portal/page.tsx` | **Nuevo.** Ruta delgada |
| `frontend/modules/squads/index.ts` | Export `PortalDifusionPanel` |
| `frontend/modules/squads/squad_5_secretaria/components/Squad5Shared.tsx` | Pestaña "Portal web" en `SQUAD5_ROUTES` |
| `frontend/modules/intranet/mocks/hub.mock.ts` | Entrada `squad5-portal` |

## Decisiones
- **`asistencias_docentes`:**
  - FK compuestas `(tenant_id, …)` a `anios_lectivos`, `usuarios` y `carga_lectiva`, como el núcleo;
  - `horas_dictadas` es columna generada desde ingreso y salida;
  - los CHECK exigen motivo (mín. 5 caracteres) para JUSTIFICADA o REPROGRAMADA, fecha nueva para REPROGRAMADA y hora de ingreso para DICTADA o TARDANZA.
- **Auditoría:** un trigger `AFTER UPDATE` registra los cambios de estado, motivo o fecha reprogramada mediante `fn_registrar_auditoria` (módulo `attendance`, acción `TEACHER_ATTENDANCE_UPDATE`).
- **`vm_asistencia_mensual`:**
  - cuenta como asistencia PRESENTE y TARDANZA_*;
  - tiene índice único para `REFRESH … CONCURRENTLY`;
  - la función de refresco exige un tenant en contexto.
- **Panel:**
  - el cuerpo de la noticia se escribe en texto plano; se escapa y se envuelve en `<p>` antes de enviarlo como `cuerpoHtml`, así no se inyecta HTML;
  - el botón "Publicar" solo aparece si el rol activo está entre los que acepta el backend.

## Git
- **Base:** `d4fec3f3` (`sebas`). Sin commit.

## Reversión
- **Antes de aplicar la migración:**
  - `git restore --source d4fec3f3 -- frontend/modules/squads/index.ts frontend/modules/squads/squad_5_secretaria/components/Squad5Shared.tsx frontend/modules/intranet/mocks/hub.mock.ts`;
  - borrar los archivos nuevos.
- **Si la migración ya se aplicó:** crear una migración inversa. No editar la ya aplicada.
