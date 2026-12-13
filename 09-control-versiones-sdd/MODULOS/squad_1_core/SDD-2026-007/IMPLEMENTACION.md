# Registro de Implementación — `SDD-2026-007`

## 1. Resumen de lo Implementado

Se desacoplaron y migraron a **shadcn/ui** las 4 pantallas de gestión de personas del **Squad 1 — Core y Seguridad (Bloque 2A)**:
- **Pantalla 16 (`/intranet/administracion/usuarios` — `UsersDirectoryPanel.tsx`):** Directorio escolar con DNI enmascarado (`****1234`), modal de desenmascarado auditado (`POST /api/v1/users/:id/document` — `RF-68`), alta individual (`RF-05`), edición, invitación, baja/reactivación lógica (`RF-08`) e importación masiva CSV/Excel con vista previa (`RF-06`).
- **Pantalla 21 (`/intranet/administracion/roles` — `RolesRbacPanel.tsx`):** Gestión de los 12 roles oficiales (`rol_usuario_enum`), asignación multirrol por usuario (`RF-04`) y matriz interactiva de los 20 permisos de `permisos_core` (`RF-73`).
- **Pantalla 22 (`/intranet/administracion/apoderados` — `GuardiansManagementPanel.tsx`):** Padrón de vínculos apoderado-estudiante (`fichas_apoderados_verificados`), estado de consentimiento Ley N.° 29733 (`FIRMADO`, `PENDIENTE`, `REVOCADO`), creación de vínculo, envío de invitación y revocación (`RF-75`).
- **Pantalla 23 (`/intranet/perfil` — `MyProfilePanel.tsx`):** Autogestión de datos de contacto (`GET/PATCH /api/v1/users/me`) y cambio autónomo de contraseña (`POST /api/v1/users/me/change-password`) con medidor de fortaleza en tiempo real (`RF-09`).

---

## 2. Archivos Modificados, Creados o Eliminados

| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Creado | `frontend/components/ui/table.tsx` | Primitivas `Table`, `TableHeader`, `TableBody`, `TableRow`, `TableHead`, `TableCell`. |
| Creado | `frontend/components/ui/tabs.tsx` | Primitivas `Tabs`, `TabsList`, `TabsTrigger`, `TabsContent`. |
| Creado | `frontend/components/ui/select.tsx` | Primitiva `Select` institucional. |
| Creado | `frontend/components/ui/switch.tsx` | Primitiva `Switch` accesible (`role="switch"`). |
| Creado | `frontend/components/ui/textarea.tsx` | Primitiva `Textarea` institucional. |
| Creado | `frontend/modules/squads/squad_1_core/types/admin-users.types.ts` | Contratos `StaffUserItem`, `CsvImportPreviewSummary`, `RolePermissionMatrixItem`, `GuardianLinkItem`, `MyProfileData`. |
| Creado | `frontend/modules/squads/squad_1_core/mocks/admin-users.mock.ts` | Directorio realista UNSCH con DNI enmascarado, lote CSV de 5 docentes, matriz de 12 roles × 20 permisos y vínculos de apoderados. |
| Creado | `frontend/modules/squads/squad_1_core/services/admin-users.service.ts` | Capa adaptadora dual (`API Real` mediante `useCoreSession().request` + `Simulación Frontend`). |
| Creado | `frontend/modules/squads/squad_1_core/components/Squad1AdminDemoSimulator.tsx` | Barra flotante QA en `NODE_ENV === 'development'` para simular lote CSV de 5 docentes y flujo `users:unmask`. |
| Creado | `frontend/modules/squads/squad_1_core/components/UsersDirectoryPanel.tsx` | Pantalla 16 (Directorio, Unmask DNI `RF-68`, Alta `RF-05`, Importación CSV `RF-06`, Baja lógica `RF-08`). |
| Creado | `frontend/modules/squads/squad_1_core/components/RolesRbacPanel.tsx` | Pantalla 21 (12 Roles Oficiales, Asignación Multirrol `RF-04` y Matriz de 20 Permisos `RF-73`). |
| Creado | `frontend/modules/squads/squad_1_core/components/GuardiansManagementPanel.tsx` | Pantalla 22 (Padrón de Apoderados `fichas_apoderados_verificados` y Consentimiento Ley N.° 29733 `RF-75`). |
| Creado | `frontend/modules/squads/squad_1_core/components/MyProfilePanel.tsx` | Pantalla 23 (Autogestión de Perfil y Cambio Autónomo de Contraseña `RF-09`). |
| Creado | `frontend/app/(intranet)/intranet/administracion/usuarios/page.tsx` | Ruta dedicada Pantalla 16. |
| Creado | `frontend/app/(intranet)/intranet/administracion/roles/page.tsx` | Ruta dedicada Pantalla 21. |
| Creado | `frontend/app/(intranet)/intranet/administracion/apoderados/page.tsx` | Ruta dedicada Pantalla 22. |
| Creado | `frontend/app/(intranet)/intranet/perfil/page.tsx` | Ruta dedicada Pantalla 23. |
| Modificado | `frontend/modules/squads/squad_1_core/CoreModuleView.tsx` | Integración de los 4 paneles `shadcn/ui` con `Tabs` y preservación de `SchoolPanel`, `NoticesPanel` y `AuditPanel`. |
| Modificado | `frontend/modules/intranet/mocks/hub.mock.ts`, `frontend/modules/intranet/components/IntranetShell.tsx` | Inclusión de las 4 rutas granulares en el Sidebar, Hub Central y breadcrumbs. |

---

## 3. Decisiones Técnicas y Notas de Integración

- Se garantizó que ninguna tabla exponga números de DNI completos en su renderizado inicial; el botón `"Ver DNI"` exige obligatoriamente un motivo justificado de al menos 10 caracteres que se envía a `POST /api/v1/users/:id/document` (`RF-68`).

---

## 4. Referencias Git y Recuperación

| Campo | Valor observado |
|---|---|
| **Rama** | `dev` |
| **Commit previo (base)** | `b28e9b51` |
| **Commit del cambio** | Pendiente de commit local en `dev` |
| **Comando de comparación** | `git diff b28e9b51 -- frontend/modules/squads/squad_1_core/ frontend/app/(intranet)/intranet/ frontend/components/ui/` |
| **Comando de reversión segura** | `git restore --source b28e9b51 -- frontend/modules/squads/squad_1_core/CoreModuleView.tsx` |
