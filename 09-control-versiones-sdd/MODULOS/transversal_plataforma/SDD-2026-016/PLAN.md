# Plan — `SDD-2026-016`

## Dependencias
- `school-contracts` (tipos del sobre de error), `components/ui/{button,badge}` (shadcn/ui) y `lucide-react`.
- Skill `motion-design-engineer`: `mdes-base.css` copiado a `modules/shared/system-states/motion/` y tokens `--motion-*` mapeados a la paleta de `globals.css`.

## Decisiones
1. **Bus de eventos sobre `window`** (`sms:system:*`): el cliente HTTP no depende de React ni del router; `SystemStatesRoot` (layout raíz) reacciona.
2. **`ApiError extends Error`**: el código existente que solo lee `error.message` no cambia.
3. **Las sesiones simuladas (QA) no se expulsan** al recibir 401: sus tokens `mock-jwt-*` no son válidos en la API real.
4. **`request` mantiene su identidad** entre navegaciones (la ruta va en un `useRef`) para no relanzar efectos que dependen de él.
5. **403 de ruta** con el ítem de navegación más específico; las rutas sin ítem (p. ej. Ficha 360°) no se bloquean en el cliente.
6. **Kiosco exento** del banner offline (tiene su propia cola IndexedDB) y de la redirección 503.

## Riesgos
- Un ítem de menú con `allowedRoles` incompleto mostraría 403 a un rol que el backend sí admite: se corrige `hub.mock.ts`, no el guard.
- Un 503 de cualquier endpoint (no solo mantenimiento) lleva a `/mantenimiento`; hoy el backend solo responde 503 en `/health` degradado.

## Pruebas previstas
`npm run lint`, `npx tsc --noEmit`, `next build` en copia aislada, backend `npm run build`, auditor PrimeReact, `validate-config.mjs`, `audit-motion.mjs` y recorrido en navegador (galería, eventos, rutas, login con `returnUrl`, 403 de ruta, móvil 375 px).

## Reversión
```
git restore --source d3bf75dc -- backend/src/app.ts backend/src/core/http/errors.ts frontend/app/layout.tsx frontend/next.config.mjs frontend/modules/shared/api/ frontend/modules/squads/squad_1_core/SessionProvider.tsx frontend/modules/squads/squad_1_core/components/LoginView.tsx frontend/modules/squads/squad_1_core/components/NotificationsCenterPanel.tsx frontend/modules/intranet/components/IntranetShell.tsx
```
Y borrar `frontend/modules/shared/system-states/`, `frontend/app/(system)/`, `frontend/app/{not-found,error,global-error}.tsx` y `frontend/app/(intranet)/intranet/{loading,error,not-found}.tsx`.
