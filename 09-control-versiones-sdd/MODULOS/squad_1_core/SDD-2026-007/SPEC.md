# Especificación del Cambio — `SDD-2026-007`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-007` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`) |
| **Módulo real** | `squad_1_core` (`frontend/modules/squads/squad_1_core/`, `frontend/components/ui/`, `frontend/app/(intranet)/intranet/`) |
| **Squad / Responsable** | Squad 1 — Core y Seguridad (Arquitecto Principal Frontend) |
| **RF / RNF / CU vinculados** | `RF-04`, `RF-05`, `RF-06`, `RF-08`, `RF-09`, `RF-68`, `RF-72`, `RF-73`, `RF-75` / `CU-USR-01`, `02`, `04`, `05`, `06`, `07`, `08`, `CU-SEG-04` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-21` |
| **Estado** | `Registrado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

1. `frontend/modules/squads/squad_1_core/CoreModuleView.tsx` concentraba 7 paneles monolíticos construidos con `TabView`, `DataTable`, `InputText` y `Button` de PrimeReact en una sola ruta `/intranet/usuarios`.
2. En el directorio de usuarios faltaba en la interfaz el flujo explícito de desenmascarado auditado de DNI (`POST /api/v1/users/:id/document` — `RF-68`) exigiendo motivo de al menos 10 caracteres conforme a la Ley N.° 29733.
3. No existían las rutas granulares dedicadas:
   - `/intranet/administracion/usuarios` (Pantalla 16)
   - `/intranet/administracion/roles` (Pantalla 21)
   - `/intranet/administracion/apoderados` (Pantalla 22)
   - `/intranet/perfil` (Pantalla 23)
4. Faltaban las primitivas `table.tsx`, `tabs.tsx`, `select.tsx`, `switch.tsx` y `textarea.tsx` en `frontend/components/ui/`.

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Desacoplar y migrar a **shadcn/ui** las Pantallas 16, 21, 22 y 23 del **Squad 1 (Bloque 2A)** bajo arquitectura Frontend-First con contrato dual (`API Real` + `Simulación Frontend`), conservando intactas todas las llamadas a `backend/src/routes/users.routes.ts` y `guardians.routes.ts`.
- **Dentro del alcance:**
  - Nuevas primitivas `shadcn/ui` en `frontend/components/ui/`: `table.tsx`, `tabs.tsx`, `select.tsx`, `switch.tsx`, `textarea.tsx`.
  - `frontend/modules/squads/squad_1_core/types/admin-users.types.ts`, `mocks/admin-users.mock.ts` y `services/admin-users.service.ts`.
  - Componentes modulares:
    - `UsersDirectoryPanel.tsx` (Pantalla 16): Directorio con DNI enmascarado (`****5678`), modal de desenmascarado auditado (`users:unmask` con motivo obligatorio `>= 10` caracteres), alta individual (`RF-05`), edición, invitación, baja/reactivación lógica e importación CSV/Excel con previsualización (`RF-06`).
    - `RolesRbacPanel.tsx` (Pantalla 21): Gestión de los 12 roles oficiales (`rol_usuario_enum`), asignación multirrol a usuarios con motivo auditable y matriz de los 20 permisos de `permisos_core`.
    - `GuardiansManagementPanel.tsx` (Pantalla 22): Padrón de vínculos apoderado-estudiante (`fichas_apoderados_verificados`), estado de consentimiento Ley N.° 29733 (`FIRMADO`, `PENDIENTE`, `REVOCADO`), creación de vínculo, envío de invitación y revocación.
    - `MyProfilePanel.tsx` (Pantalla 23): Autogestión de perfil personal (`GET/PATCH /api/v1/users/me`) y cambio autónomo de contraseña (`POST /api/v1/users/me/change-password`) con medidor de fortaleza.
    - `Squad1AdminDemoSimulator.tsx`: Barra flotante QA en `NODE_ENV === 'development'`.
  - Nuevas rutas en `frontend/app/(intranet)/intranet/`:
    - `administracion/usuarios/page.tsx`
    - `administracion/roles/page.tsx`
    - `administracion/apoderados/page.tsx`
    - `perfil/page.tsx`
  - Integración retrocompatible en `CoreModuleView.tsx` (`/intranet/usuarios`) y actualización de enlaces en `IntranetShell.tsx` / `hub.mock.ts`.
- **Fuera del alcance:**
  - Los paneles de Año Lectivo, Avisos y Auditoría de `CoreModuleView.tsx` se conservan funcionales en `/intranet/usuarios` hasta su propio bloque de migración.

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Primitivas UI) | `frontend/components/ui/{table,tabs,select,switch,textarea}.tsx` | Crear |
| Frontend (Squad 1 Types/Mocks/Services) | `frontend/modules/squads/squad_1_core/{types/admin-users.types.ts,mocks/admin-users.mock.ts,services/admin-users.service.ts}` | Crear |
| Frontend (Squad 1 Componentes) | `frontend/modules/squads/squad_1_core/components/{UsersDirectoryPanel,RolesRbacPanel,GuardiansManagementPanel,MyProfilePanel,Squad1AdminDemoSimulator}.tsx` | Crear |
| Frontend (Squad 1 Vista Integrada) | `frontend/modules/squads/squad_1_core/CoreModuleView.tsx` | Modificar |
| Frontend (Rutas App Router) | `frontend/app/(intranet)/intranet/{administracion/usuarios/page.tsx,administracion/roles/page.tsx,administracion/apoderados/page.tsx,perfil/page.tsx}` | Crear |
| Frontend (Navegación Intranet) | `frontend/modules/intranet/mocks/hub.mock.ts`, `frontend/modules/intranet/components/IntranetShell.tsx` | Modificar |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (Ley N.° 29733 y Desenmascarado Auditado):** Ninguna tabla expone el DNI completo por defecto (`****5678`); para revelar el DNI real se exige un `Dialog` con motivo de al menos 10 caracteres que invoca `POST /api/v1/users/:id/document`.
2. **CA-02 (Preservación 100% de Endpoints Reales):** `admin-users.service.ts` invoca todos los endpoints reales de `users.routes.ts` y `guardians.routes.ts` mediante `useCoreSession().request` cuando opera en modo `API Real`.
3. **CA-03 (4 Pantallas Desacopladas con `shadcn/ui`):** `/intranet/administracion/usuarios`, `/intranet/administracion/roles`, `/intranet/administracion/apoderados` y `/intranet/perfil` operan como rutas independientes y como pestañas dentro de `/intranet/usuarios`.
4. **CA-04 (Calidad Técnica):** `audit_primereact.py`, `npx tsc --noEmit` y `npm run lint` con **0 errores**.
