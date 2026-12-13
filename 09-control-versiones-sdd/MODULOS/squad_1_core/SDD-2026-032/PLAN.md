# Plan de Implementación — `SDD-2026-032` (Modo oscuro con preferencia personal)

## 1. Arquitectura de la solución

```text
[Botón sol/luna]──setTheme()──►[next-themes: clase .dark en <html> + localStorage 'sge-tema']
        │                                   ▲
        └─PATCH /users/me/preferences──►[backend]──►[preferencias_usuario (RLS tenant)]
                                            │
[SessionProvider] ◄── GET /users/me (preferencias.tema) ── aplica setTheme() si difiere
```

- **Fuente de verdad:** la tabla `preferencias_usuario`. `localStorage` solo evita el parpadeo del primer cuadro.
- **Sin parpadeo:** next-themes inyecta un script en línea antes de hidratar y pone `class="dark"` en `<html>`. La clase tiene que ir en `<html>` y no en un contenedor de la intranet, porque los diálogos, menús y toasts de Radix se renderizan en portales dentro de `<body>`.
- **Rutas excluidas:** next-themes 0.4 ignora un `ThemeProvider` anidado. Por eso hay un solo proveedor en `app/layout.tsx`, envuelto en un componente cliente que calcula `forcedTheme="light"` con `usePathname()` para `(landing)`, `kiosco` y `(system)`.

## 2. Fases

### Fase 1 — Base de datos y backend (Squad 1)

1. **Migración `database/migrations/20261123000100_s1_preferencias_usuario.sql`:**
   - `CREATE TYPE tema_interfaz_enum AS ENUM ('CLARO','OSCURO','SISTEMA')`.
   - Tabla `preferencias_usuario` con:
     - `tenant_id`, `usuario_id` (PK compuesta);
     - `tema tema_interfaz_enum NOT NULL DEFAULT 'CLARO'`;
     - `created_at`, `updated_at`, `created_by DEFAULT app_user_id()`;
     - FK `(tenant_id, usuario_id) → usuarios(tenant_id, id) ON DELETE CASCADE`.
   - El patrón es el de `preferencias_notificacion` en `20261023182000_s1_acceso_y_notificaciones.sql`.
   - Trigger `fn_set_updated_at`, `ENABLE ROW LEVEL SECURITY` y política `tenant_id = app_tenant_id() AND usuario_id = app_user_id()`, como en `20261122000300_s1_tenant_rls_tablas_heredadas.sql`.
   - Revocar el acceso a `anon` y `authenticated`, como en `20261122000200`.
2. **Endpoint en `backend/src/routes/users.routes.ts`:**
   - `PATCH /me/preferences` con zod `{ tema: z.enum(['CLARO','OSCURO','SISTEMA']) }`.
   - Ejecuta `INSERT … ON CONFLICT (tenant_id, usuario_id) DO UPDATE` dentro de `withTenant`.
   - Responde `{ tema }`. Errores `400 VALIDATION_FAILED` y `500 PREFERENCES_ERROR`.
3. **`GET /me` (misma ruta):** agregar `LEFT JOIN preferencias_usuario` y devolver `preferencias: { tema }`, con `CLARO` si no hay fila.
4. **Login y `/auth/me`:** incluir `preferencias.tema` en los datos de sesión para aplicar el tema justo después de iniciar sesión, sin esperar a otra petición. Si se prefiere no tocar `AuthService`, basta con el paso 3 y se acepta un cambio de tema a los pocos milisegundos tras el login.
5. **Contrato:** actualizar `packages/contracts/openapi/paths/users.yaml` (esquema `PreferenciasUsuario`), regenerar los tipos de `school-contracts` y actualizar `operation-inventory.json`.
6. **Pruebas backend:**
   - `PATCH` válido y su persistencia;
   - valor inválido → 400;
   - sin token → 401;
   - aislamiento: un usuario no lee ni escribe la fila de otro;
   - `GET /me` devuelve `CLARO` si no hay fila.

### Fase 2 — Infraestructura de tema en el frontend

1. `tailwind.config.ts`: `darkMode: 'class'`.
2. **`frontend/modules/shared/theme/`:**
   - `ThemeRoot.tsx`: componente cliente con el `ThemeProvider` de next-themes, configurado así:
     - `attribute="class"`, `defaultTheme="light"`, `enableSystem`;
     - `storageKey="sge-tema"`, `disableTransitionOnChange`;
     - `forcedTheme` según la ruta (paso 2 de §1).
   - `theme.constants.ts`: mapa `CLARO↔light`, `OSCURO↔dark`, `SISTEMA↔system` y la lista de rutas forzadas.
   - `useUserTheme.ts`: hook que expone `theme`, `toggle()` y `setPreference()`. Hace la llamada optimista a `PATCH /users/me/preferences` y avisa con un toast si falla.
3. **`app/layout.tsx`:**
   - envolver con `ThemeRoot` y añadir `suppressHydrationWarning` en `<html>`;
   - cambiar `bg-[#FFFCF8] text-gray-900` del `<body>` por `bg-background text-foreground`;
   - el landing conserva su fondo marfil con su propia clase en `(landing)/layout.tsx`.
4. **`SessionProvider.tsx` (Squad 1):** al resolver la sesión, `setTheme(mapa[preferencias.tema])` si difiere del tema actual. En `logout()`, `setTheme('light')`.
5. **`globals.css`:**
   - quitar `color-scheme: light` fijo de `:root`;
   - añadir el bloque `.dark { color-scheme: dark; --background…; --primary…; }` con todos los tokens shadcn/ui.
   - **Paleta oscura propuesta:**
     - fondo `#141012`, tarjeta `#1D1719`, borde `#3A2E31`, texto `#F2ECE9`;
     - primario borgoña aclarado `#C4485A`, para superar 4.5:1 sobre el fondo; el `#4F000B` original no alcanza el contraste en oscuro;
     - dorado `#C9A465`;
     - los colores CNEB (AD/A/B/C) se mantienen, verificando su contraste.
   - **Tokens institucionales nuevos** con variante clara y oscura, para reemplazar los hex más repetidos:
     - `--brand-wine` (`#4F000B`) y `--brand-wine-deep` (`#3A0008`);
     - `--brand-gold` (`#AF8846`);
     - `--surface-ivory` (`#FAF7F3`, `#FFFCF8`);
     - `--line-soft` (`#E8D8D4`).
   - Registrarlos en `tailwind.config.ts`, por ejemplo `bg-surface-ivory` o `text-brand-wine`.
   - Si al implementarlo está disponible, usar la skill `design-tokens-source` para generar y auditar estos tokens.

### Fase 3 — Botón y shell de la intranet

1. **Botón en `frontend/modules/intranet/components/ThemeToggle.tsx`:**
   - botón `ghost` de icono (`Sun`/`Moon` de lucide-react);
   - `aria-label` "Activar modo oscuro" / "Activar modo claro" y `aria-pressed`;
   - tooltip y atajo opcional `Ctrl+Shift+L`.
   - Se monta en la cabecera de `IntranetShell.tsx` (línea ≈528), junto al selector de perfil.
   - Para evitar un desajuste de hidratación, muestra un marcador del mismo tamaño hasta montar (`mounted`).
2. **Menú de perfil:** submenú "Tema" con *Claro / Oscuro / Según el sistema* (`DropdownMenuRadioGroup`).
3. **Migrar a tokens el shell, el sidebar, la cabecera móvil y el diálogo de inactividad** (≈160 colores fijos en `modules/intranet`).
4. **Revisar `components/ui/*`** (19 componentes shadcn): ya usan tokens, solo falta corregir colores fijos sueltos (≈36).

### Fase 4 — Migración de colores por squad (lo más costoso)

Reemplazar las clases fijas por tokens semánticos con una tabla de equivalencias:

| Clase actual | Reemplazo |
|---|---|
| `bg-white` | `bg-card` |
| `bg-[#FAF7F3]`, `bg-[#FFFCF8]` | `bg-surface-ivory` |
| `text-gray-900`, `text-[#3A0008]` | `text-foreground` |
| `text-gray-500/600` | `text-muted-foreground` |
| `border-[#E8D8D4]` | `border-border` |
| `bg-[#4F000B]`, `text-[#4F000B]` | `bg-primary`, `text-primary` |
| `[#AF8846]` | `brand-gold` |

- Ampliar la tabla con los demás hex que aparezcan.
- Usar un script de apoyo (`scratchpad`, sin versionar) que liste las ocurrencias por archivo. El reemplazo es manual y se revisa archivo por archivo, porque un `sed` ciego rompería contrastes y estados.

**Orden, de más uso a menos:**

1. Squad 1: login, autoservicio y administración (≈600).
2. Squad 2: matrícula, aula y jornada (≈470), **excepto** `app/kiosco` y sus componentes.
3. Squad 5: secretaría y mesa de partes (≈300).
4. Squad 3: planilla Modo Excel (≈47). Revisar los resaltados de celda activa, error y guardado.
5. Squad 4: analítica (≈25). Los mapas de calor y el radar 360° leen la paleta desde variables CSS. Los colores de serie se toman con `getComputedStyle` o con dos paletas según `resolvedTheme`.
6. `modules/shared` (≈52): pantallas de estado del sistema y animaciones MDES. Las rutas `(system)` siguen forzadas en claro en este cambio.

Cada squad se integra como un commit propio (solo si el líder lo autoriza), para poder revertirlo por separado.

### Fase 5 — Verificación

- **Calidad:**
  - `npm run lint` y `npm run build` en `frontend/` y `backend/`;
  - `npm test` del backend;
  - `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`;
  - `npx tsc --noEmit`.
- **Navegador**, con las cuentas de prueba `alumno`, `apoderado` y `superadmin`:
  - alternar el tema, recargar y comprobar que no parpadea;
  - cerrar sesión y entrar con otra cuenta, comprobando que no hereda el tema;
  - entrar en otra pestaña o navegador y comprobar que se aplica el tema guardado.
- **Contraste:** revisar las pantallas principales de cada squad en oscuro con el inspector y la API de contraste del navegador. Diálogos, menús y toasts incluidos.
- **Exclusiones:** con la preferencia en `OSCURO`, el landing, `/verificar`, el kiosco y un PDF de libreta siguen en claro.
- **Persistencia:** `SELECT tema FROM preferencias_usuario` tras alternar, con datos de prueba y sin imprimir credenciales.

## 3. Dependencias

- La migración se aplica en Supabase (`ufhhkmtxcuoveewisxpd`) antes de probar el frontend. Es un cambio de esquema aditivo, pero **requiere confirmación** antes de aplicarse.
- Los tipos de `school-contracts` tienen que regenerarse antes de usar el endpoint en el frontend.
- Las fases 3 y 4 necesitan los tokens de la fase 2.

## 4. Riesgos y mitigación

| Riesgo | Mitigación |
|---|---|
| Pantallas a medio migrar (texto oscuro sobre fondo oscuro) | Migrar el shell y `components/ui` primero. Hasta terminar la fase 4, el botón se puede ocultar con una constante `THEME_TOGGLE_ENABLED` y mostrarse solo cuando todos los squads estén migrados |
| Cambiar `bg-white` por `bg-card` altera el tema claro | Los tokens claros conservan los valores actuales exactos. Se comparan capturas en claro antes y después de cada squad |
| Desajuste de hidratación del icono | Marcador hasta `mounted` y `suppressHydrationWarning` solo en `<html>` |
| El borgoña institucional pierde contraste en oscuro | Variante aclarada `#C4485A` para `--primary` en oscuro. El logo y el escudo no cambian |
| Conflictos con las otras sesiones que editan el frontend | Trabajar un squad a la vez y en archivos que no estén modificados sin commit en otra sesión |

## 5. Estrategia de reversión

- **Frontend:** `git revert` del commit de cada fase o squad. Sin la clase `.dark`, los tokens claros mantienen el aspecto actual.
- **Backend:** revertir el commit. El endpoint es nuevo y no cambia los existentes. El campo `preferencias` en `/me` es aditivo.
- **Base de datos:** la tabla se puede dejar, porque no interfiere con nada. Si hay que retirarla, se hace con una migración nueva `DROP TABLE preferencias_usuario; DROP TYPE tema_interfaz_enum;`, nunca editando la migración ya aplicada.

## 6. Estimación

| Fase | Esfuerzo aproximado |
|---|---|
| 1. BD y backend | 0,5 día |
| 2. Infraestructura y tokens | 0,5 día |
| 3. Botón y shell | 0,5 día |
| 4. Migración por squad | 3 a 4 días (≈1 700 colores fijos) |
| 5. Verificación y SDD | 0,5 día |
