# Implementación — `SDD-2026-018`

## Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/modules/squads/squad_1_core/components/SchoolConfigPanel.tsx` | `canManageConfig` (`config:manage`) reemplazado por 6 flags por acción basados en `school:manage` + roles de la ruta |
| `frontend/modules/squads/squad_1_core/components/GradingScalesPanel.tsx` | `canManageScales` reemplazado por `canCreateScales` y `canApproveScales` |
| `frontend/modules/intranet/mocks/hub.mock.ts` | `requiredPermissions` de Año escolar y Escalas: `config:manage` → `school:manage` |
| `frontend/modules/squads/squad_1_core/mocks/auth.mock.ts` | `school:read` y `school:manage` en los usuarios QA de SUPERADMIN, DIRECTIVO y COORDINADOR_ACADEMICO |

## Decisiones

- Se replica la **unión de roles** (`user.roles.some`) porque es lo que evalúa hoy `requireRoles`; la decisión de usar el rol activo queda en F3.
- Sin usuario de sesión (`!user`) los paneles siguen editables, como antes, para el modo embebido o de demostración.

## Referencias Git

Base `3436f8f1` (`sebas`).
