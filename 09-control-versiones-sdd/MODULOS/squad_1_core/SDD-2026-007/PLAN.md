# Plan Técnico de Implementación — `SDD-2026-007`

## 1. Estrategia Técnica (Cómo se realizará)

- **Primitivas `shadcn/ui` (`frontend/components/ui/`):**
  - Crear `table.tsx` (`Table`, `TableHeader`, `TableBody`, `TableRow`, `TableHead`, `TableCell`), `tabs.tsx` (`Tabs`, `TabsList`, `TabsTrigger`, `TabsContent`), `select.tsx`, `switch.tsx` y `textarea.tsx` con `cn()` de `@/lib/utils`.
- **Contrato Dual en `frontend/modules/squads/squad_1_core/`:**
  - `types/admin-users.types.ts`: Contratos `StaffUserItem`, `CsvImportPreviewResult`, `CsvImportRowDraft`, `GuardianLinkItem`, `RolePermissionMatrixItem` y `UserProfileData`.
  - `mocks/admin-users.mock.ts`: Directorio realista de personal y estudiantes UNSCH con DNI enmascarado (`****2101`, `****9184`, etc.), lote CSV de 5 docentes listo para previsualizar/importar, matriz de los 12 roles oficiales con los 20 permisos de `permisos_core` y padrón de apoderados con estado de consentimiento Ley N.° 29733.
  - `services/admin-users.service.ts`: Servicio adaptador que recibe `request` de `useCoreSession()` y un flag `mode: 'real' | 'mock'`. En modo `real`, ejecuta las peticiones HTTP reales a `/users`, `/users/:id/document`, `/users/import/preview`, `/users/import/commit`, `/users/roles`, `/users/permissions`, `/guardians/links`, `/users/me`, `/users/me/change-password` con fallback seguro de lectura si el backend no está levantado en entorno local.
- **Vistas Modulares y Rutas App Router:**
  - Crear `UsersDirectoryPanel.tsx`, `RolesRbacPanel.tsx`, `GuardiansManagementPanel.tsx`, `MyProfilePanel.tsx` y `Squad1AdminDemoSimulator.tsx`.
  - Conectar las 4 páginas nuevas en `frontend/app/(intranet)/intranet/` y actualizar `CoreModuleView.tsx` para reutilizar estos 4 paneles.

---

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `frontend/modules/squads/squad_1_core/SessionProvider.tsx`, `frontend/components/ui/*`, `react-hook-form`, `zod`.
- **Impacta a:** `frontend/modules/squads/squad_1_core/CoreModuleView.tsx`, `frontend/modules/intranet/mocks/hub.mock.ts`, `frontend/modules/intranet/components/IntranetShell.tsx` y nuevas rutas bajo `frontend/app/(intranet)/intranet/`.

---

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Exposición accidental de DNI completo en listado | Baja / Alta | El listado solo renderiza `documentoMascara` (`****1234`). El DNI completo solo se muestra temporalmente tras completar el modal de motivo auditable (`>= 10` caracteres). |
| Ruptura de los paneles de Año Lectivo, Avisos y Auditoría en `CoreModuleView.tsx` | Baja / Media | Mantener intactos `SchoolPanel`, `NoticesPanel` y `AuditPanel` dentro de `CoreModuleView.tsx` y reemplazar únicamente `UsersPanel`, `RolesPanel`, `GuardiansPanel` y `ProfilePanel`. |

---

## 4. Plan de Pruebas Previsto

- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`
- `cd frontend && npx tsc --noEmit`
- `cd frontend && npm run lint`

---

## 5. Estrategia de Reversión en Git (Obligatoria)

- **Commit base antes del cambio:** `b28e9b51` (rama `dev`)
- **Reversión no destructiva recomendada:**
  - `git restore --source b28e9b51 -- frontend/modules/squads/squad_1_core/CoreModuleView.tsx`
