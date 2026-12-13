# Pruebas — `SDD-2026-032` (fases 1–3)

Resultados observados el 2026-11-23 en la rama `sebas`, sin commit.

| Prueba | Comando / acción | Resultado |
|---|---|---|
| Contrato | `npm run lint`, `generate`, `check:inventory`, `check:generated` en `packages/contracts` | Válido (112 avisos previos); 49 paths y 61 operaciones; tipos reproducibles |
| Backend | `npm test` (incluye `build`) | 17/17 |
| Tipos frontend | `npx tsc --noEmit -p .` | Sin errores |
| Lint frontend | `npm run lint` | 0 errores, 1 aviso previo (`app/layout.tsx`, fuentes) |
| Build frontend | `npm run build` | Compilado; 72 páginas. El primer intento falló con `Invariant: no direct app page entry found for /_not-found` por la caché `.next` del servidor de desarrollo; tras borrar `.next` compiló |
| Auditor PrimeReact | `audit_primereact.py frontend` | 0 errores, 0 avisos |
| Opacidad de tokens | CSS compilado | `bg-card/95` genera `hsl(var(--card)/.95)` |
| Navegador | `localhost:3002` con `NEXT_PUBLIC_DARK_MODE=1` y `sge-tema=dark` | `/login`: `<html class="… dark">`, `color-scheme: dark`, fondo `rgb(20,16,17)`. `/`: clase `light`, fondo `rgb(255,252,248)` con la preferencia en `dark` |
| Migración en Supabase | `apply_migration` + registro en `pgmigrations` en la misma transacción | Aplicada; RLS activa y forzada; política `p_preferencias_usuario_propias`; `sms_app` con SELECT/INSERT/UPDATE; sin permisos para `anon` ni `authenticated`; 0 filas |
| RLS con el rol del backend (`sms_runtime`), en `ROLLBACK` | Script local con las cuentas de prueba | Guardar `OSCURO` y luego `SISTEMA` en la propia fila: OK; la consulta de `GET /me` devuelve `SISTEMA`; otro usuario ve 0 filas y obtiene `CLARO`; escribir la fila ajena: bloqueado (`42501`); 0 filas tras el `ROLLBACK` |
| Sin parpadeo | HTML del servidor | El script de next-themes recibe `forcedTheme="light"` en `/kiosco` y `/verificar`, y `null` en `/login` |

## No verificado

- El endpoint `PATCH /users/me/preferences` no se llamó por HTTP con una sesión real; la consulta y la RLS se probaron directamente con el rol del backend.
- No se recorrió la intranet con sesión iniciada: el botón, el menú de tema, el cambio de cuenta y el cambio de dispositivo están sin probar en el navegador.
- Contraste WCAG medido solo en el cálculo de la paleta, no con herramienta sobre las pantallas.
- Las pantallas de los squads (fase 4) siguen con colores fijos y se ven mezcladas en oscuro; por eso la bandera queda apagada.

# Pruebas — fase 4 (migración de colores)

Resultados observados el 2026-11-23 en la rama `sebas`, sin commit. Frontend en `localhost:3000` con `NEXT_PUBLIC_DARK_MODE=1`, backend en `localhost:3001` contra Supabase, sesión de superadministrador (y antes de alumno), tema oscuro, ventana de 1280×800.

| Prueba | Resultado |
|---|---|
| `npx tsc --noEmit` | Sin errores |
| `npm run lint` | 0 errores, 1 aviso previo (`app/layout.tsx`, fuentes) |
| `audit_primereact.py frontend` | 0 errores, 0 avisos |
| Contraste WCAG AA en oscuro (script en el navegador: texto visible contra su fondo efectivo, 4.5:1 normal y 3:1 grande; omite fondos con degradado) | Las 43 rutas de la intranet, más `/login`, terminan con 0 fallos. Fallos encontrados y corregidos durante la revisión: títulos de `Card` y `Dialog` (`text-brand-dark`, 1:1), cabeceras de tabla (fondo marfil fijo, 2,56:1), chip "B" de escalas CNEB (3,19:1, también en claro) y celdas rojas del mapa de calor (4,16:1) |
| Pantallas de estado | El título del 403 dentro de la intranet se lee en oscuro (corrección de `SystemStateLayout`) |

## No verificado (fase 4)

- `npm run build` no se ejecutó tras la fase 4 (el servidor de desarrollo estaba en uso).
- La revisión cubrió el estado inicial de cada pantalla; diálogos, menús y toasts abiertos solo se vieron de forma puntual.
- Ancho móvil y el tema claro después de la migración no se recorrieron ruta por ruta.
- El cambio de cuenta y de dispositivo (T5.2) no se probó.

## Activación por defecto (T4.7)

| Prueba | Resultado |
|---|---|
| `npx tsc --noEmit`, `eslint modules/shared/theme` | Sin errores |
| Navegador sin sesión | `/login` sigue el tema del dispositivo (`sge-tema=light` tras cerrar sesión); `/` (portal) en claro |
| No verificado | El arranque sin ninguna variable `NEXT_PUBLIC_DARK_MODE` (el `.env.local` local la sigue definiendo en `1`); el botón con sesión tras este cambio |
