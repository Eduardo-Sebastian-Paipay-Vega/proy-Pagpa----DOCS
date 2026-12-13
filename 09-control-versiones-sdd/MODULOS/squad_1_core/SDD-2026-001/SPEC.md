# Especificación del Cambio — `SDD-2026-001`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-001` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`) |
| **Módulo real** | `squad_1_core` (con primitivas base en `frontend/components/ui/`) |
| **Squad / Responsable** | Squad 1 — Core y Seguridad (Arquitecto Principal Frontend) |
| **RF / RNF / CU vinculados** | `RF-01`, `RF-02`, `RF-04` / `CU-SEG-01`, `CU-SEG-02`, `CU-SEG-04` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-21` |
| **Estado** | `Registrado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

La pantalla `/login` actual (`frontend/app/(intranet)/login/page.tsx` y `frontend/modules/intranet/components/LoginForm.tsx`) utiliza controles básicos de PrimeReact (`InputText`, `Password`, `Button`) y carece de:
1. Migración al estándar institucional **shadcn/ui** definido en `.agents/rules/regla_diseno_shadcn_ui.md`.
2. Validación de cliente con `react-hook-form` + `zod` para correo institucional o DNI de 8 dígitos preservando ceros iniciales (`type="text"`).
3. Detección accesible de `CapsLock` (`Bloq Mayús activado`).
4. Manejo visual del cierre de sesión por inactividad (`?reason=inactivity` — `RF-02`), mensajes de error no enumerativos (`RF-01`), bloqueo temporal con cuenta regresiva `MM:SS` (`tabular-nums`) y selector modal de rol activo (`RF-04`) cuando el usuario posee múltiples roles en `usuario_roles`.
5. Simulador desacoplado de desarrollo (`LoginDemoSimulator`, exclusivo para `NODE_ENV === 'development'`) con los 12 roles oficiales de `rol_usuario_enum` para pruebas QA sin alterar ni romper la integración real con `POST /api/v1/auth/login` y `SessionProvider`.

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Evolucionar la pantalla `/login` bajo arquitectura Frontend-First desacoplada y diseño `shadcn/ui` Split-Screen institucional, preservando al 100% la conexión HTTP real en `SessionProvider.tsx`.
- **Dentro del alcance:**
  - Mapeo de variables semánticas `shadcn/ui` en `frontend/app/globals.css` y `frontend/tailwind.config.ts` respetando la paleta institucional (`#4F000B`, `#FAF7F3`, `#AF8846`, `#D04343`).
  - Creación de las 11 primitivas `shadcn/ui` requeridas en `frontend/components/ui/`: `button`, `input`, `label`, `card`, `badge`, `alert`, `checkbox`, `separator`, `dialog`, `radio-group`, `form`.
  - Contratos TypeScript (`auth.types.ts`), datos mock contextualizados a la UNSCH (`auth.mock.ts`), servicio adaptador (`auth.service.ts`), barra de simulación QA (`LoginDemoSimulator.tsx`) y vista Split-Screen (`LoginView.tsx`).
  - Soporte de rol activo seleccionado (`activeRole`, `setActiveRole`) y sesión simulada QA en `SessionProvider.tsx` sin alterar los flujos reales de `login`, `logout`, `renew` ni `request`.
- **Fuera del alcance (Límites de `limites_y_alcance_proyecto.md`):**
  - No se modifican endpoints de backend (`backend/src/routes/auth.routes.ts`) ni esquemas SQL.
  - No se agregan integraciones fuera de alcance (OAuth externo, biometría propietaria, SIAGIE directo).

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Estilos / Tokens) | `frontend/app/globals.css`, `frontend/tailwind.config.ts` | Modificar (añadir tokens semánticos shadcn/ui sin alterar landing) |
| Frontend (Primitivas UI) | `frontend/components/ui/{button,input,label,card,badge,alert,checkbox,separator,dialog,radio-group,form}.tsx`, `frontend/components/index.ts` | Crear / Modificar |
| Frontend (Squad 1 Core) | `frontend/modules/squads/squad_1_core/SessionProvider.tsx` | Modificar (preservar API real + exponer `activeRole` y soporte QA) |
| Frontend (Squad 1 Core) | `frontend/modules/squads/squad_1_core/types/auth.types.ts` | Crear |
| Frontend (Squad 1 Core) | `frontend/modules/squads/squad_1_core/mocks/auth.mock.ts` | Crear |
| Frontend (Squad 1 Core) | `frontend/modules/squads/squad_1_core/services/auth.service.ts` | Crear |
| Frontend (Squad 1 Core) | `frontend/modules/squads/squad_1_core/components/LoginDemoSimulator.tsx` | Crear |
| Frontend (Squad 1 Core) | `frontend/modules/squads/squad_1_core/components/LoginView.tsx` | Crear |
| Frontend (Ruta `/login`) | `frontend/app/(intranet)/login/page.tsx` | Modificar |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (Preservación API Real):** En modo `API Real`, el formulario invoca `POST /api/v1/auth/login` mediante `SessionProvider` y conserva el manejo del sobre canónico `{ success, data, error, timestamp }`.
2. **CA-02 (Validación e Interacción):** Validación Zod para email institucional o DNI de 8 dígitos (`type="text"` con ceros iniciales), toggle de contraseña accesible y detección de `CapsLock`.
3. **CA-03 (Seguridad RF-01, RF-02, RF-04):** Banner de expiración por inactividad (`?reason=inactivity`), error no enumerativo, temporizador `MM:SS` (`tabular-nums`) ante bloqueo `423`/`429`, y `Dialog` con `RadioGroup` cuando `roles.length > 1`.
4. **CA-04 (Simulador QA en Desarrollo):** `LoginDemoSimulator` visible solo en `NODE_ENV === 'development'`, hidratación limpia en cliente y autocompletado de los 12 roles de `rol_usuario_enum`.
5. **CA-05 (Calidad Técnica):** `npm run lint` y `npm run build` en `frontend/` con **0 errores**.
