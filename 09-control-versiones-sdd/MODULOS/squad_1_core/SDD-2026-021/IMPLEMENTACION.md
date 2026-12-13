# Implementación — `SDD-2026-021`

## Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/modules/squads/squad_1_core/services/admin-users.service.ts` | Sin `catch → MOCK_*` ni rellenos; `NOT_AVAILABLE`; `createStaffUser` → `null` en modo real; CSV sin archivo lanza error; búsqueda de personas con menos de 2 caracteres → `[]` |
| `frontend/modules/squads/squad_1_core/services/school-audit.service.ts` | `fetchSchoolConfigurationBundle`, `fetchYearDetailsBundle` y `fetchNotificationsBundle` sin `catch` ni relleno; `institution` puede ser `null`; preferencias con `COALESCE(por_correo, true)` |
| `frontend/modules/squads/squad_1_core/services/self-service.service.ts` | Consentimiento sin texto de respaldo; `inspectTokenContext` solo en modo mock; sin vínculo de ejemplo tras activar |
| `frontend/modules/squads/squad_1_core/components/UsersDirectoryPanel.tsx` | Estado vacío inicial, `ApiErrorState`, recarga tras alta/CSV en modo real |
| `frontend/modules/squads/squad_1_core/components/RolesRbacPanel.tsx` | Sin estado mock; selección del primer usuario activo; `ApiErrorState`; vacío de permisos |
| `frontend/modules/squads/squad_1_core/components/GuardiansManagementPanel.tsx` | Sin estado mock; `ApiErrorState`; fila vacía; errores de búsqueda visibles; recarga tras crear vínculo en modo real |
| `frontend/modules/squads/squad_1_core/components/MyProfilePanel.tsx` | Perfil vacío inicial, `ApiErrorState`, DNI "No disponible" |
| `frontend/modules/squads/squad_1_core/components/SchoolConfigPanel.tsx` | Institución vacía inicial (antes, datos escritos en el código); `ApiErrorState` |
| `frontend/modules/squads/squad_1_core/components/GradingScalesPanel.tsx` | `ApiErrorState` y vaciado ante error |
| `frontend/modules/squads/squad_1_core/components/NotificationsCenterPanel.tsx` | `ApiErrorState`; `Promise.allSettled` para el directorio de destinatarios |
| `frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx` | Consentimiento cargando/error, envío bloqueado sin texto oficial; tarjeta del vínculo solo con datos de inspección |
| `frontend/modules/intranet/components/IntranetShell.tsx` | Campana sin notificaciones de ejemplo; estados de error y vacío; recarga si falla "marcar como leída" |

## Decisiones

- **`—` en vez de un valor plausible** para DNI, grado/sección y código de ficha: los endpoints actuales no los devuelven y ampliar el contrato es una decisión del Squad 1.
- **Las escalas CNEB de referencia (`MOCK_CNEB_DEFAULT_RANGES`) se conservan** en `GradingScalesPanel`: son la escala normativa de la R.V.M. N.° 094-2020-MINEDU usada como borrador y referencia, no datos simulados. Queda pendiente moverlas fuera de `mocks/` (fase E).
- **Revocar un vínculo y alternar el estado de una cuenta mantienen la actualización local** tras la respuesta 2xx del backend: reflejan exactamente el cambio confirmado.
- **Las ramas `mode === 'mock'` se conservan** para QA en `next dev` (inalcanzables en producción desde `SDD-2026-020`).

## Referencias Git

Base `f9f7d89b` (`sebas`), sin commit (junto con `SDD-2026-020`, también sin commit).
