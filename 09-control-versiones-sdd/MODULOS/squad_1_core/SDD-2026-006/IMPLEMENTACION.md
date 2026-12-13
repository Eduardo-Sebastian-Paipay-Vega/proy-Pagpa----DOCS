# Registro de Implementación — `SDD-2026-006`

## 1. Resumen de lo Implementado

Se evolucionaron el contenedor principal de la Intranet (`frontend/app/(intranet)/layout.tsx` + `IntranetShell.tsx`) y la **Pantalla 15: Hub Central (`/intranet` — `IntranetHubView.tsx`)** a **shadcn/ui** bajo arquitectura Frontend-First con contrato dual (`API Real` + `Simulación Frontend`), cubriendo `RF-02` (cierre de sesión e inactividad con advertencia de 60s), `RF-04` (filtrado dinámico RBAC por rol activo y los 20 permisos de `permisos_core`) y `RF-76` (campana de notificaciones en tiempo real).

---

## 2. Archivos Modificados, Creados o Eliminados

| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Creado | `frontend/components/ui/avatar.tsx` | Primitiva `Avatar` y `AvatarFallback` con iniciales sobre fondo Borgoña `#4F000B`. |
| Creado | `frontend/components/ui/dropdown-menu.tsx` | Primitivas accesibles `DropdownMenu`, `DropdownMenuTrigger`, `DropdownMenuContent`, `DropdownMenuLabel`, `DropdownMenuSeparator`, `DropdownMenuItem`. |
| Creado | `frontend/components/ui/sheet.tsx` | Primitivas `Sheet`, `SheetTrigger`, `SheetContent`, `SheetHeader`, `SheetTitle` para el drawer lateral móvil. |
| Creado | `frontend/modules/intranet/types/navigation.types.ts` | Los 20 permisos oficiales de `permisos_core`, estructura `IntranetNavItem`, `RoleKpiMetric` e `InternalNotificationItem`. |
| Creado | `frontend/modules/intranet/mocks/hub.mock.ts` | Mapa de navegación de los 5 Squads, KPIs contextuales por los 12 roles oficiales y notificaciones internas de muestra. |
| Creado | `frontend/modules/intranet/components/IntranetHubDemoSimulator.tsx` | Barra flotante QA en `NODE_ENV === 'development'` para conmutar entre cualquiera de los 12 roles oficiales en vivo y probar el modal de inactividad `RF-02`. |
| Creado | `frontend/modules/intranet/components/IntranetShell.tsx` | Shell condicional (sin Sidebar en rutas de acceso `/login`, `/recuperar-*`, `/activar-*`; Dashboard con Sidebar `lg:w-64`, `Sheet` móvil, Topbar sticky `h-16`, campana `RF-76` y modal de inactividad `RF-02` en rutas `/intranet/*`). |
| Creado | `frontend/modules/intranet/components/IntranetHubView.tsx` | Vista principal de `/intranet` 100% `shadcn/ui` con banner de bienvenida multirrol, 4 KPIs (`tabular-nums`) y tarjetas de acceso rápido filtradas por RBAC. |
| Modificado | `frontend/modules/intranet/components/IntranetHub.tsx` | Wrapper retrocompatible que delega en `IntranetHubView` eliminando `primereact/button`. |
| Modificado | `frontend/modules/intranet/index.ts` | Exportación de `IntranetHubView`, `IntranetShell` y `navigation.types`. |
| Modificado | `frontend/app/(intranet)/layout.tsx` | Envoltura de `SessionProvider` + `IntranetShell`. |

---

## 3. Decisiones Técnicas y Notas de Integración

- `IntranetShell.tsx` distingue mediante `usePathname().startsWith('/intranet')` entre las pantallas públicas de autenticación/autoservicio y las pantallas protegidas de intranet, garantizando que `/login`, `/recuperar-clave`, `/restablecer-clave`, `/activar-cuenta` y `/activar-apoderado` conserven su vista limpia sin Sidebar.

---

## 4. Referencias Git y Recuperación

| Campo | Valor observado |
|---|---|
| **Rama** | `dev` |
| **Commit previo (base)** | `b28e9b51` |
| **Commit del cambio** | Pendiente de commit local en `dev` |
| **Comando de comparación** | `git diff b28e9b51 -- frontend/app/(intranet)/layout.tsx frontend/modules/intranet/ frontend/components/ui/` |
| **Comando de reversión segura** | `git restore --source b28e9b51 -- frontend/app/(intranet)/layout.tsx frontend/modules/intranet/components/IntranetHub.tsx frontend/modules/intranet/index.ts` |
