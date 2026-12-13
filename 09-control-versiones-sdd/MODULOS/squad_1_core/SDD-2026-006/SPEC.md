# Especificación del Cambio — `SDD-2026-006`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-006` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`) |
| **Módulo real** | `squad_1_core` (`frontend/modules/intranet/`, `frontend/app/(intranet)/layout.tsx`, `frontend/components/ui/`) |
| **Squad / Responsable** | Squad 1 — Core y Seguridad (Arquitecto Principal Frontend) |
| **RF / RNF / CU vinculados** | `RF-02`, `RF-04`, `RF-76` / `CU-SEG-02`, `CU-SEG-04`, `CU-USR-09` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-21` |
| **Estado** | `Registrado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

1. `frontend/app/(intranet)/layout.tsx` aplicaba el mismo contenedor simple tanto a las páginas públicas de acceso (`/login`, `/recuperar-*`, `/activar-*`) como a las páginas internas (`/intranet/*`), careciendo de un **Dashboard Shell (`IntranetShell`)** con Sidebar RBAC, Topbar con notificaciones en tiempo real (`RF-76`), conmutador de rol activo (`RF-04`) y detector de inactividad con advertencia previa de 60 segundos (`RF-02`).
2. `frontend/modules/intranet/components/IntranetHub.tsx` utilizaba `Button` de PrimeReact y carecía de KPIs adaptados a cada uno de los 12 roles oficiales y de un simulador QA para probar el filtrado dinámico RBAC sin reiniciar sesión.

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Evolucionar el contenedor de la Intranet (`IntranetShell.tsx`) y la Pantalla 15: Hub Central (`/intranet` — `IntranetHubView.tsx`) a **shadcn/ui** bajo arquitectura Frontend-First con contrato dual (`API Real` + `Simulación Frontend`), preservando `SessionGate`, `logout()`, `request('/notifications/unread-count')` y `subscribeNotifications()`.
- **Dentro del alcance:**
  - Nuevas primitivas `shadcn/ui` en `frontend/components/ui/`: `avatar.tsx`, `dropdown-menu.tsx`, `sheet.tsx`.
  - `frontend/modules/intranet/types/navigation.types.ts`: Mapa completo de navegación por los 5 Squads (M1–M13), los 12 roles oficiales y los 20 permisos de `permisos_core`.
  - `frontend/modules/intranet/mocks/hub.mock.ts`: KPIs contextuales por cada uno de los 12 roles oficiales y notificaciones internas de muestra.
  - `frontend/modules/intranet/components/IntranetShell.tsx`: Sidebar fijo en desktop (`lg:w-64`) + `Sheet` drawer en móvil (solo para rutas `/intranet/*`), Topbar sticky (`h-16`) con breadcrumb dinámico, Año Lectivo activo (`2026-II · Bimestre III`), Conmutador Rápido de Rol, Popover/Dropdown de Notificaciones (`tabular-nums`), menú de usuario, botón `"Cerrar Sesión"` y Detector de Inactividad (`RF-02`) con modal de cuenta regresiva de 60s.
  - `frontend/modules/intranet/components/IntranetHubView.tsx` y `IntranetHubDemoSimulator.tsx`.
  - Actualización de `frontend/app/(intranet)/layout.tsx`, `frontend/modules/intranet/components/IntranetHub.tsx` y `frontend/modules/intranet/index.ts`.
- **Fuera del alcance:**
  - No se modifican las vistas internas específicas de los Squads 2–5 (`/intranet/asistencia`, `/intranet/calificaciones`, `/intranet/analitica`, `/intranet/libretas`), que ahora quedan envueltas automáticamente dentro de `IntranetShell`.

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Primitivas UI) | `frontend/components/ui/{avatar,dropdown-menu,sheet}.tsx` | Crear |
| Frontend (Intranet Types) | `frontend/modules/intranet/types/navigation.types.ts` | Crear |
| Frontend (Intranet Mocks) | `frontend/modules/intranet/mocks/hub.mock.ts` | Crear |
| Frontend (Intranet Components) | `frontend/modules/intranet/components/{IntranetShell,IntranetHubView,IntranetHubDemoSimulator}.tsx` | Crear |
| Frontend (Intranet Legacy Wrapper) | `frontend/modules/intranet/components/IntranetHub.tsx`, `frontend/modules/intranet/index.ts` | Modificar |
| Frontend (Layout Intranet) | `frontend/app/(intranet)/layout.tsx` | Modificar |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (Separación Rutas Auth vs. Rutas `/intranet/*`):** `/login`, `/recuperar-clave`, `/restablecer-clave`, `/activar-cuenta` y `/activar-apoderado` renderizan sin Sidebar; toda ruta `/intranet/*` renderiza dentro de `IntranetShell`.
2. **CA-02 (RBAC Dinámico `RF-04`):** El Sidebar y las tarjetas del Hub filtran menús y KPIs en tiempo real según el `activeRole` y los 20 permisos oficiales de `permisos_core`.
3. **CA-03 (Campana de Notificaciones `RF-76`):** Topbar consulta `GET /api/v1/notifications/unread-count` y escucha `subscribeNotifications()` con fallback a notificaciones de muestra en modo QA.
4. **CA-04 (Inactividad `RF-02`):** `Dialog` preventivo *"Tu sesión expirará en 60 segundos por inactividad"* con botón *"Mantener sesión activa"* o redirección a `/login?reason=inactivity`.
5. **CA-05 (Calidad Técnica):** `audit_primereact.py`, `npx tsc --noEmit` y `npm run lint` con **0 errores**.
