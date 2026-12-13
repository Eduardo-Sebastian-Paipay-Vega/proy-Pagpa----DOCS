# Especificación del Cambio — `SDD-2026-032`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-032` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`: nueva preferencia de usuario y tema oscuro) |
| **Módulo real** | `squad_1_core` (preferencias de cuenta y `/users/me`) con impacto transversal en el frontend de la intranet |
| **Squad / Responsable** | Squad 1 — Core y Seguridad / Agente (Claude Code) a pedido del equipo |
| **RF / RNF / CU vinculados** | Sin RF propio. Relacionado con `RF-76` (preferencias por usuario) y con la mención "modo oscuro disponible" de `CU-DSH-01`. Requiere aprobación del líder por no tener RF dedicado |
| **Rama Git de trabajo** | `sebas` (integración en `dev`) |
| **Fecha de creación** | `2026-11-23` |
| **Estado** | `En implementación`: fases 1–3 hechas sin commit; migración aplicada en Supabase; fase 4 pendiente |
| **Registro urgente posterior** | `No` |

## 2. Problema o Necesidad

La intranet solo tiene tema claro. Quien trabaja muchas horas en ella (docentes en la planilla, secretaría, portería de turno tarde) no puede elegir un tema oscuro, y la elección no podría seguir al usuario entre dispositivos porque no existe ninguna preferencia de interfaz guardada en el servidor.

Estado actual verificado:

- `next-themes@0.4.6` está instalado pero no se usa.
- `tailwind.config.ts` no declara `darkMode`. En Tailwind 3.4 eso equivale a `media`, aunque hoy no hay ninguna clase `dark:` en el código.
- `app/globals.css` define los tokens shadcn/ui solo para claro (`color-scheme: light`) y no tiene bloque `.dark`.
- `app/layout.tsx` fija `bg-[#FFFCF8] text-gray-900` en `<body>`.
- Unas 1 700 clases de color fijas (`[#4F000B]`, `bg-white`, `text-gray-*`) en los `.tsx`. Las zonas con más uso son Squad 1 (≈600), Squad 2 (≈470), Squad 5 (≈300) y el shell de la intranet (≈160). Ninguna de ellas reaccionaría al tema.
- La única tabla de preferencias es `preferencias_notificacion`, que es por categoría de correo y no sirve para preferencias de interfaz.

## 3. Objetivo y Alcance

- **Objetivo:** que cada usuario active o desactive el modo oscuro con un botón y que esa elección quede guardada en su cuenta, se aplique sin parpadeo y lo siga a cualquier dispositivo.
- **Dentro del alcance:**
  - Tabla `preferencias_usuario` con columna `tema` (`CLARO`, `OSCURO`, `SISTEMA`). Usa RLS por institución, igual que las demás tablas del núcleo.
  - Endpoint `PATCH /api/v1/users/me/preferences`, y la preferencia incluida en `GET /api/v1/users/me` y en la respuesta de sesión.
  - Contrato OpenAPI en `packages/contracts/openapi/paths/users.yaml`.
  - `ThemeProvider` (next-themes, `attribute="class"`) y `darkMode: 'class'`.
  - Bloque `.dark` de tokens en `globals.css`.
  - Botón sol/luna en la cabecera de la intranet y opción "Según el sistema" en el menú de perfil.
  - Migración de colores fijos a tokens semánticos en el shell, `components/ui` y las pantallas de los 5 squads.
- **Fuera del alcance:**
  - El portal público `(landing)`. Su guía de identidad (`.claude/landing-design/DESIGN.md`) excluye el modo oscuro, así que queda forzado en claro.
  - El kiosco de portería (`app/kiosco`), forzado en claro por la legibilidad del lector QR y porque es un equipo compartido.
  - Los documentos PDF y las libretas (`RF-59`), que se imprimen siempre en claro.
  - El tema PrimeReact `unsch-lara.css`: está instalado pero ningún componente lo usa (auditor PrimeReact: 0 usos).

## 4. Reglas de negocio

1. Si el usuario nunca eligió un tema, la intranet se muestra en `CLARO` (identidad institucional).
2. La preferencia guardada en el servidor manda. `localStorage` solo sirve de caché para pintar el primer cuadro sin parpadeo.
3. Cambiar el tema no exige confirmación y se aplica al instante. El guardado en el servidor ocurre en segundo plano. Si falla, se muestra un aviso y el tema se mantiene en esa pestaña, sin guardarse.
4. Al cerrar sesión, el dispositivo vuelve a `CLARO`, para que el siguiente usuario no herede el tema del anterior.
5. Las pantallas sin sesión de la intranet (`/login`, `/recuperar-clave`, activación) usan el último tema cacheado en el dispositivo.
6. La preferencia es personal: solo el propio usuario la lee o cambia. No pasa por RBAC de administración ni se audita en `logs_auditoria`, porque no es un dato personal protegido por la Ley 29733 ni una acción sensible.

## 5. Criterios de aceptación

1. El botón de la cabecera alterna claro y oscuro en menos de 100 ms y sin recargar la página.
2. Al recargar, cerrar el navegador o entrar desde otro equipo con la misma cuenta, se aplica el tema guardado.
3. No hay destello de tema claro al cargar una página en oscuro, aunque la red esté lenta.
4. En oscuro, todo texto y control cumple contraste WCAG 2.2 AA (4.5:1 texto normal, 3:1 componentes y foco). Esto incluye diálogos, menús y toasts que se renderizan en portales.
5. El landing, el kiosco y los PDF se ven igual que hoy con cualquier preferencia.
6. `npm run lint`, `npm run build` (frontend y backend), `npm test` del backend con pruebas nuevas del endpoint, y el auditor PrimeReact sin errores.
