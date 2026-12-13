# Tareas — `SDD-2026-032`

Estado: fases 1–3 en commit d4a44b5e; fase 4 en commits dec13400 y 81fa412f (contraste 0 fallos en 43 rutas); migración aplicada en Supabase (2026-11-23); T4.7 hecho; fase 5 parcialmente pendiente.

## Fase 1 — BD y backend

- [x] T1.1 (aplicada en Supabase el 2026-11-23, con confirmación) Migración `20261123000100_s1_preferencias_usuario.sql`: enum, tabla, FK compuesta, trigger `updated_at`, RLS por tenant y usuario, sin acceso `anon` (requiere confirmación antes de aplicarla en Supabase).
- [x] T1.2 `PATCH /api/v1/users/me/preferences` con validación zod y upsert dentro de `withTenant`.
- [x] T1.3 `GET /api/v1/users/me` devuelve `preferencias.tema` (`CLARO` si no hay fila).
- [ ] T1.4 (Opcional, no hecho) `preferencias.tema` en la respuesta de `POST /auth/login` y `GET /auth/me`.
- [x] T1.5 OpenAPI `paths/users.yaml`, `operation-inventory.json` y regeneración de tipos de `school-contracts`.
- [x] T1.6 Pruebas: validación y 401 (unitarias); persistencia, aislamiento y valor por defecto con el rol del backend en `ROLLBACK` (ver `TESTING.md`).

## Fase 2 — Infraestructura de tema

- [x] T2.1 `darkMode: 'class'` en `tailwind.config.ts`.
- [x] T2.2 `modules/shared/theme/{ThemeRoot.tsx,theme.constants.ts}` y `modules/intranet/theme/useUserTheme.tsx`.
- [x] T2.3 `app/layout.tsx`: `ThemeRoot`, `suppressHydrationWarning` y `body` con tokens; el fondo marfil del landing pasa a `(landing)/layout.tsx`.
- [x] T2.4 (vía `UserThemeProvider`, sin tocar `SessionProvider`): aplicar el tema del servidor al resolver la sesión y volver a claro al cerrarla.
- [x] T2.5 `globals.css`: bloque `.dark` y tokens institucionales (`brand-wine`, `brand-gold`, `surface-ivory`, `line-soft`) registrados en Tailwind.

## Fase 3 — Botón y shell

- [x] T3.1 `intranet/components/ThemeToggle.tsx` (sol/luna, `aria-label`, `aria-pressed`, marcador hasta montar).
- [x] T3.2 Montar el botón en la cabecera de `IntranetShell.tsx` y el submenú "Tema" en el menú de perfil.
- [x] T3.3 Migrar a tokens el shell, el sidebar, la cabecera móvil y el diálogo de inactividad.
- [x] T3.4 Revisar los colores fijos de `components/ui/*`.

## Fase 4 — Migración por squad (un commit por squad, previa autorización)

- [x] T4.1 (aplicado y revisado con sesión; contraste 0 fallos) Squad 1 (login, autoservicio, administración).
- [x] T4.2 (aplicado y revisado con sesión; contraste 0 fallos) Squad 2 (matrícula, aula, jornada; el kiosco queda en claro).
- [x] T4.3 (aplicado y revisado con sesión; contraste 0 fallos) Squad 5 (secretaría, mesa de partes, emisión).
- [x] T4.4 (aplicado y revisado con sesión; contraste 0 fallos) Squad 3 (planilla Modo Excel: celda activa, error y guardado).
- [x] T4.5 (aplicado y revisado con sesión; contraste 0 fallos) Squad 4 (mapas de calor, radar 360° y paletas de gráficos según el tema).
- [x] T4.6 (aplicado y revisado con sesión; contraste 0 fallos) `modules/shared` (revisión; `(system)` queda forzado en claro).
- [x] T4.7 (2026-11-23) `DARK_MODE_ENABLED` activo por defecto; `NEXT_PUBLIC_DARK_MODE=0` queda como interruptor de emergencia.

## Fase 5 — Verificación y registro

- [ ] T5.1 `lint`, `build` y `tsc` del frontend; `build` y `test` del backend; auditor PrimeReact.
- [ ] T5.2 Navegador: alternar, recargar sin parpadeo, cambiar de cuenta y cambiar de dispositivo.
- [x] T5.3 (parcial: 43 rutas en escritorio; portales solo de forma puntual) Contraste WCAG 2.2 AA en oscuro, portales incluidos.
- [ ] T5.4 Exclusiones: landing, `/verificar`, kiosco y PDF siguen en claro.
- [ ] T5.5 `TESTING.md` (solo resultados observados) e `IMPLEMENTACION.md`.
- [ ] T5.6 `CHANGELOG.md`, `TRAZABILIDAD.md`, `VERSIONES.md` y el README de `squad_1_core`.
