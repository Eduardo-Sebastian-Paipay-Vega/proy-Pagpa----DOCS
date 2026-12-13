# Implementación — `SDD-2026-032` (fases 1–3)

Rama `sebas`, base `3a9b3ebe`, sin commit. La fase 4 (migración de colores por squad) queda pendiente.

## Archivos nuevos

- `database/migrations/20261123000100_s1_preferencias_usuario.sql`: enum `tema_interfaz_enum`, tabla `preferencias_usuario` (PK y FK compuestas por institución, trigger `updated_at`, RLS `FORCE` limitada al propio usuario, sin acceso `anon`/`authenticated`).
- `frontend/modules/shared/theme/theme.constants.ts`: tipos, clave `sge-tema`, rutas que siguen la preferencia y la bandera `DARK_MODE_ENABLED` (`NEXT_PUBLIC_DARK_MODE=1`).
- `frontend/modules/shared/theme/ThemeRoot.tsx`: proveedor next-themes en `<html>`, con claro forzado fuera de la intranet y mientras la bandera esté apagada.
- `frontend/modules/intranet/theme/useUserTheme.tsx`: `UserThemeProvider` y `useUserTheme` (aplica `GET /users/me`, guarda con `PATCH /users/me/preferences`, vuelve a claro al cerrar sesión).
- `frontend/modules/intranet/components/ThemeToggle.tsx`: botón sol/luna de la cabecera.
- `frontend/modules/intranet/components/ThemeMenuItems.tsx`: opciones Claro / Oscuro / Según el sistema en el menú de perfil.

## Archivos modificados

- `backend/src/routes/users.routes.ts`: `GET /me` devuelve `preferencias.tema` (`CLARO` sin fila); nuevo `PATCH /me/preferences` con `preferencesInput` (zod estricto) y upsert dentro de `withTenant`.
- `backend/tests/squads-endpoints.test.cjs`: prueba de validación y 401.
- `packages/contracts/openapi/{openapi.yaml,operation-inventory.json,paths/users.yaml,components/schemas.yaml,components/responses.yaml}` y `src/generated.d.ts`: operación `updateOwnPreferences`, esquemas `TemaInterfaz`, `PreferenciasUsuario` y `OwnPreferencesSuccess`; `OwnProfileSuccess` incluye `preferencias`.
- `frontend/tailwind.config.ts`: `darkMode: 'class'` y tokens `line-soft`, `wine-deep`, `ink`, `success`.
- `frontend/app/globals.css`: tokens nuevos en claro (mismo valor que los hex reemplazados) y bloque `html.dark` con los tokens shadcn/ui, los institucionales y la escala `gray-*` invertida.
- `frontend/app/layout.tsx`: `ThemeRoot`, `suppressHydrationWarning` y `dark:bg-background` en `<body>`.
- `frontend/app/(intranet)/layout.tsx`: `UserThemeProvider` dentro de `SessionProvider`.
- `frontend/modules/intranet/components/IntranetShell.tsx` e `IntranetHubView.tsx`: colores fijos pasados a tokens (128 reemplazos), botón y menú de tema. Se conservan literales el sidebar y el banner borgoña del hub, que son oscuros en ambos temas.
- `frontend/components/ui/{alert,avatar,badge,checkbox,dropdown-menu,form,radio-group,sheet}.tsx`: tokens y variantes `dark:` para los tonos sin token. `sheet` usa `bg-brand` para conservar el borgoña.

## Decisiones

- **Bandera de activación:** con `DARK_MODE_ENABLED` apagado (valor por defecto) la aplicación queda forzada en claro aunque la cuenta tenga `OSCURO`, porque las pantallas de los squads aún usan colores fijos (fase 4).
- **`(system)` forzado en claro**, igual que el landing y el kiosco.
- **T1.4 no se hizo:** la sesión (`/auth/login`, `/auth/me`) no incluye el tema; se lee de `GET /users/me` al resolver la sesión.
- **`body`:** se conserva `bg-[#FFFCF8]` en claro y se añade `dark:bg-background`, en lugar de cambiar el fondo del landing.
- **Orden de despliegue:** la migración debe aplicarse antes del backend; sin la tabla, `GET /users/me` falla con 500. En Supabase se aplicó el 2026-11-23 y quedó registrada en `pgmigrations`.

## Fase 4 — Migración de colores (en curso, sin commit)

- **Alcance:** 47 archivos de `modules/squads/**` (squads 1–5), `modules/shared/system-states/components/*` y las páginas sin sesión de `app/(intranet)`. Quedan fuera, a propósito, el kiosco (`KioscoPorteriaView`), las vistas públicas `PublicMesaPartesView` y `PublicQrVerifierView`, el landing, `(system)` y `global-error.tsx`.
- **Método:** script de apoyo fuera del repositorio con reglas por tipo de utilidad.
  - **Hex frecuentes a tokens:** `primary`, `secondary`, `line-warm`, `line-soft`, `border`, `muted-foreground`, `ink-soft`, `ink-muted`, `ink`, `foreground`, `wine-deep`, `gold`, `teal-deep`, `destructive`, `success` y `gray-*`.
  - **Hex poco usados:** conservan su valor en claro y reciben una variante `dark:`.
  - **Paleta Tailwind:** `bg-white` pasa a `bg-card`; `slate-*` pasa a `gray-*` (variables invertidas en oscuro); `red`, `emerald`, `amber`, `sky` y familias similares reciben variante `dark:`.
  - **Degradados:** `from`, `via` y `to` no se tocan.
  - **Botones primarios sólidos:** `text-white` pasa a `text-primary-foreground`.
- **Tokens nuevos:** `line-warm` (#E7D8C9), `ink-soft` (#5F4B4D), `ink-muted` (#7A686A) y `teal-deep` (#0E5E4F), con variante oscura en `globals.css`.
- **Excepciones manuales:**
  - Los contenedores de los QR (carné, emisión y sello) quedan en blanco literal (`bg-[#FFFFFF]`) para que se puedan escanear.
  - El canvas del carné imprimible conserva sus colores.
  - Los fondos sólidos oscuros (`#241719`, `#0E5E4F`, `#1F6B3A`) mantienen su texto claro.
- **Pantallas de estado:** el título de `SystemStateLayout` (403/404/500 dentro de la intranet) usaba `#241719` fijo y era ilegible en oscuro; ahora usa `text-ink`. `system-states.css` recibe variantes oscuras para el skeleton y la barra indeterminada.
- **Correcciones tras la revisión con sesión (2026-11-23):**
  - `components/ui/card.tsx` y `dialog.tsx`: títulos de `text-brand-dark` a `text-wine-deep`.
  - `components/ui/table.tsx`: cabecera y hover de fila de `bg-accent-ivory` (fijo) a `bg-secondary` (mismo color en claro).
  - `GradingScalesPanel.tsx`: chip CNEB "B" de `amber-600` a `amber-700`, que también corrige el contraste en claro.
  - `MapasCalorPanel.tsx` y `analitica.utils.ts`: texto rojo de las celdas bajas con variante `dark:text-[#F19AA6]`.
- **Hallazgo relacionado:** la revisión destapó la revocación de sesión al recargar, registrada y corregida aparte como `SDD-2026-034`.
- **Activación (T4.7, 2026-11-23):** `DARK_MODE_ENABLED` pasa de `NEXT_PUBLIC_DARK_MODE === '1'` a `!== '0'`. El botón de tema queda visible para todos sin configurar nada; con `NEXT_PUBLIC_DARK_MODE=0` vuelve a ocultarse y la aplicación queda forzada en claro.
