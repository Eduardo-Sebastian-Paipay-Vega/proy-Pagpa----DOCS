# Plan de implementación — Pendientes de RBAC y navegación (post SDD-2026-017)

**Fecha:** 2026-11-22 · **Rama base:** `sebas` (PR #16 → `dev`) · **Responsable principal:** Squad 1 (Core y Seguridad)
**Origen:** hallazgos de [`plan.md` §X](plan.md) y del expediente [`SDD-2026-017`](../../09-control-versiones-sdd/MODULOS/squad_1_core/SDD-2026-017/SPEC.md).

> [!IMPORTANT]
> Este plan solo ordena trabajo; no cambia código. Cada fase que modifique código abre su propio expediente `SDD-2026-NNN` (AGENTS.md §8) y debe pasar `npm run lint` y `npm run build` en `frontend/` (y `backend/` si aplica).

---

## 0. Evidencia de partida (verificada en el código el 2026-11-22)

| # | Hallazgo | Evidencia | Impacto |
|:--|:--|:--|:--|
| H1 | **Defecto real:** Año escolar y Escalas CNEB comprueban `config:manage`, un permiso que no existe en `permisos_core`. Con sesión real **nadie** puede editar, ni SUPERADMIN (recibe los 20 códigos, no `*`). El backend sí exige `school:manage`. | `frontend/modules/squads/squad_1_core/components/SchoolConfigPanel.tsx:86`, `GradingScalesPanel.tsx:74`; `backend/src/routes/school.routes.ts:10-14` | Alto: RF-07, RF-10–RF-14 quedan en solo lectura fuera del modo simulación |
| H2 | El catálogo del frontend (`OFFICIAL_CORE_PERMISSIONS`) mezcla 7 códigos inexistentes y omite 8 reales; `CorePermissionCode` admite `\| string`, así que TypeScript no detecta errores. | `frontend/modules/intranet/types/navigation.types.ts:6-29`; seed en `database/migrations/20261023190000_s1_rbac_y_cola.sql` | Medio: documentación engañosa y riesgo de nuevos H1 |
| H3 | `requiredPermissions` del menú y los mocks usan códigos inexistentes (`grades:write`, `students:manage`, `documents:issue`, etc.). | `frontend/modules/intranet/mocks/hub.mock.ts` (17 usos), `squad_1_core/mocks/auth.mock.ts` (4), `admin-users.mock.ts` (19) | Bajo hoy (el menú filtra por rol), pero el modo simulación QA concede permisos que la BD nunca da |
| H4 | **Rol activo vs. unión de roles:** el frontend decide por el rol activo (RF-04); el backend (`requireRoles`, `requirePermission`) acepta cualquier rol o permiso del usuario. Un usuario DIRECTIVO+DOCENTE operando como DOCENTE puede llamar al API de dirección. | `backend/src/middlewares/rbac.middleware.ts:28,41`; `IntranetShell.tsx` (`getAuthorizedNavItemsForRole`) | Medio: requiere decisión de diseño (ver F3) |
| H5 | Las lecturas (`GET`) de `academics`, `analytics`, `attendance`, `curriculum`, `documents` y `grades` solo exigen sesión; los roles se validan en escrituras o dentro del handler. El menú puede mostrar u ocultar, pero no protege datos. | Inventario de `backend/src/routes/*.routes.ts` | Medio: revisar qué lecturas exponen datos personales (Ley 29733) |
| H6 | No se probó F5 ni el sidebar con sesión real del backend; el dev en puerto distinto de 3000 recibe "Origen no permitido" (CORS). | `SDD-2026-017/TESTING.md` | Bajo: deuda de verificación |
| H7 | El breadcrumb de `IntranetShell` está escrito a mano y desfasado (en `/calificaciones/conclusiones` muestra "Planilla Modo Excel"). | `IntranetShell.tsx` (`resolveBreadcrumbTitle`) | Bajo: UX |

---

## 1. Fases, orden y dependencias

```mermaid
flowchart LR
  F1[F1 Corregir config:manage] --> F2[F2 Catálogo de permisos tipado]
  F2 --> F4[F4 Mocks QA alineados]
  F3[F3 Decisión rol activo] --> F5[F5 Enforcement backend]
  F2 --> F6[F6 Verificación E2E con sesión real]
  F4 --> F6
  F5 --> F6
  F7[F7 Breadcrumb desde sidebar.config] -.independiente.-> F6
```

| Fase | Prioridad | Tamaño | Depende de | Squad |
|:--|:--:|:--:|:--|:--|
| F1 | Alta | S | — | 1 |
| F2 | Alta | M | F1 | 1 |
| F3 | Alta (decisión) | S | — | Líder + Squad 1 |
| F4 | Media | S | F2 | 1 |
| F5 | Media | M–L | F3 | 1 (+ revisión de 2–5) |
| F6 | Media | M | F2, F4, F5 | 1 (QA con todos) |
| F7 | Baja | S | — | 1 |

---

## 2. Detalle por fase

### F1 — Corregir `config:manage` → `school:manage` (defecto H1)

> **Estado (2026-11-22):** implementada en [`SDD-2026-018`](../../09-control-versiones-sdd/MODULOS/squad_1_core/SDD-2026-018/SPEC.md), verificada con el simulador QA; falta la verificación con sesión real (F6).

- **Archivos:** `SchoolConfigPanel.tsx`, `GradingScalesPanel.tsx`.
- **Tareas:**
  1. Reemplazar `'config:manage'` por `'school:manage'` (mismo permiso que exige `school.routes.ts` para escribir).
  2. Revisar en el mismo panel si alguna acción es solo SUPERADMIN en el backend (p. ej. `PATCH /school/sites/:id`) y ocultarla para el resto.
- **Verificación:** con sesión real DIRECTIVO y COORDINADOR_ACADEMICO los botones de edición quedan habilitados; SECRETARIA (solo `school:read`) los ve deshabilitados; guardar un periodo responde 2xx.
- **Reversión:** `git revert` del commit de la fase.

### F2 — Catálogo de permisos único y tipado (H2, H3)

> **Estado (2026-11-22):** implementada en [`SDD-2026-019`](../../09-control-versiones-sdd/MODULOS/squad_1_core/SDD-2026-019/SPEC.md). El catálogo quedó en `squad_1_core/types/auth.types.ts` (reexportado por `navigation.types.ts`); la matriz simulada de `admin-users.mock.ts` ya es igual al seed. Para F4 queda solo `auth.mock.ts` y la prueba unitaria.

- **Archivos:** `frontend/modules/intranet/types/navigation.types.ts`, `frontend/modules/intranet/mocks/hub.mock.ts`, componentes que llaman `permissions.includes(...)`.
- **Tareas:**
  1. Reescribir `OFFICIAL_CORE_PERMISSIONS` con los **20 códigos reales** del seed: `profile:read-own`, `profile:update-own`, `users:read`, `users:import`, `users:manage`, `users:unmask`, `users:assign-roles`, `roles:read`, `roles:manage`, `school:read`, `school:manage`, `audit:read`, `audit:export`, `guardians:manage`, `notifications:send`, `grades:read`, `grades:edit`, `attendance:read`, `attendance:record`, `reports:read`.
  2. Quitar `| string` de `CorePermissionCode` para que `tsc` rechace códigos inventados.
  3. Agregar un helper `hasPermission(user, code: CorePermissionCode)` en `modules/squads/squad_1_core/` y usarlo en todos los puntos que hoy hacen `user.permissions.includes(…)` (7 en `squad_1_core`).
  4. Mapear en `hub.mock.ts`: `grades:write → grades:edit`, `config:manage`/`school:write → school:manage`; eliminar `students:manage`, `enrollment:*` y `documents:issue` (esos módulos se protegen por rol).
  5. (Opcional) Publicar el enum en `packages/contracts` para compartirlo con el backend.
- **Verificación:** `npm run build` falla si queda un código inexistente; grep de los 7 códigos = 0 resultados fuera de `docs/`.

### F3 — Decisión: rol activo o unión de roles (H4)

Decisión del líder del proyecto antes de F5. Opciones:

| Opción | Qué implica | Pros | Contras |
|:--|:--|:--|:--|
| **A. Rol activo en el servidor** | El frontend envía el rol activo (claim en el JWT al cambiar de perfil o cabecera `X-Active-Role` validada contra los roles del usuario); `requireRoles` y los permisos se evalúan solo sobre ese rol. | Cumple RF-04 al pie de la letra; la auditoría registra con qué perfil se actuó. | Cambia el middleware y los tokens; requiere pruebas en los 5 squads. |
| **B. Unión de roles (estado actual)** | Se documenta que el rol activo es solo una vista de la interfaz. | Sin cambios de código. | Un perfil puede invocar el API de otro perfil del mismo usuario. |

**Recomendación:** A con claim en el JWT (el refresh ya reemite tokens), registrar la decisión como ADR en `D - Base 1 - 01092026/Fase 2/Arquitectura/ADR/`.

### F5 — Enforcement en backend (H4, H5)

- **Depende de** la opción elegida en F3.
- **Tareas:**
  1. Si A: `rbac.middleware.ts` evalúa `req.user.activeRole`; `auth.service.ts` incluye el rol activo en el token y un endpoint `POST /auth/active-role` lo cambia (auditado).
  2. Revisar cada `GET` de `academics`, `analytics`, `attendance`, `curriculum`, `documents` y `grades` que devuelva datos personales y añadir `requireRoles`/`requirePermission` o filtrado por propietario (ESTUDIANTE/APODERADO ven solo lo propio), contrastando con los `allowedRoles` del menú.
  3. Pruebas en `backend/tests/` para un caso permitido y uno denegado por router.
- **Verificación:** `npm run build` y pruebas del backend; los 6 checks de CI de `dev` en verde.

### F4 — Mocks del modo simulación QA alineados (H3)

- **Archivos:** `squad_1_core/mocks/auth.mock.ts`, `admin-users.mock.ts`.
- **Tareas:** que cada rol simulado reciba exactamente los permisos del seed `rol_permisos_core` (SUPERADMIN: los 20). Así el simulador QA reproduce lo que verá una sesión real.
- **Verificación:** prueba unitaria simple que compare los permisos de cada rol mock con una tabla derivada del seed.

### F6 — Verificación E2E con sesión real (H6)

- **Preparación:** PostgreSQL + Redis (`docker-compose.yml` o servicios locales), migraciones aplicadas, usuarios de prueba por rol desde los scripts de seed del proyecto; agregar `http://localhost:3002` (u origen del dev) a la lista CORS de desarrollo, o fijar el frontend en 3000.
- **Checklist por rol** (los 12 de `rol_usuario_enum`):
  1. El sidebar muestra solo lo permitido; ninguna sección vacía.
  2. Cada ítem visible carga sin 403 del API.
  3. Una URL no permitida escrita a mano muestra el 403 del shell.
  4. F5 conserva el grupo abierto, la ruta resaltada y el ancho (cookie `sidebar_collapsed`).
  5. Móvil 390 px: el drawer se cierra al navegar.
- **Registro:** resultados observados en el `TESTING.md` del expediente de la fase.

### F7 — Breadcrumb derivado de la configuración (H7)

- **Tareas:** reemplazar `resolveBreadcrumbTitle` por una búsqueda en `INTRANET_SIDEBAR_SECTIONS` (sección + etiqueta de la hoja activa, con `findActiveHref`); conservar los casos especiales (Ficha 360°).
- **Verificación:** recorrer las 40 rutas y comprobar que el breadcrumb coincide con el ítem resaltado.

---

## 3. Riesgos transversales

| Riesgo | Mitigación |
|:--|:--|
| F2/F5 rompen pantallas de otros squads que dependen de códigos antiguos | Hacer F2 en un solo PR con grep previo; `tsc` sin `\| string` lo detecta en build |
| F5 bloquea a usuarios multirrol en producción | Activarlo tras F6 y con nota en el CHANGELOG; mantener el selector de perfil RF-04 visible |
| Datos personales expuestos por `GET` abiertos (Ley 29733) | Priorizar en F5 los endpoints con DNI, notas o asistencia individual |

## 4. Criterio de cierre

- 0 códigos de permiso inexistentes en `frontend/` (grep y `tsc`).
- Edición de Año escolar y Escalas operativa con sesión real para DIRECTIVO y COORDINADOR_ACADEMICO.
- Decisión F3 registrada en un ADR e implementada.
- Checklist F6 completo para los 12 roles, registrado en `SDD_VERSIONES`.
