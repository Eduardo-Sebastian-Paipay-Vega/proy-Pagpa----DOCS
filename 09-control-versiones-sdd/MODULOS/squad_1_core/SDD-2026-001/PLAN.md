# Plan Técnico de Implementación — `SDD-2026-001`

## 1. Estrategia Técnica (Cómo se realizará)

- **Tokens y Sistema de Diseño (`globals.css` y `tailwind.config.ts`):**
  - Mapear las variables semánticas de `shadcn/ui` (`--primary: #4F000B`, `--primary-foreground: #FFFFFF`, `--secondary: #FAF7F3`, `--secondary-foreground: #3A0008`, `--accent: #AF8846`, `--accent-foreground: #202020`, `--destructive: #D04343`, `--destructive-foreground: #FFFFFF`, `--muted: #F6F6F6`, `--muted-foreground: #626262`, `--border: #EAEAEA`, `--input: #EAEAEA`, `--ring: #8F1025`) preservando intactas todas las clases `.bbd-*` del portal público.
- **Primitivas `shadcn/ui` (`frontend/components/ui/`):**
  - Construir `button`, `input`, `label`, `card`, `badge`, `alert`, `checkbox`, `separator`, `dialog`, `radio-group` y `form` sobre `@radix-ui/*`, `class-variance-authority` y `cn()` de `@/lib/utils`.
- **Arquitectura Frontend-First Desacoplada en `frontend/modules/squads/squad_1_core/`:**
  - `types/auth.types.ts`: Definición de los 12 roles de `rol_usuario_enum`, esquemas de respuesta canónica ADR-005 y estados de bloqueo/inactividad.
  - `mocks/auth.mock.ts`: Perfiles realistas para los 12 roles en los Planteles de Aplicación "Guamán Poma de Ayala" (UNSCH - Ayacucho), incluyendo usuarios con múltiples roles para validar `RF-04`.
  - `services/auth.service.ts`: Servicio adaptador que delega al backend real (`SessionProvider.login`) en modo `API Real` y resuelve contra `auth.mock.ts` únicamente cuando el modo `Simulación Frontend` está activo o `NEXT_PUBLIC_USE_MOCKS === 'true'`.
  - `components/LoginDemoSimulator.tsx`: Barra flotante discreta montada tras hidratación (`mounted === true`) solo cuando `process.env.NODE_ENV === 'development'`.
  - `components/LoginView.tsx`: Vista Split-Screen responsiva (5 columnas branding institucional `#4F000B` en desktop, 7 columnas superficie marfil `#FAF7F3` con `Card` centrada).

---

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `frontend/modules/shared/api/client.ts` (ADR-005), `frontend/lib/utils.ts`, `@radix-ui/*`, `react-hook-form`, `zod`, `@hookform/resolvers/zod`.
- **Impacta a:** `frontend/app/(intranet)/login/page.tsx` y `frontend/modules/squads/squad_1_core/SessionProvider.tsx` (extensión retrocompatible del contexto).

---

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Colisión del token `accent` en `tailwind.config.ts` con clases existentes `accent-gold` / `accent-ivory` | Media / Alta | Mantener todas las sub-claves actuales de `accent` (`ivory`, `cream`, `rouge`, `gold`, etc.) y añadir `DEFAULT` y `foreground` dentro del mismo objeto `accent`. |
| Desajuste de hidratación SSR/CSR por lectura de `searchParams` o `sessionStorage` | Media / Media | Envolver la lectura de `useSearchParams` en `<Suspense>` y montar `LoginDemoSimulator` con guardia `useEffect` (`mounted`). |
| Ruptura de consumidores actuales de `useCoreSession().login` | Baja / Alta | Mantener exactamente la firma `login(arg1, arg2, arg3?)` y el retorno de `user` en `SessionProvider.tsx`. |

---

## 4. Plan de Pruebas Previsto

- `cd frontend && npm run lint`
- `cd frontend && npm run build`
- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`

---

## 5. Estrategia de Reversión en Git (Obligatoria)

- **Commit base antes del cambio:** `b28e9b51` (rama `dev`)
- **Reversión no destructiva recomendada:**
  - Si ya fue confirmado en un commit: `git revert <commit_hash>`
  - Si se requiere restaurar archivos puntuales antes de confirmar: `git restore --source b28e9b51 -- frontend/app/(intranet)/login/page.tsx frontend/modules/squads/squad_1_core/SessionProvider.tsx frontend/app/globals.css frontend/tailwind.config.ts`
