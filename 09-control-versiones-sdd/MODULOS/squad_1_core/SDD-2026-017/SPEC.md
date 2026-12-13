# Especificación del Cambio — `SDD-2026-017`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-017` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`) |
| **Módulo real** | `squad_1_core` (`frontend/modules/intranet/`) |
| **Squad / Responsable** | Squad 1 / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | `RF-04` (perfil activo y RBAC), `RF-02` (sesión), `RF-76` (avisos) |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-22` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

## 2. Problema o Necesidad

El sidebar de la intranet agrupaba 40 ítems por Squad (estructura del equipo, no de la tarea), con etiquetas técnicas largas (`Padrón y Matrícula (P24)`), badges decorativos de módulo (`M1–M3, M12`), páginas resumen mezcladas con sus hijas y sin modo colapsado ni atajo de teclado. La auditoría previa está en `docs/planeación/plan.md` §X.

## 3. Objetivo y Alcance

- **Objetivo:** reorganizar la navegación lateral por función (máx. 2 niveles, 3–7 ítems por sección, etiquetas ≤ 22 caracteres) sin cambiar quién puede ver qué.
- **Dentro del alcance:**
  - Configuración declarativa `sidebar.config.ts` que referencia por `navId` los ítems existentes de `hub.mock.ts` (misma fuente de `href` y `allowedRoles`).
  - Filtrado recursivo: padre oculto si no tiene hijos visibles; sección oculta si queda vacía.
  - Desktop ≥ 768 px: 260 px expandido / 68 px colapsado (tooltip y flyout lateral), `Ctrl/Cmd + B`, cookie `sidebar_collapsed` leída en el layout para evitar el salto de ancho.
  - Móvil < 768 px: `Sheet` que se cierra al elegir una ruta.
  - Accesibilidad: `aria-current`, `aria-expanded`/`aria-controls`, `aria-label` en modo colapsado, barra activa de 3 px además del color, `prefers-reduced-motion`.
- **Fuera del alcance:**
  - Cambiar `allowedRoles` o el `requireRoles` del backend.
  - Corregir los códigos de permiso del frontend que no existen en `permisos_core` (registrado como pendiente en `plan.md` §X.4).

## 4. Archivos Reales Afectados

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend | `frontend/modules/intranet/config/sidebar.config.ts` | Nuevo |
| Frontend | `frontend/modules/intranet/config/sidebar.constants.ts` | Nuevo |
| Frontend | `frontend/modules/intranet/components/IntranetSidebar.tsx` | Nuevo |
| Frontend | `frontend/modules/intranet/components/IntranetShell.tsx` | Modificado (usa el nuevo sidebar, estado colapsado, atajo, breakpoint `md`) |
| Frontend | `frontend/app/(intranet)/layout.tsx` | Modificado (lee la cookie y pasa el estado inicial) |
| Docs | `docs/planeación/plan.md` | Sección X añadida |
| Config | `toolkit.config.json` | Regenerado por `/iniciar-toolkit` |

## 5. Criterios de Aceptación

1. Cualquier módulo operativo se alcanza en ≤ 2 clics.
2. Al cargar una ruta interna se abre el grupo que la contiene y la hoja tiene `aria-current="page"`.
3. Colapsado a 68 px, los submódulos siguen accesibles por flyout.
4. Con un rol restringido desaparecen ítems y secciones vacías; ningún rol pierde acceso que tenía antes.
5. En móvil, elegir una ruta cierra el drawer.
