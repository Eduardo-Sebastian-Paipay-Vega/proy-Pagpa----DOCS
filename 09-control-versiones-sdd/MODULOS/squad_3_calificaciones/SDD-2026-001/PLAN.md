# Plan Técnico de Implementación — `SDD-2026-001`

## 1. Estrategia Técnica (Cómo se realizará)

- **Feature-First:** todo el código del squad en `frontend/modules/squads/squad_3_calificaciones/` (`types/`, `utils/`, `mocks/`, `services/`, `state/`, `hooks/`, `components/`); primitivas compartidas en `frontend/components/ui/` (ubicación transversal permitida por `AGENTS.md` §3).
- **shadcn/ui** escrito como código fuente (estilo *new-york*, Tailwind v3) sobre `@radix-ui/*`; `components.json` registra los alias para futuras adiciones con la CLI.
- **Tokens:** variables HSL semánticas en `globals.css` derivadas de la paleta institucional; `tailwind.config.ts` las expone (`primary`, `secondary`, `muted`, `destructive`, `gold`, `border`, `input`, `ring`, …). No se modifica `borderRadius` para no alterar 21 usos existentes.
- **Adaptador dual:** `CalificacionesDataSource` con `createApiDataSource(request)` (usa `useCoreSession().request`, ADR-005) y `getMockDataSource()` (memoria). Selección vía store `useSyncExternalStore` persistido en `sessionStorage`; forzado a API fuera de desarrollo.
- **Rendimiento 60 FPS:** filas y celdas `memo`; actualizaciones funcionales por fila; navegación por `data-s3-cell`.
- **Persistencia:** cola por celda → debounce 400 ms → `PATCH /grades/batch { celdas }` con `versionLock` (bloqueo optimista); conflictos visibles por celda; reencolado ante error de red.

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `SessionProvider` (Squad 1), rutas `/academics/sections`, `/academics/enrollments` (Squad 2, para `documento_ultimos4`), `/school/years/:id/periods` y `/school/periods/:id/close` (Squad 1), `/guardians/students` (Squad 1).
- **Impacta a:** hub de intranet (visibilidad del módulo por rol), utilidades Tailwind semánticas nuevas (p. ej. `bg-primary` ahora resuelve a borgoña en `squad_1_core/CoreModuleView.tsx:446`, antes sin color generado).

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Colisión de tokens Tailwind con clases existentes | Media / Media | Búsqueda previa de usos; sin override de `borderRadius`; `accent.*` conserva sus claves |
| Funcionalidades sin endpoint (RF-40, RF-43) confundidas con persistencia real | Media / Alta | Avisos explícitos en UI y en este expediente |
| Simulación en producción | Baja / Alta | `IS_QA_ENABLED = NODE_ENV === 'development'`; store y simulador forzados a API |
| Desbordamiento móvil por `<main>` flex con `margin-inline:auto` | Alta / Media | Ancho explícito del shell + `contain: inline-size`; verificado con Playwright |

## 4. Plan de Pruebas Previsto

- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`
- `cd frontend && npx tsc --noEmit && npm run lint && npm run build`
- Pruebas de aserción del motor puro (`cneb-scale.ts`, `excel-template.ts`, mocks) compiladas con `tsc --strict` a un directorio temporal.
- Inspección Playwright con `next dev` en modo Simulación (escritorio 1440 px y móvil 390 px).

## 5. Estrategia de Reversión en Git (Obligatoria)

- **Commit base antes del cambio:** `b28e9b5`
- **Reversión no destructiva:** `git revert <commit_SDD-2026-001>`; restauración selectiva: `git restore --source b28e9b5 -- frontend/modules/squads/squad_3_calificaciones frontend/app/globals.css frontend/tailwind.config.ts`.
- Sin migraciones SQL. Prohibido `git reset --hard` / `push --force`.
