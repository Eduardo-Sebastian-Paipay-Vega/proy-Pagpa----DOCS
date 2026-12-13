# Especificación del Cambio — `SDD-2026-018`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-018` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`) |
| **Módulo real** | `squad_1_core` (`frontend/modules/squads/squad_1_core/components/`) |
| **Squad / Responsable** | Squad 1 / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | `RF-07`, `RF-10`, `RF-11`, `RF-12`, `RF-13`, `RF-14` (configuración institucional y escalas CNEB) |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-22` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |
| **Origen** | Fase F1 de [`docs/planeación/plan-implementacion-rbac-sidebar.md`](../../../../07-ui-ux-y-portal/planeacion-pantallas-y-sidebar/plan-implementacion-rbac-sidebar.md) (hallazgo H1) |

## 2. Problema o Necesidad

`SchoolConfigPanel.tsx` y `GradingScalesPanel.tsx` habilitaban la edición solo si el usuario tenía `config:manage`, un código que no existe en `permisos_core` (migración `20261023190000_s1_rbac_y_cola.sql`). Con una sesión real nadie podía editar Año escolar, sedes, secciones, días no lectivos, membrete ni escalas CNEB, ni siquiera SUPERADMIN. El backend (`backend/src/routes/school.routes.ts`) exige `school:manage` para toda escritura y, además, un rol concreto por ruta.

## 3. Objetivo y Alcance

- **Objetivo:** que los controles de edición aparezcan exactamente cuando el backend aceptará la operación.
- **Dentro del alcance:**
  - Reemplazar `config:manage` por `school:manage`.
  - Replicar por acción el `requireRoles` de cada ruta de escritura (unión de roles del usuario, igual que el middleware actual).
  - Corregir los dos `requiredPermissions` del menú en `hub.mock.ts` que usaban `config:manage`.
  - Dar `school:read`/`school:manage` a los usuarios simulados QA de SUPERADMIN, DIRECTIVO y COORDINADOR_ACADEMICO, como en el seed.
- **Fuera del alcance:** catálogo tipado de permisos (F2), resto de mocks (F4), decisión rol activo vs. unión (F3) y cambios de backend (F5).

## 4. Matriz acción → requisito (espejo del backend)

| Acción en la interfaz | Ruta | Roles exigidos (además de `school:manage`) |
|---|---|---|
| Guardar membrete institucional | `PATCH /school/institution` | SUPERADMIN, DIRECTIVO |
| Registrar sede / activar o desactivar sede | `POST /school/sites`, `PATCH /school/sites/:id` | SUPERADMIN |
| Aperturar o activar año lectivo | `POST /school/years`, `POST /school/years/:id/activate` | SUPERADMIN, DIRECTIVO |
| Añadir o cerrar bimestre/trimestre | `POST /school/years/:id/periods`, `POST /school/periods/:id/close` | SUPERADMIN, DIRECTIVO, COORDINADOR_ACADEMICO |
| Declarar día no lectivo | `POST /school/years/:id/non-school-days` | SUPERADMIN, DIRECTIVO |
| Habilitar sección y aforo | `POST /school/years/:id/sections` | SUPERADMIN, DIRECTIVO, COORDINADOR_ACADEMICO, SECRETARIA |
| Guardar escala en borrador | `POST /school/years/:id/scales` | SUPERADMIN, DIRECTIVO, COORDINADOR_ACADEMICO |
| Aprobar escala | `POST /school/scales/:id/approve` | SUPERADMIN, DIRECTIVO |

SECRETARIA no recibe `school:manage` en el seed, así que en la práctica no ve el formulario de secciones; se mantiene en la lista para reflejar la ruta tal como está.

## 5. Criterios de aceptación

1. `grep config:manage` en `frontend/modules` y `frontend/app` = 0.
2. COORDINADOR_ACADEMICO ve «Añadir bimestre», «Cerrar periodo», «Habilitar nueva sección» y «Guardar propuesta en borrador»; no ve «Aperturar año», «Registrar sede», «Declarar día no lectivo», «Guardar parámetros» ni «Aprobar».
3. `npm run lint` sin errores y `npm run build` correcto en `frontend/`.
